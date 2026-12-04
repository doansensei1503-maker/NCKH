"""
KIEM KE TOAN BO REPOSITORY (PHASE 1).

Sinh FILE_INVENTORY.csv: path, loai file, muc dich, dong, byte, checksum,
ngay cap nhat, va phan loai noi dung su khoi.

Cach chay
---------
    py.exe _tools/audit/build_file_inventory.py
"""

from __future__ import annotations

import csv
import hashlib
import os
import sys
from datetime import datetime, timezone

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

REPO = "D:/NCKH"
PROJECT = os.path.join(REPO, "AI_SECURITY_RESEARCH_2027")
OUT = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT", "00_REPOSITORY_AUDIT")
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".pytest_cache", ".mypy_cache"}

TEXT_EXT = {".md", ".csv", ".json", ".bib", ".py", ".txt", ".yaml", ".yml", ".toml"}
PURPOSE = {
    ".md": "Markdown - tai lieu nghien cuu",
    ".csv": "CSV - bang du lieu",
    ".json": "JSON - du lieu co cau truc",
    ".bib": "BibTeX - danh muc tai lieu tham khao",
    ".py": "Python - cong cu phan tich",
    ".txt": "Text - log/bao cao",
    ".pdf": "PDF - van ban goc",
}


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def classify(rel: str, ext: str, size: int) -> str:
    if "/_tools/" in rel.replace("\\", "/"):
        return "TOOLING"
    if rel.startswith("11_RESEARCH_FOUNDATION_AUDIT"):
        return "AUDIT_NEW"
    if ext in (".py", ".txt"):
        return "TOOLING"
    if ext == ".bib":
        return "BIBLIOGRAPHY"
    if ext == ".csv":
        return "DATA_TABLE"
    return "RESEARCH_DOC"


def main() -> int:
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for root, dirs, files in os.walk(PROJECT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fn in sorted(files):
            path = os.path.join(root, fn)
            rel = os.path.relpath(path, PROJECT).replace("\\", "/")
            ext = os.path.splitext(fn)[1].lower()
            try:
                st = os.stat(path)
            except OSError:
                continue
            lines = ""
            nlines = 0
            if ext in TEXT_EXT:
                try:
                    with open(path, encoding="utf-8") as fh:
                        nlines = sum(1 for _ in fh)
                    lines = str(nlines)
                except (UnicodeDecodeError, OSError):
                    lines = "NON_UTF8"
            rows.append({
                "path": rel,
                "ext": ext,
                "purpose": PURPOSE.get(ext, "Khac"),
                "content_class": classify(rel, ext, st.st_size),
                "bytes": st.st_size,
                "lines": lines,
                "sha256": sha256(path),
                "modified_utc": datetime.fromtimestamp(
                    st.st_mtime, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
            })

    cols = ["path", "ext", "purpose", "content_class", "bytes", "lines",
            "sha256", "modified_utc"]
    out_csv = os.path.join(OUT, "FILE_INVENTORY.csv")
    with open(out_csv, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    print(f"Da ghi: {out_csv}")
    print(f"Tong so tep: {len(rows)}")
    from collections import Counter
    for k, v in Counter(r["content_class"] for r in rows).most_common():
        print(f"  {k:<16} {v}")
    nonutf = [r["path"] for r in rows if r["lines"] == "NON_UTF8"]
    print(f"Tep khong phai UTF-8: {len(nonutf)} {nonutf if nonutf else ''}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
