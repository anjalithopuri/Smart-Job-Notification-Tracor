import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("jobs.db")

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company TEXT NOT NULL,
                role TEXT NOT NULL,
                qualification TEXT NOT NULL DEFAULT 'Any',
                location TEXT DEFAULT '',
                min_cgpa REAL DEFAULT 0,
                min_percentage REAL DEFAULT 0,
                deadline TEXT DEFAULT '',
                link TEXT DEFAULT '',
                notes TEXT DEFAULT '',
                status TEXT NOT NULL DEFAULT 'Not Applied',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

def add_job(company, role, qualification="Any", location="", min_cgpa=0,
            min_percentage=0, deadline="", link="", notes=""):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO jobs (company, role, qualification, location, min_cgpa,
                              min_percentage, deadline, link, notes)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (company, role, qualification, location, min_cgpa,
              min_percentage, deadline, link, notes))

def get_jobs():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute("SELECT * FROM jobs ORDER BY created_at DESC, id DESC")]

def update_status(job_id, status):
    allowed = {"Not Applied", "Applied", "Interview", "Rejected", "Selected"}
    if status not in allowed:
        raise ValueError("Invalid application status")
    with get_connection() as conn:
        conn.execute("UPDATE jobs SET status=? WHERE id=?", (status, job_id))

def delete_job(job_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM jobs WHERE id=?", (job_id,))
