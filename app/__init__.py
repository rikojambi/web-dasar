"""Application factory untuk WEBDEV CLASSROOM LAB."""

from __future__ import annotations

from flask import Flask, render_template

from .config import Config
from .database import close_db, initialize
from .routes import register_routes
from .services.learning_state import get_setting, get_system_info


def create_app(config_object: object = Config) -> Flask:
    """Buat dan konfigurasikan aplikasi Flask."""
    app = Flask(__name__)
    app.config.from_object(config_object)
    app.json.sort_keys = False

    initialize(app.config["DATABASE"])
    app.teardown_appcontext(close_db)

    register_routes(app)

    @app.context_processor
    def inject_global_context() -> dict[str, object]:
        from .routes.navigation import NAV_GROUPS

        return {
            "app_name": app.config.get("APP_NAME", "WEBDEV CLASSROOM LAB"),
            "app_version": app.config.get("APP_VERSION", "1.0.0"),
            "theme": get_setting("theme", "light"),
            "font_scale": get_setting("font_scale", "100"),
            "app_mode": get_setting("app_mode", "teacher"),
            "teacher_name": get_setting("teacher_name", "Guru"),
            "system_info": get_system_info(),
            "nav_groups": NAV_GROUPS,
        }

    @app.errorhandler(404)
    def not_found(_error):  # type: ignore[no-untyped-def]
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def internal_error(_error):  # type: ignore[no-untyped-def]
        return render_template("errors/500.html"), 500

    return app
