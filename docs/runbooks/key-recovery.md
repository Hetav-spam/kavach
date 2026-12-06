# Master key: Recovery Kit, split shares and wrong-key starts

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

Background: [ADR-0006](../adr/0006-recovery-kit-harkeswanen-holds-no-key.md). One 32-byte master secret per install,
in `secrets/master_key`, created by `keygen` on first start and never overwritten. All file keys, signing keys and the
session secret derive from it. **Lost key + lost server = lost documents.** Harkeswanen cannot help with that, and
support must say so plainly.

## At setup (company owner)
- Right after first-time setup the owner chooses a passphrase (12+ characters) and downloads the Recovery Kit: the
  master key sealed with that passphrase (Argon2id, then AES-256-GCM). They type back the last 8 characters of the kit
  line. Keep the passphrase apart from the file: the file alone is useless. After that the server never shows the key again (admin-only, audited as `recovery_key_download`, rate limited).
- With `split_recovery`, the kit is a ZIP of n share files (default 5, any 3 rebuild). Give each share to a different
  person, then delete the ZIP. Fewer than k shares reveal nothing.
- Store offline in two places (sealed printout in a safe, encrypted USB or a password manager). Never email it.

## Restore the key on a new server
- Sealed kit: `python scripts/open_kit.py kit.txt > secrets/master_key` (asks for the passphrase without showing it,
  checks the key ID, refuses to print the key to a terminal).
- Shares: `python scripts/recover_key.py share-a.txt share-b.txt share-c.txt > secrets/master_key` (run inside the API
  image or a checkout of the repo; it checks every checksum, the threshold and the key ID before printing).
- `chmod 400 secrets/master_key && chown 10001 secrets/master_key`, restore `/data` ([backup-and-restore.md](backup-and-restore.md)), start.

## "This vault was created with a different master key"
The install recorded its key's fingerprint on first start and refuses any other key, so a fresh `keygen` key can never
write data the real key can't open. Fix: stop, put the original key back, start. Never delete the data volume or run
setup again to "get past" it.

## Suspected key exposure
Treat as an incident ([incident-response.md](incident-response.md)). Key rotation with re-wrapping of every file key is
not built yet (FUTURE_UPDATES › Phase 3); until then the response is to provision a new install with a new key and
re-upload, which the company must approve.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:08 IST · Docs: follow-up for PRs 28, 30 and 31 (control plane, passphrase kit)
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
