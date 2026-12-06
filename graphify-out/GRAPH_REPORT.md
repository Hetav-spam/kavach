# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 306 files · ~190,081 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 42 file(s) not represented in the graph (top: (none) 14, .xml 10, .example 3)

## Summary
- 3413 nodes · 8754 edges · 192 communities (159 shown, 33 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 400 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `50a3b59a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- useToast
- test_ops.py
- Request
- lucide-react
- ops.py
- create_app
- now_iso
- Database
- test_proofs.py
- json
- mount
- App.tsx
- Alerts
- Razorpay
- ADR-0002: SQLite + FTS5 as the only database
- api.ts
- native.ts
- test_rag.py
- secrets
- utcnow
- shamir.py
- BreachKit
- react
- vaqard/main.py
- docs/README.md
- environment
- analyze
- crypto.py
- test_rag.py
- Insights.tsx
- sales.py
- LlmGuard
- ADR-0002: SQLite + FTS5 as the only database
- hashlib
- mobile/package.json
- test_backups.py
- utcnow
- test_llm_guard.py
- test_commercial.py
- tauri.conf.json
- _serve
- sitePages
- classify.py
- package.json
- create_app
- esc
- docs/README.md
- rag.py
- leaktrace.py
- compilerOptions
- caddy
- pathlib
- test_two_factor.py
- .__init__
- pages.ts
- Native apps and screenshot protection
- write_master_secret
- test_accounts.py
- updates
- README.md
- Settings
- PRICING.md
- write_master_secret
- Changelog
- Settings
- ProtectedHostViewController
- api
- redis
- vaqard
- agent.py
- test_approvals.py
- kit.py
- _client
- shamir.py
- .application
- utcnow
- scripts
- RagSearch
- test_audit_export.py
- test_employee_upload.py
- adr/README.md
- cells.py
- fleet.py
- register
- experiments.py
- api
- crash.py
- test_roles_permissions.py
- Demo runbook (finale, 5 Dec 2026)
- Agent
- Contributing to Vaqard
- Security note
- authenticate
- Launch checklist: everything before Kavach goes to a paying company
- crash.py
- services
- test_no_leaks.py
- api
- GeminiQueryEmbedder
- errors.py
- totp.py
- startTracking
- test_cache_keys_are_per_install
- org.py
- billing.py
- json
- fitz
- gate.py
- test_email_otp.py
- org.py
- .__init__
- KavachBridgeViewController
- Changelog
- ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo
- ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints
- adr/README.md
- test_lifecycle.py
- ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM
- ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero
- ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer
- site.test.ts
- ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`
- ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)
- load_demo.py
- TTLCache
- credits.py
- Quota
- layout.ts
- on
- ops.test.ts
- Settings
- Master plan
- docker
- json
- CapApp-SPM/README.md
- backup.py
- portal.py
- test
- backups.py
- console.py
- useAuth
- pages.ts
- scripts
- gate.py
- test_autopay.py
- _Encryptor
- live_company
- test_lifecycle.py
- pytest
- ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519
- test_llm_guard.py
- test_screen_protect.py
- ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none
- credits.py
- PRICING.md
- test_console.py
- postgres
- worker
- ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default
- FakeCloud
- ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM
- content.ts
- People
- web
- x-control
- 0018. PostgreSQL records database with append-only ledgers
- sanitize
- Runbook: control plane (deploy, operate, recover)
- scripts
- ADR-0023: Code identifiers renamed to Vaqard; names stored in data are kept
- fake_gemini
- Contributing to Vaqard
- Harkeswanen control plane
- Future updates (roadmap)
- articles.ts
- postgres
- ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519
- ADR-0005: One install, one server and one master key per company
- ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer
- 0017. Razorpay as the payment gateway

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
- `Upload requests` --references--> `upload_request()`  [INFERRED]
  docs/API.md → apps/api/vaqard/mailer.py
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/vaqard/main.py
- `Decision` --references--> `audit_log()`  [INFERRED]
  docs/adr/0004-append-only-hash-chained-audit-log.md → control-plane/control/console.py
- `Decision` --references--> `migrate()`  [INFERRED]
  docs/adr/0018-postgres-records-database.md → control-plane/control/db.py
- `Final-round changes: ready to switch on` --references--> `test_mask_ids()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/tests/test_units.py

## Import Cycles
- 2-file cycle: `control-plane/control/autopay.py -> control-plane/control/billing.py -> control-plane/control/autopay.py`

## Communities (192 total, 33 thin omitted)

### Community 0 - "useToast"
Cohesion: 0.06
Nodes (47): Account, ApprovalTicket, Decoy, DeletionRequest, DocTypeDef, Employee, InsiderAlert, LABEL (+39 more)

### Community 1 - "test_ops.py"
Cohesion: 0.07
Nodes (40): audit(), client(), _exp(), login(), outbox(), reports(), set_email(), _settings() (+32 more)

### Community 2 - "Request"
Cohesion: 0.05
Nodes (72): Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, tierOf(), BrandCard(), findAnchor() (+64 more)

### Community 3 - "lucide-react"
Cohesion: 0.06
Nodes (42): api, asList(), KDocument, qs(), SearchMode, SearchResponse, SearchStatus, TotpEnrolment (+34 more)

### Community 4 - "ops.py"
Cohesion: 0.07
Nodes (14): test_mask_ids(), capture(), clean(), ClientError, register(), client_error(), start(), mask_ids() (+6 more)

### Community 5 - "create_app"
Cohesion: 0.05
Nodes (44): name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, name (+36 more)

### Community 6 - "now_iso"
Cohesion: 0.07
Nodes (42): ForgotBody, _now(), register(), check(), digest(), forgot(), invite(), issue() (+34 more)

### Community 7 - "Database"
Cohesion: 0.09
Nodes (28): authenticate(), can_open(), issue_token(), load_user(), LoginRefused, User, user_from_token(), visible_clause() (+20 more)

### Community 8 - "test_proofs.py"
Cohesion: 0.08
Nodes (31): _audit(), _demo(), test_access_log_drops_query_strings(), test_audit_details_mask_typed_secrets_ids_and_emails(), test_demo_password_never_reaches_the_browser(), test_demo_sign_in_is_off_outside_demo_mode(), test_validation_errors_do_not_echo_what_was_sent(), docs() (+23 more)

### Community 9 - "json"
Cohesion: 0.09
Nodes (18): effective_approvals(), check_second_factor(), throttle(), totp_enable(), totp_start(), _insert_role(), seed_config(), seed_people() (+10 more)

### Community 10 - "mount"
Cohesion: 0.08
Nodes (33): all_roles(), approval_problems(), can_assign(), lockout_problem(), problems(), rank_of(), role_json(), role_row() (+25 more)

### Community 11 - "App.tsx"
Cohesion: 0.15
Nodes (16): AccessEntry, UploadRequest, UploadResult, ACTION_GROUP, ActionBadge(), RoleBadge(), TypeBadge(), requestState() (+8 more)

### Community 12 - "Alerts"
Cohesion: 0.10
Nodes (6): Alerts, _env_int(), _iso(), _now(), routes(), Rules

### Community 13 - "Razorpay"
Cohesion: 0.11
Nodes (10): authenticated(), cancel(), current(), renewal_terms(), _set(), start(), confirm_payment(), GatewayError (+2 more)

### Community 14 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.08
Nodes (31): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, react-dom@^19.3.1 (+23 more)

### Community 15 - "api.ts"
Cohesion: 0.06
Nodes (45): AppConfig, APPROVABLE, AUDIT_ACTIONS, AuditEntry, AuditOutcome, auditOutcome(), AuditPage, AuditVerify (+37 more)

### Community 16 - "native.ts"
Cohesion: 0.14
Nodes (20): Shield, startNativeCaptureAudit(), useScreenGuard(), initNative(), isNativeApp(), nativePlatform(), needsServer(), onNativeCapture() (+12 more)

### Community 17 - "test_rag.py"
Cohesion: 0.08
Nodes (24): 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting, 3.3 Payments and app stores, 3.4 Other fixed costs (per month, ex-GST) (+16 more)

### Community 18 - "secrets"
Cohesion: 0.09
Nodes (21): deliver(), demo_login(), finish_sign_in(), login(), otp_resend(), email_for(), otp_verify(), session_or_code() (+13 more)

### Community 19 - "utcnow"
Cohesion: 0.11
Nodes (21): CSS_PATH, current(), ESC, JS_PATH, JSON_LD, megaMenu(), NAV, renderPage() (+13 more)

### Community 20 - "shamir.py"
Cohesion: 0.11
Nodes (21): main(), key_id(), main(), test_bad_shares_are_caught(), test_every_k_subset_rebuilds_and_fewer_do_not(), key_id_in(), KitError, seal() (+13 more)

### Community 21 - "BreachKit"
Cohesion: 0.13
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 22 - "react"
Cohesion: 0.06
Nodes (36): concurrency, cancel-in-progress, group, DIGEST, IMAGE, env, name, permissions (+28 more)

### Community 23 - "vaqard/main.py"
Cohesion: 0.11
Nodes (23): CaptureEventBody, DeleteRequestBody, DemoLoginBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody (+15 more)

### Community 24 - "docs/README.md"
Cohesion: 0.19
Nodes (6): graphify (repo knowledge graph), Working on this repo, Chat log, Master prompt (owner's brief), Other checks, OWASP Top 10 (2021) review

### Community 25 - "environment"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, OLLAMA_API_KEY, OLLAMA_MODEL, OLLAMA_URL, VAQARD_AI_PROVIDER, VAQARD_EMAIL_OTP (+23 more)

### Community 26 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 27 - "crypto.py"
Cohesion: 0.08
Nodes (23): test_fts_query_is_safe(), test_other_master_cannot_unwrap(), test_rules_pick_best_and_tie_defers(), test_snippet_escapes_html(), test_wrap_roundtrip_and_binding(), by_rules(), encrypt_file(), generate_master_secret() (+15 more)

### Community 28 - "test_rag.py"
Cohesion: 0.40
Nodes (3): fake_gemini(), fake_transport(), _vec()

### Community 29 - "Insights.tsx"
Cohesion: 0.11
Nodes (28): post(), HELP_EVENT, HelpDialog(), KINDS, DataRequest, ExperimentResult, ExperimentVariant, ops (+20 more)

### Community 30 - "sales.py"
Cohesion: 0.13
Nodes (10): ExpEvent, register(), list_results(), record(), results(), client_ip(), Lead, _line() (+2 more)

### Community 31 - "LlmGuard"
Cohesion: 0.15
Nodes (10): _guard(), test_out_of_scope_chunks_dropped_and_context_capped(), test_pii_is_masked_and_masking_is_stable(), _int(), LlmGuard, Report, sanitize(), sub() (+2 more)

### Community 32 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.40
Nodes (4): ADR-0002: SQLite + FTS5 as the only database, Consequences, Context, Decision

### Community 33 - "hashlib"
Cohesion: 0.06
Nodes (17): AckBody, DecoyBody, WatchedAuditLog, Event, EventBatch, register(), AuditLog, _entry_hash() (+9 more)

### Community 34 - "mobile/package.json"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 35 - "test_backups.py"
Cohesion: 0.18
Nodes (12): read_challenge(), beat(), register_and_beat(), token(), _add(), _data(), _make(), test_damaged_or_foreign_backups_are_refused() (+4 more)

### Community 36 - "utcnow"
Cohesion: 0.11
Nodes (29): always_on_off(), always_on_order(), _apply(), BillingError, change_plan(), Checkout, credits_order(), _invoice() (+21 more)

### Community 37 - "test_llm_guard.py"
Cohesion: 0.27
Nodes (10): _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_injection_text_in_documents_is_cut(), test_poisoned_document_cannot_steer_the_model() (+2 more)

### Community 38 - "test_commercial.py"
Cohesion: 0.18
Nodes (19): _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured(), test_every_type_is_watermarked_on_view_and_download_even_with_the_flag_off() (+11 more)

### Community 39 - "tauri.conf.json"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 40 - "_serve"
Cohesion: 0.29
Nodes (15): alerts(), _client(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once() (+7 more)

### Community 41 - "sitePages"
Cohesion: 0.25
Nodes (16): contact(), ctaBand(), disclosure(), download(), faq(), featuresIndex(), head(), help() (+8 more)

### Community 42 - "classify.py"
Cohesion: 0.30
Nodes (9): test_provider_switch(), by_gemini(), by_ollama(), Classification, classify(), _pick(), _prompt(), redact() (+1 more)

### Community 43 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 44 - "create_app"
Cohesion: 0.04
Nodes (76): get_mode(), refusal(), set_mode(), viewing_allowed(), create_app(), approve(), audit_export(), audit_verify() (+68 more)

### Community 45 - "esc"
Cohesion: 0.35
Nodes (14): icon(), esc(), btn(), featureCard(), featurePage(), home(), pipeline(), planCards() (+6 more)

### Community 46 - "docs/README.md"
Cohesion: 0.05
Nodes (22): build(), LazyCloud, main(), load(), clean(), init(), scrub(), _walk() (+14 more)

### Community 47 - "rag.py"
Cohesion: 0.18
Nodes (12): BackupError, decrypt(), derive_key(), _files(), _is_sqlite(), main(), _post(), read_master() (+4 more)

### Community 48 - "leaktrace.py"
Cohesion: 0.05
Nodes (52): c(), _client(), _docx(), last_access(), login(), _png(), test_codes_are_unambiguous_and_unique(), test_each_copy_traces_back_to_its_download() (+44 more)

### Community 49 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 50 - "caddy"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, VAQARD_DOMAIN, VAQARD_TRUST_PROXY (+8 more)

### Community 51 - "pathlib"
Cohesion: 0.40
Nodes (11): _client(), _enrol(), _h(), test_admin_must_enrol_before_anything_else(), test_another_admin_resets_a_lost_phone(), test_employees_are_not_forced_and_can_opt_in(), test_off_switch_keeps_the_old_flow(), test_rfc6238_reference_vector() (+3 more)

### Community 52 - "test_two_factor.py"
Cohesion: 0.15
Nodes (15): ServerSpec, app_env(), _env(), render(), log_event(), token(), close_session(), Fleet (+7 more)

### Community 53 - ".__init__"
Cohesion: 0.19
Nodes (4): _float(), _int(), LoadMeter, RagConfig

### Community 54 - "pages.ts"
Cohesion: 0.17
Nodes (16): Article, ARTICLES, runs(), FAQ, Feature, featureBySlug(), FEATURES, PRICING (+8 more)

### Community 55 - "Native apps and screenshot protection"
Cohesion: 0.16
Nodes (7): MainActivity, Build locally, Identity (rename here), Native apps and screenshot protection, Screenshot protection by platform, Server side (`VAQARD_FEATURES=screen_protect`), Test on real devices before a release

### Community 56 - "write_master_secret"
Cohesion: 0.07
Nodes (61): csrf_token(), grant(), can_change(), describe(), in_hours(), next_open(), _t(), validate() (+53 more)

### Community 57 - "test_accounts.py"
Cohesion: 0.27
Nodes (11): client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department() (+3 more)

### Community 58 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 59 - "README.md"
Cohesion: 0.12
Nodes (14): Monorepo layout, Architecture, Company, Configuration, Deployment, Development, Features, License (+6 more)

### Community 60 - "Settings"
Cohesion: 0.10
Nodes (21): charged(), describe(), on_event(), sync(), apply_paid(), Settings, emails(), daily_summary() (+13 more)

### Community 61 - "PRICING.md"
Cohesion: 0.18
Nodes (4): How the numbers are built, Pricing (current proposal), margin(), min_fee()

### Community 62 - "write_master_secret"
Cohesion: 0.21
Nodes (7): client(), test_setup_code_guards_a_public_fresh_install(), _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app(), test_html_pages_get_a_strict_content_security_policy(), write_master_secret()

### Community 63 - "Changelog"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 64 - "Settings"
Cohesion: 0.08
Nodes (19): client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in(), client() (+11 more)

### Community 66 - "api"
Cohesion: 0.31
Nodes (8): Incident, Incidents(), fail(), report(), saveMitigation(), submit(), localNow(), toIso()

### Community 67 - "redis"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 68 - "vaqard"
Cohesion: 0.15
Nodes (13): redis, condition, vaqard, depends_on, extra_hosts, image, networks, ports (+5 more)

### Community 70 - "test_approvals.py"
Cohesion: 0.35
Nodes (9): client(), last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection() (+1 more)

### Community 71 - "kit.py"
Cohesion: 0.35
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 72 - "_client"
Cohesion: 0.16
Nodes (23): _aadhaar(), _client(), _h(), _owners(), _payslips(), _setup(), test_cache_hit_is_reauthorised_on_read(), test_cache_is_never_shared_between_people_with_the_same_role() (+15 more)

### Community 73 - "shamir.py"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 75 - "utcnow"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, TURBO_TELEMETRY_DISABLED, VAQARD_OLLAMA_DISABLED, env, if (+4 more)

### Community 76 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 77 - "RagSearch"
Cohesion: 0.13
Nodes (4): test_cache_keys_are_per_install(), _key(), mask(), RagSearch

### Community 78 - "test_audit_export.py"
Cohesion: 0.38
Nodes (7): client(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 79 - "test_employee_upload.py"
Cohesion: 0.38
Nodes (9): ask(), client(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload() (+1 more)

### Community 80 - "adr/README.md"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 81 - "cells.py"
Cohesion: 0.17
Nodes (13): period_end_text(), backup_done(), backup_start(), BackupDone, get_licence(), heartbeat(), Heartbeat, register() (+5 more)

### Community 82 - "fleet.py"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 83 - "register"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 84 - "experiments.py"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 85 - "api"
Cohesion: 0.25
Nodes (3): CapacitorApp, .body, CapacitorView

### Community 87 - "test_roles_permissions.py"
Cohesion: 0.22
Nodes (10): client(), last(), person(), _settings(), test_company_cannot_lock_itself_out(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited() (+2 more)

### Community 88 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `VAQARD_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 90 - "Contributing to Vaqard"
Cohesion: 0.25
Nodes (5): Before you release, Never, Release, Release and roll back an install, Roll back

### Community 91 - "Security note"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 92 - "authenticate"
Cohesion: 0.25
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 93 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 94 - "crash.py"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 95 - "services"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 96 - "test_no_leaks.py"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 97 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 99 - "errors.py"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 100 - "totp.py"
Cohesion: 0.47
Nodes (3): Capacitor, SwiftUI, UIKit

### Community 101 - "startTracking"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 102 - "test_cache_keys_are_per_install"
Cohesion: 0.19
Nodes (9): Contributing to Vaqard, Docs (owner rule, as in Invaq), Rules that protect customers, Secrets, Style, Workflow, Build, Finale checklist (+1 more)

### Community 103 - "org.py"
Cohesion: 0.29
Nodes (7): Data map (DPDP Act 2023, DPDP Rules 2025), Harkeswanen's control plane (PR 30), Inside each company install (one server per company), Leaves the install only when switched on, Rights and duties covered in the product, Roles under the Act, Sub-processors (for the DPA)

### Community 104 - "billing.py"
Cohesion: 0.33
Nodes (6): History (5 Dec finale), Operations, Product and design, Security and compliance, Start here, Vaqard documentation

### Community 105 - "json"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 106 - "fitz"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 107 - "gate.py"
Cohesion: 0.25
Nodes (8): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (vaqard.vaquah.in), ₹0/month, Email sign-in codes, Signed image updates (once `release.yml` has run on main), Two-factor after the first deploy with it, Update

### Community 108 - "test_email_otp.py"
Cohesion: 0.33
Nodes (6): 1. Triage (first hour), 2. Contain, 3. Notify, 4. Recover and learn, Deadlines (India), Incident response

### Community 109 - "org.py"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 110 - ".__init__"
Cohesion: 0.20
Nodes (34): company(), after_hours_people(), always_on(), autopay_return(), autopay_switch(), _back(), billing_login(), billing_login_form() (+26 more)

### Community 112 - "Changelog"
Cohesion: 0.13
Nodes (13): 2026-12-04: v1, 2026-12-05 / 06: finale and first production install, 2026-12-06: commercial release (merged 6 Dec 23:03 IST to 7 Dec 02:22 IST), 2026-12-07: control plane, passphrase kit, docs, 2026-12-07: security follow-ups, Changelog, Unreleased (open PRs), Control plane follow-ups (after PR 30) (+5 more)

### Community 113 - "ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo"
Cohesion: 0.40
Nodes (4): ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo, Consequences, Context, Decision

### Community 114 - "ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints"
Cohesion: 0.40
Nodes (4): ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints, Consequences, Context, Decision

### Community 115 - "adr/README.md"
Cohesion: 0.29
Nodes (4): 0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90, Consequences, Decision, Architecture decision records

### Community 116 - "test_lifecycle.py"
Cohesion: 0.40
Nodes (4): ADR-0008: Company-defined role ladder and permission matrix, no built-in admin, Consequences, Context, Decision

### Community 117 - "ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM"
Cohesion: 0.05
Nodes (41): run, CP_TEST_DATABASE_URL, POSTGRES_DB, POSTGRES_PASSWORD, name, runs-on, steps, timeout-minutes (+33 more)

### Community 118 - "ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero"
Cohesion: 0.40
Nodes (4): ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero, Consequences, Context, Decision

### Community 119 - "ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer"
Cohesion: 0.40
Nodes (4): ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer, Consequences, Context, Decision

### Community 120 - "site.test.ts"
Cohesion: 0.40
Nodes (4): ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection, Consequences, Context, Decision

### Community 121 - "ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`"
Cohesion: 0.50
Nodes (4): ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`, Consequences, Context, Decision

### Community 122 - "ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)"
Cohesion: 0.40
Nodes (4): ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs), Consequences, Context, Decision

### Community 125 - "credits.py"
Cohesion: 0.29
Nodes (7): 1. The public install (vaqard.vaquah.in), 2. Before the first paying company, 3. Apps (only when wanted), Control plane accounts (PR 30), Done, Owner setup guide, Resend key for email sign-in codes on kavach/vaqard (asked 6 Dec)

### Community 126 - "Quota"
Cohesion: 0.40
Nodes (5): Back up and restore an install, Data backup (manual), Key, Restore drill, Restore (same or new server)

### Community 127 - "layout.ts"
Cohesion: 0.40
Nodes (5): At setup (company owner), Master key: Recovery Kit, split shares and wrong-key starts, Restore the key on a new server, Suspected key exposure, "This vault was created with a different master key"

### Community 128 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 129 - "ops.test.ts"
Cohesion: 0.33
Nodes (4): vitest@^5.1.2, EVENT_NAME, SITE_JS, vitest

### Community 131 - "Master plan"
Cohesion: 0.40
Nodes (5): Decisions, Decisions, Master plan, Status board, Timeline

### Community 132 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 146 - "test"
Cohesion: 0.25
Nodes (7): image, pull_policy, services, keygen, vaqard, image, pull_policy

### Community 147 - "backups.py"
Cohesion: 0.10
Nodes (12): done(), _due_after(), housekeeping(), last_done(), _one(), purge(), _remove(), start() (+4 more)

### Community 148 - "console.py"
Cohesion: 0.07
Nodes (56): employees(), accept_invite(), check_code(), create_session(), csrf_ok(), end_session(), invite_staff(), invited() (+48 more)

### Community 149 - "useAuth"
Cohesion: 0.09
Nodes (35): ApiError, App(), PAGES, OtpPending, useAuth(), Fact, useChainCheck(), useProtectionFacts() (+27 more)

### Community 150 - "pages.ts"
Cohesion: 0.40
Nodes (4): ADR-0005: One install, one server and one master key per company, Consequences, Context, Decision

### Community 151 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 152 - "gate.py"
Cohesion: 0.40
Nodes (4): ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback, Consequences, Context, Decision

### Community 153 - "test_autopay.py"
Cohesion: 0.10
Nodes (19): GH_TOKEN, REF, jobs, push, name, on, push, workflow_dispatch (+11 more)

### Community 156 - "test_lifecycle.py"
Cohesion: 0.30
Nodes (9): _company(), gate_code(), gate_page(), gate_status(), _gate_user(), gate_verify(), status(), wake() (+1 more)

### Community 157 - "pytest"
Cohesion: 0.22
Nodes (7): create_app(), _client(), _licence(), test_active_licence_passes_writes_and_tracks_activity(), test_forged_or_foreign_licences_are_refused(), test_read_only_blocks_uploads_but_not_sign_in(), test_stale_licence_turns_read_only()

### Community 158 - "ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519"
Cohesion: 0.40
Nodes (4): ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519, Consequences, Context, Decision

### Community 159 - "test_llm_guard.py"
Cohesion: 0.17
Nodes (17): client(), first_doc(), last(), login(), make(), set_mode(), test_apps_mode_refuses_the_browser_with_audit(), test_capture_attempts_are_audited_with_the_document_only_if_visible() (+9 more)

### Community 161 - "ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none"
Cohesion: 0.40
Nodes (4): ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none, Consequences, Context, Decision

### Community 162 - "credits.py"
Cohesion: 0.35
Nodes (6): balance(), chargeable(), debit_session(), expire(), month_start(), used_this_month()

### Community 163 - "PRICING.md"
Cohesion: 0.17
Nodes (12): POSTGRES_DB, POSTGRES_PASSWORD_FILE, POSTGRES_USER, interval, retries, test, environment, healthcheck (+4 more)

### Community 164 - "test_console.py"
Cohesion: 0.17
Nodes (12): disable, worker, build, command, env_file, healthcheck, image, read_only (+4 more)

### Community 165 - "postgres"
Cohesion: 0.18
Nodes (11): ENABLE_ADMIN, ENABLE_OPENAPI, ENABLE_USER_REGISTRATION, SERVER_ROLE, depends_on, env_file, environment, image (+3 more)

### Community 167 - "ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default"
Cohesion: 0.40
Nodes (4): ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default, Consequences, Context, Decision

### Community 168 - "FakeCloud"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 169 - "ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM"
Cohesion: 0.40
Nodes (4): ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM, Consequences, Context, Decision

### Community 170 - "content.ts"
Cohesion: 0.22
Nodes (9): web, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 171 - "People"
Cohesion: 0.22
Nodes (9): x-control, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 173 - "x-control"
Cohesion: 0.25
Nodes (8): 1. One-time Oracle setup (Harkeswanen tenancy, Pay As You Go), 2. Deploy the control plane, 3. First real company (test mode end to end), 4. Everyday operations, 5. Backups and recovery, Company servers (nightly, ADR 0022), Control plane, Runbook: control plane (deploy, operate, recover)

### Community 174 - "0018. PostgreSQL records database with append-only ledgers"
Cohesion: 0.40
Nodes (4): 0018. PostgreSQL records database with append-only ledgers, Consequences, Context, Decision

### Community 175 - "sanitize"
Cohesion: 0.29
Nodes (6): services, volumes, caddy-config, caddy-data, glitchtip-uploads, pg-data

### Community 176 - "Runbook: control plane (deploy, operate, recover)"
Cohesion: 0.29
Nodes (7): depends_on, env_file, image, ports, restart, volumes, caddy

### Community 177 - "scripts"
Cohesion: 0.33
Nodes (6): Harkeswanen control plane, How the pieces talk, Limits to know, Run it locally, Run the tests, Settings

### Community 178 - "ADR-0023: Code identifiers renamed to Vaqard; names stored in data are kept"
Cohesion: 0.50
Nodes (4): ADR-0023: Code identifiers renamed to Vaqard; names stored in data are kept, Consequences, Context, Decision

### Community 180 - "fake_gemini"
Cohesion: 0.40
Nodes (5): postgres, condition, depends_on, depends_on, depends_on

### Community 181 - "Contributing to Vaqard"
Cohesion: 0.40
Nodes (4): 0016. Control plane is a separate package, Consequences, Context, Decision

### Community 182 - "Harkeswanen control plane"
Cohesion: 0.40
Nodes (4): 0017. Razorpay as the payment gateway, Consequences, Context, Decision

### Community 183 - "Future updates (roadmap)"
Cohesion: 0.40
Nodes (4): 0019. Scale-to-zero with office hours, a wake gate and a cell agent, Consequences, Context, Decision

### Community 184 - "articles.ts"
Cohesion: 0.40
Nodes (4): 0021. Self-hosted GlitchTip for crash reports, Consequences, Context, Decision

### Community 185 - "postgres"
Cohesion: 0.40
Nodes (4): 0022. UPI AutoPay renewals and nightly encrypted backups, AutoPay, Backups, Rejected

### Community 186 - "ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519"
Cohesion: 0.40
Nodes (4): Change note: role-based access with a per-access audit log, Show it live (about 3 minutes), Tests that prove it, The change we were given

### Community 188 - "ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer"
Cohesion: 1.00
Nodes (3): poll(), say(), wake()

## Knowledge Gaps
- **3 isolated node(s):** `vaqard-desktop`, `.isCaptured`, `PackageDescription`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1222 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **33 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_ops.py`, `ops.py`, `now_iso`, `Database`, `test_proofs.py`, `json`, `mount`, `Alerts`, `secrets`, `console.py`, `BreachKit`, `shamir.py`, `vaqard/main.py`, `crypto.py`, `test_llm_guard.py`, `hashlib`, `test_commercial.py`, `_serve`, `leaktrace.py`, `pathlib`, `test_accounts.py`, `write_master_secret`, `Changelog`, `Settings`, `test_approvals.py`, `kit.py`, `_client`, `RagSearch`, `test_audit_export.py`, `test_employee_upload.py`, `test_roles_permissions.py`?**
  _High betweenness centrality (0.070) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `create_app()` (e.g. with `AuditLog` and `LoginRefused`) actually correct?**
  _`create_app()` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `vaqard-desktop`, `.isCaptured`, `PackageDescription` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `useToast` be split into smaller, more focused modules?**
  _Cohesion score 0.06153846153846154 - nodes in this community are weakly interconnected._
- **Why does `Final-round changes: ready to switch on` connect `test_proofs.py` to `ops.py`, `now_iso`, `Database`, `create_app`, `secrets`, `docs/README.md`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Are the 42 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 42 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_ops.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07092198581560284 - nodes in this community are weakly interconnected._