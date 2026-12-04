"""
KIEM TRA CUU TRUC REFERENCES.bib -- dung cong cu, khong can mang.

Kiem tra:
  - ngoac can bang
  - so muc, key trung
  - moi muc co day du cac truong bat buoc
  - KHONG con muc nao co tac gia placeholder
  - dinh dang DOI / arXiv ID
  - encoding UTF-8, dau dong LF
  - muc do truy cap co duoc ghi trong tung muc

Chi doc.  Khong sua gi.

Cach chay
---------
    py.exe _tools/check_bib_structure.py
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
BIB = os.path.join(BASE, "01_LITERATURE_REVIEW", "REFERENCES.bib")

REQUIRED = ("title", "author", "year", "note", "mucDoTruyCap")
PLACEHOLDERS = ("Various authors", "(unverified)", "(see archived full text)",
                 "(need to be confirmed", "TBD", "placeholder", "TODO")


def main() -> int:
    raw = open(BIB, "rb").read()
    text = raw.decode("utf-8")

    print("=" * 78)
    print("KIEM TRA CUU TRUC REFERENCES.bib")
    print("=" * 78)

    ok = True

    # 1. Ngoac can bang
    bal = text.count("{") == text.count("}")
    print(f"[{'OK ' if bal else 'LOI'}] ngoac can bang: "
          f"{text.count('{')} mo / {text.count('}')} dong")
    ok &= bal

    # 2. Tach muc
    entries: list[tuple[str, str, str]] = []
    for chunk in re.split(r"(?m)^(?=@)", text):
        m = re.match(r"@(\w+)\{([^,]+),", chunk)
        if m:
            entries.append((m.group(1), m.group(2).strip(), chunk))
    print(f"[OK ] so muc: {len(entries)}")

    # 3. Key trung
    keys = [e[1] for e in entries]
    dup = sorted({k for k in keys if keys.count(k) > 1})
    print(f"[{'OK ' if not dup else 'LOI'}] key trung: "
          f"{dup if dup else 'khong co'}")
    ok &= not dup

    # 4. Truong bat buoc
    missing = [(k, f) for _, k, b in entries
               for f in REQUIRED if not re.search(rf"^  {f}\s*=\s*\{{", b, re.M)]
    print(f"[{'OK ' if not missing else 'LOI'}] truong bat buoc thieu: "
          f"{missing if missing else 'khong co'}")
    ok &= not missing

    # 5. Tac gia placeholder -- CHI kiem tra truong `author`.
    #    (Note duoc phep nhac ve 'Various authors' khi ghi lai lich su sua loi.)
    bad_auth = []
    for _, k, b in entries:
        am = re.search(r"^  author\s*=\s*\{(.*?)\}\s*,?\s*$", b, re.M)
        au = am.group(1) if am else ""
        for p in PLACEHOLDERS:
            if p in au:
                bad_auth.append((k, p))
    print(f"[{'OK ' if not bad_auth else 'LOI'}] tac gia placeholder "
          f"(truong 'author'): {bad_auth if bad_auth else 'khong co'}")
    ok &= not bad_auth

    # 6. Dinh dang dinh danh
    bad_doi = [k for _, k, b in entries
               if re.search(r"^  doi\s*=", b, re.M)
               and not re.search(r"10\.\d{4,}/\S+", b)]
    print(f"[{'OK ' if not bad_doi else 'LOI'}] DOI sai dinh dang: "
          f"{bad_doi if bad_doi else 'khong co'}")
    ok &= not bad_doi

    bad_ax = [k for _, k, b in entries
              if re.search(r"^  eprint\s*=", b, re.M)
              and not re.search(r"\d{4}\.\d{4,5}", b)]
    print(f"[{'OK ' if not bad_ax else 'LOI'}] arXiv ID sai dinh dang: "
          f"{bad_ax if bad_ax else 'khong co'}")
    ok &= not bad_ax

    # 7. Encoding / dau dong
    crlf = b"\r\n" in raw
    print(f"[{'LOI' if crlf else 'OK '}] dau dong: "
          f"{'CRLF (nen LF)' if crlf else 'LF'}")
    ok &= not crlf
    print(f"[OK ] encoding: UTF-8 doc thanh cong")

    # 8. Phan bo muc do truy cap
    print()
    counts: dict[str, int] = {}
    for _, _, b in entries:
        m = re.search(r"mucDoTruyCap\s*=\s*\{([^}]+)\}", b)
        lvl = m.group(1).strip() if m else "?"
        counts[lvl] = counts.get(lvl, 0) + 1
    print("PHAN BO MUC DO TRUY CAP:")
    for lvl in sorted(counts, key=lambda x: -counts[x]):
        print(f"  {lvl:<20} {counts[lvl]}")
    print(f"  {'TONG':<20} {sum(counts.values())}")

    # 9. Phu luc tom tat co dung khong
    has_appendix = "PHU LUC: TOM TAT MUC DO TRUY CAP" in text
    print()
    print(f"[{'OK ' if has_appendix else 'LOI'}] phu luc tom tat: "
          f"{'co' if has_appendix else 'thieu'}")
    ok &= has_appendix

    print()
    print("=" * 78)
    print("KET QUA:", "TAT CA PASS" if ok else "CO LOI -- xem cac dong [LOI]")
    print("=" * 78)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
