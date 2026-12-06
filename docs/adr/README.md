# Architecture decision records

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

Why Vaqard is built the way it is. One file per decision; supersede rather than edit history (add a new ADR and mark
the old one "superseded by ADR-00NN"). Template: Status · Date, Context, Decision, Consequences.

| ADR | Decision | Status |
|---|---|---|
| [0001](0001-python-api-in-pnpm-turborepo-monorepo.md) | Python FastAPI API in a pnpm + Turborepo monorepo | accepted |
| [0002](0002-sqlite-fts5-single-file-store.md) | SQLite + FTS5 as the only database | accepted |
| [0003](0003-aes-gcm-with-hybrid-post-quantum-key-wrap.md) | AES-256-GCM per file, ML-KEM-768 + X25519 key wrap | accepted |
| [0004](0004-append-only-hash-chained-audit-log.md) | Append-only SHA3-256 audit chain, ML-DSA-65 checkpoints | accepted |
| [0005](0005-one-install-per-company.md) | One install, server and master key per company | accepted |
| [0006](0006-recovery-kit-harkeswanen-holds-no-key.md) | Owner holds the only key (Recovery Kit) | accepted |
| [0007](0007-feature-flags-off-by-default.md) | `KAVACH_FEATURES` flags off by default, listed exceptions | accepted |
| [0008](0008-company-defined-roles-and-permission-matrix.md) | Company-defined roles and permission matrix | accepted |
| [0009](0009-load-aware-search-rag-local-redis-llm-guard.md) | Load-aware search, local Redis cache, LLM guard | accepted |
| [0010](0010-ai-local-first-cloud-opt-in.md) | AI local first, cloud answers opt-in | accepted (plan) |
| [0011](0011-oracle-per-company-scale-to-zero.md) | Oracle per company with scale-to-zero | accepted (plan) |
| [0012](0012-compulsory-watermark-and-leak-tracer.md) | Compulsory watermark, optional leak tracer | accepted |
| [0013](0013-native-apps-with-screenshot-protection.md) | Native shells with screenshot protection | accepted |
| [0014](0014-name-vaqard-by-harkeswanen.md) | Name Vaqard by Harkeswanen; `kavach` identifiers kept | superseded by 0023 (identifiers) |
| [0015](0015-email-via-smtp-per-install.md) | Email over SMTP per install (Resend) | accepted |
| [0016](0016-control-plane-separate-package.md) | Control plane is a separate package (`control-plane/`) | accepted |
| [0017](0017-razorpay-gateway.md) | Razorpay as the payment gateway, behind one module | accepted |
| [0018](0018-postgres-records-database.md) | PostgreSQL records database with append-only ledgers | accepted |
| [0019](0019-scale-to-zero-wake-gate.md) | Scale-to-zero with office hours, a wake gate and a cell agent | accepted |
| [0020](0020-renewal-lifecycle.md) | Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90 | accepted |
| [0021](0021-glitchtip-crash-reports.md) | Self-hosted GlitchTip for crash reports | accepted |
| [0022](0022-autopay-and-backups.md) | UPI AutoPay renewals and nightly encrypted backups | accepted |
| [0023](0023-identifiers-renamed-to-vaqard.md) | Code identifiers renamed to Vaqard; stored names kept | accepted |

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:07 IST · Rename code identifiers to Vaqard (package, settings, workspace packages, image, service)
- 2026-12-07 02:10 IST · Control plane: nightly encrypted backups of company servers [skip ci]
- 2026-12-06 23:32 IST · Control plane: pay-first provisioning, scale-to-zero wake gate, renewal lifecycle, staff console
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
