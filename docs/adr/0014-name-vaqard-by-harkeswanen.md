# ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

- Status: superseded by [ADR-0023](0023-identifiers-renamed-to-vaqard.md) for identifiers · Date: 2026-12-06 (owner)

## Context
Kavach was the hackathon name (team 2AM Coders). The commercial product needs its own name and a legal seller.

## Decision
The product is **Vaqard**, by **Harkeswanen** (legal seller: GST, gateway, invoices). Visible text, site
(vaqard.vaquah.in), emails and app id use Vaqard. `VAQARD_*` settings are accepted and override `KAVACH_*`; the code,
package names, Docker image and repository keep `kavach` until a dedicated identifier rename.

## Consequences
- Existing servers need no `.env` change.
- Docs say "Vaqard (formerly Kavach)" where both names appear.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:07 IST · Rename code identifiers to Vaqard (package, settings, workspace packages, image, service)
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
