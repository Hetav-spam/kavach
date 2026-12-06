# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 244 files · ~150,699 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 36 file(s) not represented in the graph (top: (none) 11, .xml 10, .ico 2)

## Summary
- 2554 nodes · 5983 edges · 147 communities (124 shown, 23 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 228 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d10475f8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- useToast
- test_ops.py
- Layout.tsx
- Documents.tsx
- now_iso
- create_app
- errors.py
- account_links.py
- test_proofs.py
- api.ts
- create_app
- Upload.tsx
- otp.py
- alerts.py
- adr/README.md
- api.ts
- native.ts
- Settings
- register
- layout.ts
- shamir.py
- useAuth
- test_roles_permissions.py
- main.py
- docs/README.md
- environment
- analyze
- update_user
- test_rag.py
- Insights.tsx
- leaktrace.py
- llm_guard.py
- ADR-0002: SQLite + FTS5 as the only database
- Vaqard HTTP API (v1)
- mobile/package.json
- BreachKit
- docs/README.md
- RagSearch
- test_commercial.py
- tauri.conf.json
- test_screen_protect.py
- sitePages
- session_or_code
- package.json
- test_screen_protect.py
- dsr.py
- User
- rag.py
- test_leak_tracer.py
- compilerOptions
- caddy
- test_two_factor.py
- esc
- access.py
- pages.ts
- Native apps and screenshot protection
- totp.py
- test_accounts.py
- updates
- README.md
- account_links.py
- .__init__
- io
- Changelog
- test_email_otp.py
- vault.py
- Contributing to Vaqard
- redis
- kavach
- ocr.py
- test_approvals.py
- rag.py
- _client
- desktop/package.json
- .application
- steps
- scripts
- ops.py
- test_audit_export.py
- test_employee_upload.py
- lib.rs
- Security note
- ci.yml
- How it works, in diagrams
- tasks
- CapacitorView
- ScreenGuardPlugin
- test_roles_permissions.py
- Demo runbook (finale, 5 Dec 2026)
- json
- Release and roll back an install
- Upload.tsx
- oracle-cloud-init.yaml
- Launch checklist: everything before Kavach goes to a paying company
- audit
- services
- keygen
- api
- GeminiQueryEmbedder
- default.json
- CapacitorView.swift
- startTracking
- Release and roll back an install
- now_iso
- Data map (DPDP Act 2023, DPDP Rules 2025)
- Standout features for commercial Kavach (6 Dec 2026)
- Kavach vs Invaq: production gap review (4 Dec 2026)
- CapacitorApp
- Vaqard documentation
- with
- Incident response
- ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo
- Changelog
- ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints
- ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none
- ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM
- ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero
- Back up and restore an install
- pages.ts
- ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default
- ADR-0008: Company-defined role ladder and permission matrix, no built-in admin
- SceneDelegate
- ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM
- ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback
- ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero
- ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`
- Database
- CapApp-SPM/README.md
- ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)
- Change note: role-based access with a per-access audit log
- capacitor.build.gradle
- Owner setup guide
- capacitor.settings.gradle
- Master key: Recovery Kit, split shares and wrong-key starts
- variables.gradle
- RateLimiter
- verhoeff_ok
- Trace

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 198 edges
2. `Database` - 71 edges
3. `Settings` - 70 edges
4. `useAuth()` - 65 edges
5. `react` - 50 edges
6. `User` - 47 edges
7. `write_master_secret()` - 47 edges
8. `now_iso()` - 45 edges
9. `lucide-react` - 41 edges
10. `useToast()` - 38 edges

## Surprising Connections (you probably didn't know these)
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Data model (SQLite, one file)` --references--> `doc_types()`  [INFERRED]
  docs/ARCHITECTURE.md → apps/api/kavach/vault.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `store()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/vault.py
- `Final-round changes: ready to switch on` --references--> `test_mask_ids()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/tests/test_units.py

## Import Cycles
- None detected.

## Communities (147 total, 23 thin omitted)

### Community 0 - "useToast"
Cohesion: 0.06
Nodes (28): How the numbers are built, Pricing (current proposal), margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing (+20 more)

### Community 1 - "test_ops.py"
Cohesion: 0.16
Nodes (9): _int(), LlmGuard, Report, _shingles(), strip_injection(), _transport(), _guard(), test_injection_text_in_documents_is_cut() (+1 more)

### Community 2 - "Layout.tsx"
Cohesion: 0.15
Nodes (29): _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_pii_is_masked_and_masking_is_stable(), test_poisoned_document_cannot_steer_the_model() (+21 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.32
Nodes (8): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available()

### Community 4 - "now_iso"
Cohesion: 0.08
Nodes (38): tierOf(), RoleBadge(), findAnchor(), focusGuideButton(), Place, place(), ScreenTip(), done() (+30 more)

### Community 5 - "create_app"
Cohesion: 0.08
Nodes (25): create_app(), approve(), audit_verify(), can_upload(), client_ip(), create_type(), current_user(), dashboard() (+17 more)

### Community 6 - "errors.py"
Cohesion: 0.09
Nodes (35): KDocument, ACTION_GROUP, ScanBadge(), TypeBadge(), BrandCard(), Fact, useChainCheck(), useProtectionFacts() (+27 more)

### Community 7 - "account_links.py"
Cohesion: 0.10
Nodes (27): ForgotBody, _now(), register(), check(), digest(), forgot(), invite(), issue() (+19 more)

### Community 8 - "test_proofs.py"
Cohesion: 0.08
Nodes (32): NoQueryStrings, my_access(), _audit(), _demo(), test_access_log_drops_query_strings(), test_audit_details_mask_typed_secrets_ids_and_emails(), test_demo_password_never_reaches_the_browser(), test_demo_sign_in_is_off_outside_demo_mode() (+24 more)

### Community 9 - "api.ts"
Cohesion: 0.06
Nodes (42): AccessEntry, Account, AppConfig, asList(), AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS() (+34 more)

### Community 10 - "create_app"
Cohesion: 0.06
Nodes (39): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, react-dom@^19.3.1 (+31 more)

### Community 11 - "Upload.tsx"
Cohesion: 0.12
Nodes (20): User, visible_clause(), lookup(), Denied, _all_passed(), compute(), _count(), _first() (+12 more)

### Community 12 - "otp.py"
Cohesion: 0.07
Nodes (42): api, ApiError, App(), PAGES, OtpPending, useAuth(), MyDataCard(), Layout() (+34 more)

### Community 13 - "alerts.py"
Cohesion: 0.12
Nodes (14): deliver(), send(), session_or_code(), test_email(), device_trusted(), _digest(), _mail_code(), mask_email() (+6 more)

### Community 14 - "adr/README.md"
Cohesion: 0.07
Nodes (21): ADR-0002: SQLite + FTS5 as the only database, Consequences, Context, Decision, ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519, Consequences, Context, Decision (+13 more)

### Community 15 - "api.ts"
Cohesion: 0.07
Nodes (27): authenticate(), LoginRefused, CaptureEventBody, demo_login(), login(), DeleteRequestBody, DemoLoginBody, EmployeeBody (+19 more)

### Community 16 - "native.ts"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 17 - "Settings"
Cohesion: 0.14
Nodes (12): _default_key_file(), Settings, write_master_secret(), app_link(), check_setup(), crypto_shred(), client(), test_setup_code_guards_a_public_fresh_install() (+4 more)

### Community 18 - "register"
Cohesion: 0.13
Nodes (27): _accept_vaqard_names(), list_results(), results(), two_proportion_p(), audit(), client(), _exp(), login() (+19 more)

### Community 19 - "layout.ts"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_ENV, KAVACH_FEATURES, KAVACH_PUBLIC_URL (+23 more)

### Community 20 - "shamir.py"
Cohesion: 0.18
Nodes (19): load_settings(), _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured() (+11 more)

### Community 21 - "useAuth"
Cohesion: 0.11
Nodes (11): generate_master_secret(), _hkdf(), KeyRing, read_master_secret(), shannon_entropy(), WrappedKey, open_plaintext(), test_other_master_cannot_unwrap() (+3 more)

### Community 22 - "test_roles_permissions.py"
Cohesion: 0.20
Nodes (10): client(), last(), person(), _settings(), test_company_cannot_lock_itself_out(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited() (+2 more)

### Community 23 - "main.py"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 24 - "docs/README.md"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 25 - "environment"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 26 - "analyze"
Cohesion: 0.05
Nodes (44): name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, name (+36 more)

### Community 27 - "update_user"
Cohesion: 0.24
Nodes (15): _check_approvals(), _check_dept(), _check_role(), create_employee(), create_user(), _employee_exists(), list_users(), me() (+7 more)

### Community 28 - "test_rag.py"
Cohesion: 0.10
Nodes (30): post(), LABEL, ForgotPassword(), HELP_EVENT, HelpDialog(), KINDS, DataRequest, ExperimentResult (+22 more)

### Community 29 - "Insights.tsx"
Cohesion: 0.08
Nodes (9): AckBody, Alerts, DecoyBody, _env_int(), _iso(), _now(), routes(), Rules (+1 more)

### Community 30 - "leaktrace.py"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 31 - "llm_guard.py"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 32 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.14
Nodes (13): Architecture, Company, Configuration, Deployment, Development, Features, License, Quick start (+5 more)

### Community 33 - "Vaqard HTTP API (v1)"
Cohesion: 0.06
Nodes (50): APPROVABLE, ApprovalTicket, AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, AuditVerify, Decoy (+42 more)

### Community 34 - "mobile/package.json"
Cohesion: 0.15
Nodes (4): chunks(), _key(), mask(), RagSearch

### Community 35 - "BreachKit"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 36 - "docs/README.md"
Cohesion: 0.14
Nodes (11): graphify (repo knowledge graph), Working on this repo, Chat log, Master prompt (owner's brief), Back up and restore an install, Data backup (manual), Key, Restore drill (+3 more)

### Community 37 - "RagSearch"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 38 - "test_commercial.py"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 39 - "tauri.conf.json"
Cohesion: 0.18
Nodes (15): check_second_factor(), throttle(), totp_enable(), totp_start(), _backup_hash(), code_at(), _keys(), match_step() (+7 more)

### Community 40 - "test_screen_protect.py"
Cohesion: 0.09
Nodes (25): allow_event(), client_platform(), event_detail(), get_mode(), refusal(), set_mode(), viewing_allowed(), capture_event() (+17 more)

### Community 41 - "sitePages"
Cohesion: 0.27
Nodes (11): client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department() (+3 more)

### Community 42 - "session_or_code"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 43 - "package.json"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 44 - "test_screen_protect.py"
Cohesion: 0.38
Nodes (9): ask(), client(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload() (+1 more)

### Community 45 - "dsr.py"
Cohesion: 0.31
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 46 - "User"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 47 - "rag.py"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 48 - "test_leak_tracer.py"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 49 - "compilerOptions"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 50 - "caddy"
Cohesion: 0.25
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 51 - "test_two_factor.py"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 52 - "esc"
Cohesion: 0.06
Nodes (36): concurrency, cancel-in-progress, group, DIGEST, IMAGE, env, name, permissions (+28 more)

### Community 53 - "access.py"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 54 - "pages.ts"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 55 - "Native apps and screenshot protection"
Cohesion: 0.12
Nodes (22): Shield, SHIELD_TEXT, startNativeCaptureAudit(), useScreenGuard(), initNative(), isNativeApp(), nativePlatform(), needsServer() (+14 more)

### Community 56 - "totp.py"
Cohesion: 0.19
Nodes (13): _company(), config(), email_upload_request(), run(), otp_resend(), email_for(), recovery_key(), recovery_key_confirm() (+5 more)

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

### Community 61 - ".__init__"
Cohesion: 0.25
Nodes (8): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (vaqard.vaquah.in), ₹0/month, Email sign-in codes, Signed image updates (once `release.yml` has run on main), Two-factor after the first deploy with it, Update

### Community 62 - "io"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 63 - "Changelog"
Cohesion: 0.12
Nodes (12): 2026-12-04: v1, 2026-12-05 / 06: finale and first production install, 2026-12-06: commercial release (merged 6 Dec 23:03 IST to 7 Dec 02:22 IST), 2026-12-07: security follow-ups, Changelog, Unreleased (open PRs), Future updates (roadmap), Not planned (+4 more)

### Community 64 - "test_email_otp.py"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 65 - "vault.py"
Cohesion: 0.08
Nodes (22): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), encrypt_file() (+14 more)

### Community 66 - "Contributing to Vaqard"
Cohesion: 0.13
Nodes (13): Contributing to Vaqard, Docs (owner rule, as in Invaq), Rules that protect customers, Secrets, Style, Workflow, Build, Finale checklist (+5 more)

### Community 67 - "redis"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 69 - "ocr.py"
Cohesion: 0.13
Nodes (18): _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload(), new_code() (+10 more)

### Community 70 - "test_approvals.py"
Cohesion: 0.13
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 71 - "rag.py"
Cohesion: 0.14
Nodes (5): slug(), _snippet(), safe_snippet(), to_fts_query(), test_fts_query_is_safe()

### Community 72 - "_client"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 73 - "desktop/package.json"
Cohesion: 0.08
Nodes (27): key_id_in(), KitError, seal(), _stretch(), unseal(), employees(), master_key_id(), _checksum() (+19 more)

### Community 75 - "steps"
Cohesion: 0.12
Nodes (31): Milestone, Progress, PROGRESS_EVENT, ProgressTask, ArticleBody(), GuideDrawer(), ICONS, Line() (+23 more)

### Community 76 - "scripts"
Cohesion: 0.19
Nodes (4): _float(), _int(), LoadMeter, RagConfig

### Community 77 - "ops.py"
Cohesion: 0.06
Nodes (19): Event, EventBatch, register(), capture(), ClientError, register(), client_error(), start() (+11 more)

### Community 78 - "test_audit_export.py"
Cohesion: 0.27
Nodes (15): alerts(), _client(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once() (+7 more)

### Community 79 - "test_employee_upload.py"
Cohesion: 0.38
Nodes (7): client(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 80 - "lib.rs"
Cohesion: 0.26
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 81 - "Security note"
Cohesion: 0.25
Nodes (7): image, pull_policy, image, pull_policy, services, kavach, keygen

### Community 82 - "ci.yml"
Cohesion: 0.10
Nodes (21): upload_request(), delete_request(), list_documents(), retype(), vault_proof(), view(), visible_doc(), _doc_json() (+13 more)

### Community 83 - "How it works, in diagrams"
Cohesion: 0.40
Nodes (10): _client(), _enrol(), _h(), test_admin_must_enrol_before_anything_else(), test_another_admin_resets_a_lost_phone(), test_employees_are_not_forced_and_can_opt_in(), test_off_switch_keeps_the_old_flow(), test_rfc6238_reference_vector() (+2 more)

### Community 85 - "CapacitorView"
Cohesion: 0.24
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 86 - "ScreenGuardPlugin"
Cohesion: 0.30
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 87 - "test_roles_permissions.py"
Cohesion: 0.23
Nodes (11): Incident, saveBlob(), exportExcel(), Incidents(), fail(), report(), saveMitigation(), submit() (+3 more)

### Community 88 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 89 - "json"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 91 - "Upload.tsx"
Cohesion: 0.21
Nodes (9): Employee, UploadRequest, UploadResult, requestState(), UploadRequests(), STEPS, UploadForm(), onDrop() (+1 more)

### Community 93 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 94 - "audit"
Cohesion: 0.33
Nodes (5): clean(), scrub(), _walk(), test_scrub_removes_people_and_secrets(), Commercial features (ported from Invaq, 6 Dec 2026; `apps/api/kavach/ops.py`)

### Community 95 - "services"
Cohesion: 0.35
Nodes (9): client(), last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection() (+1 more)

### Community 96 - "keygen"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 100 - "CapacitorView.swift"
Cohesion: 0.16
Nodes (7): MainActivity, Build locally, Identity (rename here), Native apps and screenshot protection, Screenshot protection by platform, Server side (`KAVACH_FEATURES=screen_protect`), Test on real devices before a release

### Community 101 - "startTracking"
Cohesion: 0.09
Nodes (32): all_roles(), approval_problems(), can_assign(), lockout_problem(), problems(), rank_of(), role_json(), role_row() (+24 more)

### Community 102 - "Release and roll back an install"
Cohesion: 0.25
Nodes (5): Before you release, Never, Release, Release and roll back an install, Roll back

### Community 103 - "now_iso"
Cohesion: 0.09
Nodes (22): now_iso(), EraseBody, register(), ask(), close_requests(), employee(), erase(), export() (+14 more)

### Community 104 - "Data map (DPDP Act 2023, DPDP Rules 2025)"
Cohesion: 0.33
Nodes (6): Data map (DPDP Act 2023, DPDP Rules 2025), Inside each company install (one server per company), Leaves the install only when switched on, Rights and duties covered in the product, Roles under the Act, Sub-processors (for the DPA)

### Community 105 - "Standout features for commercial Kavach (6 Dec 2026)"
Cohesion: 0.40
Nodes (3): fake_gemini(), fake_transport(), _vec()

### Community 106 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 108 - "Vaqard documentation"
Cohesion: 0.33
Nodes (6): History (5 Dec finale), Operations, Product and design, Security and compliance, Start here, Vaqard documentation

### Community 110 - "Incident response"
Cohesion: 0.33
Nodes (6): 1. Triage (first hour), 2. Contain, 3. Notify, 4. Recover and learn, Deadlines (India), Incident response

### Community 111 - "ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo"
Cohesion: 0.40
Nodes (4): ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo, Consequences, Context, Decision

### Community 112 - "Changelog"
Cohesion: 0.24
Nodes (4): SceneDelegate, Capacitor, SwiftUI, UIKit

### Community 113 - "ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints"
Cohesion: 0.40
Nodes (4): ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints, Consequences, Context, Decision

### Community 114 - "ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none"
Cohesion: 0.40
Nodes (4): ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none, Consequences, Context, Decision

### Community 127 - "pages.ts"
Cohesion: 0.07
Nodes (69): Article, ARTICLES, runs(), EVENT_NAME, SITE_JS, FAQ, Feature, featureBySlug() (+61 more)

### Community 128 - "ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default"
Cohesion: 0.40
Nodes (4): ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default, Consequences, Context, Decision

### Community 129 - "ADR-0008: Company-defined role ladder and permission matrix, no built-in admin"
Cohesion: 0.40
Nodes (4): ADR-0008: Company-defined role ladder and permission matrix, no built-in admin, Consequences, Context, Decision

### Community 130 - "SceneDelegate"
Cohesion: 0.21
Nodes (8): _features(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 131 - "ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM"
Cohesion: 0.40
Nodes (4): ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM, Consequences, Context, Decision

### Community 132 - "ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback"
Cohesion: 0.40
Nodes (4): ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback, Consequences, Context, Decision

### Community 133 - "ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero"
Cohesion: 0.40
Nodes (4): ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero, Consequences, Context, Decision

### Community 134 - "ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`"
Cohesion: 0.40
Nodes (4): ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`, Consequences, Context, Decision

### Community 135 - "Database"
Cohesion: 0.09
Nodes (18): effective_approvals(), AuditLog, _entry_hash(), can_open(), load_user(), user_from_token(), decrypt_file(), Database (+10 more)

### Community 136 - "CapApp-SPM/README.md"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 137 - "ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)"
Cohesion: 0.40
Nodes (4): ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs), Consequences, Context, Decision

### Community 138 - "Change note: role-based access with a per-access audit log"
Cohesion: 0.40
Nodes (4): Change note: role-based access with a per-access audit log, Show it live (about 3 minutes), Tests that prove it, The change we were given

### Community 139 - "capacitor.build.gradle"
Cohesion: 0.24
Nodes (4): build_xlsx(), outcome_of(), _text(), audit_export()

### Community 140 - "Owner setup guide"
Cohesion: 0.40
Nodes (5): 1. The public install (vaqard.vaquah.in), 2. Before the first paying company, 3. Apps (only when wanted), Done, Owner setup guide

### Community 141 - "capacitor.settings.gradle"
Cohesion: 0.39
Nodes (3): _client(), test_split_kit_download_confirm_and_offline_rebuild(), test_split_kit_off_by_default()

### Community 142 - "Master key: Recovery Kit, split shares and wrong-key starts"
Cohesion: 0.40
Nodes (5): At setup (company owner), Master key: Recovery Kit, split shares and wrong-key starts, Restore the key on a new server, Suspected key exposure, "This vault was created with a different master key"

### Community 143 - "variables.gradle"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 145 - "verhoeff_ok"
Cohesion: 0.67
Nodes (3): aadhaar(), verhoeff_ok(), _aadhaar()

### Community 146 - "Trace"
Cohesion: 1.00
Nodes (3): Trace(), byCode(), run()

## Knowledge Gaps
- **3 isolated node(s):** `PackageDescription`, `vaqard-desktop`, `.isCaptured`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 927 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `SceneDelegate`, `Documents.tsx`, `Layout.tsx`, `Database`, `test_proofs.py`, `account_links.py`, `CapApp-SPM/README.md`, `capacitor.build.gradle`, `Upload.tsx`, `alerts.py`, `capacitor.settings.gradle`, `api.ts`, `RateLimiter`, `Settings`, `register`, `shamir.py`, `useAuth`, `test_roles_permissions.py`, `update_user`, `Insights.tsx`, `mobile/package.json`, `tauri.conf.json`, `test_screen_protect.py`, `sitePages`, `test_screen_protect.py`, `dsr.py`, `totp.py`, `vault.py`, `ocr.py`, `test_approvals.py`, `rag.py`, `_client`, `desktop/package.json`, `ops.py`, `test_audit_export.py`, `test_employee_upload.py`, `ci.yml`, `How it works, in diagrams`, `ScreenGuardPlugin`, `services`, `startTracking`, `now_iso`?**
  _High betweenness centrality (0.101) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `create_app()` (e.g. with `LoginRefused` and `User`) actually correct?**
  _`create_app()` has 7 INFERRED edges - model-reasoned connections that need verification._
- **What connects `PackageDescription`, `vaqard-desktop`, `.isCaptured` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `useToast` be split into smaller, more focused modules?**
  _Cohesion score 0.057057057057057055 - nodes in this community are weakly interconnected._
- **Why does `Final-round changes: ready to switch on` connect `test_proofs.py` to `vault.py`, `docs/README.md`, `create_app`, `test_screen_protect.py`, `Upload.tsx`, `alerts.py`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._
- **Are the 27 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 27 INFERRED edges - model-reasoned connections that need verification._
- **Should `now_iso` be split into smaller, more focused modules?**
  _Cohesion score 0.08456659619450317 - nodes in this community are weakly interconnected._