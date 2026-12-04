# Graph Report - kavach  (2026-12-04)

## Corpus Check
- 66 files · ~24,028 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .example 1, .ini 1)

## Summary
- 599 nodes · 1258 edges · 27 communities (26 shown, 1 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 77 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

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
- test_units.py
- KeyRing
- Settings
- audit.py
- scripts
- Upload.tsx
- tasks
- pnpm-workspace.yaml

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 63 edges
2. `Database` - 26 edges
3. `store()` - 25 edges
4. `KeyRing` - 22 edges
5. `react` - 19 edges
6. `useAuth()` - 18 edges
7. `lucide-react` - 16 edges
8. `Documents()` - 16 edges
9. `Settings` - 15 edges
10. `login()` - 15 edges

## Surprising Connections (you probably didn't know these)
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_decide()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `purge_expired()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_retention_loop()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (27 total, 1 thin omitted)

### Community 0 - "test_proofs.py"
Cohesion: 0.07
Nodes (25): encrypt_file(), generate_master_secret(), read_master_secret(), write_master_secret(), docs(), env(), login(), _settings() (+17 more)

### Community 1 - "api"
Cohesion: 0.05
Nodes (42): defaults, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group (+34 more)

### Community 2 - "create_app"
Cohesion: 0.08
Nodes (29): now_iso(), shannon_entropy(), create_app(), approve(), config(), create_type(), _decide(), delete_request() (+21 more)

### Community 3 - "Kavach HTTP API (v1)"
Cohesion: 0.06
Nodes (30): Auth, Config, Documents, Employees, Feature-gated (404 when the flag is off), Kavach HTTP API (v1), Search, Architecture (+22 more)

### Community 4 - "ocr.py"
Cohesion: 0.12
Nodes (17): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+9 more)

### Community 5 - "Database"
Cohesion: 0.12
Nodes (11): authenticate(), hash_password(), issue_token(), load_user(), User, user_from_token(), Database, current_user() (+3 more)

### Community 6 - "web/package.json"
Cohesion: 0.08
Nodes (29): dependencies, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/react@^19.3.3, @types/react-dom@^19.3.0, typescript@^7.0.2 (+21 more)

### Community 7 - "kavach"
Cohesion: 0.07
Nodes (27): keygen, KAVACH_FEATURES, OLLAMA_API_KEY, OLLAMA_MODEL, OLLAMA_URL, depends_on, environment, extra_hosts (+19 more)

### Community 8 - "App.tsx"
Cohesion: 0.17
Nodes (19): App(), PAGES, useAuth(), RoleBadge(), Layout(), NavItem, useNav(), ShieldIcon() (+11 more)

### Community 9 - "main.py"
Cohesion: 0.10
Nodes (5): DeleteRequestBody, LoginBody, RetypeBody, RoleBody, TypeBody

### Community 10 - "Documents.tsx"
Cohesion: 0.21
Nodes (15): KDocument, DocumentViewer(), download(), kindOf(), Preview, downloadDocument(), saveBlob(), Modal() (+7 more)

### Community 11 - "Search.tsx"
Cohesion: 0.16
Nodes (15): api, asList(), qs(), Role, SearchResponse, SearchScope, ScanBadge(), filenameParts() (+7 more)

### Community 12 - "vault.py"
Cohesion: 0.22
Nodes (8): by_ollama(), Classification, classify(), sniff_mime(), _safe_name(), store(), Stored, VaultError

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

### Community 19 - "test_units.py"
Cohesion: 0.24
Nodes (8): visible_clause(), by_rules(), safe_snippet(), search(), to_fts_query(), test_fts_query_is_safe(), test_rules_pick_best_and_tie_defers(), test_snippet_escapes_html()

### Community 20 - "KeyRing"
Cohesion: 0.25
Nodes (6): decrypt_file(), _hkdf(), KeyRing, WrappedKey, open_plaintext(), test_wrap_roundtrip_and_binding()

### Community 21 - "Settings"
Cohesion: 0.23
Nodes (5): _default_key_file(), _features(), load_settings(), Settings, crypto_shred()

### Community 22 - "audit.py"
Cohesion: 0.24
Nodes (3): AuditLog, _entry_hash(), load_samples()

### Community 23 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 24 - "Upload.tsx"
Cohesion: 0.33
Nodes (7): ACTION_GROUP, TypeBadge(), sourceLabel(), STEPS, Upload(), onDrop(), pick()

### Community 25 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

## Knowledge Gaps
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_proofs.py`, `ocr.py`, `Database`, `main.py`, `vault.py`, `test_units.py`, `KeyRing`, `Settings`, `audit.py`?**
  _High betweenness centrality (0.082) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `create_app()` (e.g. with `User` and `Settings`) actually correct?**
  _`create_app()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_proofs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07183673469387755 - nodes in this community are weakly interconnected._
- **Why does `Audit (admin)` connect `create_app` to `Kavach HTTP API (v1)`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 12 INFERRED edges - model-reasoned connections that need verification._
- **Should `api` be split into smaller, more focused modules?**
  _Cohesion score 0.053156146179401995 - nodes in this community are weakly interconnected._
- **Why does `Kavach HTTP API (v1)` connect `Kavach HTTP API (v1)` to `create_app`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._