# ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

- Status: accepted · Date: 2026-12-04

## Context
Buyers need to prove who opened which file, and that nobody (an admin included) quietly edited the record.

## Decision
`audit_log` rows are append-only (SQLite triggers abort UPDATE and DELETE). Each row stores SHA3-256(previous hash ‖
entry). "Seal" signs the chain head with ML-DSA-65 (FIPS 204). Every login, upload, view, download, search, type change,
setting change and refusal writes a row; refusals carry `denied` or `*_denied`.

## Consequences
- Tampering is detectable by anyone with "Verify chain"; a rewritten log can't be re-signed without the master key.
- New behaviour (insider alerts, leak tracer) hooks in after `record()` by subclassing; `audit.py` itself stays unchanged.
- Erasure requests strip a person's account but keep their audit rows (legal basis: security logging).

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
