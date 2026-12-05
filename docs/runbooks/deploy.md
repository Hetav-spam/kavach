# Deploy the public install (kavach.vaquah.in), ₹0/month

One Oracle Cloud Always Free server runs the normal Compose file plus Caddy for HTTPS. DNS stays at Hostinger: one
**A** record, so no other vaquah.in record changes. The vault starts **empty (production)**; first-run setup is locked
with a setup code you choose.

## 1. Server (Oracle Cloud, Always Free)
1. Sign up at cloud.oracle.com (card check only; Always Free resources are not charged). Home region: Mumbai.
2. Compute → Instances → Create: image **Ubuntu 24.04**, shape **VM.Standard.A1.Flex, 2 OCPU, 12 GB**.
   If Mumbai reports "out of capacity", retry later or pick another availability domain.
3. Advanced options → Management → paste [`deploy/oracle-cloud-init.yaml`](../../deploy/oracle-cloud-init.yaml) after
   replacing `GITHUB_TOKEN` (fine-grained, this repo only, Contents read-only) and `SETUP_CODE` (12+ characters).
4. Networking → the instance's subnet → Security list → add ingress **TCP 80** and **TCP 443** from `0.0.0.0/0`.
5. Note the instance's **public IP**. The first build takes about 10 minutes (`/var/log/kavach-bootstrap.log`).

## 2. DNS (Hostinger)
hPanel → Domains → vaquah.in → DNS / Nameservers → add record: **Type A, Name `kavach`, Points to <public IP>, TTL 3600**.
Leave every other record as it is. Caddy gets the Let's Encrypt certificate once the record resolves.

## 3. Finish
1. Open https://kavach.vaquah.in (website) and https://kavach.vaquah.in/app (dashboard setup).
2. Enter the setup code, create the company and the first admin. Setup is refused after that.
3. Delete the GitHub token on GitHub. Back up `/opt/kavach/secrets/master_key` somewhere offline.

## Update
`ssh ubuntu@<ip>`, then `cd /opt/kavach && git pull` (with a fresh read-only token) and
`sudo docker compose -f docker-compose.yml -f deploy/docker-compose.prod.yml up -d --build`. Data and the key stay.
