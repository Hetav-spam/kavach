"""Recovery Kit: the company's master key, handed to the setup owner once (like a 1Password Emergency Kit).

The server keeps using its sealed copy; it never shows or exports the key again after the owner confirms the kit is
saved (or after RECOVERY_KIT_HOURS). Harkeswanen holds no copy.
"""
from __future__ import annotations

import hashlib

RECOVERY_KIT_HOURS = 24


def recovery_kit_body(master: bytes, company: str) -> dict:
    key_hex = master.hex()
    return {
        "company": company,
        "recovery_key": "-".join(key_hex[i:i + 4] for i in range(0, len(key_hex), 4)),
        "fingerprint": hashlib.sha3_256(master).hexdigest()[:16],
        "last4_hint": "Type the last 4 characters of the recovery key to confirm you saved it.",
    }
