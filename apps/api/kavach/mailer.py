"""Outgoing email for the commercial features: invites, password resets, help tickets, sales leads, upload requests.

Plain text only (no tracking pixels, no remote images). Every message names Harkeswanen as the sender of the product.
SMTP settings are the install's own (KAVACH_SMTP_*), the same ones the sign-in codes use.
"""
from __future__ import annotations

import smtplib
import ssl
from email.message import EmailMessage
from email.utils import make_msgid

from .config import Settings

FOOTER = "\n--\nVaqard, the encrypted HR document vault by Harkeswanen.\n"


def deliver(settings: Settings, msg: EmailMessage) -> None:
    """Hand one message to the install's SMTP server. Tests replace this function."""
    ctx = ssl.create_default_context()
    if settings.smtp_tls == "ssl":
        server: smtplib.SMTP = smtplib.SMTP_SSL(settings.smtp_host, settings.smtp_port, timeout=15, context=ctx)
    else:
        server = smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=15)
    with server:
        if settings.smtp_tls == "starttls":
            server.starttls(context=ctx)
        if settings.smtp_user:
            server.login(settings.smtp_user, settings.smtp_password)
        server.send_message(msg)


def send(settings: Settings, to: str, subject: str, text: str, reply_to: str | None = None) -> None:
    msg = EmailMessage()
    msg["From"], msg["To"], msg["Subject"] = settings.smtp_from, to, " ".join(subject.split())[:200]
    msg["Message-ID"] = make_msgid(domain="kavach")
    if reply_to:
        msg["Reply-To"] = reply_to
    msg.set_content(text.rstrip() + "\n" + FOOTER)
    deliver(settings, msg)


def app_link(settings: Settings, fragment: str) -> str:
    """Absolute link into the dashboard (at /app when the website is on, else at /)."""
    base = settings.public_url + ("/app/" if settings.on("site") else "/")
    return f"{base}#/{fragment}"


def upload_request(settings: Settings, to: str, company: str, requested_by: str, what: str, due: str | None) -> None:
    """HR asked an employee to upload documents (used by upload requests once they are on main)."""
    when = f" by {due}" if due else ""
    send(settings, to, f"{company or 'HR'} asked you to upload documents",
         f"{requested_by} from {company or 'your HR team'} asked you to upload: {what}{when}.\n\n"
         f"Sign in to upload them: {app_link(settings, 'upload')}\n\n"
         "Vaqard will never ask for your password by email.")
