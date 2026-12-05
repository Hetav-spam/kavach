"""Email one-time codes for sign-in from a new browser (KAVACH_FEATURES=email_otp).

The password is checked first; then a 6-digit code goes to the account's email and the session token is issued
only after the code is entered. A browser that passed the code is trusted until the account's token_version
changes (password change or reset, sign out everywhere, access change) or TRUST_DAYS pass.
"""
from __future__ import annotations

import hashlib
import hmac
import secrets
import smtplib
import ssl
from datetime import datetime, timedelta, timezone
from email.message import EmailMessage

from .auth import User
from .config import Settings
from .db import Database

CODE_TTL_MINUTES = 10
MAX_ATTEMPTS = 5
MAX_SENDS = 5
RESEND_SECONDS = 60
TRUST_DAYS = 90


class OtpError(Exception):
    def __init__(self, status: int, message: str):
        super().__init__(message)
        self.status, self.message = status, message


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _digest(secret: bytes, value: str) -> str:
    return hmac.new(secret, value.encode(), hashlib.sha256).hexdigest()


def mask_email(email: str) -> str:
    local, _, domain = email.partition("@")
    return f"{local[:1]}{'•' * max(1, min(len(local) - 1, 6))}@{domain}"


def device_trusted(db: Database, secret: bytes, user: User, device_id: str) -> bool:
    if not device_id:
        return False
    row = db.one("SELECT token_version, created_at FROM trusted_devices WHERE username = ? AND device_hash = ?",
                 (user.username, _digest(secret, device_id)))
    return bool(row) and row["token_version"] == user.token_version and \
        datetime.fromisoformat(row["created_at"]) > _now() - timedelta(days=TRUST_DAYS)


def send(settings: Settings, to: str, subject: str, text: str) -> None:
    """Send one plain-text email over SMTP. Tests replace this function."""
    msg = EmailMessage()
    msg["From"], msg["To"], msg["Subject"] = settings.smtp_from, to, subject
    msg.set_content(text)
    ctx = ssl.create_default_context()
    if settings.smtp_tls == "ssl":
        server: smtplib.SMTP = smtplib.SMTP_SSL(settings.smtp_host, settings.smtp_port, timeout=15, context=ctx)
    else:
        server = smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=15)
    with server:
        if settings.smtp_tls == "starttls":
            server.starttls(context=ctx)
        if settings.smtp_user:
            server.login(settings.smtp_user, settings.smtp_password)
        server.send_message(msg)


def _mail_code(settings: Settings, company: str, email: str, code: str) -> None:
    who = company or "your company"
    send(settings, email, f"{code} is your Kavach sign-in code",
         f"Your Kavach sign-in code for {who} is:\n\n    {code}\n\n"
         f"It expires in {CODE_TTL_MINUTES} minutes. If you did not try to sign in, change your password "
         "and tell your admin: someone knows it.\n")


def start(db: Database, settings: Settings, secret: bytes, user: User, email: str, device_id: str,
          company: str) -> str:
    """Create a challenge, email its code and return the challenge id. Raises OtpError if the mail fails."""
    code = f"{secrets.randbelow(10**6):06d}"
    challenge = secrets.token_urlsafe(24)
    now = _now()
    with db.tx() as c:
        c.execute("DELETE FROM login_challenges WHERE expires_at < ? OR username = ?", (now.isoformat(), user.username))
        c.execute("INSERT INTO login_challenges (id, username, code_hash, device_hash, created_at, expires_at,"
                  " last_sent_at) VALUES (?,?,?,?,?,?,?)",
                  (challenge, user.username, _digest(secret, f"{challenge}:{code}"), _digest(secret, device_id),
                   now.isoformat(), (now + timedelta(minutes=CODE_TTL_MINUTES)).isoformat(), now.isoformat()))
    try:
        _mail_code(settings, company, email, code)
    except (OSError, smtplib.SMTPException) as exc:
        with db.tx() as c:
            c.execute("DELETE FROM login_challenges WHERE id = ?", (challenge,))
        raise OtpError(503, "Could not send the sign-in code. Try again later or ask your admin.") from exc
    return challenge


def resend(db: Database, settings: Settings, secret: bytes, challenge: str, email_for, company: str) -> None:
    row = db.one("SELECT * FROM login_challenges WHERE id = ?", (challenge,))
    now = _now()
    if row is None or datetime.fromisoformat(row["expires_at"]) < now:
        raise OtpError(410, "This sign-in has expired. Enter your password again.")
    if row["sends"] >= MAX_SENDS:
        raise OtpError(429, "Too many codes sent. Enter your password again later.")
    wait = RESEND_SECONDS - (now - datetime.fromisoformat(row["last_sent_at"])).total_seconds()
    if wait > 0:
        raise OtpError(429, f"Wait {int(wait) + 1} seconds before asking for another code.")
    code = f"{secrets.randbelow(10**6):06d}"
    with db.tx() as c:
        c.execute("UPDATE login_challenges SET code_hash = ?, sends = sends + 1, attempts = 0, last_sent_at = ?,"
                  " expires_at = ? WHERE id = ?",
                  (_digest(secret, f"{challenge}:{code}"), now.isoformat(),
                   (now + timedelta(minutes=CODE_TTL_MINUTES)).isoformat(), challenge))
    try:
        _mail_code(settings, company, email_for(row["username"]), code)
    except (OSError, smtplib.SMTPException) as exc:
        raise OtpError(503, "Could not send the sign-in code. Try again later or ask your admin.") from exc


def verify(db: Database, secret: bytes, challenge: str, code: str, device_id: str) -> str:
    """Check a code. Returns the username and trusts the device. Raises OtpError (the challenge dies after
    MAX_ATTEMPTS wrong codes, on expiry, or when used from another browser)."""
    row = db.one("SELECT * FROM login_challenges WHERE id = ?", (challenge,))
    now = _now()
    if row is None or datetime.fromisoformat(row["expires_at"]) < now:
        raise OtpError(410, "This code has expired. Enter your password again.")
    if not hmac.compare_digest(row["device_hash"], _digest(secret, device_id)):
        raise OtpError(410, "Open the code on the same browser you signed in from.")
    if not hmac.compare_digest(row["code_hash"], _digest(secret, f"{challenge}:{code.strip()}")):
        with db.tx() as c:
            if row["attempts"] + 1 >= MAX_ATTEMPTS:
                c.execute("DELETE FROM login_challenges WHERE id = ?", (challenge,))
            else:
                c.execute("UPDATE login_challenges SET attempts = attempts + 1 WHERE id = ?", (challenge,))
        if row["attempts"] + 1 >= MAX_ATTEMPTS:
            raise OtpError(429, "Too many wrong codes. Enter your password again.")
        raise OtpError(401, "Wrong code. Check the latest email from Kavach.")
    with db.tx() as c:
        c.execute("DELETE FROM login_challenges WHERE id = ?", (challenge,))
        version = c.execute("SELECT token_version FROM users WHERE username = ?", (row["username"],)).fetchone()
        c.execute("INSERT OR REPLACE INTO trusted_devices VALUES (?,?,?,?)",
                  (row["username"], row["device_hash"], version[0] if version else 0, now.isoformat()))
    return row["username"]
