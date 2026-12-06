"""Login (Argon2id passwords, JWT HS256) and the single role gate used by every route."""
from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

import jwt
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from fastapi import HTTPException

from . import access
from .db import Database

_ph = PasswordHasher()
# A real hash of a random string, verified on unknown users so timing does not reveal which usernames exist.
_DUMMY_HASH = _ph.hash("kavach-dummy-password-not-used")


MAX_FAILED_LOGINS = 5
LOCKOUT_MINUTES = 15
MIN_PASSWORD_LENGTH = 10


def hash_password(password: str) -> str:
    return _ph.hash(password)


def password_problem(password: str, username: str = "") -> str | None:
    """Server-side password policy (NIST SP 800-63B style: length over composition rules)."""
    if len(password) < MIN_PASSWORD_LENGTH:
        return f"Password must be at least {MIN_PASSWORD_LENGTH} characters"
    if len(password) > 256:
        return "Password is too long"
    if username and username.lower() in password.lower():
        return "Password must not contain the username"
    if len(set(password)) < 4:
        return "Password is too repetitive"
    return None


@dataclass(frozen=True)
class User:
    username: str
    name: str
    role: str
    department: str
    employee_id: str | None
    permissions: frozenset[str]
    search_scope: str
    must_change_password: bool = False
    token_version: int = 0
    rank: int = 0           # the role's level on the company's ladder (access.py), higher is more senior
    role_label: str = ""
    approvals: frozenset[str] = frozenset()  # actions this role does only with an approved ticket (access.py)
    totp_enabled: bool = False

    def can(self, permission: str) -> bool:
        return permission in self.permissions

    def public(self) -> dict:
        return {
            "username": self.username, "name": self.name, "role": self.role, "department": self.department,
            "employee_id": self.employee_id, "permissions": sorted(self.permissions),
            "search_scope": self.search_scope, "must_change_password": self.must_change_password,
            "role_label": self.role_label or self.role, "rank": self.rank, "approvals": sorted(self.approvals),
            "totp_enabled": self.totp_enabled,
        }


def load_user(db: Database, username: str) -> User | None:
    row = db.one(
        "SELECT u.*, r.permissions, r.search_scope, r.rank, r.label, r.approvals FROM users u JOIN roles r ON r.name = u.role"
        " WHERE u.username = ? AND u.active = 1",
        (username,),
    )
    if row is None:
        return None
    return User(row["username"], row["name"], row["role"], row["department"], row["employee_id"],
                frozenset(json.loads(row["permissions"])), row["search_scope"], bool(row["must_change_password"]),
                row["token_version"], row["rank"] or 0, row["label"] or row["role"],
                access.effective_approvals(row["approvals"], row["approvals_override"],
                                           frozenset(json.loads(row["permissions"]))),
                bool(row["totp_secret"]))


class LoginRefused(Exception):
    """Wrong credentials, inactive account or temporary lockout. `reason` goes to the audit log, never to the client."""

    def __init__(self, reason: str, locked: bool = False):
        super().__init__(reason)
        self.reason, self.locked = reason, locked


def authenticate(db: Database, username: str, password: str) -> User:
    """Verify a password. Raises LoginRefused. Locks the account for LOCKOUT_MINUTES after MAX_FAILED_LOGINS."""
    row = db.one("SELECT password_hash, active, failed_logins, locked_until FROM users WHERE username = ?", (username,))
    now = datetime.now(timezone.utc)
    if row and row["locked_until"] and datetime.fromisoformat(row["locked_until"]) > now:
        raise LoginRefused("account locked", locked=True)
    try:
        _ph.verify(row["password_hash"] if row else _DUMMY_HASH, password)
    except VerifyMismatchError:
        if row:
            failed = row["failed_logins"] + 1
            locked = (now + timedelta(minutes=LOCKOUT_MINUTES)).isoformat() if failed >= MAX_FAILED_LOGINS else None
            with db.tx() as c:
                c.execute("UPDATE users SET failed_logins = ?, locked_until = ? WHERE username = ?",
                          (0 if locked else failed, locked, username))
            if locked:
                raise LoginRefused(f"wrong password; locked for {LOCKOUT_MINUTES} min", locked=True)
        raise LoginRefused("wrong password" if row else "unknown user")
    if not row["active"]:
        raise LoginRefused("account deactivated")
    if row["failed_logins"] or row["locked_until"]:
        with db.tx() as c:
            c.execute("UPDATE users SET failed_logins = 0, locked_until = NULL WHERE username = ?", (username,))
    user = load_user(db, username)
    if user is None:
        raise LoginRefused("role missing")
    return user


def issue_token(user: User, secret: bytes, ttl_minutes: int) -> str:
    now = datetime.now(timezone.utc)
    return jwt.encode({"sub": user.username, "role": user.role, "ver": user.token_version, "iat": now,
                       "exp": now + timedelta(minutes=ttl_minutes)}, secret, algorithm="HS256")


def user_from_token(db: Database, token: str, secret: bytes) -> User:
    try:
        claims = jwt.decode(token, secret, algorithms=["HS256"], options={"require": ["sub", "exp"]})
    except jwt.PyJWTError:
        raise HTTPException(401, "Session expired or invalid. Please sign in again.")
    if claims.get("purpose"):  # a two-factor challenge (totp.py) is signed with the same key but is never a session
        raise HTTPException(401, "Session expired or invalid. Please sign in again.")
    # Role is re-read from the database on every request, so a role change takes effect at once (no drift).
    user = load_user(db, claims["sub"])
    if user is None:
        raise HTTPException(401, "Account not found or deactivated")
    # Password change, reset or "sign out everywhere" bumps token_version and invalidates older tokens.
    if claims.get("ver", 0) != user.token_version:
        raise HTTPException(401, "Session ended. Please sign in again.")
    return user


def visible_clause(user: User, alias: str = "d") -> tuple[str, tuple]:
    """SQL condition limiting documents to the user's scope. Used for listing, opening AND searching."""
    if user.search_scope == "all":
        return "1=1", ()
    if user.search_scope == "dept":
        # HR sees their department plus their own personal documents.
        return f"({alias}.department = ? OR {alias}.owner_employee_id = ?)", (user.department, user.employee_id or "")
    return f"{alias}.owner_employee_id = ?", (user.employee_id or "",)


def can_open(db: Database, user: User, doc_id: str) -> bool:
    """The role gate for one document: used by view/download/retype (403 when False) and by the live proofs."""
    cond, params = visible_clause(user, "d")
    return db.one(f"SELECT 1 FROM documents d WHERE d.id = ? AND {cond}", (doc_id, *params)) is not None
