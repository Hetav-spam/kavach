# Runbook: control plane (deploy, operate, recover)

Code: [control-plane/](../../control-plane/README.md). Decisions: [ADR 0001–0006](../adr/README.md).

## 1. One-time Oracle setup (Harkeswanen tenancy, Pay As You Go)
1. Upgrade the tenancy to Pay As You Go; home region **Mumbai** (ap-mumbai-1). Set a budget alert.
2. Identity → Compartments: create `vaqard-companies` (each company gets a child compartment automatically).
3. Networking: one VCN `vaqard` in `vaqard-companies` with a public subnet; security list ingress only TCP 80, 443 and
   UDP 443 from 0.0.0.0/0 (no SSH from the internet). Note the subnet OCID.
4. Compute → Images: note the OCID of the latest Canonical Ubuntu 24.04 **aarch64** image in Mumbai, and an
   availability domain name (e.g. `xyz:AP-MUMBAI-1-AD-1`).
5. DNS: create a public zone `vault.vaqard.vaquah.in` in OCI DNS. At Hostinger add **NS records** for
   `vault.vaqard` pointing to the four Oracle name servers shown (nothing else in vaquah.in changes).
6. Identity: a user `vaqard-provisioner` in a group with this policy (and nothing more):
   ```
   Allow group vaqard-provisioners to manage compartments in compartment vaqard-companies
   Allow group vaqard-provisioners to manage instance-family in compartment vaqard-companies
   Allow group vaqard-provisioners to manage public-ips in compartment vaqard-companies
   Allow group vaqard-provisioners to use virtual-network-family in compartment vaqard-companies
   Allow group vaqard-provisioners to manage dns in compartment vaqard-companies
   ```
   Add an API key for that user; save `config` and the private key as `deploy/secrets/oci/` on the control-plane
   server (`key_file=/srv/secrets/oci/oci_api_key.pem` inside `config`).

## 2. Deploy the control plane
On a small server (Oracle Always Free Arm is enough to start), with DNS `cp.vaqard.vaquah.in` and
`errors.vaqard.vaquah.in` pointing to it:
```bash
git clone <repo> && cd <repo>/control-plane/deploy
mkdir -p secrets && openssl rand -hex 24 > secrets/pg_password && chmod 600 secrets/pg_password
cp control.env.example control.env && cp glitchtip.env.example glitchtip.env && chmod 600 *.env
# fill in both files (database URLs use the pg_password), then:
docker compose up -d --build
docker compose run --rm web python -m control.cli signing-key      # back up secrets/signing_key.pem offline
docker compose run --rm web python -m control.cli create-staff you@harkeswanen.in "Your Name" owner
```
Open `https://errors.vaqard.vaquah.in`, create the first GlitchTip user (registration is then closed), an
organisation and two projects (`control-plane`, `company-servers`); put their DSNs in `control.env` and
`docker compose up -d` again.

Razorpay: Dashboard → Webhooks → `https://cp.vaqard.vaquah.in/webhooks/razorpay`, events `payment.captured`,
`order.paid`, `payment.failed`, a long random secret (= `CP_RAZORPAY_WEBHOOK_SECRET`). Test mode keys first.

Images: tag a release (`git tag v1.0.0 && git push --tags`); the Release images workflow pushes
`vaqard`, `vaqard-cell-agent` and `vaqard-control` to GHCR. Create a fine-grained token with **packages:read** only
for `CP_REGISTRY_TOKEN`.

## 3. First real company (test mode end to end)
1. Sign up at `/signup` with Razorpay test keys; pay with a test UPI id.
2. Staff console → the company shows `provisioning`; the worker log shows compartment → instance → IP → DNS.
3. About 10 minutes later the owner gets "Your vault is ready" with the one-time setup code.
4. Measure the wake time: stop the VM from the console's company page (or wait for evening), open `/w/<workspace>`.

## 4. Everyday operations
| Task | How |
|---|---|
| Customer disputes a charge / bank delay | Staff → company → **Hold lifecycle** (support/owner). Release when settled |
| Goodwill after an outage | Staff → company → **Extend paid period** (owner role, 1–90 days, note required) |
| Add or correct credits | Staff → company → **Adjust credits** (finance/owner, note required; ledger keeps both rows) |
| Customer asks to delete now | Owner does it on the billing page (types the company name) |
| Provisioning errors | Dashboard → Provisioning errors (error text from Oracle); "out of host capacity" retries every minute; after 30 tries an email goes to `CP_ALERT_EMAIL` |
| Run the lifecycle job now | `docker compose run --rm web python -m control.cli lifecycle` |
| Remove a staff member | `python -m control.cli deactivate-staff email` (ends their sessions) |
| Verify a deletion certificate | Public key at `https://cp.vaqard.vaquah.in/.well-known/vaqard-signing-key.pem`; `control.signing.verify(token, pem)` |

## 5. Backups and recovery
- Nightly: `docker compose exec postgres pg_dump -U control control | age -r <harkeswanen-age-key> > control-$(date +%F).sql.age`,
  upload to Object Storage (Hyderabad), keep 35 days. Restore drill once a quarter.
- Keep offline copies of `secrets/signing_key.pem`, `secrets/oci/` and `control.env`.
- If the control plane is down: running company servers keep working; sleeping ones can't be woken until it is back;
  licences stay valid 14 days.
