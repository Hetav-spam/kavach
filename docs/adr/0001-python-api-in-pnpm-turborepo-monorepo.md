# ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo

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
