# Launch checklist: everything before Kavach goes to a paying company

Owner rule (from Invaq): every PR that creates something to do before production adds it here; tick an item only when
it is done and verified. The finale (5 Dec) has its own list: [FINALE_CHECKLIST.md](FINALE_CHECKLIST.md).

Model (owner, 4 Dec): **one install per company**, priced for ≥ 50% profit after that company's server costs.

## 1. Accounts and access
- [x] No default accounts in production: a fresh install shows first-time setup (company + first admin)
- [ ] vaqard.vaquah.in carries finale demo accounts (emp.riya, emp.arjun, hr.ops, hr.fin, admin2; shared password) and 10 fictional samples: deactivate the accounts after the finale, and reset the vault before a real company uses it
- [x] Admin People page: employees, accounts, roles, deactivate, reset password (temporary, must change)
- [x] Company-defined role ladder and permission matrix (Roles and permissions page; `test_roles_permissions.py`); employees upload only on an HR upload request
- [ ] kavach.vaquah.in: after deploying the roles PR, check the live roles upgraded (Roles and permissions page shows Employee, HR, Admin with view/download ticked) and the old employee-upload switch is gone
- [x] Password policy (≥ 10 chars, not the username), Argon2id, lockout after 5 failures for 15 min
- [x] Sessions end on password change, reset, deactivation, role change and "sign out everywhere"
- [x] Email for password reset and invites (`email_invites` flag, `test_ops.py`)
- [ ] Turn on `email_invites` per install: set `KAVACH_PUBLIC_URL` (the install's https address) and SMTP
- [x] Upload-request email (`email_invites`): the employee's active accounts with an email get the request and a link to Upload (`test_ops.py`)
- [ ] Support inbox: create the Harkeswanen support and sales mailboxes, set `KAVACH_SUPPORT_EMAIL` / `KAVACH_SALES_EMAIL`, turn on `support` (every install) and `contact_sales` (the website install only)
- [ ] GlitchTip: stand it up (production plan thread), create one project per install, set `KAVACH_SENTRY_DSN`, turn on `error_reports`; add an uptime monitor on `https://<install>/api/health/ready`
- [ ] Decide `analytics` (usage tracking) per customer and mention it in their DPA; `experiments` only on the website install
- [ ] Data requests: legal review of the erasure wording and of which HR records must be kept despite a request (payroll, tax)
- [ ] Merge the per-form caps in `quota.py` with PR 25's rate limiter once both are on main
- [x] Email sign-in code on sign-up and new browsers (`email_otp` flag, SMTP per install; `test_email_otp.py`)
- [x] Email sender `no-reply-vaqard@vaquah.in` (was no-reply-kavach before the rename): `vaquah.in` added to Resend and its DKIM/SPF/MX/return-path records added at Hostinger (6 Dec)
- [ ] vaqard.vaquah.in email codes: create a sending-only Resend key for `vaquah.in`, put it in `/opt/kavach/.env` as `KAVACH_SMTP_PASSWORD` (owner types it) with `KAVACH_SMTP_HOST=smtp.resend.com`, `KAVACH_SMTP_USER=resend`, `KAVACH_SMTP_FROM=Vaqard <no-reply-vaqard@vaquah.in>`, add the admin's email in People, restart, send a test email
- [ ] Two-factor sign-in for admins (TOTP)
- [x] Per-IP rate limits on login, codes, setup and all API calls; per-user limits on upload, search, view/download (`ratelimit.py`, `test_commercial.py`)
- [x] No public sign-up: setup needs `KAVACH_SETUP_CODE` (12+ characters); a different master key cannot start an existing vault
- [x] Recovery key step after setup (download once, confirm last 8 characters, never shown again)
- [ ] vaqard.vaquah.in: after deploying this release the admin sees the recovery key step once; download it there, then confirm
- [ ] Each install: `KAVACH_SETUP_CODE` of 12+ characters in `/opt/kavach/.env` before first start (provisioning)

## 2. Data protection and compliance (DPDP Act 2023)
- [ ] Privacy policy, terms, refund policy, cookie notice pages (Invaq `apps/site` pattern); lawyer review
- [ ] Data processing agreement template for customer companies (Kavach is their processor)
- [ ] Data map + retention policy (what, where, how long), as Invaq ADR-0013
- [ ] Employee data export and deletion on request (crypto-shred exists; add an export ZIP)
- [ ] Master key escrow procedure per customer (lost key = lost data): runbook + owner sign-off
- [ ] Encrypted off-site backups of `/data` (vault + DB) per install; restore drill done once

- [ ] Breach kit (`breach_kit`): a lawyer reviews the Word templates (Board intimation, 72-hour report, per-person notice, CERT-In fields) before a customer relies on them
- [ ] Insider alerts (`insider_alerts`): each install sets office hours/time zone if not IST Mon-Sat, gives admins an email so alerts reach them, and plants at least one decoy file after go-live
- [ ] Split recovery key (`split_recovery`): owner decides whether it is on for customers; the runbook explains how to rebuild the key from shares (`scripts/recover_key.py`) and a restore drill is done once with shares

## 3. Per-company server
- [x] Server per customer priced: Hostinger KVM 1/2/4 by tier, platform fee ₹2,699 (Starter, Business), ≥ 50% worst case (pricing §0)
- [ ] Owner confirms the platform fee and India-only hosting
- [x] Provisioning runbook: [docs/runbooks/deploy.md](runbooks/deploy.md) (Oracle Always Free, Caddy HTTPS, Hostinger A record, setup code)
- [x] vaqard.vaquah.in live (5 Dec): Oracle Always Free server, `vaqard` A record at Hostinger, Caddy HTTPS (Let's Encrypt, HSTS)
- [ ] First admin created at /app with the setup code (owner)
- [ ] GitHub token `REPLACE_WITH_READ_ONLY_TOKEN` deleted on GitHub (a copy is in the instance user-data and `/opt/kavach-bootstrap.sh`, delete that file too); updates now use the read-only deploy key (added 5 Dec)
- [ ] Server master key `/opt/kavach/secrets/master_key` backed up offline (owner)
- [ ] Reserve the public IP in Oracle (it is ephemeral now: a stop/start can change it, then the A record must change)
- [ ] `KAVACH_SEED_DEMO=0`, `KAVACH_FEATURES` chosen per plan, `KAVACH_CORS_ORIGINS` unset (watermark is now always on; email codes switch on by themselves once `KAVACH_SMTP_HOST` and `KAVACH_SMTP_FROM` are set)
- [ ] Website (`site` flag): owner approves pricing, then set `PRICING.published = true` in `apps/web/src/site/content.ts` (hidden until then), a lawyer reviews Privacy and Terms, and a real security contact address replaces "your Kavach contact or vaquah.in" on the disclosure page
- [ ] Decide whether `guide` is on for customers (tour, Guide drawer, checklist, vault health); it adds two once-a-day audit entries per user (`verify`, `access_view`)
- [ ] Uptime check + alert per install; error reporting (Sentry, PII scrubbed)
- [ ] Update procedure (pull image, migrate, roll back) tested on a staging install

## 4. Billing
- [ ] Plans and seat limits enforced by the API (Invaq `packages/billing` pattern)
- [ ] BillDesk checkout + signed webhook (owner setting up the account); invoices with GST
- [ ] Trial length and what happens when it ends

## 5. CI/CD and security
- [x] CI: API tests, web lint/typecheck/test/build, Docker build + first-run smoke test
- [x] CodeQL (Python, TypeScript, Actions), weekly + every PR
- [x] Dependency audit (`pnpm audit`, `pip-audit`) and gitleaks on every PR; Dependabot weekly
- [x] Actions pinned to commit SHAs
- [ ] Turn on Dependabot alerts + security updates: GitHub → Settings → Code security (owner, Hetav-spam account)
- [ ] OWASP Top 10 review written (`docs/security/`), as Invaq's
- [ ] ZAP baseline scan against a staging install

- [x] RAG cache moved from Upstash to the install's own Redis container (private network, password in `secrets/redis_password`, encrypted values)
- [ ] Each existing install: pull, `docker compose up -d` (keygen adds `secrets/redis_password`), check `docker compose ps` shows `redis`; remove the old `UPSTASH_*` lines from `.env` and delete the Upstash database
- [ ] `rag_search` in production: Gemini key with a spend cap, decide whether sending masked excerpts to Gemini is acceptable under each customer's DPA (DPDP Act); `KAVACH_RAG_ANSWER=0` keeps generation off and only embeds
- [ ] Tune `KAVACH_RAG_MIN_SIMILARITY` (default 0.72) on real Gemini embeddings with the sample vault: name-only queries for another employee must list nothing, real topic queries must still match
- [ ] Load-test the high-load thresholds (`KAVACH_RAG_OCR_BUSY`, `KAVACH_RAG_SEARCH_BUSY`) on the real server size

## 6. Apps
- [x] Installable app on desktop (Chrome/Edge), Android (Chrome) and iPhone/iPad (Safari Add to Home Screen): manifest scoped to `/app`, install button on sign-in, steps on /download
- [ ] Native apps (owner, 6 Dec): Google Play account exists; Apple Developer Program ($99/year) after first revenue, needed for iOS/iPadOS and for notarising the macOS app; Windows code-signing certificate before wide release
- [ ] Test the install on a real iPhone and Android phone against vaqard.vaquah.in

## Finale change (5 Dec)
- [ ] Deploy the access-audit change to vaqard.vaquah.in (needs SSH to the Oracle VM: git pull + `docker compose up -d --build`)
- [ ] Run the full API test suite where Tesseract is installed (CI or Docker): the dev PC has no Tesseract, so the 6 scan-OCR tests were not run locally
- [ ] Move `ssh-key-2026-12-05.key` out of the repo folder into a safe place (now git-ignored via `*.key`)
