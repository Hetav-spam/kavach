"""API for the cell agent that runs on each company server.

- register: once, with the one-time provisioning token from cloud-init; the agent sends its own Ed25519 public key.
- backup/start, backup/done: the nightly encrypted backup gets a write-only upload link for one object, then reports
  its size and SHA-256 (see backups.py and cellagent/backup.py).
- heartbeat: every minute, a short-lived JWT signed by the agent's key (EdDSA) carrying a hash of the body. Reports
  the last user activity and uploads in progress (for scale-to-zero) and gets back the signed licence.

Nothing about documents or people is sent: only timestamps, counters, version and health.
"""
from __future__ import annotations

import hashlib
import hmac
from datetime import datetime, timedelta
from typing import Annotated

import jwt
from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import BaseModel, Field
from sqlalchemy import select

from . import backups, licence
from .core import log_event, sha
from .db import aware, servers, subscriptions, utcnow
from .web import Ctx, ctx, limit

router = APIRouter(prefix="/api/cells")
C = Annotated[Ctx, Depends(ctx)]
MAX_TOKEN_AGE = 300


class Register(BaseModel):
    company_id: str = Field(max_length=36)
    provision_token: str = Field(max_length=100)
    public_key: str = Field(max_length=500)


@router.post("/register")
def register(request: Request, c: C, body: Register) -> dict:
    limit(request, c, "cell_register", 20, 3600)
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    try:
        key = serialization.load_pem_public_key(body.public_key.encode())
        assert isinstance(key, Ed25519PublicKey)
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(400, "public key must be Ed25519 PEM") from exc
    with c.engine.begin() as conn:
        srv = conn.execute(select(servers).where(servers.c.company_id == body.company_id)).first()
        if (srv is None or srv.agent_key or not srv.provision_token_hash
                or not hmac.compare_digest(srv.provision_token_hash, sha(body.provision_token))):
            raise HTTPException(403, "not allowed")
        boot = {k: v for k, v in srv.refs.get("boot", {}).items() if k != "provision_token"}
        conn.execute(servers.update().where(servers.c.company_id == body.company_id).values(
            agent_key=body.public_key, provision_token_hash="", refs={**srv.refs, "boot": boot}))
        log_event(conn, body.company_id, "agent_registered")
    return {"ok": True}


class Heartbeat(BaseModel):
    last_activity: datetime | None = None
    inflight_writes: int = Field(0, ge=0, le=10_000)
    version: str = Field("", max_length=40)
    app_healthy: bool = False


def _verify(request: Request, srv, body: bytes) -> None:  # noqa: ANN001
    auth = request.headers.get("authorization", "")
    if not auth.startswith("Bearer ") or not srv.agent_key:
        raise HTTPException(401)
    try:
        claims = jwt.decode(auth[7:], srv.agent_key, algorithms=["EdDSA"], options={"require": ["exp", "iat", "sub"]})
    except jwt.PyJWTError as exc:
        raise HTTPException(401) from exc
    if claims["sub"] != srv.company_id or claims["exp"] - claims["iat"] > MAX_TOKEN_AGE:
        raise HTTPException(401)
    if not hmac.compare_digest(str(claims.get("bh", "")), hashlib.sha256(body).hexdigest()):
        raise HTTPException(401)


def _server(c: Ctx, company_id: str):  # noqa: ANN202
    with c.engine.connect() as conn:
        srv = conn.execute(select(servers).where(servers.c.company_id == company_id)).first()
    if srv is None or srv.state in ("deleting", "deleted"):
        raise HTTPException(401)
    return srv


@router.post("/{company_id}/heartbeat")
async def heartbeat(request: Request, c: C, company_id: str) -> dict:
    raw = await request.body()
    srv = _server(c, company_id)
    _verify(request, srv, raw)
    hb = Heartbeat.model_validate_json(raw or b"{}")
    now = utcnow()
    with c.engine.begin() as conn:
        values = dict(last_heartbeat=now if hb.app_healthy else srv.last_heartbeat, version=hb.version,
                      inflight_writes=hb.inflight_writes)
        if hb.last_activity:
            act = min(aware(hb.last_activity), now)
            if act > (aware(srv.last_activity) or now - timedelta(days=3650)):
                values["last_activity"] = act
        conn.execute(servers.update().where(servers.c.company_id == company_id).values(**values))
        return {"licence": licence.issue(conn, c.signer, company_id)}


@router.get("/{company_id}/licence")
def get_licence(request: Request, c: C, company_id: str) -> dict:
    srv = _server(c, company_id)
    _verify(request, srv, b"")
    with c.engine.connect() as conn:
        return {"licence": licence.issue(conn, c.signer, company_id)}


class BackupDone(BaseModel):
    object: str = Field(max_length=200)
    size: int = Field(ge=1)
    sha256: str = Field(pattern=r"^[0-9a-f]{64}$")


@router.post("/{company_id}/backup/start")
async def backup_start(request: Request, c: C, company_id: str) -> dict:
    raw = await request.body()
    srv = _server(c, company_id)
    _verify(request, srv, raw)
    now = utcnow()
    with c.engine.begin() as conn:
        stage = conn.execute(select(subscriptions.c.stage).where(subscriptions.c.company_id == company_id)).scalar()
        if stage not in backups.LIVE_STAGES:
            raise HTTPException(409, "no backups in this stage")
        if backups.uploads_today(conn, company_id, now) >= 4:
            raise HTTPException(429, "too many backups today")
        try:
            return backups.start(conn, c.cloud, company_id, now)
        except RuntimeError as exc:  # backup bucket not configured yet
            raise HTTPException(503, "backups are not configured") from exc


@router.post("/{company_id}/backup/done")
async def backup_done(request: Request, c: C, company_id: str) -> dict:
    raw = await request.body()
    srv = _server(c, company_id)
    _verify(request, srv, raw)
    body = BackupDone.model_validate_json(raw)
    with c.engine.begin() as conn:
        if not backups.done(conn, c.cloud, company_id, body.object, body.size, body.sha256):
            raise HTTPException(404, "unknown upload")
    return {"ok": True}
