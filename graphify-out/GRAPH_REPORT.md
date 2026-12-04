# Graph Report - kavach  (2026-12-04)

## Corpus Check
- 67 files · ~24,521 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .example 1, .ini 1)

## Summary
- 608 nodes · 1283 edges · 30 communities (29 shown, 1 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 75 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `05c4cc94`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_proofs.py
- api
- create_app
- Kavach HTTP API (v1)
- ocr.py
- Database
- web/package.json
- kavach
- App.tsx
- main.py
- Documents.tsx
- Search.tsx
- vault.py
- api.ts
- Audit.tsx
- package.json
- compilerOptions
- auth.tsx
- CLAUDE.md
- crypto.py
- KeyRing
- Settings
- auth.py
- scripts
- Upload.tsx
- tasks
- pnpm-workspace.yaml
- classify.py
- visible_clause
- feature

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 63 edges
2. `Database` - 26 edges
3. `store()` - 25 edges
4. `KeyRing` - 22 edges
5. `react` - 19 edges
6. `useAuth()` - 18 edges
7. `Documents()` - 16 edges
8. `lucide-react` - 16 edges
9. `Settings` - 15 edges
10. `login()` - 15 edges

## Surprising Connections (you probably didn't know these)
- `Working on this repo` --references--> `main()`  [INFERRED]
  CLAUDE.md → apps/api/kavach/samples_gen.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `_decide()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `test_new_role_and_type_without_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/tests/test_proofs.py

## Import Cycles
- None detected.

## Communities (30 total, 1 thin omitted)

### Community 0 - "test_proofs.py"
Cohesion: 0.11
Nodes (25): write_master_secret(), lifespan(), purge_expired(), _retention_loop(), retention_purge(), docs(), env(), login() (+17 more)

### Community 1 - "api"
Cohesion: 0.05
Nodes (42): defaults, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group (+34 more)

### Community 2 - "create_app"
Cohesion: 0.12
Nodes (10): shannon_entropy(), create_app(), approve(), config(), create_type(), _decide(), list_types(), reject() (+2 more)

### Community 3 - "Kavach HTTP API (v1)"
Cohesion: 0.06
Nodes (30): Auth, Config, Documents, Employees, Feature-gated (404 when the flag is off), Kavach HTTP API (v1), Search, Architecture (+22 more)

### Community 4 - "ocr.py"
Cohesion: 0.10
Nodes (17): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+9 more)

### Community 5 - "Database"
Cohesion: 0.15
Nodes (6): AuditLog, hash_password(), Database, load_samples(), seed_config(), seed_people()

### Community 6 - "web/package.json"
Cohesion: 0.08
Nodes (29): dependencies, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/react@^19.3.3, @types/react-dom@^19.3.0, typescript@^7.0.2 (+21 more)

### Community 7 - "kavach"
Cohesion: 0.06
Nodes (30): keygen, GEMINI_API_KEY, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, OLLAMA_API_KEY, OLLAMA_MODEL, OLLAMA_URL (+22 more)

### Community 8 - "App.tsx"
Cohesion: 0.17
Nodes (19): App(), PAGES, useAuth(), RoleBadge(), Layout(), NavItem, useNav(), ShieldIcon() (+11 more)

### Community 9 - "main.py"
Cohesion: 0.10
Nodes (6): read_master_secret(), DeleteRequestBody, LoginBody, RetypeBody, RoleBody, TypeBody

### Community 10 - "Documents.tsx"
Cohesion: 0.21
Nodes (15): KDocument, DocumentViewer(), download(), kindOf(), Preview, downloadDocument(), saveBlob(), Modal() (+7 more)

### Community 11 - "Search.tsx"
Cohesion: 0.16
Nodes (15): api, asList(), qs(), Role, SearchResponse, SearchScope, ScanBadge(), filenameParts() (+7 more)

### Community 12 - "vault.py"
Cohesion: 0.21
Nodes (7): _entry_hash(), now_iso(), sniff_mime(), _safe_name(), store(), Stored, VaultError

### Community 13 - "api.ts"
Cohesion: 0.12
Nodes (16): ApiError, AuditEntry, Checkpoint, Classification, DocTypeDef, Employee, errorMessage(), Features (+8 more)

### Community 14 - "Audit.tsx"
Cohesion: 0.18
Nodes (14): AUDIT_ACTIONS, AuditPage, AuditVerify, DeletionRequest, ActionBadge(), PageHeader(), useToast(), formatDate() (+6 more)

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
Cohesion: 0.15
Nodes (11): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Decisions, Master plan (+3 more)

### Community 19 - "crypto.py"
Cohesion: 0.13
Nodes (11): decrypt_file(), encrypt_file(), generate_master_secret(), search(), safe_snippet(), search(), to_fts_query(), test_fts_query_is_safe() (+3 more)

### Community 20 - "KeyRing"
Cohesion: 0.24
Nodes (4): _hkdf(), KeyRing, WrappedKey, open_plaintext()

### Community 21 - "Settings"
Cohesion: 0.21
Nodes (5): _default_key_file(), _features(), load_settings(), Settings, crypto_shred()

### Community 22 - "auth.py"
Cohesion: 0.20
Nodes (7): authenticate(), issue_token(), load_user(), User, user_from_token(), current_user(), login()

### Community 23 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 24 - "Upload.tsx"
Cohesion: 0.33
Nodes (7): ACTION_GROUP, TypeBadge(), sourceLabel(), STEPS, Upload(), onDrop(), pick()

### Community 25 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 27 - "classify.py"
Cohesion: 0.36
Nodes (9): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), test_provider_switch() (+1 more)

### Community 28 - "visible_clause"
Cohesion: 0.23
Nodes (11): visible_clause(), delete_request(), download(), list_documents(), retype(), _serve(), upload(), view() (+3 more)

### Community 29 - "feature"
Cohesion: 0.50
Nodes (3): feature(), require(), dep()

## Knowledge Gaps
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_proofs.py`, `ocr.py`, `Database`, `main.py`, `vault.py`, `crypto.py`, `KeyRing`, `Settings`, `auth.py`, `visible_clause`, `feature`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `create_app()` (e.g. with `User` and `Settings`) actually correct?**
  _`create_app()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_proofs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10793650793650794 - nodes in this community are weakly interconnected._
- **Why does `Audit (admin)` connect `visible_clause` to `Kavach HTTP API (v1)`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `api` be split into smaller, more focused modules?**
  _Cohesion score 0.053156146179401995 - nodes in this community are weakly interconnected._
- **Why does `Kavach HTTP API (v1)` connect `Kavach HTTP API (v1)` to `visible_clause`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._