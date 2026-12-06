# 0016. Control plane is a separate package

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

**Status:** accepted, 6 Dec 2026

## Context
Vaqard is sold as one server per company (owner decision, 4 Dec). Something has to take sign-ups and payments,
create each company's server, wake and sleep it, renew it and finally delete it, and give Harkeswanen staff a view of
customers and revenue. Seven app PRs (21–27) were open at the time, and the repository rename to Vaqard follows them.

## Decision
A new top-level package `control-plane/` (Python, FastAPI, same style as `apps/api`), outside the pnpm workspace, with
its own CI workflow. It contains the control plane (web + worker) and the **cell agent**, a small proxy that runs on
every company server between Caddy and the app. The app (`apps/api`, `apps/web`) is not changed.

## Consequences
- No merge conflicts with the open app PRs; no lockfile change.
- Read-only enforcement and activity tracking live in the cell agent instead of the app, so they work with any app
  version. In-app banners and syncing after-hours access from the permission matrix are small app follow-ups.
- The control plane can be deployed, scaled and updated without touching any company server.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
<!-- /doc-log:end -->
