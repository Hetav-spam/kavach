# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 211 files · ~138,269 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 36 file(s) not represented in the graph (top: (none) 11, .xml 10, .ico 2)

## Summary
- 2365 nodes · 5690 edges · 146 communities (117 shown, 29 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 244 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e5fc8e93`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- vault.py
- layout.ts
- test_rag.py
- Documents.tsx
- react
- create_app
- PageHeader
- account_links.py
- test_rag.py
- RagSearch
- web/package.json
- breach.py
- Kavach pricing research (4 Dec 2026)
- useAuth
- formatDate
- vault.py
- User
- User
- main.py
- rag.py
- Proofs.tsx
- proofs.py
- now_iso
- Audit.tsx
- AuditLog
- visible_clause
- with
- Settings
- Insights.tsx
- write_master_secret
- mobile/package.json
- kavach
- _serve
- LlmGuard
- RagSearch
- tauri.conf.json
- auth.tsx
- crypto.py
- vault.py
- proofs.py
- _serve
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
- test_ops.py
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
- rag.py
- on
- Master plan
- load_user
- useToast
- .__init__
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
- CapApp-SPM/README.md
- pnpm-workspace.yaml
- app/build.gradle
- ProtectedHostViewController
- Database
- .application
- desktop/package.json
- test_cache_keys_are_per_install
- test_approvals.py
- lib.rs
- router.ts
- CapacitorView
- ScreenGuardPlugin
- MainActivity.java
- access.py
- errors.py
- dsr.py
- Native apps and screenshot protection
- GeminiQueryEmbedder
- default.json
- CapacitorView.swift
- sanitize
- fake_gemini
- KavachBridgeViewController
- test_local_redis_gets_hashed_key_and_sealed_value
- SceneDelegate
- verhoeff_ok
- Package.swift
- CapApp-SPM/README.md
- vaqard-desktop
- sitePages
- ops.py
- esc
- test_email_otp.py
- user_json
- load_demo.py
- test_screen_protect.py
- pages.ts
- alerts.py
- test_access_audit.py
- crypto.py
- test_cache_keys_are_per_install
- audit_export.py
- take_approval
- test_split_recovery.py
- Quota
- startTracking
- LoginRefused
- _default_key_file

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 190 edges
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
- `Commercial features (ported from Invaq, 6 Dec 2026; `apps/api/kavach/ops.py`)` --references--> `scrub()`  [INFERRED]
  docs/API.md → apps/api/kavach/errors.py
- `Upload requests` --references--> `upload_request()`  [INFERRED]
  docs/API.md → apps/api/kavach/mailer.py
- `What we changed` --references--> `visible_doc()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (146 total, 29 thin omitted)

### Community 0 - "vault.py"
Cohesion: 0.18
Nodes (13): by_gemini(), by_ollama(), Classification, classify(), _pick(), _prompt(), redact(), sniff_mime() (+5 more)

### Community 1 - "layout.ts"
Cohesion: 0.10
Nodes (22): vitest@^5.1.2, EVENT_NAME, SITE_JS, CSS_PATH, ESC, JS_PATH, JSON_LD, NAV (+14 more)

### Community 2 - "test_rag.py"
Cohesion: 0.21
Nodes (23): _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_poisoned_document_cannot_steer_the_model(), _client() (+15 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.29
Nodes (8): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available()

### Community 4 - "react"
Cohesion: 0.08
Nodes (46): tierOf(), Article, ARTICLES, runs(), findAnchor(), focusGuideButton(), Place, place() (+38 more)

### Community 5 - "create_app"
Cohesion: 0.08
Nodes (25): create_app(), approve(), client_ip(), config(), create_type(), dashboard(), _decide(), feature() (+17 more)

### Community 6 - "PageHeader"
Cohesion: 0.09
Nodes (32): SearchResponse, VaultProof, ScanBadge(), TypeBadge(), CopyLinkButton(), DocumentViewer(), download(), kindOf() (+24 more)

### Community 7 - "account_links.py"
Cohesion: 0.11
Nodes (17): ForgotBody, _now(), register(), check(), digest(), forgot(), invite(), issue() (+9 more)

### Community 8 - "test_rag.py"
Cohesion: 0.08
Nodes (33): my_access(), docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes() (+25 more)

### Community 9 - "RagSearch"
Cohesion: 0.06
Nodes (57): AccessEntry, api, ApiError, AppConfig, APPROVABLE, asList(), AUDIT_ACTIONS, AuditEntry (+49 more)

### Community 10 - "web/package.json"
Cohesion: 0.07
Nodes (38): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, react-dom@^19.3.1 (+30 more)

### Community 11 - "breach.py"
Cohesion: 0.17
Nodes (16): my_progress(), _all_passed(), compute(), _count(), _first(), health_for(), _longest_run(), milestones_for() (+8 more)

### Community 12 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (33): App(), PAGES, useAuth(), MyDataCard(), HelpDialog(), Layout(), useNav(), ShieldIcon() (+25 more)

### Community 13 - "useAuth"
Cohesion: 0.20
Nodes (11): otp_resend(), email_for(), device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend() (+3 more)

### Community 14 - "formatDate"
Cohesion: 0.10
Nodes (30): AuditVerify, Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, BrandCard(), Fact (+22 more)

### Community 15 - "vault.py"
Cohesion: 0.13
Nodes (20): CaptureEventBody, DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody, OtpResendBody (+12 more)

### Community 16 - "User"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 17 - "User"
Cohesion: 0.09
Nodes (13): Event, EventBatch, register(), issue_token(), User, visible_clause(), ApprovalBody, Denied (+5 more)

### Community 18 - "main.py"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 19 - "rag.py"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_ENV, KAVACH_FEATURES, KAVACH_PUBLIC_URL (+23 more)

### Community 20 - "Proofs.tsx"
Cohesion: 0.19
Nodes (19): load_settings(), _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured() (+11 more)

### Community 21 - "proofs.py"
Cohesion: 0.12
Nodes (14): by_rules(), decrypt_file(), encrypt_file(), generate_master_secret(), _hkdf(), KeyRing, WrappedKey, _result() (+6 more)

### Community 22 - "now_iso"
Cohesion: 0.17
Nodes (20): now_iso(), can_open(), mount(), any_of(), approve_ticket(), apr_json(), ask_approval(), cancel_request() (+12 more)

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

### Community 27 - "Settings"
Cohesion: 0.14
Nodes (15): Settings, write_master_secret(), client(), client(), test_setup_code_guards_a_public_fresh_install(), client(), client(), client() (+7 more)

### Community 28 - "Insights.tsx"
Cohesion: 0.14
Nodes (25): post(), tokenStore, LABEL, HELP_EVENT, KINDS, DataRequest, ExperimentResult, ExperimentVariant (+17 more)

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

### Community 33 - "LlmGuard"
Cohesion: 0.16
Nodes (9): _int(), LlmGuard, Report, _shingles(), strip_injection(), _transport(), _guard(), test_injection_text_in_documents_is_cut() (+1 more)

### Community 34 - "RagSearch"
Cohesion: 0.15
Nodes (4): chunks(), _key(), mask(), RagSearch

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
Cohesion: 0.19
Nodes (13): check_second_factor(), throttle(), totp_enable(), totp_start(), _backup_hash(), _keys(), new_backup_codes(), new_secret() (+5 more)

### Community 40 - "_serve"
Cohesion: 0.16
Nodes (13): allow_event(), client_platform(), event_detail(), get_mode(), refusal(), set_mode(), viewing_allowed(), capture_event() (+5 more)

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
Cohesion: 0.14
Nodes (21): Shield, SHIELD_TEXT, startNativeCaptureAudit(), useScreenGuard(), initNative(), isNativeApp(), nativePlatform(), needsServer() (+13 more)

### Community 56 - "test_ops.py"
Cohesion: 0.15
Nodes (23): _accept_vaqard_names(), two_proportion_p(), audit(), client(), _exp(), login(), outbox(), reports() (+15 more)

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
Cohesion: 0.12
Nodes (5): WatchedAuditLog, AuditLog, _entry_hash(), routes(), load_samples()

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
Cohesion: 0.20
Nodes (4): BreachKit, IncidentBody, IncidentPatch, _utc()

### Community 71 - "rag.py"
Cohesion: 0.11
Nodes (8): mask_ids(), _snippet(), safe_snippet(), search(), to_fts_query(), test_fts_query_is_safe(), test_mask_ids(), test_snippet_escapes_html()

### Community 72 - "on"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 73 - "Master plan"
Cohesion: 0.17
Nodes (16): recovery_key(), split_recovery_kit(), master_key_id(), _checksum(), combine(), decode(), _div(), encode() (+8 more)

### Community 74 - "load_user"
Cohesion: 0.12
Nodes (21): effective_approvals(), authenticate(), load_user(), user_from_token(), can_upload(), change_password(), current_user(), finish_sign_in() (+13 more)

### Community 75 - "useToast"
Cohesion: 0.07
Nodes (51): Account, ApprovalTicket, auditOutcome(), Decoy, InsiderAlert, KDocument, ACTION_GROUP, ActionBadge() (+43 more)

### Community 76 - ".__init__"
Cohesion: 0.19
Nodes (4): _float(), _int(), LoadMeter, RagConfig

### Community 77 - "sales.py"
Cohesion: 0.11
Nodes (10): ExpEvent, register(), list_results(), record(), results(), client_ip(), Lead, _line() (+2 more)

### Community 78 - "Layout.tsx"
Cohesion: 0.28
Nodes (14): alerts(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once(), test_bulk_access_alert_fires_once_per_window() (+6 more)

### Community 79 - "test_audit_export.py"
Cohesion: 0.54
Nodes (6): export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 80 - "test_approvals.py"
Cohesion: 0.26
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 81 - "Roles"
Cohesion: 0.25
Nodes (7): image, pull_policy, image, pull_policy, services, kavach, keygen

### Community 82 - "Vaqard HTTP API (v1)"
Cohesion: 0.08
Nodes (26): upload_request(), audit_export(), _company(), delete_request(), email_upload_request(), run(), proofs_run(), test_email() (+18 more)

### Community 83 - "GeminiQueryEmbedder"
Cohesion: 0.32
Nodes (12): code_at(), match_step(), _client(), _enrol(), _h(), test_admin_must_enrol_before_anything_else(), test_another_admin_resets_a_lost_phone(), test_employees_are_not_forced_and_can_opt_in() (+4 more)

### Community 85 - "main.rs"
Cohesion: 0.20
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 86 - "Package.swift"
Cohesion: 0.35
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 87 - "CapApp-SPM/README.md"
Cohesion: 0.23
Nodes (11): Incident, saveBlob(), exportExcel(), Incidents(), fail(), report(), saveMitigation(), submit() (+3 more)

### Community 88 - "pnpm-workspace.yaml"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 89 - "app/build.gradle"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 91 - "Database"
Cohesion: 0.13
Nodes (10): Database, lookup(), _bind_master_key(), audit_verify(), open_request(), open_request_count(), seen_today(), _insert_role() (+2 more)

### Community 93 - "desktop/package.json"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 95 - "test_approvals.py"
Cohesion: 0.47
Nodes (8): last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection(), up()

### Community 96 - "lib.rs"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 97 - "router.ts"
Cohesion: 0.26
Nodes (9): AuditOutcome, copy(), copyText(), DocLink(), State, docIdFromHash(), docLink(), navigate() (+1 more)

### Community 98 - "CapacitorView"
Cohesion: 0.25
Nodes (3): CapacitorApp, .body, CapacitorView

### Community 101 - "access.py"
Cohesion: 0.17
Nodes (14): all_roles(), approval_problems(), can_assign(), lockout_problem(), problems(), rank_of(), role_json(), role_row() (+6 more)

### Community 102 - "errors.py"
Cohesion: 0.15
Nodes (10): capture(), clean(), ClientError, register(), client_error(), scrub(), start(), _walk() (+2 more)

### Community 103 - "dsr.py"
Cohesion: 0.17
Nodes (12): hash_password(), EraseBody, register(), ask(), close_requests(), employee(), erase(), export() (+4 more)

### Community 104 - "Native apps and screenshot protection"
Cohesion: 0.29
Nodes (6): Build locally, Identity (rename here), Native apps and screenshot protection, Screenshot protection by platform, Server side (`KAVACH_FEATURES=screen_protect`), Test on real devices before a release

### Community 106 - "default.json"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 107 - "CapacitorView.swift"
Cohesion: 0.47
Nodes (3): Capacitor, SwiftUI, UIKit

### Community 108 - "sanitize"
Cohesion: 0.40
Nodes (3): sanitize(), sub(), test_pii_is_masked_and_masking_is_stable()

### Community 109 - "fake_gemini"
Cohesion: 0.40
Nodes (3): fake_gemini(), fake_transport(), _vec()

### Community 114 - "verhoeff_ok"
Cohesion: 0.67
Nodes (3): aadhaar(), verhoeff_ok(), _aadhaar()

### Community 127 - "sitePages"
Cohesion: 0.26
Nodes (18): contact(), ctaBand(), disclosure(), download(), faq(), featureCard(), featurePage(), featuresIndex() (+10 more)

### Community 128 - "ops.py"
Cohesion: 0.14
Nodes (6): check_setup(), Ctx, register_all(), register(), open_ticket(), Ticket

### Community 129 - "esc"
Cohesion: 0.23
Nodes (16): icon(), current(), esc(), megaMenu(), siteNav(), btn(), home(), md() (+8 more)

### Community 130 - "test_email_otp.py"
Cohesion: 0.19
Nodes (9): _features(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in() (+1 more)

### Community 131 - "user_json"
Cohesion: 0.24
Nodes (15): _check_approvals(), _check_dept(), _check_role(), create_employee(), create_user(), _employee_exists(), list_users(), me() (+7 more)

### Community 133 - "test_screen_protect.py"
Cohesion: 0.31
Nodes (11): client(), first_doc(), last(), login(), make(), set_mode(), test_apps_mode_refuses_the_browser_with_audit(), test_capture_attempts_are_audited_with_the_document_only_if_visible() (+3 more)

### Community 134 - "pages.ts"
Cohesion: 0.24
Nodes (12): FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE, cache (+4 more)

### Community 135 - "alerts.py"
Cohesion: 0.16
Nodes (3): AckBody, DecoyBody, routes()

### Community 136 - "test_access_audit.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 138 - "test_cache_keys_are_per_install"
Cohesion: 0.20
Nodes (6): _owners(), _payslips(), test_cache_is_never_shared_between_people_with_the_same_role(), test_cache_keys_are_per_install(), test_demo_regression_name_of_other_employee_lists_nothing(), test_semantic_only_hits_need_min_similarity()

### Community 139 - "audit_export.py"
Cohesion: 0.28
Nodes (3): build_xlsx(), outcome_of(), _text()

### Community 140 - "take_approval"
Cohesion: 0.31
Nodes (8): list_documents(), retype(), search(), upload(), vault_proof(), visible_doc(), _doc_json(), take_approval()

### Community 141 - "test_split_recovery.py"
Cohesion: 0.33
Nodes (3): _client(), test_split_kit_download_confirm_and_offline_rebuild(), test_split_kit_off_by_default()

### Community 143 - "startTracking"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

## Knowledge Gaps
- **3 isolated node(s):** `PackageDescription`, `vaqard-desktop`, `.isCaptured`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 826 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **29 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `ops.py`, `test_email_otp.py`, `user_json`, `Documents.tsx`, `load_demo.py`, `test_rag.py`, `alerts.py`, `account_links.py`, `crypto.py`, `test_rag.py`, `audit_export.py`, `take_approval`, `breach.py`, `useAuth`, `vault.py`, `LoginRefused`, `User`, `Quota`, `test_split_recovery.py`, `Proofs.tsx`, `proofs.py`, `now_iso`, `Settings`, `write_master_secret`, `test_screen_protect.py`, `RagSearch`, `proofs.py`, `_serve`, `Kavach HTTP API (v1)`, `DocLink.tsx`, `test_access_audit.py`, `test_progress.py`, `test_ops.py`, `json`, `ocr.py`, `Architecture`, `rag.py`, `on`, `Master plan`, `load_user`, `Layout.tsx`, `test_audit_export.py`, `Vaqard HTTP API (v1)`, `GeminiQueryEmbedder`, `Package.swift`, `Database`, `test_approvals.py`, `access.py`, `dsr.py`?**
  _High betweenness centrality (0.099) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `create_app()` (e.g. with `LoginRefused` and `User`) actually correct?**
  _`create_app()` has 8 INFERRED edges - model-reasoned connections that need verification._
- **What connects `PackageDescription`, `vaqard-desktop`, `.isCaptured` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `layout.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.10160427807486631 - nodes in this community are weakly interconnected._
- **Why does `AppDelegate` connect `.application` to `CapacitorView.swift`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Are the 42 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 42 INFERRED edges - model-reasoned connections that need verification._
- **Should `react` be split into smaller, more focused modules?**
  _Cohesion score 0.07617051013277429 - nodes in this community are weakly interconnected._