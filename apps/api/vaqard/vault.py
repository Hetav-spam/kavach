"""The vault: upload pipeline (detect → OCR → classify → encrypt → store) and decrypt-on-open.

Plaintext only ever exists in memory. The disk holds vault/<id>.bin (ciphertext) and the wrapped key in SQLite.
"""
from __future__ import annotations

import hashlib
import json
import os
import uuid
from dataclasses import dataclass
from pathlib import Path

from .audit import now_iso
from .classify import Classification, classify
from .config import Settings
from .crypto import KeyRing, WrappedKey, decrypt_file, encrypt_file
from .db import Database
from .masking import mask_ids
from .ocr import SUPPORTED, extract, sniff_mime


class VaultError(ValueError):
    pass


@dataclass
class Stored:
    doc_id: str
    classification: Classification
    masked: dict | None = None


def doc_types(db: Database) -> dict[str, list[str]]:
    return {r["name"]: json.loads(r["keywords"]) for r in db.all("SELECT * FROM doc_types ORDER BY rowid")}


def _safe_name(name: str) -> str:
    base = Path(name or "document").name.replace("\x00", "")
    return base[:180] or "document"


def store(db: Database, keys: KeyRing, settings: Settings, *, data: bytes, filename: str, owner_employee_id: str,
          uploaded_by: str, doc_type: str | None = None, expires_at: str | None = None) -> Stored:
    if not data:
        raise VaultError("Empty file")
    if len(data) > settings.max_upload_mb * 1024 * 1024:
        raise VaultError(f"File is larger than {settings.max_upload_mb} MB")
    owner = db.one("SELECT * FROM employees WHERE employee_id = ?", (owner_employee_id,))
    if owner is None:
        raise VaultError("Unknown employee")
    mime = sniff_mime(data, filename)
    if mime not in SUPPORTED:
        raise VaultError("Unsupported file type. Use PDF, PNG, JPG, TIFF, DOCX or TXT.")

    extracted = extract(data, mime)  # in memory
    index_text, masked = extracted.text, None
    if settings.on("id_masking"):  # before classify, so ID numbers never reach the AI provider
        index_text, masked = mask_ids(extracted.text)
    types = doc_types(db)
    if doc_type:
        if doc_type not in types:
            raise VaultError("Unknown document type")
        result = Classification(doc_type, "manual", 1.0)
    else:
        result = classify(index_text, filename, types, settings.ollama_url, settings.ollama_model,
                          settings.ollama_timeout)

    doc_id = uuid.uuid4().hex
    dek, blob = encrypt_file(data, doc_id)
    wrapped = keys.wrap(dek, doc_id).to_bytes()
    del dek

    settings.vault_dir.mkdir(parents=True, exist_ok=True)
    path = settings.vault_dir / f"{doc_id}.bin"
    tmp = path.with_suffix(".tmp")
    tmp.write_bytes(blob)  # ciphertext only
    os.replace(tmp, path)
    try:
        with db.tx() as c:
            c.execute(
                "INSERT INTO documents (id, filename, mime, size, doc_type, type_source, type_confidence, department,"
                " owner_employee_id, is_scan, ocr_chars, wrapped_key, cipher_sha3, uploaded_by, created_at, expires_at)"
                " VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (doc_id, _safe_name(filename), mime, len(data), result.doc_type, result.source, result.confidence,
                 owner["department"], owner_employee_id, int(extracted.is_scan), len(extracted.text.strip()),
                 wrapped, hashlib.sha3_256(blob).hexdigest(), uploaded_by, now_iso(), expires_at),
            )
            c.execute("INSERT INTO docs_fts (doc_id, filename, content) VALUES (?,?,?)",
                      (doc_id, _safe_name(filename), index_text))
    except Exception:
        path.unlink(missing_ok=True)
        raise
    return Stored(doc_id, result, masked)


def open_plaintext(db: Database, keys: KeyRing, settings: Settings, doc_id: str) -> tuple[bytes, dict]:
    row = db.one("SELECT * FROM documents WHERE id = ?", (doc_id,))
    if row is None:
        raise VaultError("Not found")
    blob = (settings.vault_dir / f"{doc_id}.bin").read_bytes()
    dek = keys.unwrap(WrappedKey.from_bytes(row["wrapped_key"]), doc_id)
    return decrypt_file(blob, dek, doc_id), dict(row)  # raises InvalidTag if the file was tampered with


def crypto_shred(db: Database, settings: Settings, doc_id: str) -> None:
    """Delete ciphertext, wrapped key and index entry. Without the wrapped key the file can never be opened."""
    with db.tx() as c:
        c.execute("DELETE FROM docs_fts WHERE doc_id = ?", (doc_id,))
        c.execute("DELETE FROM documents WHERE id = ?", (doc_id,))
    (settings.vault_dir / f"{doc_id}.bin").unlink(missing_ok=True)
