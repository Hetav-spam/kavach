# Back up and restore an install

What makes an install: the **data volume** (`/data`: `kavach.db` + `vault/*.bin`, all files encrypted) and the
**master key** (`secrets/master_key`). Either alone is useless: ciphertext without the key can't be read, and the key
without the data has nothing to open. Back them up separately.

Status: automated nightly encrypted backups to Oracle Object Storage are planned (FUTURE_UPDATES, LAUNCH_CHECKLIST §2).
Until then use this manual procedure, at least before every release.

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
2. Put the original key in `secrets/master_key` (64 hex characters, one line, mode 400, owner 10001), or rebuild it
   from shares with `scripts/recover_key.py`.
3. Stop `vaqard`, unpack the archive into the data volume (empty it first), start again.
4. Check: sign in, open a document, Audit → Verify chain. A key mismatch is refused at start with a clear message.

## Restore drill
Once before the first customer and then each quarter: restore the latest backup to a scratch server, run the checks
above, note the date and time taken in LAUNCH_CHECKLIST. Targets (plan): Starter/Business lose at most 24 h and are back
within 8 h; Enterprise at most 1 h and back within 4 h.
