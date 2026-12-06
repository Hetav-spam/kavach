# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 307 files · ~191,712 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 42 file(s) not represented in the graph (top: (none) 14, .xml 10, .example 3)

## Summary
- 3430 nodes · 8788 edges · 199 communities (169 shown, 30 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 400 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `33e122f7`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- useToast
- test_ops.py
- Request
- samples_gen.py
- now_iso
- environment
- now_iso
- create_app
- Database
- test_access_audit.py
- create_app
- App.tsx
- mount
- App.tsx
- ADR-0002: SQLite + FTS5 as the only database
- api.ts
- vaqard/main.py
- LlmGuard
- account_links.py
- Alerts
- Settings
- crypto.py
- react
- test_split_recovery.py
- docs/README.md
- useAuth
- analyze
- Settings
- Vaqard HTTP API (v1)
- Vaqard HTTP API (v1)
- json
- test_audit_export.py
- ADR-0002: SQLite + FTS5 as the only database
- Vaqard HTTP API (v1)
- test_cache_keys_are_per_install
- Vaqard HTTP API (v1)
- write_master_secret
- RagSearch
- test_commercial.py
- tauri.conf.json
- org.py
- RagSearch
- session_or_code
- package.json
- test_screen_protect.py
- proofs.py
- docs/README.md
- vaqard/config.py
- test_leak_tracer.py
- errors.py
- caddy
- pathlib
- test_two_factor.py
- Razorpay
- pages.ts
- Native apps and screenshot protection
- articles.ts
- vaqard
- updates
- README.md
- account_links.py
- shamir.py
- io
- Changelog
- test_email_otp.py
- ProtectedHostViewController
- api
- BreachKit
- User
- ocr.py
- test_approvals.py
- kit.py
- test_backups.py
- shamir.py
- .application
- utcnow
- scripts
- test_cache_keys_are_per_install
- lucide-react
- test_employee_upload.py
- adr/README.md
- live_company
- vaqard/__init__.py
- react
- fleet.py
- utcnow
- .__init__
- leaktrace.py
- Demo runbook (finale, 5 Dec 2026)
- audit_export.py
- Contributing to Vaqard
- audit_export.py
- write_master_secret
- now_iso
- crash.py
- services
- test_no_leaks.py
- api
- CapacitorView.swift
- test_screen_protect.py
- totp.py
- startTracking
- test_cache_keys_are_per_install
- org.py
- billing.py
- ocr.py
- How it works, in diagrams
- Roles
- io
- org.py
- .__init__
- KavachBridgeViewController
- errors.py
- ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo
- ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints
- dsr.py
- test_lifecycle.py
- People
- ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero
- ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer
- load_demo.py
- scripts
- ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)
- Incidents.tsx
- ARCHITECTURE.md
- credits.py
- Quota
- layout.ts
- on
- .__init__
- Settings
- Master plan
- ARCHITECTURE.md
- ops.test.ts
- main.rs
- json
- CapApp-SPM/README.md
- backup.py
- kavach/mailer.py
- GeminiQueryEmbedder
- android/build.gradle
- capacitor.settings.gradle
- test_audit_export.py
- Changelog
- backup.py
- portal.py
- Future updates (roadmap)
- backups.py
- autopay.py
- console.py
- pages.ts
- deploy.md
- gate.py
- test_autopay.py
- utcnow
- live_company
- sanitize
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
- ADR-0002: SQLite + FTS5 as the only database
- FakeCloud
- ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints
- content.ts
- People
- web
- x-control
- ops.test.ts
- sanitize
- scripts
- Change note: role-based access with a per-access audit log
- caddy
- fake_gemini
- verhoeff_ok
- postgres
- ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519
- ADR-0005: One install, one server and one master key per company
- ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer
- verhoeff_ok

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 200 edges
2. `Database` - 71 edges
3. `utcnow()` - 71 edges
4. `Settings` - 70 edges
5. `useAuth()` - 65 edges
6. `Settings` - 51 edges
7. `react` - 50 edges
8. `User` - 47 edges
9. `write_master_secret()` - 47 edges
10. `now_iso()` - 45 edges

## Surprising Connections (you probably didn't know these)
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/vaqard/main.py
- `Decision` --references--> `audit_log()`  [INFERRED]
  docs/adr/0004-append-only-hash-chained-audit-log.md → control-plane/control/console.py
- `Request flows` --references--> `audit_log()`  [INFERRED]
  docs/ARCHITECTURE.md → control-plane/control/console.py
- `Decision` --references--> `migrate()`  [INFERRED]
  docs/adr/0018-postgres-records-database.md → control-plane/control/db.py
- `Final-round changes: ready to switch on` --references--> `test_mask_ids()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/tests/test_units.py

## Import Cycles
- 2-file cycle: `control-plane/control/autopay.py -> control-plane/control/billing.py -> control-plane/control/autopay.py`

## Communities (199 total, 30 thin omitted)

### Community 0 - "useToast"
Cohesion: 0.22
Nodes (32): icon(), esc(), btn(), contact(), ctaBand(), disclosure(), download(), faq() (+24 more)

### Community 1 - "test_ops.py"
Cohesion: 0.09
Nodes (26): StackedLogo(), Wordmark(), Shield, startNativeCaptureAudit(), useScreenGuard(), initNative(), isNativeApp(), nativePlatform() (+18 more)

### Community 2 - "Request"
Cohesion: 0.06
Nodes (68): Milestone, Progress, PROGRESS_EVENT, ProgressTask, tierOf(), findAnchor(), focusGuideButton(), Place (+60 more)

### Community 3 - "samples_gen.py"
Cohesion: 0.23
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 4 - "now_iso"
Cohesion: 0.07
Nodes (45): api, asList(), AuditVerify, KDocument, qs(), SearchMode, SearchResponse, SearchStatus (+37 more)

### Community 5 - "environment"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, OLLAMA_API_KEY, OLLAMA_MODEL, OLLAMA_URL, VAQARD_AI_PROVIDER, VAQARD_EMAIL_OTP (+23 more)

### Community 6 - "now_iso"
Cohesion: 0.15
Nodes (27): _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_poisoned_document_cannot_steer_the_model(), _client() (+19 more)

### Community 7 - "create_app"
Cohesion: 0.05
Nodes (55): create_app(), approve(), audit_verify(), can_upload(), _check_approvals(), _check_dept(), _check_role(), client_ip() (+47 more)

### Community 8 - "Database"
Cohesion: 0.09
Nodes (31): authenticate(), can_open(), load_user(), LoginRefused, User, user_from_token(), visible_clause(), Database (+23 more)

### Community 9 - "test_access_audit.py"
Cohesion: 0.08
Nodes (34): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, react-dom@^19.3.1 (+26 more)

### Community 10 - "create_app"
Cohesion: 0.08
Nodes (31): _audit(), _demo(), test_access_log_drops_query_strings(), test_audit_details_mask_typed_secrets_ids_and_emails(), test_demo_password_never_reaches_the_browser(), test_demo_sign_in_is_off_outside_demo_mode(), test_validation_errors_do_not_echo_what_was_sent(), docs() (+23 more)

### Community 11 - "App.tsx"
Cohesion: 0.06
Nodes (42): Account, AppConfig, APPROVABLE, ApprovalTicket, AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS() (+34 more)

### Community 12 - "mount"
Cohesion: 0.09
Nodes (32): all_roles(), approval_problems(), can_assign(), lockout_problem(), problems(), rank_of(), role_json(), role_row() (+24 more)

### Community 13 - "App.tsx"
Cohesion: 0.09
Nodes (34): AccessEntry, AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, App(), PAGES, ActionBadge() (+26 more)

### Community 14 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.06
Nodes (31): if, name, runs-on, steps, strategy, timeout-minutes, jobs, analyze (+23 more)

### Community 15 - "api.ts"
Cohesion: 0.05
Nodes (35): How the numbers are built, Pricing (current proposal), business(), customer(), fixed(), margin(), margin(), min_fee() (+27 more)

### Community 16 - "vaqard/main.py"
Cohesion: 0.11
Nodes (23): CaptureEventBody, DeleteRequestBody, DemoLoginBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody (+15 more)

### Community 17 - "LlmGuard"
Cohesion: 0.16
Nodes (9): _guard(), test_injection_text_in_documents_is_cut(), test_out_of_scope_chunks_dropped_and_context_capped(), _int(), LlmGuard, Report, _shingles(), strip_injection() (+1 more)

### Community 18 - "account_links.py"
Cohesion: 0.07
Nodes (30): ForgotBody, _now(), register(), check(), digest(), forgot(), invite(), issue() (+22 more)

### Community 19 - "Alerts"
Cohesion: 0.10
Nodes (6): Alerts, _env_int(), _iso(), _now(), routes(), Rules

### Community 20 - "Settings"
Cohesion: 0.11
Nodes (17): _default_key_file(), Settings, login(), session_or_code(), test_email(), masked_name(), check_setup(), device_trusted() (+9 more)

### Community 21 - "crypto.py"
Cohesion: 0.06
Nodes (34): test_fts_query_is_safe(), test_other_master_cannot_unwrap(), test_provider_switch(), test_rules_pick_best_and_tie_defers(), test_snippet_escapes_html(), test_wrap_roundtrip_and_binding(), by_gemini(), by_ollama() (+26 more)

### Community 22 - "react"
Cohesion: 0.07
Nodes (42): describe(), renewal_terms(), always_on_off(), always_on_order(), _apply(), BillingError, change_plan(), Checkout (+34 more)

### Community 23 - "test_split_recovery.py"
Cohesion: 0.07
Nodes (32): main(), key_id(), main(), _client(), test_bad_shares_are_caught(), test_every_k_subset_rebuilds_and_fewer_do_not(), test_split_kit_download_confirm_and_offline_rebuild(), test_split_kit_off_by_default() (+24 more)

### Community 24 - "docs/README.md"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 25 - "useAuth"
Cohesion: 0.08
Nodes (41): Decoy, InsiderAlert, useAuth(), LABEL, MyDataCard(), PageHeader(), SkeletonRows(), useDelayed() (+33 more)

### Community 26 - "analyze"
Cohesion: 0.25
Nodes (7): concurrency, cancel-in-progress, group, jobs, name, permissions, contents

### Community 27 - "Settings"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 28 - "Vaqard HTTP API (v1)"
Cohesion: 0.18
Nodes (10): Approval rules and tickets, Auth, Config, Documents, Employees, Feature-gated (404 when the flag is off), People (`people.manage`), Roles and permissions (company-defined ladder) (+2 more)

### Community 29 - "Vaqard HTTP API (v1)"
Cohesion: 0.19
Nodes (26): adjust_credits(), audit(), audit_log(), _cell(), _csrf(), customer(), customers(), dashboard() (+18 more)

### Community 30 - "json"
Cohesion: 0.31
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 31 - "test_audit_export.py"
Cohesion: 0.38
Nodes (7): client(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 32 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, VAQARD_DOMAIN, VAQARD_TRUST_PROXY (+8 more)

### Community 33 - "Vaqard HTTP API (v1)"
Cohesion: 0.19
Nodes (8): client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in(), _features()

### Community 34 - "test_cache_keys_are_per_install"
Cohesion: 0.16
Nodes (4): _payslips(), test_cache_keys_are_per_install(), test_semantic_only_hits_need_min_similarity(), TTLCache

### Community 35 - "Vaqard HTTP API (v1)"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 36 - "write_master_secret"
Cohesion: 0.08
Nodes (22): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+14 more)

### Community 37 - "RagSearch"
Cohesion: 0.14
Nodes (25): audit(), client(), _exp(), login(), outbox(), reports(), set_email(), _settings() (+17 more)

### Community 38 - "test_commercial.py"
Cohesion: 0.30
Nodes (11): audit(), client(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused() (+3 more)

### Community 39 - "tauri.conf.json"
Cohesion: 0.15
Nodes (9): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief), Other checks (+1 more)

### Community 40 - "org.py"
Cohesion: 0.11
Nodes (10): Event, EventBatch, register(), ApprovalBody, Denied, OrderBody, RoleBody, RolePatch (+2 more)

### Community 41 - "RagSearch"
Cohesion: 0.15
Nodes (3): _key(), mask(), RagSearch

### Community 42 - "session_or_code"
Cohesion: 0.27
Nodes (11): client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department() (+3 more)

### Community 43 - "package.json"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, TURBO_TELEMETRY_DISABLED, VAQARD_OLLAMA_DISABLED, env, if (+4 more)

### Community 44 - "test_screen_protect.py"
Cohesion: 0.18
Nodes (19): _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured(), test_every_type_is_watermarked_on_view_and_download_even_with_the_flag_off() (+11 more)

### Community 45 - "proofs.py"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 46 - "docs/README.md"
Cohesion: 0.38
Nodes (9): ask(), client(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload() (+1 more)

### Community 47 - "vaqard/config.py"
Cohesion: 0.09
Nodes (9): AckBody, DecoyBody, WatchedAuditLog, AuditLog, _entry_hash(), KeyRing, Ctx, register_all() (+1 more)

### Community 48 - "test_leak_tracer.py"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 49 - "errors.py"
Cohesion: 0.06
Nodes (21): test_scrub_removes_people_and_secrets(), capture(), clean(), ClientError, register(), client_error(), scrub(), start() (+13 more)

### Community 50 - "caddy"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 51 - "pathlib"
Cohesion: 0.25
Nodes (10): backup_done(), backup_start(), BackupDone, get_licence(), heartbeat(), Heartbeat, register(), Register (+2 more)

### Community 52 - "test_two_factor.py"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 53 - "Razorpay"
Cohesion: 0.15
Nodes (7): authenticated(), cancel(), current(), start(), GatewayError, Payment, Razorpay

### Community 54 - "pages.ts"
Cohesion: 0.25
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 55 - "Native apps and screenshot protection"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `VAQARD_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 56 - "articles.ts"
Cohesion: 0.40
Nodes (4): Article, ARTICLES, runs(), md()

### Community 57 - "vaqard"
Cohesion: 0.15
Nodes (13): redis, condition, vaqard, depends_on, extra_hosts, image, networks, ports (+5 more)

### Community 58 - "updates"
Cohesion: 0.18
Nodes (12): BackupError, decrypt(), derive_key(), _files(), _is_sqlite(), main(), _post(), read_master() (+4 more)

### Community 59 - "README.md"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 60 - "account_links.py"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 61 - "shamir.py"
Cohesion: 0.06
Nodes (19): build(), LazyCloud, main(), load(), _append_only_sql(), connect(), migrate(), SmtpMailer (+11 more)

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

### Community 67 - "BreachKit"
Cohesion: 0.13
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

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
Cohesion: 0.24
Nodes (9): _add(), _data(), _make(), test_damaged_or_foreign_backups_are_refused(), test_day_90_deletes_every_backup_before_the_certificate(), test_ops_alert_when_an_awake_server_misses_its_backup(), test_retention_keeps_30_days_and_always_the_newest(), test_round_trip_restores_data_and_live_database() (+1 more)

### Community 73 - "shamir.py"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 74 - ".application"
Cohesion: 0.25
Nodes (28): after_hours_people(), always_on(), autopay_return(), autopay_switch(), _back(), billing_login(), billing_login_form(), billing_logout() (+20 more)

### Community 76 - "scripts"
Cohesion: 0.06
Nodes (36): concurrency, cancel-in-progress, group, DIGEST, IMAGE, env, name, permissions (+28 more)

### Community 77 - "test_cache_keys_are_per_install"
Cohesion: 0.21
Nodes (10): Employee, UploadRequest, UploadResult, requestState(), UploadRequests(), STEPS, Upload(), UploadForm() (+2 more)

### Community 78 - "lucide-react"
Cohesion: 0.14
Nodes (13): ApiError, TraceResult, OtpPending, EmailStep(), OtpStep(), TotpStep(), Setup(), enter() (+5 more)

### Community 79 - "test_employee_upload.py"
Cohesion: 0.35
Nodes (9): client(), last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection() (+1 more)

### Community 80 - "adr/README.md"
Cohesion: 0.07
Nodes (31): charged(), on_event(), _set(), sync(), done(), _due_after(), housekeeping(), last_done() (+23 more)

### Community 81 - "live_company"
Cohesion: 0.06
Nodes (75): check_second_factor(), throttle(), totp_enable(), totp_start(), _backup_hash(), _keys(), match_step(), new_backup_codes() (+67 more)

### Community 82 - "vaqard/__init__.py"
Cohesion: 0.19
Nodes (5): test_mask_ids(), mask_ids(), register(), open_ticket(), Ticket

### Community 83 - "react"
Cohesion: 0.11
Nodes (19): post(), tokenStore, ForgotPassword(), HELP_EVENT, KINDS, Modal(), Props, DataRequest (+11 more)

### Community 84 - "fleet.py"
Cohesion: 0.09
Nodes (20): ServerSpec, app_env(), _env(), render(), token(), balance(), chargeable(), debit_session() (+12 more)

### Community 85 - "utcnow"
Cohesion: 0.14
Nodes (16): accept_invite(), check_code(), create_session(), csrf_ok(), csrf_token(), end_session(), invite_staff(), invited() (+8 more)

### Community 86 - ".__init__"
Cohesion: 0.19
Nodes (4): _float(), _int(), LoadMeter, RagConfig

### Community 87 - "leaktrace.py"
Cohesion: 0.12
Nodes (19): test_codes_are_unambiguous_and_unique(), _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload() (+11 more)

### Community 88 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 89 - "audit_export.py"
Cohesion: 0.22
Nodes (9): FAQ, Feature, featureBySlug(), FEATURES, rupees(), SITE, cache, IconName (+1 more)

### Community 90 - "Contributing to Vaqard"
Cohesion: 0.22
Nodes (7): create_app(), _client(), _licence(), test_active_licence_passes_writes_and_tracks_activity(), test_forged_or_foreign_licences_are_refused(), test_read_only_blocks_uploads_but_not_sign_in(), test_stale_licence_turns_read_only()

### Community 91 - "audit_export.py"
Cohesion: 0.24
Nodes (4): build_xlsx(), outcome_of(), _text(), audit_export()

### Community 92 - "write_master_secret"
Cohesion: 0.20
Nodes (17): test_setup_code_guards_a_public_fresh_install(), _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app(), _client(), _enrol(), _h(), test_admin_must_enrol_before_anything_else() (+9 more)

### Community 93 - "now_iso"
Cohesion: 0.10
Nodes (24): now_iso(), EraseBody, register(), ask(), close_requests(), employee(), erase(), export() (+16 more)

### Community 94 - "crash.py"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 95 - "services"
Cohesion: 0.10
Nodes (19): GH_TOKEN, REF, jobs, push, name, on, push, workflow_dispatch (+11 more)

### Community 96 - "test_no_leaks.py"
Cohesion: 0.11
Nodes (21): PRICING, CSS_PATH, current(), ESC, JS_PATH, JSON_LD, megaMenu(), NAV (+13 more)

### Community 97 - "api"
Cohesion: 0.29
Nodes (15): alerts(), _client(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once() (+7 more)

### Community 98 - "CapacitorView.swift"
Cohesion: 0.13
Nodes (20): _company(), gate_code(), gate_page(), gate_status(), _gate_user(), gate_verify(), status(), wake() (+12 more)

### Community 99 - "test_screen_protect.py"
Cohesion: 0.12
Nodes (24): client(), first_doc(), last(), login(), make(), set_mode(), test_apps_mode_refuses_the_browser_with_audit(), test_capture_attempts_are_audited_with_the_document_only_if_visible() (+16 more)

### Community 100 - "totp.py"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 101 - "startTracking"
Cohesion: 0.12
Nodes (3): Agent, agent(), test_heartbeat_against_the_control_plane()

### Community 102 - "test_cache_keys_are_per_install"
Cohesion: 0.40
Nodes (5): Back up and restore an install, Data backup (manual), Key, Restore drill, Restore (same or new server)

### Community 103 - "org.py"
Cohesion: 0.16
Nodes (7): MainActivity, Build locally, Identity (rename here), Native apps and screenshot protection, Screenshot protection by platform, Server side (`VAQARD_FEATURES=screen_protect`), Test on real devices before a release

### Community 105 - "ocr.py"
Cohesion: 0.40
Nodes (6): _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf()

### Community 106 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 107 - "Roles"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 108 - "io"
Cohesion: 0.26
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 109 - "org.py"
Cohesion: 0.13
Nodes (15): client(), last(), person(), _settings(), test_company_cannot_lock_itself_out(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited() (+7 more)

### Community 111 - "KavachBridgeViewController"
Cohesion: 0.35
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 112 - "errors.py"
Cohesion: 0.40
Nodes (5): At setup (company owner), Master key: Recovery Kit, split shares and wrong-key starts, Restore the key on a new server, Suspected key exposure, "This vault was created with a different master key"

### Community 113 - "ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 115 - "dsr.py"
Cohesion: 0.17
Nodes (12): POSTGRES_DB, POSTGRES_PASSWORD_FILE, POSTGRES_USER, interval, retries, test, environment, healthcheck (+4 more)

### Community 116 - "test_lifecycle.py"
Cohesion: 0.17
Nodes (12): disable, worker, build, command, env_file, healthcheck, image, read_only (+4 more)

### Community 117 - "People"
Cohesion: 0.33
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 118 - "ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero"
Cohesion: 0.18
Nodes (11): ENABLE_ADMIN, ENABLE_OPENAPI, ENABLE_USER_REGISTRATION, SERVER_ROLE, depends_on, env_file, environment, image (+3 more)

### Community 121 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 122 - "ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 123 - "Incidents.tsx"
Cohesion: 0.31
Nodes (8): Incident, Incidents(), fail(), report(), saveMitigation(), submit(), localNow(), toIso()

### Community 124 - "ARCHITECTURE.md"
Cohesion: 0.25
Nodes (3): CapacitorApp, .body, CapacitorView

### Community 126 - "Quota"
Cohesion: 0.16
Nodes (6): read_challenge(), _b64d(), verify_licence(), beat(), register_and_beat(), token()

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
Nodes (7): image, pull_policy, services, keygen, vaqard, image, pull_policy

### Community 132 - "ARCHITECTURE.md"
Cohesion: 0.11
Nodes (15): Harkeswanen control plane, How the pieces talk, Limits to know, Run it locally, Run the tests, Settings, Monorepo layout, 1. One-time Oracle setup (Harkeswanen tenancy, Pay As You Go) (+7 more)

### Community 133 - "ops.test.ts"
Cohesion: 0.40
Nodes (3): migrateStorage(), EVENT_NAME, SITE_JS

### Community 134 - "main.rs"
Cohesion: 0.39
Nodes (8): steps, steps, steps, if, name, run, uses, working-directory

### Community 135 - "json"
Cohesion: 0.29
Nodes (6): services, volumes, caddy-config, caddy-data, glitchtip-uploads, pg-data

### Community 136 - "CapApp-SPM/README.md"
Cohesion: 0.29
Nodes (7): depends_on, env_file, image, ports, restart, volumes, caddy

### Community 137 - "backup.py"
Cohesion: 0.06
Nodes (28): ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback, Consequences, Context, Decision, ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer, Consequences, Context, Decision (+20 more)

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
Cohesion: 0.33
Nodes (6): 2026-12-04: v1, 2026-12-05 / 06: finale and first production install, 2026-12-06: commercial release (merged 6 Dec 23:03 IST to 7 Dec 02:22 IST), 2026-12-07: security follow-ups, Changelog, Unreleased (open PRs)

### Community 144 - "backup.py"
Cohesion: 0.33
Nodes (6): Contributing to Vaqard, Docs (owner rule, as in Invaq), Rules that protect customers, Secrets, Style, Workflow

### Community 145 - "portal.py"
Cohesion: 0.25
Nodes (8): name, runs-on, strategy, timeout-minutes, desktop, os, fail-fast, matrix

### Community 146 - "Future updates (roadmap)"
Cohesion: 0.33
Nodes (6): Control plane follow-ups (after PR 30), Future updates (roadmap), Not planned, Phase 1: product fixes on the same server (done, PRs 21–29), Phase 2: sell and run many companies, Phase 3: larger and regulated customers

### Community 147 - "backups.py"
Cohesion: 0.33
Nodes (6): Data map (DPDP Act 2023, DPDP Rules 2025), Inside each company install (one server per company), Leaves the install only when switched on, Rights and duties covered in the product, Roles under the Act, Sub-processors (for the DPA)

### Community 148 - "autopay.py"
Cohesion: 0.25
Nodes (8): on, pull_request, push, workflow_dispatch, paths, branches, paths, tags

### Community 149 - "console.py"
Cohesion: 0.33
Nodes (6): History (5 Dec finale), Operations, Product and design, Security and compliance, Start here, Vaqard documentation

### Community 150 - "pages.ts"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 151 - "deploy.md"
Cohesion: 0.33
Nodes (6): 1. Triage (first hour), 2. Contain, 3. Notify, 4. Recover and learn, Deadlines (India), Incident response

### Community 152 - "gate.py"
Cohesion: 0.40
Nodes (3): fake_gemini(), fake_transport(), _vec()

### Community 154 - "utcnow"
Cohesion: 0.48
Nodes (4): clean(), init(), scrub(), _walk()

### Community 155 - "live_company"
Cohesion: 0.40
Nodes (5): postgres, condition, depends_on, depends_on, depends_on

### Community 156 - "sanitize"
Cohesion: 0.40
Nodes (3): test_pii_is_masked_and_masking_is_stable(), sanitize(), sub()

### Community 158 - "cells.py"
Cohesion: 0.40
Nodes (4): ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519, Consequences, Context, Decision

### Community 159 - "test_llm_guard.py"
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

### Community 165 - "postgres"
Cohesion: 0.40
Nodes (4): ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo, Consequences, Context, Decision

### Community 166 - "worker"
Cohesion: 0.40
Nodes (4): ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero, Consequences, Context, Decision

### Community 167 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.40
Nodes (4): ADR-0002: SQLite + FTS5 as the only database, Consequences, Context, Decision

### Community 168 - "FakeCloud"
Cohesion: 0.40
Nodes (4): ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection, Consequences, Context, Decision

### Community 169 - "ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints"
Cohesion: 0.40
Nodes (4): ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints, Consequences, Context, Decision

### Community 170 - "content.ts"
Cohesion: 0.40
Nodes (4): ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs), Consequences, Context, Decision

### Community 171 - "People"
Cohesion: 0.40
Nodes (5): if, name, runs-on, timeout-minutes, ios

### Community 172 - "web"
Cohesion: 0.40
Nodes (4): 0017. Razorpay as the payment gateway, Consequences, Context, Decision

### Community 173 - "x-control"
Cohesion: 0.40
Nodes (4): 0018. PostgreSQL records database with append-only ledgers, Consequences, Context, Decision

### Community 174 - "ops.test.ts"
Cohesion: 0.40
Nodes (4): 0019. Scale-to-zero with office hours, a wake gate and a cell agent, Consequences, Context, Decision

### Community 175 - "sanitize"
Cohesion: 0.40
Nodes (4): 0021. Self-hosted GlitchTip for crash reports, Consequences, Context, Decision

### Community 177 - "scripts"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, android

### Community 178 - "Change note: role-based access with a per-access audit log"
Cohesion: 0.40
Nodes (4): Change note: role-based access with a per-access audit log, Show it live (about 3 minutes), Tests that prove it, The change we were given

### Community 180 - "fake_gemini"
Cohesion: 1.00
Nodes (3): poll(), say(), wake()

### Community 181 - "verhoeff_ok"
Cohesion: 0.67
Nodes (3): _aadhaar(), aadhaar(), verhoeff_ok()

## Knowledge Gaps
- **3 isolated node(s):** `vaqard-desktop`, `.isCaptured`, `PackageDescription`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1228 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **30 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `now_iso`, `Database`, `create_app`, `mount`, `vaqard/main.py`, `account_links.py`, `Alerts`, `Settings`, `crypto.py`, `test_split_recovery.py`, `json`, `test_audit_export.py`, `Vaqard HTTP API (v1)`, `RagSearch`, `test_commercial.py`, `RagSearch`, `session_or_code`, `test_screen_protect.py`, `docs/README.md`, `vaqard/config.py`, `errors.py`, `BreachKit`, `test_employee_upload.py`, `live_company`, `vaqard/__init__.py`, `leaktrace.py`, `audit_export.py`, `write_master_secret`, `now_iso`, `api`, `test_screen_protect.py`, `totp.py`, `org.py`, `KavachBridgeViewController`?**
  _High betweenness centrality (0.079) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `create_app()` (e.g. with `AuditLog` and `LoginRefused`) actually correct?**
  _`create_app()` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `vaqard-desktop`, `.isCaptured`, `PackageDescription` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_ops.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09408033826638477 - nodes in this community are weakly interconnected._
- **Why does `Final-round changes: ready to switch on` connect `create_app` to `test_screen_protect.py`, `create_app`, `Database`, `tauri.conf.json`, `vaqard/__init__.py`, `Settings`, `crypto.py`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Are the 42 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 42 INFERRED edges - model-reasoned connections that need verification._
- **Should `Request` be split into smaller, more focused modules?**
  _Cohesion score 0.05642080517190714 - nodes in this community are weakly interconnected._