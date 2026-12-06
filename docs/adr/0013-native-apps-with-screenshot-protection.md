# ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

- Status: accepted · Date: 2026-12-06 (PR 27)

## Context
The installable web app could not block screenshots. Buyers ask for it.

## Decision
One web codebase in native shells: Capacitor for Android (`FLAG_SECURE`) and iOS/iPadOS (secure-layer rendering, cover on
recording and in the app switcher); Tauri 2 for Windows (`WDA_EXCLUDEFROMCAPTURE`), macOS and Linux (best effort). App id
`com.vaqard.app`. Behind `screen_protect`, admins choose where documents open (anywhere / apps only / strongest apps);
capture attempts are audited. App origins are a policy signal, not attestation.

## Consequences
- Store accounts and signing (Play, Apple, Windows code signing) are owner steps.
- Real-device checks are required before claiming protection on each platform.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
