# Architecture decision records

One file per decision: context, decision, consequences. Numbered in order; a superseded record says so at the top.

| # | Decision | Date |
|---|---|---|
| [0001](0001-control-plane-separate-package.md) | Control plane is a separate package (`control-plane/`), not part of the app | 6 Dec 2026 |
| [0002](0002-razorpay-gateway.md) | Razorpay as the payment gateway, behind one module | 6 Dec 2026 |
| [0003](0003-postgres-records-database.md) | PostgreSQL records database with append-only ledgers | 6 Dec 2026 |
| [0004](0004-scale-to-zero-wake-gate.md) | Scale-to-zero with office hours, a wake gate and a cell agent | 6 Dec 2026 |
| [0005](0005-renewal-lifecycle.md) | Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90 | 6 Dec 2026 |
| [0006](0006-glitchtip-crash-reports.md) | Self-hosted GlitchTip for crash reports | 6 Dec 2026 |
| [0007](0007-autopay-and-backups.md) | UPI AutoPay renewals and nightly encrypted backups | 6 Dec 2026 |
