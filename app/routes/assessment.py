"""Latihan, bank soal, evaluasi, dan praktik."""

from __future__ import annotations

import csv
import io
import json
from pathlib import Path

from flask import Blueprint, Response, jsonify, render_template, request

from ..config import PROJECT_ROOT
from ..database import get_db
from ..services.curriculum import modules, weeks

bp = Blueprint("assessment", __name__)
CONTENT_DIR = PROJECT_ROOT / "data" / "content"


def _load_json(name: str, default):
    path = CONTENT_DIR / name
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return default


def _questions():
    data = _load_json("questions.json", {"questions": []})
    return data.get("questions", [])


def _practice():
    data = _load_json("practice.json", {"weeks": []})
    return data.get("weeks", [])


def _ensure_tables():
    db = get_db()
    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS quiz_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question_id TEXT NOT NULL,
            answer TEXT,
            is_correct INTEGER,
            score INTEGER DEFAULT 0,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS practice_submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            week_id INTEGER,
            exercise_id TEXT,
            code TEXT,
            status TEXT,
            score INTEGER DEFAULT 0,
            feedback TEXT,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        """
    )
    db.commit()


@bp.route("/praktikum")
def praktikum():
    _ensure_tables()
    week_id = request.args.get("week", "1")
    week_id_int = int(week_id) if week_id.isdigit() else 1
    practice_weeks = _practice()
    week_practice = next((w for w in practice_weeks if int(w.get("id", 0)) == week_id_int), None)
    all_weeks = weeks()
    selected_week = next((w for w in all_weeks if int(w.get("id", 0)) == week_id_int), None)
    return render_template(
        "pages/praktikum.html",
        weeks=all_weeks,
        selected_week=selected_week,
        week_practice=week_practice,
    )


@bp.route("/bank-soal")
def bank_soal():
    qs = _questions()
    mods = modules()
    module_filter = request.args.get("module", "")
    category = request.args.get("category", "")
    difficulty = request.args.get("difficulty", "")
    filtered = []
    for q in qs:
        if module_filter and str(q.get("module_id")) != module_filter:
            continue
        if category and q.get("category") != category:
            continue
        if difficulty and q.get("difficulty") != difficulty:
            continue
        filtered.append(q)
    return render_template(
        "pages/bank_soal.html",
        questions=filtered,
        modules=mods,
        module_filter=module_filter,
        category=category,
        difficulty=difficulty,
        categories=["pemahaman konsep","membaca kode","prediksi output","debugging","melengkapi kode","membuat program","memodifikasi program"],
    )


@bp.route("/evaluasi")
def evaluasi():
    _ensure_tables()
    db = get_db()
    attempts = db.execute(
        "SELECT question_id, answer, is_correct, score, created_at FROM quiz_attempts ORDER BY id DESC LIMIT 50"
    ).fetchall()
    subs = db.execute(
        "SELECT week_id, exercise_id, status, score, created_at FROM practice_submissions ORDER BY id DESC LIMIT 50"
    ).fetchall()
    return render_template("pages/evaluasi.html", attempts=attempts, submissions=subs)


@bp.route("/api/assessment/check", methods=["POST"])
def check_answer():
    _ensure_tables()
    data = request.get_json(force=True)
    qid = data.get("question_id")
    answer = str(data.get("answer", "")).strip()
    question = next((q for q in _questions() if str(q.get("id")) == str(qid)), None)
    if not question:
        return jsonify({"ok": False, "error": "Soal tidak ditemukan."}), 404
    correct = str(question.get("answer", "")).strip().lower() == answer.lower()
    score = int(question.get("points", 10)) if correct else 0
    db = get_db()
    db.execute(
        "INSERT INTO quiz_attempts(question_id, answer, is_correct, score) VALUES (?,?,?,?)",
        (qid, answer, 1 if correct else 0, score),
    )
    db.commit()
    return jsonify({"ok": True, "correct": correct, "score": score, "explanation": question.get("explanation", "")})


@bp.route("/api/assessment/practice", methods=["POST"])
def submit_practice():
    _ensure_tables()
    data = request.get_json(force=True)
    week_id = int(data.get("week_id", 0) or 0)
    exercise_id = data.get("exercise_id", "")
    code = data.get("code", "")
    practice_weeks = _practice()
    week_practice = next((w for w in practice_weeks if int(w.get("id", 0)) == week_id), None)
    exercise = None
    if week_practice:
        exercise = next((e for e in week_practice.get("exercises", []) if str(e.get("id")) == str(exercise_id)), None)
    status = "submitted"
    score = 0
    feedback = "Submission diterima. Guru dapat meninjau kode Anda."
    if exercise:
        validation = exercise.get("validation", {})
        vtype = validation.get("type", "manual")
        if vtype == "contains":
            checks = validation.get("checks", [])
            passed = all(str(c).lower() in code.lower() for c in checks)
            status = "passed" if passed else "needs_revision"
            score = 100 if passed else 40
            feedback = "Semua kriteria dasar terpenuhi." if passed else f"Belum semua kriteria terpenuhi. Periksa: {', '.join(checks)}"
        elif vtype == "manual":
            status = "submitted"
            feedback = "Latihan ini dinilai manual oleh guru berdasarkan rubrik."
    db = get_db()
    db.execute(
        "INSERT INTO practice_submissions(week_id, exercise_id, code, status, score, feedback) VALUES (?,?,?,?,?,?)",
        (week_id, exercise_id, code, status, score, feedback),
    )
    db.commit()
    return jsonify({"ok": True, "status": status, "score": score, "feedback": feedback})


@bp.route("/evaluasi/export.csv")
def export_csv():
    _ensure_tables()
    db = get_db()
    rows = db.execute(
        "SELECT 'quiz' as kind, question_id as ref, answer, is_correct, score, created_at FROM quiz_attempts "
        "UNION ALL SELECT 'practice', exercise_id, status, NULL, score, created_at FROM practice_submissions ORDER BY created_at DESC"
    ).fetchall()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["jenis", "referensi", "jawaban_status", "benar", "skor", "waktu"])
    for r in rows:
        writer.writerow([r["kind"], r["ref"], r["answer"], r["is_correct"], r["score"], r["created_at"]])
    return Response(
        output.getvalue(),
        mimetype="text/csv; charset=utf-8",
        headers={"Content-Disposition": "attachment; filename=evaluasi_webdev_classroom_lab.csv"},
    )
