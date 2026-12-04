# Working on this repo

**Read [docs/MASTER_PROMPT.md](docs/MASTER_PROMPT.md) and [docs/MASTER_PLAN.md](docs/MASTER_PLAN.md) first.**
Update MASTER_PLAN.md whenever a task is added, started, finished or a decision is made. Log every owner exchange
(one line) in [docs/chat-log.md](docs/chat-log.md). Keep [docs/FINALE_CHECKLIST.md](docs/FINALE_CHECKLIST.md) current:
tick items only when done and verified. **Keep [docs/LAUNCH_CHECKLIST.md](docs/LAUNCH_CHECKLIST.md) current** (owner rule, as Invaq):
every PR that creates something to do before production adds it there.

- **Production, not prototype** (owner, 4 Dec): no placeholders or demo-only paths outside `KAVACH_SEED_DEMO=1`.
  One install per company. Ponytail is enabled in `.claude/settings.json`.

- Smallest complete change, reuse first, no speculative code; never weaken encryption, the role gate or the audit log.
  Feature work must not touch `crypto.py` or `audit.py` unless that is the feature.
- New behaviour for the final round goes behind a `KAVACH_FEATURES` flag (off by default) with a test in `apps/api/tests/`.
- Before pushing: `pnpm turbo run lint typecheck test build` (needs the apps/api venv on PATH, see README).
- Open a pull request against `main` after pushing a branch.
- Never commit secrets: `secrets/`, `.env`, `apps/api/data/` are git-ignored. The master key never leaves `secrets/`.
- Sample documents are generated (`apps/api/kavach/samples_gen.py`, deterministic) on first start or in the Docker build;
  they are not committed. Sample data stays fictional (company "Orion BPO Services (fictional)").
- Repo lives on the **Hetav-spam** GitHub account (private). Don't push to other accounts.

## graphify (repo knowledge graph)
`graphify-out/` holds a knowledge graph of this repo (code via AST + docs). Start there before broad grepping:
- Overview: [graphify-out/GRAPH_REPORT.md](graphify-out/GRAPH_REPORT.md).
- Scoped answers: `graphify query "<question>"`, `graphify path "<A>" "<B>"`, `graphify explain "<concept>"`.
  Install: `uv tool install graphifyy` (or `pip install graphifyy`).
- `graph.json` is not committed (size); run `graphify update .` after cloning and after changing code, and commit the
  refreshed `GRAPH_REPORT.md` with the change.
