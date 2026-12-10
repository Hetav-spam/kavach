# Owner setup guide

<!-- doc-log:updated -->_Last updated 2026-12-10 12:29 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

Every step only the owner (Harsh, for Harkeswanen) can do, because it needs a personal account, money, a signature or a
secret. Agents never do these; they add new ones here in the PR that creates them. Commands and exact settings live in
the linked runbook; tick progress in [LAUNCH_CHECKLIST.md](LAUNCH_CHECKLIST.md).

**Step-by-step version of everything below:** [OWNER_BABY_STEPS.md](OWNER_BABY_STEPS.md). Hosting and onboarding plan: [ONBOARDING_PLAN.md](ONBOARDING_PLAN.md).

Rules: type secrets yourself straight into the server's `.env`; never paste a key into chat, email or a PR. Keep the
Recovery Kit and SSH keys offline.

## 1. The public install (vaqard.vaquah.in)
1. **Email sign-in codes (Resend).** Details: [runbooks/deploy.md › Email sign-in codes](runbooks/deploy.md).
   1. resend.com → API Keys → Create API key → Permission **Sending access**, Domain: the sending domain already
      verified there → Create, and copy the key (shown once).
   2. On the server: `sudo nano /opt/kavach/.env`, and set `VAQARD_SMTP_PASSWORD=<the key>` with the host, user and
      from lines given in the runbook. Save.
   3. Restart with the update command in the runbook. Email codes switch on by themselves once SMTP host and from are set.
   4. In the app, People → add your email to your account → send a test email. Then sign in from a private window:
      a 6-digit code should arrive.
2. **Recovery Kit.** After the next deploy, the admin sees the recovery key step once: download it, type back the last
   8 characters, and store it offline (printed in a safe and on an encrypted USB drive). Nobody can recover it later.
3. **Oracle housekeeping.** Reserve the public IP (Networking → Reserved public IPs) so a restart can't change it; keep
   the SSH key outside the repo folder.
4. **GitHub housekeeping (Hetav-spam account).** Delete the old fine-grained token used for the first bootstrap; turn on
   Dependabot alerts and security updates (Settings → Code security).
5. **Two-factor.** After the next deploy, scan the QR code with an authenticator app at sign-in and keep the 10 backup
   codes offline.
6. **Signed updates.** Create a GitHub token that can only read packages, then on the server install cosign and
   `docker login ghcr.io` with it; from then on update with `deploy/update.sh` ([deploy.md](runbooks/deploy.md)).
7. **Uptime alert.** Create a free UptimeRobot account and an HTTPS monitor on `https://vaqard.vaquah.in/api/health`
   every 5 minutes, keyword `"ok":true`, email alert to you.
8. **Demo video.** Re-record it with the updated recording tools (the terminal now hides the password).
9. **Demo leftovers.** Deactivate the finale demo accounts and reset the vault before any real company uses this install.

## 2. Before the first paying company
- **Prices:** approve the plan prices ([PRICING.md](PRICING.md)); until then they stay hidden on the website.
- **Legal:** a lawyer reviews Privacy, Terms, refund policy, the DPA template, the breach-kit templates and the
  [data map](compliance/DATA_MAP.md). Give a real security contact address for the disclosure page.
- **Company:** GST registration and a Razorpay account in Harkeswanen's name (owner, 6 Dec: Razorpay replaces BillDesk).
- **Oracle Pay As You Go** tenancy for customer servers (Mumbai, Hyderabad for backups) with a budget alert.
- **AI:** if cloud answers are offered, a Gemini API key with a monthly spend cap, owned by Harkeswanen.
- **VAPT** by an external tester before launch (ISO 27001 later).

## 3. Apps (only when wanted)
- Google Play: create the upload key and keep it offline, then the listing for `com.vaqard.app`
  ([runbooks/native-apps.md](runbooks/native-apps.md)).
- Apple Developer Program ($99/year) after first revenue, for iPhone/iPad and macOS notarisation.
- A Windows code-signing certificate before wide release.

## Done
- 5 Dec: Oracle server, Hostinger A record, deploy key, laptop demo set up and key backed up.
- 6 Dec: site moved to vaqard.vaquah.in; sending domain added to Resend with only Resend's DNS records at Hostinger.

## Control plane accounts (PR 30)

Each item says where to click and which setting it fills in `control-plane/deploy/control.env`. Nothing here is
typed by Claude: keys go straight from the provider's page into the server's env file.

| # | What | Where | Fills |
|---|---|---|---|
| 1 | Razorpay account for **Harkeswanen** (business PAN, GSTIN, bank account; KYC takes 1–3 days) | razorpay.com → Sign up | — |
| 2 | Test-mode API key, then live key after KYC | Razorpay → Account & Settings → API keys | `CP_RAZORPAY_KEY_ID`, `CP_RAZORPAY_KEY_SECRET` |
| 3 | Webhook to `https://cp.vaqard.vaquah.in/webhooks/razorpay` with a secret; events `payment.captured`, `order.paid`, `payment.failed` | Razorpay → Webhooks | `CP_RAZORPAY_WEBHOOK_SECRET` |
| 4 | Oracle tenancy upgraded to Pay As You Go (card), budget alert | cloud.oracle.com → Billing | — |
| 5 | Compartment, VCN/subnet, DNS zone, provisioner user + API key | [runbook §1](runbooks/control-plane.md) | `CP_OCI_*` |
| 6 | NS records for `vault.vaqard` at Hostinger (Oracle's four name servers) and A records for `cp.vaqard` and `errors.vaqard` | Hostinger → DNS | — |
| 7 | Resend: verify the sending domain, two **sending-only** API keys (control plane, company servers) | resend.com → Domains, API keys | `CP_SMTP_PASSWORD`, `CP_CELL_SMTP_PASSWORD` |
| 8 | GitHub fine-grained token, packages:read only | GitHub → Settings → Developer settings | `CP_REGISTRY_TOKEN` |
| 9 | Gemini API key with a spend cap (only used for companies that turn cloud AI on) | Google AI Studio | `CP_GEMINI_API_KEY` |
| 10 | Seller details for invoices: legal name, GSTIN, state code, address | — | `CP_SELLER_*` |
| 11 | Approve prices before they go public (approved 10 Dec: base price + each extra employee, see PRICING.md; Always on Rs 1,799 / Rs 3,499; credit packs Rs 500 / 2,000 / 5,000) | — | `control/pricing.py` |
| 12 | Terms, privacy policy and DPA reviewed by a lawyer (sign-up asks to accept them) | — | website |

### Resend key for email sign-in codes on kavach/vaqard (asked 6 Dec)
1. resend.com → **Domains** → Add `vaqard.vaquah.in` (region: Mumbai if offered) → add only the DNS records Resend
   shows (TXT/MX for `send.vaqard` and the DKIM `resend._domainkey.vaqard`) at Hostinger → **Verify**.
2. **API keys** → Create → name `vaqard-server`, permission **Sending access**, domain `vaqard.vaquah.in` → copy once.
3. On the server: `sudo nano /opt/kavach/.env` and set
   `VAQARD_SMTP_HOST=smtp.resend.com`, `VAQARD_SMTP_PORT=587`, `VAQARD_SMTP_USER=resend`,
   `VAQARD_SMTP_PASSWORD=<the key>`, `VAQARD_SMTP_FROM=Vaqard <no-reply@vaqard.vaquah.in>`; add `email_otp` to
   `VAQARD_FEATURES`; then `docker compose -f docker-compose.yml -f deploy/docker-compose.prod.yml up -d`.
4. Make sure your admin account has an email address (People page), sign out and in from a private window: a code
   arrives.

<!-- doc-log:start -->
## Log

- 2026-12-10 12:29 IST · Pricing: website, docs and costing for the one-rule plans
- 2026-12-07 20:46 IST · Docs: onboarding and hosting plan (test company on Always Free, paying companies provisioned on sign-up, site stays on Oracle)
- 2026-12-07 04:40 IST · Docs: owner baby steps for every remaining go-live task
- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:07 IST · Rename code identifiers to Vaqard (package, settings, workspace packages, image, service)
- 2026-12-06 23:41 IST · Docs: sync with merged PRs 22-26, cross-links, Razorpay replaces BillDesk
- 2026-12-06 23:32 IST · Control plane: pay-first provisioning, scale-to-zero wake gate, renewal lifecycle, staff console
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
