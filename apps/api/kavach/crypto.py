"""Encryption at rest.

* Each file is encrypted with its own random 256-bit key (DEK) using AES-256-GCM. The document id is bound in as
  associated data, so a ciphertext swapped onto another record fails to open, and the GCM tag makes any edit fail.
* The DEK is wrapped with a **hybrid post-quantum KEM**: X25519 (classical) + ML-KEM-768 (NIST FIPS 203). Both shared
  secrets feed HKDF-SHA3-256, so the wrap stays safe if either algorithm is broken.
* The master secret is 32 random bytes read from a Docker secret file. Every long-term key (X25519, ML-KEM, ML-DSA,
  JWT) is derived from it with HKDF and domain-separated labels. Nothing secret is in the code or the database.
"""
from __future__ import annotations

import math
import os
import secrets
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import mldsa, mlkem, x25519
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

KEY_WRAP_NAME = "ML-KEM-768 + X25519 (hybrid, HKDF-SHA3-256) → AES-256-GCM"
FILE_CIPHER_NAME = "AES-256-GCM, fresh 256-bit key per file"
NONCE_LEN = 12
MAGIC = b"KVC1"  # file header: magic | nonce | ciphertext+tag


def _hkdf(material: bytes, info: bytes, length: int = 32) -> bytes:
    return HKDF(algorithm=hashes.SHA3_256(), length=length, salt=b"kavach-v1", info=info).derive(material)


def generate_master_secret() -> bytes:
    return secrets.token_bytes(32)


def write_master_secret(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w") as fh:
        fh.write(generate_master_secret().hex() + "\n")


def read_master_secret(path: Path) -> bytes:
    if not path.exists():
        raise RuntimeError(
            f"Master key not found at {path}. Run `python scripts/init_secrets.py` (or `docker compose up`, which runs "
            "the keygen service) to create it."
        )
    raw = bytes.fromhex(path.read_text().strip())
    if len(raw) != 32:
        raise RuntimeError("Master key must be 32 bytes (64 hex characters).")
    return raw


@dataclass
class WrappedKey:
    eph_pub: bytes  # X25519 ephemeral public key (32 B)
    kem_ct: bytes  # ML-KEM-768 ciphertext (1088 B)
    nonce: bytes
    wrapped: bytes  # AES-GCM(KEK, DEK)

    def to_bytes(self) -> bytes:
        return self.eph_pub + self.kem_ct + self.nonce + self.wrapped

    @classmethod
    def from_bytes(cls, blob: bytes) -> "WrappedKey":
        return cls(blob[:32], blob[32:1120], blob[1120:1132], blob[1132:])


class KeyRing:
    """Long-term keys derived from the master secret."""

    def __init__(self, master: bytes):
        self._x25519 = x25519.X25519PrivateKey.from_private_bytes(_hkdf(master, b"x25519-wrap"))
        self._mlkem = mlkem.MLKEM768PrivateKey.from_seed_bytes(_hkdf(master, b"mlkem768-wrap", 64))
        self._mldsa = mldsa.MLDSA65PrivateKey.from_seed_bytes(_hkdf(master, b"mldsa65-audit"))
        self.jwt_secret = _hkdf(master, b"jwt-hs256")

    # --- key wrapping -------------------------------------------------------------------------------------------
    def _kek(self, ss_classic: bytes, ss_pq: bytes, eph_pub: bytes, kem_ct: bytes, doc_id: str) -> bytes:
        return _hkdf(ss_classic + ss_pq, b"wrap|" + doc_id.encode() + b"|" + eph_pub + kem_ct)

    def wrap(self, dek: bytes, doc_id: str) -> WrappedKey:
        eph = x25519.X25519PrivateKey.generate()
        eph_pub = eph.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
        ss_classic = eph.exchange(self._x25519.public_key())
        ss_pq, kem_ct = self._mlkem.public_key().encapsulate()
        kek = self._kek(ss_classic, ss_pq, eph_pub, kem_ct, doc_id)
        nonce = secrets.token_bytes(NONCE_LEN)
        return WrappedKey(eph_pub, kem_ct, nonce, AESGCM(kek).encrypt(nonce, dek, doc_id.encode()))

    def unwrap(self, wk: WrappedKey, doc_id: str) -> bytes:
        ss_classic = self._x25519.exchange(x25519.X25519PublicKey.from_public_bytes(wk.eph_pub))
        ss_pq = self._mlkem.decapsulate(wk.kem_ct)
        kek = self._kek(ss_classic, ss_pq, wk.eph_pub, wk.kem_ct, doc_id)
        return AESGCM(kek).decrypt(wk.nonce, wk.wrapped, doc_id.encode())

    # --- audit signatures ---------------------------------------------------------------------------------------
    def sign(self, message: bytes) -> bytes:
        return self._mldsa.sign(message)

    def verify(self, signature: bytes, message: bytes) -> bool:
        try:
            self._mldsa.public_key().verify(signature, message)
            return True
        except Exception:
            return False

    def audit_public_key(self) -> bytes:
        return self._mldsa.public_key().public_bytes_raw()


def encrypt_file(plaintext: bytes, doc_id: str) -> tuple[bytes, bytes]:
    """Return (dek, blob). blob = MAGIC | nonce | AES-256-GCM(ciphertext+tag)."""
    dek = AESGCM.generate_key(bit_length=256)
    nonce = secrets.token_bytes(NONCE_LEN)
    return dek, MAGIC + nonce + AESGCM(dek).encrypt(nonce, plaintext, doc_id.encode())


def decrypt_file(blob: bytes, dek: bytes, doc_id: str) -> bytes:
    if blob[:4] != MAGIC:
        raise ValueError("Not a Kavach vault file")
    nonce = blob[4 : 4 + NONCE_LEN]
    return AESGCM(dek).decrypt(nonce, blob[4 + NONCE_LEN :], doc_id.encode())


def shannon_entropy(data: bytes) -> float:
    if not data:
        return 0.0
    n = len(data)
    return -sum(c / n * math.log2(c / n) for c in Counter(data).values())
