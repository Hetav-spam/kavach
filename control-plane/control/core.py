"""Small shared helpers: lifecycle event log, company lookups, dates."""
from __future__ import annotations

import calendar
import hashlib
import re
import secrets
from datetime import datetime

from sqlalchemy import select
from sqlalchemy.engine import Connection

from .db import companies, contacts, lifecycle_events, subscriptions, utcnow

SLUG = re.compile(r"[^a-z0-9]+")
EMAIL = re.compile(r"^[^@\s]{1,64}@[^@\s]{1,189}\.[^@\s]{2,63}$")
GSTIN = re.compile(r"^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][1-9A-Z]Z[0-9A-Z]$")
RESERVED = {"www", "api", "cp", "admin", "staff", "app", "mail", "status", "glitchtip", "vaqard", "kavach"}


def log_event(conn: Connection, company_id: str, event: str, **detail) -> None:
    conn.execute(lifecycle_events.insert().values(company_id=company_id, ts=utcnow(), event=event, detail=detail))


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def token(nbytes: int = 24) -> str:
    return secrets.token_urlsafe(nbytes)


def add_months(dt: datetime, months: int) -> datetime:
    m = dt.month - 1 + months
    y, m = dt.year + m // 12, m % 12 + 1
    return dt.replace(year=y, month=m, day=min(dt.day, calendar.monthrange(y, m)[1]))


def unique_slug(conn: Connection, name: str) -> str:
    base = SLUG.sub("-", name.lower()).strip("-")[:30].strip("-") or "company"
    if base in RESERVED:
        base = f"{base}-co"
    slug, n = base, 1
    while conn.execute(select(companies.c.id).where(companies.c.slug == slug)).first():
        n += 1
        slug = f"{base}-{n}"
    return slug


def company(conn: Connection, company_id: str):  # noqa: ANN201
    return conn.execute(select(companies).where(companies.c.id == company_id)).first()


def subscription(conn: Connection, company_id: str):  # noqa: ANN201
    return conn.execute(select(subscriptions).where(subscriptions.c.company_id == company_id)).first()


def emails(conn: Connection, company_id: str, *kinds: str) -> list[str]:
    kinds = kinds or ("owner", "billing")
    rows = conn.execute(select(contacts.c.email).where(contacts.c.company_id == company_id,
                                                       contacts.c.kind.in_(kinds))).all()
    return sorted({r.email for r in rows})


def fy(dt: datetime) -> str:
    """Indian financial year, e.g. 2026-27 for 6 Dec 2026."""
    start = dt.year if dt.month >= 4 else dt.year - 1
    return f"{start}-{(start + 1) % 100:02d}"
