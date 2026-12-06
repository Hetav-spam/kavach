"""Per-client sliding-window rate limits (guardrail against brute force, scraping and LLM spend).

One uvicorn process per install, so in-process counters are exact. Keys are hashed bucket + client (IP or username).
"""
from __future__ import annotations

import hashlib
import threading
import time
from collections import deque

# bucket: (max requests, window seconds). Generous for people, tight for scripts.
LIMITS: dict[str, tuple[int, int]] = {
    "login": (10, 60),        # per IP, on top of the per-account lockout
    "otp": (10, 60),          # code entry + resend, per IP
    "setup": (5, 600),        # first-run setup code guesses, per IP
    "upload": (60, 60),       # per user
    "search": (60, 60),       # per user (RAG/Gemini calls sit behind search)
    "download": (120, 60),    # file views + downloads, per user (bulk export of the vault)
    "api": (600, 60),         # everything under /api, per IP
}


class RateLimiter:
    def __init__(self, limits: dict[str, tuple[int, int]] | None = None):
        self.limits = dict(limits or LIMITS)
        self._hits: dict[str, deque[float]] = {}
        self._lock = threading.Lock()

    def hit(self, bucket: str, who: str) -> int:
        """Count one request. Returns 0 if allowed, else the seconds to wait."""
        limit, window = self.limits[bucket]
        key = hashlib.sha256(f"{bucket}:{who}".encode()).hexdigest()
        now = time.monotonic()
        with self._lock:
            q = self._hits.setdefault(key, deque())
            while q and q[0] <= now - window:
                q.popleft()
            if len(q) >= limit:
                return int(q[0] + window - now) + 1
            q.append(now)
            if len(self._hits) > 50_000:  # drop idle keys so memory stays bounded
                self._hits = {k: v for k, v in self._hits.items() if v and v[-1] > now - 3600}
            return 0
