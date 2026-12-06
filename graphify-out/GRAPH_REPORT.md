# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 251 files · ~159,489 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 42 file(s) not represented in the graph (top: (none) 14, .xml 10, .example 3)

## Summary
- 2891 nodes · 7516 edges · 165 communities (133 shown, 32 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 366 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `dc3ff57c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- utcnow
- console.py
- Documents.tsx
- react
- environment
- test_commercial.py
- Layout.tsx
- test_rag.py
- RagSearch
- web/package.json
- breach.py
- Kavach pricing research (4 Dec 2026)
- cells.py
- Database
- vault.py
- User
- Settings
- rag.py
- Settings
- with
- leaktrace.py
- vault.py
- Audit.tsx
- test_autopay.py
- visible_clause
- RagSearch
- test_audit_export.py
- redis
- write_master_secret
- kavach
- pytest
- _serve
- People
- portal.py
- test_access_audit.py
- auth.tsx
- crypto.py
- vault.py
- proofs.py
- services
- Kavach HTTP API (v1)
- test_leak_tracer.py
- write_master_secret
- DocLink.tsx
- test_progress.py
- How it works, in diagrams
- native.ts
- ci.yml
- How it works, in diagrams
- tasks
- react
- _company
- audit
- OracleCloud
- oracle-cloud-init.yaml
- db.py
- Security note
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- Launch checklist: everything before Kavach goes to a paying company
- keygen
- Architecture
- on
- api
- native.ts
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- org.py
- ocr.py
- Architecture
- re
- on
- Master plan
- docker
- pnpm-workspace.yaml
- fitz
- Alerts
- Layout.tsx
- .search
- test_approvals.py
- Roles
- TTLCache
- GeminiQueryEmbedder
- Change note: role-based access with a per-access audit log
- main.rs
- Package.swift
- Kavach HTTP API (v1)
- pnpm-workspace.yaml
- app/build.gradle
- capacitor.build.gradle
- android/build.gradle
- capacitor.settings.gradle
- mobile/package.json
- variables.gradle
- CapApp-SPM.swift
- vaqard-desktop
- alerts.py
- BrandCard.tsx
- test_approvals.py
- LlmGuard
- live_company
- tauri.conf.json
- People
- helpers.py
- test_insider_alerts.py
- write_master_secret
- test_leak_tracer.py
- .__init__
- test_split_recovery.py
- dependencies
- ScreenGuard.ts
- Incidents.tsx
- hashlib
- TTLCache
- _serve
- Standout features for commercial Kavach (6 Dec 2026)
- fake_gemini
- test_local_redis_gets_hashed_key_and_sealed_value
- verhoeff_ok
- gate.py
- Standout features for commercial Kavach (6 Dec 2026)
- sanitize
- 0007. UPI AutoPay renewals and nightly encrypted backups
- test_email_otp.py
- test_screen_protect.py
- test_accounts.py
- ProtectedHostViewController
- test_approvals.py
- test_employee_upload.py
- desktop/package.json
- .application
- DocLink.tsx
- test_console.py
- test_lifecycle.py
- lib.rs
- CapacitorView
- ScreenGuardPlugin
- People
- MainActivity.java
- scripts
- crash.py
- Native apps and screenshot protection
- default.json
- CapacitorView.swift
- KavachBridgeViewController
- Alerts
- SceneDelegate
- RateLimit
- Package.swift
- CapApp-SPM/README.md
- vaqard-desktop

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 169 edges
2. `utcnow()` - 70 edges
3. `Database` - 66 edges
4. `useAuth()` - 58 edges
5. `Settings` - 56 edges
6. `Settings` - 51 edges
7. `react` - 44 edges
8. `aware()` - 43 edges
9. `log_event()` - 42 edges
10. `write_master_secret()` - 41 edges

## Surprising Connections (you probably didn't know these)
- `Decision` --references--> `migrate()`  [INFERRED]
  docs/adr/0003-postgres-records-database.md → control-plane/control/db.py
- `What we changed` --references--> `visible_clause()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `What we changed` --references--> `visible_doc()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- 2-file cycle: `control-plane/control/autopay.py -> control-plane/control/billing.py -> control-plane/control/autopay.py`

## Communities (165 total, 32 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.21
Nodes (29): icon(), esc(), btn(), ctaBand(), disclosure(), download(), faq(), featureCard() (+21 more)

### Community 1 - "utcnow"
Cohesion: 0.06
Nodes (34): check_code(), create_session(), csrf_ok(), csrf_token(), end_session(), issue_code(), new_totp_secret(), otpauth_uri() (+26 more)

### Community 2 - "console.py"
Cohesion: 0.12
Nodes (27): adjust_credits(), audit(), audit_log(), _cell(), _csrf(), customer(), customers(), dashboard() (+19 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.18
Nodes (19): _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_poisoned_document_cannot_steer_the_model(), _client() (+11 more)

### Community 4 - "react"
Cohesion: 0.06
Nodes (45): create_app(), approve(), audit_export(), audit_verify(), _check_approvals(), _check_dept(), _check_role(), client_ip() (+37 more)

### Community 5 - "environment"
Cohesion: 0.08
Nodes (34): my_access(), docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes() (+26 more)

### Community 6 - "test_commercial.py"
Cohesion: 0.19
Nodes (19): load_settings(), _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured() (+11 more)

### Community 7 - "Layout.tsx"
Cohesion: 0.10
Nodes (44): api, ApiError, APPROVABLE, ApprovalTicket, auditOutcome(), Employee, onApiError(), AuthProvider() (+36 more)

### Community 8 - "test_rag.py"
Cohesion: 0.14
Nodes (21): User, visible_clause(), Database, lookup(), _bind_master_key(), _all_passed(), compute(), _count() (+13 more)

### Community 9 - "RagSearch"
Cohesion: 0.08
Nodes (34): cancel(), current(), renewal_terms(), start(), always_on_off(), always_on_order(), _apply(), BillingError (+26 more)

### Community 10 - "web/package.json"
Cohesion: 0.08
Nodes (40): Milestone, Progress, PROGRESS_EVENT, ProgressTask, tierOf(), findAnchor(), Place, place() (+32 more)

### Community 11 - "breach.py"
Cohesion: 0.09
Nodes (20): can_open(), by_rules(), decrypt_file(), generate_master_secret(), _hkdf(), KeyRing, shannon_entropy(), WrappedKey (+12 more)

### Community 12 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (43): KDocument, SearchResponse, UploadRequest, UploadResult, ACTION_GROUP, ScanBadge(), TypeBadge(), CopyLinkButton() (+35 more)

### Community 13 - "cells.py"
Cohesion: 0.20
Nodes (11): backup_done(), backup_start(), BackupDone, get_licence(), heartbeat(), Heartbeat, register(), Register (+3 more)

### Community 14 - "Database"
Cohesion: 0.08
Nodes (26): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+18 more)

### Community 15 - "vault.py"
Cohesion: 0.05
Nodes (43): AccessEntry, Account, AppConfig, asList(), AUDIT_ACTIONS, AuditEntry, AuditPage, Checkpoint (+35 more)

### Community 16 - "User"
Cohesion: 0.05
Nodes (41): run, CP_TEST_DATABASE_URL, POSTGRES_DB, POSTGRES_PASSWORD, name, runs-on, steps, timeout-minutes (+33 more)

### Community 17 - "Settings"
Cohesion: 0.09
Nodes (10): Agent, create_app(), agent(), _client(), _licence(), test_active_licence_passes_writes_and_tracks_activity(), test_forged_or_foreign_licences_are_refused(), test_heartbeat_against_the_control_plane() (+2 more)

### Community 18 - "rag.py"
Cohesion: 0.07
Nodes (9): chunks(), _float(), _int(), _key(), LoadMeter, mask(), RagConfig, RagSearch (+1 more)

### Community 19 - "Settings"
Cohesion: 0.05
Nodes (41): authenticated(), charged(), on_event(), _set(), sync(), apply_paid(), LazyCloud, Cloud (+33 more)

### Community 20 - "with"
Cohesion: 0.05
Nodes (44): name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, name (+36 more)

### Community 21 - "leaktrace.py"
Cohesion: 0.12
Nodes (27): ProofRun, focusGuideButton(), ArticleBody(), GuideDrawer(), close(), ICONS, Line(), GuideButton() (+19 more)

### Community 22 - "vault.py"
Cohesion: 0.15
Nodes (16): by_gemini(), by_ollama(), Classification, classify(), _pick(), _prompt(), encrypt_file(), redact() (+8 more)

### Community 23 - "Audit.tsx"
Cohesion: 0.08
Nodes (32): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, react-dom@^19.3.1 (+24 more)

### Community 24 - "test_autopay.py"
Cohesion: 0.22
Nodes (22): company_id(), pay(), row(), signup(), _approve(), _charged(), _setup(), test_a_charge_renews_exactly_once() (+14 more)

### Community 25 - "visible_clause"
Cohesion: 0.11
Nodes (27): AuditVerify, App(), PAGES, OtpPending, useAuth(), BrandCard(), Fact, useChainCheck() (+19 more)

### Community 26 - "RagSearch"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 27 - "test_audit_export.py"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 28 - "redis"
Cohesion: 0.11
Nodes (18): CaptureEventBody, DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody, OtpResendBody (+10 more)

### Community 29 - "write_master_secret"
Cohesion: 0.09
Nodes (19): effective_approvals(), upgrade(), authenticate(), hash_password(), issue_token(), load_user(), LoginRefused, password_problem() (+11 more)

### Community 30 - "kavach"
Cohesion: 0.12
Nodes (12): _default_key_file(), Settings, device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend() (+4 more)

### Community 31 - "pytest"
Cohesion: 0.27
Nodes (15): alerts(), _client(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once() (+7 more)

### Community 32 - "_serve"
Cohesion: 0.11
Nodes (32): all_roles(), approval_problems(), can_assign(), lockout_problem(), problems(), rank_of(), role_json(), role_row() (+24 more)

### Community 33 - "People"
Cohesion: 0.10
Nodes (19): GH_TOKEN, REF, jobs, push, name, on, push, workflow_dispatch (+11 more)

### Community 34 - "portal.py"
Cohesion: 0.23
Nodes (31): describe(), company(), after_hours_people(), always_on(), autopay_return(), autopay_switch(), _back(), billing_login() (+23 more)

### Community 35 - "test_access_audit.py"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 36 - "auth.tsx"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 37 - "crypto.py"
Cohesion: 0.16
Nodes (10): done(), _due_after(), housekeeping(), last_done(), _one(), purge(), _remove(), start() (+2 more)

### Community 38 - "vault.py"
Cohesion: 0.10
Nodes (8): AckBody, Alerts, DecoyBody, _env_int(), _iso(), _now(), routes(), Rules

### Community 39 - "proofs.py"
Cohesion: 0.14
Nodes (18): _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload(), new_code() (+10 more)

### Community 41 - "Kavach HTTP API (v1)"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 42 - "test_leak_tracer.py"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 43 - "write_master_secret"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 44 - "DocLink.tsx"
Cohesion: 0.27
Nodes (8): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available()

### Community 45 - "test_progress.py"
Cohesion: 0.30
Nodes (11): audit(), client(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused() (+3 more)

### Community 46 - "How it works, in diagrams"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 47 - "native.ts"
Cohesion: 0.12
Nodes (22): Shield, SHIELD_TEXT, startNativeCaptureAudit(), useScreenGuard(), ToastProvider(), initNative(), nativePlatform(), needsServer() (+14 more)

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
Cohesion: 0.10
Nodes (14): main(), BackupError, decrypt(), derive_key(), _Encryptor, _files(), _is_sqlite(), main() (+6 more)

### Community 53 - "audit"
Cohesion: 0.18
Nodes (11): ENABLE_ADMIN, ENABLE_OPENAPI, ENABLE_USER_REGISTRATION, SERVER_ROLE, depends_on, env_file, environment, image (+3 more)

### Community 55 - "oracle-cloud-init.yaml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 56 - "db.py"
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
Cohesion: 0.12
Nodes (19): recovery_key(), split_recovery_kit(), master_key_id(), _checksum(), combine(), decode(), _div(), encode() (+11 more)

### Community 62 - "Architecture"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 63 - "on"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 65 - "native.ts"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 66 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 67 - "with"
Cohesion: 0.12
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 68 - "org.py"
Cohesion: 0.09
Nodes (19): can_upload(), list_documents(), me(), retype(), search(), upload(), vault_proof(), visible_doc() (+11 more)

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

### Community 74 - "docker"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 75 - "pnpm-workspace.yaml"
Cohesion: 0.25
Nodes (8): 1. One-time Oracle setup (Harkeswanen tenancy, Pay As You Go), 2. Deploy the control plane, 3. First real company (test mode end to end), 4. Everyday operations, 5. Backups and recovery, Company servers (nightly, ADR 0007), Control plane, Runbook: control plane (deploy, operate, recover)

### Community 76 - "fitz"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes, Update

### Community 77 - "Alerts"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 78 - "Layout.tsx"
Cohesion: 0.11
Nodes (21): SITE_JS, CSS_PATH, current(), JS_PATH, JSON_LD, megaMenu(), NAV, renderPage() (+13 more)

### Community 79 - ".search"
Cohesion: 0.40
Nodes (5): postgres, condition, depends_on, depends_on, depends_on

### Community 80 - "test_approvals.py"
Cohesion: 0.32
Nodes (3): Architecture decision records, Owner setup guide: what Harsh needs to create for the control plane, Resend key for email sign-in codes on kavach/vaqard (asked 6 Dec)

### Community 81 - "Roles"
Cohesion: 0.40
Nodes (4): 0001. Control plane is a separate package, Consequences, Context, Decision

### Community 82 - "TTLCache"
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

### Community 87 - "Kavach HTTP API (v1)"
Cohesion: 0.10
Nodes (20): delete_request(), proofs_run(), view(), Approval rules and tickets, Audit (admin), Auth, Config, Documents (+12 more)

### Community 88 - "pnpm-workspace.yaml"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 89 - "app/build.gradle"
Cohesion: 1.00
Nodes (3): poll(), say(), wake()

### Community 90 - "capacitor.build.gradle"
Cohesion: 0.50
Nodes (3): 0005. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90, Consequences, Decision

### Community 91 - "android/build.gradle"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 92 - "capacitor.settings.gradle"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 93 - "mobile/package.json"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 95 - "CapApp-SPM.swift"
Cohesion: 0.16
Nodes (9): _int(), LlmGuard, Report, _shingles(), strip_injection(), _transport(), _guard(), test_injection_text_in_documents_is_cut() (+1 more)

### Community 99 - "BrandCard.tsx"
Cohesion: 0.15
Nodes (16): aadhaar(), verhoeff_ok(), _aadhaar(), fake_gemini(), fake_transport(), _h(), _owners(), _payslips() (+8 more)

### Community 102 - "test_approvals.py"
Cohesion: 0.15
Nodes (12): b64(), unb64(), beat(), token(), _add(), _data(), _make(), test_damaged_or_foreign_backups_are_refused() (+4 more)

### Community 103 - "LlmGuard"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 104 - "live_company"
Cohesion: 0.24
Nodes (18): grant(), live_company(), mon(), _asleep(), _state(), test_after_hours_wake_needs_a_listed_person_and_credits(), test_balance_alerts_once_per_threshold(), test_busy_uploads_finish_before_sleep() (+10 more)

### Community 105 - "tauri.conf.json"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 106 - "People"
Cohesion: 0.26
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 107 - "helpers.py"
Cohesion: 0.18
Nodes (11): can_change(), describe(), in_hours(), next_open(), _t(), validate(), _window(), register_and_beat() (+3 more)

### Community 108 - "test_insider_alerts.py"
Cohesion: 0.20
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 109 - "write_master_secret"
Cohesion: 0.16
Nodes (13): read_master_secret(), write_master_secret(), test_setup_code_guards_a_public_fresh_install(), client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health() (+5 more)

### Community 110 - "test_leak_tracer.py"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 111 - ".__init__"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 112 - "test_split_recovery.py"
Cohesion: 0.35
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 113 - "dependencies"
Cohesion: 0.16
Nodes (17): Article, ARTICLES, runs(), FAQ, Feature, featureBySlug(), FEATURES, PRICING (+9 more)

### Community 115 - "Incidents.tsx"
Cohesion: 0.36
Nodes (7): Incidents(), fail(), report(), saveMitigation(), submit(), localNow(), toIso()

### Community 116 - "hashlib"
Cohesion: 0.09
Nodes (7): WatchedAuditLog, AuditLog, _entry_hash(), build_xlsx(), outcome_of(), _text(), load_samples()

### Community 117 - "TTLCache"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 118 - "_serve"
Cohesion: 0.15
Nodes (14): allow_event(), client_platform(), event_detail(), get_mode(), refusal(), set_mode(), viewing_allowed(), capture_event() (+6 more)

### Community 120 - "fake_gemini"
Cohesion: 0.38
Nodes (7): client(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 121 - "test_local_redis_gets_hashed_key_and_sealed_value"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 122 - "verhoeff_ok"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 123 - "gate.py"
Cohesion: 0.35
Nodes (9): _company(), gate_code(), gate_page(), gate_status(), _gate_user(), gate_verify(), status(), wake() (+1 more)

### Community 124 - "Standout features for commercial Kavach (6 Dec 2026)"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 125 - "sanitize"
Cohesion: 0.40
Nodes (3): sanitize(), sub(), test_pii_is_masked_and_masking_is_stable()

### Community 126 - "0007. UPI AutoPay renewals and nightly encrypted backups"
Cohesion: 0.40
Nodes (4): 0007. UPI AutoPay renewals and nightly encrypted backups, AutoPay, Backups, Rejected

### Community 128 - "test_email_otp.py"
Cohesion: 0.19
Nodes (8): _features(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 129 - "test_screen_protect.py"
Cohesion: 0.31
Nodes (11): client(), first_doc(), last(), login(), make(), set_mode(), test_apps_mode_refuses_the_browser_with_audit(), test_capture_attempts_are_audited_with_the_document_only_if_visible() (+3 more)

### Community 130 - "test_accounts.py"
Cohesion: 0.27
Nodes (11): client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department() (+3 more)

### Community 132 - "test_approvals.py"
Cohesion: 0.35
Nodes (9): client(), last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection() (+1 more)

### Community 133 - "test_employee_upload.py"
Cohesion: 0.38
Nodes (9): ask(), client(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload() (+1 more)

### Community 134 - "desktop/package.json"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 136 - "DocLink.tsx"
Cohesion: 0.30
Nodes (9): AuditOutcome, DocLink(), State, docIdFromHash(), docLink(), navigate(), parseHash(), ROUTES (+1 more)

### Community 137 - "test_console.py"
Cohesion: 0.38
Nodes (8): totp_at(), add_staff(), login(), test_lockout_after_five_failures(), test_roles_and_export(), test_staff_actions_need_csrf(), test_staff_needs_password_and_totp(), test_totp_code_cannot_be_reused()

### Community 138 - "test_lifecycle.py"
Cohesion: 0.33
Nodes (8): verify(), set_period_end(), run(), test_owner_can_delete_now(), test_reminders_once_each_and_the_full_path_to_deletion(), test_renewing_a_paused_vault_restores_it(), test_stage_timeline(), test_support_hold_pauses_the_lifecycle()

### Community 139 - "lib.rs"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 140 - "CapacitorView"
Cohesion: 0.25
Nodes (3): CapacitorApp, .body, CapacitorView

### Community 142 - "People"
Cohesion: 0.33
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 144 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 145 - "crash.py"
Cohesion: 0.48
Nodes (4): clean(), init(), scrub(), _walk()

### Community 146 - "Native apps and screenshot protection"
Cohesion: 0.29
Nodes (6): Build locally, Identity (rename here), Native apps and screenshot protection, Screenshot protection by platform, Server side (`KAVACH_FEATURES=screen_protect`), Test on real devices before a release

### Community 147 - "default.json"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 148 - "CapacitorView.swift"
Cohesion: 0.47
Nodes (3): Capacitor, SwiftUI, UIKit

### Community 150 - "Alerts"
Cohesion: 0.70
Nodes (5): Alerts(), ack(), fail(), mark(), unmark()

## Knowledge Gaps
- **3 isolated node(s):** `vaqard-desktop`, `.isCaptured`, `PackageDescription`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1022 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **32 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `migrate()` connect `utcnow` to `GeminiQueryEmbedder`, `Settings`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `create_app()` (e.g. with `AuditLog` and `LoginRefused`) actually correct?**
  _`create_app()` has 9 INFERRED edges - model-reasoned connections that need verification._
- **What connects `vaqard-desktop`, `.isCaptured`, `PackageDescription` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `utcnow` be split into smaller, more focused modules?**
  _Cohesion score 0.05997778600518327 - nodes in this community are weakly interconnected._
- **Why does `Decision` connect `GeminiQueryEmbedder` to `utcnow`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Are the 40 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 40 INFERRED edges - model-reasoned connections that need verification._
- **Should `console.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11753246753246753 - nodes in this community are weakly interconnected._