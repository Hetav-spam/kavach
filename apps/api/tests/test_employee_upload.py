"""Admin switch for employee uploads: off by default; when on, an employee uploads only to their own record."""
from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from kavach.config import Settings
from kavach.crypto import write_master_secret
from kavach.main import create_app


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


def upload(client, h, owner, name="my_pan_card.txt"):
    return client.post("/api/documents", headers=h, data={"owner_employee_id": owner},
                       files={"file": (name, b"PAN card copy submitted by the employee for KYC.", "text/plain")})


def last(client, action):
    return client.get("/api/audit", params={"action": action, "limit": 1}, headers=login(client, "admin")).json()["entries"][0]


def switch(client, h, allowed):
    return client.post("/api/settings/employee-upload", headers=h, json={"allowed": allowed})


def test_off_by_default_and_refused_with_audit(client):
    assert client.get("/api/config").json()["employee_upload"] is False
    r = upload(client, login(client, "emp.riya"), "EMP0142")
    assert r.status_code == 403 and "not allowed employees to upload" in r.json()["detail"]
    row = last(client, "denied")
    assert row["username"] == "emp.riya" and "employee uploads are switched off" in row["detail"]


def test_only_admin_can_flip_the_switch_and_it_is_audited(client):
    assert switch(client, login(client, "hr.ops"), True).status_code == 403
    assert switch(client, login(client, "emp.riya"), True).status_code == 403
    assert switch(client, login(client, "admin"), True).json() == {"employee_upload": True}
    assert client.get("/api/config").json()["employee_upload"] is True
    row = last(client, "setting_change")
    assert row["username"] == "admin" and row["detail"] == "employee_upload: off → on"


def test_employee_uploads_to_own_record_marked_self_submitted(client):
    switch(client, login(client, "admin"), True)
    riya = login(client, "emp.riya")
    r = upload(client, riya, "EMP0142")
    assert r.status_code == 200, r.text
    assert r.json()["self_submitted"] is True and r.json()["owner_employee_id"] == "EMP0142"
    mine = {d["filename"]: d for d in client.get("/api/documents", headers=riya).json()}
    assert mine["my_pan_card.txt"]["self_submitted"] is True
    hr = {d["filename"]: d for d in client.get("/api/documents", headers=login(client, "hr.ops")).json()}
    assert hr["my_pan_card.txt"]["self_submitted"] is True  # HR of her department sees it, marked
    assert [d for d in hr.values() if d["filename"] == "offer_EMP0142.scan.pdf"][0]["self_submitted"] is False
    assert "self-submitted" in last(client, "upload")["detail"]


def test_employee_cannot_upload_into_someone_elses_record(client):
    switch(client, login(client, "admin"), True)
    r = upload(client, login(client, "emp.riya"), "EMP0118", name="planted.txt")
    assert r.status_code == 403
    row = last(client, "denied")
    assert row["username"] == "emp.riya" and "only upload to their own record" in row["detail"]
    names = {d["filename"] for d in client.get("/api/documents", headers=login(client, "admin")).json()}
    assert "planted.txt" not in names


def test_switching_off_blocks_again_and_hr_is_unchanged(client):
    admin = login(client, "admin")
    switch(client, admin, False)
    assert upload(client, login(client, "emp.riya"), "EMP0142", name="again.txt").status_code == 403
    r = upload(client, login(client, "hr.ops"), "EMP0118", name="hr_issued.txt")
    assert r.status_code == 200 and r.json()["self_submitted"] is False
    assert client.get("/api/audit/verify", headers=admin).json()["ok"]
