"""Contact-sales form on the website (VAQARD_FEATURES=contact_sales): stored lead + email to VAQARD_SALES_EMAIL,
and, when VAQARD_LEADS_URL and VAQARD_LEADS_SECRET are set, a signed copy to the control plane's staff console, which
matches it to the company if it later pays.

Guardrails: a hidden honeypot field and a minimum fill time drop bots silently; 5 leads per IP per hour and 100 per
day in total; no automatic reply to the address typed in the form, so it can't be used to send mail to others.
"""

import hashlib
import hmac
import json
import logging
import re
import time
from typing import Annotated, Literal

import httpx
from fastapi import Depends, FastAPI, HTTPException, Request, Response
from pydantic import BaseModel, Field

from . import mailer
from .audit import now_iso
from .auth import User
from .quota import client_ip

log = logging.getLogger("vaqard")
EMAIL = re.compile(r"[^@\s]{1,64}@[^@\s]{1,189}\.[^@\s]{2,63}")
PHONE = re.compile(r"[0-9+()\- ]{6,20}")
MIN_FILL_SECONDS = 3

SCHEMA = """
CREATE TABLE IF NOT EXISTS sales_leads (
    id INTEGER PRIMARY KEY AUTOINCREMENT, ts TEXT NOT NULL, name TEXT NOT NULL, email TEXT NOT NULL,
    company TEXT NOT NULL, employees INTEGER NOT NULL, phone TEXT NOT NULL DEFAULT '', plan TEXT NOT NULL,
    message TEXT NOT NULL DEFAULT '', emailed INTEGER NOT NULL DEFAULT 0
);
"""


class Lead(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    email: str = Field(max_length=254)
    company: str = Field(min_length=2, max_length=120)
    employees: int = Field(ge=1, le=5_000_000)
    phone: str = Field(default="", max_length=20)
    plan: Literal["small", "starter", "business", "enterprise", "scale", "not_sure"] = "not_sure"
    message: str = Field(default="", max_length=2000)
    website: str = Field(default="", max_length=200)  # honeypot: hidden from people, filled by bots
    started_at: float = 0  # when the form was shown (ms since epoch, from the page)


def _line(s: str) -> str:
    return " ".join(s.split())


def forward(settings, lead: dict) -> bool:
    """POST the lead to the control plane, signed (HMAC-SHA256 of the body). Best effort: False when off or failing."""
    if not (settings.leads_url and settings.leads_secret):
        return False
    body = json.dumps({**lead, "sent_at": time.time()}).encode()
    sig = hmac.new(settings.leads_secret.encode(), body, hashlib.sha256).hexdigest()
    try:
        r = httpx.post(settings.leads_url, content=body, timeout=5,
                       headers={"Content-Type": "application/json", "X-Vaqard-Signature": sig})
        return r.status_code < 300
    except httpx.HTTPError:
        return False


def register(app: FastAPI, ctx) -> None:
    db, settings = ctx.db, ctx.settings
    with db.lock:
        db.conn.executescript(SCHEMA)

    @app.post("/api/sales/contact", status_code=204)
    def contact(body: Lead, request: Request):
        if body.website or (body.started_at and time.time() - body.started_at / 1000 < MIN_FILL_SECONDS):
            return Response(status_code=204)  # bot: look successful, store nothing
        email = body.email.strip().lower()
        if not EMAIL.fullmatch(email):
            raise HTTPException(422, "Enter a valid work email")
        if body.phone and not PHONE.fullmatch(body.phone):
            raise HTTPException(422, "Enter a valid phone number")
        ctx.quota.require("sales", f"ip:{client_ip(request)}", 5, 3600, "Thanks, we already have your details.")
        ctx.quota.require("sales_total", "all", 100, 86400, "The form is busy. Please email us instead.")
        name, company = _line(body.name), _line(body.company)
        with db.tx() as c:
            lead_id = c.execute("INSERT INTO sales_leads (ts, name, email, company, employees, phone, plan, message)"
                                " VALUES (?,?,?,?,?,?,?,?)", (now_iso(), name, email, company, body.employees,
                                                              body.phone.strip(), body.plan, body.message.strip())
                                ).lastrowid
        try:
            mailer.send(settings, settings.sales_email,
                        f"Sales lead #{lead_id}: {company} ({body.employees} employees)",
                        f"Name: {name}\nEmail: {email}\nCompany: {company}\nEmployees: {body.employees}\n"
                        f"Phone: {body.phone.strip() or '-'}\nPlan: {body.plan}\n\n{body.message.strip() or '(no message)'}",
                        reply_to=email)
            with db.tx() as c:
                c.execute("UPDATE sales_leads SET emailed = 1 WHERE id = ?", (lead_id,))
        except Exception:  # noqa: BLE001 - the lead is stored; admins see it in the list even if mail is down
            log.exception("sales lead email failed")
        host = settings.public_url.split("://")[-1] or "site"
        if not forward(settings, {"source_id": f"{host}#{lead_id}", "name": name, "email": email, "company": company,
                                  "employees": body.employees, "phone": body.phone.strip(), "plan": body.plan,
                                  "message": body.message.strip()}) and settings.leads_url:
            log.warning("sales lead %s not copied to the staff console", lead_id)
        return Response(status_code=204)

    @app.get("/api/sales/leads")
    def leads(user: Annotated[User, Depends(ctx.require("admin.manage"))]):
        return [dict(r) for r in db.all("SELECT * FROM sales_leads ORDER BY id DESC LIMIT 500")]
