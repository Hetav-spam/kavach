# ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

- Status: accepted · Date: 2026-12-06 (owner) · Built in the control plane (PR 30, ADR-0019); needs the Oracle account

## Context
Vaqard is stateful (SQLite, vault files, master key) and must keep data in India. Cloudflare Containers lose disk on
sleep and keep secrets with Cloudflare; Hostinger lacks an API and isolation tools.

## Decision
Oracle Cloud Pay As You Go, paid capacity (not Always Free, which can be reclaimed), Mumbai with Hyderabad for backups.
Starter and Business servers sleep outside office hours and wake on demand through a wake gate that never sees data;
after-hours use is paid from prepaid credits; Always-on is an add-on. The public install (vaqard.vaquah.in) stays on
Always Free until the control plane exists.

## Consequences
- Prices assume 45% of the month awake (PRICING.md).
- Needs a control plane: provisioner, wake gate, credit ledger, licence, billing.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:08 IST · Docs: follow-up for PRs 28, 30 and 31 (control plane, passphrase kit)
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
