# Deploy the public install (vaqard.vaquah.in), ₹0/month

<!-- doc-log:updated -->_Last updated 2026-12-08 09:04 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

One Oracle Cloud Always Free server runs the normal Compose file plus Caddy for HTTPS. DNS stays at Hostinger: one
**A** record, so no other vaquah.in record changes. The vault starts **empty (production)**; first-run setup is locked
with a setup code you choose.

## 1. Server (Oracle Cloud, Always Free)
1. Sign up at cloud.oracle.com (card check only; Always Free resources are not charged). Home region: Mumbai.
2. Compute → Instances → Create: image **Ubuntu 24.04**, shape **VM.Standard.A1.Flex, 2 OCPU, 12 GB**.
   If Mumbai reports "out of capacity", retry later or pick another availability domain.
3. Advanced options → Management → paste [`deploy/oracle-cloud-init.yaml`](../../deploy/oracle-cloud-init.yaml) after
   replacing `GITHUB_TOKEN` (fine-grained, this repo only, Contents read-only) and `SETUP_CODE` (12+ characters).
4. Networking: make sure **Assign a public IPv4 address** is on before you create. With a brand-new VCN the switch can
   be greyed out; then the server boots without internet, cloud-init fails, and you must add an ephemeral IP later
   (Instance → Attached VNICs → IPv4 addresses → Edit) and re-run `/opt/kavach-bootstrap.sh` over SSH. Download the
   SSH private key here: Oracle shows it once.
   Then the subnet's Security list → ingress **TCP 80** and **TCP 443** from `0.0.0.0/0` (the default list may already allow them).
5. Note the instance's **public IP**. The first build takes about 10 minutes (`/var/log/kavach-bootstrap.log`).

## 2. DNS (Hostinger)
hPanel → Domains → vaquah.in → DNS / Nameservers → add record: **Type A, Name `vaqard`, Points to <public IP>, TTL 3600**.
Leave every other record as it is. Caddy gets the Let's Encrypt certificate once the record resolves.

## 3. Finish
1. Open https://vaqard.vaquah.in (website) and https://vaqard.vaquah.in/app (dashboard setup).
2. Enter the setup code, create the company and the first admin. Setup is refused after that, and refused entirely
   while `VAQARD_SETUP_CODE` is unset or shorter than 12 characters (no public sign-up).
   The admin is then asked to choose a passphrase, download the **recovery key** file sealed with it, and type back
   the last 8 characters of the key line; Vaqard never shows it again after that. To restore on a new server:
   `python scripts/open_kit.py <kit file> > secrets/master_key` (asks for the passphrase without showing it). Give the company that step, do not do it for them.
3. Delete the GitHub token on GitHub. Back up `/opt/kavach/secrets/master_key` somewhere offline: without it the
   vault cannot be decrypted. Copy it with `scp` from a machine you trust; never paste it into chat or email.

## Email sign-in codes
Sender (owner, 6 Dec, renamed with the product): **`no-reply-vaqard@vaquah.in`**. `vaquah.in` was added to Resend (Tokyo region, TLS enforced)
on 6 Dec with only Resend's records at Hostinger: DKIM TXT `resend._domainkey`, SPF TXT + MX on `send`, CNAME `rsend`.
The root's Hostinger mail (MX, SPF on `@`) and Invaq's `*.invaq` records are untouched.
1. (Done) Resend domain `vaquah.in` verified with the records above.
2. (Done) Hostinger DNS records added.
3. Resend → API Keys → create a **sending-only** key restricted to `vaquah.in`, straight into the server's `.env`.
4. On the server, add to `/opt/kavach/.env` (type the key yourself):
   `VAQARD_SMTP_HOST=smtp.resend.com`, `VAQARD_SMTP_USER=resend`, `VAQARD_SMTP_PASSWORD=<key>`,
   `VAQARD_SMTP_FROM=Vaqard <no-reply-vaqard@vaquah.in>`.
5. In the dashboard, give every account an email (People → Email), then run the update command below (email codes
   switch on by themselves once the SMTP settings are present). People → test email checks the setup. Sign in from a new browser to see the code arrive.

## Update
The server pulls with a read-only **deploy key** (`/root/.ssh/kavach_deploy`, listed in the repo's Settings → Deploy
keys as "kavach-prod server"), so no token is needed. One-time setup, already done on vaqard.vaquah.in: create the key
with `ssh-keygen -t ed25519`, add its `.pub` as a read-only deploy key, then
`git remote set-url origin git@github.com:Hetav-spam/vaqard.git` and
`git config core.sshCommand "ssh -i /root/.ssh/kavach_deploy -o StrictHostKeyChecking=accept-new"`.

Each update: `ssh ubuntu@<ip>`, then `cd /opt/kavach && sudo git pull --ff-only` and
`sudo docker compose -f docker-compose.yml -f deploy/docker-compose.prod.yml up -d --build --remove-orphans`. Data and the key stay.

### Auto-deploy on every merge (`.github/workflows/deploy.yml`)
When CI passes on a push to main, the Deploy workflow runs on the self-hosted runner (vaqard-ci) and SSHes to the
server with `~/.ssh/vaqard-deploy`, a key that lives only on the runner (not a GitHub secret). On the server that key
sits in `~ubuntu/.ssh/authorized_keys` as `restrict,command="sudo /usr/local/bin/vaqard-deploy" <key>`, so it can only
run [`deploy/vaqard-deploy.sh`](../../deploy/vaqard-deploy.sh): `git pull --ff-only` on main, `docker compose up -d
--build` with the files in `.compose-files`, prune old images. A lock stops two deploys overlapping. The workflow then
waits for `https://vaqard.vaquah.in/api/health`. Without the key on the runner the job skips with a notice.
Setup, test and switch-off: [OWNER_BABY_STEPS.md](../OWNER_BABY_STEPS.md) step A4b. Re-run by hand: Actions → Deploy →
Run workflow. If `deploy/vaqard-deploy.sh` changes, re-install it on the server (`sudo install -m 755
/opt/kavach/deploy/vaqard-deploy.sh /usr/local/bin/vaqard-deploy`).

### Signed image updates (once `release.yml` has run on main)
One-time on the server: install cosign (`https://github.com/sigstore/cosign/releases`, check its checksum) and run
`docker login ghcr.io -u <github user>` with a token that can only read packages. Then each update is
`cd /opt/kavach && sudo git pull --ff-only && sudo sh deploy/update.sh`. The script verifies that the image was signed
by this repo's release workflow on main, pins that exact digest in `.env` (`VAQARD_IMAGE`) and restarts without
building. To roll back, run `sudo sh deploy/update.sh sha-<full commit hash>` of an earlier commit on main.

### Two-factor after the first deploy with it
Admins are asked to scan a QR code with an authenticator app at their next sign-in and to save 10 backup codes.
A lost phone: another person with `people.manage` above them uses People → Reset 2FA.

<!-- doc-log:start -->
## Log

- 2026-12-08 09:04 IST · Auto-deploy vaqard.vaquah.in after green CI on main
- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:28 IST · Point repo URLs at Hetav-spam/vaqard after the repo rename
- 2026-12-07 03:07 IST · Rename code identifiers to Vaqard (package, settings, workspace packages, image, service)
- 2026-12-07 02:48 IST · Recovery kit sealed with an admin passphrase; deterministic vault test
- 2026-12-06 22:46 IST · Vaqard: accept VAQARD_* settings, domain vaqard.vaquah.in, docs renamed
- 2026-12-06 21:46 IST · Email sender: no-reply-kavach@vaquah.in (Resend domain + Hostinger records added)
- 2026-12-06 21:26 IST · Commercial hardening: one company and key per install, compulsory watermark, local Redis, guardrails
- 2026-12-05 12:52 IST · Docs: server updates use a read-only deploy key (#16)
- 2026-12-05 07:18 IST · Email sign-in codes, website polish, installable app (#15)
- 2026-12-05 05:52 IST · Deploy kit for kavach.vaquah.in; setup code; prices hidden; new README (#14)
<!-- /doc-log:end -->
