# 0021. Self-hosted GlitchTip for crash reports

**Status:** accepted, 6 Dec 2026 (plan §4c)

## Context
Firebase Crashlytics covers only native mobile apps; Vaqard is a web app (PWA). Crash data must stay with
Harkeswanen and must not contain employee or document data.

## Decision
GlitchTip 6 (MIT, Sentry-protocol) in `all_in_one` mode on the control-plane server, with its own PostgreSQL database
and HTTPS through Caddy. Two projects: `control-plane` (DSN `CP_SENTRY_DSN`) and `company-servers`
(`CP_CELL_SENTRY_DSN`, written to each server with the `error_reports` feature when the company allows it, default on;
Enterprise can turn it off). Both SDKs scrub before sending: no user, cookies, headers, bodies, query strings,
locals or breadcrumbs; emails, tokens, GSTIN, Aadhaar, PAN and long numbers masked.

## Consequences
- About 512 MB RAM on the control-plane server.
- Named in the DPA as Harkeswanen-hosted, so it adds no outside sub-processor.
