"""Developer tool: rebuild database/records.xlsx from SQLite.  Run: python export_excel.py"""
import database as D, excel_log
D.init(); rows = D.all_rows(); excel_log.rebuild(rows); print(f"Wrote {len(rows)} rows to {excel_log.PATH}")
