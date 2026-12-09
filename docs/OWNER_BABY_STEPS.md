# Owner baby steps: every task left before and after go-live

<!-- doc-log:updated -->_Last updated 2026-12-09 00:19 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

Every remaining owner task, one click or command at a time, in the order to do them. The short version, with the
reasons, is in [OWNER_SETUP_GUIDE.md](OWNER_SETUP_GUIDE.md). Tick progress in [LAUNCH_CHECKLIST.md](LAUNCH_CHECKLIST.md).

**When to do each part**
- **Today (A1–A7):** finishes the switch to Vaqard on vaqard.vaquah.in.
- **Before the first customer (B1–B7).**
- **Can wait (C1–C4).**

**Three rules for every step**
- Never paste a key, password or link from these steps into a chat, email or PR. The commands below ask for secrets
  with the typing hidden and send them straight to the server.
- "Terminal" means the Terminal app on your Mac. Press Cmd + Space, type `Terminal`, then press Enter. Paste each
  command block in whole and press Enter.
- If a command prints `Permission denied` or `Could not resolve`, stop and send the last 5 lines to Claude. Those
  lines never contain a secret.

---

## A. Today

### A1. Make the repo private
1. Open https://github.com/Hetav-spam/vaqard while signed in as **Hetav-spam**.
2. Click **Settings**, the gear icon in the top bar.
3. Stay on **General** and scroll to the bottom, to **Danger Zone**.
4. Click **Change visibility** → **Change to private**. Tick the "I want to make this repository private" boxes and
   click the red button. GitHub may ask for your password or a passkey.
5. Check: the repo name now shows a **Private** badge.

From now on CI uses your free private allowance, 2,000 minutes a month, which runs out in about half a day at the
current pace. A2 moves CI to your own free Oracle machine. Until A2 is done, expect CI to stop part-way through the
month. Nothing is billed unless you have set a spending limit.

### A2. Move CI to your own runner (the CI_MODE switch)
This step needs a second free Oracle machine. Do A2 only once A1 is done: never point a public repo at your own
runner.

**Create the runner machine**
1. Go to https://cloud.oracle.com and sign in.
2. Click ☰ → **Compute** → **Instances** → **Create instance**.
3. Name: `vaqard-ci`.
4. Image: **Change image** → **Canonical Ubuntu 24.04**.
5. Shape: **Change shape** → **Ampere** → `VM.Standard.A1.Flex`, 1 OCPU, 6 GB. This is Always Free.
6. Networking: keep the defaults, with **Assign a public IPv4 address** on.
7. SSH keys: **Generate a key pair for me** → **Save private key**. The file lands in Downloads.
8. Click **Create**. Wait until the status turns green (**Running**), then copy the **Public IP address**.
9. In Terminal, move the new key and connect. Replace `KEYFILE` with the downloaded file's name and `IP` with the
   address:
   ```
   mv ~/Downloads/KEYFILE ~/.ssh/vaqard-ci.key && chmod 600 ~/.ssh/vaqard-ci.key
   ssh -i ~/.ssh/vaqard-ci.key ubuntu@IP
   ```
   Type `yes` if asked "Are you sure you want to continue connecting".
10. On the machine, install Docker:
    ```
    sudo apt-get update && sudo apt-get install -y docker.io && sudo usermod -aG docker ubuntu && exit
    ```

**Register it with GitHub**
1. Open https://github.com/Hetav-spam/vaqard/settings/actions/runners and click **New self-hosted runner**.
2. Choose **Linux** and **ARM64**.
3. Connect again with `ssh -i ~/.ssh/vaqard-ci.key ubuntu@IP`. Paste the **Download** commands GitHub shows, one line
   at a time.
4. Paste the **Configure** command (`./config.sh --url … --token …`). Press Enter to accept the defaults, except:
   when it asks for **additional labels**, type `kavach-linux`.
5. Install it as a service so it survives restarts:
   ```
   sudo ./svc.sh install && sudo ./svc.sh start && exit
   ```
6. Check: back on the GitHub Runners page, the runner shows **Idle** with a green dot.

**Flip the switch**
1. Open https://github.com/Hetav-spam/vaqard/settings/variables/actions.
2. Click **New repository variable**, set Name `CI_MODE` and Value `private`, then click **Add variable**.
3. Click **New repository variable** again, set Name `LINUX_RUNNER` and Value `kavach-linux`, then click **Add
   variable**.
4. Tell Claude "check CI on the runner". A small PR will confirm it works.

To undo, delete both variables.

### A3. Move the SSH key out of Downloads and make a shortcut
In Terminal:
```
mkdir -p ~/.ssh && chmod 700 ~/.ssh
mv ~/Downloads/ssh-key-2026-12-05.key ~/.ssh/vaqard-oracle.key && chmod 600 ~/.ssh/vaqard-oracle.key
printf 'Host vaqard\n  HostName 137.23.53.121\n  User ubuntu\n  IdentityFile ~/.ssh/vaqard-oracle.key\n' >> ~/.ssh/config
ssh vaqard 'echo connected'
```
1. The last line should print `connected`. Type `yes` first if it asks.
2. If a copy of the key also sits in your Kavach or Vaqard project folder, drag that copy to the Trash in Finder and
   empty the Trash.

From here on, `ssh vaqard` is enough to reach the server.

### A4. Redeploy vaqard.vaquah.in (turns the site from Kavach into Vaqard)
**Read first:** at your next admin sign-in you get the one-time Recovery Kit step (A5). Have 15 quiet minutes, your
phone and a USB drive ready.

In Terminal:
```
ssh vaqard 'set -e; cd /opt/kavach; sudo git remote set-url origin git@github.com:Hetav-spam/vaqard.git; sudo git pull --ff-only; F="-f docker-compose.yml -f deploy/docker-compose.prod.yml"; if [ "$(awk "/MemAvailable/{print int(\$2/1024)}" /proc/meminfo)" -ge 2048 ]; then F="$F -f deploy/docker-compose.clamav.yml"; echo "ClamAV on"; else echo "ClamAV skipped: under 2 GB free RAM"; fi; echo "$F" | sudo tee .compose-files >/dev/null; sudo rm -f /opt/kavach-bootstrap.sh; sudo docker compose $F up -d --build --remove-orphans; sudo docker compose $F ps'
```
1. It takes 5–10 minutes. The last lines should list `vaqard` as `running` or `healthy`.
2. Open https://vaqard.vaquah.in in a private window (Cmd + Shift + N in Chrome). It should now say **Vaqard**.

The command also deletes the old bootstrap file that held the deleted GitHub token. The malware scan turns on only
when the server has 2 GB of free RAM. Without it, uploads still work but aren't scanned.

**The restart command.** Later steps say "restart". This is the command; save it in Notes:
```
ssh vaqard 'cd /opt/kavach && F=$(cat .compose-files 2>/dev/null || echo "-f docker-compose.yml -f deploy/docker-compose.prod.yml") && sudo docker compose $F up -d && sudo docker compose $F ps'
```

### A4b. Turn on auto-deploy (every merge to main goes live by itself)
After this, nobody runs A4 again: when CI passes on main, the runner on vaqard-ci logs in to the server with its own
key and runs one fixed command (pull main, rebuild). That key can do nothing else, and it never goes into GitHub.
Do A4 first. Step 1 pulls the latest main itself, so it also works if A4 ran before auto-deploy was merged.

1. In Terminal on your Mac (one command; it makes the key on vaqard-ci and binds it on the server):
```
PUB=$(ssh -i ~/.ssh/vaqard-ci.key ubuntu@130.210.61.207 'test -f ~/.ssh/vaqard-deploy || ssh-keygen -q -t ed25519 -N "" -C vaqard-ci-deploy -f ~/.ssh/vaqard-deploy; cat ~/.ssh/vaqard-deploy.pub') && ssh vaqard "cd /opt/kavach && sudo git pull --ff-only && sudo install -m 755 deploy/vaqard-deploy.sh /usr/local/bin/vaqard-deploy && echo 'restrict,command=\"sudo /usr/local/bin/vaqard-deploy\" $PUB' >> ~/.ssh/authorized_keys && echo bound"
```
   It should print `bound`.
2. Test it (this runs a real deploy, 5–10 minutes):
```
ssh -i ~/.ssh/vaqard-ci.key ubuntu@130.210.61.207 'ssh -T -i ~/.ssh/vaqard-deploy -o StrictHostKeyChecking=accept-new ubuntu@vaqard.vaquah.in'
```
   The last line should be `deployed <commit>`. If it hangs and says "Connection timed out", the server's firewall
   blocks vaqard-ci: Oracle → kavach-prod → Subnet → Security list → Add ingress rule: source `130.210.61.207/32`,
   TCP, port 22. Then run the test again.
3. Tell Claude "auto-deploy on". From then on, every merge is live about 10 minutes after CI goes green
   (GitHub → Actions → Deploy shows each run).

To turn it off: on vaqard-ci run `rm ~/.ssh/vaqard-deploy` (the Deploy job then skips), or delete the
`restrict,command=...` line from `~/.ssh/authorized_keys` on the server.

### A5. First admin sign-in: Recovery Kit
1. Open https://vaqard.vaquah.in/app in a private window and sign in with your admin account.
   - If you have only ever used a shared demo admin login: go to **People** → **Add person**, create yourself with
     role **Admin** and your real email, sign out, and sign in as yourself. Do this whole step as yourself.
2. The **Recovery key** screen appears once.
   1. Choose a passphrase of 12+ characters, for example four random words plus a number. Write it on paper now.
   2. Click **Download**. A file `vaqard-recovery-key-….txt` lands in Downloads.
   3. Type the **last 8 characters** shown, and confirm.
3. Store the kit offline, today:
   1. Copy the `.txt` file to an encrypted USB drive. To encrypt one in Finder: right-click the drive → **Encrypt**.
   2. Print the file once and put the printout in a safe place.
   3. Keep the passphrase **separate** from the file, for example on paper in a different place, or in your password
      manager.
   4. Drag the file from Downloads to the Trash and empty the Trash.

The kit is the offline copy of the master key. Nobody, Claude included, can show it again. With the kit and its
passphrase you can rebuild the server from a backup (B2).

### A6. Remove the demo accounts and turn on two-factor
1. In the app, go to **People**. For each of `emp.riya`, `emp.arjun`, `hr.ops`, `hr.fin`, `admin2`, and any other
   shared demo login that isn't you: click the account → **Deactivate** → confirm. Don't deactivate yourself.
2. In Terminal, switch demo mode off and stop exempting admins from two-factor:
   ```
   ssh vaqard 'cd /opt/kavach && sudo sed -i "/^\(VAQARD\|KAVACH\)_SEED_DEMO=/d;/^\(VAQARD\|KAVACH\)_ADMIN_2FA=0/d" .env && echo VAQARD_SEED_DEMO=0 | sudo tee -a .env >/dev/null'
   ```
3. Run the **restart command** from A4.
4. Sign in again. You'll now see a **QR code**.
   1. On your phone, open an authenticator app: Google Authenticator, Microsoft Authenticator or 1Password.
   2. Tap **+** → **Scan QR code** and scan the code.
   3. Type the 6-digit code the app shows.
   4. Write the **10 backup codes** on paper and keep them with the Recovery Kit printout. Each one works once if you
      lose your phone.

### A7. Email sign-in codes (Resend key)
1. Open https://resend.com in a private window and sign in with the account that lists **vaquah.in** under
   **Domains**. Chrome is signed in to the invaq account, which is the wrong one.
2. Go to **API Keys** → **Create API key**.
3. Fill in: Name `vaqard-server`, Permission **Sending access**, Domain `vaquah.in`. Click **Add**.
4. Click the copy icon next to the key. It is shown only once; don't close the window yet.
5. In Terminal, paste the key when asked. You won't see it as you type:
   ```
   printf 'Resend key: '; read -rs K; echo
   ssh vaqard 'cd /opt/kavach && sudo sed -i "/^VAQARD_SMTP_/d;/^KAVACH_SMTP_/d" .env && sudo tee -a .env >/dev/null' <<EOF
   VAQARD_SMTP_HOST=smtp.resend.com
   VAQARD_SMTP_PORT=587
   VAQARD_SMTP_USER=resend
   VAQARD_SMTP_PASSWORD=$K
   VAQARD_SMTP_FROM=Vaqard <no-reply-vaqard@vaquah.in>
   EOF
   unset K
   ```
6. Run the **restart command** from A4.
7. In the app, go to **People** → your account. Add your email if it's empty, then click **Send test email**. The email
   should arrive within a minute.
8. Sign out, then sign in from a new private window. A 6-digit code should arrive by email.

---

## B. Before the first customer

### B1. Off-server nightly backup (Oracle bucket and timer)
1. At https://cloud.oracle.com, check the region at the top right matches the server's region.
2. Click ☰ → **Storage** → **Buckets** → **Create bucket**.
   1. Name `vaqard-backups`, tier **Standard**, encryption **Oracle-managed keys**.
   2. Click **Create**.
3. Open the bucket and click **Retention rules** → **Create rule**.
   1. Name `keep-35-days`, duration **35 days**, **Time-bound**.
   2. Click **Create**.
   3. Uploaded backups now can't be changed or deleted for 35 days, even by someone who breaks into the server.
4. Click **Lifecycle policy rules** → **Create rule**.
   1. Name `delete-after-90`, action **Delete**, **90 days**.
   2. Click **Create**.
5. Click **Pre-authenticated requests** → **Create pre-authenticated request**.
   1. Target **Bucket**, access **Permit object writes**, object listing **off**, expiry **one year from today**.
   2. Click **Create**.
   3. Copy the URL, which ends in `/o/`. It is shown once.
   4. Add a calendar reminder for 11 months from now: "Renew Vaqard backup link".
6. In Terminal, paste the URL when asked:
   ```
   printf 'Backup link: '; read -rs P; echo
   ssh vaqard 'cd /opt/kavach && sudo sed -i "/^BACKUP_PAR_URL=/d;/^BACKUP_ID=/d" .env && sudo tee -a .env >/dev/null' <<EOF
   BACKUP_PAR_URL=$P
   BACKUP_ID=vaqard.vaquah.in
   EOF
   unset P
   ```
7. Install the nightly timer and run the first backup now:
   ```
   ssh vaqard 'set -e; cd /opt/kavach; sudo mkdir -p backup-tmp; sudo chown 10001 backup-tmp; sudo docker compose -f docker-compose.yml -f deploy/docker-compose.prod.yml -f deploy/docker-compose.backup.yml build backup; sudo cp deploy/systemd/vaqard-backup.* /etc/systemd/system/; sudo systemctl daemon-reload; sudo systemctl enable --now vaqard-backup.timer; sudo systemctl start vaqard-backup.service; sudo journalctl -u vaqard-backup.service -n 20 --no-pager'
   ```
8. Check:
   - The output ends with `backup ... uploaded (... bytes), N audit checkpoints copied`.
   - In the bucket, **Objects** shows `vaqard.vaquah.in/<time>.vbk` and `vaqard.vaquah.in/checkpoints/<time>.json`.

This also covers the audit checkpoint copies: each night's run uploads them next to the backup.

### B2. Restore drill (prove the backup works)
Do this once now, then once every quarter. It needs Docker Desktop on the Mac. If you don't have it, install it from
https://www.docker.com/products/docker-desktop and open it once.
1. In the bucket → **Objects**, open `vaqard.vaquah.in/`. For the newest `.vbk` file, click **⋮** → **Download**. Do
   the same for the newest file in `checkpoints/`.
2. In Terminal, get the code and build what the drill needs. This takes about 10 minutes:
   ```
   cd ~ && git clone git@github.com:Hetav-spam/vaqard.git vaqard-drill && cd vaqard-drill
   docker compose build vaqard
   BACKUP_PAR_URL=unused docker compose -f docker-compose.yml -f deploy/docker-compose.backup.yml build backup
   python3 -m venv .venv && .venv/bin/pip install -q -r apps/api/requirements.txt
   ```
   If `git clone` fails with Permission denied, Claude can help add your Mac's GitHub key.
3. Plug in the USB drive with the Recovery Kit. Turn the kit back into the key; it asks for the passphrase without
   showing it. Replace `USB` and the kit file name with yours:
   ```
   .venv/bin/python apps/api/scripts/open_kit.py /Volumes/USB/vaqard-recovery-key-XXXX.txt > master_key
   ```
4. Run the drill. Replace both file names with the two you downloaded:
   ```
   BACKUP_ID=vaqard.vaquah.in sh deploy/restore-drill.sh ~/Downloads/TIME.vbk ~/Downloads/TIME.json --key master_key
   ```
5. Check: it prints that every document decrypted, the audit chain and checkpoints are valid, and how long it took.
6. Delete the key file and the downloads:
   ```
   rm -P master_key ~/Downloads/*.vbk && cd ~
   ```
7. Tell Claude the date and the time it took, and it will log the drill in the checklist.

### B3. Uptime alert (UptimeRobot)
1. Open https://uptimerobot.com → **Register for FREE**. Sign up with your email and confirm the email.
2. In the dashboard, click **+ New monitor**.
3. Fill in:
   - Monitor type: **Keyword**
   - Friendly name: `Vaqard health`
   - URL: `https://vaqard.vaquah.in/api/health`
   - Keyword: `"ok":true`, with alert when the keyword is **not exists**
   - Interval: **5 minutes**
   - Alert contact: your email, ticked
4. Click **Create monitor**. Within 5 minutes it should show **Up** in green.

If you'd rather not click, sign in and tell Claude "set up the monitor". It can do steps 2–4 in Chrome.

### B4. Razorpay account, KYC and keys
**Fuller version:** [RAZORPAY_SETUP.md](RAZORPAY_SETUP.md) has all 30 Razorpay steps, including international
cards and the reviewer test account. Follow it where the two differ.

Razorpay checks the website during KYC. Before you start, make sure the live site shows Privacy, Terms, Refund
policy, Contact and prices (see B7, then ask Claude to publish the prices).
1. Open https://dashboard.razorpay.com/signup and sign up with the **Harkeswanen** business email.
2. **Activate account** form:
   - Business type, as registered
   - Business PAN and the authorised signatory's PAN
   - GSTIN, if you have it (B7)
   - Business address
   - The bank account in Harkeswanen's name
   - Website `https://vaqard.vaquah.in`
   - Category: Software / SaaS
3. Upload the documents it asks for and click **Submit**. KYC takes 1–3 working days; Razorpay emails you.
4. While you wait, get the test keys:
   1. Turn on **Test mode** with the toggle at the top.
   2. Go to **Account & Settings** → **API keys** → **Generate test key**.
   3. Keep the window open. The secret goes straight into the control plane's settings file in B5, never into chat.
5. Request **Subscriptions**: go to **Account & Settings** → **Products** (or the **Subscriptions** menu) →
   **Activate** or **Request access**. This is for UPI AutoPay renewals.
6. After KYC is approved: switch off Test mode, then **API keys** → **Generate live key**. It goes in the same place
   as in step 4.
7. The webhook is set up in B5 step 9, once the control plane is running.

### B5. Control plane (sign-up, payments, servers per company) with GlitchTip

**Quick path, stage 1 (about 30 minutes): billing server live in Razorpay test mode.** Sign-up, payments, invoices,
the staff console and Leads work after this. Creating company servers waits for steps 1–5 below (Oracle Pay As You
Go). Have ready: Razorpay test Key ID + secret (RAZORPAY_SETUP.md step 14), a Resend API key named `vaqard-control`
(resend.com → API keys → Create, **Sending access**), and your GST state code.
1. **Server**: Oracle → ☰ → **Compute** → **Instances** → **Create instance**. Name `vaqard-cp`, image **Canonical
   Ubuntu 24.04**, shape **Ampere** `VM.Standard.A1.Flex` with 1 OCPU and 6 GB (Always Free). Networking: pick the
   **same VCN and public subnet as the `kavach` server** (ports 80 and 443 are already open there), public IPv4 on.
   SSH keys: **Generate a key pair for me** → **Save private key**. Click **Create**, wait for **Running**, copy the
   **Public IP address**.
2. **DNS**: Hostinger → **Domains** → `vaquah.in` → **DNS / Nameservers** → **Add record** twice: type **A**, name
   `cp.vaqard`, points to the IP; type **A**, name `errors.vaqard`, same IP. TTL default.
3. **SSH name**: in Terminal (replace `KEYFILE` and `IP`):
   ```
   mv ~/Downloads/KEYFILE ~/.ssh/vaqard-cp.key && chmod 600 ~/.ssh/vaqard-cp.key
   printf 'Host vaqard-cp\n  HostName IP\n  User ubuntu\n  IdentityFile ~/.ssh/vaqard-cp.key\n' >> ~/.ssh/config
   ssh vaqard-cp 'echo connected'
   ```
4. **Webhook secret**: run `openssl rand -hex 32` and keep the line in Notes for steps 5 and 6.
5. **Setup script** (needs PR 47 merged, so the website server has the script; it asks for the values above with the typing hidden):
   ```
   ssh vaqard 'cat /opt/kavach/control-plane/deploy/cp-setup.sh' | ssh vaqard-cp 'cat > cp-setup.sh'
   ssh -t vaqard-cp 'sudo bash cp-setup.sh'
   ```
   1. It prints a GitHub **deploy key** (a public key, safe to share). Add it at
      https://github.com/Hetav-spam/vaqard/settings/keys → **Add deploy key**, title `vaqard-cp`, write access
      **off**, or send the line to Claude to add. Press Enter.
   2. Answer the questions. Enter skips one; run the script again later to fill it.
   3. At the end, a staff console setup link is emailed to you: open it, scan the QR code with your authenticator app
      and set a password.
6. **Razorpay webhook** (test mode): RAZORPAY_SETUP.md step 17 with the line from step 4.
7. **Check**: https://cp.vaqard.vaquah.in/healthz shows `{"ok":true}`, then do the test purchase (RAZORPAY_SETUP.md
   step 18).
8. **Leads link** to the website, without showing the secret on screen:
   ```
   ssh vaqard-cp 'sudo grep ^CP_LEADS_SECRET= /opt/vaqard-cp/control-plane/deploy/control.env' | sed 's/^CP_/VAQARD_/' | ssh vaqard 'sudo tee -a /opt/kavach/.env >/dev/null'
   ssh vaqard 'echo VAQARD_LEADS_URL=https://cp.vaqard.vaquah.in/hooks/lead | sudo tee -a /opt/kavach/.env >/dev/null'
   ```
   Then add `contact_sales` to `VAQARD_FEATURES=` and set `VAQARD_SALES_EMAIL=` with `ssh -t vaqard 'sudo nano
   /opt/kavach/.env'`, and run the **restart command**.
9. **Back up** the signing key to the encrypted USB:
   `ssh vaqard-cp 'sudo cat /opt/vaqard-cp/control-plane/deploy/secrets/signing_key.pem' > /Volumes/<USB>/vaqard-cp-signing_key.pem`
10. Tell Claude "billing server is up". It switches the website buttons to **Buy now** (RAZORPAY_SETUP.md step 28).

**Full setup (stage 2):** steps 1–10 below add Oracle Pay As You Go, so paid sign-ups get their own server.
This is the biggest step. Budget an afternoon, or do steps 1–4 and let Claude walk you through the rest live.
1. **Oracle Pay As You Go**:
   1. Click ☰ → **Billing & Cost Management** → **Upgrade and manage payment** → **Upgrade to Pay As You Go**, and add
      the card.
   2. Then click **Budgets** → **Create budget**: ₹2,000 a month, with an email alert at 80%.
2. **Compartment**: click ☰ → **Identity & Security** → **Compartments** → **Create compartment**, name
   `vaqard-companies`.
3. **Network**: click ☰ → **Networking** → **Virtual cloud networks** → **Start VCN wizard** → **Create VCN with
   Internet Connectivity**.
   1. Name `vaqard`, in `vaqard-companies`.
   2. When it's done, open the public subnet's **Security list**.
   3. Delete the SSH (port 22) rule.
   4. Add ingress rules for TCP 80, TCP 443 and UDP 443 from `0.0.0.0/0`.
4. **DNS**: click ☰ → **Networking** → **DNS management** → **Zones** → **Create zone**.
   1. Name `vault.vaqard.vaquah.in`, in `vaqard-companies`.
   2. Note the four name servers it shows.
   3. In Hostinger → **Domains** → `vaquah.in` → **DNS / Nameservers** → **Add record**: type **NS**, name
      `vault.vaqard`, one record per Oracle name server.
5. **Provisioner user**: click ☰ → **Identity & Security** → **Domains** → Default → **Groups** → **Create group**
   `vaqard-provisioners`.
   1. Then **Users** → **Create user** `vaqard-provisioner`, and add it to that group.
   2. Then **Policies** → **Create policy** in the root compartment, using the five `Allow group vaqard-provisioners …`
      lines from [runbooks/control-plane.md](runbooks/control-plane.md) §1.
   3. On the user, go to **API keys** → **Add API key** → **Generate** → download both files and the config text.
      Keep them for step 7.
6. **Server and DNS**:
   1. Create one more Always Free Ampere instance `vaqard-cp`, the same way as A2 steps 1–9.
   2. In Hostinger, add **A** records `cp.vaqard` and `errors.vaqard` pointing to its public IP.
7. **Deploy**: follow [runbooks/control-plane.md](runbooks/control-plane.md) §2 line by line on `vaqard-cp`.
   1. Fill `control.env` with `sudo nano`: arrow keys to move, Ctrl+O then Enter to save, Ctrl+X to exit.
   2. Values go in from the provider pages: Razorpay test keys (B4), the Oracle IDs from steps 2–5, and a second
      Resend sending key named `vaqard-control`.
   3. Back up `secrets/signing_key.pem` to the same encrypted USB as the Recovery Kit.
8. **GlitchTip** (error reports):
   1. Open https://errors.vaqard.vaquah.in and create the first user (you). Registration then closes.
   2. Create an organisation `Harkeswanen` and two projects, `control-plane` and `company-servers`.
   3. Put both DSNs in `control.env` and run `docker compose up -d`.
   4. For vaqard.vaquah.in: run `ssh -t vaqard 'sudo nano /opt/kavach/.env'`. Add `VAQARD_SENTRY_DSN=<company-servers
      DSN>` and add `error_reports` to the `VAQARD_FEATURES=` line, separated by a comma. Save, exit, and run the
      **restart command**.
9. **Razorpay webhook**: in Razorpay go to **Account & Settings** → **Webhooks** → **Add new webhook**.
   1. URL `https://cp.vaqard.vaquah.in/webhooks/razorpay`.
   2. Secret: a long random string. Run `openssl rand -hex 32` in Terminal and paste it here and into `control.env` as
      `CP_RAZORPAY_WEBHOOK_SECRET`.
   3. Events: `payment.captured`, `order.paid`, `payment.failed`, and every `subscription.*` event.
10. **Test run**:
    1. Sign up at `https://cp.vaqard.vaquah.in/signup` with a test UPI ID.
    2. Watch the staff console go `provisioning` → `ready`.
    3. Note how long the wake takes. The target is under 60 seconds.

### B6. Staging server
1. Create one more Always Free Ampere instance `vaqard-staging`, the same way as A2 steps 1–9, with its own key.
2. In Hostinger → DNS → **Add record**: type **A**, name `staging.vaqard`, pointing to its IP.
3. On it, run the three commands in [runbooks/staging.md](runbooks/staging.md) §Set up step 3.
4. Open https://staging.vaqard.vaquah.in/app and sign in with a demo account.
5. From then on, every update goes to staging first, then production.

### B7. Legal and GST
1. **Lawyer**: send them these to review:
   - the website's Privacy, Terms and Refund pages
   - the DPA template
   - the breach-kit Word templates
   - the data-request (erasure) wording
   - [compliance/DATA_MAP.md](compliance/DATA_MAP.md)

   Ask Claude for a PDF pack of all of these.
2. **Security contact**: pick an address, for example `security@vaquah.in`, create it with your email host, and tell
   Claude. It replaces the placeholder on the disclosure page.
3. **GST**: ask your CA whether to register now. Registering at https://www.gst.gov.in → **Services** →
   **Registration** → **New registration** needs PAN, address proof and a bank statement.
4. **Seller details for invoices**: once you have the GSTIN, put the legal name, GSTIN, state code and address in
   `control.env` (`CP_SELLER_*`). Ask the CA to confirm SAC 998315.
5. **Prices**: approve them, then tell Claude to publish them on the website.

---

## C. Can wait

### C1. Re-record the demo video
Claude can do this end to end with the updated recording tools, which now hide the password. Say "re-record the
demo video".

### C2. Reserve the server's public IP
Today a stop and start in Oracle can change the server's address. Reserving fixes that, but switching gives the
server a **new** address once, so plan 10 minutes of downtime.
1. Click ☰ → **Networking** → **Reserved public IPs** → **Reserve public IP address**.
2. Open the instance → **Attached VNICs** → the VNIC → **IPv4 addresses** → **⋮** → **Edit** → **No public IP**, then
   **Edit** again → **Reserved public IP** → pick the new one.
3. In Hostinger, change the `vaqard` A record to the new IP, and update `HostName` in `~/.ssh/config`.

### C3. The "Kavach temp" GitHub token
1. Open https://github.com/settings/personal-access-tokens. The token was last used this week.
2. If nothing of yours still uses it, click **Delete**. It expires on its own on 4 Jan 2027 otherwise.

### C4. External security test (VAPT)
Book a CERT-In empanelled firm after the first customers. Point them at the staging server (B6), never at production.

<!-- doc-log:start -->
## Log

- 2026-12-09 00:19 IST · Billing server: one-command stage-1 setup (cp-setup.sh) and owner quick path
- 2026-12-08 22:33 IST · Pricing: yearly discount badges, Buy now to the Razorpay checkout, Razorpay setup guide
- 2026-12-08 09:05 IST · Docs: A4b pulls main before installing the deploy script
- 2026-12-08 09:04 IST · Auto-deploy vaqard.vaquah.in after green CI on main
- 2026-12-07 04:40 IST · Docs: owner baby steps for every remaining go-live task
<!-- /doc-log:end -->
