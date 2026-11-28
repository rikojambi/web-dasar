from __future__ import annotations

import os
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "runtime" / "site-packages"))

from app import create_app
from app.database import initialize


class Phase1Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        db_path = str(Path(self.tmp.name) / "test.db")
        os.environ["WEBDEVLAB_DB"] = db_path

        class Cfg:
            SECRET_KEY = "test"
            DATABASE = db_path
            TESTING = True
            APP_NAME = "WEBDEV CLASSROOM LAB"
            APP_VERSION = "test"
            HOST = "127.0.0.1"
            PORT = 5000

        initialize(db_path)
        self.app = create_app(Cfg)
        self.client = self.app.test_client()

    def tearDown(self):
        self.tmp.cleanup()
        os.environ.pop("WEBDEVLAB_DB", None)

    def test_healthz(self):
        r = self.client.get("/healthz")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json()["status"], "ok")

    def test_dashboard(self):
        r = self.client.get("/")
        self.assertEqual(r.status_code, 200)

    def test_sidebar_pages(self):
        for path in ["/kurikulum", "/materi", "/live-coding", "/playground", "/contoh-proyek", "/praktikum", "/bank-soal", "/evaluasi", "/progress", "/pengaturan"]:
            r = self.client.get(path, follow_redirects=True)
            self.assertEqual(r.status_code, 200, path)

    def test_settings_save(self):
        r = self.client.post("/pengaturan", data={
            "action": "settings",
            "teacher_name": "Bu Guru",
            "active_semester": "2",
            "active_week": "3",
            "app_mode": "teacher",
            "theme": "dark",
            "font_scale": "110",
        }, follow_redirects=True)
        self.assertEqual(r.status_code, 200)
        self.assertIn(b"Bu Guru", r.data)

    def test_sql_lab(self):
        r = self.client.get("/sql-lab")
        self.assertEqual(r.status_code, 200)

    def test_api_sql_query(self):
        self.client.get("/sql-lab?db=db_sekolah")
        r = self.client.post("/api/sql-lab/query", json={"db": "db_sekolah", "sql": "SELECT name FROM sqlite_master WHERE type='table'"})
        self.assertEqual(r.status_code, 200)
        self.assertTrue(r.get_json()["ok"])


if __name__ == "__main__":
    unittest.main()
