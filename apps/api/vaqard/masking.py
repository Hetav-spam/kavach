"""Aadhaar and PAN masking (feature flag `id_masking`).

Applied to the OCR text BEFORE it goes into the search index, so full ID numbers never sit in plain form in SQLite.
The encrypted original file is untouched (HR can still open it). Only the last 4 characters stay visible.
"""
from __future__ import annotations

import re

# Verhoeff tables (UIDAI uses the Verhoeff checksum for Aadhaar).
_D = [[0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [1, 2, 3, 4, 0, 6, 7, 8, 9, 5], [2, 3, 4, 0, 1, 7, 8, 9, 5, 6],
      [3, 4, 0, 1, 2, 8, 9, 5, 6, 7], [4, 0, 1, 2, 3, 9, 5, 6, 7, 8], [5, 9, 8, 7, 6, 0, 4, 3, 2, 1],
      [6, 5, 9, 8, 7, 1, 0, 4, 3, 2], [7, 6, 5, 9, 8, 2, 1, 0, 4, 3], [8, 7, 6, 5, 9, 3, 2, 1, 0, 4],
      [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]]
_P = [[0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [1, 5, 7, 6, 2, 8, 3, 0, 9, 4], [5, 8, 0, 3, 7, 9, 6, 1, 4, 2],
      [8, 9, 1, 6, 0, 4, 3, 5, 2, 7], [9, 4, 5, 3, 1, 2, 6, 8, 7, 0], [4, 2, 8, 6, 5, 7, 3, 9, 0, 1],
      [2, 7, 9, 3, 8, 0, 6, 4, 1, 5], [7, 0, 4, 6, 9, 1, 3, 2, 5, 8]]


def verhoeff_ok(digits: str) -> bool:
    c = 0
    for i, ch in enumerate(reversed(digits)):
        c = _D[c][_P[i % 8][int(ch)]]
    return c == 0


# 12 digits, optionally grouped 4-4-4 with spaces or hyphens; first digit 2-9 (UIDAI never issues 0/1).
_AADHAAR = re.compile(r"(?<![\d])([2-9]\d{3})[ \-]?(\d{4})[ \-]?(\d{4})(?![\d])")
# PAN: 5 letters, 4 digits, 1 letter; 4th letter is the holder type (P, C, H, F, A, T, B, L, J, G).
_PAN = re.compile(r"(?<![A-Z0-9])([A-Z]{3}[PCHFATBLJG][A-Z])(\d{4})([A-Z])(?![A-Z0-9])")


def mask_ids(text: str) -> tuple[str, dict[str, int]]:
    counts = {"aadhaar": 0, "pan": 0}

    def aadhaar(m: re.Match) -> str:
        digits = "".join(m.groups())
        if not verhoeff_ok(digits):
            return m.group(0)
        counts["aadhaar"] += 1
        return f"XXXX XXXX {m.group(3)}"

    def pan(m: re.Match) -> str:
        counts["pan"] += 1
        return "XXXXXX" + m.group(2)[1:] + m.group(3)

    text = _AADHAAR.sub(aadhaar, text)
    text = _PAN.sub(pan, text)
    return text, counts
