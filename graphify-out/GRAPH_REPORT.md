# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 277 files · ~177,088 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 42 file(s) not represented in the graph (top: (none) 14, .xml 10, .example 3)

## Summary
- 3245 nodes · 8480 edges · 176 communities (140 shown, 36 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 365 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7659fe21`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- vault.py
- plugin.ts
- test_rag.py
- Documents.tsx
- react
- create_app
- PageHeader
- PageHeader
- test_rag.py
- api.ts
- web/package.json
- test_ops.py
- Documents.tsx
- aware
- BrandCard.tsx
- vault.py
- User
- Agent
- test_ops.py
- rag.py
- Proofs.tsx
- proofs.py
- useToast
- Audit.tsx
- AuditLog
- Incidents.tsx
- with
- write_master_secret
- Insights.tsx
- json
- test_email_otp.py
- pytest
- _serve
- Toast.tsx
- RagSearch
- tauri.conf.json
- auth.tsx
- crypto.py
- vault.py
- leaktrace.py
- Settings
- Kavach HTTP API (v1)
- test_leak_tracer.py
- write_master_secret
- with
- audit_export.py
- How it works, in diagrams
- test_roles_permissions.py
- ci.yml
- How it works, in diagrams
- tasks
- react
- _company
- audit
- services
- native.ts
- Search.tsx
- Security note
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- Launch checklist: everything before Kavach goes to a paying company
- keygen
- Architecture
- on
- api
- json
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- now_iso
- ocr.py
- Architecture
- visible_clause
- on
- Master plan
- load_user_or_401
- formatDate
- rag.py
- sales.py
- Layout.tsx
- test_audit_export.py
- test_approvals.py
- Roles
- Vaqard HTTP API (v1)
- GeminiQueryEmbedder
- Change note: role-based access with a per-access audit log
- main.rs
- Package.swift
- cells.py
- pnpm-workspace.yaml
- app/build.gradle
- ProtectedHostViewController
- seed.py
- .application
- desktop/package.json
- mailer.py
- test_approvals.py
- lib.rs
- People
- support.py
- Quota
- totp.py
- utcnow
- fastapi_testclient
- pathlib
- hashlib
- write_master_secret
- Denied
- KavachBridgeViewController
- .__init__
- SceneDelegate
- oracle_per_install.py
- test_cache_keys_are_per_install
- account_links.py
- crypto.py
- Package.swift
- _serve
- app/build.gradle
- capacitor.build.gradle
- android/build.gradle
- capacitor.settings.gradle
- gate.py
- variables.gradle
- test_backups.py
- vaqard-desktop
- test_leak_tracer.py
- esc
- test_email_otp.py
- user_json
- test_approvals.py
- test_employee_upload.py
- pages.ts
- org.py
- useAuth
- test_split_recovery.py
- httpx
- audit_export.py
- take_approval
- test_split_recovery.py
- People
- startTracking
- auth.py
- test_roles_permissions.py
- Native apps and screenshot protection
- default.json
- CapacitorView.swift
- KavachBridgeViewController
- Change note: role-based access with a per-access audit log
- SceneDelegate
- test_screen_protect.py
- Package.swift
- CapApp-SPM/README.md
- vaqard-desktop
- test_agent.py
- io
- ocr.py
- credits.py
- agent.py
- services
- scripts
- _Encryptor
- fake_gemini
- verhoeff_ok
- update.sh

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 196 edges
2. `Database` - 71 edges
3. `utcnow()` - 71 edges
4. `Settings` - 70 edges
5. `useAuth()` - 65 edges
6. `react` - 50 edges
7. `User` - 47 edges
8. `Settings` - 47 edges
9. `write_master_secret()` - 47 edges
10. `aware()` - 44 edges

## Surprising Connections (you probably didn't know these)
- `Decision` --references--> `migrate()`  [INFERRED]
  docs/adr/0003-postgres-records-database.md → control-plane/control/db.py
- `What we changed` --references--> `visible_clause()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- 2-file cycle: `control-plane/control/autopay.py -> control-plane/control/billing.py -> control-plane/control/autopay.py`

## Communities (176 total, 36 thin omitted)

### Community 0 - "vault.py"
Cohesion: 0.21
Nodes (33): icon(), esc(), btn(), contact(), ctaBand(), disclosure(), download(), faq() (+25 more)

### Community 1 - "plugin.ts"
Cohesion: 0.05
Nodes (24): invite_staff(), build(), LazyCloud, main(), app_env(), _env(), render(), load() (+16 more)

### Community 2 - "test_rag.py"
Cohesion: 0.19
Nodes (26): otpauth_uri(), adjust_credits(), audit(), audit_log(), _cell(), _csrf(), customer(), customers() (+18 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.14
Nodes (29): _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_poisoned_document_cannot_steer_the_model(), _client() (+21 more)

### Community 4 - "react"
Cohesion: 0.06
Nodes (52): create_app(), approve(), audit_verify(), can_upload(), change_password(), _check_approvals(), _check_dept(), _check_role() (+44 more)

### Community 5 - "create_app"
Cohesion: 0.08
Nodes (32): NoQueryStrings, my_access(), _audit(), _demo(), test_access_log_drops_query_strings(), test_audit_details_mask_typed_secrets_ids_and_emails(), test_demo_password_never_reaches_the_browser(), test_demo_sign_in_is_off_outside_demo_mode() (+24 more)

### Community 6 - "PageHeader"
Cohesion: 0.19
Nodes (19): load_settings(), _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured() (+11 more)

### Community 7 - "PageHeader"
Cohesion: 0.08
Nodes (39): AccessEntry, AUDIT_ACTIONS, auditOutcome(), AuditPage, SearchResponse, UploadRequest, UploadResult, ACTION_GROUP (+31 more)

### Community 8 - "test_rag.py"
Cohesion: 0.08
Nodes (29): authenticate(), can_open(), issue_token(), load_user(), LoginRefused, User, user_from_token(), visible_clause() (+21 more)

### Community 9 - "api.ts"
Cohesion: 0.10
Nodes (15): authenticated(), cancel(), charged(), current(), describe(), on_event(), renewal_terms(), _set() (+7 more)

### Community 10 - "web/package.json"
Cohesion: 0.07
Nodes (53): PROGRESS_EVENT, tierOf(), Article, ARTICLES, runs(), findAnchor(), focusGuideButton(), Place (+45 more)

### Community 11 - "test_ops.py"
Cohesion: 0.06
Nodes (43): _accept_vaqard_names(), capture(), clean(), ClientError, register(), client_error(), scrub(), start() (+35 more)

### Community 12 - "Documents.tsx"
Cohesion: 0.11
Nodes (29): api, AuditOutcome, KDocument, CopyLinkButton(), copy(), copyText(), DocumentViewer(), download() (+21 more)

### Community 13 - "aware"
Cohesion: 0.13
Nodes (21): accept_invite(), check_code(), create_session(), csrf_ok(), csrf_token(), end_session(), invited(), issue_code() (+13 more)

### Community 14 - "BrandCard.tsx"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_ENV, KAVACH_FEATURES, KAVACH_PUBLIC_URL (+23 more)

### Community 15 - "vault.py"
Cohesion: 0.06
Nodes (40): APPROVABLE, approvalNeeds(), asList(), AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DemoLogin (+32 more)

### Community 16 - "User"
Cohesion: 0.05
Nodes (41): run, CP_TEST_DATABASE_URL, POSTGRES_DB, POSTGRES_PASSWORD, name, runs-on, steps, timeout-minutes (+33 more)

### Community 18 - "test_ops.py"
Cohesion: 0.16
Nodes (3): chunks(), mask(), RagSearch

### Community 19 - "rag.py"
Cohesion: 0.09
Nodes (25): ServerSpec, emails(), close_session(), Fleet, minutes_left(), _open(), open_session(), start() (+17 more)

### Community 20 - "Proofs.tsx"
Cohesion: 0.05
Nodes (44): name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, name (+36 more)

### Community 21 - "proofs.py"
Cohesion: 0.16
Nodes (19): Milestone, Progress, ProgressTask, ProofRun, HealthChecks(), HealthRing(), healthSentence(), MILESTONE_ICON (+11 more)

### Community 22 - "useToast"
Cohesion: 0.09
Nodes (29): Account, ApprovalTicket, Decoy, DeletionRequest, DocTypeDef, Employee, InsiderAlert, SkeletonRows() (+21 more)

### Community 23 - "Audit.tsx"
Cohesion: 0.08
Nodes (32): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, react-dom@^19.3.1 (+24 more)

### Community 24 - "AuditLog"
Cohesion: 0.08
Nodes (55): new_totp_secret(), totp_at(), clean(), init(), scrub(), _walk(), grant(), unb64() (+47 more)

### Community 25 - "Incidents.tsx"
Cohesion: 0.29
Nodes (9): Incident, saveBlob(), Incidents(), fail(), report(), saveMitigation(), submit(), localNow() (+1 more)

### Community 26 - "with"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 27 - "write_master_secret"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 28 - "Insights.tsx"
Cohesion: 0.08
Nodes (25): read_master_secret(), CaptureEventBody, login(), DeleteRequestBody, DemoLoginBody, EmployeeBody, EmployeePatch, LoginBody (+17 more)

### Community 29 - "json"
Cohesion: 0.15
Nodes (8): hash_password(), EraseBody, RejectBody, RequestBody, summary(), _insert_role(), seed_config(), seed_people()

### Community 30 - "test_email_otp.py"
Cohesion: 0.21
Nodes (8): _features(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 31 - "pytest"
Cohesion: 0.09
Nodes (36): audit(), client(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused() (+28 more)

### Community 32 - "_serve"
Cohesion: 0.13
Nodes (17): all_roles(), approval_problems(), can_assign(), effective_approvals(), lockout_problem(), problems(), rank_of(), role_json() (+9 more)

### Community 33 - "Toast.tsx"
Cohesion: 0.10
Nodes (19): GH_TOKEN, REF, jobs, push, name, on, push, workflow_dispatch (+11 more)

### Community 34 - "RagSearch"
Cohesion: 0.22
Nodes (31): company(), after_hours_people(), always_on(), autopay_return(), autopay_switch(), _back(), billing_login(), billing_login_form() (+23 more)

### Community 35 - "tauri.conf.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 36 - "auth.tsx"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 37 - "crypto.py"
Cohesion: 0.11
Nodes (11): done(), _due_after(), housekeeping(), last_done(), _one(), purge(), _remove(), start() (+3 more)

### Community 38 - "vault.py"
Cohesion: 0.10
Nodes (6): Alerts, _env_int(), _iso(), _now(), routes(), Rules

### Community 39 - "leaktrace.py"
Cohesion: 0.14
Nodes (18): _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload(), new_code() (+10 more)

### Community 40 - "Settings"
Cohesion: 0.09
Nodes (19): _default_key_file(), Settings, deliver(), _company(), demo_login(), otp_resend(), email_for(), session_or_code() (+11 more)

### Community 41 - "Kavach HTTP API (v1)"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 42 - "test_leak_tracer.py"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 43 - "write_master_secret"
Cohesion: 0.14
Nodes (13): Architecture, Company, Configuration, Deployment, Development, Features, License, Quick start (+5 more)

### Community 44 - "with"
Cohesion: 0.06
Nodes (36): concurrency, cancel-in-progress, group, DIGEST, IMAGE, env, name, permissions (+28 more)

### Community 45 - "audit_export.py"
Cohesion: 0.09
Nodes (21): build_xlsx(), outcome_of(), _text(), audit_export(), delete_request(), list_documents(), proofs_run(), retype() (+13 more)

### Community 46 - "How it works, in diagrams"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 47 - "test_roles_permissions.py"
Cohesion: 0.11
Nodes (25): vitest@^5.1.2, Shield, SHIELD_TEXT, startNativeCaptureAudit(), useScreenGuard(), ToastProvider(), initNative(), isNativeApp() (+17 more)

### Community 48 - "ci.yml"
Cohesion: 0.17
Nodes (12): POSTGRES_DB, POSTGRES_PASSWORD_FILE, POSTGRES_USER, interval, retries, test, environment, healthcheck (+4 more)

### Community 49 - "How it works, in diagrams"
Cohesion: 0.17
Nodes (12): disable, worker, build, command, env_file, healthcheck, image, read_only (+4 more)

### Community 50 - "tasks"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 51 - "react"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 52 - "_company"
Cohesion: 0.18
Nodes (12): BackupError, decrypt(), derive_key(), _files(), _is_sqlite(), main(), _post(), read_master() (+4 more)

### Community 53 - "audit"
Cohesion: 0.18
Nodes (11): ENABLE_ADMIN, ENABLE_OPENAPI, ENABLE_USER_REGISTRATION, SERVER_ROLE, depends_on, env_file, environment, image (+3 more)

### Community 55 - "native.ts"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 56 - "Search.tsx"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 57 - "Security note"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 58 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.22
Nodes (9): web, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 59 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.22
Nodes (9): x-control, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 60 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 61 - "keygen"
Cohesion: 0.29
Nodes (10): _checksum(), combine(), decode(), _div(), encode(), _mul(), rebuild(), ShareError (+2 more)

### Community 62 - "Architecture"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 63 - "on"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 65 - "json"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 66 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 67 - "with"
Cohesion: 0.12
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 68 - "now_iso"
Cohesion: 0.08
Nodes (33): now_iso(), register(), ask(), close_requests(), employee(), erase(), export(), reject() (+25 more)

### Community 69 - "ocr.py"
Cohesion: 0.29
Nodes (6): services, volumes, caddy-config, caddy-data, glitchtip-uploads, pg-data

### Community 70 - "Architecture"
Cohesion: 0.29
Nodes (7): depends_on, env_file, image, ports, restart, volumes, caddy

### Community 72 - "on"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 73 - "Master plan"
Cohesion: 0.33
Nodes (6): Harkeswanen control plane, How the pieces talk, Limits to know, Run it locally, Run the tests, Settings

### Community 74 - "load_user_or_401"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 75 - "formatDate"
Cohesion: 0.25
Nodes (8): 1. One-time Oracle setup (Harkeswanen tenancy, Pay As You Go), 2. Deploy the control plane, 3. First real company (test mode end to end), 4. Everyday operations, 5. Backups and recovery, Company servers (nightly, ADR 0007), Control plane, Runbook: control plane (deploy, operate, recover)

### Community 76 - "rag.py"
Cohesion: 0.25
Nodes (8): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (vaqard.vaquah.in), ₹0/month, Email sign-in codes, Signed image updates (once `release.yml` has run on main), Two-factor after the first deploy with it, Update

### Community 77 - "sales.py"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 78 - "Layout.tsx"
Cohesion: 0.11
Nodes (20): EVENT_NAME, SITE_JS, CSS_PATH, current(), ESC, JS_PATH, JSON_LD, megaMenu() (+12 more)

### Community 79 - "test_audit_export.py"
Cohesion: 0.40
Nodes (5): postgres, condition, depends_on, depends_on, depends_on

### Community 80 - "test_approvals.py"
Cohesion: 0.32
Nodes (3): Architecture decision records, Owner setup guide: what Harsh needs to create for the control plane, Resend key for email sign-in codes on kavach/vaqard (asked 6 Dec)

### Community 81 - "Roles"
Cohesion: 0.40
Nodes (4): 0001. Control plane is a separate package, Consequences, Context, Decision

### Community 82 - "Vaqard HTTP API (v1)"
Cohesion: 0.40
Nodes (4): 0002. Razorpay as the payment gateway, Consequences, Context, Decision

### Community 83 - "GeminiQueryEmbedder"
Cohesion: 0.40
Nodes (4): 0003. PostgreSQL records database with append-only ledgers, Consequences, Context, Decision

### Community 84 - "Change note: role-based access with a per-access audit log"
Cohesion: 0.40
Nodes (4): 0004. Scale-to-zero with office hours, a wake gate and a cell agent, Consequences, Context, Decision

### Community 85 - "main.rs"
Cohesion: 0.40
Nodes (4): 0006. Self-hosted GlitchTip for crash reports, Consequences, Context, Decision

### Community 86 - "Package.swift"
Cohesion: 0.40
Nodes (5): Architecture, Control plane (6 Dec 2026), Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 87 - "cells.py"
Cohesion: 0.15
Nodes (13): period_end_text(), backup_done(), backup_start(), BackupDone, get_licence(), heartbeat(), Heartbeat, register() (+5 more)

### Community 88 - "pnpm-workspace.yaml"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 89 - "app/build.gradle"
Cohesion: 1.00
Nodes (3): poll(), say(), wake()

### Community 90 - "ProtectedHostViewController"
Cohesion: 0.50
Nodes (3): 0005. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90, Consequences, Decision

### Community 91 - "seed.py"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 92 - ".application"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 93 - "desktop/package.json"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 95 - "test_approvals.py"
Cohesion: 0.12
Nodes (13): _int(), LlmGuard, redact(), Report, sanitize(), sub(), _shingles(), strip_injection() (+5 more)

### Community 99 - "support.py"
Cohesion: 0.23
Nodes (4): mask_ids(), register(), open_ticket(), Ticket

### Community 103 - "totp.py"
Cohesion: 0.15
Nodes (17): check_second_factor(), totp_enable(), totp_start(), totp_verify(), _backup_hash(), code_at(), _keys(), match_step() (+9 more)

### Community 104 - "utcnow"
Cohesion: 0.09
Nodes (34): always_on_off(), always_on_order(), _apply(), apply_paid(), BillingError, change_plan(), Checkout, confirm_payment() (+26 more)

### Community 105 - "fastapi_testclient"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 106 - "pathlib"
Cohesion: 0.13
Nodes (10): recovery_key(), split_recovery_kit(), master_key_id(), font(), main(), save_scan_pdf(), scan_image(), text_pdf() (+2 more)

### Community 107 - "hashlib"
Cohesion: 0.06
Nodes (15): AckBody, DecoyBody, WatchedAuditLog, Event, EventBatch, register(), AuditLog, _entry_hash() (+7 more)

### Community 108 - "write_master_secret"
Cohesion: 0.24
Nodes (14): write_master_secret(), _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app(), _client(), _enrol(), _h(), test_admin_must_enrol_before_anything_else() (+6 more)

### Community 109 - "Denied"
Cohesion: 0.31
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 110 - "KavachBridgeViewController"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 111 - ".__init__"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 112 - "SceneDelegate"
Cohesion: 0.30
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 113 - "oracle_per_install.py"
Cohesion: 0.17
Nodes (12): FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE, cache (+4 more)

### Community 115 - "account_links.py"
Cohesion: 0.08
Nodes (28): ForgotBody, _now(), register(), check(), digest(), forgot(), invite(), issue() (+20 more)

### Community 116 - "crypto.py"
Cohesion: 0.09
Nodes (29): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), decrypt_file() (+21 more)

### Community 117 - "Package.swift"
Cohesion: 0.14
Nodes (25): ApiError, LABEL, HELP_EVENT, KINDS, DataRequest, ExperimentResult, ExperimentVariant, ops (+17 more)

### Community 118 - "_serve"
Cohesion: 0.16
Nodes (13): allow_event(), client_platform(), event_detail(), get_mode(), refusal(), set_mode(), viewing_allowed(), capture_event() (+5 more)

### Community 120 - "capacitor.build.gradle"
Cohesion: 0.38
Nodes (7): client(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 121 - "android/build.gradle"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 122 - "capacitor.settings.gradle"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 123 - "gate.py"
Cohesion: 0.30
Nodes (9): _company(), gate_code(), gate_page(), gate_status(), _gate_user(), gate_verify(), status(), wake() (+1 more)

### Community 124 - "variables.gradle"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 125 - "test_backups.py"
Cohesion: 0.19
Nodes (11): beat(), register_and_beat(), token(), _add(), _data(), _make(), test_damaged_or_foreign_backups_are_refused(), test_ops_alert_when_an_awake_server_misses_its_backup() (+3 more)

### Community 126 - "vaqard-desktop"
Cohesion: 0.40
Nodes (4): 0007. UPI AutoPay renewals and nightly encrypted backups, AutoPay, Backups, Rejected

### Community 128 - "test_leak_tracer.py"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 129 - "esc"
Cohesion: 0.10
Nodes (8): _float(), _int(), _key(), LoadMeter, RagConfig, _snippet(), safe_snippet(), test_snippet_escapes_html()

### Community 130 - "test_email_otp.py"
Cohesion: 0.25
Nodes (12): client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department() (+4 more)

### Community 132 - "test_approvals.py"
Cohesion: 0.35
Nodes (9): client(), last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection() (+1 more)

### Community 133 - "test_employee_upload.py"
Cohesion: 0.38
Nodes (9): ask(), client(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload() (+1 more)

### Community 134 - "pages.ts"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 136 - "useAuth"
Cohesion: 0.05
Nodes (51): AppConfig, AuditVerify, onApiError(), SignIn, tokenStore, User, App(), PAGES (+43 more)

### Community 137 - "test_split_recovery.py"
Cohesion: 0.27
Nodes (4): _client(), test_every_k_subset_rebuilds_and_fewer_do_not(), test_split_kit_download_confirm_and_offline_rebuild(), test_split_kit_off_by_default()

### Community 139 - "audit_export.py"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 140 - "take_approval"
Cohesion: 0.25
Nodes (3): CapacitorApp, .body, CapacitorView

### Community 142 - "People"
Cohesion: 0.33
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 144 - "auth.py"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 145 - "test_roles_permissions.py"
Cohesion: 0.22
Nodes (10): client(), last(), person(), _settings(), test_company_cannot_lock_itself_out(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited() (+2 more)

### Community 146 - "Native apps and screenshot protection"
Cohesion: 0.29
Nodes (6): Build locally, Identity (rename here), Native apps and screenshot protection, Screenshot protection by platform, Server side (`KAVACH_FEATURES=screen_protect`), Test on real devices before a release

### Community 147 - "default.json"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 148 - "CapacitorView.swift"
Cohesion: 0.47
Nodes (3): Capacitor, SwiftUI, UIKit

### Community 150 - "Change note: role-based access with a per-access audit log"
Cohesion: 0.40
Nodes (4): Change note: role-based access with a per-access audit log, Show it live (about 3 minutes), Tests that prove it, The change we were given

### Community 152 - "test_screen_protect.py"
Cohesion: 0.31
Nodes (11): client(), first_doc(), last(), login(), make(), set_mode(), test_apps_mode_refuses_the_browser_with_audit(), test_capture_attempts_are_audited_with_the_document_only_if_visible() (+3 more)

### Community 165 - "test_agent.py"
Cohesion: 0.23
Nodes (7): create_app(), _client(), _licence(), test_active_licence_passes_writes_and_tracks_activity(), test_forged_or_foreign_licences_are_refused(), test_read_only_blocks_uploads_but_not_sign_in(), test_stale_licence_turns_read_only()

### Community 166 - "io"
Cohesion: 0.23
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 167 - "ocr.py"
Cohesion: 0.29
Nodes (8): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available()

### Community 168 - "credits.py"
Cohesion: 0.31
Nodes (6): balance(), chargeable(), debit_session(), expire(), month_start(), used_this_month()

### Community 170 - "services"
Cohesion: 0.25
Nodes (7): image, pull_policy, image, pull_policy, services, kavach, keygen

### Community 171 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 173 - "fake_gemini"
Cohesion: 0.40
Nodes (3): fake_gemini(), fake_transport(), _vec()

### Community 174 - "verhoeff_ok"
Cohesion: 0.67
Nodes (3): aadhaar(), verhoeff_ok(), _aadhaar()

## Knowledge Gaps
- **3 isolated node(s):** `.isCaptured`, `PackageDescription`, `vaqard-desktop`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1127 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **36 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `react` to `test_leak_tracer.py`, `test_email_otp.py`, `Documents.tsx`, `test_approvals.py`, `create_app`, `PageHeader`, `test_employee_upload.py`, `test_rag.py`, `test_split_recovery.py`, `test_ops.py`, `aware`, `test_roles_permissions.py`, `test_ops.py`, `AuditLog`, `test_screen_protect.py`, `Insights.tsx`, `json`, `test_email_otp.py`, `pytest`, `_serve`, `vault.py`, `leaktrace.py`, `Settings`, `ocr.py`, `audit_export.py`, `with`, `now_iso`, `support.py`, `Quota`, `totp.py`, `pathlib`, `hashlib`, `write_master_secret`, `Denied`, `SceneDelegate`, `account_links.py`, `crypto.py`, `_serve`, `capacitor.build.gradle`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `create_app()` (e.g. with `LoginRefused` and `User`) actually correct?**
  _`create_app()` has 8 INFERRED edges - model-reasoned connections that need verification._
- **What connects `.isCaptured`, `PackageDescription`, `vaqard-desktop` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `plugin.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.05126582278481013 - nodes in this community are weakly interconnected._
- **Why does `migrate()` connect `plugin.ts` to `GeminiQueryEmbedder`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 42 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 42 INFERRED edges - model-reasoned connections that need verification._
- **Should `Documents.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.1378048780487805 - nodes in this community are weakly interconnected._