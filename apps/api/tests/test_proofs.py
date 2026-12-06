"""The results-and-evidence test sheet from the deck (slide 5), as automated tests."""
from __future__ import annotations

import hashlib
import sqlite3

import fitz
import pytest
from fastapi.testclient import TestClient

from vaqard.config import ALL_FEATURES, NEEDS_SETUP, Settings
from vaqard.crypto import write_master_secret
from vaqard.main import create_app
from vaqard.seed import SAMPLE_OWNERS, SAMPLES_DIR
from vaqard.vault import open_plaintext


def _settings(tmp_path, features=frozenset()) -> Settings:
    key = tmp_path / "secrets" / "master_key"
    if not key.exists():
        write_master_secret(key)
    return Settings(data_dir=tmp_path / "data", master_key_file=key, features=frozenset(features),
                    ollama_url="", ollama_model="none", ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None,
                    seed_demo=True)


@pytest.fixture(scope="module")
def env(tmp_path_factory):
    tmp = tmp_path_factory.mktemp("vaqard")
    settings = _settings(tmp, set(ALL_FEATURES) - NEEDS_SETUP)  # email_otp: test_email_otp.py
    app = create_app(settings)
    return TestClient(app), settings


def login(client, username):
    r = client.post("/api/auth/login", json={"username": username, "password": "kavach123"})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['token']}"}


def docs(client, h):
    return {d["filename"]: d for d in client.get("/api/documents", headers=h).json()}


def test_seed_has_10_documents_4_scans(env):
    client, _ = env
    all_docs = docs(client, login(client, "admin"))
    assert len(all_docs) == 10
    assert sum(d["is_scan"] for d in all_docs.values()) == 4


def test_stored_file_unreadable(env):
    """No plaintext on disk; byte entropy close to 8 bits."""
    client, settings = env
    h = login(client, "admin")
    for name, d in docs(client, h).items():
        blob = (settings.vault_dir / f"{d['id']}.bin").read_bytes()
        original = (SAMPLES_DIR / name).read_bytes()
        # Deterministic: our own header first, never the file's; a 4-byte "%PDF" anywhere in random ciphertext
        # turns up by chance (about once per 4 GB), so only long runs of plaintext count as a leak.
        assert blob[:4] == b"KVC1" and original[:4] != b"KVC1"
        assert original[:64] not in blob and b"relocation bonus" not in blob
    proof = client.get(f"/api/documents/{docs(client, h)['offer_EMP0142.scan.pdf']['id']}/vault-proof", headers=h).json()
    assert proof["entropy_bits_per_byte"] > 7.9
    # opening through the API gives back the exact original bytes
    d = docs(client, h)["offer_EMP0142.scan.pdf"]
    plain, _ = open_plaintext(client.app.state.db, client.app.state.keys, settings, d["id"])
    assert hashlib.sha256(plain).digest() == hashlib.sha256((SAMPLES_DIR / "offer_EMP0142.scan.pdf").read_bytes()).digest()
    # ...but every copy served to a person carries the compulsory watermark
    r = client.get(f"/api/documents/{d['id']}/view", headers=h)
    assert r.content != plain and r.content[:4] == b"%PDF"


def test_tamper_detection(env, tmp_path):
    client, settings = env
    h = login(client, "admin")
    d = docs(client, h)["payslip_EMP0231_oct2026.pdf"]
    path = settings.vault_dir / f"{d['id']}.bin"
    original = path.read_bytes()
    try:
        flipped = bytearray(original)
        flipped[100] ^= 0x01
        path.write_bytes(bytes(flipped))
        r = client.get(f"/api/documents/{d['id']}/view", headers=h)
        assert r.status_code == 409
    finally:
        path.write_bytes(original)
    assert client.get(f"/api/documents/{d['id']}/view", headers=h).status_code == 200


@pytest.mark.parametrize("scan,phrase", [
    ("offer_EMP0142.scan.pdf", "relocation bonus"),
    ("aadhaar_EMP0207_finance_id.png", "masked copy"),
    ("appraisal_EMP0118_2026.scan.pdf", "exceeds expectations"),
    ("relieving_EMP0175.scan.pdf", "last working day"),
])
def test_ocr_search_finds_phrase_in_each_scan(env, scan, phrase):
    client, _ = env
    h = login(client, "admin")
    r = client.get("/api/search", params={"q": f'"{phrase}"'}, headers=h).json()
    names = [x["document"]["filename"] for x in r["results"]]
    assert scan in names
    hit = next(x for x in r["results"] if x["document"]["filename"] == scan)
    assert "<mark>" in hit["snippet_html"]


def test_role_on_open(env):
    """hr.ops → Finance ID → 403; employee → someone else's file → 403."""
    client, _ = env
    admin = docs(client, login(client, "admin"))
    fin_id = admin["aadhaar_EMP0207_finance_id.png"]["id"]
    assert client.get(f"/api/documents/{fin_id}/view", headers=login(client, "hr.ops")).status_code == 403
    assert client.get(f"/api/documents/{fin_id}/download", headers=login(client, "emp.riya")).status_code == 403
    assert client.get(f"/api/documents/{fin_id}/view", headers=login(client, "hr.fin")).status_code == 200
    assert client.get(f"/api/documents/{fin_id}/view", headers=login(client, "emp.arjun")).status_code == 200


def test_role_on_search(env):
    client, _ = env
    r = client.get("/api/search", params={"q": "masked"}, headers=login(client, "hr.ops")).json()
    assert r["total"] == 0
    riya = client.get("/api/search", params={"q": "payslip"}, headers=login(client, "emp.riya")).json()
    assert {x["document"]["owner_employee_id"] for x in riya["results"]} == {"EMP0142"}
    assert set(docs(client, login(client, "emp.riya"))) == {"offer_EMP0142.scan.pdf", "payslip_EMP0142_oct2026.pdf"}


def test_audit_coverage_and_integrity(env):
    client, settings = env
    h = login(client, "admin")
    d = docs(client, h)["bank_details_EMP0207.pdf"]
    client.get(f"/api/documents/{d['id']}/view", headers=h)
    client.get(f"/api/documents/{d['id']}/download", headers=h)
    client.get("/api/search", params={"q": "ifsc"}, headers=h)
    actions = {e["action"] for e in client.get("/api/audit", params={"limit": 500}, headers=h).json()["entries"]}
    assert {"upload", "view", "download", "search", "login"} <= actions
    # read-only for everyone except admins' read access
    assert client.get("/api/audit", headers=login(client, "hr.ops")).status_code == 403
    # the database itself rejects edits
    con = sqlite3.connect(settings.db_path)
    with pytest.raises(sqlite3.DatabaseError, match="append-only"):
        con.execute("UPDATE audit_log SET username = 'x' WHERE id = 1")
    with pytest.raises(sqlite3.DatabaseError, match="append-only"):
        con.execute("DELETE FROM audit_log")
    con.close()
    seal = client.post("/api/audit/seal", headers=h).json()
    assert seal["signature_alg"] == "ML-DSA-65"
    v = client.get("/api/audit/verify", headers=h).json()
    assert v["ok"] and v["broken_at"] is None and all(c["valid"] for c in v["checkpoints"])


def test_type_detection_and_correction(env):
    client, _ = env
    h = login(client, "admin")
    expected = {
        "offer_EMP0142.scan.pdf": "Offer letter", "aadhaar_EMP0207_finance_id.png": "ID proof",
        "appraisal_EMP0118_2026.scan.pdf": "Appraisal", "relieving_EMP0175.scan.pdf": "Relieving letter",
        "payslip_EMP0142_oct2026.pdf": "Payslip", "payslip_EMP0231_oct2026.pdf": "Payslip",
        "bank_details_EMP0207.pdf": "Bank details", "appointment_EMP0118.docx": "Appointment letter",
        "appraisal_EMP0231_2026.pdf": "Appraisal", "leave_policy_operations.txt": "Policy",
    }
    got = {n: d["doc_type"] for n, d in docs(client, h).items()}
    assert got == expected
    hr = login(client, "hr.ops")
    d = docs(client, hr)["leave_policy_operations.txt"]
    r = client.patch(f"/api/documents/{d['id']}", json={"doc_type": "Other"}, headers=hr)
    assert r.status_code == 200 and r.json()["type_source"] == "manual"
    client.patch(f"/api/documents/{d['id']}", json={"doc_type": "Policy"}, headers=hr)
    assert client.patch(f"/api/documents/{d['id']}", json={"doc_type": "Policy"},
                        headers=login(client, "emp.riya")).status_code == 403


def test_upload_permissions(env):
    client, _ = env
    files = {"file": ("note.txt", b"Offer letter: pleased to offer a relocation bonus", "text/plain")}
    assert client.post("/api/documents", data={"owner_employee_id": "EMP0142"}, files=files,
                       headers=login(client, "emp.riya")).status_code == 403
    assert client.post("/api/documents", data={"owner_employee_id": "EMP0207"}, files=files,
                       headers=login(client, "hr.ops")).status_code == 403
    r = client.post("/api/documents", data={"owner_employee_id": "EMP0142"}, files=files,
                    headers=login(client, "hr.ops"))
    assert r.status_code == 200 and r.json()["classification"]["doc_type"] == "Offer letter"


def test_unauthenticated_and_bad_login(env):
    client, _ = env
    assert client.get("/api/documents").status_code == 401
    assert client.post("/api/auth/login", json={"username": "admin", "password": "nope"}).status_code == 401
    assert client.get("/api/documents", headers={"Authorization": "Bearer junk"}).status_code == 401


# ---- finale features ------------------------------------------------------------------------------------------

def test_two_person_delete(env):
    client, settings = env
    a1, a2 = login(client, "admin"), login(client, "admin2")
    d = docs(client, a1)["appraisal_EMP0231_2026.pdf"]
    req = client.post(f"/api/documents/{d['id']}/delete-request", json={"reason": "duplicate upload"}, headers=a1).json()
    assert client.post(f"/api/deletions/{req['id']}/approve", headers=a1).status_code == 409
    assert client.post(f"/api/deletions/{req['id']}/approve", headers=a2).status_code == 200
    assert "appraisal_EMP0231_2026.pdf" not in docs(client, a1)
    assert not (settings.vault_dir / f"{d['id']}.bin").exists()


def test_watermark_on_download(env):
    client, _ = env
    h = login(client, "hr.ops")
    d = docs(client, h)["offer_EMP0142.scan.pdf"]
    pdf = client.get(f"/api/documents/{d['id']}/download", headers=h).content
    with fitz.open(stream=pdf, filetype="pdf") as doc:
        assert all("downloaded by hr.ops" in p.get_text() for p in doc)


def test_retention_purge(env):
    client, _ = env
    h = login(client, "admin")
    files = {"file": ("old.txt", b"temporary policy note", "text/plain")}
    r = client.post("/api/documents", data={"owner_employee_id": "EMP0142", "expires_at": "2000-01-01"},
                    files=files, headers=h)
    assert r.json()["expires_at"] == "2000-01-01"
    assert client.post("/api/retention/purge", headers=h).json()["purged"] >= 1
    assert "old.txt" not in docs(client, h)


def test_new_role_and_type_without_code(env):
    client, _ = env
    h = login(client, "admin")
    r = client.post("/api/roles", json={"name": "manager", "search_scope": "dept",
                                        "permissions": ["doc.read", "doc.retype"]}, headers=h)
    assert r.status_code == 201
    r = client.post("/api/doc-types", json={"name": "Medical certificate", "keywords": ["medical certificate", "fit to resume"]}, headers=h)
    assert r.status_code == 200
    up = client.post("/api/documents", data={"owner_employee_id": "EMP0142"},
                     files={"file": ("mc.txt", b"Medical certificate: fit to resume duty", "text/plain")}, headers=h)
    assert up.json()["doc_type"] == "Medical certificate"


def test_flags_off_hide_finale_routes(tmp_path):
    client = TestClient(create_app(_settings(tmp_path)))
    h = login(client, "admin")
    assert client.get("/api/deletions", headers=h).status_code == 404
    assert client.post("/api/retention/purge", headers=h).status_code == 404
    features = client.get("/api/config").json()["features"]
    assert features.pop("watermark") is True  # compulsory since the commercial release
    assert not any(features.values())


# ---- finale extras -----------------------------------------------------------------------------------------------

def test_live_proofs_all_pass(env):
    client, _ = env
    h = login(client, "admin")
    client.get(f"/api/documents/{docs(client, h)['payslip_EMP0142_oct2026.pdf']['id']}/view", headers=h)
    client.get(f"/api/documents/{docs(client, h)['payslip_EMP0142_oct2026.pdf']['id']}/download", headers=h)
    client.get("/api/search", params={"q": "payslip"}, headers=h)
    r = client.post("/api/proofs/run", headers=h).json()
    failed = [x for x in r["results"] if not x["passed"]]
    assert r["total"] == 8 and not failed, failed
    assert client.post("/api/proofs/run", headers=login(client, "hr.ops")).status_code == 403


def test_who_opened_my_file(env):
    client, _ = env
    hr = login(client, "hr.ops")
    offer = docs(client, hr)["offer_EMP0142.scan.pdf"]
    client.get(f"/api/documents/{offer['id']}/view", headers=hr)
    r = client.get("/api/my-access", headers=login(client, "emp.riya")).json()
    assert any(e["username"] == "hr.ops" and e["action"] == "view" and e["doc_id"] == offer["id"] for e in r["entries"])
    # Riya never sees accesses to other people's files
    owned = set(docs(client, login(client, "emp.riya")))
    assert {e["doc_name"] for e in r["entries"]} <= owned


def test_aadhaar_and_pan_masked_in_index(env):
    client, settings = env
    h = login(client, "admin")
    assert client.get("/api/search", params={"q": '"2345 6789 0124"'}, headers=h).json()["total"] == 0
    assert client.get("/api/search", params={"q": "ABCPM1234Z"}, headers=h).json()["total"] == 0
    assert client.get("/api/search", params={"q": '"XXXX XXXX 0124"'}, headers=h).json()["total"] == 1
    # the encrypted original is untouched: opening it still shows the full number
    d = docs(client, h)["bank_details_EMP0207.pdf"]
    pdf = client.get(f"/api/documents/{d['id']}/view", headers=h).content
    with fitz.open(stream=pdf, filetype="pdf") as doc:
        assert "2345 6789 0124" in doc[0].get_text()


def test_demo_mode_exposes_demo_logins(env):
    client, _ = env
    cfg = client.get("/api/config").json()
    assert "password" not in cfg["demo"] and "kavach123" not in str(cfg) and cfg["setup_needed"] is False
    assert {d["username"] for d in cfg["demo"]["logins"]} >= {"emp.riya", "hr.ops", "admin"}
