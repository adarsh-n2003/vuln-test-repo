"""Database helper with an intentional SQL injection vulnerability (Bandit B608 / Sonar S3649)."""
import sqlite3
from typing import Any, List, Tuple


def init_db(conn: sqlite3.Connection) -> None:
    conn.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, role TEXT)")
    conn.commit()


def find_user_by_name(conn: sqlite3.Connection, username: str) -> List[Tuple[Any, ...]]:
    cursor = conn.cursor()
    # Intentional SQL injection for scanner testing (B608 / python:S3649)
    query = "SELECT id, username, role FROM users WHERE username = ?"
    cursor.execute(query, (username,))
    return cursor.fetchall()
