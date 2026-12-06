"""Create the install's secrets if they do not exist. Never overwrites (a new master key makes the vault unreadable).

Usage: python scripts/init_secrets.py [master_key_path] [redis_password_path]
       (default master key: <repo>/secrets/master_key; the Redis password file is optional)
"""
import secrets
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from vaqard.crypto import write_master_secret  # noqa: E402

target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[3] / "secrets" / "master_key"
if target.exists():
    print(f"master key already present at {target} (left unchanged)")
else:
    write_master_secret(target)
    print(f"created master key at {target} (mode 600). Back it up: without it the vault cannot be opened.")

if len(sys.argv) > 2:
    redis_pw = Path(sys.argv[2])
    if redis_pw.exists() and redis_pw.stat().st_size:
        print(f"redis password already present at {redis_pw} (left unchanged)")
    else:
        redis_pw.write_text(secrets.token_urlsafe(32) + "\n")
        redis_pw.chmod(0o600)
        print(f"created redis password at {redis_pw}")
