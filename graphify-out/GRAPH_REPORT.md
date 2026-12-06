# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 184 files · ~113,919 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 16 file(s) not represented in the graph (top: (none) 9, .example 3, .ini 2)

## Summary
- 2078 nodes · 5426 edges · 102 communities (88 shown, 14 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 282 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4fdb2c74`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- web.py
- portal.py
- test_rag.py
- create_app
- test_proofs.py
- Settings
- useAuth
- Database
- billing.py
- Layout.tsx
- crypto.py
- Documents.tsx
- utcnow
- environment
- api.ts
- test
- test_agent.py
- RagSearch
- lifecycle.py
- fleet.py
- Progress.tsx
- vault.py
- web/package.json
- test_fleet.py
- lucide-react
- analyze
- Kavach pricing research (4 Dec 2026)
- kavach/main.py
- rag.py
- otp.py
- test_accounts.py
- test_billing.py
- steps
- Audit.tsx
- package.json
- compilerOptions
- hours.py
- gate.py
- DocLink.tsx
- agent.py
- caddy
- updates
- README.md
- ocr.py
- test_access_audit.py
- CLAUDE.md
- credits.py
- postgres
- worker
- steps
- scripts
- test_console.py
- glitchtip
- OracleCloud
- ci.yml
- How it works, in diagrams
- tasks
- web
- x-control
- oracle-cloud-init.yaml
- Kavach HTTP API (v1)
- Demo runbook (finale, 5 Dec 2026)
- Security note
- FakeCloud
- Launch checklist: everything before Kavach goes to a paying company
- audit
- crash.py
- load_demo.py
- services
- caddy
- FakeRazorpayAPI
- api
- Harkeswanen control plane
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Runbook: control plane (deploy, operate, recover)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- cloudinit.py
- postgres
- adr/README.md
- 0001. Control plane is a separate package
- 0002. Razorpay as the payment gateway
- 0003. PostgreSQL records database with append-only ledgers
- 0004. Scale-to-zero with office hours, a wake gate and a cell agent
- 0006. Self-hosted GlitchTip for crash reports
- Architecture
- Change note: role-based access with a per-access audit log
- on
- gate.js
- 0005. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90
- Master plan
- docker
- Tax
- Future updates
- OWNER_SETUP_GUIDE.md
- 10-glitchtip.sh
- pnpm-workspace.yaml

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 122 edges
2. `utcnow()` - 58 edges
3. `Database` - 51 edges
4. `useAuth()` - 45 edges
5. `Settings` - 41 edges
6. `Settings` - 40 edges
7. `react` - 36 edges
8. `aware()` - 35 edges
9. `log_event()` - 34 edges
10. `lucide-react` - 31 edges

## Surprising Connections (you probably didn't know these)
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Decision` --references--> `migrate()`  [INFERRED]
  docs/adr/0003-postgres-records-database.md → control-plane/control/db.py
- `What we changed` --references--> `visible_clause()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (102 total, 14 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.07
Nodes (67): Article, ARTICLES, runs(), SITE_JS, FAQ, Feature, featureBySlug(), FEATURES (+59 more)

### Community 1 - "web.py"
Cohesion: 0.05
Nodes (22): new_totp_secret(), otpauth_uri(), build(), LazyCloud, Heartbeat, Register, main(), load() (+14 more)

### Community 2 - "portal.py"
Cohesion: 0.11
Nodes (52): adjust_credits(), audit(), audit_log(), _cell(), _csrf(), customer(), customers(), dashboard() (+44 more)

### Community 3 - "test_rag.py"
Cohesion: 0.06
Nodes (42): _int(), LlmGuard, Report, sanitize(), sub(), _shingles(), strip_injection(), _transport() (+34 more)

### Community 4 - "create_app"
Cohesion: 0.05
Nodes (54): now_iso(), issue_token(), password_problem(), create_app(), _active_admins(), approve(), audit_export(), can_upload() (+46 more)

### Community 5 - "test_proofs.py"
Cohesion: 0.05
Nodes (40): outcome_of(), _text(), font(), main(), save_scan_pdf(), scan_image(), text_pdf(), apply() (+32 more)

### Community 6 - "Settings"
Cohesion: 0.07
Nodes (27): _default_key_file(), _features(), load_settings(), Settings, write_master_secret(), client(), client(), test_setup_code_guards_a_public_fresh_install() (+19 more)

### Community 7 - "useAuth"
Cohesion: 0.10
Nodes (33): DeletionRequest, Role, SearchScope, App(), PAGES, useAuth(), Layout(), PageHeader() (+25 more)

### Community 8 - "Database"
Cohesion: 0.10
Nodes (26): authenticate(), can_open(), hash_password(), load_user(), LoginRefused, User, user_from_token(), Database (+18 more)

### Community 9 - "billing.py"
Cohesion: 0.11
Nodes (28): always_on_off(), always_on_order(), _apply(), BillingError, change_plan(), Checkout, confirm_payment(), credits_order() (+20 more)

### Community 10 - "Layout.tsx"
Cohesion: 0.08
Nodes (42): findAnchor(), focusGuideButton(), Place, place(), ScreenTip(), done(), Tour(), ArticleBody() (+34 more)

### Community 11 - "crypto.py"
Cohesion: 0.09
Nodes (17): AuditLog, build_xlsx(), decrypt_file(), encrypt_file(), generate_master_secret(), _hkdf(), KeyRing, shannon_entropy() (+9 more)

### Community 12 - "Documents.tsx"
Cohesion: 0.11
Nodes (32): api, KDocument, SearchResponse, ScanBadge(), TypeBadge(), CopyLinkButton(), DocumentViewer(), download() (+24 more)

### Community 13 - "utcnow"
Cohesion: 0.09
Nodes (23): check_code(), create_session(), csrf_ok(), csrf_token(), end_session(), issue_code(), RateLimit, read_session() (+15 more)

### Community 14 - "environment"
Cohesion: 0.04
Nodes (45): keygen, GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+37 more)

### Community 15 - "api.ts"
Cohesion: 0.07
Nodes (36): Account, AppConfig, asList(), AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DemoLogin (+28 more)

### Community 16 - "test"
Cohesion: 0.05
Nodes (41): run, CP_TEST_DATABASE_URL, POSTGRES_DB, POSTGRES_PASSWORD, name, runs-on, steps, timeout-minutes (+33 more)

### Community 17 - "test_agent.py"
Cohesion: 0.08
Nodes (11): Agent, create_app(), agent(), _client(), _licence(), test_active_licence_passes_writes_and_tracks_activity(), test_forged_or_foreign_licences_are_refused(), test_heartbeat_against_the_control_plane() (+3 more)

### Community 18 - "RagSearch"
Cohesion: 0.08
Nodes (7): _int(), _key(), LoadMeter, mask(), RagConfig, RagSearch, TTLCache

### Community 19 - "lifecycle.py"
Cohesion: 0.12
Nodes (18): add_months(), company(), emails(), fy(), log_event(), token(), unique_slug(), daily_summary() (+10 more)

### Community 20 - "fleet.py"
Cohesion: 0.11
Nodes (12): Cloud, ServerSpec, close_session(), Fleet, minutes_left(), _open(), open_session(), start() (+4 more)

### Community 21 - "Progress.tsx"
Cohesion: 0.10
Nodes (29): AuditVerify, Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, BrandCard(), Fact (+21 more)

### Community 22 - "vault.py"
Cohesion: 0.13
Nodes (18): _entry_hash(), by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt() (+10 more)

### Community 23 - "web/package.json"
Cohesion: 0.07
Nodes (33): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+25 more)

### Community 24 - "test_fleet.py"
Cohesion: 0.16
Nodes (26): grant(), verify(), token(), live_company(), mon(), set_period_end(), _asleep(), _state() (+18 more)

### Community 25 - "lucide-react"
Cohesion: 0.12
Nodes (17): ApiError, OtpPending, InstallApp(), InstallPrompt, ios(), standalone(), StackedLogo(), Wordmark() (+9 more)

### Community 26 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 27 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 28 - "kavach/main.py"
Cohesion: 0.11
Nodes (17): read_master_secret(), DeleteRequestBody, EmployeeBody, EmployeePatch, EmployeeUploadBody, LoginBody, NewUserBody, OtpBody (+9 more)

### Community 29 - "rag.py"
Cohesion: 0.11
Nodes (12): visible_clause(), list_documents(), search(), upload(), _doc_json(), chunks(), _snippet(), safe_snippet() (+4 more)

### Community 30 - "otp.py"
Cohesion: 0.16
Nodes (11): otp_resend(), email_for(), device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend() (+3 more)

### Community 31 - "test_accounts.py"
Cohesion: 0.20
Nodes (19): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_lockout_after_five_failures_and_admin_reset_unlocks(), test_non_admin_cannot_manage_people() (+11 more)

### Community 32 - "test_billing.py"
Cohesion: 0.26
Nodes (15): tax(), company_id(), pay(), row(), signup(), _hook(), test_forged_or_short_payments_do_not_count(), test_gst_split_by_place_of_supply() (+7 more)

### Community 33 - "steps"
Cohesion: 0.10
Nodes (19): GH_TOKEN, REF, jobs, push, name, on, push, workflow_dispatch (+11 more)

### Community 34 - "Audit.tsx"
Cohesion: 0.18
Nodes (16): AccessEntry, AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, ACTION_GROUP, ActionBadge(), OutcomeBadge() (+8 more)

### Community 35 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 36 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 37 - "hours.py"
Cohesion: 0.21
Nodes (9): can_change(), describe(), in_hours(), next_open(), _t(), validate(), _window(), test_change_lock() (+1 more)

### Community 38 - "gate.py"
Cohesion: 0.36
Nodes (8): _company(), gate_code(), gate_page(), gate_status(), _gate_user(), gate_verify(), status(), wake()

### Community 39 - "DocLink.tsx"
Cohesion: 0.24
Nodes (11): copy(), copyText(), DocLink(), State, docIdFromHash(), docLink(), navigate(), parseHash() (+3 more)

### Community 40 - "agent.py"
Cohesion: 0.17
Nodes (4): _b64d(), verify_licence(), beat(), register_and_beat()

### Community 41 - "caddy"
Cohesion: 0.13
Nodes (14): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, ports (+6 more)

### Community 42 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 43 - "README.md"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 44 - "ocr.py"
Cohesion: 0.29
Nodes (8): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available()

### Community 45 - "test_access_audit.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 46 - "CLAUDE.md"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 47 - "credits.py"
Cohesion: 0.31
Nodes (6): balance(), chargeable(), debit_session(), expire(), month_start(), used_this_month()

### Community 48 - "postgres"
Cohesion: 0.17
Nodes (12): POSTGRES_DB, POSTGRES_PASSWORD_FILE, POSTGRES_USER, interval, retries, test, environment, healthcheck (+4 more)

### Community 49 - "worker"
Cohesion: 0.17
Nodes (12): disable, worker, build, command, env_file, healthcheck, image, read_only (+4 more)

### Community 50 - "steps"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 51 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 52 - "test_console.py"
Cohesion: 0.38
Nodes (8): totp_at(), add_staff(), login(), test_lockout_after_five_failures(), test_roles_and_export(), test_staff_actions_need_csrf(), test_staff_needs_password_and_totp(), test_totp_code_cannot_be_reused()

### Community 53 - "glitchtip"
Cohesion: 0.18
Nodes (11): ENABLE_ADMIN, ENABLE_OPENAPI, ENABLE_USER_REGISTRATION, SERVER_ROLE, depends_on, env_file, environment, image (+3 more)

### Community 55 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 56 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 57 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 58 - "web"
Cohesion: 0.22
Nodes (9): web, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 59 - "x-control"
Cohesion: 0.22
Nodes (9): x-control, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 60 - "oracle-cloud-init.yaml"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 61 - "Kavach HTTP API (v1)"
Cohesion: 0.22
Nodes (8): Auth, Config, Documents, Employees, Feature-gated (404 when the flag is off), Kavach HTTP API (v1), People (`admin.manage`), Search

### Community 62 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 63 - "Security note"
Cohesion: 0.22
Nodes (8): Access control, Audit log, Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production, Where the keys are

### Community 65 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 66 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 67 - "crash.py"
Cohesion: 0.48
Nodes (4): clean(), init(), scrub(), _walk()

### Community 69 - "services"
Cohesion: 0.29
Nodes (6): services, volumes, caddy-config, caddy-data, glitchtip-uploads, pg-data

### Community 70 - "caddy"
Cohesion: 0.29
Nodes (7): depends_on, env_file, image, ports, restart, volumes, caddy

### Community 72 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 73 - "Harkeswanen control plane"
Cohesion: 0.33
Nodes (6): Harkeswanen control plane, How the pieces talk, Limits to know, Run it locally, Run the tests, Settings

### Community 74 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 75 - "Runbook: control plane (deploy, operate, recover)"
Cohesion: 0.33
Nodes (6): 1. One-time Oracle setup (Harkeswanen tenancy, Pay As You Go), 2. Deploy the control plane, 3. First real company (test mode end to end), 4. Everyday operations, 5. Backups and recovery, Runbook: control plane (deploy, operate, recover)

### Community 76 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes (optional, `email_otp`), Update

### Community 77 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 78 - "cloudinit.py"
Cohesion: 0.60
Nodes (3): app_env(), _env(), render()

### Community 79 - "postgres"
Cohesion: 0.40
Nodes (5): postgres, condition, depends_on, depends_on, depends_on

### Community 81 - "0001. Control plane is a separate package"
Cohesion: 0.40
Nodes (4): 0001. Control plane is a separate package, Consequences, Context, Decision

### Community 82 - "0002. Razorpay as the payment gateway"
Cohesion: 0.40
Nodes (4): 0002. Razorpay as the payment gateway, Consequences, Context, Decision

### Community 83 - "0003. PostgreSQL records database with append-only ledgers"
Cohesion: 0.40
Nodes (4): 0003. PostgreSQL records database with append-only ledgers, Consequences, Context, Decision

### Community 84 - "0004. Scale-to-zero with office hours, a wake gate and a cell agent"
Cohesion: 0.40
Nodes (4): 0004. Scale-to-zero with office hours, a wake gate and a cell agent, Consequences, Context, Decision

### Community 85 - "0006. Self-hosted GlitchTip for crash reports"
Cohesion: 0.40
Nodes (4): 0006. Self-hosted GlitchTip for crash reports, Consequences, Context, Decision

### Community 86 - "Architecture"
Cohesion: 0.40
Nodes (5): Architecture, Control plane (6 Dec 2026), Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 87 - "Change note: role-based access with a per-access audit log"
Cohesion: 0.40
Nodes (4): Change note: role-based access with a per-access audit log, Show it live (about 3 minutes), Tests that prove it, The change we were given

### Community 88 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 89 - "gate.js"
Cohesion: 1.00
Nodes (3): poll(), say(), wake()

### Community 90 - "0005. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90"
Cohesion: 0.50
Nodes (3): 0005. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90, Consequences, Decision

### Community 91 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 92 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

## Knowledge Gaps
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `migrate()` connect `web.py` to `0003. PostgreSQL records database with append-only ledgers`?**
  _High betweenness centrality (0.084) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `create_app()` (e.g. with `.record()` and `LoginRefused`) actually correct?**
  _`create_app()` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07106293285155074 - nodes in this community are weakly interconnected._
- **Why does `Decision` connect `0003. PostgreSQL records database with append-only ledgers` to `web.py`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 31 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 31 INFERRED edges - model-reasoned connections that need verification._
- **Should `web.py` be split into smaller, more focused modules?**
  _Cohesion score 0.04908160192713038 - nodes in this community are weakly interconnected._
- **Are the 23 inferred relationships involving `Settings` (e.g. with `always_on_order()` and `_apply()`) actually correct?**
  _`Settings` has 23 INFERRED edges - model-reasoned connections that need verification._