"""The buyer proves their email (code or Google) before the sign-up form, and only that address is used."""
from __future__ import annotations

import dataclasses
import re
import time
from urllib.parse import parse_qs, urlparse

import httpx
import jwt
from sqlalchemy import select

from conftest import SIGNUP
from control.db import contacts
from helpers import signup, verify_email


def test_form_needs_a_confirmed_email(client, env):
    assert "Email me a code" in client.get("/signup").text
    r = client.post("/signup", data=SIGNUP)
    assert r.status_code == 403 and "confirm your email" in r.text


def test_wrong_code_then_right_code(client, env):
    client.post("/signup/email", data={"email": "asha@acme.example", "plan": "small", "cycle": "monthly"})
    r = client.post("/signup/code", data={"email": "asha@acme.example", "code": "000000"})
    assert r.status_code == 400 and "wrong or has expired" in r.text
    r = verify_email(client, env)
    assert r.status_code == 303 and r.headers["location"].startswith("/signup?")
    assert 'value="asha@acme.example" readonly' in client.get("/signup").text


def test_only_the_confirmed_address_is_used(client, env):
    verify_email(client, env, "asha@acme.example")
    signup(client, env, email="someone@else.example")
    with env.engine.connect() as c:
        assert set(c.execute(select(contacts.c.email)).scalars()) == {"asha@acme.example"}


def test_tampered_cookie_is_ignored(client, env):
    verify_email(client, env)
    email, exp, sig = client.cookies["cp_signup"].rsplit("|", 2)
    client.cookies.clear()
    client.cookies.set("cp_signup", f"mallory@evil.example|{exp}|{sig}")
    assert client.post("/signup", data=SIGNUP).status_code == 403


def test_one_inbox_cannot_be_flooded(client, env):
    for _ in range(3):
        client.post("/signup/email", data={"email": "asha@acme.example"})
    assert client.post("/signup/email", data={"email": "asha@acme.example"}).status_code == 429


def _google(env, claims, status=200):  # noqa: ANN001, ANN202
    env.s = dataclasses.replace(env.s, google_client_id="gid.apps.googleusercontent.com", google_client_secret="gs")
    token = jwt.encode(claims, "unused", algorithm="HS256")

    def handler(req: httpx.Request) -> httpx.Response:
        assert req.url == "https://oauth2.googleapis.com/token"
        body = parse_qs(req.content.decode())
        assert body["client_secret"] == ["gs"] and body["code"] == ["c0de"]
        return httpx.Response(status, json={"id_token": token})

    env.http = httpx.Client(transport=httpx.MockTransport(handler))


def _start(client):  # noqa: ANN001, ANN202
    r = client.get("/auth/google?plan=small&cycle=monthly", follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"].startswith("https://accounts.google.com/")
    return parse_qs(urlparse(r.headers["location"]).query)["state"][0]


GOOD = {"iss": "https://accounts.google.com", "aud": "gid.apps.googleusercontent.com", "email": "Asha@Acme.example",
        "email_verified": True}


def test_google_sign_in_confirms_the_email(client, env):
    _google(env, {**GOOD, "exp": int(time.time()) + 300})
    assert "Continue with Google" in client.get("/signup").text
    state = _start(client)
    r = client.get(f"/auth/google/callback?code=c0de&state={state}", follow_redirects=False)
    assert r.status_code == 303 and "plan=small" in r.headers["location"]
    assert 'value="asha@acme.example" readonly' in client.get("/signup").text


def test_google_rejects_bad_state_and_unverified_email(client, env):
    _google(env, {**GOOD, "exp": int(time.time()) + 300, "email_verified": False})
    state = _start(client)
    assert client.get("/auth/google/callback?code=c0de&state=forged").status_code == 400
    r = client.get(f"/auth/google/callback?code=c0de&state={state}")
    assert r.status_code == 400 and client.cookies.get("cp_signup") is None


def test_google_off_without_a_client(client):
    assert client.get("/auth/google").status_code == 404
    assert "Continue with Google" not in client.get("/signup").text
    assert re.search(r"Email me a code", client.get("/signup").text)


def test_billing_codes_to_one_inbox_are_capped(client):
    for _ in range(3):
        client.post("/billing/login", data={"slug": "acme", "email": "asha@acme.example"})
    assert client.post("/billing/login", data={"slug": "acme", "email": "asha@acme.example"}).status_code == 429
