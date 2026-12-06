"""Recovery Kit: the setup owner gets the master key once; nobody else, never again after it is confirmed."""
from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone

import pytest
from fastapi.testclient import TestClient

from kavach.config import Settings
from kavach.crypto import read_master_secret, write_master_secret
from kavach.main import create_app

PW = "correct horse battery"


@pytest.fixture()
def env(tmp_path):
    key = tmp_path / "secrets" / "master_key"
    write_master_secret(key)
    s = Settings(data_dir=tmp_path / "data", master_key_file=key, features=frozenset(), ollama_url="",
                 ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=False)
    app = create_app(s)
    client = TestClient(app)
    r = client.post("/api/setup", json={"company": "Acme Pvt Ltd", "name": "Asha Rao", "username": "asha",
                                        "password": PW, "employee_id": "E001", "department": "HR"})
    assert r.status_code == 200, r.text
    assert r.json()["user"]["recovery_kit_pending"] is True
    return client, app, {"Authorization": f"Bearer {r.json()['token']}"}, read_master_secret(key).hex()


def test_owner_gets_kit_then_it_is_gone_after_confirm(env):
    client, _, h, key_hex = env
    r = client.get("/api/me/recovery-kit", headers=h)
    assert r.status_code == 200 and r.headers["cache-control"] == "no-store"
    kit = r.json()
    assert kit["recovery_key"].replace("-", "") == key_hex and kit["company"] == "Acme Pvt Ltd"
    assert client.get("/api/me/recovery-kit", headers=h).status_code == 200  # a failed download can be retried
    assert client.post("/api/me/recovery-kit/confirm", json={"last4": "zzzz"}, headers=h).status_code == 422
    assert client.post("/api/me/recovery-kit/confirm", json={"last4": key_hex[-4:]}, headers=h).status_code == 204
    assert client.get("/api/me", headers=h).json()["recovery_kit_pending"] is False
    assert client.get("/api/me/recovery-kit", headers=h).status_code == 410
    actions = [e["action"] for e in client.get("/api/audit", headers=h).json()["entries"]]
    assert "recovery_kit_shown" in actions and "recovery_kit_saved" in actions
    assert key_hex not in json.dumps(client.get("/api/audit", headers=h).json())  # the key never lands in the log


def test_other_admin_never_sees_the_kit(env):
    client, _, h, _ = env
    assert client.post("/api/employees", json={"employee_id": "E2", "name": "Ravi K", "department": "IT"},
                       headers=h).status_code == 201
    assert client.post("/api/users", headers=h, json={"username": "ravi", "name": "Ravi K", "role": "admin",
                                                      "department": "IT", "employee_id": "E2",
                                                      "temporary_password": "temporary-pass-1"}).status_code == 201
    t = client.post("/api/auth/login", json={"username": "ravi", "password": "temporary-pass-1"}).json()["token"]
    rh = {"Authorization": f"Bearer {t}"}
    ch = client.post("/api/me/password", headers=rh, json={"current_password": "temporary-pass-1",
                                                           "new_password": "my-own-secret-9"}).json()
    rh = {"Authorization": f"Bearer {ch['token']}"}
    assert client.get("/api/me", headers=rh).json()["recovery_kit_pending"] is False
    assert client.get("/api/me/recovery-kit", headers=rh).status_code == 410


def test_offer_expires(env):
    client, app, h, _ = env
    past = (datetime.now(timezone.utc) - timedelta(minutes=1)).isoformat(timespec="seconds")
    with app.state.db.tx() as c:
        c.execute("UPDATE app_settings SET value = ? WHERE key = 'recovery_kit'",
                  (json.dumps({"owner": "asha", "until": past}),))
    assert client.get("/api/me/recovery-kit", headers=h).status_code == 410
    assert client.get("/api/me", headers=h).json()["recovery_kit_pending"] is False
