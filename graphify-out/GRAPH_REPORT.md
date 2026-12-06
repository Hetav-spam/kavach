# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 309 files · ~200,481 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 42 file(s) not represented in the graph (top: (none) 14, .xml 10, .example 3)

## Summary
- 3505 nodes · 8871 edges · 203 communities (175 shown, 28 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 354 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ba330699`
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
- Database
- test_proofs.py
- hmac
- mount
- api
- Alerts
- autopay.py
- ADR-0002: SQLite + FTS5 as the only database
- api.ts
- native.ts
- test_rag.py
- io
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
- test_leak_tracer.py
- LlmGuard
- ADR-0002: SQLite + FTS5 as the only database
- json
- mobile/package.json
- otp.py
- utcnow
- People
- test_commercial.py
- tauri.conf.json
- test_split_recovery.py
- sitePages
- Future updates (roadmap)
- package.json
- create_app
- crash.py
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
- org.py
- Settings
- ProtectedHostViewController
- test_billing.py
- redis
- vaqard
- 0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90
- test_approvals.py
- kit.py
- _client
- shamir.py
- .application
- utcnow
- scripts
- RagSearch
- audit_export.py
- test_employee_upload.py
- adr/README.md
- cells.py
- fleet.py
- register
- experiments.py
- api
- crash.py
- Finale checklist
- Demo runbook (finale, 5 Dec 2026)
- pytest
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
- Incident response
- org.py
- .__init__
- KavachBridgeViewController
- Changelog
- ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo
- Vaqard HTTP API (v1)
- pytest
- test_lifecycle.py
- ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM
- ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero
- ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer
- site.test.ts
- ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`
- adr/README.md
- User
- test_cache_keys_are_per_install
- credits.py
- fitz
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
- lifecycle.py
- console.py
- useAuth
- pages.ts
- scripts
- gate.py
- test_autopay.py
- verhoeff_ok
- live_company
- gate.py
- kit.py
- ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519
- test_llm_guard.py
- test_screen_protect.py
- Upload.tsx
- credits.py
- PRICING.md
- test_console.py
- postgres
- worker
- ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default
- esc
- test_access_audit.py
- content.ts
- People
- web
- x-control
- test_roles_permissions.py
- sanitize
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
- test_audit_export.py
- steps
- desktop
- on
- with
- ios
- android

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 200 edges
2. `Database` - 71 edges
3. `utcnow()` - 71 edges
4. `Settings` - 70 edges
5. `useAuth()` - 65 edges
6. `react` - 50 edges
7. `write_master_secret()` - 47 edges
8. `now_iso()` - 45 edges
9. `aware()` - 44 edges
10. `log_event()` - 42 edges

## Surprising Connections (you probably didn't know these)
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/vaqard/main.py
- `Decision` --references--> `audit_log()`  [INFERRED]
  docs/adr/0004-append-only-hash-chained-audit-log.md → control-plane/control/console.py
- `Request flows` --references--> `audit_log()`  [INFERRED]
  docs/ARCHITECTURE.md → control-plane/control/console.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/vaqard/main.py
- `Final-round changes: ready to switch on` --references--> `store()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/vaqard/vault.py

## Import Cycles
- 2-file cycle: `control-plane/control/autopay.py -> control-plane/control/billing.py -> control-plane/control/autopay.py`

## Communities (203 total, 28 thin omitted)

### Community 0 - "lucide-react"
Cohesion: 0.07
Nodes (45): AccessEntry, Account, ApiError, ApprovalTicket, Decoy, DeletionRequest, DocTypeDef, InsiderAlert (+37 more)

### Community 1 - "test_ops.py"
Cohesion: 0.14
Nodes (25): audit(), client(), _exp(), login(), outbox(), reports(), set_email(), _settings() (+17 more)

### Community 2 - "Request"
Cohesion: 0.05
Nodes (75): Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, tierOf(), Article, BrandCard() (+67 more)

### Community 3 - "lucide-react"
Cohesion: 0.10
Nodes (33): asList(), KDocument, qs(), VaultProof, ACTION_GROUP, ScanBadge(), TypeBadge(), CopyLinkButton() (+25 more)

### Community 4 - "ops.py"
Cohesion: 0.06
Nodes (23): test_scrub_removes_people_and_secrets(), capture(), clean(), ClientError, register(), client_error(), scrub(), start() (+15 more)

### Community 5 - "apps.yml"
Cohesion: 0.25
Nodes (7): concurrency, cancel-in-progress, group, jobs, name, permissions, contents

### Community 6 - "account_links.py"
Cohesion: 0.12
Nodes (16): ForgotBody, _now(), register(), check(), digest(), forgot(), invite(), issue() (+8 more)

### Community 7 - "Database"
Cohesion: 0.13
Nodes (23): Database, lookup(), _bind_master_key(), audit_verify(), my_access(), my_progress(), open_request_count(), _all_passed() (+15 more)

### Community 8 - "test_proofs.py"
Cohesion: 0.09
Nodes (32): _audit(), _demo(), test_access_log_drops_query_strings(), test_audit_details_mask_typed_secrets_ids_and_emails(), test_demo_password_never_reaches_the_browser(), test_demo_sign_in_is_off_outside_demo_mode(), test_validation_errors_do_not_echo_what_was_sent(), docs() (+24 more)

### Community 9 - "hmac"
Cohesion: 0.14
Nodes (19): check_second_factor(), throttle(), totp_enable(), totp_start(), _backup_hash(), code_at(), issue_challenge(), _keys() (+11 more)

### Community 10 - "mount"
Cohesion: 0.10
Nodes (33): all_roles(), approval_problems(), can_assign(), problems(), rank_of(), role_row(), now_iso(), can_open() (+25 more)

### Community 11 - "api"
Cohesion: 0.09
Nodes (26): api, AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, AuditVerify, Incident, TotpEnrolment (+18 more)

### Community 12 - "Alerts"
Cohesion: 0.10
Nodes (6): Alerts, _env_int(), _iso(), _now(), routes(), Rules

### Community 13 - "autopay.py"
Cohesion: 0.10
Nodes (15): authenticated(), cancel(), charged(), current(), describe(), on_event(), renewal_terms(), _set() (+7 more)

### Community 14 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.08
Nodes (31): dependencies, @capacitor/core@^9.1.0, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, pdfjs-dist@^6.5.438, react@^19.3.1, react-dom@^19.3.1 (+23 more)

### Community 15 - "api.ts"
Cohesion: 0.07
Nodes (38): AppConfig, APPROVABLE, AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DemoLogin, errorMessage() (+30 more)

### Community 16 - "native.ts"
Cohesion: 0.13
Nodes (21): Shield, SHIELD_TEXT, startNativeCaptureAudit(), useScreenGuard(), initNative(), isNativeApp(), nativePlatform(), needsServer() (+13 more)

### Community 17 - "test_rag.py"
Cohesion: 0.08
Nodes (25): 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting, 3.3 Payments and app stores, 3.4 Other fixed costs (per month, ex-GST) (+17 more)

### Community 18 - "io"
Cohesion: 0.26
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 19 - "utcnow"
Cohesion: 0.11
Nodes (21): CSS_PATH, current(), ESC, JS_PATH, JSON_LD, megaMenu(), NAV, renderPage() (+13 more)

### Community 20 - "shamir.py"
Cohesion: 0.22
Nodes (13): key_id(), main(), test_bad_shares_are_caught(), split_recovery_kit(), _checksum(), combine(), decode(), _div() (+5 more)

### Community 21 - "BreachKit"
Cohesion: 0.13
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 22 - "react"
Cohesion: 0.06
Nodes (36): concurrency, cancel-in-progress, group, DIGEST, IMAGE, env, name, permissions (+28 more)

### Community 23 - "vaqard/main.py"
Cohesion: 0.13
Nodes (22): CaptureEventBody, DeleteRequestBody, DemoLoginBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody (+14 more)

### Community 24 - "docs/README.md"
Cohesion: 0.15
Nodes (9): graphify (repo knowledge graph), Log, Working on this repo, Chat log, Log, Master prompt (owner's brief), Log, Other checks (+1 more)

### Community 25 - "environment"
Cohesion: 0.06
Nodes (31): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, OLLAMA_API_KEY, OLLAMA_MODEL, OLLAMA_URL, VAQARD_AI_PROVIDER, VAQARD_EMAIL_OTP (+23 more)

### Community 26 - "analyze"
Cohesion: 0.06
Nodes (31): if, name, runs-on, steps, strategy, timeout-minutes, jobs, analyze (+23 more)

### Community 27 - "crypto.py"
Cohesion: 0.07
Nodes (25): test_other_master_cannot_unwrap(), test_rules_pick_best_and_tie_defers(), test_snippet_escapes_html(), test_wrap_roundtrip_and_binding(), WatchedAuditLog, AuditLog, _entry_hash(), decrypt_file() (+17 more)

### Community 28 - "test_rag.py"
Cohesion: 0.40
Nodes (3): fake_gemini(), fake_transport(), _vec()

### Community 29 - "Insights.tsx"
Cohesion: 0.13
Nodes (27): HELP_EVENT, KINDS, DataRequest, ExperimentResult, ExperimentVariant, ops, SalesLead, startErrorReports() (+19 more)

### Community 30 - "test_leak_tracer.py"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 31 - "LlmGuard"
Cohesion: 0.16
Nodes (9): _guard(), test_injection_text_in_documents_is_cut(), test_out_of_scope_chunks_dropped_and_context_capped(), _int(), LlmGuard, Report, _shingles(), strip_injection() (+1 more)

### Community 32 - "ADR-0002: SQLite + FTS5 as the only database"
Cohesion: 0.33
Nodes (5): ADR-0002: SQLite + FTS5 as the only database, Consequences, Context, Decision, Log

### Community 33 - "json"
Cohesion: 0.07
Nodes (24): test_upgrade_keeps_what_older_roles_could_do(), effective_approvals(), lockout_problem(), role_json(), upgrade(), hash_password(), load_user(), user_from_token() (+16 more)

### Community 34 - "mobile/package.json"
Cohesion: 0.10
Nodes (21): config, dependencies, @capacitor/android@^9.1.0, @capacitor/core@^9.1.0, @capacitor/ios@^9.1.0, description, devDependencies, @capacitor/cli@^9.1.0 (+13 more)

### Community 35 - "otp.py"
Cohesion: 0.10
Nodes (19): authenticate(), LoginRefused, demo_login(), login(), otp_resend(), email_for(), session_or_code(), test_email() (+11 more)

### Community 36 - "utcnow"
Cohesion: 0.09
Nodes (34): always_on_off(), always_on_order(), _apply(), apply_paid(), BillingError, change_plan(), Checkout, confirm_payment() (+26 more)

### Community 37 - "People"
Cohesion: 0.33
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 38 - "test_commercial.py"
Cohesion: 0.18
Nodes (19): _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured(), test_every_type_is_watermarked_on_view_and_download_even_with_the_flag_off() (+11 more)

### Community 39 - "tauri.conf.json"
Cohesion: 0.10
Nodes (19): app, security, windows, build, beforeBuildCommand, beforeDevCommand, devUrl, frontendDist (+11 more)

### Community 40 - "test_split_recovery.py"
Cohesion: 0.20
Nodes (8): _client(), test_every_k_subset_rebuilds_and_fewer_do_not(), test_split_kit_download_confirm_and_offline_rebuild(), test_split_kit_off_by_default(), git(), history(), main(), render()

### Community 41 - "sitePages"
Cohesion: 0.25
Nodes (16): contact(), ctaBand(), disclosure(), download(), faq(), featuresIndex(), head(), help() (+8 more)

### Community 42 - "Future updates (roadmap)"
Cohesion: 0.25
Nodes (8): Control plane follow-ups (after PR 30), Future updates (roadmap), Log, Not planned, Phase 1: product fixes on the same server (done, PRs 21–29), Phase 2: sell and run many companies, Phase 3: larger and regulated customers, Suggested next features (added 6 Dec 2026)

### Community 43 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 44 - "create_app"
Cohesion: 0.05
Nodes (62): password_problem(), get_mode(), set_mode(), create_app(), approve(), can_upload(), change_password(), _check_approvals() (+54 more)

### Community 45 - "crash.py"
Cohesion: 0.48
Nodes (4): clean(), init(), scrub(), _walk()

### Community 46 - "docs/README.md"
Cohesion: 0.05
Nodes (23): build(), LazyCloud, main(), app_env(), _env(), render(), load(), Settings (+15 more)

### Community 47 - "backup.py"
Cohesion: 0.09
Nodes (19): main(), BackupError, decrypt(), derive_key(), _Encryptor, _files(), _is_sqlite(), main() (+11 more)

### Community 48 - "leaktrace.py"
Cohesion: 0.10
Nodes (25): test_codes_are_unambiguous_and_unique(), _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload() (+17 more)

### Community 49 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 50 - "caddy"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, VAQARD_DOMAIN, VAQARD_TRUST_PROXY (+8 more)

### Community 51 - "2026-12-07 04:00 IST: audit after PRs 21–35"
Cohesion: 0.29
Nodes (7): 2026-12-07 04:00 IST: audit after PRs 21–35, Built and verified, Log, Owner steps before the first paying company, Production readiness audit, Security and operations gaps left (not features), Waiting to merge

### Community 52 - "rag.py"
Cohesion: 0.11
Nodes (12): test_provider_switch(), by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt() (+4 more)

### Community 53 - ".__init__"
Cohesion: 0.19
Nodes (4): _float(), _int(), LoadMeter, RagConfig

### Community 54 - "pages.ts"
Cohesion: 0.18
Nodes (15): ARTICLES, runs(), FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees() (+7 more)

### Community 55 - "Native apps and screenshot protection"
Cohesion: 0.15
Nodes (8): MainActivity, Build locally, Identity (rename here), Log, Native apps and screenshot protection, Screenshot protection by platform, Server side (`VAQARD_FEATURES=screen_protect`), Test on real devices before a release

### Community 56 - "live_company"
Cohesion: 0.14
Nodes (28): grant(), unb64(), verify(), token(), live_company(), mon(), set_period_end(), _asleep() (+20 more)

### Community 57 - "test_accounts.py"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department(), test_lockout_after_five_failures_and_admin_reset_unlocks() (+2 more)

### Community 58 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 59 - "README.md"
Cohesion: 0.08
Nodes (23): Harkeswanen control plane, How the pieces talk, Limits to know, Log, Run it locally, Run the tests, Settings, Log (+15 more)

### Community 60 - "agent.py"
Cohesion: 0.11
Nodes (5): RateLimiter, _b64d(), verify_licence(), beat(), register_and_beat()

### Community 61 - "backups.py"
Cohesion: 0.08
Nodes (16): done(), _due_after(), housekeeping(), last_done(), _one(), purge(), _remove(), start() (+8 more)

### Community 62 - "sanitize"
Cohesion: 0.40
Nodes (3): test_pii_is_masked_and_masking_is_stable(), sanitize(), sub()

### Community 63 - "org.py"
Cohesion: 0.09
Nodes (10): AckBody, DecoyBody, Event, EventBatch, register(), ApprovalBody, OrderBody, RoleBody (+2 more)

### Community 64 - "Settings"
Cohesion: 0.10
Nodes (24): client(), client(), test_setup_code_guards_a_public_fresh_install(), client(), client(), client(), _client(), test_off_by_default_dashboard_at_root() (+16 more)

### Community 66 - "test_billing.py"
Cohesion: 0.22
Nodes (23): company_id(), pay(), row(), signup(), _approve(), _charged(), _setup(), test_a_charge_renews_exactly_once() (+15 more)

### Community 67 - "redis"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 68 - "vaqard"
Cohesion: 0.15
Nodes (13): redis, condition, vaqard, depends_on, extra_hosts, image, networks, ports (+5 more)

### Community 69 - "0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90"
Cohesion: 0.40
Nodes (4): 0020. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90, Consequences, Decision, Log

### Community 70 - "test_approvals.py"
Cohesion: 0.47
Nodes (8): last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection(), up()

### Community 71 - "kit.py"
Cohesion: 0.30
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 72 - "_client"
Cohesion: 0.15
Nodes (27): _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_poisoned_document_cannot_steer_the_model(), _client() (+19 more)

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
Cohesion: 0.15
Nodes (3): _key(), mask(), RagSearch

### Community 78 - "audit_export.py"
Cohesion: 0.28
Nodes (3): build_xlsx(), outcome_of(), _text()

### Community 79 - "test_employee_upload.py"
Cohesion: 0.51
Nodes (8): ask(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload(), upload()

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

### Community 87 - "Finale checklist"
Cohesion: 0.50
Nodes (4): Build, Finale checklist, Log, Owner (manual)

### Community 88 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.20
Nodes (9): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `VAQARD_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, Log (+1 more)

### Community 89 - "pytest"
Cohesion: 0.09
Nodes (10): Agent, create_app(), agent(), _client(), _licence(), test_active_licence_passes_writes_and_tracks_activity(), test_forged_or_foreign_licences_are_refused(), test_heartbeat_against_the_control_plane() (+2 more)

### Community 90 - "Contributing to Vaqard"
Cohesion: 0.22
Nodes (6): Before you release, Log, Never, Release, Release and roll back an install, Roll back

### Community 91 - "Security note"
Cohesion: 0.18
Nodes (10): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Log, Security note, What is encrypted, What is not protected yet (honest gaps) (+2 more)

### Community 92 - "authenticate"
Cohesion: 0.25
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 93 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.22
Nodes (9): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company (+1 more)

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
Cohesion: 0.29
Nodes (7): Contributing to Vaqard, Docs (owner rule, as in Invaq), Log, Rules that protect customers, Secrets, Style, Workflow

### Community 103 - "org.py"
Cohesion: 0.25
Nodes (8): Data map (DPDP Act 2023, DPDP Rules 2025), Harkeswanen's control plane (PR 30), Inside each company install (one server per company), Leaves the install only when switched on, Log, Rights and duties covered in the product, Roles under the Act, Sub-processors (for the DPA)

### Community 104 - "billing.py"
Cohesion: 0.29
Nodes (7): History (5 Dec finale), Log, Operations, Product and design, Security and compliance, Start here, Vaqard documentation

### Community 105 - "json"
Cohesion: 0.29
Nodes (6): Log, Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 106 - "fitz"
Cohesion: 0.29
Nodes (6): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Log, Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 107 - "gate.py"
Cohesion: 0.22
Nodes (9): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (vaqard.vaquah.in), ₹0/month, Email sign-in codes, Log, Signed image updates (once `release.yml` has run on main), Two-factor after the first deploy with it (+1 more)

### Community 108 - "Incident response"
Cohesion: 0.09
Nodes (18): ADR-0006: The company owner holds the only copy of the key (Recovery Kit); Harkeswanen holds none, Consequences, Context, Decision, Log, Back up and restore an install, Data backup (manual), Key (+10 more)

### Community 109 - "org.py"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 110 - ".__init__"
Cohesion: 0.22
Nodes (32): company(), after_hours_people(), always_on(), autopay_return(), autopay_switch(), _back(), billing_login(), billing_login_form() (+24 more)

### Community 112 - "Changelog"
Cohesion: 0.25
Nodes (8): 2026-12-04: v1, 2026-12-05 / 06: finale and first production install, 2026-12-06: commercial release (merged 6 Dec 23:03 IST to 7 Dec 02:22 IST), 2026-12-07: approved prices and repo rename, 2026-12-07: control plane, passphrase kit, docs, 2026-12-07: security follow-ups, Changelog, Unreleased (open PRs)

### Community 113 - "ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo"
Cohesion: 0.33
Nodes (5): ADR-0001: Python (FastAPI) API inside a pnpm + Turborepo monorepo, Consequences, Context, Decision, Log

### Community 114 - "Vaqard HTTP API (v1)"
Cohesion: 0.09
Nodes (23): upload_request(), audit_export(), delete_request(), list_documents(), retype(), vault_proof(), view(), visible_doc() (+15 more)

### Community 115 - "pytest"
Cohesion: 0.23
Nodes (16): alerts(), _client(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once() (+8 more)

### Community 116 - "test_lifecycle.py"
Cohesion: 0.33
Nodes (5): ADR-0008: Company-defined role ladder and permission matrix, no built-in admin, Consequences, Context, Decision, Log

### Community 117 - "ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM"
Cohesion: 0.05
Nodes (41): run, CP_TEST_DATABASE_URL, POSTGRES_DB, POSTGRES_PASSWORD, name, runs-on, steps, timeout-minutes (+33 more)

### Community 118 - "ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero"
Cohesion: 0.33
Nodes (5): ADR-0011: Hosting on Oracle Cloud, one Arm server per company, scale-to-zero, Consequences, Context, Decision, Log

### Community 119 - "ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer"
Cohesion: 0.33
Nodes (5): ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer, Consequences, Context, Decision, Log

### Community 120 - "site.test.ts"
Cohesion: 0.33
Nodes (5): ADR-0013: Native app shells (Capacitor, Tauri) with screenshot protection, Consequences, Context, Decision, Log

### Community 121 - "ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`"
Cohesion: 0.40
Nodes (5): ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`, Consequences, Context, Decision, Log

### Community 122 - "adr/README.md"
Cohesion: 0.05
Nodes (32): ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM, Consequences, Context, Decision, Log, ADR-0015: Email over plain SMTP per install (Resend for Harkeswanen's own installs), Consequences, Context (+24 more)

### Community 123 - "User"
Cohesion: 0.14
Nodes (10): test_fts_query_is_safe(), issue_token(), User, visible_clause(), search(), Denied, take_approval(), safe_snippet() (+2 more)

### Community 124 - "test_cache_keys_are_per_install"
Cohesion: 0.16
Nodes (4): _payslips(), test_cache_keys_are_per_install(), test_semantic_only_hits_need_min_similarity(), TTLCache

### Community 125 - "credits.py"
Cohesion: 0.25
Nodes (8): 1. The public install (vaqard.vaquah.in), 2. Before the first paying company, 3. Apps (only when wanted), Control plane accounts (PR 30), Done, Log, Owner setup guide, Resend key for email sign-in codes on kavach/vaqard (asked 6 Dec)

### Community 126 - "fitz"
Cohesion: 0.23
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 127 - "layout.ts"
Cohesion: 0.33
Nodes (6): At setup (company owner), Log, Master key: Recovery Kit, split shares and wrong-key starts, Restore the key on a new server, Suspected key exposure, "This vault was created with a different master key"

### Community 128 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 129 - "ops.test.ts"
Cohesion: 0.29
Nodes (5): vitest@^5.1.2, migrateStorage(), EVENT_NAME, SITE_JS, vitest

### Community 131 - "Master plan"
Cohesion: 0.33
Nodes (6): Decisions, Decisions, Log, Master plan, Status board, Timeline

### Community 132 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 146 - "test"
Cohesion: 0.25
Nodes (7): image, pull_policy, services, keygen, vaqard, image, pull_policy

### Community 147 - "lifecycle.py"
Cohesion: 0.11
Nodes (25): ServerSpec, emails(), log_event(), token(), aware(), utcnow(), close_session(), Fleet (+17 more)

### Community 148 - "console.py"
Cohesion: 0.11
Nodes (39): employees(), otpauth_uri(), adjust_credits(), audit(), audit_log(), _cell(), _csrf(), customer() (+31 more)

### Community 149 - "useAuth"
Cohesion: 0.08
Nodes (33): App(), PAGES, OtpPending, useAuth(), ForgotPassword(), HelpDialog(), useNav(), ShieldIcon() (+25 more)

### Community 150 - "pages.ts"
Cohesion: 0.33
Nodes (5): ADR-0005: One install, one server and one master key per company, Consequences, Context, Decision, Log

### Community 151 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 152 - "gate.py"
Cohesion: 0.33
Nodes (5): ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback, Consequences, Context, Decision, Log

### Community 153 - "test_autopay.py"
Cohesion: 0.10
Nodes (19): GH_TOKEN, REF, jobs, push, name, on, push, workflow_dispatch (+11 more)

### Community 154 - "verhoeff_ok"
Cohesion: 0.67
Nodes (3): _aadhaar(), aadhaar(), verhoeff_ok()

### Community 156 - "gate.py"
Cohesion: 0.14
Nodes (19): _company(), gate_code(), gate_page(), gate_status(), _gate_user(), gate_verify(), status(), wake() (+11 more)

### Community 157 - "kit.py"
Cohesion: 0.26
Nodes (7): main(), key_id_in(), KitError, seal(), _stretch(), unseal(), master_key_id()

### Community 158 - "ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519"
Cohesion: 0.33
Nodes (5): ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519, Consequences, Context, Decision, Log

### Community 159 - "test_llm_guard.py"
Cohesion: 0.13
Nodes (21): client(), first_doc(), last(), login(), make(), set_mode(), test_apps_mode_refuses_the_browser_with_audit(), test_capture_attempts_are_audited_with_the_document_only_if_visible() (+13 more)

### Community 161 - "Upload.tsx"
Cohesion: 0.21
Nodes (9): Employee, UploadRequest, UploadResult, requestState(), UploadRequests(), STEPS, UploadForm(), onDrop() (+1 more)

### Community 162 - "credits.py"
Cohesion: 0.31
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
Cohesion: 0.33
Nodes (5): ADR-0007: Optional behaviour behind `KAVACH_FEATURES`, off by default, Consequences, Context, Decision, Log

### Community 168 - "esc"
Cohesion: 0.35
Nodes (14): icon(), esc(), btn(), featureCard(), featurePage(), home(), pipeline(), planCards() (+6 more)

### Community 169 - "test_access_audit.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 170 - "content.ts"
Cohesion: 0.22
Nodes (9): web, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 171 - "People"
Cohesion: 0.22
Nodes (9): x-control, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 173 - "x-control"
Cohesion: 0.22
Nodes (9): 1. One-time Oracle setup (Harkeswanen tenancy, Pay As You Go), 2. Deploy the control plane, 3. First real company (test mode end to end), 4. Everyday operations, 5. Backups and recovery, Company servers (nightly, ADR 0022), Control plane, Log (+1 more)

### Community 174 - "test_roles_permissions.py"
Cohesion: 0.26
Nodes (9): client(), last(), person(), _settings(), test_company_cannot_lock_itself_out(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited() (+1 more)

### Community 175 - "sanitize"
Cohesion: 0.29
Nodes (6): services, volumes, caddy-config, caddy-data, glitchtip-uploads, pg-data

### Community 176 - "Runbook: control plane (deploy, operate, recover)"
Cohesion: 0.29
Nodes (7): depends_on, env_file, image, ports, restart, volumes, caddy

### Community 177 - "support.py"
Cohesion: 0.21
Nodes (5): test_mask_ids(), mask_ids(), register(), open_ticket(), Ticket

### Community 178 - "test_console.py"
Cohesion: 0.33
Nodes (11): new_totp_secret(), totp_at(), add_staff(), login(), test_cli_emails_the_link_and_prints_no_secret(), test_lockout_after_five_failures(), test_roles_and_export(), test_staff_actions_need_csrf() (+3 more)

### Community 179 - "PRICING.md"
Cohesion: 0.18
Nodes (7): How the numbers are built, Pricing (current proposal), margin(), min_fee(), CI when the repo goes private (6 Dec 2026), Steps, in this order, Undo

### Community 180 - "fake_gemini"
Cohesion: 0.40
Nodes (5): postgres, condition, depends_on, depends_on, depends_on

### Community 181 - "test_progress.py"
Cohesion: 0.31
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 182 - "Harkeswanen control plane"
Cohesion: 0.33
Nodes (5): 0017. Razorpay as the payment gateway, Consequences, Context, Decision, Log

### Community 183 - "Future updates (roadmap)"
Cohesion: 0.33
Nodes (5): 0019. Scale-to-zero with office hours, a wake gate and a cell agent, Consequences, Context, Decision, Log

### Community 184 - "articles.ts"
Cohesion: 0.33
Nodes (5): 0021. Self-hosted GlitchTip for crash reports, Consequences, Context, Decision, Log

### Community 185 - "Roles"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 186 - "ADR-0003: AES-256-GCM per file, keys wrapped with hybrid ML-KEM-768 + X25519"
Cohesion: 0.33
Nodes (5): Change note: role-based access with a per-access audit log, Log, Show it live (about 3 minutes), Tests that prove it, The change we were given

### Community 187 - "test_email_otp.py"
Cohesion: 0.19
Nodes (8): client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in(), _features()

### Community 188 - "ADR-0012: Compulsory watermark on every copy; optional per-copy leak tracer"
Cohesion: 1.00
Nodes (3): poll(), say(), wake()

### Community 189 - "control/auth.py"
Cohesion: 0.16
Nodes (12): accept_invite(), check_code(), create_session(), end_session(), invite_staff(), invited(), issue_code(), RateLimit (+4 more)

### Community 190 - "oracle_per_install.py"
Cohesion: 0.31
Nodes (4): business(), customer(), fixed(), margin()

### Community 193 - "test_audit_export.py"
Cohesion: 0.54
Nodes (6): export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 195 - "steps"
Cohesion: 0.39
Nodes (8): steps, steps, steps, if, name, run, uses, working-directory

### Community 196 - "desktop"
Cohesion: 0.25
Nodes (8): name, runs-on, strategy, timeout-minutes, desktop, os, fail-fast, matrix

### Community 197 - "on"
Cohesion: 0.25
Nodes (8): on, pull_request, push, workflow_dispatch, paths, branches, paths, tags

### Community 198 - "with"
Cohesion: 0.33
Nodes (6): with, cache, name, node-version, path, retention-days

### Community 199 - "ios"
Cohesion: 0.40
Nodes (5): if, name, runs-on, timeout-minutes, ios

### Community 201 - "android"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, android

## Knowledge Gaps
- **3 isolated node(s):** `PackageDescription`, `vaqard-desktop`, `.isCaptured`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1290 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **28 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_ops.py`, `ops.py`, `Database`, `test_proofs.py`, `hmac`, `mount`, `Alerts`, `console.py`, `BreachKit`, `shamir.py`, `vaqard/main.py`, `crypto.py`, `test_leak_tracer.py`, `test_llm_guard.py`, `json`, `otp.py`, `test_commercial.py`, `test_split_recovery.py`, `test_access_audit.py`, `test_roles_permissions.py`, `leaktrace.py`, `support.py`, `rag.py`, `test_progress.py`, `test_accounts.py`, `test_email_otp.py`, `agent.py`, `Settings`, `test_audit_export.py`, `test_approvals.py`, `kit.py`, `_client`, `RagSearch`, `audit_export.py`, `test_employee_upload.py`, `Vaqard HTTP API (v1)`, `pytest`, `User`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `create_app()` (e.g. with `AuditLog` and `LoginRefused`) actually correct?**
  _`create_app()` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `PackageDescription`, `vaqard-desktop`, `.isCaptured` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `lucide-react` be split into smaller, more focused modules?**
  _Cohesion score 0.06810035842293907 - nodes in this community are weakly interconnected._
- **Why does `Final-round changes: ready to switch on` connect `test_proofs.py` to `otp.py`, `Database`, `crypto.py`, `create_app`, `support.py`, `User`, `test_llm_guard.py`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_ops.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14022988505747128 - nodes in this community are weakly interconnected._