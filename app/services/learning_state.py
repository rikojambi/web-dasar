"""Layanan pembacaan dan penulisan state pembelajarannya."""

from __future__ import annotations

import sqlite3
from typing import Any

from ..database import get_db

STATUS_LABELS = {
    "not_taught": "Belum diajarkan",
    "in_progress": "Sedang diajarkan",
    "completed": "Selesai",
    "review": "Perlu pengulangan",
}

STATUS_ORDER = ["not_taught", "in_progress", "completed", "review"]

VALID_SETTINGS = {
    "teacher_name": lambda value: 1 <= len(value.strip()) <= 80,
    "active_semester": lambda value: value in {"1", "2"},
    "active_week": lambda value: value.isdigit() and 1 <= int(value) <= 20,
    "app_mode": lambda value: value in {"teacher", "student"},
    "theme": lambda value: value in {"light", "dark"},
    "font_scale": lambda value: value in {"90", "100", "110", "120", "130"},
}


def get_setting(key: str, default: str = "") -> str:
    row = get_db().execute("SELECT value FROM settings WHERE key = ?", (key,)).fetchone()
    return row["value"] if row else default


def set_setting(key: str, value: str) -> bool:
    """Simpan pengaturan yang diizinkan. Mengembalikan True bila berhasil."""
    validator = VALID_SETTINGS.get(key)
    if validator is None or not validator(value):
        return False
    get_db().execute(
        """
        INSERT INTO settings (key, value, updated_at)
        VALUES (?, ?, CURRENT_TIMESTAMP)
        ON CONFLICT(key) DO UPDATE SET
            value = excluded.value,
            updated_at = CURRENT_TIMESTAMP
        """,
        (key, value.strip() if key == "teacher_name" else value),
    )
    get_db().commit()
    return True


def get_all_settings() -> dict[str, str]:
    rows = get_db().execute("SELECT key, value FROM settings").fetchall()
    return {row["key"]: row["value"] for row in rows}


def get_active_week() -> sqlite3.Row | None:
    semester = int(get_setting("active_semester", "1"))
    week = int(get_setting("active_week", "1"))
    return get_db().execute(
        """
        SELECT * FROM curriculum_weeks
        WHERE semester = ? AND week_number = ?
        """,
        (semester, week),
    ).fetchone()


def get_weeks(semester: int | None = None) -> list[sqlite3.Row]:
    if semester is None:
        return get_db().execute(
            """
            SELECT w.*, p.status, p.updated_at AS progress_updated_at
            FROM curriculum_weeks w
            LEFT JOIN learning_progress p ON p.week_id = w.id
            ORDER BY w.id
            """
        ).fetchall()
    return get_db().execute(
        """
        SELECT w.*, p.status, p.updated_at AS progress_updated_at
        FROM curriculum_weeks w
        LEFT JOIN learning_progress p ON p.week_id = w.id
        WHERE w.semester = ?
        ORDER BY w.week_number
        """,
        (semester,),
    ).fetchall()


def get_overview() -> dict[str, Any]:
    db = get_db()
    counts = {
        row["status"]: row["total"]
        for row in db.execute(
            "SELECT status, COUNT(*) AS total FROM learning_progress GROUP BY status"
        )
    }
    notes_count = db.execute(
        "SELECT COUNT(*) FROM teacher_notes WHERE TRIM(note) <> ''"
    ).fetchone()[0]
    return {
        "total_weeks": 40,
        "total_jp": 320,
        "completed": counts.get("completed", 0),
        "in_progress": counts.get("in_progress", 0),
        "not_taught": counts.get("not_taught", 0),
        "review": counts.get("review", 0),
        "notes_count": notes_count,
        "percent": round((counts.get("completed", 0) / 40) * 100),
        "status_labels": STATUS_LABELS,
    }


def get_progress_for_week(week_id: int) -> str:
    row = get_db().execute(
        "SELECT status FROM learning_progress WHERE week_id = ?", (week_id,)
    ).fetchone()
    return row["status"] if row else "not_taught"


def set_progress(week_id: int, status: str) -> bool:
    if status not in STATUS_LABELS:
        return False
    db = get_db()
    exists = db.execute(
        "SELECT 1 FROM curriculum_weeks WHERE id = ?", (week_id,)
    ).fetchone()
    if exists is None:
        return False
    db.execute(
        """
        INSERT INTO learning_progress (week_id, status, completed_at, updated_at)
        VALUES (?, ?, CASE WHEN ? = 'completed' THEN CURRENT_TIMESTAMP ELSE NULL END, CURRENT_TIMESTAMP)
        ON CONFLICT(week_id) DO UPDATE SET
            status = excluded.status,
            completed_at = CASE
                WHEN excluded.status = 'completed' THEN COALESCE(learning_progress.completed_at, CURRENT_TIMESTAMP)
                ELSE NULL
            END,
            updated_at = CURRENT_TIMESTAMP
        """,
        (week_id, status, status),
    )
    db.commit()
    return True


def get_note(week_id: int) -> str:
    row = get_db().execute(
        "SELECT note FROM teacher_notes WHERE week_id = ?", (week_id,)
    ).fetchone()
    return row["note"] if row else ""


def save_note(week_id: int, note: str) -> bool:
    db = get_db()
    exists = db.execute(
        "SELECT 1 FROM curriculum_weeks WHERE id = ?", (week_id,)
    ).fetchone()
    if exists is None:
        return False
    db.execute(
        """
        INSERT INTO teacher_notes (week_id, note, updated_at)
        VALUES (?, ?, CURRENT_TIMESTAMP)
        ON CONFLICT(week_id) DO UPDATE SET
            note = excluded.note,
            updated_at = CURRENT_TIMESTAMP
        """,
        (week_id, note[:5000]),
    )
    db.commit()
    return True


def get_system_info() -> dict[str, Any]:
    db = get_db()
    meta = {row["key"]: row["value"] for row in db.execute("SELECT key, value FROM app_meta")}
    return {
        "name": "WEBDEV CLASSROOM LAB",
        "version": meta.get("app_version", "unknown"),
        "schema_version": meta.get("schema_version", "unknown"),
        "weeks": db.execute("SELECT COUNT(*) FROM curriculum_weeks").fetchone()[0],
    }
