"""Koneksi dan inisialisasi database SQLite lokal."""

from __future__ import annotations

import sqlite3
from typing import Iterator

from flask import current_app, g

from .config import Config

SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS settings (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS curriculum_weeks (
    id INTEGER PRIMARY KEY CHECK (id BETWEEN 1 AND 40),
    semester INTEGER NOT NULL CHECK (semester IN (1, 2)),
    week_number INTEGER NOT NULL CHECK (week_number BETWEEN 1 AND 20),
    total_jp INTEGER NOT NULL DEFAULT 8,
    focus TEXT NOT NULL,
    title TEXT NOT NULL,
    UNIQUE (semester, week_number)
);

CREATE TABLE IF NOT EXISTS learning_progress (
    week_id INTEGER PRIMARY KEY REFERENCES curriculum_weeks(id) ON DELETE CASCADE,
    status TEXT NOT NULL DEFAULT 'not_taught'
        CHECK (status IN ('not_taught', 'in_progress', 'completed', 'review')),
    completed_at TEXT,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS teacher_notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    week_id INTEGER NOT NULL UNIQUE REFERENCES curriculum_weeks(id) ON DELETE CASCADE,
    note TEXT NOT NULL DEFAULT '',
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS app_meta (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_curriculum_weeks_semester
    ON curriculum_weeks(semester, week_number);
CREATE INDEX IF NOT EXISTS idx_learning_progress_status
    ON learning_progress(status);
"""

DEFAULT_SETTINGS = {
    "teacher_name": "Guru",
    "active_semester": "1",
    "active_week": "1",
    "app_mode": "teacher",
    "theme": "light",
    "font_scale": "100",
}

SEMESTER_1_FOCUS = [
    (1, 2, "Pengenalan Web Development"),
    (3, 5, "HTML Fundamental"),
    (6, 9, "CSS Fundamental"),
    (10, 13, "JavaScript Fundamental"),
    (14, 16, "DOM dan Interaktivitas"),
    (17, 19, "Frontend Project"),
    (20, 20, "Evaluasi Semester 1"),
]

SEMESTER_2_FOCUS = [
    (1, 3, "Konsep Backend dan MVC"),
    (4, 7, "PHP Fundamental"),
    (8, 11, "Database dan SQL"),
    (12, 14, "PHP dan Database"),
    (15, 17, "Implementasi MVC PHP"),
    (18, 19, "Final Fullstack Project"),
    (20, 20, "Ujian dan Presentasi"),
]


def _focus_for_week(semester: int, week: int) -> str:
    ranges = SEMESTER_1_FOCUS if semester == 1 else SEMESTER_2_FOCUS
    for start, end, focus in ranges:
        if start <= week <= end:
            return focus
    return "Minggu Pembelajaran"


def connect(db_path: str | None = None) -> sqlite3.Connection:
    """Buat koneksi SQLite dengan foreign key aktif."""
    path = db_path or current_app.config["DATABASE"]
    connection = sqlite3.connect(path, timeout=10)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    connection.execute("PRAGMA busy_timeout = 5000")
    return connection


def initialize(db_path: str | None = None) -> None:
    """Buat skema dan data awal bila belum ada."""
    path = db_path or Config.DATABASE
    connection = connect(path)
    try:
        connection.executescript(SCHEMA)
        for key, value in DEFAULT_SETTINGS.items():
            connection.execute(
                "INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)",
                (key, value),
            )

        existing = connection.execute("SELECT COUNT(*) FROM curriculum_weeks").fetchone()[0]
        if existing == 0:
            week_id = 1
            for semester in (1, 2):
                for week in range(1, 21):
                    focus = _focus_for_week(semester, week)
                    connection.execute(
                        """
                        INSERT INTO curriculum_weeks
                            (id, semester, week_number, total_jp, focus, title)
                        VALUES (?, ?, ?, 8, ?, ?)
                        """,
                        (week_id, semester, week, focus, f"Minggu {week}: {focus}"),
                    )
                    connection.execute(
                        """
                        INSERT OR IGNORE INTO learning_progress (week_id, status)
                        VALUES (?, 'not_taught')
                        """,
                        (week_id,),
                    )
                    week_id += 1

        connection.execute(
            """
            INSERT INTO learning_progress (week_id, status)
            SELECT id, 'not_taught' FROM curriculum_weeks
            WHERE id NOT IN (SELECT week_id FROM learning_progress)
            """
        )
        connection.execute(
            "INSERT OR REPLACE INTO app_meta (key, value) VALUES ('schema_version', '1')"
        )
        connection.execute(
            "INSERT OR REPLACE INTO app_meta (key, value) VALUES ('app_version', ?)",
            (Config.APP_VERSION,),
        )
        connection.commit()
    finally:
        connection.close()


def get_db() -> sqlite3.Connection:
    """Koneksi database untuk satu request Flask."""
    if "db" not in g:
        g.db = connect()
    return g.db


def close_db(_error: BaseException | None = None) -> None:
    """Tutup koneksi pada akhir request."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def iter_rows(connection: sqlite3.Connection, query: str, params: tuple = ()) -> Iterator[sqlite3.Row]:
    """Helper iterasi baris hasil query."""
    yield from connection.execute(query, params)
