# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 131 files · ~90,559 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1453 nodes · 3451 edges · 77 communities (72 shown, 5 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 179 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e7c3f79b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- App.tsx
- Layout.tsx
- samples_gen.py
- react
- environment
- useAuth
- ocr.py
- authenticate
- test_proofs.py
- web/package.json
- Proofs.tsx
- Kavach pricing research (4 Dec 2026)
- Audit.tsx
- Database
- test_commercial.py
- create_app
- Settings
- main.py
- Settings
- Proofs.tsx
- KeyRing
- test_units.py
- _company
- package.json
- useAuth
- test_commercial.py
- caddy
- audit_export.py
- proofs.py
- kavach
- updates
- README.md
- People
- write_master_secret
- test_access_audit.py
- CLAUDE.md
- Kavach HTTP API (v1)
- test_accounts.py
- steps
- services
- auth.py
- keygen
- scripts
- llm_guard.py
- test_progress.py
- test_employee_upload.py
- ocr.py
- redis
- How it works, in diagrams
- tasks
- How it works, in diagrams
- _company
- load_demo.py
- load_demo.py
- oracle-cloud-init.yaml
- Demo runbook (finale, 5 Dec 2026)
- kavach
- Launch checklist: everything before Kavach goes to a paying company
- Launch checklist: everything before Kavach goes to a paying company
- .tx
- api
- services
- api
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- on
- keygen
- dep
- on
- Master plan
- RateLimiter
- pnpm-workspace.yaml
- _settings

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 143 edges
2. `Database` - 51 edges
3. `useAuth()` - 47 edges
4. `Settings` - 42 edges
5. `react` - 37 edges
6. `lucide-react` - 32 edges
7. `store()` - 28 edges
8. `write_master_secret()` - 27 edges
9. `environment` - 26 edges
10. `useToast()` - 26 edges

## Surprising Connections (you probably didn't know these)
- `Feature-gated (404 when the flag is off)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Documents` --references--> `view()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py
- `Audit (admin)` --references--> `proofs_run()`  [INFERRED]
  docs/API.md → apps/api/kavach/main.py

## Import Cycles
- None detected.

## Communities (77 total, 5 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.08
Nodes (64): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+56 more)

### Community 1 - "App.tsx"
Cohesion: 0.09
Nodes (31): Account, api, ApiError, Employee, onApiError(), PAGES, AuthProvider(), Ctx (+23 more)

### Community 2 - "Layout.tsx"
Cohesion: 0.08
Nodes (40): Milestone, Progress, PROGRESS_EVENT, ProgressTask, findAnchor(), focusGuideButton(), Place, place() (+32 more)

### Community 3 - "samples_gen.py"
Cohesion: 0.15
Nodes (10): font(), save_scan_pdf(), text_pdf(), apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf() (+2 more)

### Community 4 - "react"
Cohesion: 0.11
Nodes (33): KDocument, ACTION_GROUP, ScanBadge(), TypeBadge(), CopyLinkButton(), copy(), copyText(), DocumentViewer() (+25 more)

### Community 5 - "environment"
Cohesion: 0.08
Nodes (26): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+18 more)

### Community 6 - "useAuth"
Cohesion: 0.06
Nodes (48): _int(), LlmGuard, Report, sanitize(), sub(), _shingles(), strip_injection(), _transport() (+40 more)

### Community 7 - "ocr.py"
Cohesion: 0.07
Nodes (22): create_app(), _active_admins(), approve(), audit_verify(), create_type(), current_user(), dashboard(), _decide() (+14 more)

### Community 8 - "authenticate"
Cohesion: 0.15
Nodes (12): authenticate(), hash_password(), LoginRefused, password_problem(), change_password(), create_user(), load_user_or_401(), login() (+4 more)

### Community 9 - "test_proofs.py"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+26 more)

### Community 10 - "web/package.json"
Cohesion: 0.15
Nodes (20): docs(), login(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_live_proofs_all_pass(), test_new_role_and_type_without_code(), test_ocr_search_finds_phrase_in_each_scan(), test_retention_purge() (+12 more)

### Community 11 - "Proofs.tsx"
Cohesion: 0.06
Nodes (36): AppConfig, asList(), AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest, DemoLogin (+28 more)

### Community 12 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.17
Nodes (15): Database, _all_passed(), compute(), _count(), _first(), health_for(), milestones_for(), _nth() (+7 more)

### Community 13 - "Audit.tsx"
Cohesion: 0.11
Nodes (24): AccessEntry, AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, ActionBadge(), OutcomeBadge(), RoleBadge() (+16 more)

### Community 14 - "Database"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 15 - "test_commercial.py"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 16 - "create_app"
Cohesion: 0.12
Nodes (17): DeleteRequestBody, EmployeeBody, EmployeePatch, EmployeeUploadBody, LoginBody, NewUserBody, OtpBody, OtpResendBody (+9 more)

### Community 17 - "Settings"
Cohesion: 0.14
Nodes (3): _snippet(), safe_snippet(), test_snippet_escapes_html()

### Community 18 - "main.py"
Cohesion: 0.19
Nodes (9): device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend(), send(), start() (+1 more)

### Community 19 - "Settings"
Cohesion: 0.14
Nodes (10): now_iso(), _default_key_file(), Settings, encrypt_file(), sniff_mime(), crypto_shred(), _safe_name(), store() (+2 more)

### Community 20 - "Proofs.tsx"
Cohesion: 0.18
Nodes (17): AuditVerify, BrandCard(), Fact, useChainCheck(), useProtectionFacts(), HealthChecks(), HealthRing(), healthSentence() (+9 more)

### Community 21 - "KeyRing"
Cohesion: 0.16
Nodes (7): AuditLog, _hkdf(), KeyRing, WrappedKey, main(), load_samples(), open_plaintext()

### Community 22 - "test_units.py"
Cohesion: 0.24
Nodes (9): decrypt_file(), generate_master_secret(), mask_ids(), to_fts_query(), test_fts_query_is_safe(), test_mask_ids(), test_other_master_cannot_unwrap(), test_rules_pick_best_and_tie_defers() (+1 more)

### Community 23 - "_company"
Cohesion: 0.16
Nodes (15): can_upload(), _company(), config(), employee_upload_on(), otp_resend(), email_for(), recovery_key(), recovery_key_confirm() (+7 more)

### Community 24 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 25 - "useAuth"
Cohesion: 0.09
Nodes (33): App(), Article, ARTICLES, runs(), useAuth(), ScreenTip(), ArticleBody(), GuideDrawer() (+25 more)

### Community 26 - "test_commercial.py"
Cohesion: 0.20
Nodes (18): load_settings(), _admin(), _docx(), _png(), _settings(), test_admin_can_send_a_test_email(), test_email_codes_turn_on_when_mail_is_configured(), test_every_type_is_watermarked_on_view_and_download_even_with_the_flag_off() (+10 more)

### Community 27 - "caddy"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 28 - "audit_export.py"
Cohesion: 0.22
Nodes (3): build_xlsx(), outcome_of(), _text()

### Community 29 - "proofs.py"
Cohesion: 0.18
Nodes (8): _entry_hash(), shannon_entropy(), proofs_run(), _result(), run_all(), summary(), scan_image(), doc_types()

### Community 30 - "kavach"
Cohesion: 0.14
Nodes (10): read_master_secret(), write_master_secret(), client(), test_setup_code_guards_a_public_fresh_install(), client(), test_a_different_master_key_cannot_start_an_existing_vault(), client(), _client() (+2 more)

### Community 31 - "updates"
Cohesion: 0.54
Nodes (6): export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 32 - "README.md"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 33 - "People"
Cohesion: 0.17
Nodes (8): _features(), client(), outbox(), _settings(), test_account_without_email_is_refused_and_logged(), test_all_features_leaves_email_otp_out_unless_named(), test_email_otp_without_smtp_refuses_to_start(), test_flag_off_keeps_the_plain_password_sign_in()

### Community 34 - "write_master_secret"
Cohesion: 0.06
Nodes (10): chunks(), _float(), GeminiQueryEmbedder, _int(), _key(), LoadMeter, mask(), RagConfig (+2 more)

### Community 35 - "test_access_audit.py"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 36 - "CLAUDE.md"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 37 - "Kavach HTTP API (v1)"
Cohesion: 0.09
Nodes (24): audit_export(), delete_request(), download(), list_documents(), retype(), _serve(), vault_proof(), view() (+16 more)

### Community 38 - "test_accounts.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 39 - "steps"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 40 - "services"
Cohesion: 0.48
Nodes (6): People(), addEmployee(), addUser(), run(), setEmail(), transfer()

### Community 41 - "auth.py"
Cohesion: 0.17
Nodes (9): can_open(), issue_token(), load_user(), User, user_from_token(), visible_clause(), otp_verify(), search() (+1 more)

### Community 42 - "keygen"
Cohesion: 0.27
Nodes (11): client(), login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_lockout_after_five_failures_and_admin_reset_unlocks() (+3 more)

### Community 43 - "scripts"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 44 - "llm_guard.py"
Cohesion: 0.25
Nodes (9): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), redact() (+1 more)

### Community 45 - "test_progress.py"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 46 - "test_employee_upload.py"
Cohesion: 0.51
Nodes (9): last(), login(), switch(), test_employee_cannot_upload_into_someone_elses_record(), test_employee_uploads_to_own_record_marked_self_submitted(), test_off_by_default_and_refused_with_audit(), test_only_admin_can_flip_the_switch_and_it_is_audited(), test_switching_off_blocks_again_and_hr_is_unchanged() (+1 more)

### Community 47 - "ocr.py"
Cohesion: 0.29
Nodes (8): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available()

### Community 48 - "redis"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 49 - "How it works, in diagrams"
Cohesion: 0.29
Nodes (8): _longest_run(), client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 50 - "tasks"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 51 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 52 - "_company"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 54 - "load_demo.py"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 55 - "oracle-cloud-init.yaml"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 56 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 57 - "kavach"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 59 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 60 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 61 - ".tx"
Cohesion: 0.22
Nodes (4): _bind_master_key(), master_key_id(), seed_config(), seed_people()

### Community 62 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 63 - "services"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 64 - "api"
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

### Community 68 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 69 - "keygen"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 70 - "dep"
Cohesion: 0.25
Nodes (6): client_ip(), feature(), guardrails(), ip_limit(), dep(), require()

### Community 71 - "on"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 73 - "Master plan"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

### Community 76 - "_settings"
Cohesion: 0.50
Nodes (3): env(), _settings(), test_flags_off_hide_finale_routes()

## Knowledge Gaps
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `ocr.py` to `useAuth`, `authenticate`, `web/package.json`, `Kavach pricing research (4 Dec 2026)`, `create_app`, `main.py`, `Settings`, `KeyRing`, `_company`, `test_commercial.py`, `audit_export.py`, `proofs.py`, `kavach`, `updates`, `People`, `write_master_secret`, `Kavach HTTP API (v1)`, `test_accounts.py`, `auth.py`, `keygen`, `llm_guard.py`, `test_employee_upload.py`, `ocr.py`, `How it works, in diagrams`, `.tx`, `dep`, `RateLimiter`, `_settings`?**
  _High betweenness centrality (0.088) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `create_app()` (e.g. with `.record()` and `Settings`) actually correct?**
  _`create_app()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07625707625707626 - nodes in this community are weakly interconnected._
- **Why does `Database` connect `Kavach pricing research (4 Dec 2026)` to `write_master_secret`, `ocr.py`, `authenticate`, `auth.py`, `create_app`, `Settings`, `main.py`, `.tx`, `Settings`, `KeyRing`, `proofs.py`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `App.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.08892921960072596 - nodes in this community are weakly interconnected._
- **Why does `RagSearch` connect `write_master_secret` to `create_app`, `Settings`, `useAuth`, `ocr.py`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._