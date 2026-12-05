# Launch checklist: everything before Kavach goes to a paying company

Owner rule (from Invaq): every PR that creates something to do before production adds it here; tick an item only when
it is done and verified. The finale (5 Dec) has its own list: [FINALE_CHECKLIST.md](FINALE_CHECKLIST.md).

Model (owner, 4 Dec): **one install per company**, priced for ≥ 50% profit after that company's server costs.

## 1. Accounts and access
- [x] No default accounts in production: a fresh install shows first-time setup (company + first admin)
- [x] Admin People page: employees, accounts, roles, deactivate, reset password (temporary, must change)
- [x] Password policy (≥ 10 chars, not the username), Argon2id, lockout after 5 failures for 15 min
- [x] Sessions end on password change, reset, deactivation, role change and "sign out everywhere"
- [ ] Email for password reset and invites (Resend, as Invaq) instead of admin-typed temporary passwords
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
- [ ] kavach.vaquah.in live: owner creates the Oracle server and the `kavach` A record; first admin created with the setup code; GitHub token deleted; master key backed up offline
- [ ] `KAVACH_SEED_DEMO=0`, `KAVACH_FEATURES` chosen per plan, `KAVACH_CORS_ORIGINS` unset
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

## 6. Apps
- [ ] Android + iOS (Expo) and desktop (Tauri) shells; Play internal testing (owner confirms before submitting)
