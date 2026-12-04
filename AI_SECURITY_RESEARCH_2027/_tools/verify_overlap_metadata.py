"""
Tra cu duyet MUC DO NGHIM TRUNG LAP cho cac cong trinh rui ro cao.

Muc dich
--------
Voi tung cong trinh co kha nang trung lap ve co che, trich metadata day du (tac gia,
nam, venue, DOI, tieu de that) tu OpenAlex/Crossref de doi chieu CHINH XAC.

Khong doc toan van -- chi doc metadata.  Muc do truy cap duoc ghi ro.

Cach chay
---------
    py.exe _tools/verify_overlap_metadata.py
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "NCKH-Research-Audit/1.0 (mailto:doansensei1503@gmail.com)"

# Cac cong trinh RUI RO CAO: co the trung lap ve co che voi APEX
TARGETS = [
    "DLQ: A System for Label-Constrained Reachability Queries on Dynamic Graphs",
    "I/O Efficient Label-Constrained Reachability Queries in Large Graphs",
    "Label Constrained Reachability Queries on Time Dependent Graphs",
    "Hybrid Indexing for Label-Constrained Reachability on Temporal Property Graphs",
    "Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries",
    "Landmark Indexing for Evaluation of Label-Constrained Reachability Queries",
    "Approximate Evaluation of Label-Constrained Reachability Queries",
    "High-Performance Reachability Query Processing under Index Size Restrictions",
    "Incremental Reachability Index",
    "DLCR: efficient indexing for label-constrained reachability queries on large dynamic graphs",
    "A Reachability Index for Recursive Label-Concatenated Graph Queries",
    "Subcubic certificates for CFL reachability",
    "Fast Answering Pattern-Constrained Reachability Queries with Two-Dimensional Reachability Index",
    "DAGGER: A Scalable Index for Reachability Queries in Large Dynamic Graphs",
    "Privacy-preserving label-constrained reachability queries for large graphs in",
    "Answering Label-Constrained Reachability Queries via Reduction Techniques",
]


def fetch(url: str, tries: int = 2) -> str | None:
    for i in range(tries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode("utf-8", errors="replace")
        except Exception:
            if i < tries:
                time.sleep(2)
            else:
                return None
    return None


def openalex_by_title(title: str) -> dict | None:
    url = ("https://api.openalex.org/works?filter=title.search:"
           + urllib.parse.quote(title[:120])
           + "&per-page=3&select=id,doi,title,publication_year,type,authorships,"
             "primary_location,cited_by_count,abstract_inverted_index")
    raw = fetch(url)
    if not raw:
        return None
    try:
        res = json.loads(raw).get("results", [])
    except json.JSONDecodeError:
        return None
    if not res:
        return None
    best = res[0]
    # uu tien ban co ten khop nhat
    t = title.lower().split(":")[0].strip()
    for r in res:
        if t[:40] in (r.get("title") or "").lower():
            best = r
            break
    au = [a["author"]["display_name"]
          for a in (best.get("authorships") or []) if a.get("author")]
    loc = best.get("primary_location") or {}
    src = (loc.get("source") or {}).get("display_name")
    # khôi phục abstract tu inverted index
    inv = best.get("abstract_inverted_index")
    abstract = ""
    if inv:
        pos = {}
        for word, idxs in inv.items():
            for k in idxs:
                pos[k] = word
        abstract = " ".join(pos[k] for k in sorted(pos))[:1400]
    return {
        "title": best.get("title"),
        "authors": au,
        "year": best.get("publication_year"),
        "doi": best.get("doi"),
        "venue": src,
        "type": best.get("type"),
        "citations": best.get("cited_by_count"),
        "url": loc.get("landing_page_url"),
        "abstract": abstract,
        "n_candidates": len(res),
    }


def main() -> int:
    results = {}
    for t in TARGETS:
        info = openalex_by_title(t)
        results[t] = info
        print("=" * 110)
        print(f"TIM: {t}")
        if not info:
            print("  -> KHONG tra duoc metadata tu OpenAlex")
        else:
            print(f"  TIEU DE THAT : {info['title']}")
            print(f"  TAC GIA     : {', '.join(info['authors'][:8])}")
            print(f"  NAM         : {info['year']}")
            print(f"  VENUE       : {info['venue']}  ({info['type']})")
            print(f"  DOI         : {info['doi']}")
            print(f"  TRICH DAN   : {info['citations']}   | so ung vien: {info['n_candidates']}")
            if info["abstract"]:
                print(f"  ABSTRACT    : {info['abstract'][:800]}")
        time.sleep(0.5)

    out = os.path.join(BASE, "_tools", "overlap_metadata.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(results, fh, ensure_ascii=False, indent=2)
    print()
    print(f"--> Ghi ra: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())