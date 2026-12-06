# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 315 files · ~195,044 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 46 file(s) not represented in the graph (top: (none) 14, .xml 10, .example 4)

## Summary
- 3518 nodes · 8950 edges · 206 communities (179 shown, 27 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 357 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `aab1eb86`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- useToast
- create_app
- Request
- progress.py
- now_iso
- mount
- now_iso
- account_links.py
- test_proofs.py
- formatDate
- create_app
- useToast
- react
- Alerts
- ADR-0002: SQLite + FTS5 as the only database
- vaqard/main.py
- native.ts
- write_master_secret
- register
- utcnow
- shamir.py
- Database
- react
- pages.ts
- docs/README.md
- RagSearch
- apps.yml
- conftest.py
- test_rag.py
- now_iso
- json
- test_insider_alerts.py
- ADR-0002: SQLite + FTS5 as the only database
- Incidents.tsx
- RagSearch
- Vaqard HTTP API (v1)
- write_master_secret
- RagSearch
- vaqard
- totp.py
- Settings
- vault.py
- session_or_code
- package.json
- test_screen_protect.py
- Razorpay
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
- sanitize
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
- authenticate
- auth.tsx
- ops.py
- test_audit_export.py
- test_employee_upload.py
- .__init__
- llm_guard.py
- Vaqard HTTP API (v1)
- register
- experiments.py
- live_company
- test_proofs.py
- VaultError
- test_console.py
- audit_export.py
- Contributing to Vaqard
- utcnow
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
- agent.py
- test_email_otp.py
- esc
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
- adr/README.md
- hours.py
- CapApp-SPM/README.md
- backup.py
- kavach/mailer.py
- audit_export.py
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
- sitePages
- deploy.md
- status
- test_billing.py
- cells.py
- oracle_per_install.py
- sqlalchemy
- steps
- VaqardBridgeViewController
- steps
- test_screen_protect.py
- OracleCloud
- aware
- PRICING.md
- ADR-0023: Code identifiers renamed to Vaqard; names stored in data are kept
- postgres
- worker
- glitchtip
- desktop
- control/auth.py
- pages.ts
- on
- web
- x-control
- with
- icons.ts
- Runbook: control plane (deploy, operate, recover)
- scripts
- services
- caddy
- concurrency
- Contributing to Vaqard
- ARCHITECTURE.md
- restore-drill.sh
- ios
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
- verhoeff_ok
- android
- verhoeff_ok

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 205 edges
2. `Database` - 73 edges
3. `Settings` - 72 edges
4. `utcnow()` - 71 edges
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
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/vaqard/main.py
- `Data model (SQLite, one file)` --references--> `audit_log()`  [INFERRED]
  docs/ARCHITECTURE.md → control-plane/control/console.py

## Import Cycles
- 2-file cycle: `control-plane/control/autopay.py -> control-plane/control/billing.py -> control-plane/control/autopay.py`

## Communities (206 total, 27 thin omitted)

### Community 0 - "useToast"
Cohesion: 0.08
Nodes (24): 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting, 3.3 Payments and app stores, 3.4 Other fixed costs (per month, ex-GST) (+16 more)

### Community 1 - "create_app"
Cohesion: 0.07
Nodes (45): hash_password(), password_problem(), create_app(), approve(), can_upload(), _check_approvals(), _check_dept(), _check_role() (+37 more)

### Community 2 - "Request"
Cohesion: 0.15
Nodes (27): _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_poisoned_document_cannot_steer_the_model(), _client() (+19 more)

### Community 3 - "progress.py"
Cohesion: 0.10
Nodes (26): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default(), audit_verify() (+18 more)

### Community 4 - "now_iso"
Cohesion: 0.06
Nodes (58): vitest@^5.1.2, Milestone, Progress, PROGRESS_EVENT, ProgressTask, tierOf(), findAnchor(), focusGuideButton() (+50 more)

### Community 5 - "mount"
Cohesion: 0.10
Nodes (30): all_roles(), approval_problems(), can_assign(), problems(), rank_of(), role_json(), role_row(), role_names() (+22 more)

### Community 6 - "now_iso"
Cohesion: 0.05
Nodes (67): AccessEntry, api, asList(), AUDIT_ACTIONS, AuditEntry, AuditOutcome, auditOutcome(), AuditPage (+59 more)

### Community 7 - "account_links.py"
Cohesion: 0.17
Nodes (14): ForgotBody, _now(), register(), check(), digest(), forgot(), invite(), issue() (+6 more)

### Community 8 - "test_proofs.py"
Cohesion: 0.07
Nodes (39): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence() (+31 more)

### Community 9 - "formatDate"
Cohesion: 0.11
Nodes (28): AuditVerify, ProofRun, Article, ARTICLES, runs(), BrandCard(), Fact, useChainCheck() (+20 more)

### Community 10 - "create_app"
Cohesion: 0.08
Nodes (31): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, @tauri-apps/api@^2.13.0 (+23 more)

### Community 11 - "useToast"
Cohesion: 0.08
Nodes (40): APPROVABLE, approvalNeeds(), ApprovalTicket, Decoy, DeletionRequest, DocTypeDef, InsiderAlert, Permission (+32 more)

### Community 12 - "react"
Cohesion: 0.11
Nodes (19): Account, ApiError, TraceResult, OtpPending, ForgotPassword(), Modal(), Props, EmailStep() (+11 more)

### Community 13 - "Alerts"
Cohesion: 0.10
Nodes (6): Alerts, _env_int(), _iso(), _now(), routes(), Rules

### Community 14 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.40
Nodes (4): ADR-0002: SQLite + FTS5 as the only database, Consequences, Context, Decision

### Community 15 - "vaqard/main.py"
Cohesion: 0.08
Nodes (24): main(), CaptureEventBody, DeleteRequestBody, DemoLoginBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody (+16 more)

### Community 16 - "native.ts"
Cohesion: 0.06
Nodes (31): if, name, runs-on, steps, strategy, timeout-minutes, jobs, analyze (+23 more)

### Community 17 - "write_master_secret"
Cohesion: 0.14
Nodes (17): client(), client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo() (+9 more)

### Community 18 - "register"
Cohesion: 0.14
Nodes (25): audit(), client(), _exp(), login(), outbox(), reports(), set_email(), _settings() (+17 more)

### Community 19 - "utcnow"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, OLLAMA_API_KEY, OLLAMA_MODEL, OLLAMA_URL, VAQARD_AI_PROVIDER, VAQARD_EMAIL_OTP (+23 more)

### Community 20 - "shamir.py"
Cohesion: 0.15
Nodes (22): _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured(), test_every_type_is_watermarked_on_view_and_download_even_with_the_flag_off() (+14 more)

### Community 21 - "Database"
Cohesion: 0.06
Nodes (29): check(), main(), test_mask_ids(), test_other_master_cannot_unwrap(), test_rules_pick_best_and_tie_defers(), test_wrap_roundtrip_and_binding(), WatchedAuditLog, AuditLog (+21 more)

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

### Community 26 - "apps.yml"
Cohesion: 0.25
Nodes (7): concurrency, cancel-in-progress, group, jobs, name, permissions, contents

### Community 27 - "conftest.py"
Cohesion: 0.07
Nodes (8): _append_only_sql(), connect(), migrate(), client(), env(), FakeCloud, FakeRazorpayAPI, Outbox

### Community 28 - "test_rag.py"
Cohesion: 0.12
Nodes (28): post(), LABEL, HELP_EVENT, KINDS, DataRequest, ExperimentResult, ExperimentVariant, ops (+20 more)

### Community 29 - "now_iso"
Cohesion: 0.16
Nodes (14): now_iso(), EraseBody, register(), ask(), close_requests(), employee(), erase(), export() (+6 more)

### Community 30 - "json"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 31 - "test_insider_alerts.py"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 32 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.14
Nodes (13): Architecture, Company, Configuration, Deployment, Development, Features, License, Quick start (+5 more)

### Community 33 - "Incidents.tsx"
Cohesion: 0.31
Nodes (8): Incident, Incidents(), fail(), report(), saveMitigation(), submit(), localNow(), toIso()

### Community 34 - "RagSearch"
Cohesion: 0.15
Nodes (3): _key(), mask(), RagSearch

### Community 35 - "Vaqard HTTP API (v1)"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 36 - "write_master_secret"
Cohesion: 0.15
Nodes (9): graphify (repo knowledge graph), Working on this repo, Chat log, Master prompt (owner's brief), Set up (once), Staging install, Use, Other checks (+1 more)

### Community 37 - "RagSearch"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 38 - "vaqard"
Cohesion: 0.15
Nodes (13): redis, condition, vaqard, depends_on, extra_hosts, image, networks, ports (+5 more)

### Community 39 - "totp.py"
Cohesion: 0.11
Nodes (15): effective_approvals(), lockout_problem(), upgrade(), totp_start(), summary(), _backup_hash(), issue_challenge(), _keys() (+7 more)

### Community 40 - "Settings"
Cohesion: 0.10
Nodes (17): _default_key_file(), Settings, deliver(), send(), upload_request(), otp_resend(), email_for(), device_trusted() (+9 more)

### Community 41 - "vault.py"
Cohesion: 0.12
Nodes (16): test_provider_switch(), by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt() (+8 more)

### Community 42 - "session_or_code"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, TURBO_TELEMETRY_DISABLED, VAQARD_OLLAMA_DISABLED, env, if (+4 more)

### Community 43 - "package.json"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 44 - "test_screen_protect.py"
Cohesion: 0.38
Nodes (9): ask(), client(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload() (+1 more)

### Community 45 - "Razorpay"
Cohesion: 0.13
Nodes (7): authenticated(), cancel(), current(), start(), confirm_payment(), Payment, Razorpay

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
Cohesion: 0.09
Nodes (32): COUNTS_FOR_PROGRESS(), errorMessage(), json(), raw(), Shield, SHIELD_TEXT, startNativeCaptureAudit(), useScreenGuard() (+24 more)

### Community 56 - "sanitize"
Cohesion: 0.40
Nodes (3): test_pii_is_masked_and_masking_is_stable(), sanitize(), sub()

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
Nodes (19): test_fts_query_is_safe(), test_snippet_escapes_html(), visible_clause(), delete_request(), list_documents(), proofs_run(), retype(), search() (+11 more)

### Community 66 - "Master plan"
Cohesion: 0.21
Nodes (8): Build, Finale checklist, Owner (manual), Decisions, Decisions, Master plan, Status board, Timeline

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
Cohesion: 0.08
Nodes (23): main(), key_id(), main(), _client(), test_bad_shares_are_caught(), test_every_k_subset_rebuilds_and_fewer_do_not(), test_split_kit_download_confirm_and_offline_rebuild(), test_split_kit_off_by_default() (+15 more)

### Community 72 - "backup"
Cohesion: 0.10
Nodes (20): build, command, environment, image, profiles, read_only, restart, security_opt (+12 more)

### Community 73 - "LlmGuard"
Cohesion: 0.16
Nodes (9): _guard(), test_injection_text_in_documents_is_cut(), test_out_of_scope_chunks_dropped_and_context_capped(), _int(), LlmGuard, Report, _shingles(), strip_injection() (+1 more)

### Community 74 - "test_cache_keys_are_per_install"
Cohesion: 0.16
Nodes (4): _payslips(), test_cache_keys_are_per_install(), test_semantic_only_hits_need_min_similarity(), TTLCache

### Community 75 - "authenticate"
Cohesion: 0.13
Nodes (17): authenticate(), LoginRefused, change_password(), check_second_factor(), demo_login(), finish_sign_in(), load_user_or_401(), login() (+9 more)

### Community 76 - "auth.tsx"
Cohesion: 0.13
Nodes (17): AppConfig, Employee, onApiError(), SignIn, tokenStore, UploadRequest, UploadResult, User (+9 more)

### Community 77 - "ops.py"
Cohesion: 0.06
Nodes (24): test_scrub_removes_people_and_secrets(), capture(), clean(), ClientError, register(), client_error(), scrub(), start() (+16 more)

### Community 78 - "test_audit_export.py"
Cohesion: 0.29
Nodes (15): alerts(), _client(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once() (+7 more)

### Community 79 - "test_employee_upload.py"
Cohesion: 0.27
Nodes (8): client(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page(), test_limits()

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
Cohesion: 0.35
Nodes (12): _client(), _enrol(), _h(), test_admin_must_enrol_before_anything_else(), test_another_admin_resets_a_lost_phone(), test_employees_are_not_forced_and_can_opt_in(), test_html_pages_get_a_strict_content_security_policy(), test_off_switch_keeps_the_old_flow() (+4 more)

### Community 85 - "live_company"
Cohesion: 0.23
Nodes (19): grant(), token(), live_company(), mon(), _asleep(), _state(), test_after_hours_wake_needs_a_listed_person_and_credits(), test_balance_alerts_once_per_threshold() (+11 more)

### Community 86 - "test_proofs.py"
Cohesion: 0.08
Nodes (31): _audit(), _demo(), test_access_log_drops_query_strings(), test_audit_details_mask_typed_secrets_ids_and_emails(), test_demo_password_never_reaches_the_browser(), test_demo_sign_in_is_off_outside_demo_mode(), test_validation_errors_do_not_echo_what_was_sent(), docs() (+23 more)

### Community 87 - "VaultError"
Cohesion: 0.18
Nodes (8): _fake_clamd(), test_a_silent_scanner_refuses_the_upload(), test_clean_files_are_stored_and_infected_ones_never_are(), _upload(), Infected, scan(), ScannerDown, VaultError

### Community 88 - "test_console.py"
Cohesion: 0.19
Nodes (15): invite_staff(), new_totp_secret(), build(), main(), load(), generate(), add_staff(), login() (+7 more)

### Community 89 - "audit_export.py"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 91 - "utcnow"
Cohesion: 0.06
Nodes (37): charged(), on_event(), renewal_terms(), _set(), sync(), always_on_off(), ServerSpec, app_env() (+29 more)

### Community 93 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 94 - "crash.py"
Cohesion: 0.48
Nodes (4): clean(), init(), scrub(), _walk()

### Community 95 - "services"
Cohesion: 0.35
Nodes (9): client(), last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection() (+1 more)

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
Cohesion: 0.06
Nodes (20): AckBody, DecoyBody, Event, EventBatch, register(), issue_token(), load_user(), User (+12 more)

### Community 104 - "billing.py"
Cohesion: 0.33
Nodes (6): Data map (DPDP Act 2023, DPDP Rules 2025), Inside each company install (one server per company), Leaves the install only when switched on, Rights and duties covered in the product, Roles under the Act, Sub-processors (for the DPA)

### Community 105 - "json"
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

### Community 109 - "esc"
Cohesion: 0.26
Nodes (17): icon(), current(), esc(), megaMenu(), siteNav(), btn(), featureCard(), featurePage() (+9 more)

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
Cohesion: 0.15
Nodes (12): migrateStorage(), EVENT_NAME, SITE_JS, CSS_PATH, ESC, JS_PATH, JSON_LD, NAV (+4 more)

### Community 128 - "on"
Cohesion: 0.40
Nodes (4): ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default, Consequences, Context, Decision

### Community 129 - ".__init__"
Cohesion: 0.40
Nodes (4): ADR-0008: Company-defined role ladder and permission matrix, no built-in admin, Consequences, Context, Decision

### Community 130 - "Settings"
Cohesion: 0.19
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

### Community 134 - "adr/README.md"
Cohesion: 0.29
Nodes (5): ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`, Consequences, Context, Decision, Architecture decision records

### Community 135 - "hours.py"
Cohesion: 0.22
Nodes (9): can_change(), describe(), in_hours(), next_open(), _t(), validate(), _window(), test_change_lock() (+1 more)

### Community 136 - "CapApp-SPM/README.md"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 137 - "backup.py"
Cohesion: 0.40
Nodes (4): ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs), Consequences, Context, Decision

### Community 138 - "kavach/mailer.py"
Cohesion: 0.40
Nodes (4): Change note: role-based access with a per-access audit log, Show it live (about 3 minutes), Tests that prove it, The change we were given

### Community 139 - "audit_export.py"
Cohesion: 0.12
Nodes (15): build_xlsx(), outcome_of(), _text(), audit_export(), _company(), config(), email_upload_request(), run() (+7 more)

### Community 140 - "android/build.gradle"
Cohesion: 0.29
Nodes (7): 1. The public install (vaqard.vaquah.in), 2. Before the first paying company, 3. Apps (only when wanted), Control plane accounts (PR 30), Done, Owner setup guide, Resend key for email sign-in codes on kavach/vaqard (asked 6 Dec)

### Community 141 - "leaktrace.py"
Cohesion: 0.13
Nodes (19): test_codes_are_unambiguous_and_unique(), _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), lookup() (+11 more)

### Community 142 - "test_audit_export.py"
Cohesion: 0.40
Nodes (5): At setup (company owner), Master key: Recovery Kit, split shares and wrong-key starts, Restore the key on a new server, Suspected key exposure, "This vault was created with a different master key"

### Community 143 - "GeminiQueryEmbedder"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 144 - "backup.py"
Cohesion: 0.09
Nodes (25): BackupError, checkpoints(), decrypt(), derive_key(), _Encryptor, _files(), _is_sqlite(), main() (+17 more)

### Community 145 - "portal.py"
Cohesion: 0.22
Nodes (31): describe(), GatewayError, after_hours_people(), always_on(), autopay_return(), autopay_switch(), _back(), billing_login() (+23 more)

### Community 146 - "test"
Cohesion: 0.05
Nodes (41): run, CP_TEST_DATABASE_URL, POSTGRES_DB, POSTGRES_PASSWORD, name, runs-on, steps, timeout-minutes (+33 more)

### Community 147 - "backups.py"
Cohesion: 0.10
Nodes (11): done(), _due_after(), housekeeping(), last_done(), _one(), purge(), _remove(), start() (+3 more)

### Community 148 - "billing.py"
Cohesion: 0.09
Nodes (34): always_on_order(), _apply(), apply_paid(), BillingError, change_plan(), Checkout, credits_order(), _invoice() (+26 more)

### Community 149 - "console.py"
Cohesion: 0.12
Nodes (31): adjust_credits(), audit(), audit_log(), _cell(), _csrf(), customer(), customers(), dashboard() (+23 more)

### Community 150 - "sitePages"
Cohesion: 0.28
Nodes (16): contact(), ctaBand(), disclosure(), download(), faq(), featuresIndex(), head(), help() (+8 more)

### Community 151 - "deploy.md"
Cohesion: 0.08
Nodes (29): App(), PAGES, useAuth(), MyDataCard(), HelpDialog(), useNav(), ShieldIcon(), StackedLogo() (+21 more)

### Community 152 - "status"
Cohesion: 0.19
Nodes (16): accept_invite(), check_code(), create_session(), end_session(), invited(), issue_code(), read_session(), sha() (+8 more)

### Community 153 - "test_billing.py"
Cohesion: 0.23
Nodes (22): company_id(), pay(), row(), signup(), _approve(), _charged(), _setup(), test_a_charge_renews_exactly_once() (+14 more)

### Community 154 - "cells.py"
Cohesion: 0.27
Nodes (10): backup_done(), backup_start(), BackupDone, get_licence(), heartbeat(), Heartbeat, register(), Register (+2 more)

### Community 155 - "oracle_per_install.py"
Cohesion: 0.31
Nodes (4): business(), customer(), fixed(), margin()

### Community 156 - "sqlalchemy"
Cohesion: 0.16
Nodes (12): b64(), unb64(), verify(), beat(), register_and_beat(), set_period_end(), run(), test_owner_can_delete_now() (+4 more)

### Community 157 - "steps"
Cohesion: 0.10
Nodes (19): GH_TOKEN, REF, jobs, push, name, on, push, workflow_dispatch (+11 more)

### Community 159 - "steps"
Cohesion: 0.39
Nodes (8): steps, steps, steps, if, name, run, uses, working-directory

### Community 160 - "test_screen_protect.py"
Cohesion: 0.12
Nodes (24): client(), first_doc(), last(), login(), make(), set_mode(), test_apps_mode_refuses_the_browser_with_audit(), test_capture_attempts_are_audited_with_the_document_only_if_visible() (+16 more)

### Community 162 - "aware"
Cohesion: 0.16
Nodes (14): balance(), chargeable(), debit_session(), expire(), month_start(), used_this_month(), aware(), close_session() (+6 more)

### Community 163 - "PRICING.md"
Cohesion: 0.18
Nodes (7): How the numbers are built, Pricing (current proposal), margin(), min_fee(), CI when the repo goes private (6 Dec 2026), Steps, in this order, Undo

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

### Community 168 - "desktop"
Cohesion: 0.25
Nodes (8): name, runs-on, strategy, timeout-minutes, desktop, os, fail-fast, matrix

### Community 169 - "control/auth.py"
Cohesion: 0.18
Nodes (7): csrf_ok(), csrf_token(), otpauth_uri(), RateLimit, staff_login(), totp_at(), totp_check()

### Community 170 - "pages.ts"
Cohesion: 0.16
Nodes (17): FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE, IconName (+9 more)

### Community 171 - "on"
Cohesion: 0.25
Nodes (8): on, pull_request, push, workflow_dispatch, paths, branches, paths, tags

### Community 172 - "web"
Cohesion: 0.22
Nodes (9): web, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 173 - "x-control"
Cohesion: 0.22
Nodes (9): x-control, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 174 - "with"
Cohesion: 0.33
Nodes (6): with, cache, name, node-version, path, retention-days

### Community 175 - "icons.ts"
Cohesion: 0.40
Nodes (4): react-dom@^19.3.1, cache, ICONS, react-dom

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

### Community 184 - "ios"
Cohesion: 0.40
Nodes (5): if, name, runs-on, timeout-minutes, ios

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

### Community 198 - "0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90"
Cohesion: 0.50
Nodes (3): 0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90, Consequences, Decision

### Community 203 - "android"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, android

### Community 204 - "verhoeff_ok"
Cohesion: 0.67
Nodes (3): _aadhaar(), aadhaar(), verhoeff_ok()

## Knowledge Gaps
- **3 isolated node(s):** `PackageDescription`, `vaqard-desktop`, `.isCaptured`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1277 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **27 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `Settings`, `progress.py`, `Request`, `mount`, `CapApp-SPM/README.md`, `test_proofs.py`, `audit_export.py`, `Alerts`, `leaktrace.py`, `vaqard/main.py`, `write_master_secret`, `register`, `shamir.py`, `Database`, `react`, `now_iso`, `test_screen_protect.py`, `RagSearch`, `totp.py`, `Settings`, `vault.py`, `control/auth.py`, `test_screen_protect.py`, `ARCHITECTURE.md`, `rag.py`, `BreachKit`, `secrets`, `authenticate`, `ops.py`, `test_audit_export.py`, `test_employee_upload.py`, `register`, `test_proofs.py`, `VaultError`, `services`, `org.py`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `create_app()` (e.g. with `AuditLog` and `LoginRefused`) actually correct?**
  _`create_app()` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `PackageDescription`, `vaqard-desktop`, `.isCaptured` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `useToast` be split into smaller, more focused modules?**
  _Cohesion score 0.08333333333333333 - nodes in this community are weakly interconnected._
- **Why does `Final-round changes: ready to switch on` connect `test_proofs.py` to `test_screen_protect.py`, `rag.py`, `create_app`, `progress.py`, `write_master_secret`, `vault.py`, `authenticate`, `Database`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `create_app` be split into smaller, more focused modules?**
  _Cohesion score 0.06641604010025062 - nodes in this community are weakly interconnected._