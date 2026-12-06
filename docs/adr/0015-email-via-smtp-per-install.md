# ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

- Status: accepted · Date: 2026-12-05, amended 2026-12-06

## Context
Sign-in codes, invites, resets, alerts and support mail need a sender. Customers may want their own domain.

## Decision
`mailer.py` sends over SMTP settings in each install's `.env` (`KAVACH_SMTP_HOST/PORT/USER/PASSWORD/FROM/TLS`). Our own
installs use Resend's free tier with a sending-only API key as the SMTP password, on a sending domain whose DNS has only
Resend's records, so the root domain's mail is untouched. Email codes are described truthfully: a code on sign-up and
new browsers, not passwordless and not full MFA.

## Consequences
- Each company can bring its own SMTP; no vendor lock-in.
- Resend is a sub-processor for our installs (compliance/DATA_MAP.md).

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
