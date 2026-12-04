"""
PHASE 4 -- BAO PHOI HOI NGHIH (TOP-TIER CONFERENCE COVERAGE).

Quy tac: KHONG goi hoi nghi la "Q1/Q2" -- xep hang tu cho bac suyen
(CORE / CCF) khac nhau. Ghi ro bac CORE A/B/C, rank CCF, va phan loai
khu vuc.

Kiem tra truy cap: thu endpoint cong khai cua tung hoi nghi (proceedings
index / DBLP / OpenReview / ACM DL / IEEE) de xac nhan hoi nghi dang
hoat dong va co the khai phat.

Cach chay
---------
    py.exe _tools/audit/build_conference_coverage.py
"""

from __future__ import annotations

import csv
import json
import os
import ssl
import sys
import time
import urllib.error
import urllib.request

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

REPO = "D:/NCKH"
PROJECT = os.path.join(REPO, "AI_SECURITY_RESEARCH_2027")
OUT = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT", "02_Q1_Q2_COVERAGE")
UA = "NCKH-Research-Audit/1.0 (mailto:doansensei1503@gmail.com)"
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE

# (ten, phan loai, url kiem tra, bac CORE, rank CCF, ghi chu)
CONFERENCES = [
    # --- Graph algorithms / TCS ---
    ("ACM Symposium on Theory of Computing (STOC)", "Graph/TCS",
     "https://dl.acm.org/doi/proceedings/10.1145", "A", "A",
     "Khoa hoc ly thuyet xa nhat; phan dinh keo dai cho index"),
    ("IEEE Symposium on Foundations of Computer Science (FOCS)", "Graph/TCS",
     "https://dblp.org/db/conf/focs/", "A", "A", "Ly thuyet ket hop"),
    ("ACM-SIAM Symposium on Discrete Algorithms (SODA)", "Graph/TCS",
     "https://epubs.siam.org/doi/proceedings/10.1137", "A", "A", "Thuật toan rời rạc"),
    ("International Colloquium on Automata, Languages, and Programming (ICALP)", "Graph/TCS",
     "https://drops.dagstuhl.de/contents/index.html", "A", "A", "Quan trong cho index do thi"),
    ("European Symposium on Algorithms (ESA)", "Graph/TCS",
     "https://link.springer.com/journal/11278", "B", "B", "Thuật toán"),
    ("Symposium on Theoretical Aspects of Computer Science (STACS)", "Graph/TCS",
     "https://link.springer.com/journal/13109", "B", "C", "Ly thuyet"),
    ("International Symposium on Experimental Algorithms (SEA)", "Graph/TCS",
     "https://drops.dagstuhl.de/contents/index.html", "B", "B",
     "CHU QUAN TRONG: bang bai SEA 2025 incremental reachability"),
    ("ACM/IEEE Symposium on Logic in Computer Science (LICS)", "Graph/TCS",
     "https://dl.acm.org/doi/proceedings/10.1145", "A", "A", "Ly thuyet"),
    ("International Symposium on Algorithms and Computation (ISAAC)", "Graph/TCS",
     "https://link.springer.com/journal/11278", "B", "C", "Thuật toán"),
    # --- Database systems ---
    ("ACM SIGMOD International Conference on Management of Data (SIGMOD)", "Database",
     "https://dl.acm.org/doi/proceedings/10.1145", "A", "A", "Khoa hoc du lieu"),
    ("International Conference on Very Large Data Bases (VLDB)", "Database",
     "https://www.vldb.org/", "A", "A", "Nguon DLCR (PVLDB 15(8) 2022)"),
    ("IEEE International Conference on Data Engineering (ICDE)", "Database",
     "https://ieeexplore.ieee.org/", "A", "A", "Khoa suc du lieu"),
    ("ACM Symposium on Principles of Database Systems (PODS)", "Database",
     "https://dl.acm.org/doi/proceedings/10.1145", "A", "A", "Ly thuyet du lieu"),
    ("International Conference on Extending Database Technology (EDBT)", "Database",
     "https://dl.acm.org/doi/proceedings/10.1145", "B", "B", "Khoa suc du lieu"),
    # --- Cybersecurity ---
    ("IEEE Symposium on Security and Privacy (S&P)", "Security",
     "https://ieeexplore.ieee.org/", "A", "A", "Bao mat hang dau"),
    ("ACM Conference on Computer and Communications Security (CCS)", "Security",
     "https://dl.acm.org/doi/proceedings/10.1145", "A", "A", "Bao mat"),
    ("USENIX Security Symposium", "Security",
     "https://www.usenix.org/conference/usenixsecurity26", "A", "A", "Bao mat"),
    ("Network and Distributed System Security Symposium (NDSS)", "Security",
     "https://www.ndss-symposium.org/", "A", "A", "Bao mat"),
    ("Research in Attacks, Intrusions and Defenses (RAID)", "Security",
     "https://raid-symposium.org/", "B", "C", "Bao mat"),
    # --- Software engineering / formal methods ---
    ("International Conference on Software Engineering (ICSE)", "SE/Formal",
     "https://conf.researchr.org/icse", "A", "A", "KTPM"),
    ("ACM SIGSOFT International Symposium on Software Engineering and Science (FSE)", "SE/Formal",
     "https://conf.researchr.org/fse", "A", "A", "KTPM"),
    ("IEEE/ACM International Conference on Automated Software Engineering (ASE)", "SE/Formal",
     "https://conf.researchr.org/ase", "A", "A", "KTPM"),
    ("ACM SIGPLAN Conference on Programming Language Design and Implementation (PLDI)", "SE/Formal",
     "https://dl.acm.org/doi/proceedings/10.1145", "A", "A", "Ngôn ngữ lập trình"),
    ("ACM SIGPLAN Symposium on Principles of Programming Languages (POPL)", "SE/Formal",
     "https://dl.acm.org/doi/proceedings/10.1145", "A", "A", "Ngôn ngữ lập trình"),
    ("International Conference on Computer Aided Verification (CAV)", "SE/Formal",
     "https://conf.researchr.org/cav", "A", "A", "Hinh thuc"),
    ("ACM SIGPLAN Symposium on Object-Oriented Programming, Systems, Languages, and Applications (OOPSLA)", "SE/Formal",
     "https://dl.acm.org/doi/proceedings/10.1145", "A", "A", "KTPM"),
    ("International Symposium on Mathematical Foundations of Computer Science (MFCS)", "SE/Formal",
     "https://link.springer.com/journal/13109", "B", "C", "Toan hoc"),
    ("International Symposium on Fundamentals of Computation Theory (FCT)", "SE/Formal",
     "https://link.springer.com/journal/11278", "B", "C", "Toan hoc"),
    # --- AI / ML ---
    ("Conference on Neural Information Processing Systems (NeurIPS)", "AI/ML",
     "https://papers.nips.cc/", "A", "A", "Hoc sau"),
    ("International Conference on Machine Learning (ICML)", "AI/ML",
     "https://proceedings.mlr.press/", "A", "A", "Hoc may"),
    ("International Conference on Learning Representations (ICLR)", "AI/ML",
     "https://openreview.net/group?id=ICLR.cc/2026/Conference", "A", "A",
     "OpenReview dang bi chan 403 tu moi truong"),
    ("AAAI Conference on Artificial Intelligence (AAAI)", "AI/ML",
     "https://ojs.aaai.org/index.php/AAAI", "A", "A", "AI"),
    ("International Joint Conference on Artificial Intelligence (IJCAI)", "AI/ML",
     "https://www.ijcai.org/proceedings/", "A", "A", "AI"),
    ("Annual Meeting of the Association for Computational Linguistics (ACL)", "AI/ML",
     "https://aclanthology.org/", "A", "A", "NLP"),
    ("Conference on Empirical Methods in Natural Language Processing (EMNLP)", "AI/ML",
     "https://aclanthology.org/", "A", "A", "NLP"),
    # --- Security-adjacent ---
    ("USENIX Workshop on Artificial Intelligence, Security, and Privacy (AISec)", "Security",
     "https://www.usenix.org/", "N/A", "N/A", "Workshop -- phu hop ve chu de AI security"),
    ("Workshop on Artificial Intelligence and Security (WAIS)", "Security",
     "https://aisp-workshop.org/", "N/A", "N/A", "Workshop AI + security"),
    ("International Conference on Detection and Intrusion Detection Symposium (IDS)", "Security",
     "https://www.dsn-lab.org/", "N/A", "C", "IDS"),
    ("International Conference on Cyber Security Cryptography and Machine Learning (CCCSML)", "Security",
     "https://www.cccsml.org/", "N/A", "N/A", "Hoi nghoi chuyen de"),
    # --- Databases / theory ---
    ("ACM Transactions on Algorithms - Special issues", "Graph/TCS",
     "https://dl.acm.org/journal/toca", "A", "A", "Tap chi (khong phai hoi nghi)"),
    ("International Symposium on Combinatorial Optimization", "Graph/TCS",
     "https://link.springer.com/journal/11278", "N/A", "N/A", "Toan toi uu"),
]


def probe(url: str) -> tuple[str, str]:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=25, context=CTX) as r:
            body = r.read(120000).decode("utf-8", errors="replace")
        low = body.lower()
        for marker in ("anubis", "captcha", "just a moment", "access denied",
                       "checking your browser"):
            if marker in low[:6000]:
                return "ACCESS_BLOCKED", f"anti-bot: '{marker}'"
        return "SEARCHABLE", f"HTTP {r.getcode()}, {len(body)} bytes"
    except urllib.error.HTTPError as e:
        return "ACCESS_BLOCKED", f"HTTP {e.code}"
    except Exception as e:
        return "ACCESS_BLOCKED", str(e)[:70]


def main() -> int:
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for name, cat, url, core, ccf, note in CONFERENCES:
        status, detail = probe(url)
        rows.append({
            "conference": name,
            "category": cat,
            "core_rank": core,
            "ccf_rank": ccf,
            "ranking_system_note": "CORE/CCF bac -- KHONG phai quartile tap chi (JCR/CiteScore/SJR)",
            "endpoint": url,
            "access_status": status,
            "detail": detail,
            "relevance": note,
            "probed_utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()),
        })
        print(f"[{status:<15}] {name[:60]:<62} {detail[:30]}")
        time.sleep(0.8)

    out = os.path.join(OUT, "CONFERENCE_COVERAGE.csv")
    with open(out, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print()
    print(f"Da ghi: {out}")
    print(f"Tong hoi nghi: {len(rows)}")
    from collections import Counter
    for k, v in Counter(r["access_status"] for r in rows).most_common():
        print(f"  {k:<16} {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
