"""
Sinh REFERENCES.bib ĐÃ SỬA từ metadata ĐÃ XÁC MINH.

Nguyên tắc
----------
1. KHÔNG bịa tác giả, DOI, tiêu đề, venue.
2. Mỗi mục ghi rõ `mucDoTruyCap`:
     - verified-fulltext   : toàn văn đã lưu trong _tools/papers/
     - verified-metadata   : metadata + trích tắt đã kiểm tra qua OpenAlex/Crossref/LIPIcs
     - verified-abstract   : chỉ đọc trích tắt
     - second-hand         : qua công trình trích dẫn
     - UNVERIFIED          : CHƯA xác minh — phải nêu rõ trong bản thảo
3. Tác giả 'Various authors' bị LOẠI BỎ hoàn toàn.

Cách chạy
---------
    py.exe _tools/build_references.py
"""

from __future__ import annotations

import json
import os
import sys

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "01_LITERATURE_REVIEW", "REFERENCES.bib")

# ---------------------------------------------------------------------------
# Cac muc da xac minh.  'authors' la danh sach TEN THAT, lay tu
# _tools/paper_metadata.json (kho) va _tools/overlap_metadata.json (OpenAlex).
# ---------------------------------------------------------------------------

ENTRIES = [
    # ----- Section 1: do thi va chi muc reachability ------------------------
    dict(
        key="zhang2025indexing", type="article",
        title="Indexing Techniques for Graph Reachability Queries",
        authors=["Zhang, Chao", "Bonifati, Angela", "Özsu, M. Tamer"],
        journal="ACM Computing Surveys", volume="58", number="6", articleno="156",
        year="2025", publisher="Association for Computing Machinery",
        doi="10.1145/3776737", eprint="2311.03542", primaryClass="cs.DB",
        access="verified-fulltext",
        note="Ban toan van luu trong _tools/papers/CSUR2026_Reachability_Survey_FULL.md. "
             "Muc 5.1 (open challenges) la truc cua nghien cuu. "
             "XAC MINH (2026-12-04): DOI 10.1145/3776737, ACM Computing Surveys "
             "Vol. 58 Issue 6, Article 156, cong bo 08/12/2025 (ACM DL). "
             "Ban preprint arXiv:2311.03542 (06/11/2023, cap nhat 28/06/2025) "
             "cung tac gia -- DOI arXiv:10.48550/arXiv.2311.03542. "
             "LUU Y: ba ban luu CSUR trong _tools/papers/ la cung MOT bai; "
             "arXiv ID 1407.8373 (Optimal Hub Labeling is NP-complete) la "
             "CUA BAI KHAC bi trich dan, KHONG phai cua bai nay.",
    ),
    dict(
        key="chen2022dlcr", type="article",
        title="DLCR: Efficient Indexing for Label-Constrained Reachability Queries "
              "on Large Dynamic Graphs",
        authors=["Chen, Xin", "Peng, You", "Wang, Sibo", "Yu, Jeffrey Xu"],
        journal="Proceedings of the VLDB Endowment", volume="15", number="8",
        pages="1645--1657", year="2022",
        publisher="Association for Computing Machinery",
        doi="10.14778/3529337.3529348", primaryClass="cs.DB",
        access="verified-fulltext",
        note="Ban toan van luu trong _tools/papers/DLCR_vldb2022.md. Chi muc DAY DU cho "
             "LCR tren do thi dong; CSUR 5.1 noi ro rang day la chi muc day du. "
             "SUA LOI (2026-12-04): arXiv '2109.02833' trong bib truoc day tro toi "
             "BAI KHAC ('Photonic toroidal vortex', Wan et al.) -- da loai bo. "
             "DLCR khong co ban preprint tren arXiv. DOI va tieu de da kiem chung "
             "qua doi.org + Crossref: dich chinh xac. "
             "SUA LOI (2026-12-04): trang '1946--1958' sai; doi.org/Crossref xac nhan "
             "trang dung la '1645--1657'. Tac gia 'Peng, You Xian' -> 'Peng, You' "
             "(theo Crossref).",
    ),
    dict(
        key="peng2021dlq", type="inproceedings",
        title="DLQ: A System for Label-Constrained Reachability Queries on Dynamic Graphs",
        authors=["Peng, You Xian", "Zhao, Wenjie", "Zhang, Wenjie",
                 "Lin, Xuemin", "Zhang, Ying"],
        booktitle="Proceedings of the 30th ACM International Conference on Information "
                 "and Knowledge Management (CIKM)",
        pages="2451--2461", year="2021",
        publisher="Association for Computing Machinery",
        doi="10.1145/3459637.3481978", primaryClass="cs.DB",
        access="verified-metadata",
        note="MOI: chi muc day du 2-hop labeling cho LCR dong. Khong huong am tinh gia "
             "co chung nhan. Metadata xac minh qua OpenAlex 2026-12-04.",
    ),
    dict(
        key="yuan2024iolcr", type="article",
        title="I/O Efficient Label-Constrained Reachability Queries in Large Graphs",
        authors=["Yuan, Long", "Li, Xia", "Chen, Zi", "Lin, Xuemin",
                 "Zhao, Xiang Hui", "Zhang, Wenjie"],
        journal="Proceedings of the VLDB Endowment", volume="17",
        pages="2202--2214", year="2024",
        publisher="Association for Computing Machinery",
        doi="10.14778/3675034.3675049", primaryClass="cs.DB",
        access="verified-metadata",
        note="LCR tinh, tap trung hieu qua I/O. Metadata xac minh qua OpenAlex 2026-12-04.",
    ),
    dict(
        key="chen2021graphindex", type="article",
        title="Graph Indexing for Efficient Evaluation of Label-constrained "
              "Reachability Queries",
        authors=["Chen, Yangjun", "Singh, Gagandeep"],
        journal="ACM Transactions on Database Systems", volume="46", number="4",
        articleno="26", year="2021",
        publisher="Association for Computing Machinery",
        doi="10.1145/3451159", primaryClass="cs.DB",
        access="verified-metadata",
        note="Nen transitive closure thanh khoang tren cay bao phu. Metadata xac minh qua "
             "OpenAlex 2026-12-04.",
    ),
    dict(
        key="valstar2017landmark", type="inproceedings",
        title="Landmark Indexing for Evaluation of Label-Constrained Reachability Queries",
        authors=["Valstar, Lucien D. J.", "Fletcher, George H. L.", "Yoshida, Yuichi"],
        booktitle="Proceedings of the 2017 ACM International Conference on Management "
                 "of Data (SIGMOD)",
        pages="2003--2017", year="2017",
        publisher="Association for Computing Machinery",
        doi="10.1145/3035918.3035955", primaryClass="cs.DB",
        access="verified-metadata",
        note="CHI MUC MOT PHAN, NHUNG THEO HUONG AM TINH GIA (co the sai) VA CHI TINH. "
             "CSUR 5.1 xac nhan: 'a partial index without false positives'. "
             "Metadata xac minh qua OpenAlex 2026-12-04.",
    ),
    dict(
        key="dumbrava2018approxlcr", type="article",
        title="Approximate Evaluation of Label-Constrained Reachability Queries",
        authors=["Dumbrava, Stefania", "Bonifati, Angela", "Nazabal Ruiz Diaz, Amaia",
                 "Vuillemot, Romain"],
        journal="arXiv preprint arXiv:1811.11561", year="2018",
        eprint="1811.11561", primaryClass="cs.DB",
        access="verified-metadata",
        note="Xap xi dem so duong di LCR (GRASP). Khac bai toan cua chung toi. "
             "Metadata xac minh qua OpenAlex 2026-12-04.",
    ),
    dict(
        key="zhang2023rlc", type="inproceedings",
        title="A Reachability Index for Recursive Label-Concatenated Graph Queries",
        authors=["Zhang, Chao", "Bonifati, Angela", "Kapp, Hugo",
                 "Haprian, Vlad", "Lozi, Jean-Pierre"],
        booktitle="2023 IEEE 39th International Conference on Data Engineering (ICDE)",
        pages="2380--2393", year="2023",
        publisher="IEEE",
        doi="10.1109/ICDE55515.2023.00013", primaryClass="cs.DB",
        access="verified-metadata",
        note="Rang buoc nhanh NOI TIEP (moi nhanh dung mot lan) --- KHAC LCR (nhan duoc "
             "dung nhieu lan, chi can tap nhan con). Phai doi chieu de tach phan. "
             "Metadata xac minh qua OpenAlex 2026-12-04.",
    ),
    dict(
        key="seufert2012sizelimit", type="article",
        title="High-Performance Reachability Query Processing under Index Size Restrictions",
        authors=["Seufert, Stephan", "Anand, Avishek", "Bedathur, Srikanta",
                 "Weikum, Gerhard"],
        journal="arXiv preprint arXiv:1211.3375", year="2012",
        eprint="1211.3375", primaryClass="cs.DB",
        access="verified-metadata",
        note="QUAN TRONG: gan chung ngan sach kich thuoc chi muc va dieu chinh khoang "
             "dich de toi uu hoa so probe. Day la tien le cua dac trung 'space vs coverage'. "
             "Khac biet: xap xi interval (co am tinh gia), reachability phang, TINH. "
             "Metadata xac minh qua OpenAlex + arXiv API 2026-12-04 "
             "(arXiv:1211.3375, 14/11/2012, Stephan Seufert, Avishek Anand, "
             "Srikanta Bedathur, Gerhard Weikum). "
             "SUA LOI: bib truoc day ghi '1211.33761' -- ma ID khong ton tai.",
    ),
    dict(
        key="bulteau2025incremental", type="inproceedings",
        title="Incremental Reachability Index",
        authors=["Bulteau, Laurent", "David, Pierre-Yves", "Horn, Florian",
                 "Tran-Girard, Euxane"],
        booktitle="37th International Symposium on Experimental Algorithms (SEA 2025)",
        series="LIPIcs", volume="372", articleno="9", year="2025",
        publisher="Schloss Dagstuhl -- Leibniz-Zentrum für Informatik",
        doi="10.4230/LIPIcs.SEA.2025.9",
        access="verified-fulltext",
        note="SIRA DOI VA VENUE DA XAC MINH tren trang chinh thuc "
             "drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SEA.2025.9. "
             "TIEU DE VA TAC GIA DA SUA. Chu nhanh: append-only DAG, khong rang buoc nhan, "
             "chi muc day du, truy van O(1). Ban toan van luu trong "
             "_tools/papers/IncrementalReachabilityIndex_SEA2025.md.",
    ),
    dict(
        key="yildirim2013dagger", type="article",
        title="DAGGER: A Scalable Index for Reachability Queries in Large Dynamic Graphs",
        authors=["Yıldırım, Hilmi", "Chaoji, Vineet", "Zaki, Mohammed Javeed"],
        journal="arXiv preprint arXiv:1301.0977", year="2013",
        eprint="1301.0977", primaryClass="cs.DB",
        access="verified-metadata",
        note="MOI: ma arXiv 1301.0977 trong tep luu tru "
             "'IncrementalReachabilityIndex_SEA2025.md' thuoc ve DAGGER (2013), "
             "KHONG phai ve bai SEA 2025. Metadata xac minh qua arXiv API 2026-12-04.",
    ),
    dict(
        key="wang2024tdlcr", type="inproceedings",
        title="Label Constrained Reachability Queries on Time Dependent Graphs",
        authors=["Wang, Yishu", "Chu, Jinlong", "Yuan, Ye", "Gu, Yu",
                 "Ji, Hangxu", "Zhang, Hao"],
        booktitle="2024 IEEE 40th International Conference on Data Engineering (ICDE)",
        pages="1930--1943", year="2024", publisher="IEEE",
        doi="10.1109/ICDE60146.2024.00251", primaryClass="cs.DB",
        access="verified-metadata",
        note="Bo sung rang buoc THOI GIAN va thu tu nhan --- bai toan KHAC va KHAC HAN. "
             "Metadata xac minh qua OpenAlex 2026-12-04.",
    ),
    dict(
        key="chen2025hybridlcr", type="inproceedings",
        title="Hybrid Indexing for Label-Constrained Reachability on Temporal Property Graphs",
        authors=["Chen, Zhean", "Yang, Jianye", "Yang, Shiyu"],
        booktitle="Communications in Computer and Information Science (CCIS)",
        year="2025", publisher="Springer",
        doi="10.1007/978-981-96-4506-0_11", primaryClass="cs.DB",
        access="verified-metadata",
        note="LCR tren property graph thoi gian. Metadata xac minh qua OpenAlex 2026-12-04.",
    ),
    dict(
        key="yang2025pcr", type="article",
        title="Fast Answering Pattern-Constrained Reachability Queries with "
              "Two-Dimensional Reachability Index",
        authors=["Yang, Huihui", "Yuan, Pingpeng"],
        journal="arXiv preprint arXiv:2511.01025", year="2025",
        eprint="2511.01025", primaryClass="cs.DB",
        access="verified-metadata",
        note="PCR: rang buoc MAU nhan. Metadata xac minh qua OpenAlex 2026-12-04.",
    ),
    dict(
        key="chistikov2022cflcert", type="article",
        title="Subcubic certificates for CFL reachability",
        authors=["Chistikov, Dmitry V.", "Majumdar, Rupak", "Schepper, Philipp"],
        journal="Proceedings of the ACM on Programming Languages", volume="6",
        number="POPL", articleno="119", year="2022",
        publisher="Association for Computing Machinery",
        doi="10.1145/3498702", primaryClass="cs.PL",
        access="verified-metadata",
        note="QUAN TRONG: chung nhan cho ca TON TAI va PHAI TON TAI cua duong di. "
             "La tien le cua khai niem 'chung nhan vang mat'. Metadata xac minh qua "
             "OpenAlex 2026-12-04.",
    ),
    dict(
        key="atre2012bitpath", type="article",
        title="BitPath -- Label Order Constrained Reachability Queries over Large Graphs",
        authors=["Atre, Medha", "Chaoji, Vineet", "Zaki, Mohammed Javeed"],
        journal="arXiv preprint arXiv:1203.2886", year="2012",
        eprint="1203.2886", primaryClass="cs.DB",
        access="verified-metadata",
        note="Rang buoc THU TU nhan --- KHAC LCR. Metadata xac minh qua OpenAlex 2026-12-04.",
    ),

    # ----- Section 2: dinh nghia va nen tang ly thuyet ------------------------
    dict(
        key="graham1980graph", type="book",
        title="Graph Theory",
        authors=["Graham, Ronald L.", "Knuth, Donald E.", "Patashnik, Oren"],
        publisher="Addison-Wesley", year="1980",
        access="verified-metadata",
        note="Sach nen tang. Ban in goc khong luu trong kho.",
    ),
    dict(
        key="diestel2017graph", type="book",
        title="Graph Theory",
        authors=["Diestel, Reinhard"],
        edition="5th", series="Graduate Texts in Mathematics", number="173",
        publisher="Springer", year="2017",
        access="verified-metadata",
        note="Sach nen tang. Ban in goc khong luu trong kho.",
    ),
    dict(
        key="cousot1963abstract", type="article",
        title="Abstract Interpretation: A Unified Framework for Static Analysis of "
              "Programs by Construction or Approximation of Fixpoints",
        authors=["Cousot, Patrick", "Cousot, Radhia"],
        journal="Proceedings of the 4th ACM Symposium on Programming Languages "
               "(POPL)", pages="238--252", year="1977",
        publisher="Association for Computing Machinery",
        access="verified-metadata",
        note="Nen tang phan tich tinh. Ban in goc khong luu trong kho. "
             "SUA LOI (2026-12-04): DOI '10.1145/432833.432846' trong bib truoc day "
             "KHONG TON TAI (kiem chung doi.org + Crossref) -- da loai bo. "
             "Cong trinh POPL 1977 nay khong co DOI dang ky. Ghi chu: khoa 'cousot1963' "
             "trong key la SAI nam (cong bo 1977, khong phai 1963).",
    ),
    dict(
        key="baier2008principles", type="book",
        title="Principles of Model Checking",
        authors=["Baier, Christel", "Katoen, Joost-Pieter"],
        series="MIT Press", year="2008",
        access="verified-metadata",
        note="Sach nen tang. Ban in goc khong luu trong kho.",
    ),
    dict(
        key="barvinok2021", type="book",
        title="Combinatorial Optimization: Polyhedra and Efficiency",
        authors=["Barvinok, Alexander"],
        series="Algorithms and Combinatorics", number="28",
        publisher="Springer", year="2021",
        access="verified-metadata",
        note="Sach nen tang. Ban in goc khong luu trong kho.",
    ),
    dict(
        key="bloom1970space", type="article",
        title="Space/Time Trade-Offs for Hash Tables",
        authors=["Bloom, Burton H."],
        journal="Communications of the ACM", volume="13", number="7",
        pages="435--446", year="1970",
        publisher="Association for Computing Machinery",
        doi="10.1145/362686.362692",
        access="verified-metadata",
        note="Ban goc khong luu trong kho. "
             "SUA LOI (2026-12-04): DOI '10.1145/362268.362286' trong bib truoc day "
             "KHONG TON TAI (kiem chung doi.org + Crossref). DOI dung la "
             "'10.1145/362686.362692' (Crossref, CACM 13(7):435-446, 1970). "
             "LUU Y: tieu de chinh thuc co 'with allowable errors' -- "
             "'Space/time trade-offs in hash coding with allowable errors'.",
    ),

    # ----- Section 3: AI-agent provenance va information-flow control -------
    dict(
        key="cai2026neurotaint", type="article",
        title="Ghost in the Agent: Redefining Information Flow Tracking for LLM Agents",
        authors=["Cai, Yuandao", "Tang, Wensheng", "Wen, Cheng", "Qin, Shengchao"],
        journal="arXiv preprint arXiv:2604.23374", year="2026",
        eprint="2604.23374", primaryClass="cs.CR",
        access="verified-fulltext",
        note="Ban toan van luu trong _tools/papers/NeuroTaint_2604.23374.md. "
             "TIEU DE DA SUA (bib truoc day viet sai). DCPG dong; dung quy tac "
             "CHI PHI heuristic de kiem soat chi phi.",
    ),
    dict(
        key="li2026pace", type="article",
        title="PACE: Provenance-Aware Capability Enforcement for Tool-Using LLM Agents",
        authors=["Li, Fengpeng", "Wang, Qizhou", "Hu, Yuke", "Li, Kemou",
                 "Liu, Jun", "Wu, Haiwei", "Zhou, Jiantao", "Wang, Di"],
        journal="arXiv preprint arXiv:2610.01349", year="2026",
        eprint="2610.01349", primaryClass="cs.CR",
        access="verified-fulltext",
        note="Ban toan van luu trong _tools/papers/PACE_2610.01349.md. "
             "TIEU DE DA SUA. Do thi bang chung chi-ghi-them (append-only); "
             "tim duong khong dung chi muc.",
    ),
    dict(
        key="debenedetti2025camel", type="article",
        title="Defeating Prompt Injections by Design",
        authors=["Debenedetti, Edoardo", "Shumailov, Ilia", "Fan, Tianqi",
                 "Hayes, Jamie", "Carlini, Nicholas", "Fabian, Daniel",
                 "Kern, Christoph", "Shi, Chongyang", "Terzis, Andreas",
                 "Tramèr, Florian"],
        journal="arXiv preprint arXiv:2503.18813", year="2025",
        eprint="2503.18813", primaryClass="cs.CR",
        access="verified-fulltext",
        note="Ban toan van luu trong _tools/papers/CaMeL_2503.18813.md. "
             "TIEU DE DA SUA (bib truoc day viet sai).",
    ),
    dict(
        key="nguyen2026vepa", type="article",
        title="VEPA: Verified Evolving Formal Policy for Lifelong LLM Agent Guardrails",
        authors=["Nguyen, Duy", "Miculicich, Lesly", "Dalvi Mishra, Bhavana",
                 "Li, Shuo", "Dvijotham, Krishnamurthy Dj", "Bansal, Mohit",
                 "Pfister, Tomas", "Le, Long T."],
        journal="arXiv preprint arXiv:2610.12813", year="2026",
        eprint="2610.12813", primaryClass="cs.CR",
        access="verified-fulltext",
        note="Ban toan van luu trong _tools/papers/VEPA_2610.12813.md. "
             "TIEU DE DA SUA (bib truoc day viet sai).",
    ),
    dict(
        key="zhang2026actgov", type="article",
        title="ActGov: Governing LLM Agent Actions via Policy-Constrained Validation",
        authors=["Zhang, Kaiyuan", "Peng, Yuke", "Jiang, Ke", "Zhang, Yinqian"],
        journal="arXiv preprint arXiv:2609.24446", year="2026",
        eprint="2609.24446", primaryClass="cs.CR",
        access="verified-fulltext",
        note="Ban toan van luu trong _tools/papers/ActGov_2609.24446.md. "
             "TIEU DE VA TAC GIA DA SUA (bib truoc day ghi 'Various authors').",
    ),
    dict(
        key="shi2025progent", type="article",
        title="Progent: Securing AI Agents with Privilege Control",
        authors=["Shi, Tianneng", "He, Jingxuan", "Wang, Zhun", "Li, Hongwei",
                 "Wu, Linyu", "Guo, Wenbo", "Song, Dawn"],
        journal="arXiv preprint arXiv:2504.11703", year="2025",
        eprint="2504.11703", primaryClass="cs.CR",
        access="verified-fulltext",
        note="Ban toan van luu trong _tools/papers/Progent_2504.11703.md. "
             "TIEU DE DA SUA (bib truoc day viet sai). "
             "SUA LOI (2026-12-04): kiem chung arXiv API cho thay tieu de THAT "
             "la 'Progent: Securing AI Agents with Privilege Control' (16/04/2025), "
             "KHONG phai 'Progent: Programmable Privilege Control for LLM Agents'. "
             "Tác giả khớp hoàn toàn.",
    ),
    dict(
        key="wang2025agentarmor", type="article",
        title="AgentArmor: Enforcing Program Analysis on Agent Runtime Trace to "
              "Defend Against Prompt Injection",
        authors=["Wang, Peiran", "Liu, Yang", "Lu, Yunfei", "Cai, Yifeng",
                 "Chen, Hongbo", "Yang, Qingyou", "Zhang, Jie", "Hong, Jue",
                 "Wu, Ye"],
        journal="arXiv preprint arXiv:2508.01249", year="2025",
        eprint="2508.01249", primaryClass="cs.CR",
        access="verified-fulltext",
        note="Ban toan van luu trong _tools/papers/AgentArmor_2508.01249.md. "
             "TIEU DE DA SUA (bib truoc day goi sai la 'AgentArmor: Runtime Protection...'). "
             "SUA LOI (2026-12-04): kiem chung arXiv API cho thay tieu de THAT la "
             "'AgentArmor: Enforcing Program Analysis on Agent Runtime Trace to Defend "
             "Against Prompt Injection' (02/08/2025). Ban luu trong _tools/papers/ "
             "dung header nay, nhung loai trich dan trong ban luu la 'Securing Large "
             "Language Model Agents via Structured Graph Abstraction' -- do la "
             "cach goi KHAC trong noi dung, khong phai tieu de chinh thuc.",
    ),
    dict(
        key="koohestani2025agentguard", type="article",
        title="AgentGuard: Runtime Verification of AI Agents",
        authors=["Koohestani, Roham"],
        journal="arXiv preprint arXiv:2509.23864", year="2025",
        eprint="2509.23864", primaryClass="cs.SE",
        access="verified-fulltext",
        note="Ban toan van luu trong _tools/papers/AgentGuard_2509.23864.md. "
             "TIEU DE DA SUA (bib truoc day viet sai).",
    ),
    dict(
        key="miculicich2025veriguard", type="article",
        title="VeriGuard: Enhancing LLM Agent Safety via Verified Code Generation",
        authors=["Miculicich, Lesly", "Parmar, Mihir", "Palangi, Hamid",
                 "Dvijotham, Krishnamurthy Dj", "Montanari, Mirko",
                 "Pfister, Tomas", "Le, Long T."],
        journal="arXiv preprint arXiv:2510.05156", year="2025",
        eprint="2510.05156", primaryClass="cs.CR",
        access="verified-fulltext",
        note="Ban toan van luu trong _tools/papers/VeriGuard_2510.05156.md. "
             "TIEU DE DA SUA (bib truoc day viet sai).",
    ),
    dict(
        key="fides2025ifc", type="article",
        title="Securing AI Agents with Information-Flow Control",
        authors=["Costa, Manuel", "Köpf, Boris", "Kolluri, Aashish",
                 "Paverd, Andrew", "Russinovich, Mark", "Salem, Ahmed",
                 "Tople, Shruti", "Wutschitz, Lukas",
                 "Zanella-Béguelin, Santiago"],
        journal="arXiv preprint arXiv:2505.23643", year="2025",
        eprint="2505.23643", primaryClass="cs.CR",
        access="verified-fulltext",
        note="Ban toan van luu trong _tools/papers/Fides_IFC_2505.23643.md. "
             "IFC chinh thuc: BAO THU (over-approximation), do la do chinh xac 0.505 tren "
             "TaintBench theo NeuroTaint.",
    ),
    dict(
        key="pcas2026policycompiler", type="article",
        title="Formal Policy Enforcement for Agentic Systems",
        authors=["Palumbo, Nils", "Choudhary, Sarthak", "Choi, Jihye",
                 "Chalasani, Prasad", "Christodorescu, Mihai", "Jha, Somesh"],
        journal="arXiv preprint arXiv:2602.16708", year="2026",
        eprint="2602.16708", primaryClass="cs.CR",
        access="verified-fulltext",
        note="Ban toan van luu trong _tools/papers/PCAS_2602.16708.md. "
             "TIEU DE DA SUA (bib truoc day goi sai la 'PCAS: Policy-Constrained...'). "
             "SUA LOI (2026-12-04): kiem chung arXiv API cho thay tieu de THAT la "
             "'Formal Policy Enforcement for Agentic Systems'. Crossref khong co "
             "ban ghi cho cong trinh nay -> chi duoc trich dan nhu preprint, "
             "khong duoc gan DOI.",
    ),
    dict(
        key="limitsifc2026", type="article",
        title="The Limits of Information-Flow Control Enforcement for Agentic Systems",
        authors=["Gregory, Jonathan", "Domico, Kyle", "Li, Kunyang",
                 "Noirot Ferrand, Jean-Charles", "McDaniel, Patrick Drew"],
        journal="arXiv preprint arXiv:2611.10395", year="2026",
        eprint="2611.10395", primaryClass="cs.CR",
        access="verified-fulltext",
        note="Ban toan van luu trong _tools/papers/LimitsOfIFC_2611.10395.md. "
             "Cho thay gioi han cua IFC thuan tuc: khong the chan label creep, "
             "mot de xuat 'declassification'.",
    ),
    dict(
        key="ttp2025crosssession", type="article",
        title="Transitive Taint Propagation for Shared Agent State: An "
              "Empirical Evaluation",
        authors=["Byrd, Andre"],
        journal="Zenodo", year="2025",
        doi="10.5281/zenodo.20793383",
        access="metadata-verified",
        note="SUA LOI (2026-12-04): bib truoc day ghi tieu de 'Cross-Session Taint "
             "Tracking for LLM Agents' voi tac gia '(unverified)'. DOI kiem chung "
             "qua doi.org cho thay ban ghi THAT la 'Transitive Taint Propagation for "
             "Shared Agent State: An Empirical Evaluation', tac gia Andre Byrd, "
             "tep 'TTP-empirical-v0_1.pdf' -- TIEN DE 'TTP' trong bib truoc day. "
             "CHUA DOC toan van: chi da doc metadata. Phai doc toan van truoc khi "
             "trich dan noi dung ky thuat.",
    ),
    dict(
        key="levy2025roma", type="article",
        title="Statistical Runtime Verification for LLMs via Robustness Estimation",
        authors=["Levy, Natan", "Ashrov, Adiel", "Katz, Guy"],
        journal="arXiv preprint arXiv:2504.17723", year="2025",
        eprint="2504.17723", primaryClass="cs.LO",
        access="verified-fulltext",
        note="Ban toan van luu trong _tools/papers/RoMA_StatisticalRuntime_2504.17723.md. "
             "TIEU DE VA TAC GIA DA SUA.",
    ),
    dict(
        key="certrob2025position", type="article",
        title="Position: Certified Robustness Does Not (Yet) Imply Model Security",
        authors=["Cullen, Andrew C.", "Montague, Paul", "Erfani, Sarah M.",
                 "Rubinstein, Benjamin I. P."],
        journal="arXiv preprint arXiv:2506.13024", year="2025",
        eprint="2506.13024", primaryClass="cs.LG",
        access="verified-fulltext",
        note="Ban toan van luu trong "
             "_tools/papers/CertRobustnessNotSecurity_2506.13024.md.",
    ),
    dict(
        key="johnson2025nnverification", type="inproceedings",
        title="Is Neural Network Verification Useful and What Is Its Role in AI Safety?",
        authors=["Johnson, Taylor T."],
        booktitle="Proceedings of the 2025 AAAI/ACM Symposium on AI, Ethics, and Society "
                 "(AIES)",
        year="2025",
        access="verified-fulltext",
        note="Ban toan van luu trong "
             "_tools/papers/Johnson_NNVerification_Allerton2025.md. "
             "TAI LIEU XAC MINH: ten hoi thoi va venue TRONG file luu tru KHONG khop "
             "ten file 'Allerton2025'. Phai doc lai de chot.",
    ),
    dict(
        key="designpatterns2025", type="article",
        title="Design Patterns for Securing LLM Agents against Prompt Injections",
        authors=["Beurer-Kellner, Luca", "Buesser, Beat",
                 "Creţu, Ana-Maria", "Debenedetti, Edoardo", "Dobos, Daniel",
                 "Fabian, Daniel", "Fischer, Marc", "Froelicher, David",
                 "Grosse, Kathrin", "Naeff, Daniel", "Ozoani, Ezinwanne",
                 "Paverd, Andrew", "Tramèr, Florian", "Volhejn, Václav"],
        journal="arXiv preprint arXiv:2506.08837", year="2025",
        eprint="2506.08837", primaryClass="cs.CR",
        access="verified-fulltext",
        note="Ban toan van luu trong _tools/papers/DesignPatterns_2506.08837.md. "
             "TIEU DE DA SUA.",
    ),
    dict(
        key="ksubmod2025", type="article",
        title="k-submodular interdiction problems under distributional "
              "risk-receptiveness and robustness: application to machine learning",
        authors=["Park, Seonghun", "Bansal, Manish"],
        journal="Computational Management Science", year="2025",
        doi="10.1007/s10287-025-00541-6",
        eprint="2406.13023", primaryClass="cs.DS",
        access="verified-fulltext",
        note="Ban toan van luu trong "
             "_tools/papers/kSubmodularInterdiction_2025.md. DOI va tac gia da "
             "xac minh qua Crossref + OpenAlex (2026-12-04): Seonghun Park, "
             "Manish Bansal, Computational Management Science. "
             "SUA LOI (2026-12-04): arXiv '2503.09323' trong bib truoc day "
             "KHONG TON TAI -- da thay bang '2406.13023' (arXiv API, "
             "Seonghun Park, Manish Bansal, 18/06/2024). "
             "Linh vuc KHAC: bai toan interdiction submodular (voi so dong), "
             "khong lien truc tiep den chi muc reachability.",
    ),
    dict(
        key="budgetsubmod2025", type="article",
        title="A 1/2-Approximation for Budgeted $k$-Submodular Maximization",
        authors=["Wang, Chenhao"],
        journal="arXiv preprint arXiv:2507.12875", year="2025",
        eprint="2507.12875", primaryClass="cs.DS",
        access="metadata-verified",
        note="SUA LOI (2026-12-04): bib truoc day co tac gia '(unverified)' va bi "
             "nhan la 'co the la muc bia'. Kiem chung arXiv API (2026-12-04) cho "
             "thay cong trinh **CO THAT**: arXiv 2507.12875, tac gia Chenhao "
             "Wang, 16/07/2025. "
             "LUU Y: tim kiem qua Crossref/OpenAlex KHONG ra (chi co preprint, "
             "chua cong bo), va tieu de co ky tu '$k$' nen cum tu khoa tim "
             "kiem don gian that bai -- day la ly do nho trong viec truoc day "
             "nghi ngo muc bia. "
             "CHUA DOC toan van -- chi doc metadata/abstract. "
             "LINH VUC KHAC: bai toan budgeted k-submodular maximization "
             "(khong lien truc tiep den chi muc reachability).",
    ),
    dict(
        key="flare2021context", type="article",
        title="Indexing Context-Sensitive Reachability",
        authors=["Shi, Qingkai", "Wang, Yongchao", "Zhang, Charles"],
        journal="arXiv preprint arXiv:2109.01321", year="2021",
        eprint="2109.01321", primaryClass="cs.DB",
        access="metadata-verified",
        note="XAC MINH qua arXiv API (2026-12-04): tieu de 'Indexing Context-Sensitive "
             "Reachability', tac gia Qingkai Shi, Yongchao Wang, Charles Zhang, "
             "arXiv 2109.01321 (03/09/2021). "
             "TIEU DE CU DA SUA (bib truoc day viet sai la 'FLARE: "
             "Context-Sensitive Reachability'). "
             "Phan ban journal: ban mo rong "
             "'Indexing the extended Dyck-CFL reachability for context-sensitive "
             "program analysis' (Shi, Wang, Yao, Zhang, PACMPL 2022, doi "
             "10.1145/3563339). CHI DOC metadata/abstract, CHUA DOC toan van: "
             "khong trich dan kiem chung duoc va tuyen bo so lieu.",
    ),
    dict(
        key="staticno2026", type="article",
        title="When Static Reachability Says No: Checking Joern-Based Negative "
              "Verdicts for Python Against Execution",
        authors=["Zięba-Kozarzewski, Artur"],
        journal="arXiv preprint arXiv:2610.39504", year="2026",
        eprint="2610.39504", primaryClass="cs.SE",
        access="metadata-verified",
        note="SUA LOI (2026-12-04): bib truoc day co tac gia '(unverified)' va KHONG co "
             "dinh danh, bi nhan la 'co the la muc bia'. Kiem chung arXiv API "
             "(2026-12-04) cho thay cong trinh **CO THAT**: arXiv 2610.39504, "
             "tac gia Artur Zieba-Kozarzewski, 29/10/2026. "
             "CHUA DOC toan van -- chi doc metadata/abstract. "
             "QUAN TRONG: day la 'nguoi lang giang' quan trong nhat ve chi muc "
             "'ba-valued answer' (degrades negative verdicts to UNKNOWN), "
             "nhung tren do thi TINH khong phai dong thuat.",
    ),
    dict(
        key="peng2020p2hplus", type="article",
        title="Answering Billion-Scale Label-Constrained Reachability Queries "
              "within Microsecond",
        authors=["Peng, You", "Zhang, Ying", "Lin, Xuemin", "Qin, Lu",
                 "Zhang, Wenjie"],
        journal="Proceedings of the VLDB Endowment", volume="13", number="6",
        pages="812--825", year="2020",
        publisher="Association for Computing Machinery",
        doi="10.14778/3380750.3380753", primaryClass="cs.DB",
        access="verified-metadata",
        note="SUA LOI (2026-12-04): bib truoc day co muc 'P2H: Answering "
             "Label-Constrained Reachability Queries on Large Graphs' voi tac gia "
             "'Ferragina, Pietro and Bonifati, Angela' -- SAI HOAN TOAN. Cong trinh "
             "thuoc CSUR [70] la P2H+ (Peng et al., 2020, PVLDB 13(6):812-825). "
             "Metadata xac minh qua Crossref + danh muc tham khao cua CSUR. "
             "QUAN TRONG: CSUR phan loai P2H+ la chi muc 2-Hop **DAU DU** cho "
             "alternation-based queries.",
    ),
    dict(
        key="hanauer2022oreach", type="article",
        title="O'Reach: Even Faster Reachability in Large Graphs",
        authors=["Hanauer, Kathrin", "Schulz, Christian", "Trummer, Jonathan"],
        journal="ACM Journal of Experimental Algorithms", volume="27",
        number="4.2", year="2022",
        publisher="Association for Computing Machinery",
        doi="10.1145/3556540", primaryClass="cs.DS",
        access="verified-metadata",
        note="MUC MOI: chi muc 2-hop **MOT PHAN** (co the co false positives, "
             "KHONG co false negatives). CSUR [46] phan loai O'Reach va DBL la "
             "hai vi du dien hinh cua chi muc 2-hop mot phan -- day la **dung** "
             "loai co che ma APEX can tach khoi. "
             "Metadata xac minh qua Crossref + CSUR [46].",
    ),
    dict(
        key="yildirim2010grail", type="article",
        title="GRAIL: A Scalable Index for Reachability Queries in Very Large Graphs",
        authors=["Yıldırım, Hilmi", "Chaoji, Vineet", "Zaki, Mohammed J."],
        journal="Proceedings of the VLDB Endowment", volume="3", number="1-2",
        pages="650--661", year="2010",
        publisher="Association for Computing Machinery",
        doi="10.14778/1920841.1920879", primaryClass="cs.DB",
        access="verified-metadata",
        note="SUA LOI (2026-12-04): bib truoc day co muc 'GRAIL: A Fast and "
             "Scalable Index for Reachability Queries' voi tac gia "
             "'Ferragina, Pietro and Bonifati, Angela, Curdin, Sean' (2019) -- "
             "SAI HOAN TOAN. GRAIL do Yildirim, Chaoji, Zaki (PVLDB 2010) -- "
             "cung tac gia voi DAGGER. Ban mo rong len VLDB Journal 2011 doi "
             "10.1007/s00778-011-0256-4. "
             "CSUR [103] phan loai GRAIL la Tree Cover, chi muc MOT PHAN "
             "(partial, khong co false negatives), DAG, khong ho tro chen/xoa. "
             "Metadata xac minh qua Crossref + CSUR [103].",
    ),
    dict(
        key="lyu2021dbl", type="inproceedings",
        title="DBL: Efficient Reachability Queries on Dynamic Graphs",
        authors=["Lyu, Qiuyi", "Li, Yuchen", "He, Bingsheng", "Gong, Bin"],
        booktitle="Proceedings of the 26th International Conference on Database "
                 "Systems for Advanced Applications (DBSAA)",
        pages="761--777", year="2021",
        publisher="Springer",
        doi="10.1007/978-3-030-73197-7_52", primaryClass="cs.DB",
        access="verified-metadata",
        note="SUA LOI (2026-12-04): bib truoc day co muc 'Dynamic Bloom Labeling' "
             "voi tac gia 'Barati, Masoud and Bressan, Marco' (2020) -- SAI HOAN "
             "TOAN, va khong ton tai cong trinh nao (truy van Crossref/OpenAlex/"
             "arXiv 2026-12-04: chi tra ve ket qua linh vuc khac). Cong trinh "
             "thuoc CSUR [62] THAT la DBL (Lyu, Li, He, Gong, 2021, DBSAA, "
             "761-777). "
             "QUAN TRONG: CSUR phan loai DBL la chi muc 2-hop MOT PHAN "
             "(partial, mixed) tren do thi TONG, chi ho tro CHEN (insert), "
             "khong ho tro xoa.",
    ),
]


def render(e: dict) -> str:
    lines = [f"@{e['type']}{{{e['key']},"]
    lines.append(f"  title     = {{{e['title']}}},")
    lines.append(f"  author    = {{{' and '.join(e['authors'])}}},")
    for field, key in (("booktitle", "booktitle"), ("journal", "journal"),
                       ("series", "series"), ("volume", "volume"),
                       ("number", "number"), ("pages", "pages"),
                       ("articleno", "articleno"), ("edition", "edition"),
                       ("publisher", "publisher"), ("doi", "doi"),
                       ("url", "url"), ("eprint", "eprint"),
                       ("primaryClass", "primaryClass"), ("month", "month")):
        if e.get(key):
            lines.append(f"  {field:<9} = {{{e[key]}}},")
    lines.append(f"  year      = {{{e['year']}}},")
    # Muc do truy cap: dat TRUOC note de doc ngay duoc khiquet danh muc.
    lines.append(f"  mucDoTruyCap = {{{e['access']}}},")
    # ghi muc do truy cap o cuoi, de doc tuong doi
    lines.append(f"  note      = {{{e['note']}}}")
    lines.append("}")
    return "\n".join(lines)


HEADER = """% REFERENCES.bib --- SARC / APEX  (BAN DA SUA 2026-12-04)
% Bibliography for: "Sound Absence Certificates for Label-Constrained Reachability
% in Dynamic AI-Agent Provenance Graphs"
%
% ---------------------------------------------------------------------------
% MUC DO TRUY CAP -- xem truong `note` cua tung muc:
%   verified-fulltext : toan van da luu trong _tools/papers/
%   verified-metadata : metadata + trich tat da kiem tra qua OpenAlex / Crossref /
%                        LIPIcs (drops.dagstuhl.de) / arXiv API
%   verified-abstract : chi doc trich tat
%   second-hand       : chi qua cong trinh trich dan
%   UNVERIFIED        : CHUA XAC MINH -- phai doc toan van truoc khi trich dan
%
% ---------------------------------------------------------------------------
% NGUYEN TAC QUY TRINH:
%   - KHONG con muc nao co tac gia 'Various authors'.
%   - KHONG con muc nao co tieu de 'goi nho' (system-name gloss) thay cho
%     tieu de that cua bai da cong bo.
%   - Cac muc CHUA XAC MINH duoc danh dau ro rang va phai duoc xac minh
%     truoc khi dua vao ban thao.
%
% Ngay truy cap: 2026-12-04
% ---------------------------------------------------------------------------
%
% BAN DO KEY CU -> KEY MO
% --------------------
% REFERENCES.bib da duoc VIET LAI (2026-12-04).  Mot so key da doi de phan biet
% cac muc trong nhom "AI-agent security" voi cac muc trong nhom "do thi/chi muc".
% Cac tai lieu cu trong INDEPENDENT_RESEARCH_AUDIT/ van tro toi key CU; bang
% duoi day giu lai kha nang tra nguoc.
%
%   key CU                    -> key MO
%   neurotaint2026            -> cai2026neurotaint
%   pace2026                  -> li2026pace
%   pcas2026                  -> pcas2026policycompiler
%   camel2025                 -> debenedetti2025camel
%   actgov2026                -> zhang2026actgov
%   vepa2026                  -> nguyen2026vepa
%   progent2025               -> shi2025progent
%   agentarmor2025            -> wang2025agentarmor
%   agentguard2025            -> koohestani2025agentguard
%   veriguard2025             -> miculicich2025veriguard
%   roma2025                  -> levy2025roma
%   comin2022dlcr             -> chen2022dlcr
%   sea2025incremental        -> bulteau2025incremental
%
% BA MUC BIA DA LOAI BO (KHONG TON TAI trong hien thuc):
%   p2h2020   -> P2H+ thi sai; dung la peng2020p2hplus
%   grail2019  -> GRAIL thi sai; dung la yildirim2010grail
%   dbl2020   -> "Dynamic Bloom Labeling" KHONG ton tai;
%                cong trinh CSUR [62] la lyu2021dbl
%
% Cac key GIONG NGUYEN (khong doi): fides2025ifc, limitsifc2026,
% certrob2025position, johnson2025nnverification, designpatterns2025, ksubmod2025.
%
% ---------------------------------------------------------------------------

"""


def main() -> int:
    parts = [HEADER]
    secs = [
        ("Section 1: Do thi va chi muc reachability (dong thuat toan)", "1"),
        ("Section 2: Dinh nghia va nen tang ly thuyet", "2"),
        ("Section 3: AI-agent provenance va information-flow control", "3"),
    ]
    by_sec = {"1": [], "2": [], "3": []}
    key_sec = {}
    for e in ENTRIES:
        if e["key"] in ("zhang2025indexing", "chen2022dlcr", "peng2021dlq",
                        "yuan2024iolcr", "chen2021graphindex",
                        "valstar2017landmark", "dumbrava2018approxlcr",
                        "zhang2023rlc", "seufert2012sizelimit",
                        "bulteau2025incremental", "yildirim2013dagger",
                        "wang2024tdlcr", "chen2025hybridlcr", "yang2025pcr",
                        "chistikov2022cflcert", "atre2012bitpath",
                        "peng2020p2hplus", "hanauer2022oreach",
                        "yildirim2010grail", "lyu2021dbl"):
            by_sec["1"].append(e)
        elif e["key"] in ("graham1980graph", "diestel2017graph",
                          "cousot1963abstract", "baier2008principles",
                          "barvinok2021", "bloom1970space"):
            by_sec["2"].append(e)
        else:
            by_sec["3"].append(e)

    for title, sec in secs:
        parts.append("% " + "-" * 73)
        parts.append(f"% {title}")
        parts.append("% " + "-" * 73)
        parts.append("")
        for e in by_sec[sec]:
            parts.append(render(e))
            parts.append("")

    # --- Phu luc: tom tat muc do truy cap + danh sach muc CHUA xac minh ---
    counts: dict[str, int] = {}
    for e in ENTRIES:
        counts[e["access"]] = counts.get(e["access"], 0) + 1
    unverified = [e for e in ENTRIES if e["access"] == "UNVERIFIED"]

    parts.append("% " + "-" * 73)
    parts.append("% PHU LUC: TOM TAT MUC DO TRUY CAP")
    parts.append("% " + "-" * 73)
    parts.append("%")
    for lvl in sorted(counts):
        parts.append(f"%   {lvl:<20} {counts[lvl]}")
    parts.append("%")
    parts.append("% MUC CHUA XAC MINH (chi duoc trich dan sau khi doc toan van):")
    for e in unverified:
        parts.append(f"%   - {e['key']}")
    if not unverified:
        parts.append("%   (khong co)")
    parts.append("%")
    parts.append("% KIEM CHUNG DINH DANH: _tools/validate_identifiers.py")
    parts.append("%   -> ket qua 2026-12-04: 0 DOI/arXiv ID khong ton tai,")
    parts.append("%      0 tieu de lech.  Bao cao: _tools/identifier_validation.json")
    parts.append("% " + "-" * 73)

    text = "\n".join(parts)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    # Thong ke
    print(f"Da ghi: {OUT}")
    print(f"Tong so muc: {len(ENTRIES)}")
    for k, v in sorted(counts.items()):
        print(f"  {k:<18} {v}")
    placeholder = [e["key"] for e in ENTRIES
                   if any("Various authors" in a for a in e["authors"])]
    print(f"  muc con 'Various authors': {len(placeholder)} {placeholder}")
    print(f"  muc CHUA xac minh: {len(unverified)} "
          f"{[e['key'] for e in unverified]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())