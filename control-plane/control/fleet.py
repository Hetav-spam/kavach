"""The fleet worker: creates paid companies' servers, and wakes and sleeps them (scale-to-zero).

Runs every minute (control.worker). Each step reads the database, does one idempotent thing per server, and writes
the result back, so two runs in a row or a restart in the middle are harmless. State changes use compare-and-set
UPDATEs, so the wake gate (web process) and the worker never start or stop the same server twice.

Who decides what (production plan §3b, §3c):
- Always on (Enterprise, Enterprise Plus, or the add-on) and an open export window: keep running.
- Office hours: running from 15 minutes before the start; after the end it sleeps once idle for 30 minutes, and
  at the latest 60 minutes after the end (uploads in progress finish first).
- After hours: only through the wake gate with credits. Sleeps 5 minutes after the last activity, or when credits
  run out (warning email at 5 minutes left). Billed per started minute when the session ends.
"""
from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone

from sqlalchemy import select, update
from sqlalchemy.engine import Connection, Engine

from . import cloudinit, credits, hours
from .cloud import Cloud, ServerSpec
from .config import Settings
from .core import company, emails, log_event, sha, subscription, token
from .db import aware, companies, credit_ledger, server_sessions, servers, subscriptions, utcnow
from .mailer import Mailer, notify
from .pricing import PLANS, after_hours_units, rupees
from .signing import Signer

log = logging.getLogger("control.fleet")
OFFICE_IDLE = timedelta(minutes=30)
OFFICE_OVERRUN = timedelta(minutes=60)
AFTER_IDLE = timedelta(minutes=5)
WRITE_GRACE = timedelta(minutes=10)
WARN_MINUTES = 5
RUN_STAGES = ("active", "grace", "read_only")
PROVISION_ALERT_ATTEMPTS = 30


class Fleet:
    def __init__(self, engine: Engine, s: Settings, cloud: Cloud, signer: Signer, mailer: Mailer):
        self.engine, self.s, self.cloud, self.signer, self.mailer = engine, s, cloud, signer, mailer

    # -- provisioning --------------------------------------------------------------------------------------------
    def provision(self) -> None:
        with self.engine.connect() as conn:
            ids = [r.company_id for r in conn.execute(select(servers.c.company_id).where(
                servers.c.state.in_(("creating", "booting"))))]
        for cid in ids:
            try:
                self._provision_one(cid)
            except Exception as exc:  # noqa: BLE001 - recorded, retried next tick
                log.exception("provisioning %s failed", cid)
                with self.engine.begin() as conn:
                    srv = conn.execute(select(servers).where(servers.c.company_id == cid)).first()
                    conn.execute(servers.update().where(servers.c.company_id == cid).values(
                        error=str(exc)[:500], attempts=srv.attempts + 1, updated_at=utcnow()))
                    if srv.attempts + 1 == PROVISION_ALERT_ATTEMPTS:
                        log_event(conn, cid, "provision_stuck", error=str(exc)[:200])
                        notify(conn, self.mailer, cid, "ops:provision_stuck", [self.s.alert_email],
                               "Provisioning stuck", f"Company {cid} could not be provisioned: {exc}")

    def _provision_one(self, cid: str) -> None:
        with self.engine.begin() as conn:
            srv = conn.execute(select(servers).where(servers.c.company_id == cid)).first()
            c = company(conn, cid)
            refs = dict(srv.refs)
            if "boot" not in refs:  # one setup code and provisioning token per server, kept until used
                refs["boot"] = {"setup_code": token(12), "provision_token": token(32)}
                conn.execute(servers.update().where(servers.c.company_id == cid).values(
                    refs=refs, provision_token_hash=sha(refs["boot"]["provision_token"]), updated_at=utcnow()))
        if srv.state == "booting":
            return self._check_ready(cid)
        boot = refs["boot"]
        spec = ServerSpec(cid, c.slug, srv.hostname, srv.ocpus, srv.memory_gb, srv.disk_gb,
                          cloudinit.render(self.s, company_id=cid, hostname=srv.hostname,
                                           setup_code=boot["setup_code"], provision_token=boot["provision_token"],
                                           cp_public_key=self.signer.public_pem(), cloud_ai=c.cloud_ai,
                                           crash_reports=c.crash_reports))
        new_refs, ready, ip = self.cloud.ensure_server(spec, {k: v for k, v in refs.items() if k != "boot"})
        new_refs["boot"] = boot
        with self.engine.begin() as conn:
            values = dict(refs=new_refs, public_ip=ip or srv.public_ip, error="", updated_at=utcnow())
            if ready:
                values["state"] = "booting"
                log_event(conn, cid, "server_created", hostname=srv.hostname, ip=ip)
            conn.execute(servers.update().where(servers.c.company_id == cid).values(**values))

    def _check_ready(self, cid: str) -> None:
        """Ready once the cell agent has registered and reported the app healthy; then email the setup link."""
        with self.engine.begin() as conn:
            srv = conn.execute(select(servers).where(servers.c.company_id == cid)).first()
            if not (srv.agent_key and srv.last_heartbeat):
                return
            now = utcnow()
            conn.execute(servers.update().where(servers.c.company_id == cid).values(state="running", updated_at=now))
            conn.execute(server_sessions.insert().values(company_id=cid, reason="system", started_by="provisioning",
                                                         started_at=now))
            conn.execute(companies.update().where(companies.c.id == cid).values(status="live"))
            c = company(conn, cid)
            code = srv.refs.get("boot", {}).get("setup_code", "")
            sent = notify(conn, self.mailer, cid, "welcome", emails(conn, cid, "owner"),
                          f"Your {self.s.product} vault is ready",
                          f"{c.name}'s private {self.s.product} server is ready.\n\n"
                          f"Open https://{srv.hostname}/app and finish setup with this one-time code:\n\n"
                          f"    {code}\n\nSetup creates your company owner account. At the end you get your "
                          f"Recovery Kit: save it, it is shown once and {self.s.seller_name} never holds a copy.\n\n"
                          f"Bookmark {self.s.public_url}/w/{c.slug}: it wakes your server when it is asleep.\n\n"
                          f"{self.s.seller_name}")
            if sent:
                refs = {k: v for k, v in srv.refs.items() if k != "boot"}
                conn.execute(servers.update().where(servers.c.company_id == cid).values(
                    refs=refs, ready_notified=True))
            log_event(conn, cid, "server_ready", hostname=srv.hostname)

    # -- power ---------------------------------------------------------------------------------------------------
    def power(self, now: datetime | None = None) -> None:
        now = (now or utcnow()).astimezone(timezone.utc)  # stored times are UTC (SQLite keeps no offset)
        with self.engine.connect() as conn:
            ids = [r.company_id for r in conn.execute(select(servers.c.company_id).where(
                servers.c.state.in_(("running", "starting", "stopping", "stopped"))))]
        for cid in ids:
            try:
                self._power_one(cid, now)
            except Exception:  # noqa: BLE001
                log.exception("power step for %s failed", cid)

    def _sync(self, conn: Connection, srv) -> str:  # noqa: ANN001
        if srv.state in ("starting", "stopping"):
            real = self.cloud.state(srv.refs)
            if (srv.state, real) in (("starting", "running"), ("stopping", "stopped")):
                conn.execute(servers.update().where(servers.c.company_id == srv.company_id,
                                                    servers.c.state == srv.state).values(state=real,
                                                                                         updated_at=utcnow()))
                return real
        return srv.state

    def _power_one(self, cid: str, now: datetime) -> None:
        with self.engine.begin() as conn:
            srv = conn.execute(select(servers).where(servers.c.company_id == cid)).first()
            state = self._sync(conn, srv)
            sub, c = subscription(conn, cid), company(conn, cid)
            plan = PLANS[sub.plan]
            sess = open_session(conn, cid)
            export = c.export_until and aware(c.export_until) > now
            if sub.stage not in RUN_STAGES and not export:
                return  # lifecycle owns stopped and deleted companies
            if state == "stopped" and srv.refs.get("resize_to"):
                ocpus, mem = srv.refs["resize_to"]
                self.cloud.resize(srv.refs, ocpus, mem)
                conn.execute(servers.update().where(servers.c.company_id == cid).values(
                    ocpus=ocpus, memory_gb=mem, refs={k: v for k, v in srv.refs.items() if k != "resize_to"}))
                log_event(conn, cid, "resized", ocpus=ocpus, memory_gb=mem)
            always = sub.always_on or not plan.sleeps
            office = hours.in_hours(c.office_hours, now, warmup=True)
            if always or export or office:
                reason = "always_on" if always else "export" if export else "office_hours"
                if sess and sess.reason == "after_hours":  # office hours began: after-hours use ends here
                    close_session(conn, cid, plan, sess, now)
                    sess = None
                if state == "stopped":
                    start(conn, self.cloud, srv, reason, "schedule", now)
                elif state == "running" and sess is None:
                    _open(conn, cid, reason, "schedule", now)
                return
            if state != "running":
                return
            last = max(filter(None, [aware(srv.last_activity), aware(sess.started_at) if sess else None,
                                     aware(srv.updated_at)]))
            idle = now - last
            writing = srv.inflight_writes > 0
            if sess and sess.reason == "after_hours":
                left = minutes_left(conn, cid, plan, sess, now)
                if left is not None and left <= WARN_MINUTES and not sess.warned:
                    conn.execute(server_sessions.update().where(server_sessions.c.id == sess.id)
                                 .values(warned=True))
                    notify(conn, self.mailer, cid, f"credits_low_session:{sess.id}",
                           [sess.started_by] + emails(conn, cid, "owner"),
                           f"{self.s.product}: {max(0, int(left))} minutes of after-hours credits left",
                           "Your company's after-hours credits run out in a few minutes. Save your work: "
                           f"the server will then sleep until office hours. Top up at {self.s.public_url}/billing")
                out = left is not None and left <= 0
                if (idle >= AFTER_IDLE and not writing) or (out and (not writing or idle >= WRITE_GRACE)):
                    stop(conn, self.cloud, srv, plan, sess, now, "credits_out" if out else "idle")
                return
            # office-hours, system or export session that ran past its window
            end = _today_end(c.office_hours, now)
            overrun = end is not None and now - end >= OFFICE_OVERRUN
            if (idle >= OFFICE_IDLE or overrun) and (not writing or idle >= WRITE_GRACE):
                stop(conn, self.cloud, srv, plan, sess, now, "overrun" if overrun else "idle")

    def credit_alerts(self) -> None:
        """Balance at 20%, 10% and 0% of the last pack: email the owner and billing contact once per pack."""
        with self.engine.begin() as conn:
            for r in conn.execute(select(subscriptions.c.company_id).where(
                    subscriptions.c.stage.in_(RUN_STAGES), subscriptions.c.always_on.is_(False))).all():
                cid = r.company_id
                last = conn.execute(select(credit_ledger.c.id, credit_ledger.c.delta).where(
                    credit_ledger.c.company_id == cid, credit_ledger.c.delta > 0)
                    .order_by(credit_ledger.c.id.desc())).first()
                if last is None:
                    continue
                bal = credits.balance(conn, cid)
                for pct in (0, 10, 20):
                    if bal <= last.delta * pct // 100:
                        notify(conn, self.mailer, cid, f"credits:{pct}:{last.id}", emails(conn, cid),
                               f"{self.s.product}: after-hours credits at {pct}%",
                               f"Your company has {max(0, bal) // 100} after-hours credits left"
                               + (" (none: the vault can't be opened after hours)." if bal <= 0 else ".")
                               + f" Top up at {self.s.public_url}/billing")
                        break

    def tick(self) -> None:
        self.provision()
        self.power()
        self.credit_alerts()


def _today_end(oh: dict, now: datetime) -> datetime | None:
    from zoneinfo import ZoneInfo
    local = now.astimezone(ZoneInfo(oh["tz"]))
    w = hours._window(oh, local.date())  # noqa: SLF001
    return w[1] if w and w[1] <= now else None


# -- sessions and power actions, shared with the wake gate ---------------------------------------------------------

def open_session(conn: Connection, cid: str):  # noqa: ANN201
    return conn.execute(select(server_sessions).where(server_sessions.c.company_id == cid,
                                                      server_sessions.c.stopped_at.is_(None))
                        .order_by(server_sessions.c.id.desc())).first()


def _open(conn: Connection, cid: str, reason: str, by: str, now: datetime) -> None:
    conn.execute(server_sessions.insert().values(company_id=cid, reason=reason, started_by=by, started_at=now))


def close_session(conn: Connection, cid: str, plan, sess, now: datetime) -> int:  # noqa: ANN001
    units = 0
    if sess.reason == "after_hours":
        units = after_hours_units((now - aware(sess.started_at)).total_seconds(), plan)
        minutes = round((now - aware(sess.started_at)).total_seconds() / 60)
        units = credits.debit_session(conn, cid, plan, units, sess.id, f"{sess.started_by}, {minutes} min")
        log_event(conn, cid, "after_hours_used", by=sess.started_by, minutes=minutes, credits=rupees(units))
    conn.execute(server_sessions.update().where(server_sessions.c.id == sess.id).values(stopped_at=now, units=units))
    return units


def minutes_left(conn: Connection, cid: str, plan, sess, now: datetime) -> float | None:  # noqa: ANN001
    """Credit minutes left in an after-hours session; None = no limit (monthly cap reached)."""
    so_far = after_hours_units((now - aware(sess.started_at)).total_seconds(), plan)
    charged = credits.chargeable(conn, cid, plan, so_far, now)
    if charged < so_far:
        return None
    return (credits.balance(conn, cid) - charged) / plan.credit_rate


def start(conn: Connection, cloud: Cloud, srv, reason: str, by: str, now: datetime) -> bool:  # noqa: ANN001
    n = conn.execute(update(servers).where(servers.c.company_id == srv.company_id, servers.c.state == "stopped")
                     .values(state="starting", last_activity=now, updated_at=now))
    if n.rowcount != 1:
        return False
    cloud.start(srv.refs)
    _open(conn, srv.company_id, reason, by, now)
    log_event(conn, srv.company_id, "wake", reason=reason, by=by)
    return True


def stop(conn: Connection, cloud: Cloud, srv, plan, sess, now: datetime, why: str) -> bool:  # noqa: ANN001
    n = conn.execute(update(servers).where(servers.c.company_id == srv.company_id, servers.c.state == "running")
                     .values(state="stopping", updated_at=now))
    if n.rowcount != 1:
        return False
    cloud.stop(srv.refs)
    if sess is not None:
        close_session(conn, srv.company_id, plan, sess, now)
    log_event(conn, srv.company_id, "sleep", why=why)
    return True
