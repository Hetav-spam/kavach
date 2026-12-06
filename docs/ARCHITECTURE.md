# Architecture

```
 Browser (React + Vite, hash routes)                         docker compose
 ──────────────────────────────────                          ─────────────────────────────────────────────
 Login · Documents · Upload · Search · Audit ──HTTPS/JSON──▶  kavach (FastAPI + uvicorn, one container)
                                                              │
   POST /api/auth/login → JWT ───────────────────────────────▶│ auth.py      Argon2id, JWT HS256
   every request ────────────────────────────────────────────▶│ require()    ONE role gate (roles table)
                                                              │
   UPLOAD  file ─▶ sniff type ─▶ OCR (ocr.py, in memory) ─▶ classify.py (rules → Ollama → "Other")
                ─▶ crypto.py AES-256-GCM (fresh DEK) ─▶ DEK wrapped by ML-KEM-768 + X25519
                ─▶ vault/<id>.bin (ciphertext) + SQLite row (wrapped key) + FTS5 row (OCR text)
   SEARCH  q ─▶ safe FTS5 query ─▶ WHERE MATCH AND <role scope> ─▶ bm25 ─▶ escaped snippet with <mark>
   OPEN    id ─▶ scope check (403) ─▶ unwrap DEK ─▶ decrypt (GCM tag check, 409 on tamper) ─▶ [watermark] ─▶ bytes
   AUDIT   every action ─▶ audit_log (append-only triggers, SHA3-256 chain) ─▶ ML-DSA-65 signed checkpoints
                                                              │
                                   volume kavach-data:/data ──┤  vault/*.bin, kavach.db (SQLite WAL)
                                   ./secrets → /run/secrets ──┘  master_key (read-only)
                                   Ollama Cloud / local Ollama ◀── classify fallback (optional)
```

## Why these choices
| Decision | Reason |
|---|---|
| Python + FastAPI backend | Tesseract and PyMuPDF are first-class in Python; PyMuPDF also does download watermarks. |
| SQLite + FTS5 | Zero-ops, one file, built-in bm25 ranking and snippets; role filter is a plain SQL condition. |
| Monorepo (pnpm + Turborepo) | Same layout as our earlier project (Invaq): `apps/*`, `packages/*`, one `turbo run lint typecheck test build`. |
| One container serving API + web | `docker compose up` is the whole install; no CORS in production. |
| Hybrid PQC key wrap | NIST-standard ML-KEM-768 with X25519 (same hybrid idea as modern TLS) via `cryptography` 51; no extra native libs. |
| Feature flags (`KAVACH_FEATURES`) | Extra behaviour can be switched on without touching encryption or audit code. |

## Data model (SQLite)
`roles(name, search_scope, permissions)` · `employees(employee_id, name, department)` ·
`users(username, name, password_hash, role, department, employee_id)` · `doc_types(name, keywords)` ·
`documents(id, filename, mime, size, doc_type, type_source, department, owner_employee_id, is_scan, wrapped_key, cipher_sha3, …, expires_at)` ·
`docs_fts(doc_id, filename, content)` (FTS5) · `delete_requests(…)` · `audit_log(id, ts, username, role, action, doc_id, doc_name, detail, prev_hash, hash)` ·
`audit_checkpoints(upto_id, chain_hash, ts, signature)`.

## Module map (apps/api/kavach)
`config.py` settings/env · `crypto.py` AES-GCM, hybrid KEM, ML-DSA, key derivation · `vault.py` upload pipeline,
decrypt, crypto-shred · `ocr.py` extraction/OCR · `classify.py` type rules + Ollama · `search.py` FTS5 query + snippets ·
`auth.py` users, JWT, scope clause · `audit.py` chain + checkpoints · `watermark.py` · `seed.py`/`samples_loader.py` ·
`main.py` routes.

## Control plane (6 Dec 2026)
Sign-up, payment, provisioning, scale-to-zero, renewals and the staff console live in a separate package,
[control-plane/](../control-plane/README.md), with a small cell agent on every company server (Caddy → agent → app).
Decisions: [docs/adr/](adr/README.md). Operations: [runbooks/control-plane.md](runbooks/control-plane.md).
