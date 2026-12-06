# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 317 files · ~204,013 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 46 file(s) not represented in the graph (top: (none) 14, .xml 10, .example 4)

## Summary
- 3593 nodes · 9052 edges · 206 communities (173 shown, 33 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 402 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `251809ed`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- lucide-react
- test_ops.py
- Request
- lucide-react
- ops.py
- apps.yml
- account_links.py
- account_links.py
- test_leak_tracer.py
- articles.ts
- mount
- lucide-react
- react
- autopay.py
- ADR-0002: SQLite + FTS5 as the only database
- api.ts
- native.ts
- api.ts
- io
- utcnow
- shamir.py
- Database
- Settings
- vaqard/main.py
- docs/README.md
- environment
- analyze
- Settings
- test_rag.py
- Insights.tsx
- test_leak_tracer.py
- LlmGuard
- ADR-0002: SQLite + FTS5 as the only database
- Audit.tsx
- mobile/package.json
- otp.py
- utcnow
- People
- test_commercial.py
- tauri.conf.json
- otp.py
- classify.py
- Future updates (roadmap)
- package.json
- fitz
- autopay.py
- docs/README.md
- backup.py
- leaktrace.py
- compilerOptions
- caddy
- 2026-12-07 04:00 IST: audit after PRs 21–35
- rag.py
- .__init__
- pages.ts
- Native apps and screenshot protection
- live_company
- test_accounts.py
- updates
- README.md
- agent.py
- backups.py
- sanitize
- Changelog
- Settings
- ProtectedHostViewController
- Master plan
- redis
- pnpm-workspace.yaml
- 0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90
- test_approvals.py
- kit.py
- _client
- shamir.py
- .application
- io
- test_breach_kit.py
- RagSearch
- pytest
- test_employee_upload.py
- adr/README.md
- cells.py
- ocr.py
- register
- experiments.py
- FakeCloud
- crash.py
- People
- agent.py
- pytest
- Contributing to Vaqard
- utcnow
- authenticate
- Launch checklist: everything before Kavach goes to a paying company
- FakeRazorpayAPI
- Future updates (roadmap)
- test_no_leaks.py
- api
- GeminiQueryEmbedder
- errors.py
- totp.py
- startTracking
- test_cache_keys_are_per_install
- time
- billing.py
- json
- fitz
- gate.py
- Incident response
- Architecture
- Back up and restore an install
- KavachBridgeViewController
- Changelog
- ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo
- Vaqard HTTP API (v1)
- ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM
- ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero
- fitz
- layout.ts
- on
- ops.test.ts
- 2026-12-07 04:00 IST: audit after PRs 21–35
- Master plan
- docker
- build.rs
- adr/README.md
- gate.py
- doc_log.py
- backup.py
- kavach/mailer.py
- audit_export.py
- android/build.gradle
- capacitor.settings.gradle
- ops.test.ts
- GeminiQueryEmbedder
- backup.py
- portal.py
- test
- lifecycle.py
- console.py
- useAuth
- pages.ts
- scripts
- _Encryptor
- live_company
- control/auth.py
- live_company
- test_backups.py
- kit.py
- ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519
- test_llm_guard.py
- test_screen_protect.py
- Upload.tsx
- ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`
- PRICING.md
- test_console.py
- postgres
- worker
- ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default
- esc
- Finale checklist
- content.ts
- People
- web
- x-control
- test_roles_permissions.py
- Working on this repo
- Runbook: control plane (deploy, operate, recover)
- support.py
- test_console.py
- PRICING.md
- fake_gemini
- test_progress.py
- Harkeswanen control plane
- Future updates (roadmap)
- articles.ts
- Roles
- ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519
- test_email_otp.py
- ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer
- control/auth.py
- oracle_per_install.py
- 0017. Razorpay as the payment gateway
- 0018. PostgreSQL records database with append-only ledgers
- test_audit_export.py
- 0021. Self-hosted GlitchTip for crash reports
- steps
- Staging install
- on
- with
- ios
- android
- verhoeff_ok

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 205 edges
2. `Database` - 73 edges
3. `Settings` - 72 edges
4. `utcnow()` - 71 edges
5. `useAuth()` - 65 edges
6. `Settings` - 51 edges
7. `react` - 50 edges
8. `User` - 47 edges
9. `write_master_secret()` - 47 edges
10. `now_iso()` - 45 edges

## Surprising Connections (you probably didn't know these)
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/vaqard/main.py
- `Decision` --references--> `audit_log()`  [INFERRED]
  docs/adr/0004-append-only-hash-chained-audit-log.md → control-plane/control/console.py
- `Request flows` --references--> `audit_log()`  [INFERRED]
  docs/ARCHITECTURE.md → control-plane/control/console.py
- `Decision` --references--> `migrate()`  [INFERRED]
  docs/adr/0018-postgres-records-database.md → control-plane/control/db.py
- `Final-round changes: ready to switch on` --references--> `test_mask_ids()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/tests/test_units.py

## Import Cycles
- 2-file cycle: `control-plane/control/autopay.py -> control-plane/control/billing.py -> control-plane/control/autopay.py`

## Communities (206 total, 33 thin omitted)

### Community 0 - "lucide-react"
Cohesion: 0.08
Nodes (25): 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting, 3.3 Payments and app stores, 3.4 Other fixed costs (per month, ex-GST) (+17 more)

### Community 1 - "test_ops.py"
Cohesion: 0.04
Nodes (81): test_platform_comes_from_the_origin_a_browser_cannot_send(), build_xlsx(), issue_token(), client_platform(), event_detail(), get_mode(), refusal(), set_mode() (+73 more)

### Community 2 - "Request"
Cohesion: 0.15
Nodes (27): _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_poisoned_document_cannot_steer_the_model(), _client() (+19 more)

### Community 3 - "lucide-react"
Cohesion: 0.09
Nodes (24): User, visible_clause(), audit_verify(), my_access(), search(), Denied, take_approval(), _all_passed() (+16 more)

### Community 4 - "ops.py"
Cohesion: 0.05
Nodes (72): vitest@^5.1.2, Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, tierOf(), findAnchor() (+64 more)

### Community 5 - "apps.yml"
Cohesion: 0.06
Nodes (49): all_roles(), approval_problems(), can_assign(), effective_approvals(), lockout_problem(), problems(), rank_of(), role_json() (+41 more)

### Community 6 - "account_links.py"
Cohesion: 0.07
Nodes (44): api, asList(), KDocument, qs(), SearchResponse, UploadRequest, UploadResult, VaultProof (+36 more)

### Community 7 - "account_links.py"
Cohesion: 0.09
Nodes (24): ForgotBody, _now(), register(), check(), digest(), forgot(), invite(), issue() (+16 more)

### Community 8 - "test_leak_tracer.py"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 9 - "articles.ts"
Cohesion: 0.40
Nodes (4): Article, ARTICLES, runs(), md()

### Community 10 - "mount"
Cohesion: 0.08
Nodes (32): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, react-dom@^19.3.1 (+24 more)

### Community 11 - "lucide-react"
Cohesion: 0.07
Nodes (35): Account, ApiError, ApprovalTicket, Employee, Incident, LABEL, MyDataCard(), saveBlob() (+27 more)

### Community 12 - "react"
Cohesion: 0.12
Nodes (22): AppConfig, onApiError(), SignIn, tokenStore, User, AuthProvider(), AuthState, Ctx (+14 more)

### Community 13 - "autopay.py"
Cohesion: 0.10
Nodes (6): Alerts, _env_int(), _iso(), _now(), routes(), Rules

### Community 14 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.33
Nodes (5): ADR-0002: SQLite + FTS5 as the only database, Consequences, Context, Decision, Log

### Community 15 - "api.ts"
Cohesion: 0.09
Nodes (23): CaptureEventBody, DeleteRequestBody, DemoLoginBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody (+15 more)

### Community 16 - "native.ts"
Cohesion: 0.06
Nodes (31): if, name, runs-on, steps, strategy, timeout-minutes, jobs, analyze (+23 more)

### Community 17 - "api.ts"
Cohesion: 0.06
Nodes (41): APPROVABLE, approvalNeeds(), AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest, DemoLogin (+33 more)

### Community 18 - "io"
Cohesion: 0.07
Nodes (42): audit(), client(), _exp(), login(), outbox(), reports(), set_email(), _settings() (+34 more)

### Community 19 - "utcnow"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, OLLAMA_API_KEY, OLLAMA_MODEL, OLLAMA_URL, VAQARD_AI_PROVIDER, VAQARD_EMAIL_OTP (+23 more)

### Community 20 - "shamir.py"
Cohesion: 0.09
Nodes (28): _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured(), test_every_type_is_watermarked_on_view_and_download_even_with_the_flag_off() (+20 more)

### Community 21 - "Database"
Cohesion: 0.05
Nodes (31): check(), main(), test_other_master_cannot_unwrap(), test_wrap_roundtrip_and_binding(), AckBody, DecoyBody, WatchedAuditLog, AuditLog (+23 more)

### Community 22 - "Settings"
Cohesion: 0.05
Nodes (38): client(), client(), test_setup_code_guards_a_public_fresh_install(), client(), client(), client(), outbox(), _settings() (+30 more)

### Community 23 - "vaqard/main.py"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 24 - "docs/README.md"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 25 - "environment"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, VAQARD_DOMAIN, VAQARD_TRUST_PROXY (+8 more)

### Community 26 - "analyze"
Cohesion: 0.25
Nodes (7): concurrency, cancel-in-progress, group, jobs, name, permissions, contents

### Community 27 - "Settings"
Cohesion: 0.04
Nodes (30): invite_staff(), build(), LazyCloud, main(), app_env(), _env(), render(), load() (+22 more)

### Community 28 - "test_rag.py"
Cohesion: 0.15
Nodes (23): post(), HELP_EVENT, KINDS, DataRequest, ExperimentResult, ExperimentVariant, ops, SalesLead (+15 more)

### Community 29 - "Insights.tsx"
Cohesion: 0.17
Nodes (11): EraseBody, register(), ask(), close_requests(), employee(), erase(), export(), reject() (+3 more)

### Community 30 - "test_leak_tracer.py"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 31 - "LlmGuard"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 32 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.11
Nodes (16): Log, Monorepo layout, Architecture, Company, Configuration, Deployment, Development, Features (+8 more)

### Community 33 - "Audit.tsx"
Cohesion: 0.09
Nodes (28): AccessEntry, AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, AuditVerify, Decoy, DocTypeDef (+20 more)

### Community 34 - "mobile/package.json"
Cohesion: 0.15
Nodes (3): _key(), mask(), RagSearch

### Community 35 - "otp.py"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 36 - "utcnow"
Cohesion: 0.17
Nodes (6): Chat log, Log, Master prompt (owner's brief), Log, Other checks, OWASP Top 10 (2021) review

### Community 37 - "People"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 38 - "test_commercial.py"
Cohesion: 0.15
Nodes (13): redis, condition, vaqard, depends_on, extra_hosts, image, networks, ports (+5 more)

### Community 39 - "tauri.conf.json"
Cohesion: 0.16
Nodes (15): check_second_factor(), totp_enable(), totp_start(), _backup_hash(), issue_challenge(), _keys(), match_step(), new_backup_codes() (+7 more)

### Community 40 - "otp.py"
Cohesion: 0.09
Nodes (21): _bind_master_key(), demo_login(), login(), otp_resend(), email_for(), session_or_code(), test_email(), masked_name() (+13 more)

### Community 41 - "classify.py"
Cohesion: 0.36
Nodes (10): test_provider_switch(), test_rules_pick_best_and_tie_defers(), by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick() (+2 more)

### Community 42 - "Future updates (roadmap)"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, TURBO_TELEMETRY_DISABLED, VAQARD_OLLAMA_DISABLED, env, if (+4 more)

### Community 43 - "package.json"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 44 - "fitz"
Cohesion: 0.24
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 45 - "autopay.py"
Cohesion: 0.08
Nodes (19): authenticated(), cancel(), charged(), current(), describe(), on_event(), renewal_terms(), _set() (+11 more)

### Community 46 - "docs/README.md"
Cohesion: 0.18
Nodes (10): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Log, Security note, What is encrypted, What is not protected yet (honest gaps) (+2 more)

### Community 47 - "backup.py"
Cohesion: 0.50
Nodes (4): web, name, runs-on, timeout-minutes

### Community 48 - "leaktrace.py"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 49 - "compilerOptions"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 50 - "caddy"
Cohesion: 0.25
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 51 - "2026-12-07 04:00 IST: audit after PRs 21–35"
Cohesion: 0.20
Nodes (9): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `VAQARD_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, Log (+1 more)

### Community 52 - "rag.py"
Cohesion: 0.06
Nodes (36): concurrency, cancel-in-progress, group, DIGEST, IMAGE, env, name, permissions (+28 more)

### Community 53 - ".__init__"
Cohesion: 0.22
Nodes (9): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company (+1 more)

### Community 54 - "pages.ts"
Cohesion: 0.20
Nodes (10): name, permissions, runs-on, timeout-minutes, jobs, audit, name, permissions (+2 more)

### Community 55 - "Native apps and screenshot protection"
Cohesion: 0.12
Nodes (23): Shield, SHIELD_TEXT, startNativeCaptureAudit(), useScreenGuard(), ToastProvider(), initNative(), isNativeApp(), nativePlatform() (+15 more)

### Community 56 - "live_company"
Cohesion: 0.40
Nodes (3): test_pii_is_masked_and_masking_is_stable(), sanitize(), sub()

### Community 57 - "test_accounts.py"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 58 - "updates"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 59 - "README.md"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 60 - "agent.py"
Cohesion: 0.29
Nodes (6): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Log, Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 61 - "backups.py"
Cohesion: 0.22
Nodes (9): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (vaqard.vaquah.in), ₹0/month, Email sign-in codes, Log, Signed image updates (once `release.yml` has run on main), Two-factor after the first deploy with it (+1 more)

### Community 62 - "sanitize"
Cohesion: 0.22
Nodes (9): with, cache, cache-dependency-path, fetch-depth, if-no-files-found, name, node-version, path (+1 more)

### Community 63 - "Changelog"
Cohesion: 0.25
Nodes (8): 2026-12-04: v1, 2026-12-05 / 06: finale and first production install, 2026-12-06: commercial release (merged 6 Dec 23:03 IST to 7 Dec 02:22 IST), 2026-12-07: approved prices and repo rename, 2026-12-07: control plane, passphrase kit, docs, 2026-12-07: security follow-ups, Changelog, Unreleased (open PRs)

### Community 64 - "Settings"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 65 - "ProtectedHostViewController"
Cohesion: 0.15
Nodes (6): test_fts_query_is_safe(), test_snippet_escapes_html(), chunks(), _snippet(), safe_snippet(), to_fts_query()

### Community 66 - "Master plan"
Cohesion: 0.33
Nodes (6): Decisions, Decisions, Log, Master plan, Status board, Timeline

### Community 67 - "redis"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 68 - "pnpm-workspace.yaml"
Cohesion: 0.50
Nodes (3): overrides, tar, packages

### Community 69 - "0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90"
Cohesion: 0.09
Nodes (22): condition, environment, healthcheck, image, restart, security_opt, volumes, clamav (+14 more)

### Community 70 - "test_approvals.py"
Cohesion: 0.13
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 71 - "kit.py"
Cohesion: 0.09
Nodes (24): main(), key_id(), main(), _client(), test_bad_shares_are_caught(), test_every_k_subset_rebuilds_and_fewer_do_not(), test_split_kit_download_confirm_and_offline_rebuild(), test_split_kit_off_by_default() (+16 more)

### Community 72 - "_client"
Cohesion: 0.10
Nodes (20): build, command, environment, image, profiles, read_only, restart, security_opt (+12 more)

### Community 73 - "shamir.py"
Cohesion: 0.16
Nodes (9): _guard(), test_injection_text_in_documents_is_cut(), test_out_of_scope_chunks_dropped_and_context_capped(), _int(), LlmGuard, Report, _shingles(), strip_injection() (+1 more)

### Community 74 - ".application"
Cohesion: 0.16
Nodes (4): _payslips(), test_cache_keys_are_per_install(), test_semantic_only_hits_need_min_similarity(), TTLCache

### Community 75 - "io"
Cohesion: 0.26
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 76 - "test_breach_kit.py"
Cohesion: 0.30
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 77 - "RagSearch"
Cohesion: 0.05
Nodes (22): test_mask_ids(), Event, EventBatch, register(), capture(), clean(), ClientError, register() (+14 more)

### Community 78 - "pytest"
Cohesion: 0.06
Nodes (55): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+47 more)

### Community 79 - "test_employee_upload.py"
Cohesion: 0.54
Nodes (6): export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 80 - "adr/README.md"
Cohesion: 0.19
Nodes (4): _float(), _int(), LoadMeter, RagConfig

### Community 81 - "cells.py"
Cohesion: 0.25
Nodes (7): image, pull_policy, services, keygen, vaqard, image, pull_policy

### Community 82 - "ocr.py"
Cohesion: 0.35
Nodes (8): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available()

### Community 83 - "register"
Cohesion: 0.44
Nodes (10): _client(), _enrol(), _h(), test_admin_must_enrol_before_anything_else(), test_another_admin_resets_a_lost_phone(), test_employees_are_not_forced_and_can_opt_in(), test_rfc6238_reference_vector(), test_secret_is_stored_sealed_and_admins_cannot_turn_it_off() (+2 more)

### Community 86 - "crash.py"
Cohesion: 0.09
Nodes (32): _audit(), _demo(), test_access_log_drops_query_strings(), test_audit_details_mask_typed_secrets_ids_and_emails(), test_demo_password_never_reaches_the_browser(), test_demo_sign_in_is_off_outside_demo_mode(), test_validation_errors_do_not_echo_what_was_sent(), docs() (+24 more)

### Community 87 - "People"
Cohesion: 0.33
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 89 - "pytest"
Cohesion: 0.29
Nodes (6): Log, Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 91 - "utcnow"
Cohesion: 0.07
Nodes (38): period_end_text(), ServerSpec, emails(), log_event(), balance(), chargeable(), debit_session(), expire() (+30 more)

### Community 93 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^2.13.0, name, private, scripts, app, dev (+3 more)

### Community 95 - "Future updates (roadmap)"
Cohesion: 0.25
Nodes (8): Control plane follow-ups (after PR 30), Future updates (roadmap), Log, Not planned, Phase 1: product fixes on the same server (done, PRs 21–29), Phase 2: sell and run many companies, Phase 3: larger and regulated customers, Suggested next features (added 6 Dec 2026)

### Community 96 - "test_no_leaks.py"
Cohesion: 0.22
Nodes (3): client_info(), ClientInfo, RECORDERS

### Community 98 - "GeminiQueryEmbedder"
Cohesion: 0.25
Nodes (3): CapacitorApp, .body, CapacitorView

### Community 100 - "totp.py"
Cohesion: 0.15
Nodes (8): MainActivity, Build locally, Identity (rename here), Log, Native apps and screenshot protection, Screenshot protection by platform, Server side (`VAQARD_FEATURES=screen_protect`), Test on real devices before a release

### Community 101 - "startTracking"
Cohesion: 0.47
Nodes (3): Capacitor, SwiftUI, UIKit

### Community 102 - "test_cache_keys_are_per_install"
Cohesion: 0.22
Nodes (6): Before you release, Log, Never, Release, Release and roll back an install, Roll back

### Community 104 - "billing.py"
Cohesion: 0.25
Nodes (8): Data map (DPDP Act 2023, DPDP Rules 2025), Harkeswanen's control plane (PR 30), Inside each company install (one server per company), Leaves the install only when switched on, Log, Rights and duties covered in the product, Roles under the Act, Sub-processors (for the DPA)

### Community 105 - "json"
Cohesion: 0.40
Nodes (3): fake_gemini(), fake_transport(), _vec()

### Community 106 - "fitz"
Cohesion: 0.33
Nodes (5): description, identifier, permissions, $schema, windows

### Community 107 - "gate.py"
Cohesion: 0.09
Nodes (10): Agent, create_app(), agent(), _client(), _licence(), test_active_licence_passes_writes_and_tracks_activity(), test_forged_or_foreign_licences_are_refused(), test_heartbeat_against_the_control_plane() (+2 more)

### Community 108 - "Incident response"
Cohesion: 0.29
Nodes (7): History (5 Dec finale), Log, Operations, Product and design, Security and compliance, Start here, Vaqard documentation

### Community 109 - "Architecture"
Cohesion: 0.29
Nodes (7): Architecture, Control plane (6 Dec 2026), Log, Module map (`apps/api/vaqard`), Module map (apps/api/vaqard), One install, Request flows

### Community 110 - "Back up and restore an install"
Cohesion: 0.09
Nodes (20): Back up and restore an install, Data backup (manual), Key, Log, Nightly off-server backup (standalone install), Restore drill, Restore (same or new server), 1. Triage (first hour) (+12 more)

### Community 111 - "KavachBridgeViewController"
Cohesion: 0.33
Nodes (5): ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo, Consequences, Context, Decision, Log

### Community 113 - "ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo"
Cohesion: 0.33
Nodes (5): ADR-0004: Append-only, hash-chained audit log with post-quantum signed checkpoints, Consequences, Context, Decision, Log

### Community 114 - "Vaqard HTTP API (v1)"
Cohesion: 0.33
Nodes (5): ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none, Consequences, Context, Decision, Log

### Community 127 - "layout.ts"
Cohesion: 0.11
Nodes (21): rupees(), CSS_PATH, current(), ESC, JS_PATH, JSON_LD, megaMenu(), NAV (+13 more)

### Community 128 - "on"
Cohesion: 0.33
Nodes (5): ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default, Consequences, Context, Decision, Log

### Community 129 - "ops.test.ts"
Cohesion: 0.33
Nodes (5): ADR-0008: Company-defined role ladder and permission matrix, no built-in admin, Consequences, Context, Decision, Log

### Community 130 - "2026-12-07 04:00 IST: audit after PRs 21–35"
Cohesion: 0.29
Nodes (7): 2026-12-07 04:00 IST: audit after PRs 21–35, Built and verified, Log, Owner steps before the first paying company, Production readiness audit, Security and operations gaps left (not features), Waiting to merge

### Community 131 - "Master plan"
Cohesion: 0.33
Nodes (5): ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM, Consequences, Context, Decision, Log

### Community 132 - "docker"
Cohesion: 0.33
Nodes (5): ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback, Consequences, Context, Decision, Log

### Community 133 - "build.rs"
Cohesion: 0.33
Nodes (5): ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero, Consequences, Context, Decision, Log

### Community 135 - "gate.py"
Cohesion: 0.15
Nodes (18): _company(), gate_code(), gate_page(), gate_status(), _gate_user(), gate_verify(), status(), wake() (+10 more)

### Community 136 - "doc_log.py"
Cohesion: 0.52
Nodes (4): git(), history(), main(), render()

### Community 137 - "backup.py"
Cohesion: 0.33
Nodes (5): ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs), Consequences, Context, Decision, Log

### Community 138 - "kavach/mailer.py"
Cohesion: 0.33
Nodes (5): Change note: role-based access with a per-access audit log, Log, Show it live (about 3 minutes), Tests that prove it, The change we were given

### Community 140 - "android/build.gradle"
Cohesion: 0.25
Nodes (8): 1. The public install (vaqard.vaquah.in), 2. Before the first paying company, 3. Apps (only when wanted), Control plane accounts (PR 30), Done, Log, Owner setup guide, Resend key for email sign-in codes on kavach/vaqard (asked 6 Dec)

### Community 141 - "capacitor.settings.gradle"
Cohesion: 0.13
Nodes (19): test_codes_are_unambiguous_and_unique(), _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), lookup() (+11 more)

### Community 142 - "ops.test.ts"
Cohesion: 0.40
Nodes (3): migrateStorage(), EVENT_NAME, SITE_JS

### Community 143 - "GeminiQueryEmbedder"
Cohesion: 0.53
Nodes (6): startTracking(), add(), flush(), onClick(), onHide(), onRoute()

### Community 144 - "backup.py"
Cohesion: 0.16
Nodes (13): BackupError, checkpoints(), decrypt(), derive_key(), _files(), _is_sqlite(), main(), _post() (+5 more)

### Community 145 - "portal.py"
Cohesion: 0.22
Nodes (32): company(), after_hours_people(), always_on(), autopay_return(), autopay_switch(), _back(), billing_login(), billing_login_form() (+24 more)

### Community 146 - "test"
Cohesion: 0.05
Nodes (41): run, CP_TEST_DATABASE_URL, POSTGRES_DB, POSTGRES_PASSWORD, name, runs-on, steps, timeout-minutes (+33 more)

### Community 147 - "lifecycle.py"
Cohesion: 0.11
Nodes (11): done(), _due_after(), housekeeping(), last_done(), _one(), purge(), _remove(), start() (+3 more)

### Community 148 - "console.py"
Cohesion: 0.10
Nodes (31): always_on_off(), always_on_order(), _apply(), BillingError, change_plan(), Checkout, credits_order(), _invoice() (+23 more)

### Community 149 - "useAuth"
Cohesion: 0.21
Nodes (24): adjust_credits(), audit(), audit_log(), _cell(), _csrf(), customer(), customers(), dashboard() (+16 more)

### Community 150 - "pages.ts"
Cohesion: 0.21
Nodes (32): icon(), esc(), btn(), contact(), ctaBand(), disclosure(), download(), faq() (+24 more)

### Community 151 - "scripts"
Cohesion: 0.09
Nodes (28): App(), PAGES, useAuth(), HelpDialog(), useNav(), ShieldIcon(), StackedLogo(), startErrorReports() (+20 more)

### Community 153 - "live_company"
Cohesion: 0.08
Nodes (60): new_totp_secret(), totp_at(), grant(), unb64(), verify(), company_id(), live_company(), mon() (+52 more)

### Community 154 - "control/auth.py"
Cohesion: 0.09
Nodes (24): accept_invite(), check_code(), create_session(), csrf_ok(), csrf_token(), end_session(), invited(), issue_code() (+16 more)

### Community 155 - "live_company"
Cohesion: 0.31
Nodes (4): business(), customer(), fixed(), margin()

### Community 156 - "test_backups.py"
Cohesion: 0.19
Nodes (10): restore(), beat(), register_and_beat(), token(), _data(), _make(), test_damaged_or_foreign_backups_are_refused(), test_round_trip_restores_data_and_live_database() (+2 more)

### Community 157 - "kit.py"
Cohesion: 0.10
Nodes (19): GH_TOKEN, REF, jobs, push, name, on, push, workflow_dispatch (+11 more)

### Community 159 - "test_llm_guard.py"
Cohesion: 0.39
Nodes (8): steps, steps, steps, if, name, run, uses, working-directory

### Community 160 - "test_screen_protect.py"
Cohesion: 0.24
Nodes (13): client(), first_doc(), last(), login(), make(), set_mode(), test_apps_mode_refuses_the_browser_with_audit(), test_capture_attempts_are_audited_with_the_document_only_if_visible() (+5 more)

### Community 162 - "ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`"
Cohesion: 0.40
Nodes (5): ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`, Consequences, Context, Decision, Log

### Community 163 - "PRICING.md"
Cohesion: 0.15
Nodes (9): How the numbers are built, Log, Pricing (current proposal), margin(), min_fee(), CI when the repo goes private (6 Dec 2026), Log, Steps, in this order (+1 more)

### Community 164 - "test_console.py"
Cohesion: 0.40
Nodes (5): ADR-0023: Code identifiers renamed to Vaqard; names stored in data are kept, Consequences, Context, Decision, Log

### Community 165 - "postgres"
Cohesion: 0.17
Nodes (12): POSTGRES_DB, POSTGRES_PASSWORD_FILE, POSTGRES_USER, interval, retries, test, environment, healthcheck (+4 more)

### Community 166 - "worker"
Cohesion: 0.17
Nodes (12): disable, worker, build, command, env_file, healthcheck, image, read_only (+4 more)

### Community 167 - "ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default"
Cohesion: 0.18
Nodes (11): ENABLE_ADMIN, ENABLE_OPENAPI, ENABLE_USER_REGISTRATION, SERVER_ROLE, depends_on, env_file, environment, image (+3 more)

### Community 168 - "esc"
Cohesion: 0.25
Nodes (8): name, runs-on, strategy, timeout-minutes, desktop, os, fail-fast, matrix

### Community 169 - "Finale checklist"
Cohesion: 0.50
Nodes (4): Build, Finale checklist, Log, Owner (manual)

### Community 170 - "content.ts"
Cohesion: 0.22
Nodes (9): FAQ, Feature, featureBySlug(), FEATURES, PRICING, SITE, cache, IconName (+1 more)

### Community 171 - "People"
Cohesion: 0.25
Nodes (8): on, pull_request, push, workflow_dispatch, paths, branches, paths, tags

### Community 172 - "web"
Cohesion: 0.22
Nodes (9): web, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 173 - "x-control"
Cohesion: 0.22
Nodes (9): x-control, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 174 - "test_roles_permissions.py"
Cohesion: 0.33
Nodes (6): with, cache, name, node-version, path, retention-days

### Community 175 - "Working on this repo"
Cohesion: 0.67
Nodes (3): graphify (repo knowledge graph), Log, Working on this repo

### Community 176 - "Runbook: control plane (deploy, operate, recover)"
Cohesion: 0.22
Nodes (9): 1. One-time Oracle setup (Harkeswanen tenancy, Pay As You Go), 2. Deploy the control plane, 3. First real company (test mode end to end), 4. Everyday operations, 5. Backups and recovery, Company servers (nightly, ADR 0022), Control plane, Log (+1 more)

### Community 177 - "support.py"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 178 - "test_console.py"
Cohesion: 0.29
Nodes (6): services, volumes, caddy-config, caddy-data, glitchtip-uploads, pg-data

### Community 179 - "PRICING.md"
Cohesion: 0.29
Nodes (7): depends_on, env_file, image, ports, restart, volumes, caddy

### Community 180 - "fake_gemini"
Cohesion: 0.67
Nodes (3): concurrency, cancel-in-progress, group

### Community 181 - "test_progress.py"
Cohesion: 0.29
Nodes (7): Contributing to Vaqard, Docs (owner rule, as in Invaq), Log, Rules that protect customers, Secrets, Style, Workflow

### Community 182 - "Harkeswanen control plane"
Cohesion: 0.29
Nodes (7): Harkeswanen control plane, How the pieces talk, Limits to know, Log, Run it locally, Run the tests, Settings

### Community 184 - "articles.ts"
Cohesion: 0.40
Nodes (5): if, name, runs-on, timeout-minutes, ios

### Community 185 - "Roles"
Cohesion: 0.40
Nodes (5): postgres, condition, depends_on, depends_on, depends_on

### Community 186 - "ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519"
Cohesion: 0.33
Nodes (5): ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519, Consequences, Context, Decision, Log

### Community 187 - "test_email_otp.py"
Cohesion: 0.33
Nodes (5): ADR-0005: One install, one server and one master key per company, Consequences, Context, Decision, Log

### Community 188 - "ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer"
Cohesion: 0.33
Nodes (5): ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer, Consequences, Context, Decision, Log

### Community 189 - "control/auth.py"
Cohesion: 0.33
Nodes (5): ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection, Consequences, Context, Decision, Log

### Community 190 - "oracle_per_install.py"
Cohesion: 0.33
Nodes (5): 0016. Control plane is a separate package, Consequences, Context, Decision, Log

### Community 191 - "0017. Razorpay as the payment gateway"
Cohesion: 0.33
Nodes (5): 0017. Razorpay as the payment gateway, Consequences, Context, Decision, Log

### Community 192 - "0018. PostgreSQL records database with append-only ledgers"
Cohesion: 0.33
Nodes (5): 0018. PostgreSQL records database with append-only ledgers, Consequences, Context, Decision, Log

### Community 193 - "test_audit_export.py"
Cohesion: 0.33
Nodes (5): 0019. Scale-to-zero with office hours, a wake gate and a cell agent, Consequences, Context, Decision, Log

### Community 194 - "0021. Self-hosted GlitchTip for crash reports"
Cohesion: 0.33
Nodes (5): 0021. Self-hosted GlitchTip for crash reports, Consequences, Context, Decision, Log

### Community 195 - "steps"
Cohesion: 0.33
Nodes (5): 0022. UPI AutoPay renewals and nightly encrypted backups, AutoPay, Backups, Log, Rejected

### Community 196 - "Staging install"
Cohesion: 0.67
Nodes (3): Set up (once), Staging install, Use

### Community 197 - "on"
Cohesion: 1.00
Nodes (3): poll(), say(), wake()

### Community 198 - "with"
Cohesion: 0.40
Nodes (4): 0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90, Consequences, Decision, Log

### Community 203 - "android"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, android

### Community 204 - "verhoeff_ok"
Cohesion: 0.67
Nodes (3): _aadhaar(), aadhaar(), verhoeff_ok()

## Knowledge Gaps
- **3 isolated node(s):** `vaqard-desktop`, `.isCaptured`, `PackageDescription`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1340 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **33 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `test_ops.py` to `Request`, `lucide-react`, `apps.yml`, `account_links.py`, `test_leak_tracer.py`, `autopay.py`, `capacitor.settings.gradle`, `api.ts`, `io`, `shamir.py`, `Database`, `Settings`, `control/auth.py`, `Insights.tsx`, `test_screen_protect.py`, `mobile/package.json`, `tauri.conf.json`, `otp.py`, `ProtectedHostViewController`, `test_approvals.py`, `kit.py`, `test_breach_kit.py`, `RagSearch`, `pytest`, `test_employee_upload.py`, `ocr.py`, `register`, `crash.py`?**
  _High betweenness centrality (0.075) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `create_app()` (e.g. with `AuditLog` and `LoginRefused`) actually correct?**
  _`create_app()` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `vaqard-desktop`, `.isCaptured`, `PackageDescription` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `lucide-react` be split into smaller, more focused modules?**
  _Cohesion score 0.08 - nodes in this community are weakly interconnected._
- **Why does `Final-round changes: ready to switch on` connect `crash.py` to `test_ops.py`, `lucide-react`, `utcnow`, `otp.py`, `RagSearch`, `Database`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Are the 42 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 42 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_ops.py` be split into smaller, more focused modules?**
  _Cohesion score 0.04118050789293068 - nodes in this community are weakly interconnected._