# Back up and restore an install

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

What makes an install: the **data volume** (`/data`: `kavach.db` + `vault/*.bin`, all files encrypted) and the
**master key** (`secrets/master_key`). Either alone is useless: ciphertext without the key can't be read, and the key
without the data has nothing to open. Back them up separately.

Status: servers made by the control plane back up nightly by themselves: `/data` encrypted with AES-256-GCM (key from
the install's master key, so Harkeswanen can't read it), uploaded to Object Storage in Hyderabad and kept 30 days.
Setup, checks and restore: [control-plane.md › Backups and recovery](control-plane.md). The public install and any
server not made by the control plane use the manual procedure below, at least before every release.

## Key
Done once, at setup: the Recovery Kit (one file, or n Shamir shares with `split_recovery`) is downloaded by the company
owner and stored offline. Harkeswanen keeps no copy. See [key-recovery.md](key-recovery.md).

## Data backup (manual)
```sh
cd /opt/kavach
VOL=$(sudo docker volume ls -q | grep kavach-data)
sudo docker compose -f docker-compose.yml -f deploy/docker-compose.prod.yml stop vaqard   # consistent SQLite copy
sudo docker run --rm -v "$VOL":/data:ro -v /opt/backups:/out mirror.gcr.io/library/alpine \
  tar czf /out/kavach-data-$(date +%F-%H%M).tgz -C /data .
sudo docker compose -f docker-compose.yml -f deploy/docker-compose.prod.yml start vaqard
```
Copy the `.tgz` off the server (for example `scp` to an encrypted drive). The vault files are already encrypted; the
database holds OCR text and names in plain form, so treat the archive as confidential.

## Restore (same or new server)
1. Install the same or a newer Vaqard version ([deploy.md](deploy.md)) but do **not** run first-time setup.
2. Put the original key in `secrets/master_key` (mode 400, owner 10001): open the sealed kit with
   `scripts/open_kit.py`, or rebuild it from shares with `scripts/recover_key.py` ([key-recovery.md](key-recovery.md)).
3. Stop `vaqard`, unpack the archive into the data volume (empty it first), start again.
4. Check: sign in, open a document, Audit → Verify chain. A key mismatch is refused at start with a clear message.

## Restore drill
Once before the first customer and then each quarter: restore the latest backup to a scratch server, run the checks
above, note the date and time taken in LAUNCH_CHECKLIST. Targets (plan): Starter/Business lose at most 24 h and are back
within 8 h; Enterprise at most 1 h and back within 4 h.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:08 IST · Docs: follow-up for PRs 28, 30 and 31 (control plane, passphrase kit)
- 2026-12-07 03:07 IST · Rename code identifiers to Vaqard (package, settings, workspace packages, image, service)
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
