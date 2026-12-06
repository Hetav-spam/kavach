# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 306 files · ~191,253 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 42 file(s) not represented in the graph (top: (none) 14, .xml 10, .example 3)

## Summary
- 3427 nodes · 8772 edges · 200 communities (164 shown, 36 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 332 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7c513cad`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- useToast
- test_ops.py
- Request
- Documents.tsx
- now_iso
- create_app
- test_commercial.py
- Progress.tsx
- account_links.py
- test_access_audit.py
- create_app
- Database
- otp.py
- useAuth
- ADR-0002: SQLite + FTS5 as the only database
- api.ts
- native.ts
- write_master_secret
- secrets
- sales.py
- User
- Settings
- react
- shamir.py
- docs/README.md
- useToast
- apps.yml
- Settings
- test_rag.py
- Vaqard HTTP API (v1)
- json
- test_audit_export.py
- ADR-0002: SQLite + FTS5 as the only database
- Vaqard HTTP API (v1)
- RagSearch
- BreachKit
- write_master_secret
- RagSearch
- test_commercial.py
- tauri.conf.json
- Settings
- sitePages
- session_or_code
- package.json
- test_screen_protect.py
- proofs.py
- docs/README.md
- org.py
- test_leak_tracer.py
- errors.py
- caddy
- cells.py
- backup.py
- access.py
- pages.ts
- Native apps and screenshot protection
- esc
- test_accounts.py
- backup.py
- README.md
- account_links.py
- Settings
- io
- Changelog
- test_email_otp.py
- ProtectedHostViewController
- api
- redis
- User
- ocr.py
- test_approvals.py
- kit.py
- test_backups.py
- shamir.py
- .application
- billing.py
- scripts
- test_cache_keys_are_per_install
- test_audit_export.py
- test_employee_upload.py
- fleet.py
- llm_guard.py
- fleet.py
- react
- credits.py
- api
- crash.py
- test_roles_permissions.py
- Demo runbook (finale, 5 Dec 2026)
- json
- pytest
- lifecycle.py
- oracle-cloud-init.yaml
- Launch checklist: everything before Kavach goes to a paying company
- crash.py
- services
- keygen
- api
- gate.py
- test_screen_protect.py
- CapacitorView.swift
- Agent
- Data map (DPDP Act 2023, DPDP Rules 2025)
- org.py
- billing.py
- Standout features for commercial Kavach (6 Dec 2026)
- test_llm_guard.py
- .__init__
- test_email_otp.py
- Vaqard documentation
- PRICING.md
- KavachBridgeViewController
- Changelog
- ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo
- ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints
- dsr.py
- crypto.py
- ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM
- ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero
- ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer
- site.test.ts
- ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`
- ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)
- api
- ARCHITECTURE.md
- credits.py
- agent.py
- layout.ts
- on
- .__init__
- Settings
- Master plan
- docker
- Security note
- steps
- json
- CapApp-SPM/README.md
- adr/README.md
- kavach/mailer.py
- capacitor.build.gradle
- android/build.gradle
- capacitor.settings.gradle
- test_audit_export.py
- Changelog
- backup.py
- desktop
- test
- backups.py
- on
- console.py
- pages.ts
- App.tsx
- gate.py
- test_autopay.py
- crash.py
- live_company
- _Encryptor
- cells.py
- with
- test_screen_protect.py
- OracleCloud
- credits.py
- PRICING.md
- test_console.py
- ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo
- worker
- glitchtip
- ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection
- 0022. UPI AutoPay renewals and nightly encrypted backups
- content.ts
- ios
- web
- x-control
- FakeRazorpayAPI
- Architecture
- android
- services
- caddy
- adr/README.md
- RateLimit
- agent
- postgres
- ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519
- ADR-0005: One install, one server and one master key per company
- ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer
- 10-glitchtip.sh

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 198 edges
2. `Database` - 71 edges
3. `utcnow()` - 71 edges
4. `Settings` - 65 edges
5. `useAuth()` - 65 edges
6. `react` - 50 edges
7. `write_master_secret()` - 47 edges
8. `now_iso()` - 45 edges
9. `aware()` - 44 edges
10. `log_event()` - 42 edges

## Surprising Connections (you probably didn't know these)
- `Decision` --references--> `audit_log()`  [INFERRED]
  docs/adr/0004-append-only-hash-chained-audit-log.md → control-plane/control/console.py
- `Request flows` --references--> `audit_log()`  [INFERRED]
  docs/ARCHITECTURE.md → control-plane/control/console.py
- `Decision` --references--> `migrate()`  [INFERRED]
  docs/adr/0018-postgres-records-database.md → control-plane/control/db.py
- `Data model (SQLite, one file)` --references--> `audit_log()`  [INFERRED]
  docs/ARCHITECTURE.md → control-plane/control/console.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- 2-file cycle: `control-plane/control/autopay.py -> control-plane/control/billing.py -> control-plane/control/autopay.py`

## Communities (200 total, 36 thin omitted)

### Community 0 - "useToast"
Cohesion: 0.26
Nodes (18): contact(), ctaBand(), disclosure(), download(), faq(), featureCard(), featurePage(), featuresIndex() (+10 more)

### Community 1 - "test_ops.py"
Cohesion: 0.11
Nodes (24): Shield, SHIELD_TEXT, startNativeCaptureAudit(), useScreenGuard(), ToastProvider(), initNative(), isNativeApp(), nativePlatform() (+16 more)

### Community 2 - "Request"
Cohesion: 0.05
Nodes (71): Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, tierOf(), Article, ARTICLES (+63 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.24
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 4 - "now_iso"
Cohesion: 0.12
Nodes (28): KDocument, ACTION_GROUP, ScanBadge(), TypeBadge(), CopyLinkButton(), copy(), copyText(), DocumentViewer() (+20 more)

### Community 5 - "create_app"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_ENV, KAVACH_FEATURES, KAVACH_PUBLIC_URL (+23 more)

### Community 6 - "test_commercial.py"
Cohesion: 0.16
Nodes (23): aadhaar(), verhoeff_ok(), _aadhaar(), _client(), _h(), _owners(), _payslips(), _setup() (+15 more)

### Community 7 - "Progress.tsx"
Cohesion: 0.05
Nodes (67): create_app(), approve(), audit_verify(), can_upload(), _check_approvals(), _check_dept(), _check_role(), client_ip() (+59 more)

### Community 8 - "account_links.py"
Cohesion: 0.13
Nodes (21): ForgotBody, _now(), register(), check(), digest(), forgot(), invite(), issue() (+13 more)

### Community 9 - "test_access_audit.py"
Cohesion: 0.07
Nodes (38): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, react-dom@^19.3.1 (+30 more)

### Community 10 - "create_app"
Cohesion: 0.08
Nodes (32): NoQueryStrings, my_access(), _audit(), _demo(), test_access_log_drops_query_strings(), test_audit_details_mask_typed_secrets_ids_and_emails(), test_demo_password_never_reaches_the_browser(), test_demo_sign_in_is_off_outside_demo_mode() (+24 more)

### Community 11 - "Database"
Cohesion: 0.05
Nodes (53): Account, AppConfig, APPROVABLE, approvalNeeds(), asList(), AuditEntry, Checkpoint, Classification (+45 more)

### Community 12 - "otp.py"
Cohesion: 0.13
Nodes (21): Database, lookup(), _bind_master_key(), open_request(), open_request_count(), _all_passed(), compute(), _count() (+13 more)

### Community 13 - "useAuth"
Cohesion: 0.05
Nodes (50): AuditVerify, App(), PAGES, OtpPending, useAuth(), BrandCard(), Fact, useChainCheck() (+42 more)

### Community 14 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.06
Nodes (31): if, name, runs-on, steps, strategy, timeout-minutes, jobs, analyze (+23 more)

### Community 15 - "api.ts"
Cohesion: 0.08
Nodes (24): 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting, 3.3 Payments and app stores, 3.4 Other fixed costs (per month, ex-GST) (+16 more)

### Community 16 - "native.ts"
Cohesion: 0.11
Nodes (23): read_master_secret(), CaptureEventBody, DeleteRequestBody, DemoLoginBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody (+15 more)

### Community 17 - "write_master_secret"
Cohesion: 0.15
Nodes (10): _int(), LlmGuard, Report, sanitize(), sub(), _shingles(), _transport(), _guard() (+2 more)

### Community 18 - "secrets"
Cohesion: 0.13
Nodes (10): deliver(), device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend(), send() (+2 more)

### Community 19 - "sales.py"
Cohesion: 0.13
Nodes (10): ExpEvent, register(), list_results(), record(), results(), client_ip(), Lead, _line() (+2 more)

### Community 20 - "User"
Cohesion: 0.08
Nodes (15): authenticate(), issue_token(), load_user(), LoginRefused, User, user_from_token(), visible_clause(), search() (+7 more)

### Community 21 - "Settings"
Cohesion: 0.07
Nodes (29): can_open(), by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt() (+21 more)

### Community 22 - "react"
Cohesion: 0.05
Nodes (50): authenticated(), cancel(), charged(), current(), on_event(), renewal_terms(), _set(), start() (+42 more)

### Community 23 - "shamir.py"
Cohesion: 0.07
Nodes (23): key_id_in(), KitError, seal(), _stretch(), unseal(), split_recovery_kit(), master_key_id(), RateLimiter (+15 more)

### Community 24 - "docs/README.md"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 25 - "useToast"
Cohesion: 0.07
Nodes (47): AccessEntry, ApprovalTicket, AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, Decoy, InsiderAlert (+39 more)

### Community 26 - "apps.yml"
Cohesion: 0.25
Nodes (7): concurrency, cancel-in-progress, group, jobs, name, permissions, contents

### Community 27 - "Settings"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 28 - "test_rag.py"
Cohesion: 0.08
Nodes (27): upload_request(), delete_request(), list_documents(), proofs_run(), retype(), upload(), vault_proof(), view() (+19 more)

### Community 29 - "Vaqard HTTP API (v1)"
Cohesion: 0.18
Nodes (27): otpauth_uri(), adjust_credits(), audit(), audit_log(), _cell(), _csrf(), customer(), customers() (+19 more)

### Community 30 - "json"
Cohesion: 0.31
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 31 - "test_audit_export.py"
Cohesion: 0.15
Nodes (11): build_xlsx(), outcome_of(), _text(), audit_export(), client(), export(), login(), test_admin_exports_every_row_with_outcome() (+3 more)

### Community 32 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 33 - "Vaqard HTTP API (v1)"
Cohesion: 0.21
Nodes (8): _features(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 34 - "RagSearch"
Cohesion: 0.13
Nodes (5): chunks(), _key(), mask(), RagSearch, test_cache_keys_are_per_install()

### Community 35 - "BreachKit"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 36 - "write_master_secret"
Cohesion: 0.08
Nodes (23): Architecture, Class diagram, Company, Configuration, Data model (ER), Deployment, Development, Features (+15 more)

### Community 37 - "RagSearch"
Cohesion: 0.14
Nodes (25): _accept_vaqard_names(), two_proportion_p(), audit(), client(), _exp(), login(), outbox(), reports() (+17 more)

### Community 38 - "test_commercial.py"
Cohesion: 0.30
Nodes (11): audit(), client(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused() (+3 more)

### Community 39 - "tauri.conf.json"
Cohesion: 0.16
Nodes (9): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief), Other checks (+1 more)

### Community 40 - "Settings"
Cohesion: 0.09
Nodes (10): WatchedAuditLog, AuditLog, _entry_hash(), _default_key_file(), Settings, check_setup(), Ctx, register_all() (+2 more)

### Community 41 - "sitePages"
Cohesion: 0.08
Nodes (38): all_roles(), approval_problems(), can_assign(), effective_approvals(), lockout_problem(), problems(), rank_of(), role_json() (+30 more)

### Community 42 - "session_or_code"
Cohesion: 0.16
Nodes (17): write_master_secret(), client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo() (+9 more)

### Community 43 - "package.json"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 44 - "test_screen_protect.py"
Cohesion: 0.18
Nodes (19): load_settings(), _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured() (+11 more)

### Community 45 - "proofs.py"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 46 - "docs/README.md"
Cohesion: 0.38
Nodes (9): ask(), client(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload() (+1 more)

### Community 47 - "org.py"
Cohesion: 0.08
Nodes (12): AckBody, DecoyBody, Event, EventBatch, register(), ApprovalBody, OrderBody, RoleBody (+4 more)

### Community 48 - "test_leak_tracer.py"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 49 - "errors.py"
Cohesion: 0.11
Nodes (14): capture(), clean(), ClientError, register(), client_error(), scrub(), start(), _walk() (+6 more)

### Community 50 - "caddy"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 51 - "cells.py"
Cohesion: 0.25
Nodes (10): backup_done(), backup_start(), BackupDone, get_licence(), heartbeat(), Heartbeat, register(), Register (+2 more)

### Community 52 - "backup.py"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 53 - "access.py"
Cohesion: 0.11
Nodes (11): How the numbers are built, Pricing (current proposal), business(), customer(), fixed(), margin(), margin(), min_fee() (+3 more)

### Community 54 - "pages.ts"
Cohesion: 0.25
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 55 - "Native apps and screenshot protection"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 56 - "esc"
Cohesion: 0.23
Nodes (16): icon(), current(), esc(), megaMenu(), siteNav(), btn(), home(), md() (+8 more)

### Community 57 - "test_accounts.py"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 58 - "backup.py"
Cohesion: 0.15
Nodes (13): BackupError, decrypt(), derive_key(), _files(), _is_sqlite(), main(), _post(), read_master() (+5 more)

### Community 59 - "README.md"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 60 - "account_links.py"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 61 - "Settings"
Cohesion: 0.06
Nodes (23): build(), LazyCloud, main(), app_env(), _env(), render(), load(), Settings (+15 more)

### Community 62 - "io"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 63 - "Changelog"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 64 - "test_email_otp.py"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 65 - "ProtectedHostViewController"
Cohesion: 0.25
Nodes (8): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (vaqard.vaquah.in), ₹0/month, Email sign-in codes, Signed image updates (once `release.yml` has run on main), Two-factor after the first deploy with it, Update

### Community 66 - "api"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 67 - "redis"
Cohesion: 0.33
Nodes (6): Architecture, Control plane (6 Dec 2026), Module map (`apps/api/kavach`), Module map (apps/api/kavach), One install, Request flows

### Community 68 - "User"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 69 - "ocr.py"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 70 - "test_approvals.py"
Cohesion: 0.05
Nodes (41): run, CP_TEST_DATABASE_URL, POSTGRES_DB, POSTGRES_PASSWORD, name, runs-on, steps, timeout-minutes (+33 more)

### Community 71 - "kit.py"
Cohesion: 0.40
Nodes (5): Decisions, Decisions, Master plan, Status board, Timeline

### Community 72 - "test_backups.py"
Cohesion: 0.14
Nodes (14): b64(), unb64(), verify(), beat(), register_and_beat(), token(), _add(), _data() (+6 more)

### Community 73 - "shamir.py"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 74 - ".application"
Cohesion: 0.23
Nodes (32): csrf_ok(), csrf_token(), company(), after_hours_people(), always_on(), autopay_return(), autopay_switch(), _back() (+24 more)

### Community 76 - "scripts"
Cohesion: 0.06
Nodes (36): concurrency, cancel-in-progress, group, DIGEST, IMAGE, env, name, permissions (+28 more)

### Community 77 - "test_cache_keys_are_per_install"
Cohesion: 0.21
Nodes (10): Employee, UploadRequest, UploadResult, requestState(), UploadRequests(), STEPS, Upload(), UploadForm() (+2 more)

### Community 78 - "test_audit_export.py"
Cohesion: 0.15
Nodes (14): allow_event(), client_platform(), event_detail(), get_mode(), refusal(), set_mode(), viewing_allowed(), capture_event() (+6 more)

### Community 79 - "test_employee_upload.py"
Cohesion: 0.35
Nodes (9): client(), last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection() (+1 more)

### Community 80 - "fleet.py"
Cohesion: 0.06
Nodes (32): done(), _due_after(), housekeeping(), last_done(), _one(), purge(), _remove(), start() (+24 more)

### Community 81 - "llm_guard.py"
Cohesion: 0.17
Nodes (25): grant(), live_company(), mon(), set_period_end(), _asleep(), _state(), test_after_hours_wake_needs_a_listed_person_and_credits(), test_balance_alerts_once_per_threshold() (+17 more)

### Community 82 - "fleet.py"
Cohesion: 0.10
Nodes (6): Alerts, _env_int(), _iso(), _now(), routes(), Rules

### Community 83 - "react"
Cohesion: 0.15
Nodes (24): LABEL, HELP_EVENT, KINDS, DataRequest, ExperimentResult, ExperimentVariant, ops, SalesLead (+16 more)

### Community 84 - "credits.py"
Cohesion: 0.31
Nodes (6): balance(), chargeable(), debit_session(), expire(), month_start(), used_this_month()

### Community 85 - "api"
Cohesion: 0.11
Nodes (18): accept_invite(), check_code(), create_session(), end_session(), invite_staff(), invited(), issue_code(), read_session() (+10 more)

### Community 86 - "crash.py"
Cohesion: 0.22
Nodes (23): company_id(), pay(), row(), signup(), _approve(), _charged(), _setup(), test_a_charge_renews_exactly_once() (+15 more)

### Community 87 - "test_roles_permissions.py"
Cohesion: 0.13
Nodes (18): _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload(), new_code() (+10 more)

### Community 88 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 89 - "json"
Cohesion: 0.24
Nodes (12): FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE, cache (+4 more)

### Community 90 - "pytest"
Cohesion: 0.22
Nodes (7): create_app(), _client(), _licence(), test_active_licence_passes_writes_and_tracks_activity(), test_forged_or_foreign_licences_are_refused(), test_read_only_blocks_uploads_but_not_sign_in(), test_stale_licence_turns_read_only()

### Community 91 - "lifecycle.py"
Cohesion: 0.12
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 92 - "oracle-cloud-init.yaml"
Cohesion: 0.13
Nodes (25): check_second_factor(), throttle(), totp_enable(), totp_start(), _backup_hash(), code_at(), _keys(), match_step() (+17 more)

### Community 93 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.16
Nodes (11): EraseBody, register(), ask(), close_requests(), employee(), erase(), export(), reject() (+3 more)

### Community 94 - "crash.py"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 95 - "services"
Cohesion: 0.10
Nodes (19): GH_TOKEN, REF, jobs, push, name, on, push, workflow_dispatch (+11 more)

### Community 96 - "keygen"
Cohesion: 0.10
Nodes (22): vitest@^5.1.2, EVENT_NAME, SITE_JS, CSS_PATH, ESC, JS_PATH, JSON_LD, NAV (+14 more)

### Community 97 - "api"
Cohesion: 0.29
Nodes (15): alerts(), _client(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once() (+7 more)

### Community 98 - "gate.py"
Cohesion: 0.13
Nodes (20): _company(), gate_code(), gate_page(), gate_status(), _gate_user(), gate_verify(), status(), wake() (+12 more)

### Community 99 - "test_screen_protect.py"
Cohesion: 0.31
Nodes (11): client(), first_doc(), last(), login(), make(), set_mode(), test_apps_mode_refuses_the_browser_with_audit(), test_capture_attempts_are_audited_with_the_document_only_if_visible() (+3 more)

### Community 100 - "CapacitorView.swift"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 102 - "Data map (DPDP Act 2023, DPDP Rules 2025)"
Cohesion: 0.40
Nodes (5): Back up and restore an install, Data backup (manual), Key, Restore drill, Restore (same or new server)

### Community 103 - "org.py"
Cohesion: 0.16
Nodes (7): MainActivity, Build locally, Identity (rename here), Native apps and screenshot protection, Screenshot protection by platform, Server side (`KAVACH_FEATURES=screen_protect`), Test on real devices before a release

### Community 105 - "Standout features for commercial Kavach (6 Dec 2026)"
Cohesion: 0.29
Nodes (8): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available()

### Community 106 - "test_llm_guard.py"
Cohesion: 0.27
Nodes (10): strip_injection(), _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_injection_text_in_documents_is_cut() (+2 more)

### Community 107 - ".__init__"
Cohesion: 0.19
Nodes (4): _float(), _int(), LoadMeter, RagConfig

### Community 108 - "test_email_otp.py"
Cohesion: 0.26
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 109 - "Vaqard documentation"
Cohesion: 0.20
Nodes (10): client(), last(), person(), _settings(), test_company_cannot_lock_itself_out(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited() (+2 more)

### Community 111 - "KavachBridgeViewController"
Cohesion: 0.30
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 112 - "Changelog"
Cohesion: 0.40
Nodes (5): At setup (company owner), Master key: Recovery Kit, split shares and wrong-key starts, Restore the key on a new server, Suspected key exposure, "This vault was created with a different master key"

### Community 113 - "ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 115 - "dsr.py"
Cohesion: 0.17
Nodes (12): POSTGRES_DB, POSTGRES_PASSWORD_FILE, POSTGRES_USER, interval, retries, test, environment, healthcheck (+4 more)

### Community 116 - "crypto.py"
Cohesion: 0.17
Nodes (12): disable, worker, build, command, env_file, healthcheck, image, read_only (+4 more)

### Community 117 - "ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM"
Cohesion: 0.33
Nodes (10): new_totp_secret(), totp_at(), add_staff(), login(), test_lockout_after_five_failures(), test_roles_and_export(), test_staff_actions_need_csrf(), test_staff_needs_password_and_totp() (+2 more)

### Community 118 - "ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero"
Cohesion: 0.18
Nodes (11): ENABLE_ADMIN, ENABLE_OPENAPI, ENABLE_USER_REGISTRATION, SERVER_ROLE, depends_on, env_file, environment, image (+3 more)

### Community 121 - "ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`"
Cohesion: 0.36
Nodes (3): _client(), test_split_kit_download_confirm_and_offline_rebuild(), test_split_kit_off_by_default()

### Community 122 - "ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 123 - "api"
Cohesion: 0.15
Nodes (16): api, ApiError, download(), downloadDocument(), saveBlob(), download(), Incidents(), fail() (+8 more)

### Community 124 - "ARCHITECTURE.md"
Cohesion: 0.25
Nodes (3): CapacitorApp, .body, CapacitorView

### Community 127 - "layout.ts"
Cohesion: 0.22
Nodes (9): web, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 128 - "on"
Cohesion: 0.22
Nodes (9): x-control, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 130 - "Settings"
Cohesion: 0.25
Nodes (5): Before you release, Never, Release, Release and roll back an install, Roll back

### Community 131 - "Master plan"
Cohesion: 0.25
Nodes (7): image, pull_policy, image, pull_policy, services, kavach, keygen

### Community 132 - "docker"
Cohesion: 0.25
Nodes (8): 1. One-time Oracle setup (Harkeswanen tenancy, Pay As You Go), 2. Deploy the control plane, 3. First real company (test mode end to end), 4. Everyday operations, 5. Backups and recovery, Company servers (nightly, ADR 0022), Control plane, Runbook: control plane (deploy, operate, recover)

### Community 133 - "Security note"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 134 - "steps"
Cohesion: 0.39
Nodes (8): steps, steps, steps, if, name, run, uses, working-directory

### Community 135 - "json"
Cohesion: 0.29
Nodes (6): services, volumes, caddy-config, caddy-data, glitchtip-uploads, pg-data

### Community 136 - "CapApp-SPM/README.md"
Cohesion: 0.29
Nodes (7): depends_on, env_file, image, ports, restart, volumes, caddy

### Community 137 - "adr/README.md"
Cohesion: 0.06
Nodes (25): ADR-0002: SQLite + FTS5 as the only database, Consequences, Context, Decision, ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints, Consequences, Context, Decision (+17 more)

### Community 138 - "kavach/mailer.py"
Cohesion: 0.29
Nodes (7): 1. The public install (vaqard.vaquah.in), 2. Before the first paying company, 3. Apps (only when wanted), Control plane accounts (PR 30), Done, Owner setup guide, Resend key for email sign-in codes on kavach/vaqard (asked 6 Dec)

### Community 140 - "android/build.gradle"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 141 - "capacitor.settings.gradle"
Cohesion: 0.47
Nodes (3): Capacitor, SwiftUI, UIKit

### Community 142 - "test_audit_export.py"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 143 - "Changelog"
Cohesion: 0.14
Nodes (12): 2026-12-04: v1, 2026-12-05 / 06: finale and first production install, 2026-12-06: commercial release (merged 6 Dec 23:03 IST to 7 Dec 02:22 IST), 2026-12-07: security follow-ups, Changelog, Unreleased (open PRs), Control plane follow-ups (after PR 30), Future updates (roadmap) (+4 more)

### Community 144 - "backup.py"
Cohesion: 0.33
Nodes (6): Contributing to Vaqard, Docs (owner rule, as in Invaq), Rules that protect customers, Secrets, Style, Workflow

### Community 145 - "desktop"
Cohesion: 0.25
Nodes (8): name, runs-on, strategy, timeout-minutes, desktop, os, fail-fast, matrix

### Community 146 - "test"
Cohesion: 0.33
Nodes (6): Harkeswanen control plane, How the pieces talk, Limits to know, Run it locally, Run the tests, Settings

### Community 147 - "backups.py"
Cohesion: 0.33
Nodes (6): Data map (DPDP Act 2023, DPDP Rules 2025), Inside each company install (one server per company), Leaves the install only when switched on, Rights and duties covered in the product, Roles under the Act, Sub-processors (for the DPA)

### Community 148 - "on"
Cohesion: 0.25
Nodes (8): on, pull_request, push, workflow_dispatch, paths, branches, paths, tags

### Community 149 - "console.py"
Cohesion: 0.33
Nodes (6): History (5 Dec finale), Operations, Product and design, Security and compliance, Start here, Vaqard documentation

### Community 150 - "pages.ts"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 151 - "App.tsx"
Cohesion: 0.33
Nodes (6): 1. Triage (first hour), 2. Contain, 3. Notify, 4. Recover and learn, Deadlines (India), Incident response

### Community 152 - "gate.py"
Cohesion: 0.40
Nodes (3): fake_gemini(), fake_transport(), _vec()

### Community 154 - "crash.py"
Cohesion: 0.48
Nodes (4): clean(), init(), scrub(), _walk()

### Community 155 - "live_company"
Cohesion: 0.40
Nodes (5): postgres, condition, depends_on, depends_on, depends_on

### Community 158 - "cells.py"
Cohesion: 0.40
Nodes (4): ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519, Consequences, Context, Decision

### Community 159 - "with"
Cohesion: 0.33
Nodes (6): with, cache, name, node-version, path, retention-days

### Community 160 - "test_screen_protect.py"
Cohesion: 0.40
Nodes (4): ADR-0005: One install, one server and one master key per company, Consequences, Context, Decision

### Community 161 - "OracleCloud"
Cohesion: 0.40
Nodes (4): ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none, Consequences, Context, Decision

### Community 162 - "credits.py"
Cohesion: 0.40
Nodes (4): ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default, Consequences, Context, Decision

### Community 163 - "PRICING.md"
Cohesion: 0.40
Nodes (4): ADR-0008: Company-defined role ladder and permission matrix, no built-in admin, Consequences, Context, Decision

### Community 164 - "test_console.py"
Cohesion: 0.40
Nodes (4): ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM, Consequences, Context, Decision

### Community 165 - "ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo"
Cohesion: 0.40
Nodes (4): ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo, Consequences, Context, Decision

### Community 166 - "worker"
Cohesion: 0.40
Nodes (4): ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero, Consequences, Context, Decision

### Community 167 - "glitchtip"
Cohesion: 0.40
Nodes (4): ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer, Consequences, Context, Decision

### Community 168 - "ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection"
Cohesion: 0.40
Nodes (4): ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection, Consequences, Context, Decision

### Community 169 - "0022. UPI AutoPay renewals and nightly encrypted backups"
Cohesion: 0.40
Nodes (4): 0022. UPI AutoPay renewals and nightly encrypted backups, AutoPay, Backups, Rejected

### Community 170 - "content.ts"
Cohesion: 0.40
Nodes (4): ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs), Consequences, Context, Decision

### Community 171 - "ios"
Cohesion: 0.40
Nodes (5): if, name, runs-on, timeout-minutes, ios

### Community 172 - "web"
Cohesion: 0.40
Nodes (4): 0017. Razorpay as the payment gateway, Consequences, Context, Decision

### Community 173 - "x-control"
Cohesion: 0.40
Nodes (4): 0018. PostgreSQL records database with append-only ledgers, Consequences, Context, Decision

### Community 174 - "FakeRazorpayAPI"
Cohesion: 0.40
Nodes (4): 0019. Scale-to-zero with office hours, a wake gate and a cell agent, Consequences, Context, Decision

### Community 175 - "Architecture"
Cohesion: 0.40
Nodes (4): 0021. Self-hosted GlitchTip for crash reports, Consequences, Context, Decision

### Community 177 - "android"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, android

### Community 180 - "adr/README.md"
Cohesion: 1.00
Nodes (3): poll(), say(), wake()

## Knowledge Gaps
- **3 isolated node(s):** `.isCaptured`, `PackageDescription`, `vaqard-desktop`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1224 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **36 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `Progress.tsx` to `test_commercial.py`, `account_links.py`, `create_app`, `otp.py`, `native.ts`, `secrets`, `User`, `Settings`, `shamir.py`, `test_rag.py`, `json`, `test_audit_export.py`, `Vaqard HTTP API (v1)`, `RagSearch`, `RagSearch`, `test_commercial.py`, `Settings`, `sitePages`, `session_or_code`, `test_screen_protect.py`, `docs/README.md`, `errors.py`, `test_audit_export.py`, `test_employee_upload.py`, `fleet.py`, `test_roles_permissions.py`, `lifecycle.py`, `oracle-cloud-init.yaml`, `Launch checklist: everything before Kavach goes to a paying company`, `api`, `test_screen_protect.py`, `CapacitorView.swift`, `Standout features for commercial Kavach (6 Dec 2026)`, `Vaqard documentation`, `KavachBridgeViewController`, `ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach``?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `create_app()` (e.g. with `LoginRefused` and `User`) actually correct?**
  _`create_app()` has 7 INFERRED edges - model-reasoned connections that need verification._
- **What connects `.isCaptured`, `PackageDescription`, `vaqard-desktop` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_ops.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1140819964349376 - nodes in this community are weakly interconnected._
- **Why does `Final-round changes: ready to switch on` connect `create_app` to `Progress.tsx`, `tauri.conf.json`, `test_audit_export.py`, `errors.py`, `User`, `Settings`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Are the 15 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 15 INFERRED edges - model-reasoned connections that need verification._
- **Should `Request` be split into smaller, more focused modules?**
  _Cohesion score 0.05239240844693932 - nodes in this community are weakly interconnected._