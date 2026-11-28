"""Konfigurasi lokal aplikasi WEBDEV CLASSROOM LAB."""

from __future__ import annotations

import os
import secrets
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
APP_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"
PROJECTS_DIR = PROJECT_ROOT / "projects"
RUNTIME_DIR = PROJECT_ROOT / "runtime"
VENDOR_DIR = APP_DIR / "static" / "vendor"
BACKUP_DIR = PROJECT_ROOT / "backups"
LOG_DIR = DATA_DIR

for directory in (DATA_DIR, PROJECTS_DIR, VENDOR_DIR, BACKUP_DIR, LOG_DIR):
    directory.mkdir(parents=True, exist_ok=True)


def _secret_key() -> str:
    """Baca atau buat kunci rahasia lokal untuk session Flask."""
    key_path = DATA_DIR / "secret.key"
    if key_path.exists():
        stored = key_path.read_text(encoding="utf-8").strip()
        if stored:
            return stored
    generated = secrets.token_hex(32)
    key_path.write_text(generated, encoding="utf-8")
    return generated


class Config:
    """Konfigurasi dasar Flask."""

    SECRET_KEY = os.environ.get("WEBDEVLAB_SECRET_KEY") or _secret_key()
    DATABASE = os.environ.get("WEBDEVLAB_DB") or str(DATA_DIR / "webdevlab.db")
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
    TEMPLATES_AUTO_RELOAD = False
    SEND_FILE_MAX_AGE_DEFAULT = 0
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    PREFERRED_URL_SCHEME = "http"
    APP_NAME = "WEBDEV CLASSROOM LAB"
    APP_VERSION = "1.0.0-phase1"
    HOST = "127.0.0.1"
    PORT = int(os.environ.get("WEBDEVLAB_PORT", "5000"))
