# Graph Report - kavach  (2026-12-04)

## Corpus Check
- 90 files · ~48,138 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 5, .example 1, .ini 1)

## Summary
- 862 nodes · 1887 edges · 37 communities (36 shown, 1 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 105 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `cf8c4805`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_proofs.py
- with
- create_app
- Kavach HTTP API (v1)
- ocr.py
- db.py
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
- auth.tsx
- CLAUDE.md
- analyze
- guide.ts
- Database
- test_units.py
- scripts
- updates
- tasks
- pnpm-workspace.yaml
- Search.tsx
- ci.yml
- KeyRing
- api
- Kavach vs Invaq: production gap review (4 Dec 2026)
- steps
- on
- feature
- audit
- with

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 85 edges
2. `useAuth()` - 36 edges
3. `Database` - 30 edges
4. `store()` - 28 edges
5. `react` - 28 edges
6. `KeyRing` - 24 edges
7. `run_all()` - 24 edges
8. `PageHeader()` - 22 edges
9. `lucide-react` - 22 edges
10. `Documents()` - 19 edges

## Surprising Connections (you probably didn't know these)
- `Final-round changes: ready to switch on` --references--> `my_access()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `store()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/vault.py
- `Final-round changes: ready to switch on` --references--> `_decide()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (37 total, 1 thin omitted)

### Community 0 - "test_proofs.py"
Cohesion: 0.06
Nodes (40): encrypt_file(), generate_master_secret(), read_master_secret(), write_master_secret(), client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change() (+32 more)

### Community 1 - "with"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 2 - "create_app"
Cohesion: 0.06
Nodes (39): now_iso(), issue_token(), password_problem(), create_app(), _active_admins(), approve(), change_password(), _company() (+31 more)

### Community 3 - "Kavach HTTP API (v1)"
Cohesion: 0.05
Nodes (33): Auth, Config, Employees, Feature-gated (404 when the flag is off), Kavach HTTP API (v1), People (`admin.manage`), Search, Architecture (+25 more)

### Community 4 - "ocr.py"
Cohesion: 0.10
Nodes (17): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+9 more)

### Community 5 - "db.py"
Cohesion: 0.19
Nodes (3): hash_password(), seed_config(), seed_people()

### Community 6 - "web/package.json"
Cohesion: 0.07
Nodes (33): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/react@^19.3.3 (+25 more)

### Community 7 - "kavach"
Cohesion: 0.06
Nodes (31): keygen, GEMINI_API_KEY, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, KAVACH_SEED_DEMO, OLLAMA_API_KEY, OLLAMA_MODEL (+23 more)

### Community 8 - "App.tsx"
Cohesion: 0.10
Nodes (26): App(), useAuth(), RoleBadge(), BrandCard(), Fact, useChainCheck(), useProtectionFacts(), AccountMenu() (+18 more)

### Community 9 - "main.py"
Cohesion: 0.11
Nodes (12): DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, PasswordBody, ResetBody, RetypeBody (+4 more)

### Community 10 - "Documents.tsx"
Cohesion: 0.17
Nodes (20): api, KDocument, VaultProof, DocumentViewer(), download(), kindOf(), Preview, downloadDocument() (+12 more)

### Community 11 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 12 - "vault.py"
Cohesion: 0.13
Nodes (12): _default_key_file(), _features(), load_settings(), Settings, WrappedKey, sniff_mime(), crypto_shred(), open_plaintext() (+4 more)

### Community 13 - "api.ts"
Cohesion: 0.09
Nodes (23): AccessEntry, Account, ApiError, AuditEntry, Checkpoint, Classification, DeletionRequest, DemoLogin (+15 more)

### Community 14 - "App.tsx"
Cohesion: 0.14
Nodes (23): AUDIT_ACTIONS, AuditPage, AuditVerify, PAGES, ActionBadge(), PageHeader(), SkeletonRows(), useToast() (+15 more)

### Community 15 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 16 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 17 - "auth.tsx"
Cohesion: 0.17
Nodes (12): AppConfig, onApiError(), tokenStore, User, AuthProvider(), AuthState, Ctx, Ctx (+4 more)

### Community 18 - "CLAUDE.md"
Cohesion: 0.10
Nodes (18): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023) (+10 more)

### Community 19 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 20 - "guide.ts"
Cohesion: 0.10
Nodes (28): findAnchor(), ScreenTip(), done(), Tour(), NavItem, cache, EMPTY, GuideState (+20 more)

### Community 21 - "Database"
Cohesion: 0.09
Nodes (19): authenticate(), can_open(), load_user(), LoginRefused, User, user_from_token(), visible_clause(), decrypt_file() (+11 more)

### Community 22 - "test_units.py"
Cohesion: 0.14
Nodes (17): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), mask_ids() (+9 more)

### Community 23 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 24 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 25 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 27 - "Search.tsx"
Cohesion: 0.13
Nodes (20): asList(), Employee, qs(), SearchResponse, UploadResult, ACTION_GROUP, ScanBadge(), TypeBadge() (+12 more)

### Community 28 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 30 - "KeyRing"
Cohesion: 0.16
Nodes (5): AuditLog, _entry_hash(), _hkdf(), KeyRing, load_samples()

### Community 31 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 33 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 34 - "steps"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 36 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 37 - "feature"
Cohesion: 0.50
Nodes (3): feature(), require(), dep()

### Community 41 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 42 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

## Knowledge Gaps
- **1 isolated node(s):** `ADR-0012`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 345 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_proofs.py`, `ocr.py`, `db.py`, `feature`, `main.py`, `vault.py`, `Database`, `KeyRing`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **Are the 14 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 14 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0012` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_proofs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05879692446856626 - nodes in this community are weakly interconnected._
- **Why does `Kavach HTTP API (v1)` connect `Kavach HTTP API (v1)` to `create_app`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `store()` (e.g. with `upload()` and `Settings`) actually correct?**
  _`store()` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `create_app` be split into smaller, more focused modules?**
  _Cohesion score 0.06397306397306397 - nodes in this community are weakly interconnected._