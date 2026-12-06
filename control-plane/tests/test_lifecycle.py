"""Renewal lifecycle: reminders, grace, read-only, stop on day 30, delete on day 90, renew to restore, holds."""
from __future__ import annotations

from datetime import timedelta

from sqlalchemy import select

from control import lifecycle, licence
from control.db import companies, lifecycle_events, servers, subscriptions
from control.signing import verify
from helpers import live_company, mon, pay, row, set_period_end


def run(env, now):  # noqa: ANN001, ANN202
    lifecycle.run(env.engine, env.s, env.cloud, env.signer, env.mailer, now=now)


def test_stage_timeline():
    assert [lifecycle.stage_for(d) for d in (-3, 0, 1, 7, 8, 29, 30, 89, 90)] == [
        "active", "active", "grace", "grace", "read_only", "read_only", "stopped", "stopped", "deleted"]


def test_reminders_once_each_and_the_full_path_to_deletion(client, env):
    cid, _ = live_company(client, env)
    end = mon(0, 10)
    set_period_end(env, cid, end)
    run(env, end - timedelta(days=7))
    run(env, end - timedelta(days=7, hours=-2))  # same day again: no duplicate
    assert sum("renews on" in s for s in env.mailer.subjects()) == 1
    run(env, end + timedelta(days=1))
    assert row(env, subscriptions, cid).stage == "grace"
    run(env, end + timedelta(days=8))
    assert row(env, subscriptions, cid).stage == "read_only"
    with env.engine.connect() as c:
        lic = verify(licence.issue(c, env.signer, cid, end + timedelta(days=8)), env.signer.public_pem())
    assert lic["read_only"] is True and "Read-only" in lic["banner"]["text"]
    run(env, end + timedelta(days=30))
    assert row(env, subscriptions, cid).stage == "stopped"
    assert row(env, servers, cid).state == "stopping"
    assert any("paused" in s for s in env.mailer.subjects())
    run(env, end + timedelta(days=89))
    assert any("permanent deletion in 1 days" in s for s in env.mailer.subjects())
    for i in range(4):  # destroy runs step by step
        run(env, end + timedelta(days=90, minutes=i))
    assert row(env, servers, cid).state == "deleted"
    assert row(env, subscriptions, cid).stage == "deleted" and row(env, companies, cid).status == "deleted"
    cert_mail = [b for _, s, b in env.mailer.sent if "certificate of deletion" in s][0]
    token = cert_mail.split("\n\n")[2].strip()
    cert = verify(token, env.signer.public_pem())
    assert cert["company_id"] == cid and cert["type"] == "certificate_of_deletion"
    assert ("terminate", "ocid.instance.1") in env.cloud.calls


def test_renewing_a_paused_vault_restores_it(client, env):
    cid, fleet = live_company(client, env)
    end = mon(0, 10)
    set_period_end(env, cid, end)
    run(env, end + timedelta(days=31))
    fleet.power(end + timedelta(days=31, minutes=1))
    assert row(env, servers, cid).state == "stopped"
    from control import billing
    with env.engine.begin() as c:
        co = billing.renewal_order(c, env.s, env.gw, cid)
    pid, _ = env.api.pay(co.gateway_order_id)
    billing.confirm_payment(env.engine, env.s, env.gw, env.mailer, co.gateway_order_id, pid)
    sub = row(env, subscriptions, cid)
    assert sub.stage == "active"
    fleet.power(mon(14, 11))  # a weekday in office hours after renewal
    assert row(env, servers, cid).state == "starting"


def test_support_hold_pauses_the_lifecycle(client, env):
    cid, _ = live_company(client, env)
    end = mon(0, 10)
    set_period_end(env, cid, end)
    with env.engine.begin() as c:
        c.execute(companies.update().values(hold=True, hold_reason="bank dispute"))
    run(env, end + timedelta(days=40))
    assert row(env, subscriptions, cid).stage == "active"
    assert row(env, servers, cid).state == "running"


def test_owner_can_delete_now(client, env):
    cid, _ = live_company(client, env)
    lifecycle.delete_now(env.engine, env.s, env.cloud, env.signer, env.mailer, cid, "asha@acme.example")
    for _ in range(4):
        run(env, None)
    assert row(env, servers, cid).state == "deleted"
    with env.engine.connect() as c:
        events = [e.event for e in c.execute(select(lifecycle_events.c.event))]
    assert "delete_requested" in events and "deleted" in events
