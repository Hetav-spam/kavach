"""Company-defined role ladder and permission matrix: no built-in admin, fine-grained actions, no self-escalation."""
from __future__ import annotations

import json
import sqlite3

import pytest
from fastapi.testclient import TestClient

from vaqard.config import Settings
from vaqard.crypto import write_master_secret
from vaqard.main import create_app

PW = "correct horse battery"


def _settings(tmp, demo=False):
    key = tmp / "secrets" / "master_key"
    if not key.exists():
        write_master_secret(key)
    return Settings(data_dir=tmp / "data", master_key_file=key, features=frozenset(), ollama_url="",
                    ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=demo,
                    setup_code="test-setup-code-1234")


@pytest.fixture()
def client(tmp_path):
    c = TestClient(create_app(_settings(tmp_path)))
    r = c.post("/api/setup", json={"company": "Acme Pvt Ltd", "name": "Dev Shah", "username": "dev", "password": PW,
                                   "employee_id": "E001", "department": "Management", "role_label": "Director",
                                   "setup_code": "test-setup-code-1234"})
    assert r.status_code == 200, r.text
    c.headers["Authorization"] = f"Bearer {r.json()['token']}"
    return c


def person(c, username, role, dept="Operations", emp=None):
    emp = emp or username.upper()
    c.post("/api/employees", json={"employee_id": emp, "name": f"{username.title()} X", "department": dept})
    r = c.post("/api/users", json={"username": username, "name": f"{username.title()} X", "role": role,
                                   "department": dept, "employee_id": emp, "temporary_password": "temp-pass-2026-x"})
    assert r.status_code == 201, r.text
    t = c.post("/api/auth/login", json={"username": username, "password": "temp-pass-2026-x"}).json()["token"]
    t = c.post("/api/me/password", headers={"Authorization": f"Bearer {t}"},
               json={"current_password": "temp-pass-2026-x", "new_password": "real-pass-2026-y"}).json()["token"]
    return {"Authorization": f"Bearer {t}"}


def last(c, action):
    return c.get("/api/audit", params={"action": action, "limit": 1}).json()["entries"][0]


def test_no_builtin_admin_ladder_lowest_to_highest(client):
    me = client.get("/api/me").json()
    assert me["role"] == "director" and me["role_label"] == "Director"
    ladder = client.get("/api/roles").json()
    assert [r["name"] for r in ladder] == ["employee", "clerk", "hr", "hod", "director"]
    assert "admin" not in {r["name"] for r in ladder}
    assert set(ladder[-1]["permissions"]) == {p["name"] for p in client.get("/api/permissions").json()}


def test_matrix_change_takes_effect_at_once_and_is_audited(client):
    emp = person(client, "riya", "employee")
    doc = client.post("/api/documents", data={"owner_employee_id": "RIYA"},
                      files={"file": ("payslip.txt", b"Payslip October net pay 41000", "text/plain")}).json()
    assert client.get(f"/api/documents/{doc['id']}/download", headers=emp).status_code == 200
    r = client.patch("/api/roles/employee", json={"permissions": ["doc.read", "doc.view"]})
    assert r.status_code == 200, r.text
    assert last(client, "role_update")["detail"] == "employee: -doc.download"
    assert client.get(f"/api/documents/{doc['id']}/view", headers=emp).status_code == 200
    assert client.get(f"/api/documents/{doc['id']}/download", headers=emp).status_code == 403
    row = last(client, "download_denied")
    assert row["username"] == "riya" and row["detail"] == "denied: role lacks doc.download"


def test_list_without_open_hides_text_in_search(client):
    assert client.patch("/api/roles/clerk", json={"approvals": []}).status_code == 200  # see test_approvals.py
    clerk = person(client, "kunal", "clerk")
    person(client, "meera", "employee", emp="MEERA")
    up = client.post("/api/documents", headers=clerk, data={"owner_employee_id": "MEERA"},
                     files={"file": ("appraisal.txt", b"Appraisal 2026 rating exceeds expectations", "text/plain")})
    assert up.status_code == 200, up.text
    hits = client.get("/api/search", params={"q": "appraisal"}, headers=clerk).json()["results"]
    assert hits and all(h["snippet_html"] == "" for h in hits)
    assert client.get(f"/api/documents/{up.json()['id']}/view", headers=clerk).status_code == 403


def test_scope_rules_and_no_self_escalation(client):
    # Company-wide powers need the all-departments scope; own-scope roles only read.
    r = client.post("/api/roles", json={"name": "auditor", "search_scope": "dept", "permissions": ["audit.read"]})
    assert r.status_code == 422 and "whole company" in r.json()["detail"]
    r = client.post("/api/roles", json={"name": "intern", "search_scope": "own", "permissions": ["doc.read", "doc.upload"]})
    assert r.status_code == 422
    # HOD (people.manage, no roles.manage) cannot touch the ladder; HR cannot give out HR or above.
    hod = person(client, "hod1", "hod")
    assert client.patch("/api/roles/employee", headers=hod, json={"permissions": []}).status_code == 403
    # A roles.manage holder cannot grant what they lack.
    client.post("/api/roles", json={"name": "ladder-keeper", "label": "Ladder keeper", "search_scope": "all",
                                    "permissions": ["doc.read", "roles.manage", "people.manage"], "below": "director"})
    keeper = person(client, "lk", "ladder-keeper")
    r = client.patch("/api/roles/hr", headers=keeper, json={"permissions": ["doc.read", "doc.delete"]})
    assert r.status_code == 403 and "do not hold" in r.json()["detail"]
    assert "doc.delete" in last(client, "denied")["detail"]
    assert client.patch("/api/roles/director", headers=keeper, json={"label": "Boss"}).status_code == 403  # above


def test_ladder_order_create_below_and_delete(client):
    r = client.post("/api/roles", json={"name": "senior-hr", "label": "Senior HR", "search_scope": "dept",
                                        "permissions": ["doc.read", "doc.view"], "below": "hod"})
    assert r.status_code == 201
    names = [x["name"] for x in client.get("/api/roles").json()]
    assert names == ["employee", "clerk", "hr", "senior-hr", "hod", "director"]
    r = client.post("/api/roles/order", json={"names": ["employee", "clerk", "senior-hr", "hr", "hod", "director"]})
    assert r.status_code == 200 and last(client, "role_order")["detail"].startswith("employee < clerk < senior-hr")
    bad = client.post("/api/roles/order", json={"names": ["employee", "clerk", "senior-hr", "hr", "director", "hod"]})
    assert bad.status_code == 403  # nothing may move above your own role
    person(client, "x1", "senior-hr")
    assert client.delete("/api/roles/senior-hr").status_code == 409  # still in use
    assert client.delete("/api/roles/director").status_code == 403  # your own role
    assert client.delete("/api/roles/clerk").status_code == 204
    assert last(client, "role_delete")["detail"] == "clerk"


def test_company_cannot_lock_itself_out(client):
    r = client.patch("/api/roles/director", json={"permissions": ["doc.read"]})
    assert r.status_code == 409 and "must keep" in r.json()["detail"]
    assert "roles.manage" in json.dumps(client.get("/api/roles").json()[-1])


def test_upgrade_keeps_what_older_roles_could_do(tmp_path):
    """An install from before the ladder: doc.read meant view+download, admin.manage meant people+roles."""
    s = _settings(tmp_path)
    s.data_dir.mkdir(parents=True)
    con = sqlite3.connect(s.db_path)
    con.executescript("""
        CREATE TABLE roles (name TEXT PRIMARY KEY, search_scope TEXT NOT NULL, permissions TEXT NOT NULL);
        INSERT INTO roles VALUES ('employee','own','["doc.read"]'),
          ('hr','dept','["doc.read","doc.upload","doc.retype"]'),
          ('admin','all','["doc.read","doc.upload","doc.retype","audit.read","doc.delete","admin.manage"]');""")
    con.close()
    c = TestClient(create_app(s))
    con = sqlite3.connect(s.db_path)
    rows = {n: (rank, set(json.loads(p))) for n, rank, p in con.execute("SELECT name, rank, permissions FROM roles")}
    assert set(rows) == {"employee", "hr", "admin"}  # template roles are not pushed into an existing ladder
    assert rows["employee"] == (10, {"doc.read", "doc.view", "doc.download"})
    assert rows["hr"][1] == {"doc.read", "doc.view", "doc.download", "doc.upload", "doc.retype", "upload.request"}
    assert {"people.manage", "roles.manage", "audit.export"} <= rows["admin"][1] and rows["admin"][0] == 100
    assert c.get("/api/health").status_code == 200
