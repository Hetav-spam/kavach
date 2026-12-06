"""Cell agent on the company server: licence check and read-only enforcement in front of the app."""
from __future__ import annotations

import asyncio
from datetime import datetime, timedelta, timezone

import httpx
import pytest
from starlette.testclient import TestClient

from cellagent.agent import Agent, create_app


@pytest.fixture
def agent(env, tmp_path):  # noqa: ANN001, ANN201
    key = tmp_path / "cp.pem"
    key.write_text(env.signer.public_pem())

    def upstream(request: httpx.Request) -> httpx.Response:
        body = f'{{"path": "{request.url.path}", "method": "{request.method}"}}'.encode()
        return httpx.Response(200, headers={"content-type": "application/json"}, stream=httpx.ByteStream(body))

    a = Agent({"CELL_COMPANY_ID": "c1", "CELL_CONTROL_URL": "https://cp.example.test", "CELL_STATE_DIR":
               str(tmp_path / "state"), "CELL_CONTROL_KEY_FILE": str(key), "CELL_UPSTREAM": "http://app:8000"},
              client=httpx.AsyncClient(transport=httpx.MockTransport(upstream)))
    return a


def _licence(env, **kw):  # noqa: ANN001, ANN202
    now = datetime.now(timezone.utc)
    return env.signer.sign({"company_id": "c1", "stage": "active", "read_only": False, "banner": None,
                            "valid_until": (now + timedelta(days=14)).isoformat(), **kw})


def _client(agent) -> TestClient:  # noqa: ANN001
    app = create_app(agent)
    app.router.lifespan_context = None  # no heartbeat loop in tests
    from contextlib import asynccontextmanager

    @asynccontextmanager
    async def noop(_):  # noqa: ANN001, ANN202
        yield
    app.router.lifespan_context = noop
    return TestClient(app)


def test_read_only_blocks_uploads_but_not_sign_in(env, agent):
    agent.accept_licence(_licence(env, stage="read_only", read_only=True))
    c = _client(agent)
    assert c.post("/api/documents", headers={"authorization": "Bearer t"}).status_code == 423
    assert c.post("/api/users").status_code == 423
    assert c.post("/api/auth/login").status_code == 200
    assert c.get("/api/documents").status_code == 200
    assert c.get("/_cell/status").json()["read_only"] is True


def test_active_licence_passes_writes_and_tracks_activity(env, agent):
    agent.accept_licence(_licence(env))
    c = _client(agent)
    assert c.post("/api/documents", headers={"authorization": "Bearer t"}).json()["method"] == "POST"
    assert agent.last_activity is not None and agent.inflight_writes == 0


def test_forged_or_foreign_licences_are_refused(env, agent):
    from control.signing import Signer
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    with pytest.raises(Exception):
        agent.accept_licence(Signer(Ed25519PrivateKey.generate()).sign({"company_id": "c1", "read_only": False}))
    with pytest.raises(ValueError):
        agent.accept_licence(_licence(env, company_id="other"))


def test_stale_licence_turns_read_only(env, agent):
    agent.accept_licence(_licence(env, valid_until=(datetime.now(timezone.utc) - timedelta(minutes=1)).isoformat()))
    assert agent.read_only() is True


def test_heartbeat_against_the_control_plane(env, client, agent):
    """The agent's register + heartbeat calls are accepted by the real control-plane API."""
    from helpers import company_id, pay, signup
    from control.fleet import Fleet
    from sqlalchemy import select
    from control.db import servers
    pay(client, env, signup(client, env))
    cid = company_id(env)
    fleet = Fleet(env.engine, env.s, env.cloud, env.signer, env.mailer)
    fleet.provision()
    fleet.provision()
    with env.engine.connect() as conn:
        tok = conn.execute(select(servers)).first().refs["boot"]["provision_token"]
    agent.company_id, agent.provision_token = cid, tok

    def to_cp(request: httpx.Request) -> httpx.Response:
        if request.url.host == "app":
            return httpx.Response(200, json={"ok": True})
        r = client.request(request.method, request.url.path, content=request.content, headers=dict(request.headers))
        return httpx.Response(r.status_code, content=r.content, headers={"content-type": "application/json"})

    agent.client = httpx.AsyncClient(transport=httpx.MockTransport(to_cp))
    asyncio.run(agent.register())
    asyncio.run(agent.heartbeat())
    assert agent.licence["company_id"] == cid and agent.licence["read_only"] is False
    fleet.provision()
    assert any("vault is ready" in s for s in env.mailer.subjects())
