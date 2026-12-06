"""Operator commands. Run inside the control-plane container:

    python -m control.cli signing-key            create the Ed25519 signing key (once; never overwritten)
    python -m control.cli create-staff EMAIL NAME ROLE   invite a staff member (owner | support | finance): a one-time
                                                 setup link (authenticator QR + password) goes to their email
    python -m control.cli reset-staff EMAIL      lost phone or password: clear both, sign out, email a new link
    python -m control.cli deactivate-staff EMAIL
    python -m control.cli lifecycle              run the renewal lifecycle job now
"""
from __future__ import annotations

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
    if cmd in ("create-staff", "reset-staff") and len(args) == (3 if cmd == "create-staff" else 1):
        from .auth import invite_staff
        email = args[0].strip().lower()
        with c.engine.begin() as conn:
            row = conn.execute(select(staff).where(staff.c.email == email)).first()
            if cmd == "create-staff":
                name, role = args[1], args[2]
                if role not in ("owner", "support", "finance"):
                    print("role must be owner, support or finance")
                    return 2
                if row is not None:
                    print("That email already has an account (use reset-staff to send a new setup link)")
                    return 1
            elif row is None:
                print("No such staff member")
                return 1
            else:
                name, role = row.name, row.role
            raw = invite_staff(conn, email, name, role)
            # The link goes only to the person's inbox: no password, code or link is shown here or logged.
            c.mailer.send([email], f"{c.s.seller_name} staff console: set up your account",
                          f"Hello {name},\n\nOpen this link within 24 hours to set up your authenticator app and "
                          f"password (it works once):\n{c.s.public_url}/staff/enrol?t={raw}\n\nIf you didn't "
                          f"expect this, ignore it.\n\n{c.s.seller_name}")
        print(f"Setup link emailed to {email} (valid 24 hours, works once).")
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
