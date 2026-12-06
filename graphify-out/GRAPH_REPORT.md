# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 132 files · ~86,564 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1386 nodes · 3299 edges · 76 communities (66 shown, 10 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 183 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `47dc0847`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- useAuth
- Progress.tsx
- test_audit_export.py
- Documents.tsx
- environment
- test_rag.py
- create_app
- User
- web/package.json
- test_proofs.py
- api.ts
- Database
- useToast
- Progress.tsx
- Kavach pricing research (4 Dec 2026)
- main.py
- rag.py
- otp.py
- Settings
- Proofs.tsx
- KeyRing
- test_units.py
- Layout.tsx
- package.json
- test_recovery_kit.py
- Audit.tsx
- compilerOptions
- proofs.py
- visible_doc
- write_master_secret
- LlmGuard
- caddy
- test_email_otp.py
- RagSearch
- updates
- README.md
- now_iso
- test_access_audit.py
- CLAUDE.md
- classify.py
- .__init__
- test_accounts.py
- steps
- crypto.py
- scripts
- test_employee_upload.py
- router.ts
- .tx
- test_progress.py
- ci.yml
- How it works, in diagrams
- tasks
- load_demo.py
- oracle-cloud-init.yaml
- Demo runbook (finale, 5 Dec 2026)
- Security note
- create_user
- GeminiQueryEmbedder
- Launch checklist: everything before Kavach goes to a paying company
- audit
- .search
- api
- LoadMeter
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- Architecture
- on
- strip_injection
- feature
- Master plan
- docker
- .__init__
- pnpm-workspace.yaml

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 129 edges
2. `Database` - 51 edges
3. `useAuth()` - 47 edges
4. `Settings` - 42 edges
5. `react` - 37 edges
6. `lucide-react` - 32 edges
7. `User` - 28 edges
8. `store()` - 28 edges
9. `write_master_secret()` - 26 edges
10. `useToast()` - 26 edges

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

## Communities (76 total, 10 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.08
Nodes (64): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+56 more)

### Community 1 - "useAuth"
Cohesion: 0.08
Nodes (38): api, ApiError, AppConfig, onApiError(), SignIn, tokenStore, User, App() (+30 more)

### Community 2 - "Progress.tsx"
Cohesion: 0.07
Nodes (49): Milestone, Progress, PROGRESS_EVENT, ProgressTask, Article, ARTICLES, runs(), findAnchor() (+41 more)

### Community 3 - "test_audit_export.py"
Cohesion: 0.07
Nodes (26): build_xlsx(), outcome_of(), _text(), health(), _docx(), extract(), Extracted, ocr_image_bytes() (+18 more)

### Community 4 - "Documents.tsx"
Cohesion: 0.11
Nodes (31): KDocument, ACTION_GROUP, ScanBadge(), TypeBadge(), DocumentViewer(), kindOf(), Preview, Modal() (+23 more)

### Community 5 - "environment"
Cohesion: 0.04
Nodes (45): keygen, GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+37 more)

### Community 6 - "test_rag.py"
Cohesion: 0.11
Nodes (30): aadhaar(), verhoeff_ok(), _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed() (+22 more)

### Community 7 - "create_app"
Cohesion: 0.07
Nodes (24): create_app(), approve(), audit_verify(), can_upload(), _company(), config(), create_type(), current_user() (+16 more)

### Community 8 - "User"
Cohesion: 0.10
Nodes (20): authenticate(), can_open(), issue_token(), load_user(), LoginRefused, password_problem(), User, user_from_token() (+12 more)

### Community 9 - "web/package.json"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+26 more)

### Community 10 - "test_proofs.py"
Cohesion: 0.13
Nodes (23): docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes(), test_live_proofs_all_pass() (+15 more)

### Community 11 - "api.ts"
Cohesion: 0.07
Nodes (30): asList(), AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest, DemoLogin, DocTypeDef (+22 more)

### Community 12 - "Database"
Cohesion: 0.15
Nodes (16): Database, _all_passed(), compute(), _count(), _first(), health_for(), _longest_run(), milestones_for() (+8 more)

### Community 13 - "useToast"
Cohesion: 0.12
Nodes (21): Account, Employee, PageHeader(), SkeletonRows(), useDelayed(), Ctx, Kind, ToastApi (+13 more)

### Community 14 - "Progress.tsx"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 15 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 16 - "main.py"
Cohesion: 0.12
Nodes (17): DeleteRequestBody, EmployeeBody, EmployeePatch, EmployeeUploadBody, KitConfirmBody, LoginBody, NewUserBody, OtpBody (+9 more)

### Community 18 - "otp.py"
Cohesion: 0.18
Nodes (9): device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend(), send(), start() (+1 more)

### Community 19 - "Settings"
Cohesion: 0.17
Nodes (8): _default_key_file(), load_settings(), Settings, sniff_mime(), _safe_name(), store(), Stored, VaultError

### Community 20 - "Proofs.tsx"
Cohesion: 0.19
Nodes (16): ProofRun, BrandCard(), Fact, useChainCheck(), useProtectionFacts(), HealthChecks(), HealthRing(), healthSentence() (+8 more)

### Community 21 - "KeyRing"
Cohesion: 0.18
Nodes (6): _hkdf(), KeyRing, WrappedKey, _result(), run_all(), open_plaintext()

### Community 22 - "test_units.py"
Cohesion: 0.15
Nodes (12): decrypt_file(), encrypt_file(), generate_master_secret(), sanitize(), sub(), mask_ids(), to_fts_query(), test_fts_query_is_safe() (+4 more)

### Community 23 - "Layout.tsx"
Cohesion: 0.20
Nodes (14): AccessEntry, ActionBadge(), RoleBadge(), AccountMenu(), ANCHOR, GuideButton(), initials(), phoneTabs() (+6 more)

### Community 24 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 25 - "test_recovery_kit.py"
Cohesion: 0.13
Nodes (8): read_master_secret(), _kit_owner(), recovery_kit(), recovery_kit_confirm(), recovery_kit_body(), env(), test_offer_expires(), test_owner_gets_kit_then_it_is_gone_after_confirm()

### Community 26 - "Audit.tsx"
Cohesion: 0.17
Nodes (15): AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, AuditVerify, OutcomeBadge(), download(), downloadDocument() (+7 more)

### Community 27 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 28 - "proofs.py"
Cohesion: 0.21
Nodes (5): AuditLog, _entry_hash(), summary(), load_samples(), doc_types()

### Community 29 - "visible_doc"
Cohesion: 0.14
Nodes (15): download(), list_documents(), retype(), _serve(), upload(), vault_proof(), view(), visible_doc() (+7 more)

### Community 30 - "write_master_secret"
Cohesion: 0.16
Nodes (9): write_master_secret(), client(), client(), test_setup_code_guards_a_public_fresh_install(), client(), client(), _client(), test_off_by_default_dashboard_at_root() (+1 more)

### Community 31 - "LlmGuard"
Cohesion: 0.29
Nodes (6): LlmGuard, Report, _shingles(), _transport(), _guard(), test_out_of_scope_chunks_dropped_and_context_capped()

### Community 32 - "caddy"
Cohesion: 0.13
Nodes (14): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, ports (+6 more)

### Community 33 - "test_email_otp.py"
Cohesion: 0.21
Nodes (8): _features(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 34 - "RagSearch"
Cohesion: 0.24
Nodes (3): chunks(), _key(), RagSearch

### Community 35 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 36 - "README.md"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 37 - "now_iso"
Cohesion: 0.19
Nodes (12): now_iso(), audit_export(), delete_request(), proofs_run(), Audit (admin), Auth, Config, Employees (+4 more)

### Community 38 - "test_access_audit.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 39 - "CLAUDE.md"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 40 - "classify.py"
Cohesion: 0.41
Nodes (9): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), redact() (+1 more)

### Community 41 - ".__init__"
Cohesion: 0.21
Nodes (3): _int(), RagConfig, TTLCache

### Community 42 - "test_accounts.py"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_lockout_after_five_failures_and_admin_reset_unlocks(), test_non_admin_cannot_manage_people() (+2 more)

### Community 43 - "steps"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 45 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 46 - "test_employee_upload.py"
Cohesion: 0.51
Nodes (9): last(), login(), switch(), test_employee_cannot_upload_into_someone_elses_record(), test_employee_uploads_to_own_record_marked_self_submitted(), test_off_by_default_and_refused_with_audit(), test_only_admin_can_flip_the_switch_and_it_is_audited(), test_switching_off_blocks_again_and_hr_is_unchanged() (+1 more)

### Community 47 - "router.ts"
Cohesion: 0.33
Nodes (8): CopyLinkButton(), copy(), copyText(), docIdFromHash(), docLink(), parseHash(), ROUTES, useRoute()

### Community 48 - ".tx"
Cohesion: 0.24
Nodes (4): hash_password(), seed_config(), seed_people(), crypto_shred()

### Community 49 - "test_progress.py"
Cohesion: 0.31
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 50 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 51 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 52 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 54 - "oracle-cloud-init.yaml"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 55 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 56 - "Security note"
Cohesion: 0.22
Nodes (8): Access control, Audit log, Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production, Where the keys are

### Community 57 - "create_user"
Cohesion: 0.32
Nodes (8): _active_admins(), create_user(), _employee_exists(), list_users(), reset_password(), _role_exists(), update_user(), _user_json()

### Community 59 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 60 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 62 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 64 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 65 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes (optional, `email_otp`), Update

### Community 66 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 67 - "Architecture"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 68 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 70 - "feature"
Cohesion: 0.50
Nodes (3): feature(), require(), dep()

### Community 71 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 73 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

## Knowledge Gaps
- **10 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_audit_export.py`, `test_rag.py`, `User`, `test_proofs.py`, `Database`, `main.py`, `rag.py`, `Settings`, `KeyRing`, `test_recovery_kit.py`, `proofs.py`, `visible_doc`, `write_master_secret`, `test_email_otp.py`, `RagSearch`, `now_iso`, `test_access_audit.py`, `test_accounts.py`, `crypto.py`, `test_employee_upload.py`, `.tx`, `test_progress.py`, `create_user`, `feature`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `create_app()` (e.g. with `.record()` and `LoginRefused`) actually correct?**
  _`create_app()` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07625707625707626 - nodes in this community are weakly interconnected._
- **Why does `RagSearch` connect `RagSearch` to `create_app`, `User`, `.__init__`, `Database`, `main.py`, `rag.py`, `GeminiQueryEmbedder`, `.search`, `LlmGuard`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **Are the 31 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 31 INFERRED edges - model-reasoned connections that need verification._
- **Should `useAuth` be split into smaller, more focused modules?**
  _Cohesion score 0.07548076923076923 - nodes in this community are weakly interconnected._
- **Are the 10 inferred relationships involving `Settings` (e.g. with `create_app()` and `_mail_code()`) actually correct?**
  _`Settings` has 10 INFERRED edges - model-reasoned connections that need verification._