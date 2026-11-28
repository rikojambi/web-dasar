"""Lingkungan PHP lokal terisolasi."""

from __future__ import annotations

import json
import os
import shutil
import socket
import subprocess
import time
import urllib.request
from pathlib import Path

from flask import Blueprint, jsonify, render_template, request

from ..config import DATA_DIR, PROJECT_ROOT
from ..services.project_files import create_file, delete_file, list_workspace, read_file, write_file

bp = Blueprint("php_lab", __name__)
PHP_ROOT = PROJECT_ROOT / "projects" / "php"
PHP_BIN = PROJECT_ROOT / "runtime" / "php" / "php.exe"
PHP_STATE = DATA_DIR / "php_server.json"


def _ws(name: str) -> Path:
    safe = "".join(ch for ch in (name or "default") if ch.isalnum() or ch in "-_").strip("-_") or "default"
    ws = (PHP_ROOT / safe).resolve()
    ws.mkdir(parents=True, exist_ok=True)
    public = ws / "public"
    public.mkdir(exist_ok=True)
    index = public / "index.php"
    if not index.exists():
        index.write_text("""<?php\n$title = 'PHP Lab - WEBDEV CLASSROOM LAB';\n$name = $_GET['name'] ?? 'Siswa SMK';\n?>\n<!doctype html>\n<html lang=\"id\">\n<head><meta charset=\"utf-8\"><title><?= htmlspecialchars($title) ?></title>\n<style>body{font-family:Arial,sans-serif;padding:24px;background:#f8fafc;color:#0f172a} .card{background:#fff;padding:20px;border-radius:12px;max-width:720px;box-shadow:0 8px 24px rgba(0,0,0,.06)} code{background:#e2e8f0;padding:2px 6px;border-radius:4px}</style></head>\n<body><div class=\"card\"><h1><?= htmlspecialchars($title) ?></h1><p>Halo, <strong><?= htmlspecialchars($name) ?></strong>! Server PHP lokal berjalan.</p><p>Coba ubah query: <code>?name=NamaKamu</code></p><p>Waktu server: <?= date('Y-m-d H:i:s') ?></p></div></body></html>\n""", encoding="utf-8")
    return ws


def _port_free(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.2)
        return s.connect_ex(("127.0.0.1", port)) != 0


def _pick_port() -> int:
    for port in range(8120, 8150):
        if _port_free(port):
            return port
    raise RuntimeError("Tidak ada port PHP lokal yang tersedia.")


def _load_state() -> dict:
    if PHP_STATE.exists():
        try:
            return json.loads(PHP_STATE.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def _save_state(state: dict) -> None:
    PHP_STATE.write_text(json.dumps(state), encoding="utf-8")


def _stop_server() -> None:
    state = _load_state()
    pid = state.get("pid")
    if pid:
        try:
            subprocess.run(["taskkill", "/PID", str(pid), "/T", "/F"], capture_output=True, text=True)
        except Exception:
            pass
    if PHP_STATE.exists():
        PHP_STATE.unlink()


@bp.route("/php-lab")
def index():
    workspace = request.args.get("workspace", "default")
    ws = _ws(workspace)
    files = list_workspace(ws)
    active = request.args.get("file") or "public/index.php"
    content = read_file(ws, active)
    state = _load_state()
    return render_template(
        "pages/php_lab.html",
        workspace=ws.name,
        files=files,
        active_file=active,
        active_content=content,
        php_available=PHP_BIN.exists(),
        php_state=state,
        php_version=_php_version(),
    )


def _php_version() -> str:
    if not PHP_BIN.exists():
        return "PHP belum tersedia (runtime/php/php.exe tidak ditemukan)"
    try:
        out = subprocess.run([str(PHP_BIN), "-v"], capture_output=True, text=True, timeout=10)
        return (out.stdout or out.stderr).splitlines()[0].strip()
    except Exception as e:
        return f"Gagal mendeteksi PHP: {e}"


@bp.route("/api/php-lab/start", methods=["POST"])
def start_server():
    if not PHP_BIN.exists():
        return jsonify({"ok": False, "error": "PHP runtime belum ditemukan."}), 400
    data = request.get_json(force=True)
    ws = _ws(data.get("workspace", "default"))
    _stop_server()
    port = _pick_port()
    cmd = [str(PHP_BIN), "-S", f"127.0.0.1:{port}", "-t", str(ws / "public")]
    proc = subprocess.Popen(cmd, cwd=str(ws), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    time.sleep(0.6)
    state = {"pid": proc.pid, "port": port, "workspace": ws.name, "url": f"http://127.0.0.1:{port}/"}
    _save_state(state)
    return jsonify({"ok": True, **state})


@bp.route("/api/php-lab/stop", methods=["POST"])
def stop_server():
    _stop_server()
    return jsonify({"ok": True})


@bp.route("/api/php-lab/status")
def status():
    state = _load_state()
    if state.get("port"):
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{state['port']}/", timeout=1) as r:
                state["alive"] = r.status < 500
        except Exception:
            state["alive"] = False
    return jsonify({"ok": True, "state": state, "php_available": PHP_BIN.exists(), "php_version": _php_version()})


@bp.route("/api/php-lab/file", methods=["GET", "POST", "DELETE"])
def file_api():
    ws = _ws(request.args.get("workspace", request.json.get("workspace", "default") if request.is_json else "default"))
    if request.method == "GET":
        name = request.args.get("name", "")
        return jsonify({"name": name, "content": read_file(ws, name)})
    data = request.get_json(force=True)
    name = data.get("name", "")
    if request.method == "DELETE":
        delete_file(ws, name)
        return jsonify({"ok": True})
    write_file(ws, name, data.get("content", ""))
    return jsonify({"ok": True})


@bp.route("/api/php-lab/create", methods=["POST"])
def create_api():
    data = request.get_json(force=True)
    ws = _ws(data.get("workspace", "default"))
    path = create_file(ws, data.get("name", ""), data.get("content", "<?php\n"))
    return jsonify({"ok": True, "name": path.relative_to(ws).as_posix()})
