"""Ed25519 signatures for licences (read by each company's cell agent) and deletion certificates.

Token format: base64url(JSON) "." base64url(signature over the JSON bytes). The cell agent holds only the public key.
"""
from __future__ import annotations

import base64
import json
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey


def b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def unb64(s: str) -> bytes:
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))


def generate(path: str) -> None:
    p = Path(path)
    if p.exists():
        raise FileExistsError(f"{path} exists; refusing to overwrite a signing key")
    key = Ed25519PrivateKey.generate()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
                                    serialization.NoEncryption()))
    p.chmod(0o600)


class Signer:
    def __init__(self, key: Ed25519PrivateKey):
        self.key = key

    @classmethod
    def from_file(cls, path: str) -> "Signer":
        key = serialization.load_pem_private_key(Path(path).read_bytes(), password=None)
        if not isinstance(key, Ed25519PrivateKey):
            raise ValueError("signing key must be Ed25519")
        return cls(key)

    def public_pem(self) -> str:
        return self.key.public_key().public_bytes(serialization.Encoding.PEM,
                                                  serialization.PublicFormat.SubjectPublicKeyInfo).decode()

    def sign(self, payload: dict) -> str:
        body = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
        return f"{b64(body)}.{b64(self.key.sign(body))}"


def verify(token: str, public_pem: str) -> dict:
    """Raises ValueError if the signature is wrong."""
    try:
        body_s, sig_s = token.split(".")
        key = serialization.load_pem_public_key(public_pem.encode())
        assert isinstance(key, Ed25519PublicKey)
        body = unb64(body_s)
        key.verify(unb64(sig_s), body)
        return json.loads(body)
    except Exception as exc:  # noqa: BLE001 - any failure is a bad token
        raise ValueError("bad signature") from exc
