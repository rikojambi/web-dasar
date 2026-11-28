"""Layanan data kurikulum, materi, dan pencarian."""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

from ..config import PROJECT_ROOT

CURRICULUM_PATH = PROJECT_ROOT / "data" / "curriculum" / "curriculum.json"


@lru_cache(maxsize=1)
def load_curriculum() -> dict[str, Any]:
    if not CURRICULUM_PATH.exists():
        return {"meta": {}, "modules": [], "weeks": []}
    with CURRICULUM_PATH.open("r", encoding="utf-8") as f:
        data = json.load(f)
    data.setdefault("meta", {})
    data.setdefault("modules", [])
    data.setdefault("weeks", [])
    return data


def clear_cache() -> None:
    load_curriculum.cache_clear()


def modules() -> list[dict[str, Any]]:
    return load_curriculum().get("modules", [])


def weeks() -> list[dict[str, Any]]:
    return load_curriculum().get("weeks", [])


def get_module(module_id: str) -> dict[str, Any] | None:
    for m in modules():
        if str(m.get("id")) == str(module_id):
            return m
    return None


def get_week(week_id: int) -> dict[str, Any] | None:
    for w in weeks():
        if int(w.get("id", 0)) == int(week_id):
            return w
    return None


def get_week_by_semester(semester: int, week_number: int) -> dict[str, Any] | None:
    for w in weeks():
        if int(w.get("semester", 0)) == semester and int(w.get("week_number", 0)) == week_number:
            return w
    return None


def weeks_for_semester(semester: int) -> list[dict[str, Any]]:
    return [w for w in weeks() if int(w.get("semester", 0)) == semester]


def modules_for_semester(semester: int) -> list[dict[str, Any]]:
    return [m for m in modules() if int(m.get("semester", 0)) == semester]


def search(query: str) -> list[dict[str, Any]]:
    q = (query or "").strip().lower()
    if not q:
        return []
    results = []
    for w in weeks():
        hay = " ".join(
            [
                str(w.get("title", "")),
                str(w.get("description", "")),
                " ".join(w.get("objectives", [])),
                " ".join(w.get("prerequisites", [])),
                str(w.get("analogy", "")),
            ]
        ).lower()
        if q in hay:
            results.append(w)
    return results
