"""
CHUAN HOA DONG KET (line endings) cho cac file bi viet sai.

Nguyen nhan: mot lan chay script inline qua heredoc da bien "\r\n" thanh
"\r\r\n" (hai byte CR) trong mot so tep. Noi dung van dung -- chi sai
ky tu ket dong.

Quy tac:
  - File goc trong HEAD dung CRLF -> chuan hoa ve CRLF (mot CR).
  - File goc trong HEAD dung LF   -> chuan hoa ve LF.
  - File moi (chua co trong HEAD) -> giu nguyen hien tai.

Cach chay
---------
    py.exe _tools/fix_line_endings.py
"""

from __future__ import annotations

import os
import re
import subprocess
import sys

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

REPO = "D:/NCKH"


def main() -> int:
    files = subprocess.run(
        ["git", "diff", "--name-only"], cwd=REPO,
        capture_output=True, text=True).stdout.split()
    files = [f for f in files if f.endswith((".md", ".bib", ".csv"))]

    fixed = []
    for f in files:
        path = os.path.join(REPO, f)
        raw = open(path, "rb").read()
        lone = raw.count(b"\r") - raw.count(b"\r\n")
        if lone == 0:
            continue

        # Xac dinh kieu ket dong mong doi tu HEAD (neu co)
        old = subprocess.run(
            ["git", "show", f"HEAD:{f}"], cwd=REPO, capture_output=True).stdout
        if old and old.count(b"\r\n") > 0:
            want_crlf = True
        elif old:
            want_crlf = False
        else:
            want_crlf = b"\r\n" in raw

        # Buoc 1: gom moi \r\r\n -> \r\n ; \r\n\r\n -> \r\n ; \r\r -> \r
        text = raw.decode("utf-8")
        text = text.replace("\r\r\n", "\n").replace("\r\n\r\n", "\n")
        text = text.replace("\r\r", "\r")
        text = text.replace("\r\n", "\n").replace("\r", "\n")

        # Buoc 2: ap dung kieu ket dong mong doi
        if want_crlf:
            text = text.replace("\n", "\r\n")
        else:
            text = text.replace("\n", "\n")

        out = text.encode("utf-8")
        with open(path, "wb") as fh:
            fh.write(out)

        new_lone = out.count(b"\r") - out.count(b"\r\n")
        fixed.append((f, lone, new_lone, "CRLF" if want_crlf else "LF"))

    print(f"Da chuan hoa {len(fixed)} tep:")
    for f, before, after, style in fixed:
        print(f"  {f:<62} loneCR {before:>4} -> {after:<3} ({style})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
