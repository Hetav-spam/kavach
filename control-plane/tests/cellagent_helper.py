from __future__ import annotations

import hashlib
import json
import time

import jwt
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from sqlalchemy import select

from control.db import servers

KEYS: dict[str, Ed25519PrivateKey] = {}


def token(cid: str, body: bytes, key=None) -> str:  # noqa: ANN001
    now = int(time.time())
    return jwt.encode({"sub": cid, "iat": now, "exp": now + 120, "bh": hashlib.sha256(body).hexdigest()},
                      key or KEYS[cid], algorithm="EdDSA")


def register_and_beat(client, env, cid, activity=None):  # noqa: ANN001, ANN201
    with env.engine.connect() as c:
        srv = c.execute(select(servers).where(servers.c.company_id == cid)).first()
    key = Ed25519PrivateKey.generate()
    pem = key.public_key().public_bytes(serialization.Encoding.PEM,
                                        serialization.PublicFormat.SubjectPublicKeyInfo).decode()
    r = client.post("/api/cells/register", json={"company_id": cid, "provision_token":
                                                 srv.refs["boot"]["provision_token"], "public_key": pem})
    assert r.status_code == 200, r.text
    KEYS[cid] = key
    return beat(client, cid, activity)


def beat(client, cid, activity=None, inflight=0):  # noqa: ANN001, ANN201
    body = json.dumps({"last_activity": activity, "inflight_writes": inflight, "version": "1.0.0",
                       "app_healthy": True}).encode()
    r = client.post(f"/api/cells/{cid}/heartbeat", content=body,
                    headers={"authorization": f"Bearer {token(cid, body)}", "content-type": "application/json"})
    assert r.status_code == 200, r.text
    return r.json()
