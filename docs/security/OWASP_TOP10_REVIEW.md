# OWASP Top 10 (2021) review

<!-- doc-log:updated -->_Last updated 2026-12-07 03:52 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

Scope: the API (`apps/api/vaqard`), the web app (`apps/web`), the Docker/Caddy deployment, as on `main` after PRs 21–29
(6 Dec 2026). Reviewed by reading the code; not a penetration test. A ZAP baseline scan now runs in CI on every change; an external VAPT is still
open in [LAUNCH_CHECKLIST.md](../LAUNCH_CHECKLIST.md). Update this file when a control is added or a gap closes.

Legend: ✅ in place · ⚠️ partial · ❌ open

| # | Risk | Status | Controls in the code | Gaps / next step |
|---|---|---|---|---|
| A01 | Broken access control | ✅ | One gate `require(permission)` on every route; role re-read from the DB per request (`auth.py`). Scope inside the search SQL before ranking (`search.py`); RAG filters before scoring and re-authorises cache hits (`rag.py`). Direct links to out-of-scope files → 403 + `view_denied`/`download_denied`. Guardrails: no self-promotion, no granting what you lack, last `people.manage`/`roles.manage` holder kept (`access.py`). 8 + 7 + 5 tests (`test_access_audit.py`, `test_roles_permissions.py`, `test_approvals.py`). | Add a route-inventory test that fails when a new route has no `require()`. |
| A02 | Cryptographic failures | ✅ | AES-256-GCM per file with the doc id as AAD; ML-KEM-768 + X25519 wrap via HKDF-SHA3-256; keys derived from one master secret in a read-only Docker secret; Argon2id passwords; TLS by Caddy with HSTS; Redis values sealed with AES-256-GCM. | ⚠️ OCR text in the FTS index and file names are plain in SQLite (SQLCipher planned). Master key is a file on the same server (KMS/HSM later). |
| A03 | Injection | ✅ | Parameterised SQLite everywhere; FTS5 queries built from escaped tokens; snippets sanitised to `<mark>` only (`sanitize.ts`, CodeQL-checked); Excel export writes text-only cells against formula injection; `llm_guard.py` strips prompt-injection text before any LLM call. | Add prompt-injection cases from new document types to `test_llm_guard`. |
| A04 | Insecure design | ✅ | Threats designed in: one install per company, no public sign-up, setup code, key fingerprint check, Recovery Kit, compulsory watermark, decoys and insider alerts, approvals from above. ADRs record each decision. | Write a short threat model per new flag in its PR. |
| A05 | Security misconfiguration | ✅ | Read-only root filesystem, non-root user 10001, `no-new-privileges`, `/tmp` on tmpfs; Redis on a private network with a password, no port, dangerous commands renamed; headers: Content-Security-Policy on every HTML page (`script-src 'self'`, `object-src 'none'`, `frame-ancestors 'self'`; API responses `default-src 'none'`), `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy`, COOP, HSTS, `nosniff`; flags needing settings refuse to start without them; CORS off unless `VAQARD_CORS_ORIGINS` (app origins only with `screen_protect`). | Run the ZAP baseline against a staging install to confirm the headers live. |
| A06 | Vulnerable and outdated components | ✅ | Dependabot weekly; `pnpm audit --audit-level=high` and `pip-audit --strict` on every PR; CodeQL on Python, TypeScript and Actions; actions pinned to SHAs; base images from `mirror.gcr.io`. | Turn on Dependabot alerts in GitHub settings (owner). Trivy scans the image on every PR (fixable HIGH/CRITICAL fail); release images carry an SBOM. |
| A07 | Identification and authentication failures | ✅ | Password ≥ 10 chars and not the username; lockout after 5 failures for 15 min; equal timing for unknown users; per-IP limits on login, codes and setup; email code on sign-up and new browsers (trusted 90 days); sessions end on password change, reset, deactivation, role change, "sign out everywhere"; single-use HMAC-stored invite/reset tokens without account enumeration; two-factor (TOTP, RFC 6238) required for admins (`admin.manage`/`roles.manage`), optional for others, secret sealed with AES-256-GCM, no code reuse, 10 hashed backup codes, reset only from above (`test_two_factor.py`). | No SSO yet (Phase 3). JWT is held in `sessionStorage` (no cookies, so no CSRF); the CSP limits what an XSS could do. |
| A08 | Software and data integrity failures | ✅ | Audit log append-only with a SHA3-256 chain and ML-DSA-65 checkpoints; GCM tag rejects edited files (409 `tamper_detected`); release images on ghcr.io signed with cosign (keyless, GitHub OIDC) with SBOM and provenance; `deploy/update.sh` refuses an image not signed by the release workflow on main and pins its digest; Redis values sealed so a forged cache entry is a miss. | Switch vaqard.vaquah.in from `git pull --build` to `deploy/update.sh` (LAUNCH_CHECKLIST). Fleet rollout belongs to the control plane. |
| A09 | Logging and monitoring failures | ⚠️ | Every access, refusal, rate-limit hit, setting change, export and LLM call is audited; insider-alert rules and decoys (`insider_alerts`); crash reports with PII scrubbed (`error_reports`); `/api/health/ready` for uptime monitors. No secrets in terminal output, logs or audit details (masked failed-login names, masked IDs in search audit, query-free access logs; `test_no_leaks.py`). | ❌ The outside uptime monitor (UptimeRobot on `/api/health`) is documented but not yet created; checkpoints not yet copied off-server. |
| A10 | Server-side request forgery | ✅ | The server only calls fixed endpoints from settings (Gemini, Ollama, SMTP, GlitchTip DSN); no user-supplied URLs are fetched. Uploaded files are parsed in memory, never fetched by URL. | Keep it that way: any future "import from URL" needs an allow-list. |

## Other checks
- **Uploads:** type sniffed from content, size capped (`VAQARD_MAX_UPLOAD_MB`, 20 MB; Caddy 30 MB) and refused before
  reading when over the cap; OCR runs in memory. ✅ Every upload is scanned by ClamAV (clamd INSTREAM) before it is stored; infected files are refused and audited, and a scanner outage refuses uploads (fail closed).
- **Secrets:** gitleaks on every PR; `secrets/`, `.env`, `*.key` and `apps/api/data/` git-ignored.
- **Privacy in telemetry:** analytics use an HMAC actor and never names, ids or search terms; error reports drop
  headers, bodies, query strings and locals.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:52 IST · Close security and ops gaps: malware scan, off-server backups, restore drill, CI scans, staging
- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:07 IST · Rename code identifiers to Vaqard (package, settings, workspace packages, image, service)
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
