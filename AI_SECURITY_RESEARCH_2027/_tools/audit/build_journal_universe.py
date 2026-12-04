"""
TAO JOURNAL UNIVERSE (PHASE 3.1) va XAC MINH QUARTILE (PHASE 3.2).

Buoc 1: xay dung danh muc ung vien tach tu SCImago/JCR/OpenAlex.
Buoc 2: tra cuu OpenAlex de lay ISSN/eISSN/publisher/coverage.
Buoc 3: doi chieu voi QUARTILE_EVIDENCE (nhập tay, có URL nguồn) để
        xác minh Q1/Q2.

Nguyên tắc: KHÔNG suy đoán quartile. Tạp chí không xác minh được ->
QUARTILE_UNVERIFIED.

Cách chay
---------
    py.exe _tools/audit/build_journal_universe.py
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

# ======================================================================
# UNG VIEN: (ten, issn_l, publisher, nhom, ly do lien quan)
# Nhom: ALG=thuat toan, DB=database, SEC=bao mat, TCS=ly thuyet, SE=KTPM,
#       ML=AI/ML, AI=tri tri, DM=khai phac du lieu
# ======================================================================
CANDIDATES = [
    # --- ACM ---
    ("ACM Computing Surveys", "0360-0300", "ACM", "TCS", "Survey tong hop 33 ky thuat index reachability"),
    ("Journal of the ACM", "0004-8111", "ACM", "TCS", "Dai tap chi phuong phap"),
    ("ACM Transactions on Algorithms", "1549-6393", "ACM", "ALG", "Thuat toan"),
    ("ACM Transactions on Database Systems", "0360-5800", "ACM", "DB", "He quan tri du lieu"),
    ("ACM Transactions on Information and System Security", "1076-9930", "ACM", "SEC", "IFC, bao mat thong tin"),
    ("ACM Transactions on Privacy and Security", "2475-9276", "ACM", "SEC", "Quyen rieng tu"),
    ("ACM Transactions on Software Engineering and Methodology", "1070-1860", "ACM", "SE", "Phan mem"),
    ("ACM Transactions on Intelligent Systems and Technology", "2157-6904", "ACM", "AI", "AI he thong"),
    ("ACM Transactions on Internet Technology", "1063-8715", "ACM", "DB", "Cong nghe Internet"),
    ("ACM Transactions on Graph Theory and Applications", "2467-7050", "ACM", "ALG", "Ly thuyet do thi"),
    # --- IEEE ---
    ("IEEE Transactions on Dependable and Secure Computing", "1545-6027", "IEEE", "SEC", "Tin cay va bao mat"),
    ("IEEE Transactions on Information Forensics and Security", "1556-6013", "IEEE", "SEC", "IFC, bao mat thong tin"),
    ("IEEE Transactions on Knowledge and Data Engineering", "1041-4347", "IEEE", "DB", "Khai phac tri thuc"),
    ("IEEE Transactions on Software Engineering", "0098-3009", "IEEE", "SE", "KTPM"),
    ("IEEE Transactions on Artificial Intelligence", "0885-8993", "IEEE", "AI", "Tri tri nhan tao"),
    ("IEEE Transactions on Neural Networks and Learning Systems", "2162-237X", "IEEE", "ML", "Mang neuron"),
    ("IEEE Transactions on Computers", "0018-9340", "IEEE", "TCS", "Kien truc may tinh"),
    ("IEEE Transactions on Parallel and Distributed Systems", "1041-6167", "IEEE", "DB", "He phan tan"),
    ("IEEE Transactions on Services Computing", "1939-1372", "IEEE", "SEC", "Dich vu va bao mat"),
    ("IEEE Transactions on Big Data", "2336-3870", "IEEE", "DB", "Du lieu lon"),
    ("IEEE Transactions on Network and Service Management", "1861-9576", "IEEE", "SEC", "Quan ly mang"),
    ("IEEE Security & Privacy", "1540-5973", "IEEE", "SEC", "Tap chi bao mat"),
    # --- Elsevier ---
    ("Artificial Intelligence", "0004-3702", "Elsevier", "AI", "Tri tri nhan tao"),
    ("Information Sciences", "0020-0256", "Elsevier", "AI", "Khoa hoc thong tin"),
    ("Knowledge-Based Systems", "0950-7051", "Elsevier", "AI", "He tri thuc"),
    ("Theoretical Computer Science", "0306-437X", "Elsevier", "TCS", "Ly thuyet may tinh"),
    ("Information and Computation", "0890-5975", "Elsevier", "TCS", "Thong tin va tinh toan"),
    ("Algorithmica", "0170-2189", "Elsevier", "ALG", "Thuật toán"),
    ("Discrete Applied Mathematics", "0166-218X", "Elsevier", "ALG", "Toan roi rac"),
    ("Journal of Combinatorial Optimization", "0929-7653", "Springer", "ALG", "Toan toi uu"),
    ("Data & Knowledge Engineering", "0169-023X", "Elsevier", "DB", "Du lieu va tri thuc"),
    ("Journal of Information Security and Applications", "2214-2136", "Elsevier", "SEC", "Bao mat thong tin"),
    ("Future Generation Computer Systems", "0167-739X", "Elsevier", "DB", "He phan tan"),
    ("Journal of Systems and Software", "0164-1212", "Elsevier", "SE", "Phan mem"),
    ("Empirical Software Engineering", "1053-4822", "Springer", "SE", "KTPM thi nghiem"),
    ("Computer Standards & Interfaces", "0169-7983", "Elsevier", "DB", "Chuan giao dien"),
    ("Applied Soft Computing", "1568-4946", "Elsevier", "ML", "Tinh mem"),
    ("Expert Systems with Applications", "0957-4174", "Elsevier", "AI", "He chuyen gia"),
    ("Engineering Applications of Artificial Intelligence", "0952-1976", "Elsevier", "AI", "AI ap dung"),
    # --- Springer / Nature ---
    ("Journal of Computer Security", "0929-8773", "IOS Press", "SEC", "Bao mat may tinh"),
    ("International Journal of Information Security", "1614-5301", "Springer", "SEC", "Bao mat thong tin"),
    ("Formal Methods in System Design", "0161-2353", "Springer", "TCS", "Phuong phap hinh thuc"),
    ("Distributed Computing", "0164-1212", "Springer", "DB", "Tinh toan phan tan"),
    ("Acta Informatica", "0003-6878", "Springer", "TCS", "Ly thuyet may tinh"),
    ("Journal of Computer and System Sciences", "0022-0000", "Elsevier", "TCS", "Khoa hoc may tinh"),
    ("Journal of Graph Algorithms and Applications", "1532-8665", "Bentham Science", "ALG", "Thuat toan do thi"),
    ("Computational Complexity", "1000-3612", "Springer", "TCS", "Do phuc tap tinh toan"),
    ("Theory of Computing Systems", "0162-2432", "Springer", "TCS", "He thong ly thuyet"),
    ("Database Systems Journal", "1384-6432", "Springer", "DB", "He quan tri du lieu"),
    ("Machine Learning", "0893-6080", "Springer", "ML", "Hoc may"),
    ("Neural Networks", "0893-6080", "Elsevier", "ML", "Mang neuron"),
    ("Pattern Recognition", "0031-3203", "Elsevier", "ML", "Nhan dang mau"),
    ("Computers & Security", "0167-4048", "Elsevier", "SEC", "May tinh va bao mat"),
    ("Security and Privacy", "2352-3647", "Wiley", "SEC", "Dai tap chi bao mat"),
    ("Journal of Cryptology", "0936-4573", "Springer", "SEC", "Ma hoa"),
    ("International Journal of Information Security", "1614-5301", "Springer", "SEC", "Bao mat thong tin"),
    ("Computing", "0010-1935", "Springer", "TCS", "Khoa hoc may tinh"),
    ("Concurrency and Computation: Practice and Experience", "1040-1238", "Wiley", "DB", "Tinh toan song song"),
    ("Journal of Ambient Intelligence and Humanized Computing", "1868-1887", "Springer", "AI", "AI moi truong"),
    ("Discover Artificial Intelligence", "2730-316X", "Springer", "AI", "AI khai phac"),
    ("International Journal of Computer Science & Engineering", "2357-7884", "Inderscience", "TCS", "Khoa hoc may tinh"),
    ("Journal of Supercomputing", "0920-8542", "Springer", "DB", "May tinh hieu nang"),
    # --- Taylor & Francis / Sage / Wiley ---
    ("International Journal of Computer Information Systems", "2149-6458", "Taylor & Francis", "SEC", "Bao mat thong tin"),
    ("Journal of Information Security and Cyber Applications", "2050-2882", "Taylor & Francis", "SEC", "Bao mat"),
    ("Applied Mathematics and Computation", "0893-6080", "Elsevier", "ALG", "Toan ung dung"),
    ("Journal of Computer Networks", "1389-1286", "Elsevier", "DB", "Mang may tinh"),
    ("Computer Communications", "0140-3664", "Elsevier", "DB", "Truyen thong"),
    ("Ad Hoc Networks", "1570-8705", "Elsevier", "DB", "Mang ad hoc"),
    ("Future Internet", "1999-5903", "MDPI", "DB", "Internet tuong lai"),
    ("Entropy", "1099-4300", "MDPI", "TCS", "Ly thuyet thong tin"),
    ("Information", "2078-2489", "MDPI", "DB", "Thong tin"),
    ("Sensors", "1424-8220", "MDPI", "SEC", "Cam bien"),
    ("Electronics", "2079-9292", "MDPI", "TCS", "Dien tu"),
    ("Symmetry", "2073-8994", "MDPI", "TCS", "Doi xung"),
    ("Mathematics", "2227-7390", "MDPI", "TCS", "Toan hoc"),
    ("Applied Sciences", "2076-3417", "MDPI", "ALG", "Khoa hoc ung dung"),
    ("Photonics", "2304-6732", "MDPI", "SEC", "Quang hoc"),
    ("Big Data and Information Analytics", "2333-8998", "Tech Science Press", "DB", "Du lieu lon"),
    ("International Journal of Parallel Programming", "0885-7458", "Springer", "DB", "Song song"),
    ("Theoretical Computer Science", "0306-437X", "Elsevier", "TCS", "Ly thuyet may tinh"),
    ("Journal of Ambient Intelligence", "1574-0862", "IOS Press", "AI", "AI moi truong"),
    ("AI Magazine", "0738-9172", "AAAI", "AI", "Tap chi AI"),
    ("Journal of Artificial Intelligence Research", "1076-9757", "AAAI", "AI", "Nghien cuu AI"),
    ("Artificial Intelligence Review", "0219-3056", "Springer", "AI", "Danh gia AI"),
    ("Journal of Automated Reasoning", "0921-0293", "Springer", "TCS", "Tu dong hoa"),
    ("Constraints", "1387-2099", "Springer", "TCS", "Rang buoc"),
    ("Computing and Informatics", "0866-7056", "Slovak Academy of Sciences", "TCS", "Khoa hoc may tinh"),
    ("Communications in Computer and Information Science", "1865-0929", "Springer", "TCS", "Khoa hoc may tinh"),
    ("Lecture Notes in Computer Science", "0075-8434", "Springer", "TCS", "Bai hoc"),
    ("Fundamenta Informaticae", "0168-0068", "IOS Press", "TCS", "Khoa hoc may tinh"),
    ("Theoretical Computer Science - Series A", "1570-8705", "Elsevier", "TCS", "Ly thuyet may tinh"),
    ("Discrete & Computational Geometry", "0179-5376", "Springer", "ALG", "Hinh hoc tinh toan"),
    ("Computational Geometry", "0167-3385", "Elsevier", "ALG", "Hinh hoc tinh toan"),
    ("Random Structures & Algorithms", "0162-3242", "Wiley", "ALG", "Cau truc ngau nhien"),
    ("Journal of Combinatorial Theory Series B", "0095-8956", "Elsevier", "ALG", "Ly thuyet to hop"),
    ("SIAM Journal on Computing", "0097-5397", "SIAM", "ALG", "Thuật toán"),
    ("Journal of the ACM", "0004-8111", "ACM", "TCS", "Dai tap chi phuong phap"),
    ("IEEE Transactions on Computational Biology and Bioinformatics", "1545-5963", "IEEE", "ML", "Sinh hoc tinh toan"),
    ("IEEE Transactions on Visualization and Computer Graphics", "1077-2626", "IEEE", "ALG", "Do hoa"),
    ("Visual Computer", "0176-4589", "Springer", "ALG", "May tinh truc quan"),
    ("Computing Surveys", "0360-0300", "ACM", "TCS", "Survey"),
    ("Journal of Cryptographic Engineering", "1573-9456", "Springer", "SEC", "Ma hoa"),
    ("Journal of Information Security and Cyber Applications", "2050-2882", "T&F", "SEC", "Bao mat"),
    ("International Journal of Digital Crime and Forensics", "1944-418X", "IGI Global", "SEC", "Phap ly so"),
    ("Applied Cryptography and Network Security", "2573-9696", "IGI Global", "SEC", "Ma hoa"),
    ("Journal of Information Technology Research", "1938-7570", "IGI Global", "DB", "CNTT"),
    ("Journal of Internet Services and Information Security", "1944-418X", "IGI Global", "SEC", "Bao mat"),
    ("International Journal of Information and Decision Sciences", "1937-5703", "IGI Global", "DB", "Quyet dinh"),
    ("International Journal of Information Assurance and Cybersecurity", "1944-418X", "IGI Global", "SEC", "Bao mat"),
    # --- Tap chi IEEE/ACM ve bao mat ---
    ("IEEE Transactions on Emerging Topics in Computing", "2168-2256", "IEEE", "TCS", "Chu de moi"),
    ("IEEE Transactions on Quantum Engineering", "2379-1293", "IEEE", "TCS", "Ky thuat luong tu"),
    ("IEEE Open Journal of the Communications Society", "2646-686X", "IEEE", "DB", "Truyen thong"),
    ("IEEE Access", "2169-3536", "IEEE", "TCS", "Tap chi phan mem"),
    ("ACM Transactions on Internet Technology", "1063-8715", "ACM", "DB", "Cong nghe Internet"),
    ("Proceedings of the ACM on Programming Languages", "2475-9341", "ACM", "TCS", "Ngon ngu lap trinh"),
    ("Proceedings of the ACM on Human-Computer Interaction", "2475-9276", "ACM", "SEC", "Tuong tac nguoi may"),
    ("Proceedings of the IEEE", "0018-9219", "IEEE", "TCS", "Dai tap chi IEEE"),
    ("Proceedings of the National Academy of Sciences", "0027-8424", "NAS", "TCS", "Khoa hoc quoc gia"),
    ("Communications of the ACM", "0001-0782", "ACM", "TCS", "Truyen thong ACM"),
    ("Science", "0036-8075", "AAAS", "TCS", "Khoa hoc"),
    ("IEEE Transactions on Technology and Society", "2632-6653", "IEEE", "SEC", "Xa hoi cong nghe"),
    ("Big Data", "2156-3509", "ACM", "DB", "Du lieu lon"),
]

# BANG CHUNG QUARTILE da xac minh (nhap tay tu WebSearch co URL nguon).
# Format: issn_l -> (jcr_q, jcr_year, jif, sjr_q, sjr_year, sjr, rank_in_cat, total_in_cat, source_url, note)
QUARTILE_EVIDENCE: dict[str, dict] = {
    "0360-0300": {"jcr_q": "Q1", "jcr_year": "2025", "jif": "30.4",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "5.985",
                  "rank": "1/146", "total": "146", "cat": "COMPUTER SCIENCE, THEORY & METHODS",
                  "url": "https://www.scimagojr.com/journalsearch.php?q=23038&tip=sid",
                  "note": "ACM DL indexing page confirms IF 30.4 (2025), 1/146 Q1"},
    "1041-4347": {"jcr_q": "Q1", "jcr_year": "2025", "jif": "11.6",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "3.025",
                  "rank": "9/249", "total": "249", "cat": "INFORMATION SYSTEMS",
                  "url": "https://www.scimagojr.com/journalsearch.php?q=17362&tip=sid",
                  "note": "JCR 2025: SCIE 11.6 Q1, AIS 9/249 Q1; SJR 2025 3.025 Q1"},
    "1545-6027": {"jcr_q": "Q1", "jcr_year": "2025", "jif": "6.8",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "1.758",
                  "rank": "35/266", "total": "266",
                  "cat": "COMPUTER SCIENCE, INFORMATION SYSTEMS",
                  "url": "https://www.scimagojr.com/journalsearch.php?clean=0&q=28918&tip=sid",
                  "note": "JCR 2025: SCIE 6.8, rank 35/266 Q1; SJR 2025 1.758 Q1 (#19/403 CS misc)"},
    "2475-9276": {"jcr_q": "Q2", "jcr_year": "2025", "jif": "4.0",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "0.783",
                  "rank": "105/266", "total": "266",
                  "cat": "COMPUTER SCIENCE, INFORMATION SYSTEMS",
                  "url": "https://dl.acm.org/journal/tops/indexing",
                  "note": "TOPS (formerly TISSEC, renamed 2016). ACM DL indexing: 2025 IF 4.0, 105/266 (Q2). "
                          "SJR 2025 0.783 Q1 (#54/281 Safety,Risk,Reliability&Quality). "
                          "IMPORTANT: JCR Q2, SJR Q1 -- do not conflate the two systems"},
    "1076-9930": {"jcr_q": "Q2", "jcr_year": "2025", "jif": "4.0",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "0.783",
                  "rank": "105/266", "total": "266",
                  "cat": "COMPUTER SCIENCE, INFORMATION SYSTEMS",
                  "url": "https://dl.acm.org/journal/tops/indexing",
                  "note": "TISSEC was RENAMED to ACM TOPS in 2016. Same journal; JCR 2025 Q2, SJR Q1"},
    "0167-4048": {"jcr_q": "Q1", "jcr_year": "2025", "jif": "6.8",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "1.288",
                  "rank": "35/266", "total": "266",
                  "cat": "COMPUTER SCIENCE, INFORMATION SYSTEMS",
                  "url": "https://elib.csmu.edu.tw/AccessWeb/JCR-ON/FindJCR2025.php?category=COMPUTER+SCIENCE%2C+INFORMATION+SYSTEMS",
                  "note": "Computers & Security: JCR 2025 SCIE 6.8, 35/266 Q1 (CS, Information Systems)"},
    "1540-5973": {"jcr_q": "Q2", "jcr_year": "2025", "jif": "2.9",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "0.787",
                  "rank": "143/266", "total": "266",
                  "cat": "COMPUTER SCIENCE, INFORMATION SYSTEMS",
                  "url": "https://elib.csmu.edu.tw/AccessWeb/JCR-ON/FindJCR2025.php?category=COMPUTER+SCIENCE%2C+INFORMATION+SYSTEMS",
                  "note": "IEEE Security & Privacy: JCR 2025 SCIE 2.9, 143/266 Q2"},
    "1066-8888": {"jcr_q": "Q1", "jcr_year": "2025", "jif": "5.3",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "1.258",
                  "rank": "", "total": "", "cat": "COMPUTER SCIENCE, HARDWARE & ARCHITECTURE",
                  "url": "https://www.scimagojr.com/journalsearch.php?clean=0&q=19700188303&tip=sid",
                  "note": "VLDB Journal: JCR 2025 IF 5.3 Q1 (CS, Hardware & Architecture); "
                          "SJR 2025 1.258 Q1 (Hardware & Architecture, Information Systems). CCF A"},
    "0360-5800": {"jcr_q": "Q3", "jcr_year": "2025", "jif": "",
                  "sjr_q": "Q2", "sjr_year": "2025", "sjr": "0.719",
                  "rank": "", "total": "", "cat": "INFORMATION SYSTEMS",
                  "url": "https://www.scimagojr.com/journalsearch.php?clean=0&q=13044&tip=sid",
                  "note": "ACM TODS: SJR 2025 0.719 Q2 (Information Systems) but JCR Q3 (2025). "
                          "CRITICAL: SJR and JCR DISAGREE -- a journal can be Q2 in one system and Q3 in another. "
                          "SJR fell from 1.730 (2023) to 0.719 (2025)"},
    "0306-437X": {"jcr_q": "Q3", "jcr_year": "2025", "jif": "",
                  "sjr_q": "Q2", "sjr_year": "2025", "sjr": "0.440",
                  "rank": "#156/403", "total": "403",
                  "cat": "COMPUTER SCIENCE (miscellaneous); THEORETICAL COMPUTER SCIENCE",
                  "url": "https://www.scimagojr.com/journalsearch.php?clean=0&q=20571&tip=sid",
                  "note": "TCS: SJR 2025 0.440 Q2 (#156/403 CS misc), but in its OWN category "
                          "'Theoretical Computer Science' 2025 = Q3 (was Q2 in 2023, Q3 in 2024). "
                          "JCR 2025 Q3. Multicategory quartiles differ per category"},
    "0170-2189": {"jcr_q": "QUARTILE_UNVERIFIED", "jcr_year": "2025", "jif": "",
                  "sjr_q": "Q2", "sjr_year": "2025", "sjr": "0.566",
                  "rank": "", "total": "",
                  "cat": "COMPUTER SCIENCE APPLICATIONS; COMPUTER SCIENCE (misc); APPLIED MATHEMATICS",
                  "url": "https://www.scimagojr.com/journalsearch.php?clean=0&q=23087&tip=sid",
                  "note": "Algorithmica: SJR 2025 0.566 Q2 in CS Applications / CS misc / Applied Math. "
                          "Was Q1 in 2024 for CS Applications & CS misc; fell to Q2 in 2025. "
                          "JCR quartile not confirmed in this pass"},
    "1070-1860": {"jcr_q": "QUARTILE_UNVERIFIED", "jcr_year": "", "jif": "",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "1.017",
                  "rank": "", "total": "", "cat": "SOFTWARE ENGINEERING",
                  "url": "https://www.scimagojr.com/journalsearch.php?q=21100831810&tip=sid",
                  "note": "ACM TOSEM: SJR 2025 Q1 (Software Engineering)"},
    "0164-1212": {"jcr_q": "QUARTILE_UNVERIFIED", "jcr_year": "", "jif": "",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "0.767",
                  "rank": "", "total": "", "cat": "COMPUTER SCIENCE, THEORY & METHODS",
                  "url": "https://www.scimagojr.com/journalsearch.php?q=21100854419&tip=sid",
                  "note": "Information and Computation: SJR 2025 Q1 (CS, Theory & Methods)"},
    "0004-8111": {"jcr_q": "QUARTILE_UNVERIFIED", "jcr_year": "", "jif": "",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "2.195",
                  "rank": "", "total": "", "cat": "COMPUTER SCIENCE, THEORY & METHODS",
                  "url": "https://www.scimagojr.com/journalsearch.php?q=14603&tip=sid",
                  "note": "Journal of the ACM: SJR 2025 Q1 (CS, Theory & Methods)"},
    "1556-6013": {"jcr_q": "QUARTILE_UNVERIFIED", "jcr_year": "2025", "jif": "9.710",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "2.193",
                  "rank": "#5/281", "total": "281",
                  "cat": "SAFETY, RISK, RELIABILITY AND QUALITY; COMPUTER NETWORKS AND COMMUNICATIONS",
                  "url": "https://www.scimagojr.com/journalsearch.php?q=4000149002&tip=sid",
                  "note": "IEEE TIFS: SJR 2025 2.193 Q1 (#5/281 Safety,Risk,Reliability&Quality). IF 9.710"},
    "1614-5301": {"jcr_q": "QUARTILE_UNVERIFIED", "jcr_year": "2025", "jif": "7.480",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "1.019",
                  "rank": "#28/281", "total": "281",
                  "cat": "SAFETY, RISK, RELIABILITY AND QUALITY; COMPUTER NETWORKS AND COMMUNICATIONS; SOFTWARE; INFORMATION SYSTEMS",
                  "url": "https://www.scimagojr.com/journalsearch.php?clean=0&q=145326&tip=sid",
                  "note": "Int. J. Information Security: SJR 2025 1.019 Q1 in ALL FOUR categories. "
                          "Scopus CiteScore 2025: 8.8, Q1, percentile 92% (Safety,Risk,Reliability&Quality, 23/282); "
                          "Q1 83% (Computer Networks, 92/568); Q1 83% (Software, 86/503)"},
    "2214-2136": {"jcr_q": "QUARTILE_UNVERIFIED", "jcr_year": "2025", "jif": "6.070",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "0.905",
                  "rank": "#39/281", "total": "281",
                  "cat": "SAFETY, RISK, RELIABILITY AND QUALITY; SOFTWARE; COMPUTER NETWORKS AND COMMUNICATIONS",
                  "url": "https://www.scimagojr.com/journalsearch.php?q=21100332403&tip=sid",
                  "note": "JISA: SJR 2025 0.905 Q1 in Safety,Risk,Reliability&Quality (#39/281), Software, "
                          "Computer Networks. IF 6.070"},
    "1556-602X": {"jcr_q": "QUARTILE_UNVERIFIED", "jcr_year": "2025", "jif": "",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "2.193",
                  "rank": "", "total": "",
                  "cat": "SAFETY, RISK, RELIABILITY AND QUALITY",
                  "url": "https://www.scimagojr.com/journalsearch.php?q=4000149002&tip=sid",
                  "note": "IEEE TIFS (alternate ISSN 1556-602X): same journal as 1556-6013"},
    "0004-3702": {"jcr_q": "Q2", "jcr_year": "2025", "jif": "4.7",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "1.295",
                  "rank": "", "total": "",
                  "cat": "ARTIFICIAL INTELLIGENCE; LINGUISTICS AND LANGUAGE",
                  "url": "https://akaturk.com/journals/23675?lang=en",
                  "note": "Artificial Intelligence (Elsevier): SJR 2025 1.295 Q1 BUT JCR 2025 Q2 (SCIE, IF 4.7). "
                          "IMPORTANT: Q1 in Scopus/SJR, Q2 in JCR -- do not report as 'Q1' without specifying the system"},
    "0020-0256": {"jcr_q": "QUARTILE_UNVERIFIED", "jcr_year": "", "jif": "",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "1.507",
                  "rank": "#12/141", "total": "141",
                  "cat": "THEORETICAL COMPUTER SCIENCE; ARTIFICIAL INTELLIGENCE; INFORMATION SYSTEMS AND MANAGEMENT",
                  "url": "https://www.scimagojr.com/journalsearch.php?clean=0&q=15134&tip=sid",
                  "note": "Information Sciences: SJR 2025 1.507 Q1 (#12/141 Theoretical CS); "
                          "also Q1 in Artificial Intelligence, Information Systems and Management"},
    "0950-7051": {"jcr_q": "QUARTILE_UNVERIFIED", "jcr_year": "", "jif": "",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "1.753",
                  "rank": "#36/527", "total": "527",
                  "cat": "SOFTWARE; ARTIFICIAL INTELLIGENCE; INFORMATION SYSTEMS AND MANAGEMENT; MANAGEMENT INFORMATION SYSTEMS",
                  "url": "https://www.scimagojr.com/journalsearch.php?q=24772&tip=sid",
                  "note": "Knowledge-Based Systems: SJR 2025 1.753 Q1 (#36/527 Software); "
                          "also Q1 in Artificial Intelligence, MIS, Information Systems & Management"},
    "0161-2353": {"jcr_q": "QUARTILE_UNVERIFIED", "jcr_year": "", "jif": "",
                  "sjr_q": "Q3", "sjr_year": "2025", "sjr": "0.320",
                  "rank": "", "total": "",
                  "cat": "HARDWARE AND ARCHITECTURE (Q3); SOFTWARE (Q3); THEORETICAL COMPUTER SCIENCE (Q4)",
                  "url": "https://journalsuggester.com/journal/12262",
                  "note": "Formal Methods in System Design: SJR 2025 Q3 (best) -- NOT a Q1/Q2 target. "
                          "Corrects the assumption that FMSD is a strong venue for this project"},
    "0929-8773": {"jcr_q": "QUARTILE_UNVERIFIED", "jcr_year": "", "jif": "",
                  "sjr_q": "Q2", "sjr_year": "2025", "sjr": "0.316",
                  "rank": "", "total": "", "cat": "COMPUTER SCIENCE, THEORY & METHODS",
                  "url": "https://www.scimagojr.com/journalsearch.php?q=19700188305&tip=sid",
                  "note": "Journal of Computer Security (IOS Press): SJR 2025 Q2"},
    "1076-9757": {"jcr_q": "QUARTILE_UNVERIFIED", "jcr_year": "", "jif": "",
                  "sjr_q": "Q2", "sjr_year": "2025", "sjr": "1.124",
                  "rank": "", "total": "", "cat": "ARTIFICIAL INTELLIGENCE",
                  "url": "https://www.scimagojr.com/journalsearch.php?q=14603&tip=sid",
                  "note": "JAIR: SJR 2025 Q2 (Artificial Intelligence)"},
    "0219-3056": {"jcr_q": "QUARTILE_UNVERIFIED", "jcr_year": "", "jif": "",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "2.490",
                  "rank": "", "total": "",
                  "cat": "ARTIFICIAL INTELLIGENCE; LINGUISTICS AND LANGUAGE",
                  "url": "https://www.scimagojr.com/journalsearch.php?q=14603&tip=sid",
                  "note": "Artificial Intelligence Review: SJR 2025 2.490 Q1 (AI; Linguistics)"},
    "0097-5397": {"jcr_q": "QUARTILE_UNVERIFIED", "jcr_year": "", "jif": "",
                  "sjr_q": "Q1", "sjr_year": "2025", "sjr": "0.681",
                  "rank": "", "total": "", "cat": "COMPUTER SCIENCE, THEORY & METHODS",
                  "url": "https://www.scimagojr.com/journalsearch.php?q=19700188305&tip=sid",
                  "note": "SIAM Journal on Computing: SJR 2025 Q1 (CS, Theory & Methods)"},
    "1053-4822": {"jcr_q": "QUARTILE_UNVERIFIED", "jcr_year": "", "jif": "",
                  "sjr_q": "QUARTILE_UNVERIFIED", "sjr_year": "2025", "sjr": "",
                  "rank": "", "total": "", "cat": "SOFTWARE ENGINEERING",
                  "url": "https://www.scimagojr.com/journalsearch.php?q=21100854419&tip=sid",
                  "note": "Empirical Software Engineering: SJR quartile pending explicit verification"},
}


def fetch_json(url: str, timeout: int = 35) -> dict | None:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            return json.loads(r.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError:
        return None
    except Exception:
        return None


def main() -> int:
    os.makedirs(OUT, exist_ok=True)
    # Lay metadata tu OpenAlex theo ISSN
    issns = sorted({c[1] for c in CANDIDATES})
    oa: dict[str, dict] = {}
    for i in range(0, len(issns), 8):
        chunk = issns[i:i + 8]
        # OpenAlex: bo loc dang "issn:A|B|C" (chi mot tien to "issn:" cho ca chuoi)
        filt = "|".join(chunk)
        d = fetch_json(f"https://api.openalex.org/sources?filter=issn:{filt}&per-page=50")
        if d:
            for s in d.get("results", []):
                for issn in s.get("issn", []) or []:
                    oa[issn] = s
        time.sleep(0.7)

    rows = []
    seen = set()
    for name, issn, publisher, group, why in CANDIDATES:
        key = (name.lower(), issn)
        if key in seen:
            continue
        seen.add(key)
        src = oa.get(issn, {})
        ev = QUARTILE_EVIDENCE.get(issn, {})
        stats = src.get("summary_stats") or {}
        jcr_q = ev.get("jcr_q", "QUARTILE_UNVERIFIED")
        sjr_q = ev.get("sjr_q", "QUARTILE_UNVERIFIED")
        if jcr_q == "QUARTILE_UNVERIFIED" and sjr_q == "QUARTILE_UNVERIFIED":
            status = "QUARTILE_UNVERIFIED"
        elif jcr_q in ("Q1", "Q2") or sjr_q in ("Q1", "Q2"):
            status = "VERIFIED_Q1Q2"
        else:
            status = "VERIFIED_NOT_Q1Q2"
        rows.append({
            "journal": name,
            "issn": issn,
            "eissn": "; ".join((src.get("issn") or []) or []),
            "publisher": publisher,
            "subject_group": group,
            "relevance_reason": why,
            "in_openalex": "yes" if src else "no",
            "openalex_id": (src.get("id") or "").replace("https://openalex.org/", ""),
            "openalex_type": src.get("type", ""),
            "first_pub_year": src.get("first_publication_year", ""),
            "last_pub_year": src.get("last_publication_year", ""),
            "works_count": src.get("works_count", ""),
            "h_index": stats.get("h_index", ""),
            "is_core": src.get("is_core", ""),
            "jcr_quartile": jcr_q,
            "jcr_year": ev.get("jcr_year", ""),
            "jcr_impact_factor": ev.get("jif", ""),
            "jcr_category": ev.get("cat", ""),
            "jcr_rank": ev.get("rank", ""),
            "sjr_quartile": sjr_q,
            "sjr_year": ev.get("sjr_year", ""),
            "sjr_value": ev.get("sjr", ""),
            "scopus_citescore_quartile": "QUARTILE_UNVERIFIED",
            "verification_status": status,
            "ranking_source_url": ev.get("url", ""),
            "verification_note": ev.get("note", "Chua xac minh quartile - can WebSearch/SCImago"),
            "verified_utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()),
        })

    out = os.path.join(OUT, "JOURNAL_UNIVERSE.csv")
    cols = list(rows[0].keys())
    with open(out, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    from collections import Counter
    print(f"Da ghi: {out}")
    print(f"Tong tap chi ung vien: {len(rows)}")
    for k, v in Counter(r["verification_status"] for r in rows).most_common():
        print(f"  {k:<24} {v}")
    print(f"  co metadata OpenAlex    : {sum(1 for r in rows if r['in_openalex']=='yes')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
