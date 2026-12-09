"""Website enquiries reach the staff console, signed, once, and are matched to the company that later pays."""
from __future__ import annotations

import hashlib
import hmac
import json
import time

from conftest import LEADS_SECRET
from helpers import pay, signup
from test_console import add_staff, login


def send(client, secret=LEADS_SECRET, **over):  # noqa: ANN001, ANN201
    body = json.dumps({"source_id": "vaqard.vaquah.in#1", "sent_at": time.time(), "name": "Asha Rao",
                       "email": "Asha@Acme.example", "company": "Acme Logistics", "employees": 120,
                       "phone": "", "plan": "starter", "message": "Need a demo", **over}).encode()
    sig = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    return client.post("/hooks/lead", content=body, headers={"x-vaqard-signature": sig})


def test_lead_needs_a_fresh_signature_and_is_stored_once(client):
    assert send(client, secret="wrong").status_code == 400
    assert send(client, sent_at=time.time() - 3600).status_code == 400
    assert send(client).json() == {"ok": True}
    assert send(client).json()["duplicate"] is True


def test_leads_page_matches_enquiry_to_payment(client, env):
    send(client)
    send(client, source_id="vaqard.vaquah.in#2", email="other@else.example", company="Other Co")
    secret = add_staff(env, "sup@hk.example", "support")
    login(client, "sup@hk.example", secret)
    html = client.get("/staff/leads").text
    assert "Acme Logistics" in html and "enquiry only" in html and "Need a demo" in html
    order = signup(client, env)  # same email as the lead (asha@acme.example)
    assert "signed up, not paid" in client.get("/staff/leads").text
    pay(client, env, order)
    html = client.get("/staff/leads").text
    assert ">paid<" in html and "Other Co" in html
    assert "Other Co" not in client.get("/staff/leads?q=acme").text
