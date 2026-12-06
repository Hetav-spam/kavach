# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 149 files · ~113,253 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1772 nodes · 4405 edges · 85 communities (79 shown, 6 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 217 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `eca6c651`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- leaktrace.py
- Layout.tsx
- Documents.tsx
- react
- environment
- PageHeader
- environment
- test_rag.py
- RagSearch
- web/package.json
- Proofs.tsx
- Kavach pricing research (4 Dec 2026)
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
- AuditLog
- visible_clause
- RagSearch
- test_audit_export.py
- redis
- test_insider_alerts.py
- kavach
- kavach
- _serve
- People
- write_master_secret
- test_access_audit.py
- auth.tsx
- crypto.py
- vault.py
- org.py
- services
- Kavach HTTP API (v1)
- test_leak_tracer.py
- write_master_secret
- DocLink.tsx
- test_progress.py
- How it works, in diagrams
- test_roles_permissions.py
- ci.yml
- How it works, in diagrams
- tasks
- react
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
- api
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- test_approvals.py
- ocr.py
- Architecture
- .__init__
- on
- Master plan
- docker
- pnpm-workspace.yaml
- fitz
- io
- Layout.tsx
- .search
- test_approvals.py
- Roles
- TTLCache
- GeminiQueryEmbedder
- Change note: role-based access with a per-access audit log

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 163 edges
2. `Database` - 65 edges
3. `useAuth()` - 56 edges
4. `Settings` - 54 edges
5. `react` - 42 edges
6. `write_master_secret()` - 39 edges
7. `lucide-react` - 37 edges
8. `useToast()` - 34 edges
9. `mount()` - 32 edges
10. `PageHeader()` - 31 edges

## Surprising Connections (you probably didn't know these)
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Documents` --references--> `view()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Audit (admin)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (85 total, 6 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.07
Nodes (67): Article, ARTICLES, runs(), SITE_JS, FAQ, Feature, featureBySlug(), FEATURES (+59 more)

### Community 1 - "leaktrace.py"
Cohesion: 0.13
Nodes (18): _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload(), new_code() (+10 more)

### Community 2 - "Layout.tsx"
Cohesion: 0.06
Nodes (48): _int(), LlmGuard, Report, sanitize(), sub(), _shingles(), strip_injection(), _transport() (+40 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.06
Nodes (44): create_app(), approve(), audit_verify(), _check_approvals(), _check_dept(), _check_role(), client_ip(), _company() (+36 more)

### Community 4 - "react"
Cohesion: 0.07
Nodes (46): Milestone, Progress, PROGRESS_EVENT, ProgressTask, tierOf(), findAnchor(), Place, place() (+38 more)

### Community 5 - "environment"
Cohesion: 0.07
Nodes (31): APPROVABLE, AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest, DemoLogin, errorMessage() (+23 more)

### Community 6 - "PageHeader"
Cohesion: 0.12
Nodes (23): ApprovalTicket, Employee, UploadRequest, PageHeader(), requestState(), UploadRequests(), formatDate(), scopeLabel (+15 more)

### Community 7 - "environment"
Cohesion: 0.12
Nodes (29): api, asList(), KDocument, qs(), ACTION_GROUP, ScanBadge(), TypeBadge(), DocumentViewer() (+21 more)

### Community 8 - "test_rag.py"
Cohesion: 0.10
Nodes (27): ApiError, App(), PAGES, OtpPending, useAuth(), InstallApp(), InstallPrompt, ios() (+19 more)

### Community 10 - "web/package.json"
Cohesion: 0.05
Nodes (13): AckBody, Alerts, DecoyBody, _env_int(), _iso(), _now(), routes(), Rules (+5 more)

### Community 11 - "Proofs.tsx"
Cohesion: 0.12
Nodes (16): _checksum(), combine(), decode(), _div(), encode(), _mul(), rebuild(), ShareError (+8 more)

### Community 12 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+26 more)

### Community 13 - "mount"
Cohesion: 0.06
Nodes (47): all_roles(), approval_problems(), can_assign(), effective_approvals(), lockout_problem(), problems(), rank_of(), role_json() (+39 more)

### Community 14 - "Database"
Cohesion: 0.14
Nodes (18): Database, lookup(), _all_passed(), compute(), _count(), _first(), health_for(), _longest_run() (+10 more)

### Community 15 - "test_commercial.py"
Cohesion: 0.13
Nodes (24): my_access(), docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes() (+16 more)

### Community 16 - "User"
Cohesion: 0.12
Nodes (16): by_rules(), decrypt_file(), generate_master_secret(), _hkdf(), KeyRing, shannon_entropy(), WrappedKey, _result() (+8 more)

### Community 17 - "Settings"
Cohesion: 0.15
Nodes (13): otp_resend(), email_for(), test_email(), device_trusted(), _digest(), _mail_code(), mask_email(), _now() (+5 more)

### Community 18 - "main.py"
Cohesion: 0.10
Nodes (16): DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody, OtpResendBody, PasswordBody (+8 more)

### Community 19 - "rag.py"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 20 - "Proofs.tsx"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 21 - "test_commercial.py"
Cohesion: 0.12
Nodes (15): authenticate(), can_open(), hash_password(), issue_token(), load_user(), LoginRefused, password_problem(), User (+7 more)

### Community 22 - "Audit.tsx"
Cohesion: 0.12
Nodes (21): AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, AuditVerify, Incident, OutcomeBadge(), saveBlob() (+13 more)

### Community 23 - "Audit.tsx"
Cohesion: 0.08
Nodes (26): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+18 more)

### Community 24 - "AuditLog"
Cohesion: 0.19
Nodes (4): WatchedAuditLog, AuditLog, _entry_hash(), load_samples()

### Community 25 - "visible_clause"
Cohesion: 0.12
Nodes (19): visible_clause(), audit_export(), delete_request(), download(), list_documents(), retype(), search(), _serve() (+11 more)

### Community 26 - "RagSearch"
Cohesion: 0.19
Nodes (19): load_settings(), _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured() (+11 more)

### Community 27 - "test_audit_export.py"
Cohesion: 0.19
Nodes (9): build_xlsx(), outcome_of(), _text(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited() (+1 more)

### Community 28 - "redis"
Cohesion: 0.15
Nodes (4): _key(), _snippet(), safe_snippet(), test_snippet_escapes_html()

### Community 29 - "test_insider_alerts.py"
Cohesion: 0.12
Nodes (33): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+25 more)

### Community 30 - "kavach"
Cohesion: 0.14
Nodes (23): ProofRun, BrandCard(), Fact, useChainCheck(), useProtectionFacts(), focusGuideButton(), ArticleBody(), GuideDrawer() (+15 more)

### Community 31 - "kavach"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 32 - "_serve"
Cohesion: 0.07
Nodes (22): _default_key_file(), _features(), Settings, read_master_secret(), write_master_secret(), crypto_shred(), client(), client() (+14 more)

### Community 33 - "People"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 34 - "write_master_secret"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 36 - "auth.tsx"
Cohesion: 0.13
Nodes (17): AppConfig, onApiError(), SignIn, tokenStore, User, AuthProvider(), AuthState, Ctx (+9 more)

### Community 37 - "crypto.py"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 38 - "vault.py"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 39 - "org.py"
Cohesion: 0.12
Nodes (10): can_upload(), me(), ApprovalBody, Denied, open_request_count(), OrderBody, RoleBody, RolePatch (+2 more)

### Community 40 - "services"
Cohesion: 0.13
Nodes (16): by_gemini(), by_ollama(), Classification, classify(), _pick(), _prompt(), encrypt_file(), redact() (+8 more)

### Community 41 - "Kavach HTTP API (v1)"
Cohesion: 0.30
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 42 - "test_leak_tracer.py"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 43 - "write_master_secret"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 44 - "DocLink.tsx"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 45 - "test_progress.py"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 46 - "How it works, in diagrams"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department(), test_lockout_after_five_failures_and_admin_reset_unlocks() (+2 more)

### Community 47 - "test_roles_permissions.py"
Cohesion: 0.23
Nodes (9): client(), last(), person(), _settings(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited(), test_scope_rules_and_no_self_escalation() (+1 more)

### Community 48 - "ci.yml"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 49 - "How it works, in diagrams"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 50 - "tasks"
Cohesion: 0.31
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 51 - "react"
Cohesion: 0.14
Nodes (19): AccessEntry, Account, Decoy, DocTypeDef, InsiderAlert, ActionBadge(), RoleBadge(), SkeletonRows() (+11 more)

### Community 52 - "_company"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 53 - "audit"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 54 - "services"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 55 - "oracle-cloud-init.yaml"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 56 - "db.py"
Cohesion: 0.19
Nodes (4): _bind_master_key(), _insert_role(), seed_config(), seed_people()

### Community 57 - "Security note"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 58 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 59 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 60 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 61 - "keygen"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 62 - "Architecture"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 63 - "on"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 64 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 65 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 66 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 67 - "with"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes, Update

### Community 68 - "test_approvals.py"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 69 - "ocr.py"
Cohesion: 0.29
Nodes (8): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available()

### Community 70 - "Architecture"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 71 - ".__init__"
Cohesion: 0.19
Nodes (4): _float(), _int(), LoadMeter, RagConfig

### Community 72 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 73 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 74 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 76 - "fitz"
Cohesion: 0.27
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 77 - "io"
Cohesion: 0.26
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 78 - "Layout.tsx"
Cohesion: 0.27
Nodes (10): AccountMenu(), ANCHOR, GuideButton(), initials(), phoneTabs(), QuickSearch(), roleLine(), Shell() (+2 more)

### Community 80 - "test_approvals.py"
Cohesion: 0.47
Nodes (8): last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection(), up()

### Community 81 - "Roles"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 84 - "Change note: role-based access with a per-access audit log"
Cohesion: 0.40
Nodes (4): Change note: role-based access with a per-access audit log, Show it live (about 3 minutes), Tests that prove it, The change we were given

## Knowledge Gaps
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `Documents.tsx` to `leaktrace.py`, `Layout.tsx`, `RagSearch`, `web/package.json`, `Proofs.tsx`, `mount`, `Database`, `test_commercial.py`, `User`, `Settings`, `main.py`, `test_commercial.py`, `AuditLog`, `visible_clause`, `RagSearch`, `test_audit_export.py`, `test_insider_alerts.py`, `_serve`, `org.py`, `Kavach HTTP API (v1)`, `test_leak_tracer.py`, `How it works, in diagrams`, `test_roles_permissions.py`, `tasks`, `db.py`, `ocr.py`, `test_approvals.py`?**
  _High betweenness centrality (0.090) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `create_app()` (e.g. with `LoginRefused` and `User`) actually correct?**
  _`create_app()` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07106293285155074 - nodes in this community are weakly interconnected._
- **Why does `Database` connect `Database` to `_serve`, `leaktrace.py`, `Documents.tsx`, `org.py`, `.__init__`, `services`, `web/package.json`, `mount`, `User`, `Settings`, `main.py`, `test_commercial.py`, `AuditLog`, `visible_clause`, `db.py`, `redis`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Are the 39 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 39 INFERRED edges - model-reasoned connections that need verification._
- **Should `leaktrace.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13105413105413105 - nodes in this community are weakly interconnected._
- **Why does `RagSearch` connect `RagSearch` to `Layout.tsx`, `Documents.tsx`, `.__init__`, `.search`, `main.py`, `redis`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._