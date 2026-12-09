# Graph Report - vaqard  (2026-12-08)

## Corpus Check
- 323 files · ~216,177 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 46 file(s) not represented in the graph (top: (none) 14, .xml 10, .example 4)

## Summary
- 3722 nodes · 9258 edges · 209 communities (180 shown, 29 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 388 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `cdf0e4da`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- hmac
- useAuth
- web.py
- backups.py
- billing.py
- fleet.py
- Database
- Layout.tsx
- crypto.py
- create_app
- Settings
- Settings
- App.tsx
- adr/README.md
- Kavach pricing research (4 Dec 2026)
- shamir.py
- agent.py
- mount
- api.ts
- Documents.tsx
- portal.py
- web/package.json
- backup.py
- live_company
- test
- vaqard/config.py
- Part 2. Account and KYC
- react
- test_commercial.py
- console.py
- with
- account_links.py
- pages.ts
- native.ts
- docs/README.md
- test_screen_protect.py
- test_rag.py
- utcnow
- Alerts
- test_proofs.py
- react
- layout.ts
- analyze
- vaqard/main.py
- environment
- now_iso
- otp.py
- credits.py
- llm_guard.py
- hmac
- test_ops.py
- oracle_per_install.py
- README.md
- leaktrace.py
- RagSearch
- mobile/package.json
- A. Today
- clamav
- deploy
- write_master_secret
- BreachKit
- site.test.ts
- backup
- tauri.conf.json
- Back up and restore an install
- steps
- test_insider_alerts.py
- classify.py
- lifecycle.py
- package.json
- test_leak_tracer.py
- compilerOptions
- caddy
- layout.ts
- Native apps and screenshot protection
- test_console.py
- io
- re
- OracleCloud
- updates
- test_screen_protect.py
- test_access_audit.py
- test_accounts.py
- pytest
- test_roles_permissions.py
- test_two_factor.py
- .__init__
- ProtectedHostViewController
- redis
- vaqard
- Roles
- desktop/package.json
- authenticate
- postgres
- worker
- steps
- scripts
- test_breach_kit.py
- ocr.py
- Incidents.tsx
- glitchtip
- conftest.py
- audit
- test_employee_upload.py
- test_cache_keys_are_per_install
- scripts
- lib.rs
- 2026-12-07 04:00 IST: audit after PRs 21–35
- Demo runbook (finale, 5 Dec 2026)
- Deploy the public install (vaqard.vaquah.in), ₹0/month
- How it works, in diagrams
- tasks
- CapacitorView
- audit_export.py
- Release and roll back an install
- ScreenGuardPlugin
- People
- Changelog
- web
- x-control
- FakeRazorpayAPI
- Launch checklist: everything before Kavach goes to a paying company
- Runbook: control plane (deploy, operate, recover)
- with
- test_audit_export.py
- services
- oracle-cloud-init.yaml
- Data map (DPDP Act 2023, DPDP Rules 2025)
- Future updates (roadmap)
- Owner setup guide
- apps.yml
- steps
- desktop
- on
- Contributing to Vaqard
- services
- caddy
- Harkeswanen control plane
- services
- keygen
- Vaqard documentation
- Standout features for commercial Kavach (6 Dec 2026)
- Kavach vs Invaq: production gap review (4 Dec 2026)
- api
- test_split_recovery.py
- GeminiQueryEmbedder
- default.json
- CapacitorView.swift
- startTracking
- ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo
- ADR-0002: SQLite + FTS5 as the only database
- ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519
- ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints
- sitePages
- ADR-0008: Company-defined role ladder and permission matrix, no built-in admin
- Incident response
- ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback
- _Encryptor
- ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)
- 0017. Razorpay as the payment gateway
- 0018. PostgreSQL records database with append-only ledgers
- 0019. Scale-to-zero with office hours, a wake gate and a cell agent
- ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none
- Change note: role-based access with a per-access audit log
- Master plan
- with
- fake_gemini
- VaqardBridgeViewController
- postgres
- ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default
- Onboarding plan: test company now, paying companies provisioned on sign-up
- ios
- on
- SceneDelegate
- gate.js
- Finale checklist
- Staging install
- android
- docker
- web
- pnpm-workspace.yaml
- Working on this repo
- OWASP Top 10 (2021) review
- concurrency
- Package.swift
- CapApp-SPM/README.md
- 10-glitchtip.sh
- restore-drill.sh
- update.sh
- vaqard-desktop
- ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero
- ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer
- 0016. Control plane is a separate package
- Master key: Recovery Kit, split shares and wrong-key starts
- ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`
- verhoeff_ok

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 206 edges
2. `Database` - 73 edges
3. `Settings` - 72 edges
4. `utcnow()` - 72 edges
5. `useAuth()` - 65 edges
6. `Settings` - 51 edges
7. `react` - 50 edges
8. `write_master_secret()` - 47 edges
9. `User` - 46 edges
10. `now_iso()` - 45 edges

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

## Communities (209 total, 29 thin omitted)

### Community 0 - "hmac"
Cohesion: 0.18
Nodes (27): csrf_ok(), csrf_token(), company_id(), pay(), row(), signup(), _approve(), _charged() (+19 more)

### Community 1 - "useAuth"
Cohesion: 0.07
Nodes (36): AppConfig, AuditVerify, onApiError(), SignIn, tokenStore, User, AuthProvider(), AuthState (+28 more)

### Community 2 - "web.py"
Cohesion: 0.09
Nodes (24): backup_done(), backup_start(), BackupDone, get_licence(), heartbeat(), Heartbeat, register(), Register (+16 more)

### Community 3 - "backups.py"
Cohesion: 0.12
Nodes (11): done(), _due_after(), housekeeping(), last_done(), _one(), purge(), _remove(), start() (+3 more)

### Community 4 - "billing.py"
Cohesion: 0.06
Nodes (48): authenticated(), cancel(), charged(), current(), on_event(), renewal_terms(), _set(), start() (+40 more)

### Community 5 - "fleet.py"
Cohesion: 0.12
Nodes (16): ServerSpec, balance(), chargeable(), debit_session(), expire(), month_start(), used_this_month(), close_session() (+8 more)

### Community 6 - "Database"
Cohesion: 0.12
Nodes (23): load_user(), User, user_from_token(), Database, lookup(), _bind_master_key(), Denied, _all_passed() (+15 more)

### Community 7 - "Layout.tsx"
Cohesion: 0.06
Nodes (68): Milestone, Progress, ProgressTask, ProofRun, tierOf(), RoleBadge(), findAnchor(), focusGuideButton() (+60 more)

### Community 8 - "crypto.py"
Cohesion: 0.07
Nodes (25): check(), main(), test_other_master_cannot_unwrap(), test_wrap_roundtrip_and_binding(), WatchedAuditLog, AuditLog, _entry_hash(), decrypt_file() (+17 more)

### Community 9 - "create_app"
Cohesion: 0.05
Nodes (60): authenticate(), issue_token(), LoginRefused, create_app(), approve(), audit_verify(), can_upload(), change_password() (+52 more)

### Community 10 - "Settings"
Cohesion: 0.06
Nodes (24): client(), client(), test_setup_code_guards_a_public_fresh_install(), client(), client(), client(), outbox(), _settings() (+16 more)

### Community 11 - "Settings"
Cohesion: 0.08
Nodes (18): build(), LazyCloud, app_env(), _env(), render(), load(), Settings, clean() (+10 more)

### Community 12 - "App.tsx"
Cohesion: 0.11
Nodes (22): App(), PAGES, HelpDialog(), Layout(), useNav(), ShieldIcon(), startErrorReports(), onError() (+14 more)

### Community 13 - "adr/README.md"
Cohesion: 0.05
Nodes (36): ADR-0005: One install, one server and one master key per company, Consequences, Context, Decision, Log, ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM, Consequences, Context (+28 more)

### Community 14 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.08
Nodes (25): 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting, 3.3 Payments and app stores, 3.4 Other fixed costs (per month, ex-GST) (+17 more)

### Community 15 - "shamir.py"
Cohesion: 0.08
Nodes (32): main(), key_id(), main(), test_bad_shares_are_caught(), key_id_in(), KitError, seal(), _stretch() (+24 more)

### Community 16 - "agent.py"
Cohesion: 0.07
Nodes (12): Agent, _b64d(), create_app(), verify_licence(), agent(), _client(), _licence(), test_active_licence_passes_writes_and_tracks_activity() (+4 more)

### Community 17 - "mount"
Cohesion: 0.09
Nodes (34): all_roles(), approval_problems(), can_assign(), effective_approvals(), lockout_problem(), problems(), rank_of(), role_json() (+26 more)

### Community 18 - "api.ts"
Cohesion: 0.05
Nodes (41): AccessEntry, Account, ApprovalTicket, AUDIT_ACTIONS, AuditEntry, AuditOutcome, AuditPage, Checkpoint (+33 more)

### Community 19 - "Documents.tsx"
Cohesion: 0.09
Nodes (33): asList(), KDocument, qs(), ScanBadge(), TypeBadge(), CopyLinkButton(), copy(), copyText() (+25 more)

### Community 20 - "portal.py"
Cohesion: 0.20
Nodes (32): describe(), company(), after_hours_people(), always_on(), autopay_return(), autopay_switch(), _back(), billing_login() (+24 more)

### Community 21 - "web/package.json"
Cohesion: 0.08
Nodes (31): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, react-dom@^19.3.1 (+23 more)

### Community 22 - "backup.py"
Cohesion: 0.10
Nodes (24): test_upgrade_keeps_what_older_roles_could_do(), BackupError, checkpoints(), decrypt(), derive_key(), _files(), _is_sqlite(), main() (+16 more)

### Community 23 - "live_company"
Cohesion: 0.17
Nodes (25): grant(), live_company(), mon(), set_period_end(), _asleep(), _state(), test_after_hours_wake_needs_a_listed_person_and_credits(), test_balance_alerts_once_per_threshold() (+17 more)

### Community 24 - "test"
Cohesion: 0.05
Nodes (41): run, CP_TEST_DATABASE_URL, POSTGRES_DB, POSTGRES_PASSWORD, name, runs-on, steps, timeout-minutes (+33 more)

### Community 25 - "vaqard/config.py"
Cohesion: 0.04
Nodes (32): test_mask_ids(), ForgotBody, SetPasswordBody, TokenBody, AckBody, DecoyBody, Event, EventBatch (+24 more)

### Community 26 - "Part 2. Account and KYC"
Cohesion: 0.05
Nodes (40): 10. Create the demo reviewer account (only if Razorpay insists on a login), 11. Upload the papers, 12. Video KYC, 13. Submit and wait, 14. Make the test keys, 15. Put the test keys in the checkout server, 16. Turn on Subscriptions (for UPI AutoPay renewals), 17. Add the webhook (test mode) (+32 more)

### Community 27 - "react"
Cohesion: 0.08
Nodes (53): api, ApiError, APPROVABLE, auditOutcome(), Employee, UploadRequest, ACTION_GROUP, ActionBadge() (+45 more)

### Community 28 - "test_commercial.py"
Cohesion: 0.09
Nodes (29): _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured(), test_every_type_is_watermarked_on_view_and_download_even_with_the_flag_off() (+21 more)

### Community 29 - "console.py"
Cohesion: 0.19
Nodes (27): leads(), adjust_credits(), audit(), audit_log(), _cell(), _csrf(), customer(), customers() (+19 more)

### Community 30 - "with"
Cohesion: 0.06
Nodes (36): concurrency, cancel-in-progress, group, DIGEST, IMAGE, env, name, permissions (+28 more)

### Community 31 - "account_links.py"
Cohesion: 0.09
Nodes (21): _now(), register(), check(), digest(), forgot(), invite(), issue(), live() (+13 more)

### Community 32 - "pages.ts"
Cohesion: 0.21
Nodes (23): esc(), btn(), contact(), ctaBand(), download(), faq(), featureCard(), featurePage() (+15 more)

### Community 33 - "native.ts"
Cohesion: 0.11
Nodes (24): Shield, SHIELD_TEXT, startNativeCaptureAudit(), useScreenGuard(), ToastProvider(), initNative(), isNativeApp(), nativePlatform() (+16 more)

### Community 34 - "docs/README.md"
Cohesion: 0.15
Nodes (6): vaqard-deploy.sh script, Chat log, Log, Master prompt (owner's brief), Log, Monorepo layout

### Community 35 - "test_screen_protect.py"
Cohesion: 0.14
Nodes (15): test_codes_are_unambiguous_and_unique(), test_capture_events_are_rate_limited(), test_platform_comes_from_the_origin_a_browser_cannot_send(), allow_event(), client_platform(), event_detail(), get_mode(), refusal() (+7 more)

### Community 36 - "test_rag.py"
Cohesion: 0.14
Nodes (29): _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_poisoned_document_cannot_steer_the_model(), _client() (+21 more)

### Community 37 - "utcnow"
Cohesion: 0.09
Nodes (20): accept_invite(), check_code(), create_session(), end_session(), invite_staff(), invited(), issue_code(), new_totp_secret() (+12 more)

### Community 38 - "Alerts"
Cohesion: 0.10
Nodes (6): Alerts, _env_int(), _iso(), _now(), routes(), Rules

### Community 39 - "test_proofs.py"
Cohesion: 0.08
Nodes (32): _audit(), _demo(), test_access_log_drops_query_strings(), test_audit_details_mask_typed_secrets_ids_and_emails(), test_demo_password_never_reaches_the_browser(), test_demo_sign_in_is_off_outside_demo_mode(), test_validation_errors_do_not_echo_what_was_sent(), docs() (+24 more)

### Community 40 - "react"
Cohesion: 0.15
Nodes (23): post(), HELP_EVENT, KINDS, DataRequest, ExperimentResult, ExperimentVariant, ops, SalesLead (+15 more)

### Community 41 - "layout.ts"
Cohesion: 0.12
Nodes (12): vite@^8.4.1, migrateStorage(), EVENT_NAME, SITE_JS, CSS_PATH, JS_PATH, SitePage, robotsTxt() (+4 more)

### Community 42 - "analyze"
Cohesion: 0.06
Nodes (31): if, name, runs-on, steps, strategy, timeout-minutes, jobs, analyze (+23 more)

### Community 43 - "vaqard/main.py"
Cohesion: 0.08
Nodes (24): CaptureEventBody, DeleteRequestBody, DemoLoginBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody (+16 more)

### Community 44 - "environment"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, OLLAMA_API_KEY, OLLAMA_MODEL, OLLAMA_URL, VAQARD_AI_PROVIDER, VAQARD_EMAIL_OTP (+23 more)

### Community 45 - "now_iso"
Cohesion: 0.16
Nodes (11): EraseBody, register(), ask(), close_requests(), employee(), erase(), export(), reject() (+3 more)

### Community 46 - "otp.py"
Cohesion: 0.13
Nodes (18): _company(), otp_resend(), email_for(), session_or_code(), test_email(), device_trusted(), _digest(), _mail_code() (+10 more)

### Community 47 - "credits.py"
Cohesion: 0.22
Nodes (9): can_change(), describe(), in_hours(), next_open(), _t(), validate(), _window(), test_change_lock() (+1 more)

### Community 48 - "llm_guard.py"
Cohesion: 0.15
Nodes (10): _guard(), test_out_of_scope_chunks_dropped_and_context_capped(), test_pii_is_masked_and_masking_is_stable(), _int(), LlmGuard, Report, sanitize(), sub() (+2 more)

### Community 49 - "hmac"
Cohesion: 0.10
Nodes (22): check_second_factor(), throttle(), totp_enable(), totp_start(), _backup_hash(), issue_challenge(), _keys(), match_step() (+14 more)

### Community 50 - "test_ops.py"
Cohesion: 0.07
Nodes (41): audit(), client(), _exp(), login(), outbox(), reports(), set_email(), _settings() (+33 more)

### Community 51 - "oracle_per_install.py"
Cohesion: 0.10
Nodes (13): How the numbers are built, Log, Pricing (current proposal), business(), customer(), fixed(), margin(), margin() (+5 more)

### Community 52 - "README.md"
Cohesion: 0.08
Nodes (24): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Log, Security note, What is encrypted, What is not protected yet (honest gaps) (+16 more)

### Community 53 - "leaktrace.py"
Cohesion: 0.14
Nodes (18): _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload(), normalise() (+10 more)

### Community 54 - "RagSearch"
Cohesion: 0.15
Nodes (3): _key(), mask(), RagSearch

### Community 55 - "mobile/package.json"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 56 - "A. Today"
Cohesion: 0.08
Nodes (24): A1. Make the repo private, A2. Move CI to your own runner (the CI_MODE switch), A3. Move the SSH key out of Downloads and make a shortcut, A4. Redeploy vaqard.vaquah.in (turns the site from Kavach into Vaqard), A4b. Turn on auto-deploy (every merge to main goes live by itself), A5. First admin sign-in: Recovery Kit, A6. Remove the demo accounts and turn on two-factor, A7. Email sign-in codes (Resend key) (+16 more)

### Community 57 - "clamav"
Cohesion: 0.09
Nodes (22): condition, environment, healthcheck, image, restart, security_opt, volumes, clamav (+14 more)

### Community 58 - "deploy"
Cohesion: 0.09
Nodes (22): concurrency, cancel-in-progress, group, env, if, runs-on, steps, timeout-minutes (+14 more)

### Community 59 - "write_master_secret"
Cohesion: 0.36
Nodes (5): _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app(), test_html_pages_get_a_strict_content_security_policy(), write_master_secret()

### Community 60 - "BreachKit"
Cohesion: 0.13
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 61 - "site.test.ts"
Cohesion: 0.15
Nodes (24): Article, ARTICLES, runs(), buyHref(), CHECKOUT, FAQ, Feature, featureBySlug() (+16 more)

### Community 62 - "backup"
Cohesion: 0.10
Nodes (20): build, command, environment, image, profiles, read_only, restart, security_opt (+12 more)

### Community 63 - "tauri.conf.json"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 64 - "Back up and restore an install"
Cohesion: 0.29
Nodes (7): Back up and restore an install, Data backup (manual), Key, Log, Nightly off-server backup (standalone install), Restore drill, Restore (same or new server)

### Community 65 - "steps"
Cohesion: 0.10
Nodes (19): GH_TOKEN, REF, jobs, push, name, on, push, workflow_dispatch (+11 more)

### Community 66 - "test_insider_alerts.py"
Cohesion: 0.29
Nodes (15): alerts(), _client(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once() (+7 more)

### Community 67 - "classify.py"
Cohesion: 0.25
Nodes (12): test_injection_text_in_documents_is_cut(), test_provider_switch(), test_rules_pick_best_and_tie_defers(), by_gemini(), by_ollama(), by_rules(), Classification, classify() (+4 more)

### Community 68 - "lifecycle.py"
Cohesion: 0.11
Nodes (17): period_end_text(), subscription(), aware(), banner(), issue(), daily_summary(), day_number(), _delete() (+9 more)

### Community 69 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 70 - "test_leak_tracer.py"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 71 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 72 - "caddy"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, VAQARD_DOMAIN, VAQARD_TRUST_PROXY (+8 more)

### Community 73 - "layout.ts"
Cohesion: 0.18
Nodes (13): cache, icon(), ICONS, current(), ESC, JSON_LD, megaMenu(), NAV (+5 more)

### Community 74 - "Native apps and screenshot protection"
Cohesion: 0.15
Nodes (8): MainActivity, Build locally, Identity (rename here), Log, Native apps and screenshot protection, Screenshot protection by platform, Server side (`VAQARD_FEATURES=screen_protect`), Test on real devices before a release

### Community 75 - "test_console.py"
Cohesion: 0.28
Nodes (12): totp_at(), add_staff(), login(), test_lockout_after_five_failures(), test_roles_and_export(), test_staff_actions_need_csrf(), test_staff_needs_password_and_totp(), test_staff_set_up_from_an_emailed_link_not_the_terminal() (+4 more)

### Community 76 - "io"
Cohesion: 0.14
Nodes (12): font(), main(), save_scan_pdf(), scan_image(), text_pdf(), apply(), stamp_text(), watermark_docx() (+4 more)

### Community 77 - "re"
Cohesion: 0.06
Nodes (30): test_fts_query_is_safe(), test_snippet_escapes_html(), can_open(), visible_clause(), audit_export(), delete_request(), list_documents(), proofs_run() (+22 more)

### Community 79 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 80 - "test_screen_protect.py"
Cohesion: 0.31
Nodes (11): client(), first_doc(), last(), login(), make(), set_mode(), test_apps_mode_refuses_the_browser_with_audit(), test_capture_attempts_are_audited_with_the_document_only_if_visible() (+3 more)

### Community 81 - "test_access_audit.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 82 - "test_accounts.py"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department(), test_lockout_after_five_failures_and_admin_reset_unlocks() (+2 more)

### Community 83 - "pytest"
Cohesion: 0.47
Nodes (8): last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection(), up()

### Community 84 - "test_roles_permissions.py"
Cohesion: 0.23
Nodes (9): client(), last(), person(), _settings(), test_company_cannot_lock_itself_out(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited() (+1 more)

### Community 85 - "test_two_factor.py"
Cohesion: 0.40
Nodes (11): _client(), _enrol(), _h(), test_admin_must_enrol_before_anything_else(), test_another_admin_resets_a_lost_phone(), test_employees_are_not_forced_and_can_opt_in(), test_off_switch_keeps_the_old_flow(), test_rfc6238_reference_vector() (+3 more)

### Community 86 - ".__init__"
Cohesion: 0.19
Nodes (4): _float(), _int(), LoadMeter, RagConfig

### Community 88 - "redis"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 89 - "vaqard"
Cohesion: 0.15
Nodes (13): redis, condition, vaqard, depends_on, extra_hosts, image, networks, ports (+5 more)

### Community 90 - "Roles"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 91 - "desktop/package.json"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 93 - "postgres"
Cohesion: 0.17
Nodes (12): POSTGRES_DB, POSTGRES_PASSWORD_FILE, POSTGRES_USER, interval, retries, test, environment, healthcheck (+4 more)

### Community 94 - "worker"
Cohesion: 0.17
Nodes (12): disable, worker, build, command, env_file, healthcheck, image, read_only (+4 more)

### Community 95 - "steps"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, TURBO_TELEMETRY_DISABLED, VAQARD_OLLAMA_DISABLED, env, if (+4 more)

### Community 96 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 97 - "test_breach_kit.py"
Cohesion: 0.35
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 98 - "ocr.py"
Cohesion: 0.44
Nodes (6): _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf()

### Community 99 - "Incidents.tsx"
Cohesion: 0.36
Nodes (7): Incidents(), fail(), report(), saveMitigation(), submit(), localNow(), toIso()

### Community 100 - "glitchtip"
Cohesion: 0.18
Nodes (11): ENABLE_ADMIN, ENABLE_OPENAPI, ENABLE_USER_REGISTRATION, SERVER_ROLE, depends_on, env_file, environment, image (+3 more)

### Community 101 - "conftest.py"
Cohesion: 0.08
Nodes (5): main(), Payment, client(), FakeCloud, Outbox

### Community 102 - "audit"
Cohesion: 0.20
Nodes (10): name, permissions, runs-on, timeout-minutes, jobs, audit, name, permissions (+2 more)

### Community 103 - "test_employee_upload.py"
Cohesion: 0.51
Nodes (8): ask(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload(), upload()

### Community 105 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 106 - "lib.rs"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 107 - "2026-12-07 04:00 IST: audit after PRs 21–35"
Cohesion: 0.20
Nodes (10): 2026-12-07 04:00 IST: audit after PRs 21–35, 2026-12-07 04:45 IST: re-check after PRs 33–38, Built and verified, Gaps closed since the last audit, Log, Owner steps before the first paying company, Production readiness audit, Security and operations gaps left (not features) (+2 more)

### Community 108 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.20
Nodes (9): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `VAQARD_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, Log (+1 more)

### Community 109 - "Deploy the public install (vaqard.vaquah.in), ₹0/month"
Cohesion: 0.20
Nodes (10): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Auto-deploy on every merge (`.github/workflows/deploy.yml`), Deploy the public install (vaqard.vaquah.in), ₹0/month, Email sign-in codes, Log, Signed image updates (once `release.yml` has run on main) (+2 more)

### Community 110 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 111 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 112 - "CapacitorView"
Cohesion: 0.25
Nodes (3): CapacitorApp, .body, CapacitorView

### Community 113 - "audit_export.py"
Cohesion: 0.28
Nodes (3): build_xlsx(), outcome_of(), _text()

### Community 114 - "Release and roll back an install"
Cohesion: 0.22
Nodes (6): Before you release, Log, Never, Release, Release and roll back an install, Roll back

### Community 116 - "People"
Cohesion: 0.33
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 117 - "Changelog"
Cohesion: 0.22
Nodes (9): 2026-12-04: v1, 2026-12-05 / 06: finale and first production install, 2026-12-06: commercial release (merged 6 Dec 23:03 IST to 7 Dec 02:22 IST), 2026-12-07: approved prices and repo rename, 2026-12-07: control plane, passphrase kit, docs, 2026-12-07: security and ops gaps closed, docs as logs, 2026-12-07: security follow-ups, Changelog (+1 more)

### Community 118 - "web"
Cohesion: 0.22
Nodes (9): web, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 119 - "x-control"
Cohesion: 0.22
Nodes (9): x-control, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 121 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.22
Nodes (9): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company (+1 more)

### Community 122 - "Runbook: control plane (deploy, operate, recover)"
Cohesion: 0.20
Nodes (10): 1. One-time Oracle setup (Harkeswanen tenancy, Pay As You Go), 2. Deploy the control plane, 3. First real company (test mode end to end), 4. Everyday operations, 5. Backups and recovery, Company servers (nightly, ADR 0022), Control plane, Log (+2 more)

### Community 123 - "with"
Cohesion: 0.22
Nodes (9): with, cache, cache-dependency-path, fetch-depth, if-no-files-found, name, node-version, path (+1 more)

### Community 124 - "test_audit_export.py"
Cohesion: 0.35
Nodes (7): export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page(), test_limits()

### Community 125 - "services"
Cohesion: 0.25
Nodes (7): image, pull_policy, services, keygen, vaqard, image, pull_policy

### Community 126 - "oracle-cloud-init.yaml"
Cohesion: 0.25
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 127 - "Data map (DPDP Act 2023, DPDP Rules 2025)"
Cohesion: 0.25
Nodes (8): Data map (DPDP Act 2023, DPDP Rules 2025), Harkeswanen's control plane (PR 30), Inside each company install (one server per company), Leaves the install only when switched on, Log, Rights and duties covered in the product, Roles under the Act, Sub-processors (for the DPA)

### Community 128 - "Future updates (roadmap)"
Cohesion: 0.25
Nodes (8): Control plane follow-ups (after PR 30), Future updates (roadmap), Log, Not planned, Phase 1: product fixes on the same server (done, PRs 21–29), Phase 2: sell and run many companies, Phase 3: larger and regulated customers, Suggested next features (added 6 Dec 2026)

### Community 129 - "Owner setup guide"
Cohesion: 0.25
Nodes (8): 1. The public install (vaqard.vaquah.in), 2. Before the first paying company, 3. Apps (only when wanted), Control plane accounts (PR 30), Done, Log, Owner setup guide, Resend key for email sign-in codes on kavach/vaqard (asked 6 Dec)

### Community 130 - "apps.yml"
Cohesion: 0.25
Nodes (7): concurrency, cancel-in-progress, group, jobs, name, permissions, contents

### Community 131 - "steps"
Cohesion: 0.39
Nodes (8): steps, steps, steps, if, name, run, uses, working-directory

### Community 132 - "desktop"
Cohesion: 0.25
Nodes (8): name, runs-on, strategy, timeout-minutes, desktop, os, fail-fast, matrix

### Community 133 - "on"
Cohesion: 0.25
Nodes (8): on, pull_request, push, workflow_dispatch, paths, branches, paths, tags

### Community 134 - "Contributing to Vaqard"
Cohesion: 0.29
Nodes (7): Contributing to Vaqard, Docs (owner rule, as in Invaq), Log, Rules that protect customers, Secrets, Style, Workflow

### Community 135 - "services"
Cohesion: 0.29
Nodes (6): services, volumes, caddy-config, caddy-data, glitchtip-uploads, pg-data

### Community 136 - "caddy"
Cohesion: 0.29
Nodes (7): depends_on, env_file, image, ports, restart, volumes, caddy

### Community 137 - "Harkeswanen control plane"
Cohesion: 0.29
Nodes (7): Harkeswanen control plane, How the pieces talk, Limits to know, Log, Run it locally, Run the tests, Settings

### Community 138 - "services"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 139 - "keygen"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 140 - "Vaqard documentation"
Cohesion: 0.29
Nodes (7): History (5 Dec finale), Log, Operations, Product and design, Security and compliance, Start here, Vaqard documentation

### Community 141 - "Standout features for commercial Kavach (6 Dec 2026)"
Cohesion: 0.29
Nodes (6): Log, Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 142 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.29
Nodes (6): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Log, Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 143 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 144 - "test_split_recovery.py"
Cohesion: 0.16
Nodes (8): _client(), test_every_k_subset_rebuilds_and_fewer_do_not(), test_split_kit_download_confirm_and_offline_rebuild(), test_split_kit_off_by_default(), git(), history(), main(), render()

### Community 146 - "default.json"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 147 - "CapacitorView.swift"
Cohesion: 0.47
Nodes (3): Capacitor, SwiftUI, UIKit

### Community 148 - "startTracking"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 149 - "ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo"
Cohesion: 0.33
Nodes (5): ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo, Consequences, Context, Decision, Log

### Community 150 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.33
Nodes (5): ADR-0002: SQLite + FTS5 as the only database, Consequences, Context, Decision, Log

### Community 151 - "ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519"
Cohesion: 0.33
Nodes (5): ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519, Consequences, Context, Decision, Log

### Community 152 - "ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints"
Cohesion: 0.33
Nodes (5): ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints, Consequences, Context, Decision, Log

### Community 153 - "sitePages"
Cohesion: 0.48
Nodes (7): about(), disclosure(), legal(), privacy(), refunds(), sitePages(), terms()

### Community 154 - "ADR-0008: Company-defined role ladder and permission matrix, no built-in admin"
Cohesion: 0.33
Nodes (5): ADR-0008: Company-defined role ladder and permission matrix, no built-in admin, Consequences, Context, Decision, Log

### Community 155 - "Incident response"
Cohesion: 0.29
Nodes (7): 1. Triage (first hour), 2. Contain, 3. Notify, 4. Recover and learn, Deadlines (India), Incident response, Log

### Community 156 - "ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback"
Cohesion: 0.33
Nodes (5): ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback, Consequences, Context, Decision, Log

### Community 158 - "ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)"
Cohesion: 0.33
Nodes (5): ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs), Consequences, Context, Decision, Log

### Community 159 - "0017. Razorpay as the payment gateway"
Cohesion: 0.33
Nodes (5): 0017. Razorpay as the payment gateway, Consequences, Context, Decision, Log

### Community 160 - "0018. PostgreSQL records database with append-only ledgers"
Cohesion: 0.33
Nodes (5): 0018. PostgreSQL records database with append-only ledgers, Consequences, Context, Decision, Log

### Community 161 - "0019. Scale-to-zero with office hours, a wake gate and a cell agent"
Cohesion: 0.33
Nodes (5): 0019. Scale-to-zero with office hours, a wake gate and a cell agent, Consequences, Context, Decision, Log

### Community 162 - "ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none"
Cohesion: 0.33
Nodes (5): ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none, Consequences, Context, Decision, Log

### Community 163 - "Change note: role-based access with a per-access audit log"
Cohesion: 0.33
Nodes (5): Change note: role-based access with a per-access audit log, Log, Show it live (about 3 minutes), Tests that prove it, The change we were given

### Community 164 - "Master plan"
Cohesion: 0.33
Nodes (6): Decisions, Decisions, Log, Master plan, Status board, Timeline

### Community 165 - "with"
Cohesion: 0.33
Nodes (6): with, cache, name, node-version, path, retention-days

### Community 166 - "fake_gemini"
Cohesion: 0.40
Nodes (3): fake_gemini(), fake_transport(), _vec()

### Community 168 - "postgres"
Cohesion: 0.40
Nodes (5): postgres, condition, depends_on, depends_on, depends_on

### Community 169 - "ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default"
Cohesion: 0.33
Nodes (5): ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default, Consequences, Context, Decision, Log

### Community 170 - "Onboarding plan: test company now, paying companies provisioned on sign-up"
Cohesion: 0.40
Nodes (5): Log, Onboarding plan: test company now, paying companies provisioned on sign-up, Phase 1: testing (now, ₹0 a month), Phase 2: first paying company (sign-up = server, automatically), Website hosting (owner question, 7 Dec: Vercel for the site, Oracle for the app?)

### Community 171 - "ios"
Cohesion: 0.40
Nodes (5): if, name, runs-on, timeout-minutes, ios

### Community 172 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 175 - "gate.js"
Cohesion: 1.00
Nodes (3): poll(), say(), wake()

### Community 176 - "Finale checklist"
Cohesion: 0.50
Nodes (4): Build, Finale checklist, Log, Owner (manual)

### Community 177 - "Staging install"
Cohesion: 0.50
Nodes (4): Log, Set up (once), Staging install, Use

### Community 178 - "android"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, android

### Community 179 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 180 - "web"
Cohesion: 0.50
Nodes (4): web, name, runs-on, timeout-minutes

### Community 181 - "pnpm-workspace.yaml"
Cohesion: 0.50
Nodes (3): overrides, tar, packages

### Community 182 - "Working on this repo"
Cohesion: 0.67
Nodes (3): graphify (repo knowledge graph), Log, Working on this repo

### Community 183 - "OWASP Top 10 (2021) review"
Cohesion: 0.67
Nodes (3): Log, Other checks, OWASP Top 10 (2021) review

### Community 184 - "concurrency"
Cohesion: 0.67
Nodes (3): concurrency, cancel-in-progress, group

### Community 203 - "ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero"
Cohesion: 0.33
Nodes (5): ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero, Consequences, Context, Decision, Log

### Community 204 - "ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer"
Cohesion: 0.33
Nodes (5): ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer, Consequences, Context, Decision, Log

### Community 205 - "0016. Control plane is a separate package"
Cohesion: 0.33
Nodes (5): 0016. Control plane is a separate package, Consequences, Context, Decision, Log

### Community 206 - "Master key: Recovery Kit, split shares and wrong-key starts"
Cohesion: 0.33
Nodes (6): At setup (company owner), Log, Master key: Recovery Kit, split shares and wrong-key starts, Restore the key on a new server, Suspected key exposure, "This vault was created with a different master key"

### Community 207 - "ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`"
Cohesion: 0.40
Nodes (5): ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`, Consequences, Context, Decision, Log

### Community 208 - "verhoeff_ok"
Cohesion: 0.67
Nodes (3): _aadhaar(), aadhaar(), verhoeff_ok()

## Knowledge Gaps
- **4 isolated node(s):** `PackageDescription`, `vaqard-desktop`, `ADR-0017`, `.isCaptured`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1423 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **29 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `hmac`, `Database`, `crypto.py`, `Settings`, `shamir.py`, `test_split_recovery.py`, `mount`, `backup.py`, `vaqard/config.py`, `test_commercial.py`, `account_links.py`, `test_screen_protect.py`, `test_rag.py`, `Alerts`, `test_proofs.py`, `vaqard/main.py`, `now_iso`, `otp.py`, `hmac`, `test_ops.py`, `leaktrace.py`, `RagSearch`, `write_master_secret`, `BreachKit`, `test_insider_alerts.py`, `test_leak_tracer.py`, `re`, `test_screen_protect.py`, `test_access_audit.py`, `test_accounts.py`, `pytest`, `test_roles_permissions.py`, `test_two_factor.py`, `test_breach_kit.py`, `test_employee_upload.py`, `audit_export.py`, `test_audit_export.py`?**
  _High betweenness centrality (0.088) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `create_app()` (e.g. with `AuditLog` and `LoginRefused`) actually correct?**
  _`create_app()` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `PackageDescription`, `vaqard-desktop`, `ADR-0017` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `useAuth` be split into smaller, more focused modules?**
  _Cohesion score 0.06663141195134849 - nodes in this community are weakly interconnected._
- **Why does `Final-round changes: ready to switch on` connect `test_proofs.py` to `test_screen_protect.py`, `crypto.py`, `create_app`, `re`, `otp.py`, `vaqard/config.py`?**
  _High betweenness centrality (0.082) - this node is a cross-community bridge._
- **Are the 42 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 42 INFERRED edges - model-reasoned connections that need verification._
- **Should `web.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09224318658280922 - nodes in this community are weakly interconnected._