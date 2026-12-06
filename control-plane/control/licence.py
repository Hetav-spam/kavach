"""Signed licences for company servers, read by the cell agent on every heartbeat.

The licence carries what the company's server must enforce locally: plan, seats, lifecycle stage (read-only from
day 8 after an unpaid end date) and banners. It stays valid for 14 days, so an outage on Harkeswanen's side never
locks a company out (production plan §4).
"""
from __future__ import annotations

from datetime import datetime, timedelta

from sqlalchemy.engine import Connection

from .billing import period_end_text
from .core import company, subscription
from .db import aware, utcnow
from .lifecycle import day_number
from .signing import Signer

VALID = timedelta(days=14)


def banner(sub, now) -> dict | None:  # noqa: ANN001
    if sub.period_end is None:
        return None
    day = day_number(sub.period_end, now)
    end = period_end_text(sub.period_end)
    if -7 <= day <= 0:
        return {"level": "info", "admins_only": True, "text": f"Your plan renews on {end}. Renew on the billing page."}
    if 1 <= day <= 7:
        return {"level": "warning", "admins_only": False,
                "text": f"The plan ended on {end}. The vault becomes read-only in {8 - day} day(s)."}
    if day >= 8:
        return {"level": "danger", "admins_only": False,
                "text": f"Read-only: the plan ended on {end}. The server shuts down on day 30. Ask your owner to renew."}
    return None


def issue(conn: Connection, signer: Signer, company_id: str, now: datetime | None = None) -> str:
    c, sub = company(conn, company_id), subscription(conn, company_id)
    now = now or utcnow()
    return signer.sign({
        "v": 1, "company_id": c.id, "slug": c.slug, "company": c.name, "plan": sub.plan, "seats": sub.seats,
        "stage": sub.stage, "read_only": sub.stage in ("read_only", "stopped"),
        "period_end": aware(sub.period_end).isoformat() if sub.period_end else None,
        "always_on": sub.always_on, "office_hours": c.office_hours, "banner": banner(sub, now),
        "issued_at": now.isoformat(), "valid_until": (now + VALID).isoformat(),
    })
