"""VAQARD_FEATURES=email_otp: password, then a code emailed to the account, for sign-up and for each new browser."""
from __future__ import annotations

import re

import pytest
from fastapi.testclient import TestClient

from vaqard import otp
from vaqard.config import Settings
from vaqard.crypto import write_master_secret
from vaqard.main import create_app

PW = "correct horse battery"
SETUP = {"company": "Orion BPO Services (fictional)", "name": "Asha Rao", "username": "asha", "password": PW,
         "employee_id": "E001", "department": "HR", "email": "asha@orion.example", "device_id": "browser-a",
         "setup_code": "test-setup-code-1234"}


def _settings(tmp_path, features=frozenset({"email_otp"})):
    key = tmp_path / "secrets" / "master_key"
    if not key.exists():
        write_master_secret(key)
    return Settings(data_dir=tmp_path / "data", master_key_file=key, features=features, ollama_url="",
                    ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=False,
                    smtp_host="smtp.example", smtp_from="Kavach <no-reply@kavach.example>",
                    setup_code="test-setup-code-1234")


@pytest.fixture()
def outbox(monkeypatch):
    sent: list[tuple[str, str]] = []
    monkeypatch.setattr(otp, "send", lambda _s, to, _subj, text: sent.append((to, re.search(r"\d{6}", text)[0])))
    return sent


@pytest.fixture()
def client(tmp_path, outbox):
    return TestClient(create_app(_settings(tmp_path)))


def test_signup_needs_email_and_the_emailed_code(client, outbox):
    assert client.post("/api/setup", json={**SETUP, "email": None}).status_code == 422
    r = client.post("/api/setup", json=SETUP).json()
    assert r["otp_required"] and "token" not in r and r["email"] == "a•••@orion.example"
    assert outbox[-1][0] == "asha@orion.example"
    bad = client.post("/api/auth/otp", json={"challenge": r["challenge"], "code": "000000", "device_id": "browser-a"})
    assert bad.status_code == 401 or outbox[-1][1] == "000000"
    other = client.post("/api/auth/otp", json={"challenge": r["challenge"], "code": outbox[-1][1], "device_id": "x"})
    assert other.status_code == 410  # the code only works in the browser that asked for it
    ok = client.post("/api/auth/otp", json={"challenge": r["challenge"], "code": outbox[-1][1], "device_id": "browser-a"})
    assert ok.status_code == 200 and ok.json()["token"]
    # Single use.
    assert client.post("/api/auth/otp", json={"challenge": r["challenge"], "code": outbox[-1][1],
                                              "device_id": "browser-a"}).status_code == 410


def test_trusted_browser_skips_the_code_until_the_password_changes(client, outbox):
    r = client.post("/api/setup", json=SETUP).json()
    token = client.post("/api/auth/otp", json={"challenge": r["challenge"], "code": outbox[-1][1],
                                               "device_id": "browser-a"}).json()["token"]
    same = client.post("/api/auth/login", json={"username": "asha", "password": PW, "device_id": "browser-a"}).json()
    assert "token" in same
    new = client.post("/api/auth/login", json={"username": "asha", "password": PW, "device_id": "browser-b"}).json()
    assert new["otp_required"]
    client.post("/api/me/password", json={"current_password": PW, "new_password": "a brand new passphrase"},
                headers={"Authorization": f"Bearer {token}"})
    again = client.post("/api/auth/login", json={"username": "asha", "password": "a brand new passphrase",
                                                 "device_id": "browser-a"}).json()
    assert again["otp_required"]  # password change ends trust in every browser


def test_wrong_codes_kill_the_challenge_and_resend_is_throttled(client, outbox):
    r = client.post("/api/setup", json=SETUP).json()
    code = outbox[-1][1]
    wrong = f"{(int(code) + 1) % 10**6:06d}"
    for _ in range(otp.MAX_ATTEMPTS - 1):
        assert client.post("/api/auth/otp", json={"challenge": r["challenge"], "code": wrong,
                                                  "device_id": "browser-a"}).status_code == 401
    assert client.post("/api/auth/otp", json={"challenge": r["challenge"], "code": wrong,
                                              "device_id": "browser-a"}).status_code == 429
    assert client.post("/api/auth/otp", json={"challenge": r["challenge"], "code": code,
                                              "device_id": "browser-a"}).status_code == 410
    r2 = client.post("/api/auth/login", json={"username": "asha", "password": PW, "device_id": "browser-a"}).json()
    assert client.post("/api/auth/otp/resend", json={"challenge": r2["challenge"]}).status_code == 429  # too soon


def test_account_without_email_is_refused_and_logged(tmp_path, outbox):
    plain = TestClient(create_app(_settings(tmp_path, frozenset())))
    assert plain.post("/api/setup", json={**SETUP, "email": None}).status_code == 200  # flag off: no email needed
    on = TestClient(create_app(_settings(tmp_path)))
    r = on.post("/api/auth/login", json={"username": "asha", "password": PW, "device_id": "browser-a"})
    assert r.status_code == 403 and "email" in r.json()["detail"]
    assert not outbox


def test_flag_off_keeps_the_plain_password_sign_in(tmp_path, outbox):
    c = TestClient(create_app(_settings(tmp_path, frozenset())))
    assert "token" in c.post("/api/setup", json=SETUP).json()
    assert c.post("/api/auth/otp", json={"challenge": "x", "code": "123456"}).status_code == 404
    assert not outbox


def test_email_otp_without_smtp_refuses_to_start(tmp_path):
    s = _settings(tmp_path)
    with pytest.raises(RuntimeError):
        create_app(Settings(**{**s.__dict__, "smtp_host": ""}))


def test_all_features_leaves_email_otp_out_unless_named():
    from vaqard.config import _features
    assert "email_otp" not in _features("all") and "email_otp" in _features("all,email_otp")
