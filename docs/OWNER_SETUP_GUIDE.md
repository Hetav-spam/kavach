# Owner setup guide

Every step only the owner (Harsh, for Harkeswanen) can do, because it needs a personal account, money, a signature or a
secret. Agents never do these; they add new ones here in the PR that creates them. Commands and exact settings live in
the linked runbook; tick progress in [LAUNCH_CHECKLIST.md](LAUNCH_CHECKLIST.md).

Rules: type secrets yourself straight into the server's `.env`; never paste a key into chat, email or a PR. Keep the
Recovery Kit and SSH keys offline.

## 1. The public install (vaqard.vaquah.in)
1. **Email sign-in codes (Resend).** Details: [runbooks/deploy.md › Email sign-in codes](runbooks/deploy.md).
   1. resend.com → API Keys → Create API key → Permission **Sending access**, Domain: the sending domain already
      verified there → Create, and copy the key (shown once).
   2. On the server: `sudo nano /opt/kavach/.env`, and set `KAVACH_SMTP_PASSWORD=<the key>` with the host, user and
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
