# Graph Report - Kavach  (2026-12-05)

## Corpus Check
- 118 files · ~73,371 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1161 nodes · 2738 edges · 61 communities (60 shown, 1 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 161 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e24999c0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- vault.py
- pages.ts
- test_email_otp.py
- Documents.tsx
- react
- useAuth
- Layout.tsx
- api.ts
- ocr.py
- environment
- test_proofs.py
- web/package.json
- Database
- Kavach pricing research (4 Dec 2026)
- analyze
- main.py
- auth.py
- otp.py
- create_app
- crypto.py
- test_units.py
- Settings
- package.json
- compilerOptions
- DocLink.tsx
- caddy
- updates
- README.md
- Kavach HTTP API (v1)
- steps
- scripts
- shannon_entropy
- CLAUDE.md
- ci.yml
- tasks
- test_access_audit.py
- oracle-cloud-init.yaml
- Demo runbook (finale, 5 Dec 2026)
- Security note
- create_user
- audit
- auth.tsx
- Launch checklist: everything before Kavach goes to a paying company
- api
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- Architecture
- on
- feature
- Master plan
- docker
- Finale checklist
- test_accounts.py
- pnpm-workspace.yaml
- classify.py
- test_progress.py
- _serve
- config.py
- People
- doc_types

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 103 edges
2. `Database` - 47 edges
3. `useAuth()` - 45 edges
4. `react` - 35 edges
5. `Settings` - 34 edges
6. `lucide-react` - 30 edges
7. `store()` - 28 edges
8. `run_all()` - 24 edges
9. `useToast()` - 24 edges
10. `Documents()` - 23 edges

## Surprising Connections (you probably didn't know these)
- `What we changed` --references--> `visible_doc()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/main.py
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

## Communities (61 total, 1 thin omitted)

### Community 0 - "vault.py"
Cohesion: 0.10
Nodes (13): AuditLog, _entry_hash(), now_iso(), encrypt_file(), sniff_mime(), summary(), load_samples(), seed_config() (+5 more)

### Community 1 - "pages.ts"
Cohesion: 0.08
Nodes (64): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+56 more)

### Community 2 - "test_email_otp.py"
Cohesion: 0.20
Nodes (6): client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 3 - "Documents.tsx"
Cohesion: 0.12
Nodes (31): api, KDocument, ACTION_GROUP, ScanBadge(), TypeBadge(), DocumentViewer(), download(), kindOf() (+23 more)

### Community 4 - "react"
Cohesion: 0.13
Nodes (22): AccessEntry, Account, Employee, ProofRun, ActionBadge(), RoleBadge(), PageHeader(), SkeletonRows() (+14 more)

### Community 5 - "useAuth"
Cohesion: 0.09
Nodes (30): ApiError, App(), PAGES, OtpPending, useAuth(), BrandCard(), Fact, useChainCheck() (+22 more)

### Community 6 - "Layout.tsx"
Cohesion: 0.06
Nodes (67): Milestone, Progress, ProgressTask, Article, ARTICLES, runs(), findAnchor(), focusGuideButton() (+59 more)

### Community 7 - "api.ts"
Cohesion: 0.06
Nodes (37): asList(), AUDIT_ACTIONS, AuditEntry, AuditOutcome, auditOutcome(), AuditPage, AuditVerify, Checkpoint (+29 more)

### Community 8 - "ocr.py"
Cohesion: 0.10
Nodes (17): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+9 more)

### Community 9 - "environment"
Cohesion: 0.05
Nodes (38): keygen, GEMINI_API_KEY, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, KAVACH_SEED_DEMO, KAVACH_SETUP_CODE, KAVACH_SMTP_FROM (+30 more)

### Community 10 - "test_proofs.py"
Cohesion: 0.14
Nodes (23): docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes(), test_live_proofs_all_pass() (+15 more)

### Community 11 - "web/package.json"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+26 more)

### Community 12 - "Database"
Cohesion: 0.15
Nodes (16): Database, _all_passed(), compute(), _count(), _first(), health_for(), _longest_run(), milestones_for() (+8 more)

### Community 13 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 14 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 15 - "main.py"
Cohesion: 0.09
Nodes (16): hash_password(), DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody, OtpResendBody (+8 more)

### Community 16 - "auth.py"
Cohesion: 0.14
Nodes (12): authenticate(), issue_token(), load_user(), LoginRefused, password_problem(), User, user_from_token(), visible_clause() (+4 more)

### Community 17 - "otp.py"
Cohesion: 0.13
Nodes (14): login(), otp_resend(), email_for(), session_or_code(), device_trusted(), _digest(), _mail_code(), mask_email() (+6 more)

### Community 18 - "create_app"
Cohesion: 0.09
Nodes (14): create_app(), approve(), audit_verify(), current_user(), dashboard(), _decide(), lifespan(), my_access() (+6 more)

### Community 19 - "crypto.py"
Cohesion: 0.12
Nodes (12): can_open(), decrypt_file(), generate_master_secret(), _hkdf(), KeyRing, shannon_entropy(), WrappedKey, _result() (+4 more)

### Community 20 - "test_units.py"
Cohesion: 0.17
Nodes (10): mask_ids(), aadhaar(), verhoeff_ok(), safe_snippet(), search(), to_fts_query(), test_fts_query_is_safe(), test_mask_ids() (+2 more)

### Community 21 - "Settings"
Cohesion: 0.21
Nodes (10): Settings, read_master_secret(), write_master_secret(), client(), client(), test_setup_code_guards_a_public_fresh_install(), _client(), _client() (+2 more)

### Community 22 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 23 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 24 - "DocLink.tsx"
Cohesion: 0.25
Nodes (11): CopyLinkButton(), copy(), copyText(), DocLink(), State, docIdFromHash(), docLink(), navigate() (+3 more)

### Community 25 - "caddy"
Cohesion: 0.13
Nodes (14): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, ports (+6 more)

### Community 26 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 27 - "README.md"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 28 - "Kavach HTTP API (v1)"
Cohesion: 0.18
Nodes (11): delete_request(), proofs_run(), upload(), Audit (admin), Auth, Config, Employees, Feature-gated (404 when the flag is off) (+3 more)

### Community 29 - "steps"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 30 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 31 - "shannon_entropy"
Cohesion: 0.40
Nodes (6): list_documents(), retype(), search(), vault_proof(), visible_doc(), _doc_json()

### Community 32 - "CLAUDE.md"
Cohesion: 0.29
Nodes (4): graphify (repo knowledge graph), Working on this repo, Chat log, Master prompt (owner's brief)

### Community 33 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 34 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 35 - "test_access_audit.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 36 - "oracle-cloud-init.yaml"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 37 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 38 - "Security note"
Cohesion: 0.22
Nodes (8): Access control, Audit log, Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production, Where the keys are

### Community 39 - "create_user"
Cohesion: 0.32
Nodes (8): _active_admins(), create_user(), _employee_exists(), list_users(), reset_password(), _role_exists(), update_user(), _user_json()

### Community 40 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 41 - "auth.tsx"
Cohesion: 0.22
Nodes (9): AppConfig, onApiError(), SignIn, tokenStore, User, AuthProvider(), AuthState, Ctx (+1 more)

### Community 42 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 43 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 44 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 45 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes (optional, `email_otp`), Update

### Community 46 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 47 - "Architecture"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 48 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 49 - "feature"
Cohesion: 0.50
Nodes (3): feature(), require(), dep()

### Community 50 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 51 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 52 - "Finale checklist"
Cohesion: 0.67
Nodes (3): Build, Finale checklist, Owner (manual)

### Community 53 - "test_accounts.py"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_lockout_after_five_failures_and_admin_reset_unlocks(), test_non_admin_cannot_manage_people() (+2 more)

### Community 55 - "classify.py"
Cohesion: 0.45
Nodes (8): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), test_provider_switch()

### Community 56 - "test_progress.py"
Cohesion: 0.24
Nodes (6): client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 57 - "_serve"
Cohesion: 0.20
Nodes (9): download(), _serve(), view(), Documents, Change note: role-based access with a per-access audit log, Show it live (about 3 minutes), Tests that prove it, The change we were given (+1 more)

### Community 58 - "config.py"
Cohesion: 0.28
Nodes (4): _default_key_file(), _features(), load_settings(), test_all_features_leaves_email_otp_out_unless_named()

### Community 59 - "People"
Cohesion: 0.48
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 60 - "doc_types"
Cohesion: 0.40
Nodes (5): _company(), config(), create_type(), list_types(), doc_types()

## Knowledge Gaps
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `vault.py`, `test_email_otp.py`, `ocr.py`, `test_proofs.py`, `Database`, `main.py`, `auth.py`, `otp.py`, `crypto.py`, `test_units.py`, `Settings`, `Kavach HTTP API (v1)`, `shannon_entropy`, `test_access_audit.py`, `create_user`, `feature`, `test_accounts.py`, `test_progress.py`, `_serve`, `config.py`, `doc_types`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 29 inferred relationships involving `Database` (e.g. with `authenticate()` and `can_open()`) actually correct?**
  _`Database` has 29 INFERRED edges - model-reasoned connections that need verification._
- **Should `vault.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09759759759759759 - nodes in this community are weakly interconnected._
- **Why does `main()` connect `ocr.py` to `vault.py`, `CLAUDE.md`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `Settings` (e.g. with `_mail_code()` and `resend()`) actually correct?**
  _`Settings` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07625707625707626 - nodes in this community are weakly interconnected._
- **Why does `Working on this repo` connect `CLAUDE.md` to `ocr.py`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._