# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 303 files · ~188,978 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 42 file(s) not represented in the graph (top: (none) 14, .xml 10, .example 3)

## Summary
- 3392 nodes · 8698 edges · 200 communities (167 shown, 33 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 399 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e360e69d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- react
- Request
- fitz
- now_iso
- with
- test_rag.py
- create_app
- account_links.py
- test_access_audit.py
- create_app
- Upload.tsx
- otp.py
- useAuth
- web/package.json
- api.ts
- kavach/main.py
- llm_guard.py
- otp.py
- re
- formatDate
- crypto.py
- billing.py
- shamir.py
- docs/README.md
- lucide-react
- with
- crypto.py
- test_rag.py
- console.py
- json
- test_insider_alerts.py
- ADR-0002: SQLite + FTS5 as the only database
- Vaqard HTTP API (v1)
- RagSearch
- BreachKit
- write_master_secret
- test_ops.py
- test_commercial.py
- docs/README.md
- test_insider_alerts.py
- json
- session_or_code
- package.json
- rag.py
- proofs.py
- docs/README.md
- rag.py
- test_leak_tracer.py
- utcnow
- caddy
- test_two_factor.py
- backup.py
- access.py
- pages.ts
- Native apps and screenshot protection
- Release and roll back an install
- test_accounts.py
- backup.py
- README.md
- account_links.py
- web.py
- io
- test_access_audit.py
- test_email_otp.py
- ProtectedHostViewController
- api
- Architecture
- User
- ocr.py
- test
- test_breach_kit.py
- lifecycle.py
- desktop/package.json
- portal.py
- steps
- with
- Approvals.tsx
- test_screen_protect.py
- test_employee_upload.py
- backups.py
- live_company
- Alerts
- Insights.tsx
- gate.py
- control/auth.py
- test_autopay.py
- leaktrace.py
- mobile/package.json
- layout.ts
- Agent
- BreachKit
- totp.py
- now_iso
- tauri.conf.json
- steps
- plugin.ts
- test_insider_alerts.py
- cells.py
- test_backups.py
- test_leak_tracer.py
- test_agent.py
- deploy.md
- Native apps and screenshot protection
- OracleCloud
- ocr.py
- .__init__
- test_two_factor.py
- io
- test_roles_permissions.py
- ProtectedHostViewController
- test_breach_kit.py
- test_llm_guard.py
- desktop/package.json
- .application
- postgres
- worker
- test_console.py
- glitchtip
- FakeCloud
- test_cache_keys_are_per_install
- test_split_recovery.py
- lib.rs
- Incidents.tsx
- CapacitorView
- ScreenGuardPlugin
- agent.py
- web
- x-control
- FakeRazorpayAPI
- Release and roll back an install
- services
- Runbook: control plane (deploy, operate, recover)
- scripts
- crash.py
- services
- caddy
- adr/README.md
- Owner setup guide
- GeminiQueryEmbedder
- default.json
- CapacitorView.swift
- startTracking
- Changelog
- Contributing to Vaqard
- _Encryptor
- Harkeswanen control plane
- Data map (DPDP Act 2023, DPDP Rules 2025)
- Future updates (roadmap)
- Vaqard documentation
- Standout features for commercial Kavach (6 Dec 2026)
- Incident response
- fake_gemini
- KavachBridgeViewController
- cloudinit.py
- postgres
- ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo
- ADR-0002: SQLite + FTS5 as the only database
- ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519
- ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints
- ADR-0005: One install, one server and one master key per company
- ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none
- ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default
- ADR-0008: Company-defined role ladder and permission matrix, no built-in admin
- ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM
- ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback
- ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero
- ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer
- ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection
- ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`
- ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)
- 0016. Control plane is a separate package
- 0017. Razorpay as the payment gateway
- 0018. PostgreSQL records database with append-only ledgers
- 0019. Scale-to-zero with office hours, a wake gate and a cell agent
- 0021. Self-hosted GlitchTip for crash reports
- 0022. UPI AutoPay renewals and nightly encrypted backups
- Change note: role-based access with a per-access audit log
- test_local_redis_gets_hashed_key_and_sealed_value
- SceneDelegate
- gate.js
- 0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90
- Finale checklist
- Package.swift
- CapApp-SPM/README.md
- 10-glitchtip.sh
- update.sh
- vaqard-desktop

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 198 edges
2. `Database` - 71 edges
3. `utcnow()` - 71 edges
4. `Settings` - 70 edges
5. `useAuth()` - 65 edges
6. `Settings` - 51 edges
7. `react` - 50 edges
8. `User` - 47 edges
9. `write_master_secret()` - 47 edges
10. `now_iso()` - 44 edges

## Surprising Connections (you probably didn't know these)
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Decision` --references--> `audit_log()`  [INFERRED]
  docs/adr/0004-append-only-hash-chained-audit-log.md → control-plane/control/console.py
- `Request flows` --references--> `audit_log()`  [INFERRED]
  docs/ARCHITECTURE.md → control-plane/control/console.py
- `Decision` --references--> `migrate()`  [INFERRED]
  docs/adr/0018-postgres-records-database.md → control-plane/control/db.py
- `What we changed` --references--> `visible_clause()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/auth.py

## Import Cycles
- 2-file cycle: `control-plane/control/autopay.py -> control-plane/control/billing.py -> control-plane/control/autopay.py`

## Communities (200 total, 33 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.20
Nodes (34): featureBySlug(), icon(), esc(), btn(), contact(), ctaBand(), disclosure(), download() (+26 more)

### Community 1 - "react"
Cohesion: 0.06
Nodes (49): AppConfig, AuditVerify, onApiError(), SignIn, tokenStore, User, AuthProvider(), AuthState (+41 more)

### Community 2 - "Request"
Cohesion: 0.07
Nodes (50): Milestone, Progress, PROGRESS_EVENT, ProgressTask, tierOf(), findAnchor(), Place, place() (+42 more)

### Community 3 - "fitz"
Cohesion: 0.24
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 4 - "now_iso"
Cohesion: 0.07
Nodes (45): api, asList(), KDocument, qs(), SearchResponse, UploadResult, VaultProof, ACTION_GROUP (+37 more)

### Community 5 - "with"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_ENV, KAVACH_FEATURES, KAVACH_PUBLIC_URL (+23 more)

### Community 6 - "test_rag.py"
Cohesion: 0.16
Nodes (23): aadhaar(), verhoeff_ok(), _aadhaar(), _client(), _h(), _owners(), _payslips(), _setup() (+15 more)

### Community 7 - "create_app"
Cohesion: 0.04
Nodes (76): create_app(), approve(), audit_verify(), can_upload(), capture_event(), _check_approvals(), _check_dept(), _check_role() (+68 more)

### Community 8 - "account_links.py"
Cohesion: 0.09
Nodes (24): ForgotBody, _now(), register(), check(), digest(), forgot(), invite(), issue() (+16 more)

### Community 9 - "test_access_audit.py"
Cohesion: 0.08
Nodes (33): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, react-dom@^19.3.1 (+25 more)

### Community 10 - "create_app"
Cohesion: 0.09
Nodes (31): NoQueryStrings, _audit(), _demo(), test_access_log_drops_query_strings(), test_audit_details_mask_typed_secrets_ids_and_emails(), test_demo_password_never_reaches_the_browser(), test_demo_sign_in_is_off_outside_demo_mode(), test_validation_errors_do_not_echo_what_was_sent() (+23 more)

### Community 11 - "Upload.tsx"
Cohesion: 0.07
Nodes (37): APPROVABLE, approvalNeeds(), AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest, DemoLogin (+29 more)

### Community 12 - "otp.py"
Cohesion: 0.09
Nodes (31): authenticate(), can_open(), User, visible_clause(), Database, lookup(), _bind_master_key(), list_documents() (+23 more)

### Community 13 - "useAuth"
Cohesion: 0.11
Nodes (25): App(), PAGES, useAuth(), saveBlob(), HelpDialog(), Layout(), useNav(), ShieldIcon() (+17 more)

### Community 14 - "web/package.json"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 15 - "api.ts"
Cohesion: 0.05
Nodes (32): How the numbers are built, Pricing (current proposal), business(), customer(), fixed(), margin(), margin(), min_fee() (+24 more)

### Community 16 - "kavach/main.py"
Cohesion: 0.07
Nodes (25): AckBody, DecoyBody, LoginRefused, CaptureEventBody, DeleteRequestBody, DemoLoginBody, EmployeeBody, EmployeePatch (+17 more)

### Community 17 - "llm_guard.py"
Cohesion: 0.14
Nodes (10): _int(), LlmGuard, Report, sanitize(), sub(), _shingles(), strip_injection(), _transport() (+2 more)

### Community 18 - "otp.py"
Cohesion: 0.11
Nodes (23): _company(), demo_login(), email_upload_request(), run(), finish_sign_in(), login(), otp_resend(), email_for() (+15 more)

### Community 19 - "re"
Cohesion: 0.05
Nodes (26): Event, EventBatch, register(), capture(), ClientError, register(), client_error(), start() (+18 more)

### Community 20 - "formatDate"
Cohesion: 0.13
Nodes (25): ProofRun, Article, ARTICLES, runs(), focusGuideButton(), ArticleBody(), GuideDrawer(), close() (+17 more)

### Community 21 - "crypto.py"
Cohesion: 0.08
Nodes (21): WatchedAuditLog, AuditLog, decrypt_file(), encrypt_file(), generate_master_secret(), _hkdf(), KeyRing, read_master_secret() (+13 more)

### Community 22 - "billing.py"
Cohesion: 0.07
Nodes (43): authenticated(), cancel(), charged(), current(), describe(), on_event(), renewal_terms(), _set() (+35 more)

### Community 23 - "shamir.py"
Cohesion: 0.19
Nodes (15): recovery_key(), split_recovery_kit(), master_key_id(), _checksum(), combine(), decode(), _div(), encode() (+7 more)

### Community 24 - "docs/README.md"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 25 - "lucide-react"
Cohesion: 0.07
Nodes (44): AccessEntry, Account, ApiError, AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, Decoy (+36 more)

### Community 26 - "with"
Cohesion: 0.05
Nodes (44): name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, name (+36 more)

### Community 27 - "crypto.py"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 28 - "test_rag.py"
Cohesion: 0.24
Nodes (4): build_xlsx(), outcome_of(), _text(), audit_export()

### Community 29 - "console.py"
Cohesion: 0.17
Nodes (30): adjust_credits(), audit(), audit_log(), _cell(), _csrf(), customer(), customers(), dashboard() (+22 more)

### Community 30 - "json"
Cohesion: 0.21
Nodes (7): write_master_secret(), client(), test_setup_code_guards_a_public_fresh_install(), _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app(), test_html_pages_get_a_strict_content_security_policy()

### Community 31 - "test_insider_alerts.py"
Cohesion: 0.27
Nodes (8): client(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page(), test_limits()

### Community 32 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 33 - "Vaqard HTTP API (v1)"
Cohesion: 0.09
Nodes (19): _default_key_file(), _features(), load_settings(), Settings, check_setup(), client(), outbox(), _settings() (+11 more)

### Community 34 - "RagSearch"
Cohesion: 0.15
Nodes (3): _key(), mask(), RagSearch

### Community 35 - "BreachKit"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 36 - "write_master_secret"
Cohesion: 0.14
Nodes (13): Architecture, Company, Configuration, Deployment, Development, Features, License, Quick start (+5 more)

### Community 37 - "test_ops.py"
Cohesion: 0.07
Nodes (40): _accept_vaqard_names(), clean(), scrub(), _walk(), two_proportion_p(), audit(), client(), _exp() (+32 more)

### Community 38 - "test_commercial.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 39 - "docs/README.md"
Cohesion: 0.20
Nodes (6): graphify (repo knowledge graph), Working on this repo, Chat log, Master prompt (owner's brief), Other checks, OWASP Top 10 (2021) review

### Community 40 - "test_insider_alerts.py"
Cohesion: 0.33
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 41 - "json"
Cohesion: 0.10
Nodes (16): effective_approvals(), _entry_hash(), issue_token(), load_user(), user_from_token(), ApprovalBody, OrderBody, RoleBody (+8 more)

### Community 42 - "session_or_code"
Cohesion: 0.27
Nodes (11): client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department() (+3 more)

### Community 43 - "package.json"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 44 - "rag.py"
Cohesion: 0.12
Nodes (17): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), redact() (+9 more)

### Community 45 - "proofs.py"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 46 - "docs/README.md"
Cohesion: 0.38
Nodes (9): ask(), client(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload() (+1 more)

### Community 47 - "rag.py"
Cohesion: 0.08
Nodes (33): all_roles(), approval_problems(), can_assign(), lockout_problem(), problems(), rank_of(), role_json(), role_row() (+25 more)

### Community 48 - "test_leak_tracer.py"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 49 - "utcnow"
Cohesion: 0.12
Nodes (19): ServerSpec, log_event(), token(), balance(), chargeable(), debit_session(), expire(), month_start() (+11 more)

### Community 50 - "caddy"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 51 - "test_two_factor.py"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 52 - "backup.py"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 54 - "pages.ts"
Cohesion: 0.25
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 55 - "Native apps and screenshot protection"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 56 - "Release and roll back an install"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 57 - "test_accounts.py"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 58 - "backup.py"
Cohesion: 0.17
Nodes (11): BackupError, decrypt(), derive_key(), _files(), _is_sqlite(), _post(), read_master(), restore() (+3 more)

### Community 59 - "README.md"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 60 - "account_links.py"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 61 - "web.py"
Cohesion: 0.05
Nodes (20): build(), LazyCloud, main(), load(), add_months(), fy(), _append_only_sql(), connect() (+12 more)

### Community 62 - "io"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 63 - "test_access_audit.py"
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

### Community 67 - "Architecture"
Cohesion: 0.25
Nodes (8): employees(), Architecture, Control plane (6 Dec 2026), Data model (SQLite, one file), Module map (`apps/api/kavach`), Module map (apps/api/kavach), One install, Request flows

### Community 68 - "User"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 69 - "ocr.py"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 70 - "test"
Cohesion: 0.05
Nodes (41): run, CP_TEST_DATABASE_URL, POSTGRES_DB, POSTGRES_PASSWORD, name, runs-on, steps, timeout-minutes (+33 more)

### Community 71 - "test_breach_kit.py"
Cohesion: 0.40
Nodes (5): Decisions, Decisions, Master plan, Status board, Timeline

### Community 72 - "lifecycle.py"
Cohesion: 0.11
Nodes (17): period_end_text(), aware(), open_session(), banner(), issue(), daily_summary(), day_number(), _delete() (+9 more)

### Community 73 - "desktop/package.json"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 74 - "portal.py"
Cohesion: 0.25
Nodes (30): company(), after_hours_people(), always_on(), autopay_return(), autopay_switch(), _back(), billing_login(), billing_login_form() (+22 more)

### Community 76 - "with"
Cohesion: 0.06
Nodes (36): concurrency, cancel-in-progress, group, DIGEST, IMAGE, env, name, permissions (+28 more)

### Community 77 - "Approvals.tsx"
Cohesion: 0.18
Nodes (10): ApprovalTicket, Employee, UploadRequest, requestState(), UploadRequests(), actionLabel(), Approvals(), decide() (+2 more)

### Community 78 - "test_screen_protect.py"
Cohesion: 0.12
Nodes (23): allow_event(), client_platform(), event_detail(), get_mode(), refusal(), set_mode(), viewing_allowed(), download() (+15 more)

### Community 79 - "test_employee_upload.py"
Cohesion: 0.35
Nodes (9): client(), last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection() (+1 more)

### Community 80 - "backups.py"
Cohesion: 0.11
Nodes (11): done(), _due_after(), housekeeping(), last_done(), _one(), purge(), _remove(), start() (+3 more)

### Community 81 - "live_company"
Cohesion: 0.15
Nodes (27): grant(), unb64(), verify(), live_company(), mon(), set_period_end(), _asleep(), _state() (+19 more)

### Community 82 - "Alerts"
Cohesion: 0.10
Nodes (6): Alerts, _env_int(), _iso(), _now(), routes(), Rules

### Community 83 - "Insights.tsx"
Cohesion: 0.12
Nodes (26): post(), HELP_EVENT, KINDS, DataRequest, EVENT_NAME, ExperimentResult, ExperimentVariant, ops (+18 more)

### Community 84 - "gate.py"
Cohesion: 0.14
Nodes (18): emails(), _company(), gate_code(), gate_page(), gate_status(), _gate_user(), gate_verify(), status() (+10 more)

### Community 85 - "control/auth.py"
Cohesion: 0.13
Nodes (16): accept_invite(), check_code(), create_session(), csrf_ok(), csrf_token(), end_session(), invite_staff(), invited() (+8 more)

### Community 86 - "test_autopay.py"
Cohesion: 0.22
Nodes (22): company_id(), pay(), row(), signup(), _approve(), _charged(), _setup(), test_a_charge_renews_exactly_once() (+14 more)

### Community 87 - "leaktrace.py"
Cohesion: 0.13
Nodes (18): _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload(), new_code() (+10 more)

### Community 88 - "mobile/package.json"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 89 - "layout.ts"
Cohesion: 0.13
Nodes (19): FAQ, Feature, FEATURES, PRICING, rupees(), SITE, cache, IconName (+11 more)

### Community 90 - "Agent"
Cohesion: 0.12
Nodes (3): Agent, agent(), test_heartbeat_against_the_control_plane()

### Community 91 - "BreachKit"
Cohesion: 0.13
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 92 - "totp.py"
Cohesion: 0.18
Nodes (14): check_second_factor(), throttle(), totp_enable(), totp_start(), _backup_hash(), _keys(), match_step(), new_backup_codes() (+6 more)

### Community 93 - "now_iso"
Cohesion: 0.17
Nodes (12): now_iso(), EraseBody, register(), ask(), close_requests(), employee(), erase(), export() (+4 more)

### Community 94 - "tauri.conf.json"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 95 - "steps"
Cohesion: 0.10
Nodes (19): GH_TOKEN, REF, jobs, push, name, on, push, workflow_dispatch (+11 more)

### Community 96 - "plugin.ts"
Cohesion: 0.15
Nodes (11): SITE_JS, CSS_PATH, JS_PATH, SitePage, fileFor(), notFoundPage(), robotsTxt(), sitemapXml() (+3 more)

### Community 97 - "test_insider_alerts.py"
Cohesion: 0.29
Nodes (15): alerts(), _client(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once() (+7 more)

### Community 98 - "cells.py"
Cohesion: 0.25
Nodes (10): backup_done(), backup_start(), BackupDone, get_licence(), heartbeat(), Heartbeat, register(), Register (+2 more)

### Community 99 - "test_backups.py"
Cohesion: 0.19
Nodes (11): beat(), register_and_beat(), token(), _add(), _data(), _make(), test_damaged_or_foreign_backups_are_refused(), test_ops_alert_when_an_awake_server_misses_its_backup() (+3 more)

### Community 100 - "test_leak_tracer.py"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 101 - "test_agent.py"
Cohesion: 0.23
Nodes (7): create_app(), _client(), _licence(), test_active_licence_passes_writes_and_tracks_activity(), test_forged_or_foreign_licences_are_refused(), test_read_only_blocks_uploads_but_not_sign_in(), test_stale_licence_turns_read_only()

### Community 102 - "deploy.md"
Cohesion: 0.16
Nodes (10): Back up and restore an install, Data backup (manual), Key, Restore drill, Restore (same or new server), At setup (company owner), Master key: Recovery Kit, split shares and wrong-key starts, Restore the key on a new server (+2 more)

### Community 103 - "Native apps and screenshot protection"
Cohesion: 0.16
Nodes (7): MainActivity, Build locally, Identity (rename here), Native apps and screenshot protection, Screenshot protection by platform, Server side (`KAVACH_FEATURES=screen_protect`), Test on real devices before a release

### Community 105 - "ocr.py"
Cohesion: 0.29
Nodes (8): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available()

### Community 106 - ".__init__"
Cohesion: 0.19
Nodes (4): _float(), _int(), LoadMeter, RagConfig

### Community 107 - "test_two_factor.py"
Cohesion: 0.40
Nodes (11): code_at(), _client(), _enrol(), _h(), test_admin_must_enrol_before_anything_else(), test_another_admin_resets_a_lost_phone(), test_employees_are_not_forced_and_can_opt_in(), test_off_switch_keeps_the_old_flow() (+3 more)

### Community 108 - "io"
Cohesion: 0.26
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 109 - "test_roles_permissions.py"
Cohesion: 0.26
Nodes (9): client(), last(), person(), _settings(), test_company_cannot_lock_itself_out(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited() (+1 more)

### Community 111 - "test_breach_kit.py"
Cohesion: 0.30
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 112 - "test_llm_guard.py"
Cohesion: 0.35
Nodes (10): _generate_bodies(), _guard(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_out_of_scope_chunks_dropped_and_context_capped() (+2 more)

### Community 113 - "desktop/package.json"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 115 - "postgres"
Cohesion: 0.17
Nodes (12): POSTGRES_DB, POSTGRES_PASSWORD_FILE, POSTGRES_USER, interval, retries, test, environment, healthcheck (+4 more)

### Community 116 - "worker"
Cohesion: 0.17
Nodes (12): disable, worker, build, command, env_file, healthcheck, image, read_only (+4 more)

### Community 117 - "test_console.py"
Cohesion: 0.40
Nodes (9): new_totp_secret(), add_staff(), login(), test_lockout_after_five_failures(), test_roles_and_export(), test_staff_actions_need_csrf(), test_staff_needs_password_and_totp(), test_staff_set_up_from_an_emailed_link_not_the_terminal() (+1 more)

### Community 118 - "glitchtip"
Cohesion: 0.18
Nodes (11): ENABLE_ADMIN, ENABLE_OPENAPI, ENABLE_USER_REGISTRATION, SERVER_ROLE, depends_on, env_file, environment, image (+3 more)

### Community 121 - "test_split_recovery.py"
Cohesion: 0.29
Nodes (4): _client(), test_every_k_subset_rebuilds_and_fewer_do_not(), test_split_kit_download_confirm_and_offline_rebuild(), test_split_kit_off_by_default()

### Community 122 - "lib.rs"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 123 - "Incidents.tsx"
Cohesion: 0.31
Nodes (8): Incident, Incidents(), fail(), report(), saveMitigation(), submit(), localNow(), toIso()

### Community 124 - "CapacitorView"
Cohesion: 0.25
Nodes (3): CapacitorApp, .body, CapacitorView

### Community 127 - "web"
Cohesion: 0.22
Nodes (9): web, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 128 - "x-control"
Cohesion: 0.22
Nodes (9): x-control, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 130 - "Release and roll back an install"
Cohesion: 0.25
Nodes (5): Before you release, Never, Release, Release and roll back an install, Roll back

### Community 131 - "services"
Cohesion: 0.25
Nodes (7): image, pull_policy, image, pull_policy, services, kavach, keygen

### Community 132 - "Runbook: control plane (deploy, operate, recover)"
Cohesion: 0.25
Nodes (8): 1. One-time Oracle setup (Harkeswanen tenancy, Pay As You Go), 2. Deploy the control plane, 3. First real company (test mode end to end), 4. Everyday operations, 5. Backups and recovery, Company servers (nightly, ADR 0022), Control plane, Runbook: control plane (deploy, operate, recover)

### Community 133 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 134 - "crash.py"
Cohesion: 0.48
Nodes (4): clean(), init(), scrub(), _walk()

### Community 135 - "services"
Cohesion: 0.29
Nodes (6): services, volumes, caddy-config, caddy-data, glitchtip-uploads, pg-data

### Community 136 - "caddy"
Cohesion: 0.29
Nodes (7): depends_on, env_file, image, ports, restart, volumes, caddy

### Community 138 - "Owner setup guide"
Cohesion: 0.29
Nodes (7): 1. The public install (vaqard.vaquah.in), 2. Before the first paying company, 3. Apps (only when wanted), Control plane accounts (PR 30), Done, Owner setup guide, Resend key for email sign-in codes on kavach/vaqard (asked 6 Dec)

### Community 140 - "default.json"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 141 - "CapacitorView.swift"
Cohesion: 0.47
Nodes (3): Capacitor, SwiftUI, UIKit

### Community 142 - "startTracking"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 143 - "Changelog"
Cohesion: 0.33
Nodes (6): 2026-12-04: v1, 2026-12-05 / 06: finale and first production install, 2026-12-06: commercial release (merged 6 Dec 23:03 IST to 7 Dec 02:22 IST), 2026-12-07: security follow-ups, Changelog, Unreleased (open PRs)

### Community 144 - "Contributing to Vaqard"
Cohesion: 0.33
Nodes (6): Contributing to Vaqard, Docs (owner rule, as in Invaq), Rules that protect customers, Secrets, Style, Workflow

### Community 146 - "Harkeswanen control plane"
Cohesion: 0.33
Nodes (6): Harkeswanen control plane, How the pieces talk, Limits to know, Run it locally, Run the tests, Settings

### Community 147 - "Data map (DPDP Act 2023, DPDP Rules 2025)"
Cohesion: 0.33
Nodes (6): Data map (DPDP Act 2023, DPDP Rules 2025), Inside each company install (one server per company), Leaves the install only when switched on, Rights and duties covered in the product, Roles under the Act, Sub-processors (for the DPA)

### Community 148 - "Future updates (roadmap)"
Cohesion: 0.33
Nodes (6): Control plane follow-ups (after PR 30), Future updates (roadmap), Not planned, Phase 1: product fixes on the same server (done, PRs 21–29), Phase 2: sell and run many companies, Phase 3: larger and regulated customers

### Community 149 - "Vaqard documentation"
Cohesion: 0.33
Nodes (6): History (5 Dec finale), Operations, Product and design, Security and compliance, Start here, Vaqard documentation

### Community 150 - "Standout features for commercial Kavach (6 Dec 2026)"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 151 - "Incident response"
Cohesion: 0.33
Nodes (6): 1. Triage (first hour), 2. Contain, 3. Notify, 4. Recover and learn, Deadlines (India), Incident response

### Community 152 - "fake_gemini"
Cohesion: 0.40
Nodes (3): fake_gemini(), fake_transport(), _vec()

### Community 154 - "cloudinit.py"
Cohesion: 0.60
Nodes (3): app_env(), _env(), render()

### Community 155 - "postgres"
Cohesion: 0.40
Nodes (5): postgres, condition, depends_on, depends_on, depends_on

### Community 156 - "ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo"
Cohesion: 0.40
Nodes (4): ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo, Consequences, Context, Decision

### Community 157 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.40
Nodes (4): ADR-0002: SQLite + FTS5 as the only database, Consequences, Context, Decision

### Community 158 - "ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519"
Cohesion: 0.40
Nodes (4): ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519, Consequences, Context, Decision

### Community 159 - "ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints"
Cohesion: 0.40
Nodes (4): ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints, Consequences, Context, Decision

### Community 160 - "ADR-0005: One install, one server and one master key per company"
Cohesion: 0.40
Nodes (4): ADR-0005: One install, one server and one master key per company, Consequences, Context, Decision

### Community 161 - "ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none"
Cohesion: 0.40
Nodes (4): ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none, Consequences, Context, Decision

### Community 162 - "ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default"
Cohesion: 0.40
Nodes (4): ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default, Consequences, Context, Decision

### Community 163 - "ADR-0008: Company-defined role ladder and permission matrix, no built-in admin"
Cohesion: 0.40
Nodes (4): ADR-0008: Company-defined role ladder and permission matrix, no built-in admin, Consequences, Context, Decision

### Community 164 - "ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM"
Cohesion: 0.40
Nodes (4): ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM, Consequences, Context, Decision

### Community 165 - "ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback"
Cohesion: 0.40
Nodes (4): ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback, Consequences, Context, Decision

### Community 166 - "ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero"
Cohesion: 0.40
Nodes (4): ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero, Consequences, Context, Decision

### Community 167 - "ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer"
Cohesion: 0.40
Nodes (4): ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer, Consequences, Context, Decision

### Community 168 - "ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection"
Cohesion: 0.40
Nodes (4): ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection, Consequences, Context, Decision

### Community 169 - "ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`"
Cohesion: 0.40
Nodes (4): ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`, Consequences, Context, Decision

### Community 170 - "ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)"
Cohesion: 0.40
Nodes (4): ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs), Consequences, Context, Decision

### Community 171 - "0016. Control plane is a separate package"
Cohesion: 0.40
Nodes (4): 0016. Control plane is a separate package, Consequences, Context, Decision

### Community 172 - "0017. Razorpay as the payment gateway"
Cohesion: 0.40
Nodes (4): 0017. Razorpay as the payment gateway, Consequences, Context, Decision

### Community 173 - "0018. PostgreSQL records database with append-only ledgers"
Cohesion: 0.40
Nodes (4): 0018. PostgreSQL records database with append-only ledgers, Consequences, Context, Decision

### Community 174 - "0019. Scale-to-zero with office hours, a wake gate and a cell agent"
Cohesion: 0.40
Nodes (4): 0019. Scale-to-zero with office hours, a wake gate and a cell agent, Consequences, Context, Decision

### Community 175 - "0021. Self-hosted GlitchTip for crash reports"
Cohesion: 0.40
Nodes (4): 0021. Self-hosted GlitchTip for crash reports, Consequences, Context, Decision

### Community 176 - "0022. UPI AutoPay renewals and nightly encrypted backups"
Cohesion: 0.40
Nodes (4): 0022. UPI AutoPay renewals and nightly encrypted backups, AutoPay, Backups, Rejected

### Community 177 - "Change note: role-based access with a per-access audit log"
Cohesion: 0.40
Nodes (4): Change note: role-based access with a per-access audit log, Show it live (about 3 minutes), Tests that prove it, The change we were given

### Community 180 - "gate.js"
Cohesion: 1.00
Nodes (3): poll(), say(), wake()

### Community 181 - "0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90"
Cohesion: 0.50
Nodes (3): 0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90, Consequences, Decision

### Community 182 - "Finale checklist"
Cohesion: 0.67
Nodes (3): Build, Finale checklist, Owner (manual)

## Knowledge Gaps
- **3 isolated node(s):** `vaqard-desktop`, `.isCaptured`, `PackageDescription`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1211 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **33 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_rag.py`, `account_links.py`, `create_app`, `otp.py`, `kavach/main.py`, `otp.py`, `re`, `crypto.py`, `shamir.py`, `test_rag.py`, `json`, `test_insider_alerts.py`, `Vaqard HTTP API (v1)`, `RagSearch`, `test_ops.py`, `test_commercial.py`, `json`, `session_or_code`, `docs/README.md`, `rag.py`, `Architecture`, `test_screen_protect.py`, `test_employee_upload.py`, `Alerts`, `control/auth.py`, `leaktrace.py`, `BreachKit`, `totp.py`, `now_iso`, `test_insider_alerts.py`, `test_leak_tracer.py`, `ocr.py`, `test_two_factor.py`, `test_roles_permissions.py`, `test_breach_kit.py`, `test_split_recovery.py`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `create_app()` (e.g. with `AuditLog` and `LoginRefused`) actually correct?**
  _`create_app()` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `vaqard-desktop`, `.isCaptured`, `PackageDescription` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `react` be split into smaller, more focused modules?**
  _Cohesion score 0.05693693693693694 - nodes in this community are weakly interconnected._
- **Why does `Final-round changes: ready to switch on` connect `create_app` to `create_app`, `docs/README.md`, `otp.py`, `test_screen_protect.py`, `otp.py`, `re`, `crypto.py`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Are the 42 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 42 INFERRED edges - model-reasoned connections that need verification._
- **Should `Request` be split into smaller, more focused modules?**
  _Cohesion score 0.06892655367231638 - nodes in this community are weakly interconnected._