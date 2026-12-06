"""Seed roles and types from config/*.json (always, INSERT OR IGNORE).

Demo mode only (VAQARD_SEED_DEMO=1): fictional company, people and documents on first start. Production installs
start empty and the first admin is created through the setup screen (POST /api/setup).
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from . import access
from .auth import hash_password
from .db import Database

CONFIG_DIR = Path(__file__).resolve().parents[1] / "config"
SAMPLES_DIR = Path(__file__).resolve().parents[1] / "samples"

DEMO_PASSWORD = os.environ.get("VAQARD_DEMO_PASSWORD", "kavach123")

# Fictional people for the demo (playbook: fictional sample data).
EMPLOYEES = [
    ("EMP0142", "Riya Sharma", "Operations"),
    ("EMP0118", "Kunal Desai", "Operations"),
    ("EMP0175", "Meera Iyer", "Operations"),
    ("EMP0207", "Arjun Mehta", "Finance"),
    ("EMP0231", "Sneha Patel", "Finance"),
    ("EMP0301", "Vikram Rao", "HR"),
    ("EMP0302", "Nisha Joshi", "HR"),
    ("EMP0001", "Asha Admin", "IT"),
    ("EMP0002", "Rohan Admin", "IT"),
]

DEMO_COMPANY = "Orion BPO Services Pvt Ltd (fictional)"

# Shown on the sign-in screen in demo mode only.
DEMO_LOGINS = [
    {"username": "emp.riya", "label": "Employee", "hint": "Riya · Operations"},
    {"username": "hr.ops", "label": "HR", "hint": "HR · Operations"},
    {"username": "admin", "label": "Admin", "hint": "Full access + audit"},
    {"username": "hr.fin", "label": "HR", "hint": "HR · Finance"},
    {"username": "admin2", "label": "Admin", "hint": "Second admin (two-person delete)"},
]

USERS = [
    # username, name, role, department, employee_id
    ("emp.riya", "Riya Sharma", "employee", "Operations", "EMP0142"),
    ("emp.arjun", "Arjun Mehta", "employee", "Finance", "EMP0207"),
    ("hr.ops", "Vikram Rao", "hr", "Operations", "EMP0301"),
    ("hr.fin", "Nisha Joshi", "hr", "Finance", "EMP0302"),
    ("admin", "Asha Admin", "admin", "IT", "EMP0001"),
    ("admin2", "Rohan Admin", "admin", "IT", "EMP0002"),
]

# filename → owner employee id. 10 documents, 4 of them scans (*.scan.pdf / *.png).
SAMPLE_OWNERS = {
    "offer_EMP0142.scan.pdf": "EMP0142",
    "aadhaar_EMP0207_finance_id.png": "EMP0207",
    "appraisal_EMP0118_2026.scan.pdf": "EMP0118",
    "relieving_EMP0175.scan.pdf": "EMP0175",
    "payslip_EMP0142_oct2026.pdf": "EMP0142",
    "payslip_EMP0231_oct2026.pdf": "EMP0231",
    "bank_details_EMP0207.pdf": "EMP0207",
    "appointment_EMP0118.docx": "EMP0118",
    "appraisal_EMP0231_2026.pdf": "EMP0231",
    "leave_policy_operations.txt": "EMP0301",
}


# Demo only: the fictional company has an administrator role at the top of the ladder.
DEMO_TOP_ROLE = {"name": "admin", "label": "Administrator", "rank": 100, "search_scope": "all",
                 "description": "Full access, audit and company settings.", "permissions": sorted(access.KNOWN)}


def _insert_role(c, r: dict) -> None:
    c.execute("INSERT OR IGNORE INTO roles (name, search_scope, permissions, rank, label, description, approvals)"
              " VALUES (?,?,?,?,?,?,?)", (r["name"], r["search_scope"], json.dumps(sorted(r["permissions"])), r["rank"],
                                          r["label"], r.get("description", ""), json.dumps(r.get("approvals", []))))


def seed_config(db: Database) -> None:
    roles = json.loads((CONFIG_DIR / "roles.json").read_text())["roles"]
    types = json.loads((CONFIG_DIR / "doc_types.json").read_text())["types"]
    with db.tx() as c:
        fresh = c.execute("SELECT 1 FROM roles LIMIT 1").fetchone() is None
        if fresh:  # an existing install keeps its own ladder; new template roles are not pushed into it
            for r in roles:
                _insert_role(c, r)
        access.upgrade(c, roles, fresh)
        for t in types:
            c.execute("INSERT OR IGNORE INTO doc_types (name, keywords) VALUES (?,?)",
                      (t["name"], json.dumps([k.lower() for k in t["keywords"]])))


def seed_people(db: Database) -> bool:
    if db.one("SELECT 1 FROM users LIMIT 1"):
        return False
    pw = hash_password(DEMO_PASSWORD)
    with db.tx() as c:
        _insert_role(c, DEMO_TOP_ROLE)
        c.execute("INSERT OR IGNORE INTO app_settings VALUES ('company', ?)", (DEMO_COMPANY,))
        c.executemany("INSERT OR IGNORE INTO employees VALUES (?,?,?)", EMPLOYEES)
        for u in USERS:
            c.execute("INSERT INTO users (username, name, password_hash, role, department, employee_id)"
                      " VALUES (?,?,?,?,?,?)", (u[0], u[1], pw, u[2], u[3], u[4]))
    return True
