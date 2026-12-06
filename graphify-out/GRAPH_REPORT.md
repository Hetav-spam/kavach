# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 234 files · ~143,629 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 36 file(s) not represented in the graph (top: (none) 11, .xml 10, .ico 2)

## Summary
- 2410 nodes · 5646 edges · 146 communities (124 shown, 22 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 259 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `18fb4443`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- useToast
- test_ops.py
- Layout.tsx
- Documents.tsx
- now_iso
- with
- AuditLog
- Database
- test_proofs.py
- crypto.py
- create_app
- react
- Settings
- alerts.py
- web/package.json
- api.ts
- native.ts
- Kavach pricing research (4 Dec 2026)
- auth.py
- layout.ts
- shamir.py
- App.tsx
- Proofs.tsx
- main.py
- docs/README.md
- environment
- analyze
- vault.py
- test_rag.py
- Insights.tsx
- leaktrace.py
- llm_guard.py
- adr/README.md
- Vaqard HTTP API (v1)
- mobile/package.json
- BreachKit
- write_master_secret
- RagSearch
- test_commercial.py
- tauri.conf.json
- test_insider_alerts.py
- sitePages
- audit_export.py
- package.json
- _serve
- dsr.py
- org.py
- rag.py
- test_leak_tracer.py
- compilerOptions
- caddy
- load_demo.py
- esc
- test_screen_protect.py
- pages.ts
- Native apps and screenshot protection
- fitz
- test_accounts.py
- updates
- README.md
- support.py
- .__init__
- io
- test_access_audit.py
- test_email_otp.py
- ProtectedHostViewController
- Incidents.tsx
- redis
- kavach
- ocr.py
- test_approvals.py
- test_breach_kit.py
- test_llm_guard.py
- desktop/package.json
- .application
- steps
- scripts
- test_cache_keys_are_per_install
- test_audit_export.py
- test_employee_upload.py
- lib.rs
- Security note
- ci.yml
- How it works, in diagrams
- tasks
- CapacitorView
- ScreenGuardPlugin
- Roles
- Demo runbook (finale, 5 Dec 2026)
- json
- Release and roll back an install
- test_split_recovery.py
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
- Contributing to Vaqard
- Data map (DPDP Act 2023, DPDP Rules 2025)
- Vaqard documentation
- Standout features for commercial Kavach (6 Dec 2026)
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (vaqard.vaquah.in), ₹0/month
- Incident response
- with
- fake_gemini
- KavachBridgeViewController
- Changelog
- ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo
- ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints
- ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none
- ADR-0008: Company-defined role ladder and permission matrix, no built-in admin
- ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM
- ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero
- ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer
- ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection
- ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`
- ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)
- Change note: role-based access with a per-access audit log
- Future updates (roadmap)
- Owner setup guide
- Back up and restore an install
- Master key: Recovery Kit, split shares and wrong-key starts
- on
- test_local_redis_gets_hashed_key_and_sealed_value
- SceneDelegate
- Master plan
- docker
- Package.swift
- CapApp-SPM/README.md
- pnpm-workspace.yaml
- vaqard-desktop

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 178 edges
2. `Database` - 71 edges
3. `Settings` - 66 edges
4. `useAuth()` - 60 edges
5. `react` - 49 edges
6. `User` - 47 edges
7. `now_iso()` - 44 edges
8. `write_master_secret()` - 43 edges
9. `lucide-react` - 40 edges
10. `useToast()` - 38 edges

## Surprising Connections (you probably didn't know these)
- `What we changed` --references--> `visible_clause()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `Commercial features (ported from Invaq, 6 Dec 2026; `apps/api/kavach/ops.py`)` --references--> `scrub()`  [INFERRED]
  docs/API.md → apps/api/kavach/errors.py
- `Upload requests` --references--> `upload_request()`  [INFERRED]
  docs/API.md → apps/api/kavach/mailer.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (146 total, 22 thin omitted)

### Community 0 - "useToast"
Cohesion: 0.06
Nodes (53): AccessEntry, Account, AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, Decoy, DocTypeDef (+45 more)

### Community 1 - "test_ops.py"
Cohesion: 0.06
Nodes (43): _accept_vaqard_names(), _features(), capture(), clean(), ClientError, register(), client_error(), scrub() (+35 more)

### Community 2 - "Layout.tsx"
Cohesion: 0.07
Nodes (51): Milestone, Progress, PROGRESS_EVENT, ProgressTask, tierOf(), findAnchor(), Place, place() (+43 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.08
Nodes (37): asList(), KDocument, qs(), SearchResponse, VaultProof, ScanBadge(), TypeBadge(), CopyLinkButton() (+29 more)

### Community 4 - "now_iso"
Cohesion: 0.08
Nodes (36): all_roles(), approval_problems(), can_assign(), effective_approvals(), lockout_problem(), problems(), rank_of(), role_json() (+28 more)

### Community 5 - "with"
Cohesion: 0.05
Nodes (44): name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, name (+36 more)

### Community 6 - "AuditLog"
Cohesion: 0.07
Nodes (11): WatchedAuditLog, Event, EventBatch, register(), AuditLog, _entry_hash(), Ctx, register_all() (+3 more)

### Community 7 - "Database"
Cohesion: 0.11
Nodes (28): authenticate(), load_user(), User, visible_clause(), Database, lookup(), search(), upload() (+20 more)

### Community 8 - "test_proofs.py"
Cohesion: 0.09
Nodes (34): my_access(), docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes() (+26 more)

### Community 9 - "crypto.py"
Cohesion: 0.08
Nodes (18): can_open(), decrypt_file(), encrypt_file(), generate_master_secret(), _hkdf(), KeyRing, shannon_entropy(), WrappedKey (+10 more)

### Community 10 - "create_app"
Cohesion: 0.08
Nodes (36): create_app(), approve(), audit_verify(), _check_approvals(), _check_dept(), _check_role(), client_ip(), create_employee() (+28 more)

### Community 11 - "react"
Cohesion: 0.10
Nodes (22): api, ApiError, Employee, onApiError(), UploadRequest, UploadResult, AuthProvider(), Ctx (+14 more)

### Community 12 - "Settings"
Cohesion: 0.10
Nodes (19): Settings, deliver(), send(), login(), otp_resend(), email_for(), session_or_code(), test_email() (+11 more)

### Community 13 - "alerts.py"
Cohesion: 0.09
Nodes (8): AckBody, Alerts, DecoyBody, _env_int(), _iso(), _now(), routes(), Rules

### Community 14 - "web/package.json"
Cohesion: 0.07
Nodes (38): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, react-dom@^19.3.1 (+30 more)

### Community 15 - "api.ts"
Cohesion: 0.07
Nodes (34): AppConfig, APPROVABLE, ApprovalTicket, AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest (+26 more)

### Community 16 - "native.ts"
Cohesion: 0.11
Nodes (26): Shield, SHIELD_TEXT, startNativeCaptureAudit(), useScreenGuard(), ToastProvider(), initNative(), isNativeApp(), nativePlatform() (+18 more)

### Community 17 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.06
Nodes (28): How the numbers are built, Pricing (current proposal), margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing (+20 more)

### Community 18 - "auth.py"
Cohesion: 0.10
Nodes (22): ForgotBody, _now(), register(), check(), digest(), forgot(), invite(), issue() (+14 more)

### Community 19 - "layout.ts"
Cohesion: 0.10
Nodes (22): vitest@^5.1.2, EVENT_NAME, SITE_JS, CSS_PATH, ESC, JS_PATH, JSON_LD, NAV (+14 more)

### Community 20 - "shamir.py"
Cohesion: 0.10
Nodes (23): _bind_master_key(), employees(), split_recovery_kit(), master_key_id(), _checksum(), combine(), decode(), _div() (+15 more)

### Community 21 - "App.tsx"
Cohesion: 0.12
Nodes (24): App(), PAGES, useAuth(), HelpDialog(), Layout(), useNav(), ShieldIcon(), startErrorReports() (+16 more)

### Community 22 - "Proofs.tsx"
Cohesion: 0.12
Nodes (26): AuditVerify, ProofRun, Article, ARTICLES, runs(), BrandCard(), Fact, useChainCheck() (+18 more)

### Community 23 - "main.py"
Cohesion: 0.10
Nodes (18): LoginRefused, CaptureEventBody, DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody (+10 more)

### Community 24 - "docs/README.md"
Cohesion: 0.13
Nodes (10): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief), Monorepo layout (+2 more)

### Community 25 - "environment"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_ENV, KAVACH_FEATURES, KAVACH_PUBLIC_URL (+23 more)

### Community 26 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 27 - "vault.py"
Cohesion: 0.14
Nodes (15): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), _default_key_file() (+7 more)

### Community 28 - "test_rag.py"
Cohesion: 0.16
Nodes (23): aadhaar(), verhoeff_ok(), _aadhaar(), _client(), _h(), _owners(), _payslips(), _setup() (+15 more)

### Community 29 - "Insights.tsx"
Cohesion: 0.14
Nodes (25): post(), tokenStore, LABEL, HELP_EVENT, KINDS, DataRequest, ExperimentResult, ExperimentVariant (+17 more)

### Community 30 - "leaktrace.py"
Cohesion: 0.13
Nodes (18): _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload(), new_code() (+10 more)

### Community 31 - "llm_guard.py"
Cohesion: 0.14
Nodes (10): _int(), LlmGuard, Report, sanitize(), sub(), _shingles(), strip_injection(), _transport() (+2 more)

### Community 32 - "adr/README.md"
Cohesion: 0.07
Nodes (21): ADR-0002: SQLite + FTS5 as the only database, Consequences, Context, Decision, ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519, Consequences, Context, Decision (+13 more)

### Community 33 - "Vaqard HTTP API (v1)"
Cohesion: 0.10
Nodes (22): upload_request(), delete_request(), list_documents(), proofs_run(), retype(), vault_proof(), view(), visible_doc() (+14 more)

### Community 34 - "mobile/package.json"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 35 - "BreachKit"
Cohesion: 0.12
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 36 - "write_master_secret"
Cohesion: 0.12
Nodes (15): read_master_secret(), write_master_secret(), client(), test_setup_code_guards_a_public_fresh_install(), client(), client(), _client(), _setup() (+7 more)

### Community 37 - "RagSearch"
Cohesion: 0.15
Nodes (3): _key(), mask(), RagSearch

### Community 38 - "test_commercial.py"
Cohesion: 0.19
Nodes (19): load_settings(), _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured() (+11 more)

### Community 39 - "tauri.conf.json"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 40 - "test_insider_alerts.py"
Cohesion: 0.27
Nodes (15): alerts(), _client(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once() (+7 more)

### Community 41 - "sitePages"
Cohesion: 0.26
Nodes (18): contact(), ctaBand(), disclosure(), download(), faq(), featureCard(), featurePage(), featuresIndex() (+10 more)

### Community 42 - "audit_export.py"
Cohesion: 0.14
Nodes (12): build_xlsx(), outcome_of(), _text(), audit_export(), _company(), config(), email_upload_request(), run() (+4 more)

### Community 43 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 44 - "_serve"
Cohesion: 0.16
Nodes (13): allow_event(), client_platform(), event_detail(), get_mode(), refusal(), set_mode(), viewing_allowed(), capture_event() (+5 more)

### Community 45 - "dsr.py"
Cohesion: 0.17
Nodes (10): EraseBody, register(), ask(), close_requests(), employee(), erase(), export(), reject() (+2 more)

### Community 46 - "org.py"
Cohesion: 0.15
Nodes (10): can_upload(), me(), ApprovalBody, Denied, open_request_count(), OrderBody, RoleBody, RolePatch (+2 more)

### Community 47 - "rag.py"
Cohesion: 0.16
Nodes (4): chunks(), _snippet(), safe_snippet(), test_snippet_escapes_html()

### Community 48 - "test_leak_tracer.py"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 49 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 50 - "caddy"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 52 - "esc"
Cohesion: 0.23
Nodes (16): icon(), current(), esc(), megaMenu(), siteNav(), btn(), home(), md() (+8 more)

### Community 53 - "test_screen_protect.py"
Cohesion: 0.31
Nodes (11): client(), first_doc(), last(), login(), make(), set_mode(), test_apps_mode_refuses_the_browser_with_audit(), test_capture_attempts_are_audited_with_the_document_only_if_visible() (+3 more)

### Community 54 - "pages.ts"
Cohesion: 0.24
Nodes (12): FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE, cache (+4 more)

### Community 55 - "Native apps and screenshot protection"
Cohesion: 0.16
Nodes (7): MainActivity, Build locally, Identity (rename here), Native apps and screenshot protection, Screenshot protection by platform, Server side (`KAVACH_FEATURES=screen_protect`), Test on real devices before a release

### Community 56 - "fitz"
Cohesion: 0.24
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 57 - "test_accounts.py"
Cohesion: 0.27
Nodes (11): client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department() (+3 more)

### Community 58 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 59 - "README.md"
Cohesion: 0.14
Nodes (13): Architecture, Company, Configuration, Deployment, Development, Features, License, Quick start (+5 more)

### Community 60 - "support.py"
Cohesion: 0.21
Nodes (5): mask_ids(), register(), open_ticket(), Ticket, test_mask_ids()

### Community 61 - ".__init__"
Cohesion: 0.19
Nodes (4): _float(), _int(), LoadMeter, RagConfig

### Community 62 - "io"
Cohesion: 0.26
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 63 - "test_access_audit.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 64 - "test_email_otp.py"
Cohesion: 0.22
Nodes (6): client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 66 - "Incidents.tsx"
Cohesion: 0.23
Nodes (11): Incident, saveBlob(), exportExcel(), Incidents(), fail(), report(), saveMitigation(), submit() (+3 more)

### Community 67 - "redis"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 68 - "kavach"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 69 - "ocr.py"
Cohesion: 0.32
Nodes (8): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available()

### Community 70 - "test_approvals.py"
Cohesion: 0.35
Nodes (9): client(), last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection() (+1 more)

### Community 71 - "test_breach_kit.py"
Cohesion: 0.30
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 72 - "test_llm_guard.py"
Cohesion: 0.35
Nodes (10): _generate_bodies(), _guard(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_out_of_scope_chunks_dropped_and_context_capped() (+2 more)

### Community 73 - "desktop/package.json"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 75 - "steps"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 76 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 78 - "test_audit_export.py"
Cohesion: 0.38
Nodes (7): client(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 79 - "test_employee_upload.py"
Cohesion: 0.51
Nodes (8): ask(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload(), upload()

### Community 80 - "lib.rs"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 81 - "Security note"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 82 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 83 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 84 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 85 - "CapacitorView"
Cohesion: 0.25
Nodes (3): CapacitorApp, .body, CapacitorView

### Community 87 - "Roles"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 88 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 89 - "json"
Cohesion: 0.39
Nodes (4): upgrade(), summary(), _insert_role(), seed_config()

### Community 90 - "Release and roll back an install"
Cohesion: 0.25
Nodes (5): Before you release, Never, Release, Release and roll back an install, Roll back

### Community 91 - "test_split_recovery.py"
Cohesion: 0.39
Nodes (3): _client(), test_split_kit_download_confirm_and_offline_rebuild(), test_split_kit_off_by_default()

### Community 92 - "oracle-cloud-init.yaml"
Cohesion: 0.25
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 93 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 94 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 95 - "services"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 96 - "keygen"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 97 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 99 - "default.json"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 100 - "CapacitorView.swift"
Cohesion: 0.47
Nodes (3): Capacitor, SwiftUI, UIKit

### Community 101 - "startTracking"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 102 - "Contributing to Vaqard"
Cohesion: 0.33
Nodes (6): Contributing to Vaqard, Docs (owner rule, as in Invaq), Rules that protect customers, Secrets, Style, Workflow

### Community 103 - "Data map (DPDP Act 2023, DPDP Rules 2025)"
Cohesion: 0.33
Nodes (6): Data map (DPDP Act 2023, DPDP Rules 2025), Inside each company install (one server per company), Leaves the install only when switched on, Rights and duties covered in the product, Roles under the Act, Sub-processors (for the DPA)

### Community 104 - "Vaqard documentation"
Cohesion: 0.33
Nodes (6): History (5 Dec finale), Operations, Product and design, Security and compliance, Start here, Vaqard documentation

### Community 105 - "Standout features for commercial Kavach (6 Dec 2026)"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 106 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 107 - "Deploy the public install (vaqard.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (vaqard.vaquah.in), ₹0/month, Email sign-in codes, Update

### Community 108 - "Incident response"
Cohesion: 0.33
Nodes (6): 1. Triage (first hour), 2. Contain, 3. Notify, 4. Recover and learn, Deadlines (India), Incident response

### Community 109 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 110 - "fake_gemini"
Cohesion: 0.40
Nodes (3): fake_gemini(), fake_transport(), _vec()

### Community 112 - "Changelog"
Cohesion: 0.40
Nodes (5): 2026-12-04: v1, 2026-12-05 / 06: finale and first production install, 2026-12-06: commercial release (merged 6 Dec 23:03 IST to 7 Dec 02:22 IST), Changelog, Unreleased (open PRs)

### Community 113 - "ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo"
Cohesion: 0.40
Nodes (4): ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo, Consequences, Context, Decision

### Community 114 - "ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints"
Cohesion: 0.40
Nodes (4): ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints, Consequences, Context, Decision

### Community 115 - "ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none"
Cohesion: 0.40
Nodes (4): ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none, Consequences, Context, Decision

### Community 116 - "ADR-0008: Company-defined role ladder and permission matrix, no built-in admin"
Cohesion: 0.40
Nodes (4): ADR-0008: Company-defined role ladder and permission matrix, no built-in admin, Consequences, Context, Decision

### Community 117 - "ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM"
Cohesion: 0.40
Nodes (4): ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM, Consequences, Context, Decision

### Community 118 - "ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero"
Cohesion: 0.40
Nodes (4): ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero, Consequences, Context, Decision

### Community 119 - "ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer"
Cohesion: 0.40
Nodes (4): ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer, Consequences, Context, Decision

### Community 120 - "ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection"
Cohesion: 0.40
Nodes (4): ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection, Consequences, Context, Decision

### Community 121 - "ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`"
Cohesion: 0.40
Nodes (4): ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`, Consequences, Context, Decision

### Community 122 - "ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs)"
Cohesion: 0.40
Nodes (4): ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs), Consequences, Context, Decision

### Community 123 - "Change note: role-based access with a per-access audit log"
Cohesion: 0.40
Nodes (4): Change note: role-based access with a per-access audit log, Show it live (about 3 minutes), Tests that prove it, The change we were given

### Community 124 - "Future updates (roadmap)"
Cohesion: 0.40
Nodes (5): Future updates (roadmap), Not planned, Phase 1: product fixes on the same server (in review, PRs 21–27), Phase 2: sell and run many companies, Phase 3: larger and regulated customers

### Community 125 - "Owner setup guide"
Cohesion: 0.40
Nodes (5): 1. The public install (vaqard.vaquah.in), 2. Before the first paying company, 3. Apps (only when wanted), Done, Owner setup guide

### Community 126 - "Back up and restore an install"
Cohesion: 0.40
Nodes (5): Back up and restore an install, Data backup (manual), Key, Restore drill, Restore (same or new server)

### Community 127 - "Master key: Recovery Kit, split shares and wrong-key starts"
Cohesion: 0.40
Nodes (5): At setup (company owner), Master key: Recovery Kit, split shares and wrong-key starts, Restore the key on a new server, Suspected key exposure, "This vault was created with a different master key"

### Community 128 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 131 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 132 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

## Knowledge Gaps
- **3 isolated node(s):** `vaqard-desktop`, `.isCaptured`, `PackageDescription`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 874 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_ops.py`, `now_iso`, `AuditLog`, `Database`, `test_proofs.py`, `crypto.py`, `Settings`, `alerts.py`, `auth.py`, `shamir.py`, `main.py`, `vault.py`, `test_rag.py`, `leaktrace.py`, `Vaqard HTTP API (v1)`, `BreachKit`, `write_master_secret`, `RagSearch`, `test_commercial.py`, `test_insider_alerts.py`, `audit_export.py`, `_serve`, `org.py`, `rag.py`, `test_leak_tracer.py`, `load_demo.py`, `test_screen_protect.py`, `test_accounts.py`, `test_access_audit.py`, `test_email_otp.py`, `ocr.py`, `test_approvals.py`, `test_breach_kit.py`, `test_audit_export.py`, `test_employee_upload.py`, `json`, `test_split_recovery.py`?**
  _High betweenness centrality (0.108) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `create_app()` (e.g. with `AuditLog` and `LoginRefused`) actually correct?**
  _`create_app()` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `vaqard-desktop`, `.isCaptured`, `PackageDescription` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `useToast` be split into smaller, more focused modules?**
  _Cohesion score 0.06169772256728778 - nodes in this community are weakly interconnected._
- **Why does `Final-round changes: ready to switch on` connect `test_proofs.py` to `Database`, `create_app`, `_serve`, `Settings`, `docs/README.md`, `vault.py`, `support.py`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **Are the 42 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 42 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_ops.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05704365079365079 - nodes in this community are weakly interconnected._