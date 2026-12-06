# ADR-0023: Code identifiers renamed to Vaqard; names stored in data are kept

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

- Status: accepted · Date: 2026-12-06 (owner: "rename everything")

## Context
ADR-0014 renamed the product but kept `kavach` in code until the open PRs had merged. They have.

## Decision
Renamed: the Python package (`apps/api/vaqard`), settings (`VAQARD_*`), workspace packages (`@vaqard/*`), the
Compose service and container user (`vaqard`), the image (`ghcr.io/hetav-spam/vaqard`), browser storage keys
(`vaqard.*`, old `kavach.*` keys are carried over once) and the app header (`X-Vaqard-Client`).

Kept, because existing installs and copies already out depend on them:
- `KAVACH_*` settings: still read when the `VAQARD_*` one is unset (app shim and Compose fallbacks).
- Encryption and HMAC labels (`kavach-v1`, `kavach-master-key-id`, `kavach-totp-*`, the RAG cache labels): changing
  them would make existing vaults, keys and two-factor secrets unreadable.
- The leak tracer's `kavach-trace` marker and the `KAVACH-SHARE` recovery share format: copies and shares already
  handed out must still be read.
- Data names: `/data/kavach.db`, the `kavach-data` volume and the server folder `/opt/kavach`.
- The demo password `kavach123` (fictional demo data only).

## Consequences
- Existing servers update with `--remove-orphans` (the service name changed); no `.env` change is needed.
- The cosign identity accepts both repository names, so the GitHub repo can be renamed without breaking updates.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:07 IST · Rename code identifiers to Vaqard (package, settings, workspace packages, image, service)
<!-- /doc-log:end -->
