"""Rute kurikulum dan materi pembelajaran."""

from __future__ import annotations

from flask import Blueprint, render_template, request

from ..services.curriculum import (
    get_module,
    get_week,
    modules,
    modules_for_semester,
    search,
    weeks_for_semester,
)
from ..services.learning_state import (
    STATUS_LABELS,
    get_note,
    get_progress_for_week,
    get_setting,
    set_progress,
    save_note,
)

bp = Blueprint("curriculum", __name__)


@bp.route("/kurikulum")
def index():
    semester = int(request.args.get("semester", get_setting("active_semester", "1")))
    if semester not in (1, 2):
        semester = 1
    q = request.args.get("q", "").strip()
    mods = modules_for_semester(semester)
    all_weeks = weeks_for_semester(semester)
    progress_map = {}
    for w in all_weeks:
        progress_map[int(w["id"])] = get_progress_for_week(int(w["id"]))
    search_results = search(q) if q else []
    return render_template(
        "pages/curriculum.html",
        semester=semester,
        modules=mods,
        weeks=all_weeks,
        progress_map=progress_map,
        status_labels=STATUS_LABELS,
        query=q,
        search_results=search_results,
    )


@bp.route("/materi")
def materi_index():
    semester = int(request.args.get("semester", get_setting("active_semester", "1")))
    if semester not in (1, 2):
        semester = 1
    week_id = request.args.get("week")
    if week_id and week_id.isdigit():
        week = get_week(int(week_id))
    else:
        active = int(get_setting("active_week", "1"))
        from ..services.curriculum import get_week_by_semester

        week = get_week_by_semester(semester, active)
    if not week:
        all_w = weeks_for_semester(semester)
        week = all_w[0] if all_w else None
    module = get_module(week.get("module_id")) if week else None
    progress = get_progress_for_week(int(week["id"])) if week else "not_taught"
    note = get_note(int(week["id"])) if week else ""
    return render_template(
        "pages/material.html",
        week=week,
        module=module,
        progress=progress,
        progress_label=STATUS_LABELS.get(progress, "Belum diajarkan"),
        note=note,
        status_labels=STATUS_LABELS,
        semester=semester,
        weeks=weeks_for_semester(semester),
    )


@bp.route("/materi/<int:week_id>")
def materi_detail(week_id: int):
    week = get_week(week_id)
    if not week:
        return render_template("errors/404.html"), 404
    module = get_module(week.get("module_id"))
    progress = get_progress_for_week(week_id)
    note = get_note(week_id)
    semester = int(week.get("semester", 1))
    return render_template(
        "pages/material.html",
        week=week,
        module=module,
        progress=progress,
        progress_label=STATUS_LABELS.get(progress, "Belum diajarkan"),
        note=note,
        status_labels=STATUS_LABELS,
        semester=semester,
        weeks=weeks_for_semester(semester),
    )


@bp.route("/progress")
def progress_page():
    from ..services.learning_state import get_overview, get_weeks

    overview = get_overview()
    sem1 = get_weeks(1)
    sem2 = get_weeks(2)
    return render_template(
        "pages/progress.html",
        overview=overview,
        sem1=sem1,
        sem2=sem2,
        status_labels=STATUS_LABELS,
    )
