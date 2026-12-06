# ADR-0009: Load-aware search (FTS5 / Haystack RAG), local Redis cache, one guarded exit to the LLM

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

- Status: accepted · Date: 2026-12-05, amended 2026-12-06 (PRs 23, 25)

## Context
Judges asked for search that stays fast under load. A demo then showed a name-only query listing the user's own
salary file and a cache shared between people with the same scope.

## Decision
FTS5 under low load; under high load (OCR queue ≥ 2 or ≥ 8 concurrent searches) Haystack hybrid retrieval (BM25 +
embeddings, RRF) with role filters applied before scoring. Haystack was chosen over LlamaIndex, RAGFlow and LightRAG
for a small in-container pipeline with metadata filters. A result is listed only on a word match or cosine ≥
`KAVACH_RAG_MIN_SIMILARITY`. Cache: the install's own Redis (private network, password, no disk), keys HMAC'd over user,
role, scope, visible file set and query, values sealed with AES-256-GCM, every hit re-authorised. Everything sent to
an LLM passes `llm_guard.py`: scope re-check, Aadhaar/PAN masking, injection stripping, size cap, answer check, audit.

## Consequences
- No customer text reaches Upstash or any shared cache.
- The similarity threshold is unvalidated on real embeddings (LAUNCH_CHECKLIST).

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-06 23:09 IST · Docs: full project doc set for Vaqard (ADRs, data map, OWASP review, owner guide, roadmap, pricing, runbooks)
<!-- /doc-log:end -->
