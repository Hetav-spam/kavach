"""Rebuild the master key from a split recovery kit (VAQARD_FEATURES=split_recovery).

    python scripts/recover_key.py share-1.txt share-3.txt share-5.txt > secrets/master_key

Reads the share line from each file (or from the arguments themselves), checks every checksum, the threshold and the
key ID, and writes the 64-character key to standard output, which must be redirected to a file (it refuses a terminal). Nothing is sent anywhere. Run it on the new server, offline if you can.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from vaqard.crypto import KeyRing  # noqa: E402
from vaqard.shamir import ShareError, rebuild  # noqa: E402


def key_id(master: bytes) -> str:
    from vaqard.main import master_key_id
    return master_key_id(KeyRing(master).jwt_secret)


def main(args: list[str]) -> int:
    if len(args) < 2:
        print(__doc__, file=sys.stderr)
        return 2
    texts = [Path(a).read_text() if Path(a).is_file() else a for a in args]
    try:
        master, expected = rebuild(texts)
    except ShareError as exc:
        print(f"Cannot rebuild the key: {exc}", file=sys.stderr)
        return 1
    if key_id(master) != expected:
        print("The rebuilt key does not match the kit's key ID. Check that the shares are from the same kit.",
              file=sys.stderr)
        return 1
    if sys.stdout.isatty():  # never paint the master key on a screen, a recording or a terminal scrollback
        print("Key verified, but not shown. Redirect the output to a file: ... > secrets/master_key", file=sys.stderr)
        return 3
    print(f"Key ID {expected} verified.", file=sys.stderr)
    print(master.hex())
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
