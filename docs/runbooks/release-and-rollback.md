# Release and roll back an install

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

For any install updated from git (today: vaqard.vaquah.in). Signed images and staged fleet rollout come with the control
plane (FUTURE_UPDATES); until then this is a manual, one-server procedure. Server access and the deploy key:
[deploy.md › Update](deploy.md).

## Before you release
1. The PR is merged to `main` and CI is green (API, web, Docker smoke test, CodeQL, audits, gitleaks).
2. Read the PR's "Before production" section and do those LAUNCH_CHECKLIST items that must happen first (new `.env`
   settings, new secrets, DNS).
3. Note the commit now running: `cd /opt/kavach && git rev-parse --short HEAD`. This is your rollback point.
4. Take a backup ([backup-and-restore.md](backup-and-restore.md)). Schema migrations (`db._migrate`) run forward on
   start and are not undone by old code, so the backup is the real rollback.

## Release
Preferred, once cosign and a read-only `ghcr.io` login are set up on the server (deploy.md › Signed image updates):
`cd /opt/kavach && sudo git pull --ff-only && sudo sh deploy/update.sh`. It verifies the image was signed by this repo's
release workflow on main, pins that digest and restarts without building. Until then, build on the server:
```sh
cd /opt/kavach
sudo git pull --ff-only
sudo docker compose -f docker-compose.yml -f deploy/docker-compose.prod.yml up -d --build --remove-orphans
sudo docker compose ps          # vaqard, redis, caddy up; keygen exited 0
curl -fsS https://<domain>/api/health/ready
```
Then sign in, open one document (it must carry the watermark), run one search, and check Audit → Verify chain.
Record the release in CHANGELOG (if not already) and in MASTER_PLAN.

## Roll back
1. Code only, no schema change in the release: with signed images, `sudo sh deploy/update.sh sha-<full commit hash>`
   of the earlier commit; otherwise `sudo git checkout <rollback commit>` and run the same `up -d --build`.
2. With a schema change, or if the app won't start: stop (`docker compose ... down`, never `down -v`), restore the
   backup taken before the release, check out the rollback commit, start again.
3. If the start fails with "This vault was created with a different master key", the wrong `secrets/master_key` is
   mounted: see [key-recovery.md](key-recovery.md). Do not delete the data volume.
4. Go back to `main` with `git checkout main` once the fix is merged.

## Never
`docker compose down -v` (deletes the data volume), editing `secrets/master_key`, or running a branch that has not
passed CI on a customer install.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:07 IST · Rename code identifiers to Vaqard (package, settings, workspace packages, image, service)
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
