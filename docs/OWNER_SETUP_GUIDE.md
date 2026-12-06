# Owner setup guide: what Harsh needs to create for the control plane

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
| 11 | Approve prices before they go public (Starter Rs 49/44 + Rs 1,999; Business Rs 79/69 + Rs 2,499; Enterprise Rs 119/105; Enterprise Plus Rs 105/95; Always on Rs 1,799 / Rs 3,499; credit packs Rs 500 / 2,000 / 5,000) | — | `control/pricing.py` |
| 12 | Terms, privacy policy and DPA reviewed by a lawyer (sign-up asks to accept them) | — | website |

## Resend key for email sign-in codes on kavach/vaqard (asked 6 Dec)
1. resend.com → **Domains** → Add `vaqard.vaquah.in` (region: Mumbai if offered) → add only the DNS records Resend
   shows (TXT/MX for `send.vaqard` and the DKIM `resend._domainkey.vaqard`) at Hostinger → **Verify**.
2. **API keys** → Create → name `vaqard-server`, permission **Sending access**, domain `vaqard.vaquah.in` → copy once.
3. On the server: `sudo nano /opt/kavach/.env` and set
   `KAVACH_SMTP_HOST=smtp.resend.com`, `KAVACH_SMTP_PORT=587`, `KAVACH_SMTP_USER=resend`,
   `KAVACH_SMTP_PASSWORD=<the key>`, `KAVACH_SMTP_FROM=Vaqard <no-reply@vaqard.vaquah.in>`; add `email_otp` to
   `KAVACH_FEATURES`; then `docker compose -f docker-compose.yml -f deploy/docker-compose.prod.yml up -d`.
4. Make sure your admin account has an email address (People page), sign out and in from a private window: a code
   arrives.
