"""Full-text search over OCR text with SQLite FTS5 + bm25. The role filter is part of the SQL WHERE clause,
so documents outside the user's scope are never ranked, counted or returned."""
from __future__ import annotations

import html
import re

from .auth import User, visible_clause
from .db import Database

_START, _END = "\x02", "\x03"
_TOKEN = re.compile(r"[\w₹]+", re.UNICODE)


def to_fts_query(q: str) -> str | None:
    """Turn free text into a safe FTS5 query. "quoted text" → phrase; other words AND-ed; last word prefix-matched."""
    phrases = re.findall(r'"([^"]+)"', q)
    rest = re.sub(r'"[^"]*"', " ", q)
    parts = []
    for p in phrases:
        toks = _TOKEN.findall(p)
        if toks:
            parts.append('"' + " ".join(toks) + '"')
    words = _TOKEN.findall(rest)
    for i, w in enumerate(words):
        parts.append(f'"{w}"' + ("*" if i == len(words) - 1 and not phrases and len(w) >= 3 else ""))
    return " AND ".join(parts) if parts else None


def safe_snippet(raw: str) -> str:
    escaped = html.escape(raw, quote=False)
    return escaped.replace(_START, "<mark>").replace(_END, "</mark>").replace("\n", " ")


def search(db: Database, user: User, q: str, limit: int = 25) -> list[dict]:
    fts = to_fts_query(q)
    if not fts:
        return []
    cond, params = visible_clause(user, "d")
    rows = db.all(
        f"""
        SELECT d.id, bm25(docs_fts, 0.0, 2.0, 1.0) AS rank,
               snippet(docs_fts, 2, '{_START}', '{_END}', ' … ', 16) AS snip
        FROM docs_fts JOIN documents d ON d.id = docs_fts.doc_id
        WHERE docs_fts MATCH ? AND {cond}
        ORDER BY rank LIMIT ?
        """,
        (fts, *params, limit),
    )
    return [{"id": r["id"], "score": round(-r["rank"], 3), "snippet_html": safe_snippet(r["snip"] or "")} for r in rows]
