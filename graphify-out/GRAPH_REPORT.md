# Graph Report - kavach  (2026-12-05)

## Corpus Check
- 113 files · ~70,429 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1126 nodes · 2631 edges · 55 communities (53 shown, 2 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 163 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e24999c0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- vault.py
- pages.ts
- Settings
- Documents.tsx
- react
- useAuth
- guide.ts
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
- Proofs.tsx
- proofs.py
- Progress.tsx
- package.json
- compilerOptions
- Layout.tsx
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
- crypto_shred
- oracle-cloud-init.yaml
- Demo runbook (finale, 5 Dec 2026)
- Security note
- create_user
- audit
- seed.py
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
- _root_file
- pnpm-workspace.yaml

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 104 edges
2. `Database` - 48 edges
3. `useAuth()` - 43 edges
4. `react` - 34 edges
5. `Settings` - 32 edges
6. `store()` - 28 edges
7. `lucide-react` - 28 edges
8. `KeyRing` - 24 edges
9. `run_all()` - 24 edges
10. `User` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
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

## Communities (55 total, 2 thin omitted)

### Community 0 - "vault.py"
Cohesion: 0.06
Nodes (35): AuditLog, _entry_hash(), now_iso(), by_gemini(), by_ollama(), by_rules(), Classification, classify() (+27 more)

### Community 1 - "pages.ts"
Cohesion: 0.08
Nodes (64): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+56 more)

### Community 2 - "Settings"
Cohesion: 0.06
Nodes (36): _default_key_file(), _features(), load_settings(), Settings, read_master_secret(), write_master_secret(), client(), login() (+28 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.10
Nodes (36): api, asList(), Employee, KDocument, qs(), UploadResult, ACTION_GROUP, ScanBadge() (+28 more)

### Community 4 - "react"
Cohesion: 0.11
Nodes (30): AccessEntry, AUDIT_ACTIONS, AuditPage, AuditVerify, ActionBadge(), RoleBadge(), PageHeader(), SkeletonRows() (+22 more)

### Community 5 - "useAuth"
Cohesion: 0.11
Nodes (24): ApiError, App(), PAGES, OtpPending, useAuth(), InstallApp(), InstallPrompt, ios() (+16 more)

### Community 6 - "guide.ts"
Cohesion: 0.08
Nodes (35): Article, ARTICLES, runs(), findAnchor(), focusGuideButton(), Place, place(), done() (+27 more)

### Community 7 - "api.ts"
Cohesion: 0.06
Nodes (34): Account, AppConfig, AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest, DemoLogin (+26 more)

### Community 8 - "ocr.py"
Cohesion: 0.10
Nodes (17): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+9 more)

### Community 9 - "environment"
Cohesion: 0.05
Nodes (38): keygen, GEMINI_API_KEY, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, KAVACH_SEED_DEMO, KAVACH_SETUP_CODE, KAVACH_SMTP_FROM (+30 more)

### Community 10 - "test_proofs.py"
Cohesion: 0.12
Nodes (23): my_access(), docs(), env(), login(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes(), test_live_proofs_all_pass() (+15 more)

### Community 11 - "web/package.json"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+26 more)

### Community 12 - "Database"
Cohesion: 0.16
Nodes (16): Database, _all_passed(), compute(), _count(), _first(), health_for(), _longest_run(), milestones_for() (+8 more)

### Community 13 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 14 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 15 - "main.py"
Cohesion: 0.11
Nodes (14): DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody, OtpBody, OtpResendBody, PasswordBody (+6 more)

### Community 16 - "auth.py"
Cohesion: 0.13
Nodes (14): authenticate(), issue_token(), load_user(), LoginRefused, password_problem(), User, user_from_token(), change_password() (+6 more)

### Community 17 - "otp.py"
Cohesion: 0.16
Nodes (11): otp_resend(), email_for(), device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend() (+3 more)

### Community 18 - "create_app"
Cohesion: 0.11
Nodes (9): create_app(), audit_verify(), _company(), config(), create_type(), current_user(), list_types(), my_progress() (+1 more)

### Community 19 - "Proofs.tsx"
Cohesion: 0.20
Nodes (16): BrandCard(), Fact, useChainCheck(), useProtectionFacts(), HealthChecks(), HealthRing(), healthSentence(), MILESTONE_ICON (+8 more)

### Community 20 - "proofs.py"
Cohesion: 0.17
Nodes (7): can_open(), visible_clause(), summary(), safe_snippet(), search(), to_fts_query(), test_snippet_escapes_html()

### Community 21 - "Progress.tsx"
Cohesion: 0.21
Nodes (14): Milestone, Progress, PROGRESS_EVENT, ProgressTask, Celebration(), Ctx, ProgressCtx, ProgressProvider() (+6 more)

### Community 22 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 23 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 24 - "Layout.tsx"
Cohesion: 0.23
Nodes (13): ScreenTip(), GuideDrawer(), AccountMenu(), ANCHOR, GuideButton(), initials(), Layout(), phoneTabs() (+5 more)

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
Cohesion: 0.17
Nodes (11): download(), _serve(), view(), Auth, Config, Documents, Employees, Feature-gated (404 when the flag is off) (+3 more)

### Community 29 - "steps"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 30 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 31 - "shannon_entropy"
Cohesion: 0.24
Nodes (10): shannon_entropy(), delete_request(), list_documents(), retype(), search(), upload(), vault_proof(), visible_doc() (+2 more)

### Community 32 - "CLAUDE.md"
Cohesion: 0.29
Nodes (4): graphify (repo knowledge graph), Working on this repo, Chat log, Master prompt (owner's brief)

### Community 33 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 34 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 35 - "crypto_shred"
Cohesion: 0.22
Nodes (8): approve(), _decide(), lifespan(), purge_expired(), reject(), _retention_loop(), retention_purge(), crypto_shred()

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

### Community 41 - "seed.py"
Cohesion: 0.38
Nodes (3): hash_password(), seed_config(), seed_people()

### Community 42 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.29
Nodes (7): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Launch checklist: everything before Kavach goes to a paying company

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

## Knowledge Gaps
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `vault.py`, `Settings`, `crypto_shred`, `create_user`, `ocr.py`, `seed.py`, `test_proofs.py`, `Database`, `main.py`, `auth.py`, `feature`, `otp.py`, `proofs.py`, `_root_file`, `Kavach HTTP API (v1)`, `shannon_entropy`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `create_app()` (e.g. with `LoginRefused` and `User`) actually correct?**
  _`create_app()` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `vault.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05600722673893405 - nodes in this community are weakly interconnected._
- **Why does `main()` connect `ocr.py` to `vault.py`, `CLAUDE.md`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07625707625707626 - nodes in this community are weakly interconnected._
- **Why does `Working on this repo` connect `CLAUDE.md` to `ocr.py`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._