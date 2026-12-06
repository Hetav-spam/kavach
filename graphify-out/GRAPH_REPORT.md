# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 154 files · ~111,292 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1779 nodes · 4466 edges · 87 communities (84 shown, 3 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 231 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `38eab73d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- test_rag.py
- Layout.tsx
- Documents.tsx
- react
- environment
- formatDate
- environment
- test_employee_upload.py
- test_proofs.py
- web/package.json
- InstallApp.tsx
- Kavach pricing research (4 Dec 2026)
- Database
- Database
- test_commercial.py
- User
- Settings
- auth.tsx
- rag.py
- Proofs.tsx
- test_commercial.py
- crypto.py
- Audit.tsx
- package.json
- rag.py
- RagSearch
- User
- now_iso
- site.test.ts
- kavach
- mailer.py
- _serve
- People
- write_master_secret
- test_access_audit.py
- register
- crypto.py
- proofs.py
- steps
- services
- access.py
- test_roles_permissions.py
- write_master_secret
- DocLink.tsx
- Upload.tsx
- How it works, in diagrams
- tasks
- ci.yml
- How it works, in diagrams
- tasks
- json
- write_master_secret
- audit
- test_approvals.py
- _serve
- Demo runbook (finale, 5 Dec 2026)
- Security note
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- register
- keygen
- Architecture
- _company
- test_audit_export.py
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- test_approvals.py
- Architecture
- account_links.py
- startTracking
- Kavach vs Invaq: production gap review (4 Dec 2026)
- with
- Roles
- dsr.py
- Architecture
- on
- load_demo.py
- password_problem
- icons.ts
- services
- Master plan
- docker
- articles.ts
- pnpm-workspace.yaml
- startErrorReports

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 159 edges
2. `Database` - 61 edges
3. `useAuth()` - 58 edges
4. `Settings` - 56 edges
5. `User` - 47 edges
6. `now_iso()` - 44 edges
7. `react` - 44 edges
8. `lucide-react` - 37 edges
9. `useToast()` - 34 edges
10. `write_master_secret()` - 33 edges

## Surprising Connections (you probably didn't know these)
- `Upload requests` --references--> `upload_request()`  [INFERRED]
  docs/API.md → apps/api/kavach/mailer.py
- `Commercial features (ported from Invaq, 6 Dec 2026; `apps/api/kavach/ops.py`)` --references--> `scrub()`  [INFERRED]
  docs/API.md → apps/api/kavach/errors.py
- `What we changed` --references--> `visible_clause()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `What we changed` --references--> `visible_doc()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (87 total, 3 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.15
Nodes (14): SITE_JS, FEATURES, CSS_PATH, current(), ESC, JS_PATH, JSON_LD, megaMenu() (+6 more)

### Community 1 - "test_rag.py"
Cohesion: 0.06
Nodes (41): health(), my_access(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf() (+33 more)

### Community 2 - "Layout.tsx"
Cohesion: 0.08
Nodes (46): tierOf(), findAnchor(), focusGuideButton(), Place, place(), ScreenTip(), done(), Tour() (+38 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.08
Nodes (33): ApiError, App(), PAGES, OtpPending, useAuth(), MyDataCard(), saveBlob(), ShieldIcon() (+25 more)

### Community 4 - "react"
Cohesion: 0.10
Nodes (33): api, AuditVerify, KDocument, ScanBadge(), TypeBadge(), BrandCard(), Fact, useChainCheck() (+25 more)

### Community 5 - "environment"
Cohesion: 0.06
Nodes (10): chunks(), _float(), GeminiQueryEmbedder, _int(), _key(), LoadMeter, mask(), RagConfig (+2 more)

### Community 6 - "formatDate"
Cohesion: 0.13
Nodes (25): Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, Celebration(), Ctx, ProgressCtx (+17 more)

### Community 7 - "environment"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, devDependencies, @types/node@^22.20.7, @types/react@^19.3.3 (+26 more)

### Community 8 - "test_employee_upload.py"
Cohesion: 0.51
Nodes (8): ask(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload(), upload()

### Community 9 - "test_proofs.py"
Cohesion: 0.06
Nodes (36): AccessEntry, APPROVABLE, asList(), AUDIT_ACTIONS, AuditEntry, AuditOutcome, AuditPage, Checkpoint (+28 more)

### Community 10 - "web/package.json"
Cohesion: 0.19
Nodes (18): auditOutcome(), ACTION_GROUP, ActionBadge(), OutcomeBadge(), RoleBadge(), PageHeader(), SkeletonRows(), useDelayed() (+10 more)

### Community 11 - "InstallApp.tsx"
Cohesion: 0.60
Nodes (4): InstallApp(), InstallPrompt, ios(), standalone()

### Community 12 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (18): AuditLog, _entry_hash(), encrypt_file(), generate_master_secret(), _hkdf(), KeyRing, WrappedKey, sniff_mime() (+10 more)

### Community 13 - "Database"
Cohesion: 0.14
Nodes (18): Database, open_request(), _all_passed(), compute(), _count(), _first(), health_for(), _longest_run() (+10 more)

### Community 14 - "Database"
Cohesion: 0.07
Nodes (39): create_app(), approve(), audit_verify(), can_upload(), _check_approvals(), _check_dept(), _check_role(), client_ip() (+31 more)

### Community 15 - "test_commercial.py"
Cohesion: 0.08
Nodes (24): 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting, 3.3 Payments and app stores, 3.4 Other fixed costs (per month, ex-GST) (+16 more)

### Community 16 - "User"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 17 - "Settings"
Cohesion: 0.06
Nodes (50): _int(), LlmGuard, Report, sanitize(), sub(), _shingles(), strip_injection(), _transport() (+42 more)

### Community 18 - "auth.tsx"
Cohesion: 0.12
Nodes (18): AppConfig, ApprovalTicket, onApiError(), SignIn, User, AuthProvider(), AuthState, Ctx (+10 more)

### Community 19 - "rag.py"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_ENV, KAVACH_FEATURES, KAVACH_PUBLIC_URL (+23 more)

### Community 20 - "Proofs.tsx"
Cohesion: 0.05
Nodes (44): _accept_vaqard_names(), capture(), clean(), ClientError, register(), client_error(), scrub(), start() (+36 more)

### Community 21 - "test_commercial.py"
Cohesion: 0.10
Nodes (16): DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody, OtpResendBody, PasswordBody (+8 more)

### Community 22 - "crypto.py"
Cohesion: 0.09
Nodes (33): Account, post(), tokenStore, LABEL, ForgotPassword(), HELP_EVENT, HelpDialog(), KINDS (+25 more)

### Community 23 - "Audit.tsx"
Cohesion: 0.22
Nodes (32): icon(), esc(), btn(), contact(), ctaBand(), disclosure(), download(), faq() (+24 more)

### Community 24 - "package.json"
Cohesion: 0.14
Nodes (14): _bind_master_key(), login(), session_or_code(), test_email(), device_trusted(), _digest(), _mail_code(), mask_email() (+6 more)

### Community 25 - "rag.py"
Cohesion: 0.07
Nodes (6): Ctx, register_all(), Quota, Lead, register(), Ticket

### Community 26 - "RagSearch"
Cohesion: 0.23
Nodes (16): _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_every_type_is_watermarked_on_view_and_download_even_with_the_flag_off(), test_fresh_install_without_a_proper_setup_code_is_locked() (+8 more)

### Community 27 - "User"
Cohesion: 0.07
Nodes (18): Event, EventBatch, register(), authenticate(), can_open(), issue_token(), load_user(), LoginRefused (+10 more)

### Community 28 - "now_iso"
Cohesion: 0.19
Nodes (19): now_iso(), mount(), any_of(), approve_ticket(), apr_json(), ask_approval(), cancel_request(), create_request() (+11 more)

### Community 29 - "site.test.ts"
Cohesion: 0.14
Nodes (14): FAQ, Feature, featureBySlug(), PRICING, rupees(), SITE, IconName, fileFor() (+6 more)

### Community 30 - "kavach"
Cohesion: 0.13
Nodes (14): _default_key_file(), _features(), load_settings(), Settings, crypto_shred(), test_email_codes_turn_on_when_mail_is_configured(), test_legacy_watermark_flag_is_still_accepted(), client() (+6 more)

### Community 31 - "mailer.py"
Cohesion: 0.12
Nodes (14): register(), check(), digest(), forgot(), invite(), issue(), live(), mail_reset() (+6 more)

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
Cohesion: 0.07
Nodes (25): build_xlsx(), outcome_of(), _text(), audit_export(), delete_request(), proofs_run(), view(), Approval rules and tickets (+17 more)

### Community 37 - "crypto.py"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (vaqard.vaquah.in), ₹0/month, Email sign-in codes, Update

### Community 38 - "proofs.py"
Cohesion: 0.13
Nodes (21): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), decrypt_file() (+13 more)

### Community 39 - "steps"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 40 - "services"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 41 - "access.py"
Cohesion: 0.19
Nodes (13): all_roles(), approval_problems(), can_assign(), lockout_problem(), problems(), rank_of(), role_json(), role_row() (+5 more)

### Community 42 - "test_roles_permissions.py"
Cohesion: 0.20
Nodes (10): test_audit_coverage_and_integrity(), client(), last(), person(), _settings(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited() (+2 more)

### Community 43 - "write_master_secret"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 44 - "DocLink.tsx"
Cohesion: 0.14
Nodes (13): Architecture, Company, Configuration, Deployment, Development, Features, License, Quick start (+5 more)

### Community 45 - "Upload.tsx"
Cohesion: 0.21
Nodes (10): Employee, UploadRequest, UploadResult, requestState(), UploadRequests(), STEPS, Upload(), UploadForm() (+2 more)

### Community 46 - "How it works, in diagrams"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 47 - "tasks"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 48 - "ci.yml"
Cohesion: 0.27
Nodes (11): client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department() (+3 more)

### Community 49 - "How it works, in diagrams"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 50 - "tasks"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 51 - "json"
Cohesion: 0.23
Nodes (8): effective_approvals(), upgrade(), hash_password(), summary(), _insert_role(), seed_config(), seed_people(), test_company_cannot_lock_itself_out()

### Community 52 - "write_master_secret"
Cohesion: 0.19
Nodes (8): read_master_secret(), write_master_secret(), client(), test_setup_code_guards_a_public_fresh_install(), client(), _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app()

### Community 53 - "audit"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 54 - "test_approvals.py"
Cohesion: 0.35
Nodes (9): client(), last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection() (+1 more)

### Community 55 - "_serve"
Cohesion: 0.29
Nodes (10): list_documents(), retype(), search(), _serve(), throttle(), upload(), vault_proof(), visible_doc() (+2 more)

### Community 56 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.27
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

### Community 60 - "register"
Cohesion: 0.29
Nodes (7): register(), ask(), close_requests(), employee(), erase(), export(), reject()

### Community 61 - "keygen"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 62 - "Architecture"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 63 - "_company"
Cohesion: 0.20
Nodes (11): _company(), config(), email_upload_request(), run(), otp_resend(), email_for(), recovery_key(), recovery_key_confirm() (+3 more)

### Community 64 - "test_audit_export.py"
Cohesion: 0.38
Nodes (7): client(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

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

### Community 69 - "Architecture"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 70 - "account_links.py"
Cohesion: 0.31
Nodes (4): ForgotBody, _now(), SetPasswordBody, TokenBody

### Community 71 - "startTracking"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 72 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 73 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 74 - "Roles"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 75 - "dsr.py"
Cohesion: 0.32
Nodes (3): EraseBody, RejectBody, RequestBody

### Community 76 - "Architecture"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 77 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 79 - "password_problem"
Cohesion: 0.40
Nodes (5): password_problem(), change_password(), load_user_or_401(), otp_verify(), setup()

### Community 80 - "icons.ts"
Cohesion: 0.40
Nodes (4): react-dom@^19.3.1, cache, ICONS, react-dom

### Community 81 - "services"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 82 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 83 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 84 - "articles.ts"
Cohesion: 0.40
Nodes (4): Article, ARTICLES, runs(), md()

### Community 86 - "startErrorReports"
Cohesion: 0.83
Nodes (4): startErrorReports(), onError(), onRejection(), report()

## Knowledge Gaps
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `Database` to `test_rag.py`, `environment`, `test_employee_upload.py`, `Kavach pricing research (4 Dec 2026)`, `Database`, `Settings`, `Proofs.tsx`, `test_commercial.py`, `package.json`, `rag.py`, `RagSearch`, `User`, `now_iso`, `kavach`, `mailer.py`, `test_access_audit.py`, `proofs.py`, `access.py`, `test_roles_permissions.py`, `How it works, in diagrams`, `ci.yml`, `json`, `write_master_secret`, `test_approvals.py`, `_serve`, `Demo runbook (finale, 5 Dec 2026)`, `_company`, `test_audit_export.py`, `password_problem`?**
  _High betweenness centrality (0.084) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `create_app()` (e.g. with `.record()` and `LoginRefused`) actually correct?**
  _`create_app()` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_rag.py` be split into smaller, more focused modules?**
  _Cohesion score 0.060153776571687016 - nodes in this community are weakly interconnected._
- **Why does `User` connect `User` to `register`, `environment`, `account_links.py`, `proofs.py`, `dsr.py`, `Database`, `Database`, `now_iso`, `Proofs.tsx`, `test_commercial.py`, `_serve`, `package.json`, `rag.py`, `register`, `mailer.py`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 37 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 37 INFERRED edges - model-reasoned connections that need verification._
- **Should `Layout.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.07764876632801161 - nodes in this community are weakly interconnected._
- **Why does `Settings` connect `kavach` to `test_rag.py`, `test_employee_upload.py`, `Kavach pricing research (4 Dec 2026)`, `Database`, `Settings`, `Proofs.tsx`, `test_commercial.py`, `package.json`, `rag.py`, `RagSearch`, `mailer.py`, `proofs.py`, `test_roles_permissions.py`, `How it works, in diagrams`, `ci.yml`, `write_master_secret`, `test_approvals.py`, `Demo runbook (finale, 5 Dec 2026)`, `test_audit_export.py`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._