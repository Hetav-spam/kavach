"""Outgoing email (Resend SMTP or any SMTP server) and the notification log.

Every customer-facing message goes through `notify`, keyed so that a reminder is sent once per company per step,
even if the scheduler runs twice or restarts mid-way. Failed sends are retried on the next run.
"""
from __future__ import annotations

import logging
import smtplib
import ssl
from email.message import EmailMessage
from typing import Protocol

from sqlalchemy import select
from sqlalchemy.engine import Connection

from .config import Settings
from .db import notifications, utcnow

log = logging.getLogger("control.mail")


class Mailer(Protocol):
    def send(self, to: list[str], subject: str, body: str) -> None: ...


class SmtpMailer:
    def __init__(self, s: Settings):
        self.s = s

    def send(self, to: list[str], subject: str, body: str) -> None:
        if not (self.s.smtp_host and self.s.smtp_from):
            raise RuntimeError("SMTP is not configured (CP_SMTP_HOST, CP_SMTP_FROM)")
        msg = EmailMessage()
        msg["From"], msg["To"], msg["Subject"] = self.s.smtp_from, ", ".join(to), subject
        msg.set_content(body)
        ctx = ssl.create_default_context()
        if self.s.smtp_tls == "ssl":
            server: smtplib.SMTP = smtplib.SMTP_SSL(self.s.smtp_host, self.s.smtp_port, context=ctx, timeout=20)
        else:
            server = smtplib.SMTP(self.s.smtp_host, self.s.smtp_port, timeout=20)
            if self.s.smtp_tls == "starttls":
                server.starttls(context=ctx)
        with server:
            if self.s.smtp_user:
                server.login(self.s.smtp_user, self.s.smtp_password)
            server.send_message(msg)


def notify(conn: Connection, mailer: Mailer, company_id: str, key: str, to: list[str], subject: str,
           body: str) -> bool:
    """Send once per (company, key). Returns True if this call sent it."""
    to = sorted({t for t in to if t})
    row = conn.execute(select(notifications.c.id, notifications.c.status)
                       .where(notifications.c.company_id == company_id, notifications.c.key == key)).first()
    if row is not None and row.status in ("sent", "skipped"):
        return False
    status = "skipped" if not to else "sent"
    if to:
        try:
            mailer.send(to, subject, body)
        except Exception as exc:  # noqa: BLE001 - logged and retried next run
            msg = f"mail {key} to company {company_id} failed: {exc}"
            log.warning("%s", msg.replace("\n", " ").replace("\r", " "))
            status = "failed"
    values = dict(to=", ".join(to), subject=subject, status=status, ts=utcnow())
    if row is None:
        conn.execute(notifications.insert().values(company_id=company_id, key=key, **values))
    else:
        conn.execute(notifications.update().where(notifications.c.id == row.id).values(**values))
    return status == "sent"
