"""Document type detection: keyword rules first, Ollama (local or Ollama Cloud) as fallback, then "Other".

Rules come from the doc_types table, so a new type is one row with its keywords: no code change.
"""
from __future__ import annotations

import json
import logging
import os
import re
from dataclasses import dataclass, field

import httpx

log = logging.getLogger("kavach.classify")
FALLBACK_TYPE = "Other"


@dataclass
class Classification:
    doc_type: str
    source: str  # rules | ollama | fallback | manual
    confidence: float
    matched: list[str] = field(default_factory=list)


def by_rules(text: str, filename: str, types: dict[str, list[str]]) -> Classification | None:
    hay = f"{filename}\n{text}".lower()
    scores: dict[str, list[str]] = {}
    for name, keywords in types.items():
        hits = [k for k in keywords if re.search(r"(?<!\w)" + re.escape(k) + r"(?!\w)", hay)]
        if hits:
            scores[name] = hits
    if not scores:
        return None
    ranked = sorted(scores.items(), key=lambda kv: len(kv[1]), reverse=True)
    best, hits = ranked[0]
    runner_up = len(ranked[1][1]) if len(ranked) > 1 else 0
    if len(hits) == runner_up:  # tie: let the model decide
        return None
    confidence = min(0.99, 0.6 + 0.1 * len(hits) - 0.05 * runner_up)
    return Classification(best, "rules", round(confidence, 2), hits)


def by_ollama(text: str, filename: str, allowed: list[str], url: str, model: str, timeout: float) -> Classification | None:
    if not url or os.environ.get("KAVACH_OLLAMA_DISABLED") == "1":
        return None
    headers = {"Content-Type": "application/json"}
    key = os.environ.get("OLLAMA_API_KEY")
    if key:
        headers["Authorization"] = f"Bearer {key}"
    prompt = (
        "You label HR documents. Choose exactly one type from this list: "
        + ", ".join(allowed)
        + '. Reply with JSON only: {"doc_type": "<one of the list>", "confidence": <0..1>}.\n\n'
        f"File name: {filename}\nText (first 2,000 characters):\n{text[:2000]}"
    )
    body = {"model": model, "stream": False, "format": "json", "options": {"temperature": 0},
            "messages": [{"role": "user", "content": prompt}]}
    try:
        r = httpx.post(f"{url}/api/chat", json=body, headers=headers, timeout=timeout)
        r.raise_for_status()
        content = r.json()["message"]["content"]
        data = json.loads(content[content.find("{"): content.rfind("}") + 1])
        label = str(data.get("doc_type", "")).strip()
        match = next((t for t in allowed if t.lower() == label.lower()), None)
        if not match:
            return None
        conf = float(data.get("confidence", 0.6))
        return Classification(match, "ollama", round(max(0.0, min(conf, 1.0)), 2))
    except Exception as exc:  # network, auth, bad JSON: never block an upload on the model
        log.warning("Ollama classification unavailable: %s", exc)
        return None


def classify(text: str, filename: str, types: dict[str, list[str]], url: str, model: str,
             timeout: float) -> Classification:
    return (
        by_rules(text, filename, types)
        or by_ollama(text, filename, list(types), url, model, timeout)
        or Classification(FALLBACK_TYPE, "fallback", 0.0)
    )
