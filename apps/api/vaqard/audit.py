"""Append-only, hash-chained audit log with ML-DSA-65 signed checkpoints."""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone

from .crypto import KeyRing
from .db import Database

GENESIS = "0" * 64


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _entry_hash(prev_hash: str, ts: str, username: str, role: str, action: str,
                doc_id: str | None, doc_name: str | None, detail: str) -> str:
    body = json.dumps([prev_hash, ts, username, role, action, doc_id, doc_name, detail],
                      ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha3_256(body.encode()).hexdigest()


class AuditLog:
    def __init__(self, db: Database, keys: KeyRing):
        self.db = db
        self.keys = keys

    def record(self, username: str, role: str, action: str, doc_id: str | None = None,
               doc_name: str | None = None, detail: str = "") -> int:
        with self.db.tx() as c:
            last = c.execute("SELECT hash FROM audit_log ORDER BY id DESC LIMIT 1").fetchone()
            prev = last["hash"] if last else GENESIS
            ts = now_iso()
            h = _entry_hash(prev, ts, username, role, action, doc_id, doc_name, detail)
            cur = c.execute(
                "INSERT INTO audit_log (ts, username, role, action, doc_id, doc_name, detail, prev_hash, hash)"
                " VALUES (?,?,?,?,?,?,?,?,?)",
                (ts, username, role, action, doc_id, doc_name, detail, prev, h),
            )
            return int(cur.lastrowid)

    def list(self, limit: int, offset: int, action: str | None,
             outcome: str | None = None) -> tuple[int, list[dict]]:
        """outcome="allowed": file views/downloads that were served; "denied": every refused request."""
        conds: list[str] = []
        params: tuple = ()
        if action:
            conds.append("action = ?")
            params += (action,)
        if outcome == "allowed":
            conds.append("action IN ('view','download')")
        elif outcome == "denied":
            conds.append("action LIKE '%denied'")
        where = f"WHERE {' AND '.join(conds)}" if conds else ""
        total = self.db.one(f"SELECT COUNT(*) n FROM audit_log {where}", params)["n"]
        rows = self.db.all(f"SELECT * FROM audit_log {where} ORDER BY id DESC LIMIT ? OFFSET ?",
                           (*params, limit, offset))
        return total, [dict(r) for r in rows]

    def verify(self) -> dict:
        prev, checked, broken_at = GENESIS, 0, None
        heads: dict[int, str] = {}
        for r in self.db.all("SELECT * FROM audit_log ORDER BY id"):
            expect = _entry_hash(prev, r["ts"], r["username"], r["role"], r["action"], r["doc_id"],
                                 r["doc_name"], r["detail"])
            if r["prev_hash"] != prev or r["hash"] != expect:
                broken_at = r["id"]
                break
            prev = r["hash"]
            heads[r["id"]] = r["hash"]
            checked += 1
        checkpoints = []
        for cp in self.db.all("SELECT * FROM audit_checkpoints ORDER BY id"):
            msg = f"{cp['upto_id']}|{cp['chain_hash']}|{cp['ts']}".encode()
            valid = self.keys.verify(cp["signature"], msg) and heads.get(cp["upto_id"]) == cp["chain_hash"]
            checkpoints.append({"id": cp["id"], "upto_id": cp["upto_id"], "ts": cp["ts"],
                                "signature_alg": "ML-DSA-65", "valid": valid})
        ok = broken_at is None and all(c["valid"] for c in checkpoints)
        return {"ok": ok, "checked": checked, "broken_at": broken_at, "hash_alg": "SHA3-256",
                "checkpoints": checkpoints}

    def seal(self) -> dict:
        head = self.db.one("SELECT id, hash FROM audit_log ORDER BY id DESC LIMIT 1")
        if head is None:
            raise ValueError("Nothing to seal yet")
        ts = now_iso()
        sig = self.keys.sign(f"{head['id']}|{head['hash']}|{ts}".encode())
        with self.db.tx() as c:
            cur = c.execute("INSERT INTO audit_checkpoints (upto_id, chain_hash, ts, signature) VALUES (?,?,?,?)",
                            (head["id"], head["hash"], ts, sig))
        return {"id": cur.lastrowid, "upto_id": head["id"], "ts": ts, "signature_alg": "ML-DSA-65",
                "signature_bytes": len(sig), "valid": True}
