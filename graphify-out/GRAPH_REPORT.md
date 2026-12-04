# Graph Report - kavach  (2026-12-04)

## Corpus Check
- 81 files · ~38,338 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .example 1, .ini 1)

## Summary
- 790 nodes · 1698 edges · 41 communities (38 shown, 3 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 92 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `64a60c2f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_proofs.py
- with
- create_app
- Kavach HTTP API (v1)
- ocr.py
- audit.py
- web/package.json
- kavach
- App.tsx
- main.py
- Documents.tsx
- Kavach pricing research (4 Dec 2026)
- vault.py
- api.ts
- Audit.tsx
- package.json
- compilerOptions
- auth.tsx
- CLAUDE.md
- analyze
- seed.py
- auth.py
- Database
- scripts
- updates
- tasks
- pnpm-workspace.yaml
- _serve
- ci.yml
- create_user
- Kavach HTTP API (v1)
- api
- People
- Kavach vs Invaq: production gap review (4 Dec 2026)
- steps
- on
- feature
- purge_expired
- web
- shannon_entropy

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 87 edges
2. `Database` - 30 edges
3. `store()` - 28 edges
4. `useAuth()` - 26 edges
5. `KeyRing` - 24 edges
6. `react` - 24 edges
7. `PageHeader()` - 23 edges
8. `run_all()` - 23 edges
9. `lucide-react` - 21 edges
10. `Settings` - 19 edges

## Surprising Connections (you probably didn't know these)
- `Final-round changes: ready to switch on` --references--> `my_access()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Audit (admin)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (41 total, 3 thin omitted)

### Community 0 - "test_proofs.py"
Cohesion: 0.09
Nodes (35): write_master_secret(), client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo() (+27 more)

### Community 1 - "with"
Cohesion: 0.17
Nodes (16): steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, name, run (+8 more)

### Community 2 - "create_app"
Cohesion: 0.09
Nodes (10): create_app(), approve(), _company(), config(), create_type(), current_user(), _decide(), list_types() (+2 more)

### Community 3 - "Kavach HTTP API (v1)"
Cohesion: 0.06
Nodes (26): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices, Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026) (+18 more)

### Community 4 - "ocr.py"
Cohesion: 0.10
Nodes (17): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+9 more)

### Community 5 - "audit.py"
Cohesion: 0.21
Nodes (4): AuditLog, now_iso(), KeyRing, load_samples()

### Community 6 - "web/package.json"
Cohesion: 0.08
Nodes (29): dependencies, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/react@^19.3.3, @types/react-dom@^19.3.0, typescript@^7.0.2 (+21 more)

### Community 7 - "kavach"
Cohesion: 0.06
Nodes (31): keygen, GEMINI_API_KEY, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, KAVACH_SEED_DEMO, OLLAMA_API_KEY, OLLAMA_MODEL (+23 more)

### Community 8 - "App.tsx"
Cohesion: 0.19
Nodes (17): App(), PAGES, useAuth(), Layout(), NavItem, useNav(), ShieldIcon(), Wordmark() (+9 more)

### Community 9 - "main.py"
Cohesion: 0.11
Nodes (12): DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, PasswordBody, ResetBody, RetypeBody (+4 more)

### Community 10 - "Documents.tsx"
Cohesion: 0.11
Nodes (34): api, asList(), KDocument, qs(), SearchResponse, UploadResult, ACTION_GROUP, ScanBadge() (+26 more)

### Community 11 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.08
Nodes (23): 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting, 3.3 Payments and app stores, 3.4 Other fixed costs (per month, ex-GST), 3. Unit costs (inputs) (+15 more)

### Community 12 - "vault.py"
Cohesion: 0.06
Nodes (34): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), _default_key_file() (+26 more)

### Community 13 - "api.ts"
Cohesion: 0.09
Nodes (26): Account, ApiError, AppConfig, AuditEntry, Checkpoint, Classification, DemoLogin, Employee (+18 more)

### Community 14 - "Audit.tsx"
Cohesion: 0.15
Nodes (17): AccessEntry, AUDIT_ACTIONS, AuditPage, AuditVerify, DeletionRequest, ProofRun, ActionBadge(), RoleBadge() (+9 more)

### Community 15 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 16 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 17 - "auth.tsx"
Cohesion: 0.12
Nodes (15): DocTypeDef, Role, SearchScope, Ctx, Kind, ToastApi, ToastItem, ToastProvider() (+7 more)

### Community 18 - "CLAUDE.md"
Cohesion: 0.10
Nodes (18): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023) (+10 more)

### Community 19 - "analyze"
Cohesion: 0.08
Nodes (25): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+17 more)

### Community 20 - "seed.py"
Cohesion: 0.27
Nodes (5): _entry_hash(), hash_password(), summary(), seed_config(), seed_people()

### Community 21 - "auth.py"
Cohesion: 0.14
Nodes (11): authenticate(), issue_token(), load_user(), LoginRefused, password_problem(), User, user_from_token(), change_password() (+3 more)

### Community 22 - "Database"
Cohesion: 0.15
Nodes (9): can_open(), visible_clause(), decrypt_file(), Database, _result(), run_all(), search(), to_fts_query() (+1 more)

### Community 23 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 24 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 25 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 27 - "_serve"
Cohesion: 0.21
Nodes (12): delete_request(), download(), list_documents(), retype(), search(), _serve(), upload(), view() (+4 more)

### Community 28 - "ci.yml"
Cohesion: 0.17
Nodes (11): name, runs-on, timeout-minutes, concurrency, cancel-in-progress, group, jobs, audit (+3 more)

### Community 29 - "create_user"
Cohesion: 0.32
Nodes (8): _active_admins(), create_user(), _employee_exists(), list_users(), reset_password(), _role_exists(), update_user(), _user_json()

### Community 30 - "Kavach HTTP API (v1)"
Cohesion: 0.25
Nodes (8): proofs_run(), Auth, Config, Employees, Feature-gated (404 when the flag is off), Kavach HTTP API (v1), People (`admin.manage`), Search

### Community 31 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 32 - "People"
Cohesion: 0.53
Nodes (5): People(), addEmployee(), addUser(), run(), transfer()

### Community 33 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 34 - "steps"
Cohesion: 0.33
Nodes (6): name, runs-on, steps, timeout-minutes, docker, if

### Community 36 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 37 - "feature"
Cohesion: 0.50
Nodes (3): feature(), require(), dep()

### Community 38 - "purge_expired"
Cohesion: 0.50
Nodes (4): lifespan(), purge_expired(), _retention_loop(), retention_purge()

### Community 39 - "web"
Cohesion: 0.50
Nodes (4): web, name, runs-on, timeout-minutes

## Knowledge Gaps
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_proofs.py`, `ocr.py`, `audit.py`, `feature`, `purge_expired`, `shannon_entropy`, `main.py`, `vault.py`, `seed.py`, `auth.py`, `Database`, `_serve`, `create_user`, `Kavach HTTP API (v1)`?**
  _High betweenness centrality (0.085) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `create_app()` (e.g. with `LoginRefused` and `User`) actually correct?**
  _`create_app()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_proofs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09219858156028368 - nodes in this community are weakly interconnected._
- **Why does `Kavach HTTP API (v1)` connect `Kavach HTTP API (v1)` to `_serve`, `Kavach HTTP API (v1)`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `create_app` be split into smaller, more focused modules?**
  _Cohesion score 0.09 - nodes in this community are weakly interconnected._
- **Why does `main()` connect `ocr.py` to `CLAUDE.md`, `audit.py`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._