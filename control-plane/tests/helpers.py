from __future__ import annotations

import re
from datetime import datetime, timedelta, timezone

from sqlalchemy import select

from conftest import SIGNUP
from control.db import companies, orders, servers, subscriptions
from control.fleet import Fleet


def verify_email(client, env, email="asha@acme.example"):  # noqa: ANN001, ANN201
    """Prove the buyer's address the way a browser does: ask for a code, read it from the outbox, send it back."""
    client.post("/signup/email", data={"email": email})
    code = re.search(r"code is (\d{6})", env.mailer.sent[-1][2]).group(1)
    return client.post("/signup/code", data={"email": email, "code": code}, follow_redirects=False)


def signup(client, env, **over):  # noqa: ANN001, ANN201
    data = {**SIGNUP, **over}
    if client.cookies.get("cp_signup") is None:
        verify_email(client, env, data["email"])
    r = client.post("/signup", data=data)
    assert r.status_code == 200, r.text
    order_id = re.search(r'data-order="([^"]+)"', r.text).group(1)
    return order_id


def pay(client, env, order_id, **kw):  # noqa: ANN001, ANN201
    pid, sig = env.api.pay(order_id, **kw)
    return client.post("/checkout/return", data={"razorpay_order_id": order_id, "razorpay_payment_id": pid,
                                                 "razorpay_signature": sig})


def company_id(env) -> str:  # noqa: ANN001
    with env.engine.connect() as c:
        return c.execute(select(companies.c.id)).scalar_one()


def row(env, table, cid):  # noqa: ANN001, ANN201
    with env.engine.connect() as c:
        col = table.c.company_id if "company_id" in table.c else table.c.id
        return c.execute(select(table).where(col == cid)).first()


def live_company(client, env, **over):  # noqa: ANN001, ANN201
    """Sign up, pay, provision, register the agent and report healthy: a running company server."""
    pay(client, env, signup(client, env, **over))
    cid = company_id(env)
    fleet = Fleet(env.engine, env.s, env.cloud, env.signer, env.mailer)
    fleet.provision()   # launch
    fleet.provision()   # dns -> booting
    from cellagent_helper import register_and_beat
    register_and_beat(client, env, cid)
    fleet.provision()   # ready -> welcome email
    return cid, fleet


def set_period_end(env, cid, dt):  # noqa: ANN001, ANN201
    with env.engine.begin() as c:
        c.execute(subscriptions.update().where(subscriptions.c.company_id == cid).values(period_end=dt))


IST = timezone(timedelta(hours=5, minutes=30))


def mon(days=0, hh=12, mm=0, ss=0):  # noqa: ANN001, ANN201
    """A time in India, `days` after the first Monday at least 3 days from now (tests stay valid as time passes)."""
    today = datetime.now(IST).date()
    first = today + timedelta(days=3 + (7 - (today + timedelta(days=3)).weekday()) % 7)
    t = datetime.combine(first + timedelta(days=days), datetime.min.time(), IST).replace(hour=hh, minute=mm,
                                                                                         second=ss)
    return t.astimezone(timezone.utc)


__all__ = ["orders", "servers"]
