"""Guide progress (KAVACH_FEATURES=guide): server-ticked checklist, vault health, milestones, streak."""
from __future__ import annotations

from datetime import date

import pytest
from fastapi.testclient import TestClient

from kavach.config import Settings
from kavach.crypto import write_master_secret
from kavach.main import create_app
from kavach.progress import _longest_run

ADMIN_PW = "correct horse battery"


def _client(tmp_path, features):
    key = tmp_path / "secrets" / "master_key"
    write_master_secret(key)
    s = Settings(data_dir=tmp_path / "data", master_key_file=key, features=frozenset(features), ollama_url="",
                 ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=False,
                 setup_code="test-setup-code-1234")
    return TestClient(create_app(s))


def _setup(client):
    r = client.post("/api/setup", json={"company": "Orion BPO Services (fictional)", "name": "Asha Rao",
                                        "username": "asha", "password": ADMIN_PW, "employee_id": "E001",
                                        "department": "HR", "setup_code": "test-setup-code-1234"})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['token']}"}


@pytest.fixture()
def client(tmp_path):
    return _client(tmp_path, {"guide", "access_view"})


def test_off_by_default(tmp_path):
    c = _client(tmp_path, set())
    h = _setup(c)
    assert c.get("/api/config").json()["features"]["guide"] is False
    assert c.get("/api/me/progress", headers=h).status_code == 404
    c.get("/api/audit/verify?record=true", headers=h)
    assert c.get("/api/audit?action=verify", headers=h).json()["total"] == 0  # no extra audit entries when off


def test_admin_checklist_ticks_from_the_server(client):
    h = _setup(client)
    p = client.get("/api/me/progress", headers=h).json()
    tasks = {t["id"]: t["done"] for t in p["tasks"]}
    assert tasks == {"company": True, "hr": False, "employees": False, "upload": False, "verify": False, "seal": False}
    assert p["done"] == 1 and p["total"] == 6
    assert client.get("/api/audit/verify", headers=h).json()["ok"] is True  # background check: not counted
    assert client.get("/api/audit?action=verify", headers=h).json()["total"] == 0
    assert client.get("/api/audit/verify?record=true", headers=h).json()["ok"] is True
    client.get("/api/audit/verify?record=true", headers=h)  # second verify the same day adds nothing
    assert client.get("/api/audit?action=verify", headers=h).json()["total"] == 1
    assert client.post("/api/audit/seal", headers=h).status_code == 200
    p = client.get("/api/me/progress", headers=h).json()
    done = {t["id"] for t in p["tasks"] if t["done"]}
    assert {"verify", "seal"} <= done
    assert p["streak"]["current"] == 1 and p["streak"]["days"][-1]["on"] is True
    checks = {c["id"]: c["ok"] for c in p["health"]["checks"]}
    assert checks["verify"] and checks["seal"] and not checks["proofs"]
    assert 0 < p["health"]["score"] < 100
    assert {m["id"]: m["done"] for m in p["milestones"]}["sealed"] is True


def test_employee_gets_their_own_tasks_and_no_health(client):
    h = _setup(client)
    client.post("/api/employees", json={"employee_id": "E100", "name": "Riya S", "department": "Ops"}, headers=h)
    client.post("/api/users", headers=h, json={"username": "riya", "name": "Riya S", "role": "employee",
                                               "department": "Ops", "employee_id": "E100",
                                               "temporary_password": "temporary-pass-1"})
    tok = client.post("/api/auth/login", json={"username": "riya", "password": "temporary-pass-1"}).json()["token"]
    he = {"Authorization": f"Bearer {tok}"}
    r = client.post("/api/me/password", headers=he, json={"current_password": "temporary-pass-1",
                                                        "new_password": "fresh-secret-pass-2"})
    assert r.status_code == 200, r.text
    tok = client.post("/api/auth/login", json={"username": "riya", "password": "fresh-secret-pass-2"}).json()["token"]
    he = {"Authorization": f"Bearer {tok}"}
    assert client.get("/api/my-access", headers=he).status_code == 200
    p = client.get("/api/me/progress", headers=he).json()
    assert [t["id"] for t in p["tasks"]] == ["password", "view", "access", "download"]
    tasks = {t["id"]: t["done"] for t in p["tasks"]}
    assert tasks["password"] and tasks["access"] and not tasks["view"]
    assert p["health"] is None and p["streak"] is None
    admin = client.get("/api/me/progress", headers=h).json()
    assert {t["id"]: t["done"] for t in admin["tasks"]}["employees"] is True


def test_longest_run():
    d = date(2026, 12, 1)
    assert _longest_run(set()) == 0
    assert _longest_run({d, date(2026, 12, 2), date(2026, 12, 3), date(2026, 12, 5)}) == 3
