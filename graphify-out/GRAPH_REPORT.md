# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 314 files · ~192,430 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 46 file(s) not represented in the graph (top: (none) 14, .xml 10, .example 4)

## Summary
- 3496 nodes · 8916 edges · 202 communities (169 shown, 33 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 402 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6bdb0c3a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- useToast
- create_app
- Request
- Database
- now_iso
- mount
- now_iso
- vaqard/mailer.py
- test_proofs.py
- test_access_audit.py
- create_app
- Audit.tsx
- react
- Alerts
- ADR-0002: SQLite + FTS5 as the only database
- vaqard/main.py
- native.ts
- Settings
- register
- utcnow
- shamir.py
- crypto.py
- react
- pages.ts
- docs/README.md
- RagSearch
- analyze
- Settings
- test_rag.py
- now_iso
- json
- test_insider_alerts.py
- ADR-0002: SQLite + FTS5 as the only database
- lucide-react
- RagSearch
- Vaqard HTTP API (v1)
- write_master_secret
- RagSearch
- vaqard
- totp.py
- otp.py
- LlmGuard
- session_or_code
- package.json
- test_screen_protect.py
- proofs.py
- docs/README.md
- web
- test_leak_tracer.py
- compilerOptions
- caddy
- pathlib
- test_two_factor.py
- access.py
- pages.ts
- Native apps and screenshot protection
- logging
- test_accounts.py
- updates
- README.md
- account_links.py
- shamir.py
- io
- Changelog
- test_email_otp.py
- rag.py
- Master plan
- redis
- User
- clamav
- BreachKit
- secrets
- backup
- LlmGuard
- test_cache_keys_are_per_install
- core.py
- pytest
- ops.py
- test_audit_export.py
- test_employee_upload.py
- .__init__
- llm_guard.py
- Vaqard HTTP API (v1)
- register
- experiments.py
- test_backups.py
- test_no_leaks.py
- VaultError
- load_demo.py
- audit_export.py
- Contributing to Vaqard
- lifecycle.py
- authenticate
- Launch checklist: everything before Kavach goes to a paying company
- crash.py
- services
- test_no_leaks.py
- GeminiQueryEmbedder
- CapacitorView.swift
- errors.py
- totp.py
- CapacitorView.swift
- test_cache_keys_are_per_install
- org.py
- billing.py
- json
- fitz
- Agent
- test_email_otp.py
- org.py
- .__init__
- KavachBridgeViewController
- SceneDelegate
- ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo
- ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints
- ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM
- ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero
- Quota
- layout.ts
- on
- .__init__
- Settings
- Master plan
- docker
- build.rs
- main.rs
- ops.test.ts
- CapApp-SPM/README.md
- backup.py
- kavach/mailer.py
- json
- android/build.gradle
- leaktrace.py
- test_audit_export.py
- GeminiQueryEmbedder
- backup.py
- portal.py
- test
- backups.py
- billing.py
- console.py
- pages.ts
- deploy.md
- status
- live_company
- utcnow
- _Encryptor
- agent.py
- steps
- VaqardBridgeViewController
- test_llm_guard.py
- test_screen_protect.py
- OracleCloud
- credits.py
- PRICING.md
- ADR-0023: Code identifiers renamed to Vaqard; names stored in data are kept
- postgres
- worker
- glitchtip
- FakeCloud
- RateLimit
- content.ts
- People
- web
- x-control
- ops.test.ts
- Staging install
- Runbook: control plane (deploy, operate, recover)
- scripts
- services
- caddy
- concurrency
- Contributing to Vaqard
- ARCHITECTURE.md
- restore-drill.sh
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
- adr/README.md
- verhoeff_ok

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 205 edges
2. `Database` - 73 edges
3. `Settings` - 72 edges
4. `utcnow()` - 71 edges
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

## Communities (202 total, 33 thin omitted)

### Community 0 - "useToast"
Cohesion: 0.08
Nodes (24): 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting, 3.3 Payments and app stores, 3.4 Other fixed costs (per month, ex-GST) (+16 more)

### Community 1 - "create_app"
Cohesion: 0.06
Nodes (59): set_password(), hash_password(), password_problem(), create_app(), approve(), can_upload(), change_password(), _check_approvals() (+51 more)

### Community 2 - "Request"
Cohesion: 0.16
Nodes (23): _aadhaar(), _client(), _h(), _owners(), _payslips(), _setup(), test_cache_hit_is_reauthorised_on_read(), test_cache_is_never_shared_between_people_with_the_same_role() (+15 more)

### Community 3 - "Database"
Cohesion: 0.07
Nodes (35): authenticate(), can_open(), issue_token(), load_user(), LoginRefused, User, user_from_token(), visible_clause() (+27 more)

### Community 4 - "now_iso"
Cohesion: 0.05
Nodes (72): vitest@^5.1.2, Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, tierOf(), findAnchor() (+64 more)

### Community 5 - "mount"
Cohesion: 0.09
Nodes (33): all_roles(), approval_problems(), can_assign(), effective_approvals(), lockout_problem(), problems(), rank_of(), role_json() (+25 more)

### Community 6 - "now_iso"
Cohesion: 0.07
Nodes (44): api, asList(), KDocument, qs(), SearchResponse, UploadRequest, UploadResult, VaultProof (+36 more)

### Community 7 - "vaqard/mailer.py"
Cohesion: 0.12
Nodes (14): _now(), register(), check(), digest(), forgot(), invite(), issue(), live() (+6 more)

### Community 8 - "test_proofs.py"
Cohesion: 0.06
Nodes (46): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+38 more)

### Community 9 - "test_access_audit.py"
Cohesion: 0.06
Nodes (41): APPROVABLE, approvalNeeds(), AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest, DemoLogin (+33 more)

### Community 10 - "create_app"
Cohesion: 0.08
Nodes (31): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, react-dom@^19.3.1 (+23 more)

### Community 11 - "Audit.tsx"
Cohesion: 0.09
Nodes (28): AccessEntry, AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, AuditVerify, Decoy, DocTypeDef (+20 more)

### Community 12 - "react"
Cohesion: 0.12
Nodes (22): AppConfig, onApiError(), SignIn, tokenStore, User, AuthProvider(), AuthState, Ctx (+14 more)

### Community 13 - "Alerts"
Cohesion: 0.10
Nodes (6): Alerts, _env_int(), _iso(), _now(), routes(), Rules

### Community 14 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.40
Nodes (4): ADR-0002: SQLite + FTS5 as the only database, Consequences, Context, Decision

### Community 15 - "vaqard/main.py"
Cohesion: 0.13
Nodes (22): CaptureEventBody, DeleteRequestBody, DemoLoginBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody (+14 more)

### Community 16 - "native.ts"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 17 - "Settings"
Cohesion: 0.08
Nodes (25): client(), client(), test_setup_code_guards_a_public_fresh_install(), client(), client(), c(), _client(), iso() (+17 more)

### Community 18 - "register"
Cohesion: 0.16
Nodes (23): audit(), client(), _exp(), login(), outbox(), reports(), set_email(), _settings() (+15 more)

### Community 19 - "utcnow"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, OLLAMA_API_KEY, OLLAMA_MODEL, OLLAMA_URL, VAQARD_AI_PROVIDER, VAQARD_EMAIL_OTP (+23 more)

### Community 20 - "shamir.py"
Cohesion: 0.11
Nodes (26): _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured(), test_every_type_is_watermarked_on_view_and_download_even_with_the_flag_off() (+18 more)

### Community 21 - "crypto.py"
Cohesion: 0.08
Nodes (31): check(), main(), test_other_master_cannot_unwrap(), test_provider_switch(), test_rules_pick_best_and_tie_defers(), test_wrap_roundtrip_and_binding(), by_gemini(), by_ollama() (+23 more)

### Community 22 - "react"
Cohesion: 0.22
Nodes (10): client(), last(), person(), _settings(), test_company_cannot_lock_itself_out(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited() (+2 more)

### Community 23 - "pages.ts"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 24 - "docs/README.md"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 25 - "RagSearch"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, VAQARD_DOMAIN, VAQARD_TRUST_PROXY (+8 more)

### Community 26 - "analyze"
Cohesion: 0.05
Nodes (44): name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, name (+36 more)

### Community 27 - "Settings"
Cohesion: 0.05
Nodes (23): build(), LazyCloud, main(), app_env(), _env(), render(), load(), _append_only_sql() (+15 more)

### Community 28 - "test_rag.py"
Cohesion: 0.15
Nodes (23): post(), HELP_EVENT, KINDS, DataRequest, ExperimentResult, ExperimentVariant, ops, SalesLead (+15 more)

### Community 29 - "now_iso"
Cohesion: 0.10
Nodes (24): now_iso(), EraseBody, register(), ask(), close_requests(), employee(), erase(), export() (+16 more)

### Community 30 - "json"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 31 - "test_insider_alerts.py"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 32 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.14
Nodes (13): Architecture, Company, Configuration, Deployment, Development, Features, License, Quick start (+5 more)

### Community 33 - "lucide-react"
Cohesion: 0.07
Nodes (35): Account, ApiError, ApprovalTicket, Employee, Incident, LABEL, MyDataCard(), saveBlob() (+27 more)

### Community 34 - "RagSearch"
Cohesion: 0.15
Nodes (3): _key(), mask(), RagSearch

### Community 35 - "Vaqard HTTP API (v1)"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 36 - "write_master_secret"
Cohesion: 0.15
Nodes (9): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief), Other checks (+1 more)

### Community 37 - "RagSearch"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 38 - "vaqard"
Cohesion: 0.15
Nodes (13): redis, condition, vaqard, depends_on, extra_hosts, image, networks, ports (+5 more)

### Community 39 - "totp.py"
Cohesion: 0.14
Nodes (17): check_second_factor(), feature(), ip_limit(), dep(), throttle(), totp_enable(), totp_start(), _backup_hash() (+9 more)

### Community 40 - "otp.py"
Cohesion: 0.14
Nodes (17): demo_login(), login(), otp_resend(), email_for(), session_or_code(), test_email(), masked_name(), device_trusted() (+9 more)

### Community 41 - "LlmGuard"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department(), test_lockout_after_five_failures_and_admin_reset_unlocks() (+2 more)

### Community 42 - "session_or_code"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, TURBO_TELEMETRY_DISABLED, VAQARD_OLLAMA_DISABLED, env, if (+4 more)

### Community 43 - "package.json"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 44 - "test_screen_protect.py"
Cohesion: 0.51
Nodes (8): ask(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload(), upload()

### Community 45 - "proofs.py"
Cohesion: 0.31
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 46 - "docs/README.md"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 47 - "web"
Cohesion: 0.50
Nodes (4): web, name, runs-on, timeout-minutes

### Community 48 - "test_leak_tracer.py"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 49 - "compilerOptions"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 50 - "caddy"
Cohesion: 0.25
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 51 - "pathlib"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `VAQARD_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 52 - "test_two_factor.py"
Cohesion: 0.06
Nodes (36): concurrency, cancel-in-progress, group, DIGEST, IMAGE, env, name, permissions (+28 more)

### Community 53 - "access.py"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 54 - "pages.ts"
Cohesion: 0.20
Nodes (10): name, permissions, runs-on, timeout-minutes, jobs, audit, name, permissions (+2 more)

### Community 55 - "Native apps and screenshot protection"
Cohesion: 0.12
Nodes (23): Shield, SHIELD_TEXT, startNativeCaptureAudit(), useScreenGuard(), ToastProvider(), initNative(), isNativeApp(), nativePlatform() (+15 more)

### Community 56 - "logging"
Cohesion: 0.10
Nodes (9): test_access_log_drops_query_strings(), test_mask_ids(), sanitize(), sub(), NoQueryStrings, mask_ids(), register(), open_ticket() (+1 more)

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
Cohesion: 0.22
Nodes (9): with, cache, cache-dependency-path, fetch-depth, if-no-files-found, name, node-version, path (+1 more)

### Community 63 - "Changelog"
Cohesion: 0.14
Nodes (12): 2026-12-04: v1, 2026-12-05 / 06: finale and first production install, 2026-12-06: commercial release (merged 6 Dec 23:03 IST to 7 Dec 02:22 IST), 2026-12-07: security follow-ups, Changelog, Unreleased (open PRs), Control plane follow-ups (after PR 30), Future updates (roadmap) (+4 more)

### Community 64 - "test_email_otp.py"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 65 - "rag.py"
Cohesion: 0.09
Nodes (8): test_fts_query_is_safe(), test_snippet_escapes_html(), slug(), chunks(), _snippet(), RateLimiter, safe_snippet(), to_fts_query()

### Community 66 - "Master plan"
Cohesion: 0.40
Nodes (5): Decisions, Decisions, Master plan, Status board, Timeline

### Community 67 - "redis"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 69 - "clamav"
Cohesion: 0.09
Nodes (22): condition, environment, healthcheck, image, restart, security_opt, volumes, clamav (+14 more)

### Community 70 - "BreachKit"
Cohesion: 0.13
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 71 - "secrets"
Cohesion: 0.09
Nodes (21): main(), key_id(), main(), test_bad_shares_are_caught(), test_every_k_subset_rebuilds_and_fewer_do_not(), key_id_in(), KitError, seal() (+13 more)

### Community 72 - "backup"
Cohesion: 0.10
Nodes (20): build, command, environment, image, profiles, read_only, restart, security_opt (+12 more)

### Community 73 - "LlmGuard"
Cohesion: 0.18
Nodes (7): test_injection_text_in_documents_is_cut(), _int(), LlmGuard, Report, _shingles(), strip_injection(), _transport()

### Community 75 - "core.py"
Cohesion: 0.36
Nodes (3): add_months(), fy(), token()

### Community 76 - "pytest"
Cohesion: 0.22
Nodes (7): create_app(), _client(), _licence(), test_active_licence_passes_writes_and_tracks_activity(), test_forged_or_foreign_licences_are_refused(), test_read_only_blocks_uploads_but_not_sign_in(), test_stale_licence_turns_read_only()

### Community 77 - "ops.py"
Cohesion: 0.06
Nodes (25): test_scrub_removes_people_and_secrets(), test_significance_maths(), capture(), clean(), ClientError, register(), client_error(), scrub() (+17 more)

### Community 78 - "test_audit_export.py"
Cohesion: 0.30
Nodes (14): alerts(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once(), test_bulk_access_alert_fires_once_per_window() (+6 more)

### Community 79 - "test_employee_upload.py"
Cohesion: 0.54
Nodes (6): export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 80 - ".__init__"
Cohesion: 0.19
Nodes (4): _float(), _int(), LoadMeter, RagConfig

### Community 81 - "llm_guard.py"
Cohesion: 0.25
Nodes (7): image, pull_policy, services, keygen, vaqard, image, pull_policy

### Community 82 - "Vaqard HTTP API (v1)"
Cohesion: 0.18
Nodes (10): Approval rules and tickets, Auth, Config, Documents, Employees, Feature-gated (404 when the flag is off), People (`people.manage`), Roles and permissions (company-defined ladder) (+2 more)

### Community 83 - "register"
Cohesion: 0.40
Nodes (11): _client(), _enrol(), _h(), test_admin_must_enrol_before_anything_else(), test_another_admin_resets_a_lost_phone(), test_employees_are_not_forced_and_can_opt_in(), test_off_switch_keeps_the_old_flow(), test_rfc6238_reference_vector() (+3 more)

### Community 85 - "test_backups.py"
Cohesion: 0.24
Nodes (9): _add(), _data(), _make(), test_damaged_or_foreign_backups_are_refused(), test_day_90_deletes_every_backup_before_the_certificate(), test_ops_alert_when_an_awake_server_misses_its_backup(), test_retention_keeps_30_days_and_always_the_newest(), test_round_trip_restores_data_and_live_database() (+1 more)

### Community 86 - "test_no_leaks.py"
Cohesion: 0.29
Nodes (8): _audit(), _demo(), test_audit_details_mask_typed_secrets_ids_and_emails(), test_demo_password_never_reaches_the_browser(), test_demo_sign_in_is_off_outside_demo_mode(), test_validation_errors_do_not_echo_what_was_sent(), env(), _settings()

### Community 87 - "VaultError"
Cohesion: 0.29
Nodes (4): Infected, scan(), ScannerDown, VaultError

### Community 89 - "audit_export.py"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 91 - "lifecycle.py"
Cohesion: 0.09
Nodes (24): on_event(), ServerSpec, emails(), close_session(), Fleet, _open(), open_session(), start() (+16 more)

### Community 93 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 94 - "crash.py"
Cohesion: 0.48
Nodes (4): clean(), init(), scrub(), _walk()

### Community 95 - "services"
Cohesion: 0.47
Nodes (8): last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection(), up()

### Community 96 - "test_no_leaks.py"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 98 - "CapacitorView.swift"
Cohesion: 0.25
Nodes (3): CapacitorApp, .body, CapacitorView

### Community 100 - "totp.py"
Cohesion: 0.16
Nodes (7): MainActivity, Build locally, Identity (rename here), Native apps and screenshot protection, Screenshot protection by platform, Server side (`VAQARD_FEATURES=screen_protect`), Test on real devices before a release

### Community 101 - "CapacitorView.swift"
Cohesion: 0.47
Nodes (3): Capacitor, SwiftUI, UIKit

### Community 102 - "test_cache_keys_are_per_install"
Cohesion: 0.25
Nodes (5): Before you release, Never, Release, Release and roll back an install, Roll back

### Community 103 - "org.py"
Cohesion: 0.08
Nodes (13): ForgotBody, SetPasswordBody, TokenBody, AckBody, DecoyBody, Event, EventBatch, register() (+5 more)

### Community 104 - "billing.py"
Cohesion: 0.33
Nodes (6): Data map (DPDP Act 2023, DPDP Rules 2025), Inside each company install (one server per company), Leaves the install only when switched on, Rights and duties covered in the product, Roles under the Act, Sub-processors (for the DPA)

### Community 105 - "json"
Cohesion: 0.40
Nodes (3): fake_gemini(), fake_transport(), _vec()

### Community 106 - "fitz"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 107 - "Agent"
Cohesion: 0.12
Nodes (3): Agent, agent(), test_heartbeat_against_the_control_plane()

### Community 108 - "test_email_otp.py"
Cohesion: 0.33
Nodes (6): History (5 Dec finale), Operations, Product and design, Security and compliance, Start here, Vaqard documentation

### Community 110 - ".__init__"
Cohesion: 0.33
Nodes (6): 1. Triage (first hour), 2. Contain, 3. Notify, 4. Recover and learn, Deadlines (India), Incident response

### Community 111 - "KavachBridgeViewController"
Cohesion: 0.40
Nodes (4): ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo, Consequences, Context, Decision

### Community 113 - "ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo"
Cohesion: 0.40
Nodes (4): ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints, Consequences, Context, Decision

### Community 114 - "ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints"
Cohesion: 0.40
Nodes (4): ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none, Consequences, Context, Decision

### Community 127 - "layout.ts"
Cohesion: 0.11
Nodes (21): CSS_PATH, current(), ESC, JS_PATH, JSON_LD, megaMenu(), NAV, renderPage() (+13 more)

### Community 128 - "on"
Cohesion: 0.40
Nodes (4): ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default, Consequences, Context, Decision

### Community 129 - ".__init__"
Cohesion: 0.40
Nodes (4): ADR-0008: Company-defined role ladder and permission matrix, no built-in admin, Consequences, Context, Decision

### Community 130 - "Settings"
Cohesion: 0.21
Nodes (8): client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in(), _features()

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
Cohesion: 0.50
Nodes (4): ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`, Consequences, Context, Decision

### Community 135 - "ops.test.ts"
Cohesion: 0.40
Nodes (3): migrateStorage(), EVENT_NAME, SITE_JS

### Community 136 - "CapApp-SPM/README.md"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 137 - "backup.py"
Cohesion: 0.40
Nodes (4): ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs), Consequences, Context, Decision

### Community 138 - "kavach/mailer.py"
Cohesion: 0.40
Nodes (4): Change note: role-based access with a per-access audit log, Show it live (about 3 minutes), Tests that prove it, The change we were given

### Community 139 - "json"
Cohesion: 0.09
Nodes (11): WatchedAuditLog, AuditLog, _entry_hash(), build_xlsx(), outcome_of(), _text(), audit_export(), summary() (+3 more)

### Community 140 - "android/build.gradle"
Cohesion: 0.29
Nodes (7): 1. The public install (vaqard.vaquah.in), 2. Before the first paying company, 3. Apps (only when wanted), Control plane accounts (PR 30), Done, Owner setup guide, Resend key for email sign-in codes on kavach/vaqard (asked 6 Dec)

### Community 141 - "leaktrace.py"
Cohesion: 0.10
Nodes (27): test_codes_are_unambiguous_and_unique(), test_split_kit_download_confirm_and_offline_rebuild(), _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw() (+19 more)

### Community 142 - "test_audit_export.py"
Cohesion: 0.40
Nodes (5): At setup (company owner), Master key: Recovery Kit, split shares and wrong-key starts, Restore the key on a new server, Suspected key exposure, "This vault was created with a different master key"

### Community 143 - "GeminiQueryEmbedder"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 144 - "backup.py"
Cohesion: 0.14
Nodes (15): BackupError, checkpoints(), decrypt(), derive_key(), _files(), _is_sqlite(), main(), _post() (+7 more)

### Community 145 - "portal.py"
Cohesion: 0.22
Nodes (32): company(), after_hours_people(), always_on(), autopay_return(), autopay_switch(), _back(), billing_login(), billing_login_form() (+24 more)

### Community 146 - "test"
Cohesion: 0.05
Nodes (41): run, CP_TEST_DATABASE_URL, POSTGRES_DB, POSTGRES_PASSWORD, name, runs-on, steps, timeout-minutes (+33 more)

### Community 147 - "backups.py"
Cohesion: 0.11
Nodes (11): done(), _due_after(), housekeeping(), last_done(), _one(), purge(), _remove(), start() (+3 more)

### Community 148 - "billing.py"
Cohesion: 0.07
Nodes (42): authenticated(), cancel(), charged(), current(), describe(), renewal_terms(), _set(), start() (+34 more)

### Community 149 - "console.py"
Cohesion: 0.21
Nodes (25): adjust_credits(), audit(), audit_log(), _cell(), _csrf(), customer(), customers(), dashboard() (+17 more)

### Community 150 - "pages.ts"
Cohesion: 0.17
Nodes (37): Article, ARTICLES, runs(), featureBySlug(), icon(), esc(), btn(), contact() (+29 more)

### Community 151 - "deploy.md"
Cohesion: 0.09
Nodes (28): App(), PAGES, useAuth(), HelpDialog(), useNav(), ShieldIcon(), StackedLogo(), startErrorReports() (+20 more)

### Community 152 - "status"
Cohesion: 0.37
Nodes (8): _company(), gate_code(), gate_page(), gate_status(), _gate_user(), gate_verify(), status(), wake()

### Community 153 - "live_company"
Cohesion: 0.06
Nodes (70): new_totp_secret(), totp_at(), grant(), can_change(), describe(), in_hours(), next_open(), _t() (+62 more)

### Community 154 - "utcnow"
Cohesion: 0.09
Nodes (29): accept_invite(), check_code(), create_session(), csrf_ok(), csrf_token(), end_session(), invite_staff(), invited() (+21 more)

### Community 156 - "agent.py"
Cohesion: 0.17
Nodes (5): _b64d(), verify_licence(), beat(), register_and_beat(), token()

### Community 157 - "steps"
Cohesion: 0.10
Nodes (19): GH_TOKEN, REF, jobs, push, name, on, push, workflow_dispatch (+11 more)

### Community 159 - "test_llm_guard.py"
Cohesion: 0.31
Nodes (11): _generate_bodies(), _guard(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_out_of_scope_chunks_dropped_and_context_capped() (+3 more)

### Community 160 - "test_screen_protect.py"
Cohesion: 0.12
Nodes (24): client(), first_doc(), last(), login(), make(), set_mode(), test_apps_mode_refuses_the_browser_with_audit(), test_capture_attempts_are_audited_with_the_document_only_if_visible() (+16 more)

### Community 162 - "credits.py"
Cohesion: 0.26
Nodes (7): balance(), chargeable(), debit_session(), expire(), month_start(), used_this_month(), minutes_left()

### Community 163 - "PRICING.md"
Cohesion: 0.18
Nodes (4): How the numbers are built, Pricing (current proposal), margin(), min_fee()

### Community 164 - "ADR-0023: Code identifiers renamed to Vaqard; names stored in data are kept"
Cohesion: 0.50
Nodes (4): ADR-0023: Code identifiers renamed to Vaqard; names stored in data are kept, Consequences, Context, Decision

### Community 165 - "postgres"
Cohesion: 0.17
Nodes (12): POSTGRES_DB, POSTGRES_PASSWORD_FILE, POSTGRES_USER, interval, retries, test, environment, healthcheck (+4 more)

### Community 166 - "worker"
Cohesion: 0.17
Nodes (12): disable, worker, build, command, env_file, healthcheck, image, read_only (+4 more)

### Community 167 - "glitchtip"
Cohesion: 0.18
Nodes (11): ENABLE_ADMIN, ENABLE_OPENAPI, ENABLE_USER_REGISTRATION, SERVER_ROLE, depends_on, env_file, environment, image (+3 more)

### Community 170 - "content.ts"
Cohesion: 0.22
Nodes (9): FAQ, Feature, FEATURES, PRICING, rupees(), SITE, cache, IconName (+1 more)

### Community 171 - "People"
Cohesion: 0.33
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 172 - "web"
Cohesion: 0.22
Nodes (9): web, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 173 - "x-control"
Cohesion: 0.22
Nodes (9): x-control, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 175 - "Staging install"
Cohesion: 0.67
Nodes (3): Set up (once), Staging install, Use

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

### Community 180 - "concurrency"
Cohesion: 0.67
Nodes (3): concurrency, cancel-in-progress, group

### Community 181 - "Contributing to Vaqard"
Cohesion: 0.33
Nodes (6): Contributing to Vaqard, Docs (owner rule, as in Invaq), Rules that protect customers, Secrets, Style, Workflow

### Community 182 - "ARCHITECTURE.md"
Cohesion: 0.11
Nodes (15): employees(), Harkeswanen control plane, How the pieces talk, Limits to know, Run it locally, Run the tests, Settings, Architecture (+7 more)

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
Cohesion: 0.33
Nodes (6): Back up and restore an install, Data backup (manual), Key, Nightly off-server backup (standalone install), Restore drill, Restore (same or new server)

### Community 197 - "gate.js"
Cohesion: 1.00
Nodes (3): poll(), say(), wake()

### Community 198 - "adr/README.md"
Cohesion: 0.29
Nodes (4): 0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90, Consequences, Decision, Architecture decision records

## Knowledge Gaps
- **3 isolated node(s):** `vaqard-desktop`, `.isCaptured`, `PackageDescription`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1268 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **33 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `Settings`, `Request`, `Database`, `mount`, `CapApp-SPM/README.md`, `test_proofs.py`, `json`, `Alerts`, `leaktrace.py`, `vaqard/main.py`, `Settings`, `register`, `shamir.py`, `crypto.py`, `react`, `utcnow`, `now_iso`, `test_screen_protect.py`, `RagSearch`, `totp.py`, `otp.py`, `LlmGuard`, `test_screen_protect.py`, `proofs.py`, `ARCHITECTURE.md`, `logging`, `rag.py`, `BreachKit`, `secrets`, `ops.py`, `test_audit_export.py`, `test_employee_upload.py`, `register`, `test_no_leaks.py`, `VaultError`, `services`?**
  _High betweenness centrality (0.085) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `create_app()` (e.g. with `AuditLog` and `LoginRefused`) actually correct?**
  _`create_app()` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `vaqard-desktop`, `.isCaptured`, `PackageDescription` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `useToast` be split into smaller, more focused modules?**
  _Cohesion score 0.08333333333333333 - nodes in this community are weakly interconnected._
- **Why does `Final-round changes: ready to switch on` connect `test_proofs.py` to `test_screen_protect.py`, `create_app`, `Database`, `write_master_secret`, `otp.py`, `crypto.py`, `logging`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 42 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 42 INFERRED edges - model-reasoned connections that need verification._
- **Should `create_app` be split into smaller, more focused modules?**
  _Cohesion score 0.05755693581780538 - nodes in this community are weakly interconnected._