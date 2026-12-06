# ADR-0005: One install, one server and one master key per company

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

- Status: accepted · Date: 2026-12-04 (owner), hardened 2026-12-06 (PR 25)

## Context
Invaq is multi-tenant. Vaqard sells "your own server and your own master key" to HR teams that worry about shared SaaS.

## Decision
No tenancy in the code. Each company gets its own server running the same image. A fresh install shows first-time setup
only with the `KAVACH_SETUP_CODE` (12+ characters) set at provisioning; there is no public sign-up. The first start
records the master key's fingerprint and refuses any other key later. Demo data only with `KAVACH_SEED_DEMO=1`.

## Consequences
- Strong isolation story; a breach of one install exposes no other company.
- Sign-up, payment, provisioning, licences and fleet updates need a separate control plane (not built yet; FUTURE_UPDATES).
- Every price must cover one server per company: ≥ 50% profit after that server (PRICING.md).

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
