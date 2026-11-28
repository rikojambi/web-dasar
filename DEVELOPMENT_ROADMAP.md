# DEVELOPMENT ROADMAP — WEBDEV CLASSROOM LAB

Dokumen ini menjadi catatan resmi progres pembangunan aplikasi. Setiap fase harus
selesai, diuji, diperbaiki, dan didokumentasikan sebelum fase berikutnya dimulai.

## Status Ringkas

| Fase | Nama | Status | Tanggal Selesai |
|---|---|---|---|
| 1 | Foundation | Selesai (baseline) | 2026-11-28 |
| 2 | Curriculum Engine | Selesai (baseline, konten perlu pengayaan) | 2026-11-28 |
| 3 | Frontend Live Coding | Selesai (MVP) | 2026-11-28 |
| 4 | JavaScript Playground | Selesai (MVP via Live Coding) | 2026-11-28 |
| 5 | PHP Environment | Selesai (MVP, runtime PHP disertakan) | 2026-11-28 |
| 6 | Database Playground | Selesai (MVP) | 2026-11-28 |
| 7 | MVC Lab | Parsial (template ada, UI lab belum lengkap) | - |
| 8 | Practice and Assessment | Selesai (MVP) | 2026-11-28 |
| 9 | Final Project | Parsial (template/export/import ada) | - |
| 10 | Testing and Packaging | Parsial (tes dasar lulus, packaging final belum) | - |

## Prinsip Pembangunan

1. Aplikasi berjalan lokal di Windows 10/11 menggunakan `localhost`.
2. Tidak ada CDN dan tidak ada permintaan internet saat aplikasi digunakan.
3. Data guru dan siswa disimpan di folder lokal proyek.
4. Pembaruan aplikasi tidak boleh menghapus proyek dan catatan guru.
5. Setiap fitur harus dapat digunakan, bukan sekadar tombol tampilan.
6. Bahasa antarmuka dan materi adalah bahasa Indonesia.

---

## FASE 1 — FOUNDATION

### Tujuan

Membangun fondasi aplikasi yang stabil: struktur proyek, lingkungan Python,
database SQLite, dashboard, sidebar, navigasi, pengaturan dasar, mode offline,
serta skrip instalasi dan peluncuran Windows.

### Lingkup

- [x] Analisis spesifikasi dan penentuan arsitektur.
- [x] Pembuatan `DEVELOPMENT_ROADMAP.md`.
- [x] Pembuatan `README.md`.
- [x] Pembuatan struktur folder modular.
- [x] Penentuan dependensi dan daftar aset lokal.
- [x] Inisialisasi database SQLite sebanyak 40 minggu.
- [x] Dashboard dengan ringkasan semester, minggu, dan status pembelajaran.
- [x] Sidebar dengan seluruh menu utama yang terhubung ke rute nyata.
- [x] Pengaturan tema, ukuran teks, semester, minggu, dan mode pengguna.
- [x] Halaman status fase untuk modul yang akan dibangun pada fase berikutnya.
- [x] Skrip `install.bat`, `start.bat`, `stop.bat`, `backup.bat`, `restore.bat`.
- [x] Aset frontend lokal tanpa CDN saat runtime.
- [x] Pengujian otomatis dan uji server langsung.

### Checklist Penerimaan

- [x] `python -m unittest discover -s tests -v` lolos seluruhnya (11 pengujian).
- [x] `python run.py` menyajikan aplikasi pada `http://127.0.0.1:5000`.
- [x] `start.bat` dan `stop.bat` berhasil diuji dengan server nyata.
- [x] Semua tautan sidebar menghasilkan halaman HTTP 200.
- [x] Perubahan pengaturan tersimpan di SQLite setelah aplikasi dimatikan.
- [x] Aplikasi tidak memuat resources dari CDN.
- [x] Backup dan restore berhasil diuji (nilai `teacher_name` kembali ke nilai cadangan).
- [x] Tidak ada perubahan yang menghapus folder `data/` atau `projects/`.

### Catatan Fase 1

Fase 1 tidak mengklaim modul live coding, PHP, database playground, atau penilaian
sebagai selesai. Menu-menu tersebut sudah terhubung dan menampilkan status fase
yang jujur, bukan tombol dekoratif.

Pendaftaran blueprint dibuat bertahap: modul Fase 2 dan seterusnya hanya aktif
setelah file pendukungnya lengkap. Ini mencegah aplikasi rusak saat sebuah fase
sedang ditulis. File awal Fase 2 yang muncul selama pengembangan tidak dihapus,
tetapi belum diaktifkan sampai checklist Fase 2 selesai.

---

## FASE 2 — CURRICULUM ENGINE

### Target

- Kurikulum 40 minggu dan 320 JP lengkap.
- 14 modul sesuai spesifikasi.
- Format materi 16 poin yang konsisten.
- Tujuan pembelajaran, prasyarat, konsep, analogi, contoh, dan refleksi.
- Navigasi per semester dan per minggu.
- Status pembelajaran: belum diajarkan, sedang diajarkan, selesai, perlu pengulangan.

### Checklist Penerimaan

- [ ] 40 minggu dapat dibuka satu per satu.
- [ ] Semua materi berbahasa Indonesia.
- [ ] Progres guru tersimpan di SQLite.
- [ ] Pencarian materi berfungsi.

---

## FASE 3 — FRONTEND LIVE CODING

### Target

- File explorer, editor kode, dan live preview tiga panel.
- Syntax highlighting, line number, auto indentation, autocomplete, search/replace.
- Preview desktop, tablet, mobile, fullscreen.
- Step-by-step coding dan code reveal mode.
- Presentation mode untuk IFP/proyektor.
- Live error demonstration.

### Checklist Penerimaan

- [ ] Perubahan HTML/CSS/JS langsung tampil di preview sandbox.
- [ ] Langkah demonstrasi dapat maju dan mundur.
- [ ] Mode presentasi dapat diakses via keyboard.
- [ ] Kode guru dapat disimpan dan di-reset.

---

## FASE 4 — JAVASCRIPT PLAYGROUND

### Target

- Console interaktif yang aman.
- Eksperimen DOM, event, LocalStorage, dan JSON.
- Debugging dasar dan tantangan coding.

### Checklist Penerimaan

- [ ] Console menampilkan hasil `console.log`.
- [ ] Error JavaScript tampil tanpa merusak dashboard.
- [ ]Challenge dapat dijalankan dan dinilai.

---

## FASE 5 — PHP ENVIRONMENT

### Target

- PHP 8.x lokal dengan server built-in terisolasi.
- Editor PHP, project workspace, error console, browser preview.
- Pemisahan sandbox demonstrasi dan proyek siswa.

### Checklist Penerimaan

- [ ] PHP terdeteksi atau installer memberikan petunjuk jelas.
- [ ] Kode PHP dijalankan melalui server lokal, bukan shell eval.
- [ ] Error PHP ditampilkan di console.

---

## FASE 6 — DATABASE PLAYGROUND

### Target

- Query editor SQLite.
- Database contoh: `db_sekolah`, `db_perpustakaan`, `db_kasir`, `db_inventaris`.
- CRUD lewat antarmuka dan SQL.
- Visualisasi ERD dengan Mermaid.
- Reset database contoh.
- Integrasi MySQL/MariaDB opsional.

### Checklist Penerimaan

- [ ] Query SELECT/INSERT/UPDATE/DELETE berjalan lokal.
- [ ] Reset database mengembalikan data awal.
- [ ] ERD menampilkan relasi.

---

## FASE 7 — MVC LAB

### Target

- Template MVC PHP lengkap.
- Router, controller, model, view, config, storage.
- CRUD bertahap dari nol.

### Checklist Penerimaan

- [ ] Proyek MVC template dapat dijalankan di server PHP lokal.
- [ ] Setiap folder dan file memiliki penjelasan.

---

## FASE 8 — PRACTICE AND ASSESSMENT

### Target

- Latihan per minggu sesuai ketentuan.
- Bank soal berjenjang.
- Kuis, prediksi output, debugging, coding challenge.
- Rubrik penilaian proyek.
- Ekspor CSV/Excel.

### Checklist Penerimaan

- [ ] Solusi guru tersembunyi sampai siswa mencoba.
- [ ] Nilai tersimpan di SQLite.
- [ ] Ekspor CSV dapat dibuka.

---

## FASE 9 — FINAL PROJECT

### Target

- 12 template proyek.
- Enam pilihan proyek final fullstack.
- Import/export ZIP dan versioning sederhana.

### Checklist Penerimaan

- [ ] Semua template memiliki source code lengkap dan dapat dijalankan.
- [ ] Import tidak menimpa project lain tanpa konfirmasi.

---

## FASE 10 — TESTING AND PACKAGING

### Target

- Uji seluruh fitur dan offline test.
- Uji Windows 10/11 dan laptop RAM 8–16 GB.
- Uji keamanan dasar.
- Backup/restore final.
- Dokumentasi penggunaan guru.
- Installer dan launcher final.

### Checklist Penerimaan

- [ ] Semua fase ditandai selesai.
- [ ] Tidak ada permintaan jaringan saat runtime.
- [ ] `start.bat`, `stop.bat`, `backup.bat`, `restore.bat` terverifikasi.
- [ ] README mencakup instalasi, penggunaan, pemecahan masalah, dan cadangan.

---

## Log Perubahan

| Tanggal | Fase | Catatan |
|---|---|---|
| 2026-11-28 | 1 | Roadmap dan arsitektur dibuat; implementasi fondasi dimulai. |
| 2026-11-28 | 1 | Fase 1 selesai: Flask + SQLite, 40 minggu, dashboard, sidebar, pengaturan, 23 aset lokal, 11 tes lolos, start/stop/backup/restore terverifikasi. |
