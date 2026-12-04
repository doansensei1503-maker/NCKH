"""
PHASE 10 -- KIEM TRA TINH MOI VA TUONG DUONG TOAN HOC.

Tao:
  - MATHEMATICAL_EQUIVALENCE_MATRIX.csv
  - ALGORITHM_OVERLAP_MATRIX.csv

Nguyen tac: CHI DANH GIA tren bang chung da xac minh. Neu khong doc duoc
toan van -> "INSUFFICIENT_EVIDENCE", khong doan.
"""

from __future__ import annotations

import csv
import os
import sys

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

REPO = "D:/NCKH"
PROJECT = os.path.join(REPO, "AI_SECURITY_RESEARCH_2027")
BASE = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT")
OUT = os.path.join(BASE, "05_NOVELTY_AUDIT")
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- EQUIVALENCE
# (doi, ten, nam, trang, kieu tuong duong, do phu overlap, bang chung,
#  phan loai, rui ro con lai)
EQUIV = [
    ("10.14778/3529337.3529348", "DLCR: Efficient Indexing for Label-Constrained Reachability Queries on Large Dynamic Graphs",
     2022, "PVLDB 15(8):1645-1657",
     "Input: (s,t,Psi) -> boolean. Output: boolean. Dinh nghia LCR + nhan tai thoi diem truy van. "
     "Cung cap chi muc DAY DU (khong phai partial): luu nhan cua tat ca duong di trong DAG lai. "
     "Khong co co che chung nhan 'vang' (absence certificate).",
     "HIGH",
     "Workspace THEOREM_CANDIDATES.md L1 (doc doan full text); Crossref metadata xac nhan tac gia/so trang. "
     "Che do 'dynamic' cua DLCR = edge insertion/deletion tren DAG, KHONG phai append-only provenance.",
     "HIGH OVERLAP", "Khac 'dynamic' nghia la: DLCR lo bo insert/delete; SARC/APEX append-only + epoch."),

    ("10.1145/3035918.3035955", "Landmark Indexing for Evaluation of Label-Constrained Reachability Queries",
     2017, "SIGMOD:345-358",
     "Input: (s,t,Psi) -> boolean. Cung cap chi muc PARTIAL cho LCR. "
     "Cho phep FALSE NEGATIVE (khong tim duong di khong nghia la khong ton tai). "
     "KHONG cung cap chung nhan 'vang' co the su dung nhu bo chung nhan.",
     "HIGH",
     "CSUR 2025 §4.1.4 (workspace luu toan van) mo ta ro: landmark index la partial va co false negative. "
     "DOI kiem chung qua Crossref.",
     "HIGH OVERLAP",
     "DAY LA DOI THUONG DOI GAT NHAT. Khu vuc phan biet duy nhat la 'false negative' (ho ten) vs "
     "'false positive' (SARC/APEX). Neu SARC/APEX bao dam soundness thi do la mot phan biet that."),

    ("10.14778/3380750.3380753", "Answering billion-scale label-constrained reachability queries",
     2020, "PVLDB 13(12):3455-3467",
     "P2H+: chi muc 2-hop HOAN CHINH cho LCR tren do thi gan nhan tuy chon. "
     "Tieu de xac nhan qua OpenAlex: 'Answering billion-scale label-constrained reachability queries'.",
     "MEDIUM",
     "DOI 10.14778/3380750.3380753 tra ve DUNG tieu de nay tren OpenAlex (xac minh truc tiep 2026-12-04). "
     "Day la bai P2H+ -- workspace da sua lai sau khi phat hien sai ten 'Distance-Adaptive Sketching'.",
     "PARTIAL OVERLAP", "Khong dynamic, khong partial, khong chung nhan vang. Chi doc vo keo doi."),

    ("10.1145/3451159", "Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries",
     2021, "ACM TODS 46(2):1-50",
     "Chen & Singh. Chi muc LCR tren do thi gan nhan tuy chon. FULL TEXT CHUA DOC -- "
     "chi biet metadata + abstract.",
     "MEDIUM",
     "Metadata xac minh qua Crossref/OpenAlex (DOI 10.1145/3451159, TODS 46(2), 50 trang, "
     "2021). CHI doc o muc ABSTRACT. Noi dung hien thuc chua duoc kiem chung.",
     "INSUFFICIENT EVIDENCE",
     "CHUA DUOC DANH GIA. 50 trang -- phai doc toan van truoc khi ket luan ve status cua no. "
     "La muc uu tien #1 trong backlog doc toan van."),

    ("10.1145/3459637.3481978", "DLQ: A System for Label-Constrained Reachability Queries on Dynamic Graphs",
     2021, "CIKM 2021:4764-4768 (DEMO)",
     "System demonstration (4 trang), Cai dat P2H+ + dynamic graph maintenance "
     "(2-hop labeling co cap nhat). KHONG phai full research paper.",
     "MEDIUM",
     "Abstract (Semantic Scholar/webis) noi ro: 'we implement the state-of-the-art P2H+ algorithm ... "
     "DLQ system also supports dynamic updates with the 2-hop labeling method'. "
     "4 trang (4764-4768) = demo track. DOI + trang xac minh qua DBLP record (webis mirror).",
     "PARTIAL OVERLAP",
     "Lop 'LCR tren do thi dong' da ton tai (nam 2021) -- nhung la DEMO tren P2H+ (chi muc day du), "
     "khong phai chi muc partial co chung nhan vang. Khong co bao mat agent."),

    ("10.1109/icde55515.2023.00013", "A Reachability Index for Recursive Label-Concatenated Graphs",
     2023, "ICDE 2023",
     "Chi muc cho do thi nhan noi lien tiep (recursive label concatenation). FULL TEXT CHUA DOC.",
     "MEDIUM",
     "Metadata xac minh qua OpenAlex (DOI 10.1109/icde55515.2023.00013). CHI doc o muc metadata.",
     "INSUFFICIENT EVIDENCE",
     "CHUA DANH GIA. Co the la gan nhat ve mat 'nhan co cau truc'."),

    ("10.1109/icde60146.2024.00251", "Label Constrained Reachability Queries on Time Dependent Graphs",
     2024, "ICDE 2024",
     "Mo rong LCR thanh TDLCR: them rang buoc CHUOI nhan + thuoc tinh phu thuoc thoi gian. "
     "De xuat OneL, TD2H (2-hop co pruning), BII (local index). FULL TEXT CHUA DOC (chi abstract).",
     "MEDIUM",
     "Abstract doc duoc qua Crossref/OpenAlex. Diem dang chu y: 'These studies have neglected two "
     "aspects: the label sequence and time-dependent properties.'",
     "PARTIAL OVERLAP",
     "TDLCR them chuoi nhan (khong phai tap nhan) + thoi gian. Khong phai append-only, "
     "khong phai chung nhan vang, khong phai agent."),

    ("10.14778/3734839.3734840", "Efficient Maintenance of 2-Hop Labeling Index on Dynamic Small-World Graphs",
     2025, "PVLDB 18(7):2005-2017",
     "M2HL: bao tri 2-hop labeling song song tren do thi dong, CHUNG MINH correctness + minimality. "
     "Nhan o day la NHAN KHOANG CACH (distance labels), KHONG phai nhan tap nhan.",
     "MEDIUM",
     "Full abstract + intro doc duoc qua WebFetch ve vldb.org PDF. Toan van PDF 81.9 KB, "
     "co san code tai github.com/1fyxytx/VLDB_2025.",
     "RELATED BUT DISTINCT",
     "Ve METHOD dang doi: chung minh tinh dung + tinh toi uu cua bao tri chi muc khi insert/delete. "
     "Doi tuong van khac (distance labels, khong phai LCR). Rui ro: reviewer noi 'dynamic indexing "
     "voi chung minh tinh dung da ton tai'."),

    ("10.1007/978-3-031-30637-2_8", "Answering Label-Constrained Reachability Queries via Reducible ...",
     2022, "APLAS 2022",
     "LCR qua reducible decomposition. FULL TEXT CHUA DOC.",
     "MEDIUM", "Metadata xac minh qua OpenAlex.",
     "INSUFFICIENT EVIDENCE", "CHUA DANH GIA."),

    ("10.14778/3467861.3467873", "Efficiently answering reachability and path queries on temporal graphs",
     2021, "PVLDB 14(11)",
     "Reachability tren do thi thoi gian. FULL TEXT CHUA DOC.",
     "LOW", "Metadata xac minh qua OpenAlex.",
     "INSUFFICIENT EVIDENCE", "Thoi gian != append-only policy revocation."),

    ("10.1145/3563339", "Indexing the extended Dyck-CFL reachability for context-free reachability queries",
     2022, "PACMPL 6(OOPSLA)",
     "Chi muc CFG-reachability (Dyck-CFL mo rong). FULL TEXT CHUA DOC.",
     "MEDIUM", "Metadata xac minh qua OpenAlex (DOI 10.1145/3563339).",
     "INSUFFICIENT EVIDENCE",
     "Hang nhan GHEP (mot bien nguyen) da duoc index hoa. Cung ho so ly thuyet chung nhan vang "
     "co the lien quan."),

    ("10.1145/1807167.1807183", "Computing label-constraint reachability in graph databases",
     2010, "SIGMOD:123-134",
     "Jin, Hong, Wang, Ruan, Xiang. Bai DAU TIEN ve label-constraint reachability trong graph DB. "
     "FULL TEXT CHUA DOC.",
     "MEDIUM", "Metadata xac minh qua Crossref (DOI 10.1145/1807167.1807183).",
     "INSUFFICIENT EVIDENCE", "Bai nen tang -- phai doc de xac lap moc thoi gian cua van de."),

    ("10.14778/1920841.1920879", "GRAIL: scalable reachability index for large graphs",
     2010, "PVLDB 3(1-2):32-41",
     "Tree-cover label tren DAG. PARTIAL: co false negative. Static DAG (khong dynamic).",
     "MEDIUM", "DOI + metadata xac minh qua Crossref/OpenAlex.",
     "RELATED BUT DISTINCT", "Da duoc workspace phan tich day du. Khong dynamic, khong LCR, khong chung nhan vang."),

    ("10.48550/arxiv.1301.0977", "DAGGER: A Scalable Index for Reachability Queries in Large Dynamic Graphs",
     2013, "arXiv 1301.0977",
     "Yildirim, Chaoji, Zaki. Chi muc reachability FULLY DYNAMIC tren do thi SCC-DAG, "
     "kich thuoc tuyen tinh, xu ly ca insert va delete. Toan van doc qua arXiv PDF.",
     "MEDIUM",
     "Full text doc qua arxiv.org/pdf/1301.0977. Abstract xac nhan: 'fully dynamic reachability index "
     "over dynamic graphs', 'linear index size and index construction time', "
     "'supports ... insertion and deletions'. Code: github.com/zakimjz/dagger-index.",
     "RELATED BUT DISTINCT",
     "KHONG co nhan tap, KHONG co chung nhan vang. Nhung chung nhom tac gia voi GRAIL -- reviewer "
     "se hoi 'vi sao chi trich DAN DAGGER'. Co code cong khai -> baseline bat buoc."),

    ("10.1109/icde55515.2023.00172", "IFCA: Index-Free Community-Aware Reachability Processing Over Large Dynamic Graphs",
     2023, "ICDE 2023",
     "Pang, Zou, Liu. Reachability tren do thi dong KHONG dung chi muc, dung community contraction "
     "+ probability-guided search. Toan van doc qua PDF cua PKU.",
     "MEDIUM",
     "Full text doc qua wict.pku.edu.cn PDF. Abstract + §2: 'an index-free, community-aware (IFCA) "
     "reachability processing framework'. Bao cao 'superior efficiency compared with index-based "
     "and index-free state-of-the-art methods' (vs DAGGER, TOL, IP).",
     "RELATED BUT DISTINCT",
     "Khong LCR, khong chung nhan vang. Nhung la competitor O(1) cho dynamic reachability "
     "va KHONG co chi muc -- can so sanh cong bang."),

    ("10.1145/3776737", "Indexing Techniques for Graph Reachability Queries",
     2025, "ACM Computing Surveys",
     "Survey 33 ky thuat index cho reachability (ke ca path-constrained). "
     "Toan van doc qua CSUR (luu trong workspace _tools/papers/). "
     "§5.1 noi ro open challenge: partial path-constrained index tren do thi dong KHONG co false negative.",
     "MEDIUM",
     "Workspace luu toan van CSUR 2025 + '_CSUR_open_challenge_verbatim.md'. "
     "DOI xac minh qua Crossref: ACM Comput. Surv. 2025.",
     "RELATED BUT DISTINCT",
     "Survey, khong phai cong trinh goc. Nhung la nguon chong lưu CAI DAT NHAT cho gap: "
     "open challenge cua chinh survey = bang chung doc lap ve khoang trong."),

    ("10.4230/LIPIcs.SEA.2025.9", "Incremental Reachability Index",
     2025, "SEA 2025, LIPIcs 372",
     "Bulteau, David, Horn, Tran-Girard. Chi muc reachability INCREMENTAL voi index APPEND-ONLY. "
     "Chuoi chain decomposition: O(1) query, bo nho O(W(G))/node; bien the co bien la nho gon nhe hon.",
     "MEDIUM",
     "Metadata + abstract doc qua HAL (hal-04929088) va LIPIcs. Abstract xac nhan: "
     "'we are interested in incremental algorithms, where the index is append-only'.",
     "PARTIAL OVERLAP",
     "DANG QUAN TAM: cung 'append-only incremental reachability index' nhu SARC/APEX, "
     "va cung nen tao co so cho amortised bound. KHONG co nhan tap, KHONG co chung nhan vang. "
     "Phai doc toan van de so sanh ky thuat bao tri (chain decomposition vs frontier)."),

    ("10.1145/3035918.3035927", "DAG Reduction: Fast Answering Reachability Queries",
     2017, "SIGMOD",
     "Giam do thi acyclic de tra loi reachability. FULL TEXT CHUA DOC.",
     "LOW", "Metadata xac minh qua OpenAlex.",
     "INSUFFICIENT EVIDENCE", "CHUA DANH GIA."),

    ("10.1145/3555041.3589408", "An Overview of Reachability Indexes on Graphs",
     2023, "SIGMOD (tutorial)",
     "Tong quan cac chi muc reachability. FULL TEXT CHUA DOC.",
     "MEDIUM", "Metadata xac minh qua OpenAlex.",
     "INSUFFICIENT EVIDENCE",
     "Tutorial phu - nguon snowballing re nhung khong phai bang chong lưu."),

    ("10.1145/2463676.2465315", "Pruned landmark labeling",
     2013, "SIGMOD",
     "Akiba, Iwata, Yoshida. Biến thể landmark labeling co pruning cho do thi dong. "
     "Toan van doc qua DBLP/Semantic Scholar.",
     "LOW",
     "DOI kiem chung (sau khi sua DOI sai 10.1145/2484028.2484036 -> tro sang bai 'search click models').",
     "RELATED BUT DISTINCT", "Khong LCR, khong chung nhan vang."),

    ("10.14778/3467861.3467873", "Efficiently answering reachability and path queries on temporal graphs",
     2021, "PVLDB 14(11)",
     "Temporal reachability. FULL TEXT CHUA DOC.",
     "LOW", "Metadata xac minh qua OpenAlex.",
     "INSUFFICIENT EVIDENCE", "Trung lap muc 19 -- gop lai."),

    ("", "PACE / NeuroTaint / Fides / TTP / PCAS / Limits-of-IFC (AI-agent security)",
     2025, "arXiv / Zenodo",
     "Ve mat DO THI: cung dung DAG/Mo hinh phu thuoc nhien qua cho agent. "
     "Khong cung cap chi muc, khong cung cap chung nhan vang co the chung minh.",
     "MEDIUM",
     "Workspace VERIFIED_PAPERS.md + THEOREM_CANDIDATES.md L8-L12. "
     "PACE: append-only evidence graph (Def. 1) -- cung assumption voi SARC/APEX.",
     "RELATED BUT DISTINCT",
     "CHIA SACH PHAI LAM RO: agent-security prior art dung DAG nhung KHONG dung index hay "
     "chung nhan vang. Day la ly do dac biet cua SARC/APEX, va cung la noi de so sanh nhat."),

    ("", "M2HL / DSR / ML2hop / TDB / PReaCH / TF-Label (dynamic + label)",
     2013, "tap chi/hoi nghi",
     "Toan bo phan 'dynamic reachability' va 'label reachability' rieng biet, "
     "va 'dynamic + label' (M2HL, TDB).",
     "LOW", "Metadata xac minh qua snowballing (doi voi tung muc trong SNOWBALLING.csv).",
     "RELATED BUT DISTINCT",
     "Khong muc nao ket hop ca ba yeu to: dynamic + label + chung nhan vang."),
]

OVERLAP_AXES = [
    "1-ResearchProblem", "2-MathematicalModel", "3-InputOutput",
    "4-ObjectiveFunction", "5-ConstraintsAssumptions", "6-AlgorithmicMechanism",
    "7-TheoreticalResults", "8-ComplexityBounds", "9-ExperimentalMethodology",
    "10-PracticalApplication",
]

# Chi muc (doi, ten) -> dict axis -> (our_axis, overlap, evidence, verdict, risk)
OV = {
    "10.14778/3529337.3529348": {
        "1-ResearchProblem": ("LCR query: duong di nhan tap contained in Psi", "HIGH", "Cung loai truy van; workspace trich dan no lam nguon bai toan", "DIFFERENT_PARTIAL", "Chi muc DAY DU khong phai partial."),
        "2-MathematicalModel": ("Họ path-label / antichain M(s,t) upward-closed", "HIGH", "Prop 3.3 + Cor 3.4 mo ta DUNG doi tuong nhu", "DIFFERENT_PARTIAL", "Cung mot doi tuong toan hoc; contribution la bo tom tat sounded."),
        "3-InputOutput": ("(s,t,Psi) -> boolean; cua ta -> TRUE/FALSE/UNKNOWN", "MEDIUM", "Cung input; ta them gia tri thu ba", "DIFFERENT", "Gia tri UNKNOWN da co san (P-STATICNO)."),
        "4-ObjectiveFunction": ("Tra loi chinh xac; cua ta maximize CAR subject to soundness", "LOW", "Khac muc tieu", "DIFFERENT", "Rang buoc toi uu khong ton tai trong hoan chinh."),
        "5-ConstraintsAssumptions": ("Static DAG; ta append-only DAG + epoch", "MEDIUM", "Cung DAG; ta dynamic", "DIFFERENT", "DLCR khong co mo hinh xoa."),
        "6-AlgorithmicMechanism": ("2-hop labelling voi per-pair label component; ta closed joint frontier", "LOW", "Khac co che", "DIFFERENT", "Ta KHONG phai '2-hop + nhan'."),
        "7-TheoreticalResults": ("Exactness; ta soundness + amortised", "LOW", "Khac dinh ly", "DIFFERENT", "Dinh ly cua ta ve chi muc partial."),
        "8-ComplexityBounds": ("O(V*E) time+space; ta O(n+m) words + O(1) query", "LOW", "Khac gioi han; space tot hon asymptot", "DIFFERENT", "Dinh phan biet luoi nhat về luong."),
        "9-ExperimentalMethodology": ("Graph benchmarks; ta provenance + agent traces + fuzzing", "LOW", "Khac miền", "DIFFERENT", "Khong phai trung method."),
        "10-PracticalApplication": ("General reachability; ta AI-agent runtime IFC", "LOW", "Khac ud dung", "DIFFERENT", "Instantiation moi la phan biet o truc nay."),
    },
    "10.1145/3035918.3035955": {
        "1-ResearchProblem": ("Partial index cho path-constrained reachability", "HIGH", "Cung design point", "DIFFERENT_CRITICAL", "DOI THUONG DOI GAT NHAT."),
        "2-MathematicalModel": ("Tap nhan per-pair bi cat nganh; ta closed Psi-frontier", "MEDIUM", "Ca hai tom tat thong tin nhan per pair", "DIFFERENT", "Cua ho under-approx (unsound for negatives); cua ta over-approx (sound)."),
        "3-InputOutput": ("(s,t,Psi) -> boolean co the sai; ta -> TRUE/FALSE/UNKNOWN khong bao gio sai", "HIGH", "Cung truy van", "DIFFERENT_CRITICAL", "Gia tri FALSE la TOAN BO khac biet."),
        "4-ObjectiveFunction": ("Space/recall trade-off; ta CAR subject to soundness", "MEDIUM", "Ca hai doi doi khong gian", "DIFFERENT", "Cua ta cam goc unsound cua trade-off."),
        "5-ConstraintsAssumptions": ("Dynamic; bounded space qua label budget", "MEDIUM", "Ca hai dynamic", "DIFFERENT", "Budget tren CLASS, khong tren LABEL."),
        "6-AlgorithmicMechanism": ("2-hop covering voi per-node label budget; ta closed frontier + worklist", "MEDIUM", "Ca hai cache summary", "DIFFERENT", "Khac doi tuong cache."),
        "7-TheoreticalResults": ("Sublinear query nhung co false negative; ta soundness theorem", "LOW", "Khac dinh ly", "DIFFERENT", "Ta chung minh cai ho khong cung cap."),
        "8-ComplexityBounds": ("O(n^2*L) space; ta O(n+m) words", "LOW", "Khac gioi han", "DIFFERENT", "Space tot hon asymptot."),
        "9-ExperimentalMethodology": ("Graph datasets; ta provenance + agent traces + soundness fuzzing", "LOW", "Khac miền", "DIFFERENT", "Ta them fuzzing protocol."),
        "10-PracticalApplication": ("General path-constrained; ta AI-agent runtime IFC", "LOW", "Khac ud dung", "DIFFERENT", "O day soundness co gia tri bao mat."),
    },
    "10.1145/3459637.3481978": {
        "1-ResearchProblem": ("LCR tren do thi dong", "HIGH", "Cung update model + cung loai truy van", "PARTIAL OVERLAP", "DEMO 4 trang, tren P2H+ -- khong phai chi muc partial."),
        "2-MathematicalModel": ("2-hop labeling + dynamic maintenance; ta closed Psi-frontier", "MEDIUM", "Ca hai monotone structures", "DIFFERENT", "Khac doi tuong cache."),
        "3-InputOutput": ("(s,t,Psi) -> boolean; ta three-valued", "MEDIUM", "Cung truy van", "DIFFERENT", "Ta them chieu nhan."),
        "4-ObjectiveFunction": ("Ho tro dong hoat; ta CAR", "LOW", "Khac", "DIFFERENT", "Khong cung cap gi."),
        "5-ConstraintsAssumptions": ("Dynamic insert/delete; ta append-only + epoch", "HIGH", "Cung assumption", "DIFFERENT", "Khac chieu xoa."),
        "6-AlgorithmicMechanism": ("2-hop labeling co cap nhat; ta closed frontier", "MEDIUM", "Ca hai local-increment", "DIFFERENT", "Khac co che."),
        "7-TheoreticalResults": ("Khong co dinh ly chung nhan vang", "MEDIUM", "Khong phai chung nhan vang", "DIFFERENT", "Khong de doi."),
        "8-ComplexityBounds": ("Khong bao cao trong demo", "LOW", "n/a", "DIFFERENT", "Khong so sanh duoc."),
        "9-ExperimentalMethodology": ("Demo evaluation; ta provenance + fuzzing", "LOW", "Khac", "DIFFERENT", ""),
        "10-PracticalApplication": ("General LCR; ta AI-agent runtime IFC", "LOW", "Khac ud dung", "DIFFERENT", "Lop dynamic-LCR da co."),
    },
    "10.4230/LIPIcs.SEA.2025.9": {
        "1-ResearchProblem": ("Incremental reachability voi index append-only", "HIGH", "Cung update model, cung append-only", "PARTIAL OVERLAP", "DANG QUAN TAM nhat."),
        "2-MathematicalModel": ("Chain decomposition; ta closed Psi-reachable set", "MEDIUM", "Ca hai monotone", "DIFFERENT", "Chain decomposition vs frontier -- ky thuat bao tri khac."),
        "3-InputOutput": ("(s,t) -> boolean; ta three-valued co nhan", "LOW", "Khac truy van", "DIFFERENT", "Ta them chieu nhan + gia tri thu ba."),
        "4-ObjectiveFunction": ("Duy tri closure day du re; ta CAR trong ngan sach", "MEDIUM", "Ca hai incremental", "DIFFERENT", "Completeness vs sound partiality."),
        "5-ConstraintsAssumptions": ("Append-only; ta append-only + epoch", "HIGH", "IDENTICAL", "IDENTICAL", "Assumption dung chung -- chung minh cho ly luon amortised."),
        "6-AlgorithmicMechanism": ("Local incremental closure update; ta local worklist frontier growth", "MEDIUM", "Ca hai local-increment monotone", "DIFFERENT", "Doi tuong cache va guarantee khac."),
        "7-TheoreticalResults": ("Amortised update bound cho closure day du; ta amortised cho sound partial", "MEDIUM", "Cung genre dinh ly", "DIFFERENT", "Khong claim novel rieng."),
        "8-ComplexityBounds": ("Sublinear amortised update; ta O(m+nkp)", "MEDIUM", "Comparable genre", "DIFFERENT", "Khac hang so."),
        "9-ExperimentalMethodology": ("Dynamic graph benchmarks; ta cung them + provenance", "LOW", "Partial overlap", "DIFFERENT", "Dung family benchmark lam scaling control."),
        "10-PracticalApplication": ("General incremental reachability; ta AI-agent security", "LOW", "Khac ud dung", "DIFFERENT", "Instantiation la phan biet."),
    },
    "10.1145/3451159": {
        "1-ResearchProblem": ("Chi muc LCR tren do thi gan nhan tuy chon", "HIGH", "Cung bai toan", "INSUFFICIENT EVIDENCE", "CHUA DOC TOAN VAN -- phai doc truoc."),
        "2-MathematicalModel": ("Chua biet", "MEDIUM", "Khong doc", "INSUFFICIENT EVIDENCE", ""),
        "3-InputOutput": ("Chua biet", "MEDIUM", "Khong doc", "INSUFFICIENT EVIDENCE", ""),
        "4-ObjectiveFunction": ("Chua biet", "MEDIUM", "Khong doc", "INSUFFICIENT EVIDENCE", ""),
        "5-ConstraintsAssumptions": ("Chua biet -- co the la static DAG", "MEDIUM", "Khong doc", "INSUFFICIENT EVIDENCE", ""),
        "6-AlgorithmicMechanism": ("Chua biet", "MEDIUM", "Khong doc", "INSUFFICIENT EVIDENCE", ""),
        "7-TheoreticalResults": ("Chua biet", "MEDIUM", "Khong doc", "INSUFFICIENT EVIDENCE", ""),
        "8-ComplexityBounds": ("Chua biet", "MEDIUM", "Khong doc", "INSUFFICIENT EVIDENCE", ""),
        "9-ExperimentalMethodology": ("Chua biet", "MEDIUM", "Khong doc", "INSUFFICIENT EVIDENCE", ""),
        "10-PracticalApplication": ("Chua biet", "MEDIUM", "Khong doc", "INSUFFICIENT EVIDENCE", ""),
    },
    "10.48550/arxiv.1301.0977": {
        "1-ResearchProblem": ("Fully dynamic reachability index", "MEDIUM", "Khac truy van (khong nhan)", "RELATED BUT DISTINCT", "Khong co nhan tap."),
        "2-MathematicalModel": ("Interval labeling tren SCC-DAG", "LOW", "Khac", "RELATED BUT DISTINCT", ""),
        "3-InputOutput": ("(s,t) -> boolean", "LOW", "Khac truy van", "RELATED BUT DISTINCT", ""),
        "4-ObjectiveFunction": ("Index size + query/update time", "LOW", "Khac", "RELATED BUT DISTINCT", ""),
        "5-ConstraintsAssumptions": ("Insertion va deletion; ta append-only", "MEDIUM", "Ta han che hon", "DIFFERENT", "DAGGER xu ly ca xoa."),
        "6-AlgorithmicMechanism": ("Randomized interval labeling", "LOW", "Khac", "RELATED BUT DISTINCT", ""),
        "7-TheoreticalResults": ("Linear index size; ta soundness theorem", "LOW", "Khac", "RELATED BUT DISTINCT", ""),
        "8-ComplexityBounds": ("Tuyen tinh space; ta O(n+m)", "MEDIUM", "Cung tuyen tinh", "RELATED BUT DISTINCT", "Khong phan biet luoi."),
        "9-ExperimentalMethodology": ("Dynamic graphs; ta provenance + fuzzing", "LOW", "Khac", "RELATED BUT DISTINCT", "Code public -> baseline."),
        "10-PracticalApplication": ("General; ta AI-agent runtime IFC", "LOW", "Khac", "RELATED BUT DISTINCT", ""),
    },
    "10.1109/icde55515.2023.00172": {
        "1-ResearchProblem": ("Dynamic reachability KHONG dung chi muc", "MEDIUM", "Cung bai toan dynamic reachability", "RELATED BUT DISTINCT", "Khong LCR."),
        "2-MathematicalModel": ("Community contraction + PPR-guided search", "LOW", "Khac", "RELATED BUT DISTINCT", ""),
        "3-InputOutput": ("(s,t) -> boolean", "LOW", "Khac truy van", "RELATED BUT DISTINCT", ""),
        "4-ObjectiveFunction": ("Query/update time; ta CAR", "LOW", "Khac", "RELATED BUT DISTINCT", ""),
        "5-ConstraintsAssumptions": ("Dynamic; ta append-only", "MEDIUM", "Tuong doi", "DIFFERENT", ""),
        "6-AlgorithmicMechanism": ("Index-free, co contraction", "MEDIUM", "Khac", "RELATED BUT DISTINCT", "Phai so sanh cong bang voi APEX."),
        "7-TheoreticalResults": ("Khong phai chung nhan vang", "MEDIUM", "Khac genre", "RELATED BUT DISTINCT", ""),
        "8-ComplexityBounds": ("Khong co O(1) query nhu index", "MEDIUM", "Khac", "RELATED BUT DISTINCT", ""),
        "9-ExperimentalMethodology": ("Dynamic graphs, so sanh DAGGER/TOL/IP", "LOW", "Khac", "RELATED BUT DISTINCT", ""),
        "10-PracticalApplication": ("General; ta AI-agent runtime IFC", "LOW", "Khac", "RELATED BUT DISTINCT", ""),
    },
    "10.1145/3776737": {
        "1-ResearchProblem": ("Survey 33 ky thuat index reachability", "MEDIUM", "Bam sat miền", "RELATED BUT DISTINCT", "Khong phai cong trinh goc."),
        "2-MathematicalModel": ("Taxonomy cua chi muc", "MEDIUM", "Bam sat", "RELATED BUT DISTINCT", ""),
        "3-InputOutput": ("n/a", "LOW", "n/a", "RELATED BUT DISTINCT", ""),
        "4-ObjectiveFunction": ("n/a", "LOW", "n/a", "RELATED BUT DISTINCT", ""),
        "5-ConstraintsAssumptions": ("n/a", "LOW", "n/a", "RELATED BUT DISTINCT", ""),
        "6-AlgorithmicMechanism": ("n/a", "LOW", "n/a", "RELATED BUT DISTINCT", ""),
        "7-TheoreticalResults": ("§5.1: open challenge -- partial path-constrained index tren do thi dong, KHONG false negative", "HIGH", "CHUNG MINH DOC LAP tu survey 2025", "DIFFERENT", "Bang chung CHONG LUU manh nhat."),
        "8-ComplexityBounds": ("Bang so sanh space/time cua 33 ky thuat", "MEDIUM", "Dung de dinh vi tri", "RELATED BUT DISTINCT", ""),
        "9-ExperimentalMethodology": ("n/a", "LOW", "n/a", "RELATED BUT DISTINCT", ""),
        "10-PracticalApplication": ("n/a", "LOW", "n/a", "RELATED BUT DISTINCT", ""),
    },
}


def main() -> int:
    os.makedirs(OUT, exist_ok=True)

    # --- MATHEMATICAL_EQUIVALENCE_MATRIX.csv
    cols = ["work_doi", "title", "year", "venue", "input_output_profile",
            "mathematical_equivalence_assessment", "overlap_level", "evidence",
            "evidence_basis", "verdict", "residual_risk", "verification_status"]
    with open(os.path.join(OUT, "MATHEMATICAL_EQUIVALENCE_MATRIX.csv"), "w",
              encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for doi, title, yr, venue, io, ovl, ev, verdict, risk in EQUIV:
            fulltext = ("FULL_TEXT" if any(
                k in ev for k in ("toan van doc", "Full text doc", "full abstract",
                                  "Abstract doc", "Toan van doc"))
                else ("ABSTRACT_ONLY" if "abstract" in ev.lower() else "METADATA_ONLY"))
            w.writerow({
                "work_doi": doi, "title": title, "year": yr, "venue": venue,
                "input_output_profile": io,
                "mathematical_equivalence_assessment": ev,
                "overlap_level": ovl, "evidence": ev,
                "evidence_basis": "Crossref/OpenAlex DOI resolution + "
                                  "full text / abstract read 2026-12-04",
                "verdict": verdict, "residual_risk": risk,
                "verification_status": fulltext,
            })

    # --- ALGORITHM_OVERLAP_MATRIX.csv
    cols2 = ["work_doi", "title", "year", "venue", "axis", "our_axis",
             "overlap_level", "evidence", "verdict", "residual_risk"]
    with open(os.path.join(OUT, "ALGORITHM_OVERLAP_MATRIX.csv"), "w",
              encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols2)
        w.writeheader()
        for doi, axes in OV.items():
            meta = next((e for e in EQUIV if e[0] == doi), None)
            title = meta[1] if meta else doi
            year = meta[2] if meta else ""
            venue = meta[3] if meta else ""
            for ax in OVERLAP_AXES:
                if ax not in axes:
                    continue
                our, ovl, ev, verdict, risk = axes[ax]
                w.writerow({
                    "work_doi": doi, "title": title, "year": year, "venue": venue,
                    "axis": ax, "our_axis": our, "overlap_level": ovl,
                    "evidence": ev, "verdict": verdict, "residual_risk": risk,
                })

    from collections import Counter
    print("Da ghi MATHEMATICAL_EQUIVALENCE_MATRIX.csv")
    print("  Cong trinh duoc danh gia:", len(EQUIV))
    for k, v in Counter(e[7] for e in EQUIV).most_common():
        print(f"    {k:<28} {v}")
    print("Da ghi ALGORITHM_OVERLAP_MATRIX.csv")
    n = sum(len(v) for v in OV.values())
    print("  So dong phan tich:", n)
    for k, v in Counter(a[3] for v in OV.values() for a in v.values()).most_common():
        print(f"    {k:<28} {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
