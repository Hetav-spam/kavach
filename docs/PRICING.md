# Pricing (current proposal)

<!-- doc-log:updated -->_Last updated 2026-12-10 02:36 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

**Status: approved by the owner on 6 Dec (21:47); the website shows them once `PRICING.published` is flipped** (`PRICING.published` in
`apps/web/src/site/content.ts`). Ex-GST, billed per employee plus a monthly server fee. Target: **50–60% profit after
every cost, AI included** (owner, 6 Dec). Re-reviewed 6 Dec with every Harkeswanen cost: each customer earns ≥ 60% in the
worst case; the business as a whole passes 50% from about 25 customers worst case (5 typical). Prices unchanged.

| Plan | For | Per employee (monthly / yearly) | Server fee | Server (Oracle Arm) | Worst-case profit |
|---|---|---|---|---|---|
| Starter (new) | under 50 employees, billed for at least 10 | ₹159 / ₹149 | ₹2,199/month | 1 OCPU, 4 GB, sleeps after hours | 63.1% at 10 |
| Basic | 50–200 employees, one HR desk | ₹49 / ₹44 | ₹1,999/month | 1 OCPU, 4 GB, sleeps after hours | 62.7% at 50 |
| Business | 75+, HR across departments | ₹79 / ₹69 | ₹2,499/month | 2 OCPU, 8 GB, sleeps after hours | 60.8% at 75 |
| Enterprise | 300+, heavy scanning | ₹123 / ₹105 | included | 4 OCPU, 16 GB, always on | 60.1% at 300 |
| Enterprise Plus | 1,500–10,000 | ₹112 / ₹95 | included | 8 OCPU, 32 GB + Hyderabad standby, 99.9% SLA | 60.5% at 1,500 |
| Private Cloud | 2,000+ or regulated | yearly licence, quoted | customer's own | customer's cloud or data centre | 60%+ per deal |

Starter has the highest per-employee price so that the smallest company earns the same worst-case profit percentage
as Basic at 50 (owner, 6 Dec). From 14 employees, Basic billed for 50 costs less, and the sign-up page says so.
Control-plane keys never change: `small` = Starter, `starter` = Basic.

Yearly discount off the monthly rate, rounded down on the website: Starter 11%, Basic 10%, Business 12%, Enterprise 11%,
Enterprise Plus 9%; the toggle says "Up to 12% off". Companies outside India pay in rupees by international card.

Extras: Always-on add-on (Starter and Basic ₹1,799, Business ₹3,499 a month); after-hours credits, 1 credit = ₹1 (Starter and Basic
0.5/min, Business 1/min; packs ₹500 / ₹2,000 / ₹5,000, monthly cap at the Always-on price); storage +100 GB ₹799/month;
AI pack ₹399; OCR backfill 10,000 pages ₹999. No free plan: a 14-day pilot on a shared sandbox with fictional data, and
the first month is refundable within 14 days.

## How the numbers are built
- Model: [research/costing/oracle_per_install.py](research/costing/oracle_per_install.py) (Oracle, scale-to-zero) and the
  earlier [research/costing/per_install.py](research/costing/per_install.py) (Hostinger). Run with `python3 <file>`.
- Worst case per customer: Oracle list prices (₹88 = $1); annual price at the minimum seats; Starter/Business awake 45%
  of the month; full storage and AI quotas, every AI call at the model price + 50%; email ₹0.48 per employee; Razorpay
  worst mix 4.71% (3% + 0.99% subscriptions + GST); 2% bad debt; 5% refunds (fee not returned); 2% monthly churn with
  the server kept to day 30 and the disk to day 90; ₹300 per server for backups, monitoring, wake gate and updates;
  10% contingency.
- Harkeswanen fixed costs (control plane, staging, CI, email and uptime plans, app stores, signing, CA, VAPT, legal,
  insurance, ISO from 100 customers) are about ₹31,000 a month up to 100 customers. Business margin, worst / typical:
  34% / 62% at 10 customers, 52% / 70% at 30, 56% / 71% at 100, 60% / 73% at 1,000.
- Billing rules: seats billed = max(employees, plan minimum), so 10 employees on Basic pay for 50 (66.7% profit) and 3 on Starter pay for 10 (63.9%);
  seat adds are charged pro-rata, removals apply at renewal and never below the minimum; over the plan maximum the app
  asks for an upgrade; the 14-day refund is for the first purchase only.
- CI: the repo is public, so GitHub Actions is free. Private mode is one switch
  ([runbooks/ci-private-mode.md](runbooks/ci-private-mode.md)): own Linux runner on Oracle, native macOS/Windows
  builds on release tags only, CodeQL off (paid on private repos) with Bandit in CI; about ₹1,200 a month. Unchanged,
  today's ~165 runs a day would cost about ₹24,000 a month.
- Raising prices: profit is already 150%+ markup (60% margin). Hitting 55% at only 10 customers would need prices ×1.6
  (Basic at 50 employees ₹6,718 a month against greytHR Essential's ₹2,495), so prices stay.
- Sensitivities: a Starter/Basic/Business server that never sleeps drops to 45.9% (Starter), 47.6% (Basic) and 44.3% (Business) at minimum size (fair-use guard);
  running every answer on a pricier model (e.g. Gemini 4 Hydrogen) drops Enterprise to about 34%, so the model setting
  is capped at the fallback's price unless prices are revisited.
- Research and competitors: [research/pricing-2026-12.md](research/pricing-2026-12.md).

Update this page in the PR that changes any price, server size, AI model or cost assumption.

<!-- doc-log:start -->
## Log

- 2026-12-10 02:36 IST · Pricing: yearly discount rises with the plan (6, 10, 12, 14, 15%)
- 2026-12-08 22:33 IST · Pricing: yearly discount badges, Buy now to the Razorpay checkout, Razorpay setup guide
- 2026-12-07 03:46 IST · Approved prices: under-50 Starter, Basic rename, costing re-check, CI private mode (#34)
- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
