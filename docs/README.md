# Vaqard documentation

<!-- doc-log:updated -->_Last updated 2026-12-08 22:33 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

Vaqard (formerly Kavach) is the encrypted HR document vault sold by **Harkeswanen**: one server and one master key per
company. Code identifiers say `vaqard` too (`VAQARD_*` settings, `apps/api/vaqard/`); old `KAVACH_*` settings are still
accepted (ADR-0023).

**Rule for every PR:** if it changes behaviour, a decision, a cost, a manual step or data handling, update the doc that
owns it in the same PR. Each doc below names its trigger.

## Start here
| Doc | What it holds | Update when |
|---|---|---|
| [../README.md](../README.md) | Product overview, quick start, settings table | A feature, setting or install step changes |
| [../CLAUDE.md](../CLAUDE.md) | Rules for anyone (human or agent) working in the repo | A working rule changes |
| [../CONTRIBUTING.md](../CONTRIBUTING.md) | Branches, checks, flags, docs and secrets rules | The workflow changes |
| [../CHANGELOG.md](../CHANGELOG.md) | What changed, per merged PR | Every merged PR |
| [MASTER_PROMPT.md](MASTER_PROMPT.md) · [MASTER_PLAN.md](MASTER_PLAN.md) · [chat-log.md](chat-log.md) | Owner brief, living plan, one line per owner exchange | Task added/started/finished, decision, owner message |

## Product and design
| Doc | What it holds | Update when |
|---|---|---|
| [ARCHITECTURE.md](ARCHITECTURE.md) | Runtime picture, request flows, module map, data model | A module, store or flow is added |
| [MONOREPO_LAYOUT.md](MONOREPO_LAYOUT.md) | What lives where in the repo | A top-level folder or app is added |
| [API.md](API.md) | HTTP routes | A route changes |
| [adr/](adr/README.md) | Architecture decision records (why, not how) | A decision is made or reversed |
| [FUTURE_UPDATES.md](FUTURE_UPDATES.md) | Roadmap by phase and the open backlog | Scope is added, done or dropped |
| [PRICING.md](PRICING.md) | Current plan prices, costing model, margin target | Prices, server costs or AI costs change |

## Security and compliance
| Doc | What it holds | Update when |
|---|---|---|
| [SECURITY_NOTE.md](SECURITY_NOTE.md) | Encryption, keys, access control, audit, honest gaps | Any security behaviour changes |
| [security/OWASP_TOP10_REVIEW.md](security/OWASP_TOP10_REVIEW.md) | OWASP Top 10 (2021) review against the code | A control is added or a gap closes |
| [compliance/DATA_MAP.md](compliance/DATA_MAP.md) | DPDP data map: what personal data, where, who, how long; sub-processors | A new field, store, vendor or retention rule |

## Operations
| Doc | What it holds | Update when |
|---|---|---|
| [PRODUCTION_READINESS.md](PRODUCTION_READINESS.md) | Dated audits: what is built, owner steps left, security and ops gaps | Before each launch decision (new dated section) |
| [RAZORPAY_SETUP.md](RAZORPAY_SETUP.md) | Razorpay in 30 baby steps: KYC, test mode, international cards, go live | A Razorpay step changes |
| [OWNER_BABY_STEPS.md](OWNER_BABY_STEPS.md) | Every remaining owner task, one click or command at a time | An owner step is added or done |
| [OWNER_SETUP_GUIDE.md](OWNER_SETUP_GUIDE.md) | Every manual step only the owner can do (accounts, keys, DNS) | A PR creates an owner step |
| [LAUNCH_CHECKLIST.md](LAUNCH_CHECKLIST.md) | Everything before a paying company; ticked only when verified | A PR creates something to do before production |
| [runbooks/deploy.md](runbooks/deploy.md) | Provision a server, DNS, email, update | Install or update steps change |
| [runbooks/release-and-rollback.md](runbooks/release-and-rollback.md) | Ship a version to an install and undo it | The update path changes |
| [runbooks/backup-and-restore.md](runbooks/backup-and-restore.md) | Back up `/data` + key, restore drill | Storage layout or backup tooling changes |
| [runbooks/key-recovery.md](runbooks/key-recovery.md) | Recovery Kit, split shares, wrong-key start | Key handling changes |
| [runbooks/incident-response.md](runbooks/incident-response.md) | Security incident steps, DPDP 72 h and CERT-In 6 h | Breach tooling or law changes |
| [runbooks/control-plane.md](runbooks/control-plane.md) | Run the control plane: Razorpay, Oracle provisioning, wake gate, lifecycle, backups | Control-plane behaviour changes |
| [runbooks/native-apps.md](runbooks/native-apps.md) | Android, iOS, desktop builds and screenshot protection | App shells change |
| [runbooks/demo.md](runbooks/demo.md) | Finale demo script (history) | Rarely |

## History (5 Dec finale)
[FINALE_CHECKLIST.md](FINALE_CHECKLIST.md), [FINAL_ROUND_CHANGES.md](FINAL_ROUND_CHANGES.md),
[CHANGE_NOTE.md](CHANGE_NOTE.md) and [research/](research/) are kept as the record of the hackathon and the research
behind later decisions.

<!-- doc-log:start -->
## Log

- 2026-12-08 22:33 IST · Pricing: yearly discount badges, Buy now to the Razorpay checkout, Razorpay setup guide
- 2026-12-07 04:49 IST · Docs index: readiness audit and owner baby steps as table rows
- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:08 IST · Docs: follow-up for PRs 28, 30 and 31 (control plane, passphrase kit)
- 2026-12-07 03:07 IST · Rename code identifiers to Vaqard (package, settings, workspace packages, image, service)
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
