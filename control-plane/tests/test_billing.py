"""Pay first, then provision: sign-up, checkout, webhook, invoices, GST, upgrades."""
from __future__ import annotations

import hashlib
import hmac
import json
import re

from sqlalchemy import func, select

from conftest import SIGNUP, WEBHOOK_SECRET
from control.db import invoices, orders, servers, subscriptions
from control.pricing import PLANS, cheaper_plan, period_subtotal, rupees, starter_vs_basic, tax
from helpers import company_id, pay, row, signup, verify_email


def test_prices_match_the_plan():
    assert period_subtotal(PLANS["starter"], 50, "yearly", False) == 4199_00 * 12  # smallest Basic bill
    assert period_subtotal(PLANS["business"], 75, "yearly", False) == 7674_00 * 12
    assert period_subtotal(PLANS["enterprise"], 300, "yearly", False) == 31500_00 * 12
    assert period_subtotal(PLANS["enterprise_plus"], 1500, "yearly", False) == 142500_00 * 12
    assert period_subtotal(PLANS["starter"], 50, "monthly", True) == (49 * 50 + 1999 + 1799) * 100
    assert rupees(142500_00) == "1,42,500" and rupees(4199_50) == "4,199.50"


def test_under_50_starter_and_seat_minimums():
    small, basic = PLANS["small"], PLANS["starter"]
    assert (small.name, basic.name) == ("Starter", "Basic")  # stored key "starter" stays the 50-200 plan
    assert period_subtotal(small, 10, "yearly", False) == 3689_00 * 12  # smallest Starter bill
    assert small.per_emp_monthly == max(p.per_emp_monthly for p in PLANS.values())  # highest per-employee price
    assert starter_vs_basic() == 14
    assert cheaper_plan(small, 13, "yearly", False) is None
    assert cheaper_plan(small, 20, "yearly", False) == basic
    assert cheaper_plan(basic, 60, "yearly", False) is None


def test_signup_below_the_minimum_bills_the_minimum(client, env):
    oid = signup(client, env, plan="small", seats="3")
    assert row(env, subscriptions, company_id(env)).seats == 10
    assert env.api.orders[oid]["amount"] == round(3689_00 * 12 * 1.18)


def test_gst_split_by_place_of_supply():
    t = tax(10000, "27", "27")
    assert (t.cgst, t.sgst, t.igst, t.total) == (900, 900, 0, 11800)
    t = tax(10000, "27", "29")
    assert (t.cgst, t.sgst, t.igst, t.total) == (0, 0, 1800, 11800)


def test_buyer_outside_india_pays_igst_and_has_no_gstin(client, env):
    t = tax(10000, "27", "96")
    assert (t.cgst, t.sgst, t.igst, t.total) == (0, 0, 1800, 11800)
    verify_email(client, env)
    r = client.post("/signup", data={**SIGNUP, "state": "96", "gstin": "27AAAAA0000A1Z5"})
    assert r.status_code == 400 and "outside India" in r.text
    assert signup(client, env, state="96", gstin="")


def test_buy_now_link_preselects_plan_and_cycle(client, env):
    assert "Email me a code" in client.get("/signup?plan=small&cycle=monthly").text  # email first
    verify_email(client, env)
    html = client.get("/signup?plan=small&cycle=monthly").text
    assert re.search(r'value="small"\s+checked', html)
    assert re.search(r'value="monthly"\s+selected', html)
    assert re.search(r'value="yearly"\s+selected', client.get("/signup?plan=small&cycle=weekly").text)


def test_signup_creates_no_server_until_paid(client, env):
    oid = signup(client, env)
    cid = company_id(env)
    assert row(env, servers, cid) is None
    assert row(env, subscriptions, cid).stage == "pending"
    assert env.api.orders[oid]["amount"] == round(4199_00 * 12 * 1.18)  # incl. 18% GST, same state
    r = pay(client, env, oid)
    assert "being created" in r.text
    assert row(env, servers, cid).state == "creating"
    sub = row(env, subscriptions, cid)
    assert sub.stage == "active" and sub.period_end is not None
    with env.engine.connect() as c:
        inv = c.execute(select(invoices)).first()
    assert inv.number.startswith("HK/") and inv.cgst == inv.sgst and inv.igst == 0
    assert any("payment received" in s for s in env.mailer.subjects())


def test_forged_or_short_payments_do_not_count(client, env):
    oid = signup(client, env)
    cid = company_id(env)
    pid, _ = env.api.pay(oid)
    r = client.post("/checkout/return", data={"razorpay_order_id": oid, "razorpay_payment_id": pid,
                                              "razorpay_signature": "0" * 64})
    assert r.status_code == 400
    assert row(env, servers, cid) is None
    r = pay(client, env, oid, amount=100)  # signature fine, amount wrong
    assert r.status_code == 202 and row(env, servers, cid) is None
    r = pay(client, env, oid, status="authorized")
    assert r.status_code == 202 and row(env, servers, cid) is None


def _hook(client, body: dict, event_id: str, secret=WEBHOOK_SECRET):  # noqa: ANN001, ANN202
    raw = json.dumps(body).encode()
    sig = hmac.new(secret.encode(), raw, hashlib.sha256).hexdigest()
    return client.post("/webhooks/razorpay", content=raw, headers={"x-razorpay-signature": sig,
                                                                   "x-razorpay-event-id": event_id})


def test_webhook_confirms_once_and_rejects_bad_signatures(client, env):
    oid = signup(client, env)
    cid = company_id(env)
    pid, _ = env.api.pay(oid)
    body = {"event": "payment.captured", "payload": {"payment": {"entity": {"id": pid, "order_id": oid}}}}
    assert _hook(client, body, "evt_1", secret="wrong").status_code == 400
    assert row(env, servers, cid) is None
    assert _hook(client, body, "evt_1").status_code == 200
    assert _hook(client, body, "evt_1").json()["duplicate"] is True
    assert _hook(client, {**body, "event": "order.paid"}, "evt_2").status_code == 200
    with env.engine.connect() as c:
        assert c.execute(select(func.count()).select_from(invoices)).scalar_one() == 1
        assert c.execute(select(orders.c.status)).scalar_one() == "paid"


def test_seat_limits_and_input_checks(client, env):
    verify_email(client, env)
    r = client.post("/signup", data={**SIGNUP, "seats": "250"})
    assert r.status_code == 400 and "up to 200 employees" in r.text
    r = client.post("/signup", data={**SIGNUP, "plan": "small", "seats": "60"})
    assert r.status_code == 400 and "up to 49 employees" in r.text
    r = client.post("/signup", data={**__import__("conftest").SIGNUP, "gstin": "29ABCDE1234F1Z5"})
    assert r.status_code == 400 and "GSTIN" in r.text
    r = client.post("/signup", data={**__import__("conftest").SIGNUP, "start": "07:00", "end": "21:00"})
    assert r.status_code == 400 and "12 hours" in r.text


def test_upgrade_is_prorated_and_downgrade_waits(client, env):
    from control import billing
    pay(client, env, signup(client, env, plan="business", seats="100"))
    cid = company_id(env)
    with env.engine.begin() as c:
        co = billing.change_plan(c, env.s, env.gw, cid, "business", 200)
    assert co is not None and 0 < co.amount <= round(69_00 * 100 * 12 * 1.18)
    with env.engine.begin() as c:
        assert billing.change_plan(c, env.s, env.gw, cid, "business", 80) is None
    assert row(env, subscriptions, cid).pending_change == {"plan": "business", "seats": 80}
    pid, _ = env.api.pay(co.gateway_order_id)
    billing.confirm_payment(env.engine, env.s, env.gw, env.mailer, co.gateway_order_id, pid)
    assert row(env, subscriptions, cid).seats == 200
