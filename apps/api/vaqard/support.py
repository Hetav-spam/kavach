"""In-app help, bug reports and ideas (VAQARD_FEATURES=support): a ticket here + an email to VAQARD_SUPPORT_EMAIL.

Aadhaar and PAN numbers typed into a ticket are masked before it is stored or emailed. The person gets a copy with
the ticket reference at their own account email (never at an address typed into the form). 10 tickets per person a day.
"""

import logging
import secrets
from typing import Annotated, Literal

from fastapi import Depends, FastAPI
from pydantic import BaseModel, Field

from . import mailer
from .audit import now_iso
from .auth import User
from .config import VERSION
from .masking import mask_ids

log = logging.getLogger("vaqard")
KINDS = {"help": "Question", "bug": "Bug report", "idea": "Idea"}

SCHEMA = """
CREATE TABLE IF NOT EXISTS support_tickets (
    ref TEXT PRIMARY KEY, ts TEXT NOT NULL, username TEXT NOT NULL, role TEXT NOT NULL, kind TEXT NOT NULL,
    subject TEXT NOT NULL, message TEXT NOT NULL, page TEXT NOT NULL DEFAULT '', client TEXT NOT NULL DEFAULT '',
    emailed INTEGER NOT NULL DEFAULT 0
);
"""


class Ticket(BaseModel):
    kind: Literal["help", "bug", "idea"]
    subject: str = Field(min_length=3, max_length=120)
    message: str = Field(min_length=10, max_length=4000)
    page: str = Field(default="", max_length=80)
    client: str = Field(default="", max_length=200)  # browser and app version, for bug reports


def register(app: FastAPI, ctx) -> None:
    db, settings = ctx.db, ctx.settings
    with db.lock:
        db.conn.executescript(SCHEMA)

    @app.post("/api/support", status_code=201)
    def open_ticket(body: Ticket, user: Annotated[User, Depends(ctx.current_user)]):
        ctx.quota.require("support", f"user:{user.username}", 10, 86400,
                          "You have sent 10 messages today. We will answer those first.")
        subject = mask_ids(" ".join(body.subject.split()))[0]
        message = mask_ids(body.message.strip())[0]
        page, client = " ".join(body.page.split()), " ".join(body.client.split())
        ref = f"VQ-{secrets.token_hex(3).upper()}"
        with db.tx() as c:
            c.execute("INSERT INTO support_tickets (ref, ts, username, role, kind, subject, message, page, client)"
                      " VALUES (?,?,?,?,?,?,?,?,?)",
                      (ref, now_iso(), user.username, user.role, body.kind, subject, message, page, client))
        row = db.one("SELECT email FROM users WHERE username = ?", (user.username,))
        email = row["email"] if row and row["email"] else None
        company = ctx.company() or "(company not set)"
        emailed = False
        try:
            mailer.send(settings, settings.support_email, f"[{ref}] {KINDS[body.kind]}: {subject}",
                        f"Company: {company}\nFrom: {user.name} ({user.username}, {user.role})\n"
                        f"Reply to: {email or 'no email on the account'}\nVaqard {VERSION}\nPage: {page or '-'}\n"
                        f"Browser: {client or '-'}\nFeatures: {', '.join(sorted(settings.features)) or 'none'}\n\n"
                        f"{message}", reply_to=email)
            if email:
                mailer.send(settings, email, f"We got your message ({ref})",
                            f"Hi {user.name},\n\nThanks for writing to Vaqard support. Your reference is {ref}.\n"
                            f"We reply by email, usually within one working day.\n\nYour message:\n{subject}\n\n{message}")
            emailed = True
            with db.tx() as c:
                c.execute("UPDATE support_tickets SET emailed = 1 WHERE ref = ?", (ref,))
        except Exception:  # noqa: BLE001 - the ticket is stored; admins see it in the list even if mail is down
            log.exception("support email failed for %s", ref)
        ctx.audit.record(user.username, user.role, "support_ticket", detail=f"{ref} {body.kind}")
        return {"ref": ref, "emailed": emailed}

    @app.get("/api/support/tickets")
    def tickets(user: Annotated[User, Depends(ctx.require("admin.manage"))]):
        """The company's own tickets, without the message text (that went to support and to the sender)."""
        return [dict(r) for r in db.all("SELECT ref, ts, username, role, kind, subject, page, emailed"
                                        " FROM support_tickets ORDER BY ts DESC LIMIT 500")]
