# Contributing to Vaqard

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

Vaqard is a private, commercial product of Harkeswanen. This page is for the team and for coding agents. Read
[CLAUDE.md](CLAUDE.md) first; where the two differ, CLAUDE.md wins.

## Workflow
1. Branch from `main` (`claude/<topic>` for agents, `<name>_branch` for people). One change per branch.
2. Make the smallest complete change. Reuse before adding; no speculative code, no placeholders outside
   `VAQARD_SEED_DEMO=1`.
3. Run the full check before pushing (needs the `apps/api` virtualenv on `PATH`, see README):
   ```sh
   pnpm turbo run lint typecheck test build
   ```
4. Push and open a pull request against `main` (draft while in progress). Fill in What, Tests and Before production.
5. CI must be green: API tests (with Tesseract), web lint/typecheck/test/build, Docker build + first-run smoke test,
   CodeQL, `pnpm audit`, `pip-audit`, gitleaks. Native-app builds run in `apps.yml`.
6. The owner merges. Stacked PRs say so at the top and name the PR to merge first.

## Rules that protect customers
- Never weaken encryption, the role gate or the audit log. Feature work does not touch `crypto.py` or `audit.py`
  unless that is the feature; extend by subclassing or a new module (see `alerts.py`, `shamir.py`).
- New optional behaviour goes behind a `VAQARD_FEATURES` flag, off by default, with a test in `apps/api/tests/`.
  A change that replaces core behaviour (not a second path) may be on by default; record why in MASTER_PLAN and an ADR.
- Every refusal that touches a document writes a `denied` audit row. Every new route goes through `require()`.
- Anything sent to an AI provider goes through `llm_guard.py`.
- Sample data stays fictional ("Orion BPO Services (fictional)"); sample files are generated, not committed.

## Secrets
Never commit `secrets/`, `.env`, `apps/api/data/`, `*.key` or any API key. The master key never leaves `secrets/` on
the server it was made on; it is handed to the company owner once as the Recovery Kit. Do not paste keys into chat,
issues or PRs. gitleaks runs on every PR.

## Docs (owner rule, as in Invaq)
Every PR updates, in the same PR:
- [docs/MASTER_PLAN.md](docs/MASTER_PLAN.md) for tasks and decisions, and [docs/chat-log.md](docs/chat-log.md) for owner exchanges;
- [docs/LAUNCH_CHECKLIST.md](docs/LAUNCH_CHECKLIST.md) for anything to do before production, and
  [docs/OWNER_SETUP_GUIDE.md](docs/OWNER_SETUP_GUIDE.md) for any step only the owner can do;
- [CHANGELOG.md](CHANGELOG.md) (one entry under Unreleased);
- the owning doc from [docs/README.md](docs/README.md) (an ADR for a decision, DATA_MAP for new personal data, the
  OWASP review for a new control);
- `graphify update .` and the refreshed `graphify-out/GRAPH_REPORT.md` when code changed.
- the doc logs: after committing, `python scripts/doc_log.py` and commit the result as "Docs: refresh doc logs"
  (every md gets a Last updated line and a dated Log; a conflict inside a log block is fixed by re-running it).

## Style
Plain English, short sentences, no marketing claims we can't prove. Say what is not protected as clearly as what is.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:07 IST · Rename code identifiers to Vaqard (package, settings, workspace packages, image, service)
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
