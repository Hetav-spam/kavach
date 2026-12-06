"""Leak tracer (KAVACH_FEATURES=leak_tracer): every copy carries its own trace code, visible and hidden."""
from __future__ import annotations

import io

import fitz
import pytest
from docx import Document
from fastapi.testclient import TestClient
from PIL import Image, ImageDraw

from kavach import leaktrace
from kavach.config import Settings
from kavach.crypto import write_master_secret
from kavach.main import create_app


def _client(tmp, features):
    key = tmp / "secrets" / "master_key"
    write_master_secret(key)
    return TestClient(create_app(Settings(
        data_dir=tmp / "data", master_key_file=key, features=features, ollama_url="", ollama_model="none",
        ollama_timeout=1, jwt_ttl_minutes=60, web_dist=None, seed_demo=True)))


@pytest.fixture(scope="module")
def c(tmp_path_factory):
    return _client(tmp_path_factory.mktemp("leak"), frozenset({"leak_tracer"}))


def login(c, username):
    r = c.post("/api/auth/login", json={"username": username, "password": "kavach123"})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['token']}"}


def last_access(c, action="download"):
    return c.get("/api/audit", params={"action": action, "limit": 1}, headers=login(c, "admin")).json()["entries"][0]


def trace(c, data, name="leak.bin"):
    r = c.post("/api/leaks/trace", headers=login(c, "admin"), files={"file": (name, data)})
    assert r.status_code == 200, r.text
    return r.json()


def _upload(c, h, name, data, mime):
    r = c.post("/api/documents", headers=h, data={"owner_employee_id": "EMP0142"}, files={"file": (name, data, mime)})
    assert r.status_code == 200, r.text
    return r.json()["id"]


def _png():
    img = Image.new("RGB", (400, 300), "white")
    ImageDraw.Draw(img).text((20, 20), "Relieving letter for Riya, employee EMP0142", fill="black")
    out = io.BytesIO()
    img.save(out, format="PNG")
    return out.getvalue()


def _docx():
    d = Document()
    d.add_paragraph("Appraisal note for EMP0142: rating 4 of 5.")
    out = io.BytesIO()
    d.save(out)
    return out.getvalue()


def test_off_by_default_no_ref_in_stamp(tmp_path):
    c = _client(tmp_path, frozenset())
    h = login(c, "hr.ops")
    pdf = next(d for d in c.get("/api/documents", headers=h).json() if d["mime"] == "application/pdf")
    c.get(f"/api/documents/{pdf['id']}/download", headers=h)
    assert "trace=" not in last_access(c)["detail"]
    assert c.get("/api/leaks/trace", params={"code": "K7Q2-M9XD"}, headers=login(c, "admin")).status_code == 404


@pytest.mark.parametrize("kind", ["pdf", "png", "docx", "txt"])
def test_each_copy_traces_back_to_its_download(c, kind):
    hr = login(c, "hr.ops")
    if kind == "pdf":
        doc_id = next(d["id"] for d in c.get("/api/documents", headers=hr).json() if d["mime"] == "application/pdf")
    elif kind == "png":
        doc_id = _upload(c, hr, "relieving.png", _png(), "image/png")
    elif kind == "docx":
        doc_id = _upload(c, hr, "appraisal.docx", _docx(),
                         "application/vnd.openxmlformats-officedocument.wordprocessingml.document")
    else:
        doc_id = _upload(c, hr, "note.txt", b"Bank details change request for EMP0142.\n", "text/plain")
    copy = c.get(f"/api/documents/{doc_id}/download", headers=hr)
    assert copy.status_code == 200
    row = last_access(c)
    code = row["detail"].split("trace=")[1]
    got = trace(c, copy.content)
    assert got["found"] and got["match"]["code"] == code, got
    assert got["match"]["copy"]["id"] == row["id"] and got["match"]["copy"]["username"] == "hr.ops"
    assert got["chain_ok"]


def test_png_still_traces_after_the_stamp_band_is_cropped_and_metadata_stripped(c):
    hr = login(c, "hr.ops")
    doc_id = _upload(c, hr, "id_card.png", _png(), "image/png")
    copy = c.get(f"/api/documents/{doc_id}/download", headers=hr).content
    code = last_access(c)["detail"].split("trace=")[1]
    img = Image.open(io.BytesIO(copy))
    cropped = img.crop((0, 0, img.width, img.height - 40))  # stamp band gone
    out = io.BytesIO()
    cropped.save(out, format="PNG")  # no text chunk any more
    got = trace(c, out.getvalue())
    assert got["found"] and got["match"]["code"] == code and got["match"]["found_by"] == "hidden pixel code"


def test_pdf_with_visible_stamp_removed_still_traces_from_hidden_text(c):
    hr = login(c, "hr.ops")
    pdf = next(d for d in c.get("/api/documents", headers=hr).json() if d["mime"] == "application/pdf")
    copy = c.get(f"/api/documents/{pdf['id']}/view", headers=hr).content
    code = last_access(c, "view")["detail"].split("trace=")[1]
    with fitz.open(stream=copy, filetype="pdf") as doc:
        assert f"ref {code}" in doc[0].get_text()  # printed in the visible stamp
        doc.set_metadata({})
        stripped = doc.tobytes()
    got = trace(c, stripped)
    assert got["found"] and got["match"]["code"] == code


def test_typed_code_from_a_photo_and_unknown_files(c):
    hr = login(c, "hr.ops")
    pdf = next(d for d in c.get("/api/documents", headers=hr).json() if d["mime"] == "application/pdf")
    c.get(f"/api/documents/{pdf['id']}/download", headers=hr)
    code = last_access(c)["detail"].split("trace=")[1]
    admin = login(c, "admin")
    r = c.get("/api/leaks/trace", params={"code": code.lower().replace("-", " ")}, headers=admin).json()
    assert r["found"] and r["match"]["copy"]["doc_id"] == pdf["id"]
    assert trace(c, b"just some text from elsewhere")["found"] is False
    assert c.get("/api/leaks/trace", params={"code": "not-a-code"}, headers=admin).status_code == 422
    assert c.get("/api/leaks/trace", params={"code": code}, headers=hr).status_code == 403
    row = c.get("/api/audit", params={"action": "leak_trace", "limit": 1}, headers=admin).json()["entries"][0]
    assert row["action"] == "leak_trace"


def test_codes_are_unambiguous_and_unique():
    codes = {leaktrace.new_code() for _ in range(2000)}
    assert len(codes) == 2000
    assert all(leaktrace.normalise(c) == c and not set(c) & set("01OIL") for c in codes)
