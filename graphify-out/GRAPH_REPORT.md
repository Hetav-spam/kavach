# Graph Report - kavach  (2026-12-05)

## Corpus Check
- 113 files · ~70,219 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1124 nodes · 2628 edges · 58 communities (57 shown, 1 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 158 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `78595b27`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_proofs.py
- with
- create_app
- Demo runbook (finale, 5 Dec 2026)
- ocr.py
- auth.py
- web/package.json
- kavach
- App.tsx
- main.py
- Documents.tsx
- Kavach pricing research (4 Dec 2026)
- Settings
- api.ts
- App.tsx
- package.json
- compilerOptions
- test_accounts.py
- CLAUDE.md
- analyze
- Progress.tsx
- Database
- classify.py
- scripts
- updates
- tasks
- pnpm-workspace.yaml
- pages.ts
- ci.yml
- crypto.py
- audit.py
- api
- Kavach HTTP API (v1)
- Kavach vs Invaq: production gap review (4 Dec 2026)
- steps
- vault.py
- on
- Search.tsx
- auth.tsx
- search.py
- caddy
- audit
- with
- People
- test_email_otp.py
- README.md
- test_progress.py
- BrandCard.tsx
- oracle-cloud-init.yaml
- Security note
- Launch checklist: everything before Kavach goes to a paying company
- Architecture
- Deploy the public install (kavach.vaquah.in), ₹0/month
- Master plan
- Finale checklist
- InstallApp.tsx
- seen_today
- feature

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 101 edges
2. `Database` - 48 edges
3. `useAuth()` - 43 edges
4. `react` - 34 edges
5. `Settings` - 32 edges
6. `store()` - 28 edges
7. `lucide-react` - 28 edges
8. `KeyRing` - 24 edges
9. `run_all()` - 24 edges
10. `esc()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Audit (admin)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `my_access()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (58 total, 1 thin omitted)

### Community 0 - "test_proofs.py"
Cohesion: 0.10
Nodes (27): mask_ids(), aadhaar(), verhoeff_ok(), docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index() (+19 more)

### Community 1 - "with"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 2 - "create_app"
Cohesion: 0.07
Nodes (24): create_app(), _active_admins(), approve(), _company(), config(), create_type(), current_user(), dashboard() (+16 more)

### Community 3 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 4 - "ocr.py"
Cohesion: 0.10
Nodes (17): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+9 more)

### Community 5 - "auth.py"
Cohesion: 0.10
Nodes (18): now_iso(), authenticate(), hash_password(), issue_token(), load_user(), LoginRefused, password_problem(), user_from_token() (+10 more)

### Community 6 - "web/package.json"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+26 more)

### Community 7 - "kavach"
Cohesion: 0.05
Nodes (38): keygen, GEMINI_API_KEY, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, KAVACH_SEED_DEMO, KAVACH_SETUP_CODE, KAVACH_SMTP_FROM (+30 more)

### Community 8 - "App.tsx"
Cohesion: 0.12
Nodes (22): ApiError, App(), PAGES, OtpPending, useAuth(), useNav(), ShieldIcon(), StackedLogo() (+14 more)

### Community 9 - "main.py"
Cohesion: 0.12
Nodes (14): DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody, OtpResendBody, PasswordBody (+6 more)

### Community 10 - "Documents.tsx"
Cohesion: 0.18
Nodes (18): api, KDocument, DocumentViewer(), download(), kindOf(), Preview, downloadDocument(), saveBlob() (+10 more)

### Community 11 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 12 - "Settings"
Cohesion: 0.14
Nodes (14): Settings, login(), email_for(), session_or_code(), device_trusted(), _digest(), _mail_code(), mask_email() (+6 more)

### Community 13 - "api.ts"
Cohesion: 0.10
Nodes (22): Account, asList(), AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DemoLogin, errorMessage() (+14 more)

### Community 14 - "App.tsx"
Cohesion: 0.12
Nodes (23): AccessEntry, AUDIT_ACTIONS, AuditPage, AuditVerify, DeletionRequest, DocTypeDef, Role, SearchScope (+15 more)

### Community 15 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 16 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 17 - "test_accounts.py"
Cohesion: 0.27
Nodes (11): client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_lockout_after_five_failures_and_admin_reset_unlocks() (+3 more)

### Community 18 - "CLAUDE.md"
Cohesion: 0.29
Nodes (4): graphify (repo knowledge graph), Working on this repo, Chat log, Master prompt (owner's brief)

### Community 19 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 20 - "Progress.tsx"
Cohesion: 0.05
Nodes (72): Milestone, Progress, PROGRESS_EVENT, ProgressTask, Article, ARTICLES, runs(), findAnchor() (+64 more)

### Community 21 - "Database"
Cohesion: 0.15
Nodes (18): can_open(), User, visible_clause(), Database, _all_passed(), compute(), _count(), _first() (+10 more)

### Community 22 - "classify.py"
Cohesion: 0.41
Nodes (8): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), test_provider_switch()

### Community 23 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 24 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 25 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 27 - "pages.ts"
Cohesion: 0.08
Nodes (64): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+56 more)

### Community 28 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 29 - "crypto.py"
Cohesion: 0.12
Nodes (12): decrypt_file(), encrypt_file(), generate_master_secret(), _hkdf(), KeyRing, shannon_entropy(), WrappedKey, run_all() (+4 more)

### Community 30 - "audit.py"
Cohesion: 0.15
Nodes (5): AuditLog, _entry_hash(), load_samples(), seed_config(), crypto_shred()

### Community 31 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 32 - "Kavach HTTP API (v1)"
Cohesion: 0.11
Nodes (20): delete_request(), download(), list_documents(), retype(), search(), _serve(), upload(), vault_proof() (+12 more)

### Community 33 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 34 - "steps"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 35 - "vault.py"
Cohesion: 0.10
Nodes (9): _default_key_file(), _features(), load_settings(), sniff_mime(), _safe_name(), store(), Stored, VaultError (+1 more)

### Community 36 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 37 - "Search.tsx"
Cohesion: 0.15
Nodes (17): Employee, SearchResponse, UploadResult, ACTION_GROUP, ScanBadge(), TypeBadge(), sourceLabel(), EXAMPLES (+9 more)

### Community 38 - "auth.tsx"
Cohesion: 0.16
Nodes (13): AppConfig, onApiError(), SignIn, tokenStore, User, AuthProvider(), AuthState, Ctx (+5 more)

### Community 39 - "search.py"
Cohesion: 0.31
Nodes (5): safe_snippet(), search(), to_fts_query(), test_fts_query_is_safe(), test_snippet_escapes_html()

### Community 40 - "caddy"
Cohesion: 0.13
Nodes (14): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, ports (+6 more)

### Community 41 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 42 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 43 - "People"
Cohesion: 0.48
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 44 - "test_email_otp.py"
Cohesion: 0.20
Nodes (6): client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 45 - "README.md"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 46 - "test_progress.py"
Cohesion: 0.15
Nodes (13): read_master_secret(), write_master_secret(), test_setup_code_guards_a_public_fresh_install(), client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health() (+5 more)

### Community 47 - "BrandCard.tsx"
Cohesion: 0.53
Nodes (5): BrandCard(), Fact, useChainCheck(), useProtectionFacts(), formatTime()

### Community 48 - "oracle-cloud-init.yaml"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 49 - "Security note"
Cohesion: 0.22
Nodes (8): Access control, Audit log, Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production, Where the keys are

### Community 50 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.29
Nodes (7): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Launch checklist: everything before Kavach goes to a paying company

### Community 51 - "Architecture"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 52 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes (optional, `email_otp`), Update

### Community 53 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 54 - "Finale checklist"
Cohesion: 0.67
Nodes (3): Build, Finale checklist, Owner (manual)

### Community 55 - "InstallApp.tsx"
Cohesion: 0.60
Nodes (4): InstallApp(), InstallPrompt, ios(), standalone()

### Community 56 - "seen_today"
Cohesion: 0.50
Nodes (3): audit_verify(), my_access(), seen_today()

### Community 57 - "feature"
Cohesion: 0.50
Nodes (3): feature(), require(), dep()

## Knowledge Gaps
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `Kavach HTTP API (v1)`, `test_proofs.py`, `vault.py`, `ocr.py`, `auth.py`, `main.py`, `Settings`, `test_email_otp.py`, `test_progress.py`, `test_accounts.py`, `Database`, `classify.py`, `seen_today`, `feature`, `crypto.py`, `audit.py`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `create_app()` (e.g. with `Settings` and `lifespan()`) actually correct?**
  _`create_app()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_proofs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09878048780487805 - nodes in this community are weakly interconnected._
- **Why does `main()` connect `ocr.py` to `CLAUDE.md`, `vault.py`, `audit.py`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `create_app` be split into smaller, more focused modules?**
  _Cohesion score 0.07254623044096728 - nodes in this community are weakly interconnected._
- **Why does `Working on this repo` connect `CLAUDE.md` to `ocr.py`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._