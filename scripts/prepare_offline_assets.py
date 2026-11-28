from __future__ import annotations

import shutil
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VENDOR = ROOT / "app" / "static" / "vendor"
VENDOR.mkdir(parents=True, exist_ok=True)

ASSETS = {
    "codemirror.min.js": "https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.js",
    "codemirror.min.css": "https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.css",
    "codemirror-mode-xml.min.js": "https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/xml/xml.min.js",
    "codemirror-mode-css.min.js": "https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/css/css.min.js",
    "codemirror-mode-javascript.min.js": "https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/javascript/javascript.min.js",
    "codemirror-mode-htmlmixed.min.js": "https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/htmlmixed/htmlmixed.min.js",
    "codemirror-mode-clike.min.js": "https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/clike/clike.min.js",
    "codemirror-mode-php.min.js": "https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/php/php.min.js",
    "codemirror-mode-sql.min.js": "https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/sql/sql.min.js",
    "lucide.min.js": "https://unpkg.com/lucide@0.468.0/dist/umd/lucide.min.js",
    "highlight.min.js": "https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.10.0/highlight.min.js",
    "highlight-atom-one-dark.min.css": "https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.10.0/styles/atom-one-dark.min.css",
    "chart.umd.min.js": "https://cdn.jsdelivr.net/npm/chart.js@4.4.7/dist/chart.umd.min.js",
    "mermaid.min.js": "https://cdn.jsdelivr.net/npm/mermaid@11.4.1/dist/mermaid.min.js",
}


def download(name: str, url: str) -> None:
    target = VENDOR / name
    if target.exists() and target.stat().st_size > 0:
        print(f"OK  {name}")
        return
    print(f"GET {name}")
    with urllib.request.urlopen(url, timeout=60) as r, target.open("wb") as f:
        shutil.copyfileobj(r, f)


if __name__ == "__main__":
    errors = []
    for name, url in ASSETS.items():
        try:
            download(name, url)
        except Exception as e:
            errors.append(f"{name}: {e}")
            print(f"ERR {name}: {e}")
    if errors:
        raise SystemExit(1)
    print("Semua aset offline siap.")
