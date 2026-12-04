# Graph Report - kavach  (2026-12-04)

## Corpus Check
- 95 files · ~54,152 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 5, .example 1, .ini 1)

## Summary
- 935 nodes · 2138 edges · 45 communities (43 shown, 2 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 119 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3bc9eb7a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_proofs.py
- with
- create_app
- Kavach HTTP API (v1)
- ocr.py
- proofs.py
- web/package.json
- kavach
- App.tsx
- main.py
- Documents.tsx
- Kavach pricing research (4 Dec 2026)
- vault.py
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
- Upload
- ci.yml
- crypto.py
- KeyRing
- api
- now_iso
- Kavach vs Invaq: production gap review (4 Dec 2026)
- steps
- authenticate
- on
- feature
- vault.py
- shannon_entropy
- create_user
- audit
- with
- People
- user_from_token

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 88 edges
2. `Database` - 43 edges
3. `useAuth()` - 41 edges
4. `react` - 31 edges
5. `store()` - 28 edges
6. `KeyRing` - 24 edges
7. `run_all()` - 24 edges
8. `lucide-react` - 24 edges
9. `PageHeader()` - 22 edges
10. `useToast()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_decide()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `purge_expired()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_retention_loop()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (45 total, 2 thin omitted)

### Community 0 - "test_proofs.py"
Cohesion: 0.09
Nodes (28): my_access(), mask_ids(), aadhaar(), verhoeff_ok(), docs(), env(), login(), _settings() (+20 more)

### Community 1 - "with"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 2 - "create_app"
Cohesion: 0.10
Nodes (13): create_app(), approve(), _company(), config(), create_type(), _decide(), lifespan(), list_types() (+5 more)

### Community 3 - "Kavach HTTP API (v1)"
Cohesion: 0.06
Nodes (26): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices, Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026) (+18 more)

### Community 4 - "ocr.py"
Cohesion: 0.10
Nodes (17): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+9 more)

### Community 5 - "proofs.py"
Cohesion: 0.10
Nodes (5): load_user(), LoginRefused, _result(), summary(), seed_config()

### Community 6 - "web/package.json"
Cohesion: 0.07
Nodes (33): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/react@^19.3.3 (+25 more)

### Community 7 - "kavach"
Cohesion: 0.06
Nodes (31): keygen, GEMINI_API_KEY, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, KAVACH_SEED_DEMO, OLLAMA_API_KEY, OLLAMA_MODEL (+23 more)

### Community 8 - "App.tsx"
Cohesion: 0.10
Nodes (27): App(), PAGES, useAuth(), RoleBadge(), BrandCard(), Fact, useChainCheck(), useProtectionFacts() (+19 more)

### Community 9 - "main.py"
Cohesion: 0.11
Nodes (12): DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, PasswordBody, ResetBody, RetypeBody (+4 more)

### Community 10 - "Documents.tsx"
Cohesion: 0.12
Nodes (30): api, asList(), KDocument, qs(), SearchResponse, ACTION_GROUP, ScanBadge(), TypeBadge() (+22 more)

### Community 11 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 12 - "vault.py"
Cohesion: 0.17
Nodes (8): _default_key_file(), _features(), load_settings(), Settings, WrappedKey, run_all(), crypto_shred(), open_plaintext()

### Community 13 - "api.ts"
Cohesion: 0.08
Nodes (30): Account, ApiError, AppConfig, AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DemoLogin (+22 more)

### Community 14 - "App.tsx"
Cohesion: 0.11
Nodes (27): AccessEntry, AUDIT_ACTIONS, AuditPage, AuditVerify, DeletionRequest, DocTypeDef, Role, SearchScope (+19 more)

### Community 15 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 16 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 17 - "test_accounts.py"
Cohesion: 0.14
Nodes (19): write_master_secret(), client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo() (+11 more)

### Community 18 - "CLAUDE.md"
Cohesion: 0.10
Nodes (18): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023) (+10 more)

### Community 19 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 20 - "Progress.tsx"
Cohesion: 0.05
Nodes (64): Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, findAnchor(), focusGuideButton(), Place (+56 more)

### Community 21 - "Database"
Cohesion: 0.11
Nodes (23): can_open(), User, visible_clause(), Database, audit_verify(), my_progress(), _all_passed(), compute() (+15 more)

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

### Community 27 - "Upload"
Cohesion: 0.67
Nodes (3): Upload(), onDrop(), pick()

### Community 28 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 29 - "crypto.py"
Cohesion: 0.13
Nodes (10): decrypt_file(), encrypt_file(), generate_master_secret(), read_master_secret(), to_fts_query(), test_fts_query_is_safe(), test_other_master_cannot_unwrap(), test_rules_pick_best_and_tie_defers() (+2 more)

### Community 30 - "KeyRing"
Cohesion: 0.17
Nodes (5): AuditLog, _entry_hash(), _hkdf(), KeyRing, load_samples()

### Community 31 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 32 - "now_iso"
Cohesion: 0.18
Nodes (14): now_iso(), delete_request(), proofs_run(), upload(), view(), Audit (admin), Auth, Config (+6 more)

### Community 33 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 34 - "steps"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 35 - "authenticate"
Cohesion: 0.24
Nodes (10): authenticate(), hash_password(), issue_token(), password_problem(), change_password(), load_user_or_401(), login(), reset_password() (+2 more)

### Community 36 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 37 - "feature"
Cohesion: 0.50
Nodes (3): feature(), require(), dep()

### Community 38 - "vault.py"
Cohesion: 0.29
Nodes (5): sniff_mime(), _safe_name(), store(), Stored, VaultError

### Community 39 - "shannon_entropy"
Cohesion: 0.25
Nodes (9): shannon_entropy(), download(), list_documents(), retype(), search(), _serve(), vault_proof(), visible_doc() (+1 more)

### Community 40 - "create_user"
Cohesion: 0.38
Nodes (7): _active_admins(), create_user(), _employee_exists(), list_users(), _role_exists(), update_user(), _user_json()

### Community 41 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 42 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 43 - "People"
Cohesion: 0.53
Nodes (5): People(), addEmployee(), addUser(), run(), transfer()

## Knowledge Gaps
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `now_iso`, `test_proofs.py`, `authenticate`, `ocr.py`, `proofs.py`, `feature`, `shannon_entropy`, `create_user`, `main.py`, `user_from_token`, `vault.py`, `test_accounts.py`, `Database`, `crypto.py`, `KeyRing`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `create_app()` (e.g. with `Settings` and `lifespan()`) actually correct?**
  _`create_app()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_proofs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09302325581395349 - nodes in this community are weakly interconnected._
- **Why does `Kavach HTTP API (v1)` connect `now_iso` to `Kavach HTTP API (v1)`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Are the 14 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 14 INFERRED edges - model-reasoned connections that need verification._
- **Should `create_app` be split into smaller, more focused modules?**
  _Cohesion score 0.09971509971509972 - nodes in this community are weakly interconnected._
- **Why does `main()` connect `ocr.py` to `CLAUDE.md`, `KeyRing`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._