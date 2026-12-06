"""Invite and password-reset links by email (VAQARD_FEATURES=email_invites), as Invaq does with Resend.

The link carries a random token; only its HMAC is stored. Invites last 72 hours, resets 30 minutes. A link works once,
and stops working if the password changes or an admin resets it in the meantime (it is tied to token_version).
"Forgot password" always answers the same way, so it never reveals whether an account exists.
"""

import hashlib
import hmac
import logging
import secrets
from datetime import datetime, timedelta, timezone
from typing import Annotated, Literal

from fastapi import BackgroundTasks, Depends, FastAPI, HTTPException, Request, Response
from pydantic import BaseModel, Field

from . import mailer
from .audit import now_iso
from .auth import User, hash_password, password_problem
from .quota import client_ip

log = logging.getLogger("vaqard")
TTL = {"invite": timedelta(hours=72), "reset": timedelta(minutes=30)}

SCHEMA = """
CREATE TABLE IF NOT EXISTS account_tokens (
    hash TEXT PRIMARY KEY, username TEXT NOT NULL, purpose TEXT NOT NULL, token_version INTEGER NOT NULL,
    created_at TEXT NOT NULL, expires_at TEXT NOT NULL, used_at TEXT
);
"""


class ForgotBody(BaseModel):
    login: str = Field(min_length=1, max_length=254)  # username or email


class TokenBody(BaseModel):
    token: str = Field(min_length=20, max_length=100)


class SetPasswordBody(TokenBody):
    password: str = Field(max_length=256)


def _now() -> datetime:
    return datetime.now(timezone.utc)


def register(app: FastAPI, ctx) -> None:
    db, settings = ctx.db, ctx.settings
    with db.lock:
        db.conn.executescript(SCHEMA)

    def digest(token: str) -> str:
        return hmac.new(ctx.keys.jwt_secret, f"link:{token}".encode(), hashlib.sha256).hexdigest()

    def issue(username: str, purpose: Literal["invite", "reset"]) -> str:
        token = secrets.token_urlsafe(32)
        row = db.one("SELECT token_version FROM users WHERE username = ?", (username,))
        with db.tx() as c:
            c.execute("DELETE FROM account_tokens WHERE username = ? AND used_at IS NULL", (username,))  # one live link
            c.execute("INSERT INTO account_tokens VALUES (?,?,?,?,?,?,NULL)",
                      (digest(token), username, purpose, row["token_version"], now_iso(),
                       (_now() + TTL[purpose]).isoformat(timespec="seconds")))
        return token

    def live(token: str):
        row = db.one("SELECT t.*, u.name, u.token_version AS current_version, u.active FROM account_tokens t"
                     " JOIN users u ON u.username = t.username WHERE t.hash = ?", (digest(token),))
        if (row is None or row["used_at"] or not row["active"] or row["token_version"] != row["current_version"]
                or datetime.fromisoformat(row["expires_at"]) < _now()):
            raise HTTPException(410, "This link has expired or was already used. Ask for a new one.")
        return row

    @app.post("/api/users/{username}/invite", status_code=204)
    def invite(username: str, user: Annotated[User, Depends(ctx.require("admin.manage"))]):
        row = db.one("SELECT name, email, active FROM users WHERE username = ?", (username,))
        if row is None:
            raise HTTPException(404, "User not found")
        if not row["active"] or not row["email"]:
            raise HTTPException(422, "Add an email to this active account first")
        ctx.quota.require("invite", f"user:{username}", 5, 86400, "Five invites were sent today. Try tomorrow.")
        link = mailer.app_link(settings, f"set-password?t={issue(username, 'invite')}")
        company = ctx.company() or "your company"
        try:
            mailer.send(settings, row["email"], f"You're invited to {company}'s Vaqard",
                        f"Hi {row['name']},\n\n{user.name} added you to Vaqard, {company}'s encrypted HR document "
                        f"vault. Your username is {username}.\n\nChoose your password here (the link works once, "
                        f"for 72 hours):\n{link}\n\nIf you weren't expecting this, ignore this email.")
        except Exception:  # noqa: BLE001
            log.exception("invite email failed")
            raise HTTPException(502, "The invite email could not be sent. Check the server's mail settings.")
        ctx.audit.record(user.username, user.role, "invite_sent", detail=f"{username}: set-password link emailed")
        return Response(status_code=204)

    def mail_reset(row, link: str) -> None:
        try:
            mailer.send(settings, row["email"], "Reset your Vaqard password",
                        f"Hi {row['name']},\n\nSomeone asked to reset the Vaqard password for {row['username']}.\n"
                        f"Choose a new one here (the link works once, for 30 minutes):\n{link}\n\n"
                        "If it wasn't you, ignore this email: your password stays the same.")
        except Exception:  # noqa: BLE001 - sent after the response, which is the same either way
            log.exception("reset email failed")

    @app.post("/api/auth/forgot", status_code=204)
    def forgot(body: ForgotBody, request: Request, background: BackgroundTasks):
        """Same answer, same speed, whether or not the account exists: the email goes out after the response."""
        login = body.login.strip().lower()
        if ctx.quota.hit("forgot_ip", f"ip:{client_ip(request)}", 10, 3600):
            row = db.one("SELECT username, name, email, role FROM users WHERE active = 1 AND email IS NOT NULL"
                         " AND (username = ? OR email = ?)", (login, login))
            if row and ctx.quota.hit("forgot_user", f"user:{row['username']}", 3, 3600):
                link = mailer.app_link(settings, f"set-password?t={issue(row['username'], 'reset')}")
                background.add_task(mail_reset, dict(row), link)
                ctx.audit.record(row["username"], row["role"], "reset_requested", detail="reset link emailed")
        return Response(status_code=204)

    @app.post("/api/auth/link")
    def check(body: TokenBody):
        row = live(body.token)
        return {"purpose": row["purpose"], "name": row["name"], "username": row["username"]}

    @app.post("/api/auth/set-password", status_code=204)
    def set_password(body: SetPasswordBody):
        row = live(body.token)
        problem = password_problem(body.password, row["username"])
        if problem:
            raise HTTPException(422, problem)
        with db.tx() as c:
            c.execute("UPDATE users SET password_hash = ?, must_change_password = 0, failed_logins = 0,"
                      " locked_until = NULL, token_version = token_version + 1 WHERE username = ?",
                      (hash_password(body.password), row["username"]))
            c.execute("UPDATE account_tokens SET used_at = ? WHERE hash = ?", (now_iso(), row["hash"]))
        role = db.one("SELECT role FROM users WHERE username = ?", (row["username"],))["role"]
        ctx.audit.record(row["username"], role, "password_reset", detail=f"new password set from the emailed "
                         f"{row['purpose']} link; other sessions signed out")
        return Response(status_code=204)
