"""Decoy files and insider alerts (VAQARD_FEATURES=insider_alerts).

Two kinds of alarm, both read only what Kavach already records:

* **Decoy files.** An admin marks an uploaded file (for example a fake "Salary revisions FY27.pdf") as a decoy. Nobody
  has a reason to open it, so any view or download raises a high alert at once, and a decoy showing up in someone's
  search results raises a medium one.
* **Behaviour rules** over the audit log, checked after every file access and refusal: bulk downloads, a burst of
  refusals, file access outside office hours, and one person opening salary files of many different employees.

Each alert is stored, written to the audit log (action ``alert``) and emailed to admins when SMTP is set. The email
names the rule and the account only: no file names or contents leave the server.
"""
from __future__ import annotations

import logging
import os
import smtplib
import threading
from dataclasses import dataclass
from datetime import datetime, time, timedelta, timezone
from typing import Callable
from zoneinfo import ZoneInfo

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field

from .audit import AuditLog
from .db import Database

log = logging.getLogger("vaqard.alerts")

SCHEMA = """
CREATE TABLE IF NOT EXISTS decoys (
    doc_id      TEXT PRIMARY KEY REFERENCES documents(id) ON DELETE CASCADE,
    marked_by   TEXT NOT NULL,
    marked_at   TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS alerts (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    ts          TEXT NOT NULL,
    rule        TEXT NOT NULL,
    severity    TEXT NOT NULL CHECK (severity IN ('high','medium','low')),
    username    TEXT NOT NULL,
    doc_id      TEXT,
    doc_name    TEXT,
    detail      TEXT NOT NULL,
    acked_by    TEXT,
    acked_at    TEXT,
    note        TEXT
);
CREATE INDEX IF NOT EXISTS alerts_open ON alerts(acked_at, ts);
"""

FILE_ACCESS = ("view", "download")
RULE_TEXT = {
    "decoy_opened": "opened a decoy file",
    "decoy_in_search": "searched and found a decoy file",
    "bulk_access": "opened an unusual number of files in a short time",
    "denied_burst": "was refused many times in a short time",
    "after_hours": "opened files outside office hours",
    "salary_sweep": "opened salary files of many different employees",
}


def _env_int(name: str, default: int) -> int:
    try:
        return max(1, int(os.environ.get(name, default)))
    except ValueError:
        return default


@dataclass(frozen=True)
class Rules:
    bulk_count: int = 20          # file views/downloads by one account ...
    bulk_minutes: int = 10        # ... within this many minutes
    denied_count: int = 5         # refusals for one account ...
    denied_minutes: int = 10      # ... within this many minutes
    sweep_count: int = 5          # salary-type files of this many different employees ...
    sweep_minutes: int = 60       # ... within this many minutes
    sweep_types: tuple[str, ...] = ("Payslip", "Offer letter", "Appraisal", "Bank details")
    office_start: time = time(8, 0)
    office_end: time = time(20, 0)
    workdays: frozenset[int] = frozenset(range(6))  # Monday..Saturday
    tz: str = "Asia/Kolkata"

    @classmethod
    def from_env(cls) -> "Rules":
        def hhmm(raw: str, default: time) -> time:
            try:
                h, m = raw.split(":")
                return time(int(h), int(m))
            except ValueError:
                return default
        hours = os.environ.get("VAQARD_ALERT_OFFICE_HOURS", "08:00-20:00").split("-")
        days = os.environ.get("VAQARD_ALERT_WORKDAYS", "0,1,2,3,4,5")
        types = os.environ.get("VAQARD_ALERT_SWEEP_TYPES", "")
        return cls(
            bulk_count=_env_int("VAQARD_ALERT_BULK_COUNT", 20), bulk_minutes=_env_int("VAQARD_ALERT_BULK_MINUTES", 10),
            denied_count=_env_int("VAQARD_ALERT_DENIED_COUNT", 5),
            denied_minutes=_env_int("VAQARD_ALERT_DENIED_MINUTES", 10),
            sweep_count=_env_int("VAQARD_ALERT_SWEEP_COUNT", 5), sweep_minutes=_env_int("VAQARD_ALERT_SWEEP_MINUTES", 60),
            sweep_types=tuple(t.strip() for t in types.split(",") if t.strip()) or cls.sweep_types,
            office_start=hhmm(hours[0], time(8, 0)), office_end=hhmm(hours[-1], time(20, 0)),
            workdays=frozenset(int(d) for d in days.split(",") if d.strip().isdigit() and int(d) < 7),
            tz=os.environ.get("VAQARD_ALERT_TZ", "Asia/Kolkata"),
        )

    def after_hours(self, ts: datetime) -> bool:
        local = ts.astimezone(ZoneInfo(self.tz))
        return local.weekday() not in self.workdays or not (self.office_start <= local.time() < self.office_end)


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _iso(ts: datetime) -> str:
    return ts.isoformat(timespec="seconds")


class Alerts:
    def __init__(self, db: Database, record: Callable[..., int], notify: Callable[[list[str], str, str], None] | None,
                 company: Callable[[], str], rules: Rules | None = None):
        self.db, self.record, self.notify, self.company = db, record, notify, company
        self.rules = rules or Rules.from_env()
        with db.lock:
            db.conn.executescript(SCHEMA)

    # ---- decoys ------------------------------------------------------------------------------------------------
    def is_decoy(self, doc_id: str) -> bool:
        return self.db.one("SELECT 1 FROM decoys WHERE doc_id = ?", (doc_id,)) is not None

    def decoys(self) -> list[dict]:
        return [dict(r) for r in self.db.all(
            "SELECT d.doc_id, d.marked_by, d.marked_at, doc.filename, doc.owner_employee_id FROM decoys d"
            " JOIN documents doc ON doc.id = d.doc_id ORDER BY d.marked_at DESC")]

    def mark(self, doc_id: str, by: str) -> None:
        with self.db.tx() as c:
            c.execute("INSERT OR IGNORE INTO decoys VALUES (?,?,?)", (doc_id, by, _iso(_now())))

    def unmark(self, doc_id: str) -> bool:
        with self.db.tx() as c:
            return c.execute("DELETE FROM decoys WHERE doc_id = ?", (doc_id,)).rowcount > 0

    # ---- alerts ------------------------------------------------------------------------------------------------
    def list(self, include_acked: bool = False, limit: int = 200) -> list[dict]:
        where = "" if include_acked else "WHERE acked_at IS NULL"
        return [dict(r) for r in self.db.all(f"SELECT * FROM alerts {where} ORDER BY id DESC LIMIT ?", (limit,))]

    def ack(self, alert_id: int, by: str, note: str) -> dict | None:
        with self.db.tx() as c:
            c.execute("UPDATE alerts SET acked_by = ?, acked_at = ?, note = ? WHERE id = ? AND acked_at IS NULL",
                      (by, _iso(_now()), note, alert_id))
        row = self.db.one("SELECT * FROM alerts WHERE id = ?", (alert_id,))
        return dict(row) if row else None

    def _recent(self, rule: str, username: str, since: datetime, doc_id: str | None = None) -> bool:
        sql = "SELECT 1 FROM alerts WHERE rule = ? AND username = ? AND ts >= ?"
        params: tuple = (rule, username, _iso(since))
        if doc_id:
            sql += " AND doc_id = ?"
            params += (doc_id,)
        return self.db.one(sql, params) is not None

    def raise_alert(self, rule: str, severity: str, username: str, detail: str,
                    doc_id: str | None = None, doc_name: str | None = None) -> int:
        ts = _iso(_now())
        with self.db.tx() as c:
            alert_id = int(c.execute(
                "INSERT INTO alerts (ts, rule, severity, username, doc_id, doc_name, detail) VALUES (?,?,?,?,?,?,?)",
                (ts, rule, severity, username, doc_id, doc_name, detail)).lastrowid)
        self.record("system", "system", "alert", doc_id, doc_name,
                    f"alert #{alert_id} {severity} {rule}: {username} {RULE_TEXT.get(rule, rule)}; {detail}")
        self._email(alert_id, rule, severity, username, ts)
        return alert_id

    def _email(self, alert_id: int, rule: str, severity: str, username: str, ts: str) -> None:
        if not self.notify:
            return
        to = [r["email"] for r in self.db.all(
            "SELECT u.email FROM users u JOIN roles r ON r.name = u.role"
            " WHERE COALESCE(u.active, 1) = 1 AND u.email IS NOT NULL AND u.email != '' AND r.permissions LIKE '%admin.manage%'")]
        if not to:
            return
        subject = f"Vaqard {severity} alert: {RULE_TEXT.get(rule, rule)}"
        text = (f"{self.company()}\n\nAlert #{alert_id} ({severity}) at {ts} UTC:\n"
                f"account '{username}' {RULE_TEXT.get(rule, rule)}.\n\n"
                "Sign in to Vaqard and open Alerts for the details. This email deliberately holds no file names.\n")

        def send() -> None:
            try:
                self.notify(to, subject, text)
            except (OSError, smtplib.SMTPException):
                pass  # the alert is stored and in the audit log; email is only a nudge

        threading.Thread(target=send, daemon=True).start()

    # ---- hooks called by the API -------------------------------------------------------------------------------
    def on_file_access(self, username: str, doc_id: str, doc_name: str, action: str) -> None:
        """After a view or download was served."""
        now = _now()
        if self.is_decoy(doc_id):
            self.raise_alert("decoy_opened", "high", username, f"{action} of a decoy file", doc_id, doc_name)
        r = self.rules
        since = now - timedelta(minutes=r.bulk_minutes)
        n = self.db.one("SELECT COUNT(*) n FROM audit_log WHERE username = ? AND action IN ('view','download')"
                        " AND ts >= ?", (username, _iso(since)))["n"]
        if n >= r.bulk_count and not self._recent("bulk_access", username, since):
            self.raise_alert("bulk_access", "high", username, f"{n} files opened in {r.bulk_minutes} min")
        if r.after_hours(now) and not self._recent("after_hours", username, now - timedelta(hours=12)):
            local = now.astimezone(ZoneInfo(r.tz)).strftime("%a %H:%M")
            self.raise_alert("after_hours", "low", username, f"file access at {local} ({r.tz})", doc_id, doc_name)
        since = now - timedelta(minutes=r.sweep_minutes)
        marks = ",".join("?" * len(r.sweep_types))
        owners = self.db.one(
            "SELECT COUNT(DISTINCT d.owner_employee_id) n FROM audit_log a JOIN documents d ON d.id = a.doc_id"
            f" WHERE a.username = ? AND a.action IN ('view','download') AND a.ts >= ? AND d.doc_type IN ({marks})",
            (username, _iso(since), *r.sweep_types))["n"]
        if owners >= r.sweep_count and not self._recent("salary_sweep", username, since):
            self.raise_alert("salary_sweep", "high", username,
                             f"pay files of {owners} different employees in {r.sweep_minutes} min")

    def on_denied(self, username: str) -> None:
        """After a refusal was audited."""
        r = self.rules
        since = _now() - timedelta(minutes=r.denied_minutes)
        n = self.db.one("SELECT COUNT(*) n FROM audit_log WHERE username = ? AND action LIKE '%denied' AND ts >= ?",
                        (username, _iso(since)))["n"]
        if n >= r.denied_count and not self._recent("denied_burst", username, since):
            self.raise_alert("denied_burst", "medium", username, f"{n} refusals in {r.denied_minutes} min")

    def on_search(self, username: str, doc_ids: list[str]) -> None:
        if not doc_ids:
            return
        marks = ",".join("?" * len(doc_ids))
        for row in self.db.all(f"SELECT d.doc_id, doc.filename FROM decoys d JOIN documents doc ON doc.id = d.doc_id"
                               f" WHERE d.doc_id IN ({marks})", tuple(doc_ids)):
            if not self._recent("decoy_in_search", username, _now() - timedelta(hours=1), row["doc_id"]):
                self.raise_alert("decoy_in_search", "medium", username, "a decoy file appeared in search results",
                                 row["doc_id"], row["filename"])


class WatchedAuditLog(AuditLog):
    """The audit log, plus the alert rules run after each file access and refusal it records. The log itself is
    unchanged (same table, same hash chain); a failing rule is logged and never breaks the request."""

    watcher: Alerts | None = None

    def record(self, username: str, role: str, action: str, doc_id: str | None = None,
               doc_name: str | None = None, detail: str = "") -> int:
        row_id = super().record(username, role, action, doc_id, doc_name, detail)
        w = self.watcher
        if w is not None and username != "system":
            try:
                if action in FILE_ACCESS and doc_id:
                    w.on_file_access(username, doc_id, doc_name or "", action)
                elif action.endswith("denied"):
                    w.on_denied(username)
            except Exception:  # noqa: BLE001 - alerts must never take the vault down
                log.exception("alert rule failed")
        return row_id


class AckBody(BaseModel):
    note: str = Field("", max_length=500)


class DecoyBody(BaseModel):
    doc_id: str = Field(min_length=1, max_length=64)


def routes(app: FastAPI, alerts: Alerts, audit: AuditLog, require: Callable, feature: Callable) -> None:
    """Admin endpoints. Decoy identities are visible only to admins (admin.manage), never to HR or employees."""
    on = [Depends(feature("insider_alerts"))]
    admin = require("admin.manage")

    @app.get("/api/alerts", dependencies=on)
    def list_alerts(user=Depends(admin), all: bool = False):
        return {"alerts": alerts.list(include_acked=all), "rules": {
            "bulk": f"{alerts.rules.bulk_count} files in {alerts.rules.bulk_minutes} min",
            "denied": f"{alerts.rules.denied_count} refusals in {alerts.rules.denied_minutes} min",
            "sweep": f"pay files of {alerts.rules.sweep_count} employees in {alerts.rules.sweep_minutes} min",
            "office_hours": f"{alerts.rules.office_start:%H:%M}-{alerts.rules.office_end:%H:%M} {alerts.rules.tz}"}}

    @app.post("/api/alerts/{alert_id}/ack", dependencies=on)
    def ack_alert(alert_id: int, body: AckBody, user=Depends(admin)):
        row = alerts.ack(alert_id, user.username, body.note.strip())
        if row is None:
            raise HTTPException(404, "Alert not found")
        audit.record(user.username, user.role, "alert_ack", row["doc_id"], row["doc_name"],
                     f"alert #{alert_id} {row['rule']} acknowledged{': ' + body.note.strip()[:200] if body.note else ''}")
        return row

    @app.get("/api/decoys", dependencies=on)
    def list_decoys(user=Depends(admin)):
        return alerts.decoys()

    @app.post("/api/decoys", status_code=201, dependencies=on)
    def mark_decoy(body: DecoyBody, user=Depends(admin)):
        doc = alerts.db.one("SELECT filename FROM documents WHERE id = ?", (body.doc_id,))
        if doc is None:
            raise HTTPException(404, "Document not found")
        alerts.mark(body.doc_id, user.username)
        audit.record(user.username, user.role, "decoy_mark", body.doc_id, doc["filename"], "marked as decoy")
        return {"doc_id": body.doc_id, "filename": doc["filename"]}

    @app.delete("/api/decoys/{doc_id}", status_code=204, dependencies=on)
    def unmark_decoy(doc_id: str, user=Depends(admin)):
        if not alerts.unmark(doc_id):
            raise HTTPException(404, "Not a decoy")
        audit.record(user.username, user.role, "decoy_unmark", doc_id, None, "decoy mark removed")
