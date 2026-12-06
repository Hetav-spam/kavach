# 0019. Scale-to-zero with office hours, a wake gate and a cell agent

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

**Status:** accepted, 6 Dec 2026 (production plan §3b, §3c)

## Context
Oracle stops billing compute while a VM is stopped; only the disk keeps billing. Prices assume Starter and Business
servers are awake 45% of the month. A company must still be able to work late when it chooses, at a fair price.

## Decision
- Office hours per company (up to 12 h a day, 6 days a week; locked 30 days after a change, one free correction in the
  first 24 h). The worker starts the VM 15 minutes before the start and lets it sleep after 30 minutes idle once the
  day ends, at the latest 60 minutes after the end (uploads in progress finish first).
- Wake gate at `/w/<workspace>` on the control plane: shows status, starts the VM through Oracle's API, then sends the
  browser to the company's own HTTPS address. It never sees documents, searches or passwords.
- After hours: only people on the company's after-hours list (owner always), after an emailed code, with a confirmation
  showing the rate and balance, and only with credits. Server time is metered to the second and billed per started
  minute (1-minute minimum), 0.5 credits/min Starter, 1 credit/min Business; never more per month than Always on.
  Sleeps 5 minutes after the last activity or when credits run out (warning email at 5 minutes left). Balance alerts
  at 20%, 10% and 0% and a daily summary of after-hours use.
- Always on (add-on, or Enterprise plans): never sleeps.
- Cell agent on every company server: signs heartbeats with its own Ed25519 key, reports last signed-in activity and
  writes in progress (no paths, names or IPs), receives the signed licence and enforces read-only.

## Consequences
- Wake takes the VM start time plus container start (target under 60 s; to be measured on Oracle Mumbai).
- If the control plane is down, a running server keeps working; the licence is valid 14 days, then the agent turns the
  vault read-only rather than locking anyone out.
- After-hours access by email list is coarser than the plan's role permission; syncing from the app's permission
  matrix is a follow-up.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
<!-- /doc-log:end -->
