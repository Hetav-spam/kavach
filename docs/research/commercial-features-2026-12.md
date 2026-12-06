# Standout features for commercial Kavach (6 Dec 2026)

Owner question (6 Dec): "did you brainstorm about other out of the box features we should implement?"
Scope: features **not** already built, flagged, or planned elsewhere. Excluded on purpose:

- Built or flagged: watermark (now compulsory), retention + purge, two-person delete, roles/types UI, configurable
  roles and approval levels, live security proofs, "who opened my file", Aadhaar/PAN masking, email sign-in codes,
  recovery key, load-aware RAG + LLM guard, audit export to Excel, employee self-upload switch.
- Planned in other threads: the 7 Invaq ports (usage tracking, support emails, A/B tests, contact sales, error
  reporting + uptime, rate-limit gaps, employee export/delete), admin TOTP, backups, billing, DPA, legal pages.
- The 4 Dec hackathon list ("features for a finale edge") already produced proofs, access view and masking.

## What the market tells us

- **Indian HRMS suites** (Keka, greytHR, Darwinbox) already sell document storage, templates, e-sign,
  acknowledgements and expiry alerts, with role-based access. Keka's page says "secure" but names no encryption.
  Kavach should not race them on HR workflow; it should win where they are weak: **proof, provenance, leaks,
  breach response**.
- **Global secure-share vendors** (Egnyte, Tresorit, Virtru) sell preview-only expiring links, dynamic watermarks
  with the viewer's IP to trace leaks, and "notify me on open". None is India-hosted per company with DPDP tooling.
- **DPDP Act + Rules 2025**: core duties (security, breach notice, erasure) apply from **May 2027**. Breach: tell
  each affected person and the Board without delay, detailed report to the Board **within 72 hours**. Keep access
  logs at least **1 year**. Give **48 hours' notice before erasure**. Penalties up to ₹250 cr (security) and
  ₹200 cr (breach notice). Employers get 6 months of runway: a product that makes them ready is easy to sell now.
- **DigiLocker Entity Locker**: organisations register on API Setu (GSTN-verified, server in India) and can pull
  issuer-signed documents with the person's consent; background verification of a new employee is a listed case.
- **Aadhaar eSign** is valid under the IT Act; providers charge per signature (published example ₹75/envelope).

## Ranked shortlist

Effort: S ≈ 1 day, M ≈ 2–4 days, L ≈ 1–2 weeks (one developer, with tests). Fit = how strongly it supports the
security-first story without opening a new way for data to leave the server.

| # | Feature | What it does | Why a buyer pays | Effort | Fit |
|---|---|---|---|---|---|
| 1 | **Tripwire files + insider alarms** | Admin plants decoy files ("Salary revisions FY27.pdf"); any open, download or search hit alerts the admin at once. Same alert engine flags bulk downloads, after-hours spikes, many refusals in a row, one person opening many salary slips. Uses the existing audit log. | Catches the insider before the leak, which is the real HR threat. Nobody in Indian HRMS does it. | S–M | Very high |
| 2 | **72-hour breach kit** | One button turns an incident into the DPDP Board report: timeline from the hash-chained audit log, affected people and documents, draft notices per person, CERT-In fields. Chain verification proves the log wasn't edited. | Turns a ₹200 cr risk into a 10-minute job. Strong sales line for May 2027. | M | Very high |
| 3 | **Leak tracer** | Every download already carries a visible watermark; add a hidden per-download code (PDF metadata + invisible text layer + image pixel code). Admin drops a leaked copy in, Kavach answers "downloaded by X at Y, audit row #". Honest limit: a phone photo of a screen keeps only the visible stamp. | Makes leaking traceable, so people don't leak. Egnyte only adds IP to a visible mark. | M | Very high |
| 4 | **Split recovery key (3 of 5)** | The master-key recovery kit can be split among directors (Shamir); any 3 rebuild it, no single person can lose or steal it. | Fixes "lost key = lost data", the top fear of a customer-held-key product. | S–M | Very high (crypto feature, needs careful review) |
| 5 | **Retention autopilot + legal hold** | Retention presets per document type and for ex-employees, legal hold that blocks purge, and the DPDP 48-hour erasure notice emailed before a crypto-shred. Builds on `retention`. Periods to be confirmed by a lawyer. | Compliance on autopilot; deletion becomes provable. | S–M | High |
| 6 | **Guest room for auditors, lawyers and BGV agencies** | Time-boxed, view-only access for an outsider: email code, viewer-named watermark, every page view audited, auto-revoke, needs a second approver, the employee is told. | Labour inspections, statutory audits and background checks today happen over email attachments. | M | High (new outside path, so off by default and approval-gated) |
| 7 | **DigiLocker verified intake** | New joiner pulls Aadhaar, PAN, degree and marksheets from DigiLocker; Kavach stores them marked "Issuer-verified" after checking the issuer signature. | Ends fake documents at onboarding; India-only moat. | L (Harkeswanen must register on API Setu with its GSTN; per-install callback) | High |
| 8 | **Exit mode for leavers** | On exit, the account becomes read-only to the person's own papers (relieving letter, Form 16, payslips) for a set period; HR access narrows; the retention clock starts. | Ex-employees stop emailing HR for old papers; access shrinks on its own. | S | Medium–high |
| 9 | **Signed policy acknowledgements** | Employees acknowledge policies (POSH, code of conduct); each receipt sits in the audit chain under the ML-DSA checkpoint, so it can't be faked later. Aadhaar eSign as a later paid add-on. | Proof in a dispute. Keka has acks; only Kavach has cryptographic receipts. | S–M | Medium |
| 10 | **Expiry tracker** | Validity dates on visas, licences, contracts, BGV reports; reminders to HR and the employee. | Table stakes in HRMS; cheap to add. | S | Medium |
| 11 | **Screenshot block** (owner, 6 Dec) | Screens showing documents can't be captured where the platform allows it; elsewhere Kavach hides content while it is captured and audits the attempt. Needs real app wrappers: today's apps are installable web apps, and no browser lets a page block screenshots. | Stops the easiest leak, a quick screenshot on a phone. | L (Capacitor for Android/iOS, Tauri for desktop; store accounts are the owner's call) | High |

Screenshot block, per platform (checked 6 Dec 2026):

| Platform | What is possible | Strength |
|---|---|---|
| Android app (Capacitor wrapper) | `FLAG_SECURE` on the window: screenshots and screen recordings come out black, blank in the app switcher, hidden from casting ([Capacitor Privacy Screen](https://capacitorjs.com/docs/v8/apis/privacy-screen)) | Real block |
| iOS / iPadOS app | No public API to block a screenshot. The app can render documents inside a secure layer that shows as blank in screenshots and recordings (the method banking apps use, not an official API), blank the screen while recording or mirroring is on, and log each screenshot to the audit trail | Good, not guaranteed |
| Windows desktop (Tauri) | `SetWindowDisplayAffinity` exclude-from-capture via Tauri's content protection: the window shows black in screenshots and recordings | Real block for normal tools |
| macOS desktop (Tauri) | Window sharing type "none" is ignored by ScreenCaptureKit on macOS 15.4+; Apple says there is no public API to prevent capture ([Apple forums](https://developer.apple.com/forums/thread/792152)) | Weak: best effort only |
| Web app / installable web app | Cannot block. Best effort: blur documents when the tab loses focus, detect the PrintScreen key and log it, block printing. The compulsory watermark and the leak tracer (#3) are the real protection here | Deterrent only |

No platform stops a second phone photographing the screen, which is why the visible watermark stays compulsory.
Admin setting: "Documents only open in the protected apps" can turn off document viewing in the browser.

Considered and dropped: WhatsApp upload bot (data through Meta), consent ledger (employment data mostly falls under
DPDP "legitimate uses", so low value until the Consent Manager rules settle), AI summaries of documents (sends
contents to the cloud, against the security-first rule).

## Recommendation

Build 1–4 first (about 2 weeks together). They form one story, **"Kavach doesn't just lock HR files, it catches,
traces and reports misuse"**, that no Indian HRMS or global vault tells. Then 5 and 8 (cheap compliance wins), then
6 and 7 when a customer asks for them. Each new feature goes behind a `KAVACH_FEATURES` flag with tests.

## Sources
- DPDP Rules timeline, breach, logs, erasure, penalties: [Taxmann analysis](https://www.taxmann.com/post/blog/analysis-indias-dpdp-act-and-rules/), [Khaitan & Co ERGO, 15 Nov 2025](https://www.khaitanco.com/sites/default/files/2025-11/ERGO%20-%20Digital%20Personal%20%20Data%20Protection%20Rules%20-%2015%20November%202025.pdf)
- Keka document features: [keka.com/employee-document-management](https://keka.com/employee-document-management)
- Egnyte ultra-sensitive controls: [egnyte.com blog](https://www.egnyte.com/blog/post/secure-ultra-sensitive-documents-with-enhanced-security-controls)
- DigiLocker Entity Locker onboarding: [DigiLocker FAQ (PDF)](https://www.digilocker.gov.in/assets/FAQ%20DL%20EL_onboarding.pdf)
- Aadhaar eSign pricing models: [HyperVerge, 2026](https://hyperverge.co/blog/e-signature-pricing-models/)
- Labour Codes record-keeping (for retention presets): [Cyril Amarchand Mangaldas, 60 days of Labour Codes](https://www.cyrilshroff.com/wp-content/uploads/2026/01/60-days-of-Labour-Codes.pdf)
