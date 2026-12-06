# ADR-0002: SQLite + FTS5 as the only database

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

- Status: accepted · Date: 2026-12-04

## Context
Each company gets its own small server (ADR-0005). Typical installs hold 50 to 3,000 employees' documents. We need
full-text search with ranking and highlights, and the role filter must apply before ranking.

## Decision
One SQLite file (WAL mode) on the data volume holds metadata, roles, the FTS5 index (bm25, snippets) and the audit log.
Ciphertext lives next to it as `vault/<id>.bin`. The role scope is a plain `WHERE` condition in the same query as `MATCH`.

## Consequences
- Zero-ops, one file to back up with the vault folder; no database server to secure.
- OCR text in the FTS index is plain inside the database file (listed as an honest gap in SECURITY_NOTE; SQLCipher is
  the planned fix).
- Past roughly 3,000 employees per install, load-test and plan PostgreSQL plus an object-storage vault.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
