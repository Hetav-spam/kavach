# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 136 files · ~100,504 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1570 nodes · 3841 edges · 69 communities (67 shown, 2 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 189 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6c7aebb2`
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
- Proofs.tsx
- test_commercial.py
- crypto.py
- Audit.tsx
- package.json
- Layout.tsx
- RagSearch
- Upload.tsx
- redis
- classify.py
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
- Kavach HTTP API (v1)
- keygen
- write_master_secret
- DocLink.tsx
- test_progress.py
- How it works, in diagrams
- tasks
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
- keygen
- Architecture
- on
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- test_approvals.py
- Architecture

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 150 edges
2. `Database` - 56 edges
3. `useAuth()` - 56 edges
4. `Settings` - 46 edges
5. `react` - 39 edges
6. `User` - 35 edges
7. `lucide-react` - 34 edges
8. `mount()` - 32 edges
9. `write_master_secret()` - 31 edges
10. `useToast()` - 30 edges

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

## Communities (69 total, 2 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.08
Nodes (64): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+56 more)

### Community 1 - "test_rag.py"
Cohesion: 0.11
Nodes (12): decrypt_file(), generate_master_secret(), _hkdf(), KeyRing, shannon_entropy(), WrappedKey, _result(), run_all() (+4 more)

### Community 2 - "Layout.tsx"
Cohesion: 0.06
Nodes (10): chunks(), _float(), GeminiQueryEmbedder, _int(), _key(), LoadMeter, mask(), RagConfig (+2 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.10
Nodes (33): api, asList(), KDocument, qs(), SearchResponse, VaultProof, ScanBadge(), TypeBadge() (+25 more)

### Community 4 - "react"
Cohesion: 0.08
Nodes (33): docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes(), test_live_proofs_all_pass() (+25 more)

### Community 5 - "environment"
Cohesion: 0.06
Nodes (29): build_xlsx(), outcome_of(), _text(), health(), _docx(), extract(), Extracted, ocr_image_bytes() (+21 more)

### Community 6 - "useAuth"
Cohesion: 0.07
Nodes (50): Milestone, Progress, PROGRESS_EVENT, ProgressTask, tierOf(), Article, ARTICLES, runs() (+42 more)

### Community 7 - "environment"
Cohesion: 0.08
Nodes (26): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+18 more)

### Community 8 - "test_rag.py"
Cohesion: 0.06
Nodes (47): _int(), LlmGuard, Report, sanitize(), sub(), strip_injection(), _transport(), aadhaar() (+39 more)

### Community 9 - "test_proofs.py"
Cohesion: 0.11
Nodes (24): Database, audit_verify(), can_upload(), me(), my_access(), my_progress(), open_request(), open_request_count() (+16 more)

### Community 10 - "web/package.json"
Cohesion: 0.07
Nodes (33): Account, AppConfig, AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest, DemoLogin (+25 more)

### Community 11 - "Proofs.tsx"
Cohesion: 0.11
Nodes (26): ApiError, App(), PAGES, OtpPending, useAuth(), InstallApp(), InstallPrompt, ios() (+18 more)

### Community 12 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.08
Nodes (33): create_app(), approve(), _check_approvals(), _check_dept(), _check_role(), client_ip(), create_employee(), create_type() (+25 more)

### Community 13 - "json"
Cohesion: 0.13
Nodes (9): effective_approvals(), AuditLog, _entry_hash(), _bind_master_key(), summary(), load_samples(), _insert_role(), seed_config() (+1 more)

### Community 14 - "Database"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+26 more)

### Community 15 - "test_commercial.py"
Cohesion: 0.18
Nodes (16): AccessEntry, AUDIT_ACTIONS, auditOutcome(), AuditPage, ACTION_GROUP, ActionBadge(), OutcomeBadge(), RoleBadge() (+8 more)

### Community 16 - "User"
Cohesion: 0.07
Nodes (21): authenticate(), can_open(), hash_password(), issue_token(), load_user(), LoginRefused, password_problem(), User (+13 more)

### Community 17 - "Settings"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 18 - "main.py"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 19 - "rag.py"
Cohesion: 0.09
Nodes (10): _shingles(), mask_ids(), _snippet(), safe_snippet(), search(), to_fts_query(), test_fts_query_is_safe(), test_mask_ids() (+2 more)

### Community 20 - "Proofs.tsx"
Cohesion: 0.18
Nodes (17): AuditVerify, ProofRun, BrandCard(), Fact, useChainCheck(), useProtectionFacts(), HealthChecks(), HealthRing() (+9 more)

### Community 21 - "test_commercial.py"
Cohesion: 0.20
Nodes (18): _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured(), test_every_type_is_watermarked_on_view_and_download_even_with_the_flag_off() (+10 more)

### Community 22 - "crypto.py"
Cohesion: 0.11
Nodes (16): DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody, OtpResendBody, PasswordBody (+8 more)

### Community 23 - "Audit.tsx"
Cohesion: 0.11
Nodes (15): login(), otp_resend(), email_for(), session_or_code(), master_key_id(), device_trusted(), _digest(), _mail_code() (+7 more)

### Community 24 - "package.json"
Cohesion: 0.10
Nodes (33): all_roles(), approval_problems(), can_assign(), lockout_problem(), problems(), rank_of(), role_json(), role_row() (+25 more)

### Community 25 - "Layout.tsx"
Cohesion: 0.24
Nodes (12): AccountMenu(), ANCHOR, GuideButton(), initials(), Layout(), phoneTabs(), QuickSearch(), roleLine() (+4 more)

### Community 26 - "RagSearch"
Cohesion: 0.15
Nodes (11): _default_key_file(), _features(), load_settings(), Settings, client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged() (+3 more)

### Community 27 - "Upload.tsx"
Cohesion: 0.21
Nodes (10): Employee, UploadRequest, UploadResult, requestState(), UploadRequests(), STEPS, Upload(), UploadForm() (+2 more)

### Community 28 - "redis"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 29 - "classify.py"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 30 - "kavach"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 31 - "kavach"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 32 - "_serve"
Cohesion: 0.16
Nodes (18): _company(), config(), download(), list_documents(), recovery_key(), recovery_key_confirm(), recovery_key_pending(), recovery_key_state() (+10 more)

### Community 33 - "People"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 34 - "write_master_secret"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 35 - "test_access_audit.py"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 36 - "CLAUDE.md"
Cohesion: 0.09
Nodes (21): audit_export(), delete_request(), proofs_run(), view(), Approval rules and tickets, Audit (admin), Auth, Config (+13 more)

### Community 37 - "crypto.py"
Cohesion: 0.21
Nodes (18): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+10 more)

### Community 38 - "vault.py"
Cohesion: 0.15
Nodes (16): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), encrypt_file() (+8 more)

### Community 39 - "steps"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 40 - "services"
Cohesion: 0.27
Nodes (11): client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department() (+3 more)

### Community 41 - "Kavach HTTP API (v1)"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 42 - "keygen"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 43 - "write_master_secret"
Cohesion: 0.11
Nodes (16): read_master_secret(), write_master_secret(), client(), test_setup_code_guards_a_public_fresh_install(), client(), client(), client(), _client() (+8 more)

### Community 44 - "DocLink.tsx"
Cohesion: 0.30
Nodes (9): AuditOutcome, DocLink(), State, docIdFromHash(), docLink(), navigate(), parseHash(), ROUTES (+1 more)

### Community 45 - "test_progress.py"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 46 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 47 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 48 - "ci.yml"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 49 - "How it works, in diagrams"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 50 - "tasks"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 51 - "useToast"
Cohesion: 0.12
Nodes (22): APPROVABLE, ApprovalTicket, Permission, Role, SearchScope, PageHeader(), SkeletonRows(), useDelayed() (+14 more)

### Community 52 - "_company"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 53 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 54 - "services"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 55 - "oracle-cloud-init.yaml"
Cohesion: 0.33
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 56 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 57 - "Security note"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 58 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 59 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes, Update

### Community 60 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 61 - "keygen"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 62 - "Architecture"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 63 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 65 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 66 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 68 - "test_approvals.py"
Cohesion: 0.35
Nodes (9): client(), last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_per_person_rules_set_at_registration_and_only_from_above(), test_rules_are_set_from_above_and_need_the_permission(), test_search_can_need_approval_off_by_default(), test_view_rule_and_rejection() (+1 more)

## Knowledge Gaps
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `Kavach pricing research (4 Dec 2026)` to `test_rag.py`, `Layout.tsx`, `react`, `environment`, `test_rag.py`, `test_proofs.py`, `json`, `User`, `rag.py`, `test_commercial.py`, `crypto.py`, `Audit.tsx`, `package.json`, `RagSearch`, `_serve`, `CLAUDE.md`, `crypto.py`, `vault.py`, `services`, `write_master_secret`, `test_approvals.py`?**
  _High betweenness centrality (0.079) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `create_app()` (e.g. with `.record()` and `LoginRefused`) actually correct?**
  _`create_app()` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07625707625707626 - nodes in this community are weakly interconnected._
- **Why does `Database` connect `test_proofs.py` to `_serve`, `test_rag.py`, `Layout.tsx`, `vault.py`, `Kavach pricing research (4 Dec 2026)`, `json`, `User`, `rag.py`, `crypto.py`, `Audit.tsx`, `package.json`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **Are the 24 inferred relationships involving `Database` (e.g. with `AuditLog` and `device_trusted()`) actually correct?**
  _`Database` has 24 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_rag.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11174242424242424 - nodes in this community are weakly interconnected._
- **Are the 6 inferred relationships involving `Settings` (e.g. with `create_app()` and `run_all()`) actually correct?**
  _`Settings` has 6 INFERRED edges - model-reasoned connections that need verification._