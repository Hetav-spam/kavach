"""Wake gate (production plan §3b, §3c): the always-on page that starts a sleeping company server.

It never sees documents, searches or passwords: it shows status, starts the VM through the cloud API, then sends the
browser straight to the company's own HTTPS address.

- Office hours: anyone with the link can wake the server (free; rate-limited so nobody can run up a bill).
- After hours: only people on the company's after-hours list (managed on the billing page; the owner is always
  on it), after an emailed code, and only while the company has credits. A confirmation screen shows the rate and
  the balance first. Every wake is in the company's lifecycle log and, when it ends, in the credit ledger.
"""
from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import JSONResponse, RedirectResponse, Response
from sqlalchemy import select

from . import auth, credits, hours
from .core import company, emails, log_event, subscription
from .db import aware, companies, servers, utcnow
from .fleet import RUN_STAGES, minutes_left, open_session, start
from .pricing import PLANS
from .web import Ctx, ctx, limit, limit_to, page, set_cookie

router = APIRouter()
C = Annotated[Ctx, Depends(ctx)]


def _company(conn, slug: str):  # noqa: ANN001, ANN202
    comp = conn.execute(select(companies).where(companies.c.slug == slug.lower())).first()
    if comp is None or comp.status in ("pending_payment", "deleted"):
        raise HTTPException(404, "No such workspace")
    return comp


def _gate_user(request: Request, conn, comp) -> str | None:  # noqa: ANN001
    sess = auth.read_session(conn, "gate", request.cookies.get(auth.COOKIE["gate"]))
    if sess is None or sess.company_id != comp.id:
        return None
    if sess.subject not in emails(conn, comp.id, "owner", "after_hours"):
        return None  # removed from the list since signing in
    return sess.subject


def status(conn, comp, user: str | None) -> dict:  # noqa: ANN001
    now = utcnow()
    sub = subscription(conn, comp.id)
    srv = conn.execute(select(servers).where(servers.c.company_id == comp.id)).first()
    plan = PLANS[sub.plan]
    export = bool(comp.export_until and aware(comp.export_until) > now)
    base = {"company": comp.name, "url": f"https://{srv.hostname}/app" if srv else None,
            "office_hours": hours.describe(comp.office_hours)}
    if srv is None or srv.state in ("creating", "booting"):
        return {**base, "state": "provisioning"}
    if sub.stage not in RUN_STAGES and not export:
        return {**base, "state": "paused" if sub.stage == "stopped" else "deleted"}
    always = sub.always_on or not plan.sleeps
    in_hours = always or export or hours.in_hours(comp.office_hours, now, warmup=True)
    state = {"running": "awake", "starting": "starting", "stopping": "stopping", "stopped": "asleep"}.get(
        srv.state, srv.state)
    out = {**base, "state": state, "in_hours": in_hours}
    if not in_hours:
        nxt = hours.next_open(comp.office_hours, now)
        bal = credits.balance(conn, comp.id)
        out["after_hours"] = {"rate_per_minute": plan.credit_rate, "balance": bal,
                              "minutes": bal // plan.credit_rate if plan.credit_rate else 0,
                              "next_open": nxt.isoformat() if nxt else None, "signed_in": user is not None}
        sess = open_session(conn, comp.id)
        if sess and sess.reason == "after_hours":
            left = minutes_left(conn, comp.id, plan, sess, now)
            out["after_hours"]["session_minutes_left"] = None if left is None else max(0, int(left))
    return out


@router.get("/w/{slug}")
def gate_page(request: Request, c: C, slug: str) -> Response:
    with c.engine.connect() as conn:
        comp = _company(conn, slug)
        st = status(conn, comp, _gate_user(request, conn, comp))
    if st["state"] == "awake" and st.get("in_hours", True) and st["url"]:
        return RedirectResponse(st["url"], 303)
    return page(request, "gate.html", slug=comp.slug, st=st)


@router.get("/api/gate/{slug}/status")
def gate_status(request: Request, c: C, slug: str) -> dict:
    limit(request, c, "gate_status", 120, 60)
    with c.engine.connect() as conn:
        comp = _company(conn, slug)
        return status(conn, comp, _gate_user(request, conn, comp))


@router.post("/api/gate/{slug}/wake")
def wake(request: Request, c: C, slug: str, after_hours: Annotated[bool, Form()] = False) -> Response:
    limit(request, c, "gate_wake", 6, 3600)
    now = utcnow()
    with c.engine.begin() as conn:
        comp = _company(conn, slug)
        user = _gate_user(request, conn, comp)
        st = status(conn, comp, user)
        if st["state"] in ("awake", "starting"):
            return JSONResponse({"ok": True, **st})
        if st["state"] != "asleep":
            raise HTTPException(409, "This vault can't be woken now")
        srv = conn.execute(select(servers).where(servers.c.company_id == comp.id)).first()
        if st["in_hours"]:
            start(conn, c.cloud, srv, "office_hours", "gate", now)
        else:
            if user is None:
                raise HTTPException(401, "Sign in with your work email to open after hours")
            if not after_hours:
                raise HTTPException(400, "Confirm the after-hours charge first")
            if st["after_hours"]["minutes"] < 1:
                raise HTTPException(402, "Your company has no after-hours credits left. Ask your admin to add "
                                         "credits, or use the vault during office hours.")
            start(conn, c.cloud, srv, "after_hours", user, now)
            log_event(conn, comp.id, "after_hours_wake", by=user)
        return JSONResponse({"ok": True, **status(conn, comp, user)})


@router.post("/w/{slug}/code")
def gate_code(request: Request, c: C, slug: str, email: Annotated[str, Form()]) -> Response:
    limit(request, c, "gate_code", 6, 900)
    email = email.strip().lower()
    limit_to(c, "gate_code", email)
    with c.engine.begin() as conn:
        comp = _company(conn, slug)
        if email in emails(conn, comp.id, "owner", "after_hours"):
            code = auth.issue_code(conn, "gate", comp.id, email)
            c.mailer.send([email], f"{c.s.product} after-hours code: {code}",
                          f"Your code to open {comp.name}'s vault after hours is {code}. It expires in 10 minutes.")
    return page(request, "gate.html", slug=comp.slug, st={"state": "code", "company": comp.name}, email=email)


@router.post("/w/{slug}/verify")
def gate_verify(request: Request, c: C, slug: str, email: Annotated[str, Form()],
                code: Annotated[str, Form()]) -> Response:
    limit(request, c, "gate_verify", 10, 900)
    email = email.strip().lower()
    with c.engine.begin() as conn:
        comp = _company(conn, slug)
        if not auth.check_code(conn, "gate", comp.id, email, code):
            return page(request, "gate.html", 400, slug=comp.slug,
                        st={"state": "code", "company": comp.name}, email=email, error="That code is wrong or expired")
        raw = auth.create_session(conn, "gate", email, comp.id)
    resp = RedirectResponse(f"/w/{comp.slug}", 303)
    set_cookie(resp, c, "gate", raw)
    return resp

