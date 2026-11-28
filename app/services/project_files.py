"""Utilitas aman untuk workspace file proyek lokal."""

from __future__ import annotations

from pathlib import Path

ALLOWED_EXTENSIONS = {
    ".html", ".css", ".js", ".json", ".md", ".txt", ".php", ".sql",
    ".svg", ".xml", ".htaccess", ".env",
}


def _ensure_inside(root: Path, target: Path) -> Path:
    root_resolved = root.resolve()
    resolved = target.resolve()
    if root_resolved != resolved and root_resolved not in resolved.parents:
        raise ValueError("Path di luar workspace tidak diizinkan.")
    return resolved


def list_workspace(root: Path) -> list[dict]:
    root.mkdir(parents=True, exist_ok=True)
    files = []
    for p in sorted(root.rglob("*")):
        if p.is_file():
            rel = p.relative_to(root).as_posix()
            if any(part.startswith(".") for part in p.parts):
                continue
            files.append({"name": rel, "size": p.stat().st_size})
    return files


def read_file(root: Path, name: str) -> str:
    target = _ensure_inside(root, root / name)
    if not target.exists() or not target.is_file():
        return ""
    return target.read_text(encoding="utf-8", errors="replace")


def write_file(root: Path, name: str, content: str) -> Path:
    target = _ensure_inside(root, root / name)
    if target.suffix.lower() not in ALLOWED_EXTENSIONS and target.name not in {".htaccess", ".env"}:
        raise ValueError("Ekstensi file tidak diizinkan.")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return target


def create_file(root: Path, name: str, content: str = "") -> Path:
    target = _ensure_inside(root, root / name)
    if target.exists():
        raise ValueError("File sudah ada.")
    return write_file(root, name, content)


def delete_file(root: Path, name: str) -> None:
    target = _ensure_inside(root, root / name)
    if target.exists() and target.is_file():
        target.unlink()
