"""Rute navigasi dan halaman status fase modul."""

from __future__ import annotations

from flask import Blueprint, render_template, request

from ..config import PROJECT_ROOT

bp = Blueprint("navigation", __name__)

CURRICULUM_READY = (
    PROJECT_ROOT / "data" / "curriculum" / "curriculum.json"
).exists() and (
    PROJECT_ROOT / "app" / "templates" / "pages" / "curriculum.html"
).exists()


def _template_ready(name: str) -> bool:
    return (PROJECT_ROOT / "app" / "templates" / "pages" / f"{name}.html").exists()


FEATURE_READY = {
    "kurikulum": CURRICULUM_READY,
    "materi": CURRICULUM_READY,
    "progress": CURRICULUM_READY,
    "live-coding": _template_ready("live_coding"),
    "playground": _template_ready("playground"),
    "contoh-proyek": _template_ready("projects"),
    "praktikum": _template_ready("practice"),
    "bank-soal": _template_ready("question_bank"),
    "evaluasi": _template_ready("assessment"),
}

NAV_GROUPS = [
    {
        "label": "Utama",
        "items": [
            {"slug": "dashboard", "label": "Dashboard", "icon": "layout-dashboard", "url": "/"},
            {"slug": "kurikulum", "label": "Kurikulum", "icon": "calendar-days", "url": "/kurikulum"},
            {"slug": "materi", "label": "Materi Pembelajaran", "icon": "book-open", "url": "/materi"},
        ],
    },
    {
        "label": "Laboratorium",
        "items": [
            {"slug": "live-coding", "label": "Live Coding", "icon": "code-2", "url": "/live-coding"},
            {"slug": "playground", "label": "Playground", "icon": "terminal-square", "url": "/playground"},
            {"slug": "contoh-proyek", "label": "Contoh Proyek", "icon": "folder-git-2", "url": "/contoh-proyek"},
            {"slug": "praktikum", "label": "Praktikum", "icon": "flask-conical", "url": "/praktikum"},
        ],
    },
    {
        "label": "Penilaian",
        "items": [
            {"slug": "bank-soal", "label": "Bank Soal", "icon": "library-big", "url": "/bank-soal"},
            {"slug": "evaluasi", "label": "Evaluasi", "icon": "clipboard-check", "url": "/evaluasi"},
            {"slug": "progress", "label": "Progress Pembelajaran", "icon": "chart-no-axes-column-increasing", "url": "/progress"},
        ],
    },
    {
        "label": "Sistem",
        "items": [
            {"slug": "pengaturan", "label": "Pengaturan", "icon": "settings", "url": "/pengaturan"},
        ],
    },
]

MODULE_INFO = {
    "kurikulum": {
        "title": "Kurikulum",
        "phase": "Fase 2",
        "icon": "calendar-days",
        "description": "Peta pembelajaran 40 minggu dan 320 JP akan menampilkan seluruh modul, tujuan, dan urutan materi secara lengkap.",
        "features": [
            "Struktur 2 semester × 20 minggu × 8 JP",
            "14 modul frontend, backend, dan fullstack",
            "Navigasi per semester dan pencarian materi",
        ],
    },
    "materi": {
        "title": "Materi Pembelajaran",
        "phase": "Fase 2",
        "icon": "book-open",
        "description": "Materi akan disajikan dalam 16 format pembelajaran konsisten, termasuk analogi, kode berbaris, dan refleksi.",
        "features": [
            "Penjelasan konsep dan analogi sehari-hari",
            "Contoh kode yang dapat dijalankan",
            "Kesalahan umum dan tantangan coding",
        ],
    },
    "live-coding": {
        "title": "Live Coding",
        "phase": "Fase 3",
        "icon": "code-2",
        "description": "Lingkungan demonstrasi tiga panel dengan editor, file explorer, dan live preview untuk projector serta IFP.",
        "features": [
            "Editor HTML, CSS, dan JavaScript dengan syntax highlighting",
            "Preview desktop, tablet, mobile, dan fullscreen",
            "Step-by-step coding dan code reveal mode",
        ],
    },
    "playground": {
        "title": "Playground",
        "phase": "Fase 4",
        "icon": "terminal-square",
        "description": "Ruang eksperimen JavaScript dengan console, DOM, event, LocalStorage, dan tantangan debugging.",
        "features": [
            "Console dan error viewer",
            "Eksperimen DOM dan LocalStorage",
            "Random coding challenge",
        ],
    },
    "contoh-proyek": {
        "title": "Contoh Proyek",
        "phase": "Fase 9",
        "icon": "folder-git-2",
        "description": "Kumpulan 12 template proyek dengan source code lengkap, tujuan, langkah, hasil akhir, dan tantangan modifikasi.",
        "features": [
            "Template HTML hingga fullstack",
            "Source code siap dijalankan lokal",
            "Export dan import proyek ZIP",
        ],
    },
    "praktikum": {
        "title": "Praktikum",
        "phase": "Fase 8",
        "icon": "flask-conical",
        "description": "Latihan praktik per minggu dengan starter code, petunjuk bertahap, rubrik, dan solusi guru yang tersembunyi.",
        "features": [
            "Lima jenis latihan setiap minggu",
            "Tingkat beginner, intermediate, advanced",
            "Timer praktikum dan autosave",
        ],
    },
    "bank-soal": {
        "title": "Bank Soal",
        "phase": "Fase 8",
        "icon": "library-big",
        "description": "Bank soal berjenjang per modul untuk pemahaman konsek, membaca kode, prediksi output, dan debugging.",
        "features": [
            "Pilihan ganda dan benar/salah",
            "Prediksi output dan debugging challenge",
            "Pembahasan guru",
        ],
    },
    "evaluasi": {
        "title": "Evaluasi",
        "phase": "Fase 8",
        "icon": "clipboard-check",
        "description": "Sistem penilaian praktik dan proyek dengan rubrik enam kriteria serta ekspor hasil ke CSV/Excel.",
        "features": [
            "Kuis, ujian praktik, dan penilaian proyek",
            "Rubrik 30/20/15/15/10/10",
            "Rekap nilai dan ekspor CSV",
        ],
    },
    "progress": {
        "title": "Progress Pembelajaran",
        "phase": "Fase 2",
        "icon": "chart-no-axes-column-increasing",
        "description": "Grafik capaian pembelajaran per minggu dan status penguasaan materi menggunakan Chart.js lokal.",
        "features": [
            "Ringkasan 40 minggu dan 320 JP",
            "Status: belum, sedang, selesai, perlu pengulangan",
            "Jurnal dan catatan guru",
        ],
    },
}

PATH_TO_SLUG = {item["url"].lstrip("/"): item["slug"] for group in NAV_GROUPS for item in group["items"]}
PATH_TO_SLUG["dashboard"] = "dashboard"


def _module_for_slug(slug: str) -> tuple[str, dict[str, object]]:
    if slug == "pengaturan":
        return slug, {
            "title": "Pengaturan",
            "phase": "Fase 1",
            "icon": "settings",
            "description": "Halaman pengaturan aktif dan dapat digunakan untuk mengubah preferensi lokal aplikasi.",
            "features": [],
        }
    return slug, MODULE_INFO.get(slug, MODULE_INFO["kurikulum"])


def _module_status_view(slug: str | None = None):
    if slug is None:
        slug = PATH_TO_SLUG.get(request.path.strip("/"), "dashboard")
    resolved_slug, module = _module_for_slug(slug)
    return render_template("pages/module_status.html", slug=resolved_slug, module=module)


# Rute status untuk modul yang belum diaktifkan.
for _group in NAV_GROUPS:
    for _item in _group["items"]:
        slug = _item["slug"]
        if slug in {"dashboard", "pengaturan"}:
            continue
        if FEATURE_READY.get(slug):
            continue
        bp.add_url_rule(
            _item["url"],
            endpoint=f"module_status_{slug}",
            view_func=_module_status_view,
            defaults={"slug": slug},
        )
