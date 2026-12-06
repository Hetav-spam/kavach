# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 130 files · ~87,981 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1433 nodes · 3411 edges · 69 communities (63 shown, 6 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 186 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4fdb2c74`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- crypto.py
- pages.ts
- test_rag.py
- ocr.py
- Layout.tsx
- create_app
- Documents.tsx
- react
- test_proofs.py
- api.ts
- web/package.json
- Database
- useAuth
- otp.py
- Progress.tsx
- main.py
- analyze
- User
- Kavach pricing research (4 Dec 2026)
- environment
- test_commercial.py
- Audit.tsx
- Kavach HTTP API (v1)
- package.json
- compilerOptions
- caddy
- seed.py
- test_email_otp.py
- BrandCard.tsx
- Settings
- rag.py
- updates
- README.md
- write_master_secret
- RagSearch
- test_access_audit.py
- CLAUDE.md
- redis
- kavach
- .__init__
- load_demo.py
- test_accounts.py
- steps
- scripts
- test_employee_upload.py
- test_progress.py
- Security note
- ci.yml
- How it works, in diagrams
- tasks
- oracle-cloud-init.yaml
- Demo runbook (finale, 5 Dec 2026)
- .search
- Launch checklist: everything before Kavach goes to a paying company
- audit
- TTLCache
- People
- services
- keygen
- api
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- Architecture
- on
- RateLimiter
- Master plan
- docker
- pnpm-workspace.yaml

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 146 edges
2. `Database` - 52 edges
3. `useAuth()` - 47 edges
4. `Settings` - 42 edges
5. `react` - 37 edges
6. `lucide-react` - 32 edges
7. `User` - 28 edges
8. `store()` - 28 edges
9. `write_master_secret()` - 27 edges
10. `useToast()` - 26 edges

## Surprising Connections (you probably didn't know these)
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `What we changed` --references--> `visible_clause()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `What we changed` --references--> `visible_doc()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (69 total, 6 thin omitted)

### Community 0 - "crypto.py"
Cohesion: 0.06
Nodes (37): AuditLog, _entry_hash(), now_iso(), by_gemini(), by_ollama(), by_rules(), Classification, classify() (+29 more)

### Community 1 - "pages.ts"
Cohesion: 0.08
Nodes (64): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+56 more)

### Community 2 - "test_rag.py"
Cohesion: 0.06
Nodes (43): _int(), LlmGuard, redact(), Report, sanitize(), sub(), _shingles(), strip_injection() (+35 more)

### Community 3 - "ocr.py"
Cohesion: 0.07
Nodes (29): build_xlsx(), outcome_of(), _text(), health(), _docx(), extract(), Extracted, ocr_image_bytes() (+21 more)

### Community 4 - "Layout.tsx"
Cohesion: 0.08
Nodes (45): Article, ARTICLES, runs(), findAnchor(), focusGuideButton(), Place, place(), ScreenTip() (+37 more)

### Community 5 - "create_app"
Cohesion: 0.07
Nodes (32): create_app(), audit_export(), can_upload(), client_ip(), _company(), config(), create_type(), dashboard() (+24 more)

### Community 6 - "Documents.tsx"
Cohesion: 0.11
Nodes (31): KDocument, ACTION_GROUP, ScanBadge(), TypeBadge(), CopyLinkButton(), DocumentViewer(), download(), kindOf() (+23 more)

### Community 7 - "react"
Cohesion: 0.13
Nodes (21): api, ApiError, onApiError(), AuthProvider(), Ctx, OtpPending, PageHeader(), StackedLogo() (+13 more)

### Community 8 - "test_proofs.py"
Cohesion: 0.10
Nodes (31): approve(), _decide(), lifespan(), purge_expired(), reject(), _retention_loop(), retention_purge(), shred() (+23 more)

### Community 9 - "api.ts"
Cohesion: 0.06
Nodes (36): Account, AppConfig, asList(), AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest (+28 more)

### Community 10 - "web/package.json"
Cohesion: 0.07
Nodes (35): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+27 more)

### Community 11 - "Database"
Cohesion: 0.14
Nodes (18): Database, audit_verify(), my_access(), _all_passed(), compute(), _count(), _first(), health_for() (+10 more)

### Community 12 - "useAuth"
Cohesion: 0.11
Nodes (24): App(), PAGES, useAuth(), copy(), copyText(), Layout(), useNav(), ShieldIcon() (+16 more)

### Community 13 - "otp.py"
Cohesion: 0.11
Nodes (16): _bind_master_key(), login(), otp_resend(), email_for(), session_or_code(), master_key_id(), device_trusted(), _digest() (+8 more)

### Community 14 - "Progress.tsx"
Cohesion: 0.12
Nodes (26): Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, Celebration(), Ctx, ProgressCtx (+18 more)

### Community 15 - "main.py"
Cohesion: 0.09
Nodes (18): read_master_secret(), DeleteRequestBody, EmployeeBody, EmployeePatch, EmployeeUploadBody, LoginBody, NewUserBody, OtpBody (+10 more)

### Community 16 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 17 - "User"
Cohesion: 0.12
Nodes (14): authenticate(), can_open(), issue_token(), load_user(), LoginRefused, User, user_from_token(), visible_clause() (+6 more)

### Community 18 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 19 - "environment"
Cohesion: 0.08
Nodes (26): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+18 more)

### Community 20 - "test_commercial.py"
Cohesion: 0.23
Nodes (16): _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_every_type_is_watermarked_on_view_and_download_even_with_the_flag_off(), test_fresh_install_without_a_proper_setup_code_is_locked() (+8 more)

### Community 21 - "Audit.tsx"
Cohesion: 0.15
Nodes (17): AccessEntry, AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, AuditVerify, ActionBadge(), OutcomeBadge() (+9 more)

### Community 22 - "Kavach HTTP API (v1)"
Cohesion: 0.12
Nodes (16): delete_request(), view(), Audit (admin), Auth, Config, Documents, Employees, Feature-gated (404 when the flag is off) (+8 more)

### Community 23 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 24 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 25 - "caddy"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 26 - "seed.py"
Cohesion: 0.17
Nodes (13): hash_password(), password_problem(), _active_admins(), create_user(), _employee_exists(), list_users(), reset_password(), _role_exists() (+5 more)

### Community 27 - "test_email_otp.py"
Cohesion: 0.17
Nodes (8): _features(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 28 - "BrandCard.tsx"
Cohesion: 0.18
Nodes (13): BrandCard(), Fact, useChainCheck(), useProtectionFacts(), InstallApp(), InstallPrompt, ios(), standalone() (+5 more)

### Community 29 - "Settings"
Cohesion: 0.18
Nodes (8): _default_key_file(), load_settings(), Settings, crypto_shred(), client(), test_setup_code_guards_a_public_fresh_install(), test_email_codes_turn_on_when_mail_is_configured(), test_legacy_watermark_flag_is_still_accepted()

### Community 30 - "rag.py"
Cohesion: 0.15
Nodes (4): _key(), _snippet(), safe_snippet(), test_snippet_escapes_html()

### Community 31 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 32 - "README.md"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 33 - "write_master_secret"
Cohesion: 0.19
Nodes (7): write_master_secret(), client(), client(), client(), _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app()

### Community 35 - "test_access_audit.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 36 - "CLAUDE.md"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 37 - "redis"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 38 - "kavach"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 39 - ".__init__"
Cohesion: 0.21
Nodes (3): _int(), LoadMeter, RagConfig

### Community 41 - "test_accounts.py"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_lockout_after_five_failures_and_admin_reset_unlocks(), test_non_admin_cannot_manage_people() (+2 more)

### Community 42 - "steps"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 43 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 44 - "test_employee_upload.py"
Cohesion: 0.51
Nodes (9): last(), login(), switch(), test_employee_cannot_upload_into_someone_elses_record(), test_employee_uploads_to_own_record_marked_self_submitted(), test_off_by_default_and_refused_with_audit(), test_only_admin_can_flip_the_switch_and_it_is_audited(), test_switching_off_blocks_again_and_hr_is_unchanged() (+1 more)

### Community 45 - "test_progress.py"
Cohesion: 0.27
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 46 - "Security note"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 47 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 48 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 49 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 50 - "oracle-cloud-init.yaml"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 51 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 53 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 54 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 56 - "People"
Cohesion: 0.48
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 57 - "services"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 58 - "keygen"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 59 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 60 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 61 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes (optional, `email_otp`), Update

### Community 62 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 63 - "Architecture"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 64 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 66 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 67 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

## Knowledge Gaps
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `crypto.py`, `test_rag.py`, `ocr.py`, `test_proofs.py`, `Database`, `otp.py`, `main.py`, `User`, `test_commercial.py`, `Kavach HTTP API (v1)`, `seed.py`, `test_email_otp.py`, `Settings`, `write_master_secret`, `RagSearch`, `test_access_audit.py`, `test_accounts.py`, `test_employee_upload.py`, `test_progress.py`, `RateLimiter`?**
  _High betweenness centrality (0.079) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `create_app()` (e.g. with `.record()` and `LoginRefused`) actually correct?**
  _`create_app()` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `crypto.py` be split into smaller, more focused modules?**
  _Cohesion score 0.056679151061173536 - nodes in this community are weakly interconnected._
- **Why does `RagSearch` connect `RagSearch` to `test_rag.py`, `create_app`, `.__init__`, `Database`, `main.py`, `User`, `.search`, `rag.py`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Are the 32 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07625707625707626 - nodes in this community are weakly interconnected._
- **Why does `Database` connect `Database` to `crypto.py`, `RagSearch`, `create_app`, `.__init__`, `otp.py`, `main.py`, `User`, `seed.py`, `Settings`, `rag.py`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._