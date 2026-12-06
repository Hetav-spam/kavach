# ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none

- Status: accepted · Date: 2026-12-06 (owner)

## Context
A lost master key means lost documents. Escrow by Harkeswanen (2-of-3) was considered, but it would make Harkeswanen
able to read customer files, which contradicts the product promise.

## Decision
Right after setup the first admin downloads the master key as a Recovery Kit and types back its last 8 characters. The
server then never serves the key again (admin-only, audited, rate limited). With `split_recovery`, the kit can be n
Shamir shares (any k rebuild), rebuilt offline by `scripts/recover_key.py`, which checks the key fingerprint.

## Consequences
- Harkeswanen cannot recover a company's data; support must say so plainly, and the wording is on the setup screen.
- Restore needs the kit plus a `/data` backup (runbooks/key-recovery.md, runbooks/backup-and-restore.md).
