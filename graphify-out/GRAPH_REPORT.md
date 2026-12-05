# Graph Report - kavach  (2026-12-05)

## Corpus Check
- 109 files · ~65,434 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1062 nodes · 2448 edges · 55 communities (54 shown, 1 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 141 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d42aa0ce`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_proofs.py
- with
- create_app
- Demo runbook (finale, 5 Dec 2026)
- samples_gen.py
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
- KeyRing
- api
- now_iso
- Kavach vs Invaq: production gap review (4 Dec 2026)
- steps
- vault.py
- on
- Layout.tsx
- auth.tsx
- proofs.py
- caddy
- audit
- with
- People
- KeyRing
- README.md
- write_master_secret
- test_progress.py
- oracle-cloud-init.yaml
- Security note
- Launch checklist: everything before Kavach goes to a paying company
- Architecture
- Deploy the public install (kavach.vaquah.in), ₹0/month
- Master plan
- Finale checklist

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 93 edges
2. `Database` - 43 edges
3. `useAuth()` - 41 edges
4. `react` - 32 edges
5. `store()` - 28 edges
6. `lucide-react` - 25 edges
7. `Settings` - 24 edges
8. `KeyRing` - 24 edges
9. `run_all()` - 24 edges
10. `Documents()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `my_access()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_decide()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `store()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/vault.py

## Import Cycles
- None detected.

## Communities (55 total, 1 thin omitted)

### Community 0 - "test_proofs.py"
Cohesion: 0.07
Nodes (39): health(), lifespan(), purge_expired(), _retention_loop(), retention_purge(), _docx(), extract(), Extracted (+31 more)

### Community 1 - "with"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 2 - "create_app"
Cohesion: 0.06
Nodes (35): now_iso(), create_app(), _active_admins(), approve(), _company(), config(), create_type(), create_user() (+27 more)

### Community 3 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 4 - "samples_gen.py"
Cohesion: 0.20
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 5 - "auth.py"
Cohesion: 0.11
Nodes (13): authenticate(), hash_password(), issue_token(), LoginRefused, password_problem(), user_from_token(), change_password(), current_user() (+5 more)

### Community 6 - "web/package.json"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+26 more)

### Community 7 - "kavach"
Cohesion: 0.06
Nodes (32): keygen, GEMINI_API_KEY, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, KAVACH_SEED_DEMO, KAVACH_SETUP_CODE, OLLAMA_API_KEY (+24 more)

### Community 8 - "App.tsx"
Cohesion: 0.14
Nodes (16): ApiError, App(), PAGES, useAuth(), Layout(), useNav(), ShieldIcon(), StackedLogo() (+8 more)

### Community 9 - "main.py"
Cohesion: 0.10
Nodes (12): DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, PasswordBody, ResetBody, RetypeBody (+4 more)

### Community 10 - "Documents.tsx"
Cohesion: 0.11
Nodes (36): api, Employee, KDocument, SearchResponse, UploadResult, ACTION_GROUP, ScanBadge(), TypeBadge() (+28 more)

### Community 11 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 12 - "Settings"
Cohesion: 0.23
Nodes (5): _default_key_file(), _features(), load_settings(), Settings, crypto_shred()

### Community 13 - "api.ts"
Cohesion: 0.09
Nodes (25): AccessEntry, Account, asList(), AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest (+17 more)

### Community 14 - "App.tsx"
Cohesion: 0.18
Nodes (17): AUDIT_ACTIONS, AuditPage, DocTypeDef, ActionBadge(), PageHeader(), SkeletonRows(), useDelayed(), useToast() (+9 more)

### Community 15 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 16 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 17 - "test_accounts.py"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_lockout_after_five_failures_and_admin_reset_unlocks(), test_non_admin_cannot_manage_people() (+2 more)

### Community 18 - "CLAUDE.md"
Cohesion: 0.29
Nodes (4): graphify (repo knowledge graph), Working on this repo, Chat log, Master prompt (owner's brief)

### Community 19 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 20 - "Progress.tsx"
Cohesion: 0.06
Nodes (62): Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, Article, ARTICLES, runs() (+54 more)

### Community 21 - "Database"
Cohesion: 0.14
Nodes (21): can_open(), User, visible_clause(), Database, audit_verify(), my_access(), _all_passed(), compute() (+13 more)

### Community 22 - "classify.py"
Cohesion: 0.49
Nodes (7): by_gemini(), by_ollama(), Classification, classify(), _pick(), _prompt(), test_provider_switch()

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
Nodes (8): encrypt_file(), generate_master_secret(), safe_snippet(), to_fts_query(), test_fts_query_is_safe(), test_other_master_cannot_unwrap(), test_rules_pick_best_and_tie_defers(), test_snippet_escapes_html()

### Community 30 - "KeyRing"
Cohesion: 0.17
Nodes (3): AuditLog, _entry_hash(), load_samples()

### Community 31 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 32 - "now_iso"
Cohesion: 0.25
Nodes (7): Auth, Config, Employees, Feature-gated (404 when the flag is off), Kavach HTTP API (v1), People (`admin.manage`), Search

### Community 33 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 34 - "steps"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 35 - "vault.py"
Cohesion: 0.16
Nodes (9): mask_ids(), aadhaar(), verhoeff_ok(), sniff_mime(), _safe_name(), store(), Stored, VaultError (+1 more)

### Community 36 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 37 - "Layout.tsx"
Cohesion: 0.25
Nodes (11): RoleBadge(), AccountMenu(), ANCHOR, GuideButton(), initials(), phoneTabs(), QuickSearch(), roleLine() (+3 more)

### Community 38 - "auth.tsx"
Cohesion: 0.12
Nodes (18): AppConfig, AuditVerify, onApiError(), tokenStore, User, AuthProvider(), AuthState, Ctx (+10 more)

### Community 39 - "proofs.py"
Cohesion: 0.20
Nodes (9): load_user(), by_rules(), decrypt_file(), shannon_entropy(), _result(), run_all(), summary(), search() (+1 more)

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
Cohesion: 0.53
Nodes (5): People(), addEmployee(), addUser(), run(), transfer()

### Community 44 - "KeyRing"
Cohesion: 0.22
Nodes (5): _hkdf(), KeyRing, WrappedKey, open_plaintext(), test_wrap_roundtrip_and_binding()

### Community 45 - "README.md"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 46 - "write_master_secret"
Cohesion: 0.21
Nodes (7): read_master_secret(), write_master_secret(), client(), test_setup_code_guards_a_public_fresh_install(), _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app()

### Community 47 - "test_progress.py"
Cohesion: 0.31
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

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
Cohesion: 0.40
Nodes (5): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Update

### Community 53 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 54 - "Finale checklist"
Cohesion: 0.67
Nodes (3): Build, Finale checklist, Owner (manual)

## Knowledge Gaps
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_proofs.py`, `auth.py`, `proofs.py`, `main.py`, `Settings`, `KeyRing`, `write_master_secret`, `test_progress.py`, `test_accounts.py`, `Database`, `KeyRing`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `create_app()` (e.g. with `Settings` and `lifespan()`) actually correct?**
  _`create_app()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_proofs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0701344243132671 - nodes in this community are weakly interconnected._
- **Why does `main()` connect `samples_gen.py` to `CLAUDE.md`, `KeyRing`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `create_app` be split into smaller, more focused modules?**
  _Cohesion score 0.06108597285067873 - nodes in this community are weakly interconnected._
- **Why does `Working on this repo` connect `CLAUDE.md` to `samples_gen.py`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._