# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 137 files · ~101,588 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1575 nodes · 3843 edges · 81 communities (76 shown, 5 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 202 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b12e939f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- test_rag.py
- Layout.tsx
- Documents.tsx
- react
- environment
- useAuth
- environment
- test_rag.py
- test_proofs.py
- web/package.json
- Proofs.tsx
- Kavach pricing research (4 Dec 2026)
- json
- Database
- test_commercial.py
- User
- Settings
- main.py
- rag.py
- Progress.tsx
- test_commercial.py
- crypto.py
- doc_types
- package.json
- useToast
- RagSearch
- Upload.tsx
- redis
- proofs.py
- kavach
- kavach
- _serve
- People
- write_master_secret
- test_access_audit.py
- CLAUDE.md
- crypto.py
- vault.py
- steps
- services
- auth.py
- keygen
- write_master_secret
- DocLink.tsx
- test_progress.py
- test_employee_upload.py
- mount
- ci.yml
- How it works, in diagrams
- tasks
- useToast
- _company
- audit
- services
- oracle-cloud-init.yaml
- Demo runbook (finale, 5 Dec 2026)
- Security note
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- Launch checklist: everything before Kavach goes to a paying company
- org.py
- Architecture
- on
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- test_approvals.py
- Architecture
- dep
- Master plan
- docker
- RateLimiter
- pnpm-workspace.yaml
- access.py
- Upload.tsx
- _serve
- test_approvals.py
- Roles

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 150 edges
2. `Database` - 56 edges
3. `useAuth()` - 56 edges
4. `Settings` - 46 edges
5. `react` - 39 edges
6. `lucide-react` - 34 edges
7. `mount()` - 32 edges
8. `write_master_secret()` - 31 edges
9. `useToast()` - 30 edges
10. `User` - 29 edges

## Surprising Connections (you probably didn't know these)
- `What we changed` --references--> `visible_clause()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `What we changed` --references--> `visible_doc()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (81 total, 5 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.08
Nodes (64): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+56 more)

### Community 1 - "test_rag.py"
Cohesion: 0.07
Nodes (42): ApiError, AuditVerify, App(), PAGES, OtpPending, useAuth(), BrandCard(), Fact (+34 more)

### Community 2 - "Layout.tsx"
Cohesion: 0.07
Nodes (45): tierOf(), Article, ARTICLES, runs(), findAnchor(), focusGuideButton(), Place, place() (+37 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.09
Nodes (20): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+12 more)

### Community 4 - "react"
Cohesion: 0.11
Nodes (33): asList(), KDocument, qs(), ACTION_GROUP, ScanBadge(), TypeBadge(), CopyLinkButton(), copy() (+25 more)

### Community 5 - "environment"
Cohesion: 0.08
Nodes (26): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+18 more)

### Community 6 - "useAuth"
Cohesion: 0.06
Nodes (46): _int(), LlmGuard, Report, _shingles(), strip_injection(), _transport(), aadhaar(), verhoeff_ok() (+38 more)

### Community 7 - "environment"
Cohesion: 0.09
Nodes (28): read_master_secret(), create_app(), approve(), audit_verify(), _check_approvals(), _check_dept(), _check_role(), create_employee() (+20 more)

### Community 8 - "test_rag.py"
Cohesion: 0.14
Nodes (12): authenticate(), issue_token(), LoginRefused, password_problem(), change_password(), load_user_or_401(), login(), otp_verify() (+4 more)

### Community 9 - "test_proofs.py"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+26 more)

### Community 10 - "web/package.json"
Cohesion: 0.08
Nodes (34): my_access(), docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes() (+26 more)

### Community 11 - "Proofs.tsx"
Cohesion: 0.07
Nodes (33): AppConfig, AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest, DemoLogin, DocTypeDef (+25 more)

### Community 12 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.13
Nodes (21): can_open(), User, visible_clause(), Database, _all_passed(), compute(), _count(), _first() (+13 more)

### Community 13 - "json"
Cohesion: 0.17
Nodes (16): AccessEntry, api, AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, ActionBadge(), OutcomeBadge() (+8 more)

### Community 14 - "Database"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 15 - "test_commercial.py"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 16 - "User"
Cohesion: 0.12
Nodes (16): DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody, OtpResendBody, PasswordBody (+8 more)

### Community 17 - "Settings"
Cohesion: 0.13
Nodes (3): redact(), sanitize(), sub()

### Community 18 - "main.py"
Cohesion: 0.13
Nodes (13): _bind_master_key(), otp_resend(), email_for(), master_key_id(), device_trusted(), _digest(), _mail_code(), _now() (+5 more)

### Community 19 - "rag.py"
Cohesion: 0.16
Nodes (8): encrypt_file(), mask_ids(), sniff_mime(), _safe_name(), store(), Stored, VaultError, test_mask_ids()

### Community 20 - "Progress.tsx"
Cohesion: 0.13
Nodes (26): Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, Celebration(), Ctx, ProgressCtx (+18 more)

### Community 21 - "test_commercial.py"
Cohesion: 0.15
Nodes (6): AuditLog, _entry_hash(), _hkdf(), KeyRing, load_samples(), test_wrap_roundtrip_and_binding()

### Community 22 - "crypto.py"
Cohesion: 0.24
Nodes (8): generate_master_secret(), _snippet(), safe_snippet(), to_fts_query(), test_fts_query_is_safe(), test_other_master_cannot_unwrap(), test_rules_pick_best_and_tie_defers(), test_snippet_escapes_html()

### Community 23 - "doc_types"
Cohesion: 0.28
Nodes (9): _company(), config(), create_type(), list_types(), recovery_key(), recovery_key_confirm(), recovery_key_pending(), recovery_key_state() (+1 more)

### Community 24 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 25 - "useToast"
Cohesion: 0.12
Nodes (23): Account, APPROVABLE, ApprovalTicket, Permission, Role, SearchScope, PageHeader(), SkeletonRows() (+15 more)

### Community 26 - "RagSearch"
Cohesion: 0.24
Nodes (15): _admin(), _docx(), _png(), _settings(), test_admin_can_send_a_test_email(), test_every_type_is_watermarked_on_view_and_download_even_with_the_flag_off(), test_fresh_install_without_a_proper_setup_code_is_locked(), test_login_is_rate_limited_per_ip() (+7 more)

### Community 27 - "Upload.tsx"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 28 - "redis"
Cohesion: 0.22
Nodes (3): build_xlsx(), outcome_of(), _text()

### Community 29 - "proofs.py"
Cohesion: 0.28
Nodes (6): by_rules(), decrypt_file(), WrappedKey, _result(), run_all(), open_plaintext()

### Community 30 - "kavach"
Cohesion: 0.21
Nodes (8): write_master_secret(), client(), test_setup_code_guards_a_public_fresh_install(), test_a_different_master_key_cannot_start_an_existing_vault(), client(), _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app()

### Community 31 - "kavach"
Cohesion: 0.38
Nodes (7): client(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 32 - "_serve"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 33 - "People"
Cohesion: 0.13
Nodes (13): _default_key_file(), _features(), load_settings(), Settings, test_email_codes_turn_on_when_mail_is_configured(), test_legacy_watermark_flag_is_still_accepted(), client(), outbox() (+5 more)

### Community 34 - "write_master_secret"
Cohesion: 0.06
Nodes (10): chunks(), _float(), GeminiQueryEmbedder, _int(), _key(), LoadMeter, mask(), RagConfig (+2 more)

### Community 35 - "test_access_audit.py"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 36 - "CLAUDE.md"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 37 - "crypto.py"
Cohesion: 0.10
Nodes (20): audit_export(), proofs_run(), view(), Approval rules and tickets, Audit (admin), Auth, Config, Documents (+12 more)

### Community 38 - "vault.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 39 - "steps"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 40 - "services"
Cohesion: 0.33
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 41 - "auth.py"
Cohesion: 0.15
Nodes (9): effective_approvals(), upgrade(), hash_password(), load_user(), user_from_token(), summary(), _insert_role(), seed_config() (+1 more)

### Community 42 - "keygen"
Cohesion: 0.27
Nodes (11): client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department() (+3 more)

### Community 43 - "write_master_secret"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 44 - "DocLink.tsx"
Cohesion: 0.49
Nodes (7): by_gemini(), by_ollama(), Classification, classify(), _pick(), _prompt(), test_provider_switch()

### Community 45 - "test_progress.py"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 46 - "test_employee_upload.py"
Cohesion: 0.44
Nodes (8): ask(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload(), upload()

### Community 47 - "mount"
Cohesion: 0.17
Nodes (23): approval_problems(), now_iso(), mount(), any_of(), approve_ticket(), apr_json(), ask_approval(), cancel_request() (+15 more)

### Community 48 - "ci.yml"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 49 - "How it works, in diagrams"
Cohesion: 0.27
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 50 - "tasks"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 51 - "useToast"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 52 - "_company"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 54 - "services"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 55 - "oracle-cloud-init.yaml"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 56 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 57 - "Security note"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 59 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 60 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 61 - "org.py"
Cohesion: 0.11
Nodes (10): can_upload(), me(), ApprovalBody, Denied, open_request(), open_request_count(), OrderBody, RoleBody (+2 more)

### Community 62 - "Architecture"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 63 - "on"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 64 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 65 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes, Update

### Community 66 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 67 - "with"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 68 - "test_approvals.py"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 69 - "Architecture"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 70 - "dep"
Cohesion: 0.25
Nodes (6): client_ip(), feature(), guardrails(), ip_limit(), dep(), require()

### Community 71 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 73 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 76 - "access.py"
Cohesion: 0.21
Nodes (9): all_roles(), can_assign(), lockout_problem(), problems(), rank_of(), role_json(), role_row(), role_names() (+1 more)

### Community 77 - "Upload.tsx"
Cohesion: 0.21
Nodes (10): Employee, UploadRequest, UploadResult, requestState(), UploadRequests(), STEPS, Upload(), UploadForm() (+2 more)

### Community 78 - "_serve"
Cohesion: 0.21
Nodes (13): delete_request(), download(), list_documents(), retype(), search(), _serve(), test_email(), throttle() (+5 more)

### Community 79 - "test_approvals.py"
Cohesion: 0.35
Nodes (9): client(), last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection() (+1 more)

### Community 80 - "Roles"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

## Knowledge Gaps
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `environment` to `Documents.tsx`, `useAuth`, `test_rag.py`, `web/package.json`, `Kavach pricing research (4 Dec 2026)`, `User`, `main.py`, `test_commercial.py`, `doc_types`, `RagSearch`, `redis`, `proofs.py`, `kavach`, `kavach`, `People`, `write_master_secret`, `crypto.py`, `vault.py`, `auth.py`, `keygen`, `test_employee_upload.py`, `mount`, `How it works, in diagrams`, `Kavach vs Invaq: production gap review (4 Dec 2026)`, `org.py`, `dep`, `RateLimiter`, `access.py`, `_serve`, `test_approvals.py`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `create_app()` (e.g. with `.record()` and `LoginRefused`) actually correct?**
  _`create_app()` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07625707625707626 - nodes in this community are weakly interconnected._
- **Why does `Database` connect `Kavach pricing research (4 Dec 2026)` to `write_master_secret`, `environment`, `test_rag.py`, `auth.py`, `_serve`, `mount`, `User`, `Settings`, `main.py`, `proofs.py`, `rag.py`, `test_commercial.py`, `doc_types`, `org.py`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Are the 35 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 35 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_rag.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06892010535557506 - nodes in this community are weakly interconnected._
- **Why does `mount()` connect `mount` to `environment`, `auth.py`, `Kavach pricing research (4 Dec 2026)`, `access.py`, `test_commercial.py`, `org.py`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._