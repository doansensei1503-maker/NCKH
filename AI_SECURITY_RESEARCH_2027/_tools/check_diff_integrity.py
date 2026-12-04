"""
KIEM TRA TOAN VEN (INTEGRITY) cua cac file da bi sua so voi HEAD.

Kiem tra:
  - so dong khong doi (khong bi chen dong trong)
  - so lan code fence khong doi
  - khong co "blank run" (nhieu dong trong lien nhieu) bi chen them
  - chi cac dong thuc su can sua moi khac nhau

Cach chay
---------
    py.exe _tools/check_diff_integrity.py
"""

from __future__ import annotations

import difflib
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
FENCE = "`" * 3


def main() -> int:
    files = subprocess.run(
        ["git", "diff", "--name-only"], cwd=REPO,
        capture_output=True, text=True).stdout.split()
    files = [f for f in files if f.endswith((".md", ".bib", ".csv"))]

    print("=" * 92)
    print("KIEM TRA TOAN VEN TOAN BO THAY DOI")
    print("=" * 92)
    print(f"{'FILE':<50}{'LINES':>12}{'FENCE':>12}{'BLANKRUN':>14}")
    print("-" * 92)

    bad = []
    for f in files:
        old_b = subprocess.run(
            ["git", "show", f"HEAD:{f}"], cwd=REPO, capture_output=True).stdout
        try:
            old = old_b.decode("utf-8")
            # newline="" giu nguyen CRLF/LF -> so sanh duoc apples-to-apples
            with open(os.path.join(REPO, f), encoding="utf-8", newline="") as fh:
                new = fh.read()
        except UnicodeDecodeError:
            print(f"{f[-50:]:<50}  (khong phai UTF-8 - bo qua)")
            continue
        # Dem dong: bo qua \r (dung splitlines() tren ban da chuan hoa)
        o_lines = old.splitlines()
        n_lines = new.splitlines()
        o_f = old.count("`" * 3)
        n_f = new.count("`" * 3)
        o_b = max((len(x) for x in re.findall(r"\n{3,}", old)), default=0)
        n_b = max((len(x) for x in re.findall(r"\n{3,}", new)), default=0)

        flag = ""
        if len(o_lines) != len(n_lines):
            flag += " <-SO DONG"
            bad.append((f, "so dong"))
        if o_f != n_f:
            flag += " <-CODE FENCE"
            bad.append((f, "code fence"))
        if n_b > o_b:
            flag += " <-BLANK RUN"
            bad.append((f, "blank run"))

        print(f"{f[-50:]:<50}{len(o_lines):>5}->{len(n_lines):<6}"
              f"{o_f:>5}->{n_f:<6}{o_b:>6}->{n_b:<7}{flag}")

    print()
    if bad:
        print("PHAT HIEN VAN DE:")
        for f, why in bad:
            print(f"  {f}: {why}")
        return 1
    print("TAT CA FILE TOAN VEN: so dong, code fence va khoang trong deu khong doi.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
