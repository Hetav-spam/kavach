# Harkeswanen control plane

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

The business side of Vaqard: a company signs up and pays, then gets its **own** Oracle Cloud server; the server
sleeps outside office hours and wakes through the gate; renewals, reminders, shutdown and deletion run on their own;
Harkeswanen staff see customers, revenue, renewals and servers in one console.

It never holds documents, OCR text, employee files or master keys. Design source: the commercial production plan
(sections 3b, 3c, 4, 4b, 4c, 7) and `docs/research/costing/oracle_per_install.py`. Decisions: `docs/adr/0016`–`0022`.

```
control-plane/
  control/            FastAPI app + worker (Python 3.12)
    billing.py        sign-up, orders, payment confirmation, GST invoices, upgrades/downgrades
    gateway.py        Razorpay (UPI, cards, net banking): orders, signature checks, payment re-fetch
    fleet.py          provisioning queue, wake/sleep (scale-to-zero), after-hours metering, credit alerts
    cloud.py          Oracle Cloud: compartment, A1 VM, reserved IP, DNS record; start/stop/resize/destroy
    cloudinit.py      what a new company server boots with (app, cell agent, Caddy, Redis; all from images)
    lifecycle.py      day -30 .. day 90: reminders, grace, read-only, stop, delete + signed certificate
    credits.py        append-only credit ledger, monthly cap, 12-month expiry (oldest first)
    hours.py          office hours rules (12 h x 6 days, 15-min warm-up, 30-day lock)
    gate.py           wake gate pages and API
    cells.py          API for the cell agent (register, heartbeat -> signed licence, backup upload links)
    autopay.py        UPI AutoPay renewals (Razorpay Subscriptions)
    backups.py        backup tracking, 30-day retention, overdue alerts, deletion on day 90
    portal.py         public sign-up/checkout/webhook + owner billing page
    console.py        staff console (password + TOTP, roles, audit, Excel export)
    db.py             PostgreSQL schema (records database), append-only triggers
  cellagent/          runs on every company server: Caddy -> agent -> app; licence + read-only + activity;
                      backup.py = nightly encrypted backup and restore
  deploy/             docker compose for the control plane server: web, worker, PostgreSQL, GlitchTip, Caddy
  tests/              58 tests (SQLite by default; CP_TEST_DATABASE_URL for PostgreSQL)
```

## Run the tests

```bash
cd control-plane
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
python -m pytest -q
# same tests on PostgreSQL:
CP_TEST_DATABASE_URL=postgresql+psycopg://user:pw@localhost/cptest python -m pytest -q
```

## Run it locally

```bash
export CP_DATABASE_URL=sqlite:////tmp/cp.db CP_PUBLIC_URL=http://localhost:8100 \
  CP_SECRET_KEY=$(openssl rand -hex 32) CP_SIGNING_KEY_FILE=/tmp/cp-signing.pem CP_CELL_DOMAIN=vault.example.test
python -m control.cli signing-key
python -m uvicorn control.asgi:app --port 8100     # /signup, /billing, /w/<workspace>, /staff
python -m control.worker                           # in a second terminal
```

Without Razorpay keys the sign-up page says online payment is not available; without Oracle settings nothing is
provisioned (the worker logs why). Production deployment: [docs/runbooks/control-plane.md](../docs/runbooks/control-plane.md).

## Settings

All settings are `CP_*` environment variables; the full list with comments is
[deploy/control.env.example](deploy/control.env.example). Required: `CP_DATABASE_URL`, `CP_PUBLIC_URL`,
`CP_SECRET_KEY` (32+ characters), `CP_SIGNING_KEY_FILE`, `CP_CELL_DOMAIN`.

## How the pieces talk

```mermaid
sequenceDiagram
  participant O as Company owner
  participant CP as Control plane
  participant R as Razorpay
  participant OCI as Oracle Cloud
  participant S as Company server (agent + app)
  O->>CP: Sign up (plan, seats, office hours)
  CP->>R: Create order (amount incl. GST)
  O->>R: Pay (UPI / card)
  R-->>CP: Webhook (HMAC) / checkout return (signature)
  CP->>R: Fetch payment: captured, same order, same amount?
  CP->>OCI: Compartment, VM, reserved IP, DNS (worker, step by step)
  S->>CP: Register (one-time token, agent public key)
  S->>CP: Heartbeat every minute (signed JWT) -> signed licence
  CP-->>O: "Your vault is ready" + one-time setup code
```

## Limits to know

- Read-only from day 8 is enforced by the cell agent (writes refused with 423), not by the app; the app shows a
  banner once it reads `/_cell/status` (follow-up in the app after the Vaqard rename).
- After-hours access is a list of emails on the billing page (owner always included). Syncing it from the app's
  permission matrix (PR 24) is a follow-up.
- Cloud AI is written to a server at provisioning when the company has it on (default off). The app does not yet
  have an AI fallback chain (`VAQARD_AI_FALLBACK` is set but unused until it does).
- AutoPay needs Subscriptions enabled on the Razorpay account and the `subscription.*` webhook events. A mandate is
  for one amount; any change asks the owner to approve again (ADR 0022).
- Backups can only be restored with the company's master key, which Harkeswanen never holds: the owner's Recovery
  Kit (PR 25, ADR-0006) is what makes a restore possible. Single-PUT upload limits one backup to 50 GiB.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:07 IST · Rename code identifiers to Vaqard (package, settings, workspace packages, image, service)
- 2026-12-07 02:35 IST · Control plane: staff set up their authenticator in the browser from an emailed link
- 2026-12-07 02:10 IST · Control plane: nightly encrypted backups of company servers [skip ci]
- 2026-12-06 23:32 IST · Control plane: pay-first provisioning, scale-to-zero wake gate, renewal lifecycle, staff console
<!-- /doc-log:end -->
