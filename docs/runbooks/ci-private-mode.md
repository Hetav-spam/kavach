# CI when the repo goes private (6 Dec 2026)

<!-- doc-log:updated -->_Last updated 2026-12-10 02:26 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

While the repo is **public**, GitHub's standard runners cost nothing and none of this applies. Made private at the
6 Dec pace (about 165 runs a day), the same workflows would cost about ₹24,000 a month
(`docs/research/costing/oracle_per_install.py`, section 6b of the production plan). One repo variable switches CI to
private mode (about ₹1,200 a month); with the variables unset, every workflow behaves exactly as before.

| What | Public (variables unset) | Private mode |
|---|---|---|
| Linux jobs (`ci.yml`, `control-plane.yml`, the signed main image in `release.yml`, tagged images in `release-images.yml`, Android and Linux desktop in `apps.yml`) | `ubuntu-latest` | our own runner, label from `LINUX_RUNNER` (the image is then built for ARM64, like the servers; Android's Gradle build runs in an x86-64 container under QEMU because aapt2 ships for x86-64 only) |
| CodeQL (`codeql.yml`) | every PR + weekly | off: code scanning on a private repo needs paid GitHub Code Security ($30 per committer a month, organisations only) |
| Python code scan | Bandit (high severity, high confidence) in CI's audit job | same, now the main code scan |
| iOS + Windows/macOS desktop (`apps.yml`) | every app change | release tags (`v*`) and manual runs only, still on GitHub's macOS/Windows machines (they fail while billing is off; a Mac or Windows self-hosted runner would take them) |
| Cancel-in-progress, path filters | unchanged | unchanged |

## Steps, in this order
1. **Make the repo private first.** Never point a public repo at a self-hosted runner: a pull request from a fork
   would run its code on our server.
2. Create the runner: a small Oracle Ampere VM in the Harkeswanen tenancy (Always Free shape is enough), Ubuntu,
   Docker installed (the control-plane tests start PostgreSQL as a service and CI builds the Docker image). Register
   it under GitHub → Settings → Actions → Runners → New self-hosted runner, with the label `kavach-linux`, and install
   it as a service. Keep it on its own VM with no access to company servers or the control plane.
3. GitHub → Settings → Secrets and variables → Actions → Variables:
   - `CI_MODE` = `private`
   - `LINUX_RUNNER` = `kavach-linux`
4. Open a small PR and check that CI, control plane and Bandit pass on the new runner.

## Undo
Delete both variables: everything goes back to GitHub-hosted runners and CodeQL on the next run.

<!-- doc-log:start -->
## Log

- 2026-12-10 02:26 IST · CI: run Android, Linux desktop, CodeQL and tagged images on our own runner
- 2026-12-09 10:46 IST · CI: build the signed main image on the self-hosted runner in private mode
- 2026-12-07 03:46 IST · Approved prices: under-50 Starter, Basic rename, costing re-check, CI private mode (#34)
<!-- /doc-log:end -->
