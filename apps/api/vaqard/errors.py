"""Crash and error reports (VAQARD_FEATURES=error_reports) and the readiness check for uptime monitors.

Reports go to any Sentry-protocol server: the plan is a self-hosted GlitchTip (VAQARD_SENTRY_DSN), so no report
leaves Harkeswanen's own infrastructure. Before anything is sent, `scrub` removes what could identify a person or a
document: the user, cookies, headers, request bodies, query strings, local variables and breadcrumbs, and it masks
emails, tokens, Aadhaar and PAN numbers in every message and stack frame. Browser errors come in through
POST /api/client-errors (the DSN never reaches the browser) and get the same treatment.
"""

import re
import shutil
from typing import Any

from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from .config import VERSION
from .masking import mask_ids
from .quota import client_ip

_EMAIL = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")
_TOKEN = re.compile(r"\b(eyJ[\w-]+\.[\w-]+\.[\w-]+|Bearer\s+\S+|[A-Za-z0-9_-]{32,})\b")
_DIGITS = re.compile(r"\b\d{9,}\b")  # account, phone and ID numbers
_started = False


def clean(text: str) -> str:
    text = _TOKEN.sub("[token]", _EMAIL.sub("[email]", text))
    return _DIGITS.sub("[number]", mask_ids(text)[0])


def _walk(value: Any) -> Any:
    if isinstance(value, str):
        return clean(value)
    if isinstance(value, list):
        return [_walk(v) for v in value]
    if isinstance(value, dict):
        return {k: _walk(v) for k, v in value.items() if k != "vars"}  # stack-frame locals never leave
    return value


def scrub(event: dict, _hint: Any = None) -> dict:
    """Sentry before_send: keep what explains the error, drop what identifies a person or a file."""
    event.pop("user", None)
    event.pop("breadcrumbs", None)
    event.pop("server_name", None)
    req = event.get("request")
    if isinstance(req, dict):
        url = str(req.get("url", "")).split("?")[0]
        # Document ids in paths are opaque, but drop them anyway: the route is what matters.
        url = re.sub(r"/api/documents/[^/]+", "/api/documents/{id}", url)
        event["request"] = {"method": req.get("method"), "url": url}
    for key in ("message", "logentry", "exception", "extra", "tags", "contexts", "threads"):
        if key in event:
            event[key] = _walk(event[key])
    return event


def capture(event: dict) -> None:
    """Send one event (tests replace this)."""
    import sentry_sdk

    sentry_sdk.capture_event(event)


def start(settings) -> None:
    global _started
    if _started:
        return
    import sentry_sdk

    off = {"mode": "off"}
    # sentry-sdk 3: collect nothing personal at the source; `scrub` is the second line of defence.
    sentry_sdk.init(dsn=settings.sentry_dsn, environment=settings.environment, release=f"vaqard@{VERSION}",
                    max_breadcrumbs=0, traces_sample_rate=0.0, before_send=scrub, server_name="vaqard",
                    data_collection={"user_info": False, "cookies": off, "http_headers": {"request": off},
                                     "http_bodies": [], "url_query_params": off, "database_query_data": False,
                                     "stack_frame_variables": False, "frame_context_lines": 0})
    _started = True


class ClientError(BaseModel):
    message: str = Field(max_length=500)
    stack: str = Field(default="", max_length=4000)
    path: str = Field(default="", max_length=200)
    ua: str = Field(default="", max_length=200)


def register(app: FastAPI, ctx) -> None:
    settings, db = ctx.settings, ctx.db

    @app.get("/api/health/ready")
    def ready():
        """For uptime monitors (GlitchTip uptime, or any HTTP check): 200 when the install can serve, else 503."""
        checks = {"database": False, "vault": False, "disk": False}
        try:
            checks["database"] = db.one("SELECT COUNT(*) FROM audit_log") is not None
        except Exception:  # noqa: BLE001
            pass
        checks["vault"] = settings.vault_dir.is_dir() or not settings.vault_dir.exists()
        try:
            usage = shutil.disk_usage(settings.data_dir)
            checks["disk"] = usage.free / usage.total > 0.05
        except OSError:
            pass
        ok = all(checks.values())
        return JSONResponse({"ok": ok, "version": VERSION, "checks": checks}, status_code=200 if ok else 503)

    if not settings.on("error_reports"):
        return
    start(settings)

    @app.post("/api/client-errors", status_code=204)
    def client_error(body: ClientError, request: Request):
        if ctx.quota.hit("client_errors", f"ip:{client_ip(request)}", 30, 3600):
            path = body.path.split("?")[0].split("#")[0]
            capture(scrub({"level": "error", "logger": "web", "platform": "javascript",
                           "message": {"formatted": body.message},
                           "tags": {"source": "web", "path": path},
                           "extra": {"stack": body.stack, "browser": body.ua}}))
        return Response(status_code=204)
