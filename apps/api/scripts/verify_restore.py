"""Restore drill check: does a restored /data open with this master key, and is it untouched?

    python scripts/verify_restore.py --data /restore/data --key /run/master_key [--checkpoints copy.json]

1. Every stored document decrypts (AES-256-GCM tag + ML-KEM/X25519 key unwrap) with this key.
2. The audit hash chain verifies end to end and every ML-DSA-65 checkpoint signature is valid.
3. With --checkpoints (the off-server copy uploaded with the backup): each copied checkpoint is in the restored log
   with the same chain hash, so a rewritten log can't pass even if it was re-signed on the server.
Prints counts only (no names or content). Exit 0 = drill passed.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from vaqard.audit import AuditLog  # noqa: E402
from vaqard.config import Settings  # noqa: E402
from vaqard.crypto import KeyRing, read_master_secret  # noqa: E402
from vaqard.db import Database  # noqa: E402
from vaqard.vault import open_plaintext  # noqa: E402


def check(data: Path, key: Path, copy: Path | None = None) -> list[str]:
    problems: list[str] = []
    s = Settings(data_dir=data, master_key_file=key, features=frozenset(), ollama_url="", ollama_model="none",
                 ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=False)
    if not s.db_path.exists():
        return [f"no database at {s.db_path}"]
    db, keys = Database(s.db_path), KeyRing(read_master_secret(key))
    ids = [r["id"] for r in db.all("SELECT id FROM documents")]
    bad = 0
    for doc_id in ids:
        try:
            open_plaintext(db, keys, s, doc_id)
        except Exception:  # noqa: BLE001 - missing file, wrong key or tampered ciphertext all count as a failure
            bad += 1
    print(f"documents: {len(ids) - bad} of {len(ids)} decrypt")
    if bad:
        problems.append(f"{bad} documents do not decrypt with this key")
    v = AuditLog(db, keys).verify()
    print(f"audit chain: {v['checked']} entries, {len(v['checkpoints'])} signed checkpoints, ok={v['ok']}")
    if not v["ok"]:
        problems.append(f"audit chain broken at entry {v['broken_at']}" if v["broken_at"] else "a checkpoint fails")
    if copy:
        heads = {r["id"]: r["chain_hash"] for r in db.all("SELECT id, chain_hash FROM audit_checkpoints")}
        copied = json.loads(copy.read_text())["checkpoints"]
        missing = [c["id"] for c in copied if heads.get(c["id"]) != c["chain_hash"]]
        print(f"off-server checkpoint copy: {len(copied) - len(missing)} of {len(copied)} match")
        if missing:
            problems.append(f"checkpoints {missing} differ from the off-server copy")
    return problems


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="verify_restore")
    ap.add_argument("--data", required=True, type=Path)
    ap.add_argument("--key", required=True, type=Path)
    ap.add_argument("--checkpoints", type=Path)
    a = ap.parse_args(argv)
    problems = check(a.data, a.key, a.checkpoints)
    for p in problems:
        print(f"FAIL: {p}", file=sys.stderr)
    print("restore drill passed" if not problems else "restore drill FAILED")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
