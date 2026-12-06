# ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

- Status: accepted · Date: 2026-12-04

## Context
The product promises OCR on scanned HR documents (Tesseract, PyMuPDF) and download watermarks. Our earlier product,
Invaq, is a TypeScript monorepo with a working docs, CI and agent workflow we wanted to reuse.

## Decision
Keep Invaq's monorepo shape (pnpm workspaces, Turborepo, `apps/*`, one `turbo run lint typecheck test build`), but write
the API in Python with FastAPI. The API package wraps pytest and ruff so Turborepo runs it like any other app.

## Consequences
- Best-in-class OCR and PDF bindings; watermarking and Word/PDF stamping in-process.
- No shared TypeScript package between API and web; API types are mirrored by hand in `apps/web/src/api.ts`.
- CI needs both a Python job (with Tesseract) and a Node job.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
