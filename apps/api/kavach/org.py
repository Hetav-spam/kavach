"""Company structure routes: the role ladder, the permission matrix and upload requests.

Mounted by main.create_app with the same gate (`require`) every other route uses. Every change is audited.
"""

import json
import re
from datetime import datetime, timedelta, timezone
from typing import Annotated, Callable

from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from . import access
from .audit import AuditLog, now_iso
from .auth import User
from .db import Database

_ROLE_NAME = r"^[a-z][a-z0-9_-]{1,30}$"
_EMP_ID = r"^[A-Za-z0-9][A-Za-z0-9_-]{0,31}$"


class RoleBody(BaseModel):
    name: str = Field(pattern=_ROLE_NAME)
    label: str | None = Field(None, min_length=2, max_length=60)
    search_scope: str = Field(pattern=r"^(own|dept|all)$")
    permissions: list[str] = Field(default_factory=list, max_length=len(access.PERMISSIONS))
    description: str = Field("", max_length=200)
    below: str | None = Field(None, max_length=32)  # place the new role just below this one (default: top of yours)


class RolePatch(BaseModel):
    label: str | None = Field(None, min_length=2, max_length=60)
    search_scope: str | None = Field(None, pattern=r"^(own|dept|all)$")
    permissions: list[str] | None = Field(None, max_length=len(access.PERMISSIONS))
    description: str | None = Field(None, max_length=200)


class OrderBody(BaseModel):
    names: list[str] = Field(min_length=1, max_length=100)  # every role, lowest first


class UploadRequestBody(BaseModel):
    employee_id: str = Field(pattern=_EMP_ID)
    doc_type: str | None = Field(None, max_length=64)
    note: str = Field("", max_length=300)
    days: int = Field(7, ge=1, le=30)


class Denied(Exception):
    """A refused change. Raised anywhere (also inside a transaction); the handler audits it after the rollback."""

    def __init__(self, user: User, what: str):
        super().__init__(what)
        self.user, self.what = user, what


def slug(label: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")[:30] or "role"
    return s if re.fullmatch(_ROLE_NAME, s) else f"r-{s}"[:31]


def open_request(db: Database, req_id: int, employee_id: str | None) -> dict | None:
    """The request if it is open, unexpired and addressed to this employee."""
    row = db.one("SELECT * FROM upload_requests WHERE id = ? AND status = 'open' AND expires_at > ?",
                 (req_id, now_iso()))
    return dict(row) if row and employee_id and row["employee_id"] == employee_id else None


def open_request_count(db: Database, employee_id: str | None) -> int:
    if not employee_id:
        return 0
    return db.one("SELECT COUNT(*) FROM upload_requests WHERE employee_id = ? AND status = 'open' AND expires_at > ?",
                  (employee_id, now_iso()))[0]


def mount(app: FastAPI, db: Database, audit: AuditLog, require: Callable, current_user: Callable,
          doc_types: Callable[[], dict]) -> None:

    @app.exception_handler(Denied)
    async def denied(_: Request, exc: Denied):
        audit.record(exc.user.username, exc.user.role, "denied", detail=exc.what)
        return JSONResponse({"detail": exc.what[0].upper() + exc.what[1:]}, status_code=403)

    def deny(user: User, what: str):
        raise Denied(user, what)

    def any_of(*perms: str) -> Callable[[User], User]:
        def dep(user: Annotated[User, Depends(current_user)]) -> User:
            if user.must_change_password:
                raise HTTPException(403, "Change your temporary password first")
            if not any(user.can(p) for p in perms):
                audit.record(user.username, user.role, "denied", detail=f"missing permission {' or '.join(perms)}")
                raise HTTPException(403, "Not allowed for your role")
            return user
        return dep

    app.state.require_any = any_of

    # ---- role ladder + permission matrix -----------------------------------------------------------------------
    @app.get("/api/permissions")
    def permissions(user: Annotated[User, Depends(any_of("roles.manage", "people.manage"))]):
        return [{"name": p, "group": g, "description": d} for p, g, d in access.PERMISSIONS]

    @app.get("/api/roles")
    def roles(user: Annotated[User, Depends(any_of("roles.manage", "people.manage"))]):
        with db.lock:
            items = access.all_roles(db.conn)
            for r in items:
                r["assignable"] = access.can_assign(db.conn, user.role, user.permissions, r["name"])
                r["editable"] = user.can("roles.manage") and r["rank"] <= user.rank
        return items

    def check_grant(user: User, scope: str, perms: set[str], old: set[str] = frozenset()) -> None:
        bad = access.problems(scope, perms)
        if bad:
            raise HTTPException(422, "; ".join(bad))
        beyond = (perms - old) - user.permissions
        if beyond:  # no escalation: you can only hand out permissions you hold yourself
            deny(user, f"cannot grant permissions you do not hold: {', '.join(sorted(beyond))}")

    @app.post("/api/roles", status_code=201)
    def create_role(body: RoleBody, user: Annotated[User, Depends(require("roles.manage"))]):
        perms = set(body.permissions)
        check_grant(user, body.search_scope, perms)
        with db.tx() as c:
            if access.role_row(c, body.name):
                raise HTTPException(409, "A role with that name already exists")
            order = [r["name"] for r in c.execute("SELECT name FROM roles ORDER BY rank, name").fetchall()]
            anchor = body.below or user.role  # the new role goes just below this one
            if anchor not in order:
                raise HTTPException(422, f"Unknown role {anchor}")
            if access.rank_of(c, anchor) > user.rank:
                deny(user, "cannot place a role above your own level")
            order.insert(order.index(anchor), body.name)
            c.execute("INSERT INTO roles (name, search_scope, permissions, rank, label, description)"
                      " VALUES (?,?,?,0,?,?)", (body.name, body.search_scope, json.dumps(sorted(perms)),
                                                (body.label or body.name).strip(), body.description.strip()))
            _renumber(c, order)
            out = access.role_json(access.role_row(c, body.name))
        audit.record(user.username, user.role, "role_create",
                     detail=f"{body.name} scope={body.search_scope} below={anchor} perms={','.join(sorted(perms)) or '-'}")
        return out

    def _renumber(c, order: list[str]) -> None:
        for i, n in enumerate(order):
            c.execute("UPDATE roles SET rank = ? WHERE name = ?", ((i + 1) * 10, n))

    @app.patch("/api/roles/{name}")
    def update_role(name: str, body: RolePatch, user: Annotated[User, Depends(require("roles.manage"))]):
        changes = body.model_dump(exclude_unset=True)
        if not changes:
            raise HTTPException(422, "Nothing to change")
        with db.tx() as c:
            row = access.role_row(c, name)
            if row is None:
                raise HTTPException(404, "Role not found")
            if row["rank"] > user.rank:
                deny(user, f"cannot change {name}: it is above your level")
            old = set(json.loads(row["permissions"]))
            scope = changes.get("search_scope") or row["search_scope"]
            perms = set(changes["permissions"]) if changes.get("permissions") is not None else old
            check_grant(user, scope, perms, old)
            c.execute("UPDATE roles SET label = ?, search_scope = ?, permissions = ?, description = ? WHERE name = ?",
                      ((changes.get("label") or row["label"] or name).strip(), scope, json.dumps(sorted(perms)),
                       (changes["description"] if changes.get("description") is not None else row["description"] or "").strip(),
                       name))
            problem = access.lockout_problem(c)
            if problem:
                raise HTTPException(409, problem)
            out = access.role_json(access.role_row(c, name))
        diff = [f"+{p}" for p in sorted(perms - old)] + [f"-{p}" for p in sorted(old - perms)]
        if scope != row["search_scope"]:
            diff.append(f"scope {row['search_scope']} → {scope}")
        if changes.get("label") and changes["label"].strip() != row["label"]:
            diff.append(f"label → {changes['label'].strip()}")
        audit.record(user.username, user.role, "role_update", detail=f"{name}: {' '.join(diff) or 'no change'}")
        return out

    @app.post("/api/roles/order")
    def order_roles(body: OrderBody, user: Annotated[User, Depends(require("roles.manage"))]):
        """Set the whole ladder, lowest first. Roles above your own level stay where they are."""
        with db.tx() as c:
            current = [r["name"] for r in c.execute("SELECT name FROM roles ORDER BY rank, name").fetchall()]
            if sorted(body.names) != sorted(current) or len(set(body.names)) != len(body.names):
                raise HTTPException(422, "Send every role exactly once")
            def above_me(order: list[str]) -> list[str]:
                return order[order.index(user.role) + 1:]
            if above_me(body.names) != above_me(current):
                deny(user, "cannot move roles above your own level, or move a role above yours")
            _renumber(c, body.names)
            out = access.all_roles(c)
        audit.record(user.username, user.role, "role_order", detail=" < ".join(body.names))
        return out

    @app.delete("/api/roles/{name}", status_code=204)
    def delete_role(name: str, user: Annotated[User, Depends(require("roles.manage"))]):
        with db.tx() as c:
            row = access.role_row(c, name)
            if row is None:
                raise HTTPException(404, "Role not found")
            if name == user.role or row["rank"] > user.rank:
                deny(user, f"cannot remove {name}: it is your role or above your level")
            if c.execute("SELECT 1 FROM users WHERE role = ?", (name,)).fetchone():
                raise HTTPException(409, "Move everyone off this role first (deactivated accounts too)")
            c.execute("DELETE FROM roles WHERE name = ?", (name,))
        audit.record(user.username, user.role, "role_delete", detail=name)

    # ---- upload requests ---------------------------------------------------------------------------------------
    def in_scope(user: User, employee_id: str) -> dict:
        emp = db.one("SELECT * FROM employees WHERE employee_id = ?", (employee_id,))
        if emp is None:
            raise HTTPException(422, "Unknown employee")
        if user.search_scope != "all" and emp["department"] != user.department:
            deny(user, f"upload request for {employee_id}: outside your department")
        return dict(emp)

    _REQ = ("SELECT q.*, e.name AS employee_name, e.department FROM upload_requests q"
            " JOIN employees e ON e.employee_id = q.employee_id")

    def req_json(r) -> dict:
        d = dict(r)
        d["expired"] = d["status"] == "open" and d["expires_at"] <= now_iso()
        return d

    @app.get("/api/upload-requests")
    def list_requests(user: Annotated[User, Depends(current_user)]):
        """Managers (upload.request) see requests in their scope; everyone else sees requests made to them."""
        if user.can("upload.request"):
            if user.search_scope == "all":
                rows = db.all(f"{_REQ} ORDER BY q.id DESC LIMIT 200")
            else:
                rows = db.all(f"{_REQ} WHERE e.department = ? ORDER BY q.id DESC LIMIT 200", (user.department,))
        else:
            rows = db.all(f"{_REQ} WHERE q.employee_id = ? AND q.status = 'open' AND q.expires_at > ?"
                          " ORDER BY q.id DESC", (user.employee_id or "", now_iso()))
        return [req_json(r) for r in rows]

    @app.post("/api/upload-requests", status_code=201)
    def create_request(body: UploadRequestBody, user: Annotated[User, Depends(require("upload.request"))]):
        emp = in_scope(user, body.employee_id)
        if body.doc_type and body.doc_type not in doc_types():
            raise HTTPException(422, "Unknown document type")
        if not db.one("SELECT 1 FROM users WHERE employee_id = ? AND active = 1", (body.employee_id,)):
            raise HTTPException(422, f"{emp['name']} has no active account to sign in and upload. Add one on People.")
        expires = (datetime.now(timezone.utc) + timedelta(days=body.days)).isoformat(timespec="seconds")
        with db.tx() as c:
            cur = c.execute("INSERT INTO upload_requests (employee_id, doc_type, note, requested_by, created_at,"
                            " expires_at) VALUES (?,?,?,?,?,?)", (body.employee_id, body.doc_type or None,
                                                                  body.note.strip(), user.username, now_iso(), expires))
        audit.record(user.username, user.role, "upload_request",
                     detail=f"#{cur.lastrowid} for {body.employee_id} type={body.doc_type or 'any'} days={body.days}")
        return req_json(db.one(f"{_REQ} WHERE q.id = ?", (cur.lastrowid,)))

    @app.post("/api/upload-requests/{req_id}/cancel")
    def cancel_request(req_id: int, user: Annotated[User, Depends(require("upload.request"))]):
        row = db.one("SELECT * FROM upload_requests WHERE id = ?", (req_id,))
        if row is None:
            raise HTTPException(404, "No such request")
        in_scope(user, row["employee_id"])
        with db.tx() as c:
            cur = c.execute("UPDATE upload_requests SET status = 'cancelled', closed_by = ?, closed_at = ?"
                            " WHERE id = ? AND status = 'open'", (user.username, now_iso(), req_id))
            if cur.rowcount == 0:
                raise HTTPException(409, "This request is already closed")
        audit.record(user.username, user.role, "upload_request_cancel", detail=f"#{req_id} for {row['employee_id']}")
        return req_json(db.one(f"{_REQ} WHERE q.id = ?", (req_id,)))
