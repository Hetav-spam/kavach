"""Audit log export to Excel: admin-only, same filters as the page, safe cells, and the export is itself audited."""
from __future__ import annotations

import io

import pytest
from fastapi.testclient import TestClient
from openpyxl import load_workbook

from kavach.config import Settings
from kavach.crypto import write_master_secret
from kavach.main import create_app


@pytest.fixture(scope="module")
def client(tmp_path_factory):
    tmp = tmp_path_factory.mktemp("export")
    key = tmp / "secrets" / "master_key"
    write_master_secret(key)
    settings = Settings(data_dir=tmp / "data", master_key_file=key, features=frozenset(), ollama_url="",
                        ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=True)
    return TestClient(create_app(settings))


def login(client, username):
    r = client.post("/api/auth/login", json={"username": username, "password": "kavach123"})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['token']}"}


def export(client, h, **params):
    r = client.get("/api/audit/export.xlsx", params=params, headers=h)
    assert r.status_code == 200, r.text
    assert r.headers["content-type"].startswith("application/vnd.openxmlformats-officedocument.spreadsheetml")
    assert "attachment" in r.headers["content-disposition"]
    return load_workbook(io.BytesIO(r.content))


def test_admin_exports_every_row_with_outcome(client):
    emp, admin = login(client, "emp.riya"), login(client, "admin")
    other = next(d for d in client.get("/api/documents", headers=admin).json() if d["owner_employee_id"] != "EMP0142")
    assert client.get(f"/api/documents/{other['id']}/view", headers=emp).status_code == 403
    total = client.get("/api/audit", params={"limit": 1}, headers=admin).json()["total"]

    ws = export(client, admin)["Audit log"]
    assert [c.value for c in ws[1]] == ["#", "When (UTC)", "Who", "Role", "Action", "File", "Outcome", "Detail", "Hash"]
    assert ws.max_row - 1 == total
    rows = [[c.value for c in r] for r in ws.iter_rows(min_row=2)]
    denied = [r for r in rows if r[4] == "view_denied"]
    assert denied and denied[0][2] == "emp.riya" and denied[0][5] == other["filename"] and denied[0][6] == "Denied"


def test_outcome_filter_matches_the_page(client):
    admin = login(client, "admin")
    ws = export(client, admin, outcome="denied")["Audit log"]
    assert ws.max_row > 1 and {r[6].value for r in ws.iter_rows(min_row=2)} == {"Denied"}
    assert client.get("/api/audit/export.xlsx", params={"outcome": "maybe"}, headers=admin).status_code == 422


def test_cells_can_never_run_as_formulas(client):
    client.post("/api/auth/login", json={"username": "=HYPERLINK(\"http://evil\")", "password": "x"})
    ws = export(client, login(client, "admin"))["Audit log"]
    cells = [c for r in ws.iter_rows(min_row=2) for c in r if isinstance(c.value, str) and c.value.startswith("=")]
    assert cells and all(c.data_type == "s" for c in cells)


def test_only_audit_readers_can_export_and_export_is_audited(client):
    assert client.get("/api/audit/export.xlsx", headers=login(client, "hr.ops")).status_code == 403
    assert client.get("/api/audit/export.xlsx", headers=login(client, "emp.riya")).status_code == 403
    admin = login(client, "admin")
    wb = export(client, admin, outcome="allowed")
    about = {r[0].value: r[1].value for r in wb["About this export"].iter_rows()}
    assert about["Filter: outcome"] == "allowed" and about["Hash chain at export"].startswith("intact")
    last = client.get("/api/audit", params={"action": "audit_export", "limit": 1}, headers=admin).json()["entries"][0]
    assert last["username"] == "admin" and "outcome=allowed" in last["detail"]
    assert client.get("/api/audit/verify", headers=admin).json()["ok"]
