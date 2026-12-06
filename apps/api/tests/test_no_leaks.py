"""No passwords, IDs or personal data where they do not belong: config, audit details, access logs, CLI output."""
from __future__ import annotations

import logging

from fastapi.testclient import TestClient
from test_proofs import _settings

from vaqard.logfilter import NoQueryStrings
from vaqard.main import create_app

AADHAAR = "2345 6789 0124"  # Verhoeff-valid, fictional


def _demo(tmp_path):
    return TestClient(create_app(_settings(tmp_path)))


def _audit(c, h, action):
    return [e["detail"] or "" for e in c.get("/api/audit", params={"action": action}, headers=h).json()["entries"]]


def test_demo_password_never_reaches_the_browser(tmp_path):
    c = _demo(tmp_path)
    assert "kavach123" not in c.get("/api/config").text
    r = c.post("/api/auth/demo", json={"username": "hr.ops"})
    assert r.status_code == 200 and r.json()["user"]["username"] == "hr.ops"
    assert c.post("/api/auth/demo", json={"username": "nobody"}).status_code == 404


def test_demo_sign_in_is_off_outside_demo_mode(tmp_path):
    s = _settings(tmp_path)
    c = TestClient(create_app(s.__class__(**{**s.__dict__, "seed_demo": False})))
    assert c.post("/api/auth/demo", json={"username": "admin"}).status_code == 404


def test_audit_details_mask_typed_secrets_ids_and_emails(tmp_path):
    c = _demo(tmp_path)
    c.post("/api/auth/login", json={"username": "MySecretPass!9", "password": "x"})
    h = {"Authorization": "Bearer " + c.post("/api/auth/demo", json={"username": "admin"}).json()["token"]}
    failed = c.get("/api/audit", params={"action": "login_failed"}, headers=h).json()["entries"]
    assert failed[0]["username"] == "m•••• (14 chars)" and "ysecretpass" not in str(failed).lower()
    c.get("/api/search", params={"q": AADHAAR}, headers=h)
    assert any("XXXX XXXX 0124" in d for d in _audit(c, h, "search"))
    assert not any("2345" in d for d in _audit(c, h, "search"))
    c.patch("/api/users/hr.ops", json={"email": "vikram.hr@orion.example"}, headers=h)
    updates = _audit(c, h, "user_update")
    assert updates and "vikram.hr@" not in updates[0] and "@orion.example" in updates[0]


def test_validation_errors_do_not_echo_what_was_sent(tmp_path):
    c = _demo(tmp_path)
    r = c.post("/api/auth/login", json={"username": "hr.ops", "password": "S3cret-" * 50})
    assert r.status_code == 422 and "S3cret" not in r.text


def test_access_log_drops_query_strings():
    rec = logging.LogRecord("uvicorn.access", logging.INFO, "", 0, '%s - "%s %s HTTP/%s" %d',
                            ("1.2.3.4:5", "GET", f"/api/search?q={AADHAAR}", "1.1", 200), None)
    NoQueryStrings().filter(rec)
    assert rec.getMessage() == '1.2.3.4:5 - "GET /api/search HTTP/1.1" 200'
