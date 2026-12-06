# ADR-0010: AI local first; cloud answers opt-in, Gemini 3.5 Flash-Lite primary, Ollama Cloud fallback

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

- Status: accepted (plan) · Date: 2026-12-06 (owner) · Partly built

## Context
HR text is sensitive; per-company GPU servers cost more than the plan price; one Ollama Cloud account allows only 3
concurrent requests across all customers.

## Decision
Keyword rules and local embeddings on every server; a small local typing model on Business and above. Cloud is used only
for written answers, off by default per company, masked by `llm_guard`. Primary `gemini-3.5-flash-lite`, fallback Ollama
Cloud `gemma4`; provider and model are settings (`KAVACH_AI_PROVIDER`, `GEMINI_MODEL`, `OLLAMA_MODEL`). If both fail,
search still returns ranked results without an answer.

## Consequences
- Built today: provider switch, Gemini and Ollama clients, guard. Not built: local embedding and typing models,
  automatic failover order, per-company opt-in screen, deprecation watcher (FUTURE_UPDATES).
- Cloud providers are sub-processors (compliance/DATA_MAP.md).

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
