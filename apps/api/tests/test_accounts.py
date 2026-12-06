"""Production accounts: first-run setup, people admin, temporary passwords, lockout, session revocation."""
from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from vaqard.config import Settings
from vaqard.crypto import write_master_secret
from vaqard.main import create_app

ADMIN_PW = "correct horse battery"


@pytest.fixture()
def client(tmp_path):
    key = tmp_path / "secrets" / "master_key"
    write_master_secret(key)
    s = Settings(data_dir=tmp_path / "data", master_key_file=key, features=frozenset(), ollama_url="",
                 ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=False,
                 setup_code="test-setup-code-1234")
    return TestClient(create_app(s))


def setup(client):
    r = client.post("/api/setup", json={"company": "Acme Pvt Ltd", "name": "Asha Rao", "username": "asha",
                                        "password": ADMIN_PW, "employee_id": "E001", "department": "HR",
                                        "setup_code": "test-setup-code-1234"})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['token']}"}


def login(client, username, password):
    return client.post("/api/auth/login", json={"username": username, "password": password})


def test_fresh_install_has_no_users_and_no_demo(client):
    cfg = client.get("/api/config").json()
    assert cfg["setup_needed"] is True and cfg["demo"] is None and cfg["company"] == ""
    assert login(client, "admin", "kavach123").status_code == 401  # no default accounts in production


def test_setup_once_then_refused(client):
    assert client.post("/api/setup", json={"company": "Acme", "name": "A B", "username": "a1", "password": "short",
                                           "employee_id": "E1", "department": "HR",
                                           "setup_code": "test-setup-code-1234"}).status_code == 422
    setup(client)
    cfg = client.get("/api/config").json()
    assert cfg["setup_needed"] is False and cfg["company"] == "Acme Pvt Ltd"
    again = client.post("/api/setup", json={"company": "Evil", "name": "X Y", "username": "evil", "password": ADMIN_PW,
                                            "employee_id": "E9", "department": "IT"})
    assert again.status_code == 409


def test_admin_adds_people_and_temporary_password_must_change(client):
    h = setup(client)
    assert client.post("/api/employees", json={"employee_id": "E100", "name": "Riya S", "department": "Ops"},
                       headers=h).status_code == 201
    r = client.post("/api/users", headers=h, json={"username": "riya", "name": "Riya S", "role": "employee",
                                                   "department": "Ops", "employee_id": "E100",
                                                   "temporary_password": "temporary-pass-1"})
    assert r.status_code == 201 and r.json()["must_change_password"] is True
    assert client.post("/api/users", headers=h, json={"username": "riya", "name": "Dup", "role": "employee",
                                                      "department": "Ops", "temporary_password": "another-pass-1"}
                       ).status_code == 409
    t = login(client, "riya", "temporary-pass-1").json()["token"]
    rh = {"Authorization": f"Bearer {t}"}
    assert client.get("/api/documents", headers=rh).status_code == 403  # blocked until the password is changed
    ch = client.post("/api/me/password", headers=rh, json={"current_password": "temporary-pass-1",
                                                           "new_password": "my-own-secret-9"})
    assert ch.status_code == 200 and ch.json()["user"]["must_change_password"] is False
    assert client.get("/api/me", headers=rh).status_code == 401  # old token ended by the change
    nh = {"Authorization": f"Bearer {ch.json()['token']}"}
    assert client.get("/api/documents", headers=nh).status_code == 200


def test_lockout_after_five_failures_and_admin_reset_unlocks(client):
    h = setup(client)
    client.post("/api/users", headers=h, json={"username": "kunal", "name": "Kunal D", "role": "hr",
                                               "department": "HR", "temporary_password": "temp-pass-K-2026"})
    codes = [login(client, "kunal", "wrong-password").status_code for _ in range(5)]
    assert codes == [401, 401, 401, 401, 429]
    assert login(client, "kunal", "temp-pass-K-2026").status_code == 429  # right password still refused while locked
    assert client.post("/api/users/kunal/reset-password", headers=h,
                       json={"temporary_password": "fresh-temp-pass"}).status_code == 200
    assert login(client, "kunal", "fresh-temp-pass").status_code == 200


def test_deactivate_ends_sessions_and_last_admin_is_protected(client):
    h = setup(client)
    client.post("/api/users", headers=h, json={"username": "meera", "name": "Meera I", "role": "hr",
                                               "department": "HR", "temporary_password": "temp-pass-M-2026"})
    mh = {"Authorization": f"Bearer {login(client, 'meera', 'temp-pass-M-2026').json()['token']}"}
    assert client.patch("/api/users/meera", headers=h, json={"active": False}).status_code == 200
    assert client.get("/api/me", headers=mh).status_code == 401
    assert login(client, "meera", "temp-pass-M-2026").status_code == 401
    assert client.patch("/api/users/asha", headers=h, json={"role": "hr"}).status_code == 403  # own role: someone above
    assert client.patch("/api/users/asha", headers=h, json={"active": False}).status_code == 409


def test_sign_out_everywhere(client):
    h = setup(client)
    assert client.post("/api/me/sign-out-everywhere", headers=h).status_code == 204
    assert client.get("/api/me", headers=h).status_code == 401


def test_employee_transfer_moves_documents_scope(client):
    h = setup(client)
    client.post("/api/employees", json={"employee_id": "E200", "name": "Arjun M", "department": "Finance"}, headers=h)
    up = client.post("/api/documents", headers=h, data={"owner_employee_id": "E200"},
                     files={"file": ("note.txt", b"Payslip for October. Net pay 50000.", "text/plain")})
    assert up.status_code == 200, up.text
    assert client.patch("/api/employees/E200", headers=h, json={"department": "Operations"}).status_code == 200
    doc = next(d for d in client.get("/api/documents", headers=h).json() if d["id"] == up.json()["id"])
    assert doc["department"] == "Operations"


def test_hr_manages_only_lower_levels_in_their_department(client):
    h = setup(client)
    client.post("/api/users", headers=h, json={"username": "hr1", "name": "Hr One", "role": "hr",
                                               "department": "HR", "temporary_password": "temp-pass-H-2026"})
    t = login(client, "hr1", "temp-pass-H-2026").json()["token"]
    hh = {"Authorization": f"Bearer {t}"}
    t = client.post("/api/me/password", headers=hh, json={"current_password": "temp-pass-H-2026",
                                                          "new_password": "real-pass-H-2026"}).json()["token"]
    hh = {"Authorization": f"Bearer {t}"}
    assert [u["username"] for u in client.get("/api/users", headers=hh).json()] == ["asha", "hr1"]  # HR dept only
    assert client.post("/api/employees", headers=hh,
                       json={"employee_id": "E9", "name": "X Y", "department": "Finance"}).status_code == 403
    assert client.post("/api/employees", headers=hh,
                       json={"employee_id": "E9", "name": "X Y", "department": "HR"}).status_code == 201
    new = {"username": "x.y", "name": "X Y", "department": "HR", "employee_id": "E9", "temporary_password": "temp-pass-X-2026"}
    assert client.post("/api/users", headers=hh, json={**new, "role": "hr"}).status_code == 403  # own level
    assert client.post("/api/users", headers=hh, json={**new, "role": "employee"}).status_code == 201
    assert client.post("/api/users/asha/reset-password", headers=hh,
                       json={"temporary_password": "temp-pass-Z-2026"}).status_code == 403  # above HR
    assert [r["name"] for r in client.get("/api/role-names", headers=hh).json()] == ["employee", "clerk"]


def test_setup_code_guards_a_public_fresh_install(tmp_path):
    key = tmp_path / "secrets" / "master_key"
    write_master_secret(key)
    s = Settings(data_dir=tmp_path / "data", master_key_file=key, features=frozenset(), ollama_url="",
                 ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=False,
                 setup_code="orion-7731-setup")
    c = TestClient(create_app(s))
    assert c.get("/api/config").json()["setup_code_required"] is True
    body = {"company": "Acme Pvt Ltd", "name": "Asha Rao", "username": "asha", "password": ADMIN_PW,
            "employee_id": "E001", "department": "HR"}
    assert c.post("/api/setup", json=body).status_code == 403
    assert c.post("/api/setup", json={**body, "setup_code": "guess"}).status_code == 403
    assert c.post("/api/setup", json={**body, "setup_code": "orion-7731-setup"}).status_code == 200
