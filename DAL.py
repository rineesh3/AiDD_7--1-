import os
import sqlite3

# Path to the SQLite database file (placed next to this file)
DB_PATH = os.path.join(os.path.dirname(__file__), 'projects.db')


def _get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the projects table if it doesn't exist."""
    conn = _get_connection()
    try:
        with conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS projects (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    Title TEXT NOT NULL,
                    Description TEXT NOT NULL,
                    ImageFileName TEXT
                )
                """
            )
    finally:
        conn.close()


def add_project(title, description, imagefilename=None):
    """Insert a new project into the DB. Returns new row id."""
    conn = _get_connection()
    try:
        with conn:
            cur = conn.execute(
                "INSERT INTO projects (Title, Description, ImageFileName) VALUES (?, ?, ?)",
                (title, description, imagefilename),
            )
            return cur.lastrowid
    finally:
        conn.close()


def get_all_projects():
    """Return all projects as list of dicts ordered by newest first."""
    conn = _get_connection()
    try:
        cur = conn.execute("SELECT id, Title, Description, ImageFileName FROM projects ORDER BY id DESC")
        rows = cur.fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def get_project(project_id):
    conn = _get_connection()
    try:
        cur = conn.execute("SELECT id, Title, Description, ImageFileName FROM projects WHERE id = ?", (project_id,))
        row = cur.fetchone()
        return dict(row) if row else None
    finally:
        conn.close()
