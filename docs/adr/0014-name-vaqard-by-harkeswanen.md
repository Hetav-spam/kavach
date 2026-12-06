# ADR-0014: Product name Vaqard, sold by Harkeswanen; code identifiers keep `kavach`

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
