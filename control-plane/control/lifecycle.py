"""Renewal lifecycle (production plan §4b). Day 0 is the day the paid period ends.

    day -30, -14, -7, -3, -1   renewal reminders (owner + billing contact)
    days 1-7                   grace: full use; reminders on day 1 and day 7
    days 8-29                  read-only (licence says so; the cell agent blocks uploads and new accounts);
                               reminders on days 14, 21, 28, 29: "server shuts down on day 30"
    day 30                     server stopped (compute billing ends; disk kept); notice with the restore link
    days 45, 60, 75, 83, 89    "permanent deletion on day 90"
    day 90                     server, disk and DNS destroyed; signed certificate of deletion emailed

The job is idempotent and catches up after downtime: it computes the stage from today's day number, sends only the
latest reminder that is due (each once), and applies the stage's server action. A support hold pauses everything
for that company. Paying at any point before day 90 renews (see billing.confirm_payment).
"""
from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone

from sqlalchemy import select
from sqlalchemy.engine import Engine

from . import autopay, backups, credits
from .billing import IST
from .cloud import Cloud
from .config import Settings
from .core import company, emails, log_event, subscription
from .db import aware, companies, server_sessions, servers, subscriptions, utcnow
from .fleet import open_session, stop
from .mailer import Mailer, notify
from .pricing import PLANS, rupees
from .signing import Signer

log = logging.getLogger("control.lifecycle")
BEFORE = (-30, -14, -7, -3, -1)
AFTER = (1, 7, 14, 21, 28, 29, 30, 45, 60, 75, 83, 89, 90)
GRACE_END, STOP_DAY, DELETE_DAY = 7, 30, 90


def day_number(period_end: datetime, now: datetime) -> int:
    """Calendar days in India between the end date and today (negative before the end)."""
    return (now.astimezone(IST).date() - aware(period_end).astimezone(IST).date()).days


def stage_for(day: int) -> str:
    if day <= 0:
        return "active"
    if day <= GRACE_END:
        return "grace"
    if day < STOP_DAY:
        return "read_only"
    if day < DELETE_DAY:
        return "stopped"
    return "deleted"


def _message(s: Settings, name: str, slug: str, day: int, end: str, auto: int = 0) -> tuple[str, str]:
    p, bill = s.product, f"{s.public_url}/billing"
    stop_on = "day 30"
    if day < 0 and auto:
        return (f"{p}: AutoPay renews your plan on {end}",
                f"{name}'s {p} plan renews automatically on {end}: Rs {rupees(auto)} will be charged through your "
                f"AutoPay mandate. To change or stop it, go to {bill} or your UPI app before then.")
    if day < 0:
        return (f"{p}: your plan renews on {end} ({-day} day{'s' if day != -1 else ''} left)",
                f"{name}'s {p} plan ends on {end}. Renew by UPI, card or net banking at {bill} so nothing changes.\n"
                f"If it is not renewed: 7 days of grace, then read-only, the server stops on {stop_on} after the end "
                f"date and everything is permanently deleted on day 90.")
    if day in (1, 7):
        return (f"{p}: your plan has expired ({8 - day} day{'s' if day != 7 else ''} of full access left)",
                f"{name}'s {p} plan ended on {end}. Everything still works for now. From day 8 the vault becomes "
                f"read-only (no uploads or new accounts). Renew at {bill}.")
    if day < STOP_DAY:
        return (f"{p}: the server shuts down on day 30 ({STOP_DAY - day} days left)",
                f"{name}'s vault is read-only because the plan ended on {end}. People can still sign in, view, "
                f"download, search and export. On day 30 the server stops. Renew at {bill}.")
    if day == STOP_DAY:
        return (f"{p}: your vault is paused",
                f"{name}'s {p} server was stopped today because the plan ended on {end}. Your data is kept, encrypted, "
                f"until day 90. Renew at {bill} and the server is back within about 10 minutes with everything "
                f"intact. Need your files without renewing? Ask for a one-time 48-hour export window on {bill}.")
    if day < DELETE_DAY:
        return (f"{p}: permanent deletion in {DELETE_DAY - day} days",
                f"{name}'s paused vault will be permanently deleted on day 90 ({DELETE_DAY - day} days from today): "
                f"server, disk and backups. This cannot be undone. Renew or request an export at {bill}.")
    return (f"{p}: certificate of deletion", "")


def run(engine: Engine, s: Settings, cloud: Cloud, signer: Signer, mailer: Mailer,
        now: datetime | None = None) -> None:
    now = (now or utcnow()).astimezone(timezone.utc)
    with engine.connect() as conn:
        ids = [r.company_id for r in conn.execute(select(subscriptions.c.company_id).where(
            subscriptions.c.period_end.is_not(None), subscriptions.c.stage != "deleted"))]
    for cid in ids:
        try:
            _one(engine, s, cloud, signer, mailer, cid, now)
        except Exception:  # noqa: BLE001
            log.exception("lifecycle for %s failed", cid)
    with engine.begin() as conn:  # credit packs older than 12 months
        for cid in ids:
            credits.expire(conn, cid, now)
    daily_summary(engine, s, mailer, now)


def daily_summary(engine: Engine, s: Settings, mailer: Mailer, now: datetime) -> None:
    """From 08:00 IST: yesterday's after-hours use (who, when, minutes, credits) to the owner, if there was any."""
    local = now.astimezone(IST)
    if local.hour < 8:
        return
    day_start = local.replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(days=1)
    day_end = day_start + timedelta(days=1)
    with engine.begin() as conn:
        rows = conn.execute(select(server_sessions).where(
            server_sessions.c.reason == "after_hours", server_sessions.c.stopped_at.is_not(None),
            server_sessions.c.started_at >= day_start, server_sessions.c.started_at < day_end)
            .order_by(server_sessions.c.company_id, server_sessions.c.started_at)).all()
        by: dict[str, list] = {}
        for r in rows:
            by.setdefault(r.company_id, []).append(r)
        for cid, sess in by.items():
            lines = [f"- {x.started_by}: {aware(x.started_at).astimezone(IST).strftime('%H:%M')}, "
                     f"{round((aware(x.stopped_at) - aware(x.started_at)).total_seconds() / 60)} min, "
                     f"{x.units / 100:g} credits" for x in sess]
            notify(conn, mailer, cid, f"after_hours_summary:{day_start.date().isoformat()}", emails(conn, cid, "owner"),
                   f"{s.product}: after-hours use on {day_start.strftime('%-d %b')}",
                   "After-hours use of your vault yesterday:\n\n" + "\n".join(lines)
                   + f"\n\nCredits left: {credits.balance(conn, cid) // 100}. Billing: {s.public_url}/billing")


def _one(engine: Engine, s: Settings, cloud: Cloud, signer: Signer, mailer: Mailer, cid: str, now: datetime) -> None:
    with engine.begin() as conn:
        c, sub = company(conn, cid), subscription(conn, cid)
        if c.hold:
            return
        day = day_number(sub.period_end, now)
        new = stage_for(day)
        end_text = aware(sub.period_end).astimezone(IST).strftime("%-d %b %Y")
        due = [d for d in (BEFORE + AFTER) if d <= day]
        if due and day - due[-1] < 15:  # the latest reminder only; don't send stale ones after a long outage
            d = due[-1]
            key = f"lifecycle:{d}:{aware(sub.period_end).date().isoformat()}"
            ap = autopay.current(conn, cid)
            auto = ap.amount if ap and ap.status in ("authenticated", "active") else 0
            subj, body = _message(s, c.name, c.slug, d, end_text, auto)
            if d != DELETE_DAY:
                notify(conn, mailer, cid, key, emails(conn, cid), subj, body)
        if new != sub.stage and _rank(new) > _rank(sub.stage) and new != "deleted":  # _delete sets that when done
            conn.execute(subscriptions.update().where(subscriptions.c.company_id == cid).values(
                stage=new, updated_at=now))
            log_event(conn, cid, f"stage_{new}", day=day)
        srv = conn.execute(select(servers).where(servers.c.company_id == cid)).first()
        export = c.export_until and aware(c.export_until) > now
        if new == "stopped" and srv and srv.state == "running" and not export:
            stop(conn, cloud, srv, PLANS[sub.plan], open_session(conn, cid), now, "plan_expired")
    if new == "deleted":
        _delete(engine, s, cloud, signer, mailer, cid, now)


_ORDER = ["pending", "active", "grace", "read_only", "stopped", "deleted"]


def _rank(stage: str) -> int:
    return _ORDER.index(stage)


def _delete(engine: Engine, s: Settings, cloud: Cloud, signer: Signer, mailer: Mailer, cid: str,
            now: datetime) -> None:
    """Destroy the server step by step; when done, mark deleted and email the signed certificate."""
    with engine.begin() as conn:
        backups.purge(conn, cloud, cid)  # backups first: a cloud error raises and the next run retries
    with engine.begin() as conn:
        srv = conn.execute(select(servers).where(servers.c.company_id == cid)).first()
        if srv and srv.state != "deleted":
            refs, done = cloud.destroy(srv.refs)
            conn.execute(servers.update().where(servers.c.company_id == cid).values(
                refs=refs, state="deleted" if done else "deleting", updated_at=now))
            if not done:
                return
        c, sub = company(conn, cid), subscription(conn, cid)
        cert = signer.sign({"type": "certificate_of_deletion", "company_id": cid, "company": c.name,
                            "server": srv.hostname if srv else "", "deleted_at": now.isoformat(),
                            "what": "server, boot volume (all documents, database and keys on it), every backup, reserved IP, "
                                    "DNS",
                            "kept": "billing records and invoices (tax law, 8 years), this certificate",
                            "issuer": s.seller_name})
        conn.execute(subscriptions.update().where(subscriptions.c.company_id == cid).values(stage="deleted",
                                                                                            updated_at=now))
        conn.execute(companies.update().where(companies.c.id == cid).values(status="deleted"))
        log_event(conn, cid, "deleted", certificate=cert)
        notify(conn, mailer, cid, "certificate_of_deletion", emails(conn, cid),
               f"{s.product}: certificate of deletion",
               f"{c.name}'s {s.product} server was permanently deleted on "
               f"{now.astimezone(IST).strftime('%-d %b %Y')}: the server, its disk (all documents, the database and "
               f"the keys on it), every backup of it, its address and DNS name. Billing records are kept as tax law requires.\n\n"
               f"Signed certificate (verify with {s.public_url}/.well-known/vaqard-signing-key.pem):\n\n{cert}\n\n"
               f"{s.seller_name}")


def delete_now(engine: Engine, s: Settings, cloud: Cloud, signer: Signer, mailer: Mailer, cid: str,
               by: str) -> None:
    """Owner's signed request to skip to deletion (after the paid period or on cancellation)."""
    with engine.begin() as conn:
        log_event(conn, cid, "delete_requested", by=by)
        srv = conn.execute(select(servers).where(servers.c.company_id == cid)).first()
        if srv and srv.state == "running":
            sub = subscription(conn, cid)
            stop(conn, cloud, srv, PLANS[sub.plan], open_session(conn, cid), utcnow(), "deletion")
        conn.execute(subscriptions.update().where(subscriptions.c.company_id == cid).values(
            period_end=utcnow() - timedelta(days=DELETE_DAY + 1), updated_at=utcnow()))
