"""Nightly encrypted backups of company servers: upload links, tracking, retention, alerts and deletion.

The company server encrypts its own backup (cellagent/backup.py, key derived from its master key, which never
leaves it) and uploads it straight to Object Storage in the backup region through a write-only link valid for one
object and two hours. Harkeswanen stores files it cannot read.

- The server's timer runs at 20:00 UTC (01:30 IST). A server asleep at that time backs up when it next starts.
- Kept: 30 days of backups, and always the newest one.
- Ops is alerted when a server has been up for 2 hours since a run was due and no backup arrived.
- On day 90 (or when the owner deletes early) every backup is deleted before the certificate of deletion is issued.
"""
from __future__ import annotations

import logging
from datetime import datetime, timedelta

from sqlalchemy import select
from sqlalchemy.engine import Connection, Engine

from .cloud import Cloud
from .config import Settings
from .core import log_event
from .db import aware, backups, server_sessions, servers, subscriptions, utcnow
from .mailer import Mailer, notify

log = logging.getLogger("control.backups")
KEEP_DAYS, LINK_HOURS, RUN_HOUR_UTC, GRACE = 30, 2, 20, timedelta(hours=2)
LIVE_STAGES = ("active", "grace", "read_only")


def start(conn: Connection, cloud: Cloud, cid: str, now: datetime | None = None) -> dict:
    now = now or utcnow()
    obj = f"{cid}/{now.strftime('%Y%m%dT%H%M%SZ')}.vbk"
    url, link = cloud.backup_upload_url(obj, now + timedelta(hours=LINK_HOURS))
    conn.execute(backups.insert().values(company_id=cid, object=obj, status="uploading", par=link, size=0,
                                         sha256="", created_at=now))
    return {"object": obj, "url": url}


def uploads_today(conn: Connection, cid: str, now: datetime) -> int:
    return len(conn.execute(select(backups.c.id).where(backups.c.company_id == cid,
                                                       backups.c.created_at > now - timedelta(days=1))).all())


def done(conn: Connection, cloud: Cloud, cid: str, obj: str, size: int, sha256: str) -> bool:
    row = conn.execute(select(backups).where(backups.c.object == obj, backups.c.company_id == cid)).first()
    if row is None or row.status != "uploading":
        return False
    if row.par:
        cloud.backup_link_delete(row.par)
    conn.execute(backups.update().where(backups.c.id == row.id).values(
        status="done", size=size, sha256=sha256, par="", finished_at=utcnow()))
    return True


def _remove(conn: Connection, cloud: Cloud, row, status: str) -> None:  # noqa: ANN001
    if row.par:
        cloud.backup_link_delete(row.par)
    cloud.backup_delete(row.object)
    conn.execute(backups.update().where(backups.c.id == row.id).values(status=status, par=""))


def purge(conn: Connection, cloud: Cloud, cid: str) -> int:
    """Delete every backup of a company (deletion day). Raises on a cloud error so the caller retries."""
    rows = conn.execute(select(backups).where(backups.c.company_id == cid, backups.c.status != "deleted")).all()
    for r in rows:
        _remove(conn, cloud, r, "deleted")
    if rows:
        log_event(conn, cid, "backups_deleted", count=len(rows))
    return len(rows)


def last_done(conn: Connection, cid: str):  # noqa: ANN201
    return conn.execute(select(backups).where(backups.c.company_id == cid, backups.c.status == "done")
                        .order_by(backups.c.finished_at.desc())).first()


def _due_after(t: datetime) -> datetime:
    due = t.replace(hour=RUN_HOUR_UTC, minute=0, second=0, microsecond=0)
    return due if due > t else due + timedelta(days=1)


def _uptime_since(conn: Connection, cid: str, since: datetime, now: datetime) -> timedelta:
    total = timedelta()
    for s in conn.execute(select(server_sessions).where(server_sessions.c.company_id == cid)):
        a, b = max(aware(s.started_at), since), min(aware(s.stopped_at) or now, now)
        if b > a:
            total += b - a
    return total


def housekeeping(engine: Engine, s: Settings, cloud: Cloud, mailer: Mailer, now: datetime | None = None) -> None:
    """Hourly: retention, abandoned uploads, and an ops alert for overdue backups."""
    now = now or utcnow()
    with engine.connect() as conn:
        cids = [r.company_id for r in conn.execute(
            select(servers.c.company_id).join(subscriptions, subscriptions.c.company_id == servers.c.company_id)
            .where(servers.c.state.in_(("running", "starting", "stopping", "stopped")),
                   subscriptions.c.stage.in_(LIVE_STAGES)))]
        has_backups = {r.company_id for r in conn.execute(
            select(backups.c.company_id).where(backups.c.status.in_(("done", "uploading"))).distinct())}
    for cid in sorted(set(cids) | has_backups):
        try:
            with engine.begin() as conn:
                _one(conn, s, cloud, mailer, cid, now, live=cid in cids)
        except Exception:  # noqa: BLE001 - one company's storage error must not stop the rest
            log.exception("backup housekeeping failed for %s", cid)


def _one(conn: Connection, s: Settings, cloud: Cloud, mailer: Mailer, cid: str, now: datetime, live: bool) -> None:
    for r in conn.execute(select(backups).where(backups.c.company_id == cid, backups.c.status == "uploading",
                                                backups.c.created_at < now - timedelta(hours=LINK_HOURS + 1))).all():
        _remove(conn, cloud, r, "failed")
        log_event(conn, cid, "backup_failed", object=r.object)
    newest = last_done(conn, cid)
    for r in conn.execute(select(backups).where(backups.c.company_id == cid, backups.c.status == "done",
                                                backups.c.finished_at < now - timedelta(days=KEEP_DAYS))).all():
        if newest is None or r.id != newest.id:
            _remove(conn, cloud, r, "deleted")
    if not live:
        return
    srv = conn.execute(select(servers).where(servers.c.company_id == cid)).first()
    since = aware(newest.finished_at) if newest else aware(srv.created_at)
    if _uptime_since(conn, cid, _due_after(since), now) >= GRACE:
        notify(conn, mailer, cid, f"ops:backup_overdue:{cid}:{newest.id if newest else 0}", [s.alert_email],
               "Company server backup overdue",
               f"Company {cid} ({srv.hostname}): no backup since "
               f"{since.strftime('%Y-%m-%d %H:%M UTC') if newest else 'it was created'}, although the server has "
               f"been up for 2 hours since a nightly run was due. Check `systemctl status vaqard-backup.timer` and "
               f"`journalctl -u vaqard-backup` on the server (runbook control-plane.md, Backups).")
