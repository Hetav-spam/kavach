"""Staff console: password + TOTP, roles, audit of every view, Excel export without formula injection."""
from __future__ import annotations

import io
import time

from openpyxl import load_workbook
from sqlalchemy import select

from control.auth import new_totp_secret, ph, totp_at
from control.db import staff, staff_audit, utcnow
from helpers import pay, signup


def add_staff(env, email, role):  # noqa: ANN001, ANN202
    secret = new_totp_secret()
    with env.engine.begin() as c:
        c.execute(staff.insert().values(email=email, name=email, role=role, password_hash=ph.hash("correct horse 1"),
                                        totp_secret=secret, active=True, created_at=utcnow()))
    return secret


def login(client, email, secret, step_offset=0):  # noqa: ANN001, ANN202
    code = totp_at(secret, int(time.time() // 30) + step_offset)
    return client.post("/staff/login", data={"email": email, "password": "correct horse 1", "code": code},
                       follow_redirects=False)


def test_staff_needs_password_and_totp(client, env):
    secret = add_staff(env, "fin@hk.example", "finance")
    assert client.get("/staff", follow_redirects=False).status_code == 303
    r = client.post("/staff/login", data={"email": "fin@hk.example", "password": "correct horse 1",
                                          "code": "000000"})
    assert r.status_code == 401
    assert login(client, "fin@hk.example", secret).status_code == 303
    assert client.get("/staff").status_code == 200
    with env.engine.connect() as c:
        actions = [r.action for r in c.execute(select(staff_audit.c.action))]
    assert "sign_in_failed" in actions and "sign_in" in actions and "view" in actions


def test_totp_code_cannot_be_reused(client, env):
    secret = add_staff(env, "sup@hk.example", "support")
    assert login(client, "sup@hk.example", secret).status_code == 303
    client.cookies.clear()
    assert login(client, "sup@hk.example", secret).status_code == 401


def test_lockout_after_five_failures(client, env):
    secret = add_staff(env, "x@hk.example", "support")
    for _ in range(5):
        client.post("/staff/login", data={"email": "x@hk.example", "password": "wrong", "code": "1"})
    assert login(client, "x@hk.example", secret).status_code == 401


def test_roles_and_export(client, env):
    pay(client, env, signup(client, env, company="=HYPERLINK(\"http://evil\")"))
    sup = add_staff(env, "sup@hk.example", "support")
    login(client, "sup@hk.example", sup)
    assert client.get("/staff/export.xlsx").status_code == 403
    assert client.get("/staff/revenue").status_code == 403
    assert "HYPERLINK" in client.get("/staff/customers").text
    client.cookies.clear()
    fin = add_staff(env, "fin@hk.example", "finance")
    login(client, "fin@hk.example", fin)
    r = client.get("/staff/export.xlsx")
    assert r.status_code == 200
    wb = load_workbook(io.BytesIO(r.content))
    assert wb["Customers"]["A2"].value.startswith("'=")  # written as text, not a formula
    assert wb["Payments"].max_row == 2 and wb["Invoices"].max_row == 2


def test_staff_actions_need_csrf(client, env):
    pay(client, env, signup(client, env))
    owner = add_staff(env, "o@hk.example", "owner")
    login(client, "o@hk.example", owner)
    from helpers import company_id
    cid = company_id(env)
    r = client.post(f"/staff/customers/{cid}/hold", data={"action": "on", "reason": "dispute 123"})
    assert r.status_code == 403
