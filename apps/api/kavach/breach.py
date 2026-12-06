"""72-hour breach kit (KAVACH_FEATURES=breach_kit).

An admin opens an incident (when it was discovered, the window it covers, suspect accounts and/or documents). Kavach
pulls the timeline from the hash-chained audit log, works out which documents and which people are affected, checks
the chain, and builds one Word file with everything the company has to send:

* DPDP Rules 2025: the intimation to the Data Protection Board "without delay", the detailed report within 72 hours
  of becoming aware (events and circumstances, mitigation, findings on the person responsible, remedial measures,
  report on intimations to the people affected), and a notice for each affected person (what happened, likely
  consequences, mitigation, steps they can take, who to contact).
* CERT-In Directions (2022): the fields of the 6-hour incident report.

The kit drafts; the company reviews and sends. Kavach is the company's processor: the company is the Data Fiduciary.
"""
from __future__ import annotations

import hashlib
import io
import json
from datetime import datetime, timedelta, timezone
from typing import Callable

from fastapi import Depends, FastAPI, HTTPException, Response
from pydantic import BaseModel, Field

from .audit import AuditLog
from .db import Database

SCHEMA = """
CREATE TABLE IF NOT EXISTS incidents (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    title         TEXT NOT NULL,
    status        TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open','closed')),
    discovered_at TEXT NOT NULL,
    started_at    TEXT NOT NULL,
    ended_at      TEXT NOT NULL,
    description   TEXT NOT NULL DEFAULT '',
    suspects      TEXT NOT NULL DEFAULT '[]',
    doc_ids       TEXT NOT NULL DEFAULT '[]',
    mitigation    TEXT NOT NULL DEFAULT '',
    findings      TEXT NOT NULL DEFAULT '',
    remedial      TEXT NOT NULL DEFAULT '',
    contact       TEXT NOT NULL DEFAULT '',
    created_by    TEXT NOT NULL,
    created_at    TEXT NOT NULL
);
"""
BOARD_HOURS = 72
CERT_IN_HOURS = 6
TIMELINE_CAP = 2000
TIMELINE_ACTIONS = ("view", "download", "view_denied", "download_denied", "denied", "search", "upload", "retype",
                    "alert", "tamper_detected", "delete_request", "delete_approve", "purge", "login", "login_failed")


def _utc(raw: str) -> str:
    try:
        ts = datetime.fromisoformat(raw.replace("Z", "+00:00"))
    except ValueError:
        raise HTTPException(422, f"Not a date and time: {raw[:40]}")
    if ts.tzinfo is None:
        ts = ts.replace(tzinfo=timezone.utc)
    return ts.astimezone(timezone.utc).isoformat(timespec="seconds")


class IncidentBody(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    discovered_at: str = Field(max_length=40)
    started_at: str = Field(max_length=40)
    ended_at: str | None = Field(None, max_length=40)
    description: str = Field("", max_length=4000)
    suspects: list[str] = Field(default_factory=list, max_length=50)
    doc_ids: list[str] = Field(default_factory=list, max_length=500)
    contact: str = Field("", max_length=300)


class IncidentPatch(BaseModel):
    status: str | None = Field(None, pattern="^(open|closed)$")
    description: str | None = Field(None, max_length=4000)
    mitigation: str | None = Field(None, max_length=4000)
    findings: str | None = Field(None, max_length=4000)
    remedial: str | None = Field(None, max_length=4000)
    contact: str | None = Field(None, max_length=300)


class BreachKit:
    def __init__(self, db: Database, audit: AuditLog, company: Callable[[], str]):
        self.db, self.audit, self.company = db, audit, company
        with db.lock:
            db.conn.executescript(SCHEMA)

    def create(self, body: IncidentBody, by: str) -> dict:
        now = datetime.now(timezone.utc).isoformat(timespec="seconds")
        discovered, started = _utc(body.discovered_at), _utc(body.started_at)
        ended = _utc(body.ended_at) if body.ended_at else now
        if not started <= ended:
            raise HTTPException(422, "The window must start before it ends")
        with self.db.tx() as c:
            new_id = c.execute(
                "INSERT INTO incidents (title, discovered_at, started_at, ended_at, description, suspects, doc_ids,"
                " contact, created_by, created_at) VALUES (?,?,?,?,?,?,?,?,?,?)",
                (body.title.strip(), discovered, started, ended, body.description.strip(),
                 json.dumps(sorted({s.strip() for s in body.suspects if s.strip()})),
                 json.dumps(sorted({d.strip() for d in body.doc_ids if d.strip()})), body.contact.strip(), by, now),
            ).lastrowid
        return self.get(int(new_id))

    def update(self, incident_id: int, patch: IncidentPatch) -> dict:
        fields = {k: v.strip() for k, v in patch.model_dump(exclude_none=True).items()}
        if fields:
            sets = ", ".join(f"{k} = ?" for k in fields)
            with self.db.tx() as c:
                c.execute(f"UPDATE incidents SET {sets} WHERE id = ?", (*fields.values(), incident_id))
        return self.get(incident_id)

    def list(self) -> list[dict]:
        return [self._summary(dict(r)) for r in self.db.all("SELECT * FROM incidents ORDER BY id DESC")]

    def _row(self, incident_id: int) -> dict:
        row = self.db.one("SELECT * FROM incidents WHERE id = ?", (incident_id,))
        if row is None:
            raise HTTPException(404, "Incident not found")
        return dict(row)

    @staticmethod
    def _summary(row: dict) -> dict:
        row["suspects"], row["doc_ids"] = json.loads(row["suspects"]), json.loads(row["doc_ids"])
        found = datetime.fromisoformat(row["discovered_at"])
        now = datetime.now(timezone.utc)
        row["board_deadline"] = (found + timedelta(hours=BOARD_HOURS)).isoformat(timespec="seconds")
        row["cert_in_deadline"] = (found + timedelta(hours=CERT_IN_HOURS)).isoformat(timespec="seconds")
        row["hours_left"] = round((found + timedelta(hours=BOARD_HOURS) - now).total_seconds() / 3600, 1)
        return row

    def get(self, incident_id: int) -> dict:
        row = self._summary(self._row(incident_id))
        timeline = self.timeline(row)
        row["timeline"] = timeline
        row["documents"], row["people"] = self.affected(row, timeline)
        return row

    def timeline(self, row: dict) -> list[dict]:
        acts = ",".join("?" * len(TIMELINE_ACTIONS))
        sql = f"SELECT * FROM audit_log WHERE ts >= ? AND ts <= ? AND action IN ({acts})"
        params: tuple = (row["started_at"], row["ended_at"], *TIMELINE_ACTIONS)
        who, docs = row["suspects"], row["doc_ids"]
        if who or docs:
            parts = []
            if who:
                parts.append(f"username IN ({','.join('?' * len(who))})")
                params += tuple(who)
            if docs:
                parts.append(f"doc_id IN ({','.join('?' * len(docs))})")
                params += tuple(docs)
            sql += f" AND ({' OR '.join(parts)})"
        return [dict(r) for r in self.db.all(f"{sql} ORDER BY id LIMIT {TIMELINE_CAP}", params)]

    def affected(self, row: dict, timeline: list[dict]) -> tuple[list[dict], list[dict]]:
        ids = {e["doc_id"] for e in timeline if e["action"] in ("view", "download") and e["doc_id"]}
        ids |= set(row["doc_ids"])
        if not ids:
            return [], []
        marks = ",".join("?" * len(ids))
        docs = [dict(r) for r in self.db.all(
            f"SELECT d.id, d.filename, d.doc_type, d.department, d.owner_employee_id, e.name owner_name"
            f" FROM documents d LEFT JOIN employees e ON e.employee_id = d.owner_employee_id WHERE d.id IN ({marks})"
            " ORDER BY e.name, d.filename", tuple(ids))]
        for d in docs:
            d["copies_out"] = sum(1 for e in timeline if e["doc_id"] == d["id"] and e["action"] in ("view", "download"))
        people: dict[str, dict] = {}
        for d in docs:
            p = people.setdefault(d["owner_employee_id"], {"employee_id": d["owner_employee_id"],
                                                           "name": d["owner_name"] or d["owner_employee_id"],
                                                           "email": None, "documents": []})
            p["documents"].append(f"{d['filename']} ({d['doc_type']})")
        for r in self.db.all(f"SELECT employee_id, email FROM users WHERE employee_id IN "
                             f"({','.join('?' * len(people))}) AND email IS NOT NULL AND email != ''",
                             tuple(people)):
            people[r["employee_id"]]["email"] = r["email"]
        return docs, sorted(people.values(), key=lambda p: p["name"])

    # ---- the Word file -------------------------------------------------------------------------------------------
    def report(self, incident_id: int, by: str) -> tuple[bytes, str]:
        from docx import Document
        from docx.shared import Pt

        inc = self.get(incident_id)
        chain = self.audit.verify()
        tl_hash = hashlib.sha3_256(json.dumps([e["hash"] for e in inc["timeline"]]).encode()).hexdigest()
        company = self.company() or "the company"
        contact = inc["contact"] or "[name, role, email and phone of the person who can answer questions]"
        nature = inc["description"] or "[what happened, how it was found]"
        n_docs, n_people = len(inc["documents"]), len(inc["people"])
        doc = Document()
        doc.styles["Normal"].font.size = Pt(10)
        doc.add_heading(f"Personal data breach kit: {inc['title']}", 0)
        doc.add_paragraph(f"{company} · incident #{inc['id']} · drafted by Kavach for {by} at "
                          f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC. DRAFT: review every section before "
                          "sending. Text in [brackets] must be completed by the company.")

        def table(rows: list[list[str]], head: list[str] | None = None) -> None:
            t = doc.add_table(rows=0, cols=len(rows[0] if rows else head or [""]))
            t.style = "Table Grid"
            for i, r in enumerate(([head] if head else []) + rows):
                cells = t.add_row().cells
                for c, v in zip(cells, r):
                    c.text = str(v if v is not None else "")
                    if head and i == 0:
                        c.paragraphs[0].runs[0].bold = True

        doc.add_heading("1. Summary and deadlines", 1)
        table([["Became aware", inc["discovered_at"]], ["Window examined", f"{inc['started_at']} to {inc['ended_at']}"],
               ["CERT-In report due (6 h)", inc["cert_in_deadline"]],
               ["Board detailed report due (72 h)", f"{inc['board_deadline']} ({inc['hours_left']} h left at drafting)"],
               ["Suspect accounts", ", ".join(inc["suspects"]) or "none named (all activity in the window)"],
               ["Documents affected", str(n_docs)], ["People affected", str(n_people)],
               ["Audit chain", "verified intact" if chain["ok"] else f"BROKEN at entry {chain['broken_at']}"]])

        doc.add_heading("2. Intimation to the Data Protection Board (without delay)", 1)
        doc.add_paragraph(f"Data Fiduciary: {company}. Contact: {contact}.")
        doc.add_paragraph(f"Description of the breach: {nature} Nature: unauthorised access to or disclosure of "
                          f"employee documents held in Kavach. Extent: {n_docs} document(s) of {n_people} person(s). "
                          f"Timing: between {inc['started_at']} and {inc['ended_at']}; became aware at "
                          f"{inc['discovered_at']}. Location: the company's Kavach server.")
        doc.add_paragraph("Likely impact: [identity misuse, financial loss, distress; depends on the document "
                          "types listed in section 6].")

        doc.add_heading("3. Detailed report to the Board (within 72 hours)", 1)
        for label, value in (
            ("Events and circumstances leading to the breach", nature + " The timeline in section 5 is taken from "
             "Kavach's tamper-evident audit log."),
            ("Measures taken or proposed to mitigate the risk", inc["mitigation"] or "[e.g. accounts suspended, "
             "sessions revoked, passwords reset, decoy files planted]"),
            ("Findings regarding the person who caused the breach", inc["findings"] or
             ("Activity of: " + ", ".join(inc["suspects"]) if inc["suspects"] else "[findings]")),
            ("Remedial measures to prevent recurrence", inc["remedial"] or "[e.g. role scope narrowed, approvals "
             "added, training]"),
            ("Report on intimations to affected Data Principals", f"{n_people} person(s) to be notified; drafts in "
             "section 6. [Date and channel each notice was sent]"),
        ):
            doc.add_paragraph(label, style="Heading 3")
            doc.add_paragraph(value)

        doc.add_heading("4. CERT-In incident report (within 6 hours)", 1)
        table([["Organisation", company], ["Point of contact", contact],
               ["Type of incident", "Unauthorised access to systems/data; data breach / data leak"],
               ["Time of occurrence", inc["started_at"]], ["Time of detection", inc["discovered_at"]],
               ["Affected system", "Kavach encrypted HR document vault (one server, India)"],
               ["Information affected", f"{n_docs} employee document(s)"],
               ["Actions taken", inc["mitigation"] or "[actions]"],
               ["Logs", "Kept in the hash-chained audit log; retained ≥ 180 days as the Directions require"]])
        doc.add_paragraph("Send to incident@cert-in.org.in using CERT-In's incident reporting form.")

        doc.add_heading("5. Timeline from the audit log", 1)
        rows = [[e["id"], e["ts"], e["username"], e["action"], e["doc_name"] or "", (e["detail"] or "")[:120]]
                for e in inc["timeline"]]
        if rows:
            table(rows, ["#", "When (UTC)", "Account", "Action", "Document", "Detail"])
        else:
            doc.add_paragraph("No matching audit entries in the window.")
        if len(rows) >= TIMELINE_CAP:
            doc.add_paragraph(f"Only the first {TIMELINE_CAP} entries are shown; narrow the window for the rest.")

        doc.add_heading("6. Affected people and their notices", 1)
        if inc["documents"]:
            table([[d["owner_name"] or d["owner_employee_id"], d["filename"], d["doc_type"], d["copies_out"]]
                   for d in inc["documents"]], ["Person", "Document", "Type", "Copies opened in window"])
        for p in inc["people"]:
            doc.add_paragraph(f"Notice to {p['name']} ({p['email'] or 'email: [registered contact]'})",
                              style="Heading 3")
            doc.add_paragraph(
                f"Dear {p['name']},\n\nWe are writing to tell you about a personal data breach at {company}. "
                f"What happened: {nature} It took place between {inc['started_at']} and {inc['ended_at']} (UTC) on "
                f"our HR document system. Your records involved: {'; '.join(p['documents'])}.\n"
                "Likely consequences: [for example misuse of identity details for fraud].\n"
                f"What we have done: {inc['mitigation'] or '[measures taken]'}.\n"
                "What you can do: watch for unexpected messages or calls asking for OTPs or bank details, do not share "
                "OTPs, check your bank and credit statements, and [lock your Aadhaar biometrics in mAadhaar if your "
                "Aadhaar was involved].\n"
                f"Questions: {contact}.\n")

        doc.add_heading("7. Evidence", 1)
        doc.add_paragraph(f"Audit chain verification: {'intact' if chain['ok'] else 'BROKEN'}; {chain['checked']} "
                          f"entries checked ({chain['hash_alg']}), {len(chain['checkpoints'])} signed checkpoint(s) "
                          f"(ML-DSA-65), all valid: {all(c['valid'] for c in chain['checkpoints'])}.")
        doc.add_paragraph(f"Fingerprint of the {len(rows)} timeline entries (SHA3-256 over their chain hashes): "
                          f"{tl_hash}. Anyone with the audit log can recompute it.")
        out = io.BytesIO()
        doc.save(out)
        return out.getvalue(), tl_hash


def routes(app: FastAPI, kit: BreachKit, audit: AuditLog, require: Callable, feature: Callable) -> None:
    on = [Depends(feature("breach_kit"))]
    admin = require("admin.manage")

    @app.get("/api/incidents", dependencies=on)
    def incidents(user=Depends(admin)):
        return kit.list()

    @app.post("/api/incidents", status_code=201, dependencies=on)
    def create_incident(body: IncidentBody, user=Depends(admin)):
        inc = kit.create(body, user.username)
        audit.record(user.username, user.role, "incident_open",
                     detail=f"incident #{inc['id']}: {inc['title'][:120]}; {len(inc['documents'])} docs,"
                            f" {len(inc['people'])} people")
        return inc

    @app.get("/api/incidents/{incident_id}", dependencies=on)
    def incident(incident_id: int, user=Depends(admin)):
        return kit.get(incident_id)

    @app.patch("/api/incidents/{incident_id}", dependencies=on)
    def update_incident(incident_id: int, body: IncidentPatch, user=Depends(admin)):
        kit._row(incident_id)
        inc = kit.update(incident_id, body)
        audit.record(user.username, user.role, "incident_update",
                     detail=f"incident #{incident_id}: {', '.join(body.model_dump(exclude_none=True)) or 'no change'}")
        return inc

    @app.get("/api/incidents/{incident_id}/report.docx", dependencies=on)
    def incident_report(incident_id: int, user=Depends(admin)):
        data, fingerprint = kit.report(incident_id, user.username)
        audit.record(user.username, user.role, "breach_report",
                     detail=f"incident #{incident_id} kit downloaded; timeline sha3={fingerprint[:16]}")
        return Response(content=data, headers={"Content-Disposition":
                                               f'attachment; filename="kavach-breach-kit-{incident_id}.docx"'},
                        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document")
