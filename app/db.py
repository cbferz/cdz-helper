import sqlite3
from pathlib import Path
from PySide6.QtCore import QStandardPaths

def dbpath():
    p=Path(QStandardPaths.writableLocation(QStandardPaths.AppDataLocation))
    p.mkdir(parents=True,exist_ok=True)
    return p/"history.sqlite3"

def init_db():
    with sqlite3.connect(dbpath()) as c:
        c.execute("CREATE TABLE IF NOT EXISTS history(id INTEGER PRIMARY KEY, question TEXT, answer TEXT, check_text TEXT, created TEXT DEFAULT CURRENT_TIMESTAMP)")

def save(q,a,v):
    with sqlite3.connect(dbpath()) as c:
        c.execute("INSERT INTO history(question,answer,check_text) VALUES(?,?,?)",(q,a,v))

def history():
    with sqlite3.connect(dbpath()) as c:
        return c.execute("SELECT question,answer,check_text,created FROM history ORDER BY id DESC LIMIT 50").fetchall()
