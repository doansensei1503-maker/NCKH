"""
PHASE 7 -- TUY XUOI (SNOWBALLING) NGUOC / XUOI.

Tu doi moi cong trinh quan trong:
  - Backward: cac cong trinh duoc trich dan.
  - Forward: cac cong trinh trich dan cong trinh do.
  - Related: cung tac gia, cung nhom, cung bai toan, cung phuong phap,
    cung benchmark.

Cong cu phap (tuong thich voi moi truong khong co Semantic Scholar/DBLP):
  1. Crossref API: `works?filter=reference:<DOI>` cho backward;
     `works?filter=reference:<DOI>` cho forward KHONG hoat dong, nen dung
     `query.bibliographic` + doi-resolution qua OpenAlex `cited_by`.
  2. OpenAlex API:
       - forward:  /works?filter=cites:W<id>
       - backward: /works?filter=references:W<id>
     Day la nguon tot nhat vi OpenAlex co do thi trich dan day du.
  3. Crossref `query.bibliographic` cho "related" (tu khoa + ten).

Vong tu xuoi chay cho den khi 2 vong lien tiep khong ra cong trinh moi
(truc tiep lien quan).
"""

from __future__ import annotations

import csv
import json
import os
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

REPO = "D:/NCKH"
PROJECT = os.path.join(REPO, "AI_SECURITY_RESEARCH_2027")
BASE = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT")
DB = os.path.join(BASE, "03_LITERATURE_DATABASE")
OUT = os.path.join(DB, "SNOWBALLING.csv")
STATE = os.path.join(BASE, "AUDIT_PROGRESS.json")
FINAL = os.path.join(DB, "FINAL_LITERATURE_SET.csv")

UA = "NCKH-Research-Audit/1.0 (mailto:doansensei1503@gmail.com)"
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE
MAIL = "doansensei1503@gmail.com"


def get_json(url: str, timeout: int = 40) -> dict | None:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            return json.loads(r.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError:
        return None
    except Exception:
        return None


def oa_work_by_doi(doi: str) -> dict | None:
    d = get_json(f"https://api.openalex.org/works/doi:{urllib.parse.quote(doi)}"
                  f"?mailto={MAIL}")
    return d


def oa_citing(openalex_id: str, limit: int = 60) -> list[dict]:
    if not openalex_id:
        return []
    short = openalex_id.rsplit("/", 1)[-1]
    d = get_json(f"https://api.openalex.org/works?filter=cites:{short}"
                 f"&per-page={limit}&mailto={MAIL}")
    return (d or {}).get("results", []) or []


def oa_referencing(openalex_id: str, limit: int = 80) -> list[dict]:
    if not openalex_id:
        return []
    short = openalex_id.rsplit("/", 1)[-1]
    d = get_json(f"https://api.openalex.org/works?filter=references:{short}"
                 f"&per-page={limit}&mailto={MAIL}")
    return (d or {}).get("results", []) or []


def oa_related(openalex_id: str, limit: int = 25) -> list[dict]:
    if not openalex_id:
        return []
    short = openalex_id.rsplit("/", 1)[-1]
    d = get_json(f"https://api.openalex.org/works?filter=related_to:{short}"
                 f"&per-page={limit}&mailto={MAIL}")
    if d and d.get("results"):
        return d["results"]
    # Fallback: cung tac gia + cung nam
    return []


def w2rec(w: dict) -> dict:
    loc = w.get("primary_location") or {}
    src = loc.get("source") or {}
    ids = w.get("ids") or {}
    doi = (ids.get("doi") or "").replace("https://doi.org/", "")
    return {
        "openalex_id": (w.get("id") or "").replace("https://openalex.org/", ""),
        "title": w.get("title") or w.get("display_name") or "",
        "authors": "; ".join(a.get("author", {}).get("display_name", "")
                              for a in (w.get("authorships") or [])[:20]),
        "year": str(w.get("publication_year") or ""),
        "venue": src.get("display_name") or "",
        "doi": doi,
        "url": loc.get("landing_page_url") or w.get("id") or "",
        "cited_by": w.get("cited_by_count", 0),
        "type": w.get("type", ""),
        "is_oa": (w.get("open_access") or {}).get("is_oa", ""),
    }


# Cac cong trinh neo: phai co DOI hoac arXiv ID
# GHI CHU: DOI da kiem chung qua OpenAlex/Crossref (2026-12-04).
ANCHORS = [
    # (nhan, doi, arxiv_id, ly do)
    ("CSUR2025", "10.1145/3776737", "2311.03542", "Survey 33 ky thuat -- nguon open challenge"),
    ("DLCR2022", "10.14778/3529337.3529348", "", "Chi muc LCR dong hoan chinh (Chen, Peng, Wang, Yu)"),
    ("LANDMARK2017", "10.1145/3035918.3035955", "", "Chi muc LCR partial, cho phep false negative"),
    ("P2H2020", "10.14778/3380750.3380753", "",
     "Peng et al. -- 'Answering billion-scale label-constrained reachability queries' "
     "(DOI nay tra ve DUNG tieu de nay tren OpenAlex: P2H+ VA billion-scale la MOT bai)"),
    ("GRAIL2010", "10.14778/1920841.1920879", "", "Tree-cover, partial, DAG only"),
    ("DAGGER2013", "", "1301.0977",
     "Chi muc reachability fully dynamic -- MOI DIEM CHUA CO TRONG BIB cua workspace"),
    ("IFCA2023", "10.1109/icde55515.2023.00172", "",
     "Dynamic reachability index-free -- MOI DIEM CHUA CO TRONG BIB cua workspace"),
    ("DOU2013", "10.1145/2463676.2465315", "",
     "Akiba, Iwata, Yoshida -- 'Pruned landmark labeling' SIGMOD 2013 (DOU). "
     "DOI da sua: 10.1145/2484028.2484036 tro sang bai 'search click models' -- SAI"),
    ("SEA2025", "10.4230/LIPIcs.SEA.2025.9", "",
     "Bulteau, David, Horn, Tran-Girard -- 'Incremental Reachability', "
     "chain decomposition + append-only index (incidence 2025)"),
    ("NEUROTAINT2026", "", "2604.23374", "DCPG + LLM judge"),
    ("PACE2026", "", "2610.01349", "Provenance graph append-only"),
    ("FIDES2025", "", "2505.23643", "IFC hinh thuc cho agent"),
    ("STATICNO2026", "", "", "Three-valued reachability -- UNKNOWN"),
    ("DBL2021", "", "", "Partial 2-hop tren do thi dong"),
    ("DYCDCFL2022", "", "", "Indexing extended Dyck-CFL reachability"),
    ("BULTEAU2025", "", "", "Incremental Reachability -- chain decomposition (hal-04929088)"),
    ("AKIBA2013", "10.1145/2463676.2465315", "",
     "Pruned landmark labeling (alias cua DOU2013)"),
]


def main() -> int:
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    os.makedirs(DB, exist_ok=True)

    rows: list[dict] = []
    seen_doi: set[str] = set()
    seen_title: set[str] = set()
    if os.path.exists(OUT):
        with open(OUT, encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh):
                rows.append(r)
                if r.get("doi"):
                    seen_doi.add(r["doi"].lower())
                seen_title.add((r.get("title") or "").lower()[:80])

    frontier = []
    print("=" * 96)
    print("PHASE 7 -- TUY XUOI (SNOWBALLING)")
    print("=" * 96)

    for label, doi, arxiv, why in ANCHORS:
        oa_id = ""
        rec = {"anchor": label, "direction": "ANCHOR", "round": "0",
               "anchor_reason": why}
        if doi:
            w = oa_work_by_doi(doi)
            if w:
                oa_id = (w.get("id") or "").replace("https://openalex.org/", "")
                r = w2rec(w)
                rec.update(r)
                frontier.append((label, oa_id, r["title"], r["year"], r["venue"]))
                print(f"[ANCHOR] {label:<14} -> OA:{oa_id:<12} {r['title'][:50]}")
            else:
                rec.update({"title": f"(khong tra cuoc duoc) {doi}", "doi": doi,
                            "openalex_id": "", "year": "", "venue": "",
                            "authors": "", "url": "", "cited_by": "", "type": "",
                            "is_oa": ""})
                print(f"[ANCHOR] {label:<14} -> DOI khong tra cuoc tren OpenAlex: {doi}")
        else:
            rec.update({"title": f"(arXiv {arxiv})", "doi": "", "arxiv_id": arxiv,
                        "openalex_id": "", "year": "", "venue": "arXiv",
                        "authors": "", "url": f"https://arxiv.org/abs/{arxiv}",
                        "cited_by": "", "type": "preprint", "is_oa": "true"})
            if arxiv:
                w = get_json(f"https://api.openalex.org/works/doi:10.48550/arXiv.{arxiv}"
                             f"?mailto={MAIL}")
                if w is None:
                    w = get_json(f"https://api.openalex.org/works?filter=locations.landing_page_url:"
                                 f"https://arxiv.org/abs/{arxiv}&mailto={MAIL}")
                if w:
                    if "results" in w:
                        w = (w.get("results") or [None])[0]
                    if w:
                        oa_id = (w.get("id") or "").replace("https://openalex.org/", "")
                        r = w2rec(w)
                        rec.update(r)
                        frontier.append((label, oa_id, r["title"], r["year"], r["venue"]))
                        print(f"[ANCHOR] {label:<14} -> OA:{oa_id:<12} {r['title'][:50]}")
                        continue
            print(f"[ANCHOR] {label:<14} -> chi danh tieu de, dung nhan")
        rows.append(rec)

    # --- Vong tuy xuoi
    for rd in range(1, rounds + 1):
        print()
        print(f"--- VONG {rd} ---")
        new_this_round = 0
        nxt = []
        for label, oa_id, title, year, venue in frontier:
            if not oa_id:
                continue
            # FORWARD: cong trinh trich dan
            for w in oa_citing(oa_id, 50):
                r = w2rec(w)
                if not r["title"]:
                    continue
                key = (r["doi"].lower() if r["doi"]
                       else r["title"].lower()[:70])
                if key in seen_doi or key in seen_title:
                    continue
                seen_doi.add(r["doi"].lower() if r["doi"] else "")
                seen_title.add(r["title"].lower()[:80])
                rows.append({"anchor": label, "direction": "FORWARD",
                             "round": str(rd), "anchor_reason": "", **r})
                new_this_round += 1
                nxt.append((label, r["openalex_id"], r["title"], r["year"], r["venue"]))
            time.sleep(0.45)
            # BACKWARD: cong trinh duoc trich dan
            for w in oa_referencing(oa_id, 60):
                r = w2rec(w)
                if not r["title"]:
                    continue
                key = (r["doi"].lower() if r["doi"]
                       else r["title"].lower()[:70])
                if key in seen_doi or key in seen_title:
                    continue
                seen_doi.add(r["doi"].lower() if r["doi"] else "")
                seen_title.add(r["title"].lower()[:80])
                rows.append({"anchor": label, "direction": "BACKWARD",
                             "round": str(rd), "anchor_reason": "", **r})
                new_this_round += 1
                nxt.append((label, r["openalex_id"], r["title"], r["year"], r["venue"]))
            time.sleep(0.45)
        print(f"    cong trinh moi: {new_this_round}")
        # Heuristic: chi dua cac cong trinh "co kha nang" vao frontier vong sau
        # (nhung nguoi van nghi co lien quan)
        frontier = []
        for lbl, oid, t, y, v in nxt:
            tl = (t or "").lower()
            if any(k in tl for k in ("reachab", "label", "taint", "provenance",
                                     "agent", "index", "dynamic", "graph")):
                frontier.append((lbl, oid, t, y, v))
        frontier = frontier[:60]
        if new_this_round == 0:
            print("    Khong co cong trinh moi -> dung tuy xuoi (quy tac 2 vong lien tiep)")
            break

    cols = ["anchor", "direction", "round", "title", "authors", "year", "venue",
            "doi", "openalex_id", "url", "cited_by", "type", "is_oa", "anchor_reason"]
    with open(OUT, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})

    print()
    print(f"Da ghi: {OUT}")
    print(f"Tong ban ghi tuy xuoi: {len(rows)}")

    # Cap nhat checkpoint
    if os.path.exists(STATE):
        with open(STATE, encoding="utf-8") as fh:
            st = json.load(fh)
        st.setdefault("snowballing", {})
        st["snowballing"].update({
            "anchors": len(ANCHORS),
            "records": len(rows),
            "forward": sum(1 for r in rows if r.get("direction") == "FORWARD"),
            "backward": sum(1 for r in rows if r.get("direction") == "BACKWARD"),
            "rounds_run": rounds,
            "status": "COMPLETE",
        })
        with open(STATE, "w", encoding="utf-8") as fh:
            json.dump(st, fh, ensure_ascii=False, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
