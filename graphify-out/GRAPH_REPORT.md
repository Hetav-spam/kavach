# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 303 files · ~187,613 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 42 file(s) not represented in the graph (top: (none) 14, .xml 10, .example 3)

## Summary
- 3393 nodes · 8678 edges · 192 communities (162 shown, 30 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 371 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `32149ae9`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- useToast
- test_ops.py
- Request
- Documents.tsx
- now_iso
- with
- test_commercial.py
- Progress.tsx
- test_proofs.py
- test_access_audit.py
- create_app
- Upload.tsx
- otp.py
- autopay.py
- web/package.json
- api.ts
- native.ts
- agent.py
- register
- utcnow
- shamir.py
- _client
- react
- main.py
- docs/README.md
- environment
- analyze
- crypto.py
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
- test_insider_alerts.py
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
- test_access_audit.py
- test_email_otp.py
- ProtectedHostViewController
- api
- redis
- User
- ocr.py
- test_approvals.py
- test_breach_kit.py
- _client
- desktop/package.json
- .application
- steps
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
- test_split_recovery.py
- oracle-cloud-init.yaml
- Launch checklist: everything before Kavach goes to a paying company
- Changelog
- services
- keygen
- api
- errors.py
- Data map (DPDP Act 2023, DPDP Rules 2025)
- Data map (DPDP Act 2023, DPDP Rules 2025)
- billing.py
- Standout features for commercial Kavach (6 Dec 2026)
- fitz
- sales.py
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
- Incident response
- ARCHITECTURE.md
- credits.py
- PRICING.md
- account_links.py
- on
- .__init__
- Settings
- Master plan
- docker
- build.rs
- main.rs
- Package.swift
- CapApp-SPM/README.md
- pnpm-workspace.yaml
- kavach/mailer.py
- capacitor.build.gradle
- android/build.gradle
- capacitor.settings.gradle
- test_audit_export.py
- variables.gradle
- CapApp-SPM.swift
- vaqard-desktop
- ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo
- update_user
- Quota
- ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519
- ADR-0005: One install, one server and one master key per company
- ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default
- ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback
- update.sh
- adr/README.md
- vaqard-desktop
- Owner setup guide
- io
- ocr.py
- gate.py
- Quota
- services
- Architecture
- Future updates (roadmap)
- sanitize
- ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519
- update.sh
- ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints
- ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none
- ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default
- ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM
- ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback
- ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero
- ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer
- ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection
- ADR-0008: Company-defined role ladder and permission matrix, no built-in admin
- ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)
- Back up and restore an install
- Master key: Recovery Kit, split shares and wrong-key starts
- 0016. Control plane is a separate package
- 0017. Razorpay as the payment gateway
- 0018. PostgreSQL records database with append-only ledgers
- 0019. Scale-to-zero with office hours, a wake gate and a cell agent

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 196 edges
2. `Database` - 71 edges
3. `utcnow()` - 71 edges
4. `Settings` - 70 edges
5. `useAuth()` - 65 edges
6. `react` - 50 edges
7. `Settings` - 47 edges
8. `User` - 47 edges
9. `write_master_secret()` - 47 edges
10. `now_iso()` - 44 edges

## Surprising Connections (you probably didn't know these)
- `Request flows` --references--> `audit_log()`  [INFERRED]
  docs/ARCHITECTURE.md → control-plane/control/console.py
- `Decision` --references--> `audit_log()`  [INFERRED]
  docs/adr/0004-append-only-hash-chained-audit-log.md → control-plane/control/console.py
- `Data model (SQLite, one file)` --references--> `employees()`  [INFERRED]
  docs/ARCHITECTURE.md → apps/api/kavach/main.py
- `Data model (SQLite, one file)` --references--> `doc_types()`  [INFERRED]
  docs/ARCHITECTURE.md → apps/api/kavach/vault.py
- `Data model (SQLite, one file)` --references--> `audit_log()`  [INFERRED]
  docs/ARCHITECTURE.md → control-plane/control/console.py

## Import Cycles
- 2-file cycle: `control-plane/control/autopay.py -> control-plane/control/billing.py -> control-plane/control/autopay.py`

## Communities (192 total, 30 thin omitted)

### Community 0 - "useToast"
Cohesion: 0.22
Nodes (32): icon(), esc(), btn(), contact(), ctaBand(), disclosure(), download(), faq() (+24 more)

### Community 1 - "test_ops.py"
Cohesion: 0.05
Nodes (19): build(), LazyCloud, main(), load(), _cell(), _append_only_sql(), aware(), connect() (+11 more)

### Community 2 - "Request"
Cohesion: 0.23
Nodes (22): adjust_credits(), audit(), audit_log(), _csrf(), customer(), customers(), dashboard(), enrol() (+14 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.16
Nodes (15): aadhaar(), verhoeff_ok(), _aadhaar(), fake_gemini(), fake_transport(), _h(), _owners(), _payslips() (+7 more)

### Community 4 - "now_iso"
Cohesion: 0.05
Nodes (62): password_problem(), create_app(), approve(), audit_verify(), can_upload(), change_password(), _check_approvals(), _check_dept() (+54 more)

### Community 5 - "with"
Cohesion: 0.08
Nodes (32): NoQueryStrings, my_access(), _audit(), _demo(), test_access_log_drops_query_strings(), test_audit_details_mask_typed_secrets_ids_and_emails(), test_demo_password_never_reaches_the_browser(), test_demo_sign_in_is_off_outside_demo_mode() (+24 more)

### Community 6 - "test_commercial.py"
Cohesion: 0.19
Nodes (19): load_settings(), _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured() (+11 more)

### Community 7 - "Progress.tsx"
Cohesion: 0.10
Nodes (30): AuditVerify, Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, BrandCard(), Fact (+22 more)

### Community 8 - "test_proofs.py"
Cohesion: 0.17
Nodes (20): Database, lookup(), _bind_master_key(), open_request_count(), _all_passed(), compute(), _count(), _first() (+12 more)

### Community 9 - "test_access_audit.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 10 - "create_app"
Cohesion: 0.07
Nodes (47): tierOf(), Article, ARTICLES, runs(), findAnchor(), focusGuideButton(), Place, place() (+39 more)

### Community 11 - "Upload.tsx"
Cohesion: 0.16
Nodes (23): _accept_vaqard_names(), audit(), client(), _exp(), login(), outbox(), reports(), set_email() (+15 more)

### Community 12 - "otp.py"
Cohesion: 0.10
Nodes (32): KDocument, ACTION_GROUP, ScanBadge(), TypeBadge(), CopyLinkButton(), copy(), copyText(), DocumentViewer() (+24 more)

### Community 13 - "autopay.py"
Cohesion: 0.11
Nodes (13): authenticated(), cancel(), charged(), current(), describe(), on_event(), renewal_terms(), _set() (+5 more)

### Community 14 - "web/package.json"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_ENV, KAVACH_FEATURES, KAVACH_PUBLIC_URL (+23 more)

### Community 15 - "api.ts"
Cohesion: 0.05
Nodes (51): Account, AppConfig, APPROVABLE, approvalNeeds(), asList(), AuditEntry, Checkpoint, Classification (+43 more)

### Community 16 - "native.ts"
Cohesion: 0.05
Nodes (41): run, CP_TEST_DATABASE_URL, POSTGRES_DB, POSTGRES_PASSWORD, name, runs-on, steps, timeout-minutes (+33 more)

### Community 17 - "agent.py"
Cohesion: 0.07
Nodes (12): Agent, _b64d(), create_app(), verify_licence(), agent(), _client(), _licence(), test_active_licence_passes_writes_and_tracks_activity() (+4 more)

### Community 18 - "register"
Cohesion: 0.15
Nodes (4): chunks(), _key(), mask(), RagSearch

### Community 19 - "utcnow"
Cohesion: 0.09
Nodes (25): apply_paid(), confirm_payment(), _invoice(), add_months(), company(), emails(), fy(), log_event() (+17 more)

### Community 20 - "shamir.py"
Cohesion: 0.05
Nodes (44): name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, name (+36 more)

### Community 21 - "_client"
Cohesion: 0.18
Nodes (20): _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_poisoned_document_cannot_steer_the_model(), _client() (+12 more)

### Community 22 - "react"
Cohesion: 0.06
Nodes (51): AccessEntry, ApprovalTicket, AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, Decoy, InsiderAlert (+43 more)

### Community 23 - "main.py"
Cohesion: 0.06
Nodes (42): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, react-dom@^19.3.1 (+34 more)

### Community 24 - "docs/README.md"
Cohesion: 0.06
Nodes (74): accept_invite(), check_code(), create_session(), csrf_ok(), csrf_token(), end_session(), invite_staff(), invited() (+66 more)

### Community 25 - "environment"
Cohesion: 0.31
Nodes (8): Incident, Incidents(), fail(), report(), saveMitigation(), submit(), localNow(), toIso()

### Community 26 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 27 - "crypto.py"
Cohesion: 0.08
Nodes (24): 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting, 3.3 Payments and app stores, 3.4 Other fixed costs (per month, ex-GST) (+16 more)

### Community 28 - "test_rag.py"
Cohesion: 0.08
Nodes (25): read_master_secret(), CaptureEventBody, login(), DeleteRequestBody, DemoLoginBody, EmployeeBody, EmployeePatch, LoginBody (+17 more)

### Community 29 - "Vaqard HTTP API (v1)"
Cohesion: 0.22
Nodes (8): Approval rules and tickets, Auth, Config, Employees, People (`people.manage`), Roles and permissions (company-defined ladder), Search, Vaqard HTTP API (v1)

### Community 30 - "json"
Cohesion: 0.11
Nodes (20): all_roles(), approval_problems(), can_assign(), effective_approvals(), lockout_problem(), problems(), rank_of(), role_json() (+12 more)

### Community 31 - "test_insider_alerts.py"
Cohesion: 0.22
Nodes (17): alerts(), _client(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once() (+9 more)

### Community 32 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.09
Nodes (32): now_iso(), audit_export(), delete_request(), proofs_run(), upload(), ApprovalBody, Denied, mount() (+24 more)

### Community 33 - "Vaqard HTTP API (v1)"
Cohesion: 0.10
Nodes (19): GH_TOKEN, REF, jobs, push, name, on, push, workflow_dispatch (+11 more)

### Community 34 - "mobile/package.json"
Cohesion: 0.20
Nodes (33): after_hours_people(), always_on(), autopay_return(), autopay_switch(), _back(), billing_login(), billing_login_form(), billing_logout() (+25 more)

### Community 35 - "BreachKit"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 36 - "write_master_secret"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 37 - "RagSearch"
Cohesion: 0.12
Nodes (11): done(), _due_after(), housekeeping(), last_done(), _one(), purge(), _remove(), start() (+3 more)

### Community 38 - "test_commercial.py"
Cohesion: 0.10
Nodes (8): AckBody, Alerts, DecoyBody, _env_int(), _iso(), _now(), routes(), Rules

### Community 39 - "tauri.conf.json"
Cohesion: 0.14
Nodes (18): _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload(), new_code() (+10 more)

### Community 40 - "test_insider_alerts.py"
Cohesion: 0.16
Nodes (16): _company(), demo_login(), otp_resend(), email_for(), session_or_code(), test_email(), device_trusted(), _digest() (+8 more)

### Community 41 - "sitePages"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 42 - "session_or_code"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 43 - "package.json"
Cohesion: 0.08
Nodes (23): Architecture, Class diagram, Company, Configuration, Data model (ER), Deployment, Development, Features (+15 more)

### Community 44 - "test_screen_protect.py"
Cohesion: 0.06
Nodes (36): concurrency, cancel-in-progress, group, DIGEST, IMAGE, env, name, permissions (+28 more)

### Community 45 - "proofs.py"
Cohesion: 0.08
Nodes (15): WatchedAuditLog, AuditLog, build_xlsx(), outcome_of(), _text(), decrypt_file(), _hkdf(), KeyRing (+7 more)

### Community 46 - "docs/README.md"
Cohesion: 0.15
Nodes (9): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief), Other checks (+1 more)

### Community 47 - "rag.py"
Cohesion: 0.09
Nodes (29): ForgotPassword(), Shield, SHIELD_TEXT, startNativeCaptureAudit(), useScreenGuard(), ToastProvider(), initNative(), isNativeApp() (+21 more)

### Community 48 - "test_leak_tracer.py"
Cohesion: 0.17
Nodes (12): POSTGRES_DB, POSTGRES_PASSWORD_FILE, POSTGRES_USER, interval, retries, test, environment, healthcheck (+4 more)

### Community 49 - "compilerOptions"
Cohesion: 0.17
Nodes (12): disable, worker, build, command, env_file, healthcheck, image, read_only (+4 more)

### Community 50 - "caddy"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 51 - "test_two_factor.py"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 52 - "backup.py"
Cohesion: 0.07
Nodes (25): main(), BackupError, decrypt(), derive_key(), _Encryptor, _files(), _is_sqlite(), main() (+17 more)

### Community 53 - "access.py"
Cohesion: 0.18
Nodes (11): ENABLE_ADMIN, ENABLE_OPENAPI, ENABLE_USER_REGISTRATION, SERVER_ROLE, depends_on, env_file, environment, image (+3 more)

### Community 55 - "Native apps and screenshot protection"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 56 - "Release and roll back an install"
Cohesion: 0.25
Nodes (5): Before you release, Never, Release, Release and roll back an install, Roll back

### Community 57 - "test_accounts.py"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 58 - "updates"
Cohesion: 0.22
Nodes (9): web, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 59 - "README.md"
Cohesion: 0.22
Nodes (9): x-control, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 60 - "account_links.py"
Cohesion: 0.25
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 61 - "shamir.py"
Cohesion: 0.29
Nodes (10): _checksum(), combine(), decode(), _div(), encode(), _mul(), rebuild(), ShareError (+2 more)

### Community 62 - "io"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 63 - "test_access_audit.py"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 65 - "ProtectedHostViewController"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 66 - "api"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 67 - "redis"
Cohesion: 0.13
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 68 - "User"
Cohesion: 0.08
Nodes (19): authenticate(), can_open(), issue_token(), load_user(), LoginRefused, User, user_from_token(), visible_clause() (+11 more)

### Community 69 - "ocr.py"
Cohesion: 0.29
Nodes (6): services, volumes, caddy-config, caddy-data, glitchtip-uploads, pg-data

### Community 70 - "test_approvals.py"
Cohesion: 0.29
Nodes (7): depends_on, env_file, image, ports, restart, volumes, caddy

### Community 72 - "_client"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 73 - "desktop/package.json"
Cohesion: 0.33
Nodes (6): Harkeswanen control plane, How the pieces talk, Limits to know, Run it locally, Run the tests, Settings

### Community 74 - ".application"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 75 - "steps"
Cohesion: 0.25
Nodes (8): 1. One-time Oracle setup (Harkeswanen tenancy, Pay As You Go), 2. Deploy the control plane, 3. First real company (test mode end to end), 4. Everyday operations, 5. Backups and recovery, Company servers (nightly, ADR 0022), Control plane, Runbook: control plane (deploy, operate, recover)

### Community 76 - "scripts"
Cohesion: 0.25
Nodes (8): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (vaqard.vaquah.in), ₹0/month, Email sign-in codes, Signed image updates (once `release.yml` has run on main), Two-factor after the first deploy with it, Update

### Community 77 - "test_cache_keys_are_per_install"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 78 - "test_audit_export.py"
Cohesion: 0.15
Nodes (14): EVENT_NAME, SITE_JS, CSS_PATH, current(), ESC, JS_PATH, JSON_LD, megaMenu() (+6 more)

### Community 79 - "test_employee_upload.py"
Cohesion: 0.40
Nodes (5): postgres, condition, depends_on, depends_on, depends_on

### Community 80 - "adr/README.md"
Cohesion: 0.06
Nodes (25): ADR-0002: SQLite + FTS5 as the only database, Consequences, Context, Decision, ADR-0005: One install, one server and one master key per company, Consequences, Context, Decision (+17 more)

### Community 81 - "llm_guard.py"
Cohesion: 0.11
Nodes (19): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), generate_master_secret() (+11 more)

### Community 82 - "fleet.py"
Cohesion: 0.14
Nodes (11): ServerSpec, close_session(), Fleet, minutes_left(), _open(), open_session(), start(), stop() (+3 more)

### Community 83 - "register"
Cohesion: 0.19
Nodes (15): register(), check(), digest(), forgot(), invite(), issue(), live(), mail_reset() (+7 more)

### Community 84 - "experiments.py"
Cohesion: 0.17
Nodes (8): ExpEvent, register(), list_results(), record(), results(), two_proportion_p(), client_ip(), test_significance_maths()

### Community 85 - "api"
Cohesion: 0.20
Nodes (11): api, Employee, UploadRequest, UploadResult, requestState(), UploadRequests(), STEPS, Upload() (+3 more)

### Community 86 - "crash.py"
Cohesion: 0.48
Nodes (4): clean(), init(), scrub(), _walk()

### Community 87 - "test_roles_permissions.py"
Cohesion: 0.23
Nodes (10): backup_done(), backup_start(), BackupDone, get_licence(), heartbeat(), Heartbeat, register(), Register (+2 more)

### Community 88 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 89 - "json"
Cohesion: 1.00
Nodes (3): poll(), say(), wake()

### Community 90 - "Contributing to Vaqard"
Cohesion: 0.33
Nodes (6): Contributing to Vaqard, Docs (owner rule, as in Invaq), Rules that protect customers, Secrets, Style, Workflow

### Community 91 - "test_split_recovery.py"
Cohesion: 0.40
Nodes (5): Decisions, Decisions, Master plan, Status board, Timeline

### Community 92 - "oracle-cloud-init.yaml"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 93 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 94 - "Changelog"
Cohesion: 0.33
Nodes (6): 2026-12-04: v1, 2026-12-05 / 06: finale and first production install, 2026-12-06: commercial release (merged 6 Dec 23:03 IST to 7 Dec 02:22 IST), 2026-12-07: security follow-ups, Changelog, Unreleased (open PRs)

### Community 95 - "services"
Cohesion: 0.16
Nodes (9): _int(), LlmGuard, Report, _shingles(), strip_injection(), _transport(), _guard(), test_injection_text_in_documents_is_cut() (+1 more)

### Community 99 - "errors.py"
Cohesion: 0.16
Nodes (10): capture(), clean(), ClientError, register(), client_error(), scrub(), start(), _walk() (+2 more)

### Community 102 - "Data map (DPDP Act 2023, DPDP Rules 2025)"
Cohesion: 0.33
Nodes (6): Data map (DPDP Act 2023, DPDP Rules 2025), Inside each company install (one server per company), Leaves the install only when switched on, Rights and duties covered in the product, Roles under the Act, Sub-processors (for the DPA)

### Community 103 - "Data map (DPDP Act 2023, DPDP Rules 2025)"
Cohesion: 0.13
Nodes (25): check_second_factor(), throttle(), totp_enable(), totp_start(), _backup_hash(), code_at(), _keys(), match_step() (+17 more)

### Community 104 - "billing.py"
Cohesion: 0.09
Nodes (33): always_on_off(), always_on_order(), _apply(), BillingError, change_plan(), Checkout, credits_order(), mark_failed() (+25 more)

### Community 105 - "Standout features for commercial Kavach (6 Dec 2026)"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 106 - "fitz"
Cohesion: 0.25
Nodes (4): font(), save_scan_pdf(), scan_image(), text_pdf()

### Community 107 - "sales.py"
Cohesion: 0.11
Nodes (7): Event, EventBatch, register(), Lead, _line(), register(), contact()

### Community 108 - "test_email_otp.py"
Cohesion: 0.21
Nodes (8): _features(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 109 - "Vaqard documentation"
Cohesion: 0.33
Nodes (6): History (5 Dec finale), Operations, Product and design, Security and compliance, Start here, Vaqard documentation

### Community 110 - "PRICING.md"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 111 - "KavachBridgeViewController"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 112 - "Changelog"
Cohesion: 0.35
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 113 - "ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo"
Cohesion: 0.24
Nodes (8): FAQ, Feature, featureBySlug(), FEATURES, SITE, cache, IconName, ICONS

### Community 115 - "dsr.py"
Cohesion: 0.16
Nodes (11): EraseBody, register(), ask(), close_requests(), employee(), erase(), export(), reject() (+3 more)

### Community 116 - "crypto.py"
Cohesion: 0.08
Nodes (13): _entry_hash(), encrypt_file(), sniff_mime(), Ctx, register_all(), main(), load_samples(), _safe_name() (+5 more)

### Community 117 - "ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM"
Cohesion: 0.10
Nodes (30): LABEL, HELP_EVENT, KINDS, DataRequest, ExperimentResult, ExperimentVariant, ops, SalesLead (+22 more)

### Community 118 - "ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero"
Cohesion: 0.12
Nodes (17): allow_event(), client_platform(), event_detail(), get_mode(), refusal(), set_mode(), viewing_allowed(), capture_event() (+9 more)

### Community 120 - "site.test.ts"
Cohesion: 0.19
Nodes (9): PRICING, rupees(), fileFor(), notFoundPage(), robotsTxt(), sitemapXml(), checkPage(), pages (+1 more)

### Community 121 - "ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 122 - "ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 123 - "Incident response"
Cohesion: 0.33
Nodes (6): 1. Triage (first hour), 2. Contain, 3. Notify, 4. Recover and learn, Deadlines (India), Incident response

### Community 124 - "ARCHITECTURE.md"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 125 - "credits.py"
Cohesion: 0.31
Nodes (6): balance(), chargeable(), debit_session(), expire(), month_start(), used_this_month()

### Community 126 - "PRICING.md"
Cohesion: 0.18
Nodes (4): How the numbers are built, Pricing (current proposal), margin(), min_fee()

### Community 127 - "account_links.py"
Cohesion: 0.31
Nodes (4): ForgotBody, _now(), SetPasswordBody, TokenBody

### Community 128 - "on"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 129 - ".__init__"
Cohesion: 0.19
Nodes (4): _float(), _int(), LoadMeter, RagConfig

### Community 130 - "Settings"
Cohesion: 0.08
Nodes (30): _default_key_file(), Settings, write_master_secret(), client(), client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change() (+22 more)

### Community 132 - "docker"
Cohesion: 0.47
Nodes (8): last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection(), up()

### Community 133 - "build.rs"
Cohesion: 0.51
Nodes (8): ask(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload(), upload()

### Community 134 - "main.rs"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 136 - "CapApp-SPM/README.md"
Cohesion: 0.08
Nodes (35): ApiError, App(), PAGES, OtpPending, useAuth(), MyDataCard(), saveBlob(), HelpDialog() (+27 more)

### Community 137 - "pnpm-workspace.yaml"
Cohesion: 0.27
Nodes (4): _client(), test_every_k_subset_rebuilds_and_fewer_do_not(), test_split_kit_download_confirm_and_offline_rebuild(), test_split_kit_off_by_default()

### Community 139 - "capacitor.build.gradle"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 140 - "android/build.gradle"
Cohesion: 0.25
Nodes (3): CapacitorApp, .body, CapacitorView

### Community 142 - "test_audit_export.py"
Cohesion: 0.54
Nodes (6): export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 143 - "variables.gradle"
Cohesion: 0.16
Nodes (7): MainActivity, Build locally, Identity (rename here), Native apps and screenshot protection, Screenshot protection by platform, Server side (`KAVACH_FEATURES=screen_protect`), Test on real devices before a release

### Community 144 - "CapApp-SPM.swift"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 145 - "vaqard-desktop"
Cohesion: 0.22
Nodes (10): client(), last(), person(), _settings(), test_company_cannot_lock_itself_out(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited() (+2 more)

### Community 146 - "ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo"
Cohesion: 0.40
Nodes (4): ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo, Consequences, Context, Decision

### Community 147 - "update_user"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 148 - "Quota"
Cohesion: 0.47
Nodes (3): Capacitor, SwiftUI, UIKit

### Community 150 - "ADR-0005: One install, one server and one master key per company"
Cohesion: 0.40
Nodes (4): Change note: role-based access with a per-access audit log, Show it live (about 3 minutes), Tests that prove it, The change we were given

### Community 152 - "ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback"
Cohesion: 0.31
Nodes (11): client(), first_doc(), last(), login(), make(), set_mode(), test_apps_mode_refuses_the_browser_with_audit(), test_capture_attempts_are_audited_with_the_document_only_if_visible() (+3 more)

### Community 165 - "Owner setup guide"
Cohesion: 0.29
Nodes (7): 1. The public install (vaqard.vaquah.in), 2. Before the first paying company, 3. Apps (only when wanted), Control plane accounts (PR 30), Done, Owner setup guide, Resend key for email sign-in codes on kavach/vaqard (asked 6 Dec)

### Community 166 - "io"
Cohesion: 0.26
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 167 - "ocr.py"
Cohesion: 0.32
Nodes (8): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available()

### Community 168 - "gate.py"
Cohesion: 0.15
Nodes (17): _company(), gate_code(), gate_page(), gate_status(), _gate_user(), gate_verify(), status(), wake() (+9 more)

### Community 170 - "services"
Cohesion: 0.25
Nodes (7): image, pull_policy, image, pull_policy, services, kavach, keygen

### Community 171 - "Architecture"
Cohesion: 0.33
Nodes (6): Architecture, Control plane (6 Dec 2026), Module map (`apps/api/kavach`), Module map (apps/api/kavach), One install, Request flows

### Community 172 - "Future updates (roadmap)"
Cohesion: 0.33
Nodes (6): Control plane follow-ups (after PR 30), Future updates (roadmap), Not planned, Phase 1: product fixes on the same server (done, PRs 21–29), Phase 2: sell and run many companies, Phase 3: larger and regulated customers

### Community 173 - "sanitize"
Cohesion: 0.40
Nodes (3): sanitize(), sub(), test_pii_is_masked_and_masking_is_stable()

### Community 174 - "ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519"
Cohesion: 0.40
Nodes (4): ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519, Consequences, Context, Decision

### Community 176 - "ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints"
Cohesion: 0.40
Nodes (4): ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints, Consequences, Context, Decision

### Community 177 - "ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none"
Cohesion: 0.40
Nodes (4): ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none, Consequences, Context, Decision

### Community 178 - "ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default"
Cohesion: 0.40
Nodes (4): ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default, Consequences, Context, Decision

### Community 179 - "ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM"
Cohesion: 0.40
Nodes (4): ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM, Consequences, Context, Decision

### Community 180 - "ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback"
Cohesion: 0.40
Nodes (4): ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback, Consequences, Context, Decision

### Community 181 - "ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero"
Cohesion: 0.40
Nodes (4): ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero, Consequences, Context, Decision

### Community 182 - "ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer"
Cohesion: 0.40
Nodes (4): ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer, Consequences, Context, Decision

### Community 183 - "ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection"
Cohesion: 0.40
Nodes (4): ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection, Consequences, Context, Decision

### Community 184 - "ADR-0008: Company-defined role ladder and permission matrix, no built-in admin"
Cohesion: 0.40
Nodes (4): ADR-0008: Company-defined role ladder and permission matrix, no built-in admin, Consequences, Context, Decision

### Community 185 - "ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)"
Cohesion: 0.40
Nodes (4): ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs), Consequences, Context, Decision

### Community 186 - "Back up and restore an install"
Cohesion: 0.40
Nodes (5): Back up and restore an install, Data backup (manual), Key, Restore drill, Restore (same or new server)

### Community 187 - "Master key: Recovery Kit, split shares and wrong-key starts"
Cohesion: 0.40
Nodes (5): At setup (company owner), Master key: Recovery Kit, split shares and wrong-key starts, Restore the key on a new server, Suspected key exposure, "This vault was created with a different master key"

### Community 188 - "0016. Control plane is a separate package"
Cohesion: 0.40
Nodes (4): 0016. Control plane is a separate package, Consequences, Context, Decision

### Community 189 - "0017. Razorpay as the payment gateway"
Cohesion: 0.40
Nodes (4): 0017. Razorpay as the payment gateway, Consequences, Context, Decision

### Community 190 - "0018. PostgreSQL records database with append-only ledgers"
Cohesion: 0.40
Nodes (4): 0018. PostgreSQL records database with append-only ledgers, Consequences, Context, Decision

### Community 191 - "0019. Scale-to-zero with office hours, a wake gate and a cell agent"
Cohesion: 0.40
Nodes (4): 0019. Scale-to-zero with office hours, a wake gate and a cell agent, Consequences, Context, Decision

## Knowledge Gaps
- **3 isolated node(s):** `.isCaptured`, `PackageDescription`, `vaqard-desktop`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1214 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **30 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `now_iso` to `on`, `Settings`, `Documents.tsx`, `docker`, `with`, `test_commercial.py`, `build.rs`, `test_proofs.py`, `test_access_audit.py`, `pnpm-workspace.yaml`, `Upload.tsx`, `test_audit_export.py`, `vaqard-desktop`, `register`, `_client`, `docs/README.md`, `ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback`, `test_rag.py`, `json`, `test_insider_alerts.py`, `ADR-0002: SQLite + FTS5 as the only database`, `test_commercial.py`, `tauri.conf.json`, `test_insider_alerts.py`, `ocr.py`, `Quota`, `proofs.py`, `redis`, `User`, `llm_guard.py`, `register`, `Data map (DPDP Act 2023, DPDP Rules 2025)`, `test_email_otp.py`, `Changelog`, `dsr.py`, `crypto.py`, `ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero`?**
  _High betweenness centrality (0.090) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `create_app()` (e.g. with `LoginRefused` and `User`) actually correct?**
  _`create_app()` has 8 INFERRED edges - model-reasoned connections that need verification._
- **What connects `.isCaptured`, `PackageDescription`, `vaqard-desktop` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_ops.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05405405405405406 - nodes in this community are weakly interconnected._
- **Why does `Final-round changes: ready to switch on` connect `with` to `User`, `now_iso`, `test_insider_alerts.py`, `docs/README.md`, `llm_guard.py`, `crypto.py`, `ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 42 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 42 INFERRED edges - model-reasoned connections that need verification._
- **Should `now_iso` be split into smaller, more focused modules?**
  _Cohesion score 0.04972972972972973 - nodes in this community are weakly interconnected._