# ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

- Status: accepted · Date: 2026-12-06 (PRs 25, 26)

## Context
Most HR leaks are an allowed user sharing a copy. A watermark that can be switched off protects nobody.

## Decision
Every view and download (PDF, image, TXT, DOCX) is stamped with who, when and CONFIDENTIAL; a file that can't be stamped
is refused rather than sent clean. With `leak_tracer`, each copy also carries a visible `ref XXXX-XXXX` code and hidden
marks; the code is stored in that access's audit row, so the copy → person link is covered by the hash chain.

## Consequences
- A watermark traces leaks; it cannot stop a photo of a screen (screenshot protection, ADR-0013, narrows that).
- Hidden marks don't survive retyping or a re-encoded photo, hence the visible code.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
