"""
Sua cac quy chieu DLCR sai (Comin & Cheong / Comin & Petri) trong toan bo du an.

Viet ra file rieng (khong chay inline qua heredoc) de tranh loi
"moi \n thanh newline that" lam no doi dinh dong cua file.

Pham vi:
  - Chi cac tep .md / .bib / .csv.
  - Bo qua _tools/papers/ (ban luu nguyen ban cua cac bai da doc).
  - Bo qua .git, __pycache__, node_modules.
  - KHONG xoa, khong ghi de phan noi dung ngoai muc sua loi.

Cach chay
---------
    py.exe _tools/fix_dlcr_attribution.py
"""

from __future__ import annotations

import os
import re
import sys

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {"papers", ".git", "__pycache__", "node_modules"}

NEW_AUTHORS = "Chen, Peng, Wang, Yu"

REPLACEMENTS = [
    # Dong nguon doi day du trong BASELINE_ALGORITHMS.md
    (re.compile(
        r"Comin\s*&\s*Cheong,\s*\*Dynamic Labeling of Reachability in a DAG\*,\s*"
        r"ICALP 2019, LNCS 10726,\s*pp\.\s*5[\u2013-]17\.\s*"
        r"DOI:\s*10\.1007/978-3-030-04812-9_1\."),
     f"{NEW_AUTHORS}, *DLCR: Efficient Indexing for Label-Constrained "
     f"Reachability Queries on Large Dynamic Graphs*, PVLDB 15(8), 2022. "
     f"DOI: 10.14778/3529337.3529348."),

    # "(Comin & Petri, ICALP 2019, LNCS 10726, pp. 5-17)"
    (re.compile(
        r"\(Comin\s*&\s*Petri,\s*ICALP 2019,\s*LNCS 10726,\s*"
        r"pp\.\s*5[\u2013-]17\)"),
     f"({NEW_AUTHORS}, PVLDB 15(8), 2022)"),

    # "Comin & Petri, ICALP 2019"
    (re.compile(r"Comin\s*&\s*Petri,\s*ICALP 2019"),
     f"{NEW_AUTHORS}, PVLDB 15(8), 2022"),

    # "Comin & Cheong, PVLDB 15(8), 2022"
    (re.compile(r"Comin\s*&\s*Cheong,\s*PVLDB\s*15\(8\),\s*2022"),
     f"{NEW_AUTHORS}, PVLDB 15(8), 2022"),

    # "Comin & Cheong, ICALP 2019"
    (re.compile(r"Comin\s*&\s*Cheong,\s*ICALP 2019"),
     f"{NEW_AUTHORS}, PVLDB 15(8), 2022"),

    # "Comin & Cheong" / "Comin & Petri" (dung sau)
    (re.compile(r"Comin\s*&\s*Cheong"), NEW_AUTHORS),
    (re.compile(r"Comin\s*&\s*Petri"), NEW_AUTHORS),

    # Tieu de sai cua DLCR
    (re.compile(r"\*Dynamic Labeling of Reachability in a DAG\*"),
     "*DLCR: Efficient Indexing for Label-Constrained Reachability Queries "
     "on Large Dynamic Graphs*"),
]


def main() -> int:
    changed: list[tuple[str, int]] = []
    for root, dirs, files in os.walk(BASE):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fn in files:
            if not fn.endswith((".md", ".bib", ".csv")):
                continue
            path = os.path.join(root, fn)
            raw = open(path, "rb").read()
            try:
                text = raw.decode("utf-8")
            except UnicodeDecodeError:
                continue
            newline = "\r\n" if b"\r\n" in raw else "\n"
            original = text
            hits = 0
            for pat, rep in REPLACEMENTS:
                text, n = pat.subn(rep, text)
                hits += n
            if text != original:
                open(path, "w", encoding="utf-8", newline=newline).write(text)
                changed.append((os.path.relpath(path, BASE), hits))

    print(f"Da sua {len(changed)} tep:")
    for rel, n in changed:
        print(f"  {rel:<58} {n} the")
    return 0


if __name__ == "__main__":
    sys.exit(main())
