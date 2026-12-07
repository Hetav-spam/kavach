# Onboarding plan: test company now, paying companies provisioned on sign-up

<!-- doc-log:updated -->_Last updated 2026-12-07 20:46 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

Owner, 7 Dec: use the existing Oracle instance **kavach** for the testing company and stay on Always Free while
testing. New paying companies should get their server right away when they sign up. This page records how the pieces
fit; the design is in ADR-0011, ADR-0016 to ADR-0022 and [runbooks/control-plane.md](runbooks/control-plane.md).

## Phase 1: testing (now, ₹0 a month)
| What | Where | Plan |
|---|---|---|
| Testing company | Oracle instance `kavach` (vaqard.vaquah.in, 137.23.53.121) | Always Free |
| Website (vaqard.vaquah.in `/`) and app (`/app`) | same instance, served by the app (`site` flag) | Always Free |
| Off-server backups | bucket `vaqard-backups`, same region | Always Free (20 GB Object Storage) |
| Control plane (sign-up, Razorpay test mode, staff console, GlitchTip) | a second Always Free Ampere VM `vaqard-cp` | Always Free |
| CI runner (after the repo is private) | Always Free Ampere VM `vaqard-ci` | Always Free |

Always Free covers 4 Ampere OCPUs and 24 GB RAM in total across these VMs. Upgrade only when a paying company signs up.

## Phase 2: first paying company (sign-up = server, automatically)
Already built in the control plane (PR 30):
1. Company signs up at `cp.vaqard.vaquah.in/signup`, chooses a plan, pays with Razorpay (UPI AutoPay mandate).
2. The `payment.captured` webhook queues provisioning at once; the worker creates a child compartment, an Arm VM, its
   public IP and a DNS name `<company>.vault.vaqard.vaquah.in`, with cloud-init that installs the signed image.
3. About 10 minutes later the owner gets "Your vault is ready" with a one-time setup code; they create the first admin,
   download their Recovery Kit and set up two-factor. Harkeswanen never holds the key.
4. Nightly encrypted backups to Hyderabad start the same night; the renewal lifecycle and scale-to-zero follow.

What it needs before the first paying company:
- **Oracle Pay As You Go** with a budget alert (owner). Customer servers run on paid capacity, never Always Free:
  Oracle can reclaim idle Always Free instances, and a company's vault must not disappear (ADR-0011).
- Compartment `vaqard-companies`, VCN, DNS zone `vault.vaqard.vaquah.in` delegated from Hostinger, provisioner user
  (runbook control-plane.md §1; free to create, can be done during Phase 1).
- Razorpay live keys after KYC, webhook with the secret.
- Control plane deployed and one end-to-end test-mode sign-up done (runbook §3), including the wake-time check.

"Right away" in practice means about 10 minutes, the time Oracle takes to boot an Arm VM and pull the image. Keeping a
pre-built spare server waiting would cut that to under a minute but costs a server's price all month; not worth it
until sign-ups are frequent.

## Website hosting (owner question, 7 Dec: Vercel for the site, Oracle for the app?)
Recommendation: **keep the website on the Oracle instance for now.**
- The app, dashboard, API and vault stay on Oracle in any case: they hold encrypted data and keys that must stay in
  India on our servers.
- CI/CD for the app is already automatic: every push to main builds a signed image (`release.yml`), and servers update
  to it with `deploy/update.sh`, which checks the signature. Vercel would not change that.
- The only gain from Vercel is a preview link per PR for the marketing pages, which change rarely.
- Vercel's free Hobby plan is for personal, non-commercial projects; a company's marketing site needs Pro
  ($20 a month per member).
- The site's pages call the API on the same address (`/api/config`, `/api/me`, the contact-sales form and experiment
  events). A separate host would need rewrites to the API and a changed Content-Security-Policy: a small code change,
  but one more thing to keep in step.

Revisit when the marketing site changes often or gets heavy traffic. Then: Vercel Pro, or Cloudflare Pages (free plan,
500 builds a month), with `/api/*` rewritten to the app server.

<!-- doc-log:start -->
## Log

- 2026-12-07 20:46 IST · Docs: onboarding and hosting plan (test company on Always Free, paying companies provisioned on sign-up, site stays on Oracle)
<!-- /doc-log:end -->
