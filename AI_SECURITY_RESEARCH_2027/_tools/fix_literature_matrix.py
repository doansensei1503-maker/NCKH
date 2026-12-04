"""
SUA LUU DOI/TAC GIA/TIEU DE TRONG LITERATURE_MATRIX.csv THEO BANG DINH DANH DA KIEM CHUNG.

Van de:
  - Cac cot 'Title', 'Authors', 'Year', 'Venue', 'DOI', 'URL', 'AccessLevel'
    trong CSV bi sai (nhieu muc ghi "Various", vai muc la cong trinh khong ton tai).
  - Cac cot PHAN TICH (ResearchProblem ... RelevanceToOurResearch) la cong viec
    cua nguoi Viet -- KHONG sua.

Cach chay
---------
    py.exe _tools/fix_literature_matrix.py
"""

from __future__ import annotations

import csv
import os
import re
import sys

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(BASE, "01_LITERATURE_REVIEW", "LITERATURE_MATRIX.csv")
BIB_PATH = os.path.join(BASE, "01_LITERATURE_REVIEW", "REFERENCES.bib")

# PaperID -> (key trong REFERENCES.bib, Venue gan tay)
# Venue chi ghi khi can bo sung phan "cong bao o dau" ma bib khong luon co.
VENUE = {
    "zhang2025indexing": "ACM Computing Surveys 58(6), Art. 156",
    "chen2022dlcr": "Proc. VLDB Endow. 15(8), 2022",
    "valstar2017landmark": "Proc. ACM Manag. Data (SIGMOD 2017), pp. 345-358",
    "peng2020p2hplus": "Proc. VLDB Endow. 13(6), 2020, pp. 812-825",
    "hanauer2022oreach": "ACM J. Exp. Algorithmics 27, Art. 4.2, 2022",
    "yildirim2010grail": "Proc. VLDB Endow. 3(1-2), 2010, pp. 650-661",
    "lyu2021dbl": "DBSAA 2021, pp. 761-777",
    "ttp2025crosssession": "Zenodo",
    "staticno2026": "arXiv preprint",
    "budgetsubmod2025": "arXiv preprint",
    "flare2021context": "arXiv preprint",
    "cai2026neurotaint": "arXiv preprint",
    "li2026pace": "arXiv preprint",
    "fides2025ifc": "arXiv preprint",
    "pcas2026policycompiler": "arXiv preprint",
    "zhang2026actgov": "arXiv preprint",
    "nguyen2026vepa": "arXiv preprint",
    "shi2025progent": "arXiv preprint",
    "debenedetti2025camel": "arXiv preprint",
    "levy2025roma": "arXiv preprint",
    "certrob2025position": "arXiv preprint",
    "johnson2025nnverification": "Allerton 2025",
    "designpatterns2025": "arXiv preprint",
    "ksubmod2025": "Computational Management Science",
    "wang2025agentarmor": "arXiv preprint",
    "koohestani2025agentguard": "arXiv preprint",
    "miculicich2025veriguard": "arXiv preprint",
}

# PaperID (cu) -> key moi trong bib
MAP = {
    "P-CSUR": "zhang2025indexing",
    "P-DLCR": "chen2022dlcr",
    "P-LANDMARK": "valstar2017landmark",
    "P-P2H": "peng2020p2hplus",
    "P-GRAIL": "yildirim2010grail",
    "P-DBL": "lyu2021dbl",
    "P-NEUROTAINT": "cai2026neurotaint",
    "P-PACE": "li2026pace",
    "P-TTP": "ttp2025crosssession",
    "P-LIMITS-IFC": "limitsifc2026",
    "P-FIDES": "fides2025ifc",
    "P-PCAS": "pcas2026policycompiler",
    "P-ACTGOV": "zhang2026actgov",
    "P-VEPA": "nguyen2026vepa",
    "P-PROGENT": "shi2025progent",
    "P-CAMEL": "debenedetti2025camel",
    "P-SEAINC": "bulteau2025incremental",
    "P-STATICNO": "staticno2026",
    "P-FLARE": "flare2021context",
    "P-JOHNSON": "johnson2025nnverification",
    "P-CERTROB": "certrob2025position",
    "P-ROMA": "levy2025roma",
    "P-DPPLANNER": "designpatterns2025",
    "P-KSUBMOD": "ksubmod2025",
    "P-AGENTARMOR": "wang2025agentarmor",
    "P-AGENTGUARD": "koohestani2025agentguard",
    "P-VERIGUARD": "miculicich2025veriguard",
    "P-OREACH": "hanauer2022oreach",
}


def parse_bib(path: str) -> dict[str, dict[str, str]]:
    text = open(path, encoding="utf-8").read()
    out: dict[str, dict[str, str]] = {}
    for m in re.finditer(r"@(\w+)\{([^,]+),(.*?)\n\}", text, re.S):
        key = m.group(2).strip()
        body = m.group(3)
        fields: dict[str, str] = {"type": m.group(1)}
        for fm in re.finditer(r"^\s*(\w+)\s*=\s*\{(.*?)\},?\s*$", body, re.M):
            fields[fm.group(1)] = fm.group(2).strip()
        out[key] = fields
    return out


def main() -> int:
    bib = parse_bib(BIB_PATH)
    with open(CSV_PATH, encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.reader(fh))
    hdr = rows[0]
    col = {name: i for i, name in enumerate(hdr)}

    changed = 0
    for r in rows[1:]:
        pid = r[col["PaperID"]]
        key = MAP.get(pid)
        if not key:
            print(f"  [bo qua] {pid}: khong co key tuong ung")
            continue
        b = bib.get(key)
        if not b:
            print(f"  [LOI] {pid} -> key {key} khong co trong bib")
            continue
        before = list(r)

        # --- Title ---
        title = b.get("title", "")
        title = re.sub(r"\s+", " ", title).replace('"', "'")
        if title:
            r[col["Title"]] = title

        # --- Authors ---
        authors = b.get("author", "")
        authors = re.sub(r"\s+", " ", authors).replace(" and ", "; ")
        if authors and authors.lower() not in ("various", "various authors"):
            r[col["Authors"]] = authors

        # --- Year ---
        if b.get("year"):
            r[col["Year"]] = b["year"]

        # --- Venue ---
        if key in VENUE:
            r[col["Venue"]] = VENUE[key]

        # --- DOI ---
        if b.get("doi"):
            r[col["DOI"]] = b["doi"]
            r[col["URL"]] = "https://doi.org/" + b["doi"]
        elif b.get("eprint"):
            r[col["DOI"]] = ""
            r[col["URL"]] = "https://arxiv.org/abs/" + b["eprint"]
            r[col["Venue"]] = VENUE.get(key, "arXiv preprint")

        # --- AccessLevel ---
        acc = b.get("mucDoTruyCap", "")
        if acc:
            r[col["AccessLevel"]] = acc

        if r != before:
            changed += 1
            print(f"  [sua] {pid}")

    with open(CSV_PATH, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh, quoting=csv.QUOTE_MINIMAL)
        w.writerows(rows)

    print(f"\nDa sua {changed}/{len(rows) - 1} dong.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
