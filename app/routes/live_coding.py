"""Rute live coding dan playground frontend."""

from __future__ import annotations

import json
from pathlib import Path

from flask import Blueprint, abort, jsonify, render_template, request, send_from_directory

from ..config import PROJECT_ROOT
from ..services.curriculum import get_week
from ..services.project_files import list_workspace, read_file, write_file, delete_file, create_file

bp = Blueprint("live_coding", __name__)

LIVE_ROOT = PROJECT_ROOT / "projects" / "live"


def _safe_workspace(name: str) -> Path:
    name = "".join(ch for ch in (name or "default") if ch.isalnum() or ch in "-_").strip("-_") or "default"
    ws = (LIVE_ROOT / name).resolve()
    if LIVE_ROOT.resolve() not in ws.parents and ws != LIVE_ROOT.resolve():
        abort(400)
    ws.mkdir(parents=True, exist_ok=True)
    return ws


@bp.route("/live-coding")
def index():
    workspace = request.args.get("workspace", "default")
    ws = _safe_workspace(workspace)
    files = list_workspace(ws)
    if not files:
        default_html = """<!DOCTYPE html>\n<html lang=\"id\">\n<head>\n  <meta charset=\"UTF-8\">\n  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\n  <title>Live Coding</title>\n  <link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n  <h1>Halo WEBDEV CLASSROOM LAB</h1>\n  <p>Ubah kode ini dan lihat hasilnya langsung.</p>\n  <script src=\"script.js\"></script>\n</body>\n</html>\n"""
        write_file(ws, "index.html", default_html)
        write_file(ws, "style.css", "body { font-family: Arial, sans-serif; padding: 24px; background: #f5f7fb; }\nh1 { color: #2563eb; }\n")
        write_file(ws, "script.js", "console.log('Live coding siap!');\n")
        files = list_workspace(ws)
    active = request.args.get("file") or (files[0]["name"] if files else "index.html")
    content = read_file(ws, active)
    week_id = request.args.get("week")
    week = get_week(int(week_id)) if week_id and week_id.isdigit() else None
    return render_template(
        "pages/live_coding.html",
        workspace=ws.name,
        files=files,
        active_file=active,
        active_content=content,
        week=week,
    )


@bp.route("/api/live-coding/files", methods=["GET"])
def api_files():
    ws = _safe_workspace(request.args.get("workspace", "default"))
    return jsonify({"files": list_workspace(ws)})


@bp.route("/api/live-coding/file", methods=["GET", "POST", "DELETE"])
def api_file():
    ws = _safe_workspace(request.args.get("workspace", request.json.get("workspace", "default") if request.is_json else "default"))
    if request.method == "GET":
        name = request.args.get("name", "")
        return jsonify({"name": name, "content": read_file(ws, name)})
    data = request.get_json(force=True)
    name = data.get("name", "")
    if request.method == "DELETE":
        delete_file(ws, name)
        return jsonify({"ok": True})
    content = data.get("content", "")
    write_file(ws, name, content)
    return jsonify({"ok": True, "name": name})


@bp.route("/api/live-coding/create", methods=["POST"])
def api_create():
    data = request.get_json(force=True)
    ws = _safe_workspace(data.get("workspace", "default"))
    name = data.get("name", "")
    content = data.get("content", "")
    path = create_file(ws, name, content)
    return jsonify({"ok": True, "name": path.name})


@bp.route("/live-coding/preview/<workspace>/<path:filename>")
def preview_file(workspace: str, filename: str):
    ws = _safe_workspace(workspace)
    return send_from_directory(ws, filename)
