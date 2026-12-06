"""Load-aware search (KAVACH_FEATURES=rag_search).

Low load: the normal path (Tesseract OCR at upload, SQLite FTS5 + bm25 at search) stays exactly as it is.
High load: search switches to a RAG path built on Haystack:
    Gemini query embedding ─┐
                            ├─ reciprocal-rank fusion ─ top documents (+ optional one-line Gemini answer)
    BM25 over chunks ───────┘
with results cached in Upstash Redis (REST API) for a short TTL, so repeated queries under load cost one HTTP GET.

"High load" (configurable, see RagConfig): uploads being OCR'd right now >= KAVACH_RAG_OCR_BUSY (default 2), OR
searches running right now >= KAVACH_RAG_SEARCH_BUSY (default 8). One uvicorn process, so in-process counters are exact.

Safety rules (same as the rest of Kavach):
- Role filter first: the set of document ids the user may open comes from `visible_clause()` (the same SQL gate used
  for listing, opening and FTS search) and is passed to the retrievers as a filter, so nothing outside scope is ranked.
- Cache keys are an HMAC (per-install secret) over install + user + role + scope + the exact visible-file set + index
  version, so nothing is ever shared between users, roles or installs; values hold only ids, scores, masked snippets
  and the guarded answer, are HMAC-signed, and every hit is re-authorised against the user's current scope on read
  (a tampered, stale or foreign entry is a cache miss, never a result).
- Relevance gate: a file is listed only if it matches a query word (BM25) or is semantically close
  (KAVACH_RAG_MIN_SIMILARITY). Dense retrieval alone always returns *something*, which used to list a user's own
  salary slip for a query that only named another employee.
- Names or IDs of employees outside the user's scope in the query: semantic-only hits are dropped (only exact word
  matches in the user's own files remain), no AI answer is generated, and the search audit row says so.
- Every Gemini call goes through llm_guard.LlmGuard: scope re-check, PII masking (Aadhaar, PAN, phone, email, bank
  account), prompt-injection stripping, a context cap, an answer check, and an `llm_call` audit row with no raw text.
  Chunks are stored in rag_chunks already masked, whether or not the id_masking flag is on.
- No key, no Upstash, a Gemini error or an empty index: fall back to FTS5. Search never fails because of this path.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import logging
import os
import re
import threading
import time
from array import array
from contextlib import contextmanager
from dataclasses import dataclass

os.environ.setdefault("HAYSTACK_TELEMETRY_ENABLED", "False")  # never send usage data from a vault

import httpx  # noqa: E402  (Upstash REST)
from haystack import Document, Pipeline, component  # noqa: E402
from haystack.components.joiners import DocumentJoiner  # noqa: E402
from haystack.components.retrievers.in_memory import InMemoryBM25Retriever, InMemoryEmbeddingRetriever  # noqa: E402
from haystack.document_stores.in_memory import InMemoryDocumentStore  # noqa: E402

from .auth import User, visible_clause  # noqa: E402
from .db import Database  # noqa: E402
from .llm_guard import LlmGuard, redact  # noqa: E402
from .search import _END, _START, _TOKEN, safe_snippet  # noqa: E402

log = logging.getLogger("kavach.rag")
GEMINI = "https://generativelanguage.googleapis.com/v1beta/models"
MODES = ("auto", "always", "off")
CHUNK, OVERLAP = 900, 150


def _int(name: str, default: int) -> int:
    try:
        return int(os.environ.get(name, default))
    except ValueError:
        return default


def _float(name: str, default: float) -> float:
    try:
        return float(os.environ.get(name, default))
    except ValueError:
        return default


@dataclass
class RagConfig:
    mode: str = "auto"            # auto: switch on load | always: RAG for every search (demo) | off: FTS only
    ocr_busy: int = 2             # uploads in OCR at once that count as high load
    search_busy: int = 8          # concurrent searches that count as high load
    cache_ttl: int = 300          # seconds a cached result lives in Upstash
    top_k: int = 25
    answer: bool = True           # one-line Gemini answer from the masked top chunks
    embed_model: str = "gemini-embedding-001"
    embed_dim: int = 768
    gen_model: str = "gemini-3.8-flash"
    timeout: float = 8.0
    min_similarity: float = 0.72  # cosine a semantic-only hit needs; lexical (BM25) hits always pass

    @classmethod
    def from_env(cls) -> "RagConfig":
        mode = os.environ.get("KAVACH_RAG_MODE", "auto").strip().lower()
        return cls(mode=mode if mode in MODES else "auto", ocr_busy=max(1, _int("KAVACH_RAG_OCR_BUSY", 2)),
                   search_busy=max(1, _int("KAVACH_RAG_SEARCH_BUSY", 8)),
                   cache_ttl=max(10, _int("KAVACH_RAG_CACHE_TTL", 300)), top_k=max(1, _int("KAVACH_RAG_TOP_K", 25)),
                   answer=os.environ.get("KAVACH_RAG_ANSWER", "1") != "0",
                   embed_model=os.environ.get("GEMINI_EMBED_MODEL", "gemini-embedding-001"),
                   embed_dim=_int("GEMINI_EMBED_DIM", 768),
                   gen_model=os.environ.get("GEMINI_MODEL", "gemini-3.8-flash"),
                   min_similarity=_float("KAVACH_RAG_MIN_SIMILARITY", 0.72))


# ---- load ----------------------------------------------------------------------------------------------------------
class LoadMeter:
    """Thread-safe in-flight counters. `with meter.track("ocr"):` around uploads, `track("search")` around searches."""

    def __init__(self):
        self._lock = threading.Lock()
        self._n = {"ocr": 0, "search": 0}

    @contextmanager
    def track(self, kind: str):
        with self._lock:
            self._n[kind] += 1
        try:
            yield
        finally:
            with self._lock:
                self._n[kind] -= 1

    def snapshot(self) -> dict[str, int]:
        with self._lock:
            return dict(self._n)

    def high(self, cfg: RagConfig) -> tuple[bool, str]:
        n = self.snapshot()
        if n["ocr"] >= cfg.ocr_busy:
            return True, f"ocr_in_progress={n['ocr']}>={cfg.ocr_busy}"
        if n["search"] >= cfg.search_busy:
            return True, f"concurrent_searches={n['search']}>={cfg.search_busy}"
        return False, f"ocr_in_progress={n['ocr']} concurrent_searches={n['search']}"


# ---- cache -----------------------------------------------------------------------------------------------------------
class TTLCache:
    """Upstash Redis over its REST API when UPSTASH_REDIS_REST_URL/TOKEN are set; else a small in-process TTL map."""

    def __init__(self, secret: bytes = b""):
        self._secret = secret or os.urandom(32)  # signs every value: a forged or foreign entry is a miss
        self.url = os.environ.get("UPSTASH_REDIS_REST_URL", "").rstrip("/")
        self.token = os.environ.get("UPSTASH_REDIS_REST_TOKEN", "")
        self.backend = "upstash" if self.url and self.token else "memory"
        self._mem: dict[str, tuple[float, str]] = {}
        self._lock = threading.Lock()

    def _cmd(self, *args) -> object:
        r = httpx.post(self.url, json=list(args), headers={"Authorization": f"Bearer {self.token}"}, timeout=2.0)
        r.raise_for_status()
        return r.json().get("result")

    def get(self, key: str) -> dict | None:
        try:
            if self.backend == "upstash":
                raw = self._cmd("GET", key)
            else:
                with self._lock:
                    exp, raw = self._mem.get(key, (0.0, None))
                    if exp < time.monotonic():
                        self._mem.pop(key, None)
                        raw = None
            if not isinstance(raw, str):
                return None
            sig, _, body = raw.partition(".")
            if not hmac.compare_digest(sig, self._sign(body)):
                log.warning("cache entry failed its signature check; ignored")
                return None
            return json.loads(body)
        except Exception as exc:  # cache down = cache miss
            log.warning("cache get failed: %s", exc)
            return None

    def _sign(self, body: str) -> str:
        return hmac.new(self._secret, body.encode(), hashlib.sha256).hexdigest()

    def set(self, key: str, value: dict, ttl: int) -> None:
        body = json.dumps(value, separators=(",", ":"))
        raw = f"{self._sign(body)}.{body}"
        try:
            if self.backend == "upstash":
                self._cmd("SET", key, raw, "EX", ttl)
            else:
                with self._lock:
                    if len(self._mem) > 2000:
                        self._mem.clear()
                    self._mem[key] = (time.monotonic() + ttl, raw)
        except Exception as exc:
            log.warning("cache set failed: %s", exc)


# ---- Gemini, only through the guard harness (llm_guard.py) -----------------------------------------------------------
def _key() -> str:
    return os.environ.get("GEMINI_API_KEY", "")


def mask(text: str) -> str:
    return redact(text)


@component
class GeminiQueryEmbedder:
    """Haystack component; the query goes through LlmGuard (masked, injection-stripped, audited) like everything else."""

    def __init__(self, guard: LlmGuard, actor: str, role: str):
        self.guard, self.actor, self.role = guard, actor, role

    @component.output_types(embedding=list[float])
    def run(self, text: str):
        return {"embedding": self.guard.embed([text], "RETRIEVAL_QUERY", self.actor, self.role, "embed_query")[0]}


# ---- index -----------------------------------------------------------------------------------------------------------
SCHEMA = """
CREATE TABLE IF NOT EXISTS rag_chunks (
    doc_id TEXT NOT NULL, chunk_no INTEGER NOT NULL, content TEXT NOT NULL, embedding BLOB NOT NULL,
    PRIMARY KEY (doc_id, chunk_no)
);
"""


def chunks(text: str) -> list[str]:
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return []
    return [text[i:i + CHUNK] for i in range(0, max(1, len(text) - OVERLAP), CHUNK - OVERLAP)]


def _snippet(content: str, query: str) -> str:
    words = [w.lower() for w in _TOKEN.findall(query) if len(w) >= 2]
    low = content.lower()
    hit = min((p for p in (low.find(w) for w in words) if p >= 0), default=0)
    start = max(0, hit - 80)
    piece = content[start:start + 240]
    for w in sorted(set(words), key=len, reverse=True):
        piece = re.sub(rf"(?i)(?<!\w)({re.escape(w)}\w*)", f"{_START}\\1{_END}", piece)
    return safe_snippet(("… " if start else "") + piece + (" …" if start + 240 < len(content) else ""))


class RagSearch:
    def __init__(self, db: Database, record=None, cfg: RagConfig | None = None, secret: bytes = b""):
        """record(actor, role, detail) writes an `llm_call` audit row for every Gemini call (via LlmGuard).
        secret: per-install key material; cache keys and values are HMACs under keys derived from it."""
        self.db, self.cfg = db, cfg or RagConfig.from_env()
        secret = secret or os.urandom(32)
        self._key_secret = hmac.new(secret, b"kavach rag cache key", hashlib.sha256).digest()
        self.guard = LlmGuard(record or (lambda *a: None), embed_model=self.cfg.embed_model,
                              embed_dim=self.cfg.embed_dim, gen_model=self.cfg.gen_model, timeout=self.cfg.timeout)
        self.meter = LoadMeter()
        self.cache = TTLCache(hmac.new(secret, b"kavach rag cache value", hashlib.sha256).digest())
        self.store = InMemoryDocumentStore(embedding_similarity_function="cosine")
        self._lock = threading.RLock()
        with db.tx() as c:
            c.execute(SCHEMA.strip().rstrip(";"))
        self._load()

    @property
    def ready(self) -> bool:
        return bool(_key())

    def _load(self) -> None:
        docs = [Document(id=f"{r['doc_id']}:{r['chunk_no']}", content=r["content"],
                         embedding=list(array("f", r["embedding"])), meta={"doc_id": r["doc_id"]})
                for r in self.db.all("SELECT * FROM rag_chunks")]
        if docs:
            with self._lock:
                self.store.write_documents(docs, policy="overwrite")

    def indexed(self) -> int:
        return self.db.one("SELECT COUNT(DISTINCT doc_id) AS n FROM rag_chunks")["n"]

    def index_doc(self, doc_id: str) -> int:
        """Chunk the (masked) index text of one document, embed with Gemini, persist and add to the store."""
        row = self.db.one("SELECT content FROM docs_fts WHERE doc_id = ?", (doc_id,))
        parts = [mask(p) for p in chunks(row["content"] if row else "")]
        if not parts or not self.ready:
            return 0
        vectors = self.guard.embed(parts, "RETRIEVAL_DOCUMENT", "system", "system", "embed_index")
        with self.db.tx() as c:
            c.execute("DELETE FROM rag_chunks WHERE doc_id = ?", (doc_id,))
            c.executemany("INSERT INTO rag_chunks VALUES (?,?,?,?)",
                          [(doc_id, i, p, array("f", v).tobytes()) for i, (p, v) in enumerate(zip(parts, vectors))])
        with self._lock:
            self.store.write_documents([Document(id=f"{doc_id}:{i}", content=p, embedding=v, meta={"doc_id": doc_id})
                                        for i, (p, v) in enumerate(zip(parts, vectors))], policy="overwrite")
        return len(parts)

    def index_async(self, doc_id: str) -> None:
        if self.ready:
            threading.Thread(target=self._safe_index, args=(doc_id,), daemon=True).start()

    def _safe_index(self, doc_id: str) -> None:
        try:
            self.index_doc(doc_id)
        except Exception as exc:
            log.warning("RAG indexing of %s failed (FTS still works): %s", doc_id, exc)

    def backfill(self) -> None:
        """Embed documents uploaded before the flag was on (or while Gemini was unreachable)."""
        if not self.ready:
            return
        for r in self.db.all("SELECT id FROM documents WHERE id NOT IN (SELECT DISTINCT doc_id FROM rag_chunks)"):
            self._safe_index(r["id"])

    def forget(self, doc_id: str) -> None:
        with self.db.tx() as c:
            c.execute("DELETE FROM rag_chunks WHERE doc_id = ?", (doc_id,))
        with self._lock:
            ids = [d.id for d in self.store.filter_documents({"field": "meta.doc_id", "operator": "==", "value": doc_id})]
            if ids:
                self.store.delete_documents(ids)

    # ---- query -------------------------------------------------------------------------------------------------------
    def should_use(self) -> tuple[bool, str]:
        if self.cfg.mode == "off":
            return False, "mode=off"
        if not self.ready:
            return False, "no GEMINI_API_KEY"
        if self.cfg.mode == "always":
            return True, "mode=always"
        return self.meter.high(self.cfg)

    def _scope_key(self, user: User, q: str, allowed: list[str]) -> str:
        # The exact set of files this user may see is part of the key: a transfer, delete or upload changes it,
        # so a cached answer can never outlive a change in who may see what.
        allowed_hash = hashlib.sha256("\n".join(sorted(allowed)).encode()).hexdigest()
        c = self.db.one("SELECT COUNT(*) AS n FROM rag_chunks")["n"]
        scope = {"all": "all", "dept": f"dept:{user.department}:{user.employee_id}"}.get(
            user.search_scope, f"own:{user.employee_id}")
        # v3: per-user (never shared between people, even with the same role), keyed with the install's secret so
        # two installs on one Redis can never read each other's entries. v2 entries are never read again.
        raw = f"v3|{user.username}|{user.role}|{scope}|{allowed_hash}.{c}|{mask(q).lower()}"
        return "kavach:rag:" + hmac.new(self._key_secret, raw.encode(), hashlib.sha256).hexdigest()

    def _outside_terms(self, user: User, q: str) -> list[str]:
        """Query words that name (or give the ID of) an employee outside the user's scope, and nobody inside it."""
        if user.search_scope == "all":
            return []
        words = {w.lower() for w in _TOKEN.findall(q) if len(w) >= 3}
        if not words:
            return []
        inside: set[str] = set()
        outside: set[str] = set()
        for r in self.db.all("SELECT employee_id, name, department FROM employees"):
            mine = r["employee_id"] == user.employee_id or (
                user.search_scope == "dept" and r["department"] == user.department)
            toks = {t.lower() for t in _TOKEN.findall(r["name"]) if len(t) >= 3} | {r["employee_id"].lower()}
            (inside if mine else outside).update(toks)
        return sorted(words & (outside - inside))

    def _allowed_ids(self, user: User) -> list[str]:
        cond, params = visible_clause(user, "d")
        return [r["id"] for r in self.db.all(f"SELECT d.id FROM documents d WHERE {cond}", params)]

    def _pipeline(self, user: User) -> Pipeline:
        p = Pipeline()
        p.add_component("embed", GeminiQueryEmbedder(self.guard, user.username, user.role))
        p.add_component("dense", InMemoryEmbeddingRetriever(self.store, top_k=self.cfg.top_k))
        p.add_component("bm25", InMemoryBM25Retriever(self.store, top_k=self.cfg.top_k))
        p.add_component("join", DocumentJoiner(join_mode="reciprocal_rank_fusion", top_k=self.cfg.top_k))
        p.connect("embed.embedding", "dense.query_embedding")
        p.connect("dense", "join")
        p.connect("bm25", "join")
        return p

    def search(self, user: User, q: str) -> dict | None:
        """Return {"hits": [...], "answer": str|None, "cached": bool} or None to fall back to FTS5."""
        allowed = self._allowed_ids(user)
        allowed_set = set(allowed)
        outside = self._outside_terms(user, q)
        guard = {"outside_scope_terms": len(outside)}
        key = self._scope_key(user, q, allowed)
        hit = self.cache.get(key)
        if hit is not None:
            # Re-authorise on read: never trust what came back from the cache.
            hits = [h for h in hit.get("hits", []) if isinstance(h, dict) and h.get("id") in allowed_set]
            answer = hit.get("answer") if len(hits) == len(hit.get("hits", [])) and not outside else None
            return {"hits": hits, "answer": answer, "cached": True, **guard}
        if not allowed:
            return {"hits": [], "answer": None, "cached": False, **guard}
        filters = {"field": "meta.doc_id", "operator": "in", "value": allowed}  # role gate BEFORE ranking
        mq = mask(q)
        try:
            out = self._pipeline(user).run({"embed": {"text": mq}, "dense": {"filters": filters},
                                            "bm25": {"query": mq, "filters": filters}},
                                           include_outputs_from={"dense", "bm25"})
        except Exception as exc:  # Gemini down, quota, index being written: never fail a search
            log.warning("RAG search failed, using FTS5: %s", exc)
            return None
        # Relevance gate. Lexical: the chunk contains a query word (BM25L scores are > 0 only then). Semantic: cosine
        # at or above min_similarity. A query naming someone outside scope gets lexical matches only.
        lexical = {d.id for d in out["bm25"]["documents"]}
        semantic = set() if outside else {d.id for d in out["dense"]["documents"]
                                          if (d.score or 0) >= self.cfg.min_similarity}
        chunks_ = [d for d in out["join"]["documents"]
                   if d.meta.get("doc_id") in allowed_set and (d.id in lexical or d.id in semantic)]
        best: dict[str, Document] = {}
        for d in chunks_:  # one result per document: its best chunk
            if d.meta["doc_id"] not in best:
                best[d.meta["doc_id"]] = d
        hits = [{"id": i, "score": round(float(d.score or 0), 4), "snippet_html": _snippet(d.content or "", q)}
                for i, d in best.items()]
        answer = None
        if self.cfg.answer and hits and not outside:
            answer = self.guard.answer(q, [(d.meta["doc_id"], d.content or "") for d in best.values()], allowed_set,
                                       lambda: self._outside(allowed_set), user.username, user.role)
        value = {"hits": hits, "answer": answer}
        self.cache.set(key, value, self.cfg.cache_ttl)
        return {**value, "cached": False, **guard}

    def _outside(self, allowed: set[str]) -> list[str]:
        """Chunks the user may NOT see: the guard blocks an answer that repeats any of them."""
        return [r["content"] for r in self.db.all("SELECT doc_id, content FROM rag_chunks") if r["doc_id"] not in allowed]

    def status(self) -> dict:
        use, reason = self.should_use()
        return {"mode": self.cfg.mode, "path_now": "rag" if use else "fts", "reason": reason,
                "load": self.meter.snapshot(), "thresholds": {"ocr_in_progress": self.cfg.ocr_busy,
                                                              "concurrent_searches": self.cfg.search_busy},
                "gemini": self.ready, "cache": self.cache.backend, "cache_ttl_seconds": self.cfg.cache_ttl,
                "min_similarity": self.cfg.min_similarity,
                "indexed_documents": self.indexed(), "embed_model": self.cfg.embed_model, "framework": "Haystack",
                "llm_guard": {"max_chunks": self.guard.max_chunks, "max_chars": self.guard.max_chars}}
