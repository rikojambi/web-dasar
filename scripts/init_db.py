from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "runtime" / "site-packages"))

from app.config import Config
from app.database import initialize


if __name__ == "__main__":
    initialize(Config.DATABASE)
    print(f"Database siap: {Config.DATABASE}")
