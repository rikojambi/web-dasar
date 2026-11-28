from __future__ import annotations

import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKUPS = ROOT / "backups"


def main() -> int:
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if not arg:
        files = sorted(BACKUPS.glob("*.zip"))
        if not files:
            print("Tidak ada backup di folder backups/.")
            return 1
        print("Backup tersedia:")
        for f in files:
            print(" -", f.name)
        arg = input("Masukkan nama file backup: ").strip()
    backup_path = (ROOT / arg).resolve() if not Path(arg).is_absolute() else Path(arg)
    if not backup_path.exists():
        backup_path = BACKUPS / arg
    if not backup_path.exists():
        print(f"Backup tidak ditemukan: {backup_path}")
        return 1

    # emergency backup
    import backup as backup_mod

    backup_mod.main()

    with zipfile.ZipFile(backup_path, "r") as zf:
        for member in zf.infolist():
            target = (ROOT / member.filename).resolve()
            if ROOT.resolve() not in target.parents and target != ROOT.resolve():
                continue
            if member.is_dir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                with zf.open(member) as src, target.open("wb") as out:
                    shutil.copyfileobj(src, out)
    print(f"Restore selesai dari: {backup_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
