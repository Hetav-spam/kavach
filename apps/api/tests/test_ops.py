"""Commercial features ported from Invaq (ops.py): each is off by default and does what docs/API.md says."""
from __future__ import annotations

import io
import re
import time
import zipfile

import pytest
from fastapi.testclient import TestClient

from vaqard import errors, mailer
from vaqard.config import ALL_FEATURES, Settings, _features
from vaqard.crypto import write_master_secret
from vaqard.experiments import two_proportion_p
from vaqard.main import create_app

OPS = frozenset({"analytics", "experiments", "contact_sales", "support", "email_invites", "error_reports",
                 "data_requests"})
MAIL = dict(smtp_host="smtp.example", smtp_from="Kavach <no-reply@kavach.example>", public_url="https://hr.example",
            support_email="support@harkeswanen.example", sales_email="sales@harkeswanen.example",
            sentry_dsn="https://key@glitchtip.example/1")


def _settings(tmp, features, **extra):
    key = tmp / "secrets" / "master_key"
    if not key.exists():
        write_master_secret(key)
    return Settings(data_dir=tmp / "data", master_key_file=key, features=features, ollama_url="",
                    ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=True, **extra)


@pytest.fixture()
def outbox(monkeypatch):
    sent: list[dict] = []
    monkeypatch.setattr(mailer, "deliver", lambda _s, msg: sent.append(
        {"to": msg["To"], "subject": msg["Subject"], "reply_to": msg["Reply-To"], "body": msg.get_content()}))
    return sent


@pytest.fixture()
def reports(monkeypatch):
    got: list[dict] = []
    monkeypatch.setattr(errors, "start", lambda _s: None)
    monkeypatch.setattr(errors, "capture", got.append)
    return got


@pytest.fixture()
def client(tmp_path, outbox, reports):
    return TestClient(create_app(_settings(tmp_path, OPS, **MAIL)))


def login(client, username, password="kavach123"):
    r = client.post("/api/auth/login", json={"username": username, "password": password})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['token']}"}


def set_email(client, username, email):
    assert client.patch(f"/api/users/{username}", headers=login(client, "admin"), json={"email": email}).status_code == 200


def audit(client, action):
    return client.get("/api/audit", params={"action": action, "limit": 5}, headers=login(client, "admin")).json()["entries"]


# ---- flags ----------------------------------------------------------------------------------------------------------
def test_all_off_by_default_and_routes_absent(tmp_path, reports):
    c = TestClient(create_app(_settings(tmp_path, frozenset())))
    h = login(c, "admin")
    assert all(c.get("/api/config").json()["features"][f] is False for f in OPS)
    for method, path in (("post", "/api/events"), ("get", "/api/analytics/summary"), ("post", "/api/x/event"),
                         ("post", "/api/sales/contact"), ("post", "/api/support"), ("post", "/api/auth/forgot"),
                         ("post", "/api/client-errors"), ("get", "/api/data-requests")):
        r = c.post(path, headers=h, json={}) if method == "post" else c.get(path, headers=h)
        assert r.status_code in (404, 405), path
    assert c.get("/api/health/ready").json()["ok"] is True  # readiness for uptime checks is always there


def test_all_leaves_out_flags_that_need_settings(tmp_path):
    on = _features("all")
    assert {"analytics", "experiments", "data_requests"} <= on
    assert not on & {"support", "contact_sales", "email_invites", "error_reports"}
    assert OPS <= set(ALL_FEATURES)
    with pytest.raises(RuntimeError, match="VAQARD_SUPPORT_EMAIL"):
        create_app(_settings(tmp_path, frozenset({"support"}), smtp_host="smtp.example", smtp_from="x@y.example"))
    with pytest.raises(RuntimeError, match="VAQARD_SENTRY_DSN"):
        create_app(_settings(tmp_path, frozenset({"error_reports"})))


# ---- analytics ------------------------------------------------------------------------------------------------------
def test_tracking_is_pseudonymous_validated_and_admin_only(client):
    riya = login(client, "emp.riya")
    events = [{"name": "view.documents", "screen": "documents"}, {"name": "click.upload", "screen": "documents"},
              {"name": "Riya Sharma searched salary", "screen": "x"}, {"name": "view.search", "screen": "../etc"}]
    assert client.post("/api/events", headers=riya, json={"events": events}).status_code == 204
    assert client.post("/api/events", json={"events": events[:1]}).status_code == 401
    assert client.post("/api/events", headers=riya, json={"events": events[:1] * 51}).status_code == 422
    assert client.get("/api/analytics/summary", headers=riya).status_code == 403
    s = client.get("/api/analytics/summary", headers=login(client, "admin")).json()
    assert s["events"] == 2 and s["people"] == 1  # the two invalid names were dropped
    assert s["top_actions"] == [{"name": "click.upload", "count": 1, "people": 1}]
    assert s["screens"][0]["screen"] == "documents" and s["roles"][0]["role"] == "employee"
    stored = client.app.state.db.all("SELECT actor, name FROM usage_events")
    assert all("riya" not in r["actor"] and len(r["actor"]) == 32 for r in stored)
    assert audit(client, "analytics_view")[0]["username"] == "admin"


# ---- experiments ----------------------------------------------------------------------------------------------------
def _exp(client, visitor, variant, kind, experiment="hero_cta"):
    return client.post("/api/x/event", json={"experiment": experiment, "variant": variant, "visitor": visitor,
                                             "kind": kind})


def test_experiment_counts_unique_visitors_and_needs_a_view_to_convert(client):
    for i in range(3):
        _exp(client, f"{i:032x}", "a", "view")
        _exp(client, f"{i:032x}", "a", "view")  # duplicate view: counted once
    _exp(client, f"{0:032x}", "a", "convert")
    _exp(client, f"{9:032x}", "b", "convert")  # never saw the page: ignored
    _exp(client, f"{1:032x}", "b", "convert")  # saw variant a, not b: ignored
    assert _exp(client, "not-hex", "a", "view").status_code == 204  # dropped quietly
    assert client.get("/api/experiments", headers=login(client, "emp.riya")).status_code == 403
    [r] = client.get("/api/experiments", headers=login(client, "admin")).json()
    assert r["experiment"] == "hero_cta" and r["winner"] is None
    assert r["variants"] == [{"variant": "a", "views": 3, "conversions": 1, "rate": 0.3333, "p_value": None}]


def test_significance_maths():
    assert two_proportion_p(10, 100, 10, 100) == pytest.approx(1.0)
    assert two_proportion_p(50, 1000, 90, 1000) < 0.01
    assert two_proportion_p(0, 0, 1, 10) is None


# ---- contact sales --------------------------------------------------------------------------------------------------
LEAD = {"name": "Meera Iyer", "email": "Meera@Acme.example", "company": "Acme Logistics", "employees": 400,
        "plan": "enterprise", "message": "Need a demo for 3 plants."}


def test_sales_lead_is_stored_and_emailed_to_sales_only(client, outbox):
    assert client.post("/api/sales/contact", json={**LEAD, "email": "nope"}).status_code == 422
    assert client.post("/api/sales/contact", json=LEAD).status_code == 204
    [mail] = outbox
    assert mail["to"] == "sales@harkeswanen.example" and mail["reply_to"] == "meera@acme.example"
    assert "Acme Logistics" in mail["subject"] and "Harkeswanen" in mail["body"]
    leads = client.get("/api/sales/leads", headers=login(client, "admin")).json()
    assert leads[0]["company"] == "Acme Logistics" and leads[0]["emailed"] == 1
    assert client.get("/api/sales/leads", headers=login(client, "hr.ops")).status_code == 403


def test_sales_lead_is_copied_signed_to_the_staff_console(tmp_path, outbox, monkeypatch):
    import hashlib
    import hmac
    import json

    from vaqard import sales
    sent = []

    class Ok:
        status_code = 200
    monkeypatch.setattr(sales.httpx, "post", lambda url, content, headers, timeout: sent.append(
        (url, content, headers)) or Ok())
    c = TestClient(create_app(_settings(tmp_path, OPS, **MAIL, leads_url="https://cp.example/hooks/lead",
                                        leads_secret="s3cret")))
    assert c.post("/api/sales/contact", json=LEAD).status_code == 204
    [(url, body, headers)] = sent
    lead = json.loads(body)
    assert url == "https://cp.example/hooks/lead" and lead["source_id"] == "hr.example#1"
    assert lead["email"] == "meera@acme.example" and lead["plan"] == "enterprise"
    assert headers["X-Vaqard-Signature"] == hmac.new(b"s3cret", body, hashlib.sha256).hexdigest()
    assert not sales.forward(_settings(tmp_path, OPS), lead)  # off unless both settings are set


def test_sales_bots_and_floods_are_stopped(client, outbox):
    assert client.post("/api/sales/contact", json={**LEAD, "website": "http://spam"}).status_code == 204
    assert client.post("/api/sales/contact", json={**LEAD, "started_at": time.time() * 1000}).status_code == 204
    assert outbox == [] and client.get("/api/sales/leads", headers=login(client, "admin")).json() == []
    codes = [client.post("/api/sales/contact", json=LEAD).status_code for _ in range(6)]
    assert codes == [204] * 5 + [429]


# ---- support --------------------------------------------------------------------------------------------------------
def test_support_ticket_masks_ids_and_mails_support_and_sender(client, outbox):
    set_email(client, "emp.riya", "riya@orion.example")
    body = {"kind": "bug", "subject": "Upload fails", "message": "My PAN ABCPE1234F upload says error 500.",
            "page": "upload", "client": "Firefox 140"}
    r = client.post("/api/support", headers=login(client, "emp.riya"), json=body)
    assert r.status_code == 201 and re.fullmatch(r"VQ-[0-9A-F]{6}", r.json()["ref"]) and r.json()["emailed"]
    to_support, to_sender = outbox
    assert to_support["to"] == "support@harkeswanen.example" and to_support["reply_to"] == "riya@orion.example"
    assert "ABCPE1234F" not in to_support["body"] and "XXXXXX234F" in to_support["body"]
    assert to_sender["to"] == "riya@orion.example" and r.json()["ref"] in to_sender["subject"]
    tickets = client.get("/api/support/tickets", headers=login(client, "admin")).json()
    assert tickets[0]["ref"] == r.json()["ref"] and "message" not in tickets[0]
    assert audit(client, "support_ticket")[0]["detail"] == f"{r.json()['ref']} bug"
    assert client.post("/api/support", json=body).status_code == 401


# ---- invites and password resets -------------------------------------------------------------------------------------
def _token(mail):
    return re.search(r"set-password\?t=([\w-]+)", mail["body"])[1]


def test_invite_link_sets_password_once(client, outbox):
    admin = login(client, "admin")
    assert client.post("/api/users/emp.riya/invite", headers=admin).status_code == 422  # no email yet
    set_email(client, "emp.riya", "riya@orion.example")
    assert client.post("/api/users/emp.riya/invite", headers=login(client, "hr.ops")).status_code == 403
    assert client.post("/api/users/emp.riya/invite", headers=admin).status_code == 204
    mail = outbox[-1]
    assert mail["to"] == "riya@orion.example" and "https://hr.example/#/set-password?t=" in mail["body"]
    token = _token(mail)
    assert client.post("/api/auth/link", json={"token": token}).json() == {"purpose": "invite", "name": "Riya Sharma",
                                                                           "username": "emp.riya"}
    assert client.post("/api/auth/set-password", json={"token": token, "password": "short"}).status_code == 422
    assert client.post("/api/auth/set-password", json={"token": token, "password": "a fresh long passphrase"}).status_code == 204
    assert client.post("/api/auth/set-password", json={"token": token, "password": "another long passphrase"}).status_code == 410
    login(client, "emp.riya", "a fresh long passphrase")
    assert "emailed invite link" in audit(client, "password_reset")[0]["detail"]


def test_forgot_password_never_reveals_accounts_and_links_expire_on_change(client, outbox):
    set_email(client, "emp.riya", "riya@orion.example")
    assert client.post("/api/auth/forgot", json={"login": "nobody"}).status_code == 204
    assert outbox == []
    assert client.post("/api/auth/forgot", json={"login": "RIYA@orion.example"}).status_code == 204
    token = _token(outbox[-1])
    assert "30 minutes" in outbox[-1]["body"]
    # The password changes some other way before the link is used: the link dies with the old token_version.
    riya = login(client, "emp.riya")
    assert client.post("/api/me/password", headers=riya, json={"current_password": "kavach123",
                                                               "new_password": "changed in the meantime"}).status_code == 200
    assert client.post("/api/auth/set-password", json={"token": token, "password": "a fresh long passphrase"}).status_code == 410
    for _ in range(3):
        client.post("/api/auth/forgot", json={"login": "emp.riya"})
    assert len(outbox) == 3  # 1 earlier + 2 more: three per account per hour


# ---- error reports --------------------------------------------------------------------------------------------------
def test_scrub_removes_people_and_secrets():
    event = errors.scrub({
        "user": {"username": "emp.riya"}, "breadcrumbs": {"values": [{"message": "SELECT salary"}]},
        "request": {"method": "GET", "url": "https://hr.example/api/documents/abc123/view?token=x",
                    "headers": {"Authorization": "Bearer eyJhbGciOi.eyJzdWIi.sig"}, "data": {"password": "pw"}},
        "exception": {"values": [{"value": "mail riya@orion.example PAN ABCPE1234F phone 9876543210",
                                  "stacktrace": {"frames": [{"function": "f", "vars": {"password": "pw"}}]}}]},
    })
    assert "user" not in event and "breadcrumbs" not in event
    assert event["request"] == {"method": "GET", "url": "https://hr.example/api/documents/{id}/view"}
    value = event["exception"]["values"][0]["value"]
    assert "riya@" not in value and "ABCPE1234F" not in value and "9876543210" not in value
    assert "vars" not in event["exception"]["values"][0]["stacktrace"]["frames"][0]


def test_browser_errors_go_through_the_same_scrub(client, reports):
    r = client.post("/api/client-errors", json={"message": "TypeError for riya@orion.example",
                                                "path": "/app/#/set-password?t=secret", "ua": "Safari"})
    assert r.status_code == 204
    [event] = reports
    assert event["tags"] == {"source": "web", "path": "/app/"} and "riya@" not in event["message"]["formatted"]


# ---- data requests --------------------------------------------------------------------------------------------------
def test_employee_asks_admin_exports_zip_with_documents(client):
    riya = login(client, "emp.riya")
    assert client.post("/api/me/data-requests", headers=riya, json={"kind": "export"}).status_code == 201
    assert client.post("/api/me/data-requests", headers=riya, json={"kind": "export"}).status_code == 409
    assert client.get("/api/employees/EMP0142/export.zip", headers=login(client, "hr.ops")).status_code == 403
    r = client.get("/api/employees/EMP0142/export.zip", headers=login(client, "admin"))
    assert r.status_code == 200 and r.headers["content-type"] == "application/zip"
    z = zipfile.ZipFile(io.BytesIO(r.content))
    names = z.namelist()
    assert {"employee.json", "audit_log.json", "README.txt"} <= set(names)
    assert any(n.startswith("documents/") for n in names)
    assert b"EMP0142" in z.read("employee.json") and b"password_hash" not in z.read("employee.json")
    assert client.get("/api/me/data-requests", headers=riya).json()[0]["status"] == "done"
    assert audit(client, "data_export")[0]["detail"].startswith("EMP0142:")


def test_erasure_shreds_documents_and_closes_accounts(client):
    admin = login(client, "admin")
    before = client.app.state.db.one("SELECT COUNT(*) FROM documents WHERE owner_employee_id = 'EMP0142'")[0]
    assert before > 0
    assert client.post("/api/employees/EMP0142/erase", headers=admin, json={"confirm": "nope"}).status_code == 422
    r = client.post("/api/employees/EMP0142/erase", headers=admin, json={"confirm": "EMP0142"}).json()
    assert r["documents_shredded"] == before and r["accounts_closed"] >= 1
    assert client.post("/api/auth/login", json={"username": "emp.riya", "password": "kavach123"}).status_code == 401
    row = client.app.state.db.one("SELECT name, email, active FROM users WHERE username = 'emp.riya'")
    assert (row["name"], row["email"], row["active"]) == ("Erased employee", None, 0)
    assert client.get("/api/audit/verify", headers=admin).json()["ok"] is True  # the chain is untouched
    assert audit(client, "data_erase")[0]["detail"].startswith("EMP0142:")


def test_old_kavach_setting_names_still_work_and_vaqard_ones_win():
    from vaqard.config import _accept_kavach_names
    env = {"KAVACH_FEATURES": "site", "VAQARD_FEATURES": "site,analytics", "KAVACH_SEED_DEMO": "0"}
    _accept_kavach_names(env)
    assert env["VAQARD_FEATURES"] == "site,analytics" and env["VAQARD_SEED_DEMO"] == "0"


def test_upload_request_emails_the_employee(client, outbox):
    set_email(client, "emp.riya", "riya@orion.example")
    r = client.post("/api/upload-requests", headers=login(client, "hr.ops"),
                    json={"employee_id": "EMP0142", "doc_type": "ID proof", "note": "PAN card please", "days": 3})
    assert r.status_code == 201, r.text
    for _ in range(50):
        if outbox:
            break
        time.sleep(0.05)
    mail = outbox[-1]
    assert mail["to"] == "riya@orion.example" and "asked you to upload" in mail["subject"]
    assert "ID proof (PAN card please)" in mail["body"] and "https://hr.example/#/upload" in mail["body"]
