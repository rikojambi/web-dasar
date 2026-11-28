"""Database playground SQLite."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from flask import Blueprint, jsonify, render_template, request

from ..config import PROJECT_ROOT

bp = Blueprint("sql_lab", __name__)
DB_DIR = PROJECT_ROOT / "data" / "sql_playground"
DB_DIR.mkdir(parents=True, exist_ok=True)

SAMPLE_DBS = {
    "db_sekolah": {
        "label": "db_sekolah",
        "schema": """
CREATE TABLE IF NOT EXISTS siswa (id INTEGER PRIMARY KEY AUTOINCREMENT, nis TEXT UNIQUE, nama TEXT, kelas TEXT, jurusan TEXT);
CREATE TABLE IF NOT EXISTS nilai (id INTEGER PRIMARY KEY AUTOINCREMENT, siswa_id INTEGER, mapel TEXT, nilai INTEGER, FOREIGN KEY(siswa_id) REFERENCES siswa(id));
""",
        "seed": """
INSERT OR IGNORE INTO siswa(id,nis,nama,kelas,jurusan) VALUES
(1,'1001','Alya Putri','XI PPLG 1','PPLG'),(2,'1002','Bima Saputra','XI PPLG 1','PPLG'),(3,'1003','Citra Dewi','XII PPLG 2','PPLG');
INSERT OR IGNORE INTO nilai(id,siswa_id,mapel,nilai) VALUES (1,1,'Pemrograman Web',92),(2,2,'Pemrograman Web',85),(3,3,'Basis Data',88);
""",
    },
    "db_perpustakaan": {
        "label": "db_perpustakaan",
        "schema": """
CREATE TABLE IF NOT EXISTS buku (id INTEGER PRIMARY KEY AUTOINCREMENT, judul TEXT, penulis TEXT, stok INTEGER);
CREATE TABLE IF NOT EXISTS peminjaman (id INTEGER PRIMARY KEY AUTOINCREMENT, buku_id INTEGER, nama_peminjam TEXT, tanggal_pinjam TEXT, FOREIGN KEY(buku_id) REFERENCES buku(id));
""",
        "seed": """
INSERT OR IGNORE INTO buku(id,judul,penulis,stok) VALUES (1,'Dasar Web','Rina',5),(2,'PHP untuk SMK','Dedi',3),(3,'Basis Data','Sari',4);
INSERT OR IGNORE INTO peminjaman(id,buku_id,nama_peminjam,tanggal_pinjam) VALUES (1,1,'Alya','2026-07-10'),(2,2,'Bima','2026-07-11');
""",
    },
    "db_kasir": {
        "label": "db_kasir",
        "schema": """
CREATE TABLE IF NOT EXISTS produk (id INTEGER PRIMARY KEY AUTOINCREMENT, nama TEXT, harga INTEGER, stok INTEGER);
CREATE TABLE IF NOT EXISTS transaksi (id INTEGER PRIMARY KEY AUTOINCREMENT, produk_id INTEGER, qty INTEGER, total INTEGER, tanggal TEXT, FOREIGN KEY(produk_id) REFERENCES produk(id));
""",
        "seed": """
INSERT OR IGNORE INTO produk(id,nama,harga,stok) VALUES (1,'Pulpen',3000,50),(2,'Buku Tulis',6000,30),(3,'Penggaris',4000,20);
INSERT OR IGNORE INTO transaksi(id,produk_id,qty,total,tanggal) VALUES (1,1,2,6000,'2026-07-10'),(2,2,1,6000,'2026-07-10');
""",
    },
    "db_inventaris": {
        "label": "db_inventaris",
        "schema": """
CREATE TABLE IF NOT EXISTS barang (id INTEGER PRIMARY KEY AUTOINCREMENT, nama TEXT, jumlah INTEGER, kondisi TEXT);
CREATE TABLE IF NOT EXISTS peminjaman_barang (id INTEGER PRIMARY KEY AUTOINCREMENT, barang_id INTEGER, peminjam TEXT, status TEXT, FOREIGN KEY(barang_id) REFERENCES barang(id));
""",
        "seed": """
INSERT OR IGNORE INTO barang(id,nama,jumlah,kondisi) VALUES (1,'Laptop',15,'Baik'),(2,'Proyektor',2,'Baik'),(3,'Kabel HDMI',10,'Cukup');
INSERT OR IGNORE INTO peminjaman_barang(id,barang_id,peminjam,status) VALUES (1,1,'Lab RPL','Dipinjam'),(2,2,'Ruang Guru','Kembali');
""",
    },
}


def _db_path(name: str) -> Path:
    if name not in SAMPLE_DBS:
        raise ValueError("Database tidak dikenal.")
    return DB_DIR / f"{name}.db"


def ensure_sample_db(name: str) -> Path:
    path = _db_path(name)
    conn = sqlite3.connect(path)
    try:
        conn.executescript(SAMPLE_DBS[name]["schema"])
        # seed only if empty
        cur = conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")
        tables = [r[0] for r in cur.fetchall()]
        empty = True
        for t in tables:
            count = conn.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0]
            if count > 0:
                empty = False
                break
        if empty:
            conn.executescript(SAMPLE_DBS[name]["seed"])
        conn.commit()
    finally:
        conn.close()
    return path


def reset_sample_db(name: str) -> Path:
    path = _db_path(name)
    if path.exists():
        path.unlink()
    return ensure_sample_db(name)


def _schema_info(conn: sqlite3.Connection) -> list[dict]:
    tables = conn.execute("SELECT name, sql FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name").fetchall()
    result = []
    for name, sql in tables:
        cols = conn.execute(f'PRAGMA table_info("{name}")').fetchall()
        result.append({"name": name, "sql": sql, "columns": [{"name": c[1], "type": c[2], "pk": bool(c[5])} for c in cols]})
    return result


@bp.route("/sql-lab")
def index():
    for name in SAMPLE_DBS:
        ensure_sample_db(name)
    current = request.args.get("db", "db_sekolah")
    if current not in SAMPLE_DBS:
        current = "db_sekolah"
    conn = sqlite3.connect(_db_path(current))
    conn.row_factory = sqlite3.Row
    try:
        schema = _schema_info(conn)
    finally:
        conn.close()
    return render_template("pages/sql_lab.html", dbs=SAMPLE_DBS, current=current, schema=schema)


@bp.route("/api/sql-lab/query", methods=["POST"])
def query():
    data = request.get_json(force=True)
    name = data.get("db", "db_sekolah")
    sql = (data.get("sql") or "").strip()
    if name not in SAMPLE_DBS:
        return jsonify({"ok": False, "error": "Database tidak dikenal."}), 400
    if not sql:
        return jsonify({"ok": False, "error": "Query kosong."}), 400
    ensure_sample_db(name)
    conn = sqlite3.connect(_db_path(name))
    conn.row_factory = sqlite3.Row
    try:
        cur = conn.cursor()
        cur.execute(sql)
        if cur.description:
            rows = [dict(r) for r in cur.fetchall()]
            columns = [d[0] for d in cur.description]
            conn.commit()
            return jsonify({"ok": True, "type": "rows", "columns": columns, "rows": rows, "rowcount": len(rows)})
        conn.commit()
        return jsonify({"ok": True, "type": "exec", "rowcount": cur.rowcount, "message": f"Query berhasil. Baris terpengaruh: {cur.rowcount}."})
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 400
    finally:
        conn.close()


@bp.route("/api/sql-lab/schema")
def schema():
    name = request.args.get("db", "db_sekolah")
    ensure_sample_db(name)
    conn = sqlite3.connect(_db_path(name))
    try:
        return jsonify({"ok": True, "schema": _schema_info(conn)})
    finally:
        conn.close()


@bp.route("/api/sql-lab/reset", methods=["POST"])
def reset():
    data = request.get_json(force=True)
    name = data.get("db", "db_sekolah")
    if name not in SAMPLE_DBS:
        return jsonify({"ok": False, "error": "Database tidak dikenal."}), 400
    reset_sample_db(name)
    return jsonify({"ok": True, "message": f"{name} berhasil di-reset."})
