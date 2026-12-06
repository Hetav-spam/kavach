# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 145 files · ~95,577 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1564 nodes · 3834 edges · 86 communities (81 shown, 5 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 211 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8cda4190`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- test_audit_export.py
- Progress.tsx
- App.tsx
- Documents.tsx
- RagSearch
- vault.py
- web/package.json
- test_proofs.py
- api.ts
- Audit.tsx
- react
- crypto.py
- Database
- create_app
- Kavach pricing research (4 Dec 2026)
- analyze
- test_rag.py
- auth.tsx
- environment
- test_ops.py
- main.py
- Insights.tsx
- mailer.py
- Settings
- rag.py
- Proofs.tsx
- experiments.py
- User
- errors.py
- config.py
- now_iso
- package.json
- compilerOptions
- llm_guard.py
- visible_doc
- support.py
- sales.py
- classify.py
- caddy
- Deploy the public install (kavach.vaquah.in), ₹0/month
- ops.py
- LlmGuard
- updates
- README.md
- write_master_secret
- test_access_audit.py
- CLAUDE.md
- test_accounts.py
- kavach
- steps
- account_links.py
- Kavach HTTP API (v1)
- scripts
- test_employee_upload.py
- password_problem
- test_progress.py
- ci.yml
- How it works, in diagrams
- tasks
- dsr.py
- Demo runbook (finale, 5 Dec 2026)
- Security note
- session_or_code
- load_demo.py
- audit
- People
- keygen
- Launch checklist: everything before Kavach goes to a paying company
- api
- GeminiQueryEmbedder
- startTracking
- Kavach vs Invaq: production gap review (4 Dec 2026)
- with
- fake_gemini
- test_upstash_gets_hashed_key_and_masked_value
- Architecture
- on
- feature
- startErrorReports
- Upload
- services
- Master plan
- docker
- _root_file
- pnpm-workspace.yaml

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 130 edges
2. `Database` - 56 edges
3. `Settings` - 50 edges
4. `useAuth()` - 47 edges
5. `react` - 41 edges
6. `User` - 40 edges
7. `lucide-react` - 34 edges
8. `useToast()` - 30 edges
9. `now_iso()` - 29 edges
10. `store()` - 28 edges

## Surprising Connections (you probably didn't know these)
- `What we changed` --references--> `visible_clause()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `Commercial features (ported from Invaq, 6 Dec 2026; `apps/api/kavach/ops.py`)` --references--> `scrub()`  [INFERRED]
  docs/API.md → apps/api/kavach/errors.py
- `1. Accounts and access` --references--> `upload_request()`  [INFERRED]
  docs/LAUNCH_CHECKLIST.md → apps/api/kavach/mailer.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (86 total, 5 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.07
Nodes (66): EVENT_NAME, SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees() (+58 more)

### Community 1 - "test_audit_export.py"
Cohesion: 0.06
Nodes (27): build_xlsx(), outcome_of(), _text(), health(), _docx(), extract(), Extracted, ocr_image_bytes() (+19 more)

### Community 2 - "Progress.tsx"
Cohesion: 0.07
Nodes (46): Milestone, Progress, PROGRESS_EVENT, ProgressTask, Article, ARTICLES, runs(), findAnchor() (+38 more)

### Community 3 - "App.tsx"
Cohesion: 0.10
Nodes (34): App(), PAGES, useAuth(), HelpDialog(), openHelp(), AccountMenu(), ANCHOR, GuideButton() (+26 more)

### Community 4 - "Documents.tsx"
Cohesion: 0.11
Nodes (32): api, asList(), KDocument, qs(), ScanBadge(), TypeBadge(), CopyLinkButton(), copy() (+24 more)

### Community 5 - "RagSearch"
Cohesion: 0.08
Nodes (8): chunks(), _int(), _key(), LoadMeter, mask(), RagConfig, RagSearch, TTLCache

### Community 6 - "vault.py"
Cohesion: 0.10
Nodes (15): AuditLog, _entry_hash(), encrypt_file(), create_type(), list_types(), sniff_mime(), summary(), load_samples() (+7 more)

### Community 7 - "web/package.json"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+26 more)

### Community 8 - "test_proofs.py"
Cohesion: 0.13
Nodes (23): docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes(), test_live_proofs_all_pass() (+15 more)

### Community 9 - "api.ts"
Cohesion: 0.07
Nodes (29): Account, AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DemoLogin, DocTypeDef, Employee (+21 more)

### Community 10 - "Audit.tsx"
Cohesion: 0.11
Nodes (25): AccessEntry, AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, AuditVerify, DeletionRequest, Role (+17 more)

### Community 11 - "react"
Cohesion: 0.11
Nodes (16): ApiError, OtpPending, ForgotPassword(), InstallApp(), InstallPrompt, ios(), standalone(), StackedLogo() (+8 more)

### Community 12 - "crypto.py"
Cohesion: 0.12
Nodes (13): decrypt_file(), generate_master_secret(), _hkdf(), KeyRing, shannon_entropy(), WrappedKey, _result(), run_all() (+5 more)

### Community 13 - "Database"
Cohesion: 0.15
Nodes (16): Database, _all_passed(), compute(), _count(), _first(), health_for(), _longest_run(), milestones_for() (+8 more)

### Community 14 - "create_app"
Cohesion: 0.08
Nodes (17): create_app(), approve(), audit_verify(), can_upload(), config(), current_user(), _decide(), employee_upload_on() (+9 more)

### Community 15 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 16 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 17 - "test_rag.py"
Cohesion: 0.22
Nodes (22): _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_poisoned_document_cannot_steer_the_model(), _client() (+14 more)

### Community 18 - "auth.tsx"
Cohesion: 0.12
Nodes (18): AppConfig, onApiError(), SignIn, tokenStore, User, AuthProvider(), AuthState, Ctx (+10 more)

### Community 19 - "environment"
Cohesion: 0.07
Nodes (28): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_ENV, KAVACH_FEATURES, KAVACH_PUBLIC_URL, KAVACH_RAG_CACHE_TTL (+20 more)

### Community 20 - "test_ops.py"
Cohesion: 0.16
Nodes (22): two_proportion_p(), audit(), client(), _exp(), login(), outbox(), reports(), set_email() (+14 more)

### Community 21 - "main.py"
Cohesion: 0.12
Nodes (17): read_master_secret(), DeleteRequestBody, EmployeeBody, EmployeePatch, EmployeeUploadBody, LoginBody, NewUserBody, OtpBody (+9 more)

### Community 22 - "Insights.tsx"
Cohesion: 0.16
Nodes (22): HELP_EVENT, KINDS, DataRequest, ExperimentResult, ExperimentVariant, ops, SalesLead, SupportTicket (+14 more)

### Community 23 - "mailer.py"
Cohesion: 0.14
Nodes (13): register(), check(), digest(), forgot(), invite(), issue(), live(), mail_reset() (+5 more)

### Community 24 - "Settings"
Cohesion: 0.18
Nodes (10): Settings, device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend(), send() (+2 more)

### Community 25 - "rag.py"
Cohesion: 0.14
Nodes (6): search(), _snippet(), safe_snippet(), search(), to_fts_query(), test_fts_query_is_safe()

### Community 26 - "Proofs.tsx"
Cohesion: 0.18
Nodes (17): ProofRun, BrandCard(), Fact, useChainCheck(), useProtectionFacts(), HealthChecks(), HealthRing(), healthSentence() (+9 more)

### Community 27 - "experiments.py"
Cohesion: 0.12
Nodes (8): Event, EventBatch, register(), ExpEvent, register(), list_results(), record(), results()

### Community 28 - "User"
Cohesion: 0.17
Nodes (8): authenticate(), can_open(), issue_token(), load_user(), LoginRefused, User, user_from_token(), visible_clause()

### Community 29 - "errors.py"
Cohesion: 0.15
Nodes (10): capture(), clean(), ClientError, register(), client_error(), scrub(), start(), _walk() (+2 more)

### Community 30 - "config.py"
Cohesion: 0.16
Nodes (10): _default_key_file(), _features(), load_settings(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named() (+2 more)

### Community 31 - "now_iso"
Cohesion: 0.20
Nodes (15): set_password(), now_iso(), hash_password(), register(), ask(), close_requests(), employee(), erase() (+7 more)

### Community 32 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 33 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 34 - "llm_guard.py"
Cohesion: 0.13
Nodes (6): _int(), redact(), sanitize(), sub(), _shingles(), test_pii_is_masked_and_masking_is_stable()

### Community 35 - "visible_doc"
Cohesion: 0.14
Nodes (15): download(), list_documents(), retype(), _serve(), upload(), vault_proof(), view(), visible_doc() (+7 more)

### Community 36 - "support.py"
Cohesion: 0.17
Nodes (8): mask_ids(), aadhaar(), verhoeff_ok(), register(), open_ticket(), Ticket, _aadhaar(), test_mask_ids()

### Community 37 - "sales.py"
Cohesion: 0.17
Nodes (5): client_ip(), Lead, _line(), register(), contact()

### Community 38 - "classify.py"
Cohesion: 0.29
Nodes (10): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), strip_injection() (+2 more)

### Community 39 - "caddy"
Cohesion: 0.13
Nodes (14): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, ports (+6 more)

### Community 40 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.13
Nodes (13): package_update, packages, runcmd, write_files, content, path, permissions, 1. Server (Oracle Cloud, Always Free) (+5 more)

### Community 41 - "ops.py"
Cohesion: 0.20
Nodes (4): check_setup(), Ctx, register_all(), Quota

### Community 42 - "LlmGuard"
Cohesion: 0.32
Nodes (5): LlmGuard, Report, _transport(), _guard(), test_out_of_scope_chunks_dropped_and_context_capped()

### Community 43 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 44 - "README.md"
Cohesion: 0.14
Nodes (13): Architecture, Company, Configuration, Deployment, Development, Features, License, Quick start (+5 more)

### Community 45 - "write_master_secret"
Cohesion: 0.19
Nodes (8): write_master_secret(), client(), client(), test_setup_code_guards_a_public_fresh_install(), client(), _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app()

### Community 46 - "test_access_audit.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 47 - "CLAUDE.md"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 48 - "test_accounts.py"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_lockout_after_five_failures_and_admin_reset_unlocks(), test_non_admin_cannot_manage_people() (+2 more)

### Community 49 - "kavach"
Cohesion: 0.17
Nodes (12): keygen, depends_on, extra_hosts, image, ports, read_only, restart, security_opt (+4 more)

### Community 50 - "steps"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 51 - "account_links.py"
Cohesion: 0.24
Nodes (4): ForgotBody, _now(), SetPasswordBody, TokenBody

### Community 52 - "Kavach HTTP API (v1)"
Cohesion: 0.20
Nodes (10): delete_request(), proofs_run(), Audit (admin), Auth, Config, Employees, Feature-gated (404 when the flag is off), Kavach HTTP API (v1) (+2 more)

### Community 53 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 54 - "test_employee_upload.py"
Cohesion: 0.51
Nodes (9): last(), login(), switch(), test_employee_cannot_upload_into_someone_elses_record(), test_employee_uploads_to_own_record_marked_self_submitted(), test_off_by_default_and_refused_with_audit(), test_only_admin_can_flip_the_switch_and_it_is_audited(), test_switching_off_blocks_again_and_hr_is_unchanged() (+1 more)

### Community 55 - "password_problem"
Cohesion: 0.27
Nodes (9): password_problem(), _active_admins(), create_user(), _employee_exists(), list_users(), reset_password(), _role_exists(), update_user() (+1 more)

### Community 56 - "test_progress.py"
Cohesion: 0.31
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 57 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 58 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 59 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 60 - "dsr.py"
Cohesion: 0.28
Nodes (3): EraseBody, RejectBody, RequestBody

### Community 61 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 62 - "Security note"
Cohesion: 0.22
Nodes (8): Access control, Audit log, Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production, Where the keys are

### Community 63 - "session_or_code"
Cohesion: 0.25
Nodes (7): audit_export(), _company(), login(), otp_resend(), email_for(), session_or_code(), mask_email()

### Community 65 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 66 - "People"
Cohesion: 0.48
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 67 - "keygen"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 68 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.29
Nodes (7): 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 69 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 71 - "startTracking"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 72 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 73 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 74 - "fake_gemini"
Cohesion: 0.40
Nodes (3): fake_gemini(), fake_transport(), _vec()

### Community 76 - "Architecture"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 77 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 78 - "feature"
Cohesion: 0.50
Nodes (3): feature(), require(), dep()

### Community 79 - "startErrorReports"
Cohesion: 0.83
Nodes (4): startErrorReports(), onError(), onRejection(), report()

### Community 80 - "Upload"
Cohesion: 0.67
Nodes (3): Upload(), onDrop(), pick()

### Community 81 - "services"
Cohesion: 0.50
Nodes (3): services, volumes, kavach-data

### Community 82 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 83 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

## Knowledge Gaps
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_audit_export.py`, `RagSearch`, `vault.py`, `test_proofs.py`, `crypto.py`, `Database`, `test_rag.py`, `test_ops.py`, `main.py`, `Settings`, `rag.py`, `User`, `config.py`, `now_iso`, `llm_guard.py`, `visible_doc`, `ops.py`, `write_master_secret`, `test_access_audit.py`, `test_accounts.py`, `Kavach HTTP API (v1)`, `test_employee_upload.py`, `password_problem`, `test_progress.py`, `session_or_code`, `feature`, `_root_file`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `create_app()` (e.g. with `.record()` and `LoginRefused`) actually correct?**
  _`create_app()` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07286961758506474 - nodes in this community are weakly interconnected._
- **Why does `Settings` connect `Settings` to `test_audit_export.py`, `vault.py`, `test_proofs.py`, `ops.py`, `crypto.py`, `write_master_secret`, `create_app`, `test_access_audit.py`, `test_accounts.py`, `test_rag.py`, `test_ops.py`, `main.py`, `test_employee_upload.py`, `mailer.py`, `test_progress.py`, `config.py`, `now_iso`?**
  _High betweenness centrality (0.079) - this node is a cross-community bridge._
- **Are the 33 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 33 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_audit_export.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06170598911070781 - nodes in this community are weakly interconnected._
- **Why does `upload_request()` connect `mailer.py` to `Settings`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._