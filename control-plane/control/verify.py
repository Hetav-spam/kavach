"""Proof of the buyer's email before sign-up: a 6-digit emailed code, or Google sign-in (when configured).

Either way ends with a short-lived signed cookie (`cp_signup`) naming the verified address; POST /signup only accepts
that address, so the setup link and invoices always reach an inbox the buyer controls.
"""
from __future__ import annotations

import hashlib
import hmac
import secrets
import time
from typing import Annotated
from urllib.parse import urlencode

import jwt
from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import RedirectResponse, Response

from . import auth
from .core import EMAIL
from .pricing import PLANS
from .web import Ctx, ctx, limit, limit_to, page

router = APIRouter()
C = Annotated[Ctx, Depends(ctx)]

COOKIE, STATE_COOKIE = "cp_signup", "cp_gstate"
TTL = 2 * 3600                 # a verified address stays good for two hours of form filling
GOOGLE_AUTH = "https://accounts.google.com/o/oauth2/v2/auth"
GOOGLE_TOKEN = "https://oauth2.googleapis.com/token"  # noqa: S105 (endpoint, not a secret)
GOOGLE_ISSUERS = ("https://accounts.google.com", "accounts.google.com")


def _sig(c: Ctx, value: str) -> str:
    return hmac.new(c.s.secret_key.encode(), b"signup:" + value.encode(), hashlib.sha256).hexdigest()


def verified_email(request: Request, c: Ctx) -> str | None:
    """The address this browser proved within TTL, or None."""
    raw = request.cookies.get(COOKIE, "")
    try:
        email, exp, sig = raw.rsplit("|", 2)
        if int(exp) < time.time() or not hmac.compare_digest(sig, _sig(c, f"{email}|{exp}")):
            return None
    except ValueError:
        return None
    return email


def _set_verified(resp: Response, c: Ctx, email: str) -> None:
    exp = str(int(time.time()) + TTL)
    resp.set_cookie(COOKIE, f"{email}|{exp}|{_sig(c, f'{email}|{exp}')}", max_age=TTL, httponly=True,
                    secure=not c.s.testing, samesite="lax", path="/")


def choice(plan: str, cycle: str) -> tuple[str, str]:
    return (plan if plan in PLANS else "business", cycle if cycle in ("monthly", "yearly") else "yearly")


def _to_form(plan: str, cycle: str) -> RedirectResponse:
    return RedirectResponse("/signup?" + urlencode({"plan": plan, "cycle": cycle}), 303)


def verify_page(request: Request, c: Ctx, plan: str, cycle: str, status: int = 200, step: str = "email",
                email: str = "", error: str = "") -> Response:
    return page(request, "signup_verify.html", status, step=step, email=email, error=error, plan=plan, cycle=cycle,
                google=bool(c.s.google_client_id))


# -- emailed code -----------------------------------------------------------------------------------------------

@router.post("/signup/email")
def send_code(request: Request, c: C, email: Annotated[str, Form()], plan: Annotated[str, Form()] = "",
              cycle: Annotated[str, Form()] = "") -> Response:
    limit(request, c, "signup_code", 5, 3600)
    plan, cycle = choice(plan, cycle)
    email = email.strip().lower()
    if not EMAIL.fullmatch(email) or "|" in email:
        return verify_page(request, c, plan, cycle, 400, email=email, error="Enter a valid work email")
    limit_to(c, "signup_code", email)
    with c.engine.begin() as conn:
        code = auth.issue_code(conn, "signup", "", email)
    c.mailer.send([email], f"{c.s.product} sign-up code: {code}",
                  f"Your code is {code}. It expires in 10 minutes. If you didn't ask for it, ignore this email.")
    return verify_page(request, c, plan, cycle, step="code", email=email)


@router.post("/signup/code")
def check_code(request: Request, c: C, email: Annotated[str, Form()], code: Annotated[str, Form()],
               plan: Annotated[str, Form()] = "", cycle: Annotated[str, Form()] = "") -> Response:
    limit(request, c, "signup_verify", 10, 900)
    plan, cycle = choice(plan, cycle)
    email = email.strip().lower()
    with c.engine.begin() as conn:
        ok = auth.check_code(conn, "signup", "", email, code)
    if not ok:
        return verify_page(request, c, plan, cycle, 400, step="code", email=email,
                           error="That code is wrong or has expired")
    resp = _to_form(plan, cycle)
    _set_verified(resp, c, email)
    return resp


# -- Google sign-in (OpenID Connect, authorization code flow) ---------------------------------------------------

def _redirect_uri(c: Ctx) -> str:
    return f"{c.s.public_url}/auth/google/callback"


@router.get("/auth/google")
def google_start(request: Request, c: C, plan: str = "", cycle: str = "") -> Response:
    if not c.s.google_client_id:
        raise HTTPException(404)
    limit(request, c, "google_start", 20, 900)
    plan, cycle = choice(plan, cycle)
    state = secrets.token_urlsafe(24)
    q = urlencode({"client_id": c.s.google_client_id, "redirect_uri": _redirect_uri(c), "response_type": "code",
                   "scope": "openid email", "state": state, "prompt": "select_account"})
    resp = RedirectResponse(f"{GOOGLE_AUTH}?{q}", 303)
    resp.set_cookie(STATE_COOKIE, f"{state}|{plan}|{cycle}", max_age=600, httponly=True, secure=not c.s.testing,
                    samesite="lax", path="/auth/google")
    return resp


@router.get("/auth/google/callback")
def google_callback(request: Request, c: C, code: str = "", state: str = "", error: str = "") -> Response:
    if not c.s.google_client_id:
        raise HTTPException(404)
    limit(request, c, "google_callback", 20, 900)
    try:
        want, plan, cycle = request.cookies.get(STATE_COOKIE, "").split("|")
    except ValueError:
        want, plan, cycle = "", "", ""
    plan, cycle = choice(plan, cycle)
    if error or not code or not want or not hmac.compare_digest(want, state):
        return verify_page(request, c, plan, cycle, 400, error="Google sign-in was cancelled or expired. Try again.")
    email = _google_email(c, code)
    if email is None:
        return verify_page(request, c, plan, cycle, 400, error="Google didn't confirm a verified email. Use a code.")
    resp = _to_form(plan, cycle)
    resp.delete_cookie(STATE_COOKIE, path="/auth/google")
    _set_verified(resp, c, email)
    return resp


def _google_email(c: Ctx, code: str) -> str | None:
    """Swap the code for an ID token. It comes straight from Google over TLS with our client secret, so (per OpenID
    Connect Core 3.1.3.7) its claims are checked without re-verifying the signature."""
    r = c.http.post(GOOGLE_TOKEN, data={"code": code, "client_id": c.s.google_client_id,
                                         "client_secret": c.s.google_client_secret,
                                         "redirect_uri": _redirect_uri(c), "grant_type": "authorization_code"},
                    timeout=10)
    if r.status_code != 200 or "id_token" not in r.json():
        return None
    claims = jwt.decode(r.json()["id_token"], options={"verify_signature": False})
    email = str(claims.get("email", "")).lower()
    if (claims.get("aud") != c.s.google_client_id or claims.get("iss") not in GOOGLE_ISSUERS
            or claims.get("exp", 0) < time.time() or claims.get("email_verified") is not True
            or not EMAIL.fullmatch(email) or "|" in email):
        return None
    return email
