"""Employee data export and erasure on request (VAQARD_FEATURES=data_requests), for the DPDP Act 2023.

An employee asks from their account page; an admin fulfils it:
- Export: a ZIP with the employee record, their accounts (no password hashes), the list of their documents, every
  document (decrypted, stamped "data export"), and the audit entries about them. Audited as `data_export`.
- Erasure: every document of theirs is crypto-shredded (ciphertext, wrapped key, search index, AI vectors), their
  accounts are deactivated and stripped of name and email, and the employee record keeps only the ID. Audited as
  `data_erase`. The audit log itself is kept: it is the company's legal record and is append-only by design.
Companies must check legal retention (payroll, tax) before erasing; the screen says so.
"""

import io
import json
import secrets
import zipfile
from typing import Annotated, Literal

from cryptography.exceptions import InvalidTag
from fastapi import Depends, FastAPI, HTTPException, Response
from pydantic import BaseModel, Field

from . import access, watermark
from .audit import now_iso
from .auth import User, hash_password
from .vault import VaultError, crypto_shred, open_plaintext

SCHEMA = """
CREATE TABLE IF NOT EXISTS data_requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT, employee_id TEXT NOT NULL, username TEXT NOT NULL,
    kind TEXT NOT NULL CHECK (kind IN ('export','erase')), note TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','done','rejected')),
    created_at TEXT NOT NULL, decided_by TEXT, decided_at TEXT, reason TEXT NOT NULL DEFAULT ''
);
"""


class RequestBody(BaseModel):
    kind: Literal["export", "erase"]
    note: str = Field(default="", max_length=500)


class RejectBody(BaseModel):
    reason: str = Field(min_length=3, max_length=500)


class EraseBody(BaseModel):
    confirm: str = Field(max_length=64)  # must repeat the employee ID


def register(app: FastAPI, ctx) -> None:
    db, settings, audit = ctx.db, ctx.settings, ctx.audit
    with db.lock:
        db.conn.executescript(SCHEMA)

    def employee(employee_id: str):
        row = db.one("SELECT * FROM employees WHERE employee_id = ?", (employee_id,))
        if row is None:
            raise HTTPException(404, "Employee not found")
        return row

    def close_requests(c, employee_id: str, kind: str, admin: str) -> None:
        c.execute("UPDATE data_requests SET status = 'done', decided_by = ?, decided_at = ? WHERE employee_id = ?"
                  " AND kind = ? AND status = 'pending'", (admin, now_iso(), employee_id, kind))

    # ---- employee ------------------------------------------------------------------------------------------------
    @app.get("/api/me/data-requests")
    def mine(user: Annotated[User, Depends(ctx.current_user)]):
        if not user.employee_id:
            return []
        return [dict(r) for r in db.all("SELECT id, kind, note, status, created_at, decided_at, reason"
                                        " FROM data_requests WHERE employee_id = ? ORDER BY id DESC", (user.employee_id,))]

    @app.post("/api/me/data-requests", status_code=201)
    def ask(body: RequestBody, user: Annotated[User, Depends(ctx.current_user)]):
        if not user.employee_id:
            raise HTTPException(422, "Your account is not linked to an employee record")
        with db.tx() as c:
            if c.execute("SELECT 1 FROM data_requests WHERE employee_id = ? AND kind = ? AND status = 'pending'",
                         (user.employee_id, body.kind)).fetchone():
                raise HTTPException(409, "You already have a pending request of this kind")
            rid = c.execute("INSERT INTO data_requests (employee_id, username, kind, note, created_at)"
                            " VALUES (?,?,?,?,?)", (user.employee_id, user.username, body.kind,
                                                     " ".join(body.note.split()), now_iso())).lastrowid
        audit.record(user.username, user.role, "data_request", detail=f"#{rid} {body.kind} for {user.employee_id}")
        return {"id": rid, "kind": body.kind, "status": "pending"}

    # ---- admin ---------------------------------------------------------------------------------------------------
    @app.get("/api/data-requests")
    def all_requests(user: Annotated[User, Depends(ctx.require("admin.manage"))]):
        return [dict(r) for r in db.all(
            "SELECT r.*, e.name AS employee_name FROM data_requests r LEFT JOIN employees e"
            " ON e.employee_id = r.employee_id ORDER BY r.status = 'pending' DESC, r.id DESC LIMIT 500")]

    @app.post("/api/data-requests/{rid}/reject")
    def reject(rid: int, body: RejectBody, user: Annotated[User, Depends(ctx.require("admin.manage"))]):
        with db.tx() as c:
            cur = c.execute("UPDATE data_requests SET status = 'rejected', decided_by = ?, decided_at = ?, reason = ?"
                            " WHERE id = ? AND status = 'pending'", (user.username, now_iso(), body.reason, rid))
            if cur.rowcount == 0:
                raise HTTPException(404, "No pending request with that number")
        audit.record(user.username, user.role, "data_request", detail=f"#{rid} rejected: {body.reason}")
        return {"id": rid, "status": "rejected"}

    @app.get("/api/employees/{employee_id}/export.zip")
    def export(employee_id: str, user: Annotated[User, Depends(ctx.require("admin.manage"))]):
        emp = employee(employee_id)
        accounts = [dict(r) for r in db.all("SELECT username, name, role, department, email, active, created_at"
                                            " FROM users WHERE employee_id = ?", (employee_id,))]
        docs = db.all("SELECT id, filename, mime, size, doc_type, department, uploaded_by, created_at, expires_at"
                      " FROM documents WHERE owner_employee_id = ? ORDER BY created_at", (employee_id,))
        names = [a["username"] for a in accounts]
        ids = [d["id"] for d in docs]
        marks = ",".join("?" * len(names)) or "''"
        dmarks = ",".join("?" * len(ids)) or "''"
        events = db.all(f"SELECT id, ts, username, role, action, doc_id, doc_name, detail FROM audit_log"
                        f" WHERE username IN ({marks}) OR doc_id IN ({dmarks}) ORDER BY id", (*names, *ids))
        when, buf, skipped = now_iso(), io.BytesIO(), []
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
            used: set[str] = set()
            for d in docs:
                try:
                    data, meta = open_plaintext(db, ctx.keys, settings, d["id"])
                except (VaultError, InvalidTag, OSError):
                    skipped.append(d["filename"])
                    continue
                data, _ = watermark.apply(data, meta["mime"], f"data export for {employee_id} by {user.username}", when)
                name = d["filename"]
                if name in used:
                    name = f"{d['id'][:8]}-{name}"
                used.add(name)
                z.writestr(f"documents/{name}", data)
            z.writestr("employee.json", json.dumps({
                "exported_at": when, "exported_by": user.username, "company": ctx.company(),
                "employee": dict(emp), "accounts": accounts, "documents": [dict(d) for d in docs],
                "documents_not_readable": skipped}, indent=2))
            z.writestr("audit_log.json", json.dumps([dict(e) for e in events], indent=2))
            z.writestr("README.txt", "Personal data export from Vaqard (by Harkeswanen).\n\nemployee.json: the employee "
                       "record, accounts and document list.\ndocuments/: every document, decrypted and stamped.\n"
                       "audit_log.json: every logged action by or about this employee.\n")
        with db.tx() as c:
            close_requests(c, employee_id, "export", user.username)
        audit.record(user.username, user.role, "data_export",
                     detail=f"{employee_id}: {len(docs) - len(skipped)} documents, {len(events)} audit entries")
        return Response(buf.getvalue(), media_type="application/zip", headers={
            "Content-Disposition": f'attachment; filename="vaqard-export-{employee_id}.zip"'})

    @app.post("/api/employees/{employee_id}/erase")
    def erase(employee_id: str, body: EraseBody, user: Annotated[User, Depends(ctx.require("admin.manage"))]):
        employee(employee_id)
        if body.confirm.strip() != employee_id:
            raise HTTPException(422, "Type the employee ID to confirm")
        if user.employee_id == employee_id:
            raise HTTPException(409, "You cannot erase your own record. Ask another admin.")
        admins = db.all("SELECT u.employee_id, r.permissions FROM users u JOIN roles r ON r.name = u.role"
                        " WHERE u.active = 1")
        held = set().union(*(json.loads(r["permissions"]) for r in admins if r["employee_id"] != employee_id))
        missing = [p for p in access.KEEP_HELD if p not in held]
        if missing:
            raise HTTPException(409, f"At least one other active account must keep {' and '.join(missing)}")
        ids = [r["id"] for r in db.all("SELECT id FROM documents WHERE owner_employee_id = ?", (employee_id,))]
        for doc_id in ids:
            crypto_shred(db, settings, doc_id)
            if ctx.rag:
                ctx.rag.forget(doc_id)
        with db.tx() as c:
            accounts = c.execute("UPDATE users SET active = 0, name = 'Erased employee', email = NULL,"
                                 " password_hash = ?, token_version = token_version + 1 WHERE employee_id = ?",
                                 (hash_password(secrets.token_urlsafe(32)), employee_id)).rowcount
            c.execute("UPDATE employees SET name = ? WHERE employee_id = ?", (f"Erased {employee_id}", employee_id))
            close_requests(c, employee_id, "erase", user.username)
        audit.record(user.username, user.role, "data_erase",
                     detail=f"{employee_id}: {len(ids)} documents shredded, {accounts} accounts closed")
        return {"employee_id": employee_id, "documents_shredded": len(ids), "accounts_closed": accounts}
