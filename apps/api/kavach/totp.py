"""Two-factor sign-in with an authenticator app (TOTP, RFC 6238: 6 digits, 30 s, SHA-1, as every app expects).

Required for accounts that can manage the company (admin.manage) unless KAVACH_ADMIN_2FA=0; any other user may turn
it on from Account. The secret is stored encrypted (AES-256-GCM, key derived from the master key, bound to the
username); each code works once (the last used time step is kept); ten one-time backup codes are shown at enrolment
and stored only as HMAC hashes. Sign-in: password (and the email code, if on) → short-lived signed challenge → code.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import io
import json
import os
import secrets
import struct
import time
from datetime import datetime, timedelta, timezone
from urllib.parse import quote

import jwt
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

STEP, DIGITS, WINDOW = 30, 6, 1          # accept the previous and next 30 s step for clock drift
CHALLENGE_MINUTES = 5
BACKUP_CODES = 10


def _keys(jwt_secret: bytes) -> tuple[bytes, bytes]:
    seal = hmac.new(jwt_secret, b"kavach-totp-seal", hashlib.sha256).digest()
    mac = hmac.new(jwt_secret, b"kavach-totp-backup", hashlib.sha256).digest()
    return seal, mac


def new_secret() -> str:
    return base64.b32encode(secrets.token_bytes(20)).decode().rstrip("=")


def seal(jwt_secret: bytes, username: str, secret_b32: str) -> str:
    nonce = os.urandom(12)
    blob = nonce + AESGCM(_keys(jwt_secret)[0]).encrypt(nonce, secret_b32.encode(), username.encode())
    return base64.b64encode(blob).decode()


def unseal(jwt_secret: bytes, username: str, sealed: str) -> str:
    blob = base64.b64decode(sealed)
    return AESGCM(_keys(jwt_secret)[0]).decrypt(blob[:12], blob[12:], username.encode()).decode()


def code_at(secret_b32: str, step: int) -> str:
    key = base64.b32decode(secret_b32 + "=" * (-len(secret_b32) % 8))
    digest = hmac.new(key, struct.pack(">Q", step), hashlib.sha1).digest()
    offset = digest[-1] & 0x0F
    value = struct.unpack(">I", digest[offset:offset + 4])[0] & 0x7FFFFFFF
    return f"{value % 10 ** DIGITS:0{DIGITS}d}"


def match_step(secret_b32: str, code: str, last_step: int, now: float | None = None) -> int | None:
    """Return the time step the code belongs to, or None. A step at or before `last_step` never matches (no replay)."""
    code = code.strip().replace(" ", "")
    if not (code.isdigit() and len(code) == DIGITS):
        return None
    current = int((time.time() if now is None else now) // STEP)
    for step in range(current - WINDOW, current + WINDOW + 1):
        if step > last_step and hmac.compare_digest(code_at(secret_b32, step), code):
            return step
    return None


def otpauth_uri(secret_b32: str, username: str, issuer: str) -> str:
    label = quote(f"{issuer}:{username}")
    return f"otpauth://totp/{label}?secret={secret_b32}&issuer={quote(issuer)}&algorithm=SHA1&digits={DIGITS}&period={STEP}"


def qr_svg_data_uri(text: str) -> str:
    import segno  # pure Python, only loaded for enrolment

    out = io.BytesIO()
    segno.make(text, error="m").save(out, kind="svg", scale=5, border=2, dark="#0b1f3a", light="#ffffff")
    return "data:image/svg+xml;base64," + base64.b64encode(out.getvalue()).decode()


def new_backup_codes(jwt_secret: bytes) -> tuple[list[str], str]:
    """Ten codes like 'k7f3-9q2m' for the person, and their HMAC hashes (JSON) for the database."""
    alphabet = "abcdefghjkmnpqrstuvwxyz23456789"
    codes = ["-".join("".join(secrets.choice(alphabet) for _ in range(4)) for _ in range(2)) for _ in range(BACKUP_CODES)]
    return codes, json.dumps([_backup_hash(jwt_secret, c) for c in codes])


def _backup_hash(jwt_secret: bytes, code: str) -> str:
    return hmac.new(_keys(jwt_secret)[1], code.strip().lower().replace(" ", "").encode(), hashlib.sha256).hexdigest()


def use_backup_code(jwt_secret: bytes, stored_json: str | None, code: str) -> str | None:
    """If `code` is an unused backup code, return the remaining hashes (JSON) with it removed; else None."""
    hashes = json.loads(stored_json or "[]")
    wanted = _backup_hash(jwt_secret, code)
    for h in hashes:
        if hmac.compare_digest(h, wanted):
            return json.dumps([x for x in hashes if x != h])
    return None


def issue_challenge(jwt_secret: bytes, username: str, token_version: int, via: str) -> str:
    now = datetime.now(timezone.utc)
    return jwt.encode({"sub": username, "purpose": "totp", "ver": token_version, "via": via, "iat": now,
                       "exp": now + timedelta(minutes=CHALLENGE_MINUTES)}, jwt_secret, algorithm="HS256")


def read_challenge(jwt_secret: bytes, challenge: str) -> dict | None:
    try:
        claims = jwt.decode(challenge, jwt_secret, algorithms=["HS256"], options={"require": ["sub", "exp"]})
    except jwt.PyJWTError:
        return None
    return claims if claims.get("purpose") == "totp" else None
