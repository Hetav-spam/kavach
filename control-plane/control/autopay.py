"""AutoPay renewals through Razorpay Subscriptions (UPI AutoPay, card or bank e-mandate).

The owner turns AutoPay on from the billing page and approves a mandate once. Each renewal is then charged on the
day the paid period ends; Razorpay notifies the customer 24 hours before every debit (RBI rule), and our own day -1
reminder says the same. A charge counts only after the payment is fetched back from Razorpay: captured, for this
subscription's amount.

Rules that keep it honest:
- One mandate per company, for one exact amount. A UPI mandate can't be changed after it is registered, so if the
  renewal amount changes (more seats, another plan, Always on), the mandate is cancelled before the next charge and the
  owner is asked to approve a new one; until then the usual reminders apply.
- Paying a renewal by hand cancels the mandate (no double charge).
- Failed charges: Razorpay retries; when it gives up (halted) AutoPay is switched off, the owner is told, and the
  normal grace and read-only timeline takes over.
- UPI debits above Rs 15,000 need the payer's approval in their UPI app each time (NPCI rule); bank e-mandates don't.
"""
from __future__ import annotations

import logging
import uuid

from sqlalchemy import select
from sqlalchemy.engine import Connection, Engine

from . import billing
from .config import Settings
from .core import company, emails, log_event, subscription
from .db import aware, autopay, orders, utcnow
from .gateway import GatewayError, Razorpay
from .mailer import Mailer, notify
from .pricing import PLANS, period_subtotal, rupees, tax

log = logging.getLogger("control.autopay")
LIVE = ("created", "authenticated", "active", "pending")
UPI_LIMIT = 15_000_00


def renewal_terms(conn: Connection, s: Settings, cid: str) -> tuple[dict, int]:
    """What the next renewal charges (pending downgrades applied), incl. GST."""
    sub, c = subscription(conn, cid), company(conn, cid)
    ch = sub.pending_change or {}
    plan = PLANS[ch.get("plan", sub.plan)]
    p = {"plan": plan.key, "seats": int(ch.get("seats", sub.seats)), "cycle": ch.get("cycle", sub.cycle),
         "always_on": bool(ch.get("always_on", sub.always_on)) and plan.sleeps}
    sub_total = period_subtotal(plan, p["seats"], p["cycle"], p["always_on"], *billing.currency_band(conn, cid))
    return p, tax(sub_total, s.seller_state, c.state).total


def current(conn: Connection, cid: str):  # noqa: ANN201
    row = conn.execute(select(autopay).where(autopay.c.company_id == cid)).first()
    return row if row and row.status in LIVE else None


def start(conn: Connection, s: Settings, gw: Razorpay, cid: str) -> dict:
    """Create the plan and subscription; the owner approves the mandate in Razorpay Checkout."""
    sub = subscription(conn, cid)
    if sub.stage not in ("active", "grace") or sub.period_end is None:
        raise billing.BillingError("AutoPay can be set up while the plan is active")
    if sub.cancel_at_period_end:
        raise billing.BillingError("Undo the cancellation first")
    if current(conn, cid):
        raise billing.BillingError("AutoPay is already on")
    if company(conn, cid).currency != "INR":
        raise billing.BillingError("AutoPay (UPI and cards on mandate) is for payments in rupees")
    payload, amount = renewal_terms(conn, s, cid)
    plan = PLANS[payload["plan"]]
    period = "yearly" if payload["cycle"] == "yearly" else "monthly"
    start_at = max(int(aware(sub.period_end).timestamp()), int(utcnow().timestamp()) + 3600)
    notes = {"company": cid, "kind": "autopay"}
    try:
        plan_id = gw.create_plan(period, amount, f"{s.product} {plan.name}, {payload['seats']} employees", notes)
        sid = gw.create_subscription(plan_id, start_at, 10 if period == "yearly" else 60, notes)["id"]
    except GatewayError as exc:
        raise billing.BillingError("AutoPay could not be started. Please try again in a minute.") from exc
    now = utcnow()
    conn.execute(autopay.delete().where(autopay.c.company_id == cid))  # an old cancelled/halted mandate
    conn.execute(autopay.insert().values(company_id=cid, subscription_id=sid, plan_id=plan_id, amount=amount,
                                         payload=payload, status="created", created_at=now, updated_at=now))
    log_event(conn, cid, "autopay_created", subscription=sid, amount=amount)
    return {"subscription_id": sid, "amount": amount, "over_upi_limit": amount > UPI_LIMIT}


def _set(conn: Connection, cid: str, status: str, **detail) -> None:
    conn.execute(autopay.update().where(autopay.c.company_id == cid).values(status=status, updated_at=utcnow()))
    log_event(conn, cid, f"autopay_{status}", **detail)


def cancel(conn: Connection, gw: Razorpay, cid: str, why: str) -> bool:
    row = current(conn, cid)
    if row is None:
        return False
    try:
        gw.cancel_subscription(row.subscription_id)
    except GatewayError:
        log.warning("cancel of %s failed; marked cancelled here, check the Razorpay dashboard", row.subscription_id)
    _set(conn, cid, "cancelled", why=why)
    return True


def authenticated(engine: Engine, gw: Razorpay, subscription_id: str, payment_id: str, signature: str) -> bool:
    """Checkout return after the owner approved the mandate."""
    if not gw.subscription_signature_ok(subscription_id, payment_id, signature):
        return False
    with engine.begin() as conn:
        row = conn.execute(select(autopay).where(autopay.c.subscription_id == subscription_id)).first()
        if row is None:
            return False
        if row.status == "created":
            _set(conn, row.company_id, "authenticated", subscription=subscription_id)
    return True


def on_event(engine: Engine, s: Settings, gw: Razorpay, mailer: Mailer, event: str, sub_entity: dict,
             pay_entity: dict) -> None:
    """Webhook events subscription.* (signature already checked by the caller)."""
    sid = sub_entity.get("id", "")
    with engine.begin() as conn:
        row = conn.execute(select(autopay).where(autopay.c.subscription_id == sid)).first()
        if row is None:
            return
        cid = row.company_id
        if event in ("subscription.authenticated", "subscription.activated") and row.status in ("created",
                                                                                                "authenticated"):
            _set(conn, cid, "active" if event.endswith("activated") else "authenticated", subscription=sid)
        elif event == "subscription.pending":
            _set(conn, cid, "pending", subscription=sid)
        elif event in ("subscription.halted", "subscription.cancelled", "subscription.completed"):
            if row.status in LIVE:
                _set(conn, cid, event.split(".")[1], subscription=sid)
                notify(conn, mailer, cid, f"autopay_off:{sid}", emails(conn, cid),
                       f"{s.product}: AutoPay is off",
                       "AutoPay for your plan has stopped"
                       + (" because the renewal payment failed." if event.endswith("halted") else ".")
                       + f" Renew on the billing page: {s.public_url}/billing")
    if event == "subscription.charged" and pay_entity.get("id"):
        charged(engine, s, gw, mailer, sid, pay_entity["id"])


def charged(engine: Engine, s: Settings, gw: Razorpay, mailer: Mailer, subscription_id: str,
            payment_id: str) -> str | None:
    pay = gw.fetch_payment(payment_id)
    with engine.begin() as conn:
        row = conn.execute(select(autopay).where(autopay.c.subscription_id == subscription_id)).first()
        if row is None:
            return None
        if conn.execute(select(orders.c.id).where(orders.c.gateway_payment_id == pay.id)).first():
            return row.company_id  # already applied
        if pay.status != "captured" or pay.amount != row.amount:
            log_event(conn, row.company_id, "autopay_charge_rejected", payment=pay.id, status=pay.status,
                      amount=pay.amount)
            notify(conn, mailer, row.company_id, f"ops:autopay_mismatch:{pay.id}", [s.alert_email],
                   "AutoPay charge needs a look", f"Company {row.company_id}, payment {pay.id}: {pay.status}, "
                   f"amount {pay.amount} vs mandate {row.amount}")
            return None
        c = company(conn, row.company_id)
        p = row.payload
        t = tax(period_subtotal(PLANS[p["plan"]], p["seats"], p["cycle"], p["always_on"]), s.seller_state, c.state)
        oid, now = str(uuid.uuid4()), utcnow()
        desc = f"{s.product} {PLANS[p['plan']].name} renewal, {p['seats']} employees, {p['cycle']} (AutoPay)"
        conn.execute(orders.insert().values(
            id=oid, company_id=c.id, kind="renewal", payload={**p, "description": desc}, subtotal=t.subtotal,
            cgst=t.cgst, sgst=t.sgst, igst=t.igst, total=t.total, gateway=gw.name, gateway_order_id=pay.order_id or None,
            gateway_payment_id=pay.id, status="paid", created_at=now, paid_at=now))
        o = conn.execute(select(orders).where(orders.c.id == oid)).first()
        billing.apply_paid(conn, s, o, mailer, pay.method, manual=False)
        if row.status != "active":
            _set(conn, c.id, "active", subscription=subscription_id)
        return c.id


def sync(engine: Engine, s: Settings, gw: Razorpay, mailer: Mailer) -> None:
    """Hourly: a mandate whose amount no longer matches the next renewal is cancelled and the owner asked to
    approve a new one (UPI mandates can't be edited)."""
    with engine.connect() as conn:
        rows = conn.execute(select(autopay).where(autopay.c.status.in_(LIVE))).all()
    for r in rows:
        with engine.begin() as conn:
            sub = subscription(conn, r.company_id)
            _, amount = renewal_terms(conn, s, r.company_id)
            if sub.cancel_at_period_end or sub.stage in ("stopped", "deleted"):
                cancel(conn, gw, r.company_id, "plan cancelled")
            elif amount != r.amount:
                cancel(conn, gw, r.company_id, "amount changed")
                notify(conn, mailer, r.company_id, f"autopay_reauth:{r.subscription_id}", emails(conn, r.company_id),
                       f"{s.product}: please approve AutoPay again",
                       f"Your next renewal is now Rs {rupees(amount)} (it was Rs {rupees(r.amount)}). Payment "
                       f"mandates can't be changed, so we stopped the old one before it charged anything. Turn "
                       f"AutoPay on again at {s.public_url}/billing, or renew by hand before the end date.")


def describe(row) -> str:  # noqa: ANN001
    return {"created": "waiting for your approval", "authenticated": "approved", "active": "on",
            "pending": "retrying a failed charge"}.get(row.status, row.status)

