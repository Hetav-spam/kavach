# Data map (DPDP Act 2023, DPDP Rules 2025)

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

What personal data Vaqard handles, where it lives, who can see it and how long it stays. Not legal advice: a lawyer
reviews this with the privacy policy and DPA (LAUNCH_CHECKLIST §2). Update it in any PR that adds a field, a store, a
vendor or a retention rule.

## Roles under the Act
| Data | Data Fiduciary | Harkeswanen's role |
|---|---|---|
| Employee documents, OCR text, employee records, audit log inside a company's install | The customer company | **Processor**: runs the software and (for managed plans) the server; holds no key and cannot read files (ADR-0006) |
| Customer contacts, billing, plan, server health (future control plane), website leads and support tickets | Harkeswanen | Fiduciary |

## Inside each company install (one server per company)
| Data | Personal data in it | Where | Protection | Who can see it | Kept for |
|---|---|---|---|---|---|
| Documents (offer letters, payslips, IDs, scans) | Yes, incl. Aadhaar/PAN and salary | `/data/vault/<id>.bin` | AES-256-GCM, key wrapped by ML-KEM-768 + X25519 | Roles with `doc.view`/`doc.download` within scope; every copy watermarked and audited | Until deleted, retention expiry (`retention`), two-person delete, or erasure request (crypto-shred) |
| OCR text and file names | Yes | SQLite FTS5 in `/data/kavach.db` | Disk-level only (plain inside the DB file; SQLCipher planned) | Search, filtered by scope in SQL | Same as the document |
| Employees and accounts | Name, employee id, department, email, username | SQLite | Argon2id password hashes; email only for codes and invites | `people.manage` within department rank rules | Until removed; erasure strips the account |
| Audit log | Username, role, action, document name, time, IP-derived limits, trace codes | SQLite, append-only | SHA3-256 chain, ML-DSA-65 checkpoints | `audit.read` (all-departments roles) | Kept for the install's life; DPDP Rules ask ≥ 1 year, CERT-In 180 days in India. Not erased on request (security record) |
| Sign-in codes, trusted browsers | Email, browser token hash | SQLite | Codes hashed, short expiry; trust 90 days | System only | Codes minutes; trust 90 days |
| RAG cache (`rag_search`) | Masked query, result ids | Redis on the private network, memory only | AES-256-GCM sealed values, HMAC keys per user | System only | TTL `VAQARD_RAG_CACHE_TTL` (300 s) |
| Product analytics (`analytics`) | HMAC'd actor, screen names; no names, ids or search terms | SQLite | HMAC | Admins (Insights) | Install's life |
| Support tickets, data requests | Sender, message (Aadhaar/PAN masked) | SQLite + email to the configured inbox | Masking | Admins; inbox owner | Until closed + inbox policy |
| Master key | Not personal data; unlocks all of it | `secrets/master_key` (read-only mount) | File mode 400, fingerprint check; Recovery Kit with the owner | Nobody after setup | Install's life |

## Leaves the install only when switched on
| Recipient | What | When | Location |
|---|---|---|---|
| Google Gemini API | Masked excerpts and query (embeddings, answers) | `rag_search` with a Gemini key; cloud answers to be opt-in per company (ADR-0010) | Global |
| Ollama Cloud | Masked text for typing/answers | `VAQARD_AI_PROVIDER=ollama` with a key | Mainly US |
| SMTP provider (Resend for our installs) | Recipient email, codes, invite/reset links, alert text without file names | SMTP configured | Resend region set per domain |
| GlitchTip (self-hosted by Harkeswanen) | Error type, stack, version, screen; scrubbed of names, emails, tokens, bodies | `error_reports` | Harkeswanen's server |

## Harkeswanen's control plane (PR 30)
| Data | Where | Kept for |
|---|---|---|
| Company name, owner and billing contacts, plan, seats, subscription and lifecycle stage | PostgreSQL on the control-plane server | Invoice data for the tax-law period (8 years); the rest is deleted with the company |
| Payments (Razorpay ids), GST invoices, credit ledger (append-only) | PostgreSQL | 8 years |
| Server state (Oracle id, region, size, version, awake/asleep, last backup), signed heartbeats | PostgreSQL | Until the server is deleted |
| Staff accounts and the staff audit log | PostgreSQL | Company life + legal period |
| Crash summaries (scrubbed) | GlitchTip on the control-plane server | GlitchTip retention |
| Company backups, encrypted on the company's server with its own key | Oracle Object Storage, Hyderabad | 30 days; deleted on day 90 before the certificate of deletion |

The cell agent sends no paths, names or IPs, and the control plane never holds documents, OCR text or keys.

## Sub-processors (for the DPA)
Oracle Cloud (hosting and backups, Mumbai/Hyderabad), Resend (email), Google (Gemini, optional),
Ollama (optional), Razorpay (payments, planned), Hostinger (DNS only, no personal data).

## Rights and duties covered in the product
- **Access / portability:** `data_requests` export ZIP (stamped). **Erasure:** crypto-shred of the person's files and
  account strip; audit rows kept.
- **Breach notice:** `breach_kit` builds the timeline, affected people and draft DPDP Board (72 h) and CERT-In (6 h)
  reports for the company to send (runbooks/incident-response.md).
- **Security safeguards (Rule 6):** encryption, access control, logging; see SECURITY_NOTE and the OWASP review.
- Open: consent records for website forms, retention policy page, DPA template, lawyer review (LAUNCH_CHECKLIST §2).

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:08 IST · Docs: follow-up for PRs 28, 30 and 31 (control plane, passphrase kit)
- 2026-12-07 03:07 IST · Rename code identifiers to Vaqard (package, settings, workspace packages, image, service)
- 2026-12-06 23:41 IST · Docs: sync with merged PRs 22-26, cross-links, Razorpay replaces BillDesk
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
