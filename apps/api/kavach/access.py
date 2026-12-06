"""The company's role ladder and permission matrix: what each permission means and the rules that keep it safe.

Roles live in the `roles` table. `rank` orders them from lowest (employee) to highest; each company defines its own
ladder (employee, clerk, HR, HOD, director, ...) and which permissions each role holds. These rules apply to every
change, so nobody can grant themselves more than they already have.
"""
from __future__ import annotations

import json
import sqlite3

# (permission, group, what it allows). The order here is the order of the permission matrix in the web app.
PERMISSIONS: tuple[tuple[str, str, str], ...] = (
    ("doc.read", "Documents", "See the document list and search, inside the role's scope"),
    ("doc.view", "Documents", "Open a document to read it"),
    ("doc.download", "Documents", "Download a copy"),
    ("doc.upload", "Documents", "Upload documents for people in scope"),
    ("doc.retype", "Documents", "Correct a document's detected type"),
    ("doc.delete", "Documents", "Request and approve deletions (two-person rule)"),
    ("upload.request", "Requests", "Ask an employee in scope to upload documents"),
    ("audit.read", "Audit", "Read the audit log, verify and seal the chain"),
    ("audit.export", "Audit", "Export the audit log to Excel"),
    ("people.manage", "Administration", "Add employees and accounts at levels below their own"),
    ("roles.manage", "Administration", "Edit the role ladder and the permission matrix"),
    ("admin.manage", "Administration", "Company settings: search engine, retention, document types"),
)
KNOWN = frozenset(p for p, _, _ in PERMISSIONS)

# Company-wide powers: the audit log and the role ladder cover every department, so a role that holds them must
# also see every department. Otherwise a department-level role could read other departments' activity.
NEEDS_ALL_SCOPE = frozenset({"audit.read", "audit.export", "roles.manage", "admin.manage"})
# A role limited to its own documents can only read them. Employees upload through upload requests instead.
OWN_SCOPE_ALLOWED = frozenset({"doc.read", "doc.view", "doc.download"})
# Opening, downloading, retyping or deleting a document needs the document list first.
NEEDS_READ = frozenset({"doc.view", "doc.download", "doc.retype", "doc.delete"})
# At least one active account must keep these, so the company can never lock itself out.
KEEP_HELD = ("people.manage", "roles.manage")

# Fixed options per level ("approval rules"): an action the role holds can be set to need a ticket approved by
# someone higher on the ladder first, e.g. a clerk files documents only after HR or the HOD approves. Each approved
# ticket allows that one action once.
APPROVABLE: tuple[tuple[str, str], ...] = (
    ("doc.upload", "Upload a document for an employee"),
    ("doc.view", "Open a document"),
    ("doc.download", "Download a document"),
    ("doc.retype", "Change a document's type"),
    ("doc.search", "Search inside documents (one search per approval)"),
)
APPROVABLE_NAMES = frozenset(a for a, _ in APPROVABLE)
# The permission an approvable action needs. Searching is part of doc.read; the list itself never needs approval.
NEEDS_PERMISSION = {a: ("doc.read" if a == "doc.search" else a) for a in APPROVABLE_NAMES}


def effective_approvals(role_rules: str | None, person_rules: str | None, permissions: frozenset[str]) -> frozenset[str]:
    """A person's own approval rules (set from above) replace their role's; only actions they hold count."""
    rules = json.loads(person_rules) if person_rules is not None else json.loads(role_rules or "[]")
    return frozenset(a for a in rules if a in APPROVABLE_NAMES and NEEDS_PERMISSION[a] in permissions)
APPROVAL_DAYS = 7  # a ticket, pending or approved, lapses after this

PERM_VERSION = "2"


def problems(scope: str, permissions: set[str]) -> list[str]:
    """Why this scope + permission set is not allowed (empty when it is fine)."""
    out = []
    unknown = permissions - KNOWN
    if unknown:
        out.append(f"Unknown permissions: {', '.join(sorted(unknown))}")
    if scope != "all":
        bad = permissions & NEEDS_ALL_SCOPE
        if bad:
            out.append(f"{', '.join(sorted(bad))} cover the whole company, so the role must see all departments")
    if scope == "own":
        bad = permissions - OWN_SCOPE_ALLOWED - NEEDS_ALL_SCOPE - unknown
        if bad:
            out.append(f"A role that sees only its own documents cannot have {', '.join(sorted(bad))}")
    if permissions & NEEDS_READ and "doc.read" not in permissions:
        out.append("Opening, downloading, retyping or deleting documents needs doc.read")
    return out


def approval_problems(approvals: set[str], permissions: set[str]) -> list[str]:
    bad = approvals - APPROVABLE_NAMES
    if bad:
        return [f"These actions cannot need approval: {', '.join(sorted(bad))}"]
    missing = {a for a in approvals if NEEDS_PERMISSION[a] not in permissions}
    if missing:
        return [f"Tick the permission first: {', '.join(sorted(missing))}"]
    return []


def role_row(c: sqlite3.Connection, name: str) -> sqlite3.Row | None:
    return c.execute("SELECT * FROM roles WHERE name = ?", (name,)).fetchone()


def rank_of(c: sqlite3.Connection, name: str) -> int:
    row = role_row(c, name)
    return row["rank"] if row else -1


def can_assign(c: sqlite3.Connection, actor_role: str, actor_perms: frozenset[str], target_role: str) -> bool:
    """A manager gives out roles below their own level. Holders of roles.manage may also give out their own level
    (e.g. a second administrator for the two-person delete rule)."""
    mine, theirs = rank_of(c, actor_role), rank_of(c, target_role)
    return theirs < mine or (theirs == mine and "roles.manage" in actor_perms)


def all_roles(c: sqlite3.Connection) -> list[dict]:
    rows = c.execute(
        "SELECT r.*, (SELECT COUNT(*) FROM users u WHERE u.role = r.name AND u.active = 1) AS members"
        " FROM roles r ORDER BY r.rank, r.name").fetchall()
    return [role_json(r) for r in rows]


def role_json(r: sqlite3.Row) -> dict:
    d = {"name": r["name"], "label": r["label"] or r["name"], "rank": r["rank"], "search_scope": r["search_scope"],
         "description": r["description"] or "", "permissions": sorted(json.loads(r["permissions"])),
         "approvals": sorted(json.loads(r["approvals"] or "[]"))}
    if "members" in r.keys():
        d["members"] = r["members"]
    return d


def lockout_problem(c: sqlite3.Connection) -> str | None:
    """Checked inside the transaction after any role or account change: rolled back when it returns a message."""
    rows = c.execute("SELECT r.permissions FROM users u JOIN roles r ON r.name = u.role WHERE u.active = 1").fetchall()
    held = set().union(*(json.loads(r["permissions"]) for r in rows)) if rows else set()
    missing = [p for p in KEEP_HELD if p not in held]
    if rows and missing:
        return f"At least one active account must keep {' and '.join(missing)}, or nobody could manage Kavach"
    return None


def upgrade(c: sqlite3.Connection, ladder: list[dict], fresh: bool) -> None:
    """Give older installs the ladder and the finer permissions, once (tracked in app_settings.perm_version).

    Before v2, doc.read also allowed opening and downloading, and admin.manage covered people and roles. Each role
    keeps exactly what it could do before: nobody gains or loses access in the upgrade."""
    by_name = {r["name"]: r for r in ladder}
    scope_rank = {"own": 10, "dept": 30, "all": 100}
    for r in c.execute("SELECT name, search_scope FROM roles WHERE rank IS NULL").fetchall():
        tpl = by_name.get(r["name"], {})
        c.execute("UPDATE roles SET rank = ?, label = COALESCE(label, ?) WHERE name = ?",
                  (tpl.get("rank", scope_rank[r["search_scope"]]), tpl.get("label", r["name"].title()), r["name"]))
    done = c.execute("SELECT value FROM app_settings WHERE key = 'perm_version'").fetchone()
    if done and done["value"] >= PERM_VERSION:
        return
    if not fresh:
        for r in c.execute("SELECT name, permissions FROM roles").fetchall():
            p = set(json.loads(r["permissions"]))
            if "doc.read" in p:
                p |= {"doc.view", "doc.download"}
            if "doc.upload" in p:
                p.add("upload.request")
            if "audit.read" in p:
                p.add("audit.export")
            if "admin.manage" in p:
                p |= {"people.manage", "roles.manage"}
            c.execute("UPDATE roles SET permissions = ? WHERE name = ?", (json.dumps(sorted(p)), r["name"]))
    c.execute("INSERT OR REPLACE INTO app_settings VALUES ('perm_version', ?)", (PERM_VERSION,))
