# WEBDEV CLASSROOM LAB

Laboratorium pembelajaran pemrograman web offline untuk guru SMK kelas XI/XII
jurusan PPLG. Aplikasi berjalan sepenuhnya lokal di Windows menggunakan Flask,
SQLite, dan browser.

> **Status saat ini:** Fase 1 — Foundation selesai dan teruji. Fitur live coding,
> PHP, database playground, dan penilaian akan ditambahkan pada fase berikutnya
> sesuai `DEVELOPMENT_ROADMAP.md`.

## Persyaratan

- Windows 10 atau Windows 11
- Python 3.10 atau lebih baru (Python 3.11/3.12 direkomendasikan)
- Browser modern (Edge atau Chrome)
- Koneksi internet **hanya saat instalasi pertama** untuk mengunduh dependensi
- PHP 8.x hanya diperlukan saat Fase 5 tersedia

## Instalasi

1. Ekstrak/letakkan folder aplikasi, misalnya di `C:\WEBDEV_CLASSROOM_LAB`.
2. Jalankan `install.bat` dengan double-click.
3. Tunggu hingga muncul pesan `INSTALASI SELESAI`.
4. Jalankan `start.bat`.
5. Browser akan membuka `http://127.0.0.1:5000`.

`install.bat` melakukan:

- membuat folder `runtime\site-packages`;
- menginstal Flask dan dependensinya secara lokal;
- menyiapkan aset frontend lokal di `app\static\vendor`;
- membuat database SQLite dan data awal 40 minggu;
- membuat kunci rahasia lokal.

## Menjalankan Aplikasi

```bat
start.bat
```

Jika browser tidak terbuka otomatis, buka manual:

```text
http://127.0.0.1:5000
```

## Mematikan Aplikasi

```bat
stop.bat
```

Script membaca PID dari `data\webdevlab.pid` dan menghentikan proses server.

## Backup dan Restore

```bat
backup.bat
```

 Backup dibuat sebagai file ZIP di folder `backups\` dan berisi database,
pengaturan, catatan guru, proyek, dan aset penting.

```bat
restore.bat
```

Jika dipanggil tanpa argumen, script akan menampilkan daftar backup yang tersedia
dan meminta nama file. Contoh dengan argumen:

```bat
restore.bat backups\webdevlab_20261128_120000.zip
```

Restore akan membuat backup darurat terlebih dahulu sebelum mengganti data.

## Struktur Penting

| Path | Isi |
|---|---|
| `app/` | Kode sumber Flask |
| `data/` | Database SQLite, log, PID, kunci lokal |
| `projects/` | Workspace proyek guru dan siswa |
| `runtime/site-packages/` | Dependensi Python lokal |
| `app/static/vendor/` | Library JavaScript lokal |
| `tests/` | Pengujian otomatis |
| `backups/` | Arsip backup ZIP |

## Pengujian Fase 1

```bat
python -m unittest discover -s tests -v
```

Atau:

```bat
scripts\self_test.bat
```

## Mode Offline

Aplikasi tidak memuat CDN. Semua library JavaScript disimpan di
`app/static/vendor`. Setelah instalasi selesai, koneksi internet tidak diperlukan
untuk menggunakan aplikasi.

## Pengaturan Lokal

Pengaturan dapat diubah melalui menu **Pengaturan**:

- nama guru;
- semester aktif;
- minggu aktif;
- mode guru/siswa;
- tema terang/gelap;
- ukuran teks antarmuka.

Perubahan disimpan di SQLite dan tetap ada setelah aplikasi dimatikan.

## Pemecahan Masalah

### Port 5000 sudah digunakan

Jalankan `stop.bat`, lalu `start.bat` kembali. Jika masih bermasalah, tutup
aplikasi lain yang menggunakan port 5000.

### Python tidak ditemukan

Pastikan Python terpasang dan tercantum di `PATH`. Cek dengan:

```bat
python --version
```

### Instalasi gagal mengunduh dependensi

Periksa koneksi internet saat menjalankan `install.bat`. Setelah berhasil,
aplikasi dapat dipakai tanpa internet.

### Halaman tidak muncul

Lihat `data\server.log`. Pastikan server berjalan dan membuka alamat
`http://127.0.0.1:5000`, bukan alamat internet.

## Dokumentasi Tambahan

- `DEVELOPMENT_ROADMAP.md` — rencana 10 fase dan checklist penerimaan.
- `ARCHITECTURE.md` — arsitektur, struktur folder, database, dan dependensi.

## Catatan Privasi

Tidak ada data siswa yang dikirim ke internet. Seluruh data berada di folder
aplikasi pada komputer lokal.
