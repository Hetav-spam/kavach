"""scripts/verify_restore.py: a restored copy passes; a tampered file, a rewritten log or a checkpoint that no longer
matches the off-server copy fails the drill."""
from __future__ import annotations

import importlib.util
import json
import shutil
from pathlib import Path

from fastapi.testclient import TestClient
from test_commercial import CODE, _admin, _settings

from vaqard.main import create_app

_spec = importlib.util.spec_from_file_location("verify_restore",
                                               Path(__file__).parents[1] / "scripts" / "verify_restore.py")
vr = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vr)


def _install(tmp_path):
    s = _settings(tmp_path, setup_code=CODE)
    c = TestClient(create_app(s))
    h = _admin(c)
    c.post("/api/documents", data={"owner_employee_id": "E001"},
           files={"file": ("policy.txt", b"Leave policy: 24 days.", "text/plain")}, headers=h)
    c.post("/api/audit/seal", headers=h)
    cps = [{**dict(r), "signature": r["signature"].hex()}
           for r in c.app.state.db.all("SELECT id, upto_id, chain_hash, ts, signature FROM audit_checkpoints")]
    copy = tmp_path / "copy.json"
    copy.write_text(json.dumps({"checkpoints": cps}))
    restored = tmp_path / "restored"
    shutil.copytree(s.data_dir, restored)
    return s, restored, copy


def test_a_good_restore_passes(tmp_path):
    s, restored, copy = _install(tmp_path)
    assert vr.check(restored, s.master_key_file, copy) == []


def test_tampering_fails_the_drill(tmp_path):
    s, restored, copy = _install(tmp_path)
    blob = next((restored / "vault").glob("*.bin"))
    blob.write_bytes(blob.read_bytes()[:-1] + b"\x00")
    # The off-server copy remembers a different chain head than the restored log (a rewritten, re-signed log)
    copy.write_text(json.dumps({"checkpoints": [{**c, "chain_hash": "f00d"}
                                                for c in json.loads(copy.read_text())["checkpoints"]]}))
    problems = vr.check(restored, s.master_key_file, copy)
    assert any("decrypt" in p for p in problems) and any("off-server copy" in p for p in problems)
