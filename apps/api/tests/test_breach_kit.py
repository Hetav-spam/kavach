"""72-hour breach kit (VAQARD_FEATURES=breach_kit)."""
from __future__ import annotations

import io
from datetime import datetime, timedelta, timezone

import pytest
from docx import Document
from fastapi.testclient import TestClient

from vaqard.config import Settings
from vaqard.crypto import write_master_secret
from vaqard.main import create_app


def _client(tmp, features):
    key = tmp / "secrets" / "master_key"
    write_master_secret(key)
    return TestClient(create_app(Settings(
        data_dir=tmp / "data", master_key_file=key, features=features, ollama_url="", ollama_model="none",
        ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=True)))


@pytest.fixture()
def c(tmp_path):
    return _client(tmp_path, frozenset({"breach_kit"}))


def login(c, username):
    r = c.post("/api/auth/login", json={"username": username, "password": "kavach123"})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['token']}"}


def iso(delta_minutes=0):
    return (datetime.now(timezone.utc) + timedelta(minutes=delta_minutes)).isoformat(timespec="seconds")


def test_off_by_default(tmp_path):
    c = _client(tmp_path, frozenset())
    assert c.get("/api/incidents", headers=login(c, "admin")).status_code == 404


def test_incident_pulls_timeline_documents_and_people_for_the_suspect(c):
    hr = login(c, "hr.ops")
    opened = c.get("/api/documents", headers=hr).json()[:2]
    for d in opened:
        assert c.get(f"/api/documents/{d['id']}/download", headers=hr).status_code == 200
    admin = login(c, "admin")
    c.get(f"/api/documents/{c.get('/api/documents', headers=admin).json()[-1]['id']}/view", headers=admin)  # not a suspect
    r = c.post("/api/incidents", headers=admin, json={
        "title": "HR laptop left unlocked", "discovered_at": iso(), "started_at": iso(-30),
        "suspects": ["hr.ops"], "description": "An HR laptop was used by someone else.", "contact": "DPO, dpo@example.test"})
    assert r.status_code == 201, r.text
    inc = r.json()
    assert {e["username"] for e in inc["timeline"]} == {"hr.ops"}
    assert {d["id"] for d in inc["documents"]} == {d["id"] for d in opened}
    assert {p["employee_id"] for p in inc["people"]} == {d["owner_employee_id"] for d in opened}
    assert 71.5 < inc["hours_left"] <= 72
    row = c.get("/api/audit", params={"action": "incident_open", "limit": 1}, headers=admin).json()["entries"][0]
    assert "HR laptop" in row["detail"]


def test_report_has_board_cert_in_notices_and_chain_evidence(c):
    hr = login(c, "hr.ops")
    d = c.get("/api/documents", headers=hr).json()[0]
    c.get(f"/api/documents/{d['id']}/download", headers=hr)
    admin = login(c, "admin")
    inc = c.post("/api/incidents", headers=admin, json={
        "title": "Leak", "discovered_at": iso(), "started_at": iso(-10), "suspects": ["hr.ops"]}).json()
    c.patch(f"/api/incidents/{inc['id']}", headers=admin, json={"mitigation": "Account hr.ops suspended."})
    r = c.get(f"/api/incidents/{inc['id']}/report.docx", headers=admin)
    assert r.status_code == 200
    text = "\n".join(p.text for p in Document(io.BytesIO(r.content)).paragraphs)
    for must in ("Intimation to the Data Protection Board", "within 72 hours", "CERT-In", "Notice to",
                 "Account hr.ops suspended.", "Audit chain verification: intact", "Fingerprint"):
        assert must in text, must
    tables = "\n".join(cell.text for t in Document(io.BytesIO(r.content)).tables for row in t.rows for cell in row.cells)
    assert d["filename"] in tables
    row = c.get("/api/audit", params={"action": "breach_report", "limit": 1}, headers=admin).json()["entries"][0]
    assert f"incident #{inc['id']}" in row["detail"]


def test_only_admins_and_bad_windows_refused(c):
    body = {"title": "x" * 5, "discovered_at": iso(), "started_at": iso(5), "ended_at": iso(-5)}
    assert c.post("/api/incidents", headers=login(c, "hr.ops"), json=body).status_code == 403
    assert c.post("/api/incidents", headers=login(c, "admin"), json=body).status_code == 422
    assert c.post("/api/incidents", headers=login(c, "admin"),
                  json={**body, "started_at": "yesterday"}).status_code == 422
