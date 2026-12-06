# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 304 files · ~188,072 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 42 file(s) not represented in the graph (top: (none) 14, .xml 10, .example 3)

## Summary
- 3394 nodes · 8700 edges · 198 communities (172 shown, 26 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 399 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e360e69d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- useToast
- test_proofs.py
- Request
- Documents.tsx
- Documents.tsx
- billing.py
- vaqard/auth.py
- Progress.tsx
- test_proofs.py
- test_access_audit.py
- useToast
- test_split_recovery.py
- Settings
- control/auth.py
- with
- api.ts
- native.ts
- agent.py
- native.ts
- environment
- test_ops.py
- vaqard/main.py
- react
- sitePages
- vaqard/mailer.py
- rag.py
- analyze
- agent.py
- create_app
- Vaqard HTTP API (v1)
- json
- autopay.py
- ADR-0002: SQLite + FTS5 as the only database
- Vaqard HTTP API (v1)
- mobile/package.json
- Change note: role-based access with a per-access audit log
- leaktrace.py
- RagSearch
- crypto.py
- tauri.conf.json
- test_insider_alerts.py
- json
- utcnow
- package.json
- test_screen_protect.py
- proofs.py
- docs/README.md
- docs/README.md
- test_leak_tracer.py
- vaqard
- caddy
- fitz
- Settings
- access.py
- pages.ts
- test
- Release and roll back an install
- test_accounts.py
- updates
- README.md
- Database
- shamir.py
- io
- portal.py
- test_leak_tracer.py
- ProtectedHostViewController
- with
- redis
- User
- ocr.py
- test_approvals.py
- test_breach_kit.py
- _client
- desktop/package.json
- .application
- lifecycle.py
- console.py
- test_cache_keys_are_per_install
- backup.py
- live_company
- adr/README.md
- llm_guard.py
- fleet.py
- register
- Alerts
- api
- now_iso
- test_roles_permissions.py
- fleet.py
- hashlib
- Contributing to Vaqard
- re
- authenticate
- breach.py
- mobile/package.json
- otp.py
- role_row
- shamir.py
- tauri.conf.json
- steps
- hmac
- ARCHITECTURE.md
- visible_clause
- _serve
- cells.py
- test_roles_permissions.py
- test_screen_protect.py
- hours.py
- Native apps and screenshot protection
- org.py
- esc
- test_console.py
- support.py
- io
- ProtectedHostViewController
- OracleCloud
- credits.py
- PRICING.md
- ocr.py
- desktop/package.json
- .application
- postgres
- worker
- register
- glitchtip
- FakeCloud
- search.py
- lib.rs
- CapacitorView
- ScreenGuardPlugin
- web
- x-control
- FakeRazorpayAPI
- test_audit_export.py
- Release and roll back an install
- services
- adr/README.md
- jwt
- scripts
- crash.py
- services
- caddy
- Owner setup guide
- fastapi_testclient
- default.json
- CapacitorView.swift
- Changelog
- Contributing to Vaqard
- Data map (DPDP Act 2023, DPDP Rules 2025)
- Future updates (roadmap)
- Vaqard documentation
- Incident response
- KavachBridgeViewController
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
- ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)
- 0016. Control plane is a separate package
- 0017. Razorpay as the payment gateway
- 0018. PostgreSQL records database with append-only ledgers
- 0019. Scale-to-zero with office hours, a wake gate and a cell agent
- 0021. Self-hosted GlitchTip for crash reports
- 0022. UPI AutoPay renewals and nightly encrypted backups
- Back up and restore an install
- Master key: Recovery Kit, split shares and wrong-key starts
- SceneDelegate
- gate.js
- ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`
- ADR-0023: Code identifiers renamed to Vaqard; names stored in data are kept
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
- `Decision` --references--> `audit_log()`  [INFERRED]
  docs/adr/0004-append-only-hash-chained-audit-log.md → control-plane/control/console.py
- `Decision` --references--> `migrate()`  [INFERRED]
  docs/adr/0018-postgres-records-database.md → control-plane/control/db.py
- `Final-round changes: ready to switch on` --references--> `test_mask_ids()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/tests/test_units.py
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/vaqard/auth.py
- `Commercial features (ported from Invaq, 6 Dec 2026; `apps/api/vaqard/ops.py`)` --references--> `scrub()`  [INFERRED]
  docs/API.md → apps/api/vaqard/errors.py

## Import Cycles
- 2-file cycle: `control-plane/control/autopay.py -> control-plane/control/billing.py -> control-plane/control/autopay.py`

## Communities (198 total, 26 thin omitted)

### Community 0 - "useToast"
Cohesion: 0.10
Nodes (22): EVENT_NAME, SITE_JS, CSS_PATH, current(), ESC, JS_PATH, JSON_LD, megaMenu() (+14 more)

### Community 1 - "test_proofs.py"
Cohesion: 0.08
Nodes (32): _audit(), _demo(), test_access_log_drops_query_strings(), test_audit_details_mask_typed_secrets_ids_and_emails(), test_demo_password_never_reaches_the_browser(), test_demo_sign_in_is_off_outside_demo_mode(), test_validation_errors_do_not_echo_what_was_sent(), docs() (+24 more)

### Community 2 - "Request"
Cohesion: 0.05
Nodes (72): Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, tierOf(), BrandCard(), findAnchor() (+64 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.09
Nodes (35): ApiError, App(), PAGES, OtpPending, useAuth(), Fact, useChainCheck(), useProtectionFacts() (+27 more)

### Community 4 - "Documents.tsx"
Cohesion: 0.06
Nodes (42): api, asList(), KDocument, qs(), SearchMode, SearchResponse, SearchStatus, TotpEnrolment (+34 more)

### Community 5 - "billing.py"
Cohesion: 0.09
Nodes (32): always_on_off(), always_on_order(), _apply(), BillingError, change_plan(), Checkout, credits_order(), _invoice() (+24 more)

### Community 6 - "vaqard/auth.py"
Cohesion: 0.06
Nodes (19): ForgotBody, SetPasswordBody, TokenBody, Event, EventBatch, register(), ExpEvent, register() (+11 more)

### Community 7 - "Progress.tsx"
Cohesion: 0.08
Nodes (34): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, react-dom@^19.3.1 (+26 more)

### Community 8 - "test_proofs.py"
Cohesion: 0.51
Nodes (8): ask(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload(), upload()

### Community 9 - "test_access_audit.py"
Cohesion: 0.06
Nodes (45): AppConfig, APPROVABLE, AUDIT_ACTIONS, AuditEntry, AuditOutcome, auditOutcome(), AuditPage, AuditVerify (+37 more)

### Community 10 - "useToast"
Cohesion: 0.06
Nodes (47): Account, ApprovalTicket, Decoy, DeletionRequest, DocTypeDef, Employee, InsiderAlert, LABEL (+39 more)

### Community 11 - "test_split_recovery.py"
Cohesion: 0.27
Nodes (4): _client(), test_every_k_subset_rebuilds_and_fewer_do_not(), test_split_kit_download_confirm_and_offline_rebuild(), test_split_kit_off_by_default()

### Community 12 - "Settings"
Cohesion: 0.05
Nodes (23): build(), LazyCloud, main(), app_env(), _env(), render(), load(), Settings (+15 more)

### Community 13 - "control/auth.py"
Cohesion: 0.15
Nodes (13): accept_invite(), check_code(), create_session(), end_session(), invite_staff(), invited(), issue_code(), otpauth_uri() (+5 more)

### Community 14 - "with"
Cohesion: 0.05
Nodes (44): name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, name (+36 more)

### Community 15 - "api.ts"
Cohesion: 0.08
Nodes (24): 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting, 3.3 Payments and app stores, 3.4 Other fixed costs (per month, ex-GST) (+16 more)

### Community 16 - "native.ts"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 17 - "agent.py"
Cohesion: 0.05
Nodes (49): _generate_bodies(), _guard(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_injection_text_in_documents_is_cut() (+41 more)

### Community 18 - "native.ts"
Cohesion: 0.14
Nodes (20): Shield, startNativeCaptureAudit(), useScreenGuard(), initNative(), isNativeApp(), nativePlatform(), needsServer(), onNativeCapture() (+12 more)

### Community 19 - "environment"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, OLLAMA_API_KEY, OLLAMA_MODEL, OLLAMA_URL, VAQARD_AI_PROVIDER, VAQARD_EMAIL_OTP (+23 more)

### Community 20 - "test_ops.py"
Cohesion: 0.06
Nodes (44): audit(), client(), _exp(), login(), outbox(), reports(), set_email(), _settings() (+36 more)

### Community 21 - "vaqard/main.py"
Cohesion: 0.09
Nodes (23): read_master_secret(), CaptureEventBody, DeleteRequestBody, DemoLoginBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody (+15 more)

### Community 22 - "react"
Cohesion: 0.11
Nodes (28): post(), HELP_EVENT, HelpDialog(), KINDS, DataRequest, ExperimentResult, ExperimentVariant, ops (+20 more)

### Community 23 - "sitePages"
Cohesion: 0.30
Nodes (16): contact(), ctaBand(), disclosure(), download(), featurePage(), featuresIndex(), head(), help() (+8 more)

### Community 24 - "vaqard/mailer.py"
Cohesion: 0.11
Nodes (18): _now(), register(), check(), digest(), forgot(), invite(), issue(), live() (+10 more)

### Community 25 - "rag.py"
Cohesion: 0.05
Nodes (10): test_cache_keys_are_per_install(), chunks(), _float(), _int(), _key(), LoadMeter, mask(), RagConfig (+2 more)

### Community 26 - "analyze"
Cohesion: 0.19
Nodes (19): _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured(), test_every_type_is_watermarked_on_view_and_download_even_with_the_flag_off() (+11 more)

### Community 27 - "agent.py"
Cohesion: 0.07
Nodes (12): Agent, _b64d(), create_app(), verify_licence(), agent(), _client(), _licence(), test_active_licence_passes_writes_and_tracks_activity() (+4 more)

### Community 28 - "create_app"
Cohesion: 0.07
Nodes (37): user_from_token(), create_app(), approve(), can_upload(), client_ip(), _company(), config(), current_user() (+29 more)

### Community 29 - "Vaqard HTTP API (v1)"
Cohesion: 0.17
Nodes (16): Article, ARTICLES, runs(), FAQ, Feature, featureBySlug(), FEATURES, PRICING (+8 more)

### Community 30 - "json"
Cohesion: 0.21
Nodes (8): client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in(), _features()

### Community 31 - "autopay.py"
Cohesion: 0.10
Nodes (17): authenticated(), cancel(), charged(), current(), describe(), on_event(), renewal_terms(), _set() (+9 more)

### Community 32 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 33 - "Vaqard HTTP API (v1)"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 34 - "mobile/package.json"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 35 - "Change note: role-based access with a per-access audit log"
Cohesion: 0.40
Nodes (4): Change note: role-based access with a per-access audit log, Show it live (about 3 minutes), Tests that prove it, The change we were given

### Community 36 - "leaktrace.py"
Cohesion: 0.14
Nodes (18): test_codes_are_unambiguous_and_unique(), _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload() (+10 more)

### Community 37 - "RagSearch"
Cohesion: 0.25
Nodes (8): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (vaqard.vaquah.in), ₹0/month, Email sign-in codes, Signed image updates (once `release.yml` has run on main), Two-factor after the first deploy with it, Update

### Community 38 - "crypto.py"
Cohesion: 0.07
Nodes (30): test_other_master_cannot_unwrap(), test_provider_switch(), test_rules_pick_best_and_tie_defers(), test_wrap_roundtrip_and_binding(), by_gemini(), by_ollama(), by_rules(), Classification (+22 more)

### Community 39 - "tauri.conf.json"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, VAQARD_DOMAIN, VAQARD_TRUST_PROXY (+8 more)

### Community 40 - "test_insider_alerts.py"
Cohesion: 0.25
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 41 - "json"
Cohesion: 0.13
Nodes (10): effective_approvals(), lockout_problem(), role_json(), upgrade(), EraseBody, RejectBody, RequestBody, _insert_role() (+2 more)

### Community 42 - "utcnow"
Cohesion: 0.09
Nodes (17): done(), _due_after(), housekeeping(), last_done(), _one(), purge(), _remove(), start() (+9 more)

### Community 43 - "package.json"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 44 - "test_screen_protect.py"
Cohesion: 0.14
Nodes (13): Architecture, Company, Configuration, Deployment, Development, Features, License, Quick start (+5 more)

### Community 45 - "proofs.py"
Cohesion: 0.15
Nodes (16): AccessEntry, UploadRequest, UploadResult, ACTION_GROUP, ActionBadge(), RoleBadge(), TypeBadge(), requestState() (+8 more)

### Community 46 - "docs/README.md"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 47 - "docs/README.md"
Cohesion: 0.17
Nodes (6): graphify (repo knowledge graph), Working on this repo, Chat log, Master prompt (owner's brief), Other checks, OWASP Top 10 (2021) review

### Community 48 - "test_leak_tracer.py"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department(), test_lockout_after_five_failures_and_admin_reset_unlocks() (+2 more)

### Community 49 - "vaqard"
Cohesion: 0.15
Nodes (13): redis, condition, vaqard, depends_on, extra_hosts, image, networks, ports (+5 more)

### Community 50 - "caddy"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, TURBO_TELEMETRY_DISABLED, VAQARD_OLLAMA_DISABLED, env, if (+4 more)

### Community 51 - "fitz"
Cohesion: 0.23
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 52 - "Settings"
Cohesion: 0.13
Nodes (21): client(), client(), test_setup_code_guards_a_public_fresh_install(), client(), client(), client(), _client(), _enrol() (+13 more)

### Community 53 - "access.py"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 54 - "pages.ts"
Cohesion: 0.47
Nodes (8): last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection(), up()

### Community 55 - "test"
Cohesion: 0.05
Nodes (41): run, CP_TEST_DATABASE_URL, POSTGRES_DB, POSTGRES_PASSWORD, name, runs-on, steps, timeout-minutes (+33 more)

### Community 56 - "Release and roll back an install"
Cohesion: 0.21
Nodes (9): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default(), test_change_lock() (+1 more)

### Community 57 - "test_accounts.py"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 58 - "updates"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 59 - "README.md"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 60 - "Database"
Cohesion: 0.12
Nodes (23): User, Database, lookup(), _bind_master_key(), audit_verify(), my_progress(), open_request(), _all_passed() (+15 more)

### Community 61 - "shamir.py"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `VAQARD_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 62 - "io"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 63 - "portal.py"
Cohesion: 0.25
Nodes (30): company(), after_hours_people(), always_on(), autopay_return(), autopay_switch(), _back(), billing_login(), billing_login_form() (+22 more)

### Community 64 - "test_leak_tracer.py"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 65 - "ProtectedHostViewController"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 66 - "with"
Cohesion: 0.06
Nodes (36): concurrency, cancel-in-progress, group, DIGEST, IMAGE, env, name, permissions (+28 more)

### Community 67 - "redis"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 68 - "User"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 69 - "ocr.py"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 70 - "test_approvals.py"
Cohesion: 0.29
Nodes (15): alerts(), _client(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once() (+7 more)

### Community 71 - "test_breach_kit.py"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 72 - "_client"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 73 - "desktop/package.json"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 74 - ".application"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 75 - "lifecycle.py"
Cohesion: 0.12
Nodes (15): period_end_text(), emails(), aware(), banner(), issue(), daily_summary(), day_number(), _delete() (+7 more)

### Community 76 - "console.py"
Cohesion: 0.11
Nodes (41): employees(), adjust_credits(), audit(), audit_log(), _cell(), _csrf(), customer(), customers() (+33 more)

### Community 77 - "test_cache_keys_are_per_install"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 78 - "backup.py"
Cohesion: 0.08
Nodes (19): main(), BackupError, decrypt(), derive_key(), _Encryptor, _files(), _is_sqlite(), main() (+11 more)

### Community 79 - "live_company"
Cohesion: 0.15
Nodes (27): grant(), unb64(), verify(), live_company(), mon(), set_period_end(), _asleep(), _state() (+19 more)

### Community 80 - "adr/README.md"
Cohesion: 0.31
Nodes (8): Incident, Incidents(), fail(), report(), saveMitigation(), submit(), localNow(), toIso()

### Community 81 - "llm_guard.py"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 82 - "fleet.py"
Cohesion: 0.40
Nodes (5): Decisions, Decisions, Master plan, Status board, Timeline

### Community 83 - "register"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 84 - "Alerts"
Cohesion: 0.10
Nodes (6): Alerts, _env_int(), _iso(), _now(), routes(), Rules

### Community 86 - "now_iso"
Cohesion: 0.14
Nodes (26): approval_problems(), problems(), now_iso(), can_open(), load_user(), mount(), any_of(), approve_ticket() (+18 more)

### Community 87 - "test_roles_permissions.py"
Cohesion: 0.35
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 88 - "fleet.py"
Cohesion: 0.15
Nodes (11): ServerSpec, log_event(), close_session(), Fleet, minutes_left(), _open(), open_session(), start() (+3 more)

### Community 89 - "hashlib"
Cohesion: 0.11
Nodes (9): AckBody, DecoyBody, WatchedAuditLog, AuditLog, _entry_hash(), build_xlsx(), outcome_of(), _text() (+1 more)

### Community 90 - "Contributing to Vaqard"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 91 - "re"
Cohesion: 0.25
Nodes (21): company_id(), pay(), row(), signup(), _approve(), _charged(), _setup(), test_a_charge_renews_exactly_once() (+13 more)

### Community 92 - "authenticate"
Cohesion: 0.11
Nodes (19): authenticate(), issue_token(), LoginRefused, change_password(), check_second_factor(), demo_login(), finish_sign_in(), load_user_or_401() (+11 more)

### Community 93 - "breach.py"
Cohesion: 0.13
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 94 - "mobile/package.json"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 95 - "otp.py"
Cohesion: 0.16
Nodes (11): otp_resend(), email_for(), device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend() (+3 more)

### Community 96 - "role_row"
Cohesion: 0.17
Nodes (19): all_roles(), can_assign(), rank_of(), role_row(), _check_approvals(), _check_dept(), _check_role(), create_employee() (+11 more)

### Community 97 - "shamir.py"
Cohesion: 0.20
Nodes (13): key_id(), main(), test_bad_shares_are_caught(), master_key_id(), _checksum(), combine(), decode(), _div() (+5 more)

### Community 98 - "tauri.conf.json"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 99 - "steps"
Cohesion: 0.10
Nodes (19): GH_TOKEN, REF, jobs, push, name, on, push, workflow_dispatch (+11 more)

### Community 100 - "hmac"
Cohesion: 0.20
Nodes (12): totp_start(), _backup_hash(), _keys(), new_backup_codes(), new_secret(), otpauth_uri(), qr_svg_data_uri(), seal() (+4 more)

### Community 101 - "ARCHITECTURE.md"
Cohesion: 0.11
Nodes (15): Harkeswanen control plane, How the pieces talk, Limits to know, Run it locally, Run the tests, Settings, Monorepo layout, 1. One-time Oracle setup (Harkeswanen tenancy, Pay As You Go) (+7 more)

### Community 102 - "visible_clause"
Cohesion: 0.15
Nodes (16): visible_clause(), audit_export(), delete_request(), list_documents(), proofs_run(), retype(), search(), upload() (+8 more)

### Community 103 - "_serve"
Cohesion: 0.16
Nodes (13): test_capture_events_are_rate_limited(), test_platform_comes_from_the_origin_a_browser_cannot_send(), allow_event(), client_platform(), event_detail(), get_mode(), refusal(), set_mode() (+5 more)

### Community 104 - "cells.py"
Cohesion: 0.27
Nodes (10): backup_done(), backup_start(), BackupDone, get_licence(), heartbeat(), Heartbeat, register(), Register (+2 more)

### Community 105 - "test_roles_permissions.py"
Cohesion: 0.22
Nodes (10): client(), last(), person(), _settings(), test_company_cannot_lock_itself_out(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited() (+2 more)

### Community 106 - "test_screen_protect.py"
Cohesion: 0.31
Nodes (11): client(), first_doc(), last(), login(), make(), set_mode(), test_apps_mode_refuses_the_browser_with_audit(), test_capture_attempts_are_audited_with_the_document_only_if_visible() (+3 more)

### Community 107 - "hours.py"
Cohesion: 0.26
Nodes (9): status(), can_change(), describe(), in_hours(), next_open(), _t(), validate(), _window() (+1 more)

### Community 108 - "Native apps and screenshot protection"
Cohesion: 0.16
Nodes (7): MainActivity, Build locally, Identity (rename here), Native apps and screenshot protection, Screenshot protection by platform, Server side (`VAQARD_FEATURES=screen_protect`), Test on real devices before a release

### Community 109 - "org.py"
Cohesion: 0.19
Nodes (7): ApprovalBody, Denied, OrderBody, RoleBody, RolePatch, slug(), UploadRequestBody

### Community 110 - "esc"
Cohesion: 0.32
Nodes (14): icon(), esc(), btn(), faq(), featureCard(), home(), pipeline(), planCards() (+6 more)

### Community 111 - "test_console.py"
Cohesion: 0.30
Nodes (11): new_totp_secret(), totp_at(), add_staff(), login(), test_cli_emails_the_link_and_prints_no_secret(), test_lockout_after_five_failures(), test_roles_and_export(), test_staff_actions_need_csrf() (+3 more)

### Community 112 - "support.py"
Cohesion: 0.21
Nodes (5): test_mask_ids(), mask_ids(), register(), open_ticket(), Ticket

### Community 113 - "io"
Cohesion: 0.26
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 116 - "credits.py"
Cohesion: 0.31
Nodes (6): balance(), chargeable(), debit_session(), expire(), month_start(), used_this_month()

### Community 117 - "PRICING.md"
Cohesion: 0.18
Nodes (4): How the numbers are built, Pricing (current proposal), margin(), min_fee()

### Community 118 - "ocr.py"
Cohesion: 0.32
Nodes (8): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available()

### Community 119 - "desktop/package.json"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 121 - "postgres"
Cohesion: 0.17
Nodes (12): POSTGRES_DB, POSTGRES_PASSWORD_FILE, POSTGRES_USER, interval, retries, test, environment, healthcheck (+4 more)

### Community 122 - "worker"
Cohesion: 0.17
Nodes (12): disable, worker, build, command, env_file, healthcheck, image, read_only (+4 more)

### Community 123 - "register"
Cohesion: 0.27
Nodes (8): register(), ask(), close_requests(), employee(), erase(), export(), reject(), crypto_shred()

### Community 124 - "glitchtip"
Cohesion: 0.18
Nodes (11): ENABLE_ADMIN, ENABLE_OPENAPI, ENABLE_USER_REGISTRATION, SERVER_ROLE, depends_on, env_file, environment, image (+3 more)

### Community 126 - "search.py"
Cohesion: 0.27
Nodes (6): test_fts_query_is_safe(), test_snippet_escapes_html(), _snippet(), safe_snippet(), search(), to_fts_query()

### Community 127 - "lib.rs"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 128 - "CapacitorView"
Cohesion: 0.25
Nodes (3): CapacitorApp, .body, CapacitorView

### Community 130 - "web"
Cohesion: 0.22
Nodes (9): web, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 131 - "x-control"
Cohesion: 0.22
Nodes (9): x-control, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 133 - "test_audit_export.py"
Cohesion: 0.54
Nodes (6): export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 134 - "Release and roll back an install"
Cohesion: 0.25
Nodes (5): Before you release, Never, Release, Release and roll back an install, Roll back

### Community 135 - "services"
Cohesion: 0.25
Nodes (7): image, pull_policy, services, keygen, vaqard, image, pull_policy

### Community 136 - "adr/README.md"
Cohesion: 0.29
Nodes (4): 0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90, Consequences, Decision, Architecture decision records

### Community 137 - "jwt"
Cohesion: 0.43
Nodes (5): issue_challenge(), read_challenge(), beat(), register_and_beat(), token()

### Community 138 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 139 - "crash.py"
Cohesion: 0.48
Nodes (4): clean(), init(), scrub(), _walk()

### Community 140 - "services"
Cohesion: 0.29
Nodes (6): services, volumes, caddy-config, caddy-data, glitchtip-uploads, pg-data

### Community 141 - "caddy"
Cohesion: 0.29
Nodes (7): depends_on, env_file, image, ports, restart, volumes, caddy

### Community 142 - "Owner setup guide"
Cohesion: 0.29
Nodes (7): 1. The public install (vaqard.vaquah.in), 2. Before the first paying company, 3. Apps (only when wanted), Control plane accounts (PR 30), Done, Owner setup guide, Resend key for email sign-in codes on kavach/vaqard (asked 6 Dec)

### Community 143 - "fastapi_testclient"
Cohesion: 0.47
Nodes (3): _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app()

### Community 144 - "default.json"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 145 - "CapacitorView.swift"
Cohesion: 0.47
Nodes (3): Capacitor, SwiftUI, UIKit

### Community 146 - "Changelog"
Cohesion: 0.33
Nodes (6): 2026-12-04: v1, 2026-12-05 / 06: finale and first production install, 2026-12-06: commercial release (merged 6 Dec 23:03 IST to 7 Dec 02:22 IST), 2026-12-07: security follow-ups, Changelog, Unreleased (open PRs)

### Community 147 - "Contributing to Vaqard"
Cohesion: 0.33
Nodes (6): Contributing to Vaqard, Docs (owner rule, as in Invaq), Rules that protect customers, Secrets, Style, Workflow

### Community 148 - "Data map (DPDP Act 2023, DPDP Rules 2025)"
Cohesion: 0.33
Nodes (6): Data map (DPDP Act 2023, DPDP Rules 2025), Inside each company install (one server per company), Leaves the install only when switched on, Rights and duties covered in the product, Roles under the Act, Sub-processors (for the DPA)

### Community 149 - "Future updates (roadmap)"
Cohesion: 0.33
Nodes (6): Control plane follow-ups (after PR 30), Future updates (roadmap), Not planned, Phase 1: product fixes on the same server (done, PRs 21–29), Phase 2: sell and run many companies, Phase 3: larger and regulated customers

### Community 150 - "Vaqard documentation"
Cohesion: 0.33
Nodes (6): History (5 Dec finale), Operations, Product and design, Security and compliance, Start here, Vaqard documentation

### Community 151 - "Incident response"
Cohesion: 0.33
Nodes (6): 1. Triage (first hour), 2. Contain, 3. Notify, 4. Recover and learn, Deadlines (India), Incident response

### Community 153 - "postgres"
Cohesion: 0.40
Nodes (5): postgres, condition, depends_on, depends_on, depends_on

### Community 154 - "ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo"
Cohesion: 0.40
Nodes (4): ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo, Consequences, Context, Decision

### Community 155 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.40
Nodes (4): ADR-0002: SQLite + FTS5 as the only database, Consequences, Context, Decision

### Community 156 - "ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519"
Cohesion: 0.40
Nodes (4): ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519, Consequences, Context, Decision

### Community 157 - "ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints"
Cohesion: 0.40
Nodes (4): ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints, Consequences, Context, Decision

### Community 158 - "ADR-0005: One install, one server and one master key per company"
Cohesion: 0.40
Nodes (4): ADR-0005: One install, one server and one master key per company, Consequences, Context, Decision

### Community 159 - "ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none"
Cohesion: 0.40
Nodes (4): ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none, Consequences, Context, Decision

### Community 160 - "ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default"
Cohesion: 0.40
Nodes (4): ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default, Consequences, Context, Decision

### Community 161 - "ADR-0008: Company-defined role ladder and permission matrix, no built-in admin"
Cohesion: 0.40
Nodes (4): ADR-0008: Company-defined role ladder and permission matrix, no built-in admin, Consequences, Context, Decision

### Community 162 - "ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM"
Cohesion: 0.40
Nodes (4): ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM, Consequences, Context, Decision

### Community 163 - "ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback"
Cohesion: 0.40
Nodes (4): ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback, Consequences, Context, Decision

### Community 164 - "ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero"
Cohesion: 0.40
Nodes (4): ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero, Consequences, Context, Decision

### Community 165 - "ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer"
Cohesion: 0.40
Nodes (4): ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer, Consequences, Context, Decision

### Community 166 - "ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection"
Cohesion: 0.40
Nodes (4): ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection, Consequences, Context, Decision

### Community 167 - "ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)"
Cohesion: 0.40
Nodes (4): ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs), Consequences, Context, Decision

### Community 168 - "0016. Control plane is a separate package"
Cohesion: 0.40
Nodes (4): 0016. Control plane is a separate package, Consequences, Context, Decision

### Community 169 - "0017. Razorpay as the payment gateway"
Cohesion: 0.40
Nodes (4): 0017. Razorpay as the payment gateway, Consequences, Context, Decision

### Community 170 - "0018. PostgreSQL records database with append-only ledgers"
Cohesion: 0.40
Nodes (4): 0018. PostgreSQL records database with append-only ledgers, Consequences, Context, Decision

### Community 171 - "0019. Scale-to-zero with office hours, a wake gate and a cell agent"
Cohesion: 0.40
Nodes (4): 0019. Scale-to-zero with office hours, a wake gate and a cell agent, Consequences, Context, Decision

### Community 172 - "0021. Self-hosted GlitchTip for crash reports"
Cohesion: 0.40
Nodes (4): 0021. Self-hosted GlitchTip for crash reports, Consequences, Context, Decision

### Community 173 - "0022. UPI AutoPay renewals and nightly encrypted backups"
Cohesion: 0.40
Nodes (4): 0022. UPI AutoPay renewals and nightly encrypted backups, AutoPay, Backups, Rejected

### Community 174 - "Back up and restore an install"
Cohesion: 0.40
Nodes (5): Back up and restore an install, Data backup (manual), Key, Restore drill, Restore (same or new server)

### Community 175 - "Master key: Recovery Kit, split shares and wrong-key starts"
Cohesion: 0.40
Nodes (5): At setup (company owner), Master key: Recovery Kit, split shares and wrong-key starts, Restore the key on a new server, Suspected key exposure, "This vault was created with a different master key"

### Community 177 - "gate.js"
Cohesion: 1.00
Nodes (3): poll(), say(), wake()

### Community 178 - "ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`"
Cohesion: 0.50
Nodes (4): ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`, Consequences, Context, Decision

### Community 179 - "ADR-0023: Code identifiers renamed to Vaqard; names stored in data are kept"
Cohesion: 0.50
Nodes (4): ADR-0023: Code identifiers renamed to Vaqard; names stored in data are kept, Consequences, Context, Decision

### Community 180 - "Finale checklist"
Cohesion: 0.67
Nodes (3): Build, Finale checklist, Owner (manual)

## Knowledge Gaps
- **3 isolated node(s):** `vaqard-desktop`, `.isCaptured`, `PackageDescription`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1214 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **26 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_proofs.py`, `test_audit_export.py`, `vaqard/auth.py`, `test_proofs.py`, `test_split_recovery.py`, `fastapi_testclient`, `agent.py`, `test_ops.py`, `vaqard/main.py`, `vaqard/mailer.py`, `rag.py`, `analyze`, `json`, `leaktrace.py`, `crypto.py`, `json`, `docs/README.md`, `test_leak_tracer.py`, `Settings`, `pages.ts`, `Release and roll back an install`, `Database`, `test_leak_tracer.py`, `test_approvals.py`, `console.py`, `Alerts`, `now_iso`, `test_roles_permissions.py`, `hashlib`, `re`, `authenticate`, `breach.py`, `otp.py`, `role_row`, `hmac`, `visible_clause`, `_serve`, `test_roles_permissions.py`, `test_screen_protect.py`, `support.py`, `ocr.py`, `register`?**
  _High betweenness centrality (0.084) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `create_app()` (e.g. with `AuditLog` and `LoginRefused`) actually correct?**
  _`create_app()` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `vaqard-desktop`, `.isCaptured`, `PackageDescription` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `useToast` be split into smaller, more focused modules?**
  _Cohesion score 0.09915966386554621 - nodes in this community are weakly interconnected._
- **Why does `Final-round changes: ready to switch on` connect `test_proofs.py` to `visible_clause`, `_serve`, `crypto.py`, `docs/README.md`, `support.py`, `authenticate`, `create_app`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 42 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 42 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_proofs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08163265306122448 - nodes in this community are weakly interconnected._