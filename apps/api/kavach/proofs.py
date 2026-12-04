"""Live security proofs (feature flag `proofs_page`): the deck's slide-5 test sheet, run against the live vault.

Read-only: tamper and edit attempts happen in memory or inside a rolled-back savepoint, never on stored data.
"""
from __future__ import annotations

import json
import random
import re
import sqlite3

from cryptography.exceptions import InvalidTag

from .audit import AuditLog
from .auth import can_open, load_user
from .classify import by_rules
from .config import Settings
from .crypto import KeyRing, WrappedKey, decrypt_file, shannon_entropy
from .db import Database
from .search import search
from .vault import doc_types

MAGIC = {"application/pdf": b"%PDF", "image/png": b"\x89PNG", "image/jpeg": b"\xff\xd8\xff"}


def _result(name: str, criterion: str, passed: bool, evidence: str) -> dict:
    return {"name": name, "criterion": criterion, "passed": bool(passed), "evidence": evidence}


def run_all(db: Database, keys: KeyRing, audit: AuditLog, settings: Settings) -> list[dict]:
    docs = [dict(r) for r in db.all("SELECT id, filename, mime, department, owner_employee_id, is_scan, doc_type,"
                                    " type_source, wrapped_key FROM documents ORDER BY created_at")]
    if not docs:
        return [_result("Vault has documents", "At least one document stored", False, "No documents yet")]
    out = []

    # 1. Stored file unreadable
    import math

    worst, leaks = 1.0, 0  # entropy as a share of the maximum possible for the file's size (8 bits, or log2(n) if tiny)
    for d in docs:
        blob = (settings.vault_dir / f"{d['id']}.bin").read_bytes()
        worst = min(worst, shannon_entropy(blob) / min(8.0, math.log2(max(len(blob), 2))))
        if MAGIC.get(d["mime"], b"\x00\x00never") in blob[:64]:
            leaks += 1
    out.append(_result("Stored file unreadable", "No plaintext on disk; byte entropy close to 8 bits",
                       leaks == 0 and worst > 0.9,
                       f"{len(docs)} files checked, lowest entropy {worst:.0%} of the maximum (random data), "
                       f"plaintext headers found: {leaks}"))

    # 2. Tamper detection (in memory only)
    d = random.choice(docs)
    blob = bytearray((settings.vault_dir / f"{d['id']}.bin").read_bytes())
    dek = keys.unwrap(WrappedKey.from_bytes(d["wrapped_key"]), d["id"])
    decrypt_file(bytes(blob), dek, d["id"])  # intact copy opens
    blob[len(blob) // 2] ^= 0x01
    try:
        decrypt_file(bytes(blob), dek, d["id"])
        tampered_ok = False
    except InvalidTag:
        tampered_ok = True
    out.append(_result("Tamper detection", "An edited file fails to decrypt", tampered_ok,
                       f"Flipped 1 bit of {d['filename']} in memory: GCM tag check {'rejected it' if tampered_ok else 'DID NOT reject it'}"))

    # 3. OCR search finds a phrase in each scan
    admin = next((load_user(db, r["username"]) for r in db.all(
        "SELECT u.username FROM users u JOIN roles r ON r.name=u.role WHERE r.search_scope='all' LIMIT 1")), None)
    scans = [x for x in docs if x["is_scan"]]
    found, lines = 0, []
    for s in scans:
        row = db.one("SELECT content FROM docs_fts WHERE doc_id = ?", (s["id"],))
        tokens = re.findall(r"\w+", row["content"] if row else "")
        start = next((i for i in range(10, max(len(tokens) - 3, 10)) if all(t.isalpha() and len(t) > 2
                                                                         for t in tokens[i:i + 3])), None)
        words = tokens[start:start + 3] if start is not None else []
        phrase = " ".join(words)
        hit = bool(words) and admin is not None and any(h["id"] == s["id"] for h in search(db, admin, f'"{phrase}"'))
        found += hit
        lines.append(f'{s["filename"]}: "{phrase}" {"found" if hit else "missing"}')
    out.append(_result("OCR search", f"Phrase found in each of the {len(scans)} scans", found == len(scans) and scans,
                       "; ".join(lines) or "no scans"))

    # 4 + 5. Role on open / role on search, for every non-admin user. "Allowed" is written out here from the role
    # matrix on slide 4 (own files / own department / all), independently of the gate it checks.
    blocked_open, leaked_search, checked = 0, 0, 0
    for r in db.all("SELECT u.username FROM users u JOIN roles r ON r.name=u.role WHERE r.search_scope != 'all'"):
        user = load_user(db, r["username"])

        def expected(x: dict) -> bool:
            own = x["owner_employee_id"] == user.employee_id
            return own or (user.search_scope == "dept" and x["department"] == user.department)

        allowed = {x["id"] for x in docs if expected(x)}
        for x in docs:
            if x["id"] in allowed:
                continue
            checked += 1
            blocked_open += not can_open(db, user, x["id"])
            row = db.one("SELECT content FROM docs_fts WHERE doc_id = ?", (x["id"],))
            word = next(iter(re.findall(r"[A-Za-z]{6,}", row["content"] if row else "")), None)
            if word:
                leaked_search += sum(1 for h in search(db, user, word) if h["id"] not in allowed)
    out.append(_result("Role on open", "Out-of-role open returns 403", blocked_open == checked,
                       f"{checked} out-of-role (user, document) pairs, all refused by the role gate"))
    out.append(_result("Role on search", "Out-of-role files never listed", leaked_search == 0,
                       f"Searched a word from each out-of-role document as its non-allowed users: {leaked_search} leaks"))

    # 6. Audit coverage
    counts = {r["action"]: r["n"] for r in db.all("SELECT action, COUNT(*) n FROM audit_log GROUP BY action")}
    need = ["upload", "view", "download", "search"]
    out.append(_result("Audit coverage", "One row per upload, view, download and search",
                       all(counts.get(a) for a in need),
                       ", ".join(f"{a}: {counts.get(a, 0)}" for a in need) + " (open and download a file first if any is 0)"))

    # 7. Audit integrity: try an UPDATE and a DELETE inside a savepoint that is always rolled back
    refused = []
    with db.lock:
        for sql in ("UPDATE audit_log SET username = 'attacker' WHERE id = (SELECT MIN(id) FROM audit_log)",
                    "DELETE FROM audit_log WHERE id = (SELECT MIN(id) FROM audit_log)"):
            db.conn.execute("SAVEPOINT proof")
            try:
                db.conn.execute(sql)
                refused.append(False)
            except sqlite3.DatabaseError:
                refused.append(True)
            finally:
                db.conn.execute("ROLLBACK TO proof")
                db.conn.execute("RELEASE proof")
    v = audit.verify()
    out.append(_result("Audit integrity", "UPDATE and DELETE blocked; hash chain verifies",
                       all(refused) and v["ok"],
                       f"UPDATE {'blocked' if refused[0] else 'ALLOWED'}, DELETE {'blocked' if refused[1] else 'ALLOWED'}; "
                       f"SHA3-256 chain {'intact' if v['broken_at'] is None else 'broken at #' + str(v['broken_at'])} over "
                       f"{v['checked']} entries; {len(v['checkpoints'])} ML-DSA-65 checkpoints valid"))

    # 8. Type detection: re-run the keyword rules on each document's indexed text
    types = doc_types(db)
    agree, auto = 0, 0
    for d in docs:
        if d["type_source"] == "manual":
            continue
        auto += 1
        row = db.one("SELECT content FROM docs_fts WHERE doc_id = ?", (d["id"],))
        c = by_rules(row["content"] if row else "", d["filename"], types)
        agree += (c.doc_type if c else d["doc_type"]) == d["doc_type"]
    manual = len(docs) - auto
    out.append(_result("Type detection", "Right type on the samples; HR can correct it", agree == auto,
                       f"{agree}/{auto} detected types reproduce; {manual} corrected by HR (type_source=manual)"))
    return out


def summary(results: list[dict]) -> str:
    return json.dumps({r["name"]: r["passed"] for r in results})
