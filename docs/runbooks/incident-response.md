# Incident response

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

For a suspected breach, leak or compromise of a Vaqard install. The customer company is the Data Fiduciary and sends
the legal notices; Harkeswanen (processor) helps and must tell the company without delay. Not legal advice.

## Deadlines (India)
- **CERT-In:** report a cyber incident within **6 hours** of noticing it; keep logs 180 days in India.
- **DPDP Rules 2025:** tell affected people without delay, and the Data Protection Board an intimation without delay
  and a full report within **72 hours** (most duties apply from May 2027).

## 1. Triage (first hour)
1. Write down what was seen, by whom, when (IST). Open an incident in the install with `breach_kit` on (Incidents page).
2. Severity: **High** if documents may have left the vault or an account/server is compromised; **Medium** if only
   metadata or a single allowed user's misuse; **Low** if blocked attempts only.
3. Check the audit log: Audit → Verify chain (any break is High), filter `denied`, `rate_limited`, `capture_attempt`,
   `alert`; insider alerts and decoy opens are the fastest signal.

## 2. Contain
- Account misuse: deactivate the account (ends its sessions), reset passwords, "sign out everywhere" for admins.
- Leaked copy: with `leak_tracer`, Trace page → upload the copy or type its `ref` code to find the person and access row.
- Server compromise: snapshot the boot and data volumes for evidence, then isolate (Oracle security list: close 80/443
  except your IP). Rotate SMTP, Gemini and Ollama keys and the deploy key. Treat the master key as exposed
  ([key-recovery.md](key-recovery.md)).
- Do not delete or edit audit data; it is append-only by design and is the evidence.

## 3. Notify
- `breach_kit` builds the timeline, affected files and people, chain status, and a Word kit with the DPDP Board
  intimation, the 72-hour report, CERT-In fields and per-person notices. The company reviews and sends them.
- Harkeswanen tells the company's owner and admins by phone and email with what is known so far.

## 4. Recover and learn
- Restore from a clean backup if integrity is in doubt ([backup-and-restore.md](backup-and-restore.md)).
- Within 5 working days: a blameless write-up (timeline, cause, fix, what detection missed), a regression test where
  possible, and updates to SECURITY_NOTE, the OWASP review and LAUNCH_CHECKLIST.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
