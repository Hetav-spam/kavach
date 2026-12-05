# Graph Report - kavach  (2026-12-05)

## Corpus Check
- 118 files · ~75,854 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1267 nodes · 2973 edges · 63 communities (58 shown, 5 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 177 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e24999c0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- test_proofs.py
- useAuth
- create_app
- Documents.tsx
- environment
- vault.py
- api.ts
- test_rag.py
- App.tsx
- Login.tsx
- User
- web/package.json
- Database
- Progress.tsx
- Kavach pricing research (4 Dec 2026)
- analyze
- main.py
- proofs.py
- otp.py
- llm_guard.py
- rag.py
- RagSearch
- package.json
- compilerOptions
- classify.py
- caddy
- LlmGuard
- updates
- README.md
- Kavach HTTP API (v1)
- test_accounts.py
- test_email_otp.py
- steps
- test_units.py
- scripts
- test_progress.py
- Settings
- crypto.py
- CLAUDE.md
- ci.yml
- tasks
- load_demo.py
- oracle-cloud-init.yaml
- Demo runbook (finale, 5 Dec 2026)
- Security note
- config.py
- audit
- BrandCard.tsx
- People
- Launch checklist: everything before Kavach goes to a paying company
- api
- GeminiQueryEmbedder
- TTLCache
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- Architecture
- on
- Master plan
- docker
- Finale checklist
- pnpm-workspace.yaml

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 111 edges
2. `Database` - 51 edges
3. `useAuth()` - 43 edges
4. `Settings` - 34 edges
5. `react` - 34 edges
6. `User` - 28 edges
7. `store()` - 28 edges
8. `lucide-react` - 28 edges
9. `KeyRing` - 24 edges
10. `run_all()` - 24 edges

## Surprising Connections (you probably didn't know these)
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Audit (admin)` --references--> `upload()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (63 total, 5 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.08
Nodes (64): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+56 more)

### Community 1 - "test_proofs.py"
Cohesion: 0.06
Nodes (41): health(), my_access(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf() (+33 more)

### Community 2 - "useAuth"
Cohesion: 0.07
Nodes (54): App(), Article, ARTICLES, runs(), useAuth(), RoleBadge(), findAnchor(), focusGuideButton() (+46 more)

### Community 3 - "create_app"
Cohesion: 0.06
Nodes (39): shannon_entropy(), create_app(), _active_admins(), approve(), audit_verify(), _company(), config(), create_type() (+31 more)

### Community 4 - "Documents.tsx"
Cohesion: 0.10
Nodes (35): asList(), Employee, KDocument, qs(), UploadResult, ACTION_GROUP, ScanBadge(), TypeBadge() (+27 more)

### Community 5 - "environment"
Cohesion: 0.04
Nodes (45): keygen, GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+37 more)

### Community 6 - "vault.py"
Cohesion: 0.10
Nodes (14): AuditLog, _entry_hash(), now_iso(), hash_password(), encrypt_file(), sniff_mime(), load_samples(), seed_config() (+6 more)

### Community 7 - "api.ts"
Cohesion: 0.07
Nodes (36): AccessEntry, Account, AppConfig, AUDIT_ACTIONS, AuditEntry, AuditPage, Checkpoint, Classification (+28 more)

### Community 8 - "test_rag.py"
Cohesion: 0.13
Nodes (25): _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_poisoned_document_cannot_steer_the_model(), _client() (+17 more)

### Community 9 - "App.tsx"
Cohesion: 0.15
Nodes (22): api, PAGES, ActionBadge(), PageHeader(), SkeletonRows(), useDelayed(), Ctx, Kind (+14 more)

### Community 10 - "Login.tsx"
Cohesion: 0.10
Nodes (20): ApiError, OtpPending, InstallApp(), InstallPrompt, ios(), standalone(), ShieldIcon(), StackedLogo() (+12 more)

### Community 11 - "User"
Cohesion: 0.09
Nodes (19): authenticate(), can_open(), issue_token(), load_user(), LoginRefused, password_problem(), User, user_from_token() (+11 more)

### Community 12 - "web/package.json"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+26 more)

### Community 13 - "Database"
Cohesion: 0.16
Nodes (16): Database, _all_passed(), compute(), _count(), _first(), health_for(), _longest_run(), milestones_for() (+8 more)

### Community 14 - "Progress.tsx"
Cohesion: 0.14
Nodes (23): Milestone, Progress, PROGRESS_EVENT, ProgressTask, Celebration(), Ctx, ProgressCtx, HealthChecks() (+15 more)

### Community 15 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 16 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 17 - "main.py"
Cohesion: 0.12
Nodes (15): DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody, OtpResendBody, PasswordBody (+7 more)

### Community 18 - "proofs.py"
Cohesion: 0.16
Nodes (9): decrypt_file(), _hkdf(), KeyRing, WrappedKey, _result(), run_all(), summary(), open_plaintext() (+1 more)

### Community 19 - "otp.py"
Cohesion: 0.16
Nodes (11): otp_resend(), email_for(), device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend() (+3 more)

### Community 20 - "llm_guard.py"
Cohesion: 0.11
Nodes (10): _int(), sanitize(), sub(), _shingles(), mask_ids(), aadhaar(), verhoeff_ok(), test_pii_is_masked_and_masking_is_stable() (+2 more)

### Community 21 - "rag.py"
Cohesion: 0.11
Nodes (4): _int(), _key(), LoadMeter, RagConfig

### Community 22 - "RagSearch"
Cohesion: 0.16
Nodes (3): chunks(), mask(), RagSearch

### Community 23 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 24 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 25 - "classify.py"
Cohesion: 0.27
Nodes (11): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), redact() (+3 more)

### Community 26 - "caddy"
Cohesion: 0.13
Nodes (14): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, ports (+6 more)

### Community 27 - "LlmGuard"
Cohesion: 0.32
Nodes (5): LlmGuard, Report, _transport(), _guard(), test_out_of_scope_chunks_dropped_and_context_capped()

### Community 28 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 29 - "README.md"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 30 - "Kavach HTTP API (v1)"
Cohesion: 0.20
Nodes (11): proofs_run(), view(), Audit (admin), Auth, Config, Documents, Employees, Feature-gated (404 when the flag is off) (+3 more)

### Community 31 - "test_accounts.py"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_lockout_after_five_failures_and_admin_reset_unlocks(), test_non_admin_cannot_manage_people() (+2 more)

### Community 32 - "test_email_otp.py"
Cohesion: 0.24
Nodes (6): client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 33 - "steps"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 34 - "test_units.py"
Cohesion: 0.24
Nodes (8): generate_master_secret(), _snippet(), safe_snippet(), to_fts_query(), test_fts_query_is_safe(), test_other_master_cannot_unwrap(), test_rules_pick_best_and_tie_defers(), test_snippet_escapes_html()

### Community 35 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 36 - "test_progress.py"
Cohesion: 0.27
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 37 - "Settings"
Cohesion: 0.33
Nodes (7): Settings, write_master_secret(), client(), test_setup_code_guards_a_public_fresh_install(), _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app()

### Community 39 - "CLAUDE.md"
Cohesion: 0.29
Nodes (4): graphify (repo knowledge graph), Working on this repo, Chat log, Master prompt (owner's brief)

### Community 40 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 41 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 43 - "oracle-cloud-init.yaml"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 44 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 45 - "Security note"
Cohesion: 0.22
Nodes (8): Access control, Audit log, Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production, Where the keys are

### Community 46 - "config.py"
Cohesion: 0.32
Nodes (4): _default_key_file(), _features(), load_settings(), test_all_features_leaves_email_otp_out_unless_named()

### Community 47 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 48 - "BrandCard.tsx"
Cohesion: 0.43
Nodes (6): AuditVerify, BrandCard(), Fact, useChainCheck(), useProtectionFacts(), formatTime()

### Community 49 - "People"
Cohesion: 0.48
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 50 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.29
Nodes (7): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Launch checklist: everything before Kavach goes to a paying company

### Community 51 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 54 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 55 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes (optional, `email_otp`), Update

### Community 56 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 57 - "Architecture"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 58 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 59 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 60 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 61 - "Finale checklist"
Cohesion: 0.67
Nodes (3): Build, Finale checklist, Owner (manual)

## Knowledge Gaps
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_email_otp.py`, `test_proofs.py`, `test_progress.py`, `Settings`, `vault.py`, `crypto.py`, `test_rag.py`, `User`, `Database`, `config.py`, `main.py`, `proofs.py`, `otp.py`, `llm_guard.py`, `RagSearch`, `Kavach HTTP API (v1)`, `test_accounts.py`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `create_app()` (e.g. with `.record()` and `LoginRefused`) actually correct?**
  _`create_app()` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07625707625707626 - nodes in this community are weakly interconnected._
- **Why does `Database` connect `Database` to `create_app`, `vault.py`, `User`, `main.py`, `proofs.py`, `otp.py`, `rag.py`, `RagSearch`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 31 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 31 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_proofs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05754527162977867 - nodes in this community are weakly interconnected._
- **Why does `react` connect `App.tsx` to `pages.ts`, `useAuth`, `Documents.tsx`, `api.ts`, `Login.tsx`, `web/package.json`, `Progress.tsx`, `BrandCard.tsx`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._