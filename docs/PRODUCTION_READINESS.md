# Production readiness audit

<!-- doc-log:updated -->_Last updated 2026-12-07 04:43 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

A dated check of `main` against everything agreed in this project. Each audit is a new dated section, newest first;
details and tick boxes stay in [LAUNCH_CHECKLIST.md](LAUNCH_CHECKLIST.md). Features to build next are in
[FUTURE_UPDATES.md](FUTURE_UPDATES.md), not here.

## 2026-12-07 04:45 IST: re-check after PRs 33–38

Verdict unchanged: **code ready, launch waits on owner set-up.** Every PR is merged, including PR 39: the owner's
step-by-step guide is [OWNER_BABY_STEPS.md](OWNER_BABY_STEPS.md).

### Gaps closed since the last audit
- Malware scan of uploads: ClamAV, fail closed, audited (PR 37).
- Off-server encrypted backups for standalone installs such as vaqard.vaquah.in, with a copy of the signed audit
  checkpoints (PR 37).
- Restore drill script that decrypts every document and verifies the chain and checkpoints (PR 37).
- Trivy image scan, OWASP ZAP baseline and an EICAR test in CI (PRs 37, 38).
- Staging set-up documented (PR 37).
- 20 Dependabot advisories in `tar` fixed (PR 33); Dependabot alerts and security updates on, old GitHub token
  deleted (PR 36).

### Still open (owner)
| Item | Next step |
|---|---|
| Run the backups for real | Bucket `vaqard-backups` + retention rule + write-only link, `BACKUP_PAR_URL` in `.env`, enable the timer |
| First restore drill | `deploy/restore-drill.sh` on a fresh VM; write date and time taken in LAUNCH_CHECKLIST |
| ClamAV on the server | Start `deploy/docker-compose.clamav.yml` and set `VAQARD_CLAMD_HOST` |
| Staging server and VAPT | Second Oracle VM + `staging.vaqard` record; book a CERT-In empanelled firm |
| Master key offline copy | Recovery Kit download after the redeploy |
| `/opt/kavach-bootstrap.sh` | Delete it on the server (holds a copy of the deleted token) |
| Everything in the owner steps list below | Unchanged: Resend key, redeploy, TOTP, Razorpay, Oracle, monitoring, lawyer, demo video |
| Repo visibility | Make it private now, then the runner, then `CI_MODE` / `LINUX_RUNNER` (OWNER_BABY_STEPS.md) |

Code-side gaps left: plain file names and OCR text in SQLite (SQLCipher, Phase 3), master key in a KMS/HSM (Phase 3),
Alembic for the records database before its first schema change.

## 2026-12-07 04:00 IST: audit after PRs 21–35

Verdict: **the code is ready; the launch is not.** Everything agreed is built and tested on `main` (or in an open PR
listed below). What is left is owner set-up (accounts, keys, servers) plus a few security and operations gaps.

### Built and verified
- One install per company, no default accounts, setup code, first-run setup (ADR-0005).
- Encryption: AES-256-GCM per file, ML-KEM-768 + X25519 key wrap, SHA3-256 audit chain with ML-DSA-65 checkpoints.
- Recovery Kit: download once with a message, sealed with a passphrase (Argon2id), `scripts/open_kit.py`; optional
  3-of-5 split shares (PRs 25, 31).
- Company roles and permission matrix, upload requests, compulsory watermark, leak tracer, insider alerts and decoys,
  breach kit, data export and erasure (DPDP), email sign-in codes, admin TOTP, rate limits, CSP, no secrets in logs.
- Native apps with screenshot protection (Capacitor, Tauri), unsigned CI builds.
- Signed release images (cosign, SBOM, provenance) and `deploy/update.sh` that verifies them (PR 29).
- Control plane: Razorpay sign-up and AutoPay, Oracle provisioning, scale-to-zero, renewal lifecycle to day-90
  crypto-shred, nightly encrypted backups, staff console with TOTP (PR 30, ADRs 0016–0022).
- Vaqard rename of code identifiers (PR 32, ADR-0023); website with approved prices and seat minimums (PR 33).
- CI: tests, CodeQL, pnpm/pip audit, gitleaks, Docker smoke test, actions pinned to SHAs.

### Waiting to merge
- Nothing besides PR 33 itself: PR 34 (under-50 Starter, CI private mode) and PR 35 (repo URLs) merged.

### Owner steps before the first paying company
1. **Email:** sending-only Resend key in `/opt/kavach/.env` as `VAQARD_SMTP_PASSWORD`, restart, send a test email
   ([OWNER_SETUP_GUIDE.md](OWNER_SETUP_GUIDE.md) §1).
2. **Redeploy vaqard.vaquah.in** with `up -d --build --remove-orphans`, then switch updates to `deploy/update.sh`
   (cosign + read-only GHCR token).
3. **After redeploy:** admin sets up TOTP and saves backup codes; downloads the passphrase Recovery Kit and keeps it
   offline; deactivate the finale demo accounts and reset the vault before a real company uses the server.
4. **Razorpay:** merchant KYC, test-mode run end to end, webhook secret and events (including `subscription.*`), then
   live keys.
5. **Oracle Pay As You Go:** compartment, VCN, DNS zone delegation, least-privilege provisioner user, backup bucket in
   Hyderabad; deploy the control plane; measure wake time.
6. **Monitoring:** UptimeRobot monitor on `/api/health` per install; stand up GlitchTip and set `VAQARD_SENTRY_DSN`.
7. **Clean-up:** delete the old GitHub token in the instance user-data and `/opt/kavach-bootstrap.sh`; move
   `ssh-key-2026-12-05.key` out of the repo folder; reserve the public IP; turn on Dependabot alerts.
8. **Legal and money:** lawyer review of Privacy, Terms, DPA, breach-kit templates and erasure wording; GSTIN and seller
   details for invoices; a real security contact address on the disclosure page.
9. **Demo video:** re-record with the updated recording tools.
10. **Repo:** make it private again now that all PRs are merged, then add the runner and set `CI_MODE=private` (runbook
    [ci-private-mode.md](runbooks/ci-private-mode.md); private first, never a self-hosted runner on a public repo).

### Security and operations gaps left (not features)
| Gap | Risk | Fix |
|---|---|---|
| No restore drill done yet (passphrase kit, split shares, `/data` backup) | A backup nobody has restored may not work | One drill on a fresh server, logged in the backup runbook |
| vaqard.vaquah.in has no off-server backup of `/data` (it predates the control plane) | Disk loss loses the vault | Enrol it in the nightly backups, or copy `/data` off-server nightly |
| Master key is a file on the same server | Server compromise exposes it | Offline copy now (owner); KMS/HSM later (Phase 3) |
| Audit checkpoints are not copied off-server | An attacker with root could rewrite the chain and its checkpoints together | Copy each signed checkpoint to Object Storage or email it to the owner |
| No malware scan on upload | An infected file is stored and served to HR | ClamAV sidecar scanning before encryption |
| No image scan (Trivy) in CI and no ZAP baseline against staging | Known CVEs in the image or a missing header go unnoticed | Add Trivy to the release workflow; run ZAP once on staging |
| File names and OCR text in the search index are plain in SQLite | Readable to anyone with the disk and the database | SQLCipher (Phase 3), or keep the disk encrypted |
| No staging install | Updates are tested on the live server | One small staging server for update and rollback tests |
| No external VAPT | Unknown issues before a regulated customer | Book a VAPT after the first customers |
| Records database has no migrations | First schema change after launch is manual | Alembic before that change |
| 20 Dependabot advisories in `tar` via `@capacitor/cli` (dev build tool) | Path escape when the CLI unpacks a template | Fixed in PR 33: pnpm override to tar 8.1.4 |
| Repo is public until all PRs merge | Code and docs are readable by anyone (gitleaks finds no secrets) | Make it private after the last merge |

<!-- doc-log:start -->
## Log

- 2026-12-07 04:43 IST · Docs: CHANGELOG for #33 and #36-#38, readiness re-check
- 2026-12-07 03:48 IST · Security: override tar to 8.1.4 for @capacitor/cli (20 Dependabot advisories)
- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
<!-- /doc-log:end -->
