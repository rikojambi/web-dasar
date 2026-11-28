"""Contoh proyek, template, dan export/import."""

from __future__ import annotations

import json
import shutil
import zipfile
from pathlib import Path

from flask import Blueprint, jsonify, render_template, request, send_file

from ..config import PROJECT_ROOT, DATA_DIR
from ..services.project_files import list_workspace

bp = Blueprint("projects", __name__)
CONTENT_DIR = PROJECT_ROOT / "data" / "content"
PROJECTS_DIR = PROJECT_ROOT / "projects"
TEMPLATES_DIR = PROJECTS_DIR / "templates"


def _load_templates():
    p = CONTENT_DIR / "project_templates.json"
    if not p.exists():
        return []
    try:
        return json.loads(p.read_text(encoding="utf-8")).get("templates", [])
    except Exception:
        return []


@bp.route("/contoh-proyek")
def index():
    templates = _load_templates()
    return render_template("pages/projects.html", templates=templates)


@bp.route("/api/projects/templates")
def api_templates():
    return jsonify({"templates": _load_templates()})


@bp.route("/api/projects/export/<slug>")
def export_template(slug: str):
    templates = _load_templates()
    tpl = next((t for t in templates if t.get("slug") == slug), None)
    if not tpl:
        return jsonify({"ok": False, "error": "Template tidak ditemukan."}), 404
    out_dir = DATA_DIR / "exports"
    out_dir.mkdir(parents=True, exist_ok=True)
    zip_path = out_dir / f"{slug}.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for name, content in tpl.get("files", {}).items():
            zf.writestr(f"{slug}/{name}", content)
        zf.writestr(f"{slug}/project.json", json.dumps({k: v for k, v in tpl.items() if k != "files"}, ensure_ascii=False, indent=2))
    return send_file(zip_path, as_attachment=True, download_name=f"{slug}.zip")


@bp.route("/api/projects/import", methods=["POST"])
def import_project():
    file = request.files.get("file")
    if not file or not file.filename:
        return jsonify({"ok": False, "error": "File ZIP tidak ditemukan."}), 400
    if not file.filename.lower().endswith(".zip"):
        return jsonify({"ok": False, "error": "Hanya file ZIP yang diizinkan."}), 400
    dest_name = "".join(ch for ch in Path(file.filename).stem if ch.isalnum() or ch in "-_")[:60] or "imported"
    dest = PROJECTS_DIR / "students" / dest_name
    if dest.exists():
        return jsonify({"ok": False, "error": "Project dengan nama tersebut sudah ada. Ubah nama ZIP atau hapus project lama."}), 409
    dest.mkdir(parents=True, exist_ok=True)
    tmp = DATA_DIR / "uploads"
    tmp.mkdir(parents=True, exist_ok=True)
    tmp_zip = tmp / file.filename
    file.save(tmp_zip)
    try:
        with zipfile.ZipFile(tmp_zip, "r") as zf:
            for member in zf.infolist():
                member_path = (dest / member.filename).resolve()
                if dest.resolve() not in member_path.parents and member_path != dest.resolve():
                    continue
                if member.is_dir():
                    member_path.mkdir(parents=True, exist_ok=True)
                else:
                    member_path.parent.mkdir(parents=True, exist_ok=True)
                    with zf.open(member) as src, member_path.open("wb") as out:
                        shutil.copyfileobj(src, out)
    finally:
        tmp_zip.unlink(missing_ok=True)
    return jsonify({"ok": True, "message": f"Project diimpor ke projects/students/{dest_name}"})
