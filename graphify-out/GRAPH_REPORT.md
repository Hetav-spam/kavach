# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 143 files · ~105,358 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1702 nodes · 4113 edges · 85 communities (80 shown, 5 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 204 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `65db772d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- crypto.py
- test_rag.py
- Layout.tsx
- Documents.tsx
- react
- create_app
- Documents.tsx
- auth.tsx
- test_rag.py
- test_proofs.py
- web/package.json
- Proofs.tsx
- useAuth
- json
- Database
- test_commercial.py
- User
- User
- main.py
- rag.py
- Proofs.tsx
- PageHeader
- mount
- Audit.tsx
- package.json
- Layout.tsx
- user_json
- Settings
- BrandCard.tsx
- proofs.py
- rag.py
- kavach
- _serve
- fastapi_testclient
- RagSearch
- test_access_audit.py
- CLAUDE.md
- crypto.py
- vault.py
- totp.py
- services
- Kavach HTTP API (v1)
- keygen
- write_master_secret
- test_employee_upload.py
- test_progress.py
- How it works, in diagrams
- tasks
- ci.yml
- How it works, in diagrams
- tasks
- useToast
- with
- audit
- services
- steps
- Demo runbook (finale, 5 Dec 2026)
- Security note
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- Launch checklist: everything before Kavach goes to a paying company
- keygen
- Architecture
- on
- on
- KeyRing
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- test_approvals.py
- visible_clause
- org.py
- test_units.py
- test_roles_permissions.py
- session_or_code
- json
- classify.py
- dep
- load_user_or_401
- test_approvals.py
- test_audit_export.py
- Approvals.tsx
- services
- Change note: role-based access with a per-access audit log
- update.sh

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 164 edges
2. `useAuth()` - 61 edges
3. `Database` - 57 edges
4. `Settings` - 50 edges
5. `react` - 40 edges
6. `User` - 35 edges
7. `write_master_secret()` - 35 edges
8. `lucide-react` - 35 edges
9. `mount()` - 32 edges
10. `useToast()` - 30 edges

## Surprising Connections (you probably didn't know these)
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Audit (admin)` --references--> `view()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Documents` --references--> `view()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (85 total, 5 thin omitted)

### Community 0 - "crypto.py"
Cohesion: 0.13
Nodes (6): encrypt_file(), sniff_mime(), _safe_name(), store(), Stored, VaultError

### Community 1 - "test_rag.py"
Cohesion: 0.07
Nodes (67): Article, ARTICLES, runs(), SITE_JS, FAQ, Feature, featureBySlug(), FEATURES (+59 more)

### Community 2 - "Layout.tsx"
Cohesion: 0.05
Nodes (51): _int(), LlmGuard, redact(), Report, sanitize(), sub(), _shingles(), strip_injection() (+43 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.07
Nodes (23): build_xlsx(), outcome_of(), _text(), health(), _docx(), extract(), Extracted, ocr_image_bytes() (+15 more)

### Community 4 - "react"
Cohesion: 0.09
Nodes (37): tierOf(), findAnchor(), focusGuideButton(), Place, place(), ScreenTip(), done(), Tour() (+29 more)

### Community 5 - "create_app"
Cohesion: 0.11
Nodes (15): create_app(), approve(), audit_verify(), current_user(), dashboard(), _decide(), download(), lifespan() (+7 more)

### Community 6 - "Documents.tsx"
Cohesion: 0.12
Nodes (27): api, AuditOutcome, KDocument, VaultProof, CopyLinkButton(), copy(), copyText(), DocumentViewer() (+19 more)

### Community 7 - "auth.tsx"
Cohesion: 0.08
Nodes (31): Account, AppConfig, APPROVABLE, AUDIT_ACTIONS, auditOutcome(), AuditPage, DeletionRequest, DocTypeDef (+23 more)

### Community 8 - "test_rag.py"
Cohesion: 0.13
Nodes (24): my_access(), docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes() (+16 more)

### Community 9 - "test_proofs.py"
Cohesion: 0.06
Nodes (39): approvalNeeds(), asList(), AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DemoLogin, errorMessage() (+31 more)

### Community 10 - "web/package.json"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+26 more)

### Community 11 - "Proofs.tsx"
Cohesion: 0.15
Nodes (19): Database, open_request(), open_request_count(), _all_passed(), compute(), _count(), _first(), health_for() (+11 more)

### Community 12 - "useAuth"
Cohesion: 0.08
Nodes (35): ApiError, App(), PAGES, OtpPending, useAuth(), saveBlob(), InstallApp(), InstallPrompt (+27 more)

### Community 13 - "json"
Cohesion: 0.14
Nodes (12): otp_resend(), email_for(), device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend() (+4 more)

### Community 14 - "Database"
Cohesion: 0.12
Nodes (31): Milestone, Progress, PROGRESS_EVENT, ProgressTask, ArticleBody(), GuideDrawer(), ICONS, Line() (+23 more)

### Community 15 - "test_commercial.py"
Cohesion: 0.10
Nodes (19): read_master_secret(), DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody, OtpResendBody (+11 more)

### Community 16 - "User"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 17 - "User"
Cohesion: 0.16
Nodes (7): authenticate(), can_open(), issue_token(), load_user(), LoginRefused, User, user_from_token()

### Community 18 - "main.py"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 19 - "rag.py"
Cohesion: 0.08
Nodes (26): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+18 more)

### Community 20 - "Proofs.tsx"
Cohesion: 0.19
Nodes (19): load_settings(), _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured() (+11 more)

### Community 21 - "PageHeader"
Cohesion: 0.11
Nodes (27): AccessEntry, Employee, UploadRequest, ACTION_GROUP, ActionBadge(), RoleBadge(), ScanBadge(), TypeBadge() (+19 more)

### Community 22 - "mount"
Cohesion: 0.06
Nodes (47): all_roles(), approval_problems(), can_assign(), effective_approvals(), lockout_problem(), problems(), rank_of(), role_json() (+39 more)

### Community 23 - "Audit.tsx"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 24 - "package.json"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 25 - "Layout.tsx"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 26 - "user_json"
Cohesion: 0.21
Nodes (16): password_problem(), _check_approvals(), _check_dept(), _check_role(), create_employee(), create_user(), _employee_exists(), list_users() (+8 more)

### Community 27 - "Settings"
Cohesion: 0.11
Nodes (17): _features(), Settings, write_master_secret(), client(), client(), test_setup_code_guards_a_public_fresh_install(), client(), client() (+9 more)

### Community 28 - "BrandCard.tsx"
Cohesion: 0.43
Nodes (6): AuditVerify, BrandCard(), Fact, useChainCheck(), useProtectionFacts(), formatTime()

### Community 29 - "proofs.py"
Cohesion: 0.15
Nodes (11): _default_key_file(), decrypt_file(), shannon_entropy(), WrappedKey, create_type(), list_types(), vault_proof(), _result() (+3 more)

### Community 31 - "kavach"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 32 - "_serve"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 33 - "fastapi_testclient"
Cohesion: 0.47
Nodes (3): _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app()

### Community 34 - "RagSearch"
Cohesion: 0.06
Nodes (10): chunks(), _float(), GeminiQueryEmbedder, _int(), _key(), LoadMeter, mask(), RagConfig (+2 more)

### Community 35 - "test_access_audit.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 36 - "CLAUDE.md"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 37 - "crypto.py"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 38 - "vault.py"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 39 - "totp.py"
Cohesion: 0.11
Nodes (26): _bind_master_key(), check_second_factor(), totp_enable(), totp_start(), master_key_id(), _backup_hash(), code_at(), _keys() (+18 more)

### Community 41 - "Kavach HTTP API (v1)"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department(), test_lockout_after_five_failures_and_admin_reset_unlocks() (+2 more)

### Community 42 - "keygen"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 43 - "write_master_secret"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 44 - "test_employee_upload.py"
Cohesion: 0.51
Nodes (8): ask(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload(), upload()

### Community 45 - "test_progress.py"
Cohesion: 0.27
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 46 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 47 - "tasks"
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

### Community 51 - "useToast"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 52 - "with"
Cohesion: 0.06
Nodes (36): concurrency, cancel-in-progress, group, DIGEST, IMAGE, env, name, permissions (+28 more)

### Community 53 - "audit"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 54 - "services"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 55 - "steps"
Cohesion: 0.08
Nodes (24): env, permissions, runs-on, steps, timeout-minutes, FAILED, GH_TOKEN, REPO (+16 more)

### Community 56 - "Demo runbook (finale, 5 Dec 2026)"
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

### Community 64 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 65 - "KeyRing"
Cohesion: 0.19
Nodes (5): AuditLog, _hkdf(), KeyRing, load_samples(), test_wrap_roundtrip_and_binding()

### Community 66 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 67 - "with"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 69 - "visible_clause"
Cohesion: 0.19
Nodes (14): visible_clause(), list_documents(), retype(), search(), _serve(), throttle(), upload(), view() (+6 more)

### Community 70 - "org.py"
Cohesion: 0.17
Nodes (6): ApprovalBody, Denied, OrderBody, RoleBody, RolePatch, UploadRequestBody

### Community 71 - "test_units.py"
Cohesion: 0.23
Nodes (8): generate_master_secret(), _snippet(), safe_snippet(), to_fts_query(), test_fts_query_is_safe(), test_other_master_cannot_unwrap(), test_rules_pick_best_and_tie_defers(), test_snippet_escapes_html()

### Community 72 - "test_roles_permissions.py"
Cohesion: 0.24
Nodes (9): client(), last(), person(), _settings(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited(), test_scope_rules_and_no_self_escalation() (+1 more)

### Community 73 - "session_or_code"
Cohesion: 0.21
Nodes (12): _company(), config(), login(), recovery_key(), recovery_key_confirm(), recovery_key_pending(), recovery_key_state(), session_or_code() (+4 more)

### Community 74 - "json"
Cohesion: 0.29
Nodes (7): upgrade(), hash_password(), summary(), _insert_role(), seed_config(), seed_people(), test_company_cannot_lock_itself_out()

### Community 75 - "classify.py"
Cohesion: 0.45
Nodes (8): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), test_provider_switch()

### Community 76 - "dep"
Cohesion: 0.20
Nodes (9): can_upload(), client_ip(), feature(), guardrails(), ip_limit(), dep(), needs_2fa_setup(), require() (+1 more)

### Community 77 - "load_user_or_401"
Cohesion: 0.27
Nodes (10): change_password(), finish_sign_in(), load_user_or_401(), otp_verify(), session(), totp_disable(), totp_required(), totp_verify() (+2 more)

### Community 78 - "test_approvals.py"
Cohesion: 0.47
Nodes (8): last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection(), up()

### Community 79 - "test_audit_export.py"
Cohesion: 0.54
Nodes (6): export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 80 - "Approvals.tsx"
Cohesion: 0.39
Nodes (6): ApprovalTicket, actionLabel(), Approvals(), decide(), state(), target()

### Community 81 - "services"
Cohesion: 0.25
Nodes (7): image, pull_policy, image, pull_policy, services, kavach, keygen

### Community 82 - "Change note: role-based access with a per-access audit log"
Cohesion: 0.40
Nodes (4): Change note: role-based access with a per-access audit log, Show it live (about 3 minutes), Tests that prove it, The change we were given

## Knowledge Gaps
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `Layout.tsx`, `Documents.tsx`, `test_rag.py`, `Proofs.tsx`, `json`, `test_commercial.py`, `User`, `Proofs.tsx`, `mount`, `user_json`, `Settings`, `proofs.py`, `rag.py`, `fastapi_testclient`, `RagSearch`, `test_access_audit.py`, `totp.py`, `Kavach HTTP API (v1)`, `test_employee_upload.py`, `test_progress.py`, `KeyRing`, `visible_clause`, `test_units.py`, `test_roles_permissions.py`, `session_or_code`, `json`, `dep`, `load_user_or_401`, `test_approvals.py`, `test_audit_export.py`?**
  _High betweenness centrality (0.111) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `create_app()` (e.g. with `.record()` and `LoginRefused`) actually correct?**
  _`create_app()` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `crypto.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13105413105413105 - nodes in this community are weakly interconnected._
- **Why does `Database` connect `Proofs.tsx` to `crypto.py`, `KeyRing`, `RagSearch`, `create_app`, `org.py`, `totp.py`, `visible_clause`, `test_units.py`, `json`, `json`, `test_commercial.py`, `User`, `.__init__`, `mount`, `proofs.py`, `rag.py`?**
  _High betweenness centrality (0.015) - this node is a cross-community bridge._
- **Are the 36 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 36 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_rag.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07106293285155074 - nodes in this community are weakly interconnected._
- **Are the 10 inferred relationships involving `Settings` (e.g. with `create_app()` and `_mail_code()`) actually correct?**
  _`Settings` has 10 INFERRED edges - model-reasoned connections that need verification._