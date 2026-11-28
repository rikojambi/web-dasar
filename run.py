"""Entry point untuk menjalankan WEBDEV CLASSROOM LAB secara lokal."""

from __future__ import annotations

import os
import webbrowser
from pathlib import Path

from app import create_app
from app.config import Config, DATA_DIR


def write_pid() -> None:
    pid_file = Path(DATA_DIR) / "webdevlab.pid"
    pid_file.write_text(str(os.getpid()), encoding="utf-8")


def main() -> None:
    app = create_app()
    host = os.environ.get("WEBDEVLAB_HOST", Config.HOST)
    port = int(os.environ.get("WEBDEVLAB_PORT", str(Config.PORT)))
    write_pid()
    url = f"http://{host}:{port}"
    if os.environ.get("WEBDEVLAB_OPEN_BROWSER", "1") == "1":
        try:
            webbrowser.open(url)
        except Exception:
            pass
    print(f"WEBDEV CLASSROOM LAB berjalan di {url}")
    app.run(host=host, port=port, debug=False, use_reloader=False)


if __name__ == "__main__":
    main()
