# 0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

**Status:** accepted, 6 Dec 2026 (owner: shut down after 1 month, delete later, remind on time; plan §4b)

## Decision
Day 0 is the day the paid period ends (India calendar days).

| Day | State | Email to owner + billing |
|---|---|---|
| −30, −14, −7, −3, −1 | normal | renewal reminder |
| 1–7 | grace, full use | day 1, day 7 |
| 8–29 | read-only (agent refuses uploads, new accounts, edits) | 14, 21, 28, 29 |
| 30 | server stopped, data kept | shutdown notice with restore link |
| 31–89 | paused; one 48-hour read-only export window on request | 45, 60, 75, 83, 89 |
| 90 | server, disk, IP and DNS destroyed | Ed25519-signed certificate of deletion |

The hourly job is idempotent: it computes the stage from today's day number, sends only the latest due reminder once,
and catches up after downtime (stale reminders older than 15 days are not sent). Paying at any point before day 90
renews: from the old end date if paid within 30 days of it, otherwise from the payment day. Staff can put a company on
hold (disputes), extend the period (owner role) or adjust credits; every action is audited. Owners can cancel at the
end of the period or request immediate deletion by typing the company name.

## Consequences
- 90 days of a stopped disk costs about Rs 190 a month for Starter: affordable for late renewals.
- Billing records and the deletion record are kept for the tax-law period (8 years).

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
<!-- /doc-log:end -->
