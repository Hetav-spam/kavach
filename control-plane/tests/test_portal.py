"""Owner billing page: emailed code sign-in, office hours lock, after-hours list, credits checkout."""
from __future__ import annotations

import re

from control.auth import COOKIE, csrf_token
from control.db import companies, contacts
from helpers import company_id, pay, row, signup


def billing_login(client, env):  # noqa: ANN001, ANN202
    client.post("/billing/login", data={"slug": "acme-logistics-pvt-ltd", "email": "asha@acme.example"})
    code = re.search(r"code: (\d{6})", env.mailer.subjects()[-1]).group(1)
    r = client.post("/billing/verify", data={"slug": "acme-logistics-pvt-ltd", "email": "asha@acme.example",
                                             "code": code}, follow_redirects=False)
    assert r.status_code == 303
    return csrf_token(env.s.secret_key, client.cookies.get(COOKIE["owner"]))


def test_billing_sign_in_does_not_reveal_contacts(client, env):
    pay(client, env, signup(client, env))
    n = len(env.mailer.sent)
    r = client.post("/billing/login", data={"slug": "acme-logistics-pvt-ltd", "email": "who@else.example"})
    assert r.status_code == 200 and "code is on its way" in r.text and len(env.mailer.sent) == n
    r = client.post("/billing/verify", data={"slug": "acme-logistics-pvt-ltd", "email": "who@else.example",
                                             "code": "123456"})
    assert r.status_code == 400


def test_billing_page_and_office_hours_lock(client, env):
    pay(client, env, signup(client, env))
    csrf = billing_login(client, env)
    page = client.get("/billing")
    assert page.status_code == 200 and "Starter" in page.text and "Mon–Sat, 09:00–19:00" in page.text
    days = ["0", "1", "2", "3", "4"]
    r = client.post("/billing/hours", data={"csrf": csrf, "days": days, "start": "10:00", "end": "18:00"},
                    follow_redirects=False)
    assert "Mon–Fri, 10:00–18:00" in client.get(r.headers["location"]).text  # free correction within 24 h
    r = client.post("/billing/hours", data={"csrf": csrf, "days": days, "start": "08:00", "end": "18:00"},
                    follow_redirects=False)
    assert "can+next+be+changed" in r.headers["location"]
    assert client.post("/billing/hours", data={"csrf": "bad", "days": days, "start": "08:00", "end": "18:00"}
                       ).status_code == 403


def test_after_hours_list_and_credit_checkout(client, env):
    pay(client, env, signup(client, env))
    csrf = billing_login(client, env)
    client.post("/billing/after-hours", data={"csrf": csrf, "action": "add", "email": "HR.Lead@acme.example",
                                              "name": "HR lead"})
    cid = company_id(env)
    from sqlalchemy import select
    with env.engine.connect() as c:
        assert c.execute(select(contacts.c.email).where(contacts.c.kind == "after_hours")).scalar_one() == \
            "hr.lead@acme.example"
    r = client.post("/billing/credits", data={"csrf": csrf, "pack": "medium"})
    assert r.status_code == 200 and "Rs 2,360" in r.text  # Rs 2,000 + 18% GST
    oid = re.search(r'data-order="([^"]+)"', r.text).group(1)
    pay(client, env, oid)
    assert "2200 credits" in client.get("/billing").text
    assert row(env, companies, cid).status == "provisioning"


def test_gate_paused_vault(client, env):
    from datetime import timedelta
    from control import lifecycle
    from helpers import live_company, mon, set_period_end
    cid, _ = live_company(client, env)
    set_period_end(env, cid, mon(0) - timedelta(days=40))
    lifecycle.run(env.engine, env.s, env.cloud, env.signer, env.mailer, now=mon(0))
    r = client.get("/w/acme-logistics-pvt-ltd")
    assert "This vault is paused" in r.text
    assert client.post("/api/gate/acme-logistics-pvt-ltd/wake").status_code == 409
