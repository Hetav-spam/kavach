"""Create the 32-byte master key file if it does not exist. Never overwrites (that would make the vault unreadable).

Usage: python scripts/init_secrets.py [path]   (default: <repo>/secrets/master_key)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kavach.crypto import write_master_secret  # noqa: E402

target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[3] / "secrets" / "master_key"
if target.exists():
    print(f"master key already present at {target} (left unchanged)")
else:
    write_master_secret(target)
    print(f"created master key at {target} (mode 600). Back it up: without it the vault cannot be opened.")
