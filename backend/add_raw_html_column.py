# add_raw_html_column.py
import sqlite3
from pathlib import Path

DB = Path("quiz_history.db")
if not DB.exists():
    print("No DB file found at quiz_history.db — nothing to do.")
    raise SystemExit(1)

con = sqlite3.connect(str(DB))
cur = con.cursor()

# Check if column exists
cur.execute("PRAGMA table_info(quizzes)")
cols = [r[1] for r in cur.fetchall()]
if "raw_html" in cols:
    print("raw_html column already present.")
else:
    print("Adding raw_html column to quizzes table...")
    cur.execute("ALTER TABLE quizzes ADD COLUMN raw_html TEXT")
    con.commit()
    print("Done: raw_html column added.")

con.close()
