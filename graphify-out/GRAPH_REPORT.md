# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 164 files · ~92,432 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 36 file(s) not represented in the graph (top: (none) 11, .xml 10, .ico 2)

## Summary
- 1635 nodes · 3632 edges · 97 communities (76 shown, 21 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 185 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4fdb2c74`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- create_app
- test_screen_protect.py
- useAuth
- with
- environment
- test_proofs.py
- Database
- test_rag.py
- ocr.py
- Documents.tsx
- Progress.tsx
- api.ts
- auth.tsx
- proofs.py
- crypto.py
- main.py
- Kavach pricing research (4 Dec 2026)
- analyze
- guide.ts
- otp.py
- Search.tsx
- mobile/package.json
- llm_guard.py
- rag.py
- config.py
- RagSearch
- tauri.conf.json
- web/package.json
- Settings
- package.json
- native.ts
- compilerOptions
- Native apps and screenshot protection
- AuditLog
- caddy
- Audit.tsx
- updates
- README.md
- classify.py
- test_access_audit.py
- ProtectedHostViewController
- dependencies
- CLAUDE.md
- .application
- test_accounts.py
- desktop/package.json
- steps
- scripts
- test_employee_upload.py
- test_progress.py
- lib.rs
- main.tsx
- ci.yml
- How it works, in diagrams
- tasks
- CapacitorView
- auth.py
- test_audit_export.py
- ScreenGuardPlugin
- oracle-cloud-init.yaml
- Demo runbook (finale, 5 Dec 2026)
- Security note
- visible_doc
- GeminiQueryEmbedder
- protect.ts
- Launch checklist: everything before Kavach goes to a paying company
- audit
- scripts
- People
- api
- TTLCache
- default.json
- CapacitorView.swift
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- sanitize
- KavachBridgeViewController
- Architecture
- on
- SceneDelegate
- Master plan
- docker
- Package.swift
- CapApp-SPM/README.md
- pnpm-workspace.yaml
- vaqard-desktop

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 126 edges
2. `Database` - 51 edges
3. `useAuth()` - 47 edges
4. `Settings` - 42 edges
5. `react` - 38 edges
6. `lucide-react` - 31 edges
7. `User` - 28 edges
8. `store()` - 28 edges
9. `write_master_secret()` - 26 edges
10. `useToast()` - 26 edges

## Surprising Connections (you probably didn't know these)
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `What we changed` --references--> `visible_clause()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `What we changed` --references--> `visible_doc()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (97 total, 21 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.07
Nodes (67): Article, ARTICLES, runs(), SITE_JS, FAQ, Feature, featureBySlug(), FEATURES (+59 more)

### Community 1 - "create_app"
Cohesion: 0.05
Nodes (47): now_iso(), hash_password(), issue_token(), password_problem(), user_from_token(), create_app(), _active_admins(), approve() (+39 more)

### Community 2 - "test_screen_protect.py"
Cohesion: 0.05
Nodes (39): allow_event(), client_platform(), event_detail(), get_mode(), refusal(), set_mode(), viewing_allowed(), capture_event() (+31 more)

### Community 3 - "useAuth"
Cohesion: 0.10
Nodes (36): AccessEntry, Account, Employee, App(), PAGES, useAuth(), ActionBadge(), RoleBadge() (+28 more)

### Community 4 - "with"
Cohesion: 0.05
Nodes (44): name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, name (+36 more)

### Community 5 - "environment"
Cohesion: 0.04
Nodes (45): keygen, GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+37 more)

### Community 6 - "test_proofs.py"
Cohesion: 0.09
Nodes (29): my_access(), mask_ids(), aadhaar(), verhoeff_ok(), docs(), env(), login(), _settings() (+21 more)

### Community 7 - "Database"
Cohesion: 0.12
Nodes (21): authenticate(), can_open(), load_user(), User, visible_clause(), Database, _all_passed(), compute() (+13 more)

### Community 8 - "test_rag.py"
Cohesion: 0.13
Nodes (28): _generate_bodies(), _guard(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_out_of_scope_chunks_dropped_and_context_capped() (+20 more)

### Community 9 - "ocr.py"
Cohesion: 0.10
Nodes (17): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+9 more)

### Community 10 - "Documents.tsx"
Cohesion: 0.12
Nodes (26): AuditOutcome, KDocument, CopyLinkButton(), copy(), copyText(), DocumentViewer(), kindOf(), Preview (+18 more)

### Community 11 - "Progress.tsx"
Cohesion: 0.12
Nodes (30): Milestone, Progress, PROGRESS_EVENT, ProgressTask, ArticleBody(), GuideDrawer(), ICONS, Line() (+22 more)

### Community 12 - "api.ts"
Cohesion: 0.06
Nodes (34): AppConfig, AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest, DemoLogin, DocTypeDef (+26 more)

### Community 13 - "auth.tsx"
Cohesion: 0.10
Nodes (22): api, ApiError, AuditVerify, onApiError(), AuthProvider(), Ctx, OtpPending, BrandCard() (+14 more)

### Community 14 - "proofs.py"
Cohesion: 0.11
Nodes (17): decrypt_file(), generate_master_secret(), _hkdf(), KeyRing, WrappedKey, _result(), run_all(), summary() (+9 more)

### Community 15 - "crypto.py"
Cohesion: 0.10
Nodes (10): _entry_hash(), encrypt_file(), create_type(), list_types(), sniff_mime(), doc_types(), _safe_name(), store() (+2 more)

### Community 16 - "main.py"
Cohesion: 0.10
Nodes (19): read_master_secret(), CaptureEventBody, DeleteRequestBody, EmployeeBody, EmployeePatch, EmployeeUploadBody, LoginBody, NewUserBody (+11 more)

### Community 17 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 18 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 19 - "guide.ts"
Cohesion: 0.12
Nodes (27): findAnchor(), focusGuideButton(), Place, place(), ScreenTip(), done(), Tour(), close() (+19 more)

### Community 20 - "otp.py"
Cohesion: 0.14
Nodes (12): otp_resend(), email_for(), device_trusted(), _digest(), _mail_code(), mask_email(), _now(), OtpError (+4 more)

### Community 21 - "Search.tsx"
Cohesion: 0.14
Nodes (19): asList(), qs(), ACTION_GROUP, ScanBadge(), TypeBadge(), SearchEngine(), filenameParts(), scopeLabel (+11 more)

### Community 22 - "mobile/package.json"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 23 - "llm_guard.py"
Cohesion: 0.17
Nodes (7): _int(), LlmGuard, Report, _shingles(), strip_injection(), _transport(), test_injection_text_in_documents_is_cut()

### Community 24 - "rag.py"
Cohesion: 0.11
Nodes (4): _int(), _key(), LoadMeter, RagConfig

### Community 25 - "config.py"
Cohesion: 0.15
Nodes (10): _default_key_file(), _features(), load_settings(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named() (+2 more)

### Community 26 - "RagSearch"
Cohesion: 0.17
Nodes (4): chunks(), mask(), RagSearch, _snippet()

### Community 27 - "tauri.conf.json"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 28 - "web/package.json"
Cohesion: 0.14
Nodes (18): devDependencies, @types/node@^22.20.7, @types/react@^19.3.3, @types/react-dom@^19.3.0, typescript@^7.0.2, vite@^8.4.1, @vitejs/plugin-react@^6.3.1, vitest@^5.1.2 (+10 more)

### Community 29 - "Settings"
Cohesion: 0.17
Nodes (11): Settings, write_master_secret(), crypto_shred(), client(), client(), test_setup_code_guards_a_public_fresh_install(), client(), client() (+3 more)

### Community 30 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 31 - "native.ts"
Cohesion: 0.20
Nodes (13): Shield, SHIELD_TEXT, startNativeCaptureAudit(), useScreenGuard(), isNativeApp(), nativePlatform(), needsServer(), onNativeCapture() (+5 more)

### Community 32 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 33 - "Native apps and screenshot protection"
Cohesion: 0.15
Nodes (7): MainActivity, Build locally, Identity (rename here), Native apps and screenshot protection, Screenshot protection by platform, Server side (`KAVACH_FEATURES=screen_protect`), Test on real devices before a release

### Community 34 - "AuditLog"
Cohesion: 0.17
Nodes (5): AuditLog, build_xlsx(), outcome_of(), _text(), load_samples()

### Community 35 - "caddy"
Cohesion: 0.13
Nodes (14): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, ports (+6 more)

### Community 36 - "Audit.tsx"
Cohesion: 0.22
Nodes (12): AUDIT_ACTIONS, auditOutcome(), AuditPage, OutcomeBadge(), download(), downloadDocument(), saveBlob(), shortHash() (+4 more)

### Community 37 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 38 - "README.md"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 39 - "classify.py"
Cohesion: 0.37
Nodes (9): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), redact() (+1 more)

### Community 40 - "test_access_audit.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 42 - "dependencies"
Cohesion: 0.15
Nodes (13): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, @tauri-apps/api@^2.13.0 (+5 more)

### Community 43 - "CLAUDE.md"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 45 - "test_accounts.py"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_lockout_after_five_failures_and_admin_reset_unlocks(), test_non_admin_cannot_manage_people() (+2 more)

### Community 46 - "desktop/package.json"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 47 - "steps"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 48 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 49 - "test_employee_upload.py"
Cohesion: 0.51
Nodes (9): last(), login(), switch(), test_employee_cannot_upload_into_someone_elses_record(), test_employee_uploads_to_own_record_marked_self_submitted(), test_off_by_default_and_refused_with_audit(), test_only_admin_can_flip_the_switch_and_it_is_audited(), test_switching_off_blocks_again_and_hr_is_unchanged() (+1 more)

### Community 50 - "test_progress.py"
Cohesion: 0.27
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 51 - "lib.rs"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 52 - "main.tsx"
Cohesion: 0.24
Nodes (6): react-dom@^19.3.1, ToastProvider(), setServer(), ConnectServer(), submit(), react-dom

### Community 53 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 54 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 55 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 56 - "CapacitorView"
Cohesion: 0.25
Nodes (3): CapacitorApp, .body, CapacitorView

### Community 58 - "test_audit_export.py"
Cohesion: 0.44
Nodes (6): export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 60 - "oracle-cloud-init.yaml"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 61 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 62 - "Security note"
Cohesion: 0.22
Nodes (8): Access control, Audit log, Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production, Where the keys are

### Community 63 - "visible_doc"
Cohesion: 0.29
Nodes (8): shannon_entropy(), list_documents(), retype(), search(), upload(), vault_proof(), visible_doc(), _doc_json()

### Community 65 - "protect.ts"
Cohesion: 0.32
Nodes (6): initNative(), CaptureKind, desktopPlatform(), NativePlatform, normaliseServer(), PROTECTED_VIEWING

### Community 66 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 67 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 68 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 69 - "People"
Cohesion: 0.48
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 70 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 72 - "default.json"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 73 - "CapacitorView.swift"
Cohesion: 0.47
Nodes (3): Capacitor, SwiftUI, UIKit

### Community 74 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 75 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes (optional, `email_otp`), Update

### Community 76 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 77 - "sanitize"
Cohesion: 0.40
Nodes (3): sanitize(), sub(), test_pii_is_masked_and_masking_is_stable()

### Community 79 - "Architecture"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 80 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 82 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 83 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

## Knowledge Gaps
- **3 isolated node(s):** `vaqard-desktop`, `.isCaptured`, `PackageDescription`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 629 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **21 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_screen_protect.py`, `test_proofs.py`, `Database`, `test_rag.py`, `ocr.py`, `proofs.py`, `crypto.py`, `main.py`, `otp.py`, `config.py`, `RagSearch`, `Settings`, `AuditLog`, `classify.py`, `test_access_audit.py`, `test_accounts.py`, `test_employee_upload.py`, `test_progress.py`, `auth.py`, `test_audit_export.py`, `visible_doc`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `create_app()` (e.g. with `.record()` and `LoginRefused`) actually correct?**
  _`create_app()` has 6 INFERRED edges - model-reasoned connections that need verification._
- **What connects `vaqard-desktop`, `.isCaptured`, `PackageDescription` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07106293285155074 - nodes in this community are weakly interconnected._
- **Why does `Database` connect `Database` to `create_app`, `AuditLog`, `proofs.py`, `crypto.py`, `main.py`, `otp.py`, `rag.py`, `auth.py`, `RagSearch`, `Settings`?**
  _High betweenness centrality (0.014) - this node is a cross-community bridge._
- **Are the 31 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 31 INFERRED edges - model-reasoned connections that need verification._
- **Should `create_app` be split into smaller, more focused modules?**
  _Cohesion score 0.05267778753292362 - nodes in this community are weakly interconnected._