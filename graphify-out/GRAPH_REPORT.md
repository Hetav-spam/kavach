# Graph Report - kavach  (2026-12-05)

## Corpus Check
- 106 files · ~64,022 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 5, .example 1, .ini 1)

## Summary
- 1023 nodes · 2409 edges · 45 communities (44 shown, 1 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 143 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4baa3b2b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_proofs.py
- with
- create_app
- Kavach HTTP API (v1)
- ocr.py
- auth.py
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
- pages.ts
- ci.yml
- crypto.py
- KeyRing
- api
- now_iso
- Kavach vs Invaq: production gap review (4 Dec 2026)
- steps
- test_units.py
- on
- Layout.tsx
- auth.tsx
- Proofs.tsx
- now_iso
- audit
- with
- People
- proofs.py

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 95 edges
2. `Database` - 43 edges
3. `useAuth()` - 41 edges
4. `react` - 32 edges
5. `store()` - 28 edges
6. `lucide-react` - 25 edges
7. `KeyRing` - 24 edges
8. `run_all()` - 24 edges
9. `Settings` - 23 edges
10. `PageHeader()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `my_access()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_decide()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (45 total, 1 thin omitted)

### Community 0 - "test_proofs.py"
Cohesion: 0.13
Nodes (23): docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes(), test_live_proofs_all_pass() (+15 more)

### Community 1 - "with"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 2 - "create_app"
Cohesion: 0.07
Nodes (26): shannon_entropy(), create_app(), approve(), _company(), config(), create_type(), _decide(), download() (+18 more)

### Community 3 - "Kavach HTTP API (v1)"
Cohesion: 0.06
Nodes (26): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices, Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026) (+18 more)

### Community 4 - "ocr.py"
Cohesion: 0.10
Nodes (17): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+9 more)

### Community 5 - "auth.py"
Cohesion: 0.15
Nodes (8): authenticate(), issue_token(), load_user(), LoginRefused, user_from_token(), current_user(), load_user_or_401(), login()

### Community 6 - "web/package.json"
Cohesion: 0.07
Nodes (35): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+27 more)

### Community 7 - "kavach"
Cohesion: 0.06
Nodes (31): keygen, GEMINI_API_KEY, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, KAVACH_SEED_DEMO, OLLAMA_API_KEY, OLLAMA_MODEL (+23 more)

### Community 8 - "App.tsx"
Cohesion: 0.13
Nodes (20): App(), PAGES, useAuth(), BrandCard(), Fact, useChainCheck(), useProtectionFacts(), Layout() (+12 more)

### Community 9 - "main.py"
Cohesion: 0.08
Nodes (14): read_master_secret(), DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, PasswordBody, ResetBody (+6 more)

### Community 10 - "Documents.tsx"
Cohesion: 0.10
Nodes (37): api, asList(), KDocument, qs(), SearchResponse, UploadResult, VaultProof, ACTION_GROUP (+29 more)

### Community 11 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 12 - "vault.py"
Cohesion: 0.15
Nodes (10): _default_key_file(), _features(), load_settings(), Settings, sniff_mime(), crypto_shred(), _safe_name(), store() (+2 more)

### Community 13 - "api.ts"
Cohesion: 0.09
Nodes (25): Account, ApiError, AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest, DemoLogin (+17 more)

### Community 14 - "App.tsx"
Cohesion: 0.16
Nodes (19): AccessEntry, AUDIT_ACTIONS, AuditPage, AuditVerify, ActionBadge(), RoleBadge(), PageHeader(), SkeletonRows() (+11 more)

### Community 15 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 16 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 17 - "test_accounts.py"
Cohesion: 0.12
Nodes (22): write_master_secret(), client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo() (+14 more)

### Community 18 - "CLAUDE.md"
Cohesion: 0.10
Nodes (18): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023) (+10 more)

### Community 19 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 20 - "Progress.tsx"
Cohesion: 0.07
Nodes (46): Milestone, Progress, PROGRESS_EVENT, ProgressTask, Article, ARTICLES, runs(), findAnchor() (+38 more)

### Community 21 - "Database"
Cohesion: 0.12
Nodes (22): can_open(), User, visible_clause(), Database, audit_verify(), my_access(), _all_passed(), compute() (+14 more)

### Community 22 - "classify.py"
Cohesion: 0.45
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
Nodes (63): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+55 more)

### Community 28 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 29 - "crypto.py"
Cohesion: 0.16
Nodes (4): encrypt_file(), generate_master_secret(), _hkdf(), test_other_master_cannot_unwrap()

### Community 30 - "KeyRing"
Cohesion: 0.22
Nodes (4): AuditLog, _entry_hash(), KeyRing, load_samples()

### Community 31 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 32 - "now_iso"
Cohesion: 0.18
Nodes (13): delete_request(), proofs_run(), upload(), view(), Audit (admin), Auth, Config, Documents (+5 more)

### Community 33 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 34 - "steps"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 35 - "test_units.py"
Cohesion: 0.17
Nodes (10): mask_ids(), aadhaar(), verhoeff_ok(), safe_snippet(), search(), to_fts_query(), test_fts_query_is_safe(), test_mask_ids() (+2 more)

### Community 36 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 37 - "Layout.tsx"
Cohesion: 0.17
Nodes (13): ScreenTip(), AccountMenu(), ANCHOR, GuideButton(), initials(), phoneTabs(), QuickSearch(), roleLine() (+5 more)

### Community 38 - "auth.tsx"
Cohesion: 0.16
Nodes (12): AppConfig, onApiError(), tokenStore, User, AuthProvider(), AuthState, Ctx, Ctx (+4 more)

### Community 39 - "Proofs.tsx"
Cohesion: 0.26
Nodes (13): GuideDrawer(), useProgress(), HealthChecks(), HealthRing(), healthSentence(), MILESTONE_ICON, Milestones(), SetupChecklist() (+5 more)

### Community 40 - "now_iso"
Cohesion: 0.17
Nodes (13): now_iso(), hash_password(), password_problem(), _active_admins(), change_password(), create_user(), _employee_exists(), list_users() (+5 more)

### Community 41 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 42 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 43 - "People"
Cohesion: 0.53
Nodes (5): People(), addEmployee(), addUser(), run(), transfer()

### Community 44 - "proofs.py"
Cohesion: 0.22
Nodes (7): decrypt_file(), WrappedKey, _result(), run_all(), summary(), open_plaintext(), test_wrap_roundtrip_and_binding()

## Knowledge Gaps
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `now_iso`, `test_proofs.py`, `test_units.py`, `ocr.py`, `auth.py`, `now_iso`, `main.py`, `vault.py`, `proofs.py`, `test_accounts.py`, `Database`, `KeyRing`?**
  _High betweenness centrality (0.084) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `create_app()` (e.g. with `LoginRefused` and `User`) actually correct?**
  _`create_app()` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_proofs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13012477718360071 - nodes in this community are weakly interconnected._
- **Why does `react` connect `App.tsx` to `Layout.tsx`, `auth.tsx`, `web/package.json`, `App.tsx`, `Proofs.tsx`, `Documents.tsx`, `api.ts`, `Progress.tsx`, `pages.ts`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `create_app` be split into smaller, more focused modules?**
  _Cohesion score 0.06968641114982578 - nodes in this community are weakly interconnected._
- **Why does `Kavach HTTP API (v1)` connect `now_iso` to `Kavach HTTP API (v1)`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._