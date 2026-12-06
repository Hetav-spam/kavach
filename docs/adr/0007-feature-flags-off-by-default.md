# ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

- Status: accepted · Date: 2026-12-04, amended 2026-12-05 and 2026-12-06

## Context
Finale changes had to be switchable without touching encryption or audit code; commercial plans now differ by feature.

## Decision
Each optional feature has a flag in `KAVACH_FEATURES` (comma list), off by default, with a test. Flags that need
settings (SMTP, inboxes, DSN) refuse to start without them, and `all` leaves them out unless named.
Exceptions, on by default because they replace core behaviour rather than add a path: the per-access audit (5 Dec),
company-defined roles (PR 24), the compulsory watermark and the commercial guardrails (PR 25). Email codes turn on by
themselves once `KAVACH_SMTP_HOST` and `KAVACH_SMTP_FROM` are set (`KAVACH_EMAIL_OTP=0` opts out). Old flag names
(`watermark`, `roles_ui`) still parse.

## Consequences
- A plan is a list of flags; the future licence service can sign that list.
- Every exception is recorded in MASTER_PLAN and here.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
