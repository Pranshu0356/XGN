import sqlite3, os
DB = os.path.join(os.path.dirname(__file__), "database", "portal.db")
def conn():
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row; return c
def init():
    os.makedirs(os.path.dirname(DB), exist_ok=True)
    with conn() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS calculations(id INTEGER PRIMARY KEY AUTOINCREMENT,
        created TEXT DEFAULT CURRENT_TIMESTAMP, industry TEXT, consent TEXT, kva REAL, years INTEGER,
        acts TEXT, cf INTEGER, water INTEGER, air INTEGER, total INTEGER)""")
        if "owner" not in [r["name"] for r in c.execute("PRAGMA table_info(calculations)")]:
            c.execute("ALTER TABLE calculations ADD COLUMN owner TEXT")  # upgrade old databases
def save(r, owner):
    with conn() as c:
        c.execute("INSERT INTO calculations(industry,consent,kva,years,acts,cf,water,air,total,owner) VALUES(?,?,?,?,?,?,?,?,?,?)",
                  (r["industry"], r["consent"], r["kva"], r["years"], ",".join(r["acts"]), r["cf"], r["water"], r["air"], r["total"], owner))
def history(owner, q="", consent=""):
    """Only this user's records. Records with no owner are never shown to anyone."""
    if not owner: return []
    sql, a = "SELECT * FROM calculations WHERE owner=?", [owner]
    if q: sql += " AND (industry LIKE ? OR acts LIKE ?)"; a += [f"%{q}%"] * 2
    if consent: sql += " AND consent=?"; a.append(consent)
    with conn() as c: return [dict(r) for r in c.execute(sql + " ORDER BY id DESC LIMIT 200", a)]
def all_rows():
    """Developer use only (export_excel.py)."""
    with conn() as c: return [dict(r) for r in c.execute("SELECT * FROM calculations ORDER BY id")]
