
import sqlite3

from app.config import DATABASE_PATH, DATA_DIR


def connect():
    DATA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=30
    )

    connection.row_factory = sqlite3.Row

    return connection


def init_db():
    with connect() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id TEXT PRIMARY KEY,
                source_url TEXT NOT NULL,
                status TEXT NOT NULL,
                title TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()


def save_job(job_id, url, status, title=None):
    with connect() as connection:
        connection.execute("""
            INSERT OR REPLACE INTO jobs
            (id, source_url, status, title)
            VALUES (?, ?, ?, ?)
        """, (
            job_id,
            url,
            status,
            title
        ))

        connection.commit()
      
