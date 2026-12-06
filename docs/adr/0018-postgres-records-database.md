# 0018. PostgreSQL records database with append-only ledgers

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

**Status:** accepted, 6 Dec 2026

## Context
Harkeswanen needs business records: companies, contacts, plans, subscriptions, orders, GST invoices, credits, servers,
lifecycle events, emails sent and staff actions. It must never hold documents, OCR text, employee files or keys.

## Decision
PostgreSQL 18 on the control-plane server (SQLite only in tests). SQLAlchemy Core tables in `control/db.py`, created
at start (`migrate`). Money in paise as integers. Database triggers refuse UPDATE and DELETE on `credit_ledger`,
`lifecycle_events` and `staff_audit`. Invoice numbers come from a gap-free counter per financial year (row lock).

## Consequences
- History can't be rewritten by a bug or a hurried support fix; corrections are new rows (credit adjustments).
- Schema changes after launch need a migration tool (Alembic) before the first change; listed in the launch checklist.
- Nightly encrypted backups of this database to Oracle Object Storage (Hyderabad) are an ops task (runbook).

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
<!-- /doc-log:end -->
