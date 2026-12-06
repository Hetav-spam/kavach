# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 305 files · ~188,639 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 42 file(s) not represented in the graph (top: (none) 14, .xml 10, .example 3)

## Summary
- 3399 nodes · 8741 edges · 203 communities (175 shown, 28 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 374 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `73a7af6f`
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
- test_proofs.py
- test_access_audit.py
- create_app
- Database
- otp.py
- autopay.py
- ADR-0002: SQLite + FTS5 as the only database
- api.ts
- native.ts
- write_master_secret
- register
- utcnow
- shamir.py
- Settings
- react
- main.py
- docs/README.md
- environment
- analyze
- Settings
- test_rag.py
- Vaqard HTTP API (v1)
- json
- test_insider_alerts.py
- ADR-0002: SQLite + FTS5 as the only database
- Vaqard HTTP API (v1)
- mobile/package.json
- BreachKit
- write_master_secret
- RagSearch
- test_commercial.py
- tauri.conf.json
- _serve
- sitePages
- session_or_code
- package.json
- test_screen_protect.py
- proofs.py
- docs/README.md
- rag.py
- test_leak_tracer.py
- compilerOptions
- caddy
- test_two_factor.py
- backup.py
- access.py
- pages.ts
- Native apps and screenshot protection
- Release and roll back an install
- test_accounts.py
- updates
- README.md
- account_links.py
- shamir.py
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
- _client
- shamir.py
- .application
- billing.py
- scripts
- test_cache_keys_are_per_install
- test_audit_export.py
- test_employee_upload.py
- adr/README.md
- llm_guard.py
- fleet.py
- register
- experiments.py
- api
- crash.py
- test_roles_permissions.py
- Demo runbook (finale, 5 Dec 2026)
- json
- Contributing to Vaqard
- lifecycle.py
- Launch checklist: everything before Kavach goes to a paying company
- crash.py
- services
- keygen
- api
- CapacitorView.swift
- errors.py
- CapacitorView.swift
- startTracking
- Data map (DPDP Act 2023, DPDP Rules 2025)
- org.py
- billing.py
- Standout features for commercial Kavach (6 Dec 2026)
- fitz
- agent.py
- test_email_otp.py
- Vaqard documentation
- PRICING.md
- KavachBridgeViewController
- Changelog
- ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo
- ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints
- ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM
- ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero
- PRICING.md
- layout.ts
- on
- .__init__
- Settings
- Master plan
- docker
- build.rs
- main.rs
- json
- CapApp-SPM/README.md
- pnpm-workspace.yaml
- kavach/mailer.py
- capacitor.build.gradle
- android/build.gradle
- capacitor.settings.gradle
- test_audit_export.py
- variables.gradle
- backup.py
- portal.py
- test
- backups.py
- autopay.py
- console.py
- pages.ts
- App.tsx
- gate.py
- test_autopay.py
- utcnow
- live_company
- test_lifecycle.py
- steps
- cells.py
- test_llm_guard.py
- test_screen_protect.py
- OracleCloud
- credits.py
- PRICING.md
- test_console.py
- postgres
- worker
- glitchtip
- FakeCloud
- dep
- content.ts
- People
- web
- x-control
- FakeRazorpayAPI
- Architecture
- Runbook: control plane (deploy, operate, recover)
- scripts
- services
- caddy
- adr/README.md
- Contributing to Vaqard
- Harkeswanen control plane
- Future updates (roadmap)
- articles.ts
- postgres
- ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519
- ADR-0005: One install, one server and one master key per company
- ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer
- ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection
- 0016. Control plane is a separate package
- 0017. Razorpay as the payment gateway
- 0018. PostgreSQL records database with append-only ledgers
- 0019. Scale-to-zero with office hours, a wake gate and a cell agent
- 0021. Self-hosted GlitchTip for crash reports
- 0022. UPI AutoPay renewals and nightly encrypted backups
- Back up and restore an install
- gate.js
- 0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90
- 10-glitchtip.sh

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 198 edges
2. `utcnow()` - 71 edges
3. `Database` - 71 edges
4. `Settings` - 70 edges
5. `useAuth()` - 65 edges
6. `Settings` - 51 edges
7. `react` - 50 edges
8. `User` - 47 edges
9. `write_master_secret()` - 47 edges
10. `now_iso()` - 45 edges

## Surprising Connections (you probably didn't know these)
- `Request flows` --references--> `audit_log()`  [INFERRED]
  docs/ARCHITECTURE.md → control-plane/control/console.py
- `Decision` --references--> `migrate()`  [INFERRED]
  docs/adr/0018-postgres-records-database.md → control-plane/control/db.py
- `Data model (SQLite, one file)` --references--> `audit_log()`  [INFERRED]
  docs/ARCHITECTURE.md → control-plane/control/console.py
- `Data model (SQLite, one file)` --references--> `employees()`  [INFERRED]
  docs/ARCHITECTURE.md → apps/api/kavach/main.py
- `Data model (SQLite, one file)` --references--> `master_key_id()`  [INFERRED]
  docs/ARCHITECTURE.md → apps/api/kavach/main.py

## Import Cycles
- 2-file cycle: `control-plane/control/autopay.py -> control-plane/control/billing.py -> control-plane/control/autopay.py`

## Communities (203 total, 28 thin omitted)

### Community 0 - "useToast"
Cohesion: 0.08
Nodes (24): 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting, 3.3 Payments and app stores, 3.4 Other fixed costs (per month, ex-GST) (+16 more)

### Community 1 - "test_ops.py"
Cohesion: 0.22
Nodes (7): _int(), LlmGuard, Report, _shingles(), _transport(), _guard(), test_out_of_scope_chunks_dropped_and_context_capped()

### Community 2 - "Request"
Cohesion: 0.16
Nodes (23): aadhaar(), verhoeff_ok(), _aadhaar(), _client(), _h(), _owners(), _payslips(), _setup() (+15 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.32
Nodes (8): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available()

### Community 4 - "now_iso"
Cohesion: 0.06
Nodes (68): Milestone, Progress, ProgressTask, ProofRun, tierOf(), RoleBadge(), findAnchor(), focusGuideButton() (+60 more)

### Community 5 - "create_app"
Cohesion: 0.07
Nodes (44): password_problem(), create_app(), approve(), audit_verify(), change_password(), _check_approvals(), _check_dept(), _check_role() (+36 more)

### Community 6 - "test_commercial.py"
Cohesion: 0.09
Nodes (33): asList(), KDocument, qs(), ScanBadge(), TypeBadge(), CopyLinkButton(), copy(), copyText() (+25 more)

### Community 7 - "Progress.tsx"
Cohesion: 0.12
Nodes (17): ForgotBody, _now(), register(), check(), digest(), forgot(), invite(), issue() (+9 more)

### Community 8 - "test_proofs.py"
Cohesion: 0.08
Nodes (32): NoQueryStrings, my_access(), _audit(), _demo(), test_access_log_drops_query_strings(), test_audit_details_mask_typed_secrets_ids_and_emails(), test_demo_password_never_reaches_the_browser(), test_demo_sign_in_is_off_outside_demo_mode() (+24 more)

### Community 9 - "test_access_audit.py"
Cohesion: 0.05
Nodes (41): AccessEntry, Account, ApprovalTicket, AUDIT_ACTIONS, AuditEntry, AuditOutcome, AuditPage, Checkpoint (+33 more)

### Community 10 - "create_app"
Cohesion: 0.08
Nodes (34): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, react-dom@^19.3.1 (+26 more)

### Community 11 - "Database"
Cohesion: 0.07
Nodes (34): authenticate(), can_open(), issue_token(), load_user(), LoginRefused, User, user_from_token(), visible_clause() (+26 more)

### Community 12 - "otp.py"
Cohesion: 0.07
Nodes (36): AppConfig, AuditVerify, onApiError(), SignIn, tokenStore, User, AuthProvider(), AuthState (+28 more)

### Community 13 - "autopay.py"
Cohesion: 0.13
Nodes (17): demo_login(), login(), otp_resend(), email_for(), session_or_code(), test_email(), masked_name(), device_trusted() (+9 more)

### Community 14 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.40
Nodes (4): ADR-0002: SQLite + FTS5 as the only database, Consequences, Context, Decision

### Community 15 - "api.ts"
Cohesion: 0.08
Nodes (24): read_master_secret(), CaptureEventBody, DeleteRequestBody, DemoLoginBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody (+16 more)

### Community 16 - "native.ts"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 17 - "write_master_secret"
Cohesion: 0.19
Nodes (8): write_master_secret(), client(), client(), test_setup_code_guards_a_public_fresh_install(), client(), _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app()

### Community 18 - "register"
Cohesion: 0.14
Nodes (25): _accept_vaqard_names(), two_proportion_p(), audit(), client(), _exp(), login(), outbox(), reports() (+17 more)

### Community 19 - "utcnow"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_ENV, KAVACH_FEATURES, KAVACH_PUBLIC_URL (+23 more)

### Community 20 - "shamir.py"
Cohesion: 0.18
Nodes (19): load_settings(), _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured() (+11 more)

### Community 21 - "Settings"
Cohesion: 0.06
Nodes (25): AckBody, DecoyBody, WatchedAuditLog, AuditLog, _entry_hash(), _default_key_file(), Settings, decrypt_file() (+17 more)

### Community 22 - "react"
Cohesion: 0.22
Nodes (10): client(), last(), person(), _settings(), test_company_cannot_lock_itself_out(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited() (+2 more)

### Community 23 - "main.py"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 24 - "docs/README.md"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 25 - "environment"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 26 - "analyze"
Cohesion: 0.05
Nodes (44): name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, name (+36 more)

### Community 27 - "Settings"
Cohesion: 0.06
Nodes (22): build(), LazyCloud, main(), app_env(), _env(), render(), load(), Settings (+14 more)

### Community 28 - "test_rag.py"
Cohesion: 0.15
Nodes (23): post(), HELP_EVENT, KINDS, DataRequest, ExperimentResult, ExperimentVariant, ops, SalesLead (+15 more)

### Community 29 - "Vaqard HTTP API (v1)"
Cohesion: 0.10
Nodes (6): Alerts, _env_int(), _iso(), _now(), routes(), Rules

### Community 30 - "json"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 31 - "test_insider_alerts.py"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 32 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.14
Nodes (13): Architecture, Company, Configuration, Deployment, Development, Features, License, Quick start (+5 more)

### Community 33 - "Vaqard HTTP API (v1)"
Cohesion: 0.08
Nodes (53): api, ApiError, APPROVABLE, auditOutcome(), Employee, UploadRequest, ACTION_GROUP, ActionBadge() (+45 more)

### Community 34 - "mobile/package.json"
Cohesion: 0.15
Nodes (3): _key(), mask(), RagSearch

### Community 35 - "BreachKit"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 36 - "write_master_secret"
Cohesion: 0.17
Nodes (6): graphify (repo knowledge graph), Working on this repo, Chat log, Master prompt (owner's brief), Other checks, OWASP Top 10 (2021) review

### Community 37 - "RagSearch"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 38 - "test_commercial.py"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 39 - "tauri.conf.json"
Cohesion: 0.16
Nodes (17): check_second_factor(), throttle(), totp_enable(), totp_start(), _backup_hash(), code_at(), _keys(), match_step() (+9 more)

### Community 40 - "_serve"
Cohesion: 0.15
Nodes (14): allow_event(), client_platform(), event_detail(), get_mode(), refusal(), set_mode(), viewing_allowed(), capture_event() (+6 more)

### Community 41 - "sitePages"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department(), test_lockout_after_five_failures_and_admin_reset_unlocks() (+2 more)

### Community 42 - "session_or_code"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 43 - "package.json"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 44 - "test_screen_protect.py"
Cohesion: 0.51
Nodes (8): ask(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload(), upload()

### Community 45 - "proofs.py"
Cohesion: 0.21
Nodes (9): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default(), test_change_lock() (+1 more)

### Community 46 - "docs/README.md"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 47 - "rag.py"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 48 - "test_leak_tracer.py"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 49 - "compilerOptions"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 50 - "caddy"
Cohesion: 0.25
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 51 - "test_two_factor.py"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 52 - "backup.py"
Cohesion: 0.06
Nodes (36): concurrency, cancel-in-progress, group, DIGEST, IMAGE, env, name, permissions (+28 more)

### Community 53 - "access.py"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 54 - "pages.ts"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 55 - "Native apps and screenshot protection"
Cohesion: 0.11
Nodes (24): Shield, SHIELD_TEXT, startNativeCaptureAudit(), useScreenGuard(), ToastProvider(), initNative(), isNativeApp(), nativePlatform() (+16 more)

### Community 56 - "Release and roll back an install"
Cohesion: 0.28
Nodes (9): _company(), email_upload_request(), run(), recovery_key(), recovery_key_confirm(), recovery_key_or_410(), recovery_key_pending(), recovery_key_split() (+1 more)

### Community 57 - "test_accounts.py"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 58 - "updates"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 59 - "README.md"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 60 - "account_links.py"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 61 - "shamir.py"
Cohesion: 0.25
Nodes (8): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (vaqard.vaquah.in), ₹0/month, Email sign-in codes, Signed image updates (once `release.yml` has run on main), Two-factor after the first deploy with it, Update

### Community 62 - "io"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 63 - "Changelog"
Cohesion: 0.33
Nodes (6): 2026-12-04: v1, 2026-12-05 / 06: finale and first production install, 2026-12-06: commercial release (merged 6 Dec 23:03 IST to 7 Dec 02:22 IST), 2026-12-07: security follow-ups, Changelog, Unreleased (open PRs)

### Community 64 - "test_email_otp.py"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 65 - "ProtectedHostViewController"
Cohesion: 0.06
Nodes (27): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), encrypt_file() (+19 more)

### Community 66 - "api"
Cohesion: 0.21
Nodes (8): Build, Finale checklist, Owner (manual), Decisions, Decisions, Master plan, Status board, Timeline

### Community 67 - "redis"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 69 - "ocr.py"
Cohesion: 0.13
Nodes (18): _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload(), new_code() (+10 more)

### Community 70 - "test_approvals.py"
Cohesion: 0.12
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 71 - "kit.py"
Cohesion: 0.25
Nodes (6): key_id_in(), KitError, seal(), _stretch(), unseal(), main()

### Community 72 - "_client"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 73 - "shamir.py"
Cohesion: 0.19
Nodes (14): split_recovery_kit(), master_key_id(), _checksum(), combine(), decode(), _div(), encode(), _mul() (+6 more)

### Community 75 - "billing.py"
Cohesion: 0.09
Nodes (33): always_on_off(), always_on_order(), _apply(), BillingError, change_plan(), Checkout, credits_order(), _invoice() (+25 more)

### Community 76 - "scripts"
Cohesion: 0.19
Nodes (4): _float(), _int(), LoadMeter, RagConfig

### Community 77 - "test_cache_keys_are_per_install"
Cohesion: 0.06
Nodes (21): capture(), clean(), ClientError, register(), client_error(), scrub(), start(), _walk() (+13 more)

### Community 78 - "test_audit_export.py"
Cohesion: 0.29
Nodes (15): alerts(), _client(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once() (+7 more)

### Community 79 - "test_employee_upload.py"
Cohesion: 0.38
Nodes (7): client(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 80 - "adr/README.md"
Cohesion: 0.26
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 81 - "llm_guard.py"
Cohesion: 0.25
Nodes (7): image, pull_policy, image, pull_policy, services, kavach, keygen

### Community 82 - "fleet.py"
Cohesion: 0.10
Nodes (23): upload_request(), audit_export(), delete_request(), list_documents(), proofs_run(), retype(), vault_proof(), view() (+15 more)

### Community 83 - "register"
Cohesion: 0.31
Nodes (11): _client(), _enrol(), _h(), test_admin_must_enrol_before_anything_else(), test_another_admin_resets_a_lost_phone(), test_employees_are_not_forced_and_can_opt_in(), test_html_pages_get_a_strict_content_security_policy(), test_off_switch_keeps_the_old_flow() (+3 more)

### Community 85 - "api"
Cohesion: 0.24
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 86 - "crash.py"
Cohesion: 0.30
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 87 - "test_roles_permissions.py"
Cohesion: 0.36
Nodes (7): Incidents(), fail(), report(), saveMitigation(), submit(), localNow(), toIso()

### Community 88 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 89 - "json"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 91 - "lifecycle.py"
Cohesion: 0.09
Nodes (26): apply_paid(), ServerSpec, emails(), log_event(), token(), close_session(), Fleet, minutes_left() (+18 more)

### Community 93 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 94 - "crash.py"
Cohesion: 0.48
Nodes (4): clean(), init(), scrub(), _walk()

### Community 95 - "services"
Cohesion: 0.35
Nodes (9): client(), last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection() (+1 more)

### Community 96 - "keygen"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 98 - "CapacitorView.swift"
Cohesion: 0.17
Nodes (6): CapacitorApp, .body, CapacitorView, KavachBridgeViewController, Capacitor, SwiftUI

### Community 100 - "CapacitorView.swift"
Cohesion: 0.16
Nodes (7): MainActivity, Build locally, Identity (rename here), Native apps and screenshot protection, Screenshot protection by platform, Server side (`KAVACH_FEATURES=screen_protect`), Test on real devices before a release

### Community 101 - "startTracking"
Cohesion: 0.09
Nodes (32): problems(), now_iso(), EraseBody, register(), ask(), close_requests(), employee(), erase() (+24 more)

### Community 102 - "Data map (DPDP Act 2023, DPDP Rules 2025)"
Cohesion: 0.25
Nodes (5): Before you release, Never, Release, Release and roll back an install, Roll back

### Community 103 - "org.py"
Cohesion: 0.11
Nodes (9): Event, EventBatch, register(), ApprovalBody, Denied, OrderBody, RoleBody, RolePatch (+1 more)

### Community 104 - "billing.py"
Cohesion: 0.33
Nodes (6): Data map (DPDP Act 2023, DPDP Rules 2025), Inside each company install (one server per company), Leaves the install only when switched on, Rights and duties covered in the product, Roles under the Act, Sub-processors (for the DPA)

### Community 105 - "Standout features for commercial Kavach (6 Dec 2026)"
Cohesion: 0.40
Nodes (3): fake_gemini(), fake_transport(), _vec()

### Community 106 - "fitz"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 107 - "agent.py"
Cohesion: 0.07
Nodes (12): Agent, _b64d(), create_app(), verify_licence(), agent(), _client(), _licence(), test_active_licence_passes_writes_and_tracks_activity() (+4 more)

### Community 108 - "test_email_otp.py"
Cohesion: 0.33
Nodes (6): History (5 Dec finale), Operations, Product and design, Security and compliance, Start here, Vaqard documentation

### Community 110 - "PRICING.md"
Cohesion: 0.33
Nodes (6): 1. Triage (first hour), 2. Contain, 3. Notify, 4. Recover and learn, Deadlines (India), Incident response

### Community 111 - "KavachBridgeViewController"
Cohesion: 0.40
Nodes (4): ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo, Consequences, Context, Decision

### Community 112 - "Changelog"
Cohesion: 0.22
Nodes (3): AppDelegate, SceneDelegate, UIKit

### Community 113 - "ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo"
Cohesion: 0.40
Nodes (4): ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints, Consequences, Context, Decision

### Community 114 - "ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints"
Cohesion: 0.40
Nodes (4): ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none, Consequences, Context, Decision

### Community 127 - "layout.ts"
Cohesion: 0.10
Nodes (23): EVENT_NAME, SITE_JS, PRICING, rupees(), CSS_PATH, current(), ESC, JS_PATH (+15 more)

### Community 128 - "on"
Cohesion: 0.40
Nodes (4): ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default, Consequences, Context, Decision

### Community 129 - ".__init__"
Cohesion: 0.40
Nodes (4): ADR-0008: Company-defined role ladder and permission matrix, no built-in admin, Consequences, Context, Decision

### Community 130 - "Settings"
Cohesion: 0.21
Nodes (8): _features(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 131 - "Master plan"
Cohesion: 0.40
Nodes (4): ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM, Consequences, Context, Decision

### Community 132 - "docker"
Cohesion: 0.40
Nodes (4): ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback, Consequences, Context, Decision

### Community 133 - "build.rs"
Cohesion: 0.40
Nodes (4): ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero, Consequences, Context, Decision

### Community 134 - "main.rs"
Cohesion: 0.40
Nodes (4): ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`, Consequences, Context, Decision

### Community 135 - "json"
Cohesion: 0.15
Nodes (16): all_roles(), approval_problems(), can_assign(), effective_approvals(), lockout_problem(), rank_of(), role_json(), role_row() (+8 more)

### Community 136 - "CapApp-SPM/README.md"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 137 - "pnpm-workspace.yaml"
Cohesion: 0.40
Nodes (4): ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs), Consequences, Context, Decision

### Community 138 - "kavach/mailer.py"
Cohesion: 0.40
Nodes (4): Change note: role-based access with a per-access audit log, Show it live (about 3 minutes), Tests that prove it, The change we were given

### Community 139 - "capacitor.build.gradle"
Cohesion: 0.28
Nodes (3): build_xlsx(), outcome_of(), _text()

### Community 140 - "android/build.gradle"
Cohesion: 0.29
Nodes (7): 1. The public install (vaqard.vaquah.in), 2. Before the first paying company, 3. Apps (only when wanted), Control plane accounts (PR 30), Done, Owner setup guide, Resend key for email sign-in codes on kavach/vaqard (asked 6 Dec)

### Community 141 - "capacitor.settings.gradle"
Cohesion: 0.27
Nodes (4): _client(), test_every_k_subset_rebuilds_and_fewer_do_not(), test_split_kit_download_confirm_and_offline_rebuild(), test_split_kit_off_by_default()

### Community 142 - "test_audit_export.py"
Cohesion: 0.40
Nodes (5): At setup (company owner), Master key: Recovery Kit, split shares and wrong-key starts, Restore the key on a new server, Suspected key exposure, "This vault was created with a different master key"

### Community 143 - "variables.gradle"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 144 - "backup.py"
Cohesion: 0.08
Nodes (19): main(), BackupError, decrypt(), derive_key(), _Encryptor, _files(), _is_sqlite(), main() (+11 more)

### Community 145 - "portal.py"
Cohesion: 0.21
Nodes (32): GatewayError, after_hours_people(), always_on(), autopay_return(), autopay_switch(), _back(), billing_login(), billing_login_form() (+24 more)

### Community 146 - "test"
Cohesion: 0.05
Nodes (41): run, CP_TEST_DATABASE_URL, POSTGRES_DB, POSTGRES_PASSWORD, name, runs-on, steps, timeout-minutes (+33 more)

### Community 147 - "backups.py"
Cohesion: 0.09
Nodes (15): done(), _due_after(), housekeeping(), last_done(), _one(), purge(), _remove(), start() (+7 more)

### Community 148 - "autopay.py"
Cohesion: 0.10
Nodes (15): authenticated(), cancel(), charged(), current(), describe(), on_event(), renewal_terms(), _set() (+7 more)

### Community 149 - "console.py"
Cohesion: 0.22
Nodes (24): adjust_credits(), audit(), audit_log(), _cell(), _csrf(), customer(), customers(), dashboard() (+16 more)

### Community 150 - "pages.ts"
Cohesion: 0.22
Nodes (32): icon(), esc(), btn(), contact(), ctaBand(), disclosure(), download(), faq() (+24 more)

### Community 151 - "App.tsx"
Cohesion: 0.11
Nodes (22): App(), PAGES, HelpDialog(), Layout(), useNav(), ShieldIcon(), startErrorReports(), onError() (+14 more)

### Community 152 - "gate.py"
Cohesion: 0.16
Nodes (17): _company(), gate_code(), gate_page(), gate_status(), _gate_user(), gate_verify(), status(), wake() (+9 more)

### Community 153 - "test_autopay.py"
Cohesion: 0.21
Nodes (23): company_id(), pay(), row(), signup(), _approve(), _charged(), _setup(), test_a_charge_renews_exactly_once() (+15 more)

### Community 154 - "utcnow"
Cohesion: 0.19
Nodes (14): accept_invite(), check_code(), create_session(), end_session(), invite_staff(), invited(), issue_code(), otpauth_uri() (+6 more)

### Community 155 - "live_company"
Cohesion: 0.24
Nodes (18): grant(), live_company(), mon(), _asleep(), _state(), test_after_hours_wake_needs_a_listed_person_and_credits(), test_balance_alerts_once_per_threshold(), test_busy_uploads_finish_before_sleep() (+10 more)

### Community 156 - "test_lifecycle.py"
Cohesion: 0.16
Nodes (13): b64(), unb64(), verify(), beat(), register_and_beat(), token(), set_period_end(), run() (+5 more)

### Community 157 - "steps"
Cohesion: 0.10
Nodes (19): GH_TOKEN, REF, jobs, push, name, on, push, workflow_dispatch (+11 more)

### Community 158 - "cells.py"
Cohesion: 0.25
Nodes (10): backup_done(), backup_start(), BackupDone, get_licence(), heartbeat(), Heartbeat, register(), Register (+2 more)

### Community 159 - "test_llm_guard.py"
Cohesion: 0.25
Nodes (11): strip_injection(), _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_injection_text_in_documents_is_cut() (+3 more)

### Community 160 - "test_screen_protect.py"
Cohesion: 0.31
Nodes (11): client(), first_doc(), last(), login(), make(), set_mode(), test_apps_mode_refuses_the_browser_with_audit(), test_capture_attempts_are_audited_with_the_document_only_if_visible() (+3 more)

### Community 162 - "credits.py"
Cohesion: 0.31
Nodes (6): balance(), chargeable(), debit_session(), expire(), month_start(), used_this_month()

### Community 163 - "PRICING.md"
Cohesion: 0.18
Nodes (4): How the numbers are built, Pricing (current proposal), margin(), min_fee()

### Community 164 - "test_console.py"
Cohesion: 0.38
Nodes (10): new_totp_secret(), totp_at(), add_staff(), login(), test_lockout_after_five_failures(), test_roles_and_export(), test_staff_actions_need_csrf(), test_staff_needs_password_and_totp() (+2 more)

### Community 165 - "postgres"
Cohesion: 0.17
Nodes (12): POSTGRES_DB, POSTGRES_PASSWORD_FILE, POSTGRES_USER, interval, retries, test, environment, healthcheck (+4 more)

### Community 166 - "worker"
Cohesion: 0.17
Nodes (12): disable, worker, build, command, env_file, healthcheck, image, read_only (+4 more)

### Community 167 - "glitchtip"
Cohesion: 0.18
Nodes (11): ENABLE_ADMIN, ENABLE_OPENAPI, ENABLE_USER_REGISTRATION, SERVER_ROLE, depends_on, env_file, environment, image (+3 more)

### Community 169 - "dep"
Cohesion: 0.20
Nodes (9): can_upload(), client_ip(), feature(), guardrails(), ip_limit(), dep(), needs_2fa_setup(), require() (+1 more)

### Community 170 - "content.ts"
Cohesion: 0.24
Nodes (8): FAQ, Feature, featureBySlug(), FEATURES, SITE, cache, IconName, ICONS

### Community 171 - "People"
Cohesion: 0.33
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 172 - "web"
Cohesion: 0.22
Nodes (9): web, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 173 - "x-control"
Cohesion: 0.22
Nodes (9): x-control, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 175 - "Architecture"
Cohesion: 0.25
Nodes (8): employees(), Architecture, Control plane (6 Dec 2026), Data model (SQLite, one file), Module map (`apps/api/kavach`), Module map (apps/api/kavach), One install, Request flows

### Community 176 - "Runbook: control plane (deploy, operate, recover)"
Cohesion: 0.25
Nodes (8): 1. One-time Oracle setup (Harkeswanen tenancy, Pay As You Go), 2. Deploy the control plane, 3. First real company (test mode end to end), 4. Everyday operations, 5. Backups and recovery, Company servers (nightly, ADR 0022), Control plane, Runbook: control plane (deploy, operate, recover)

### Community 177 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 178 - "services"
Cohesion: 0.29
Nodes (6): services, volumes, caddy-config, caddy-data, glitchtip-uploads, pg-data

### Community 179 - "caddy"
Cohesion: 0.29
Nodes (7): depends_on, env_file, image, ports, restart, volumes, caddy

### Community 181 - "Contributing to Vaqard"
Cohesion: 0.33
Nodes (6): Contributing to Vaqard, Docs (owner rule, as in Invaq), Rules that protect customers, Secrets, Style, Workflow

### Community 182 - "Harkeswanen control plane"
Cohesion: 0.33
Nodes (6): Harkeswanen control plane, How the pieces talk, Limits to know, Run it locally, Run the tests, Settings

### Community 183 - "Future updates (roadmap)"
Cohesion: 0.33
Nodes (6): Control plane follow-ups (after PR 30), Future updates (roadmap), Not planned, Phase 1: product fixes on the same server (done, PRs 21–29), Phase 2: sell and run many companies, Phase 3: larger and regulated customers

### Community 184 - "articles.ts"
Cohesion: 0.40
Nodes (4): Article, ARTICLES, runs(), md()

### Community 185 - "postgres"
Cohesion: 0.40
Nodes (5): postgres, condition, depends_on, depends_on, depends_on

### Community 186 - "ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519"
Cohesion: 0.40
Nodes (4): ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519, Consequences, Context, Decision

### Community 187 - "ADR-0005: One install, one server and one master key per company"
Cohesion: 0.40
Nodes (4): ADR-0005: One install, one server and one master key per company, Consequences, Context, Decision

### Community 188 - "ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer"
Cohesion: 0.40
Nodes (4): ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer, Consequences, Context, Decision

### Community 189 - "ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection"
Cohesion: 0.40
Nodes (4): ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection, Consequences, Context, Decision

### Community 190 - "0016. Control plane is a separate package"
Cohesion: 0.40
Nodes (4): 0016. Control plane is a separate package, Consequences, Context, Decision

### Community 191 - "0017. Razorpay as the payment gateway"
Cohesion: 0.40
Nodes (4): 0017. Razorpay as the payment gateway, Consequences, Context, Decision

### Community 192 - "0018. PostgreSQL records database with append-only ledgers"
Cohesion: 0.40
Nodes (4): 0018. PostgreSQL records database with append-only ledgers, Consequences, Context, Decision

### Community 193 - "0019. Scale-to-zero with office hours, a wake gate and a cell agent"
Cohesion: 0.40
Nodes (4): 0019. Scale-to-zero with office hours, a wake gate and a cell agent, Consequences, Context, Decision

### Community 194 - "0021. Self-hosted GlitchTip for crash reports"
Cohesion: 0.40
Nodes (4): 0021. Self-hosted GlitchTip for crash reports, Consequences, Context, Decision

### Community 195 - "0022. UPI AutoPay renewals and nightly encrypted backups"
Cohesion: 0.40
Nodes (4): 0022. UPI AutoPay renewals and nightly encrypted backups, AutoPay, Backups, Rejected

### Community 196 - "Back up and restore an install"
Cohesion: 0.40
Nodes (5): Back up and restore an install, Data backup (manual), Key, Restore drill, Restore (same or new server)

### Community 197 - "gate.js"
Cohesion: 1.00
Nodes (3): poll(), say(), wake()

### Community 198 - "0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90"
Cohesion: 0.50
Nodes (3): 0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90, Consequences, Decision

## Knowledge Gaps
- **3 isolated node(s):** `PackageDescription`, `vaqard-desktop`, `.isCaptured`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1210 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **28 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `Settings`, `Documents.tsx`, `Request`, `Progress.tsx`, `test_proofs.py`, `json`, `CapApp-SPM/README.md`, `capacitor.build.gradle`, `Database`, `autopay.py`, `capacitor.settings.gradle`, `api.ts`, `write_master_secret`, `register`, `shamir.py`, `Settings`, `react`, `Vaqard HTTP API (v1)`, `test_screen_protect.py`, `mobile/package.json`, `tauri.conf.json`, `_serve`, `dep`, `sitePages`, `test_screen_protect.py`, `proofs.py`, `Architecture`, `Release and roll back an install`, `ProtectedHostViewController`, `ocr.py`, `test_approvals.py`, `_client`, `shamir.py`, `test_cache_keys_are_per_install`, `test_audit_export.py`, `test_employee_upload.py`, `fleet.py`, `register`, `crash.py`, `services`, `startTracking`?**
  _High betweenness centrality (0.079) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `create_app()` (e.g. with `LoginRefused` and `User`) actually correct?**
  _`create_app()` has 7 INFERRED edges - model-reasoned connections that need verification._
- **What connects `PackageDescription`, `vaqard-desktop`, `.isCaptured` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `useToast` be split into smaller, more focused modules?**
  _Cohesion score 0.08333333333333333 - nodes in this community are weakly interconnected._
- **Why does `Final-round changes: ready to switch on` connect `test_proofs.py` to `ProtectedHostViewController`, `write_master_secret`, `create_app`, `_serve`, `Database`, `autopay.py`, `Settings`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 27 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 27 INFERRED edges - model-reasoned connections that need verification._
- **Should `now_iso` be split into smaller, more focused modules?**
  _Cohesion score 0.05553923009109609 - nodes in this community are weakly interconnected._