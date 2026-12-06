"""Provision after payment; scale-to-zero with office hours, the wake gate and after-hours credits."""
from __future__ import annotations

import json
from datetime import timedelta

from sqlalchemy import select

from control import credits
from control.db import companies, credit_ledger, server_sessions, servers, subscriptions
from control.pricing import PLANS
from helpers import live_company, mon, row


def test_provisioning_emails_a_one_time_setup_code(client, env):
    cid, _ = live_company(client, env)
    srv = row(env, servers, cid)
    assert srv.state == "running" and "boot" not in srv.refs and srv.provision_token_hash == ""
    assert row(env, companies, cid).status == "live"
    welcome = [b for _, s, b in env.mailer.sent if "vault is ready" in s][0]
    assert "acme-logistics-pvt-ltd.vault.example.test/app" in welcome
    doc = json.loads(env.cloud.last_user_data.split("\n", 1)[1])  # JSON cloud-config: nothing can break out
    app_env = [f for f in doc["write_files"] if f["path"].endswith("app.env")][0]
    assert "KAVACH_AI_PROVIDER=none" in app_env["content"] and app_env["permissions"] == "0600"
    assert "KAVACH_SEED_DEMO=0" in app_env["content"]
    # the provisioning token is single-use
    r = client.post("/api/cells/register", json={"company_id": cid, "provision_token": "x", "public_key": "y"})
    assert r.status_code in (400, 403)


def test_heartbeat_needs_the_agent_key(client, env):
    cid, _ = live_company(client, env)
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cellagent_helper import token
    body = b'{"app_healthy": true}'
    r = client.post(f"/api/cells/{cid}/heartbeat", content=body,
                    headers={"authorization": f"Bearer {token(cid, body, Ed25519PrivateKey.generate())}"})
    assert r.status_code == 401
    r = client.post(f"/api/cells/{cid}/heartbeat", content=b'{"inflight_writes": 5}',
                    headers={"authorization": f"Bearer {token(cid, body)}"})  # body swapped
    assert r.status_code == 401


def _state(env, cid):  # noqa: ANN001, ANN202
    return row(env, servers, cid).state


def test_sleeps_after_office_hours_and_wakes_before_them(client, env):
    cid, fleet = live_company(client, env)
    evening = mon(0, 19, 31)  # Monday, office hours end 19:00
    with env.engine.begin() as c:
        c.execute(servers.update().values(last_activity=evening - timedelta(minutes=31)))
    fleet.power(evening)
    assert _state(env, cid) == "stopping"
    fleet.power(evening + timedelta(minutes=1))
    assert _state(env, cid) == "stopped"
    fleet.power(mon(1, 8, 40))   # before the 15-minute warm-up: stays asleep
    assert _state(env, cid) == "stopped"
    fleet.power(mon(1, 8, 46))   # warm-up
    assert _state(env, cid) == "starting"
    fleet.power(mon(1, 8, 47))
    assert _state(env, cid) == "running"
    fleet.power(mon(6, 10, 0))  # Sunday daytime but it is running from before: idle rule applies
    assert _state(env, cid) == "stopping"


def test_busy_uploads_finish_before_sleep(client, env):
    cid, fleet = live_company(client, env)
    late = mon(0, 20, 5)   # 65 min after end: overrun
    with env.engine.begin() as c:
        c.execute(servers.update().values(last_activity=late - timedelta(minutes=1), inflight_writes=1))
    fleet.power(late)
    assert _state(env, cid) == "running"
    with env.engine.begin() as c:
        c.execute(servers.update().values(inflight_writes=0))
    fleet.power(late)
    assert _state(env, cid) == "stopping"


def _asleep(client, env):  # noqa: ANN001, ANN202
    cid, fleet = live_company(client, env)
    with env.engine.begin() as c:
        c.execute(servers.update().values(state="stopped"))
        c.execute(server_sessions.update().values(stopped_at=mon(0, 20)))
    return cid, fleet


def test_after_hours_wake_needs_a_listed_person_and_credits(client, env, monkeypatch):
    cid, fleet = _asleep(client, env)
    night = mon(0, 22, 0)
    monkeypatch.setattr("control.gate.utcnow", lambda: night)
    st = client.get("/api/gate/acme-logistics-pvt-ltd/status").json()
    assert st["state"] == "asleep" and st["in_hours"] is False
    assert client.post("/api/gate/acme-logistics-pvt-ltd/wake", data={"after_hours": "true"}).status_code == 401
    # someone not on the list gets no code
    client.post("/w/acme-logistics-pvt-ltd/code", data={"email": "stranger@example.test"})
    assert not any("after-hours code" in s for s in env.mailer.subjects())
    client.post("/w/acme-logistics-pvt-ltd/code", data={"email": "asha@acme.example"})  # the owner
    code = [s for s in env.mailer.subjects() if "after-hours code" in s][-1].rsplit(" ", 1)[1]
    assert client.post("/w/acme-logistics-pvt-ltd/verify", data={"email": "asha@acme.example", "code": code},
                       follow_redirects=False).status_code == 303
    r = client.post("/api/gate/acme-logistics-pvt-ltd/wake", data={"after_hours": "true"})
    assert r.status_code == 402  # no credits
    with env.engine.begin() as c:
        credits.grant(c, cid, 500_00, ref="test")
    assert client.post("/api/gate/acme-logistics-pvt-ltd/wake").status_code == 400  # must confirm the charge
    r = client.post("/api/gate/acme-logistics-pvt-ltd/wake", data={"after_hours": "true"})
    assert r.status_code == 200 and _state(env, cid) == "starting"
    with env.engine.connect() as c:
        sess = c.execute(select(server_sessions).where(server_sessions.c.stopped_at.is_(None))).first()
    assert sess.reason == "after_hours" and sess.started_by == "asha@acme.example"
    # 23 minutes 10 seconds of use, then 5 minutes idle: billed for 24 started minutes at 0.5 credits
    fleet.power(night + timedelta(seconds=30))
    with env.engine.begin() as c:
        c.execute(servers.update().values(last_activity=night + timedelta(minutes=23, seconds=10)))
    fleet.power(night + timedelta(minutes=28, seconds=10))
    assert _state(env, cid) == "stopping"
    with env.engine.connect() as c:
        used = c.execute(select(credit_ledger.c.delta).where(credit_ledger.c.reason == "after_hours")).scalar_one()
    assert used == -(29 * 50)  # 28 min 10 s awake -> 29 started minutes x 0.5 credits


def test_office_hours_wake_is_free_and_open(client, env, monkeypatch):
    cid, _ = _asleep(client, env)
    monkeypatch.setattr("control.gate.utcnow", lambda: mon(1, 11, 0))
    r = client.post("/api/gate/acme-logistics-pvt-ltd/wake")
    assert r.status_code == 200 and _state(env, cid) == "starting"


def test_credits_running_out_warns_then_stops(client, env):
    cid, fleet = _asleep(client, env)
    night = mon(0, 22, 0)
    with env.engine.begin() as c:
        credits.grant(c, cid, 5_00, ref="test")   # 5 credits = 10 minutes on Starter
        from control.fleet import start
        start(c, env.cloud, row(env, servers, cid), "after_hours", "asha@acme.example", night)
    fleet.power(night + timedelta(seconds=10))
    for minute in (6, 11):
        with env.engine.begin() as c:
            c.execute(servers.update().values(last_activity=night + timedelta(minutes=minute)))
        fleet.power(night + timedelta(minutes=minute))
    assert any("minutes of after-hours credits left" in s for s in env.mailer.subjects())
    assert _state(env, cid) == "stopping"
    with env.engine.connect() as c:
        assert credits.balance(c, cid) == 0  # never charged past the balance


def test_monthly_cap_and_always_on(client, env):
    cid, fleet = live_company(client, env)
    plan = PLANS["starter"]
    with env.engine.begin() as c:
        credits.grant(c, cid, 3000_00, ref="t")
        assert credits.chargeable(c, cid, plan, 2000_00, mon(0)) == plan.always_on_price
    with env.engine.begin() as c:
        c.execute(subscriptions.update().values(always_on=True))
        c.execute(servers.update().values(state="stopped"))
    fleet.power(mon(6, 3, 0))  # Sunday 3 am
    assert _state(env, cid) == "starting"


def test_ledger_is_append_only(env, client):
    cid, _ = live_company(client, env)
    import pytest
    from sqlalchemy.exc import DBAPIError, IntegrityError
    with env.engine.begin() as c:
        credits.grant(c, cid, 100, ref="t")
    for stmt in (credit_ledger.update().values(delta=999999), credit_ledger.delete()):
        with pytest.raises((DBAPIError, IntegrityError)):
            with env.engine.begin() as c:
                c.execute(stmt)


def test_credit_packs_expire_oldest_first(client, env):
    cid, _ = live_company(client, env)
    t0 = mon(-400)
    with env.engine.begin() as c:
        c.execute(credit_ledger.insert().values(company_id=cid, ts=t0, delta=500_00, reason="pack", ref="a",
                                                expires_at=t0 + timedelta(days=365), note=""))
        c.execute(credit_ledger.insert().values(company_id=cid, ts=t0 + timedelta(days=30), delta=-200_00,
                                                reason="after_hours", ref="s1", note=""))
        c.execute(credit_ledger.insert().values(company_id=cid, ts=t0 + timedelta(days=60), delta=500_00,
                                                reason="pack", ref="b", expires_at=t0 + timedelta(days=425), note=""))
        expired = credits.expire(c, cid, t0 + timedelta(days=366))
        assert expired == 300_00 and credits.balance(c, cid) == 500_00
        assert credits.expire(c, cid, t0 + timedelta(days=367)) == 0  # once


def test_balance_alerts_once_per_threshold(client, env):
    cid, fleet = live_company(client, env)
    with env.engine.begin() as c:
        credits.grant(c, cid, 500_00, ref="pack")
        c.execute(credit_ledger.insert().values(company_id=cid, ts=mon(0), delta=-410_00, reason="after_hours",
                                                ref="s", note=""))
    fleet.credit_alerts()
    fleet.credit_alerts()
    assert sum("credits at 20%" in s for s in env.mailer.subjects()) == 1
    with env.engine.begin() as c:
        c.execute(credit_ledger.insert().values(company_id=cid, ts=mon(0), delta=-90_00, reason="after_hours",
                                                ref="s2", note=""))
    fleet.credit_alerts()
    assert any("credits at 0%" in s for s in env.mailer.subjects())


def test_daily_after_hours_summary(client, env):
    from control import lifecycle
    cid, fleet = live_company(client, env)
    with env.engine.begin() as c:
        c.execute(server_sessions.insert().values(company_id=cid, reason="after_hours", started_by="hr@acme.example",
                                                  started_at=mon(0, 22), stopped_at=mon(0, 22, 23), units=12_00))
    lifecycle.daily_summary(env.engine, env.s, env.mailer, mon(1, 9))
    body = [b for _, s, b in env.mailer.sent if "after-hours use on" in s][0]
    assert "hr@acme.example: 22:00, 23 min, 12 credits" in body
