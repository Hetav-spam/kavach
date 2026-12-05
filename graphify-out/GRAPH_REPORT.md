# Graph Report - kavach  (2026-12-05)

## Corpus Check
- 118 files · ~76,087 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1268 nodes · 2969 edges · 58 communities (56 shown, 2 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 173 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5a902266`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- KeyRing
- test_proofs.py
- useAuth
- create_app
- PageHeader
- environment
- Progress.tsx
- api.ts
- test_rag.py
- App.tsx
- test_rag.py
- User
- web/package.json
- Database
- Progress.tsx
- Kavach pricing research (4 Dec 2026)
- analyze
- main.py
- create_app
- BrandCard.tsx
- rag.py
- RagSearch
- RagSearch
- package.json
- useAuth
- classify.py
- caddy
- LlmGuard
- updates
- README.md
- Kavach HTTP API (v1)
- proofs.py
- test_email_otp.py
- steps
- test_units.py
- Settings
- test_progress.py
- Settings
- crypto.py
- auth.tsx
- ci.yml
- crypto.py
- load_demo.py
- oracle-cloud-init.yaml
- Demo runbook (finale, 5 Dec 2026)
- Security note
- config.py
- audit
- BrandCard.tsx
- vault.py
- Launch checklist: everything before Kavach goes to a paying company
- api
- GeminiQueryEmbedder
- classify.py
- Kavach vs Invaq: production gap review (4 Dec 2026)
- open_plaintext
- load_demo.py
- People

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 108 edges
2. `Database` - 50 edges
3. `useAuth()` - 43 edges
4. `Settings` - 34 edges
5. `react` - 34 edges
6. `store()` - 28 edges
7. `lucide-react` - 28 edges
8. `KeyRing` - 24 edges
9. `run_all()` - 24 edges
10. `environment` - 23 edges

## Surprising Connections (you probably didn't know these)
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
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

## Communities (58 total, 2 thin omitted)

### Community 0 - "KeyRing"
Cohesion: 0.21
Nodes (4): AuditLog, _entry_hash(), KeyRing, load_samples()

### Community 1 - "test_proofs.py"
Cohesion: 0.08
Nodes (64): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+56 more)

### Community 2 - "useAuth"
Cohesion: 0.06
Nodes (47): read_master_secret(), write_master_secret(), client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope() (+39 more)

### Community 3 - "create_app"
Cohesion: 0.11
Nodes (32): api, KDocument, SearchResponse, UploadResult, ACTION_GROUP, ScanBadge(), TypeBadge(), DocumentViewer() (+24 more)

### Community 4 - "PageHeader"
Cohesion: 0.19
Nodes (15): Account, Employee, ActionBadge(), PageHeader(), SkeletonRows(), useDelayed(), formatDate(), shortHash() (+7 more)

### Community 5 - "environment"
Cohesion: 0.11
Nodes (19): ApiError, OtpPending, InstallApp(), InstallPrompt, ios(), standalone(), ShieldIcon(), StackedLogo() (+11 more)

### Community 6 - "Progress.tsx"
Cohesion: 0.06
Nodes (58): Milestone, Progress, PROGRESS_EVENT, ProgressTask, Article, ARTICLES, runs(), BrandCard() (+50 more)

### Community 7 - "api.ts"
Cohesion: 0.07
Nodes (28): AccessEntry, asList(), AUDIT_ACTIONS, AuditEntry, AuditPage, Checkpoint, Classification, COUNTS_FOR_PROGRESS() (+20 more)

### Community 8 - "test_rag.py"
Cohesion: 0.11
Nodes (17): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+9 more)

### Community 9 - "App.tsx"
Cohesion: 0.04
Nodes (45): keygen, GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+37 more)

### Community 10 - "test_rag.py"
Cohesion: 0.06
Nodes (41): _int(), LlmGuard, Report, sanitize(), sub(), _shingles(), strip_injection(), _transport() (+33 more)

### Community 11 - "User"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+26 more)

### Community 12 - "web/package.json"
Cohesion: 0.15
Nodes (19): User, Database, audit_verify(), my_access(), _all_passed(), compute(), _count(), _first() (+11 more)

### Community 13 - "Database"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 14 - "Progress.tsx"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 15 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.12
Nodes (15): DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody, OtpResendBody, PasswordBody (+7 more)

### Community 16 - "analyze"
Cohesion: 0.10
Nodes (17): authenticate(), hash_password(), issue_token(), load_user(), LoginRefused, password_problem(), user_from_token(), change_password() (+9 more)

### Community 17 - "main.py"
Cohesion: 0.15
Nodes (11): otp_resend(), email_for(), device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend() (+3 more)

### Community 18 - "create_app"
Cohesion: 0.07
Nodes (28): create_app(), _active_admins(), approve(), _company(), config(), create_type(), create_user(), dashboard() (+20 more)

### Community 19 - "BrandCard.tsx"
Cohesion: 0.47
Nodes (5): AuditVerify, Fact, useChainCheck(), useProtectionFacts(), formatTime()

### Community 20 - "rag.py"
Cohesion: 0.13
Nodes (8): visible_clause(), list_documents(), search(), _snippet(), safe_snippet(), search(), to_fts_query(), test_snippet_escapes_html()

### Community 21 - "RagSearch"
Cohesion: 0.08
Nodes (8): chunks(), _int(), _key(), LoadMeter, mask(), RagConfig, RagSearch, TTLCache

### Community 22 - "RagSearch"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 23 - "package.json"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 24 - "useAuth"
Cohesion: 0.14
Nodes (23): App(), PAGES, useAuth(), RoleBadge(), AccountMenu(), ANCHOR, GuideButton(), initials() (+15 more)

### Community 25 - "classify.py"
Cohesion: 0.13
Nodes (14): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, ports (+6 more)

### Community 26 - "caddy"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 27 - "LlmGuard"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 28 - "updates"
Cohesion: 0.13
Nodes (18): delete_request(), download(), proofs_run(), retype(), _serve(), upload(), view(), visible_doc() (+10 more)

### Community 29 - "README.md"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 30 - "Kavach HTTP API (v1)"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 31 - "proofs.py"
Cohesion: 0.24
Nodes (6): can_open(), shannon_entropy(), vault_proof(), _result(), run_all(), summary()

### Community 32 - "test_email_otp.py"
Cohesion: 0.29
Nodes (4): graphify (repo knowledge graph), Working on this repo, Chat log, Master prompt (owner's brief)

### Community 33 - "steps"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 34 - "test_units.py"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 35 - "Settings"
Cohesion: 0.11
Nodes (12): _default_key_file(), _features(), load_settings(), Settings, crypto_shred(), client(), outbox(), _settings() (+4 more)

### Community 36 - "test_progress.py"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 37 - "Settings"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 38 - "crypto.py"
Cohesion: 0.22
Nodes (8): Access control, Audit log, Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production, Where the keys are

### Community 39 - "auth.tsx"
Cohesion: 0.13
Nodes (16): AppConfig, DocTypeDef, onApiError(), SignIn, tokenStore, User, AuthProvider(), AuthState (+8 more)

### Community 40 - "ci.yml"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 41 - "crypto.py"
Cohesion: 0.15
Nodes (7): decrypt_file(), encrypt_file(), generate_master_secret(), test_fts_query_is_safe(), test_other_master_cannot_unwrap(), test_rules_pick_best_and_tie_defers(), test_wrap_roundtrip_and_binding()

### Community 42 - "load_demo.py"
Cohesion: 0.29
Nodes (7): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Launch checklist: everything before Kavach goes to a paying company

### Community 43 - "oracle-cloud-init.yaml"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 44 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 45 - "Security note"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes (optional, `email_otp`), Update

### Community 46 - "config.py"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 47 - "audit"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 48 - "BrandCard.tsx"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 49 - "vault.py"
Cohesion: 0.21
Nodes (8): now_iso(), mask_ids(), sniff_mime(), _safe_name(), store(), Stored, VaultError, test_mask_ids()

### Community 50 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 51 - "api"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 52 - "GeminiQueryEmbedder"
Cohesion: 0.67
Nodes (3): Build, Finale checklist, Owner (manual)

### Community 53 - "classify.py"
Cohesion: 0.41
Nodes (9): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), redact() (+1 more)

### Community 55 - "open_plaintext"
Cohesion: 0.31
Nodes (3): _hkdf(), WrappedKey, open_plaintext()

### Community 57 - "People"
Cohesion: 0.48
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

## Knowledge Gaps
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `KeyRing`, `useAuth`, `Settings`, `test_rag.py`, `test_rag.py`, `web/package.json`, `Kavach pricing research (4 Dec 2026)`, `analyze`, `vault.py`, `main.py`, `rag.py`, `RagSearch`, `open_plaintext`, `updates`, `proofs.py`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `create_app()` (e.g. with `.record()` and `Settings`) actually correct?**
  _`create_app()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_proofs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07625707625707626 - nodes in this community are weakly interconnected._
- **Why does `main()` connect `test_rag.py` to `KeyRing`, `test_email_otp.py`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `useAuth` be split into smaller, more focused modules?**
  _Cohesion score 0.05839727195225917 - nodes in this community are weakly interconnected._
- **Why does `Working on this repo` connect `test_email_otp.py` to `test_rag.py`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._