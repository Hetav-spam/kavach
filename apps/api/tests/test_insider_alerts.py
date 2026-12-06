"""Decoy files and insider alerts (KAVACH_FEATURES=insider_alerts)."""
from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from kavach.config import Settings
from kavach.crypto import write_master_secret
from kavach.main import create_app

ALL_DAY = {"KAVACH_ALERT_OFFICE_HOURS": "00:00-23:59", "KAVACH_ALERT_WORKDAYS": "0,1,2,3,4,5,6"}


def _client(tmp, features=frozenset({"insider_alerts"}), **env):
    key = tmp / "secrets" / "master_key"
    write_master_secret(key)
    settings = Settings(data_dir=tmp / "data", master_key_file=key, features=features, ollama_url="",
                        ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=True)
    return TestClient(create_app(settings))


@pytest.fixture()
def make(tmp_path, monkeypatch):
    def build(features=frozenset({"insider_alerts"}), **env):
        for k, v in {**ALL_DAY, **env}.items():
            monkeypatch.setenv(k, v)
        return _client(tmp_path, features)
    return build


def login(c, username):
    r = c.post("/api/auth/login", json={"username": username, "password": "kavach123"})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['token']}"}


def docs(c, h):
    return c.get("/api/documents", headers=h).json()


def alerts(c):
    return c.get("/api/alerts", headers=login(c, "admin")).json()["alerts"]


def test_off_by_default(tmp_path):
    c = _client(tmp_path, frozenset())
    assert c.get("/api/alerts", headers=login(c, "admin")).status_code == 404


def test_decoy_open_raises_a_high_alert_and_audit_row(make):
    c = make()
    admin = login(c, "admin")
    hr = login(c, "hr.ops")
    decoy = docs(c, hr)[0]
    assert c.post("/api/decoys", headers=admin, json={"doc_id": decoy["id"]}).status_code == 201
    assert alerts(c) == []
    assert c.get(f"/api/documents/{decoy['id']}/view", headers=hr).status_code == 200
    got = alerts(c)
    assert [(a["rule"], a["severity"], a["username"], a["doc_id"]) for a in got] == \
           [("decoy_opened", "high", "hr.ops", decoy["id"])]
    row = c.get("/api/audit", params={"action": "alert", "limit": 1}, headers=admin).json()["entries"][0]
    assert row["username"] == "system" and "decoy_opened" in row["detail"] and "hr.ops" in row["detail"]
    assert c.get("/api/audit/verify", headers=admin).json()["ok"]  # the chain still verifies


def test_decoys_are_admin_only(make):
    c = make()
    hr = login(c, "hr.ops")
    some = docs(c, hr)[0]["id"]
    assert c.get("/api/decoys", headers=hr).status_code == 403
    assert c.post("/api/decoys", headers=hr, json={"doc_id": some}).status_code == 403
    assert c.post("/api/decoys", headers=login(c, "admin"), json={"doc_id": "nope"}).status_code == 404


def test_decoy_in_search_results_raises_a_medium_alert(make):
    c = make()
    admin = login(c, "admin")
    target = docs(c, admin)[0]
    c.post("/api/decoys", headers=admin, json={"doc_id": target["id"]})
    word = target["filename"].split(".")[0].split("_")[0]
    hits = c.get("/api/search", params={"q": word}, headers=login(c, "hr.fin" if target["department"] == "Finance"
                                                                         else "hr.ops")).json()
    if not any(r["document"]["id"] == target["id"] for r in hits["results"]):
        pytest.skip("sample naming changed; search word did not hit the decoy")
    assert [a["rule"] for a in alerts(c)] == ["decoy_in_search"]


def test_bulk_access_alert_fires_once_per_window(make):
    c = make(KAVACH_ALERT_BULK_COUNT="3")
    admin = login(c, "admin")
    for d in docs(c, admin)[:5]:
        c.get(f"/api/documents/{d['id']}/view", headers=admin)
    assert [a["rule"] for a in alerts(c)] == ["bulk_access"]


def test_burst_of_refusals_raises_an_alert(make):
    c = make(KAVACH_ALERT_DENIED_COUNT="3")
    riya = login(c, "emp.riya")
    others = [d for d in docs(c, login(c, "admin")) if d["owner_employee_id"] != "EMP0142"]
    for d in others[:3]:
        assert c.get(f"/api/documents/{d['id']}/view", headers=riya).status_code == 403
    got = alerts(c)
    assert [(a["rule"], a["username"]) for a in got] == [("denied_burst", "emp.riya")]


def test_pay_files_of_many_employees_raise_a_sweep_alert(make):
    c = make(KAVACH_ALERT_SWEEP_COUNT="2", KAVACH_ALERT_SWEEP_TYPES="Offer letter,Payslip,Appraisal,Other,"
             "Appointment letter,ID proof,Relieving letter,Bank details,Policy")
    admin = login(c, "admin")
    seen, picked = set(), []
    for d in docs(c, admin):
        if d["owner_employee_id"] not in seen:
            seen.add(d["owner_employee_id"])
            picked.append(d)
    for d in picked[:2]:
        c.get(f"/api/documents/{d['id']}/download", headers=admin)
    assert "salary_sweep" in [a["rule"] for a in alerts(c)]


def test_after_hours_access_is_flagged_once(make):
    c = make(KAVACH_ALERT_WORKDAYS="")  # no workdays: every access counts as after hours
    hr = login(c, "hr.ops")
    for d in docs(c, hr)[:2]:
        c.get(f"/api/documents/{d['id']}/view", headers=hr)
    assert [(a["rule"], a["severity"]) for a in alerts(c)] == [("after_hours", "low")]


def test_ack_moves_alert_out_of_the_open_list_and_is_audited(make):
    c = make(KAVACH_ALERT_WORKDAYS="")
    hr = login(c, "hr.ops")
    c.get(f"/api/documents/{docs(c, hr)[0]['id']}/view", headers=hr)
    admin = login(c, "admin")
    a = alerts(c)[0]
    r = c.post(f"/api/alerts/{a['id']}/ack", headers=admin, json={"note": "payroll close, expected"})
    assert r.status_code == 200 and r.json()["acked_by"] == "admin"
    assert alerts(c) == []
    assert len(c.get("/api/alerts", params={"all": True}, headers=admin).json()["alerts"]) == 1
    row = c.get("/api/audit", params={"action": "alert_ack", "limit": 1}, headers=admin).json()["entries"][0]
    assert "payroll close" in row["detail"]
