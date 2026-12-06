# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 173 files · ~108,921 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 36 file(s) not represented in the graph (top: (none) 11, .xml 10, .ico 2)

## Summary
- 1847 nodes · 4249 edges · 108 communities (90 shown, 18 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 204 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `731dfd38`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- plugin.ts
- test_rag.py
- pages.ts
- Documents.tsx
- react
- environment
- useAuth
- environment
- test_rag.py
- samples_gen.py
- web/package.json
- formatDate
- Kavach pricing research (4 Dec 2026)
- json
- Database
- vault.py
- User
- Settings
- main.py
- rag.py
- Proofs.tsx
- create_user
- crypto.py
- Audit.tsx
- package.json
- Layout.tsx
- RagSearch
- Upload.tsx
- redis
- write_master_secret
- kavach
- mount
- _serve
- People
- test_screen_protect.py
- test_access_audit.py
- access.py
- crypto.py
- vault.py
- json
- services
- Kavach HTTP API (v1)
- ocr.py
- write_master_secret
- DocLink.tsx
- test_progress.py
- How it works, in diagrams
- tasks
- ci.yml
- test_employee_upload.py
- tasks
- useToast
- watermark.py
- audit
- services
- oracle-cloud-init.yaml
- Demo runbook (finale, 5 Dec 2026)
- auth.py
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- Launch checklist: everything before Kavach goes to a paying company
- keygen
- Architecture
- on
- redis
- native.ts
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- test_approvals.py
- Architecture
- api
- _serve
- default.json
- CapacitorView.swift
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- dep
- KavachBridgeViewController
- Architecture
- on
- SceneDelegate
- Master plan
- docker
- Package.swift
- CapApp-SPM/README.md
- pnpm-workspace.yaml
- vaqard-desktop
- test_roles_permissions.py
- router.ts
- format.ts
- services
- keygen
- test_approvals.py
- content.ts
- audit_export.py
- Roles
- People
- fastapi_testclient

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 154 edges
2. `useAuth()` - 58 edges
3. `Database` - 56 edges
4. `Settings` - 48 edges
5. `react` - 41 edges
6. `lucide-react` - 34 edges
7. `write_master_secret()` - 33 edges
8. `mount()` - 32 edges
9. `useToast()` - 30 edges
10. `User` - 29 edges

## Surprising Connections (you probably didn't know these)
- `What we changed` --references--> `visible_clause()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `What we changed` --references--> `visible_doc()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (108 total, 18 thin omitted)

### Community 0 - "plugin.ts"
Cohesion: 0.10
Nodes (24): vite@^8.4.1, SITE_JS, rupees(), CSS_PATH, current(), ESC, JS_PATH, JSON_LD (+16 more)

### Community 1 - "test_rag.py"
Cohesion: 0.09
Nodes (26): create_app(), approve(), audit_verify(), change_password(), create_type(), dashboard(), _decide(), lifespan() (+18 more)

### Community 2 - "pages.ts"
Cohesion: 0.22
Nodes (33): featureBySlug(), icon(), esc(), btn(), ctaBand(), disclosure(), download(), faq() (+25 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.12
Nodes (26): AccessEntry, AUDIT_ACTIONS, auditOutcome(), AuditPage, ACTION_GROUP, ActionBadge(), OutcomeBadge(), RoleBadge() (+18 more)

### Community 4 - "react"
Cohesion: 0.05
Nodes (44): name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, name (+36 more)

### Community 5 - "environment"
Cohesion: 0.08
Nodes (26): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+18 more)

### Community 6 - "useAuth"
Cohesion: 0.13
Nodes (23): docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes(), test_live_proofs_all_pass() (+15 more)

### Community 7 - "environment"
Cohesion: 0.11
Nodes (26): authenticate(), load_user(), User, user_from_token(), Database, _bind_master_key(), can_upload(), current_user() (+18 more)

### Community 8 - "test_rag.py"
Cohesion: 0.06
Nodes (48): _int(), LlmGuard, Report, sanitize(), sub(), _shingles(), strip_injection(), _transport() (+40 more)

### Community 9 - "samples_gen.py"
Cohesion: 0.22
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 10 - "web/package.json"
Cohesion: 0.11
Nodes (30): api, KDocument, SearchMode, SearchStatus, ScanBadge(), TypeBadge(), DocumentViewer(), download() (+22 more)

### Community 11 - "formatDate"
Cohesion: 0.15
Nodes (17): ApprovalTicket, Employee, UploadRequest, UploadResult, requestState(), UploadRequests(), formatDate(), actionLabel() (+9 more)

### Community 12 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (40): Account, ApiError, AppConfig, APPROVABLE, AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS() (+32 more)

### Community 13 - "json"
Cohesion: 0.11
Nodes (25): App(), PAGES, useAuth(), ScreenTip(), AccountMenu(), ANCHOR, GuideButton(), initials() (+17 more)

### Community 14 - "Database"
Cohesion: 0.09
Nodes (16): AuditLog, can_open(), decrypt_file(), encrypt_file(), generate_master_secret(), _hkdf(), KeyRing, shannon_entropy() (+8 more)

### Community 15 - "vault.py"
Cohesion: 0.09
Nodes (18): _entry_hash(), by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt() (+10 more)

### Community 16 - "User"
Cohesion: 0.09
Nodes (19): read_master_secret(), CaptureEventBody, DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody (+11 more)

### Community 17 - "Settings"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 18 - "main.py"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 19 - "rag.py"
Cohesion: 0.06
Nodes (61): Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, tierOf(), Article, ARTICLES (+53 more)

### Community 20 - "Proofs.tsx"
Cohesion: 0.12
Nodes (12): _default_key_file(), Settings, device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend() (+4 more)

### Community 21 - "create_user"
Cohesion: 0.20
Nodes (15): effective_approvals(), password_problem(), _check_approvals(), _check_dept(), _check_role(), create_employee(), create_user(), _employee_exists() (+7 more)

### Community 22 - "crypto.py"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 23 - "Audit.tsx"
Cohesion: 0.19
Nodes (19): load_settings(), _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured() (+11 more)

### Community 24 - "package.json"
Cohesion: 0.13
Nodes (9): visible_clause(), search(), chunks(), _snippet(), safe_snippet(), search(), to_fts_query(), test_fts_query_is_safe() (+1 more)

### Community 25 - "Layout.tsx"
Cohesion: 0.21
Nodes (8): _features(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 26 - "RagSearch"
Cohesion: 0.06
Nodes (9): _float(), GeminiQueryEmbedder, _int(), _key(), LoadMeter, mask(), RagConfig, RagSearch (+1 more)

### Community 27 - "Upload.tsx"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 28 - "redis"
Cohesion: 0.09
Nodes (30): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, react-dom@^19.3.1 (+22 more)

### Community 29 - "write_master_secret"
Cohesion: 0.20
Nodes (6): write_master_secret(), client(), test_setup_code_guards_a_public_fresh_install(), client(), client(), client()

### Community 30 - "kavach"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 31 - "mount"
Cohesion: 0.19
Nodes (19): now_iso(), mount(), any_of(), approve_ticket(), apr_json(), ask_approval(), cancel_request(), create_request() (+11 more)

### Community 32 - "_serve"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 33 - "People"
Cohesion: 0.15
Nodes (7): MainActivity, Build locally, Identity (rename here), Native apps and screenshot protection, Screenshot protection by platform, Server side (`KAVACH_FEATURES=screen_protect`), Test on real devices before a release

### Community 34 - "test_screen_protect.py"
Cohesion: 0.11
Nodes (18): allow_event(), client_platform(), event_detail(), capture_event(), main(), client(), first_doc(), last() (+10 more)

### Community 35 - "test_access_audit.py"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 36 - "access.py"
Cohesion: 0.17
Nodes (14): all_roles(), approval_problems(), can_assign(), lockout_problem(), problems(), rank_of(), role_json(), role_row() (+6 more)

### Community 37 - "crypto.py"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 38 - "vault.py"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 39 - "json"
Cohesion: 0.23
Nodes (6): hash_password(), summary(), _insert_role(), seed_config(), seed_people(), test_upgrade_keeps_what_older_roles_could_do()

### Community 40 - "services"
Cohesion: 0.30
Nodes (11): audit(), client(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused() (+3 more)

### Community 42 - "ocr.py"
Cohesion: 0.29
Nodes (8): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available()

### Community 43 - "write_master_secret"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 45 - "test_progress.py"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department(), test_lockout_after_five_failures_and_admin_reset_unlocks() (+2 more)

### Community 46 - "How it works, in diagrams"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 47 - "tasks"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 48 - "ci.yml"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 49 - "test_employee_upload.py"
Cohesion: 0.51
Nodes (8): ask(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload(), upload()

### Community 50 - "tasks"
Cohesion: 0.31
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 51 - "useToast"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 52 - "watermark.py"
Cohesion: 0.26
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 53 - "audit"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 54 - "services"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 55 - "oracle-cloud-init.yaml"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 56 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.25
Nodes (3): CapacitorApp, .body, CapacitorView

### Community 57 - "auth.py"
Cohesion: 0.07
Nodes (11): issue_token(), LoginRefused, upload(), ApprovalBody, Denied, open_request(), OrderBody, RoleBody (+3 more)

### Community 58 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.54
Nodes (6): export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 60 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 61 - "keygen"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 62 - "Architecture"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 63 - "on"
Cohesion: 0.09
Nodes (21): audit_export(), delete_request(), proofs_run(), view(), Approval rules and tickets, Audit (admin), Auth, Config (+13 more)

### Community 64 - "redis"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 65 - "native.ts"
Cohesion: 0.11
Nodes (27): StackedLogo(), Shield, SHIELD_TEXT, startNativeCaptureAudit(), useScreenGuard(), initNative(), isNativeApp(), nativePlatform() (+19 more)

### Community 66 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 67 - "with"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 68 - "test_approvals.py"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 69 - "Architecture"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 70 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 71 - "_serve"
Cohesion: 0.11
Nodes (21): get_mode(), refusal(), set_mode(), viewing_allowed(), _company(), config(), download(), login() (+13 more)

### Community 72 - "default.json"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 73 - "CapacitorView.swift"
Cohesion: 0.47
Nodes (3): Capacitor, SwiftUI, UIKit

### Community 74 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 75 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes, Update

### Community 76 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 77 - "dep"
Cohesion: 0.25
Nodes (6): client_ip(), feature(), guardrails(), ip_limit(), dep(), require()

### Community 79 - "Architecture"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 80 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 82 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 83 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 97 - "test_roles_permissions.py"
Cohesion: 0.26
Nodes (9): client(), last(), person(), _settings(), test_company_cannot_lock_itself_out(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited() (+1 more)

### Community 98 - "router.ts"
Cohesion: 0.23
Nodes (11): vitest@^5.1.2, AuditOutcome, CopyLinkButton(), copy(), copyText(), docIdFromHash(), docLink(), parseHash() (+3 more)

### Community 99 - "format.ts"
Cohesion: 0.18
Nodes (13): asList(), AuditVerify, qs(), Fact, useChainCheck(), useProtectionFacts(), filenameParts(), formatTime() (+5 more)

### Community 100 - "services"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 101 - "keygen"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 102 - "test_approvals.py"
Cohesion: 0.47
Nodes (8): last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection(), up()

### Community 103 - "content.ts"
Cohesion: 0.24
Nodes (8): FAQ, Feature, FEATURES, PRICING, SITE, cache, IconName, ICONS

### Community 104 - "audit_export.py"
Cohesion: 0.28
Nodes (3): build_xlsx(), outcome_of(), _text()

### Community 105 - "Roles"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 106 - "People"
Cohesion: 0.33
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 107 - "fastapi_testclient"
Cohesion: 0.47
Nodes (3): _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app()

## Knowledge Gaps
- **3 isolated node(s):** `.isCaptured`, `PackageDescription`, `vaqard-desktop`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 684 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `test_rag.py` to `useAuth`, `environment`, `test_rag.py`, `Database`, `vault.py`, `User`, `Proofs.tsx`, `create_user`, `Audit.tsx`, `package.json`, `Layout.tsx`, `RagSearch`, `write_master_secret`, `mount`, `test_screen_protect.py`, `access.py`, `json`, `services`, `ocr.py`, `test_progress.py`, `test_employee_upload.py`, `tasks`, `auth.py`, `Kavach vs Invaq: production gap review (4 Dec 2026)`, `on`, `_serve`, `dep`, `test_roles_permissions.py`, `test_approvals.py`, `audit_export.py`, `fastapi_testclient`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `create_app()` (e.g. with `.record()` and `LoginRefused`) actually correct?**
  _`create_app()` has 7 INFERRED edges - model-reasoned connections that need verification._
- **What connects `.isCaptured`, `PackageDescription`, `vaqard-desktop` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `plugin.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.0957983193277311 - nodes in this community are weakly interconnected._
- **Why does `react` connect `web/package.json` to `native.ts`, `router.ts`, `format.ts`, `Documents.tsx`, `content.ts`, `formatDate`, `Kavach pricing research (4 Dec 2026)`, `json`, `rag.py`, `redis`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **Are the 35 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 35 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_rag.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08571428571428572 - nodes in this community are weakly interconnected._