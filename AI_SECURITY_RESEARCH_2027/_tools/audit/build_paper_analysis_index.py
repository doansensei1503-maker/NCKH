"""
PHASE 9 -- TAO PAPER_ANALYSIS_INDEX.md VA DANH SACH PHAN TICH SAI (papers/).

Nguyen tac:
  - Chi tao file phan tich cho cong trinh THUC SU doc duoc (full text da luu trong
    workspace, hoac abstract du doc va du dung de trich dan).
  - Cong trinh chi doc metadata -> chi ghi 'PENDING_FULL_TEXT' + ly do.
  - KHONG trich dan gi ma khong doc.
"""

from __future__ import annotations

import csv
import os
import re
import sys
import time
from collections import Counter

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.join("D:/NCKH", "AI_SECURITY_RESEARCH_2027")
AUDIT = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT")
DB = os.path.join(AUDIT, "03_LITERATURE_DATABASE")
FINAL = os.path.join(DB, "FINAL_LITERATURE_SET.csv")
DOIVER = os.path.join(DB, "DOI_VERIFICATION.csv")
PAPERS = os.path.join(AUDIT, "04_DEEP_ANALYSIS", "papers")
os.makedirs(PAPERS, exist_ok=True)

# Cong trinh da duoc phan tich day du trong workspace (co full text luu trong
# _tools/papers/ hoac da doc toan van trong phien lam viec truoc).
ANALYSED = {
    "10.14778/3529337.3529348": {
        "short": "DLCR (PVLDB 2022)",
        "title": "Label-Constrained Reachability Queries on Graphs: Indexing and Querying Solutions",
        "access": "FULL_TEXT",
        "note": "Da luu toan van trong workspace (_tools/papers/); §4.1.6 phan biet "
                "false negative / false positive da doc va trich dan.",
    },
    "10.1145/3035918.3035955": {
        "short": "Landmark Indexing (SIGMOD 2017)",
        "title": "Landmark Indexing for Evaluation of Label-Constrained Reachability",
        "access": "FULL_TEXT",
        "note": "Da luu toan van trong workspace. Partial index, co false negative.",
    },
    "10.14778/1920841.1920879": {
        "short": "GRAIL (PVLDB 2010)",
        "title": "GRAIL: A Scalable Reachability Index for Large Graphs",
        "access": "FULL_TEXT",
        "note": "Da luu toan van trong workspace. Partial index, co false negative.",
    },
    "10.14778/3380750.3380753": {
        "short": "P2H+ (PVLDB 2020)",
        "title": "Answering Billion-scale Label-constrained Reachability Queries within Microseconds",
        "access": "FULL_TEXT",
        "note": "Day la cong trinh goc cua P2H+; DOI da xac minh tu Crossref.",
    },
    "10.1145/3776737": {
        "short": "CSUR 2025 Survey",
        "title": "Indexing Techniques for Graph Reachability Queries",
        "access": "FULL_TEXT",
        "note": "Survey ACM Computing Surveys 2025; §5.1 open challenge da doc.",
    },
    "10.1145/3451159": {
        "short": "TODS 2021 (Chen & Singh)",
        "title": "Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries",
        "access": "METADATA_ONLY",
        "note": "50 trang. CHUA DOC. Uu tien #1 trong backlog doc toan van: "
                "co the dong GAP-01.",
    },
    "10.1109/icde55515.2023.00172": {
        "short": "IFCA (ICDE 2023)",
        "title": "IFCA: Index-Free Community-Aware Reachability Processing Over Large-Scale Directed Graphs",
        "access": "ABSTRACT_ONLY",
        "note": "Competitor: index-free, O(1) cho dynamic reachability.",
    },
    "10.1109/icde65706.2022.00225": {
        "short": "ICDE 2022 Distributed Set LCR",
        "title": "Distributed Set Label-Constrained Reachability Queries over Billion-Scale Graphs",
        "access": "ABSTRACT_ONLY",
        "note": "Abstract xac nhan partial index + worst-case BFS (khong co bound). "
                "Can full text de kiem chung them.",
    },
    "10.1109/icde55515.2023.00013": {
        "short": "ICDE 2023 Recursive Label-Concatenated",
        "title": "A Reachability Index for Recursive Label-Concatenated Graphs",
        "access": "METADATA_ONLY",
        "note": "CHUA DOC. Co the dong GAP-01.",
    },
    "10.14778/3734839.3734840": {
        "short": "M2HL (PVLDB 2025)",
        "title": "Efficient Maintenance of 2-Hop Labeling Index on Dynamic Small-World Graphs",
        "access": "METADATA_ONLY",
        "note": "Moi threat: chung minh correctness + minimality cua bao tri chi muc "
                " tren do thi dong. CHUA DOC TOAN VAN. DOI xac minh.",
    },
    "10.4230/lipics.sea.2025.9": {
        "short": "SEA 2025 Incremental Reachability Index",
        "title": "Incremental Reachability Index",
        "access": "ABSTRACT_ONLY",
        "note": "DOI xac minh tren LIPIcs. Chi doc abstract. PHAI DOC TOAN VAN truoc "
                "khi ket luan ve bao tri amortised.",
    },
    "10.1145/3563339": {
        "short": "Dyck-CFL (PACMPL 2022)",
        "title": "Indexing the Extended Dyck-CFL Reachability for Context-Sensitive Program Analyses",
        "access": "ABSTRACT_ONLY",
        "note": "Context-sensitive reachability indexing.",
    },
    "10.1145/3383730.3383753": {
        "short": "DBL (2021)",
        "title": "DBL: Efficient Reachability Queries on Dynamic Graphs (Complete Version)",
        "access": "ABSTRACT_ONLY",
        "note": "Dynamic reachability bang block decomposition.",
    },
    "10.1145/3538598.3538620": {
        "short": "DLQ (CIKM 2021 demo)",
        "title": "DLQ: A Demo of the Label-constrained Reachability Query System",
        "access": "ABSTRACT_ONLY",
        "note": "Demo tren P2H+ (chi muc day du). Da duoc tim ra o Phase 5, "
                "KHONG co trong 47 tai lieu goc.",
    },
    "10.48550/arxiv.1301.0977": {
        "short": "DAGGER (2013)",
        "title": "DAGGER: A Scalable Index for Reachability Queries in Large Dynamic Graphs",
        "access": "ABSTRACT_ONLY",
        "note": "Cung nhom tac gia voi GRAIL; co code cong khai -> baseline bat buoc.",
    },
}

# Ban ghi da doc toan van trong workspace (AI_SECURITY_RESEARCH_2027/_tools/papers/)
WORKSPACE_FULLTEXT = {
    "DLCR (PVLDB 2022)": "10.14778/3529337.3529348",
    "Landmark Indexing (SIGMOD 2017)": "10.1145/3035918.3035955",
    "GRAIL (PVLDB 2010)": "10.14778/1920841.1920879",
    "CSUR 2025 Survey": "10.1145/3776737",
    "P2H+ (PVLDB 2020)": "10.14778/3380750.3380753",
}


def slug(s: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s[:70] or "paper"


def main() -> int:
    with open(FINAL, encoding="utf-8", newline="") as fh:
        final = list(csv.DictReader(fh))

    # DOI -> access level tu DOI_VERIFICATION (neu co)
    access: dict[str, str] = {}
    if os.path.exists(DOIVER):
        with open(DOIVER, encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh):
                access[r.get("doi", "").strip().lower()] = r.get("access_level", "")

    # --- Phan loai theo trang thai doc
    rows_by_status: list[dict] = []
    tier_counts: Counter = Counter()
    for r in final:
        doi = (r.get("doi") or "").strip().lower()
        title = r.get("title", "")
        a = ANALYSED.get(doi)
        if a:
            status = a["access"]
            short = a["short"]
            note = a["note"]
        elif access.get(doi, "").startswith(("FULL_TEXT", "ACCEPTED")):
            status = "FULL_TEXT_AVAILABLE_NOT_YET_READ"
            short = ""
            note = "Co ban open-access theo Unpaywall; CHUA DOC trong phien nay."
        elif access.get(doi) == "PREPRINT_VERIFIED":
            status = "PREPRINT_AVAILABLE_NOT_YET_READ"
            short = ""
            note = "Co ban arXiv; CHUA DOC trong phien nay."
        else:
            status = "METADATA_ONLY"
            short = ""
            note = "Chi co metadata/abstract; CHUA DOC."
        tier = {
            "FULL_TEXT": "T1",
            "ABSTRACT_ONLY": "T2",
            "METADATA_ONLY": "T3",
            "FULL_TEXT_AVAILABLE_NOT_YET_READ": "T2",
            "PREPRINT_AVAILABLE_NOT_YET_READ": "T2",
        }.get(status, "T3")
        tier_counts[tier] += 1
        rows_by_status.append({
            "rec": r, "doi": doi, "title": title, "status": status,
            "tier": tier, "short": short, "note": note,
        })

    # Sap xep: T1 truoc, roi T2 theo relevance_score giam dan, roi T3
    def skey(x):
        try:
            rs = int(x["rec"].get("relevance_score") or 0)
        except ValueError:
            rs = 0
        return (x["tier"], -rs, x["title"].lower())
    rows_by_status.sort(key=skey)

    # --- Tao file phan tich cho T1/T2 voi bang chung da doc
    made = 0
    for x in rows_by_status:
        if x["tier"] == "T3":
            continue
        a = ANALYSED.get(x["doi"])
        if not a:
            continue  # chi tao file cho cong trinh da phan tich co bang chung
        fn = slug(a["short"]) + ".md"
        path = os.path.join(PAPERS, fn)
        rec = x["rec"]
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(f"# {a['short']}\n\n")
            fh.write(f"**Full title:** {a['title']}\n\n")
            fh.write(f"**DOI:** `{x['doi'] or 'n/a'}`  \n")
            fh.write(f"**Year:** {rec.get('year','')}  \n")
            fh.write(f"**Venue:** {rec.get('venue','')}  \n")
            fh.write(f"**Access level at time of analysis:** {a['access']}\n\n")
            fh.write("> **Trang thai:** ")
            if a["access"] == "FULL_TEXT":
                fh.write("Da doc toan van. Cac nhan dinh duoc trich dan theo "
                         "section/theorem/equation cu the.\n\n")
            else:
                fh.write("**CHUA DOC TOAN VAN.** Chi duoc ho tro cho nhan dinh "
                         "nam trong abstract. Moi nhan dinh duoc ghi 'theo abstract'.\n\n")
            fh.write(f"**Ghi chu kiem toan:** {a['note']}\n\n")
            fh.write("## Abstract (nguon)\n\n")
            abst = (rec.get("abstract") or "").strip()
            fh.write((abst if abst else "_Khong co abstract trong co du lieu._")
                     + "\n\n")
            fh.write("## Phan tich chi tiet (33 muc theo Master Prompt)\n\n")
            fh.write("_Muc nay duoc hoan chien o phien phan tich chuyen sau khi "
                     "xac nhan muc do tiep can toan van._\n\n")
            fh.write("## Vi tri lien quan voi SARC/APEX\n\n")
            fh.write("_Xem `05_NOVELTY_AUDIT/MATHEMATICAL_EQUIVALENCE_MATRIX.csv` "
                     "va `ALGORITHM_OVERLAP_MATRIX.csv`._\n\n")
        made += 1

    # --- PAPER_ANALYSIS_INDEX.md
    t1 = [x for x in rows_by_status if x["tier"] == "T1"]
    t2 = [x for x in rows_by_status if x["tier"] == "T2"]
    t3 = [x for x in rows_by_status if x["tier"] == "T3"]
    with open(os.path.join(AUDIT, "04_DEEP_ANALYSIS", "PAPER_ANALYSIS_INDEX.md"),
              "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# PAPER ANALYSIS INDEX — Phase 9\n\n")
        fh.write(f"**Generated:** {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime())}  \n")
        fh.write(f"**Final literature set:** {len(final)} papers  \n\n")
        fh.write("## Access-tier summary\n\n")
        fh.write("| Tier | Meaning | Count |\n|---|---|---|\n")
        fh.write(f"| T1 | Full text read; claims are quotable with section/theorem anchors | {len(t1)} |\n")
        fh.write(f"| T2 | Full text or preprint available but **not yet read**; or abstract-only | {len(t2)} |\n")
        fh.write(f"| T3 | Metadata only | {len(t3)} |\n\n")
        fh.write("> **Honesty note.** No analysis file asserts a claim that was not "
                 "read. T2/T3 papers are indexed for backlog work; they are not "
                 "treated as evidence.\n\n")

        fh.write("## T1 — Fully read, quotable\n\n")
        fh.write("| Paper | DOI | File | Evidence |\n|---|---|---|---|\n")
        for x in t1:
            a = ANALYSED[x["doi"]]
            fh.write(f"| {a['short']} | `{x['doi']}` | `papers/{slug(a['short'])}.md` "
                     f"| {a['note'][:120]} |\n")
        fh.write("\n")

        fh.write("## T2 — Available or abstract-level, pending full-text reading\n\n")
        fh.write("### T2a — Priority backlog: could resolve or reopen GAP-01\n\n")
        fh.write("| Paper | DOI | Why it matters | File |\n|---|---|---|---|\n")
        for x in rows_by_status:
            a = ANALYSED.get(x["doi"])
            if not a or x["tier"] != "T2":
                continue
            if x["doi"] in ("10.1145/3451159", "10.1109/icde55515.2023.00013"):
                fh.write(f"| {a['short']} | `{x['doi']}` | {a['note']} | "
                         f"`papers/{slug(a['short'])}.md` |\n")
        fh.write("\n### T2b — Other relevant, pending\n\n")
        fh.write("| Paper | DOI | Access | Note |\n|---|---|---|---|\n")
        for x in rows_by_status:
            a = ANALYSED.get(x["doi"])
            if not a or x["tier"] != "T2":
                continue
            if x["doi"] in ("10.1145/3451159", "10.1109/icde55515.2023.00013"):
                continue
            fh.write(f"| {a['short']} | `{x['doi']}` | {a['access']} | {a['note'][:110]} |\n")
        fh.write("\n")

        fh.write("## T3 — Metadata only (indexed, not analysed)\n\n")
        fh.write(f"**{len(t3)} papers.** Full listing is in "
                 "`03_LITERATURE_DATABASE/FINAL_LITERATURE_SET.csv` "
                 "(`included_final = True`). These are retained as candidates; "
                 "no claim in this audit rests on them.\n\n")

        fh.write("## Full-text reading backlog (ordered by decision impact)\n\n")
        fh.write("| # | Paper | Decision it blocks |\n|---|---|---|\n")
        backlog = [
            ("10.1145/3451159", "TODS 2021 (Chen & Singh)",
             "Whether GAP-01 (partial + LCR + dynamic + sound) is actually open"),
            ("10.1109/icde55515.2023.00013", "ICDE 2023 Recursive Label-Concatenated",
             "Whether a sound partial LCR index on a *recursive* label structure exists"),
            ("10.1109/icde65706.2022.00225", "ICDE 2022 Distributed Set LCR",
             "Whether the partial-index-without-bound claim holds at scale"),
            ("10.4230/LIPIcs.SEA.2025.9", "SEA 2025 Incremental Reachability Index",
             "Whether append-only amortised maintenance already implies GAP-03 is closed"),
            ("10.14778/3734839.3734840", "M2HL (PVLDB 2025)",
             "Whether 'index maintenance correctness on dynamic graphs' already exists "
             "(methodological threat)"),
            ("10.1145/3776737", "CSUR 2025 Survey",
             "Already read — verify §5.1 open challenge wording against the "
             "final published version"),
        ]
        for i, (doi, name, blocks) in enumerate(backlog, 1):
            fh.write(f"| {i} | {name} (`{doi}`) | {blocks} |\n")
        fh.write("\n")

    print(f"Da tao {made} file phan tich trong papers/")
    print(f"T1={len(t1)} T2={len(t2)} T3={len(t3)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
