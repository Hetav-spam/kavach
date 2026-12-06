# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 167 files · ~97,849 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 36 file(s) not represented in the graph (top: (none) 11, .xml 10, .ico 2)

## Summary
- 1725 nodes · 3857 edges · 103 communities (84 shown, 19 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 182 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9e49b9b2`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- create_app
- capture.py
- react
- react
- environment
- useAuth
- ocr.py
- test_rag.py
- test_proofs.py
- web/package.json
- Proofs.tsx
- Kavach pricing research (4 Dec 2026)
- analyze
- Database
- test_commercial.py
- create_app
- Settings
- main.py
- rag.py
- redis
- authenticate
- crypto.py
- test_commercial.py
- rag.py
- compilerOptions
- RagSearch
- caddy
- Settings
- classify.py
- kavach
- updates
- README.md
- People
- test_screen_protect.py
- test_access_audit.py
- Layout.tsx
- crypto.py
- test_accounts.py
- steps
- services
- Kavach HTTP API (v1)
- keygen
- scripts
- test_employee_upload.py
- test_progress.py
- desktop/package.json
- steps
- ci.yml
- How it works, in diagrams
- tasks
- lib.rs
- _company
- ci.yml
- load_demo.py
- oracle-cloud-init.yaml
- Demo runbook (finale, 5 Dec 2026)
- auth.py
- test_audit_export.py
- ScreenGuardPlugin
- Launch checklist: everything before Kavach goes to a paying company
- audit
- Security note
- Kavach HTTP API (v1)
- redis
- native.ts
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- scripts
- kavach
- api
- _company
- dep
- Master plan
- docker
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- dep
- pnpm-workspace.yaml
- Architecture
- on
- SceneDelegate
- Master plan
- docker
- Package.swift
- CapApp-SPM/README.md
- pnpm-workspace.yaml
- vaqard-desktop
- load_demo.py
- router.ts
- BrandCard.tsx
- services
- keygen
- Change note: role-based access with a per-access audit log

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 147 edges
2. `Database` - 51 edges
3. `useAuth()` - 49 edges
4. `Settings` - 44 edges
5. `react` - 39 edges
6. `lucide-react` - 32 edges
7. `write_master_secret()` - 29 edges
8. `store()` - 28 edges
9. `environment` - 26 edges
10. `useToast()` - 26 edges

## Surprising Connections (you probably didn't know these)
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Documents` --references--> `view()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_decide()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (103 total, 19 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.08
Nodes (64): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+56 more)

### Community 1 - "create_app"
Cohesion: 0.09
Nodes (15): create_app(), approve(), can_upload(), config(), dashboard(), _decide(), employee_upload_on(), lifespan() (+7 more)

### Community 2 - "capture.py"
Cohesion: 0.16
Nodes (13): allow_event(), client_platform(), event_detail(), get_mode(), refusal(), set_mode(), viewing_allowed(), capture_event() (+5 more)

### Community 3 - "react"
Cohesion: 0.11
Nodes (29): AUDIT_ACTIONS, auditOutcome(), AuditPage, ActionBadge(), OutcomeBadge(), PageHeader(), SkeletonRows(), useDelayed() (+21 more)

### Community 4 - "react"
Cohesion: 0.05
Nodes (44): name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, name (+36 more)

### Community 5 - "environment"
Cohesion: 0.08
Nodes (26): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+18 more)

### Community 6 - "useAuth"
Cohesion: 0.12
Nodes (24): my_access(), docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes() (+16 more)

### Community 7 - "ocr.py"
Cohesion: 0.14
Nodes (19): User, Database, audit_verify(), my_progress(), _all_passed(), compute(), _count(), _first() (+11 more)

### Community 8 - "test_rag.py"
Cohesion: 0.06
Nodes (50): _int(), LlmGuard, Report, sanitize(), sub(), _shingles(), strip_injection(), _transport() (+42 more)

### Community 9 - "test_proofs.py"
Cohesion: 0.07
Nodes (23): build_xlsx(), outcome_of(), _text(), health(), _docx(), extract(), Extracted, ocr_image_bytes() (+15 more)

### Community 10 - "web/package.json"
Cohesion: 0.09
Nodes (37): api, KDocument, ACTION_GROUP, ScanBadge(), TypeBadge(), CopyLinkButton(), copy(), copyText() (+29 more)

### Community 11 - "Proofs.tsx"
Cohesion: 0.15
Nodes (22): ProofRun, Article, ARTICLES, runs(), focusGuideButton(), ArticleBody(), GuideDrawer(), close() (+14 more)

### Community 12 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.06
Nodes (44): AccessEntry, Account, AppConfig, asList(), AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS() (+36 more)

### Community 13 - "analyze"
Cohesion: 0.11
Nodes (25): ApiError, App(), PAGES, OtpPending, useAuth(), saveBlob(), Layout(), useNav() (+17 more)

### Community 14 - "Database"
Cohesion: 0.12
Nodes (12): can_open(), decrypt_file(), generate_master_secret(), _hkdf(), KeyRing, shannon_entropy(), WrappedKey, _result() (+4 more)

### Community 15 - "test_commercial.py"
Cohesion: 0.10
Nodes (14): AuditLog, _entry_hash(), now_iso(), encrypt_file(), create_type(), list_types(), sniff_mime(), load_samples() (+6 more)

### Community 16 - "create_app"
Cohesion: 0.08
Nodes (21): read_master_secret(), CaptureEventBody, DeleteRequestBody, EmployeeBody, EmployeePatch, EmployeeUploadBody, LoginBody, NewUserBody (+13 more)

### Community 17 - "Settings"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 18 - "main.py"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 19 - "rag.py"
Cohesion: 0.09
Nodes (38): Milestone, Progress, PROGRESS_EVENT, ProgressTask, findAnchor(), Place, place(), ScreenTip() (+30 more)

### Community 20 - "redis"
Cohesion: 0.13
Nodes (13): _bind_master_key(), otp_resend(), email_for(), master_key_id(), device_trusted(), _digest(), _mail_code(), _now() (+5 more)

### Community 21 - "authenticate"
Cohesion: 0.14
Nodes (19): authenticate(), hash_password(), issue_token(), password_problem(), _active_admins(), change_password(), create_user(), _employee_exists() (+11 more)

### Community 22 - "crypto.py"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 23 - "test_commercial.py"
Cohesion: 0.20
Nodes (18): _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured(), test_every_type_is_watermarked_on_view_and_download_even_with_the_flag_off() (+10 more)

### Community 24 - "rag.py"
Cohesion: 0.11
Nodes (8): visible_clause(), search(), _snippet(), safe_snippet(), search(), to_fts_query(), test_fts_query_is_safe(), test_snippet_escapes_html()

### Community 25 - "compilerOptions"
Cohesion: 0.14
Nodes (11): _default_key_file(), _features(), load_settings(), Settings, client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged() (+3 more)

### Community 26 - "RagSearch"
Cohesion: 0.06
Nodes (10): chunks(), _float(), GeminiQueryEmbedder, _int(), _key(), LoadMeter, mask(), RagConfig (+2 more)

### Community 27 - "caddy"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 28 - "Settings"
Cohesion: 0.14
Nodes (18): devDependencies, @types/node@^22.20.7, @types/react@^19.3.3, @types/react-dom@^19.3.0, typescript@^7.0.2, vite@^8.4.1, @vitejs/plugin-react@^6.3.1, vitest@^5.1.2 (+10 more)

### Community 29 - "classify.py"
Cohesion: 0.19
Nodes (8): write_master_secret(), client(), client(), test_setup_code_guards_a_public_fresh_install(), client(), _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app()

### Community 30 - "kavach"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 31 - "updates"
Cohesion: 0.31
Nodes (9): Shield, SHIELD_TEXT, startNativeCaptureAudit(), useScreenGuard(), isNativeApp(), nativePlatform(), onNativeCapture(), runningRecorders() (+1 more)

### Community 32 - "README.md"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 33 - "People"
Cohesion: 0.15
Nodes (7): MainActivity, Build locally, Identity (rename here), Native apps and screenshot protection, Screenshot protection by platform, Server side (`KAVACH_FEATURES=screen_protect`), Test on real devices before a release

### Community 34 - "test_screen_protect.py"
Cohesion: 0.26
Nodes (11): client(), first_doc(), last(), login(), make(), set_mode(), test_apps_mode_refuses_the_browser_with_audit(), test_capture_attempts_are_audited_with_the_document_only_if_visible() (+3 more)

### Community 35 - "test_access_audit.py"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 36 - "Layout.tsx"
Cohesion: 0.25
Nodes (11): RoleBadge(), AccountMenu(), ANCHOR, GuideButton(), initials(), phoneTabs(), QuickSearch(), roleLine() (+3 more)

### Community 37 - "crypto.py"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 38 - "test_accounts.py"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 39 - "steps"
Cohesion: 0.36
Nodes (10): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), redact() (+2 more)

### Community 40 - "services"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 42 - "keygen"
Cohesion: 0.18
Nodes (11): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, @tauri-apps/api@^2.13.0, @capacitor/core (+3 more)

### Community 43 - "scripts"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 45 - "test_progress.py"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_lockout_after_five_failures_and_admin_reset_unlocks(), test_non_admin_cannot_manage_people() (+2 more)

### Community 46 - "desktop/package.json"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 47 - "steps"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 48 - "ci.yml"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 49 - "How it works, in diagrams"
Cohesion: 0.51
Nodes (9): last(), login(), switch(), test_employee_cannot_upload_into_someone_elses_record(), test_employee_uploads_to_own_record_marked_self_submitted(), test_off_by_default_and_refused_with_audit(), test_only_admin_can_flip_the_switch_and_it_is_audited(), test_switching_off_blocks_again_and_hr_is_unchanged() (+1 more)

### Community 50 - "tasks"
Cohesion: 0.27
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 51 - "lib.rs"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 52 - "_company"
Cohesion: 0.22
Nodes (6): @fontsource/public-sans@^5.3.0, react-dom@^19.3.1, ToastProvider(), needsServer(), @fontsource/public-sans, react-dom

### Community 53 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 54 - "load_demo.py"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 55 - "oracle-cloud-init.yaml"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 56 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.25
Nodes (3): CapacitorApp, .body, CapacitorView

### Community 57 - "auth.py"
Cohesion: 0.14
Nodes (6): load_user(), LoginRefused, user_from_token(), current_user(), summary(), seed_config()

### Community 58 - "test_audit_export.py"
Cohesion: 0.33
Nodes (7): client(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 60 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 61 - "audit"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 62 - "Security note"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 63 - "Kavach HTTP API (v1)"
Cohesion: 0.12
Nodes (19): audit_export(), delete_request(), list_documents(), proofs_run(), retype(), vault_proof(), view(), visible_doc() (+11 more)

### Community 64 - "redis"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 65 - "native.ts"
Cohesion: 0.20
Nodes (11): initNative(), ScreenGuard, ScreenGuardPlugin, setServer(), ConnectServer(), submit(), CaptureKind, desktopPlatform() (+3 more)

### Community 66 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 67 - "with"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 68 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 69 - "kavach"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 70 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 71 - "_company"
Cohesion: 0.28
Nodes (9): _company(), recovery_key(), recovery_key_confirm(), recovery_key_pending(), recovery_key_state(), test_email(), throttle(), upload() (+1 more)

### Community 72 - "dep"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 73 - "Master plan"
Cohesion: 0.47
Nodes (3): Capacitor, SwiftUI, UIKit

### Community 74 - "docker"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 75 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes, Update

### Community 76 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 77 - "dep"
Cohesion: 0.25
Nodes (6): client_ip(), feature(), guardrails(), ip_limit(), dep(), require()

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

### Community 98 - "router.ts"
Cohesion: 0.43
Nodes (6): AuditOutcome, docIdFromHash(), docLink(), parseHash(), ROUTES, useRoute()

### Community 99 - "BrandCard.tsx"
Cohesion: 0.43
Nodes (6): AuditVerify, BrandCard(), Fact, useChainCheck(), useProtectionFacts(), formatTime()

### Community 100 - "services"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 101 - "keygen"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 102 - "Change note: role-based access with a per-access audit log"
Cohesion: 0.40
Nodes (4): Change note: role-based access with a per-access audit log, Show it live (about 3 minutes), Tests that prove it, The change we were given

## Knowledge Gaps
- **3 isolated node(s):** `.isCaptured`, `PackageDescription`, `vaqard-desktop`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 660 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `capture.py`, `useAuth`, `ocr.py`, `test_rag.py`, `test_proofs.py`, `Database`, `test_commercial.py`, `create_app`, `redis`, `authenticate`, `test_commercial.py`, `rag.py`, `compilerOptions`, `RagSearch`, `classify.py`, `test_screen_protect.py`, `services`, `test_progress.py`, `How it works, in diagrams`, `tasks`, `auth.py`, `test_audit_export.py`, `Kavach HTTP API (v1)`, `_company`, `dep`?**
  _High betweenness centrality (0.079) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `create_app()` (e.g. with `.record()` and `Settings`) actually correct?**
  _`create_app()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `.isCaptured`, `PackageDescription`, `vaqard-desktop` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07625707625707626 - nodes in this community are weakly interconnected._
- **Why does `react` connect `react` to `pages.ts`, `native.ts`, `router.ts`, `BrandCard.tsx`, `Layout.tsx`, `keygen`, `web/package.json`, `Kavach pricing research (4 Dec 2026)`, `analyze`, `Proofs.tsx`, `rag.py`, `_company`, `Settings`, `updates`?**
  _High betweenness centrality (0.013) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `create_app` be split into smaller, more focused modules?**
  _Cohesion score 0.09195402298850575 - nodes in this community are weakly interconnected._