# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 130 files · ~89,309 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1449 nodes · 3448 edges · 66 communities (63 shown, 3 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 180 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e8242e96`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- test_rag.py
- Layout.tsx
- Documents.tsx
- react
- environment
- useAuth
- ocr.py
- api.ts
- test_proofs.py
- web/package.json
- Proofs.tsx
- Kavach pricing research (4 Dec 2026)
- analyze
- Database
- test_commercial.py
- create_app
- Settings
- main.py
- rag.py
- redis
- proofs.py
- crypto.py
- Audit.tsx
- package.json
- compilerOptions
- RagSearch
- caddy
- Settings
- classify.py
- kavach
- updates
- README.md
- People
- write_master_secret
- test_access_audit.py
- CLAUDE.md
- crypto.py
- test_accounts.py
- steps
- services
- Kavach HTTP API (v1)
- keygen
- scripts
- test_employee_upload.py
- test_progress.py
- ci.yml
- How it works, in diagrams
- tasks
- _company
- load_demo.py
- oracle-cloud-init.yaml
- Demo runbook (finale, 5 Dec 2026)
- Security note
- Launch checklist: everything before Kavach goes to a paying company
- audit
- api
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- Architecture
- on
- dep
- Master plan
- docker
- pnpm-workspace.yaml

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 143 edges
2. `Database` - 51 edges
3. `useAuth()` - 47 edges
4. `Settings` - 42 edges
5. `react` - 37 edges
6. `lucide-react` - 32 edges
7. `store()` - 28 edges
8. `write_master_secret()` - 27 edges
9. `environment` - 26 edges
10. `useToast()` - 26 edges

## Surprising Connections (you probably didn't know these)
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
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

## Communities (66 total, 3 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.08
Nodes (63): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+55 more)

### Community 1 - "test_rag.py"
Cohesion: 0.06
Nodes (48): _int(), LlmGuard, Report, sanitize(), sub(), _shingles(), strip_injection(), _transport() (+40 more)

### Community 2 - "Layout.tsx"
Cohesion: 0.08
Nodes (40): Milestone, Progress, PROGRESS_EVENT, ProgressTask, findAnchor(), focusGuideButton(), Place, place() (+32 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.11
Nodes (33): KDocument, ACTION_GROUP, ScanBadge(), TypeBadge(), CopyLinkButton(), copy(), copyText(), DocumentViewer() (+25 more)

### Community 4 - "react"
Cohesion: 0.09
Nodes (31): Account, api, ApiError, Employee, onApiError(), PAGES, AuthProvider(), Ctx (+23 more)

### Community 5 - "environment"
Cohesion: 0.08
Nodes (26): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+18 more)

### Community 6 - "useAuth"
Cohesion: 0.09
Nodes (33): App(), Article, ARTICLES, runs(), useAuth(), ScreenTip(), ArticleBody(), GuideDrawer() (+25 more)

### Community 7 - "ocr.py"
Cohesion: 0.06
Nodes (29): build_xlsx(), outcome_of(), _text(), health(), _docx(), extract(), Extracted, ocr_image_bytes() (+21 more)

### Community 8 - "api.ts"
Cohesion: 0.06
Nodes (36): AppConfig, asList(), AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest, DemoLogin (+28 more)

### Community 9 - "test_proofs.py"
Cohesion: 0.13
Nodes (23): docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes(), test_live_proofs_all_pass() (+15 more)

### Community 10 - "web/package.json"
Cohesion: 0.07
Nodes (35): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+27 more)

### Community 11 - "Proofs.tsx"
Cohesion: 0.18
Nodes (17): AuditVerify, BrandCard(), Fact, useChainCheck(), useProtectionFacts(), HealthChecks(), HealthRing(), healthSentence() (+9 more)

### Community 12 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 13 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 14 - "Database"
Cohesion: 0.05
Nodes (50): authenticate(), can_open(), hash_password(), issue_token(), load_user(), LoginRefused, password_problem(), User (+42 more)

### Community 15 - "test_commercial.py"
Cohesion: 0.19
Nodes (19): load_settings(), _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured() (+11 more)

### Community 16 - "create_app"
Cohesion: 0.07
Nodes (27): create_app(), _active_admins(), approve(), audit_verify(), can_upload(), create_type(), create_user(), current_user() (+19 more)

### Community 17 - "Settings"
Cohesion: 0.16
Nodes (8): _features(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 18 - "main.py"
Cohesion: 0.11
Nodes (17): DeleteRequestBody, EmployeeBody, EmployeePatch, EmployeeUploadBody, LoginBody, NewUserBody, OtpBody, OtpResendBody (+9 more)

### Community 19 - "rag.py"
Cohesion: 0.18
Nodes (3): _snippet(), safe_snippet(), test_snippet_escapes_html()

### Community 20 - "redis"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 21 - "proofs.py"
Cohesion: 0.15
Nodes (5): AuditLog, _entry_hash(), summary(), load_samples(), seed_config()

### Community 22 - "crypto.py"
Cohesion: 0.12
Nodes (15): decrypt_file(), encrypt_file(), generate_master_secret(), _hkdf(), KeyRing, WrappedKey, proofs_run(), _result() (+7 more)

### Community 23 - "Audit.tsx"
Cohesion: 0.11
Nodes (24): AccessEntry, AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, ActionBadge(), OutcomeBadge(), RoleBadge() (+16 more)

### Community 24 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 25 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 26 - "RagSearch"
Cohesion: 0.06
Nodes (10): chunks(), _float(), GeminiQueryEmbedder, _int(), _key(), LoadMeter, mask(), RagConfig (+2 more)

### Community 27 - "caddy"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 28 - "Settings"
Cohesion: 0.14
Nodes (10): now_iso(), _default_key_file(), Settings, sniff_mime(), crypto_shred(), doc_types(), _safe_name(), store() (+2 more)

### Community 29 - "classify.py"
Cohesion: 0.20
Nodes (11): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), redact() (+3 more)

### Community 30 - "kavach"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 31 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 32 - "README.md"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 33 - "People"
Cohesion: 0.48
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 34 - "write_master_secret"
Cohesion: 0.16
Nodes (9): read_master_secret(), write_master_secret(), client(), test_setup_code_guards_a_public_fresh_install(), client(), client(), _client(), test_off_by_default_dashboard_at_root() (+1 more)

### Community 35 - "test_access_audit.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 36 - "CLAUDE.md"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 38 - "test_accounts.py"
Cohesion: 0.27
Nodes (11): client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_lockout_after_five_failures_and_admin_reset_unlocks() (+3 more)

### Community 39 - "steps"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 40 - "services"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 41 - "Kavach HTTP API (v1)"
Cohesion: 0.08
Nodes (26): audit_export(), delete_request(), download(), list_documents(), retype(), _serve(), throttle(), upload() (+18 more)

### Community 42 - "keygen"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 43 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 44 - "test_employee_upload.py"
Cohesion: 0.51
Nodes (9): last(), login(), switch(), test_employee_cannot_upload_into_someone_elses_record(), test_employee_uploads_to_own_record_marked_self_submitted(), test_off_by_default_and_refused_with_audit(), test_only_admin_can_flip_the_switch_and_it_is_audited(), test_switching_off_blocks_again_and_hr_is_unchanged() (+1 more)

### Community 45 - "test_progress.py"
Cohesion: 0.27
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 48 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 49 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 50 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 52 - "_company"
Cohesion: 0.32
Nodes (7): _company(), config(), recovery_key(), recovery_key_confirm(), recovery_key_pending(), recovery_key_state(), master_key_id()

### Community 55 - "oracle-cloud-init.yaml"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 56 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 57 - "Security note"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 60 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 61 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 64 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 65 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 66 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes (optional, `email_otp`), Update

### Community 67 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 69 - "Architecture"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 71 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 72 - "dep"
Cohesion: 0.25
Nodes (6): client_ip(), feature(), guardrails(), ip_limit(), dep(), require()

### Community 73 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 74 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

## Knowledge Gaps
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_rag.py`, `ocr.py`, `test_proofs.py`, `Database`, `test_commercial.py`, `Settings`, `main.py`, `proofs.py`, `crypto.py`, `RagSearch`, `Settings`, `classify.py`, `write_master_secret`, `test_access_audit.py`, `crypto.py`, `test_accounts.py`, `Kavach HTTP API (v1)`, `test_employee_upload.py`, `test_progress.py`, `_company`, `load_demo.py`, `dep`?**
  _High betweenness centrality (0.090) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `create_app()` (e.g. with `.record()` and `Settings`) actually correct?**
  _`create_app()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07758031442241968 - nodes in this community are weakly interconnected._
- **Why does `Database` connect `Database` to `create_app`, `main.py`, `rag.py`, `proofs.py`, `crypto.py`, `RagSearch`, `Settings`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_rag.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05907172995780591 - nodes in this community are weakly interconnected._
- **Why does `RagSearch` connect `RagSearch` to `create_app`, `test_rag.py`, `main.py`, `rag.py`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._