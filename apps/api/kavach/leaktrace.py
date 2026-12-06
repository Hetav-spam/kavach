"""Leak tracer (KAVACH_FEATURES=leak_tracer).

Every copy that leaves the vault already carries a visible "who · when" stamp. With the leak tracer each copy also
gets its own trace code (``ref K7Q2-M9XD``): printed in the visible stamp, so it survives printing and photos that
OCR can read, and hidden in the file so it survives cropping of the stamp:

* PDF: invisible text on every page + a metadata keyword
* image (served as PNG): code in the low bit of the blue channel, repeated, + a PNG text chunk
* Word: a hidden run in every footer + the document identifier property
* text: zero-width characters after the stamp line

The code goes into the audit detail of that view or download (``trace=K7Q2-M9XD``), so the link from a leaked copy
to the person, time and file is covered by the hash chain. Tracing reads the copy in memory and never stores it.
"""
from __future__ import annotations

import io
import re
import secrets
import zipfile
from typing import Callable

import fitz
import numpy as np
from fastapi import Depends, FastAPI, File, HTTPException, Query, UploadFile
from PIL import Image, PngImagePlugin

from .audit import AuditLog
from .db import Database
from .ocr import DOCX_MIME, ocr_image_bytes, tesseract_available

ALPHABET = "23456789ABCDEFGHJKMNPQRSTUVWXYZ"  # no 0/O, 1/I/L: readable from a photo
CODE_RE = re.compile(r"\b([2-9A-HJKMNP-Z]{4})[-\s]?([2-9A-HJKMNP-Z]{4})\b")
MARK = "KVTRACE"
ZW0, ZW1, ZW_EDGE = "​", "‌", "⁠"
LSB_MAGIC = b"KVT"


def new_code() -> str:
    raw = "".join(secrets.choice(ALPHABET) for _ in range(8))
    return f"{raw[:4]}-{raw[4:]}"


def normalise(code: str) -> str | None:
    m = CODE_RE.search(code.upper())
    return f"{m.group(1)}-{m.group(2)}" if m else None


# ---- embedding ---------------------------------------------------------------------------------------------------
def _pdf(data: bytes, code: str) -> bytes:
    with fitz.open(stream=data, filetype="pdf") as doc:
        for page in doc:
            r = page.rect
            for x, y in ((r.width * 0.3, r.height * 0.3), (r.width * 0.6, r.height * 0.7)):
                page.insert_text((x, y), f"{MARK} {code}", fontsize=6, render_mode=3, overlay=True)
        meta = doc.metadata or {}
        doc.set_metadata({**meta, "keywords": f"{MARK}:{code}"})
        return doc.tobytes(garbage=3, deflate=True)


def _lsb_payload(code: str) -> list[int]:
    payload = LSB_MAGIC + code.replace("-", "").encode()
    return [(byte >> (7 - i)) & 1 for byte in payload for i in range(8)]


def _png(data: bytes, code: str) -> bytes:
    img = Image.open(io.BytesIO(data)).convert("RGB")
    arr = np.array(img)
    bits = np.array(_lsb_payload(code), dtype=np.uint8)
    blue = arr[:, :, 2].reshape(-1)
    pattern = np.resize(bits, blue.shape)
    arr[:, :, 2] = ((blue & 0xFE) | pattern).reshape(arr.shape[:2])
    info = PngImagePlugin.PngInfo()
    info.add_text("kavach-trace", code)
    out = io.BytesIO()
    Image.fromarray(arr).save(out, format="PNG", pnginfo=info)
    return out.getvalue()


def _docx(data: bytes, code: str) -> bytes:
    from docx import Document

    doc = Document(io.BytesIO(data))
    for section in doc.sections:
        run = section.footer.add_paragraph().add_run(f"{MARK} {code}")
        run.font.hidden = True
    doc.core_properties.identifier = f"{MARK}:{code}"
    out = io.BytesIO()
    doc.save(out)
    return out.getvalue()


def _zw(code: str) -> str:
    bits = "".join(f"{ord(ch):08b}" for ch in code.replace("-", ""))
    return ZW_EDGE + "".join(ZW1 if b == "1" else ZW0 for b in bits) + ZW_EDGE


def _text(data: bytes, code: str) -> bytes:
    first, sep, rest = data.partition(b"\n")
    return first + _zw(code).encode() + sep + rest


def embed(data: bytes, mime: str, code: str) -> bytes:
    """Hide the code in an already watermarked copy. Raises on failure, so the copy is refused, never sent bare."""
    if mime == "application/pdf":
        return _pdf(data, code)
    if mime == "image/png":
        return _png(data, code)
    if mime == DOCX_MIME:
        return _docx(data, code)
    if mime == "text/plain":
        return _text(data, code)
    raise ValueError(f"no trace mark for {mime}")


# ---- extraction --------------------------------------------------------------------------------------------------
def _from_lsb(img: Image.Image) -> str | None:
    blue = np.array(img.convert("RGB"))[:, :, 2].reshape(-1) & 1
    n_bits = (len(LSB_MAGIC) + 8) * 8
    copies = min(len(blue) // n_bits, 200)
    if copies == 0:
        return None
    votes = blue[: copies * n_bits].reshape(copies, n_bits).sum(axis=0)  # majority vote across copies
    bits = (votes * 2 > copies).astype(np.uint8)
    raw = np.packbits(bits).tobytes()
    if raw.startswith(LSB_MAGIC):
        return normalise(raw[len(LSB_MAGIC):].decode("ascii", "replace"))
    return None


def _from_zw(text: str) -> str | None:
    m = re.search(f"{ZW_EDGE}([{ZW0}{ZW1}]{{64}}){ZW_EDGE}", text)
    if not m:
        return None
    bits = "".join("1" if ch == ZW1 else "0" for ch in m.group(1))
    return normalise("".join(chr(int(bits[i:i + 8], 2)) for i in range(0, 64, 8)))


def _codes_in(text: str) -> list[str]:
    found = [f"{a}-{b}" for a, b in re.findall(rf"{MARK}[:\s]+([2-9A-HJKMNP-Z]{{4}})-([2-9A-HJKMNP-Z]{{4}})", text)]
    found += [f"{a}-{b}" for a, b in re.findall(r"ref\s+([2-9A-HJKMNP-Z]{4})-([2-9A-HJKMNP-Z]{4})", text)]
    return found


def extract(data: bytes) -> tuple[list[str], list[str]]:
    """Return (codes, methods that found them) from a leaked copy, most reliable first."""
    codes: list[str] = []
    how: list[str] = []

    def add(code: str | None, method: str) -> None:
        if code and code not in codes:
            codes.append(code)
            how.append(method)

    if data[:5] == b"%PDF-":
        with fitz.open(stream=data, filetype="pdf") as doc:
            for c in _codes_in((doc.metadata or {}).get("keywords", "") or ""):
                add(c, "PDF metadata")
            for c in _codes_in("\n".join(p.get_text() for p in doc)):
                add(c, "PDF text (hidden or visible stamp)")
        return codes, how
    if data[:2] == b"PK":
        try:
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                xml = "\n".join(z.read(n).decode("utf-8", "ignore") for n in z.namelist()
                                if n.startswith("word/") or n.startswith("docProps/"))
            for c in _codes_in(xml):
                add(c, "Word hidden text or properties")
        except zipfile.BadZipFile:
            pass
        return codes, how
    try:
        img = Image.open(io.BytesIO(data))
        img.load()
    except Exception:  # noqa: BLE001 - not an image: treat as text
        text = data.decode("utf-8", "ignore")
        add(_from_zw(text), "hidden characters in text")
        for c in _codes_in(text):
            add(c, "visible stamp in text")
        return codes, how
    add(normalise(img.info.get("kavach-trace", "")) if img.info.get("kavach-trace") else None, "PNG text chunk")
    add(_from_lsb(img), "hidden pixel code")
    if not codes and tesseract_available():  # a photo or re-saved screenshot: read the printed "ref" code
        buf = io.BytesIO()
        img.convert("RGB").save(buf, format="PNG")
        for c in _codes_in(ocr_image_bytes(buf.getvalue())):
            add(c, "printed ref code (OCR)")
    return codes, how


def lookup(db: Database, code: str) -> dict | None:
    row = db.one("SELECT id, ts, username, role, action, doc_id, doc_name FROM audit_log"
                 " WHERE action IN ('view','download') AND detail LIKE ? ORDER BY id LIMIT 1", (f"%trace={code}%",))
    return dict(row) if row else None


def routes(app: FastAPI, db: Database, audit: AuditLog, require: Callable, feature: Callable) -> None:
    on = [Depends(feature("leak_tracer"))]
    auditor = require("audit.read")

    def answer(user, codes: list[str], how: list[str], source: str) -> dict:
        matches = []
        for code, method in zip(codes, how):
            hit = lookup(db, code)
            matches.append({"code": code, "found_by": method, "copy": hit})
        best = next((m for m in matches if m["copy"]), None)
        chain_ok = audit.verify()["ok"]
        if best:
            c = best["copy"]
            audit.record(user.username, user.role, "leak_trace", c["doc_id"], c["doc_name"],
                         f"{source}: trace={best['code']} → {c['action']} by {c['username']} at {c['ts']} (audit #{c['id']})")
        else:
            audit.record(user.username, user.role, "leak_trace", detail=f"{source}: no Vaqard trace code found")
        return {"found": bool(best), "match": best, "candidates": matches, "chain_ok": chain_ok}

    @app.post("/api/leaks/trace", dependencies=on)
    async def trace_file(user=Depends(auditor), file: UploadFile = File(...)):
        data = await file.read(25 * 1024 * 1024 + 1)
        if len(data) > 25 * 1024 * 1024:
            raise HTTPException(413, "File too large to trace (25 MB max)")
        codes, how = extract(data)
        return answer(user, codes, how, "file")

    @app.get("/api/leaks/trace", dependencies=on)
    def trace_code(user=Depends(auditor), code: str = Query(min_length=8, max_length=12)):
        norm = normalise(code)
        if not norm:
            raise HTTPException(422, "A trace code looks like K7Q2-M9XD")
        return answer(user, [norm], ["typed code"], "code")
