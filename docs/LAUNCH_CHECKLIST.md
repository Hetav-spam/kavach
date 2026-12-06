# Launch checklist: everything before Kavach goes to a paying company

Owner rule (from Invaq): every PR that creates something to do before production adds it here; tick an item only when
it is done and verified. The finale (5 Dec) has its own list: [FINALE_CHECKLIST.md](FINALE_CHECKLIST.md).

Model (owner, 4 Dec): **one install per company**, priced for ≥ 50% profit after that company's server costs.

## 1. Accounts and access
- [x] No default accounts in production: a fresh install shows first-time setup (company + first admin)
- [ ] kavach.vaquah.in carries finale demo accounts (emp.riya, emp.arjun, hr.ops, hr.fin, admin2; shared password) and 10 fictional samples: deactivate the accounts after the finale, and reset the vault before a real company uses it
- [x] Admin People page: employees, accounts, roles, deactivate, reset password (temporary, must change)
- [x] Password policy (≥ 10 chars, not the username), Argon2id, lockout after 5 failures for 15 min
- [x] Sessions end on password change, reset, deactivation, role change and "sign out everywhere"
- [ ] Email for password reset and invites (Resend, as Invaq) instead of admin-typed temporary passwords
- [x] Email sign-in code on sign-up and new browsers (`email_otp` flag, SMTP per install; `test_email_otp.py`)
- [ ] kavach.vaquah.in email codes: verify `kavach.vaquah.in` in Resend (owner's account), add only Resend's DNS records for `kavach` at Hostinger, put the API key in `/opt/kavach/.env` as `KAVACH_SMTP_PASSWORD` (owner types it), set host/user/from, add the admin's email in People, then add `email_otp` to `KAVACH_FEATURES` and restart
- [ ] Two-factor sign-in for admins (TOTP)
- [ ] Per-IP rate limits on login, upload and search (Invaq ADR-0007 pattern)

## 2. Data protection and compliance (DPDP Act 2023)
- [ ] Privacy policy, terms, refund policy, cookie notice pages (Invaq `apps/site` pattern); lawyer review
- [ ] Data processing agreement template for customer companies (Kavach is their processor)
- [ ] Data map + retention policy (what, where, how long), as Invaq ADR-0013
- [ ] Employee data export and deletion on request (crypto-shred exists; add an export ZIP)
- [ ] Master key escrow procedure per customer (lost key = lost data): runbook + owner sign-off
- [ ] Encrypted off-site backups of `/data` (vault + DB) per install; restore drill done once

## 3. Per-company server
- [x] Server per customer priced: Hostinger KVM 1/2/4 by tier, platform fee ₹2,699 (Starter, Business), ≥ 50% worst case (pricing §0)
- [ ] Owner confirms the platform fee and India-only hosting
- [x] Provisioning runbook: [docs/runbooks/deploy.md](runbooks/deploy.md) (Oracle Always Free, Caddy HTTPS, Hostinger A record, setup code)
- [x] kavach.vaquah.in live (5 Dec): Oracle Always Free server, `kavach` A record at Hostinger, Caddy HTTPS (Let's Encrypt, HSTS)
- [ ] First admin created at /app with the setup code (owner)
- [ ] GitHub token `REPLACE_WITH_READ_ONLY_TOKEN` deleted on GitHub (a copy is in the instance user-data and `/opt/kavach-bootstrap.sh`, delete that file too); updates now use the read-only deploy key (added 5 Dec)
- [ ] Server master key `/opt/kavach/secrets/master_key` backed up offline (owner)
- [ ] Reserve the public IP in Oracle (it is ephemeral now: a stop/start can change it, then the A record must change)
- [ ] `KAVACH_SEED_DEMO=0`, `KAVACH_FEATURES` chosen per plan, `KAVACH_CORS_ORIGINS` unset
- [ ] Website (`site` flag): owner approves pricing, then set `PRICING.published = true` in `apps/web/src/site/content.ts` (hidden until then), a lawyer reviews Privacy and Terms, and a real security contact address replaces "your Kavach contact or vaquah.in" on the disclosure page
- [ ] Decide whether `guide` is on for customers (tour, Guide drawer, checklist, vault health); it adds two once-a-day audit entries per user (`verify`, `access_view`)
- [ ] Uptime check + alert per install; error reporting (Sentry, PII scrubbed)
- [ ] Update procedure (pull image, migrate, roll back) tested on a staging install

## 4. Billing
- [x] Control plane built (`control-plane/`, ADR 0001–0006): pay first then provision, renewal reminders −30/−14/−7/−3/−1, grace 7 days, read-only to day 30, stop day 30, delete day 90 with a signed certificate; wake gate; after-hours credits; Always on; staff console
- [ ] Owner confirms the gateway (Razorpay proposed; BillDesk/Cashfree alternatives) and opens the Harkeswanen merchant account (KYC)
- [ ] Razorpay test-mode run end to end: sign-up → UPI test payment → server ready email → wake → renewal → credit pack; then live keys
- [ ] Razorpay webhook `/webhooks/razorpay` with `payment.captured`, `order.paid`, `payment.failed` and a secret
- [ ] Oracle Pay As You Go tenancy: compartment `vaqard-companies`, VCN/subnet (80/443 only), OCI DNS zone `vault.vaqard.vaquah.in` delegated from Hostinger by NS records, provisioner user with the least-privilege policy (runbook control-plane.md §1)
- [ ] Measure VM wake time on Oracle Mumbai (target < 60 s) and confirm whether reserved public IPs are billed
- [ ] Control-plane server: deploy compose (web, worker, PostgreSQL, GlitchTip, Caddy), signing key backed up offline, first staff owner with TOTP, nightly encrypted `pg_dump` to Object Storage (Hyderabad) + restore drill
- [ ] GHCR images published by tagging a release (`release-images.yml`, arm64); packages:read token for company servers
- [ ] Seller details for GST invoices (legal name, GSTIN, state code, address); SAC 998315 checked by the accountant
- [ ] Alembic migrations for the records database before the first schema change after launch
- [ ] App follow-ups after the rename: banner from `/_cell/status`, after-hours permission synced from the permission matrix, cloud-AI admin switch + Gemini → Ollama fallback in the app
- [ ] Nightly encrypted backups of each company server (and their deletion on day 90)
- [ ] UPI AutoPay mandates for automatic renewal (RBI pre-debit notice)
- [ ] Trial length and what happens when it ends

## 5. CI/CD and security
- [x] CI: API tests, web lint/typecheck/test/build, Docker build + first-run smoke test
- [x] CodeQL (Python, TypeScript, Actions), weekly + every PR
- [x] Dependency audit (`pnpm audit`, `pip-audit`) and gitleaks on every PR; Dependabot weekly
- [x] Actions pinned to commit SHAs
- [ ] Turn on Dependabot alerts + security updates: GitHub → Settings → Code security (owner, Hetav-spam account)
- [ ] OWASP Top 10 review written (`docs/security/`), as Invaq's
- [ ] ZAP baseline scan against a staging install

- [ ] `rag_search` in production: Gemini key with a spend cap, Upstash database in the Mumbai region (ap-south-1) with TLS, decide whether sending masked excerpts to Gemini is acceptable under each customer's DPA (DPDP Act); `KAVACH_RAG_ANSWER=0` keeps generation off and only embeds
- [ ] Load-test the high-load thresholds (`KAVACH_RAG_OCR_BUSY`, `KAVACH_RAG_SEARCH_BUSY`) on the real server size

## 6. Apps
- [x] Installable app on desktop (Chrome/Edge), Android (Chrome) and iPhone/iPad (Safari Add to Home Screen): manifest scoped to `/app`, install button on sign-in, steps on /download
- [ ] Store apps, only if wanted: Google Play ($25 once) and Apple App Store ($99/year) developer accounts (owner decides, costs money), then Capacitor or Tauri wrappers around the same web app
- [ ] Test the install on a real iPhone and Android phone against kavach.vaquah.in

## Finale change (5 Dec)
- [ ] Deploy the access-audit change to kavach.vaquah.in (needs SSH to the Oracle VM: git pull + `docker compose up -d --build`)
- [ ] Run the full API test suite where Tesseract is installed (CI or Docker): the dev PC has no Tesseract, so the 6 scan-OCR tests were not run locally
- [ ] Move `ssh-key-2026-12-05.key` out of the repo folder into a safe place (now git-ignored via `*.key`)
