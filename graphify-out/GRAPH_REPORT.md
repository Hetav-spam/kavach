# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 143 files · ~102,176 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1651 nodes · 4013 edges · 75 communities (73 shown, 2 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 195 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `baee7883`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- leaktrace.py
- test_rag.py
- create_app
- Layout.tsx
- api.ts
- Layout.tsx
- Documents.tsx
- react
- RagSearch
- alerts.py
- test_split_recovery.py
- web/package.json
- config.py
- Database
- test_proofs.py
- crypto.py
- otp.py
- main.py
- analyze
- Kavach pricing research (4 Dec 2026)
- User
- Toast.tsx
- environment
- KeyRing
- BreachKit
- test_commercial.py
- audit_export.py
- rag.py
- test_insider_alerts.py
- Proofs.tsx
- package.json
- Settings
- compilerOptions
- caddy
- load_demo.py
- test_access_audit.py
- updates
- README.md
- dep
- vault.py
- test_breach_kit.py
- test_employee_upload.py
- CLAUDE.md
- redis
- kavach
- test_accounts.py
- DocLink.tsx
- steps
- scripts
- test_progress.py
- Alerts
- Security note
- ci.yml
- How it works, in diagrams
- tasks
- BrandCard.tsx
- oracle-cloud-init.yaml
- Demo runbook (finale, 5 Dec 2026)
- People
- Launch checklist: everything before Kavach goes to a paying company
- audit
- services
- keygen
- api
- Standout features for commercial Kavach (6 Dec 2026)
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- InstallApp.tsx
- Architecture
- on
- Master plan
- docker
- pnpm-workspace.yaml

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 156 edges
2. `Database` - 60 edges
3. `Settings` - 50 edges
4. `useAuth()` - 47 edges
5. `react` - 40 edges
6. `write_master_secret()` - 35 edges
7. `lucide-react` - 35 edges
8. `useToast()` - 30 edges
9. `store()` - 28 edges
10. `PageHeader()` - 28 edges

## Surprising Connections (you probably didn't know these)
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `What we changed` --references--> `visible_doc()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Documents` --references--> `view()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (75 total, 2 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.08
Nodes (63): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+55 more)

### Community 1 - "leaktrace.py"
Cohesion: 0.05
Nodes (51): _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload(), new_code() (+43 more)

### Community 2 - "test_rag.py"
Cohesion: 0.06
Nodes (50): _int(), LlmGuard, Report, sanitize(), sub(), _shingles(), strip_injection(), _transport() (+42 more)

### Community 3 - "create_app"
Cohesion: 0.05
Nodes (41): create_app(), _active_admins(), approve(), can_upload(), _company(), config(), create_type(), current_user() (+33 more)

### Community 4 - "Layout.tsx"
Cohesion: 0.08
Nodes (40): Milestone, Progress, PROGRESS_EVENT, ProgressTask, findAnchor(), Place, place(), ScreenTip() (+32 more)

### Community 5 - "api.ts"
Cohesion: 0.05
Nodes (44): AccessEntry, Account, AppConfig, asList(), AUDIT_ACTIONS, AuditEntry, AuditPage, Checkpoint (+36 more)

### Community 6 - "Layout.tsx"
Cohesion: 0.12
Nodes (35): api, auditOutcome(), Employee, ACTION_GROUP, ActionBadge(), OutcomeBadge(), RoleBadge(), AccountMenu() (+27 more)

### Community 7 - "Documents.tsx"
Cohesion: 0.11
Nodes (28): KDocument, ScanBadge(), TypeBadge(), CopyLinkButton(), copy(), copyText(), DocumentViewer(), download() (+20 more)

### Community 8 - "react"
Cohesion: 0.11
Nodes (27): ApiError, onApiError(), App(), PAGES, AuthProvider(), Ctx, OtpPending, useAuth() (+19 more)

### Community 9 - "RagSearch"
Cohesion: 0.06
Nodes (10): chunks(), _float(), GeminiQueryEmbedder, _int(), _key(), LoadMeter, mask(), RagConfig (+2 more)

### Community 10 - "alerts.py"
Cohesion: 0.08
Nodes (9): AckBody, Alerts, DecoyBody, _env_int(), _iso(), _now(), routes(), Rules (+1 more)

### Community 11 - "test_split_recovery.py"
Cohesion: 0.11
Nodes (18): split_recovery_kit(), master_key_id(), _checksum(), combine(), decode(), _div(), encode(), _mul() (+10 more)

### Community 12 - "web/package.json"
Cohesion: 0.07
Nodes (35): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+27 more)

### Community 13 - "config.py"
Cohesion: 0.26
Nodes (7): _default_key_file(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 14 - "Database"
Cohesion: 0.12
Nodes (21): Database, lookup(), audit_verify(), my_access(), my_progress(), _all_passed(), compute(), _count() (+13 more)

### Community 15 - "test_proofs.py"
Cohesion: 0.13
Nodes (23): docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes(), test_live_proofs_all_pass() (+15 more)

### Community 16 - "crypto.py"
Cohesion: 0.10
Nodes (14): can_open(), decrypt_file(), encrypt_file(), generate_master_secret(), _hkdf(), shannon_entropy(), WrappedKey, _result() (+6 more)

### Community 17 - "otp.py"
Cohesion: 0.16
Nodes (10): _bind_master_key(), device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend(), start() (+2 more)

### Community 18 - "main.py"
Cohesion: 0.11
Nodes (17): DeleteRequestBody, EmployeeBody, EmployeePatch, EmployeeUploadBody, LoginBody, NewUserBody, OtpBody, OtpResendBody (+9 more)

### Community 19 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 20 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 21 - "User"
Cohesion: 0.11
Nodes (18): now_iso(), authenticate(), hash_password(), issue_token(), load_user(), LoginRefused, password_problem(), User (+10 more)

### Community 22 - "Toast.tsx"
Cohesion: 0.14
Nodes (13): Incident, Ctx, Kind, ToastApi, ToastItem, ToastProvider(), Incidents(), fail() (+5 more)

### Community 23 - "environment"
Cohesion: 0.08
Nodes (26): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+18 more)

### Community 24 - "KeyRing"
Cohesion: 0.10
Nodes (7): AuditLog, _entry_hash(), KeyRing, summary(), main(), load_samples(), seed_config()

### Community 25 - "BreachKit"
Cohesion: 0.13
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 26 - "test_commercial.py"
Cohesion: 0.17
Nodes (19): load_settings(), _admin(), _docx(), _png(), _settings(), test_a_different_master_key_cannot_start_an_existing_vault(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured() (+11 more)

### Community 27 - "audit_export.py"
Cohesion: 0.08
Nodes (20): build_xlsx(), outcome_of(), _text(), audit_export(), delete_request(), view(), Audit (admin), Auth (+12 more)

### Community 28 - "rag.py"
Cohesion: 0.13
Nodes (8): visible_clause(), search(), _snippet(), safe_snippet(), search(), to_fts_query(), test_fts_query_is_safe(), test_snippet_escapes_html()

### Community 29 - "test_insider_alerts.py"
Cohesion: 0.29
Nodes (15): alerts(), _client(), docs(), login(), make(), build(), test_ack_moves_alert_out_of_the_open_list_and_is_audited(), test_after_hours_access_is_flagged_once() (+7 more)

### Community 30 - "Proofs.tsx"
Cohesion: 0.12
Nodes (24): ProofRun, Article, ARTICLES, runs(), focusGuideButton(), ArticleBody(), GuideDrawer(), close() (+16 more)

### Community 31 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 32 - "Settings"
Cohesion: 0.09
Nodes (19): _features(), Settings, read_master_secret(), write_master_secret(), client(), client(), test_setup_code_guards_a_public_fresh_install(), client() (+11 more)

### Community 33 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 34 - "caddy"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 36 - "test_access_audit.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 37 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 38 - "README.md"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 39 - "dep"
Cohesion: 0.25
Nodes (6): client_ip(), feature(), guardrails(), ip_limit(), dep(), require()

### Community 40 - "vault.py"
Cohesion: 0.19
Nodes (15): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), redact() (+7 more)

### Community 41 - "test_breach_kit.py"
Cohesion: 0.35
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 42 - "test_employee_upload.py"
Cohesion: 0.51
Nodes (9): last(), login(), switch(), test_employee_cannot_upload_into_someone_elses_record(), test_employee_uploads_to_own_record_marked_self_submitted(), test_off_by_default_and_refused_with_audit(), test_only_admin_can_flip_the_switch_and_it_is_audited(), test_switching_off_blocks_again_and_hr_is_unchanged() (+1 more)

### Community 43 - "CLAUDE.md"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 44 - "redis"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 45 - "kavach"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 46 - "test_accounts.py"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_lockout_after_five_failures_and_admin_reset_unlocks(), test_non_admin_cannot_manage_people() (+2 more)

### Community 47 - "DocLink.tsx"
Cohesion: 0.30
Nodes (9): AuditOutcome, DocLink(), State, docIdFromHash(), docLink(), navigate(), parseHash(), ROUTES (+1 more)

### Community 48 - "steps"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 49 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 50 - "test_progress.py"
Cohesion: 0.31
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 51 - "Alerts"
Cohesion: 0.70
Nodes (5): Alerts(), ack(), fail(), mark(), unmark()

### Community 52 - "Security note"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 53 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 54 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 55 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 56 - "BrandCard.tsx"
Cohesion: 0.43
Nodes (6): AuditVerify, BrandCard(), Fact, useChainCheck(), useProtectionFacts(), formatTime()

### Community 57 - "oracle-cloud-init.yaml"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 58 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 59 - "People"
Cohesion: 0.48
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 60 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 61 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 62 - "services"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 63 - "keygen"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 64 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 65 - "Standout features for commercial Kavach (6 Dec 2026)"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 66 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 67 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes, Update

### Community 68 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 69 - "InstallApp.tsx"
Cohesion: 0.60
Nodes (4): InstallApp(), InstallPrompt, ios(), standalone()

### Community 70 - "Architecture"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 72 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 73 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 74 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

## Knowledge Gaps
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `leaktrace.py`, `test_rag.py`, `RagSearch`, `alerts.py`, `test_split_recovery.py`, `config.py`, `Database`, `test_proofs.py`, `crypto.py`, `otp.py`, `main.py`, `User`, `KeyRing`, `BreachKit`, `test_commercial.py`, `audit_export.py`, `rag.py`, `test_insider_alerts.py`, `Settings`, `load_demo.py`, `test_access_audit.py`, `dep`, `vault.py`, `test_breach_kit.py`, `test_employee_upload.py`, `test_accounts.py`, `test_progress.py`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `create_app()` (e.g. with `_company()` and `lifespan()`) actually correct?**
  _`create_app()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07758031442241968 - nodes in this community are weakly interconnected._
- **Why does `RagSearch` connect `RagSearch` to `test_rag.py`, `main.py`, `create_app`, `rag.py`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Are the 34 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 34 INFERRED edges - model-reasoned connections that need verification._
- **Should `leaktrace.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0531883632089333 - nodes in this community are weakly interconnected._
- **Are the 9 inferred relationships involving `Settings` (e.g. with `_mail_code()` and `resend()`) actually correct?**
  _`Settings` has 9 INFERRED edges - model-reasoned connections that need verification._