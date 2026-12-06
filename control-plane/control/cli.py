"""Operator commands. Run inside the control-plane container:

    python -m control.cli signing-key            create the Ed25519 signing key (once; never overwritten)
    python -m control.cli create-staff EMAIL NAME ROLE   add a staff member (owner | support | finance)
    python -m control.cli deactivate-staff EMAIL
    python -m control.cli lifecycle              run the renewal lifecycle job now
"""
from __future__ import annotations

import getpass
import sys

from sqlalchemy import select


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    cmd, args = argv[0], argv[1:]
    if cmd == "signing-key":
        from .config import load
        from .signing import generate
        generate(load().signing_key_file)
        print("Signing key created. Back it up offline: licences and deletion certificates depend on it.")
        return 0
    from .bootstrap import build
    from .db import staff, utcnow
    c = build("cli")
    if cmd == "create-staff" and len(args) == 3:
        from .auth import new_totp_secret, otpauth_uri, ph
        email, name, role = args[0].strip().lower(), args[1], args[2]
        if role not in ("owner", "support", "finance"):
            print("role must be owner, support or finance")
            return 2
        pw = getpass.getpass("Password (12+ characters): ")
        if len(pw) < 12 or pw != getpass.getpass("Again: "):
            print("Passwords must match and be at least 12 characters")
            return 2
        secret = new_totp_secret()
        with c.engine.begin() as conn:
            if conn.execute(select(staff.c.id).where(staff.c.email == email)).first():
                print("That email already has an account")
                return 1
            conn.execute(staff.insert().values(email=email, name=name, role=role, password_hash=ph.hash(pw),
                                               totp_secret=secret, active=True, created_at=utcnow()))
        # Straight to the terminal, never to stdout: piped output or container logs must not keep the TOTP secret.
        with open("/dev/tty", "w") as tty:
            tty.write("Add this to an authenticator app now (shown once):\n" + otpauth_uri(secret, email) + "\n")
        return 0
    if cmd == "deactivate-staff" and len(args) == 1:
        from .db import sessions
        with c.engine.begin() as conn:
            row = conn.execute(select(staff.c.id).where(staff.c.email == args[0].strip().lower())).first()
            if row is None:
                print("No such staff member")
                return 1
            conn.execute(staff.update().where(staff.c.id == row.id).values(active=False))
            conn.execute(sessions.delete().where(sessions.c.kind == "staff", sessions.c.subject == str(row.id)))
        print("Deactivated and signed out")
        return 0
    if cmd == "lifecycle":
        from . import lifecycle
        lifecycle.run(c.engine, c.s, c.cloud, c.signer, c.mailer)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
