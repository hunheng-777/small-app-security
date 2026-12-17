
import sqlite3
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "users.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    try:
        conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        conn.commit()
    finally:
        conn.close()


def sanitize_user_input(username):
    if not isinstance(username, str) or not re.fullmatch(
        r"[a-zA-Z0-9_]{3,30}", username
    ):
        raise ValueError(
            "INVALID_USERNAME_FORMAT: Must be 3-30 letters, "
            "numbers, or underscores."
        )
    return username
