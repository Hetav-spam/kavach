# Kavach HTTP API (v1)

All routes are under `/api`. Every route except `POST /api/auth/login`, `GET /api/health` and `GET /api/config`
needs `Authorization: Bearer <jwt>`. Errors are JSON: `{"detail": "message"}` with 400/401/403/404/409/422.
Role checks happen on **every** request (one gate: `require(permission)` in `apps/api/kavach/rbac.py`).

## Auth
| Method | Path | Body | Returns |
|---|---|---|---|
| POST | `/api/auth/login` | `{username, password}` | `{token, user}` |
| GET | `/api/me` | – | `user` |

`user` = `{username, name, role, department, employee_id, permissions: string[], search_scope: "own"|"dept"|"all"}`

Demo users (password `kavach123`): `emp.riya` (employee EMP0142, Operations), `emp.arjun` (employee EMP0207, Finance),
`hr.ops` (HR, Operations), `hr.fin` (HR, Finance), `admin` (admin), `admin2` (second admin, for two-person delete).
The authoritative list is `apps/api/kavach/seed.py`.

## Config
`GET /api/config` → `{features: {watermark, retention, two_person_delete, roles_ui, types_ui, proofs_page, access_view, id_masking}, doc_types: string[],
departments: string[], key_wrap: string, file_cipher: string, version: string}`. Features are off by default and switched on with the
`KAVACH_FEATURES` env var (comma list). The UI hides anything whose flag is off.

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
| GET | `/api/audit?limit=100&offset=0&action=` | `{total, entries: [{id, ts, username, role, action, doc_id, doc_name, detail, prev_hash, hash}]}` |
| GET | `/api/audit/verify` | `{ok, checked, broken_at|null, hash_alg: "SHA3-256", checkpoints: [{id, upto_id, ts, signature_alg: "ML-DSA-65", valid}]}` |
| POST | `/api/audit/seal` | new checkpoint (signs the latest chain hash with ML-DSA-65) |

Actions: `login`, `login_failed`, `upload`, `view`, `download`, `search`, `retype`, `denied`, `delete_request`,
`delete_approve`, `delete_reject`, `purge`, `seal`, `role_create`, `type_create`, `tamper_detected`, `proofs_run`.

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
| `id_masking` | no new route: Aadhaar (Verhoeff-checked) and PAN numbers are masked in the search index at upload; upload response gains `masked: {aadhaar, pan}`. The encrypted original is unchanged |
