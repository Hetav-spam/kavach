"""Per-form quotas that survive restarts (contact form, password-reset emails, help tickets, web events).

Short bursts are the job of the request rate limiter; these are hourly or daily caps on actions that send email or
grow a table. Who is stored only as an HMAC, never as a raw IP address or username.
"""
from __future__ import annotations

import hashlib
import hmac
import os
import time

from fastapi import HTTPException, Request

from .db import Database

SCHEMA = """
CREATE TABLE IF NOT EXISTS quota_hits (bucket TEXT NOT NULL, who TEXT NOT NULL, ts REAL NOT NULL);
CREATE INDEX IF NOT EXISTS idx_quota_hits ON quota_hits(bucket, who, ts);
"""


class Quota:
    def __init__(self, db: Database, secret: bytes):
        self.db, self._secret = db, secret
        with db.lock:
            db.conn.executescript(SCHEMA)

    def who(self, value: str) -> str:
        return hmac.new(self._secret, value.encode(), hashlib.sha256).hexdigest()[:32]

    def hit(self, bucket: str, who: str, limit: int, seconds: int) -> bool:
        """Count one action. False (and nothing counted) when `who` already used `limit` in the last `seconds`."""
        now, key = time.time(), self.who(who)
        with self.db.tx() as c:
            used = c.execute("SELECT COUNT(*) FROM quota_hits WHERE bucket = ? AND who = ? AND ts > ?",
                             (bucket, key, now - seconds)).fetchone()[0]
            if used >= limit:
                return False
            c.execute("INSERT INTO quota_hits VALUES (?,?,?)", (bucket, key, now))
            c.execute("DELETE FROM quota_hits WHERE ts < ?", (now - 86400 * 2,))  # no window is longer than a day
        return True

    def require(self, bucket: str, who: str, limit: int, seconds: int, message: str = "Too many requests. Try later.") -> None:
        if not self.hit(bucket, who, limit, seconds):
            raise HTTPException(429, message)


def client_ip(request: Request, trust_proxy: bool | None = None) -> str:
    """The caller's IP. Behind Caddy, the first X-Forwarded-For hop (only when the install says it has a proxy)."""
    if trust_proxy is None:
        trust_proxy = os.environ.get("KAVACH_TRUST_PROXY", "0") == "1"
    fwd = request.headers.get("x-forwarded-for", "")
    if trust_proxy and fwd:
        return fwd.split(",")[0].strip()
    return request.client.host if request.client else "?"
