# Chat log

One line per exchange: date (IST) · owner input → response.

- 2026-12-05 00:58 · Brief: build NUC-09 like Invaq, new account via Composio, pre-build finale features, ask questions → read deck/playbook/Invaq; asked account, hosting, Ollama, keys; started build.
- 2026-12-05 00:59 · "Quantum hashing?" → proposed honest PQC: ML-KEM-768+X25519 key wrap, SHA3-256 chain, ML-DSA-65 seals; AES-256 already quantum-resistant.
- 2026-12-05 01:12 · Answers: Hetav-spam via Composio, private; shared hosting only; no local models, use cloud; image: none → Composio link sent; Ollama Cloud chosen; laptop Docker demo.
- 2026-12-05 01:13 · "GitHub connected; give me manual steps at the end" → created private repo Hetav-spam/kavach; collecting manual steps.
- 2026-12-05 01:41 · Chose: give GitHub access (collaborator + Claude app on Hetav-spam) → pushed branch, PR #1, CI green (incl. Docker build).
- 2026-12-05 02:18 · "Do the laptop steps, other steps, update deck with PQC" → merged PR #1; Kavach running on the Mac, key backed up; deck source not on Mac → editing the PDF.
- 2026-12-05 02:26 · New scope: web/Android/iOS/desktop like Invaq, Play internal testing, Gemini, pricing ≥40% → plan + 4 questions; AI provider switch added (Ollama stays for finale).
- 2026-12-05 02:35 · Answers: same Play Console (vaquahedits) as a new app, kavach.vaquah.in, Invaq-style pricing, reuse Invaq's Gemini project → noted; deck v2 with PQC delivered.
- 2026-12-05 02:50 · Approved 3 finale extras (proofs page, who opened my file, Aadhaar/PAN masking) + Ollama-vs-local answer → built behind flags, PR opened; answer in demo runbook.
- 2026-12-05 03:00 · Hosting: cheapest, ≤ ₹100/month, Cloudflare allowed → Oracle Cloud Always Free + Cloudflare Tunnel (₹0); recorded in MASTER_PLAN.
- 2026-12-05 03:26 · "Build the actual production app, no placeholders; design looks AI-made; logo changed" → production accounts + demo-only mode; redesign + logo kit handed to a design thread.
- 2026-12-05 03:28 · "You haven't gone through Invaq's repo thoroughly" → full gap review (docs/research/invaq-gap-review-2026-12.md); CI safety nets ported.
- 2026-12-05 03:32 · Chose one install per company, ≥ 50% profit after each company's server → recorded; pricing redo next.
- 2026-12-05 03:45 · Design thread: restore the original logo (deck) → logo kit SVGs + favicon/PWA/Apple icons wired in; restyle waits for the chosen design.
- 2026-12-05 04:20 · Per-install pricing done: ₹39/79/129 per employee + ₹2,699/month platform fee (Starter, Business; included in Enterprise), ≥ 50% worst case.
- 2026-12-05 04:40 · Design thread: owner picked "Armour, refined", no sidebar ("too AI slop") → web app restyled to the design system (top bar, account menu, phone tab bar, tokens, self-hosted fonts); separate PR, demo laptop untouched.
- 2026-12-05 04:48 · "Merge all proper PRs, fix the conflicted one; before-vs-after deck slide; is Gemini real; is post-quantum in?" → merging, then slide, Gemini check; branding/colour refinement goes to the design thread.
- 2026-12-05 05:00 · "Gamification, skeleton loading, a guide like Invaq; Armour branded is final" → brand card + split sign-in, skeletons, spotlight tour + tips, set-up checklist (PR 12).
- 2026-12-05 05:02 · "Public website separate from the dashboard like Invaq; Ollama free plan only" → Ollama free plan gives this key no API calls (402 on gemma4:31b, gpt-oss:20b); asked owner to choose Gemini free tier; website waits on design.
- 2026-12-05 05:27 · Design handoff R3 (guide, progress, website) → guide built behind `guide` flag with server-computed progress; website next.
- 2026-12-05 05:38 · Website like Invaq's (site before dashboard) → built behind `site` flag: site at /, dashboard at /app; PR 5 merged.
- 2026-12-05 05:46 · "Make it live; merge non-conflicting PRs; professional README" → PR 12 merged (only open PR); deploy kit (Oracle + Caddy, Hostinger A record); owner chose empty production vault, prices hidden; setup code added; README rewritten.
- 2026-12-05 06:10 · "Logged in to Oracle, use Chrome, finish the process" → server created (public IP fixed by hand), bootstrap re-run, `kavach` A record added, Caddy HTTPS live at kavach.vaquah.in.
- 2026-12-05 06:40 · "OTP sign-up/sign-in by email for free? be truthful; email related to kavach, not vaquah" → email sign-in codes behind `email_otp`, Resend free tier from no-reply@kavach.vaquah.in; described as a code on new browsers, not MFA.
- 2026-12-05 06:55 · "Fix navbar link colours, card hover, pricing page, CTA, sign-up/in; build desktop, Android, iOS" → nav was unreadable in dark mode; hover lift on cards; plan cards show size and billing instead of "published soon"; CTA texture faded; new setup + code screens; installable app (manifest was broken under /app).
- 2026-12-05 06:54 · "High load makes query extraction slow: OCR under low load, RAG + TTL caching (Upstash) under high load; pick Haystack/LlamaIndex/RAGFlow/LightRAG; use the Gemini key" → Haystack chosen; `rag_search` flag, load meter, Upstash cache, FTS5 fallback.
- 2026-12-05 07:00 · "Build a harness so RAG can't leak data to the LLM" → `llm_guard.py`: single exit to Gemini with scope re-check, PII masking, injection stripping, context cap, answer check, `llm_call` audit; 8 leak-attempt tests.
- 2026-12-05 07:03 · "Update docs, MDs, graphify; pitch docx, deck, demo video" → docs and graphify updated in this PR; pitch docx, deck and video in a separate thread.
- 2026-12-05 07:18 · Card: "merge and redeploy", then "add a read-only deploy key" → PR 15 merged, deploy key added, server rebuilt; live site shows the fixes.
- 2026-12-05 08:10 · Pitch thread delivered: deck v4 (PowerPoint + PDF), pitch guide docx, narrated demo video (real run, offline neural voice, captions); FINALE/MASTER_PLAN/demo runbook updated.
- 2026-12-05 12:55 · Final round: change card (role-based access, already built) + judge follow-up (load-aware RAG, PR 18) → deck v5 slide 6 filled, one-page change note DOCX + PDF.
- 2026-12-05 12:55 · (Harsh, harsh_branch) "No sign-up?" → by design: setup creates the first admin, admins add people. Live install (IMS Group) seeded via the API: 9 fictional employees, 5 demo accounts (emp.riya, emp.arjun, hr.ops, hr.fin, admin2), 10 samples (4 scans); search, role scope and audit chain verified live.
- 2026-12-05 · (Harsh) Finale change sheet: Employee/HR role-based access, refuse direct links, audit row per access allowed/denied → API done (view_denied/download_denied, outcome filter, scope on search, 8 tests); web + change note in the second session; owner chose on-by-default, harsh_branch only.
- 2026-12-05 13:10 · Final-round change (role-based access + per-access audit) → web: file links #/doc/<id> + Copy link, refusal screen on 403/404, Audit page When/Who/File/Outcome + Allowed/Denied filter; 1-page docs/CHANGE_NOTE.md (kavach-01).
- 2026-12-05 13:40 · (Harsh) "Push harsh_branch, review teammate changes with another agent, fix conflicts" → pushed; main fully merged (claude/* branches already squash-merged); agent review of RAG search (PR 18) found a cached AI answer could outlive an employee transfer → cache key now includes the user's visible file set, answer dropped if any hit is filtered; regression test added; redeployed.
- 2026-12-05 14:20 · (Harsh) "Button to export audit logs to Excel" → GET /api/audit/export.xlsx (admin, page filters, text-only cells against formula injection, chain status sheet, audited as audit_export) + "Export to Excel" button on the Audit page; 4 tests in test_audit_export.py.
