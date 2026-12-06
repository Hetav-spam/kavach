# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 127 files · ~85,432 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 6, .example 1, .ini 1)

## Summary
- 1373 nodes · 3271 edges · 79 communities (71 shown, 8 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 189 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4fdb2c74`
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
- ocr.py
- api.ts
- test_proofs.py
- web/package.json
- Progress.tsx
- Kavach pricing research (4 Dec 2026)
- analyze
- Database
- User
- create_app
- Settings
- main.py
- rag.py
- otp.py
- audit.py
- crypto.py
- Audit.tsx
- package.json
- compilerOptions
- RagSearch
- caddy
- vault.py
- classify.py
- LlmGuard
- updates
- README.md
- llm_guard.py
- write_master_secret
- test_access_audit.py
- CLAUDE.md
- proofs.py
- test_accounts.py
- steps
- Kavach HTTP API (v1)
- visible_doc
- .__init__
- scripts
- test_employee_upload.py
- test_progress.py
- test_audit_export.py
- router.ts
- ci.yml
- How it works, in diagrams
- tasks
- test_units.py
- doc_types
- .search
- load_demo.py
- oracle-cloud-init.yaml
- Demo runbook (finale, 5 Dec 2026)
- Security note
- create_user
- GeminiQueryEmbedder
- Launch checklist: everything before Kavach goes to a paying company
- audit
- .tx
- TTLCache
- api
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- with
- sanitize
- Architecture
- Change note: role-based access with a per-access audit log
- on
- feature
- Master plan
- docker
- .__init__
- read_master_secret
- _root_file
- pnpm-workspace.yaml

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 122 edges
2. `Database` - 51 edges
3. `useAuth()` - 45 edges
4. `Settings` - 40 edges
5. `react` - 36 edges
6. `lucide-react` - 31 edges
7. `User` - 29 edges
8. `store()` - 28 edges
9. `useToast()` - 26 edges
10. `_client()` - 25 edges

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

## Communities (79 total, 8 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.08
Nodes (64): SITE_JS, FAQ, Feature, featureBySlug(), FEATURES, PRICING, rupees(), SITE (+56 more)

### Community 1 - "test_rag.py"
Cohesion: 0.10
Nodes (36): aadhaar(), verhoeff_ok(), _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed() (+28 more)

### Community 2 - "Layout.tsx"
Cohesion: 0.08
Nodes (45): Article, ARTICLES, runs(), findAnchor(), focusGuideButton(), Place, place(), ScreenTip() (+37 more)

### Community 3 - "Documents.tsx"
Cohesion: 0.10
Nodes (34): KDocument, ACTION_GROUP, ScanBadge(), TypeBadge(), CopyLinkButton(), copy(), copyText(), DocumentViewer() (+26 more)

### Community 4 - "react"
Cohesion: 0.08
Nodes (33): api, ApiError, AppConfig, AuditVerify, onApiError(), SignIn, User, AuthProvider() (+25 more)

### Community 5 - "environment"
Cohesion: 0.04
Nodes (45): keygen, GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+37 more)

### Community 6 - "useAuth"
Cohesion: 0.10
Nodes (24): App(), PAGES, useAuth(), Layout(), PageHeader(), useNav(), ShieldIcon(), StackedLogo() (+16 more)

### Community 7 - "ocr.py"
Cohesion: 0.10
Nodes (17): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+9 more)

### Community 8 - "api.ts"
Cohesion: 0.06
Nodes (32): Account, asList(), AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS(), DeletionRequest, DemoLogin (+24 more)

### Community 9 - "test_proofs.py"
Cohesion: 0.12
Nodes (24): my_access(), docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes() (+16 more)

### Community 10 - "web/package.json"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+26 more)

### Community 11 - "Progress.tsx"
Cohesion: 0.12
Nodes (26): Milestone, Progress, PROGRESS_EVENT, ProgressTask, ProofRun, Celebration(), Ctx, ProgressCtx (+18 more)

### Community 12 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 13 - "analyze"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 14 - "Database"
Cohesion: 0.18
Nodes (16): Database, _all_passed(), compute(), _count(), _first(), health_for(), _longest_run(), milestones_for() (+8 more)

### Community 15 - "User"
Cohesion: 0.12
Nodes (14): authenticate(), issue_token(), load_user(), LoginRefused, password_problem(), User, user_from_token(), change_password() (+6 more)

### Community 16 - "create_app"
Cohesion: 0.09
Nodes (12): create_app(), approve(), audit_verify(), current_user(), _decide(), lifespan(), my_progress(), purge_expired() (+4 more)

### Community 17 - "Settings"
Cohesion: 0.13
Nodes (12): _default_key_file(), _features(), load_settings(), Settings, crypto_shred(), client(), outbox(), _settings() (+4 more)

### Community 18 - "main.py"
Cohesion: 0.13
Nodes (16): DeleteRequestBody, EmployeeBody, EmployeePatch, EmployeeUploadBody, LoginBody, NewUserBody, OtpBody, OtpResendBody (+8 more)

### Community 19 - "rag.py"
Cohesion: 0.13
Nodes (6): visible_clause(), search(), _snippet(), safe_snippet(), search(), to_fts_query()

### Community 20 - "otp.py"
Cohesion: 0.16
Nodes (11): otp_resend(), email_for(), device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend() (+3 more)

### Community 21 - "audit.py"
Cohesion: 0.13
Nodes (6): AuditLog, _entry_hash(), build_xlsx(), outcome_of(), _text(), load_samples()

### Community 22 - "crypto.py"
Cohesion: 0.16
Nodes (6): decrypt_file(), _hkdf(), KeyRing, WrappedKey, open_plaintext(), test_wrap_roundtrip_and_binding()

### Community 23 - "Audit.tsx"
Cohesion: 0.19
Nodes (16): AccessEntry, AUDIT_ACTIONS, auditOutcome(), AuditPage, ActionBadge(), OutcomeBadge(), RoleBadge(), saveBlob() (+8 more)

### Community 24 - "package.json"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 25 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 26 - "RagSearch"
Cohesion: 0.21
Nodes (3): chunks(), _key(), RagSearch

### Community 27 - "caddy"
Cohesion: 0.13
Nodes (14): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, ports (+6 more)

### Community 28 - "vault.py"
Cohesion: 0.23
Nodes (7): now_iso(), encrypt_file(), sniff_mime(), _safe_name(), store(), Stored, VaultError

### Community 29 - "classify.py"
Cohesion: 0.33
Nodes (10): by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt(), redact() (+2 more)

### Community 30 - "LlmGuard"
Cohesion: 0.32
Nodes (5): LlmGuard, Report, _transport(), _guard(), test_out_of_scope_chunks_dropped_and_context_capped()

### Community 31 - "updates"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 32 - "README.md"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 33 - "llm_guard.py"
Cohesion: 0.15
Nodes (3): _shingles(), strip_injection(), test_injection_text_in_documents_is_cut()

### Community 34 - "write_master_secret"
Cohesion: 0.19
Nodes (8): write_master_secret(), client(), client(), test_setup_code_guards_a_public_fresh_install(), client(), _client(), test_off_by_default_dashboard_at_root(), test_site_at_root_dashboard_at_app()

### Community 35 - "test_access_audit.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 36 - "CLAUDE.md"
Cohesion: 0.21
Nodes (7): graphify (repo knowledge graph), Working on this repo, Chat log, Build, Finale checklist, Owner (manual), Master prompt (owner's brief)

### Community 37 - "proofs.py"
Cohesion: 0.23
Nodes (4): can_open(), shannon_entropy(), _result(), run_all()

### Community 38 - "test_accounts.py"
Cohesion: 0.35
Nodes (10): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_lockout_after_five_failures_and_admin_reset_unlocks(), test_non_admin_cannot_manage_people() (+2 more)

### Community 39 - "steps"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 40 - "Kavach HTTP API (v1)"
Cohesion: 0.20
Nodes (10): delete_request(), proofs_run(), Audit (admin), Auth, Config, Employees, Feature-gated (404 when the flag is off), Kavach HTTP API (v1) (+2 more)

### Community 41 - "visible_doc"
Cohesion: 0.22
Nodes (11): download(), list_documents(), retype(), _serve(), upload(), vault_proof(), view(), visible_doc() (+3 more)

### Community 42 - ".__init__"
Cohesion: 0.20
Nodes (4): _float(), _int(), LoadMeter, RagConfig

### Community 43 - "scripts"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 44 - "test_employee_upload.py"
Cohesion: 0.51
Nodes (9): last(), login(), switch(), test_employee_cannot_upload_into_someone_elses_record(), test_employee_uploads_to_own_record_marked_self_submitted(), test_off_by_default_and_refused_with_audit(), test_only_admin_can_flip_the_switch_and_it_is_audited(), test_switching_off_blocks_again_and_hr_is_unchanged() (+1 more)

### Community 45 - "test_progress.py"
Cohesion: 0.27
Nodes (7): client(), _client(), _setup(), test_admin_checklist_ticks_from_the_server(), test_employee_gets_their_own_tasks_and_no_health(), test_longest_run(), test_off_by_default()

### Community 46 - "test_audit_export.py"
Cohesion: 0.38
Nodes (7): client(), export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 47 - "router.ts"
Cohesion: 0.33
Nodes (8): AuditOutcome, DocLink(), docIdFromHash(), docLink(), navigate(), parseHash(), ROUTES, useRoute()

### Community 48 - "ci.yml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 49 - "How it works, in diagrams"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 50 - "tasks"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 51 - "test_units.py"
Cohesion: 0.28
Nodes (7): generate_master_secret(), mask_ids(), test_fts_query_is_safe(), test_mask_ids(), test_other_master_cannot_unwrap(), test_rules_pick_best_and_tie_defers(), test_snippet_escapes_html()

### Community 52 - "doc_types"
Cohesion: 0.22
Nodes (9): audit_export(), can_upload(), _company(), config(), create_type(), employee_upload_on(), list_types(), set_employee_upload() (+1 more)

### Community 55 - "oracle-cloud-init.yaml"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 56 - "Demo runbook (finale, 5 Dec 2026)"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 57 - "Security note"
Cohesion: 0.22
Nodes (8): Access control, Audit log, Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production, Where the keys are

### Community 58 - "create_user"
Cohesion: 0.32
Nodes (8): _active_admins(), create_user(), _employee_exists(), list_users(), reset_password(), _role_exists(), update_user(), _user_json()

### Community 60 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 61 - "audit"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 62 - ".tx"
Cohesion: 0.38
Nodes (3): hash_password(), seed_config(), seed_people()

### Community 64 - "api"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 65 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 66 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes (optional, `email_otp`), Update

### Community 67 - "with"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 68 - "sanitize"
Cohesion: 0.40
Nodes (3): sanitize(), sub(), test_pii_is_masked_and_masking_is_stable()

### Community 69 - "Architecture"
Cohesion: 0.40
Nodes (4): Architecture, Data model (SQLite), Module map (apps/api/kavach), Why these choices

### Community 70 - "Change note: role-based access with a per-access audit log"
Cohesion: 0.40
Nodes (4): Change note: role-based access with a per-access audit log, Show it live (about 3 minutes), Tests that prove it, The change we were given

### Community 71 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 72 - "feature"
Cohesion: 0.50
Nodes (3): feature(), require(), dep()

### Community 73 - "Master plan"
Cohesion: 0.50
Nodes (4): Decisions, Master plan, Status board, Timeline

### Community 74 - "docker"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, docker

## Knowledge Gaps
- **8 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `test_rag.py`, `ocr.py`, `test_proofs.py`, `Database`, `User`, `Settings`, `main.py`, `rag.py`, `otp.py`, `audit.py`, `crypto.py`, `RagSearch`, `vault.py`, `llm_guard.py`, `write_master_secret`, `test_access_audit.py`, `proofs.py`, `test_accounts.py`, `Kavach HTTP API (v1)`, `visible_doc`, `test_employee_upload.py`, `test_progress.py`, `test_audit_export.py`, `doc_types`, `create_user`, `.tx`, `feature`, `read_master_secret`, `_root_file`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `create_app()` (e.g. with `.record()` and `LoginRefused`) actually correct?**
  _`create_app()` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `pages.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07625707625707626 - nodes in this community are weakly interconnected._
- **Why does `RagSearch` connect `RagSearch` to `test_rag.py`, `.__init__`, `Database`, `User`, `create_app`, `main.py`, `rag.py`, `.search`, `GeminiQueryEmbedder`, `LlmGuard`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Are the 31 inferred relationships involving `Database` (e.g. with `AuditLog` and `authenticate()`) actually correct?**
  _`Database` has 31 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_rag.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09506531204644413 - nodes in this community are weakly interconnected._
- **Why does `Database` connect `Database` to `proofs.py`, `.__init__`, `User`, `create_app`, `Settings`, `main.py`, `rag.py`, `otp.py`, `audit.py`, `doc_types`, `crypto.py`, `RagSearch`, `vault.py`, `.tx`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._