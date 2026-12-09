# Razorpay setup, baby steps (India + international)

<!-- doc-log:updated -->_Last updated 2026-12-08 22:55 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

Every Razorpay task for Vaqard, one click at a time, in the order to do it. 30 steps in six parts. It extends
[OWNER_BABY_STEPS.md](OWNER_BABY_STEPS.md) B4 (Razorpay) and B5 steps 7 and 9 (control plane keys and webhook): where
those steps and this guide differ, follow this guide. Tick progress in [LAUNCH_CHECKLIST.md](LAUNCH_CHECKLIST.md).

**What is already built (you don't need to build anything)**
- The website's pricing page shows monthly and yearly prices, the discount for each plan and an "Up to 12% off" badge.
- Every plan card has a button. Today it says **Get started** and opens the contact form with that plan chosen. When
  the checkout server is live (step 24), Claude switches it to **Buy now**, which opens the checkout.
- The checkout is the control plane (`control-plane/`): sign-up form → Razorpay payment (UPI, cards, net banking) →
  payment checked with Razorpay twice → GST invoice emailed → the company's private server is created. Renewals can
  run on UPI AutoPay. Companies outside India can now sign up too (choose **Outside India** as the state).

**Three rules for every step**
- Never paste a key, secret or password into a chat, email or PR. Keys go from Razorpay's page straight into the
  server's settings file.
- Razorpay's menu names change now and then. If a button isn't where this says, use the search box at the top of the
  Razorpay dashboard and type the name in **bold**.
- Stuck on a screen? Take a screenshot (Cmd + Shift + 4) and send it to Claude. Hide any key on it first.

---

## The question you asked: "Add test account username/email and password"

That box is for Razorpay's reviewers. They use it to log in to your website if a customer has to log in **before
paying**, so they can see the payment page.

**What to enter**
1. If the form lets you answer **No** ("login is not required to make a payment"), choose **No**. That is the true
   answer for Vaqard: a company picks a plan, fills the sign-up form and pays. The account is only created after
   the payment.
2. If the form insists on a username and password, give the **demo reviewer account** from step 10. It only sees
   fictional sample data. Never give your own admin account.

---

## Part 1. Before you start (website and papers)

### 1. Gather the papers
Keep these as PDFs or photos in one folder on your Mac:
- Business PAN (or your own PAN, if Harkeswanen is a sole proprietorship)
- PAN and Aadhaar of the person signing (you)
- GST certificate, if you have one (see [OWNER_BABY_STEPS.md](OWNER_BABY_STEPS.md) B7)
- Udyam (MSME) certificate, if you have one
- A cancelled cheque or bank statement of the account in Harkeswanen's name
- Address proof for the business (electricity bill, rent agreement or GST certificate)

### 2. Check the website has every page Razorpay looks for
Open each link. All of them must open and show real text:
- Pricing: https://vaqard.vaquah.in/pricing
- About us: https://vaqard.vaquah.in/about
- Terms: https://vaqard.vaquah.in/terms
- Privacy: https://vaqard.vaquah.in/privacy
- Refund and cancellation: https://vaqard.vaquah.in/refunds
- Contact us: https://vaqard.vaquah.in/contact

About and Refund pages are new in this update, so they appear a few minutes after the update is merged.

### 3. Give Claude your public contact details
Razorpay rejects a Contact page without a real email, phone and address. Send Claude, in the chat:
- a support email (for example `support@vaquah.in`, created at your email host first)
- a phone number customers can call or WhatsApp
- the business address as on your GST or PAN papers

Claude puts them on the Contact page and in the website footer. This is public information, so it is fine in chat.

### 4. Use a business email for Razorpay
Sign up with an address like `accounts@vaquah.in`, not a personal Gmail. Razorpay sends payouts, disputes and
reviews there, so it must be one you read every day.

---

## Part 2. Account and KYC

### 5. Sign up
1. Open https://dashboard.razorpay.com/signup.
2. Enter the business email from step 4 and your mobile number. Type the codes Razorpay sends to both.
3. Set a strong password and save it in your password manager.
4. When asked where your business is, choose **India**. (Harkeswanen is an Indian business that will also take
   payments from abroad. The "Outside India" choice is for businesses registered abroad.)

### 6. Business type and PAN
1. Click **Activate account** (or **Complete KYC**).
2. **Business type**: pick what Harkeswanen is registered as (Proprietorship, Partnership, LLP or Private Limited).
   If you're unsure, ask your CA. Don't guess: it decides which papers Razorpay asks for.
3. Enter the business PAN and the signatory's PAN (yours).

### 7. Business details
1. **Business name**: Harkeswanen, exactly as on the PAN or GST certificate.
2. **Brand name** (the name customers see on their bank statement): `Vaqard`.
3. **Category**: **Software** or **IT and Software**, subcategory **SaaS** (Software as a Service).
4. **Business description**, paste this:
   > Vaqard is subscription software for companies: an encrypted HR document vault. Companies buy a monthly or yearly
   > plan priced per employee, and each company gets its own private server.
5. **Expected monthly payments**: pick the lowest range for now. You can raise it later.

### 8. Bank account
1. Enter the account number and IFSC of the bank account **in Harkeswanen's name** (for a proprietorship, your
   current account in the business name).
2. Razorpay sends ₹1 to check it. Wait for the green tick.

### 9. Website details (the form with the test account boxes)
1. Go to **Account & Settings** → **Business website details** → **Add website/app details**.
2. Website URL: `https://vaqard.vaquah.in`.
3. Paste the six page links from step 2 into the matching boxes (About us, Contact us, Pricing, Terms, Privacy,
   Refunds).
4. **Sample invoice**: Razorpay wants a PDF of the invoice your customers get. Ask Claude "make the Razorpay sample
   invoice": it renders the control plane's real GST invoice with your seller details and a fictional buyer, marked
   SAMPLE. Upload that PDF.
5. **Test account**: answer as in "The question you asked" at the top. Choose **No** if it's offered; otherwise use
   the reviewer account from step 10.
6. Click **Submit**.

### 10. Create the demo reviewer account (only if Razorpay insists on a login)
The reviewer account lives on a **separate demo company** with fictional sample data only (company "Orion BPO Services
(fictional)"), never in a real company's vault. Use the staging server ([OWNER_BABY_STEPS.md](OWNER_BABY_STEPS.md) B6),
which runs the demo data.
1. Make a new email address for it at your email host, for example `razorpay-review@vaquah.in`. Make it forward to
   your inbox, because sign-in codes are emailed to it.
2. Open https://staging.vaqard.vaquah.in/app and sign in with your admin account there.
3. Click your name (top right) → **People**.
4. In the new-account form, fill in: name `Razorpay Review`, username `razorpay-review`, email from step 1, role
   **Employee** (the lowest role: it sees only its own sample files and cannot change anything).
5. Type a temporary password of at least 10 characters and click **Create account**.
6. Open a private browser window, sign in as `razorpay-review` with that password and set a new password. Save it in
   your password manager.
7. Put `razorpay-review` (or the email) and the new password in Razorpay's test account boxes.
8. In the Razorpay form's notes box (if there is one), write: "Sign-in sends a one-time code to the account's email.
   If you need it, write to support@vaquah.in and we reply within the hour."
9. After Razorpay approves the website, go back to **People**, open `razorpay-review` and click **Deactivate**.

If staging isn't set up yet, ask Claude to set it up first. Don't create the reviewer on `vaqard.vaquah.in`: that
server is meant for a real company's documents.

### 11. Upload the papers
Upload each file from step 1 where Razorpay asks. Photos must show all four corners and be readable.

### 12. Video KYC
1. Razorpay asks for a short video call (3 to 4 minutes) with an agent.
2. Have your original PAN and Aadhaar in hand, sit in good light and use a phone or laptop with a camera.
3. The agent asks you to show the cards and say your name. That's it.

### 13. Submit and wait
Click **Submit**. Review takes 1 to 3 working days. Razorpay emails you if anything is missing; fix only what it
names and submit again. Meanwhile, do Part 3: test mode works before KYC is approved.

---

## Part 3. Test mode (no real money)

### 14. Make the test keys
1. Turn on **Test mode** with the switch at the top of the dashboard. The dashboard turns a different colour.
2. Go to **Account & Settings** → **API keys** → **Generate test key**.
3. A box shows **Key ID** (starts `rzp_test_`) and **Key secret**. Keep this window open for step 15. The secret is
   shown only once; if you lose it, generate a new key.

### 15. Put the test keys in the checkout server
This happens while setting up the control plane ([OWNER_BABY_STEPS.md](OWNER_BABY_STEPS.md) B5 step 7). In
`control.env` on the `vaqard-cp` server:
```
CP_RAZORPAY_KEY_ID=<Key ID from step 14>
CP_RAZORPAY_KEY_SECRET=<Key secret from step 14>
```
Save with Ctrl+O, Enter, then Ctrl+X. Then run `docker compose up -d` in the same folder.

While `control.env` is open, also link the website's "Get started" enquiries to the staff console, so you see in one
place who enquired and who paid:
1. In Terminal on your Mac, run `openssl rand -hex 32` and copy the line.
2. In `control.env`, set `CP_LEADS_SECRET=<that line>`. Save and run `docker compose up -d`.
3. On the website server, run `ssh -t vaqard 'sudo nano /opt/kavach/.env'` and add three lines:
   `VAQARD_LEADS_URL=https://cp.vaqard.vaquah.in/hooks/lead`, `VAQARD_LEADS_SECRET=<the same line>` and
   `VAQARD_SALES_EMAIL=<your sales inbox>`. Add `contact_sales` to the `VAQARD_FEATURES=` line (comma-separated).
   Save, exit and run the restart command from [OWNER_BABY_STEPS.md](OWNER_BABY_STEPS.md).
4. From then on, the staff console's **Leads** page lists every enquiry as **paid**, **signed up, not paid** or
   **enquiry only**. How to look customers up: [runbooks/control-plane.md](runbooks/control-plane.md), "Looking up
   customers".

### 16. Turn on Subscriptions (for UPI AutoPay renewals)
1. Go to **Account & Settings** → **Products** (or open **Subscriptions** in the left menu).
2. Click **Activate** or **Request access** next to Subscriptions. It may need a short form: say "monthly and yearly
   plans for business software, renewals by UPI AutoPay and card mandates".

### 17. Add the webhook (test mode)
The webhook is how Razorpay tells the checkout server "this payment went through", even if the customer closes the
tab.
1. In Terminal on your Mac, run `openssl rand -hex 32` and copy the long line it prints.
2. In Razorpay (still in Test mode): **Account & Settings** → **Webhooks** → **Add new webhook**.
3. **Webhook URL**: `https://cp.vaqard.vaquah.in/webhooks/razorpay`
4. **Secret**: paste the line from step 1.
5. **Alert email**: your business email.
6. **Active events**: tick `payment.captured`, `payment.failed`, `order.paid`, and every
   `subscription.` event (authenticated, activated, charged, pending, halted, cancelled, completed).
7. Click **Create webhook**.
8. In `control.env`, set `CP_RAZORPAY_WEBHOOK_SECRET=<the same line>` and run `docker compose up -d`.

### 18. Make a test purchase
1. Open `https://cp.vaqard.vaquah.in/signup?plan=small&cycle=monthly`.
2. Fill the form with made-up company details, your real email, state **Gujarat**, and tick the terms.
3. Click **Continue to payment**, then **Pay**.
4. Choose **UPI** and type `success@razorpay`. That is Razorpay's test UPI ID that always succeeds.
5. The page should say your server is being created, and an invoice email should arrive.
6. Try once more with `failure@razorpay`: the page should say the payment failed, and no server is created.
7. For cards, use a number from Razorpay's **Test cards** page (search "test cards" in the Razorpay docs), any future
   expiry date and any CVV.

### 19. Test AutoPay and a refund
1. Sign in to the test company's billing page (`https://cp.vaqard.vaquah.in/billing/login`) with the email from
   step 18. Click **Set up AutoPay** and approve it with `success@razorpay`.
2. In Razorpay: **Transactions** → **Payments** → click the test payment → **Issue refund** → **Full refund**.
3. Tell Claude when both work. It ticks the test run in the launch checklist.

---

## Part 4. International payments (customers outside India)

### 20. Turn on international cards
Do this once KYC is approved (Part 2).
1. Switch **Test mode** off.
2. Go to **Account & Settings** → **International payments** (under Payment methods).
3. Click **Activate** next to **International Cards**.
4. Answer the questions. When asked what you sell and to whom, say: "Subscription software (SaaS) for companies,
   delivered online. Customers in India and abroad pay monthly or yearly." Give the pricing page link.
5. Razorpay may ask for a few more papers. Upload them and wait for the approval email (usually a few working days).

### 21. Set the purpose code and HS code
Razorpay must tell the bank why foreign money is coming in.
1. Go to **Account & Settings** → **International Payment Codes**.
2. **Purpose code**: choose the one for software services. For SaaS this is usually **P0802** (software consultancy
   and implementation) or **P0807** (off-site software exports). Ask your CA which one to use, and use the same one
   every time.
3. **HS code**: `85238020` (other information technology software).
4. Click **Next**, then **Confirm**. Razorpay's team checks it.

### 22. Importer Exporter Code (IEC), only if Razorpay asks
Software services usually don't need an IEC, so skip this unless the dashboard asks for it.
1. Open https://www.dgft.gov.in → **Services** → **IEC** → **Apply for IEC**.
2. Sign in with your PAN and mobile, fill the form (business PAN, address, bank account) and pay the ₹500 fee.
3. The 10-digit IEC arrives by email, often the same day. Enter it in step 21's screen.

### 23. GST on foreign customers: file a Letter of Undertaking (LUT)
Selling software to a company abroad is an "export of services". Without an LUT you charge 18% IGST and claim it back
later; with an LUT you charge 0%. Today the checkout charges foreign companies 18% IGST, which is always allowed.
1. Ask your CA to file the LUT (form **RFD-11**) on https://www.gst.gov.in → **Services** → **User Services** →
   **Furnish Letter of Undertaking (LUT)**. It's free and must be renewed every financial year.
2. Once it's accepted, tell Claude "the LUT is filed". It switches foreign invoices to 0% with the LUT note your CA
   gives you.

### 24. How foreign customers pay, and what to expect
- They choose **Outside India (export)** as the state on the sign-up form and leave GSTIN empty.
- Prices stay in rupees. Their card is charged in rupees and their bank converts it, so they see roughly the dollar or
  euro amount on their statement. (Showing prices in dollars is a separate Razorpay feature; ask Claude if you want it
  later.)
- Razorpay pays the money into your Indian bank account in rupees.
- International card payments cost more in fees than Indian ones. Check the rate under **Account & Settings** →
  **Pricing** before your first foreign sale.
- For each foreign payment, Razorpay can give an export proof (e-FIRA or e-BRC). Download them monthly from
  **Reports** and send them to your CA with the invoices.

### 25. Disputes (chargebacks)
A foreign card holder can ask their bank to reverse a payment. Razorpay emails you and shows it under **Disputes**.
1. Open the dispute. It shows a deadline, usually a few days.
2. Click **Submit evidence** and upload the invoice, the sign-up email and a screenshot of the company's billing page
   showing the plan was active. Claude can pull these together if you send it the payment ID.
3. Never ignore one: an unanswered dispute is lost automatically.

---

## Part 5. Go live (real money)

### 26. Live keys
After KYC is approved:
1. Switch **Test mode** off.
2. **Account & Settings** → **API keys** → **Generate live key** (starts `rzp_live_`).
3. In `control.env`, replace the two test values from step 15 with the live ones. Run `docker compose up -d`.

### 27. Live webhook
Test-mode webhooks don't carry over. Repeat step 17 with Test mode **off** and a **new** secret from
`openssl rand -hex 32`, then put that secret in `control.env` and run `docker compose up -d`.

### 28. Switch the website buttons to Buy now
Tell Claude "the checkout is live". It sets `CHECKOUT.live` to true in `apps/web/src/site/content.ts`. After the
merge, every plan card says **Buy now**, opens the checkout with the plan and the monthly or yearly choice already
picked, and the pricing FAQ explains how to pay.

### 29. One real purchase
1. On https://vaqard.vaquah.in/pricing, choose the smallest plan and click **Buy now**.
2. Pay with your own UPI. Check that the invoice email arrives and the server starts.
3. Refund it from **Transactions** → **Payments** → **Issue refund**, then tell Claude so it removes that company
   and its server.

---

## Part 6. Keep it safe and tidy

### 30. Security and monthly routine
1. **Two-factor sign-in**: **Account & Settings** → **Security** (or **My account**) → turn on two-factor
   authentication for your Razorpay login.
2. **Team access**: if anyone else needs the dashboard, add them under **Account & Settings** → **Team members**
   with the smallest role that works (for example **Support** or **Finance**), never as Owner.
3. **Key hygiene**: if a key secret is ever seen by someone else, click **Regenerate** on the API keys page and put
   the new one in `control.env` straight away.
4. **Every month**: download **Reports** → **Settlements** and the export proofs from step 24, and send them to your
   CA with the month's invoices.
5. **Every April**: renew the LUT (step 23) for the new financial year.

---

## Why Buy now wasn't on the website until now
The checkout itself was built on 6 Dec as part of the control plane (sign-up, Razorpay payment, webhook, GST invoices,
UPI AutoPay). Two things were left: the control plane isn't running yet, because it needs your Razorpay and Oracle
accounts (step 15 and [OWNER_BABY_STEPS.md](OWNER_BABY_STEPS.md) B5), and the website's plan cards were never linked
to it. The cards had only a "Talk to sales" button while the prices were hidden. That link is now built, and it
switches on with step 28.

<!-- doc-log:start -->
## Log

- 2026-12-08 22:55 IST · Staff console Leads: website enquiries matched to payments
- 2026-12-08 22:33 IST · Pricing: yearly discount badges, Buy now to the Razorpay checkout, Razorpay setup guide
<!-- /doc-log:end -->
