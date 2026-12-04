# Graph Report - kavach  (2026-12-04)

## Corpus Check
- 72 files · ~31,949 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .example 1, .ini 1)

## Summary
- 662 nodes · 1439 edges · 27 communities (26 shown, 1 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 84 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `798ed855`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_proofs.py
- api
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
- crypto.py
- seed.py
- Database
- scripts
- Upload.tsx
- tasks
- pnpm-workspace.yaml
- classify.py

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 66 edges
2. `Database` - 29 edges
3. `store()` - 28 edges
4. `KeyRing` - 24 edges
5. `run_all()` - 23 edges
6. `react` - 21 edges
7. `PageHeader()` - 19 edges
8. `login()` - 18 edges
9. `useAuth()` - 18 edges
10. `lucide-react` - 18 edges

## Surprising Connections (you probably didn't know these)
- `Final-round changes: ready to switch on` --references--> `my_access()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_decide()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (27 total, 1 thin omitted)

### Community 0 - "test_proofs.py"
Cohesion: 0.13
Nodes (24): write_master_secret(), docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes() (+16 more)

### Community 1 - "api"
Cohesion: 0.05
Nodes (42): defaults, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group (+34 more)

### Community 2 - "create_app"
Cohesion: 0.06
Nodes (38): shannon_entropy(), create_app(), approve(), config(), create_type(), current_user(), _decide(), delete_request() (+30 more)

### Community 3 - "Kavach HTTP API (v1)"
Cohesion: 0.07
Nodes (25): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices, Before you leave, Clean start right before presenting, Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`) (+17 more)

### Community 4 - "ocr.py"
Cohesion: 0.10
Nodes (17): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+9 more)

### Community 5 - "audit.py"
Cohesion: 0.24
Nodes (3): AuditLog, _entry_hash(), load_samples()

### Community 6 - "web/package.json"
Cohesion: 0.08
Nodes (29): dependencies, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/react@^19.3.3, @types/react-dom@^19.3.0, typescript@^7.0.2 (+21 more)

### Community 7 - "kavach"
Cohesion: 0.06
Nodes (30): keygen, GEMINI_API_KEY, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, OLLAMA_API_KEY, OLLAMA_MODEL, OLLAMA_URL (+22 more)

### Community 8 - "App.tsx"
Cohesion: 0.18
Nodes (19): App(), PAGES, useAuth(), Layout(), NavItem, useNav(), ShieldIcon(), Wordmark() (+11 more)

### Community 9 - "main.py"
Cohesion: 0.10
Nodes (6): read_master_secret(), DeleteRequestBody, LoginBody, RetypeBody, RoleBody, TypeBody

### Community 10 - "Documents.tsx"
Cohesion: 0.15
Nodes (25): KDocument, VaultProof, ACTION_GROUP, ScanBadge(), TypeBadge(), DocumentViewer(), download(), kindOf() (+17 more)

### Community 11 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.08
Nodes (23): 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting, 3.3 Payments and app stores, 3.4 Other fixed costs (per month, ex-GST), 3. Unit costs (inputs) (+15 more)

### Community 12 - "vault.py"
Cohesion: 0.11
Nodes (15): now_iso(), _default_key_file(), _features(), load_settings(), Settings, encrypt_file(), mask_ids(), aadhaar() (+7 more)

### Community 13 - "api.ts"
Cohesion: 0.10
Nodes (21): AccessEntry, ApiError, asList(), AuditEntry, Checkpoint, Classification, DeletionRequest, DocTypeDef (+13 more)

### Community 14 - "Audit.tsx"
Cohesion: 0.19
Nodes (15): api, AUDIT_ACTIONS, AuditPage, AuditVerify, ActionBadge(), RoleBadge(), PageHeader(), formatDate() (+7 more)

### Community 15 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 16 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 17 - "auth.tsx"
Cohesion: 0.12
Nodes (17): AppConfig, onApiError(), Role, SearchScope, tokenStore, User, AuthProvider(), AuthState (+9 more)

### Community 18 - "CLAUDE.md"
Cohesion: 0.15
Nodes (11): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Decisions, Master plan (+3 more)

### Community 19 - "crypto.py"
Cohesion: 0.11
Nodes (11): decrypt_file(), generate_master_secret(), _hkdf(), KeyRing, WrappedKey, to_fts_query(), test_fts_query_is_safe(), test_mask_ids() (+3 more)

### Community 20 - "seed.py"
Cohesion: 0.22
Nodes (4): hash_password(), seed_config(), seed_people(), crypto_shred()

### Community 22 - "Database"
Cohesion: 0.13
Nodes (14): authenticate(), can_open(), issue_token(), load_user(), User, user_from_token(), visible_clause(), Database (+6 more)

### Community 23 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 24 - "Upload.tsx"
Cohesion: 0.29
Nodes (6): Employee, UploadResult, STEPS, Upload(), onDrop(), pick()

### Community 25 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 27 - "classify.py"
Cohesion: 0.27
Nodes (9): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), summary() (+1 more)

## Knowledge Gaps
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_proofs.py`, `ocr.py`, `audit.py`, `main.py`, `vault.py`, `crypto.py`, `seed.py`, `Database`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `create_app()` (e.g. with `User` and `Settings`) actually correct?**
  _`create_app()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_proofs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12605042016806722 - nodes in this community are weakly interconnected._
- **Why does `Kavach HTTP API (v1)` connect `create_app` to `Kavach HTTP API (v1)`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `Database` (e.g. with `AuditLog` and `search()`) actually correct?**
  _`Database` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `api` be split into smaller, more focused modules?**
  _Cohesion score 0.053156146179401995 - nodes in this community are weakly interconnected._
- **Are the 8 inferred relationships involving `store()` (e.g. with `upload()` and `Settings`) actually correct?**
  _`store()` has 8 INFERRED edges - model-reasoned connections that need verification._