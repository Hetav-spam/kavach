"""Show the load-aware search switch (VAQARD_FEATURES=rag_search) to a panel.

Fires bursts of concurrent searches and prints which path answered each one (fts, rag, rag cached).
Usage: python scripts/load_demo.py --url https://kavach.example --user admin [--query "relocation bonus"] [--burst 16]
The password is asked for, never passed on the command line. Every search is a real, audited search.
"""
from __future__ import annotations

import argparse
import collections
import getpass
import time
from concurrent.futures import ThreadPoolExecutor

import httpx


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True)
    ap.add_argument("--user", required=True)
    ap.add_argument("--query", default="relocation bonus")
    ap.add_argument("--burst", type=int, default=16)
    a = ap.parse_args()
    base = a.url.rstrip("/") + "/api"
    with httpx.Client(timeout=30) as c:
        r = c.post(f"{base}/auth/login", json={"username": a.user, "password": getpass.getpass("Password: ")})
        r.raise_for_status()
        token = r.json().get("token")
        if not token:
            raise SystemExit("This account needs an emailed sign-in code; use a trusted browser account.")
        h = {"Authorization": f"Bearer {token}"}
        print("status:", c.get(f"{base}/search/status", headers=h).json())

        def one(_):
            t = time.perf_counter()
            j = c.get(f"{base}/search", params={"q": a.query}, headers=h).json()
            label = j.get("path", "fts") + (" cached" if j.get("cached") else "")
            return label, (time.perf_counter() - t) * 1000

        print("1 search (low load):", one(0))
        for round_ in (1, 2):
            with ThreadPoolExecutor(a.burst) as pool:
                out = list(pool.map(one, range(a.burst)))
            counts = collections.Counter(p for p, _ in out)
            avg = sum(ms for _, ms in out) / len(out)
            print(f"burst {round_}: {a.burst} at once -> {dict(counts)}, avg {avg:.0f} ms")


if __name__ == "__main__":
    main()
