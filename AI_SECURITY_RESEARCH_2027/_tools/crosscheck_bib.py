"""In bảng metadata đã trích xuất, đối chiếu với REFERENCES.bib.  Chỉ đọc."""

from __future__ import annotations

import json
import os
import re
import sys

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
META = os.path.join(BASE, "_tools", "paper_metadata.json")
BIB = os.path.join(BASE, "01_LITERATURE_REVIEW", "REFERENCES.bib")


def parse_bib(text: str) -> dict:
    entries = {}
    for chunk in re.split(r"(?m)(?=^@\w+\{)", text):
        m = re.match(r"@(\w+)\{([^,]+),", chunk)
        if not m:
            continue
        key = m.group(2).strip()
        entry = {"type": m.group(1)}
        for field in ("title", "author", "year", "journal", "booktitle",
                      "eprint", "doi", "note", "primaryClass"):
            fm = re.search(rf"{field}\s*=\s*\{{(.+?)\}}\s*,?\s*\n", chunk, re.S)
            if fm:
                entry[field] = re.sub(r"\s+", " ", fm.group(1)).strip()
        entries[key] = entry
    return entries


def norm_title(t: str) -> str:
    t = re.sub(r"[^a-z0-9 ]", " ", t.lower())
    return re.sub(r"\s+", " ", t).strip()


def main() -> int:
    meta = json.load(open(META, encoding="utf-8"))
    bib = parse_bib(open(BIB, encoding="utf-8").read())

    print("=" * 110)
    print("A. BANG KIEM KE: TEP LUU TRU vs REFERENCES.bib")
    print("=" * 110)
    print()
    print(f"{'TAP LUU TRU':<44} | {'arXiv':<12} | {'NAM':<5} | {'#TG':<4} | TIEU DE THAT")
    print("-" * 110)
    for r in meta:
        a = r["authors"]
        print(f"{r['file'][:42]:<44} | {str(r['arxiv']):<12} | {str(r['year']):<5} | "
              f"{len(a):<4} | {(r['title'] or '')[:52]}")

    print()
    print("=" * 110)
    print("B. SO SANH: TIEU DE THAT TRONG KHO vs TIEU DE TRONG REFERENCES.bib")
    print("=" * 110)

    # Đoán key bib tương ứng theo tên tệp
    def guess_key(fname: str) -> str | None:
        stem = re.sub(r"_\d{4}\.\d{4,5}$", "", fname[:-3])
        stem = re.sub(r"_(vldb|arxiv)\d*$", "", stem)
        for k in bib:
            kk = k.lower()
            if stem.lower() in kk or kk in stem.lower():
                return k
        return None

    for r in meta:
        key = guess_key(r["file"])
        real = r["title"] or ""
        if not key:
            print(f"\n[{r['file']}]")
            print(f"   khong khop bib key.  TIEU DE THAT: {real}")
            continue
        bt = bib[key].get("title", "")
        match = "TRUNG" if norm_title(real) == norm_title(bt) else "KHAC"
        print(f"\n[{key}]  ({r['file']})")
        print(f"   bib  : {bt}")
        print(f"   that : {real}")
        print(f"   ==> {match}")
        if bib[key].get("author", "") == "Various authors":
            print(f"   ==> tac gia: 'Various authors' (PLACEHOLDER) | that: "
                  f"{', '.join(r['authors'])[:90]}")

    print()
    print("=" * 110)
    print("C. MUC DO TRUY CAP CUA TUNG MUC REFERENCES.bib")
    print("=" * 110)
    archived_tokens = " ".join(
        (r["file"] + " " + (r["title"] or "")) for r in meta).lower()
    for k, e in bib.items():
        au = e.get("author", "")
        t = e.get("title", "")
        status = []
        if au in ("Various authors", ""):
            status.append("TAAC GIA: PLACEHOLDER")
        if norm_title(t) and any(
                norm_title(t)[:45] in norm_title(r["title"] or "") or
                norm_title(r["title"] or "")[:45] in norm_title(t)
                for r in meta):
            status.append("CO TRONG KHO")
        if not status:
            status.append("khong doi chieu duoc")
        print(f"  {k:<24} | {'; '.join(status)}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
