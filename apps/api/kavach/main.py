"""Kavach API. Every route goes through `current_user` + `require(...)`: one gate, no exceptions."""

import asyncio
import contextlib
import json
import logging
from datetime import date, datetime, timezone
from typing import Annotated, Callable
from urllib.parse import quote

from cryptography.exceptions import InvalidTag
from fastapi import Depends, FastAPI, File, Form, Header, HTTPException, Query, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from . import proofs as proofs_mod
from . import search as search_mod
from . import watermark
from .audit import AuditLog, now_iso
from .auth import User, authenticate, can_open, issue_token, user_from_token, visible_clause
from .config import ALL_FEATURES, VERSION, Settings, load_settings
from .crypto import FILE_CIPHER_NAME, KEY_WRAP_NAME, KeyRing, read_master_secret, shannon_entropy
from .db import Database
from .ocr import tesseract_available
from .seed import seed_config, seed_people
from .vault import VaultError, crypto_shred, doc_types, open_plaintext, store

log = logging.getLogger("kavach")

DOC_COLUMNS = ("SELECT d.id, d.filename, d.mime, d.size, d.doc_type, d.type_source, d.type_confidence, d.department,"
               " d.owner_employee_id, e.name AS owner_name, d.is_scan, d.ocr_chars, d.uploaded_by, d.created_at,"
               " d.expires_at, EXISTS(SELECT 1 FROM delete_requests r WHERE r.doc_id = d.id AND r.status='pending')"
               " AS delete_pending FROM documents d JOIN employees e ON e.employee_id = d.owner_employee_id")


def _doc_json(row) -> dict:
    d = dict(row)
    d["is_scan"] = bool(d["is_scan"])
    d["delete_pending"] = bool(d["delete_pending"])
    return d


class LoginBody(BaseModel):
    username: str = Field(max_length=64)
    password: str = Field(max_length=256)


class RetypeBody(BaseModel):
    doc_type: str = Field(max_length=64)


class DeleteRequestBody(BaseModel):
    reason: str = Field(min_length=3, max_length=500)


class RoleBody(BaseModel):
    name: str = Field(pattern=r"^[a-z][a-z0-9_-]{1,30}$")
    search_scope: str = Field(pattern=r"^(own|dept|all)$")
    permissions: list[str]


class TypeBody(BaseModel):
    name: str = Field(min_length=2, max_length=64)
    keywords: list[str] = Field(default_factory=list, max_length=50)


KNOWN_PERMISSIONS = {"doc.read", "doc.upload", "doc.retype", "audit.read", "doc.delete", "admin.manage"}


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or load_settings()
    keys = KeyRing(read_master_secret(settings.master_key_file))
    db = Database(settings.db_path)
    audit = AuditLog(db, keys)
    seed_config(db)
    if settings.seed_demo and seed_people(db):
        from .samples_loader import load_samples

        load_samples(db, keys, settings)

    @contextlib.asynccontextmanager
    async def lifespan(_: FastAPI):
        task = asyncio.create_task(_retention_loop()) if settings.on("retention") else None
        yield
        if task:
            task.cancel()

    app = FastAPI(title="Kavach", version=VERSION, lifespan=lifespan, docs_url="/api/docs", openapi_url="/api/openapi.json")
    app.state.settings, app.state.db, app.state.keys, app.state.audit = settings, db, keys, audit
    if settings.cors_origins:
        app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origins, allow_headers=["*"],
                           allow_methods=["*"])

    @app.middleware("http")
    async def security_headers(request, call_next):
        resp = await call_next(request)
        resp.headers.setdefault("X-Content-Type-Options", "nosniff")
        resp.headers.setdefault("Referrer-Policy", "no-referrer")
        resp.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
        if request.url.path.startswith("/api/"):
            resp.headers.setdefault("Cache-Control", "no-store")
        return resp

    # ---- the gate ------------------------------------------------------------------------------------------------
    def current_user(authorization: Annotated[str | None, Header()] = None) -> User:
        if not authorization or not authorization.lower().startswith("bearer "):
            raise HTTPException(401, "Sign in required")
        return user_from_token(db, authorization[7:].strip(), keys.jwt_secret)

    def require(permission: str) -> Callable[[User], User]:
        def dep(user: Annotated[User, Depends(current_user)]) -> User:
            if not user.can(permission):
                audit.record(user.username, user.role, "denied", detail=f"missing permission {permission}")
                raise HTTPException(403, "Not allowed for your role")
            return user
        return dep

    def feature(name: str) -> Callable[[], None]:
        def dep() -> None:
            if not settings.on(name):
                raise HTTPException(404, "Not found")
        return dep

    def visible_doc(user: User, doc_id: str) -> dict:
        row = db.one(f"{DOC_COLUMNS} WHERE d.id = ?", (doc_id,)) if can_open(db, user, doc_id) else None
        if row is None:
            exists = db.one("SELECT filename FROM documents WHERE id = ?", (doc_id,))
            if exists is None:
                raise HTTPException(404, "Document not found")
            audit.record(user.username, user.role, "denied", doc_id, exists["filename"], "outside role scope")
            raise HTTPException(403, "Not allowed for your role")
        return _doc_json(row)

    # ---- public ------------------------------------------------------------------------------------------------
    @app.get("/api/health")
    def health():
        return {"ok": True, "version": VERSION, "ocr": tesseract_available()}

    @app.get("/api/config")
    def config():
        return {
            "features": {f: settings.on(f) for f in ALL_FEATURES},
            "doc_types": list(doc_types(db)),
            "departments": [r["department"] for r in db.all("SELECT DISTINCT department FROM employees ORDER BY 1")],
            "key_wrap": KEY_WRAP_NAME,
            "file_cipher": FILE_CIPHER_NAME,
            "version": VERSION,
        }

    @app.post("/api/auth/login")
    def login(body: LoginBody):
        user = authenticate(db, body.username.strip(), body.password)
        if user is None:
            audit.record(body.username.strip()[:64] or "?", "-", "login_failed")
            raise HTTPException(401, "Wrong username or password")
        audit.record(user.username, user.role, "login")
        return {"token": issue_token(user, keys.jwt_secret, settings.jwt_ttl_minutes), "user": user.public()}

    @app.get("/api/me")
    def me(user: Annotated[User, Depends(current_user)]):
        return user.public()

    # ---- documents ---------------------------------------------------------------------------------------------
    @app.get("/api/documents")
    def list_documents(user: Annotated[User, Depends(require("doc.read"))]):
        cond, params = visible_clause(user, "d")
        return [_doc_json(r) for r in db.all(f"{DOC_COLUMNS} WHERE {cond} ORDER BY d.created_at DESC", params)]

    @app.get("/api/employees")
    def employees(user: Annotated[User, Depends(require("doc.upload"))]):
        if user.search_scope == "all":
            rows = db.all("SELECT * FROM employees ORDER BY department, name")
        else:
            rows = db.all("SELECT * FROM employees WHERE department = ? ORDER BY name", (user.department,))
        return [dict(r) for r in rows]

    @app.post("/api/documents")
    async def upload(user: Annotated[User, Depends(require("doc.upload"))], file: UploadFile = File(...),
                     owner_employee_id: str = Form(...), doc_type: str | None = Form(None),
                     expires_at: str | None = Form(None)):
        owner = db.one("SELECT department FROM employees WHERE employee_id = ?", (owner_employee_id,))
        if owner is None:
            raise HTTPException(422, "Unknown employee")
        if user.search_scope != "all" and owner["department"] != user.department:
            audit.record(user.username, user.role, "denied", detail=f"upload for {owner_employee_id} outside dept")
            raise HTTPException(403, "You can only upload for your own department")
        if expires_at:
            if not settings.on("retention"):
                expires_at = None
            else:
                try:
                    date.fromisoformat(expires_at[:10])
                except ValueError:
                    raise HTTPException(422, "expires_at must be YYYY-MM-DD")
                expires_at = expires_at[:10]
        data = await file.read(settings.max_upload_mb * 1024 * 1024 + 1)
        try:
            stored = await asyncio.to_thread(store, db, keys, settings, data=data, filename=file.filename or "",
                                             owner_employee_id=owner_employee_id, uploaded_by=user.username,
                                             doc_type=doc_type or None, expires_at=expires_at)
        except VaultError as exc:
            raise HTTPException(422, str(exc))
        c = stored.classification
        doc = _doc_json(db.one(f"{DOC_COLUMNS} WHERE d.id = ?", (stored.doc_id,)))
        masked = f"; masked aadhaar={stored.masked['aadhaar']} pan={stored.masked['pan']}" if stored.masked else ""
        audit.record(user.username, user.role, "upload", doc["id"], doc["filename"],
                     f"type={c.doc_type} via {c.source}; scan={doc['is_scan']}; ocr_chars={doc['ocr_chars']}{masked}")
        return {**doc, "classification": {"doc_type": c.doc_type, "source": c.source, "confidence": c.confidence,
                                          "matched": c.matched}, "masked": stored.masked}

    @app.patch("/api/documents/{doc_id}")
    def retype(doc_id: str, body: RetypeBody, user: Annotated[User, Depends(require("doc.retype"))]):
        doc = visible_doc(user, doc_id)
        if body.doc_type not in doc_types(db):
            raise HTTPException(422, "Unknown document type")
        with db.tx() as c:
            c.execute("UPDATE documents SET doc_type = ?, type_source = 'manual', type_confidence = 1 WHERE id = ?",
                      (body.doc_type, doc_id))
        audit.record(user.username, user.role, "retype", doc_id, doc["filename"], f"{doc['doc_type']} → {body.doc_type}")
        return _doc_json(db.one(f"{DOC_COLUMNS} WHERE d.id = ?", (doc_id,)))

    def _serve(doc_id: str, user: User, action: str) -> Response:
        doc = visible_doc(user, doc_id)
        try:
            data, row = open_plaintext(db, keys, settings, doc_id)
        except InvalidTag:
            audit.record(user.username, user.role, "tamper_detected", doc_id, doc["filename"], "GCM tag check failed")
            raise HTTPException(409, "This file failed its integrity check (it was modified on disk) and cannot be opened")
        except FileNotFoundError:
            raise HTTPException(410, "Ciphertext missing from the vault")
        mime, detail = row["mime"], ""
        if action == "download" and settings.on("watermark"):
            when = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
            data, mime = watermark.apply(data, mime, user.username, when)
            detail = "watermarked"
        audit.record(user.username, user.role, action, doc_id, doc["filename"], detail)
        disp = "attachment" if action == "download" else "inline"
        filename = doc["filename"] if mime == row["mime"] else doc["filename"].rsplit(".", 1)[0] + ".png"
        return Response(content=data, media_type=mime, headers={
            "Content-Disposition": f"{disp}; filename*=UTF-8''{quote(filename)}",
            "Content-Security-Policy": "default-src 'none'; img-src 'self' data:; style-src 'unsafe-inline'; sandbox",
        })

    @app.get("/api/documents/{doc_id}/view")
    def view(doc_id: str, user: Annotated[User, Depends(require("doc.read"))]):
        return _serve(doc_id, user, "view")

    @app.get("/api/documents/{doc_id}/download")
    def download(doc_id: str, user: Annotated[User, Depends(require("doc.read"))]):
        return _serve(doc_id, user, "download")

    @app.get("/api/documents/{doc_id}/vault-proof")
    def vault_proof(doc_id: str, user: Annotated[User, Depends(require("audit.read"))]):
        doc = visible_doc(user, doc_id)
        path = settings.vault_dir / f"{doc_id}.bin"
        blob = path.read_bytes()
        return {"path": f"vault/{path.name}", "size": len(blob), "head_hex": blob[:256].hex(),
                "entropy_bits_per_byte": round(shannon_entropy(blob), 4), "key_wrap": KEY_WRAP_NAME,
                "file_cipher": FILE_CIPHER_NAME, "filename": doc["filename"]}

    # ---- search ------------------------------------------------------------------------------------------------
    @app.get("/api/search")
    def search(user: Annotated[User, Depends(require("doc.read"))], q: str = Query("", max_length=200)):
        q = q.strip()
        hits = search_mod.search(db, user, q) if q else []
        docs = {}
        if hits:
            ids = [h["id"] for h in hits]
            marks = ",".join("?" * len(ids))
            docs = {r["id"]: _doc_json(r) for r in db.all(f"{DOC_COLUMNS} WHERE d.id IN ({marks})", tuple(ids))}
        if q:
            audit.record(user.username, user.role, "search", detail=f'q="{q[:120]}" results={len(hits)}')
        return {"query": q, "scope": user.search_scope, "total": len(hits),
                "results": [{"document": docs[h["id"]], "score": h["score"], "snippet_html": h["snippet_html"]}
                            for h in hits if h["id"] in docs]}

    # ---- audit -------------------------------------------------------------------------------------------------
    @app.get("/api/audit")
    def audit_list(user: Annotated[User, Depends(require("audit.read"))], limit: int = Query(100, ge=1, le=500),
                   offset: int = Query(0, ge=0), action: str | None = None):
        total, entries = audit.list(limit, offset, action or None)
        return {"total": total, "entries": entries}

    @app.get("/api/audit/verify")
    def audit_verify(user: Annotated[User, Depends(require("audit.read"))]):
        return audit.verify()

    @app.post("/api/audit/seal")
    def audit_seal(user: Annotated[User, Depends(require("audit.read"))]):
        try:
            cp = audit.seal()
        except ValueError as exc:
            raise HTTPException(409, str(exc))
        audit.record(user.username, user.role, "seal", detail=f"checkpoint #{cp['id']} up to entry #{cp['upto_id']}")
        return cp

    # ---- finale features (feature-flagged) ---------------------------------------------------------------------
    @app.post("/api/proofs/run", dependencies=[Depends(feature("proofs_page"))])
    def proofs_run(user: Annotated[User, Depends(require("audit.read"))]):
        results = proofs_mod.run_all(db, keys, audit, settings)
        passed = sum(r["passed"] for r in results)
        audit.record(user.username, user.role, "proofs_run", detail=f"{passed}/{len(results)} passed")
        return {"passed": passed, "total": len(results), "results": results, "ran_at": now_iso()}

    @app.get("/api/my-access", dependencies=[Depends(feature("access_view"))])
    def my_access(user: Annotated[User, Depends(current_user)], limit: int = Query(200, ge=1, le=1000)):
        """Every action anyone took on documents that belong to the signed-in employee ("who opened my file")."""
        if not user.employee_id:
            return {"entries": [], "documents": 0}
        rows = db.all(
            "SELECT a.id, a.ts, a.username, a.role, a.action, a.doc_id, a.doc_name, a.detail FROM audit_log a"
            " JOIN documents d ON d.id = a.doc_id WHERE d.owner_employee_id = ?"
            " AND a.action IN ('upload','view','download','retype','denied','delete_request','delete_approve',"
            "'delete_reject','tamper_detected') ORDER BY a.id DESC LIMIT ?", (user.employee_id, limit))
        n = db.one("SELECT COUNT(*) n FROM documents WHERE owner_employee_id = ?", (user.employee_id,))["n"]
        return {"entries": [dict(r) for r in rows], "documents": n}

    @app.post("/api/documents/{doc_id}/delete-request", dependencies=[Depends(feature("two_person_delete"))])
    def delete_request(doc_id: str, body: DeleteRequestBody, user: Annotated[User, Depends(require("doc.delete"))]):
        doc = visible_doc(user, doc_id)
        if db.one("SELECT 1 FROM delete_requests WHERE doc_id = ? AND status = 'pending'", (doc_id,)):
            raise HTTPException(409, "A delete request is already pending for this document")
        with db.tx() as c:
            cur = c.execute("INSERT INTO delete_requests (doc_id, doc_name, requested_by, reason, created_at)"
                            " VALUES (?,?,?,?,?)", (doc_id, doc["filename"], user.username, body.reason, now_iso()))
        audit.record(user.username, user.role, "delete_request", doc_id, doc["filename"], body.reason)
        return {"id": cur.lastrowid, "status": "pending"}

    @app.get("/api/deletions", dependencies=[Depends(feature("two_person_delete"))])
    def deletions(user: Annotated[User, Depends(require("doc.delete"))]):
        return [dict(r) for r in db.all("SELECT * FROM delete_requests ORDER BY id DESC")]

    def _decide(req_id: int, user: User, approve: bool) -> dict:
        req = db.one("SELECT * FROM delete_requests WHERE id = ?", (req_id,))
        if req is None or req["status"] != "pending":
            raise HTTPException(404, "No pending request with that id")
        if req["requested_by"] == user.username:
            raise HTTPException(409, "Two-person rule: a second admin must approve or reject this request")
        with db.tx() as c:
            c.execute("UPDATE delete_requests SET status = ?, decided_by = ?, decided_at = ? WHERE id = ?",
                      ("approved" if approve else "rejected", user.username, now_iso(), req_id))
        if approve:
            crypto_shred(db, settings, req["doc_id"])
        audit.record(user.username, user.role, "delete_approve" if approve else "delete_reject", req["doc_id"],
                     req["doc_name"], f"request #{req_id} by {req['requested_by']}")
        return {"id": req_id, "status": "approved" if approve else "rejected"}

    @app.post("/api/deletions/{req_id}/approve", dependencies=[Depends(feature("two_person_delete"))])
    def approve(req_id: int, user: Annotated[User, Depends(require("doc.delete"))]):
        return _decide(req_id, user, True)

    @app.post("/api/deletions/{req_id}/reject", dependencies=[Depends(feature("two_person_delete"))])
    def reject(req_id: int, user: Annotated[User, Depends(require("doc.delete"))]):
        return _decide(req_id, user, False)

    def purge_expired(actor: str, role: str) -> int:
        today = date.today().isoformat()
        rows = db.all("SELECT id, filename, expires_at FROM documents WHERE expires_at IS NOT NULL AND expires_at <= ?",
                      (today,))
        for r in rows:
            crypto_shred(db, settings, r["id"])
            audit.record(actor, role, "purge", r["id"], r["filename"], f"retention expired {r['expires_at']}")
        return len(rows)

    async def _retention_loop():
        while True:
            try:
                await asyncio.to_thread(purge_expired, "system", "system")
            except Exception:
                log.exception("retention purge failed")
            await asyncio.sleep(24 * 3600)

    @app.post("/api/retention/purge", dependencies=[Depends(feature("retention"))])
    def retention_purge(user: Annotated[User, Depends(require("admin.manage"))]):
        return {"purged": purge_expired(user.username, user.role)}

    @app.get("/api/roles", dependencies=[Depends(feature("roles_ui"))])
    def roles(user: Annotated[User, Depends(require("admin.manage"))]):
        return [{"name": r["name"], "search_scope": r["search_scope"], "permissions": json.loads(r["permissions"])}
                for r in db.all("SELECT * FROM roles ORDER BY rowid")]

    @app.post("/api/roles", dependencies=[Depends(feature("roles_ui"))])
    def create_role(body: RoleBody, user: Annotated[User, Depends(require("admin.manage"))]):
        bad = set(body.permissions) - KNOWN_PERMISSIONS
        if bad:
            raise HTTPException(422, f"Unknown permissions: {sorted(bad)}")
        if db.one("SELECT 1 FROM roles WHERE name = ?", (body.name,)):
            raise HTTPException(409, "Role already exists")
        with db.tx() as c:
            c.execute("INSERT INTO roles VALUES (?,?,?)", (body.name, body.search_scope, json.dumps(body.permissions)))
        audit.record(user.username, user.role, "role_create", detail=f"{body.name} scope={body.search_scope}")
        return body.model_dump()

    @app.get("/api/doc-types", dependencies=[Depends(feature("types_ui"))])
    def list_types(user: Annotated[User, Depends(require("admin.manage"))]):
        return [{"name": k, "keywords": v} for k, v in doc_types(db).items()]

    @app.post("/api/doc-types", dependencies=[Depends(feature("types_ui"))])
    def create_type(body: TypeBody, user: Annotated[User, Depends(require("admin.manage"))]):
        name = body.name.strip()
        if name in doc_types(db):
            raise HTTPException(409, "Type already exists")
        kws = [k.strip().lower() for k in body.keywords if k.strip()]
        with db.tx() as c:
            c.execute("INSERT INTO doc_types VALUES (?,?)", (name, json.dumps(kws)))
        audit.record(user.username, user.role, "type_create", detail=f"{name}: {', '.join(kws)}")
        return {"name": name, "keywords": kws}

    # ---- web app -----------------------------------------------------------------------------------------------
    if settings.web_dist and (settings.web_dist / "index.html").exists():
        app.mount("/assets", StaticFiles(directory=settings.web_dist / "assets"), name="assets")

        @app.get("/", include_in_schema=False)
        def index():
            return FileResponse(settings.web_dist / "index.html")

        @app.get("/favicon.svg", include_in_schema=False)
        def favicon():
            return FileResponse(settings.web_dist / "favicon.svg")

    return app
