# ADR-0008: Company-defined role ladder and permission matrix, no built-in admin

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

- Status: accepted · Date: 2026-12-06 (PR 24)

## Context
Fixed roles (employee / HR / admin) did not fit real companies, and a built-in "admin" is an obvious target.

## Decision
Roles are rows with a rank. A fresh install starts with Employee < Clerk < HR < Head of department, and setup creates
the first person's own title at the top with every permission. Twelve permissions (`doc.read`, `doc.view`,
`doc.download`, `doc.upload`, `doc.retype`, `doc.delete`, `upload.request`, `audit.read`, `audit.export`,
`people.manage`, `roles.manage`, `admin.manage`). Guardrails in `access.py`: no granting what you lack, no editing a role
above yours, own-scope roles only read/view/download, at least one active account keeps `people.manage` and
`roles.manage`, nobody changes their own role. Per-role and per-person approval rules send chosen actions to someone
ranked above. Employees upload only against an HR upload request.

## Consequences
- The role is still re-read on every request through one gate, `require()`.
- Older installs are upgraded once (`perm_version`) with the same effective access.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
