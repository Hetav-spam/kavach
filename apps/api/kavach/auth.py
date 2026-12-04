"""Login (Argon2id passwords, JWT HS256) and the single role gate used by every route."""
from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

import jwt
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from fastapi import HTTPException

from .db import Database

_ph = PasswordHasher()
# A real hash of a random string, verified on unknown users so timing does not reveal which usernames exist.
_DUMMY_HASH = _ph.hash("kavach-dummy-password-not-used")


def hash_password(password: str) -> str:
    return _ph.hash(password)


@dataclass(frozen=True)
class User:
    username: str
    name: str
    role: str
    department: str
    employee_id: str | None
    permissions: frozenset[str]
    search_scope: str

    def can(self, permission: str) -> bool:
        return permission in self.permissions

    def public(self) -> dict:
        return {
            "username": self.username, "name": self.name, "role": self.role, "department": self.department,
            "employee_id": self.employee_id, "permissions": sorted(self.permissions),
            "search_scope": self.search_scope,
        }


def load_user(db: Database, username: str) -> User | None:
    row = db.one(
        "SELECT u.*, r.permissions, r.search_scope FROM users u JOIN roles r ON r.name = u.role WHERE u.username = ?",
        (username,),
    )
    if row is None:
        return None
    return User(row["username"], row["name"], row["role"], row["department"], row["employee_id"],
                frozenset(json.loads(row["permissions"])), row["search_scope"])


def authenticate(db: Database, username: str, password: str) -> User | None:
    row = db.one("SELECT password_hash FROM users WHERE username = ?", (username,))
    try:
        _ph.verify(row["password_hash"] if row else _DUMMY_HASH, password)
    except VerifyMismatchError:
        return None
    return load_user(db, username) if row else None


def issue_token(user: User, secret: bytes, ttl_minutes: int) -> str:
    now = datetime.now(timezone.utc)
    return jwt.encode({"sub": user.username, "role": user.role, "iat": now,
                       "exp": now + timedelta(minutes=ttl_minutes)}, secret, algorithm="HS256")


def user_from_token(db: Database, token: str, secret: bytes) -> User:
    try:
        claims = jwt.decode(token, secret, algorithms=["HS256"], options={"require": ["sub", "exp"]})
    except jwt.PyJWTError:
        raise HTTPException(401, "Session expired or invalid. Please sign in again.")
    # Role is re-read from the database on every request, so a role change takes effect at once (no drift).
    user = load_user(db, claims["sub"])
    if user is None:
        raise HTTPException(401, "Unknown user")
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
