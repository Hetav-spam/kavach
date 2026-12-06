# ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero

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
