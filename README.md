<p align="center">
  <img src="apps/web/public/site/brand/kavach-horizontal.svg" alt="Kavach" width="260">
</p>

<p align="center">
  <b>The encrypted HR document vault with proof.</b><br>
  Every offer letter, payslip and scan is encrypted before it touches the disk, searchable even inside scanned pages,
  opened only by the roles allowed to see it, and recorded in an audit log nobody can quietly edit.
</p>

<p align="center">
  <a href="https://kavach.vaquah.in">Website</a> ·
  <a href="docs/SECURITY_NOTE.md">Security</a> ·
  <a href="docs/ARCHITECTURE.md">Architecture</a> ·
  <a href="docs/API.md">API</a> ·
  <a href="docs/runbooks/deploy.md">Deploy</a>
</p>

<p align="center">
  <a href="https://github.com/Hetav-spam/kavach/actions/workflows/ci.yml"><img src="https://github.com/Hetav-spam/kavach/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <img src="https://img.shields.io/badge/encryption-AES--256--GCM-203864" alt="AES-256-GCM">
  <img src="https://img.shields.io/badge/key%20wrap-ML--KEM--768%20%2B%20X25519-1564C0" alt="ML-KEM-768 + X25519">
  <img src="https://img.shields.io/badge/audit-SHA3--256%20%2B%20ML--DSA--65-132549" alt="SHA3-256 + ML-DSA-65">
</p>

---

## Why Kavach

HR teams keep the most sensitive files a company has: identity proofs, salaries, appraisals and exit letters. They
usually sit in shared drives where anyone with the link can open them and nobody can say who did. Kavach gives each
company its own vault on its own server, with encryption, role-based access and a tamper-evident log that the company
can verify itself.

## Features

| | |
|---|---|
| **Encrypted storage** | AES-256-GCM with a fresh key per file, encrypted in memory. The plain file never touches the disk. |
| **Post-quantum key wrap** | Each file key is sealed with hybrid ML-KEM-768 + X25519 under a master key kept in a Docker secret, never in the code or the database. |
| **Search inside scans** | Tesseract OCR reads scans and phone photos at upload; SQLite FTS5 search with highlighted snippets, filtered by role inside the query. |
| **Automatic document types** | Keyword rules first, an AI model (Gemini or Ollama) as fallback; HR can correct any type and the change is logged. |
| **Role-based access** | Employees see their own files, HR sees one department, admins see everything. One server-side gate checks every request. |
| **Tamper-evident audit log** | Append-only, SHA3-256 hash-chained, with ML-DSA-65 signed checkpoints. Verify the whole chain in one click. |
| **Email sign-in codes** | Optional: after the password, a one-time code is emailed on sign-up and on each new browser. Any SMTP server per company (Resend's free tier works). |
| **Install as an app** | The dashboard installs from the browser on Windows, macOS, Linux, Android and iPhone, with its own icon and window. |
| **Guide and vault health** | Role tours, a setup checklist and a vault-health score, all computed by the server from the audit log. |
| **Extras, switched on per company** | Watermarked downloads, two-person deletion, retention with crypto-shredding, Aadhaar/PAN masking in the index, "who opened my files" for employees, live security proofs. |

## Security at a glance

| Layer | What Kavach uses | Where |
|---|---|---|
| File contents | AES-256-GCM, 256-bit key and 96-bit nonce per file | `apps/api/kavach/crypto.py` |
| File keys | ML-KEM-768 + X25519 hybrid wrap (Python `cryptography`) | `apps/api/kavach/crypto.py` |
| Master key | 32-byte secret file mounted read-only, outside the image and the database | `docker-compose.yml`, `secrets/` |
| Passwords and sessions | Argon2id, lockout after 5 failures, sessions revoked on password or role change | `apps/api/kavach/auth.py` |
| Audit log | SHA3-256 hash chain, database triggers block UPDATE and DELETE, ML-DSA-65 signed checkpoints | `apps/api/kavach/audit.py` |

Read the full model and its limits in [docs/SECURITY_NOTE.md](docs/SECURITY_NOTE.md). To report a vulnerability, see
[Security disclosure](https://kavach.vaquah.in/security-disclosure).

## Architecture

```mermaid
flowchart LR
  B[Browser<br>website + dashboard] -->|HTTPS| C[Caddy]
  C --> A[FastAPI<br>one role gate]
  A --> O[OCR + type detection]
  A --> V[(Vault<br>ciphertext only)]
  A --> D[(SQLite<br>metadata, FTS5, audit chain)]
  K[[Master key<br>Docker secret]] -.-> A
  A -.->|optional| G[Gemini / Ollama]
```

One install per company: one container image (API plus the built web app), one data volume and one master key.
Details in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Quick start

Requires Docker.

```bash
git clone https://github.com/Hetav-spam/kavach.git && cd kavach
cp .env.example .env            # set KAVACH_SEED_DEMO=1 for the fictional sample vault
docker compose up --build
```

Open **http://localhost:8080**.

- **Production** (`KAVACH_SEED_DEMO=0`, the default): the first visit shows a setup screen that creates your company and
  its first admin. There are no default accounts.
- **Demo** (`KAVACH_SEED_DEMO=1`): 10 fictional documents (4 scanned) for *Orion BPO Services (fictional)* and demo users
  with the password `kavach123`:

| User | Role | Sees |
|---|---|---|
| `emp.riya`, `emp.arjun` | Employee | their own documents |
| `hr.ops`, `hr.fin` | HR | their department's documents |
| `admin`, `admin2` | Admin | everything, plus the audit log |

The first start creates `secrets/master_key` (git-ignored). **Back it up.** Without it the vault cannot be opened.

> **Caution:** `docker compose down -v` deletes the data volume (every document and the audit log). The key stays.

## Configuration

All settings are environment variables, read from `.env` by Docker Compose.

| Variable | Default | Purpose |
|---|---|---|
| `KAVACH_SEED_DEMO` | `0` | `1` seeds the fictional demo company on first start |
| `KAVACH_FEATURES` | *(empty)* | Comma list or `all`: `watermark`, `retention`, `two_person_delete`, `roles_ui`, `types_ui`, `proofs_page`, `access_view`, `id_masking`, `guide`, `site`, `email_otp`, `rag_search` (`all` skips `email_otp`) |
| `KAVACH_AI_PROVIDER` | `ollama` | `gemini`, `ollama` or `none` for the type-detection fallback |
| `GEMINI_API_KEY`, `GEMINI_MODEL` | | Google AI Studio key and model |
| `GEMINI_EMBED_MODEL`, `KAVACH_RAG_MODE`, `KAVACH_RAG_OCR_BUSY`, `KAVACH_RAG_SEARCH_BUSY`, `KAVACH_RAG_CACHE_TTL` | `gemini-embedding-001`, `auto`, `2`, `8`, `300` | Load-aware RAG search (`rag_search`): high load = uploads in OCR or concurrent searches at or above the threshold |
| `UPSTASH_REDIS_REST_URL`, `UPSTASH_REDIS_REST_TOKEN` | | Upstash Redis TTL cache for `rag_search`; without them an in-process cache is used |
| `KAVACH_LLM_MAX_CHUNKS`, `KAVACH_LLM_MAX_CHARS` | `5`, `6000` | LLM guard: most excerpts and characters sent to Gemini per answer |
| `OLLAMA_URL`, `OLLAMA_API_KEY`, `OLLAMA_MODEL` | `https://ollama.com` | Ollama Cloud, or a local Ollama |
| `KAVACH_SMTP_HOST`, `_PORT`, `_USER`, `_PASSWORD`, `_FROM`, `_TLS` | port `587`, `starttls` | Mail server for sign-in codes (`email_otp`); the server refuses to start with the flag on and no host or sender |
| `KAVACH_SETUP_CODE` | *(empty)* | Public installs: first-run setup asks for this code |
| `KAVACH_PORT` | `8080` | Port on the host |

With `site` on, the public website is served at `/` and the dashboard moves to `/app`. Without a reachable AI model,
the keyword rules still detect every sample type.

## Deployment

A public install runs the same Compose file behind Caddy, which gets and renews the HTTPS certificate itself:

```bash
docker compose -f docker-compose.yml -f deploy/docker-compose.prod.yml up -d --build
```

Step-by-step for a free Oracle Cloud server and a Hostinger DNS record: [docs/runbooks/deploy.md](docs/runbooks/deploy.md).

## Development

```bash
# API (Python 3.12+, Tesseract: brew install tesseract / apt install tesseract-ocr)
cd apps/api && python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements-dev.txt
python scripts/init_secrets.py && uvicorn kavach.asgi:app --reload --port 8000

# Web (Node 22+, pnpm), from the repo root in another terminal
pnpm install && pnpm dev:web     # http://localhost:5173, proxies /api to :8000

# Everything CI runs
pnpm turbo run lint typecheck test build
```

### Repository layout

```
apps/api/      FastAPI service: crypto, vault, OCR, classification, search, auth, audit, progress; tests/
apps/web/      React + Vite dashboard (src/) and the pre-rendered public website (src/site/)
deploy/        Caddy and the production Compose override, Oracle Cloud cloud-init
docs/          Plan, architecture, API, security note, runbooks, launch checklist
```

## Testing

CI runs API tests, web lint, typecheck, tests and build, a Docker build with a first-run smoke test, CodeQL, dependency
audits and a secret scan on every pull request.

`apps/api/tests/test_proofs.py` turns the security claims into tests: the stored file is unreadable, tampering is
detected, OCR finds a phrase in each scan, out-of-role access returns 403 and is never listed, every action is audited,
and UPDATE and DELETE on the audit log are blocked while the chain still verifies.

## Roadmap

Planned work is tracked in [docs/MASTER_PLAN.md](docs/MASTER_PLAN.md) and [docs/LAUNCH_CHECKLIST.md](docs/LAUNCH_CHECKLIST.md):
email invites and password reset, TOTP for admins, billing, and app-store builds of the installable app.

## Team

Built by **2AM Coders** (Hetav Shah, Harsh Khanna, Kahan Dave) for IMS Hackathon 2026, Nucleii & PMO track, problem NUC-09.

## License

Proprietary. Copyright © 2026 the Kavach team. All rights reserved. Built on open-source dependencies; sample data is
fictional.
