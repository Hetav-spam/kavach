# Monorepo layout

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

pnpm workspaces + Turborepo, same shape as Invaq. One command runs every check: `pnpm turbo run lint typecheck test build`.

```
apps/
  api/                 Python 3.12, FastAPI (package @vaqard/api, wraps pytest/ruff for Turborepo)
    vaqard/            the server: one module per concern (see ARCHITECTURE.md › Module map)
    config/            roles.json, doc_types.json seeded on every start (INSERT OR IGNORE)
    scripts/           init_secrets.py (keygen), make_samples.py, load_demo.py, recover_key.py (offline Shamir rebuild)
    tests/             pytest: one file per feature or flag
  web/                 React + Vite + TypeScript (@vaqard/web)
    src/pages/         dashboard pages served at /app (hash routes)
    src/site/          public website, pre-rendered at build (flag `site`)
    public/            fonts, brand SVGs, icons
  mobile/              Capacitor shells: android/, ios/ (bundle apps/web; FLAG_SECURE / secure-layer capture block)
  desktop/             Tauri 2 shell for Windows, macOS, Linux (content protection)
control-plane/         Harkeswanen's control plane (outside the pnpm workspace, own CI; Python, PostgreSQL):
  control/             sign-up, Razorpay billing + GST invoices, Oracle provisioner, wake gate, credits, lifecycle,
                       staff console (templates/, static/)
  cellagent/           agent on every company server: signed licence, heartbeats, read-only gate, backups
  deploy/              control-plane compose (PostgreSQL, GlitchTip), initdb
  tests/               runs on SQLite and PostgreSQL
deploy/                docker-compose.prod.yml (adds Caddy), Caddyfile, oracle-cloud-init.yaml
docs/                  see docs/README.md (index and who updates what)
graphify-out/          knowledge graph report (graph.json not committed)
secrets/               git-ignored; master_key and redis_password created by keygen on the server
Dockerfile             one image: web build + API + Tesseract; read-only root, non-root user 10001
docker-compose.yml     keygen (one-shot) + redis (private network) + vaqard
.github/workflows/     ci.yml, codeql.yml, apps.yml (native builds); Dependabot config
```

`packages/` is not used yet: the API is Python, so shared TypeScript code has had no second consumer. Add a package
only when two apps need the same code (for example a future control plane sharing billing types with the web app).

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:08 IST · Docs: follow-up for PRs 28, 30 and 31 (control plane, passphrase kit)
- 2026-12-07 03:07 IST · Rename code identifiers to Vaqard (package, settings, workspace packages, image, service)
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
