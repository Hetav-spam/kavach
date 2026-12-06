# Back up and restore an install

<!-- doc-log:updated -->_Last updated 2026-12-07 03:52 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

What makes an install: the **data volume** (`/data`: `kavach.db` + `vault/*.bin`, all files encrypted) and the
**master key** (`secrets/master_key`). Either alone is useless: ciphertext without the key can't be read, and the key
without the data has nothing to open. Back them up separately.

Status: servers made by the control plane back up nightly by themselves: `/data` encrypted with AES-256-GCM (key from
the install's master key, so Harkeswanen can't read it), uploaded to Object Storage in Hyderabad and kept 30 days.
Setup, checks and restore: [control-plane.md › Backups and recovery](control-plane.md). A standalone install such as
vaqard.vaquah.in uses the nightly off-server backup below; the manual procedure stays for one-off copies.

## Nightly off-server backup (standalone install)
Each night `cellagent.backup push` snapshots `/data`, encrypts it (AES-256-GCM, key derived from the master key and
bound to `BACKUP_ID`) and PUTs it, plus a copy of the signed audit checkpoints, to Object Storage through a
write-only link. The master key is never uploaded.

One-time setup (Oracle console, region of the server):
1. Storage → Buckets → Create bucket `vaqard-backups` (Standard tier, private, encrypted with Oracle-managed keys).
2. Bucket → Retention rules → add a rule: 35 days, time-bound (uploaded objects can't be changed or deleted, even
   from a stolen server). Lifecycle policy: delete objects older than 90 days.
3. Bucket → Pre-authenticated requests → Create: target *Bucket*, access *Permit object writes*, expiry one year
   (calendar reminder to renew), object listing off. Copy the URL (ends in `/o/`); it is shown once.
4. On the server, add to `/opt/kavach/.env` (type it, never paste into chat): `BACKUP_PAR_URL=<that URL>` and
   `BACKUP_ID=vaqard.vaquah.in`.
5. Install the timer and run one backup now:
   ```sh
   cd /opt/kavach && mkdir -p backup-tmp && sudo chown 10001 backup-tmp
   sudo docker compose -f docker-compose.yml -f deploy/docker-compose.prod.yml -f deploy/docker-compose.backup.yml build backup
   sudo cp deploy/systemd/vaqard-backup.* /etc/systemd/system/ && sudo systemctl daemon-reload
   sudo systemctl enable --now vaqard-backup.timer && sudo systemctl start vaqard-backup.service
   sudo journalctl -u vaqard-backup.service -n 20      # "backup ... uploaded (... bytes), N audit checkpoints copied"
   ```
6. Check the bucket shows `vaqard.vaquah.in/<time>.vbk` and `vaqard.vaquah.in/checkpoints/<time>.json`.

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
Once before the first customer and then each quarter. Download the newest `.vbk` and its `checkpoints/*.json` from
the bucket to a machine with Docker and the repo, have the master key ready (from the Recovery Kit:
`python apps/api/scripts/open_kit.py kit.txt > master_key`), then:
```sh
BACKUP_ID=vaqard.vaquah.in sh deploy/restore-drill.sh 20261207T200000Z.vbk 20261207T200000Z.json --key master_key
```
It decrypts every document, verifies the audit chain and its ML-DSA-65 checkpoints, compares them with the off-server
copy and prints the time taken; nothing touches the live install. Shred the key file afterwards and note the date and
time taken in LAUNCH_CHECKLIST. Targets (plan): Starter/Business lose at most 24 h and are back
within 8 h; Enterprise at most 1 h and back within 4 h.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:52 IST · Close security and ops gaps: malware scan, off-server backups, restore drill, CI scans, staging
- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:08 IST · Docs: follow-up for PRs 28, 30 and 31 (control plane, passphrase kit)
- 2026-12-07 03:07 IST · Rename code identifiers to Vaqard (package, settings, workspace packages, image, service)
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
