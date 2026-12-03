"""Developer-side record: every calculation is also appended to database/records.xlsx.
SQLite stays the main database; the Excel file is a convenient copy for analysis.
Never breaks the app: if the file is open in Excel, the row is skipped (rebuild with export_excel.py)."""
import os
from datetime import datetime
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill
PATH = os.path.join(os.path.dirname(__file__), "database", "records.xlsx")
HEAD = ["Date", "Industry", "Consent", "DG Rating (KVA)", "Years", "Acts", "Convenience Fee", "Water Fee", "Air Fee", "Total Fee", "User ID"]
def _row(r): return [r.get("created") or datetime.now().strftime("%Y-%m-%d %H:%M:%S"), r["industry"], r["consent"], r["kva"],
                     r["years"], ",".join(r["acts"]) if isinstance(r["acts"], list) else r["acts"], r["cf"], r["water"], r["air"], r["total"], r.get("owner")]
def _new():
    wb = Workbook(); ws = wb.active; ws.title = "Calculations"; ws.append(HEAD)
    for c in ws[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="20243A")
    ws.freeze_panes = "A2"; ws.auto_filter.ref = "A1:K1"
    for col, w in zip("ABCDEFGHIJK", [20, 38, 10, 16, 8, 12, 17, 12, 12, 14, 34]): ws.column_dimensions[col].width = w
    return wb
def append(r, owner=None):
    try:
        wb = load_workbook(PATH) if os.path.exists(PATH) else _new()
        ws = wb.active; ws.cell(1, 11, "User ID"); ws.append(_row(dict(r, owner=owner))); ws.auto_filter.ref = f"A1:K{ws.max_row}"
        wb.save(PATH)
    except Exception as e: print("Excel log skipped:", e)
def rebuild(rows):
    wb = _new(); ws = wb.active
    for r in rows: ws.append(_row(r))
    ws.auto_filter.ref = f"A1:K{ws.max_row}"; wb.save(PATH)
