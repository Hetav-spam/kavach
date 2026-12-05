# Graph Report - Kavach  (2026-12-05)

## Corpus Check
- 123 files · ~79,439 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1302 nodes · 3079 edges · 64 communities (61 shown, 3 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 175 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6bb9df5d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- vault.py
- test_proofs.py
- Settings
- create_app
- PageHeader
- environment
- guide.ts
- api.ts
- test_rag.py
- App.tsx
- test_rag.py
- User
- web/package.json
- Database
- Progress.tsx
- Kavach pricing research (4 Dec 2026)
- analyze
- main.py
- create_app
- test_rag.py
- rag.py
- RagSearch
- RagSearch
- package.json
- App.tsx
- classify.py
- caddy
- LlmGuard
- updates
- README.md
- Kavach HTTP API (v1)
- RagSearch
- test_email_otp.py
- steps
- test_units.py
- Settings
- test_progress.py
- Settings
- crypto.py
- auth.tsx
- ci.yml
- crypto.py
- load_demo.py
- oracle-cloud-init.yaml
- Demo runbook (finale, 5 Dec 2026)
- Security note
- config.py
- audit
- BrandCard.tsx
- vault.py
- Launch checklist: everything before Kavach goes to a paying company
- api
- GeminiQueryEmbedder
- classify.py
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Progress.tsx
- load_demo.py
- People
- Layout.tsx
- session_or_code
- doc_types
- Database
- read_master_secret
- _root_file

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 110 edges
2. `Database` - 49 edges
3. `useAuth()` - 45 edges
4. `Settings` - 36 edges
5. `react` - 35 edges
6. `lucide-react` - 30 edges
7. `store()` - 28 edges
8. `run_all()` - 24 edges
9. `useToast()` - 24 edges
10. `environment` - 23 edges

## Surprising Connections (you probably didn't know these)
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Audit (admin)` --references--> `view()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Documents` --references--> `view()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (64 total, 3 thin omitted)

### Community 0 - "vault.py"
Cohesion: 0.06
Nodes (34): AuditLog, _entry_hash(), now_iso(), by_gemini(), by_ollama(), by_rules(), Classification, classify() (+26 more)

### Community 1 - "test_proofs.py"
Cohesion: 0.08
Nodes (63): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+55 more)

### Community 2 - "Settings"
Cohesion: 0.13
Nodes (11): _default_key_file(), _features(), load_settings(), Settings, client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged() (+3 more)

### Community 3 - "create_app"
Cohesion: 0.11
Nodes (34): api, KDocument, UploadResult, VaultProof, ACTION_GROUP, ScanBadge(), TypeBadge(), CopyLinkButton() (+26 more)

### Community 4 - "PageHeader"
Cohesion: 0.16
Nodes (16): Account, Employee, PageHeader(), SkeletonRows(), useDelayed(), useToast(), Deletions(), DocTypes() (+8 more)

### Community 5 - "environment"
Cohesion: 0.09
Nodes (27): ApiError, OtpPending, useAuth(), BrandCard(), Fact, useChainCheck(), useProtectionFacts(), InstallApp() (+19 more)

### Community 6 - "guide.ts"
Cohesion: 0.10
Nodes (34): Article, ARTICLES, runs(), findAnchor(), focusGuideButton(), Place, place(), ScreenTip() (+26 more)

### Community 7 - "api.ts"
Cohesion: 0.08
Nodes (28): asList(), AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest, DemoLogin, DocTypeDef (+20 more)

### Community 8 - "test_rag.py"
Cohesion: 0.10
Nodes (17): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+9 more)

### Community 9 - "App.tsx"
Cohesion: 0.04
Nodes (45): keygen, GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+37 more)

### Community 10 - "test_rag.py"
Cohesion: 0.13
Nodes (24): my_access(), docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes() (+16 more)

### Community 11 - "User"
Cohesion: 0.07
Nodes (35): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+27 more)

### Community 12 - "web/package.json"
Cohesion: 0.13
Nodes (19): User, audit_verify(), my_progress(), _all_passed(), compute(), _count(), _first(), health_for() (+11 more)

### Community 13 - "Database"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 14 - "Progress.tsx"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 15 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.12
Nodes (15): DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody, OtpResendBody, PasswordBody (+7 more)

### Community 16 - "analyze"
Cohesion: 0.16
Nodes (5): authenticate(), load_user(), LoginRefused, user_from_token(), current_user()

### Community 17 - "main.py"
Cohesion: 0.16
Nodes (11): otp_resend(), email_for(), device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend() (+3 more)

### Community 18 - "create_app"
Cohesion: 0.11
Nodes (9): create_app(), approve(), _decide(), lifespan(), purge_expired(), reject(), _retention_loop(), retention_purge() (+1 more)

### Community 19 - "test_rag.py"
Cohesion: 0.06
Nodes (42): _int(), LlmGuard, Report, sanitize(), sub(), _shingles(), strip_injection(), _transport() (+34 more)

### Community 20 - "rag.py"
Cohesion: 0.11
Nodes (8): can_open(), visible_clause(), search(), _snippet(), safe_snippet(), search(), to_fts_query(), test_snippet_escapes_html()

### Community 21 - "RagSearch"
Cohesion: 0.24
Nodes (7): write_master_secret(), client(), client(), test_setup_code_guards_a_public_fresh_install(), _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app()

### Community 22 - "RagSearch"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 23 - "package.json"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 24 - "App.tsx"
Cohesion: 0.15
Nodes (19): AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, AuditVerify, PAGES, OutcomeBadge(), shortHash() (+11 more)

### Community 25 - "classify.py"
Cohesion: 0.13
Nodes (14): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, ports (+6 more)

### Community 26 - "caddy"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 27 - "LlmGuard"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 28 - "updates"
Cohesion: 0.18
Nodes (11): delete_request(), proofs_run(), upload(), Audit (admin), Auth, Config, Employees, Feature-gated (404 when the flag is off) (+3 more)

### Community 29 - "README.md"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 30 - "Kavach HTTP API (v1)"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 31 - "RagSearch"
Cohesion: 0.08
Nodes (8): chunks(), _int(), _key(), LoadMeter, mask(), RagConfig, RagSearch, TTLCache

### Community 32 - "test_email_otp.py"
Cohesion: 0.29
Nodes (4): graphify (repo knowledge graph), Working on this repo, Chat log, Master prompt (owner's brief)

### Community 33 - "steps"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 34 - "test_units.py"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 35 - "Settings"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 36 - "test_progress.py"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 37 - "Settings"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 38 - "crypto.py"
Cohesion: 0.22
Nodes (8): Access control, Audit log, Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production, Where the keys are

### Community 39 - "auth.tsx"
Cohesion: 0.38
Nodes (7): _active_admins(), create_user(), _employee_exists(), list_users(), _role_exists(), update_user(), _user_json()

### Community 40 - "ci.yml"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 41 - "crypto.py"
Cohesion: 0.16
Nodes (13): AppConfig, onApiError(), SignIn, tokenStore, User, AuthProvider(), AuthState, Ctx (+5 more)

### Community 42 - "load_demo.py"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 43 - "oracle-cloud-init.yaml"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 44 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 45 - "Security note"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes (optional, `email_otp`), Update

### Community 46 - "config.py"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 47 - "audit"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 48 - "BrandCard.tsx"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 49 - "vault.py"
Cohesion: 0.50
Nodes (3): feature(), require(), dep()

### Community 50 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 51 - "api"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 52 - "GeminiQueryEmbedder"
Cohesion: 0.67
Nodes (3): Build, Finale checklist, Owner (manual)

### Community 53 - "classify.py"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_lockout_after_five_failures_and_admin_reset_unlocks(), test_non_admin_cannot_manage_people() (+2 more)

### Community 55 - "Progress.tsx"
Cohesion: 0.13
Nodes (25): Milestone, Progress, PROGRESS_EVENT, ProgressTask, Celebration(), Ctx, ProgressCtx, ProgressProvider() (+17 more)

### Community 56 - "load_demo.py"
Cohesion: 0.36
Nodes (6): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_off_by_default()

### Community 57 - "People"
Cohesion: 0.14
Nodes (15): shannon_entropy(), download(), list_documents(), retype(), _serve(), vault_proof(), view(), visible_doc() (+7 more)

### Community 58 - "Layout.tsx"
Cohesion: 0.17
Nodes (17): AccessEntry, App(), ActionBadge(), RoleBadge(), AccountMenu(), ANCHOR, GuideButton(), initials() (+9 more)

### Community 59 - "session_or_code"
Cohesion: 0.22
Nodes (11): hash_password(), issue_token(), password_problem(), change_password(), load_user_or_401(), login(), otp_verify(), reset_password() (+3 more)

### Community 60 - "doc_types"
Cohesion: 0.40
Nodes (5): _company(), config(), create_type(), list_types(), doc_types()

### Community 61 - "Database"
Cohesion: 0.26
Nodes (4): Database, seed_config(), seed_people(), crypto_shred()

## Knowledge Gaps
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `vault.py`, `Settings`, `test_rag.py`, `test_rag.py`, `web/package.json`, `Kavach pricing research (4 Dec 2026)`, `analyze`, `main.py`, `test_rag.py`, `rag.py`, `RagSearch`, `updates`, `RagSearch`, `Settings`, `auth.tsx`, `vault.py`, `classify.py`, `load_demo.py`, `People`, `session_or_code`, `doc_types`, `Database`, `read_master_secret`, `_root_file`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `create_app()` (e.g. with `.record()` and `Settings`) actually correct?**
  _`create_app()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `vault.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05737234652897304 - nodes in this community are weakly interconnected._
- **Why does `main()` connect `test_rag.py` to `vault.py`, `test_email_otp.py`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
- **Are the 29 inferred relationships involving `Database` (e.g. with `authenticate()` and `can_open()`) actually correct?**
  _`Database` has 29 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_proofs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07758031442241968 - nodes in this community are weakly interconnected._
- **Why does `Working on this repo` connect `test_email_otp.py` to `test_rag.py`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._