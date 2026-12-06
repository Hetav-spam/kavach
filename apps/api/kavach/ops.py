"""Commercial features ported from Invaq (6 Dec 2026), each behind its own KAVACH_FEATURES flag, off by default.

    analytics      in-app action tracking (pseudonymous, on the company's own server) + usage summary for admins
    experiments    A/B tests on the public website: stable variant per visitor, views, conversions, significance
    contact_sales  website contact-sales form → stored lead + email to KAVACH_SALES_EMAIL
    support        in-app help, bug report and idea form → ticket + email to KAVACH_SUPPORT_EMAIL
    email_invites  invite and password-reset links by email (instead of admin-typed temporary passwords)
    error_reports  crash and error reports to a Sentry-protocol server (self-hosted GlitchTip), personal data stripped
    data_requests  employee data export (ZIP) and erasure on request (DPDP Act 2023)

Each module adds its routes through `register(app, ctx)`, so main.py only wires them up here.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable

from fastapi import FastAPI

from .audit import AuditLog
from .config import Settings
from .crypto import KeyRing
from .db import Database
from .quota import Quota


@dataclass
class Ctx:
    settings: Settings
    db: Database
    keys: KeyRing
    audit: AuditLog
    current_user: Callable[..., Any]
    require: Callable[[str], Callable[..., Any]]
    feature: Callable[[str], Callable[[], None]]
    company: Callable[[], str]
    rag: Any
    quota: Quota


def check_setup(settings: Settings) -> None:
    """Fail at start-up, not at the first request, when a flag is on without the settings it needs."""
    smtp = bool(settings.smtp_host and settings.smtp_from)
    needs = {
        "support": (smtp and bool(settings.support_email), "KAVACH_SMTP_HOST, KAVACH_SMTP_FROM and KAVACH_SUPPORT_EMAIL"),
        "contact_sales": (smtp and bool(settings.sales_email), "KAVACH_SMTP_HOST, KAVACH_SMTP_FROM and KAVACH_SALES_EMAIL"),
        "email_invites": (smtp and bool(settings.public_url), "KAVACH_SMTP_HOST, KAVACH_SMTP_FROM and KAVACH_PUBLIC_URL"),
        "error_reports": (bool(settings.sentry_dsn), "KAVACH_SENTRY_DSN"),
    }
    for flag, (ok, what) in needs.items():
        if settings.on(flag) and not ok:
            raise RuntimeError(f"KAVACH_FEATURES={flag} needs {what}")


def register_all(app: FastAPI, ctx: Ctx) -> None:
    from . import account_links, analytics, dsr, errors, experiments, sales, support

    errors.register(app, ctx)  # health/ready is always on; reports only with error_reports
    for name, mod in (("analytics", analytics), ("experiments", experiments), ("support", support),
                      ("contact_sales", sales), ("email_invites", account_links), ("data_requests", dsr)):
        if ctx.settings.on(name):
            mod.register(app, ctx)
