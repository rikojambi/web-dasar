"""Pendaftaran seluruh blueprint aplikasi.

Modul fase berikutnya hanya didaftarkan setelah file pendukungnya lengkap.
Hal ini menjaga aplikasi tetap berjalan meskipun suatu fase sedang ditulis.
"""

from __future__ import annotations

import importlib
from pathlib import Path

from flask import Flask

from ..config import PROJECT_ROOT
from . import dashboard, navigation, settings, system

CURRICULUM_READY = (
    PROJECT_ROOT / "data" / "curriculum" / "curriculum.json"
).exists() and (
    PROJECT_ROOT / "app" / "templates" / "pages" / "curriculum.html"
).exists()

OPTIONAL_BLUEPRINTS: list[tuple[str, bool]] = [
    ("curriculum", CURRICULUM_READY),
    ("live_coding", (PROJECT_ROOT / "app" / "templates" / "pages" / "live_coding.html").exists()),
    ("php_lab", (PROJECT_ROOT / "app" / "templates" / "pages" / "php_lab.html").exists()),
    ("sql_lab", (PROJECT_ROOT / "app" / "templates" / "pages" / "sql_lab.html").exists()),
    ("assessment", (PROJECT_ROOT / "app" / "templates" / "pages" / "assessment.html").exists()),
    ("projects", (PROJECT_ROOT / "app" / "templates" / "pages" / "projects.html").exists()),
]


def _load_optional(module_name: str):
    try:
        return importlib.import_module(f".{module_name}", __name__)
    except Exception:
        return None


def register_routes(app: Flask) -> None:
    """Daftarkan blueprint yang siap digunakan."""
    for module_name, ready in OPTIONAL_BLUEPRINTS:
        if not ready:
            continue
        module = _load_optional(module_name)
        blueprint = getattr(module, "bp", None) if module is not None else None
        if blueprint is not None:
            app.register_blueprint(blueprint)

    app.register_blueprint(dashboard.bp)
    app.register_blueprint(navigation.bp)
    app.register_blueprint(settings.bp)
    app.register_blueprint(system.bp)
