"""Compulsory watermark on every copy that leaves the vault (view and download): "who · when · CONFIDENTIAL".

Always on since the commercial release (6 Dec 2026). Every supported type is stamped; if a file cannot be stamped
the copy is refused (WatermarkError) instead of being sent unmarked.
"""
from __future__ import annotations

import io

import fitz
from PIL import Image, ImageDraw

from .ocr import DOCX_MIME


class WatermarkError(Exception):
    """The file could not be stamped, so it must not be served."""


def stamp_text(username: str, when: str, action: str = "download", ref: str = "") -> str:
    verb = "viewed" if action == "view" else "downloaded"
    return f"Vaqard · {verb} by {username} · {when} · CONFIDENTIAL{f' · ref {ref}' if ref else ''}"


def watermark_pdf(data: bytes, text: str) -> bytes:
    with fitz.open(stream=data, filetype="pdf") as doc:
        for page in doc:
            r = page.rect
            page.insert_text((24, r.height - 18), text, fontsize=9, color=(0.75, 0.1, 0.1), overlay=True)
            page.insert_textbox(fitz.Rect(0, r.height * 0.4, r.width, r.height * 0.6), "CONFIDENTIAL",
                                fontsize=48, color=(0.85, 0.85, 0.85), align=1, overlay=True,
                                fill_opacity=0.35, stroke_opacity=0.35)
        return doc.tobytes(garbage=3, deflate=True)


def watermark_image(data: bytes, text: str) -> tuple[bytes, str]:
    img = Image.open(io.BytesIO(data)).convert("RGB")
    draw = ImageDraw.Draw(img)
    size = max(12, img.width // 60)
    try:
        from PIL import ImageFont
        font = ImageFont.load_default(size=size)
    except Exception:  # very old Pillow
        font = None
    draw.rectangle([0, img.height - size * 2, img.width, img.height], fill=(255, 255, 255))
    draw.text((size, img.height - size * 1.6), text, fill=(190, 25, 25), font=font)
    out = io.BytesIO()
    img.save(out, format="PNG")
    return out.getvalue(), "image/png"


def watermark_text(data: bytes, text: str) -> bytes:
    line = f"[{text}]\n".encode()
    return line + b"\n" + data + (b"" if data.endswith(b"\n") else b"\n") + b"\n" + line


def watermark_docx(data: bytes, text: str) -> bytes:
    from docx import Document

    doc = Document(io.BytesIO(data))
    for section in doc.sections:
        for part in (section.header, section.footer):
            part.is_linked_to_previous = False
            part.add_paragraph(text)
    doc.core_properties.comments = text
    out = io.BytesIO()
    doc.save(out)
    return out.getvalue()


def apply(data: bytes, mime: str, username: str, when: str, action: str = "download",
          ref: str = "") -> tuple[bytes, str]:
    """`ref`: the copy's trace code (KAVACH_FEATURES=leak_tracer), printed in the stamp."""
    text = stamp_text(username, when, action, ref)
    try:
        if mime == "application/pdf":
            return watermark_pdf(data, text), mime
        if mime.startswith("image/"):
            return watermark_image(data, text)
        if mime == "text/plain":
            return watermark_text(data, text), mime
        if mime == DOCX_MIME:
            return watermark_docx(data, text), mime
    except Exception as exc:  # a damaged file is refused, never sent without its stamp
        raise WatermarkError(str(exc)) from exc
    raise WatermarkError(f"no watermark for {mime}")
