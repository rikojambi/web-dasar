# ARSITEKTUR APLIKASI — WEBDEV CLASSROOM LAB

## Gambaran Umum

WEBDEV CLASSROOM LAB adalah aplikasi desktop-local berbasis web yang berjalan
menggunakan Flask pada `127.0.0.1:5000`. Guru menjalankan `start.bat`, lalu
membuka browser. Seluruh data berada di dalam folder aplikasi.

```text
Browser guru/siswa
        |
        | HTTP localhost
        v
Flask application factory (app/__init__.py)
        |
        +-- Blueprint dashboard
        +-- Blueprint navigation
        +-- Blueprint settings
        +-- Blueprint system
        |
        +-- Services (logika bisnis)
        |     +-- database.py
        |     +-- learning_state.py
        |
        +-- SQLite (data/webdevlab.db)
        +-- Templates (Jinja2)
        +-- Static assets (lokal)
        +-- Project workspaces (projects/)
```

## Prinsip Arsitektur

1. **Modular**: setiap fitur besar ditempatkan dalam Blueprint, service, dan template sendiri.
2. **Lokal**: tidak ada CDN, font online, API eksternal, atau telemetri.
3. **Persisten**: konfigurasi dan progres disimpan di SQLite; source project disimpan di folder.
4. **Aman secara default**: query parameterisasi, path dibatasi di dalam workspace, dan eksekusi kode terisolasi pada fase terkait.
5. **Dapat diuji**: konfigurasi database dapat diganti lewat environment variable untuk pengujian.
6. **Non-destruktif**: proses instalasi dan backup/restore tidak menghapus data guru kecuali pengguna secara eksplisit meminta restore.
7. **Bertahap**: blueprint fase berikutnya hanya didaftarkan bila file pendukungnya sudah lengkap, sehingga fase yang sedang ditulis tidak merusak fase yang sudah selesai.

## Struktur Folder

```text
open32/
  app/
    __init__.py              # Application factory
    config.py                # Path dan konfigurasi lokal
    database.py              # Koneksi, skema, seed database
    routes/
      __init__.py
      dashboard.py
      navigation.py
      settings.py
      system.py
    services/
      __init__.py
      learning_state.py
    templates/
      base.html
      dashboard/index.html
      pages/coming_phase.html
      pages/settings.html
      errors/404.html
      errors/500.html
    static/
      css/main.css
      js/app.js
      vendor/                # Aset JavaScript/CSS lokal
  data/                      # SQLite, log, PID, backup sementara
  projects/                  # Workspace proyek guru dan siswa
  runtime/site-packages/     # Dependensi Python lokal hasil install.bat
  scripts/
    init_db.py
    prepare_offline_assets.py
    backup.py
    restore.py
    self_test.py
  tests/
    test_phase1.py
  static_docs/               # Dokumentasi syntax dan glossary (fase berikutnya)
  run.py
  requirements.txt
  install.bat
  start.bat
  stop.bat
  backup.bat
  restore.bat
  README.md
  DEVELOPMENT_ROADMAP.md
  ARCHITECTURE.md
```

## Database Fase 1

Tabel yang dibuat pada Fase 1:

| Tabel | Fungsi |
|---|---|
| `settings` | Konfigurasi lokal: semester, minggu, tema, ukuran teks, mode. |
| `curriculum_weeks` | 40 baris minggu dengan semester dan JP. Konten materi ditambahkan Fase 2. |
| `learning_progress` | Status pembelajaran per minggu. |
| `teacher_notes` | Catatan/jurnal guru per minggu. |
| `app_meta` | Informasi skema dan versi aplikasi. |

Semua query menggunakan placeholder `?`, bukan penggabungan string.

## Dependensi

### Python

- Flask 3.x
- Werkzeug, Jinja2, Click, ItsDangerous, Blinker, MarkupSafe (dependensi Flask)

Dependensi diinstal ke `runtime/site-packages` oleh `install.bat`, sehingga
aplikasi tidak bergantung pada paket global setelah instalasi.

### Frontend Lokal

| Library | Kegunaan | Fase Pemakaian |
|---|---|---|
| CodeMirror 5 | Code editor dengan syntax highlighting | 3 |
| Highlight.js | Syntax highlighting dokumen | 2 |
| Mermaid.js | Diagram alur dan ERD | 2, 6, 7 |
| Lucide | Ikon antarmuka | 1 |
| Chart.js | Grafik progres | 2, 8 |

`scripts/prepare_offline_assets.py` menyalin/mengunduh library ke
`app/static/vendor/` saat instalasi. Aplikasi hanya merujuk ke file lokal.

### Sistem

- Python 3.10+ (direkomendasikan 3.11/3.12; lingkungan saat ini 3.15.2)
- PHP 8.x untuk Fase 5 (belum dibutuhkan Fase 1)
- Windows 10/11

## Keamanan dan Batasan

- Server hanya bind ke `127.0.0.1`, bukan `0.0.0.0`.
- Tidak ada endpoint yang menerima path bebas dari browser.
- Mode debug tidak diaktifkan di `start.bat`.
- Secret key disimpan lokal di `data/secret.key`.
- PHP dan SQL playground akan berjalan di workspace terpisah pada fase terkait.
- Tidak ada pengiriman data ke internet.

## Rencana Integrasi Fase Berikutnya

| Fase | Penambahan Arsitektur |
|---|---|
| 2 | `routes/curriculum.py`, `services/curriculum.py`, `data/curriculum/*.json` |
| 3 | `routes/live_coding.py`, `services/sandbox.py`, workspace `projects/live/` |
| 4 | `routes/js_playground.py`, sandbox iframe dengan `sandbox="allow-scripts"` |
| 5 | `routes/php_lab.py`, `services/php_server.py`, workspace `projects/php/` |
| 6 | `routes/sql_lab.py`, `services/sql_runner.py`, database contoh terpisah |
| 7 | `routes/mvc_lab.py`, template MVC di `projects/mvc/` |
| 8 | `routes/assessment.py`, `services/grading.py` |
| 9 | `routes/projects.py`, `services/project_archive.py` |
| 10 | Pengujian menyeluruh dan packaging final |
