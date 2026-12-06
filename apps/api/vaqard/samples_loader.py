"""Load the 10 fictional sample documents through the real upload pipeline on first start."""
from __future__ import annotations

import logging

from .audit import AuditLog
from .config import Settings
from .crypto import KeyRing
from .db import Database
from .seed import SAMPLE_OWNERS, SAMPLES_DIR
from .vault import store

log = logging.getLogger("vaqard.seed")


def load_samples(db: Database, keys: KeyRing, settings: Settings) -> int:
    audit = AuditLog(db, keys)
    if not all((SAMPLES_DIR / name).exists() for name in SAMPLE_OWNERS):
        from .samples_gen import main as generate

        generate()  # samples are generated, not committed (fictional data, deterministic seed)
    n = 0
    for name, owner in SAMPLE_OWNERS.items():
        path = SAMPLES_DIR / name
        if not path.exists():
            log.warning("sample missing: %s (run scripts/make_samples.py)", name)
            continue
        s = store(db, keys, settings, data=path.read_bytes(), filename=name, owner_employee_id=owner,
                  uploaded_by="seed")
        c = s.classification
        audit.record("seed", "system", "upload", s.doc_id, name, f"type={c.doc_type} via {c.source}")
        n += 1
    log.info("seeded %d sample documents", n)
    return n
