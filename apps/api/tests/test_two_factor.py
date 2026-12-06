"""Two-factor sign-in with an authenticator app (totp.py) and the page Content-Security-Policy."""
from __future__ import annotations

import time

from fastapi.testclient import TestClient

from kavach import totp
from kavach.config import Settings
from kavach.crypto import write_master_secret
from kavach.main import create_app

PW = "Correct-Horse-42"
CODE = "orion-provisioned-7731"
SETUP = {"company": "Orion BPO Services (fictional)", "name": "Asha Rao", "username": "asha", "password": PW,
         "employee_id": "E001", "department": "HR", "setup_code": CODE}


def _client(tmp_path, **kw):
    key = tmp_path / "secrets" / "master_key"
    write_master_secret(key)
    s = Settings(data_dir=tmp_path / "data", master_key_file=key, features=frozenset(), ollama_url="",
                 ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=False,
                 setup_code=CODE, admin_2fa=True, **kw)
    return TestClient(create_app(s))


def _h(token):
    return {"Authorization": f"Bearer {token}"}


def _enrol(c, h):
    start = c.post("/api/me/2fa/start", headers=h).json()
    assert start["qr"].startswith("data:image/svg+xml;base64,") and start["uri"].startswith("otpauth://totp/")
    secret = start["secret"].replace(" ", "")
    return secret, c.post("/api/me/2fa/enable", json={"code": totp.code_at(secret, int(time.time() // 30))},
                          headers=h).json()


def test_rfc6238_reference_vector():
    secret = "GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ"  # RFC 6238 test key "12345678901234567890"
    assert totp.code_at(secret, 59 // 30) == "287082" and totp.code_at(secret, 1111111109 // 30) == "081804"


def test_admin_must_enrol_before_anything_else(tmp_path):
    c = _client(tmp_path)
    h = _h(c.post("/api/setup", json=SETUP).json()["token"])
    me = c.get("/api/me", headers=h).json()
    assert me["totp_required"] is True and me["totp_enabled"] is False
    r = c.get("/api/documents", headers=h)
    assert r.status_code == 403 and "two-factor" in r.json()["detail"]
    secret, done = _enrol(c, h)
    assert len(done["backup_codes"]) == 10 and done["user"]["totp_enabled"]
    assert c.get("/api/documents", headers=h).status_code == 401  # older sessions ended at enrolment
    assert c.get("/api/documents", headers=_h(done["token"])).status_code == 200


def test_sign_in_needs_the_app_code_once_and_backup_codes_work_once(tmp_path):
    c = _client(tmp_path)
    secret, done = _enrol(c, _h(c.post("/api/setup", json=SETUP).json()["token"]))
    step = c.post("/api/auth/login", json={"username": "asha", "password": PW}).json()
    assert step["totp_required"] and "token" not in step
    assert c.get("/api/me", headers=_h(step["challenge"])).status_code == 401  # a challenge is never a session
    assert c.post("/api/auth/totp", json={"challenge": step["challenge"], "code": "000000"}).status_code == 401
    good = totp.code_at(secret, int(time.time() // 30) + 1)  # next step: newer than the one used at enrolment
    ok = c.post("/api/auth/totp", json={"challenge": step["challenge"], "code": good})
    assert ok.status_code == 200 and ok.json()["token"]
    step = c.post("/api/auth/login", json={"username": "asha", "password": PW}).json()
    assert c.post("/api/auth/totp", json={"challenge": step["challenge"], "code": good}).status_code == 401  # replay
    backup = done["backup_codes"][0]
    assert c.post("/api/auth/totp", json={"challenge": step["challenge"], "code": backup.upper()}).status_code == 200
    step = c.post("/api/auth/login", json={"username": "asha", "password": PW}).json()
    assert c.post("/api/auth/totp", json={"challenge": step["challenge"], "code": backup}).status_code == 401
    rows = c.get("/api/audit", params={"action": "login"}, headers=_h(ok.json()["token"])).json()["entries"]
    assert "backup code used, 9 left" in rows[0]["detail"]


def test_secret_is_stored_sealed_and_admins_cannot_turn_it_off(tmp_path):
    c = _client(tmp_path)
    secret, done = _enrol(c, _h(c.post("/api/setup", json=SETUP).json()["token"]))
    stored = c.app.state.db.one("SELECT totp_secret, totp_backup FROM users WHERE username = 'asha'")
    assert secret not in stored["totp_secret"] and done["backup_codes"][0] not in stored["totp_backup"]
    r = c.post("/api/me/2fa/disable", json={"password": PW, "code": "123456"}, headers=_h(done["token"]))
    assert r.status_code == 409


def test_another_admin_resets_a_lost_phone(tmp_path):
    c = _client(tmp_path)
    _, done = _enrol(c, _h(c.post("/api/setup", json=SETUP).json()["token"]))
    h = _h(done["token"])
    assert c.post("/api/users/asha/reset-2fa", headers=h).status_code == 409  # not by yourself
    c.post("/api/employees", json={"employee_id": "RAVI", "name": "Ravi Shah", "department": "HR"}, headers=h)
    r = c.post("/api/users", json={"username": "ravi", "name": "Ravi Shah", "role": "hr", "department": "HR",
                                   "employee_id": "RAVI", "temporary_password": "Temp-pass-991"}, headers=h)
    assert r.status_code == 201, r.text
    r = c.post("/api/users/ravi/reset-2fa", headers=h)
    assert r.status_code == 200 and r.json()["totp_enabled"] is False
    assert any(e["action"] == "2fa_reset" for e in c.get("/api/audit", headers=h).json()["entries"])


def test_employees_are_not_forced_and_can_opt_in(tmp_path):
    c = _client(tmp_path)
    _, done = _enrol(c, _h(c.post("/api/setup", json=SETUP).json()["token"]))
    h = _h(done["token"])
    c.post("/api/employees", json={"employee_id": "E002", "name": "Ravi Shah", "department": "HR"}, headers=h)
    c.post("/api/users", json={"username": "ravi", "name": "Ravi Shah", "role": "employee", "department": "HR",
                               "employee_id": "E002", "temporary_password": "Temp-pass-991"}, headers=h)
    tok = c.post("/api/auth/login", json={"username": "ravi", "password": "Temp-pass-991"}).json()["token"]
    tok = c.post("/api/me/password", json={"current_password": "Temp-pass-991", "new_password": "Fresh-pass-2026x"},
                 headers=_h(tok)).json()["token"]
    assert c.get("/api/me", headers=_h(tok)).json()["totp_required"] is False
    assert c.get("/api/documents", headers=_h(tok)).status_code == 200
    secret, on = _enrol(c, _h(tok))
    later = totp.code_at(secret, int(time.time() // 30) + 1)
    off = c.post("/api/me/2fa/disable", json={"password": "Fresh-pass-2026x", "code": later}, headers=_h(on["token"]))
    assert off.status_code == 200 and off.json()["user"]["totp_enabled"] is False


def test_off_switch_keeps_the_old_flow(tmp_path):
    key = tmp_path / "secrets" / "master_key"
    write_master_secret(key)
    s = Settings(data_dir=tmp_path / "data", master_key_file=key, features=frozenset(), ollama_url="",
                 ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=False,
                 setup_code=CODE, admin_2fa=False)
    c = TestClient(create_app(s))
    h = _h(c.post("/api/setup", json=SETUP).json()["token"])
    assert c.get("/api/documents", headers=h).status_code == 200


def test_html_pages_get_a_strict_content_security_policy(tmp_path):
    dist = tmp_path / "dist"
    (dist / "assets").mkdir(parents=True)
    (dist / "index.html").write_text("<!doctype html><div id=root></div>")
    key = tmp_path / "secrets" / "master_key"
    write_master_secret(key)
    s = Settings(data_dir=tmp_path / "data", master_key_file=key, features=frozenset(), ollama_url="",
                 ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=dist, seed_demo=False)
    c = TestClient(create_app(s))
    csp = c.get("/").headers["content-security-policy"]
    assert "script-src 'self'" in csp and "object-src 'none'" in csp and "'unsafe-eval'" not in csp
    assert "frame-ancestors 'self'" in csp and "connect-src 'self'" in csp
    assert "content-security-policy" not in c.get("/api/health").headers  # JSON, not a page
