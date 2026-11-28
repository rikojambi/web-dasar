"""Rute dashboard pembelajaran."""

from __future__ import annotations

from flask import Blueprint, render_template

from ..services.learning_state import (
    STATUS_LABELS,
    get_active_week,
    get_note,
    get_overview,
    get_progress_for_week,
    get_setting,
    get_weeks,
)

bp = Blueprint("dashboard", __name__)


@bp.route("/")
def index():
    active_semester = int(get_setting("active_semester", "1"))
    overview = get_overview()
    active_week = get_active_week()
    weeks = [dict(week) for week in get_weeks(active_semester)]
    for week in weeks:
        week["status_label"] = STATUS_LABELS.get(week["status"], "Belum diajarkan")

    active_status = ""
    active_note = ""
    if active_week is not None:
        active_status = get_progress_for_week(active_week["id"])
        active_note = get_note(active_week["id"])

    return render_template(
        "dashboard/index.html",
        overview=overview,
        active_semester=active_semester,
        active_week=active_week,
        active_status=active_status,
        active_status_label=STATUS_LABELS.get(active_status, "Belum diajarkan"),
        active_note=active_note,
        weeks=weeks,
        status_labels=STATUS_LABELS,
    )
