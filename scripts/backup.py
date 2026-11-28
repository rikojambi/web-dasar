from __future__ import annotations

import datetime as dt
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKUPS = ROOT / "backups"
INCLUDE = ["data", "projects", "app/static/vendor", "README.md", "DEVELOPMENT_ROADMAP.md", "ARCHITECTURE.md"]


def main() -> int:
    BACKUPS.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    out = BACKUPS / f"webdevlab_{stamp}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for item in INCLUDE:
            path = ROOT / item
            if not path.exists():
                continue
            if path.is_file():
                zf.write(path, item)
            else:
                for f in path.rglob("*"):
                    if f.is_file():
                        zf.write(f, f.relative_to(ROOT).as_posix())
    print(f"Backup dibuat: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
