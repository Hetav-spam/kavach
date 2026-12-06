# ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

- Status: accepted · Date: 2026-12-04

## Context
HR files must be unreadable at rest, and the owner asked for "quantum" security. Stored HR data is a "harvest now,
decrypt later" target.

## Decision
Each file gets a fresh 256-bit data key and AES-256-GCM with the document id as associated data. The data key is
wrapped with a hybrid KEM (X25519 + ML-KEM-768, FIPS 203); both secrets go through HKDF-SHA3-256. All long-term keys
derive from one 32-byte master secret held as a Docker secret file, never in code, image or database. OCR runs in memory.

## Consequences
- The wrap holds while either algorithm holds; AES-256 is already quantum-resistant.
- An edited ciphertext fails the GCM tag: the API answers 409 and audits `tamper_detected`.
- Losing the master key loses the vault, which drives ADR-0006.
- `crypto.py` is off-limits to feature work.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
