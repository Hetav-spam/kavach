# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 133 files · ~93,894 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1473 nodes · 3585 edges · 72 communities (70 shown, 2 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 196 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `bbd5d9d1`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- crypto.py
- RagSearch
- Documents.tsx
- test_proofs.py
- ocr.py
- Progress.tsx
- environment
- test_rag.py
- User
- api.ts
- react
- create_app
- App.tsx
- web/package.json
- useToast
- Database
- Kavach pricing research (4 Dec 2026)
- analyze
- rag.py
- Proofs.tsx
- classify.py
- main.py
- otp.py
- mount
- hash_password
- config.py
- useAuth
- org.py
- package.json
- compilerOptions
- Settings
- _serve
- caddy
- updates
- README.md
- Kavach HTTP API (v1)
- test_access_audit.py
- Settings
- CLAUDE.md
- test_accounts.py
- steps
- scripts
- test_progress.py
- test_employee_upload.py
- ci.yml
- How it works, in diagrams
- tasks
- oracle-cloud-init.yaml
- Demo runbook (finale, 5 Dec 2026)
- Security note
- auth.tsx
- Launch checklist: everything before Kavach goes to a paying company
- audit
- test_roles_permissions.py
- People
- Roles
- api
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- Search.tsx
- Architecture
- on
- feature
- Master plan
- docker
- pnpm-workspace.yaml
- test_approvals.py
- load_demo.py
- audit_export
- seen_today

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 125 edges
2. `Database` - 56 edges
3. `useAuth()` - 54 edges
4. `Settings` - 44 edges
5. `react` - 38 edges
6. `User` - 34 edges
7. `lucide-react` - 33 edges
8. `mount()` - 32 edges
9. `useToast()` - 30 edges
10. `store()` - 28 edges

## Surprising Connections (you probably didn't know these)
- `What we changed` --references--> `visible_clause()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Audit (admin)` --references--> `view()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (72 total, 2 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.08
Nodes (64): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+56 more)

### Community 1 - "crypto.py"
Cohesion: 0.10
Nodes (14): AuditLog, _entry_hash(), decrypt_file(), encrypt_file(), generate_master_secret(), _hkdf(), KeyRing, shannon_entropy() (+6 more)

### Community 2 - "RagSearch"
Cohesion: 0.07
Nodes (8): chunks(), _int(), _key(), LoadMeter, mask(), RagConfig, RagSearch, TTLCache

### Community 3 - "Documents.tsx"
Cohesion: 0.10
Nodes (32): api, asList(), AuditOutcome, KDocument, qs(), VaultProof, CopyLinkButton(), copy() (+24 more)

### Community 4 - "test_proofs.py"
Cohesion: 0.14
Nodes (23): docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes(), test_live_proofs_all_pass() (+15 more)

### Community 5 - "ocr.py"
Cohesion: 0.06
Nodes (27): build_xlsx(), outcome_of(), _text(), health(), _docx(), extract(), Extracted, ocr_image_bytes() (+19 more)

### Community 6 - "Progress.tsx"
Cohesion: 0.07
Nodes (49): Milestone, Progress, PROGRESS_EVENT, ProgressTask, tierOf(), Article, ARTICLES, runs() (+41 more)

### Community 7 - "environment"
Cohesion: 0.04
Nodes (45): keygen, GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+37 more)

### Community 8 - "test_rag.py"
Cohesion: 0.06
Nodes (44): _int(), LlmGuard, Report, sanitize(), sub(), _shingles(), strip_injection(), _transport() (+36 more)

### Community 9 - "User"
Cohesion: 0.14
Nodes (20): can_open(), User, visible_clause(), Database, open_request_count(), _all_passed(), compute(), _count() (+12 more)

### Community 10 - "api.ts"
Cohesion: 0.07
Nodes (29): APPROVABLE, AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest, DemoLogin, errorMessage() (+21 more)

### Community 11 - "react"
Cohesion: 0.18
Nodes (13): ApiError, OtpPending, InstallApp(), InstallPrompt, ios(), standalone(), OtpStep(), Login() (+5 more)

### Community 12 - "create_app"
Cohesion: 0.10
Nodes (17): create_app(), approve(), can_upload(), create_type(), current_user(), dashboard(), _decide(), lifespan() (+9 more)

### Community 13 - "App.tsx"
Cohesion: 0.12
Nodes (20): App(), PAGES, ScreenTip(), AccountMenu(), ANCHOR, GuideButton(), initials(), Layout() (+12 more)

### Community 14 - "web/package.json"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+26 more)

### Community 15 - "useToast"
Cohesion: 0.16
Nodes (17): AccessEntry, AUDIT_ACTIONS, auditOutcome(), AuditPage, DocTypeDef, ACTION_GROUP, ActionBadge(), OutcomeBadge() (+9 more)

### Community 16 - "Database"
Cohesion: 0.11
Nodes (15): authenticate(), hash_password(), issue_token(), load_user(), LoginRefused, user_from_token(), change_password(), load_user_or_401() (+7 more)

### Community 17 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 18 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 19 - "rag.py"
Cohesion: 0.12
Nodes (7): _result(), _snippet(), safe_snippet(), search(), to_fts_query(), test_fts_query_is_safe(), test_snippet_escapes_html()

### Community 20 - "Proofs.tsx"
Cohesion: 0.19
Nodes (16): AuditVerify, BrandCard(), Fact, useChainCheck(), useProtectionFacts(), HealthChecks(), HealthRing(), healthSentence() (+8 more)

### Community 21 - "classify.py"
Cohesion: 0.36
Nodes (10): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), redact() (+2 more)

### Community 22 - "main.py"
Cohesion: 0.13
Nodes (14): DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody, OtpResendBody, PasswordBody (+6 more)

### Community 23 - "otp.py"
Cohesion: 0.15
Nodes (12): login(), session_or_code(), device_trusted(), _digest(), _mail_code(), mask_email(), _now(), OtpError (+4 more)

### Community 24 - "mount"
Cohesion: 0.08
Nodes (34): all_roles(), approval_problems(), can_assign(), lockout_problem(), problems(), rank_of(), role_json(), role_row() (+26 more)

### Community 25 - "hash_password"
Cohesion: 0.24
Nodes (13): password_problem(), _check_dept(), _check_role(), create_employee(), create_user(), _employee_exists(), list_users(), _refuse() (+5 more)

### Community 26 - "config.py"
Cohesion: 0.21
Nodes (8): _features(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 27 - "useAuth"
Cohesion: 0.12
Nodes (25): ApprovalTicket, Employee, UploadRequest, useAuth(), TypeBadge(), PageHeader(), StackedLogo(), useToast() (+17 more)

### Community 28 - "org.py"
Cohesion: 0.12
Nodes (8): upload(), ApprovalBody, open_request(), OrderBody, RoleBody, RolePatch, take_approval(), UploadRequestBody

### Community 29 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 30 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 31 - "Settings"
Cohesion: 0.19
Nodes (8): read_master_secret(), write_master_secret(), client(), test_setup_code_guards_a_public_fresh_install(), client(), _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app()

### Community 32 - "_serve"
Cohesion: 0.14
Nodes (15): download(), list_documents(), retype(), search(), _serve(), vault_proof(), view(), visible_doc() (+7 more)

### Community 33 - "caddy"
Cohesion: 0.13
Nodes (14): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, ports (+6 more)

### Community 34 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 35 - "README.md"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 36 - "Kavach HTTP API (v1)"
Cohesion: 0.15
Nodes (13): delete_request(), proofs_run(), Approval rules and tickets, Audit (admin), Auth, Config, Employees, Feature-gated (404 when the flag is off) (+5 more)

### Community 37 - "test_access_audit.py"
Cohesion: 0.30
Nodes (11): audit(), client(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused() (+3 more)

### Community 38 - "Settings"
Cohesion: 0.13
Nodes (10): _default_key_file(), load_settings(), Settings, sniff_mime(), crypto_shred(), doc_types(), _safe_name(), store() (+2 more)

### Community 39 - "CLAUDE.md"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 40 - "test_accounts.py"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department(), test_lockout_after_five_failures_and_admin_reset_unlocks() (+2 more)

### Community 41 - "steps"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 42 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 43 - "test_progress.py"
Cohesion: 0.27
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 44 - "test_employee_upload.py"
Cohesion: 0.51
Nodes (8): ask(), last(), login(), test_cancelled_request_cannot_be_used_and_hr_uploads_unchanged(), test_only_requesters_in_scope_can_open_requests(), test_request_lets_one_upload_to_own_record_then_closes(), test_without_a_request_employees_cannot_upload(), upload()

### Community 45 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 46 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 47 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 48 - "oracle-cloud-init.yaml"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 49 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 50 - "Security note"
Cohesion: 0.22
Nodes (8): Access control, Audit log, Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production, Where the keys are

### Community 51 - "auth.tsx"
Cohesion: 0.16
Nodes (13): AppConfig, onApiError(), SignIn, tokenStore, User, AuthProvider(), AuthState, Ctx (+5 more)

### Community 52 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 53 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 54 - "test_roles_permissions.py"
Cohesion: 0.21
Nodes (10): client(), last(), person(), _settings(), test_company_cannot_lock_itself_out(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited() (+2 more)

### Community 55 - "People"
Cohesion: 0.29
Nodes (8): Account, EMPTY_USER, People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 56 - "Roles"
Cohesion: 0.50
Nodes (7): Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 57 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 58 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 59 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes (optional, `email_otp`), Update

### Community 60 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 61 - "Search.tsx"
Cohesion: 0.23
Nodes (10): SearchResponse, ScanBadge(), SearchEngine(), scopeLabel, EXAMPLES, Search(), run(), submit() (+2 more)

### Community 62 - "Architecture"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 63 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 64 - "feature"
Cohesion: 0.50
Nodes (3): feature(), require(), dep()

### Community 65 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 66 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 68 - "test_approvals.py"
Cohesion: 0.33
Nodes (7): client(), last(), person(), test_clerk_upload_needs_one_approval_per_upload(), test_rules_are_set_from_above_and_need_the_permission(), test_view_rule_and_rejection(), up()

### Community 70 - "audit_export"
Cohesion: 0.40
Nodes (5): audit_export(), _company(), config(), otp_resend(), email_for()

### Community 71 - "seen_today"
Cohesion: 0.50
Nodes (3): audit_verify(), my_access(), seen_today()

## Knowledge Gaps
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `crypto.py`, `RagSearch`, `test_proofs.py`, `ocr.py`, `test_rag.py`, `User`, `Database`, `rag.py`, `main.py`, `otp.py`, `mount`, `hash_password`, `config.py`, `org.py`, `Settings`, `_serve`, `Kavach HTTP API (v1)`, `test_access_audit.py`, `Settings`, `test_accounts.py`, `test_progress.py`, `test_employee_upload.py`, `test_roles_permissions.py`, `feature`, `test_approvals.py`, `audit_export`, `seen_today`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `create_app()` (e.g. with `.record()` and `LoginRefused`) actually correct?**
  _`create_app()` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07625707625707626 - nodes in this community are weakly interconnected._
- **Why does `Database` connect `User` to `crypto.py`, `RagSearch`, `Settings`, `seen_today`, `create_app`, `Database`, `rag.py`, `main.py`, `otp.py`, `mount`, `org.py`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Are the 35 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 35 INFERRED edges - model-reasoned connections that need verification._
- **Should `crypto.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10384068278805121 - nodes in this community are weakly interconnected._
- **Why does `react` connect `react` to `pages.ts`, `Documents.tsx`, `Progress.tsx`, `api.ts`, `App.tsx`, `web/package.json`, `useToast`, `auth.tsx`, `Proofs.tsx`, `People`, `useAuth`, `Search.tsx`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._