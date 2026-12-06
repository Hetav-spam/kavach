# ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

- Status: accepted · Date: 2026-12-06 (owner)

## Context
A lost master key means lost documents. Escrow by Harkeswanen (2-of-3) was considered, but it would make Harkeswanen
able to read customer files, which contradicts the product promise.

## Decision
Right after setup the first admin chooses a passphrase (12+ characters) and downloads the master key as a Recovery Kit
sealed with it (Argon2id, then AES-256-GCM; PR 31), then types back the last 8 characters of the kit line. The
server then never serves the key again (admin-only, audited, rate limited). With `split_recovery`, the kit can be n
Shamir shares (any k rebuild), rebuilt offline by `scripts/recover_key.py`; a sealed kit opens offline with
`scripts/open_kit.py`. Both check the key fingerprint and refuse to print the key to a terminal.

## Consequences
- Harkeswanen cannot recover a company's data; support must say so plainly, and the wording is on the setup screen.
- Restore needs the kit plus a `/data` backup (runbooks/key-recovery.md, runbooks/backup-and-restore.md).

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:08 IST · Docs: follow-up for PRs 28, 30 and 31 (control plane, passphrase kit)
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
