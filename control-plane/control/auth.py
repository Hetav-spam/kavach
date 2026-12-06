"""Sign-in for three audiences, each with its own cookie:

- staff (Harkeswanen console): password (Argon2id) + TOTP, lockout after 5 failures for 15 minutes, 8-hour session.
- owner (company billing page): a 6-digit code emailed to the company's owner or billing contact, 12-hour session.
- gate (after-hours wake): a code emailed to a person on the company's after-hours list, 30-day device session.

Session cookies hold a random value; only its SHA-256 is stored, so a database leak can't be replayed. Forms carry a
CSRF token derived from the session (HMAC), and cookies are SameSite=Strict (Lax for the gate, which is opened from
bookmarks and emails).
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import secrets
import struct
import time
from collections import defaultdict, deque
from datetime import timedelta

from argon2 import PasswordHasher
from argon2.exceptions import VerificationError
from sqlalchemy import delete, select
from sqlalchemy.engine import Connection

from .core import sha
from .db import aware, email_codes, sessions, staff, utcnow

ph = PasswordHasher()
LIFETIME = {"staff": timedelta(hours=8), "owner": timedelta(hours=12), "gate": timedelta(days=30)}
COOKIE = {"staff": "cp_staff", "owner": "cp_owner", "gate": "cp_gate"}
CODE_TTL = timedelta(minutes=10)
CODE_ATTEMPTS = 5
LOCK_AFTER, LOCK_FOR = 5, timedelta(minutes=15)


# -- TOTP (RFC 6238, SHA-1, 30 s, 6 digits) ----------------------------------------------------------------------

def new_totp_secret() -> str:
    return base64.b32encode(secrets.token_bytes(20)).decode().rstrip("=")


def totp_at(secret: str, step: int) -> str:
    key = base64.b32decode(secret + "=" * (-len(secret) % 8))
    h = hmac.new(key, struct.pack(">Q", step), hashlib.sha1).digest()
    o = h[-1] & 0x0F
    return f"{(struct.unpack('>I', h[o:o + 4])[0] & 0x7FFFFFFF) % 1_000_000:06d}"


def totp_check(secret: str, code: str, last_step: int, now: float | None = None) -> int | None:
    """Returns the matched step (to store, so a code can't be reused) or None."""
    step = int((now or time.time()) // 30)
    for s in (step - 1, step, step + 1):
        if s > last_step and hmac.compare_digest(totp_at(secret, s), (code or "").strip()):
            return s
    return None


def otpauth_uri(secret: str, email: str, issuer: str = "Harkeswanen") -> str:
    from urllib.parse import quote
    return f"otpauth://totp/{quote(issuer)}:{quote(email)}?secret={secret}&issuer={quote(issuer)}"


# -- sessions ------------------------------------------------------------------------------------------------------

def create_session(conn: Connection, kind: str, subject: str, company_id: str | None = None) -> str:
    raw = secrets.token_urlsafe(32)
    now = utcnow()
    conn.execute(delete(sessions).where(sessions.c.expires_at < now))
    conn.execute(sessions.insert().values(id_hash=sha(raw), kind=kind, subject=subject, company_id=company_id,
                                          created_at=now, expires_at=now + LIFETIME[kind]))
    return raw


def read_session(conn: Connection, kind: str, raw: str | None):  # noqa: ANN201
    if not raw:
        return None
    row = conn.execute(select(sessions).where(sessions.c.id_hash == sha(raw), sessions.c.kind == kind)).first()
    if row is None or aware(row.expires_at) < utcnow():
        return None
    return row


def end_session(conn: Connection, raw: str | None) -> None:
    if raw:
        conn.execute(delete(sessions).where(sessions.c.id_hash == sha(raw)))


def csrf_token(secret: str, raw_session: str) -> str:
    return hmac.new(secret.encode(), b"csrf:" + raw_session.encode(), hashlib.sha256).hexdigest()


def csrf_ok(secret: str, raw_session: str | None, sent: str | None) -> bool:
    return bool(raw_session and sent) and hmac.compare_digest(csrf_token(secret, raw_session), sent)


# -- staff ---------------------------------------------------------------------------------------------------------

def staff_login(conn: Connection, email: str, password: str, code: str):  # noqa: ANN201
    """Returns the staff row or None. Same answer for every failure (no account probing)."""
    row = conn.execute(select(staff).where(staff.c.email == email.strip().lower())).first()
    now = utcnow()
    if row is None:
        ph.hash(password or "x")  # same work as a real check
        return None
    if not row.active or (row.locked_until and aware(row.locked_until) > now) or not row.password_hash:
        ph.hash(password or "x")
        return None
    try:
        ph.verify(row.password_hash, password or "")
        step = totp_check(row.totp_secret, code, row.totp_last_step)
    except VerificationError:
        step = None
    if step is None:
        failed = row.failed + 1
        conn.execute(staff.update().where(staff.c.id == row.id).values(
            failed=0 if failed >= LOCK_AFTER else failed,
            locked_until=now + LOCK_FOR if failed >= LOCK_AFTER else row.locked_until))
        return None
    conn.execute(staff.update().where(staff.c.id == row.id).values(failed=0, locked_until=None,
                                                                   totp_last_step=step))
    return row


INVITE_TTL = timedelta(hours=24)


def invite_staff(conn: Connection, email: str, name: str, role: str) -> str:
    """Create (or reset) a staff account with no password or authenticator; returns the one-time enrolment token,
    which is only ever emailed to that address. Resetting signs the person out everywhere."""
    raw, now = secrets.token_urlsafe(32), utcnow()
    values = dict(password_hash="", totp_secret="", totp_last_step=0, invite_hash=sha(raw),
                  invite_expires=now + INVITE_TTL, failed=0, locked_until=None, active=True)
    row = conn.execute(select(staff).where(staff.c.email == email)).first()
    if row is None:
        conn.execute(staff.insert().values(email=email, name=name, role=role, created_at=now, **values))
    else:
        conn.execute(staff.update().where(staff.c.id == row.id).values(**values))
        conn.execute(delete(sessions).where(sessions.c.kind == "staff", sessions.c.subject == str(row.id)))
    return raw


def invited(conn: Connection, raw: str):  # noqa: ANN201
    if not raw:
        return None
    row = conn.execute(select(staff).where(staff.c.invite_hash == sha(raw))).first()
    if row is None or not row.active or row.invite_expires is None or aware(row.invite_expires) < utcnow():
        return None
    return row


def accept_invite(conn: Connection, raw: str, password: str, code: str) -> str:
    """Set the password once the person proves the authenticator works. Returns '' or what is wrong."""
    row = invited(conn, raw)
    if row is None or not row.totp_secret:
        return "This link has expired or was already used. Ask the owner for a new one."
    if len(password) < 12:
        return "Use a password of at least 12 characters."
    step = totp_check(row.totp_secret, code, 0)
    if step is None:
        return "That code didn't match. Check the time on your phone and try the newest code."
    conn.execute(staff.update().where(staff.c.id == row.id).values(
        password_hash=ph.hash(password), totp_last_step=step, invite_hash="", invite_expires=None))
    return ""


# -- emailed codes -------------------------------------------------------------------------------------------------

def issue_code(conn: Connection, purpose: str, company_id: str, email: str) -> str:
    code = f"{secrets.randbelow(1_000_000):06d}"
    now = utcnow()
    conn.execute(email_codes.update().where(email_codes.c.purpose == purpose, email_codes.c.company_id == company_id,
                                            email_codes.c.email == email, email_codes.c.used.is_(False))
                 .values(used=True))
    conn.execute(email_codes.insert().values(purpose=purpose, company_id=company_id, email=email,
                                             code_hash=sha(f"{purpose}:{company_id}:{email}:{code}"),
                                             created_at=now, expires_at=now + CODE_TTL))
    return code


def check_code(conn: Connection, purpose: str, company_id: str, email: str, code: str) -> bool:
    row = conn.execute(select(email_codes).where(
        email_codes.c.purpose == purpose, email_codes.c.company_id == company_id, email_codes.c.email == email,
        email_codes.c.used.is_(False)).order_by(email_codes.c.id.desc())).first()
    if row is None or aware(row.expires_at) < utcnow() or row.attempts >= CODE_ATTEMPTS:
        return False
    ok = hmac.compare_digest(row.code_hash, sha(f"{purpose}:{company_id}:{email}:{(code or '').strip()}"))
    conn.execute(email_codes.update().where(email_codes.c.id == row.id).values(
        attempts=row.attempts + 1, used=ok))
    return ok


# -- rate limits (single web process; per key sliding window) --------------------------------------------------------

class RateLimit:
    def __init__(self) -> None:
        self._hits: dict[str, deque[float]] = defaultdict(deque)

    def allow(self, key: str, limit: int, per_seconds: int) -> bool:
        now = time.monotonic()
        q = self._hits[key]
        while q and q[0] <= now - per_seconds:
            q.popleft()
        if len(q) >= limit:
            return False
        q.append(now)
        return True
