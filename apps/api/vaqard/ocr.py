"""Text extraction and OCR, entirely in memory.

Tesseract is called through stdin/stdout, so no plaintext image or text is ever written to disk
(pytesseract would write temp files). PDFs: embedded text first; a page with almost no text is treated as a scan,
rendered at 300 dpi with PyMuPDF and OCR'd.
"""
from __future__ import annotations

import io
import shutil
import subprocess
from dataclasses import dataclass

import fitz  # PyMuPDF

MIN_PAGE_TEXT = 25
IMAGE_MIMES = {"image/png", "image/jpeg", "image/tiff", "image/bmp", "image/webp"}
DOCX_MIME = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
SUPPORTED = IMAGE_MIMES | {"application/pdf", "text/plain", DOCX_MIME}


@dataclass
class Extracted:
    text: str
    is_scan: bool
    pages: int


class OcrUnavailable(RuntimeError):
    pass


def tesseract_available() -> bool:
    return shutil.which("tesseract") is not None


def ocr_image_bytes(data: bytes, lang: str = "eng") -> str:
    if not tesseract_available():
        raise OcrUnavailable("Tesseract is not installed")
    proc = subprocess.run(["tesseract", "stdin", "stdout", "-l", lang, "--psm", "3"],
                          input=data, capture_output=True, timeout=120)
    if proc.returncode != 0:
        raise RuntimeError(f"Tesseract failed: {proc.stderr.decode(errors='replace')[:200]}")
    return proc.stdout.decode("utf-8", errors="replace")


def _pdf(data: bytes) -> Extracted:
    parts: list[str] = []
    scanned_pages = 0
    with fitz.open(stream=data, filetype="pdf") as doc:
        for page in doc:
            text = page.get_text("text")
            if len(text.strip()) < MIN_PAGE_TEXT:
                pix = page.get_pixmap(dpi=300, colorspace=fitz.csGRAY)
                text = ocr_image_bytes(pix.tobytes("png"))
                scanned_pages += 1
            parts.append(text)
        pages = doc.page_count
    return Extracted("\n".join(parts), scanned_pages > 0, pages)


def _docx(data: bytes) -> Extracted:
    from docx import Document

    d = Document(io.BytesIO(data))
    text = "\n".join(p.text for p in d.paragraphs)
    for table in d.tables:
        for row in table.rows:
            text += "\n" + " | ".join(cell.text for cell in row.cells)
    return Extracted(text, False, 1)


def extract(data: bytes, mime: str) -> Extracted:
    if mime == "application/pdf":
        return _pdf(data)
    if mime in IMAGE_MIMES:
        return Extracted(ocr_image_bytes(data), True, 1)
    if mime == DOCX_MIME:
        return _docx(data)
    if mime == "text/plain":
        return Extracted(data.decode("utf-8", errors="replace"), False, 1)
    raise ValueError(f"Unsupported file type: {mime}")


def sniff_mime(data: bytes, filename: str) -> str:
    """Decide the type from the bytes (magic numbers), falling back to the extension only for text."""
    head = data[:8]
    if head.startswith(b"%PDF"):
        return "application/pdf"
    if head.startswith(b"\x89PNG"):
        return "image/png"
    if head.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if head[:4] in (b"II*\x00", b"MM\x00*"):
        return "image/tiff"
    if head.startswith(b"BM"):
        return "image/bmp"
    if head[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return "image/webp"
    if head.startswith(b"PK\x03\x04") and filename.lower().endswith(".docx"):
        return DOCX_MIME
    if filename.lower().endswith((".txt", ".md", ".csv")):
        return "text/plain"
    return "application/octet-stream"
