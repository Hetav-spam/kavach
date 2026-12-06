"""Open a passphrase-sealed recovery kit and write the master key (restore on a new server).

    python scripts/open_kit.py vaqard-recovery-key-<company>.txt > secrets/master_key

Asks for the passphrase without showing it, checks the kit's key ID, and writes the 64-character key to standard
output, which must be redirected to a file: it refuses to print the key to a terminal. Nothing is sent anywhere.
"""
from __future__ import annotations

import getpass
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from kavach.crypto import KeyRing  # noqa: E402
from kavach.kit import KitError, key_id_in, unseal  # noqa: E402


def main(args: list[str], ask=getpass.getpass, out=sys.stdout) -> int:
    if len(args) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    if out.isatty():
        print("Redirect the output to a file: ... > secrets/master_key (the key is never shown on screen).",
              file=sys.stderr)
        return 3
    from kavach.main import master_key_id
    text = Path(args[0]).read_text()
    try:
        expected = key_id_in(text)
        hex_key = unseal(text, ask("Recovery kit passphrase: "), expected)
    except KitError as exc:
        print(f"Cannot open the kit: {exc}", file=sys.stderr)
        return 1
    if master_key_id(KeyRing(bytes.fromhex(hex_key)).jwt_secret) != expected:
        print("The opened key does not match the kit's key ID.", file=sys.stderr)
        return 1
    print(f"Key ID {expected} verified.", file=sys.stderr)
    print(hex_key, file=out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
