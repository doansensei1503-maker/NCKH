"""
LIET KE CHI TIET TUNG DONG THAY DOI giua HEAD va working tree.

Dung de rà soát thủ công: xem chính xac dong nao doi, dong nao them, dong nao xoa.

Cach chay
---------
    py.exe _tools/show_diff_detail.py [ten_file_hoac_duong_dan_day_du]
"""

from __future__ import annotations

import difflib
import os
import subprocess
import sys

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

REPO = "D:/NCKH"


def main() -> int:
    targets = sys.argv[1:]
    if not targets:
        targets = subprocess.run(
            ["git", "diff", "--name-only"], cwd=REPO,
            capture_output=True, text=True).stdout.split()
        targets = [t for t in targets if t.endswith((".md", ".bib", ".csv"))]

    for f in targets:
        path = f if os.path.isabs(f) else os.path.join(REPO, f)
        rel = os.path.relpath(path, REPO).replace("\\", "/")
        old = subprocess.run(
            ["git", "show", f"HEAD:{rel}"], cwd=REPO,
            capture_output=True).stdout.decode("utf-8", errors="replace")
        with open(path, encoding="utf-8", newline="") as fh:
            new = fh.read()

        o_lines = old.replace("\r\n", "\n").splitlines()
        n_lines = new.replace("\r\n", "\n").splitlines()
        sm = difflib.SequenceMatcher(None, o_lines, n_lines, autojunk=False)
        ops = [op for op in sm.get_opcodes() if op[0] != "equal"]
        if not ops:
            continue

        print("=" * 96)
        print(f"{rel}   ({len(o_lines)} -> {len(n_lines)} dong, "
              f"{len(ops)} khoi thay doi)")
        print("=" * 96)
        for tag, i1, i2, j1, j2 in ops:
            print(f"--- {tag}  old[{i1}:{i2}] new[{j1}:{j2}]")
            for x in o_lines[i1:i2]:
                print(f"  - {x}")
            for x in n_lines[j1:j2]:
                print(f"  + {x}")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
