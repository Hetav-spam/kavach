"""SQLite storage: metadata, roles, FTS5 full-text index, append-only audit log.

One connection guarded by a lock: one container per company, and SQLite serialises writes anyway.
"""
from __future__ import annotations

import sqlite3
import threading
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

SCHEMA = """
PRAGMA journal_mode=WAL;
PRAGMA foreign_keys=ON;

-- Roles live in a table, not in code: a new role is one row.
CREATE TABLE IF NOT EXISTS roles (
    name TEXT PRIMARY KEY,
    search_scope TEXT NOT NULL CHECK (search_scope IN ('own','dept','all')),
    permissions TEXT NOT NULL            -- JSON array of permission strings
);

CREATE TABLE IF NOT EXISTS employees (
    employee_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS users (
    username TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL REFERENCES roles(name),
    department TEXT NOT NULL,
    employee_id TEXT REFERENCES employees(employee_id)
);

-- Company-level settings (company name, ...): key/value.
CREATE TABLE IF NOT EXISTS app_settings (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS doc_types (
    name TEXT PRIMARY KEY,
    keywords TEXT NOT NULL                -- JSON array, lower-case
);

CREATE TABLE IF NOT EXISTS documents (
    id TEXT PRIMARY KEY,
    filename TEXT NOT NULL,
    mime TEXT NOT NULL,
    size INTEGER NOT NULL,
    doc_type TEXT NOT NULL,
    type_source TEXT NOT NULL,
    type_confidence REAL NOT NULL DEFAULT 0,
    department TEXT NOT NULL,
    owner_employee_id TEXT NOT NULL REFERENCES employees(employee_id),
    is_scan INTEGER NOT NULL DEFAULT 0,
    ocr_chars INTEGER NOT NULL DEFAULT 0,
    wrapped_key BLOB NOT NULL,            -- per-file key, wrapped by ML-KEM-768 + X25519
    cipher_sha3 TEXT NOT NULL,            -- SHA3-256 of the stored ciphertext
    uploaded_by TEXT NOT NULL,
    created_at TEXT NOT NULL,
    expires_at TEXT
);
CREATE INDEX IF NOT EXISTS idx_documents_scope ON documents(department, owner_employee_id);

CREATE VIRTUAL TABLE IF NOT EXISTS docs_fts USING fts5(
    doc_id UNINDEXED, filename, content, tokenize = 'unicode61 remove_diacritics 2'
);

CREATE TABLE IF NOT EXISTS delete_requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    doc_id TEXT NOT NULL,
    doc_name TEXT NOT NULL,
    requested_by TEXT NOT NULL,
    reason TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','approved','rejected')),
    decided_by TEXT,
    created_at TEXT NOT NULL,
    decided_at TEXT
);

-- HR asks one employee to upload documents. Employees can upload only against an open, unexpired request
-- for their own record; the upload fulfils it.
CREATE TABLE IF NOT EXISTS upload_requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id TEXT NOT NULL REFERENCES employees(employee_id),
    doc_type TEXT,                         -- what HR asked for (optional); the upload is filed as this type
    note TEXT NOT NULL DEFAULT '',
    requested_by TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open','fulfilled','cancelled')),
    created_at TEXT NOT NULL,
    expires_at TEXT NOT NULL,
    doc_id TEXT,
    closed_by TEXT,
    closed_at TEXT
);
CREATE INDEX IF NOT EXISTS idx_upload_requests_emp ON upload_requests(employee_id, status);

-- Approval tickets: a role whose approval rules cover an action asks someone higher on the ladder first.
-- An approved ticket allows that one action once (status 'used' after it).
CREATE TABLE IF NOT EXISTS approval_requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    requester TEXT NOT NULL,
    action TEXT NOT NULL,                  -- doc.upload | doc.view | doc.download | doc.retype
    doc_id TEXT,                           -- view, download, retype
    employee_id TEXT,                      -- upload: whose record
    department TEXT NOT NULL,              -- of the document or employee: approvers must cover it
    reason TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','approved','rejected','used','cancelled')),
    decided_by TEXT,
    decided_at TEXT,
    created_at TEXT NOT NULL,
    expires_at TEXT NOT NULL,
    used_at TEXT
);
CREATE INDEX IF NOT EXISTS idx_approval_requests ON approval_requests(requester, action, status);

-- Email one-time codes (VAQARD_FEATURES=email_otp): a pending sign-in waiting for the code sent to the user's email.
CREATE TABLE IF NOT EXISTS login_challenges (
    id TEXT PRIMARY KEY,                  -- random, given to the browser; the code itself is stored only as a hash
    username TEXT NOT NULL,
    code_hash TEXT NOT NULL,
    device_hash TEXT NOT NULL,
    created_at TEXT NOT NULL,
    expires_at TEXT NOT NULL,
    attempts INTEGER NOT NULL DEFAULT 0,
    sends INTEGER NOT NULL DEFAULT 1,
    last_sent_at TEXT NOT NULL
);

-- Browsers that passed an email code. Trust ends with the account's token_version (password change, reset,
-- sign out everywhere, access change) or after TRUST_DAYS.
CREATE TABLE IF NOT EXISTS trusted_devices (
    username TEXT NOT NULL,
    device_hash TEXT NOT NULL,
    token_version INTEGER NOT NULL,
    created_at TEXT NOT NULL,
    PRIMARY KEY (username, device_hash)
);

-- Append-only audit log, hash-chained with SHA3-256.
CREATE TABLE IF NOT EXISTS audit_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts TEXT NOT NULL,
    username TEXT NOT NULL,
    role TEXT NOT NULL,
    action TEXT NOT NULL,
    doc_id TEXT,
    doc_name TEXT,
    detail TEXT NOT NULL DEFAULT '',
    prev_hash TEXT NOT NULL,
    hash TEXT NOT NULL
);
CREATE TRIGGER IF NOT EXISTS audit_no_update BEFORE UPDATE ON audit_log
BEGIN SELECT RAISE(ABORT, 'audit log is append-only: UPDATE blocked'); END;
CREATE TRIGGER IF NOT EXISTS audit_no_delete BEFORE DELETE ON audit_log
BEGIN SELECT RAISE(ABORT, 'audit log is append-only: DELETE blocked'); END;

-- Signed checkpoints over the chain head (ML-DSA-65). Also append-only.
CREATE TABLE IF NOT EXISTS audit_checkpoints (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    upto_id INTEGER NOT NULL,
    chain_hash TEXT NOT NULL,
    ts TEXT NOT NULL,
    signature BLOB NOT NULL
);
CREATE TRIGGER IF NOT EXISTS ckpt_no_update BEFORE UPDATE ON audit_checkpoints
BEGIN SELECT RAISE(ABORT, 'checkpoints are append-only'); END;
CREATE TRIGGER IF NOT EXISTS ckpt_no_delete BEFORE DELETE ON audit_checkpoints
BEGIN SELECT RAISE(ABORT, 'checkpoints are append-only'); END;
"""


class Database:
    def __init__(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(path, check_same_thread=False, isolation_level=None)
        self.conn.row_factory = sqlite3.Row
        self.lock = threading.RLock()
        with self.lock:
            self.conn.executescript(SCHEMA)
            self._migrate()

    # Columns added after v1. ALTER TABLE ADD COLUMN is idempotent here because we check first.
    _USER_COLUMNS = {
        "active": "INTEGER NOT NULL DEFAULT 1",
        "token_version": "INTEGER NOT NULL DEFAULT 0",       # bumped on password change / sign out everywhere
        "must_change_password": "INTEGER NOT NULL DEFAULT 0",  # set when an admin creates or resets the account
        "failed_logins": "INTEGER NOT NULL DEFAULT 0",
        "locked_until": "TEXT",
        "created_at": "TEXT",
        "email": "TEXT",                                      # where sign-in codes go (VAQARD_FEATURES=email_otp)
        "approvals_override": "TEXT",  # JSON list replacing the role's approval rules for this person; NULL = role's
        "totp_secret": "TEXT",                                # two-factor (totp.py): sealed authenticator secret
        "totp_pending": "TEXT",                               # sealed secret shown at enrolment, not yet confirmed
        "totp_last_step": "INTEGER NOT NULL DEFAULT 0",       # last accepted 30 s step: a code works once
        "totp_backup": "TEXT",                                # JSON list of HMAC hashes of unused backup codes
    }

    # The role ladder (access.py): rank orders roles from lowest to highest; label is the name people see.
    _ROLE_COLUMNS = {"rank": "INTEGER", "label": "TEXT", "description": "TEXT",
                     "approvals": "TEXT"}  # JSON list: actions this role may do only with an approved ticket

    def _migrate(self) -> None:
        for table, columns in (("users", self._USER_COLUMNS), ("roles", self._ROLE_COLUMNS)):
            have = {r["name"] for r in self.conn.execute(f"PRAGMA table_info({table})")}
            for name, ddl in columns.items():
                if name not in have:
                    self.conn.execute(f"ALTER TABLE {table} ADD COLUMN {name} {ddl}")

    @contextmanager
    def tx(self) -> Iterator[sqlite3.Connection]:
        with self.lock:
            self.conn.execute("BEGIN IMMEDIATE")
            try:
                yield self.conn
                self.conn.execute("COMMIT")
            except BaseException:
                self.conn.execute("ROLLBACK")
                raise

    def one(self, sql: str, params: tuple = ()) -> sqlite3.Row | None:
        with self.lock:
            return self.conn.execute(sql, params).fetchone()

    def all(self, sql: str, params: tuple = ()) -> list[sqlite3.Row]:
        with self.lock:
            return self.conn.execute(sql, params).fetchall()
