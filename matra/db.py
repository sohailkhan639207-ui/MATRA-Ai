import sqlite3
from pathlib import Path
from matra.config import DB_PATH


def connect():
    Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(DB_PATH)
    db.execute("CREATE TABLE IF NOT EXISTS jobs (id INTEGER PRIMARY KEY AUTOINCREMENT, department TEXT NOT NULL, request TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'queued', result TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP, updated_at TEXT DEFAULT CURRENT_TIMESTAMP)")
    db.commit()
    return db


def enqueue(department, request):
    with connect() as db:
        cur = db.execute("INSERT INTO jobs(department, request) VALUES (?,?)", (department, request))
        return cur.lastrowid


def next_job():
    with connect() as db:
        row = db.execute("SELECT id, department, request FROM jobs WHERE status='queued' ORDER BY id LIMIT 1").fetchone()
        if row:
            db.execute("UPDATE jobs SET status='running', updated_at=CURRENT_TIMESTAMP WHERE id=?", (row[0],))
        return row


def finish(job_id, status, result):
    with connect() as db:
        db.execute("UPDATE jobs SET status=?, result=?, updated_at=CURRENT_TIMESTAMP WHERE id=?", (status, result, job_id))


def recent_jobs(limit=20):
    with connect() as db:
        return db.execute("SELECT id, department, status, substr(request,1,70), created_at FROM jobs ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
