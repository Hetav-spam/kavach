"""Split recovery key (VAQARD_FEATURES=split_recovery): any k of n shares rebuild the master key."""
from __future__ import annotations

import io
import itertools
import secrets
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from vaqard import shamir
from vaqard.config import Settings
from vaqard.crypto import write_master_secret
from vaqard.main import create_app

PW = "Correct-Horse-42"
CODE = "orion-provisioned-7731"
SETUP = {"company": "Orion BPO Services (fictional)", "name": "Asha Rao", "username": "asha", "password": PW,
         "employee_id": "E001", "department": "HR", "setup_code": CODE}
API = Path(__file__).resolve().parents[1]


def _client(tmp, features):
    key = tmp / "secrets" / "master_key"
    write_master_secret(key)
    s = Settings(data_dir=tmp / "data", master_key_file=key, features=features, ollama_url="", ollama_model="none",
                 ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=False, setup_code=CODE)
    c = TestClient(create_app(s))
    r = c.post("/api/setup", json=SETUP)
    assert r.status_code == 200, r.text
    return c, {"Authorization": f"Bearer {r.json()['token']}"}, key


def test_field_tables_are_a_permutation():
    assert sorted(shamir._EXP[:255]) == list(range(1, 256))


@pytest.mark.parametrize("n,k", [(2, 2), (3, 2), (5, 3), (10, 10)])
def test_every_k_subset_rebuilds_and_fewer_do_not(n, k):
    secret = secrets.token_bytes(32)
    shares = shamir.split(secret, n, k)
    for subset in itertools.combinations(shares, k):
        assert shamir.combine(list(subset)) == secret
    if k > 2:
        assert shamir.combine(shares[: k - 1]) != secret


def test_bad_shares_are_caught():
    secret = secrets.token_bytes(32)
    lines = [shamir.encode(3, x, "a" * 24, y) for x, y in shamir.split(secret, 5, 3)]
    assert shamir.rebuild(lines[1:4])[0] == secret
    typo = lines[0][:30] + ("0" if lines[0][30] != "0" else "1") + lines[0][31:]
    with pytest.raises(shamir.ShareError, match="typo"):
        shamir.rebuild([typo, lines[1], lines[2]])
    with pytest.raises(shamir.ShareError, match="needs 3"):
        shamir.rebuild([lines[0], lines[1], lines[1]])
    other = [shamir.encode(3, x, "b" * 24, y) for x, y in shamir.split(secret, 5, 3)]
    with pytest.raises(shamir.ShareError, match="different recovery kits"):
        shamir.rebuild([lines[0], lines[1], other[2]])


def test_split_kit_off_by_default(tmp_path):
    c, h, _ = _client(tmp_path, frozenset())
    assert c.get("/api/recovery-key", params={"shares": 5, "threshold": 3}, headers=h).status_code == 404


def test_split_kit_download_confirm_and_offline_rebuild(tmp_path):
    c, h, key_file = _client(tmp_path, frozenset({"split_recovery"}))
    assert c.get("/api/recovery-key", params={"shares": 3, "threshold": 4}, headers=h).status_code == 422
    r = c.get("/api/recovery-key", params={"shares": 5, "threshold": 3}, headers=h)
    assert r.status_code == 200 and r.headers["content-type"] == "application/zip"
    z = zipfile.ZipFile(io.BytesIO(r.content))
    files = sorted(n for n in z.namelist() if "share" in n)
    assert len(files) == 5
    texts = [z.read(n).decode() for n in files]
    real = key_file.read_text().strip()
    assert all(real not in t for t in texts)  # no file holds the key itself
    # confirm with the last 8 characters of share 1's line
    line1 = shamir.LINE_RE.search(texts[0]).group(0)
    assert c.post("/api/recovery-key/confirm", headers=h, json={"last_chars": real[-8:]}).status_code == 422
    assert c.post("/api/recovery-key/confirm", headers=h, json={"last_chars": line1[-8:]}).json() == {"confirmed": True}
    assert c.get("/api/recovery-key", params={"shares": 5, "threshold": 3}, headers=h).status_code == 410
    # offline rebuild with the script, from any three share files
    paths = []
    for i in (1, 3, 4):
        p = tmp_path / f"s{i}.txt"
        p.write_text(texts[i])
        paths.append(str(p))
    out = subprocess.run([sys.executable, str(API / "scripts" / "recover_key.py"), *paths],
                         capture_output=True, text=True, timeout=60)
    assert out.returncode == 0, out.stderr
    assert out.stdout.strip() == real and "verified" in out.stderr
    two = subprocess.run([sys.executable, str(API / "scripts" / "recover_key.py"), *paths[:2]],
                         capture_output=True, text=True, timeout=60)
    assert two.returncode == 1 and "needs 3" in two.stderr
    row = c.get("/api/audit", params={"action": "recovery_key_download", "limit": 1}, headers=h).json()["entries"][0]
    assert "5 shares, any 3" in row["detail"]
