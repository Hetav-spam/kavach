"""After-hours credits: an append-only ledger (1 credit = Rs 1, stored in paise).

Grants come from prepaid packs (valid 12 months); use is posted when an after-hours session ends, per started minute.
A company never pays more for after-hours use in a calendar month than its Always-on price: once the month's use
reaches that cap, the rest of the month is free (production plan §3c).
"""
from __future__ import annotations

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from sqlalchemy import func, select
from sqlalchemy.engine import Connection

from .db import aware, credit_ledger, utcnow
from .pricing import CREDIT_VALID_DAYS, Plan

IST = ZoneInfo("Asia/Kolkata")


def balance(conn: Connection, company_id: str) -> int:
    return int(conn.execute(select(func.coalesce(func.sum(credit_ledger.c.delta), 0))
                            .where(credit_ledger.c.company_id == company_id)).scalar_one())


def grant(conn: Connection, company_id: str, units: int, ref: str, note: str = "", reason: str = "pack",
          valid_days: int | None = CREDIT_VALID_DAYS) -> None:
    now = utcnow()
    conn.execute(credit_ledger.insert().values(
        company_id=company_id, ts=now, delta=units, reason=reason, ref=ref, note=note,
        expires_at=now + timedelta(days=valid_days) if valid_days else None))


def month_start(now: datetime) -> datetime:
    local = now.astimezone(IST)
    return local.replace(day=1, hour=0, minute=0, second=0, microsecond=0)


def used_this_month(conn: Connection, company_id: str, now: datetime) -> int:
    return -int(conn.execute(select(func.coalesce(func.sum(credit_ledger.c.delta), 0)).where(
        credit_ledger.c.company_id == company_id, credit_ledger.c.reason == "after_hours",
        credit_ledger.c.ts >= month_start(now))).scalar_one())


def chargeable(conn: Connection, company_id: str, plan: Plan, units: int, now: datetime) -> int:
    """Units actually charged after the monthly cap."""
    if plan.always_on_price <= 0:
        return units
    room = max(0, plan.always_on_price - used_this_month(conn, company_id, now))
    return min(units, room)


def debit_session(conn: Connection, company_id: str, plan: Plan, units: int, session_id: int, note: str) -> int:
    now = utcnow()
    charged = min(chargeable(conn, company_id, plan, units, now), max(0, balance(conn, company_id)))
    if charged > 0:
        conn.execute(credit_ledger.insert().values(company_id=company_id, ts=now, delta=-charged,
                                                   reason="after_hours", ref=f"session:{session_id}", note=note))
    return charged


def expire(conn: Connection, company_id: str, now: datetime | None = None) -> int:
    """Post an expiry entry for whatever is left of each pack past its 12 months (oldest credits are used first)."""
    now = now or utcnow()
    rows = conn.execute(select(credit_ledger).where(credit_ledger.c.company_id == company_id)
                        .order_by(credit_ledger.c.ts, credit_ledger.c.id)).all()
    left: dict[int, int] = {}          # grant id -> unused units, in grant order (dicts keep insertion order)
    expiry: dict[int, datetime | None] = {}
    for r in rows:                     # replay history: each use eats the oldest grant still alive at that time
        if r.delta > 0:
            left[r.id], expiry[r.id] = r.delta, aware(r.expires_at)
        elif r.reason == "expiry":
            left[int(r.ref.split(":")[1])] = 0
        else:
            need = -r.delta
            for gid in left:
                if need <= 0:
                    break
                take = min(left[gid], need)
                left[gid] -= take
                need -= take
    expired = 0
    for gid, units in left.items():
        exp = expiry[gid]
        if exp and exp <= now and units > 0:
            conn.execute(credit_ledger.insert().values(company_id=company_id, ts=now, delta=-units, reason="expiry",
                                                       ref=f"grant:{gid}", note="pack expired after 12 months"))
            expired += units
    return expired
