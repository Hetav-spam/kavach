"""UPI AutoPay renewals: mandate set-up, charges that renew exactly once, and mandates that stop when they'd be wrong."""
from __future__ import annotations

import hashlib
import hmac
from datetime import timedelta

from sqlalchemy import func, select

from conftest import KEY_SECRET
from control import autopay
from control.db import aware, autopay as autopay_t, invoices, orders, subscriptions
from helpers import company_id, pay, row, signup
from test_billing import _hook
from test_portal import billing_login


def _setup(client, env):  # noqa: ANN001, ANN202
    pay(client, env, signup(client, env))
    cid = company_id(env)
    csrf = billing_login(client, env)
    r = client.post("/billing/autopay", data={"csrf": csrf, "action": "on"})
    assert r.status_code == 200 and 'data-subscription="sub_' in r.text
    ap = row(env, autopay_t, cid)
    return cid, csrf, ap


def _approve(client, ap, sig=None):  # noqa: ANN001, ANN202
    pid = "pay_mandate"
    sig = sig or hmac.new(KEY_SECRET.encode(), f"{pid}|{ap.subscription_id}".encode(), hashlib.sha256).hexdigest()
    return client.post("/checkout/autopay-return", data={"razorpay_subscription_id": ap.subscription_id,
                                                         "razorpay_payment_id": pid, "razorpay_signature": sig})


def _charged(client, env, ap, evt, **kw):  # noqa: ANN001, ANN202
    pid = env.api.charge(ap.subscription_id, **kw)
    body = {"event": "subscription.charged",
            "payload": {"subscription": {"entity": {"id": ap.subscription_id}},
                        "payment": {"entity": {"id": pid}}}}
    return _hook(client, body, evt)


def test_mandate_starts_when_the_paid_period_ends(client, env):
    cid, _, ap = _setup(client, env)
    sub = row(env, subscriptions, cid)
    created = env.api.subscriptions[ap.subscription_id]
    assert created["start_at"] == int(aware(sub.period_end).timestamp())
    assert env.api.plans[created["plan_id"]]["item"]["amount"] == ap.amount == round(5807_00 * 12 * 1.18)
    assert env.api.plans[created["plan_id"]]["period"] == "yearly" and ap.status == "created"
    assert _approve(client, ap, sig="0" * 64).status_code == 400
    assert row(env, autopay_t, cid).status == "created"
    assert _approve(client, ap).status_code == 200
    assert row(env, autopay_t, cid).status == "authenticated"
    assert "AutoPay is approved" in client.get("/billing").text


def test_a_charge_renews_exactly_once(client, env):
    cid, _, ap = _setup(client, env)
    _approve(client, ap)
    end = aware(row(env, subscriptions, cid).period_end)
    assert _charged(client, env, ap, "evt_c1", amount=100).status_code == 200  # wrong amount: not applied
    assert aware(row(env, subscriptions, cid).period_end) == end
    assert any("AutoPay charge needs a look" in s for s in env.mailer.subjects())
    pid = env.api.charge(ap.subscription_id)
    body = {"event": "subscription.charged", "payload": {"subscription": {"entity": {"id": ap.subscription_id}},
                                                         "payment": {"entity": {"id": pid}}}}
    assert _hook(client, body, "evt_c2").status_code == 200
    assert _hook(client, body, "evt_c3").status_code == 200  # same payment, new event id: still once
    sub = row(env, subscriptions, cid)
    assert aware(sub.period_end) - end > timedelta(days=360) and sub.stage == "active"
    with env.engine.connect() as c:
        assert c.execute(select(func.count()).select_from(orders).where(orders.c.kind == "renewal")).scalar() == 1
        assert c.execute(select(func.count()).select_from(invoices)).scalar() == 2
    assert row(env, autopay_t, cid).status == "active"


def test_amount_change_cancels_the_mandate_and_asks_again(client, env):
    cid, _, ap = _setup(client, env)
    _approve(client, ap)
    with env.engine.begin() as c:
        c.execute(subscriptions.update().where(subscriptions.c.company_id == cid).values(seats=80))
    autopay.sync(env.engine, env.s, env.gw, env.mailer)
    assert row(env, autopay_t, cid).status == "cancelled"
    assert env.api.subscriptions[ap.subscription_id]["status"] == "cancelled"
    assert any("approve AutoPay again" in s for s in env.mailer.subjects())
    autopay.sync(env.engine, env.s, env.gw, env.mailer)  # nothing live left: no second email
    assert sum("approve AutoPay again" in s for s in env.mailer.subjects()) == 1


def test_halted_mandate_turns_autopay_off_and_tells_the_owner(client, env):
    cid, _, ap = _setup(client, env)
    _approve(client, ap)
    body = {"event": "subscription.halted", "payload": {"subscription": {"entity": {"id": ap.subscription_id}}}}
    assert _hook(client, body, "evt_h1").status_code == 200
    assert row(env, autopay_t, cid).status == "halted"
    with env.engine.connect() as c:
        assert autopay.current(c, cid) is None
    assert any("AutoPay is off" in s for s in env.mailer.subjects())


def test_paying_by_hand_or_cancelling_ends_the_mandate(client, env):
    cid, csrf, ap = _setup(client, env)
    _approve(client, ap)
    r = client.post("/billing/renew", data={"csrf": csrf})
    oid = r.text.split('data-order="')[1].split('"')[0]
    pay(client, env, oid)
    assert row(env, autopay_t, cid).status == "cancelled"
    assert env.api.subscriptions[ap.subscription_id]["status"] == "cancelled"
    client.post("/billing/autopay", data={"csrf": csrf, "action": "on"})
    ap2 = row(env, autopay_t, cid)
    assert ap2.subscription_id != ap.subscription_id and ap2.status == "created"
    client.post("/billing/cancel", data={"csrf": csrf, "action": "cancel"})
    assert row(env, autopay_t, cid).status == "cancelled"
