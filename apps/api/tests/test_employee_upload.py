"""Employee uploads only through an upload request: HR asks one employee, that employee uploads once, to their own record."""
from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from vaqard.config import Settings
from vaqard.crypto import write_master_secret
from vaqard.main import create_app


@pytest.fixture(scope="module")
def client(tmp_path_factory):
    tmp = tmp_path_factory.mktemp("empupload")
    key = tmp / "secrets" / "master_key"
    write_master_secret(key)
    settings = Settings(data_dir=tmp / "data", master_key_file=key, features=frozenset(), ollama_url="",
                        ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=True)
    return TestClient(create_app(settings))


def login(client, username):
    r = client.post("/api/auth/login", json={"username": username, "password": "kavach123"})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['token']}"}


def upload(client, h, owner, name="my_pan_card.txt", request_id=None):
    data = {"owner_employee_id": owner, **({"request_id": str(request_id)} if request_id else {})}
    return client.post("/api/documents", headers=h, data=data,
                       files={"file": (name, b"PAN card copy submitted by the employee for KYC.", "text/plain")})


def last(client, action):
    return client.get("/api/audit", params={"action": action, "limit": 1}, headers=login(client, "admin")).json()["entries"][0]


def ask(client, h, employee_id, **kw):
    return client.post("/api/upload-requests", headers=h, json={"employee_id": employee_id, **kw})


def test_without_a_request_employees_cannot_upload(client):
    r = upload(client, login(client, "emp.riya"), "EMP0142")
    assert r.status_code == 403 and "HR has asked" in r.json()["detail"]
    row = last(client, "denied")
    assert row["username"] == "emp.riya" and "no open upload request" in row["detail"]
    assert "employee_upload" not in client.get("/api/config").json()  # the old global switch is gone


def test_only_requesters_in_scope_can_open_requests(client):
    assert ask(client, login(client, "emp.riya"), "EMP0142").status_code == 403
    assert ask(client, login(client, "hr.fin"), "EMP0142").status_code == 403  # Riya is in Operations
    assert "outside your department" in last(client, "denied")["detail"]
    r = ask(client, login(client, "hr.ops"), "EMP0118")  # Kunal has no account to sign in with
    assert r.status_code == 422 and "no active account" in r.json()["detail"]


def test_request_lets_one_upload_to_own_record_then_closes(client):
    hr = login(client, "hr.ops")
    req = ask(client, hr, "EMP0142", doc_type="ID proof", note="PAN card please", days=3)
    assert req.status_code == 201, req.text
    rid = req.json()["id"]
    assert last(client, "upload_request")["detail"].startswith(f"#{rid} for EMP0142 type=ID proof")
    riya = login(client, "emp.riya")
    assert client.get("/api/me", headers=riya).json()["open_upload_requests"] == 1
    mine = client.get("/api/upload-requests", headers=riya).json()
    assert [q["id"] for q in mine] == [rid] and mine[0]["note"] == "PAN card please"
    # Someone else's record is refused even with an open request.
    assert upload(client, riya, "EMP0118", name="planted.txt", request_id=rid).status_code == 403
    r = upload(client, riya, "EMP0142", request_id=rid)
    assert r.status_code == 200, r.text
    assert r.json()["self_submitted"] is True and r.json()["doc_type"] == "ID proof"
    assert f"self-submitted for request #{rid}" in last(client, "upload")["detail"]
    # Used up: a second upload against it is refused, and the employee has nothing open.
    assert upload(client, riya, "EMP0142", name="again.txt", request_id=rid).status_code == 403
    assert client.get("/api/upload-requests", headers=riya).json() == []
    q = next(x for x in client.get("/api/upload-requests", headers=hr).json() if x["id"] == rid)
    assert q["status"] == "fulfilled" and q["doc_id"] == r.json()["id"]
    hr_docs = {d["filename"]: d for d in client.get("/api/documents", headers=hr).json()}
    assert hr_docs["my_pan_card.txt"]["self_submitted"] is True


def test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(client):
    hr = login(client, "hr.ops")
    rid = ask(client, hr, "EMP0142").json()["id"]
    assert client.post(f"/api/upload-requests/{rid}/cancel", headers=login(client, "hr.fin")).status_code == 403
    assert client.post(f"/api/upload-requests/{rid}/cancel", headers=hr).json()["status"] == "cancelled"
    assert upload(client, login(client, "emp.riya"), "EMP0142", name="late.txt", request_id=rid).status_code == 403
    r = upload(client, hr, "EMP0118", name="hr_issued.txt")
    assert r.status_code == 200 and r.json()["self_submitted"] is False
    assert client.get("/api/audit/verify", headers=login(client, "admin")).json()["ok"]
