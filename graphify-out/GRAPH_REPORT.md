# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 148 files · ~100,002 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1655 nodes · 4065 edges · 72 communities (70 shown, 2 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 189 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4a62f3c3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- layout.ts
- test_rag.py
- Layout.tsx
- Documents.tsx
- react
- environment
- Settings
- ocr.py
- api.ts
- test_proofs.py
- web/package.json
- useAuth
- Kavach pricing research (4 Dec 2026)
- analyze
- Database
- test_commercial.py
- create_app
- test_rag.py
- main.py
- rag.py
- redis
- proofs.py
- crypto.py
- esc
- package.json
- rag.py
- test_commercial.py
- caddy
- Layout.tsx
- pages.ts
- kavach
- now_iso
- README.md
- People
- redis
- test_access_audit.py
- support.py
- Deploy the public install (vaqard.vaquah.in), ₹0/month
- test_accounts.py
- steps
- services
- sitePages
- scripts
- test_employee_upload.py
- test_access_audit.py
- CLAUDE.md
- ci.yml
- How it works, in diagrams
- tasks
- scripts
- Demo runbook (finale, 5 Dec 2026)
- Security note
- How it works, in diagrams
- tasks
- audit
- Security note
- session_or_code
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- Launch checklist: everything before Kavach goes to a paying company
- Architecture
- on
- dep
- Master plan
- Architecture
- on
- dep
- services
- Master plan
- docker
- pnpm-workspace.yaml

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 153 edges
2. `Database` - 56 edges
3. `Settings` - 52 edges
4. `useAuth()` - 49 edges
5. `react` - 42 edges
6. `User` - 41 edges
7. `lucide-react` - 35 edges
8. `environment` - 31 edges
9. `useToast()` - 30 edges
10. `now_iso()` - 30 edges

## Surprising Connections (you probably didn't know these)
- `1. Accounts and access` --references--> `upload_request()`  [INFERRED]
  docs/LAUNCH_CHECKLIST.md → apps/api/kavach/mailer.py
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

## Communities (72 total, 2 thin omitted)

### Community 0 - "layout.ts"
Cohesion: 0.11
Nodes (21): EVENT_NAME, SITE_JS, CSS_PATH, current(), ESC, JS_PATH, JSON_LD, megaMenu() (+13 more)

### Community 1 - "test_rag.py"
Cohesion: 0.06
Nodes (30): build_xlsx(), outcome_of(), _text(), health(), _docx(), extract(), Extracted, ocr_image_bytes() (+22 more)

### Community 2 - "Layout.tsx"
Cohesion: 0.06
Nodes (58): Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, Article, ARTICLES, runs() (+50 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.09
Nodes (26): App(), PAGES, HelpDialog(), useNav(), ShieldIcon(), StackedLogo(), Wordmark(), startErrorReports() (+18 more)

### Community 4 - "react"
Cohesion: 0.09
Nodes (37): api, asList(), KDocument, qs(), OtpPending, ACTION_GROUP, ScanBadge(), TypeBadge() (+29 more)

### Community 5 - "environment"
Cohesion: 0.06
Nodes (10): chunks(), _float(), GeminiQueryEmbedder, _int(), _key(), LoadMeter, mask(), RagConfig (+2 more)

### Community 6 - "Settings"
Cohesion: 0.13
Nodes (10): _default_key_file(), Settings, sniff_mime(), check_setup(), load_samples(), crypto_shred(), _safe_name(), store() (+2 more)

### Community 7 - "ocr.py"
Cohesion: 0.07
Nodes (36): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+28 more)

### Community 8 - "api.ts"
Cohesion: 0.07
Nodes (39): mask_ids(), aadhaar(), verhoeff_ok(), open_ticket(), client(), last(), login(), switch() (+31 more)

### Community 9 - "test_proofs.py"
Cohesion: 0.06
Nodes (39): Account, AppConfig, AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest, DemoLogin (+31 more)

### Community 10 - "web/package.json"
Cohesion: 0.14
Nodes (21): AccessEntry, AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, AuditVerify, ActionBadge(), OutcomeBadge() (+13 more)

### Community 11 - "useAuth"
Cohesion: 0.18
Nodes (15): useAuth(), BrandCard(), Fact, useChainCheck(), useProtectionFacts(), InstallApp(), InstallPrompt, ios() (+7 more)

### Community 12 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (22): AuditLog, _entry_hash(), decrypt_file(), encrypt_file(), generate_master_secret(), _hkdf(), KeyRing, WrappedKey (+14 more)

### Community 13 - "analyze"
Cohesion: 0.10
Nodes (26): authenticate(), can_open(), issue_token(), load_user(), User, user_from_token(), visible_clause(), Database (+18 more)

### Community 14 - "Database"
Cohesion: 0.06
Nodes (34): shannon_entropy(), create_app(), _active_admins(), approve(), audit_verify(), can_upload(), config(), create_type() (+26 more)

### Community 15 - "test_commercial.py"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 16 - "create_app"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 17 - "test_rag.py"
Cohesion: 0.06
Nodes (45): _int(), LlmGuard, Report, sanitize(), sub(), _shingles(), strip_injection(), _transport() (+37 more)

### Community 18 - "main.py"
Cohesion: 0.15
Nodes (14): ApiError, CopyLinkButton(), copy(), copyText(), LABEL, MyDataCard(), Ctx, Kind (+6 more)

### Community 19 - "rag.py"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_ENV, KAVACH_FEATURES, KAVACH_PUBLIC_URL (+23 more)

### Community 20 - "redis"
Cohesion: 0.08
Nodes (34): _accept_vaqard_names(), capture(), clean(), ClientError, register(), client_error(), scrub(), start() (+26 more)

### Community 21 - "proofs.py"
Cohesion: 0.09
Nodes (19): LoginRefused, read_master_secret(), DeleteRequestBody, EmployeeBody, EmployeePatch, EmployeeUploadBody, LoginBody, NewUserBody (+11 more)

### Community 22 - "crypto.py"
Cohesion: 0.14
Nodes (25): post(), saveBlob(), HELP_EVENT, KINDS, DataRequest, ExperimentResult, ExperimentVariant, ops (+17 more)

### Community 23 - "esc"
Cohesion: 0.20
Nodes (27): icon(), esc(), btn(), contact(), ctaBand(), download(), faq(), featureCard() (+19 more)

### Community 24 - "package.json"
Cohesion: 0.13
Nodes (10): deliver(), device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend(), send() (+2 more)

### Community 25 - "rag.py"
Cohesion: 0.10
Nodes (3): summary(), RateLimiter, seed_config()

### Community 26 - "test_commercial.py"
Cohesion: 0.19
Nodes (19): load_settings(), _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured() (+11 more)

### Community 27 - "caddy"
Cohesion: 0.08
Nodes (11): Event, EventBatch, register(), ExpEvent, register(), list_results(), record(), results() (+3 more)

### Community 28 - "Layout.tsx"
Cohesion: 0.23
Nodes (13): ScreenTip(), openHelp(), AccountMenu(), ANCHOR, GuideButton(), initials(), Layout(), phoneTabs() (+5 more)

### Community 29 - "pages.ts"
Cohesion: 0.25
Nodes (11): FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE, cache (+3 more)

### Community 30 - "kavach"
Cohesion: 0.21
Nodes (8): _features(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 31 - "now_iso"
Cohesion: 0.06
Nodes (38): ForgotBody, _now(), register(), check(), digest(), forgot(), invite(), issue() (+30 more)

### Community 32 - "README.md"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 33 - "People"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 34 - "redis"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 35 - "test_access_audit.py"
Cohesion: 0.09
Nodes (25): delete_request(), download(), list_documents(), proofs_run(), retype(), _serve(), throttle(), upload() (+17 more)

### Community 37 - "Deploy the public install (vaqard.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (vaqard.vaquah.in), ₹0/month, Email sign-in codes, Update

### Community 38 - "test_accounts.py"
Cohesion: 0.21
Nodes (10): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), redact() (+2 more)

### Community 39 - "steps"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 40 - "services"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 41 - "sitePages"
Cohesion: 0.60
Nodes (5): disclosure(), legal(), privacy(), sitePages(), terms()

### Community 43 - "scripts"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 44 - "test_employee_upload.py"
Cohesion: 0.14
Nodes (13): Architecture, Company, Configuration, Deployment, Development, Features, License, Quick start (+5 more)

### Community 46 - "test_access_audit.py"
Cohesion: 0.30
Nodes (11): audit(), client(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused() (+3 more)

### Community 47 - "CLAUDE.md"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 48 - "ci.yml"
Cohesion: 0.27
Nodes (11): client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_lockout_after_five_failures_and_admin_reset_unlocks() (+3 more)

### Community 49 - "How it works, in diagrams"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 50 - "tasks"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 53 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 56 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.18
Nodes (12): write_master_secret(), test_setup_code_guards_a_public_fresh_install(), client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run() (+4 more)

### Community 57 - "Security note"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 58 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 59 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 61 - "audit"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 62 - "Security note"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 63 - "session_or_code"
Cohesion: 0.18
Nodes (10): audit_export(), _company(), login(), otp_resend(), email_for(), recovery_key(), session_or_code(), test_email() (+2 more)

### Community 65 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 66 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.48
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 67 - "with"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 68 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.29
Nodes (7): 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 69 - "Architecture"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 71 - "on"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 72 - "dep"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 73 - "Master plan"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 76 - "Architecture"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 77 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 78 - "dep"
Cohesion: 0.25
Nodes (6): client_ip(), feature(), guardrails(), ip_limit(), dep(), require()

### Community 81 - "services"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 82 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 83 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

## Knowledge Gaps
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `Database` to `test_rag.py`, `environment`, `Settings`, `api.ts`, `Kavach pricing research (4 Dec 2026)`, `analyze`, `test_rag.py`, `redis`, `proofs.py`, `package.json`, `rag.py`, `test_commercial.py`, `caddy`, `kavach`, `now_iso`, `test_access_audit.py`, `test_access_audit.py`, `ci.yml`, `Demo runbook (finale, 5 Dec 2026)`, `session_or_code`, `dep`?**
  _High betweenness centrality (0.103) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `create_app()` (e.g. with `.record()` and `LoginRefused`) actually correct?**
  _`create_app()` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `layout.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.10887096774193548 - nodes in this community are weakly interconnected._
- **Why does `Settings` connect `Settings` to `test_rag.py`, `Demo runbook (finale, 5 Dec 2026)`, `api.ts`, `Kavach pricing research (4 Dec 2026)`, `Database`, `test_access_audit.py`, `ci.yml`, `test_rag.py`, `redis`, `proofs.py`, `package.json`, `test_commercial.py`, `caddy`, `kavach`, `now_iso`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `Database` (e.g. with `AuditLog` and `Ctx`) actually correct?**
  _`Database` has 12 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_rag.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05764145954521417 - nodes in this community are weakly interconnected._
- **Why does `upload_request()` connect `now_iso` to `package.json`, `Settings`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._