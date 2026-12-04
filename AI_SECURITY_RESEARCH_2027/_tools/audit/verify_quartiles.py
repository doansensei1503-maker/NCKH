"""Chay lai phep khop ten tap chi voi bang SJR va bao cao cac muc khong khop."""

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

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "_cache")
PROJECT = os.path.join("D:/NCKH", "AI_SECURITY_RESEARCH_2027")
OUT = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT", "02_Q1_Q2_COVERAGE")
UNIVERSE = os.path.join(OUT, "JOURNAL_UNIVERSE.csv")
SJRF = "https://www.scimagojr.com/journalrank.php"
JCR_NOTE = ("JCR quartile/IF can tra truc tiep Clarivate JCR (subscription) hoac "
            "resminstitute/resurchify; CiteScore qua Scopus. KHONG co API cong khai "
            "-> khong ghi suy doan.")

STOP = r"\b(the|on|of|and|in|for|journal|transactions|ieee|acm|quarterly|international|proceedings|of the|communications|computing|applied|computer|science|systems)\b"


def norm(s: str) -> str:
    s = (s or "").lower().strip()
    s = s.replace("&", " and ")
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    s = re.sub(STOP, " ", s)
    return " ".join(s.split())


def norm2(s: str) -> str:
    """Chuan hoa nghay hon: bo stopword + so 1 chuoi de so sanh linh hoat."""
    s = norm(s)
    s = re.sub(r"\b(s|t|journal|j|proc|proceedings|transactions|trans|ieee|acm)\b", "", s)
    return " ".join(s.split())


def load_sjr() -> tuple[dict[str, dict], dict[str, dict]]:
    """Tra ve (index ten, index ISSN). ISSN la khoa khop tin cay hon ten."""
    by_name: dict[str, dict] = {}
    by_issn: dict[str, dict] = {}
    for name in ("ScimagoJR-2024-CS-jour.csv", "ScimagoJR-2024-SE-jour.csv"):
        path = os.path.join(CACHE, name)
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh, delimiter=";"):
                title = (r.get("Title") or "").strip()
                if not title:
                    continue
                rec = {
                    "title": title,
                    "sjr": (r.get("SJR") or "").replace(",", "."),
                    "q": (r.get("SJR Best Quartile") or r.get("SJR Quartile") or "").strip(),
                    "h": (r.get("H index") or "").strip(),
                    "issn": (r.get("Issn") or "").strip(),
                    "publisher": (r.get("Publisher") or "").strip(),
                    "categories": (r.get("Categories") or "").strip(),
                    "coverage": (r.get("Coverage") or "").strip(),
                }
                if not rec["q"]:
                    continue
                # Ten: nhieu bien the, KHONG bo stopword qua nhi (giai thiet vo hai)
                for k in (norm(title), norm(re.sub(r"\b(The|On|Of)\b", "", title, flags=re.I)),
                          norm2(title),
                          norm2(re.sub(r"\b(The|On|Of)\b", "", title, flags=re.I))):
                    if k and k not in by_name:
                        by_name[k] = rec
                # ISSN: tach theo dau phay, bo dau gach, chuan hoa viet hoa
                for issn in re.split(r"[;,]\s*", rec["issn"]):
                    issn = re.sub(r"[^0-9Xx]", "", issn).upper()
                    if len(issn) == 8 and issn not in by_issn:
                        by_issn[issn] = rec
    return by_name, by_issn


def main() -> int:
    with open(UNIVERSE, encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        cols = list(reader.fieldnames or [])
        rows = list(reader)

    sjr, sjr_issn = load_sjr()
    print(f"Nguon SJR: {len(sjr)} khoa ten, {len(sjr_issn)} khoa ISSN", flush=True)

    n_new = 0
    misses = []
    for r in rows:
        if r.get("verification_status") == "VERIFIED_Q1Q2":
            continue
        # Uu tien khop ISSN (tin cay nhat), sau do khop ten
        cand = None
        for raw in (r.get("issn", ""), r.get("eissn", "")):
            for issn in re.split(r"[;,]\s*", raw or ""):
                issn = re.sub(r"[^0-9Xx]", "", issn).upper()
                if len(issn) == 8 and issn in sjr_issn:
                    cand = sjr_issn[issn]
                    break
            if cand:
                break
        if not cand:
            cand = (sjr.get(norm(r.get("journal", "")))
                    or sjr.get(norm2(r.get("journal", "")))
                    or sjr.get(norm(re.sub(r"\b(The|On|Of)\b", "",
                                           r.get("journal", ""), flags=re.I))))
        if not cand or not cand["q"]:
            misses.append((r.get("journal", ""), r.get("issn", ""), r.get("eissn", "")))
            continue
        r["sjr_quartile"] = cand["q"]
        r["sjr_year"] = "2024"
        if not r.get("sjr_value"):
            r["sjr_value"] = cand["sjr"]
        if not r.get("eissn") and cand.get("issn"):
            r["eissn"] = cand["issn"]
        if not r.get("publisher"):
            r["publisher"] = cand["publisher"]
        r["verification_status"] = "VERIFIED_SJR_ONLY"
        r["ranking_source_url"] = SJRF
        r["verification_note"] = (
            f"SJR 2024 = {cand['q']} (SJR={cand['sjr']}, H={cand['h']}); "
            f"categories: {cand['categories'][:160]}. " + JCR_NOTE)
        r["verified_utc"] = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())
        n_new += 1

    with open(UNIVERSE, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    from collections import Counter
    print(f"Cap nhat {n_new}", flush=True)
    print("verification_status:", dict(Counter(r["verification_status"] for r in rows)))
    print("sjr_quartile:", dict(Counter(r["sjr_quartile"] for r in rows)))
    print(f"\nVan khong khop ({len(misses)}):")
    for j, i, e in misses:
        print(f"  - {j}  [issn={i} eissn={e}]")
    return 0


if __name__ == "__main__":
    import time
    sys.exit(main())
