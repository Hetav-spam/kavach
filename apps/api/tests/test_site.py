"""Public website (VAQARD_FEATURES=site): the site owns "/", the dashboard moves to /app. Off by default."""
from __future__ import annotations

from fastapi.testclient import TestClient

from vaqard.config import Settings
from vaqard.crypto import write_master_secret
from vaqard.main import create_app


def _client(tmp_path, features):
    dist = tmp_path / "dist"
    for rel, text in {"index.html": "DASHBOARD", "assets/app.js": "js", "site/index.html": "HOME",
                      "site/security.html": "SECURITY", "site/features/roles.html": "ROLES", "site/404.html": "MISSING",
                      "site/robots.txt": "User-agent: *", "site/site.css": "css", "favicon.svg": "<svg/>",
                      "site.webmanifest": "{}"}.items():
        (dist / rel).parent.mkdir(parents=True, exist_ok=True)
        (dist / rel).write_text(text)
    key = tmp_path / "secrets" / "master_key"
    write_master_secret(key)
    s = Settings(data_dir=tmp_path / "data", master_key_file=key, features=frozenset(features), ollama_url="",
                 ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=dist, seed_demo=False)
    return TestClient(create_app(s))


def test_off_by_default_dashboard_at_root(tmp_path):
    c = _client(tmp_path, set())
    assert c.get("/").text == "DASHBOARD"
    assert c.get("/security").status_code == 404
    assert c.get("/favicon.svg").status_code == 200


def test_site_at_root_dashboard_at_app(tmp_path):
    c = _client(tmp_path, {"site"})
    assert c.get("/").text == "HOME"
    assert c.get("/security").text == "SECURITY"
    assert c.get("/features/roles").text == "ROLES"
    assert c.get("/site/site.css").text == "css"
    assert c.get("/robots.txt").text.startswith("User-agent")
    for path in ("/app", "/app/", "/app/login"):
        assert c.get(path).text == "DASHBOARD"
    assert c.get("/app/assets/app.js").text == "js"  # relative asset URLs work under /app/login too
    manifest = c.get("/app/site.webmanifest")  # the installable app (desktop, Android, iOS) is scoped to /app
    assert manifest.headers["content-type"] == "application/manifest+json" and c.get("/app/favicon.svg").text == "<svg/>"
    missing = c.get("/no-such-page")
    assert missing.status_code == 404 and missing.text == "MISSING"
    assert c.get("/..%2Fsecrets/master_key").status_code == 404
    assert c.get("/api/no-such-route").headers["content-type"].startswith("application/json")
    assert c.get("/api/config").json()["features"]["site"] is True
