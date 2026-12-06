"""Screenshot protection, server side (KAVACH_FEATURES=screen_protect): protected viewing and capture-attempt audit."""
from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from kavach import capture
from kavach.config import Settings
from kavach.crypto import write_master_secret
from kavach.main import create_app

ANDROID = {"Origin": "https://app.vaqard.invalid"}
WINDOWS = {"Origin": "http://tauri.localhost"}
MAC = {"Origin": "tauri://localhost", "X-Kavach-Client": "macos"}


def make(tmp_path_factory, features):
    tmp = tmp_path_factory.mktemp("screen")
    key = tmp / "secrets" / "master_key"
    write_master_secret(key)
    settings = Settings(data_dir=tmp / "data", master_key_file=key, features=frozenset(features), ollama_url="",
                        ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=True)
    return TestClient(create_app(settings))


@pytest.fixture(scope="module")
def client(tmp_path_factory):
    return make(tmp_path_factory, {"screen_protect"})


def login(client, username):
    r = client.post("/api/auth/login", json={"username": username, "password": "kavach123"})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['token']}"}


def last(client, action):
    return client.get("/api/audit", params={"action": action, "limit": 1}, headers=login(client, "admin")).json()["entries"][0]


def first_doc(client, h):
    return client.get("/api/documents", headers=h).json()[0]["id"]


def set_mode(client, mode):
    return client.post("/api/settings/protected-viewing", headers=login(client, "admin"), json={"mode": mode})


def test_platform_comes_from_the_origin_a_browser_cannot_send():
    assert capture.client_platform("https://app.vaqard.invalid", None) == "android"
    assert capture.client_platform("capacitor://app.vaqard.invalid", None) == "ios"
    assert capture.client_platform("http://tauri.localhost", "android") == "windows"  # header can't upgrade
    assert capture.client_platform("tauri://localhost", "macos") == "macos"
    assert capture.client_platform("tauri://localhost", "windows") == "linux"  # unknown desktop = weakest
    assert capture.client_platform("https://kavach.example.com", "android") is None
    assert capture.client_platform(None, "ios") is None


def test_off_by_default(tmp_path_factory):
    plain = make(tmp_path_factory, set())
    assert plain.get("/api/config").json()["protected_viewing"] is None
    h = login(plain, "admin")
    assert plain.post("/api/settings/protected-viewing", headers=h, json={"mode": "apps"}).status_code == 404
    assert plain.post("/api/capture-events", headers=h, json={"kind": "screenshot"}).status_code == 404


def test_apps_can_call_the_api_cross_origin(client):
    r = client.options("/api/documents", headers={**ANDROID, "Access-Control-Request-Method": "GET",
                                                  "Access-Control-Request-Headers": "authorization,x-kavach-client"})
    assert r.status_code == 200 and r.headers["access-control-allow-origin"] == ANDROID["Origin"]
    r = client.options("/api/documents", headers={"Origin": "https://evil.example", "Access-Control-Request-Method": "GET"})
    assert "access-control-allow-origin" not in r.headers


def test_only_admin_sets_the_mode_and_it_is_audited(client):
    assert client.get("/api/config").json()["protected_viewing"] == "anywhere"
    assert client.post("/api/settings/protected-viewing", headers=login(client, "hr.ops"), json={"mode": "apps"}).status_code == 403
    assert set_mode(client, "nope").status_code == 422
    assert set_mode(client, "apps").json() == {"protected_viewing": "apps"}
    assert last(client, "setting_change")["detail"] == "protected_viewing: anywhere → apps"
    set_mode(client, "anywhere")


def test_apps_mode_refuses_the_browser_with_audit(client):
    set_mode(client, "apps")
    h = login(client, "admin")
    doc = first_doc(client, h)
    r = client.get(f"/api/documents/{doc}/view", headers=h)
    assert r.status_code == 403 and "not in a browser" in r.json()["detail"]
    assert "protected viewing (apps), opened in a browser" in last(client, "view_denied")["detail"]
    assert client.get(f"/api/documents/{doc}/download", headers=h).status_code == 403
    for app in (ANDROID, WINDOWS, MAC):
        assert client.get(f"/api/documents/{doc}/view", headers={**h, **app}).status_code == 200
    set_mode(client, "anywhere")


def test_strong_mode_also_refuses_mac_and_linux(client):
    set_mode(client, "strong")
    h = login(client, "admin")
    doc = first_doc(client, h)
    assert client.get(f"/api/documents/{doc}/view", headers={**h, **MAC}).status_code == 403
    assert "opened in macos" in last(client, "view_denied")["detail"]
    assert client.get(f"/api/documents/{doc}/view", headers={**h, **WINDOWS}).status_code == 200
    assert client.get(f"/api/documents/{doc}/view", headers={**h, **ANDROID}).status_code == 200
    set_mode(client, "anywhere")
    assert client.get(f"/api/documents/{doc}/view", headers=h).status_code == 200


def test_capture_attempts_are_audited_with_the_document_only_if_visible(client):
    riya = login(client, "emp.riya")
    own = first_doc(client, riya)
    other = next(d["id"] for d in client.get("/api/documents", headers=login(client, "admin")).json()
                 if d["id"] not in {x["id"] for x in client.get("/api/documents", headers=riya).json()})
    r = client.post("/api/capture-events", headers={**riya, "Origin": "capacitor://app.vaqard.invalid"},
                    json={"kind": "screenshot", "doc_id": own})
    assert r.status_code == 204
    row = last(client, "capture_attempt")
    assert row["username"] == "emp.riya" and row["doc_id"] == own and row["detail"] == "screenshot taken (ios)"
    client.post("/api/capture-events", headers=riya, json={"kind": "print_key", "doc_id": other})
    row = last(client, "capture_attempt")
    assert row["doc_id"] is None and row["detail"] == "PrintScreen key pressed (browser)"
    assert client.post("/api/capture-events", headers=riya, json={"kind": "bogus"}).status_code == 422
    assert client.post("/api/capture-events", headers=riya, json={"kind": "recorder", "detail": "<script>"}).status_code == 422


def test_capture_events_are_rate_limited():
    user = "rate.test"
    assert all(capture.allow_event(user, now=100.0) for _ in range(20))
    assert not capture.allow_event(user, now=100.5)
    assert capture.allow_event(user, now=161.0)
