# Pricing (current proposal)

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

**Status: proposed, hidden on the website until the owner approves** (`PRICING.published` in
`apps/web/src/site/content.ts`). Ex-GST, billed per employee plus a monthly server fee. Target: **≥ 50% profit after
each company's own server** in the worst case (owner, 4 Dec); the plan below reaches ≥ 56%.

| Plan | For | Per employee (monthly / yearly) | Server fee | Server (Oracle Arm) | Worst-case profit |
|---|---|---|---|---|---|
| Starter | 50–200 employees, one HR desk | ₹49 / ₹44 | ₹1,999/month | 1 OCPU, 4 GB, sleeps after hours | 58.2% at 50 |
| Business | 75+, HR across departments | ₹79 / ₹69 | ₹2,499/month | 2 OCPU, 8 GB, sleeps after hours | 57.3% at 75 |
| Enterprise | 300+, heavy scanning | ₹119 / ₹105 | included | 4 OCPU, 16 GB, always on | 56.6% at 300 |
| Enterprise Plus | 1,500–10,000 | ₹105 / ₹95 | included | 8 OCPU, 32 GB + Hyderabad standby, 99.9% SLA | 56.4% at 1,500 |
| Private Cloud | 2,000+ or regulated | yearly licence, quoted | customer's own | customer's cloud or data centre | 60%+ per deal |

Extras: Always-on add-on (Starter ₹1,799, Business ₹3,499 a month); after-hours credits, 1 credit = ₹1 (Starter
0.5/min, Business 1/min; packs ₹500 / ₹2,000 / ₹5,000, monthly cap at the Always-on price); storage +100 GB ₹799/month;
AI pack ₹399; OCR backfill 10,000 pages ₹999. No free plan: a 14-day pilot on a shared sandbox with fictional data, and
the first month is refundable within 14 days.

## How the numbers are built
- Model: [research/costing/oracle_per_install.py](research/costing/oracle_per_install.py) (Oracle, scale-to-zero) and the
  earlier [research/costing/per_install.py](research/costing/per_install.py) (Hostinger). Run with `python3 <file>`.
- Worst case: Oracle list prices (₹88 = $1); Starter/Business awake 45% of the month; full storage and AI quotas, every AI
  call at the model price + 50%; overheads as at only 10 customers; 4.18% card fees; 2% bad debt; 10% contingency;
  ₹300 per server per month for backups, monitoring, wake gate and updates.
- Sensitivities: a Starter/Business server that never sleeps drops to 43.4% (Starter) and 41.1% (Business) at minimum size (fair-use guard);
  running every answer on a pricier model (e.g. Gemini 4 Hydrogen) drops Enterprise to about 31%, so the model setting
  is capped at the fallback's price unless prices are revisited.
- Research and competitors: [research/pricing-2026-12.md](research/pricing-2026-12.md).

Update this page in the PR that changes any price, server size, AI model or cost assumption.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
