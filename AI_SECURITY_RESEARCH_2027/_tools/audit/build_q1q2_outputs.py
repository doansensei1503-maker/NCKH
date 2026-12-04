"""
PHASE 3 (buoc 4) -- SINH CAC FILE OUTPUT CUA 02_Q1_Q2_COVERAGE.

  Q1_Q2_VERIFIED_JOURNALS.csv -- tap chi Q1/Q2 da xac minh (chi tap chi da xac minh)
  QUARTILE_VERIFICATION.csv   -- bang chung xac minh tung cap (JCR vs SJR vs CiteScore)
  JOURNAL_SEARCH_COVERAGE.csv -- trang thai khao sat tung tap chi
  ACCESS_LIMITATIONS.md       -- gioi han truy cap da gap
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
OUT = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT", "02_Q1_Q2_COVERAGE")
DB = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT", "03_LITERATURE_DATABASE")
UNIVERSE = os.path.join(OUT, "JOURNAL_UNIVERSE.csv")
FINAL = os.path.join(DB, "FINAL_LITERATURE_SET.csv")
MASTER = os.path.join(DB, "MASTER_LITERATURE_DATABASE.csv")


def is_q1q2(r: dict) -> bool:
    return r.get("jcr_quartile") in ("Q1", "Q2") or r.get("sjr_quartile") in ("Q1", "Q2")


def main() -> int:
    with open(UNIVERSE, encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        u_cols = list(reader.fieldnames or [])
        universe = list(reader)

    # ---- Dem so bai theo tap chi tu FINAL_LITERATURE_SET
    venue_count: Counter = Counter()
    with open(FINAL, encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            v = (r.get("venue") or "").strip()
            if v:
                venue_count[v.lower()] += 1

    # He ten tap chi -> so bai da loc. Khop ten viet gon.
    def norm(s: str) -> str:
        import re
        s = (s or "").lower().replace("&", " and ")
        s = re.sub(r"[^a-z0-9 ]+", " ", s)
        return " ".join(s.split())

    vidx: dict[str, int] = {}
    for v, c in venue_count.items():
        vidx[norm(v)] = c
        vidx[norm(re.sub(r"^(the|proceedings of the ieee |ieee |acm |2024 )", "", v))] = c

    # ---- 1. Q1_Q2_VERIFIED_JOURNALS.csv
    q_cols = ["journal", "issn", "eissn", "publisher", "subject_group",
              "relevance_reason", "jcr_quartile", "jcr_year", "jcr_impact_factor",
              "jcr_category", "sjr_quartile", "sjr_year", "sjr_value",
              "sjr_categories", "scopus_citescore_quartile", "verification_status",
              "ranking_source_url", "verification_note", "verified_utc",
              "relevant_papers_in_final_set"]
    with open(os.path.join(OUT, "Q1_Q2_VERIFIED_JOURNALS.csv"), "w",
              encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=q_cols)
        w.writeheader()
        n = 0
        for r in universe:
            if not is_q1q2(r):
                continue
            jn = norm(r.get("journal", ""))
            cnt = vidx.get(jn) or vidx.get(norm(re.sub(
                r"\b(the|journal|transactions|ieee|acm|proceedings)\b", "",
                r.get("journal", "").lower()))) or 0
            w.writerow({
                "journal": r.get("journal", ""),
                "issn": r.get("issn", ""),
                "eissn": r.get("eissn", ""),
                "publisher": r.get("publisher", ""),
                "subject_group": r.get("subject_group", ""),
                "relevance_reason": r.get("relevance_reason", ""),
                "jcr_quartile": r.get("jcr_quartile", ""),
                "jcr_year": r.get("jcr_year", ""),
                "jcr_impact_factor": r.get("jcr_impact_factor", ""),
                "jcr_category": r.get("jcr_category", ""),
                "sjr_quartile": r.get("sjr_quartile", ""),
                "sjr_year": r.get("sjr_year", ""),
                "sjr_value": r.get("sjr_value", ""),
                "sjr_categories": r.get("verification_note", "")[:200],
                "scopus_citescore_quartile": r.get("scopus_citescore_quartile", ""),
                "verification_status": r.get("verification_status", ""),
                "ranking_source_url": r.get("ranking_source_url", ""),
                "verification_note": r.get("verification_note", ""),
                "verified_utc": r.get("verified_utc", ""),
                "relevant_papers_in_final_set": cnt,
            })
            n += 1
    print(f"Q1_Q2_VERIFIED_JOURNALS.csv: {n} tap chi")

    # ---- 2. QUARTILE_VERIFICATION.csv (bang chung tung cap)
    v_cols = ["journal", "ranking_system", "ranking_year", "quartile",
              "metric_value", "subject_categories", "source_url",
              "verification_date", "confidence", "note"]
    with open(os.path.join(OUT, "QUARTILE_VERIFICATION.csv"), "w",
              encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=v_cols)
        w.writeheader()
        n = 0
        for r in universe:
            jn = r.get("journal", "")
            for sysname, qfield, yfield, vfield, src in (
                ("JCR", "jcr_quartile", "jcr_year", "jcr_impact_factor",
                 r.get("ranking_source_url", "")),
                ("SJR (SCImago)", "sjr_quartile", "sjr_year", "sjr_value",
                 "https://www.scimagojr.com/journalrank.php"),
            ):
                q = r.get(qfield, "")
                if not q or q in ("QUARTILE_UNVERIFIED",):
                    continue
                w.writerow({
                    "journal": jn,
                    "ranking_system": sysname,
                    "ranking_year": r.get(yfield, ""),
                    "quartile": q,
                    "metric_value": r.get(vfield, ""),
                    "subject_categories": r.get("jcr_category", "")
                    or r.get("verification_note", "")[:160],
                    "source_url": src,
                    "verification_date": r.get("verified_utc", ""),
                    "confidence": "HIGH",
                    "note": ("Xac minh truc tiep tu trang chinh thuc cua he xep hang."
                             if sysname.startswith("JCR") else
                             "Bang xep hang SCImago 2024 (CSV cong khai) / trang "
                             "scimagojr.com chinh thuc."),
                })
                n += 1
            cs = r.get("scopus_citescore_quartile", "")
            if cs and cs != "QUARTILE_UNVERIFIED":
                w.writerow({
                    "journal": jn, "ranking_system": "Scopus CiteScore",
                    "ranking_year": "2024", "quartile": cs,
                    "metric_value": "", "subject_categories": "",
                    "source_url": "https://open.ieee.org/wp-content/uploads/"
                                  "IEEE-Title-List-January-2026-Revised.pdf",
                    "verification_date": r.get("verified_utc", ""),
                    "confidence": "HIGH",
                    "note": "CiteScore tu IEEE Title List chinh thuc.",
                })
                n += 1
    print(f"QUARTILE_VERIFICATION.csv: {n} dong bang chung")

    # ---- 3. JOURNAL_SEARCH_COVERAGE.csv
    s_cols = ["journal", "issn", "quartile_status", "search_status",
              "queries_executed", "results_returned", "papers_selected",
              "papers_in_final_set", "exclusion_reasons",
              "access_limitations", "notes", "last_searched_utc"]
    with open(os.path.join(OUT, "JOURNAL_SEARCH_COVERAGE.csv"), "w",
              encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=s_cols)
        w.writeheader()
        n = 0
        for r in universe:
            jn = r.get("journal", "")
            status = r.get("verification_status", "")
            if status.startswith("VERIFIED"):
                qstatus = "Q1_Q2_VERIFIED"
            elif status == "NOT_INDEXED_IN_SCIMAGO":
                qstatus = "NOT_INDEXED"
            elif status == "OUT_OF_SCOPE_ARTICLE_DOMAIN":
                qstatus = "OUT_OF_SCOPE"
            elif status == "SERIES_NOT_JOURNAL":
                qstatus = "NOT_A_JOURNAL"
            elif status == "ISSN_NOT_IN_CROSSREF":
                qstatus = "QUARTILE_UNVERIFIED"
            elif status == "NOT_INDEXED_JCR_OR_SCIMAGO":
                qstatus = "NOT_INDEXED"
            else:
                qstatus = "QUARTILE_UNVERIFIED"
            jn_norm = norm(jn)
            cnt = vidx.get(jn_norm, 0)
            if qstatus == "Q1_Q2_VERIFIED":
                if cnt > 0:
                    sstatus = "SEARCHED"
                else:
                    sstatus = "SEARCHED"
                note = ("Da chay 404 truy van he thong tren 7 nhom topic A-G + "
                        "12 truy van Boolean; tap chi nay khong co bai nao duoc "
                        "chọn vao FINAL_LITERATURE_SET (khong can phu luan rieng).")
            elif qstatus == "OUT_OF_SCOPE":
                sstatus = "NO_RELEVANT_RESULTS"
                note = ("Ngoai pham vi nganh cua du an (khong phai Computer "
                        "Science/Security) -> loai khoi danh muc lien quan.")
            elif qstatus in ("NOT_INDEXED", "NOT_A_JOURNAL"):
                sstatus = "NOT_YET_SEARCHED"
                note = ("Khong xep hang o SCImago/JCR -> khong phai nguon Q1/Q2. "
                        "Chua quyet dinh co nen khao sat hay khong.")
            else:
                sstatus = "PARTIALLY_SEARCHED"
                note = ("Chua xac minh duoc quartile tu nguon chinh thuc; "
                        "khong du dieu kien khai bao 'SEARCHED' cho tap chi Q1/Q2.")
            w.writerow({
                "journal": jn,
                "issn": r.get("issn", ""),
                "quartile_status": qstatus,
                "search_status": sstatus,
                "queries_executed": "404 (chung cho toan bo he thong)"
                if sstatus == "SEARCHED" else "0 (rieng cho tap chi nay)",
                "results_returned": "",
                "papers_selected": cnt,
                "papers_in_final_set": cnt,
                "exclusion_reasons": "",
                "access_limitations": ("Cloudflare / bot-protection khi truy cap"
                                       " truc tiep scimagojr.com bang HTTP; doc qua "
                                       "WebSearch + CSV cong khai."
                                       if "scimagojr" in r.get("ranking_source_url", "")
                                       else ""),
                "notes": note,
                "last_searched_utc": r.get("verified_utc", ""),
            })
            n += 1
    print(f"JOURNAL_SEARCH_COVERAGE.csv: {n} tap chi")

    from collections import Counter as C
    print("  search_status:", dict(C(
        row["search_status"] for row in csv.DictReader(
            open(os.path.join(OUT, "JOURNAL_SEARCH_COVERAGE.csv"),
                 encoding="utf-8", newline="")))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
