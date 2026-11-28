"""Rute pengaturan aplikasi dan status pembelajaran."""

from __future__ import annotations

from flask import Blueprint, flash, redirect, render_template, request, url_for

from ..services.learning_state import (
    STATUS_LABELS,
    get_active_week,
    get_all_settings,
    get_note,
    get_progress_for_week,
    get_weeks,
    save_note,
    set_progress,
    set_setting,
)

bp = Blueprint("settings", __name__)


def _safe_next(value: str) -> str:
    if value.startswith("/") and not value.startswith("//"):
        return value
    return url_for("settings.index")


@bp.route("/pengaturan", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        action = request.form.get("action", "settings")
        if action == "settings":
            fields = (
                "teacher_name",
                "active_semester",
                "active_week",
                "app_mode",
                "theme",
                "font_scale",
            )
            errors: list[str] = []
            for field in fields:
                if field in request.form and not set_setting(field, request.form[field]):
                    errors.append(field)
            if errors:
                flash("Beberapa nilai pengaturan tidak valid: " + ", ".join(errors), "error")
            else:
                flash("Pengaturan berhasil disimpan.", "success")
        elif action == "progress":
            week_id_raw = request.form.get("week_id", "")
            status = request.form.get("status", "")
            if week_id_raw.isdigit() and set_progress(int(week_id_raw), status):
                flash("Status pembelajaran berhasil diperbarui.", "success")
            else:
                flash("Status pembelajaran gagal diperbarui.", "error")
        elif action == "note":
            week_id_raw = request.form.get("week_id", "")
            if week_id_raw.isdigit() and save_note(int(week_id_raw), request.form.get("note", "")):
                flash("Catatan guru berhasil disimpan.", "success")
            else:
                flash("Catatan gagal disimpan.", "error")
        elif action == "select_week":
            week_id_raw = request.form.get("week_id", "")
            week = next(
                (item for item in get_weeks() if str(item["id"]) == week_id_raw),
                None,
            )
            if week is not None:
                set_setting("active_semester", str(week["semester"]))
                set_setting("active_week", str(week["week_number"]))
                flash(f"Minggu {week['week_number']} semester {week['semester']} dipilih.", "success")
            else:
                flash("Minggu tidak ditemukan.", "error")
        else:
            flash("Aksi tidak dikenal.", "error")
        return redirect(url_for("settings.index"))

    active_week = get_active_week()
    current_status = ""
    current_note = ""
    if active_week is not None:
        current_status = get_progress_for_week(active_week["id"])
        current_note = get_note(active_week["id"])

    return render_template(
        "pages/settings.html",
        settings=get_all_settings(),
        active_week=active_week,
        current_status=current_status,
        current_note=current_note,
        status_labels=STATUS_LABELS,
        weeks=get_weeks(),
    )


@bp.route("/pengaturan/tampilan", methods=["POST"])
def display():
    """Ubah tema atau ukuran teks dari toolbar tanpa meninggalkan halaman."""
    target = _safe_next(request.form.get("next", ""))
    theme = request.form.get("theme")
    font_scale = request.form.get("font_scale")
    changed = False
    if theme is not None:
        changed = set_setting("theme", theme) or changed
    if font_scale is not None:
        changed = set_setting("font_scale", font_scale) or changed
    if not changed:
        flash("Pengaturan tampilan tidak valid.", "error")
    return redirect(target)
