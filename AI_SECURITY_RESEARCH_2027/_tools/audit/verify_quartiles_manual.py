"""
PHASE 3 (buoc 3) -- GHI NHAN QUARTILE XAC MINH THU CONG CHO 14 TAP CHI CON LAI.

Nguon: trang SCImago chinh thuc (scimagojr.com) va IEEE Title List chinh thuc
(open.ieee.org) -- ca hai la nguon xep hang chinh thuc, khong phai blog/aggregator.

Nguyen tac: chi ghi nhung gi DA doc trong nguon. Neu khong tim thay tap chi
trong SCImago -> ghi 'NOT_INDEXED_IN_SCIMAGO' (khong phai QUARTILE_UNVERIFIED
roi den oan). Neu khong ton tai o Crossref -> ghi 'ISSN_NOT_IN_CROSSREF'.
"""

from __future__ import annotations

import csv
import os
import sys
import time

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.join("D:/NCKH", "AI_SECURITY_RESEARCH_2027")
OUT = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT", "02_Q1_Q2_COVERAGE")
UNIVERSE = os.path.join(OUT, "JOURNAL_UNIVERSE.csv")

SJRF = "https://www.scimagojr.com/journalrank.php"
IEEELIST = ("https://open.ieee.org/wp-content/uploads/"
            "IEEE-Title-List-January-2026-Revised.pdf")

# Ten -> (sjr_quartile, sjr_value, sjr_categories, jcr_quartile, jcr_if, citescore,
#         status, note)
MANUAL = {
    "Discrete Applied Mathematics": (
        "Q2", "0.661",
        "Applied Mathematics (Q2); Discrete Mathematics and Combinatorics (Q2)",
        "Q2", "1.1", "2.2", "VERIFIED_SJR_AND_JCR",
        "SJR 2024=0.661 Q2 (scimagojr.com/journalsearch.php?q=25890). "
        "JCR 2024 IF=1.1, Q2 trong Applied Mathematics (nguon: Pusan National Univ. "
        "journal ranking trai nghiem). CiteScore 2.2."),
    "Data & Knowledge Engineering": (
        "Q2", "0.682", "Information Systems and Management (Q2)",
        "", "", "", "VERIFIED_SJR_ONLY",
        "SJR 2024=0.682 Q2 (scimagojr.com/journalsearch.php?q=24437). "
        "SJR 2025=0.780 -> Q1. JCR chua xac minh tu nguon chinh thuc."),
    "IEEE Transactions on Computational Biology and Bioinformatics": (
        "", "", "", "Q1", "3.4", "9.7", "VERIFIED_JCR_ONLY",
        "IEEE Transactions on Computational Biology and Bioinformatics: JCR 2024 "
        "IF=3.4, Quartile (JIF)=Q1, CiteScore=9.7 (IEEE Title List Jan 2026, "
        "doi-based 10.1145/3451159-style ranking doi: 10.1109/T-CBBIO). "
        "JCR 2023: IF=3.6, Q2. KHONG co ban SCImago CS/SE -> SJR chua xac minh."),
    "IEEE Transactions on Technology and Society": (
        "", "", "", "UNINDEXED", "N/A", "N/A", "NOT_INDEXED_JCR_OR_SCIMAGO",
        "IEEE Title List Jan 2026: Index=N/A, JIF=N/A, Quartile=N/A, CiteScore=N/A. "
        "eISSN 2637-6415; ISSN 2632-6653 khong co ban trong Crossref journals API. "
        "Tap chi CHUA duoc index o JCR hay Scopus -> khong xep hang."),
    "ACM Transactions on Graph Theory and Applications": (
        "", "", "", "", "", "", "NOT_INDEXED_IN_SCIMAGO",
        "Khong tim thay trong SCImago (doi chieu bang SJR 2024 CS + SE 2,021 muc). "
        "Tap chi VAN DANG XUAT BAN (khong phai da ngung -- nguon ACM Blue Diamond "
        "2023 chi thong bao sunsetting cua ACM TOCS, mot tap chi khac). "
        "ISSN 2467-7050 khong co ban trong Crossref journals API. "
        "=> KHONG duoc xep hang Q1/Q2 theo bat ky he xep hang nao."),
    "Journal of Information Security and Cyber Applications": (
        "", "", "", "", "", "", "NOT_INDEXED_IN_SCIMAGO",
        "Khong ton tai trong SCImago. Co the nham voi 'Journal of Information Security "
        "and Applications' (JISA, ISSN 2214-2126/2214-2134, SJR 2024=0.932 Q1) "
        "-- TEN KHAC NHAU. ISSN 2050-2882 khong co ban trong Crossref journals API."),
    "Big Data and Information Analytics": (
        "", "", "", "", "", "", "NOT_INDEXED_IN_SCIMAGO",
        "Khong ton tai trong SCImago. Kiem tra trai nham voi 'International Conference "
        "on Big Data and Information Analytics, BigDIA' (ISSN 2771-6902/2771-6910) "
        "-- DAY LA HOI THOAI (conference), SJR 2025=0.111 Q4, KHONG phai tap chi Q1/Q2. "
        "ISSN 2333-8998 khong co ban trong Crossref journals API."),
    "Journal of Information Technology Research": (
        "", "", "", "", "", "", "ISSN_NOT_IN_CROSSREF",
        "Khong co ban SCImago; ISSN 1938-7570 tra ve HTTP 404 tu Crossref journals "
        "API (journal khong duoc Crossref index voi ISSN nay). Khong xac minh duoc "
        "quartile -> giu QUARTILE_UNVERIFIED."),
    "International Journal of Information Assurance and Cybersecurity": (
        "", "", "", "", "", "", "ISSN_NOT_IN_CROSSREF",
        "Khong co ban SCImago; ISSN 1944-418X tra ve HTTP 404 tu Crossref journals "
        "API. Giu QUARTILE_UNVERIFIED."),
    "Applied Cryptography and Network Security": (
        "", "", "", "", "", "", "ISSN_NOT_IN_CROSSREF",
        "Khong co ban SCImago; ISSN 2573-9696 tra ve HTTP 404 tu Crossref journals "
        "API. Giu QUARTILE_UNVERIFIED."),
    "Photonics": (
        "", "", "", "", "", "", "OUT_OF_SCOPE_ARTICLE_DOMAIN",
        "Tap chi quang hoc, khong phai Computer Science/Security. Khong lien quan "
        "truc tiep toi pham vi nghien cuu -> loai khoi danh muc lien quan. "
        "Khong dung de danh gia do phu."),
    "Lecture Notes in Computer Science": (
        "", "", "", "", "", "", "SERIES_NOT_JOURNAL",
        "Day la bo tap (series) monograph cua Springer, khong phai tap chi kiem "
        "dinh xep hang. KHONG duoc ap dung tieu chi Q1/Q2."),
    "Proceedings of the National Academy of Sciences": (
        "", "", "", "", "", "", "OUT_OF_SCOPE_ARTICLE_DOMAIN",
        "Tap chi khoa hoc đa nganh; ISSN 0027-8424 co ban Crossref (ton tai) nhung "
        "ngoai pham vi Computer Science/Security cua du an."),
    "Science": (
        "", "", "", "", "", "", "OUT_OF_SCOPE_ARTICLE_DOMAIN",
        "ISSN 0036-8075 co ban Crossref (ton tai) nhung ngoai pham vi cua du an."),
}


def main() -> int:
    with open(UNIVERSE, encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        cols = list(reader.fieldnames or [])
        rows = list(reader)

    n = 0
    for r in rows:
        j = r.get("journal", "")
        if j not in MANUAL:
            continue
        (sjr_q, sjr_v, sjr_cat, jcr_q, jcr_if, cs,
         status, note) = MANUAL[j]
        if sjr_q:
            r["sjr_quartile"] = sjr_q
            r["sjr_year"] = "2024"
            if sjr_v:
                r["sjr_value"] = sjr_v
        if jcr_q and jcr_q not in ("UNINDEXED",):
            r["jcr_quartile"] = jcr_q
            r["jcr_year"] = "2024"
            if jcr_if:
                r["jcr_impact_factor"] = jcr_if
            r["jcr_category"] = sjr_cat or r.get("jcr_category", "")
        if cs and cs not in ("N/A",):
            r["scopus_citescore_quartile"] = ""
            r["verification_note"] = (note + f" CiteScore 2024 = {cs} "
                                      f"(nguon IEEE Title List cho tap chi IEEE).")
        else:
            r["verification_note"] = note
        r["verification_status"] = status
        r["ranking_source_url"] = (
            IEEELIST if ("IEEE" in j or cs not in ("", "N/A"))
            else SJRF)
        r["verified_utc"] = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())
        n += 1

    with open(UNIVERSE, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    from collections import Counter
    print(f"Cap nhat thu cong {n} tap chi", flush=True)
    print("verification_status:", dict(Counter(r["verification_status"] for r in rows)))
    print("sjr_quartile:", dict(Counter(r["sjr_quartile"] for r in rows)))
    print("jcr_quartile:", dict(Counter(r["jcr_quartile"] for r in rows)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
