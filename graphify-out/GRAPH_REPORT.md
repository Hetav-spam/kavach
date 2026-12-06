# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 156 files · ~118,107 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1901 nodes · 4675 edges · 91 communities (88 shown, 3 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 200 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d4537ee4`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- leaktrace.py
- Layout.tsx
- ocr.py
- react
- environment
- PageHeader
- react
- test_rag.py
- RagSearch
- web/package.json
- Proofs.tsx
- Kavach pricing research (4 Dec 2026)
- mount
- formatDate
- test_commercial.py
- User
- User
- main.py
- rag.py
- Proofs.tsx
- Upload.tsx
- Audit.tsx
- Audit.tsx
- AuditLog
- visible_clause
- RagSearch
- test_email_otp.py
- redis
- Alerts
- rag.py
- kavach
- _serve
- People
- write_master_secret
- test_access_audit.py
- auth.tsx
- crypto.py
- vault.py
- totp.py
- services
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
- proofs.py
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- test_approvals.py
- leaktrace.py
- BreachKit
- re
- test_leak_tracer.py
- shamir.py
- json
- Audit.tsx
- fitz
- io
- test_insider_alerts.py
- test_audit_export.py
- io
- Roles
- Kavach HTTP API (v1)
- test_two_factor.py
- Change note: role-based access with a per-access audit log
- fitz
- test_breach_kit.py
- Incidents.tsx
- Roles
- Standout features for commercial Kavach (6 Dec 2026)
- Alerts

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 177 edges
2. `Database` - 64 edges
3. `useAuth()` - 61 edges
4. `Settings` - 58 edges
5. `write_master_secret()` - 43 edges
6. `react` - 43 edges
7. `lucide-react` - 38 edges
8. `User` - 35 edges
9. `useToast()` - 34 edges
10. `mount()` - 32 edges

## Surprising Connections (you probably didn't know these)
- `What we changed` --references--> `visible_doc()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Documents` --references--> `view()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (91 total, 3 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.08
Nodes (17): _default_key_file(), Settings, decrypt_file(), encrypt_file(), read_master_secret(), shannon_entropy(), sniff_mime(), crypto_shred() (+9 more)

### Community 1 - "leaktrace.py"
Cohesion: 0.08
Nodes (63): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+55 more)

### Community 2 - "Layout.tsx"
Cohesion: 0.06
Nodes (47): _int(), LlmGuard, Report, sanitize(), sub(), _shingles(), strip_injection(), _transport() (+39 more)

### Community 3 - "ocr.py"
Cohesion: 0.29
Nodes (8): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available()

### Community 4 - "react"
Cohesion: 0.07
Nodes (55): Milestone, Progress, PROGRESS_EVENT, ProgressTask, tierOf(), findAnchor(), focusGuideButton(), Place (+47 more)

### Community 5 - "environment"
Cohesion: 0.08
Nodes (26): create_app(), approve(), config(), create_type(), current_user(), dashboard(), _decide(), download() (+18 more)

### Community 6 - "PageHeader"
Cohesion: 0.08
Nodes (43): api, asList(), AuditOutcome, KDocument, qs(), SearchResponse, VaultProof, ScanBadge() (+35 more)

### Community 7 - "react"
Cohesion: 0.09
Nodes (24): ApiError, Decoy, InsiderAlert, OtpPending, InstallApp(), InstallPrompt, ios(), standalone() (+16 more)

### Community 8 - "test_rag.py"
Cohesion: 0.09
Nodes (33): docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes(), test_live_proofs_all_pass() (+25 more)

### Community 9 - "RagSearch"
Cohesion: 0.06
Nodes (40): Account, AppConfig, APPROVABLE, AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest (+32 more)

### Community 10 - "web/package.json"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+26 more)

### Community 11 - "Proofs.tsx"
Cohesion: 0.13
Nodes (23): Database, lookup(), _bind_master_key(), audit_verify(), my_access(), my_progress(), open_request_count(), _all_passed() (+15 more)

### Community 12 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.10
Nodes (27): ApprovalTicket, App(), PAGES, useAuth(), PageHeader(), useNav(), ShieldIcon(), StackedLogo() (+19 more)

### Community 13 - "mount"
Cohesion: 0.15
Nodes (15): _company(), otp_resend(), email_for(), session_or_code(), test_email(), device_trusted(), _digest(), _mail_code() (+7 more)

### Community 14 - "formatDate"
Cohesion: 0.15
Nodes (21): Article, ARTICLES, runs(), ArticleBody(), ICONS, Line(), HealthChecks(), HealthRing() (+13 more)

### Community 15 - "test_commercial.py"
Cohesion: 0.12
Nodes (19): DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody, OtpResendBody, PasswordBody (+11 more)

### Community 16 - "User"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 17 - "User"
Cohesion: 0.07
Nodes (19): authenticate(), can_open(), issue_token(), load_user(), LoginRefused, User, user_from_token(), visible_clause() (+11 more)

### Community 18 - "main.py"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 19 - "rag.py"
Cohesion: 0.08
Nodes (26): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+18 more)

### Community 20 - "Proofs.tsx"
Cohesion: 0.19
Nodes (19): load_settings(), _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured() (+11 more)

### Community 21 - "Upload.tsx"
Cohesion: 0.21
Nodes (9): Employee, UploadRequest, UploadResult, requestState(), UploadRequests(), STEPS, UploadForm(), onDrop() (+1 more)

### Community 22 - "Audit.tsx"
Cohesion: 0.10
Nodes (33): all_roles(), approval_problems(), can_assign(), lockout_problem(), problems(), rank_of(), role_json(), role_row() (+25 more)

### Community 23 - "Audit.tsx"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 24 - "AuditLog"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 25 - "visible_clause"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 26 - "RagSearch"
Cohesion: 0.19
Nodes (17): password_problem(), _check_approvals(), _check_dept(), _check_role(), create_employee(), create_user(), _employee_exists(), list_users() (+9 more)

### Community 27 - "test_email_otp.py"
Cohesion: 0.21
Nodes (8): _features(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 28 - "redis"
Cohesion: 0.24
Nodes (10): AuditVerify, BrandCard(), Fact, useChainCheck(), useProtectionFacts(), formatTime(), Login(), doLogin() (+2 more)

### Community 29 - "Alerts"
Cohesion: 0.10
Nodes (6): Alerts, _env_int(), _iso(), _now(), routes(), Rules

### Community 30 - "rag.py"
Cohesion: 0.09
Nodes (3): AckBody, DecoyBody, chunks()

### Community 31 - "kavach"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 32 - "_serve"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 33 - "People"
Cohesion: 0.47
Nodes (3): _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app()

### Community 34 - "write_master_secret"
Cohesion: 0.06
Nodes (10): _float(), GeminiQueryEmbedder, _int(), _key(), LoadMeter, mask(), RagConfig, RagSearch (+2 more)

### Community 35 - "test_access_audit.py"
Cohesion: 0.30
Nodes (11): audit(), client(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused() (+3 more)

### Community 36 - "auth.tsx"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 37 - "crypto.py"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 38 - "vault.py"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 39 - "totp.py"
Cohesion: 0.19
Nodes (12): totp_start(), _backup_hash(), code_at(), issue_challenge(), _keys(), match_step(), new_secret(), otpauth_uri() (+4 more)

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
Cohesion: 0.38
Nodes (9): ask(), client(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload() (+1 more)

### Community 45 - "test_progress.py"
Cohesion: 0.17
Nodes (11): write_master_secret(), client(), test_setup_code_guards_a_public_fresh_install(), client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health() (+3 more)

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

### Community 55 - "oracle-cloud-init.yaml"
Cohesion: 0.08
Nodes (24): env, permissions, runs-on, steps, timeout-minutes, FAILED, GH_TOKEN, REPO (+16 more)

### Community 56 - "db.py"
Cohesion: 0.33
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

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
Nodes (8): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes, Signed image updates (once `release.yml` has run on main), Two-factor after the first deploy with it, Update

### Community 62 - "Architecture"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 63 - "on"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 64 - "api"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 65 - "proofs.py"
Cohesion: 0.09
Nodes (12): WatchedAuditLog, AuditLog, _entry_hash(), _hkdf(), KeyRing, WrappedKey, _result(), run_all() (+4 more)

### Community 66 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 67 - "with"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 69 - "leaktrace.py"
Cohesion: 0.14
Nodes (18): _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload(), new_code() (+10 more)

### Community 70 - "BreachKit"
Cohesion: 0.13
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 71 - "re"
Cohesion: 0.13
Nodes (20): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), generate_master_secret() (+12 more)

### Community 72 - "test_leak_tracer.py"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 73 - "shamir.py"
Cohesion: 0.16
Nodes (15): recovery_key(), split_recovery_kit(), master_key_id(), _checksum(), combine(), decode(), _div(), encode() (+7 more)

### Community 74 - "json"
Cohesion: 0.21
Nodes (7): effective_approvals(), hash_password(), change_password(), _insert_role(), seed_config(), seed_people(), new_backup_codes()

### Community 75 - "Audit.tsx"
Cohesion: 0.20
Nodes (14): AccessEntry, AUDIT_ACTIONS, auditOutcome(), AuditPage, ACTION_GROUP, ActionBadge(), OutcomeBadge(), RoleBadge() (+6 more)

### Community 76 - "fitz"
Cohesion: 0.20
Nodes (9): can_upload(), client_ip(), feature(), guardrails(), ip_limit(), dep(), needs_2fa_setup(), require() (+1 more)

### Community 77 - "io"
Cohesion: 0.29
Nodes (11): check_second_factor(), finish_sign_in(), load_user_or_401(), otp_verify(), session(), throttle(), totp_disable(), totp_enable() (+3 more)

### Community 78 - "test_insider_alerts.py"
Cohesion: 0.15
Nodes (24): client(), last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection() (+16 more)

### Community 79 - "test_audit_export.py"
Cohesion: 0.16
Nodes (10): build_xlsx(), outcome_of(), _text(), client(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas() (+2 more)

### Community 80 - "io"
Cohesion: 0.26
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 81 - "Roles"
Cohesion: 0.25
Nodes (7): image, pull_policy, image, pull_policy, services, kavach, keygen

### Community 82 - "Kavach HTTP API (v1)"
Cohesion: 0.09
Nodes (21): audit_export(), delete_request(), proofs_run(), view(), Approval rules and tickets, Audit (admin), Auth, Config (+13 more)

### Community 83 - "test_two_factor.py"
Cohesion: 0.40
Nodes (10): _client(), _enrol(), _h(), test_admin_must_enrol_before_anything_else(), test_another_admin_resets_a_lost_phone(), test_employees_are_not_forced_and_can_opt_in(), test_off_switch_keeps_the_old_flow(), test_rfc6238_reference_vector() (+2 more)

### Community 85 - "fitz"
Cohesion: 0.29
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 86 - "test_breach_kit.py"
Cohesion: 0.30
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 87 - "Incidents.tsx"
Cohesion: 0.31
Nodes (8): Incident, Incidents(), fail(), report(), saveMitigation(), submit(), localNow(), toIso()

### Community 88 - "Roles"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 89 - "Standout features for commercial Kavach (6 Dec 2026)"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 90 - "Alerts"
Cohesion: 0.70
Nodes (5): Alerts(), ack(), fail(), mark(), unmark()

## Knowledge Gaps
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `environment` to `pages.ts`, `Layout.tsx`, `ocr.py`, `test_rag.py`, `Proofs.tsx`, `mount`, `test_commercial.py`, `User`, `Proofs.tsx`, `Audit.tsx`, `RagSearch`, `test_email_otp.py`, `Alerts`, `rag.py`, `People`, `write_master_secret`, `test_access_audit.py`, `totp.py`, `Kavach HTTP API (v1)`, `DocLink.tsx`, `test_progress.py`, `proofs.py`, `leaktrace.py`, `BreachKit`, `re`, `test_leak_tracer.py`, `shamir.py`, `json`, `fitz`, `io`, `test_insider_alerts.py`, `test_audit_export.py`, `Kavach HTTP API (v1)`, `test_two_factor.py`, `test_breach_kit.py`?**
  _High betweenness centrality (0.132) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `create_app()` (e.g. with `LoginRefused` and `User`) actually correct?**
  _`create_app()` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.08140610545790934 - nodes in this community are weakly interconnected._
- **Why does `Database` connect `Proofs.tsx` to `pages.ts`, `proofs.py`, `write_master_secret`, `leaktrace.py`, `environment`, `re`, `json`, `mount`, `test_commercial.py`, `User`, `Audit.tsx`, `Alerts`, `rag.py`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._
- **Are the 25 inferred relationships involving `Database` (e.g. with `AuditLog` and `device_trusted()`) actually correct?**
  _`Database` has 25 INFERRED edges - model-reasoned connections that need verification._
- **Should `leaktrace.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07723855092276145 - nodes in this community are weakly interconnected._
- **Are the 10 inferred relationships involving `Settings` (e.g. with `create_app()` and `_mail_code()`) actually correct?**
  _`Settings` has 10 INFERRED edges - model-reasoned connections that need verification._