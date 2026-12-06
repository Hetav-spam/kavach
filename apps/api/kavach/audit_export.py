"""Audit log export to Excel (.xlsx): one row per audit entry, same columns as the Audit page.

Read-only: it pages through AuditLog.list(), so the log itself is never touched. Cells are always written as text,
so a value such as a search query starting with "=" can never run as a formula in Excel (CSV/formula injection).
"""
from __future__ import annotations

import io

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from .audit import AuditLog

COLUMNS = [("#", 8), ("When (UTC)", 22), ("Who", 16), ("Role", 10), ("Action", 18), ("File", 36),
           ("Outcome", 10), ("Detail", 60), ("Hash", 20)]
PAGE = 500
MAX_ROWS = 100_000


def outcome_of(action: str, detail: str | None) -> str:
    """Allowed / Denied for file access, as on the Audit page; blank for other actions."""
    if action.endswith("denied") or (detail or "").lower().startswith("denied"):
        return "Denied"
    if action in ("view", "download"):
        return "Allowed"
    return ""


def _text(ws, row: int, col: int, value) -> None:
    cell = ws.cell(row=row, column=col, value="" if value is None else str(value))
    cell.data_type = "s"  # never a formula, whatever the text starts with


def build_xlsx(audit: AuditLog, *, action: str | None, outcome: str | None, company: str, exported_by: str,
               exported_at: str, chain: dict) -> tuple[bytes, int]:
    wb = Workbook()
    ws = wb.active
    ws.title = "Audit log"
    head_fill = PatternFill("solid", fgColor="0E2A5C")
    for i, (name, width) in enumerate(COLUMNS, start=1):
        c = ws.cell(row=1, column=i, value=name)
        c.font, c.fill = Font(bold=True, color="FFFFFF"), head_fill
        ws.column_dimensions[get_column_letter(i)].width = width
    denied_fill = PatternFill("solid", fgColor="FDECEA")

    row, offset = 2, 0
    while offset < MAX_ROWS:
        _, entries = audit.list(PAGE, offset, action, outcome)
        if not entries:
            break
        for e in entries:
            result = outcome_of(e["action"], e["detail"])
            values = [e["id"], e["ts"], e["username"], e["role"], e["action"], e["doc_name"] or e["doc_id"] or "",
                      result, e["detail"], e["hash"]]
            for col, v in enumerate(values, start=1):
                if col == 1:
                    ws.cell(row=row, column=1, value=int(v))
                else:
                    _text(ws, row, col, v)
            if result == "Denied":
                for col in range(1, len(COLUMNS) + 1):
                    ws.cell(row=row, column=col).fill = denied_fill
            row += 1
        offset += PAGE
    count = row - 2
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(COLUMNS))}{max(row - 1, 1)}"
    for r in ws.iter_rows(min_row=2, min_col=8, max_col=8):
        r[0].alignment = Alignment(wrap_text=False)

    info = wb.create_sheet("About this export")
    facts = [
        ("Company", company or "–"),
        ("Exported by", exported_by),
        ("Exported at (UTC)", exported_at),
        ("Filter: action", action or "all"),
        ("Filter: outcome", outcome or "all"),
        ("Rows", str(count)),
        ("Hash chain at export", f"{'intact' if chain.get('ok') else 'BROKEN at #' + str(chain.get('broken_at'))}, "
                                 f"{chain.get('checked', 0)} entries checked ({chain.get('hash_alg', 'SHA3-256')})"),
        ("Note", "Read-only copy. The live log is append-only and hash-chained; verify it in Kavach, not here."),
    ]
    info.column_dimensions["A"].width, info.column_dimensions["B"].width = 24, 90
    for i, (k, v) in enumerate(facts, start=1):
        info.cell(row=i, column=1, value=k).font = Font(bold=True)
        _text(info, i, 2, v)

    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue(), count
