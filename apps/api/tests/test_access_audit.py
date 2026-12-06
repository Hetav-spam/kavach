"""Final-round change (5 Dec): role-based access with one audit row per file access, allowed or denied.

Demo script as code: employee and HR run the same search and get different results; a direct link to someone
else's file is refused; the admin's audit log shows who, which file, when, and allowed or denied for each one.
"""
from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from kavach.config import Settings
from kavach.crypto import write_master_secret
from kavach.main import create_app


@pytest.fixture(scope="module")
def client(tmp_path_factory):
    tmp = tmp_path_factory.mktemp("access")
    key = tmp / "secrets" / "master_key"
    write_master_secret(key)
    settings = Settings(data_dir=tmp / "data", master_key_file=key, features=frozenset(), ollama_url="",
                        ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=True)
    return TestClient(create_app(settings))


def login(client, username):
    r = client.post("/api/auth/login", json={"username": username, "password": "kavach123"})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['token']}"}


def docs(client, h):
    return {d["filename"]: d for d in client.get("/api/documents", headers=h).json()}


def audit(client, **params):
    r = client.get("/api/audit", params={"limit": 500, **params}, headers=login(client, "admin"))
    assert r.status_code == 200, r.text
    return r.json()["entries"]


def test_lists_are_filtered_by_logged_in_user(client):
    riya = docs(client, login(client, "emp.riya"))
    assert {d["owner_employee_id"] for d in riya.values()} == {"EMP0142"}
    hr = docs(client, login(client, "hr.ops"))
    assert "Finance" not in {d["department"] for d in hr.values()}  # department scope (+ HR's own file)
    assert {d["department"] for d in hr.values()} >= {"Operations"}
    assert set(riya) < set(hr)  # HR sees the employee's files plus the rest of the department
    assert len(docs(client, login(client, "admin"))) == 10


def test_same_search_employee_vs_hr_both_audited(client):
    q = "Orion"
    emp = client.get("/api/search", params={"q": q}, headers=login(client, "emp.riya")).json()
    hr = client.get("/api/search", params={"q": q}, headers=login(client, "hr.ops")).json()
    assert {r["document"]["owner_employee_id"] for r in emp["results"]} == {"EMP0142"}
    assert emp["scope"] == "own" and hr["scope"] == "dept"
    assert "Finance" not in {r["document"]["department"] for r in hr["results"]}
    assert hr["total"] > emp["total"]
    rows = [e for e in audit(client, action="search") if f'q="{q}"' in e["detail"]]
    by_user = {e["username"]: e for e in rows}
    assert f"scope=own results={emp['total']}" in by_user["emp.riya"]["detail"]
    assert f"scope=dept results={hr['total']}" in by_user["hr.ops"]["detail"]


@pytest.mark.parametrize("access", ["view", "download"])
def test_direct_link_to_another_persons_file_is_refused_and_audited(client, access):
    other = docs(client, login(client, "admin"))["payslip_EMP0231_oct2026.pdf"]  # Operations, not Riya's
    r = client.get(f"/api/documents/{other['id']}/{access}", headers=login(client, "emp.riya"))
    assert r.status_code == 403 and r.content[:4] != b"%PDF"
    row = audit(client, action=f"{access}_denied")[0]
    assert row["username"] == "emp.riya" and row["role"] == "employee"
    assert row["doc_id"] == other["id"] and row["doc_name"] == "payslip_EMP0231_oct2026.pdf"
    assert row["detail"] == "denied: outside role scope" and row["ts"]


def test_hr_link_outside_department_is_refused(client):
    fin = docs(client, login(client, "admin"))["aadhaar_EMP0207_finance_id.png"]
    assert client.get(f"/api/documents/{fin['id']}/view", headers=login(client, "hr.ops")).status_code == 403
    row = audit(client, action="view_denied")[0]
    assert (row["username"], row["doc_id"]) == ("hr.ops", fin["id"])


def test_forged_link_to_missing_document_is_audited(client):
    r = client.get("/api/documents/not-a-real-id/download", headers=login(client, "emp.riya"))
    assert r.status_code == 404
    row = audit(client, action="download_denied")[0]
    assert (row["username"], row["doc_id"], row["doc_name"]) == ("emp.riya", "not-a-real-id", None)
    assert row["detail"] == "denied: no such document"


def test_allowed_access_writes_one_row_each(client):
    h = login(client, "emp.riya")
    own = docs(client, h)["payslip_EMP0142_oct2026.pdf"]
    before = len(audit(client, outcome="allowed"))
    assert client.get(f"/api/documents/{own['id']}/view", headers=h).status_code == 200
    assert client.get(f"/api/documents/{own['id']}/download", headers=h).status_code == 200
    rows = audit(client, outcome="allowed")
    assert len(rows) == before + 2
    assert [(e["action"], e["username"], e["doc_id"], e["detail"]) for e in rows[:2]] == [
        ("download", "emp.riya", own["id"], "allowed; watermarked"),
        ("view", "emp.riya", own["id"], "allowed; watermarked")]


def test_outcome_filter_and_chain_still_verifies(client):
    denied = audit(client, outcome="denied")
    assert denied and all(e["action"].endswith("denied") for e in denied)
    assert all(e["action"] in ("view", "download") for e in audit(client, outcome="allowed"))
    h = login(client, "admin")
    assert client.get("/api/audit", params={"outcome": "maybe"}, headers=h).status_code == 422
    assert client.get("/api/audit/verify", headers=h).json()["ok"]
    assert client.get("/api/audit", headers=login(client, "hr.ops")).status_code == 403
