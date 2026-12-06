"""Download watermark (feature flag `watermark`): stamps "user · time" on every page."""
from __future__ import annotations

import io

import fitz
from PIL import Image, ImageDraw


def stamp_text(username: str, when: str) -> str:
    return f"Vaqard · downloaded by {username} · {when} · CONFIDENTIAL"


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


def apply(data: bytes, mime: str, username: str, when: str) -> tuple[bytes, str]:
    text = stamp_text(username, when)
    if mime == "application/pdf":
        return watermark_pdf(data, text), mime
    if mime.startswith("image/"):
        return watermark_image(data, text)
    return data, mime  # text/docx: returned unchanged (documented gap)
