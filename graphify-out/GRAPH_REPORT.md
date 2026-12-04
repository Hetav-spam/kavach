# Graph Report - kavach  (2026-12-04)

## Corpus Check
- 84 files · ~45,153 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 5, .example 1, .ini 1)

## Summary
- 830 nodes · 1776 edges · 43 communities (42 shown, 1 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 104 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b7607c79`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_proofs.py
- with
- create_app
- Kavach HTTP API (v1)
- ocr.py
- Database
- web/package.json
- kavach
- App.tsx
- main.py
- Documents.tsx
- Kavach pricing research (4 Dec 2026)
- vault.py
- api.ts
- PageHeader
- package.json
- compilerOptions
- auth.tsx
- CLAUDE.md
- analyze
- proofs.py
- auth.py
- test_units.py
- scripts
- updates
- tasks
- pnpm-workspace.yaml
- _serve
- ci.yml
- create_user
- run_all
- api
- People
- Kavach vs Invaq: production gap review (4 Dec 2026)
- steps
- shannon_entropy
- on
- feature
- Proofs.tsx
- crypto.py
- config.py
- audit
- with

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 85 edges
2. `useAuth()` - 31 edges
3. `Database` - 30 edges
4. `store()` - 28 edges
5. `react` - 25 edges
6. `KeyRing` - 24 edges
7. `run_all()` - 24 edges
8. `PageHeader()` - 22 edges
9. `lucide-react` - 20 edges
10. `Settings` - 19 edges

## Surprising Connections (you probably didn't know these)
- `Final-round changes: ready to switch on` --references--> `my_access()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_decide()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `purge_expired()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (43 total, 1 thin omitted)

### Community 0 - "test_proofs.py"
Cohesion: 0.09
Nodes (35): write_master_secret(), client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo() (+27 more)

### Community 1 - "with"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 2 - "create_app"
Cohesion: 0.10
Nodes (11): create_app(), approve(), _company(), config(), _decide(), lifespan(), my_access(), purge_expired() (+3 more)

### Community 3 - "Kavach HTTP API (v1)"
Cohesion: 0.06
Nodes (26): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices, Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026) (+18 more)

### Community 4 - "ocr.py"
Cohesion: 0.10
Nodes (17): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+9 more)

### Community 5 - "Database"
Cohesion: 0.16
Nodes (5): hash_password(), Database, seed_config(), seed_people(), crypto_shred()

### Community 6 - "web/package.json"
Cohesion: 0.07
Nodes (33): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/react@^19.3.3 (+25 more)

### Community 7 - "kavach"
Cohesion: 0.06
Nodes (31): keygen, GEMINI_API_KEY, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, KAVACH_SEED_DEMO, OLLAMA_API_KEY, OLLAMA_MODEL (+23 more)

### Community 8 - "App.tsx"
Cohesion: 0.09
Nodes (28): ApiError, App(), PAGES, useAuth(), Fact, useChainCheck(), useProtectionFacts(), AccountMenu() (+20 more)

### Community 9 - "main.py"
Cohesion: 0.09
Nodes (12): DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, PasswordBody, ResetBody, RetypeBody (+4 more)

### Community 10 - "Documents.tsx"
Cohesion: 0.16
Nodes (23): api, KDocument, ScanBadge(), TypeBadge(), DocumentViewer(), download(), kindOf(), Preview (+15 more)

### Community 11 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 12 - "vault.py"
Cohesion: 0.23
Nodes (7): now_iso(), encrypt_file(), sniff_mime(), _safe_name(), store(), Stored, VaultError

### Community 13 - "api.ts"
Cohesion: 0.07
Nodes (29): AccessEntry, asList(), AUDIT_ACTIONS, AuditEntry, AuditPage, AuditVerify, Checkpoint, Classification (+21 more)

### Community 14 - "PageHeader"
Cohesion: 0.17
Nodes (18): Employee, UploadResult, ACTION_GROUP, ActionBadge(), RoleBadge(), PageHeader(), formatDate(), shortHash() (+10 more)

### Community 15 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 16 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 17 - "auth.tsx"
Cohesion: 0.13
Nodes (19): AppConfig, DocTypeDef, onApiError(), tokenStore, User, AuthProvider(), AuthState, Ctx (+11 more)

### Community 18 - "CLAUDE.md"
Cohesion: 0.10
Nodes (18): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023) (+10 more)

### Community 19 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 20 - "proofs.py"
Cohesion: 0.22
Nodes (6): _entry_hash(), create_type(), list_types(), _result(), summary(), doc_types()

### Community 21 - "auth.py"
Cohesion: 0.13
Nodes (11): authenticate(), issue_token(), load_user(), LoginRefused, password_problem(), user_from_token(), change_password(), current_user() (+3 more)

### Community 22 - "test_units.py"
Cohesion: 0.11
Nodes (21): can_open(), User, visible_clause(), by_gemini(), by_ollama(), by_rules(), Classification, classify() (+13 more)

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
Cohesion: 0.18
Nodes (13): delete_request(), proofs_run(), upload(), view(), Audit (admin), Auth, Config, Documents (+5 more)

### Community 28 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 29 - "create_user"
Cohesion: 0.32
Nodes (8): _active_admins(), create_user(), _employee_exists(), list_users(), reset_password(), _role_exists(), update_user(), _user_json()

### Community 30 - "run_all"
Cohesion: 0.20
Nodes (7): decrypt_file(), _hkdf(), KeyRing, WrappedKey, run_all(), open_plaintext(), test_wrap_roundtrip_and_binding()

### Community 31 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 32 - "People"
Cohesion: 0.31
Nodes (7): Account, EMPTY_USER, People(), addEmployee(), addUser(), run(), transfer()

### Community 33 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 34 - "steps"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 35 - "shannon_entropy"
Cohesion: 0.25
Nodes (9): shannon_entropy(), download(), list_documents(), retype(), search(), _serve(), vault_proof(), visible_doc() (+1 more)

### Community 36 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 37 - "feature"
Cohesion: 0.50
Nodes (3): feature(), require(), dep()

### Community 38 - "Proofs.tsx"
Cohesion: 0.50
Nodes (3): ProofRun, BrandCard(), Proofs()

### Community 39 - "crypto.py"
Cohesion: 0.15
Nodes (3): generate_master_secret(), read_master_secret(), test_other_master_cannot_unwrap()

### Community 40 - "config.py"
Cohesion: 0.21
Nodes (6): AuditLog, _default_key_file(), _features(), load_settings(), Settings, load_samples()

### Community 41 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 42 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

## Knowledge Gaps
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_proofs.py`, `shannon_entropy`, `ocr.py`, `Database`, `feature`, `crypto.py`, `config.py`, `main.py`, `vault.py`, `proofs.py`, `auth.py`, `test_units.py`, `_serve`, `create_user`, `run_all`?**
  _High betweenness centrality (0.084) - this node is a cross-community bridge._
- **Are the 14 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 14 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_proofs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08571428571428572 - nodes in this community are weakly interconnected._
- **Why does `Kavach HTTP API (v1)` connect `_serve` to `Kavach HTTP API (v1)`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `store()` (e.g. with `upload()` and `Settings`) actually correct?**
  _`store()` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `create_app` be split into smaller, more focused modules?**
  _Cohesion score 0.09538461538461539 - nodes in this community are weakly interconnected._
- **Why does `main()` connect `ocr.py` to `config.py`, `CLAUDE.md`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._