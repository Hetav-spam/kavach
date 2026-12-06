# Change note: role-based access with a per-access audit log

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

**Team 01 · 2AM Coders · NUC-09 Encrypted document vault with OCR search · Final round, 5 Dec 2026**

## The change we were given
An employee sees only their own documents; an HR user sees every document in their department; every view or
download is written to the audit log. (1) Two roles, every list and search filtered by the signed-in user.
(2) Direct access blocked: opening another person's file link is refused. (3) One audit row per access: who, which
file, when, allowed or denied.

## What we changed
| Requirement | How it works now | Where |
|---|---|---|
| 1. Employee and HR roles, filtered lists and search | `employee` = own files, `hr` = own department (plus their own files), `admin` = all. The roles live in a config table, not in code. One SQL condition (`visible_clause`) filters the document list, the search results and every file open, so the scope can't drift between screens. | `config/roles.json`, `auth.py` |
| 2. Direct links refused | Every file has a link (`#/doc/<id>`, "Copy link" button). Opening it always goes to the server, which re-checks the role on that request. Someone else's file gets **403** and a "Access refused" screen. An unknown or forged link gets **404** and "No such document". Both attempts are logged. | `main.py` (`visible_doc`), `pages/DocLink.tsx` |
| 3. One audit row per access | Each view or download writes one row: **who** (user and role), **which file** (name and id), **when** (UTC time), **outcome**. Allowed: action `view`/`download`, detail `allowed`. Refused: `view_denied`/`download_denied`, detail `denied: outside role scope` or `denied: no such document`. Search rows also record the scope used (`scope=own`, `dept` or `all`). The Audit page has When / Who / File / Outcome columns, an **Allowed / Denied** filter, and highlights denied rows. | `main.py`, `audit.py`, `pages/Audit.tsx` |

Unchanged on purpose: AES-256-GCM per-file encryption with post-quantum key wrapping. The audit log stays append-only
(the database blocks UPDATE and DELETE) and SHA3-256 hash-chained. Outcomes are recorded in the existing action and
detail fields, so the chain format didn't change. The audit log is admin-only, so HR and employees can't read or
edit it.

## Show it live (about 3 minutes)
Demo password for these accounts: `Kavach@Demo26`. Use the live site (kavach.vaquah.in), or locally run `docker compose up --build`.
1. Sign in as **emp.riya** (employee, Operations). Search **`Orion`** → **2 results**, both hers. Documents shows 2 files.
2. Sign out. Sign in as **hr.ops** (HR, Operations). Same search **`Orion`** → **6 results**, the whole Operations department.
   Open Kunal's appraisal → **Copy link**.
3. Sign out. Sign in as **emp.riya** and paste the link → **Access refused** screen (server returned 403).
4. Sign in as an **admin** (the audit log is admin-only) → **Audit log**. Point to the two `search` rows
   (`scope=own results=2` by emp.riya and `scope=dept results=6` by hr.ops), the `view` row (*Allowed*), and the
   `view_denied` row (*Denied*, emp.riya, Kunal's file, time). Choose **Denied attempts** in the filter, then
   **Verify chain** → intact.

## Tests that prove it
- **API**, `apps/api/tests/test_access_audit.py`, run with `pytest` in `apps/api`. Covers: an employee sees only their
  own files in list and search; HR sees their department; a direct view or download of another person's file returns 403
  and writes a `*_denied` row; an unknown id returns 404 and is logged; every allowed view or download writes an
  `allowed` row; the outcome filter works; the audit chain verifies afterwards.
  Existing deck tests in `test_proofs.py`: all non-OCR tests pass locally. The 6 scan-OCR tests need Tesseract,
  so they run in CI or Docker.
- **Web**, `apps/web/src/access.test.ts`, run with `pnpm --filter @kavach/web test`. Covers: file-link routing and
  escaping, the Allowed/Denied classification of audit rows, the outcome filter sent to the API, and a refused link
  surfacing as a 403.
- Full check: `pnpm turbo run lint typecheck test build`.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-05 13:10 IST · Final-round change: role-based access with a per-access audit log
<!-- /doc-log:end -->
