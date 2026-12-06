# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 213 files · ~139,223 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 36 file(s) not represented in the graph (top: (none) 11, .xml 10, .ico 2)

## Summary
- 2386 nodes · 5738 edges · 138 communities (114 shown, 24 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 223 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `59c7d0ea`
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
- account_links.py
- test_rag.py
- api.ts
- web/package.json
- breach.py
- Kavach pricing research (4 Dec 2026)
- useAuth
- BrandCard.tsx
- vault.py
- User
- ops.py
- test_ops.py
- rag.py
- Proofs.tsx
- proofs.py
- now_iso
- Audit.tsx
- AuditLog
- visible_clause
- with
- write_master_secret
- Insights.tsx
- write_master_secret
- mobile/package.json
- kavach
- _serve
- Toast.tsx
- RagSearch
- tauri.conf.json
- auth.tsx
- crypto.py
- vault.py
- proofs.py
- test_screen_protect.py
- Kavach HTTP API (v1)
- test_leak_tracer.py
- write_master_secret
- DocLink.tsx
- test_progress.py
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
- test_approvals.py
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
- useToast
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
- CapacitorView
- ScreenGuardPlugin
- MainActivity.java
- access.py
- errors.py
- dsr.py
- Native apps and screenshot protection
- fastapi_testclient
- default.json
- CapacitorView.swift
- icons.ts
- Denied
- KavachBridgeViewController
- SceneDelegate
- Package.swift
- CapApp-SPM/README.md
- vaqard-desktop
- sitePages
- esc
- test_email_otp.py
- user_json
- pages.ts
- org.py
- test_access_audit.py
- audit_export.py
- take_approval
- test_split_recovery.py
- startTracking
- auth.py

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 196 edges
2. `Database` - 71 edges
3. `Settings` - 70 edges
4. `useAuth()` - 65 edges
5. `react` - 50 edges
6. `User` - 47 edges
7. `write_master_secret()` - 47 edges
8. `now_iso()` - 44 edges
9. `lucide-react` - 41 edges
10. `useToast()` - 38 edges

## Surprising Connections (you probably didn't know these)
- `What we changed` --references--> `visible_doc()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Documents` --references--> `view()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Audit (admin)` --references--> `audit_export()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (138 total, 24 thin omitted)

### Community 0 - "vault.py"
Cohesion: 0.12
Nodes (7): _default_key_file(), sniff_mime(), load_samples(), _safe_name(), store(), Stored, VaultError

### Community 1 - "plugin.ts"
Cohesion: 0.23
Nodes (6): vite@^8.4.1, SITE_JS, SitePage, FONTS, kavachSite(), vite

### Community 2 - "test_rag.py"
Cohesion: 0.05
Nodes (49): _int(), LlmGuard, redact(), Report, sanitize(), sub(), _shingles(), strip_injection() (+41 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.29
Nodes (8): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available()

### Community 4 - "react"
Cohesion: 0.06
Nodes (60): Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, tierOf(), Article, ARTICLES (+52 more)

### Community 5 - "create_app"
Cohesion: 0.08
Nodes (28): user_from_token(), create_app(), approve(), audit_verify(), can_upload(), client_ip(), config(), current_user() (+20 more)

### Community 6 - "PageHeader"
Cohesion: 0.10
Nodes (32): KDocument, CopyLinkButton(), copy(), copyText(), DocumentViewer(), download(), kindOf(), Preview (+24 more)

### Community 7 - "account_links.py"
Cohesion: 0.14
Nodes (19): ForgotBody, _now(), register(), check(), digest(), forgot(), invite(), issue() (+11 more)

### Community 8 - "test_rag.py"
Cohesion: 0.06
Nodes (42): NoQueryStrings, my_access(), _audit(), _demo(), test_access_log_drops_query_strings(), test_audit_details_mask_typed_secrets_ids_and_emails(), test_demo_password_never_reaches_the_browser(), test_demo_sign_in_is_off_outside_demo_mode() (+34 more)

### Community 9 - "api.ts"
Cohesion: 0.07
Nodes (38): Account, AppConfig, APPROVABLE, AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DemoLogin (+30 more)

### Community 10 - "web/package.json"
Cohesion: 0.07
Nodes (37): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, @tauri-apps/api@^2.13.0 (+29 more)

### Community 11 - "breach.py"
Cohesion: 0.14
Nodes (21): User, Database, lookup(), _bind_master_key(), open_request_count(), _all_passed(), compute(), _count() (+13 more)

### Community 12 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (39): App(), PAGES, OtpPending, useAuth(), ScreenTip(), HelpDialog(), openHelp(), AccountMenu() (+31 more)

### Community 13 - "useAuth"
Cohesion: 0.15
Nodes (17): Settings, _company(), otp_resend(), email_for(), session_or_code(), test_email(), check_setup(), device_trusted() (+9 more)

### Community 14 - "BrandCard.tsx"
Cohesion: 0.43
Nodes (6): AuditVerify, BrandCard(), Fact, useChainCheck(), useProtectionFacts(), formatTime()

### Community 15 - "vault.py"
Cohesion: 0.09
Nodes (22): CaptureEventBody, DeleteRequestBody, DemoLoginBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody (+14 more)

### Community 16 - "User"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 17 - "ops.py"
Cohesion: 0.13
Nodes (6): Event, EventBatch, register(), Ctx, register_all(), Quota

### Community 18 - "test_ops.py"
Cohesion: 0.05
Nodes (51): _accept_vaqard_names(), two_proportion_p(), audit(), client(), _exp(), login(), outbox(), reports() (+43 more)

### Community 19 - "rag.py"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_ENV, KAVACH_FEATURES, KAVACH_PUBLIC_URL (+23 more)

### Community 20 - "Proofs.tsx"
Cohesion: 0.19
Nodes (19): load_settings(), _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured() (+11 more)

### Community 21 - "proofs.py"
Cohesion: 0.12
Nodes (14): decrypt_file(), encrypt_file(), generate_master_secret(), _hkdf(), KeyRing, shannon_entropy(), WrappedKey, vault_proof() (+6 more)

### Community 22 - "now_iso"
Cohesion: 0.22
Nodes (16): now_iso(), can_open(), mount(), any_of(), approve_ticket(), apr_json(), ask_approval(), cancel_request() (+8 more)

### Community 23 - "Audit.tsx"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 24 - "AuditLog"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 25 - "visible_clause"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 26 - "with"
Cohesion: 0.05
Nodes (44): name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, name (+36 more)

### Community 27 - "write_master_secret"
Cohesion: 0.15
Nodes (8): read_master_secret(), write_master_secret(), client(), client(), test_setup_code_guards_a_public_fresh_install(), client(), client(), test_html_pages_get_a_strict_content_security_policy()

### Community 28 - "Insights.tsx"
Cohesion: 0.12
Nodes (28): post(), HELP_EVENT, KINDS, DataRequest, EVENT_NAME, ExperimentResult, ExperimentVariant, ops (+20 more)

### Community 29 - "write_master_secret"
Cohesion: 0.15
Nodes (5): Alerts, _env_int(), _iso(), _now(), Rules

### Community 30 - "mobile/package.json"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 31 - "kavach"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 32 - "_serve"
Cohesion: 0.14
Nodes (13): Architecture, Company, Configuration, Deployment, Development, Features, License, Quick start (+5 more)

### Community 33 - "Toast.tsx"
Cohesion: 0.12
Nodes (18): Decoy, DeletionRequest, DocTypeDef, InsiderAlert, SkeletonRows(), useDelayed(), Ctx, Kind (+10 more)

### Community 34 - "RagSearch"
Cohesion: 0.13
Nodes (4): chunks(), mask(), RagSearch, test_cache_keys_are_per_install()

### Community 35 - "tauri.conf.json"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 36 - "auth.tsx"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 37 - "crypto.py"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 38 - "vault.py"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 39 - "proofs.py"
Cohesion: 0.18
Nodes (15): check_second_factor(), throttle(), totp_enable(), totp_start(), _backup_hash(), code_at(), _keys(), match_step() (+7 more)

### Community 40 - "test_screen_protect.py"
Cohesion: 0.09
Nodes (25): allow_event(), client_platform(), event_detail(), get_mode(), refusal(), set_mode(), viewing_allowed(), capture_event() (+17 more)

### Community 41 - "Kavach HTTP API (v1)"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department(), test_lockout_after_five_failures_and_admin_reset_unlocks() (+2 more)

### Community 42 - "test_leak_tracer.py"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 43 - "write_master_secret"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 44 - "DocLink.tsx"
Cohesion: 0.51
Nodes (8): ask(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload(), upload()

### Community 45 - "test_progress.py"
Cohesion: 0.31
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 46 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 47 - "test_roles_permissions.py"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 48 - "ci.yml"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 49 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 50 - "tasks"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 51 - "react"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 52 - "_company"
Cohesion: 0.06
Nodes (36): concurrency, cancel-in-progress, group, DIGEST, IMAGE, env, name, permissions (+28 more)

### Community 53 - "audit"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 54 - "services"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 55 - "native.ts"
Cohesion: 0.13
Nodes (17): startNativeCaptureAudit(), ToastProvider(), initNative(), needsServer(), onNativeCapture(), ScreenGuard, ScreenGuardPlugin, setServer() (+9 more)

### Community 56 - "Search.tsx"
Cohesion: 0.17
Nodes (13): SearchMode, SearchResponse, SearchStatus, ScanBadge(), MODES, SearchEngine(), scopeLabel, EXAMPLES (+5 more)

### Community 57 - "Security note"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 58 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 59 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 60 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 61 - "keygen"
Cohesion: 0.25
Nodes (8): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (vaqard.vaquah.in), ₹0/month, Email sign-in codes, Signed image updates (once `release.yml` has run on main), Two-factor after the first deploy with it, Update

### Community 62 - "Architecture"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 63 - "on"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 64 - "api"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 65 - "json"
Cohesion: 0.16
Nodes (16): effective_approvals(), load_user(), by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick() (+8 more)

### Community 66 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 67 - "with"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 69 - "ocr.py"
Cohesion: 0.14
Nodes (18): _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload(), new_code() (+10 more)

### Community 70 - "Architecture"
Cohesion: 0.13
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 71 - "visible_clause"
Cohesion: 0.29
Nodes (6): visible_clause(), search(), _snippet(), safe_snippet(), search(), test_snippet_escapes_html()

### Community 72 - "on"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 73 - "Master plan"
Cohesion: 0.16
Nodes (16): recovery_key(), split_recovery_kit(), master_key_id(), _checksum(), combine(), decode(), _div(), encode() (+8 more)

### Community 74 - "load_user_or_401"
Cohesion: 0.24
Nodes (11): issue_token(), change_password(), finish_sign_in(), load_user_or_401(), otp_verify(), session(), totp_disable(), totp_required() (+3 more)

### Community 75 - "formatDate"
Cohesion: 0.08
Nodes (41): AccessEntry, ApprovalTicket, asList(), AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, qs() (+33 more)

### Community 76 - "rag.py"
Cohesion: 0.09
Nodes (6): _float(), _int(), _key(), LoadMeter, RagConfig, TTLCache

### Community 77 - "sales.py"
Cohesion: 0.11
Nodes (10): ExpEvent, register(), list_results(), record(), results(), client_ip(), Lead, _line() (+2 more)

### Community 78 - "Layout.tsx"
Cohesion: 0.27
Nodes (15): alerts(), _client(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once() (+7 more)

### Community 79 - "test_audit_export.py"
Cohesion: 0.38
Nodes (7): client(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 80 - "test_approvals.py"
Cohesion: 0.26
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 81 - "Roles"
Cohesion: 0.25
Nodes (7): image, pull_policy, image, pull_policy, services, kavach, keygen

### Community 82 - "Vaqard HTTP API (v1)"
Cohesion: 0.09
Nodes (23): upload_request(), delete_request(), email_upload_request(), run(), proofs_run(), view(), Approval rules and tickets, Audit (admin) (+15 more)

### Community 83 - "GeminiQueryEmbedder"
Cohesion: 0.40
Nodes (10): _client(), _enrol(), _h(), test_admin_must_enrol_before_anything_else(), test_another_admin_resets_a_lost_phone(), test_employees_are_not_forced_and_can_opt_in(), test_off_switch_keeps_the_old_flow(), test_rfc6238_reference_vector() (+2 more)

### Community 85 - "main.rs"
Cohesion: 0.20
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 86 - "Package.swift"
Cohesion: 0.35
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 87 - "useToast"
Cohesion: 0.12
Nodes (18): api, ApiError, LABEL, MyDataCard(), saveBlob(), useToast(), TwoFactorCard(), TwoFactorSetup() (+10 more)

### Community 88 - "pnpm-workspace.yaml"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 89 - "app/build.gradle"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 91 - "seed.py"
Cohesion: 0.24
Nodes (4): take_approval(), _insert_role(), seed_config(), seed_people()

### Community 93 - "desktop/package.json"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 95 - "test_approvals.py"
Cohesion: 0.47
Nodes (8): last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection(), up()

### Community 96 - "lib.rs"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 97 - "People"
Cohesion: 0.33
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 98 - "CapacitorView"
Cohesion: 0.25
Nodes (3): CapacitorApp, .body, CapacitorView

### Community 101 - "access.py"
Cohesion: 0.14
Nodes (18): all_roles(), approval_problems(), can_assign(), lockout_problem(), problems(), rank_of(), role_json(), role_row() (+10 more)

### Community 102 - "errors.py"
Cohesion: 0.09
Nodes (15): capture(), clean(), ClientError, register(), client_error(), scrub(), start(), _walk() (+7 more)

### Community 103 - "dsr.py"
Cohesion: 0.17
Nodes (11): EraseBody, register(), ask(), close_requests(), employee(), erase(), export(), reject() (+3 more)

### Community 104 - "Native apps and screenshot protection"
Cohesion: 0.29
Nodes (6): Build locally, Identity (rename here), Native apps and screenshot protection, Screenshot protection by platform, Server side (`KAVACH_FEATURES=screen_protect`), Test on real devices before a release

### Community 105 - "fastapi_testclient"
Cohesion: 0.47
Nodes (3): _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app()

### Community 106 - "default.json"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 107 - "CapacitorView.swift"
Cohesion: 0.47
Nodes (3): Capacitor, SwiftUI, UIKit

### Community 108 - "icons.ts"
Cohesion: 0.40
Nodes (4): react-dom@^19.3.1, cache, ICONS, react-dom

### Community 127 - "sitePages"
Cohesion: 0.24
Nodes (22): btn(), contact(), ctaBand(), disclosure(), download(), faq(), featureCard(), featurePage() (+14 more)

### Community 129 - "esc"
Cohesion: 0.16
Nodes (19): icon(), CSS_PATH, current(), ESC, esc(), JS_PATH, JSON_LD, megaMenu() (+11 more)

### Community 130 - "test_email_otp.py"
Cohesion: 0.21
Nodes (8): _features(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 131 - "user_json"
Cohesion: 0.24
Nodes (15): _check_approvals(), _check_dept(), _check_role(), create_employee(), create_user(), _employee_exists(), list_users(), me() (+7 more)

### Community 134 - "pages.ts"
Cohesion: 0.16
Nodes (17): FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE, IconName (+9 more)

### Community 135 - "org.py"
Cohesion: 0.08
Nodes (11): AckBody, DecoyBody, routes(), WatchedAuditLog, AuditLog, _entry_hash(), ApprovalBody, OrderBody (+3 more)

### Community 136 - "test_access_audit.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 139 - "audit_export.py"
Cohesion: 0.24
Nodes (4): build_xlsx(), outcome_of(), _text(), audit_export()

### Community 140 - "take_approval"
Cohesion: 0.33
Nodes (6): list_documents(), retype(), upload(), visible_doc(), _doc_json(), open_request()

### Community 141 - "test_split_recovery.py"
Cohesion: 0.33
Nodes (3): _client(), test_split_kit_download_confirm_and_offline_rebuild(), test_split_kit_off_by_default()

### Community 143 - "startTracking"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 144 - "auth.py"
Cohesion: 0.15
Nodes (5): authenticate(), LoginRefused, demo_login(), login(), masked_name()

## Knowledge Gaps
- **3 isolated node(s):** `PackageDescription`, `vaqard-desktop`, `.isCaptured`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 833 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `vault.py`, `test_email_otp.py`, `user_json`, `Documents.tsx`, `test_rag.py`, `org.py`, `test_rag.py`, `account_links.py`, `test_access_audit.py`, `audit_export.py`, `breach.py`, `useAuth`, `take_approval`, `vault.py`, `auth.py`, `ops.py`, `test_ops.py`, `test_split_recovery.py`, `Proofs.tsx`, `proofs.py`, `now_iso`, `write_master_secret`, `write_master_secret`, `RagSearch`, `proofs.py`, `test_screen_protect.py`, `Kavach HTTP API (v1)`, `DocLink.tsx`, `test_progress.py`, `json`, `ocr.py`, `Architecture`, `visible_clause`, `on`, `Master plan`, `load_user_or_401`, `Layout.tsx`, `test_audit_export.py`, `Vaqard HTTP API (v1)`, `GeminiQueryEmbedder`, `Package.swift`, `seed.py`, `test_approvals.py`, `access.py`, `errors.py`, `dsr.py`, `fastapi_testclient`?**
  _High betweenness centrality (0.115) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `create_app()` (e.g. with `LoginRefused` and `User`) actually correct?**
  _`create_app()` has 7 INFERRED edges - model-reasoned connections that need verification._
- **What connects `PackageDescription`, `vaqard-desktop`, `.isCaptured` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `vault.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1168091168091168 - nodes in this community are weakly interconnected._
- **Why does `AppDelegate` connect `.application` to `CapacitorView.swift`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Are the 27 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 27 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_rag.py` be split into smaller, more focused modules?**
  _Cohesion score 0.054901960784313725 - nodes in this community are weakly interconnected._