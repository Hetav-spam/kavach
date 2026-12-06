# Graph Report - kavach  (2026-12-06)

## Corpus Check
- 214 files · ~151,073 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 16 file(s) not represented in the graph (top: (none) 9, .example 3, .ini 2)

## Summary
- 2618 nodes · 7099 edges · 129 communities (115 shown, 14 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 337 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `69d29490`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pages.ts
- signing.py
- Layout.tsx
- _client
- react
- test_proofs.py
- PageHeader
- useToast
- test_rag.py
- RagSearch
- web/package.json
- Proofs.tsx
- Kavach pricing research (4 Dec 2026)
- utcnow
- environment
- test_commercial.py
- User
- Settings
- RagSearch
- rag.py
- Proofs.tsx
- formatDate
- Audit.tsx
- Audit.tsx
- live_company
- visible_clause
- RagSearch
- test_audit_export.py
- kavach/main.py
- json
- kavach
- pytest
- mount
- People
- autopay.py
- test_access_audit.py
- auth.tsx
- backups.py
- Alerts
- leaktrace.py
- services
- Kavach HTTP API (v1)
- test_leak_tracer.py
- write_master_secret
- DocLink.tsx
- test_progress.py
- How it works, in diagrams
- test_roles_permissions.py
- ci.yml
- How it works, in diagrams
- tasks
- react
- backup.py
- audit
- Settings
- oracle-cloud-init.yaml
- db.py
- Security note
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- Launch checklist: everything before Kavach goes to a paying company
- shamir.py
- Architecture
- on
- api
- Kavach vs Invaq: production gap review (4 Dec 2026)
- Deploy the public install (kavach.vaquah.in), ₹0/month
- BreachKit
- test_approvals.py
- ocr.py
- Architecture
- .__init__
- on
- Master plan
- docker
- pnpm-workspace.yaml
- fitz
- io
- plugin.ts
- .search
- test_approvals.py
- Roles
- TTLCache
- GeminiQueryEmbedder
- Change note: role-based access with a per-access audit log
- 0006. Self-hosted GlitchTip for crash reports
- Architecture
- Change note: role-based access with a per-access audit log
- on
- gate.js
- 0005. Renewal lifecycle: grace 7, read-only to 30, stop 30, delete 90
- Master plan
- docker
- esc
- Future updates
- LlmGuard
- 10-glitchtip.sh
- pnpm-workspace.yaml
- test_rag.py
- test_backups.py
- test_leak_tracer.py
- test_roles_permissions.py
- test_agent.py
- io
- .__init__
- fitz
- Layout.tsx
- redis
- kavach
- test_breach_kit.py
- content.ts
- test_cache_keys_are_per_install
- Incidents.tsx
- audit_export.py
- Roles
- Approvals.tsx
- GeminiQueryEmbedder
- test_audit_export.py
- services
- keygen
- _Encryptor
- Standout features for commercial Kavach (6 Dec 2026)
- sanitize
- 0007. UPI AutoPay renewals and nightly encrypted backups
- Finale checklist

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 164 edges
2. `utcnow()` - 70 edges
3. `Database` - 66 edges
4. `useAuth()` - 56 edges
5. `Settings` - 54 edges
6. `Settings` - 51 edges
7. `aware()` - 43 edges
8. `log_event()` - 42 edges
9. `react` - 42 edges
10. `write_master_secret()` - 39 edges

## Surprising Connections (you probably didn't know these)
- `Decision` --references--> `migrate()`  [INFERRED]
  docs/adr/0003-postgres-records-database.md → control-plane/control/db.py
- `What we changed` --references--> `visible_clause()`  [INFERRED]
  docs/CHANGE_NOTE.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `visible_clause()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/auth.py
- `Final-round changes: ready to switch on` --references--> `session_or_code()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py
- `Final-round changes: ready to switch on` --references--> `_serve()`  [INFERRED]
  docs/FINAL_ROUND_CHANGES.md → apps/api/kavach/main.py

## Import Cycles
- 2-file cycle: `control-plane/control/autopay.py -> control-plane/control/billing.py -> control-plane/control/autopay.py`

## Communities (129 total, 14 thin omitted)

### Community 0 - "pages.ts"
Cohesion: 0.23
Nodes (22): Article, ARTICLES, runs(), rupees(), ctaBand(), disclosure(), download(), faq() (+14 more)

### Community 1 - "signing.py"
Cohesion: 0.08
Nodes (17): new_totp_secret(), otpauth_uri(), build(), main(), load(), _append_only_sql(), connect(), migrate() (+9 more)

### Community 2 - "Layout.tsx"
Cohesion: 0.07
Nodes (73): check_code(), create_session(), csrf_ok(), csrf_token(), end_session(), issue_code(), RateLimit, read_session() (+65 more)

### Community 3 - "_client"
Cohesion: 0.18
Nodes (20): _generate_bodies(), _llm_rows(), test_answer_echoing_injection_is_blocked(), test_answer_repeating_another_departments_document_is_blocked(), test_every_llm_call_is_audited_without_raw_content(), test_ids_and_links_in_the_answer_are_scrubbed(), test_poisoned_document_cannot_steer_the_model(), _client() (+12 more)

### Community 4 - "react"
Cohesion: 0.04
Nodes (74): create_app(), approve(), audit_export(), audit_verify(), can_upload(), _check_approvals(), _check_dept(), _check_role() (+66 more)

### Community 5 - "test_proofs.py"
Cohesion: 0.13
Nodes (23): docs(), env(), login(), _settings(), test_aadhaar_and_pan_masked_in_index(), test_audit_coverage_and_integrity(), test_flags_off_hide_finale_routes(), test_live_proofs_all_pass() (+15 more)

### Community 6 - "PageHeader"
Cohesion: 0.05
Nodes (48): _default_key_file(), _features(), load_settings(), Settings, write_master_secret(), client(), client(), test_setup_code_guards_a_public_fresh_install() (+40 more)

### Community 7 - "useToast"
Cohesion: 0.08
Nodes (36): AccessEntry, AUDIT_ACTIONS, AuditOutcome, auditOutcome(), AuditPage, Decoy, InsiderAlert, ActionBadge() (+28 more)

### Community 8 - "test_rag.py"
Cohesion: 0.14
Nodes (18): Database, lookup(), _all_passed(), compute(), _count(), _first(), health_for(), _longest_run() (+10 more)

### Community 9 - "RagSearch"
Cohesion: 0.11
Nodes (29): always_on_off(), always_on_order(), _apply(), apply_paid(), BillingError, change_plan(), Checkout, credits_order() (+21 more)

### Community 10 - "web/package.json"
Cohesion: 0.08
Nodes (41): Milestone, Progress, PROGRESS_EVENT, ProgressTask, tierOf(), findAnchor(), Place, place() (+33 more)

### Community 11 - "Proofs.tsx"
Cohesion: 0.09
Nodes (16): WatchedAuditLog, AuditLog, _entry_hash(), decrypt_file(), generate_master_secret(), _hkdf(), KeyRing, shannon_entropy() (+8 more)

### Community 12 - "Kavach pricing research (4 Dec 2026)"
Cohesion: 0.07
Nodes (47): AuditVerify, KDocument, SearchResponse, UploadRequest, UploadResult, ACTION_GROUP, ScanBadge(), TypeBadge() (+39 more)

### Community 13 - "utcnow"
Cohesion: 0.09
Nodes (19): period_end_text(), backup_done(), backup_start(), BackupDone, get_licence(), heartbeat(), Heartbeat, register() (+11 more)

### Community 14 - "environment"
Cohesion: 0.08
Nodes (26): GEMINI_API_KEY, GEMINI_EMBED_MODEL, GEMINI_MODEL, KAVACH_AI_PROVIDER, KAVACH_EMAIL_OTP, KAVACH_FEATURES, KAVACH_RAG_CACHE_TTL, KAVACH_RAG_MODE (+18 more)

### Community 15 - "test_commercial.py"
Cohesion: 0.05
Nodes (46): Account, AppConfig, APPROVABLE, asList(), AuditEntry, Checkpoint, Classification, COUNTS_FOR_PROGRESS() (+38 more)

### Community 16 - "User"
Cohesion: 0.05
Nodes (41): run, CP_TEST_DATABASE_URL, POSTGRES_DB, POSTGRES_PASSWORD, name, runs-on, steps, timeout-minutes (+33 more)

### Community 17 - "Settings"
Cohesion: 0.12
Nodes (3): Agent, agent(), test_heartbeat_against_the_control_plane()

### Community 18 - "RagSearch"
Cohesion: 0.15
Nodes (4): chunks(), _key(), mask(), RagSearch

### Community 19 - "rag.py"
Cohesion: 0.13
Nodes (15): company(), emails(), daily_summary(), day_number(), _delete(), delete_now(), _message(), _one() (+7 more)

### Community 20 - "Proofs.tsx"
Cohesion: 0.16
Nodes (13): ServerSpec, log_event(), token(), close_session(), Fleet, minutes_left(), _open(), open_session() (+5 more)

### Community 21 - "formatDate"
Cohesion: 0.16
Nodes (21): ProofRun, focusGuideButton(), ArticleBody(), GuideDrawer(), close(), ICONS, Line(), HealthChecks() (+13 more)

### Community 22 - "Audit.tsx"
Cohesion: 0.07
Nodes (26): visible_clause(), by_gemini(), by_ollama(), by_rules(), Classification, classify(), _pick(), _prompt() (+18 more)

### Community 23 - "Audit.tsx"
Cohesion: 0.07
Nodes (34): dependencies, @fontsource/ibm-plex-mono@^5.3.0, @fontsource/public-sans@^5.3.0, lucide-react@^1.87.0, react@^19.3.1, react-dom@^19.3.1, devDependencies, @types/node@^22.20.7 (+26 more)

### Community 24 - "live_company"
Cohesion: 0.08
Nodes (58): clean(), init(), scrub(), _walk(), grant(), company_id(), live_company(), mon() (+50 more)

### Community 25 - "visible_clause"
Cohesion: 0.09
Nodes (37): api, ApiError, App(), PAGES, OtpPending, useAuth(), InstallApp(), InstallPrompt (+29 more)

### Community 26 - "RagSearch"
Cohesion: 0.06
Nodes (30): name, runs-on, steps, strategy, timeout-minutes, jobs, analyze, language (+22 more)

### Community 27 - "test_audit_export.py"
Cohesion: 0.07
Nodes (26): margin(), min_fee(), 0. Per-install pricing (current), 10. Open questions for the owner, 1. The answer in short, 2. What we are pricing, 3.1 AI (Gemini, paid tier), 3.2 Hosting (+18 more)

### Community 28 - "kavach/main.py"
Cohesion: 0.07
Nodes (19): AckBody, DecoyBody, read_master_secret(), DeleteRequestBody, EmployeeBody, EmployeePatch, LoginBody, NewUserBody (+11 more)

### Community 29 - "json"
Cohesion: 0.06
Nodes (30): effective_approvals(), authenticate(), can_open(), hash_password(), issue_token(), load_user(), LoginRefused, password_problem() (+22 more)

### Community 30 - "kavach"
Cohesion: 0.17
Nodes (11): otp_resend(), email_for(), device_trusted(), _digest(), _mail_code(), _now(), OtpError, resend() (+3 more)

### Community 31 - "pytest"
Cohesion: 0.06
Nodes (51): login(), setup(), test_admin_adds_people_and_temporary_password_must_change(), test_deactivate_ends_sessions_and_last_admin_is_protected(), test_employee_transfer_moves_documents_scope(), test_fresh_install_has_no_users_and_no_demo(), test_hr_manages_only_lower_levels_in_their_department(), test_lockout_after_five_failures_and_admin_reset_unlocks() (+43 more)

### Community 32 - "mount"
Cohesion: 0.10
Nodes (33): all_roles(), approval_problems(), can_assign(), lockout_problem(), problems(), rank_of(), role_json(), role_row() (+25 more)

### Community 33 - "People"
Cohesion: 0.10
Nodes (19): GH_TOKEN, REF, jobs, push, name, on, push, workflow_dispatch (+11 more)

### Community 34 - "autopay.py"
Cohesion: 0.11
Nodes (13): authenticated(), cancel(), charged(), current(), on_event(), renewal_terms(), _set(), start() (+5 more)

### Community 35 - "test_access_audit.py"
Cohesion: 0.12
Nodes (17): devDependencies, turbo@^2.11.13, engines, node, name, packageManager, private, scripts (+9 more)

### Community 36 - "auth.tsx"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+8 more)

### Community 37 - "backups.py"
Cohesion: 0.11
Nodes (11): done(), _due_after(), housekeeping(), last_done(), _one(), purge(), _remove(), start() (+3 more)

### Community 38 - "Alerts"
Cohesion: 0.10
Nodes (6): Alerts, _env_int(), _iso(), _now(), routes(), Rules

### Community 39 - "leaktrace.py"
Cohesion: 0.14
Nodes (18): _codes_in(), _docx(), embed(), extract(), _from_lsb(), _from_zw(), _lsb_payload(), new_code() (+10 more)

### Community 41 - "Kavach HTTP API (v1)"
Cohesion: 0.12
Nodes (16): depends_on, environment, image, ports, restart, volumes, KAVACH_DOMAIN, KAVACH_TRUST_PROXY (+8 more)

### Community 42 - "test_leak_tracer.py"
Cohesion: 0.14
Nodes (13): patterns, actions, minor-and-patch, update-types, day, interval, updates, directory (+5 more)

### Community 43 - "write_master_secret"
Cohesion: 0.14
Nodes (13): Architecture, Configuration, Deployment, Development, Features, License, Quick start, Repository layout (+5 more)

### Community 44 - "DocLink.tsx"
Cohesion: 0.26
Nodes (9): health(), _docx(), extract(), Extracted, ocr_image_bytes(), OcrUnavailable, _pdf(), tesseract_available() (+1 more)

### Community 45 - "test_progress.py"
Cohesion: 0.38
Nodes (10): audit(), docs(), login(), test_allowed_access_writes_one_row_each(), test_direct_link_to_another_persons_file_is_refused_and_audited(), test_forged_link_to_missing_document_is_audited(), test_hr_link_outside_department_is_refused(), test_lists_are_filtered_by_logged_in_user() (+2 more)

### Community 46 - "How it works, in diagrams"
Cohesion: 0.29
Nodes (4): graphify (repo knowledge graph), Working on this repo, Chat log, Master prompt (owner's brief)

### Community 47 - "test_roles_permissions.py"
Cohesion: 0.31
Nodes (6): balance(), chargeable(), debit_session(), expire(), month_start(), used_this_month()

### Community 48 - "ci.yml"
Cohesion: 0.17
Nodes (12): POSTGRES_DB, POSTGRES_PASSWORD_FILE, POSTGRES_USER, interval, retries, test, environment, healthcheck (+4 more)

### Community 49 - "How it works, in diagrams"
Cohesion: 0.17
Nodes (12): disable, worker, build, command, env_file, healthcheck, image, read_only (+4 more)

### Community 50 - "tasks"
Cohesion: 0.26
Nodes (12): steps, steps, steps, GITHUB_TOKEN, KAVACH_OLLAMA_DISABLED, TURBO_TELEMETRY_DISABLED, env, if (+4 more)

### Community 51 - "react"
Cohesion: 0.18
Nodes (10): description, name, private, scripts, dev, keys, lint, samples (+2 more)

### Community 52 - "backup.py"
Cohesion: 0.18
Nodes (12): BackupError, decrypt(), derive_key(), _files(), _is_sqlite(), main(), _post(), read_master() (+4 more)

### Community 53 - "audit"
Cohesion: 0.18
Nodes (11): ENABLE_ADMIN, ENABLE_OPENAPI, ENABLE_USER_REGISTRATION, SERVER_ROLE, depends_on, env_file, environment, image (+3 more)

### Community 54 - "Settings"
Cohesion: 0.10
Nodes (7): LazyCloud, OracleCloud, app_env(), _env(), render(), Settings, SmtpMailer

### Community 55 - "oracle-cloud-init.yaml"
Cohesion: 0.20
Nodes (9): concurrency, cancel-in-progress, group, jobs, web, name, name, runs-on (+1 more)

### Community 56 - "db.py"
Cohesion: 0.20
Nodes (10): Class diagram, Data model (ER), How it works, in diagrams, Object diagram, Opening a file: allowed or denied, Searching: full-text or RAG, always role-filtered, Tamper-evident audit log, Two-person deletion (+2 more)

### Community 57 - "Security note"
Cohesion: 0.20
Nodes (9): dependsOn, outputs, $schema, tasks, build, lint, test, typecheck (+1 more)

### Community 58 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.22
Nodes (9): web, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 59 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.22
Nodes (9): x-control, build, env_file, image, read_only, restart, security_opt, tmpfs (+1 more)

### Community 60 - "Launch checklist: everything before Kavach goes to a paying company"
Cohesion: 0.22
Nodes (7): package_update, packages, runcmd, write_files, content, path, permissions

### Community 61 - "shamir.py"
Cohesion: 0.16
Nodes (15): split_recovery_kit(), master_key_id(), _checksum(), combine(), decode(), _div(), encode(), _mul() (+7 more)

### Community 62 - "Architecture"
Cohesion: 0.22
Nodes (8): Before you leave, Clean start right before presenting, Demo mode (required for the finale), Demo runbook (finale, 5 Dec 2026), Extras (switch on with `KAVACH_FEATURES=proofs_page,access_view,id_masking`, then `docker compose down -v && up -d`), If asked "why Ollama Cloud, not a local model?", If something breaks, The four proofs (deck slide 4)

### Community 63 - "on"
Cohesion: 0.20
Nodes (9): Access control, Audit log, Commercial release guardrails (6 Dec 2026), Compliance pointer, Security note, What is encrypted, What is not protected yet (honest gaps), What we would add in production (+1 more)

### Community 65 - "Kavach vs Invaq: production gap review (4 Dec 2026)"
Cohesion: 0.25
Nodes (8): 1. Accounts and access, 2. Data protection and compliance (DPDP Act 2023), 3. Per-company server, 4. Billing, 5. CI/CD and security, 6. Apps, Finale change (5 Dec), Launch checklist: everything before Kavach goes to a paying company

### Community 66 - "Deploy the public install (kavach.vaquah.in), ₹0/month"
Cohesion: 0.25
Nodes (8): name, permissions, runs-on, timeout-minutes, audit, permissions, contents, pull-requests

### Community 67 - "BreachKit"
Cohesion: 0.12
Nodes (5): BreachKit, IncidentBody, IncidentPatch, routes(), _utc()

### Community 69 - "ocr.py"
Cohesion: 0.29
Nodes (6): services, volumes, caddy-config, caddy-data, glitchtip-uploads, pg-data

### Community 70 - "Architecture"
Cohesion: 0.29
Nodes (7): depends_on, env_file, image, ports, restart, volumes, caddy

### Community 72 - "on"
Cohesion: 0.29
Nodes (7): defaults, name, runs-on, timeout-minutes, run, api, working-directory

### Community 73 - "Master plan"
Cohesion: 0.33
Nodes (6): Harkeswanen control plane, How the pieces talk, Limits to know, Run it locally, Run the tests, Settings

### Community 74 - "docker"
Cohesion: 0.33
Nodes (5): Gap table, Kavach vs Invaq: production gap review (4 Dec 2026), Order of work (recommended), What Invaq is, in one paragraph, What Kavach already does better (keep)

### Community 75 - "pnpm-workspace.yaml"
Cohesion: 0.25
Nodes (8): 1. One-time Oracle setup (Harkeswanen tenancy, Pay As You Go), 2. Deploy the control plane, 3. First real company (test mode end to end), 4. Everyday operations, 5. Backups and recovery, Company servers (nightly, ADR 0007), Control plane, Runbook: control plane (deploy, operate, recover)

### Community 76 - "fitz"
Cohesion: 0.33
Nodes (6): 1. Server (Oracle Cloud, Always Free), 2. DNS (Hostinger), 3. Finish, Deploy the public install (kavach.vaquah.in), ₹0/month, Email sign-in codes, Update

### Community 77 - "io"
Cohesion: 0.33
Nodes (6): with, cache, cache-dependency-path, fetch-depth, node-version, python-version

### Community 78 - "plugin.ts"
Cohesion: 0.14
Nodes (14): SITE_JS, CSS_PATH, JS_PATH, renderPage(), SitePage, fileFor(), notFoundPage(), robotsTxt() (+6 more)

### Community 79 - ".search"
Cohesion: 0.40
Nodes (5): postgres, condition, depends_on, depends_on, depends_on

### Community 80 - "test_approvals.py"
Cohesion: 0.32
Nodes (3): Architecture decision records, Owner setup guide: what Harsh needs to create for the control plane, Resend key for email sign-in codes on kavach/vaqard (asked 6 Dec)

### Community 81 - "Roles"
Cohesion: 0.40
Nodes (4): 0001. Control plane is a separate package, Consequences, Context, Decision

### Community 82 - "TTLCache"
Cohesion: 0.40
Nodes (4): 0002. Razorpay as the payment gateway, Consequences, Context, Decision

### Community 83 - "GeminiQueryEmbedder"
Cohesion: 0.40
Nodes (4): 0003. PostgreSQL records database with append-only ledgers, Consequences, Context, Decision

### Community 84 - "Change note: role-based access with a per-access audit log"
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

### Community 93 - "esc"
Cohesion: 0.18
Nodes (21): icon(), current(), ESC, esc(), JSON_LD, megaMenu(), NAV, siteFooter() (+13 more)

### Community 95 - "LlmGuard"
Cohesion: 0.16
Nodes (9): _int(), LlmGuard, Report, _shingles(), strip_injection(), _transport(), _guard(), test_injection_text_in_documents_is_cut() (+1 more)

### Community 99 - "test_rag.py"
Cohesion: 0.16
Nodes (15): aadhaar(), verhoeff_ok(), _aadhaar(), fake_gemini(), fake_transport(), _h(), _owners(), _payslips() (+7 more)

### Community 102 - "test_backups.py"
Cohesion: 0.19
Nodes (11): beat(), register_and_beat(), token(), _add(), _data(), _make(), test_damaged_or_foreign_backups_are_refused(), test_ops_alert_when_an_awake_server_misses_its_backup() (+3 more)

### Community 103 - "test_leak_tracer.py"
Cohesion: 0.29
Nodes (13): c(), _client(), _docx(), last_access(), login(), _png(), test_each_copy_traces_back_to_its_download(), test_off_by_default_no_ref_in_stamp() (+5 more)

### Community 104 - "test_roles_permissions.py"
Cohesion: 0.22
Nodes (10): client(), last(), person(), _settings(), test_company_cannot_lock_itself_out(), test_ladder_order_create_below_and_delete(), test_list_without_open_hides_text_in_search(), test_matrix_change_takes_effect_at_once_and_is_audited() (+2 more)

### Community 105 - "test_agent.py"
Cohesion: 0.23
Nodes (7): create_app(), _client(), _licence(), test_active_licence_passes_writes_and_tracks_activity(), test_forged_or_foreign_licences_are_refused(), test_read_only_blocks_uploads_but_not_sign_in(), test_stale_licence_turns_read_only()

### Community 106 - "io"
Cohesion: 0.23
Nodes (7): apply(), stamp_text(), watermark_docx(), watermark_image(), watermark_pdf(), watermark_text(), WatermarkError

### Community 107 - ".__init__"
Cohesion: 0.19
Nodes (4): _float(), _int(), LoadMeter, RagConfig

### Community 108 - "fitz"
Cohesion: 0.27
Nodes (5): font(), main(), save_scan_pdf(), scan_image(), text_pdf()

### Community 109 - "Layout.tsx"
Cohesion: 0.27
Nodes (10): AccountMenu(), ANCHOR, GuideButton(), initials(), phoneTabs(), QuickSearch(), roleLine(), Shell() (+2 more)

### Community 110 - "redis"
Cohesion: 0.15
Nodes (13): keygen, condition, command, depends_on, image, networks, read_only, restart (+5 more)

### Community 111 - "kavach"
Cohesion: 0.15
Nodes (13): redis, depends_on, extra_hosts, image, networks, ports, read_only, restart (+5 more)

### Community 112 - "test_breach_kit.py"
Cohesion: 0.30
Nodes (8): c(), _client(), iso(), login(), test_incident_pulls_timeline_documents_and_people_for_the_suspect(), test_off_by_default(), test_only_admins_and_bad_windows_refused(), test_report_has_board_cert_in_notices_and_chain_evidence()

### Community 113 - "content.ts"
Cohesion: 0.22
Nodes (9): FAQ, Feature, featureBySlug(), FEATURES, PRICING, SITE, cache, IconName (+1 more)

### Community 115 - "Incidents.tsx"
Cohesion: 0.31
Nodes (8): Incident, Incidents(), fail(), report(), saveMitigation(), submit(), localNow(), toIso()

### Community 116 - "audit_export.py"
Cohesion: 0.28
Nodes (3): build_xlsx(), outcome_of(), _text()

### Community 117 - "Roles"
Cohesion: 0.44
Nodes (8): approvalNeeds(), Roles(), add(), label(), move(), run(), toggle(), toggleRule()

### Community 118 - "Approvals.tsx"
Cohesion: 0.33
Nodes (7): ApprovalTicket, Employee, actionLabel(), Approvals(), decide(), state(), target()

### Community 120 - "test_audit_export.py"
Cohesion: 0.54
Nodes (6): export(), login(), test_admin_exports_every_row_with_outcome(), test_cells_can_never_run_as_formulas(), test_only_audit_readers_can_export_and_export_is_audited(), test_outcome_filter_matches_the_page()

### Community 121 - "services"
Cohesion: 0.29
Nodes (6): internal, networks, cache, services, volumes, kavach-data

### Community 122 - "keygen"
Cohesion: 0.29
Nodes (7): build, command, image, restart, user, volumes, keygen

### Community 124 - "Standout features for commercial Kavach (6 Dec 2026)"
Cohesion: 0.33
Nodes (5): Ranked shortlist, Recommendation, Sources, Standout features for commercial Kavach (6 Dec 2026), What the market tells us

### Community 125 - "sanitize"
Cohesion: 0.40
Nodes (3): sanitize(), sub(), test_pii_is_masked_and_masking_is_stable()

### Community 126 - "0007. UPI AutoPay renewals and nightly encrypted backups"
Cohesion: 0.40
Nodes (4): 0007. UPI AutoPay renewals and nightly encrypted backups, AutoPay, Backups, Rejected

### Community 128 - "Finale checklist"
Cohesion: 0.67
Nodes (3): Build, Finale checklist, Owner (manual)

## Knowledge Gaps
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `react` to `Layout.tsx`, `_client`, `test_proofs.py`, `PageHeader`, `test_rag.py`, `Proofs.tsx`, `RagSearch`, `Audit.tsx`, `live_company`, `kavach/main.py`, `json`, `kavach`, `pytest`, `mount`, `Alerts`, `leaktrace.py`, `DocLink.tsx`, `test_progress.py`, `shamir.py`, `BreachKit`, `test_rag.py`, `test_leak_tracer.py`, `test_roles_permissions.py`, `test_breach_kit.py`, `audit_export.py`, `test_audit_export.py`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `create_app()` (e.g. with `LoginRefused` and `User`) actually correct?**
  _`create_app()` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `signing.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07657657657657657 - nodes in this community are weakly interconnected._
- **Why does `migrate()` connect `signing.py` to `GeminiQueryEmbedder`, `utcnow`, `Settings`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Are the 40 inferred relationships involving `Database` (e.g. with `Alerts` and `AuditLog`) actually correct?**
  _`Database` has 40 INFERRED edges - model-reasoned connections that need verification._
- **Should `Layout.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.06690244621279104 - nodes in this community are weakly interconnected._
- **Why does `Decision` connect `GeminiQueryEmbedder` to `signing.py`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._