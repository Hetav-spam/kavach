"""Approval rules per level: a role can be set to need a higher-level approval before an action (e.g. clerk uploads)."""
from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from vaqard.config import Settings
from vaqard.crypto import write_master_secret
from vaqard.main import create_app

PW = "correct horse battery"


@pytest.fixture()
def client(tmp_path):
    key = tmp_path / "secrets" / "master_key"
    write_master_secret(key)
    s = Settings(data_dir=tmp_path / "data", master_key_file=key, features=frozenset(), ollama_url="",
                 ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=False,
                 setup_code="test-setup-code-1234")
    c = TestClient(create_app(s))
    r = c.post("/api/setup", json={"company": "Acme", "name": "Dev Shah", "username": "dev", "password": PW,
                                   "employee_id": "E001", "department": "Management", "role_label": "Director",
                                   "setup_code": "test-setup-code-1234"})
    c.headers["Authorization"] = f"Bearer {r.json()['token']}"
    return c


def person(c, username, role, dept="Operations"):
    emp = username.upper()
    c.post("/api/employees", json={"employee_id": emp, "name": f"{username.title()} X", "department": dept})
    assert c.post("/api/users", json={"username": username, "name": f"{username.title()} X", "role": role,
                                      "department": dept, "employee_id": emp,
                                      "temporary_password": "temp-pass-2026-x"}).status_code == 201
    t = c.post("/api/auth/login", json={"username": username, "password": "temp-pass-2026-x"}).json()["token"]
    t = c.post("/api/me/password", headers={"Authorization": f"Bearer {t}"},
               json={"current_password": "temp-pass-2026-x", "new_password": "real-pass-2026-y"}).json()["token"]
    return {"Authorization": f"Bearer {t}"}


def up(c, h, owner, name="payslip.txt"):
    return c.post("/api/documents", headers=h, data={"owner_employee_id": owner},
                  files={"file": (name, b"Payslip October net pay 41000", "text/plain")})


def last(c, action):
    return c.get("/api/audit", params={"action": action, "limit": 1}).json()["entries"][0]


def test_clerk_upload_needs_one_approval_per_upload(client):
    clerk, hr = person(client, "kunal", "clerk"), person(client, "vikram", "hr")
    hr_fin = person(client, "nisha", "hr", dept="Finance")
    person(client, "riya", "employee")
    assert client.get("/api/me", headers=clerk).json()["approvals"] == ["doc.upload"]
    assert up(client, clerk, "RIYA").status_code == 403
    assert last(client, "denied")["detail"] == "upload for RIYA: needs an approved request"
    r = client.post("/api/approvals", headers=clerk, json={"action": "doc.upload", "employee_id": "RIYA",
                                                           "reason": "October payslip"})
    assert r.status_code == 201, r.text
    rid = r.json()["id"]
    assert client.post("/api/approvals", headers=clerk, json={"action": "doc.upload", "employee_id": "RIYA",
                                                              "reason": "again"}).status_code == 409
    # Not yet approved; the requester and HR of another department cannot approve it.
    assert up(client, clerk, "RIYA").status_code == 403
    assert client.post(f"/api/approvals/{rid}/approve", headers=clerk).status_code == 403
    assert client.post(f"/api/approvals/{rid}/approve", headers=hr_fin).status_code == 403
    assert [x["id"] for x in client.get("/api/approvals", headers=hr).json()["to_decide"]] == [rid]
    assert client.post(f"/api/approvals/{rid}/approve", headers=hr).json()["status"] == "approved"
    assert last(client, "approval_approve")["detail"] == f"#{rid} doc.upload by kunal"
    # One approval, one upload, for that employee only.
    assert up(client, clerk, "VIKRAM").status_code == 403
    r = up(client, clerk, "RIYA")
    assert r.status_code == 200, r.text
    assert last(client, "upload")["detail"].endswith(f"approved ticket #{rid}")
    assert up(client, clerk, "RIYA", "second.txt").status_code == 403
    mine = client.get("/api/approvals", headers=clerk).json()["mine"]
    assert mine[0]["status"] == "used" and mine[0]["decided_by"] == "vikram"


def test_view_rule_and_rejection(client):
    hr = person(client, "vikram", "hr")
    person(client, "riya", "employee")
    doc = up(client, {}, "RIYA").json()
    # The director makes HR viewing need approval; HR cannot loosen its own rule.
    assert client.patch("/api/roles/hr", json={"approvals": ["doc.view"]}).status_code == 200
    assert last(client, "role_update")["detail"] == "hr: +approval:doc.view"
    assert client.get(f"/api/documents/{doc['id']}/view", headers=hr).status_code == 403
    assert last(client, "view_denied")["detail"] == "denied: needs an approved request"
    assert client.get(f"/api/documents/{doc['id']}/download", headers=hr).status_code == 200  # only view is ruled
    rid = client.post("/api/approvals", headers=hr, json={"action": "doc.view", "doc_id": doc["id"],
                                                          "reason": "salary query"}).json()["id"]
    assert client.post(f"/api/approvals/{rid}/reject").json()["status"] == "rejected"
    assert client.get(f"/api/documents/{doc['id']}/view", headers=hr).status_code == 403


def test_rules_are_set_from_above_and_need_the_permission(client):
    r = client.patch("/api/roles/clerk", json={"approvals": ["doc.view"]})
    assert r.status_code == 422 and "Tick the permission first" in r.json()["detail"]
    assert client.patch("/api/roles/director", json={"approvals": ["doc.view"]}).status_code == 403  # own level
    # A new role placed below the director, with a view rule: the director can approve its tickets.
    client.post("/api/roles", json={"name": "solo", "search_scope": "all", "permissions": ["doc.read", "doc.view"],
                                    "approvals": ["doc.view"], "below": "director"})
    solo = person(client, "solo1", "solo")
    doc = up(client, {}, "SOLO1").json()
    r = client.post("/api/approvals", headers=solo, json={"action": "doc.view", "doc_id": doc["id"], "reason": "need it"})
    assert r.status_code == 201  # the director (higher, holds doc.view, sees all) can approve


def test_search_can_need_approval_off_by_default(client):
    hr = person(client, "vikram", "hr")
    assert client.get("/api/search", params={"q": "payslip"}, headers=hr).status_code == 200  # off by default
    assert client.patch("/api/roles/hr", json={"approvals": ["doc.search"]}).status_code == 200
    assert client.get("/api/documents", headers=hr).status_code == 200  # the list never needs approval
    assert client.get("/api/search", params={"q": "payslip"}, headers=hr).status_code == 403
    assert "needs an approved request" in last(client, "denied")["detail"]
    rid = client.post("/api/approvals", headers=hr, json={"action": "doc.search", "reason": "payroll audit"}).json()["id"]
    client.post(f"/api/approvals/{rid}/approve")
    assert client.get("/api/search", params={"q": "payslip"}, headers=hr).status_code == 200
    assert last(client, "search")["detail"].endswith(f"approved ticket #{rid}")
    assert client.get("/api/search", params={"q": "payslip"}, headers=hr).status_code == 403  # one search each


def test_per_person_rules_set_at_registration_and_only_from_above(client):
    hr = person(client, "vikram", "hr")
    client.post("/api/employees", json={"employee_id": "NEW1", "name": "New Clerk", "department": "Operations"})
    body = {"username": "c.free", "name": "New Clerk", "role": "clerk", "department": "Operations",
            "employee_id": "NEW1", "temporary_password": "temp-pass-2026-x", "approvals": []}
    # HR (above clerk) registers a clerk whose uploads need no approval; the role default stays on for others.
    r = client.post("/api/users", headers=hr, json=body)
    assert r.status_code == 201, r.text
    assert r.json()["approvals"] == [] and r.json()["approvals_own"] is True
    users = {u["username"]: u for u in client.get("/api/users").json()}
    assert users["c.free"]["approvals"] == []
    # HR cannot set rules for its own level; the director can, and can reset a person to the role default.
    peer = {**body, "username": "hr2", "role": "hr", "employee_id": None, "approvals": ["doc.view"]}
    assert client.post("/api/users", headers=hr, json=peer).status_code == 403
    assert client.patch("/api/users/vikram", headers=hr, json={"approvals": None}).status_code == 403  # own rules
    r = client.patch("/api/users/c.free", headers=hr, json={"approvals": None})
    assert r.json()["approvals"] == ["doc.upload"] and r.json()["approvals_own"] is False
    assert "approvals_override=None" in last(client, "user_update")["detail"]
    assert client.patch("/api/users/vikram", json={"approvals": ["doc.download"]}).json()["approvals"] == ["doc.download"]
