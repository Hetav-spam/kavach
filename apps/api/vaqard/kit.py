"""Passphrase-protected recovery kit: the master key sealed for the company, not for this server.

Argon2id (t=3, 64 MiB, p=4) stretches the admin's passphrase into a 256-bit key; AES-256-GCM seals the master key
with the key ID as associated data. Both hold up against quantum attackers (Grover only halves a 256-bit key).
Line format, hex only so it survives printing and retyping: VQK1-<salt 32>-<nonce 24>-<ciphertext+tag 96>.
"""
from __future__ import annotations

import re
import secrets

from argon2.low_level import Type, hash_secret_raw
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

MIN_PASSPHRASE = 12
_LINE = re.compile(r"VQK1-([0-9a-f]{32})-([0-9a-f]{24})-([0-9a-f]{96})", re.IGNORECASE)


class KitError(ValueError):
    pass


def _stretch(passphrase: str, salt: bytes) -> bytes:
    return hash_secret_raw(passphrase.encode(), salt, time_cost=3, memory_cost=64 * 1024, parallelism=4,
                           hash_len=32, type=Type.ID)


def seal(hex_key: str, passphrase: str, key_id: str) -> str:
    salt, nonce = secrets.token_bytes(16), secrets.token_bytes(12)
    ct = AESGCM(_stretch(passphrase, salt)).encrypt(nonce, bytes.fromhex(hex_key), key_id.encode())
    return f"VQK1-{salt.hex()}-{nonce.hex()}-{ct.hex()}"


def unseal(text: str, passphrase: str, key_id: str) -> str:
    m = _LINE.search(text)
    if not m:
        raise KitError("No VQK1 kit line found")
    salt, nonce, ct = (bytes.fromhex(g) for g in m.groups())
    try:
        return AESGCM(_stretch(passphrase, salt)).decrypt(nonce, ct, key_id.encode()).hex()
    except InvalidTag:
        raise KitError("Wrong passphrase, or the kit was changed") from None


def key_id_in(text: str) -> str:
    m = re.search(r"Key ID:\s*([0-9a-f]+)", text)
    if not m:
        raise KitError("No Key ID line found in the kit")
    return m.group(1)
