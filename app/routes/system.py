"""Endpoint sistem untuk pemeriksaan kesehatan aplikasi."""

from __future__ import annotations

from flask import Blueprint, jsonify

from ..services.learning_state import get_system_info

bp = Blueprint("system", __name__)


@bp.route("/healthz")
def healthz():
    info = get_system_info()
    return jsonify(
        {
            "status": "ok",
            "name": info["name"],
            "version": info["version"],
            "schema_version": info["schema_version"],
            "weeks": info["weeks"],
        }
    )
