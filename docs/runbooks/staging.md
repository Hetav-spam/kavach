# Staging install

<!-- doc-log:updated -->_Last updated 2026-12-07 03:52 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

A second, throwaway server that runs exactly what production runs, with fictional data, so a release, a restore
drill or a security scan (ZAP full scan, the outside VAPT firm) never touches a real company.

## Set up (once)
1. Create a second Oracle Always Free VM the same way as production ([deploy.md](deploy.md) §1). Its own SSH key.
2. Hostinger DNS: add an A record `staging.vaqard` → the staging VM's public IP.
3. On the VM: clone the repo to `/opt/kavach`, copy `deploy/staging.env.example` to `.env`, then
   `sudo docker compose -f docker-compose.yml -f deploy/docker-compose.prod.yml -f deploy/docker-compose.clamav.yml up -d --build`.
   Keygen makes a new master key: staging never shares production's key, data or backups.
4. Open https://staging.vaqard.vaquah.in/app and sign in with a demo account.

## Use
- **Every release:** deploy to staging first (`sudo sh deploy/update.sh` with the signed image), click through
  sign-in, upload (ClamAV on), search, view with watermark, audit verify. Then production.
- **Restore drill:** copy a production backup's *checkpoint copy* only if needed; the drill itself runs on staging with
  staging's own backup (`deploy/restore-drill.sh`), or on a laptop for production with the company's Recovery Kit.
- **Scans:** `zap-full-scan.py -t https://staging.vaqard.vaquah.in/app/` and the VAPT firm point here, never at production.

Staging data is fictional, so it can be reset at any time: `docker compose down -v` and start again.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:52 IST · Close security and ops gaps: malware scan, off-server backups, restore drill, CI scans, staging
<!-- /doc-log:end -->
