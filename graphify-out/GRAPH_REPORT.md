# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 167 files · ~124,041 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1977 nodes · 5028 edges · 92 communities (88 shown, 4 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 222 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d7b3d3f4`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- leaktrace.py
- Layout.tsx
- Documents.tsx
- react
- environment
- Alerts
- environment
- test_rag.py
- RagSearch
- web/package.json
- test_split_recovery.py
- vault.py
- mount
- Database
- test_commercial.py
- User
- Settings
- main.py
- rag.py
- Proofs.tsx
- test_commercial.py
- Audit.tsx
- Audit.tsx
- Settings
- KeyRing
- RagSearch
- org.py
- redis
- test_insider_alerts.py
- kavach
- register
- _serve
- People
- write_master_secret
- test_access_audit.py
- leaktrace.py
- crypto.py
- crypto.py
- org.py
- services
- Kavach HTTP API (v1)
- BreachKit
- write_master_secret
- DocLink.tsx
- test_progress.py
- How it works, in diagrams
- test_roles_permissions.py
- ci.yml
- How it works, in diagrams
- tasks
- samples_gen.py
- _company
- audit
- services
- oracle-cloud-init.yaml
- db.py
- Security note
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- Launch checklist: everything before Kavach goes to a paying company
- keygen
- Architecture
- on
- test_leak_tracer.py
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- test_approvals.py
- ocr.py
- test_insider_alerts.py
- .__init__
- on
- Master plan
- docker
- pnpm-workspace.yaml
- fitz
- io
- Layout.tsx
- password_problem
- Incidents.tsx
- Roles
- TTLCache
- GeminiQueryEmbedder
- Change note: role-based access with a per-access audit log
- pnpm-workspace.yaml
- startErrorReports
- test_breach_kit.py
- analytics.py
- Quota
- Standout features for commercial Kavach (6 Dec 2026)
- RateLimiter

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 172 edges
2. `Database` - 68 edges
3. `Settings` - 64 edges
4. `useAuth()` - 58 edges
5. `User` - 47 edges
6. `react` - 47 edges
7. `now_iso()` - 44 edges
8. `write_master_secret()` - 41 edges
9. `lucide-react` - 40 edges
10. `useToast()` - 38 edges

## Surprising Connections (you probably didn't know these)
- `What we changed` --references--> `visible_doc()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Documents` --references--> `view()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Audit (admin)` --references--> `audit_export()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (92 total, 4 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.11
Nodes (20): EVENT_NAME, SITE_JS, CSS_PATH, current(), ESC, JS_PATH, JSON_LD, megaMenu() (+12 more)

### Community 1 - "leaktrace.py"
Cohesion: 0.05
Nodes (48): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+40 more)

### Community 2 - "Layout.tsx"
Cohesion: 0.05
Nodes (69): Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, tierOf(), BrandCard(), findAnchor() (+61 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.07
Nodes (43): api, ApiError, App(), PAGES, Ctx, OtpPending, useAuth(), Fact (+35 more)

### Community 4 - "react"
Cohesion: 0.13
Nodes (21): Account, KDocument, VaultProof, DocumentViewer(), download(), kindOf(), Preview, downloadDocument() (+13 more)

### Community 5 - "environment"
Cohesion: 0.06
Nodes (11): chunks(), _float(), GeminiQueryEmbedder, _int(), _key(), LoadMeter, mask(), RagConfig (+3 more)

### Community 6 - "Alerts"
Cohesion: 0.10
Nodes (6): Alerts, _env_int(), _iso(), _now(), routes(), Rules

### Community 7 - "environment"
Cohesion: 0.07
Nodes (35): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+27 more)

### Community 8 - "test_rag.py"
Cohesion: 0.51
Nodes (8): ask(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload(), upload()

### Community 9 - "RagSearch"
Cohesion: 0.05
Nodes (48): AccessEntry, AppConfig, APPROVABLE, asList(), AUDIT_ACTIONS, AuditEntry, AuditOutcome, AuditPage (+40 more)

### Community 10 - "web/package.json"
Cohesion: 0.13
Nodes (29): auditOutcome(), Decoy, InsiderAlert, ACTION_GROUP, ActionBadge(), OutcomeBadge(), RoleBadge(), PageHeader() (+21 more)

### Community 11 - "test_split_recovery.py"
Cohesion: 0.13
Nodes (17): split_recovery_kit(), _checksum(), combine(), decode(), _div(), encode(), _mul(), rebuild() (+9 more)

### Community 12 - "vault.py"
Cohesion: 0.19
Nodes (13): by_gemini(), by_ollama(), Classification, classify(), _pick(), _prompt(), redact(), sniff_mime() (+5 more)

### Community 13 - "mount"
Cohesion: 0.08
Nodes (27): authenticate(), load_user(), LoginRefused, User, user_from_token(), Database, lookup(), audit_verify() (+19 more)

### Community 14 - "Database"
Cohesion: 0.08
Nodes (32): create_app(), approve(), _check_approvals(), _check_dept(), _check_role(), client_ip(), create_employee(), create_type() (+24 more)

### Community 15 - "test_commercial.py"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 16 - "User"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 17 - "Settings"
Cohesion: 0.05
Nodes (52): _int(), LlmGuard, Report, sanitize(), sub(), _shingles(), strip_injection(), _transport() (+44 more)

### Community 18 - "main.py"
Cohesion: 0.12
Nodes (18): ApprovalTicket, onApiError(), AuthProvider(), CopyLinkButton(), copy(), copyText(), Ctx, Kind (+10 more)

### Community 19 - "rag.py"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_ENV, KAVACH_FEATURES, KAVACH_PUBLIC_URL (+23 more)

### Community 20 - "Proofs.tsx"
Cohesion: 0.06
Nodes (43): _accept_vaqard_names(), capture(), clean(), ClientError, register(), client_error(), scrub(), start() (+35 more)

### Community 21 - "test_commercial.py"
Cohesion: 0.11
Nodes (16): read_master_secret(), DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody, OtpResendBody (+8 more)

### Community 22 - "Audit.tsx"
Cohesion: 0.13
Nodes (25): COUNTS_FOR_PROGRESS(), json(), post(), raw(), tokenStore, LABEL, DataRequest, ExperimentResult (+17 more)

### Community 23 - "Audit.tsx"
Cohesion: 0.22
Nodes (32): icon(), esc(), btn(), contact(), ctaBand(), disclosure(), download(), faq() (+24 more)

### Community 24 - "Settings"
Cohesion: 0.08
Nodes (20): _default_key_file(), Settings, app_link(), deliver(), send(), _bind_master_key(), otp_resend(), email_for() (+12 more)

### Community 25 - "KeyRing"
Cohesion: 0.06
Nodes (15): ForgotBody, SetPasswordBody, TokenBody, AckBody, DecoyBody, WatchedAuditLog, AuditLog, _entry_hash() (+7 more)

### Community 26 - "RagSearch"
Cohesion: 0.19
Nodes (19): load_settings(), _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured() (+11 more)

### Community 27 - "org.py"
Cohesion: 0.16
Nodes (9): can_upload(), me(), ApprovalBody, Denied, open_request_count(), OrderBody, RoleBody, RolePatch (+1 more)

### Community 28 - "redis"
Cohesion: 0.16
Nodes (24): approval_problems(), now_iso(), can_open(), mount(), any_of(), approve_ticket(), apr_json(), ask_approval() (+16 more)

### Community 29 - "test_insider_alerts.py"
Cohesion: 0.17
Nodes (12): FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE, cache (+4 more)

### Community 30 - "kavach"
Cohesion: 0.17
Nodes (8): _features(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 31 - "register"
Cohesion: 0.29
Nodes (10): _now(), register(), check(), digest(), forgot(), invite(), issue(), live() (+2 more)

### Community 32 - "_serve"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 33 - "People"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 34 - "write_master_secret"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 35 - "test_access_audit.py"
Cohesion: 0.09
Nodes (21): upload_request(), delete_request(), proofs_run(), view(), Approval rules and tickets, Audit (admin), Auth, Config (+13 more)

### Community 36 - "leaktrace.py"
Cohesion: 0.14
Nodes (18): _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload(), new_code() (+10 more)

### Community 37 - "crypto.py"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (vaqard.vaquah.in), ₹0/month, Email sign-in codes, Update

### Community 38 - "crypto.py"
Cohesion: 0.07
Nodes (21): visible_clause(), by_rules(), decrypt_file(), encrypt_file(), generate_master_secret(), _hkdf(), shannon_entropy(), WrappedKey (+13 more)

### Community 39 - "org.py"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 40 - "services"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 41 - "Kavach HTTP API (v1)"
Cohesion: 0.13
Nodes (15): all_roles(), can_assign(), effective_approvals(), lockout_problem(), problems(), rank_of(), role_json(), role_row() (+7 more)

### Community 42 - "BreachKit"
Cohesion: 0.13
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 43 - "write_master_secret"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 44 - "DocLink.tsx"
Cohesion: 0.14
Nodes (13): Architecture, Company, Configuration, Deployment, Development, Features, License, Quick start (+5 more)

### Community 45 - "test_progress.py"
Cohesion: 0.20
Nodes (12): Employee, UploadRequest, UploadResult, TypeBadge(), requestState(), UploadRequests(), sourceLabel(), STEPS (+4 more)

### Community 46 - "How it works, in diagrams"
Cohesion: 0.30
Nodes (11): audit(), client(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused() (+3 more)

### Community 47 - "test_roles_permissions.py"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 48 - "ci.yml"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department(), test_lockout_after_five_failures_and_admin_reset_unlocks() (+2 more)

### Community 49 - "How it works, in diagrams"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 50 - "tasks"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 51 - "samples_gen.py"
Cohesion: 0.17
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 52 - "_company"
Cohesion: 0.19
Nodes (8): write_master_secret(), client(), test_setup_code_guards_a_public_fresh_install(), client(), client(), _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app()

### Community 53 - "audit"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 54 - "services"
Cohesion: 0.47
Nodes (8): last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection(), up()

### Community 55 - "oracle-cloud-init.yaml"
Cohesion: 0.21
Nodes (10): download(), list_documents(), retype(), _serve(), upload(), vault_proof(), visible_doc(), _doc_json() (+2 more)

### Community 56 - "db.py"
Cohesion: 0.31
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 57 - "Security note"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 58 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 59 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 60 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.27
Nodes (8): hash_password(), register(), ask(), close_requests(), employee(), erase(), export(), reject()

### Community 61 - "keygen"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 62 - "Architecture"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 63 - "on"
Cohesion: 0.19
Nodes (13): build_xlsx(), _text(), audit_export(), _company(), config(), email_upload_request(), run(), recovery_key() (+5 more)

### Community 64 - "test_leak_tracer.py"
Cohesion: 0.12
Nodes (21): outcome_of(), client(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page() (+13 more)

### Community 65 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 66 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 67 - "with"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 68 - "test_approvals.py"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 69 - "ocr.py"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 70 - "test_insider_alerts.py"
Cohesion: 0.29
Nodes (15): alerts(), _client(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once() (+7 more)

### Community 71 - ".__init__"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 72 - "on"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 73 - "Master plan"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 74 - "docker"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 75 - "pnpm-workspace.yaml"
Cohesion: 0.38
Nodes (3): EraseBody, RejectBody, RequestBody

### Community 76 - "fitz"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 77 - "io"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 79 - "password_problem"
Cohesion: 0.21
Nodes (10): issue_token(), password_problem(), change_password(), load_user_or_401(), login(), otp_verify(), session_or_code(), setup() (+2 more)

### Community 80 - "Incidents.tsx"
Cohesion: 0.23
Nodes (11): Incident, saveBlob(), exportExcel(), Incidents(), fail(), report(), saveMitigation(), submit() (+3 more)

### Community 81 - "Roles"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 82 - "TTLCache"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 83 - "GeminiQueryEmbedder"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 84 - "Change note: role-based access with a per-access audit log"
Cohesion: 0.40
Nodes (4): Article, ARTICLES, runs(), md()

### Community 86 - "startErrorReports"
Cohesion: 0.83
Nodes (4): startErrorReports(), onError(), onRejection(), report()

### Community 87 - "test_breach_kit.py"
Cohesion: 0.35
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 88 - "analytics.py"
Cohesion: 0.28
Nodes (3): Event, EventBatch, register()

### Community 90 - "Standout features for commercial Kavach (6 Dec 2026)"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

## Knowledge Gaps
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `Database` to `leaktrace.py`, `environment`, `Alerts`, `test_rag.py`, `test_split_recovery.py`, `mount`, `Settings`, `Proofs.tsx`, `test_commercial.py`, `Settings`, `KeyRing`, `RagSearch`, `org.py`, `redis`, `kavach`, `test_access_audit.py`, `leaktrace.py`, `crypto.py`, `Kavach HTTP API (v1)`, `BreachKit`, `How it works, in diagrams`, `ci.yml`, `_company`, `services`, `oracle-cloud-init.yaml`, `db.py`, `Launch checklist: everything before Kavach goes to a paying company`, `on`, `test_leak_tracer.py`, `test_insider_alerts.py`, `password_problem`, `test_breach_kit.py`, `Quota`, `RateLimiter`?**
  _High betweenness centrality (0.119) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `create_app()` (e.g. with `LoginRefused` and `User`) actually correct?**
  _`create_app()` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.1053763440860215 - nodes in this community are weakly interconnected._
- **Why does `Database` connect `mount` to `Quota`, `leaktrace.py`, `environment`, `Alerts`, `crypto.py`, `Kavach HTTP API (v1)`, `vault.py`, `Database`, `test_commercial.py`, `oracle-cloud-init.yaml`, `Settings`, `KeyRing`, `org.py`, `redis`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **Are the 22 inferred relationships involving `Database` (e.g. with `AuditLog` and `Ctx`) actually correct?**
  _`Database` has 22 INFERRED edges - model-reasoned connections that need verification._
- **Should `leaktrace.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05403348554033485 - nodes in this community are weakly interconnected._
- **Why does `mount()` connect `redis` to `Kavach HTTP API (v1)`, `mount`, `Database`, `KeyRing`, `org.py`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._