"""Document type detection: keyword rules first, then the AI provider, then "Other".

AI provider (`KAVACH_AI_PROVIDER`): `ollama` (default; local Ollama or Ollama Cloud, as the hackathon playbook requires),
`gemini` (Google Gemini API, for the hosted product), or `none` (rules only).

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
    source: str  # rules | ollama | gemini | fallback | manual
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


def _prompt(text: str, filename: str, allowed: list[str]) -> str:
    return (
        "You label HR documents. Choose exactly one type from this list: "
        + ", ".join(allowed)
        + '. Reply with JSON only: {"doc_type": "<one of the list>", "confidence": <0..1>}.\n\n'
        f"File name: {filename}\nText (first 2,000 characters):\n{text[:2000]}"
    )


def _pick(content: str, allowed: list[str], source: str) -> Classification | None:
    data = json.loads(content[content.find("{"): content.rfind("}") + 1])
    label = str(data.get("doc_type", "")).strip()
    match = next((t for t in allowed if t.lower() == label.lower()), None)
    if not match:
        return None
    conf = float(data.get("confidence", 0.6))
    return Classification(match, source, round(max(0.0, min(conf, 1.0)), 2))


def by_gemini(text: str, filename: str, allowed: list[str], timeout: float) -> Classification | None:
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        return None
    from .llm_guard import redact, strip_injection  # same PII + injection filter as the RAG path

    model = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")
    text = strip_injection(redact(text[:4000]))[0]
    body = {"contents": [{"role": "user", "parts": [{"text": _prompt(text, filename, allowed)}]}],
            "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}
    try:
        r = httpx.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                       json=body, headers={"x-goog-api-key": key}, timeout=timeout)
        r.raise_for_status()
        parts = r.json()["candidates"][0]["content"]["parts"]
        return _pick("".join(p.get("text", "") for p in parts), allowed, "gemini")
    except Exception as exc:  # network, quota, bad JSON: never block an upload on the model
        log.warning("Gemini classification unavailable: %s", exc)
        return None


def by_ollama(text: str, filename: str, allowed: list[str], url: str, model: str, timeout: float) -> Classification | None:
    if not url or os.environ.get("KAVACH_OLLAMA_DISABLED") == "1":
        return None
    headers = {"Content-Type": "application/json"}
    key = os.environ.get("OLLAMA_API_KEY")
    if key:
        headers["Authorization"] = f"Bearer {key}"
    prompt = _prompt(text, filename, allowed)
    body = {"model": model, "stream": False, "format": "json", "options": {"temperature": 0},
            "messages": [{"role": "user", "content": prompt}]}
    try:
        r = httpx.post(f"{url}/api/chat", json=body, headers=headers, timeout=timeout)
        r.raise_for_status()
        return _pick(r.json()["message"]["content"], allowed, "ollama")
    except Exception as exc:  # network, auth, bad JSON: never block an upload on the model
        log.warning("Ollama classification unavailable: %s", exc)
        return None


def classify(text: str, filename: str, types: dict[str, list[str]], url: str, model: str,
             timeout: float) -> Classification:
    rules = by_rules(text, filename, types)
    if rules:
        return rules
    provider = os.environ.get("KAVACH_AI_PROVIDER", "ollama").lower()
    ai = None
    if provider == "gemini":
        ai = by_gemini(text, filename, list(types), timeout)
    elif provider == "ollama":
        ai = by_ollama(text, filename, list(types), url, model, timeout)
    return ai or Classification(FALLBACK_TYPE, "fallback", 0.0)
