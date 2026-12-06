"""Guide progress (KAVACH_FEATURES=guide): the setup checklist, vault health, milestones and the chain streak.

Everything is computed from tables and the audit log, so it is the same on every device and nobody can tick a task by
clicking it. Nothing here writes; main.py records the two once-a-day audit entries this reads ("verify", "access_view").
"""
from __future__ import annotations

from datetime import date, datetime, timedelta, timezone

from .auth import User, visible_clause
from .db import Database


def _first(db: Database, where: str, params: tuple) -> str | None:
    row = db.one(f"SELECT ts FROM audit_log WHERE {where} ORDER BY id LIMIT 1", params)
    return row["ts"] if row else None


def _count(db: Database, where: str, params: tuple) -> int:
    return db.one(f"SELECT COUNT(*) n FROM audit_log WHERE {where}", params)["n"]


def _task(task_id: str, label: str, at: str | None, hint: str, href: str) -> dict:
    return {"id": task_id, "label": label, "done": at is not None, "at": at, "hint": hint, "href": href}


def _scan_found_by_search(db: Database, username: str) -> str | None:
    """First time the user opened a scanned file after searching (the text they found came from OCR)."""
    row = db.one(
        "SELECT v.ts FROM audit_log v JOIN documents d ON d.id = v.doc_id"
        " WHERE v.username = ? AND v.action = 'view' AND d.is_scan = 1"
        " AND EXISTS (SELECT 1 FROM audit_log s WHERE s.username = v.username AND s.action = 'search' AND s.id < v.id)"
        " ORDER BY v.id LIMIT 1", (username,))
    return row["ts"] if row else None


def _verified_days(db: Database, username: str | None) -> set[date]:
    where, params = ("action = 'verify'", ()) if username is None else ("action = 'verify' AND username = ?", (username,))
    return {datetime.fromisoformat(r["ts"]).date() for r in db.all(f"SELECT ts FROM audit_log WHERE {where}", params)}


def tier(user: User) -> str:
    """Which guide a role gets. Roles are named by each company, so this goes by what the role can do."""
    if user.can("roles.manage"):
        return "admin"
    if user.can("doc.upload") or user.can("upload.request"):
        return "hr"
    return "employee"


def tasks_for(db: Database, user: User, watermark: bool, access_view: bool = True) -> list[dict]:
    u = user.username
    pw = _first(db, "username = ? AND action = 'password_change'", (u,))
    copy = "Download a watermarked copy" if watermark else "Download a copy"
    if tier(user) == "admin":
        any_hr = db.one("SELECT 1 FROM users WHERE role = 'hr' AND active = 1") is not None
        any_emp = db.one("SELECT 1 FROM employees e WHERE NOT EXISTS (SELECT 1 FROM users x WHERE x.employee_id ="
                         " e.employee_id AND x.role IN (SELECT name FROM roles WHERE permissions LIKE '%\"roles.manage\"%'))") is not None
        start = _first(db, "1=1", ())  # demo installs have no setup entry: they start at the first audit entry
        return [
            _task("company", "Create the company", _first(db, "action = 'setup'", ()) or start,
                  "Done when Vaqard was set up.", "#/documents"),
            _task("hr", "Add HR staff", _first(db, "action = 'user_create' AND detail LIKE '%role=hr%'", ())
                  or (start if any_hr else None), "People, then Add person with the HR role.", "#/people"),
            _task("employees", "Add employees", _first(db, "action = 'employee_create'", ())
                  or (start if any_emp else None), "People, then Add employee.", "#/people"),
            _task("upload", "Upload the first document", _first(db, "action = 'upload'", ()), "Upload any HR file.", "#/upload"),
            _task("verify", "Verify the audit chain", _first(db, "action = 'verify'", ()), "Audit log, then Verify chain.",
                  "#/audit"),
            _task("seal", "Seal a signed checkpoint", _first(db, "action = 'seal'", ()),
                  "Audit log, then Seal checkpoint (ML-DSA-65).", "#/audit"),
        ]
    if tier(user) == "hr":
        return [
            _task("password", "Change your first password", pw, "Account, then Password.", "#/account"),
            _task("upload", "Upload a document", _first(db, "username = ? AND action = 'upload'", (u,)), "Upload any HR file.",
                  "#/upload"),
            _task("retype", "Check a detected type", _first(db, "username = ? AND action = 'retype'", (u,)),
                  "On Documents, use Change type on a file whose type is wrong.", "#/documents"),
            _task("scan", "Find a scanned file with search", _scan_found_by_search(db, u),
                  "Search a phrase, then open a hit marked Scan · OCR.", "#/search"),
            _task("view", "Open a file and see it logged", _first(db, "username = ? AND action = 'view'", (u,)),
                  "Open any document; the view appears in the audit log.", "#/documents"),
            _task("download", copy, _first(db, "username = ? AND action = 'download'", (u,)),
                  "Use Download on any document.", "#/documents"),
        ]
    tasks = [
        _task("password", "Change your first password", pw, "Account, then Password.", "#/account"),
        _task("view", "Open one of your documents", _first(db, "username = ? AND action = 'view'", (u,)),
              "Open any file on My documents.", "#/documents"),
        _task("access", "See who opened your files", _first(db, "username = ? AND action = 'access_view'", (u,)),
              "Open Who opened my files.", "#/access"),
        _task("download", copy, _first(db, "username = ? AND action = 'download'", (u,)), "Use Download on a document.",
              "#/documents"),
    ]
    return [t for t in tasks if access_view or t["id"] != "access"]


def seen_today(db: Database, username: str, action: str, now: datetime | None = None) -> bool:
    """main.py records "verify" and "access_view" at most once a day per user; this is the check."""
    day = (now or datetime.now(timezone.utc)).date().isoformat()
    return db.one("SELECT 1 FROM audit_log WHERE username = ? AND action = ? AND ts >= ?", (username, action, day)) is not None


def health_for(db: Database, user: User, now: datetime) -> dict | None:
    """0-100 from checks the server can prove (admin: whole vault; HR: their department, no users check)."""
    if tier(user) == "employee" or not user.can("audit.read"):  # every check links to audit or proofs
        return None
    cond, params = visible_clause(user, "d")
    docs = db.one(f"SELECT COUNT(*) n FROM documents d WHERE {cond}", params)["n"]
    last_proofs = db.one("SELECT detail, ts FROM audit_log WHERE action = 'proofs_run' ORDER BY id DESC LIMIT 1")
    proofs_ok = bool(last_proofs) and _all_passed(last_proofs["detail"])
    day_ago, week_ago = (now - timedelta(days=1)).isoformat(), (now - timedelta(days=7)).isoformat()
    verified = db.one("SELECT 1 FROM audit_log WHERE action = 'verify' AND ts >= ?", (day_ago,)) is not None
    sealed = db.one("SELECT 1 FROM audit_checkpoints WHERE ts >= ?", (week_ago,)) is not None
    other = db.one(f"SELECT COUNT(*) n FROM documents d WHERE {cond} AND d.doc_type = 'Other' AND d.type_source != 'manual'",
                   params)["n"]
    if tier(user) == "admin":
        depts = {r["department"] for r in db.all("SELECT DISTINCT department FROM documents")}
    else:
        depts = {user.department} if docs else set()
    with_hr = {r["department"] for r in db.all("SELECT DISTINCT department FROM users WHERE role = 'hr' AND active = 1")}
    missing_hr = sorted(depts - with_hr)
    checks = [
        {"id": "proofs", "label": "Live security proofs all pass (decrypt, tamper, role gate, audit)", "points": 20,
         "ok": proofs_ok, "href": "#/proofs", "action": "Run the security proofs"},
        {"id": "verify", "label": "Audit chain verified in the last 24 hours", "points": 20, "ok": verified,
         "href": "#/audit", "action": "Verify the audit chain"},
        {"id": "seal", "label": "Signed checkpoint (ML-DSA-65) in the last 7 days", "points": 20, "ok": sealed,
         "href": "#/audit", "action": "Seal a signed checkpoint"},
        {"id": "types", "label": "Every document has a confirmed type", "points": 10, "ok": docs > 0 and other == 0,
         "href": "#/documents", "action": f"Set the type of {other} document(s) marked Other" if other else "Upload a document"},
        {"id": "hr", "label": "HR staff for every department with documents", "points": 15, "ok": docs > 0 and not missing_hr,
         "href": "#/people", "action": f"Add HR for {', '.join(missing_hr)}" if missing_hr else "Upload a document"},
    ]
    if tier(user) == "admin":
        temp = db.one("SELECT COUNT(*) n FROM users WHERE active = 1 AND must_change_password = 1")["n"]
        checks.append({"id": "passwords", "label": "Every user has changed their first password", "points": 15,
                       "ok": temp == 0, "href": "#/people", "action": f"{temp} account(s) still on a temporary password"})
    total = sum(c["points"] for c in checks)
    got = sum(c["points"] for c in checks if c["ok"])
    return {"score": got * 100 // total, "passed": sum(c["ok"] for c in checks), "checks": checks}


def _all_passed(detail: str) -> bool:
    try:
        passed, total = detail.split(" ")[0].split("/")
        return int(passed) == int(total) > 0
    except ValueError:
        return False


def milestones_for(db: Database, user: User, two_person_delete: bool, access_view: bool = True) -> list[dict]:
    u, role = user.username, tier(user)
    retypes = _count(db, "username = ? AND action = 'retype'", (u,))
    streak_best = _longest_run(_verified_days(db, u))
    items = []
    if role in ("admin", "hr"):
        items.append({"id": "first_upload", "label": "First file locked", "earned": _first(db, "username = ? AND action = 'upload'",
                                                                                          (u,)), "progress": None})
    items.append({"id": "scan", "label": "Found in the scan", "earned": _scan_found_by_search(db, u), "progress": None})
    if role in ("admin", "hr"):
        items.append({"id": "types", "label": "Type checker", "earned": _nth(db, u, "retype", 10),
                      "progress": [min(retypes, 10), 10]})
    if role in ("admin", "hr") and user.can("audit.read"):
        items.append({"id": "chain", "label": "Chain keeper", "earned": _run_end(db, u, 7) if streak_best >= 7 else None,
                      "progress": [min(streak_best, 7), 7]})
    if role == "admin":
        items.append({"id": "sealed", "label": "Sealed", "earned": _first(db, "username = ? AND action = 'seal'", (u,)),
                      "progress": None})
        if two_person_delete:
            items.append({"id": "two_keys", "label": "Two keys",
                          "earned": _first(db, "username = ? AND action = 'delete_approve'", (u,)), "progress": None})
    if role == "employee" and access_view:
        items.append({"id": "watchful", "label": "Watchful",
                      "earned": _first(db, "username = ? AND action = 'access_view'", (u,)), "progress": None})
    for m in items:
        m["done"] = m["earned"] is not None
    return items


def _nth(db: Database, username: str, action: str, n: int) -> str | None:
    row = db.one("SELECT ts FROM audit_log WHERE username = ? AND action = ? ORDER BY id LIMIT 1 OFFSET ?",
                 (username, action, n - 1))
    return row["ts"] if row else None


def _longest_run(days: set[date]) -> int:
    best = run = 0
    prev: date | None = None
    for d in sorted(days):
        run = run + 1 if prev and d - prev == timedelta(days=1) else 1
        best, prev = max(best, run), d
    return best


def _run_end(db: Database, username: str, n: int) -> str | None:
    """When the first n-day verify run was completed."""
    days = sorted(_verified_days(db, username))
    run, prev = 0, None
    for d in days:
        run = run + 1 if prev and d - prev == timedelta(days=1) else 1
        prev = d
        if run >= n:
            return datetime(d.year, d.month, d.day, tzinfo=timezone.utc).isoformat(timespec="seconds")
    return None


def streak_for(db: Database, user: User, today: date) -> dict | None:
    if tier(user) == "employee" or not user.can("audit.read"):
        return None
    days = _verified_days(db, None)
    week = [today - timedelta(days=i) for i in range(6, -1, -1)]
    current = 0
    d = today if today in days else today - timedelta(days=1)
    while d in days:
        current, d = current + 1, d - timedelta(days=1)
    return {"days": [{"date": x.isoformat(), "on": x in days} for x in week], "current": current}


def compute(db: Database, user: User, *, watermark: bool, two_person_delete: bool, access_view: bool,
            now: datetime | None = None) -> dict:
    now = now or datetime.now(timezone.utc)
    tasks = tasks_for(db, user, watermark, access_view)
    return {
        "tasks": tasks,
        "done": sum(t["done"] for t in tasks),
        "total": len(tasks),
        "health": health_for(db, user, now),
        "milestones": milestones_for(db, user, two_person_delete, access_view),
        "streak": streak_for(db, user, now.date()),
    }
