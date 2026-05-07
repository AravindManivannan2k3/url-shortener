import sqlite3
from flask import g
import os

DATABASE = os.path.join(os.path.dirname(__file__), "urls.db")
SCHEMA = """
CREATE TABLE IF NOT EXISTS urls (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    code        TEXT    NOT NULL UNIQUE,
    original_url TEXT   NOT NULL UNIQUE,
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
);
"""

def get_db():
    from app import app
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE, detect_types=sqlite3.PARSE_DECLTYPES)
        g.db.row_factory = sqlite3.Row
    return g.db

def init_db():
    from app import app
    with app.app_context():
        db = sqlite3.connect(DATABASE)
        db.executescript(SCHEMA)
        db.commit()
        db.close()

def close_db(e=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()
