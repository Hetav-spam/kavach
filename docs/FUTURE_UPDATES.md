# Future updates (roadmap)

What is planned, in order, and what is deliberately not planned. Source: the commercial production plan (6 Dec 2026)
and LAUNCH_CHECKLIST. Move an item to [CHANGELOG.md](../CHANGELOG.md) when it merges; record the decision in an ADR.

## Phase 1: product fixes on the same server (done, PRs 21–29)
Cache-leak fix, compulsory watermark, company roles and permission matrix, upload requests and approvals, local Redis,
email codes on with SMTP, rate limits, Recovery Kit, Vaqard / Harkeswanen rebrand, commercial features from Invaq,
insider alerts, breach kit, leak tracer, split recovery, native apps with screenshot protection.

## Phase 2: sell and run many companies
- **Control plane** (Harkeswanen): sign-up, plan and seats, payment, provisioning on Oracle (API/Terraform +
  cloud-init), signed licence checked daily with 14 days offline grace, records database (PostgreSQL) and staff
  console with TOTP.
- **Subscription lifecycle:** server created only after payment; reminders; 7-day grace, read-only to day 30, stopped
  at day 30, deleted (crypto-shred) at day 90 with a certificate.
- **Scale-to-zero:** office hours set at setup, wake gate, after-hours credits (per started minute), Always-on add-on.
- **Fleet:** signed images, staged rollout and rollback; nightly encrypted backups to Object Storage (Hyderabad) and
  before every sleep; quarterly restore drill; uptime checks and alerts; GlitchTip for crashes.
- **Billing (Razorpay):** plans and seat limits enforced by the API, GST invoices, dunning, credit packs, top-ups.
- **AI:** local embeddings (EmbeddingGemma / bge-small) on every server; local typing model on Business and above;
  Gemini 3.5 Flash-Lite primary with Ollama fallback; per-company opt-in screen; model test set and deprecation watcher.
- **Security:** external VAPT on staging (malware scan, Trivy, ZAP baseline, off-server backups and restore drill
  shipped after PR 31; admin TOTP, CSP and signed images in PR 29).

## Phase 3: larger and regulated customers
SSO (Google Workspace, Microsoft Entra), IP allow-lists, Enterprise Plus warm standby in Hyderabad, Private Cloud
installer under a yearly licence, encrypted search index (SQLCipher), master key in a KMS/HSM with rotation, store
listings (Play, App Store), app attestation, HRMS imports (Zoho, greytHR, Keka), ISO 27001 then SOC 2 Type II.

## Not planned
- A shared multi-company deployment (ADR-0005).
- Harkeswanen holding any copy of a company's key (ADR-0006).
- Offline copies of documents in the apps.
- A local LLM writing answers on CPU servers (too slow; ADR-0010).

## Control plane follow-ups (after PR 30)
Built in PR 30: sign-up and payment, provisioning, scale-to-zero, lifecycle, AutoPay, nightly encrypted backups,
staff console (ADR-0016 to ADR-0022). Still to do:
- In-app banner and read-only messages from the cell agent's `/_cell/status` (after the rename).
- After-hours permission synced from the app's permission matrix, replacing the email list on the billing page.
- Cloud AI switch in the app and its Gemini → Ollama fallback; the control plane already writes both settings.
- Multipart backup upload for servers whose data passes 50 GiB (one PUT is the limit today); backup before sleep.
- Fleet updates: staged rollout of new image tags with rollback.
- Alembic migrations for the records database before the first schema change after launch.
- SMS/WhatsApp reminders next to email; pilot sandbox (shared demo server with fictional data).
