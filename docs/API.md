# Vaqard HTTP API (v1)

All routes are under `/api`. Every route except `POST /api/auth/login`, `POST /api/auth/otp`, `POST /api/auth/otp/resend`, `POST /api/setup`, `GET /api/health` and
`GET /api/config` needs `Authorization: Bearer <jwt>`. Errors are JSON: `{"detail": "message"}` with
400/401/403/404/409/422/429. Role checks happen on **every** request (one gate: `require(permission)` in `main.py`).
An account with a temporary password gets 403 on every permission route until it changes the password.

## Auth
| Method | Path | Body | Returns |
|---|---|---|---|
| POST | `/api/setup` | `{company, name, username, password, employee_id, department, email?, device_id?, setup_code?}` | `{token, user}` (or the `email_otp` answer below); first run only, 409 once any user exists |
| POST | `/api/auth/login` | `{username, password, device_id?}` | `{token, user}`; 401 wrong/deactivated, 429 locked (5 failures → 15 min) |
| GET | `/api/me` | – | `user` |
| POST | `/api/me/password` | `{current_password, new_password}` | `{token, user}`; ends every other session |
| POST | `/api/me/sign-out-everywhere` | – | 204; ends every session including this one |

`user` = `{username, name, role, department, employee_id, permissions: string[], search_scope: "own"|"dept"|"all",
must_change_password: bool}`. Passwords: ≥ 10 characters, must not contain the username. Tokens carry a version that
password changes, resets, deactivation and role changes bump, so old tokens stop working at once.

**Email sign-in codes (`email_otp` flag).** Login and setup answer `{otp_required: true, challenge, email: "a•••@x.com"}`
instead of a token when the browser (`device_id`, a random id the web app keeps in localStorage) is not yet verified.
The server emails a 6-digit code (HMAC-SHA256 stored, never the code). Then:

| Method | Path | Body | Returns |
|---|---|---|---|
| POST | `/api/auth/otp` | `{challenge, code, device_id}` | `{token, user}`; 401 wrong code, 429 at the 5th wrong code (challenge deleted), 410 expired (10 min) or another browser |
| POST | `/api/auth/otp/resend` | `{challenge}` | 204; 429 within 60 s or after 5 sends, 410 expired |

The verified browser is remembered for 90 days or until the password changes (token version bump). Accounts without an
email get 403 at sign-in. More than 10 codes per user per hour → 429. Audit: `otp_sent`, `login` ("new browser verified
by email code"), `login_failed`. Needs `KAVACH_SMTP_HOST` and `KAVACH_SMTP_FROM`, or the server refuses to start.

Demo mode only (`KAVACH_SEED_DEMO=1`): users `emp.riya`, `emp.arjun`, `hr.ops`, `hr.fin`, `admin`, `admin2`, password
`kavach123` (`apps/api/kavach/seed.py`). Production installs have no default accounts.

## People (`admin.manage`)
| Method | Path | Body | Notes |
|---|---|---|---|
| GET | `/api/users` | – | `[{username, name, role, department, employee_id, email, active, must_change_password, locked_until, created_at}]` |
| POST | `/api/users` | `{username, name, role, department, employee_id?, email?, temporary_password}` | 201; must change at first sign-in; `email` required with `email_otp` |
| PATCH | `/api/users/{username}` | any of `{name, role, department, employee_id, email, active}` | ends the user's sessions; 409 if it would leave no active admin or deactivate yourself |
| POST | `/api/users/{username}/reset-password` | `{temporary_password}` | unlocks, ends sessions, must change |
| GET | `/api/role-names` | – | `[{name}]` |
| POST | `/api/employees` | `{employee_id, name, department}` | 201 |
| PATCH | `/api/employees/{id}` | `{name?, department?}` | a department change moves the employee's documents to that department's HR scope |

## Config
`GET /api/config` → `{company, setup_needed, demo: {password, logins[]} | null, features: {watermark, retention, two_person_delete, roles_ui, types_ui, proofs_page, access_view, id_masking, guide, site, email_otp}, doc_types: string[],
departments: string[], key_wrap: string, file_cipher: string, version: string}`. Features are off by default and switched on with the
`KAVACH_FEATURES` env var (comma list; `all` leaves out `email_otp`, which needs SMTP settings). The UI hides anything whose flag is off.

## Documents
| Method | Path | Permission | Notes |
|---|---|---|---|
| GET | `/api/documents` | any signed-in | only documents the user may open |
| POST | `/api/documents` | `doc.upload` | multipart: `file`, `owner_employee_id`, optional `doc_type`, optional `expires_at` (ISO date, only if `retention` on) |
| PATCH | `/api/documents/{id}` | `doc.retype` | `{doc_type}` |
| GET | `/api/documents/{id}/view` | may open | inline bytes (audited `view`) |
| GET | `/api/documents/{id}/download` | may open | attachment (audited `download`; watermarked when flag on) |
| GET | `/api/documents/{id}/vault-proof` | `audit.read` | `{path, size, head_hex, entropy_bits_per_byte, key_wrap}`: proof the stored file is ciphertext |

`document` = `{id (32-char hex string), filename, mime, size, doc_type, type_source: "rules"|"ollama"|"manual"|"fallback", department,
owner_employee_id, owner_name, is_scan, ocr_chars, type_confidence, uploaded_by, created_at, expires_at|null, delete_pending: bool}`

Upload response = `document` plus `classification: {doc_type, source, confidence, matched?: string[]}`.

## Search
`GET /api/search?q=relocation%20bonus` → `{query, scope, total, results: [{document, score, snippet_html}]}`
`snippet_html` is safe HTML: only `<mark>` tags, all other text escaped. Role filter is applied in SQL before ranking.
Quotes in `q` make a phrase; otherwise all words must match (prefix match on the last word).

## Employees
`GET /api/employees` (`doc.upload`) → `[{employee_id, name, department}]` limited to the uploader's scope.

## Audit (admin)
| Method | Path | Returns |
|---|---|---|
| GET | `/api/audit?limit=100&offset=0&action=&outcome=allowed\|denied` | `{total, entries: [{id, ts, username, role, action, doc_id, doc_name, detail, prev_hash, hash}]}`. Every file view/download writes one row: `view`/`download` with detail `allowed`, or `view_denied`/`download_denied` with `denied: outside role scope` (403), `denied: no such document` (404) or `denied: ciphertext missing` (410). Search rows: `q="…" scope=own\|dept\|all results=N`. `outcome=allowed` → view+download, `denied` → every `*denied` action |
| GET | `/api/audit/export.xlsx?action=&outcome=allowed|denied` | Excel file (admin, `audit.read`) with the same filters as `/api/audit`: sheet "Audit log" (#, When, Who, Role, Action, File, Outcome, Detail, Hash; denied rows highlighted; cells always text, never formulas) and "About this export" (filters, row count, chain status at export). Writes an `audit_export` row |
| POST | `/api/settings/employee-upload` `{allowed: bool}` | Admin (`admin.manage`). Off by default; `GET /api/config` shows `employee_upload`. When on, `POST /api/documents` also accepts an employee uploading to **their own** `owner_employee_id` (any other id → 403 + `denied` row); such documents have `self_submitted: true` and the upload audit detail ends `; self-submitted`. Each change writes a `setting_change` row |
| GET | `/api/audit/verify` | `{ok, checked, broken_at|null, hash_alg: "SHA3-256", checkpoints: [{id, upto_id, ts, signature_alg: "ML-DSA-65", valid}]}` |
| POST | `/api/audit/seal` | new checkpoint (signs the latest chain hash with ML-DSA-65) |

Actions: `login`, `login_failed`, `upload`, `view`, `download`, `search`, `retype`, `denied`, `delete_request`,
`delete_approve`, `delete_reject`, `purge`, `seal`, `role_create`, `type_create`, `tamper_detected`, `proofs_run`, `setup`, `user_create`, `user_update`, `password_reset`, `password_change`, `sign_out_all`,
`employee_create`, `employee_update`. `login_failed` details say why (wrong password, unknown user, locked, deactivated).

A download/view of a file whose ciphertext was modified returns **409** (GCM tag check failed) and logs `tamper_detected`.

## Feature-gated (404 when the flag is off)
| Flag | Routes |
|---|---|
| `two_person_delete` | `POST /api/documents/{id}/delete-request {reason}`, `GET /api/deletions`, `POST /api/deletions/{id}/approve`, `POST /api/deletions/{id}/reject` |
| `retention` | `POST /api/retention/purge` → `{purged: n}`; `expires_at` on upload |
| `roles_ui` | `GET /api/roles`, `POST /api/roles {name, search_scope, permissions[]}` |
| `types_ui` | `GET /api/doc-types`, `POST /api/doc-types {name, keywords[]}` |
| `watermark` | no new route: downloads get "user · time" stamped on every page |
| `proofs_page` | `POST /api/proofs/run` (needs `audit.read`) → `{passed, total, ran_at, results: [{name, criterion, passed, evidence}]}`; read-only, logs `proofs_run` |
| `access_view` | `GET /api/my-access` → `{documents, entries[]}`: audit rows on documents owned by the caller's employee id (upload, view, download, retype, denied, delete_*, tamper_detected) |
| `guide` | `GET /api/me/progress` → `{tasks[{id,label,done,at,hint,href}], done, total, health {score, passed, checks[]} \| null, milestones[{id,label,done,earned,progress}], streak {days[{date,on}], current} \| null}`. `GET /api/audit/verify?record=true` (the Verify button) and `GET /api/my-access` each add one audit entry per user per day (`verify`, `access_view`) |
| `site` | no API route: `/` and the site pages serve `dist/site/*.html`, the dashboard moves to `/app` and `/app/*` (with its app manifest and icons at `/app/site.webmanifest`, so it installs as an app scoped to `/app`), unknown paths get the site's 404 page |
| `email_otp` | `POST /api/auth/otp`, `POST /api/auth/otp/resend`; see Auth above |
| `id_masking` | no new route: Aadhaar (Verhoeff-checked) and PAN numbers are masked in the search index at upload; upload response gains `masked: {aadhaar, pan}`. The encrypted original is unchanged |

## Commercial features (ported from Invaq, 6 Dec 2026; `apps/api/kavach/ops.py`)
Each flag is off by default; routes do not exist (404) while it is off. Flags that need settings refuse to start without them.

| Flag | Needs | Routes |
|---|---|---|
| `analytics` | - | `POST /api/events {events: [{name, screen}]}` (signed in; max 50; names `^[a-z][a-z0-9_.]{1,47}$`, invalid ones dropped; 3,000 per person per day). `GET /api/analytics/summary?days=30` (admin) → `{events, people, daily[], top_actions[], screens[], roles[]}`; logs `analytics_view`. Actor stored as an HMAC, never the username; rows kept 180 days |
| `experiments` | - | `POST /api/x/event {experiment, variant: a-d, visitor: hex, kind: view\|convert}` (public; unique per visitor; a conversion needs a view of the same variant; 300 per IP per day; max 20 experiments). `GET /api/experiments` (admin) → per variant views, conversions, rate, two-proportion p-value vs A, `winner` once ≥ 100 views each and p < 0.05 |
| `contact_sales` | SMTP, `KAVACH_SALES_EMAIL` | `POST /api/sales/contact {name, email, company, employees, phone?, plan, message?, website (honeypot), started_at}` → 204; 5 per IP per hour, 100 per day; no auto-reply. `GET /api/sales/leads` (admin) |
| `support` | SMTP, `KAVACH_SUPPORT_EMAIL` | `POST /api/support {kind: help\|bug\|idea, subject, message, page, client}` (signed in) → `{ref: "KV-XXXXXX", emailed}`; Aadhaar/PAN masked; copy to the account's own email; 10 per person per day; logs `support_ticket`. `GET /api/support/tickets` (admin, no message text) |
| `email_invites` | SMTP, `KAVACH_PUBLIC_URL` | `POST /api/users/{username}/invite` (admin; 72 h link; 5 per account per day; logs `invite_sent`). `POST /api/auth/forgot {login}` → always 204 (30 min link; 3 per account and 10 per IP per hour; logs `reset_requested`). `POST /api/auth/link {token}` → `{purpose, name, username}` or 410. `POST /api/auth/set-password {token, password}` → 204; single use, dies on any password change; logs `password_reset`. Dashboard route `#/set-password?t=` |
| `error_reports` | `KAVACH_SENTRY_DSN` | Server errors go to GlitchTip through sentry-sdk with user, headers, bodies, query strings, locals and breadcrumbs off and emails/tokens/IDs masked (`errors.scrub`). `POST /api/client-errors {message, stack, path, ua}` (public, 30 per IP per hour) for browser errors |
| `data_requests` | - | `GET/POST /api/me/data-requests {kind: export\|erase, note}` (employee). `GET /api/data-requests`, `POST /api/data-requests/{id}/reject {reason}` (admin). `GET /api/employees/{id}/export.zip` (admin; documents decrypted and stamped, records, audit entries; logs `data_export`). `POST /api/employees/{id}/erase {confirm: id}` (admin; crypto-shreds documents, closes and strips accounts; audit log kept; logs `data_erase`) |

Always on: `GET /api/health/ready` → 200 `{ok, version, checks: {database, vault, disk}}` or 503, for uptime monitors.
