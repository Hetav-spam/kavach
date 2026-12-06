# 0022. UPI AutoPay renewals and nightly encrypted backups

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

**Status:** accepted, 6 Dec 2026 (owner-approved plan; built while the owner was away, gateway Razorpay confirmed 6 Dec)

## AutoPay
- Razorpay Subscriptions: one plan + one subscription (mandate) per company, for the exact next renewal amount incl.
  GST, starting on the day the paid period ends. The owner turns it on from the billing page and approves once
  (UPI AutoPay, card or bank e-mandate). Razorpay sends the RBI pre-debit notice 24 h before each charge; our day −1
  reminder says AutoPay will renew instead of asking for payment.
- A charge counts only after the payment is fetched back: captured and equal to the mandate amount. It becomes a paid
  renewal order with a GST invoice, applied once (unique payment id).
- UPI mandates can't be edited, so when the next renewal amount changes (seats, plan, Always on) the hourly job
  cancels the mandate before it charges and asks the owner to approve a new one. Paying by hand or cancelling the
  plan also cancels it. A halted mandate (retries exhausted) turns AutoPay off and the normal lifecycle continues.
- UPI debits above Rs 15,000 need the payer's approval in their UPI app each time (NPCI); the page says so.

## Backups
- The company server encrypts its own backup (AES-256-GCM, 4 MiB chunks, key = HKDF-SHA256 of its master key with a
  random salt and the company id). Harkeswanen stores ciphertext it cannot read; the master key is never in a backup,
  so a restore needs the owner's copy of it (Recovery Kit, ADR-0006).
- SQLite databases are copied with the online backup API (consistent while the app runs); -wal/-shm files are skipped.
- Upload goes straight to a private Object Storage bucket in Hyderabad (another region than the servers) through a
  write-only pre-authenticated link for that one object, valid 2 hours and deleted once the server reports the size
  and SHA-256.
- systemd timer at 20:00 UTC (01:30 IST) with `Persistent=true`: servers asleep at night back up when they next start.
  Recovery point: the last start or night, at most about 24 h of work while the server is up.
- Kept 30 days, always at least the newest. Ops email if a server has been up 2 hours after a run was due with no
  backup. All backups are deleted on day 90 (before the certificate of deletion, which now lists them).

## Rejected
- Encrypting backups to a Harkeswanen key: Harkeswanen would hold a way into customer data. Kept out on purpose.
- Boot-volume snapshots: cheaper to run, but readable by anyone with tenancy access and region-bound.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
<!-- /doc-log:end -->
