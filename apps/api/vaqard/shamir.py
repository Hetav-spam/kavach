"""Split recovery key (VAQARD_FEATURES=split_recovery): Shamir's secret sharing over GF(256).

The 32-byte master key is split into n shares so that any k of them rebuild it and k-1 reveal nothing about it
(information-theoretic, not a cipher). Coefficients come from ``secrets`` (the OS CSPRNG). The field is GF(2^8) with
the AES polynomial x^8 + x^4 + x^3 + x + 1 (0x11B), generator 3. Each share line carries the key's public
fingerprint and a checksum, so a typo or a share from another company's key is caught before anything is rebuilt.

Share line: ``KAVACH-SHARE-1-<k>-<x>-<key id>-<64 hex>-<checksum 8 hex>``
"""
from __future__ import annotations

import hashlib
import re
import secrets

_EXP = [0] * 512
_LOG = [0] * 256
_v = 1
for _i in range(255):
    _EXP[_i] = _v
    _LOG[_v] = _i
    _v ^= (_v << 1) ^ (0x11B if _v & 0x80 else 0)  # multiply by 3 = x + 1
    _v &= 0xFF
for _i in range(255, 512):
    _EXP[_i] = _EXP[_i - 255]

LINE_RE = re.compile(r"KAVACH-SHARE-1-(\d+)-(\d+)-([0-9a-f]{24})-([0-9a-f]{64})-([0-9a-f]{8})")


class ShareError(ValueError):
    pass


def _mul(a: int, b: int) -> int:
    return 0 if a == 0 or b == 0 else _EXP[_LOG[a] + _LOG[b]]


def _div(a: int, b: int) -> int:
    if b == 0:
        raise ZeroDivisionError
    return 0 if a == 0 else _EXP[(_LOG[a] - _LOG[b]) % 255]


def split(secret: bytes, n: int, k: int) -> list[tuple[int, bytes]]:
    if not 2 <= k <= n <= 10:
        raise ShareError("Need 2 ≤ threshold ≤ shares ≤ 10")
    shares = [(x, bytearray()) for x in range(1, n + 1)]
    for byte in secret:
        coeffs = [byte] + list(secrets.token_bytes(k - 1))
        for x, out in shares:
            y = 0
            for c in reversed(coeffs):  # Horner
                y = _mul(y, x) ^ c
            out.append(y)
    return [(x, bytes(b)) for x, b in shares]


def combine(shares: list[tuple[int, bytes]]) -> bytes:
    xs = [x for x, _ in shares]
    if len(set(xs)) != len(xs) or 0 in xs:
        raise ShareError("Each share must be a different one")
    size = {len(y) for _, y in shares}
    if len(size) != 1:
        raise ShareError("Shares are of different lengths")
    out = bytearray()
    for i in range(size.pop()):
        acc = 0
        for j, (xj, yj) in enumerate(shares):
            num = den = 1
            for m, (xm, _) in enumerate(shares):
                if m != j:
                    num = _mul(num, xm)          # Lagrange basis at 0: prod xm / (xm - xj); minus is xor
                    den = _mul(den, xm ^ xj)
            acc ^= _mul(yj[i], _div(num, den))
        out.append(acc)
    return bytes(out)


def _checksum(k: int, x: int, key_id: str, body: str) -> str:
    return hashlib.sha3_256(f"{k}-{x}-{key_id}-{body}".encode()).hexdigest()[:8]


def encode(k: int, x: int, key_id: str, y: bytes) -> str:
    body = y.hex()
    return f"KAVACH-SHARE-1-{k}-{x}-{key_id}-{body}-{_checksum(k, x, key_id, body)}"


def decode(text: str) -> tuple[int, int, str, bytes]:
    m = LINE_RE.search(re.sub(r"\s+", "", text).lower().replace("kavach-share", "KAVACH-SHARE"))
    if not m:
        raise ShareError("Not a Kavach recovery share")
    k, x, key_id, body, check = int(m.group(1)), int(m.group(2)), m.group(3), m.group(4), m.group(5)
    if _checksum(k, x, key_id, body) != check:
        raise ShareError(f"Share {x} has a typo (checksum does not match)")
    return k, x, key_id, bytes.fromhex(body)


def rebuild(lines: list[str]) -> tuple[bytes, str]:
    """Rebuild the master key from share lines; returns (key, key id). Checks threshold and key id."""
    parsed = [decode(t) for t in lines]
    ks, ids = {p[0] for p in parsed}, {p[2] for p in parsed}
    if len(ks) != 1 or len(ids) != 1:
        raise ShareError("These shares belong to different recovery kits")
    k = ks.pop()
    if len({p[1] for p in parsed}) < k:
        raise ShareError(f"This kit needs {k} different shares; got {len({p[1] for p in parsed})}")
    return combine([(p[1], p[3]) for p in parsed][:k]), ids.pop()
