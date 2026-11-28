from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CUR = ROOT / "data" / "curriculum"
CONTENT = ROOT / "data" / "content"
CUR.mkdir(parents=True, exist_ok=True)
CONTENT.mkdir(parents=True, exist_ok=True)

MODULES = [
    {"id":"m1","number":1,"title":"Pengenalan Web Development","semester":1,"week_start":1,"week_end":2,"focus":"Pengenalan Web Development","description":"Fondasi cara kerja web, browser, client-server, dan struktur proyek.","objectives":["Memahami cara kerja web","Menyiapkan lingkungan kerja","Membuat halaman web pertama"]},
    {"id":"m2","number":2,"title":"HTML Fundamental","semester":1,"week_start":3,"week_end":5,"focus":"HTML Fundamental","description":"Membangun struktur konten web dengan HTML semantik.","objectives":["Menulis HTML valid","Menggunakan elemen semantik","Membuat form dan tabel"]},
    {"id":"m3","number":3,"title":"CSS Fundamental","semester":1,"week_start":6,"week_end":9,"focus":"CSS Fundamental","description":"Mengatur tampilan, layout, dan responsivitas dengan CSS.","objectives":["Memahami box model","Membuat layout Flexbox/Grid","Membuat halaman responsif"]},
    {"id":"m4","number":4,"title":"JavaScript Fundamental","semester":1,"week_start":10,"week_end":13,"focus":"JavaScript Fundamental","description":"Logika pemrograman JavaScript untuk interaktivitas web.","objectives":["Menggunakan variabel, kondisi, loop","Membuat fungsi","Mengolah array dan object"]},
    {"id":"m5","number":5,"title":"DOM dan Interaktivitas","semester":1,"week_start":14,"week_end":16,"focus":"DOM dan Interaktivitas","description":"Manipulasi DOM, event, form, dan penyimpanan lokal.","objectives":["Memanipulasi DOM","Menangani event","Menyimpan data dengan LocalStorage"]},
    {"id":"m6","number":6,"title":"Frontend Project","semester":1,"week_start":17,"week_end":19,"focus":"Frontend Project","description":"Membangun aplikasi frontend terstruktur dengan praktik profesional.","objectives":["Menyusun struktur proyek","Membuat fitur CRUD frontend","Menguji responsivitas"]},
    {"id":"m7","number":7,"title":"Evaluasi Semester 1","semester":1,"week_start":20,"week_end":20,"focus":"Evaluasi Semester 1","description":"Review, ujian, praktik, dan refleksi semester 1.","objectives":["Mereview materi frontend","Mengerjakan evaluasi","Mempresentasikan hasil"]},
    {"id":"m8","number":8,"title":"Konsep Backend dan MVC","semester":2,"week_start":1,"week_end":3,"focus":"Konsep Backend dan MVC","description":"Memahami backend, HTTP, routing, dan pola MVC.","objectives":["Menjelaskan arsitektur client-server","Memahami MVC","Merancang alur request-response"]},
    {"id":"m9","number":9,"title":"PHP Fundamental","semester":2,"week_start":4,"week_end":7,"focus":"PHP Fundamental","description":"Dasar pemrograman PHP untuk aplikasi web dinamis.","objectives":["Menulis sintaks PHP","Memproses form","Menggunakan session dan validasi"]},
    {"id":"m10","number":10,"title":"Database dan SQL","semester":2,"week_start":8,"week_end":11,"focus":"Database dan SQL","description":"Perancangan database dan query SQL dasar hingga relasi.","objectives":["Mendesain tabel dan relasi","Menulis query CRUD SQL","Menggunakan JOIN dan agregasi"]},
    {"id":"m11","number":11,"title":"PHP dan Database","semester":2,"week_start":12,"week_end":14,"focus":"PHP dan Database","description":"Integrasi PHP dengan database menggunakan PDO dan CRUD aman.","objectives":["Menghubungkan PHP ke database","Membuat CRUD","Menerapkan validasi dan keamanan dasar"]},
    {"id":"m12","number":12,"title":"Implementasi MVC PHP","semester":2,"week_start":15,"week_end":17,"focus":"Implementasi MVC PHP","description":"Membangun aplikasi PHP dengan struktur MVC profesional.","objectives":["Memisahkan Model View Controller","Membuat routing","Membangun CRUD MVC"]},
    {"id":"m13","number":13,"title":"Final Fullstack Project","semester":2,"week_start":18,"week_end":19,"focus":"Final Fullstack Project","description":"Proyek fullstack dengan fitur login, CRUD, database, dan MVC.","objectives":["Merancang aplikasi fullstack","Mengimplementasikan fitur wajib","Menguji dan memperbaiki bug"]},
    {"id":"m14","number":14,"title":"Ujian dan Presentasi","semester":2,"week_start":20,"week_end":20,"focus":"Ujian dan Presentasi","description":"Ujian teori, praktik live coding, dan presentasi proyek.","objectives":["Mengerjakan ujian teori/praktik","Mempresentasikan proyek","Melakukan refleksi akhir"]},
]

WEEK_TOPICS = {
    1:("Cara Kerja Internet dan Website","Memahami bagaimana browser, internet, dan server bekerja sama menampilkan website.",["Menjelaskan client-server","Membedakan frontend/backend","Membuka DevTools browser"],"html"),
    2:("HTTP, Struktur Folder, dan Alat Kerja","Mengenal HTTP/HTTPS, struktur folder proyek, dan alat kerja web developer.",["Menjelaskan HTTP/HTTPS","Membuat struktur folder proyek","Menggunakan text editor dan browser"],"html"),
    3:("Struktur Dasar HTML","Menulis dokumen HTML yang valid dengan elemen dasar.",["Menulis struktur HTML5","Menggunakan heading/paragraf","Menjalankan file HTML di browser"],"html"),
    4:("Teks, Link, Gambar, dan Daftar","Menampilkan konten teks, tautan, gambar, dan daftar.",["Membuat link dan gambar","Menggunakan list","Menata konten artikel sederhana"],"html"),
    5:("Tabel, Form, dan Semantic HTML","Membuat tabel, formulir, dan struktur semantik HTML.",["Membuat tabel data","Membuat form input","Menggunakan elemen semantic"],"html"),
    6:("Dasar CSS dan Selector","Menghubungkan CSS dan menggunakan selector untuk mengatur tampilan.",["Menulis sintaks CSS","Menggunakan selector","Mengatur warna dan font"],"css"),
    7:("Box Model, Margin, Padding, Border","Memahami box model sebagai dasar layout CSS.",["Menjelaskan box model","Mengatur spacing","Membuat card sederhana"],"css"),
    8:("Flexbox dan Layout Navigasi","Menyusun layout dengan Flexbox untuk navbar dan card.",["Menggunakan Flexbox","Membuat navbar","Menyusun card responsif"],"css"),
    9:("Grid, Responsive Design, dan Media Query","Membuat layout grid yang responsif di berbagai layar.",["Menggunakan CSS Grid","Menulis media query","Menguji tampilan mobile"],"css"),
    10:("Dasar JavaScript: Variabel dan Tipe Data","Mengenal variabel, tipe data, dan operator JavaScript.",["Mendeklarasikan variabel","Menggunakan tipe data","Menjalankan kode di console"],"javascript"),
    11:("Percabangan dan Perulangan","Mengontrol alur program dengan if/else dan loop.",["Menggunakan if/else","Menggunakan for/while","Membuat logika sederhana"],"javascript"),
    12:("Fungsi, Array, dan Object","Menyusun kode dengan fungsi, array, dan object.",["Membuat fungsi","Mengolah array","Menggunakan object"],"javascript"),
    13:("Event, Error Handling, dan Debugging","Menangani event dan memperbaiki error JavaScript.",["Menangani event click/input","Membaca pesan error","Melakukan debugging sederhana"],"javascript"),
    14:("DOM Selection dan Manipulasi","Memilih dan mengubah elemen HTML lewat DOM.",["Menggunakan querySelector","Mengubah teks/style","Membuat konten dinamis"],"javascript"),
    15:("Form Handling dan Validasi","Memvalidasi input form dan memberi umpan balik.",["Mengambil nilai form","Memvalidasi input","Menampilkan pesan error"],"javascript"),
    16:("LocalStorage dan JSON","Menyimpan data sederhana di browser dengan LocalStorage.",["Menggunakan JSON","Menyimpan/memuat LocalStorage","Membuat data persisten"],"javascript"),
    17:("UI/UX Dasar dan Struktur Proyek Frontend","Menyusun proyek frontend yang rapi dan mudah digunakan.",["Menyusun folder proyek","Menerapkan prinsip UI dasar","Membuat komponen sederhana"],"html"),
    18:("Komponen Frontend dan State Sederhana","Membangun komponen dan mengelola state di frontend.",["Memecah UI jadi komponen","Mengelola state","Merender data ke tabel"],"javascript"),
    19:("Testing, Debugging, dan Refactor Frontend","Menguji, memperbaiki, dan merapikan proyek frontend.",["Menguji fitur","Memperbaiki bug","Merapikan kode"],"javascript"),
    20:("Evaluasi Semester 1","Review dan evaluasi kemampuan frontend.",["Mereview materi semester 1","Mengerjakan soal praktik","Mempresentasikan solusi"],"javascript"),
    21:("Konsep Backend, Request, dan Response","Memahami peran backend dalam aplikasi web.",["Menjelaskan request/response","Membedakan frontend/backend","Memahami HTTP method"],"php"),
    22:("Routing, Controller, dan Konsep MVC","Mengenal alur routing ke controller dalam pola MVC.",["Menjelaskan MVC","Membuat alur routing sederhana","Memisahkan tanggung jawab kode"],"php"),
    23:("Simulasi MVC dan Struktur Folder","Menerapkan struktur folder MVC sederhana.",["Membuat struktur folder MVC","Menempatkan file sesuai peran","Menjelaskan separation of concerns"],"php"),
    24:("Dasar PHP: Sintaks, Variabel, Tipe Data","Menulis skrip PHP dasar.",["Menjalankan PHP","Menggunakan variabel PHP","Menampilkan output"],"php"),
    25:("Percabangan, Perulangan, dan Fungsi PHP","Membuat logika PHP dengan kontrol alur dan fungsi.",["Menggunakan if/else PHP","Menggunakan loop PHP","Membuat fungsi"],"php"),
    26:("Array, Form, GET, dan POST","Memproses data form dengan PHP.",["Menggunakan array asosiatif","Menangani GET/POST","Memvalidasi input sederhana"],"php"),
    27:("Session, Cookie, dan Keamanan Dasar PHP","Mengelola state pengguna dan dasar keamanan.",["Menggunakan session","Memahami cookie","Menerapkan validasi dasar"],"php"),
    28:("Konsep Database dan ERD","Memahami database relasional dan perancangan ERD.",["Menjelaskan tabel, field, record","Membuat ERD sederhana","Menentukan primary key"],"sql"),
    29:("SQL Dasar: CREATE, INSERT, SELECT","Membuat tabel dan mengelola data dasar.",["Membuat tabel","Menambah data","Menampilkan data"],"sql"),
    30:("SQL UPDATE, DELETE, WHERE, ORDER BY","Mengubah dan memfilter data SQL.",["Mengubah data","Menghapus data","Memfilter dan mengurutkan"],"sql"),
    31:("Relasi, JOIN, dan Agregasi","Menghubungkan tabel dan menghitung data.",["Menggunakan foreign key","Menulis JOIN","Menggunakan COUNT/SUM/GROUP BY"],"sql"),
    32:("Koneksi PHP ke Database dengan PDO","Menghubungkan PHP ke SQLite/MySQL dengan PDO.",["Membuat koneksi PDO","Menjalankan query aman","Menangani error koneksi"],"php"),
    33:("CRUD PHP dan Database","Membuat fitur Create Read Update Delete.",["Membuat form tambah data","Menampilkan data tabel","Mengedit dan menghapus data"],"php"),
    34:("Validasi, Prepared Statement, dan Keamanan","Mengamankan aplikasi CRUD.",["Menggunakan prepared statement","Mencegah SQL injection","Menggunakan password_hash"],"php"),
    35:("Struktur MVC PHP dan Router","Membangun kerangka MVC PHP.",["Membuat router sederhana","Memisahkan controller/view","Mengatur struktur folder"],"php"),
    36:("Model, Controller, dan View","Mengimplementasikan alur MVC pada fitur data.",["Membuat model","Membuat controller","Merender view"],"php"),
    37:("CRUD MVC dan Layout Template","Menyelesaikan CRUD dalam pola MVC.",["Membuat CRUD MVC","Menggunakan layout","Menangani error aplikasi"],"php"),
    38:("Perencanaan Final Fullstack Project","Merancang proyek fullstack akhir.",["Menentukan fitur proyek","Merancang database","Membagi tugas pengerjaan"],"php"),
    39:("Implementasi dan Pengujian Fullstack Project","Membangun dan menguji aplikasi fullstack.",["Mengimplementasikan fitur wajib","Menguji alur pengguna","Memperbaiki bug"],"php"),
    40:("Ujian, Presentasi, dan Refleksi","Evaluasi akhir kompetensi web development.",["Mengerjakan ujian teori/praktik","Mempresentasikan proyek","Merefleksikan proses belajar"],"php"),
}
