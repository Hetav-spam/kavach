# Changelog

One entry per merged pull request, newest first. Format loosely follows Keep a Changelog. Dates are IST.
Flags are `VAQARD_FEATURES` names (`KAVACH_FEATURES` before #32; old names still work), off by default unless marked **on**.

## Unreleased (open PRs)
- **Pricing and checkout:** pricing toggle shows "Up to 12% off" and each plan's yearly discount (rounded down); every plan card has a button to the control-plane checkout with the plan and billing period (contact form until `CHECKOUT.live`); Refund and cancellation and About pages; control plane accepts `?cycle=` and companies outside India (IGST 18% until an LUT); `docs/RAZORPAY_SETUP.md`. Staff console **Leads** page: website enquiries arrive signed (`/hooks/lead`, `CP_LEADS_SECRET` / `VAQARD_LEADS_URL` + `VAQARD_LEADS_SECRET`) and are marked paid, signed up or enquiry only.

## 2026-12-07: security and ops gaps closed, docs as logs
- **#39 Owner baby steps:** `docs/OWNER_BABY_STEPS.md`, every remaining owner task one click or command at a time.
- **#38 CI:** the ZAP baseline retries up to 3 times when ZAP itself fails to start (exit 3).
- **#37 Security and ops:** ClamAV scan of every upload (infected → 422 + `malware_blocked` audit, scanner down → 503,
  on when `VAQARD_CLAMD_HOST` is set); nightly encrypted off-server backups for standalone installs with a copy of the
  signed audit checkpoints (`cellagent.backup push`, systemd timer); restore drill (`deploy/restore-drill.sh`,
  `scripts/verify_restore.py`); Trivy image scan, ZAP baseline and an EICAR test in CI; staging runbook.
- **#36 Owner steps done:** old fine-grained GitHub token deleted (server copy in `/opt/kavach-bootstrap.sh` still to
  delete); Dependabot alerts, security updates and malware alerts on.
- **#33** Website shows the approved prices: Starter (new, under 50, billed for at least 10) ₹169/₹149 + ₹2,199, Basic
  (was Starter) ₹49/₹44 + ₹1,999, Business ₹79/₹69 + ₹2,499, Enterprise ₹119/₹105, Enterprise Plus ₹105/₹95, each with
  its seat minimum; compare table for all five plans; contact form uses `small` for Starter.
- **#33** Security: `tar` forced to 8.1.4 (pnpm override) for `@capacitor/cli`, closing 20 Dependabot advisories (path escape,
  DoS); Capacitor's template extraction checked.
- **#33** Every Markdown file is time-stamped: a Last updated line and a dated Log from git (`scripts/doc_log.py`).
- **#33** `docs/PRODUCTION_READINESS.md`: first dated audit (built, owner steps, security and ops gaps).
- **#33** FUTURE_UPDATES: suggested next features (retention + legal hold, exit mode, signed acknowledgements, expiry tracker,
  guest room for auditors, DigiLocker intake, bulk onboarding). LAUNCH_CHECKLIST: data export ticked (built in #21).

## 2026-12-07: approved prices and repo rename
- **#35 Repo URLs** point at `Hetav-spam/vaqard` after the GitHub rename (README, cloud-init, deploy runbook).
- **#34 Approved prices:** new Starter for under 50 (key `small`, ₹169/₹149 + ₹2,199, billed for at least 10), the
  50–200 plan shown as Basic (key `starter` kept), orders below a plan's minimum billed at the minimum, costing re-check
  (`oracle_per_install.py`), CI private mode behind `CI_MODE` / `LINUX_RUNNER` (runbook `ci-private-mode.md`), Bandit in
  the audit job; the sales form accepts `small`.

## 2026-12-07: control plane, passphrase kit, docs
- **#32 Identifiers renamed to Vaqard** (ADR-0023): package `apps/api/vaqard`, `VAQARD_*` settings (old `KAVACH_*`
  still read), `@vaqard/*` packages, Compose service `vaqard`, image `ghcr.io/hetav-spam/vaqard`. Encryption labels, the
  data volume, `/data/kavach.db` and `/opt/kavach` keep their names on purpose.
- **#31 Passphrase-sealed recovery kit (on).** The single-file kit is the master key sealed with an admin passphrase
  (12+ characters; Argon2id then AES-256-GCM, key ID as associated data), sent by `POST /api/recovery-key`; offline
  restore with `scripts/open_kit.py`. Deterministic stored-file test.
- **#30 Control plane** (`control-plane/`, own CI): Razorpay pay-first sign-up with GST invoices, one Oracle server per
  company with a signed-licence cell agent, office hours and scale-to-zero wake gate, after-hours credits, Always-on,
  renewal lifecycle to day-90 deletion with a signed certificate, PostgreSQL records with append-only ledger, staff
  console with TOTP, GlitchTip, UPI AutoPay and nightly encrypted backups to Hyderabad (ADRs 0016–0022).
- **#28 Docs:** full project doc set (this changelog, CONTRIBUTING, docs index, ADRs, data map, OWASP review, owner setup
  guide, roadmap, pricing summary, release/backup/key/incident runbooks), architecture refreshed.
- **#28 (cont.)** Website brought up to date: new proposed prices with a per-plan server fee (still hidden until approved), "Your
  roles, your rules", watermark on every copy, and new pages for the Recovery Kit ("Your key, only yours"), insider
  alerts and the 72-hour breach kit; FAQ on who holds the key. README features, diagrams (role ladder, local Redis,
  Recovery Kit) and settings table updated; graphify report refreshed.

## 2026-12-07: security follow-ups
- **#29 OWASP follow-ups (on).** Content-Security-Policy on every HTML page; two-factor sign-in (TOTP) required for
  admins with backup codes and reset from above (`KAVACH_ADMIN_2FA=0` turns it off); cosign-signed images on ghcr.io
  with SBOM and provenance, verified by `deploy/update.sh`; no secrets on screen or in logs (`test_no_leaks.py`);
  uptime via a free outside monitor instead of an hourly Action.

## 2026-12-06: commercial release (merged 6 Dec 23:03 IST to 7 Dec 02:22 IST)
- **#21 Vaqard by Harkeswanen + commercial features from Invaq.** Product renamed to Vaqard (site at
  vaqard.vaquah.in, `VAQARD_*` settings accepted); Harkeswanen named on site, legal pages and README. Seven flags:
  `analytics`, `experiments`, `contact_sales`, `support`, `email_invites`, `error_reports` (GlitchTip), `data_requests`
  (export ZIP / erase). `/api/health/ready`, shared `mailer.py`, per-form quotas.
- **#27 Native apps.** Capacitor (Android, iOS/iPadOS) and Tauri (Windows, macOS, Linux) shells, app id
  `com.vaqard.app`; `screen_protect` flag with capture audit and "Where documents open" policy; PWA install removed.
- **#26 Commercial features 1–4.** `insider_alerts` (decoys + rules), `breach_kit` (72 h DPDP / 6 h CERT-In Word kit),
  `leak_tracer` (per-copy trace code), `split_recovery` (Shamir shares, `scripts/recover_key.py`).
- **#22 Docs: commercial production plan + Oracle scale-to-zero costing** (`docs/research/costing/oracle_per_install.py`).
- **#24 Company-defined roles (on).** Role ladder with no built-in admin, 12-permission matrix with guardrails,
  upload requests (replace the #20 switch), approval rules per role and per person, Approvals page.
- **#23 Search leak fix (on).** Name-only queries no longer list another person's files; relevance gate
  (`KAVACH_RAG_MIN_SIMILARITY`), out-of-scope name handling, per-user HMAC cache keys, re-authorisation on cache read.
- **#25 Commercial hardening (on).** Setup needs a 12+ character `KAVACH_SETUP_CODE`; one master key per install
  (fingerprint check at start); Recovery Kit step after setup; watermark compulsory on every view and download;
  Upstash replaced by a local password-protected Redis with sealed values; email codes on once SMTP is set; per-IP and
  per-user rate limits; `Permissions-Policy` and COOP headers.

## 2026-12-05 / 06: finale and first production install
- **#20** Admin switch: employees may upload to their own record (replaced by upload requests in #24). Audit page
  Export to Excel (`/api/audit/export.xlsx`, formula-safe cells). Search engine switch (Auto / Always RAG / Full-text).
- **#19** Finale change (**on**): employees see their own documents, HR their department; direct links refused; one
  audit row per view/download, allowed or denied, with an outcome filter. RAG cache key includes the visible file set.
- **#18** Load-aware search behind `rag_search`: FTS5 under low load, Haystack RAG (Gemini embeddings + BM25) with a TTL
  cache under high load; `llm_guard.py` as the only exit to the LLM.
- **#17** Finale pitch pack (deck, pitch guide, demo video; files outside git). **#16** read-only deploy key for updates.
- **#15** Email sign-in codes (`email_otp`), website polish, installable web app.
- **#14** Deploy kit for the public install (Oracle Always Free + Caddy, Hostinger A record), setup code, prices hidden.
- **#12** "Armour, refined" design, in-app guide (`guide`), public website (`site`).
- **#11** Pricing for one install per company at ≥ 50% profit after its own server.
- **#2–#13** CI safety nets (CodeQL, audits, gitleaks, pinned actions, Dependabot), production accounts and demo-only
  mode, finale extras (`proofs_page`, `access_view`, `id_masking`), AI provider switch, dependency bumps.

## 2026-12-04: v1
- **#1** Kavach v1: AES-256-GCM per file with ML-KEM-768 + X25519 key wrap, in-memory OCR, FTS5 search scoped in SQL,
  one role gate, append-only SHA3-256 audit chain with ML-DSA-65 checkpoints, 10 fictional samples, Docker install.
