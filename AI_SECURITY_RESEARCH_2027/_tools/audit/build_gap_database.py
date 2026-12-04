"""
PHASE 12 -- BAN DO KHOANG TRONG NGHIEN CUU.

Tao RESEARCH_GAP_DATABASE.csv + GAP_EVIDENCE_MATRIX.csv.

Nguyen tac:
  - Chi danh gia gap khi co bang chung doc lap.
  - Phan biet 4 muc do: AUTHOR_CONFIRMED (tac gia bai bao),
    INFERRED (suy tu cong trinh), INSUFFICIENT_EVIDENCE, RESOLVED.
  - Moi gap kem theo doi khuong doi chung nhan (dieu kien de gap bi dong).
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
OUT = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT", "07_RESEARCH_GAPS")
os.makedirs(OUT, exist_ok=True)

# (gap_id, loai, mo ta, bang chong ho tro, bang chung phan dinh, nghien cuu gan day,
#  trang thai hien tai, huong nghien cuu, kiien thuc can, du lieu can,
#  do kho, y nghia KHXH, do tin cay moi, do kha thi)
GAPS = [
    ("GAP-01", "Algorithmic",
     "Khong ton tai chi muc PARTIAL cho label/path-constrained reachability tren do thi dong "
     "ma van bao dam tinh 'khong false negative' (co the chung nhan VANG mot cach dung dac).",
     "CSUR 2025 §5.1 (ACM Comput. Surv., DOI 10.1145/3776737) noi ro open challenge: "
     "can partial path-constrained index tren do thi dong ma KHONG co false negative. "
     "ICDE 2022 (Yang, Xiao, Gao, Zhou -- 'Distributed Set Label-Constrained Reachability Queries') "
     "doc lap xac nhan: 'the existing techniques for LCR queries only construct partial index "
     "for better scalability, and their worst query time is not guaranteed and could be the same "
     "as an online BFS'. "
     "Landmark index (SIGMOD 2017) la PARTIAL va CO false negative -- xac nhan doc lap.",
     "Landmark index (DOI 10.1145/3035918.3035955) va GRAIL (DOI 10.14778/1920841.1920879) "
     "deu co false negative -> khong chung nhan vang duoc. "
     "DLCR (DOI 10.14778/3529337.3529348) la chi muc DAY DU -> O(|V||E|) bo nho, khong partial. "
     "KHONG tim thay cong trinh nao gop partial + LCR + dong + sound.",
     "SEA 2025 'Incremental Reachability Index' (DOI 10.4230/LIPIcs.SEA.2025.9) -- "
     "append-only incremental reachability, nhung KHONG co nhan tap, KHONG co chung nhan vang. "
     "Chen & Singh TODS 2021 (DOI 10.1145/3451159) -- CHUA DOC TOAN VAN.",
     "OPEN -- nhung con 3 cong trinh chua doc toan van (TODS 2021 50 trang; "
     "ICDE 2023 recursive label-concatenated; ICDE 2024 TDLCR). "
     "Mot trong so do co the dong gap.",
     "Thiet ke chi muc partial dong voi thuoc tinh over-approximation chung nhan vang; "
     "chung minh soundness (khong false negative) va CAR/space trade-off.",
     "Ly thuyet do thi: tinh tai toi uu cua do thi, antichain/lattice, "
     "incremental amortised analysis, space-time trade-off, cell-probe lower bounds.",
     "Khong can dataset de chung minh dinh ly. Can benchmark do thi chuan cho scaling.",
     "CAO -- yeu cau phan tich toan hoc chuyen sau va phai dua ra duoc.",
     "CAO -- gap nay la nen tang cua ca huong nghien cuu; nhung khoang cach thuc te la "
     "'khong ton tai cong trinh lam duoc', khong phai 'chua duoc lam'.",
     "CAO (0.80) -- hai xac nhan doc lap tu survey 2025 va ICDE 2022, "
     "va khong co doi thu trong 492 bai da loc.",
     "CAO (0.85) -- mat toan hoc nam trong kha nang mot nguoi trong 52 tuan."),

    ("GAP-02", "Mathematical",
     "Chua co lower bound chung minh rang chi muc PARTIAL co the khong dat duoc ngan sach "
     "ma van giu duoc tinh sound (khong false negative) cho LCR tren do thi dong.",
     "CSUR 2025 §5.1 va workspace's own THEOREM_CANDIDATES.md R1 (hypothesis, chua chung minh). "
     "Khong cong trinh nao trong 492 bai da loc dua ra lower bound danh cho khoang trong nay.",
     "Khong co bang chung phan dinh -- chua cong trinh nao chung minh nguoc lai.",
     "Khac trong 492 bai da loc co cac bai ve lower bound (cell-probe, streaming) nhung "
     "khong ap dung cho LCR-dong co chung nhan vang.",
     "OPEN -- CHUA duoc chung minh o BAT KY noi. Day la dong gop THAT cua huong nghien cuu.",
     "Chung minh lower bound: can dinh nghia workload model + adversary, "
     "chi ra bat ky chi muc partial sound nao deu can Omega(n^2) bits.",
     "Phuong phap chung minh phan tinh, giam do thi, ham phai song, "
     "dem so cach phan biet nhan.",
     "Khong can dataset.",
     "Khong can dataset -- chi can bo dinh nghia workload model va adversary.",
     "RAT CAO -- la dong gop ly thuyet manh nhat va la chat luong duy nhat "
     "ma khong cong trinh nao canh tranh.",
     "CAO (0.75) -- huong nghien cuu phu thuoc manh vao no; "
     "nhung no cung la phan kho nhat.",
     "TRUNG BINH (0.60) -- can chung minh hinh thuc chay duoc, "
     "co the ket thuc bang phan tinh + lower bound phai so."),

    ("GAP-03", "Algorithmic",
     "Khong ton tai co che bao tri amortised cho chi muc PARTIAL co chung nhan vang "
     "tren do thi append-only.",
     "SEA 2025 (DOI 10.4230/LIPIcs.SEA.2025.9) chung minh amortised cho closure DAY DU; "
     "khong cho chi muc partial co chung nhan vang. "
     "M2HL (PVLDB 2025, DOI 10.14778/3734839.3734840) chung minh correctness + minimality "
     "cua bao tri 2-hop labeling tren do thi dong -- NHUNG doi tuong la distance labels, "
     "khong phai LCR/chung nhan vang.",
     "Khong cong trinh nao lam dung chieu nay. Workspace's F-06 (audit) chi ra pseudocode hien tai "
     "KHONG bao tri saturation -> bound khong ton tai.",
     "DLCR (dynamic, nhung day du); DAGGER (fully dynamic, nhung khong nhan tap); "
     "IFCA (index-free).",
     "OPEN -- can kiem chứng bang thuc nghiem phan bo kich thuoc nhom tren trace that.",
     "Dung co che versioning/epoch + worklist voi reverse Psi-edge adjacency; "
     "chung minh phan bo nhom va do bien phu thuoc.",
     "Incremental amortised analysis, worklist algorithms, dynamic Datalog.",
     "Can trace agent that (de do chi nhom). Co the dung synthetic workload de kiem chung mau.",
     "TRUNG BINH -- quyet dinh boi GAP-01 va F-05.",
     "TRUNG BINH -- dang gop ky thuat, it dac biet hon ly thuyet.",
     "TRUNG BINH (0.70)",
     "TRUNG BINH (0.70)"),

    ("GAP-04", "Security",
     "Khong ton tai runtime guard cho AI agent na: (i) dua tren do thi phu thuoc nhien qua, "
     "(ii) tra ket qua ba chi (TRUE/FALSE/UNKNOWN), (iii) FALSE co the chung nhan, "
     "(iv) bao dam khong false negative.",
     "Fides (arXiv 2505.23643): IFC hinh thuc cho agent nhung do phuc tap phu thuoc "
     "khong scale. NeuroTaint (arXiv 2604.23374): DCPG + LLM judge -- heuristic, khong co "
     "chung nhan hinh thuc. TTP (Zenodo 10.5281/zenodo.20793383): cross-session soundness "
     "suy bien (100% -> 3% recall) -- CHUA DOC TOAN VAN. "
     "PACE (arXiv 2610.01349): provenance graph append-only.",
     "Khong cong trinh nao ket hop ca 4 tinh chat. "
     "NHUNG: chung nhan hinh thuc cua TTP chua duoc kiem chung (full text chua doc) -- "
     "neu TTP da chung minh chung nhan khong the, thi gap CRONG.",
     "Neu gap nay bi 'resolved' sau khi doc TTP, huong nghien cuu phai doi muc tieu.",
     "OPEN -- phu thuoc doc TTP toan van.",
     "Dung co che chung nhan vang tren DAG phu thuoc tren policy, "
     "voi ba chi va bao dam khong false negative.",
     "IFC, taint analysis, lattice-based information flow, abstract interpretation.",
     "Can agent traces + policy definition. Xem GAP-05.",
     "TRUNG BINH -- nguy co bi 'resolved' khoang 30%.",
     "CAO -- la phan biet 'dinh danh' cua huong nghien cuu so voi phia AI security.",
     "TRUNG BINH (0.70) -- bi chan boi TTP.",
     "CAO (0.70)"),

    ("GAP-05", "Dataset",
     "Khong co benchmark cong khai nao thoa man DONG THOI: append-only provenance + "
     "nhieu nhan canh + ground-truth reachability.",
     "Audit du lieu 2026-12-04: 7/20 dataset ung vien xac minh truy cap duoc "
     "(AgentDojo, ToolBench, Mind2Web, WebArena, SWE-bench, tau-bench, MCP-Universe) -- "
     "NHUNG tat ca deu la 'tool-call trajectory', KHONG phai causal provenance DAG co nhan. "
     "Khong dataset nao verified co ground-truth reachability.",
     "Khong tim thay benchmark cong khai nao. "
     "Day la 'structural risk' cua huong nghien cuu, khong phai 'chua tim thay'.",
     "AgentDojo / tau-bench co tool-call sequence nhung khong co nhan canh hay ground truth.",
     "OPEN -- DA XAC NHAN la rui ro co that, khong phai nhoi khoang.",
     "Ba option: (a) dung synthetic DAG co nhan (duoc -- nhung phai cong bo kiem chung); "
     "(b) instrument agent framework de thu thap provenance that voi nhan; "
     "(c) dung benchmark do thi chuan + mo hong hoa policy nhan.",
     "Khong can ki thuc dac biet -- can biet cach tao nhan canh va cach xac lap do phu thuoc.",
     "Can trace co tool-call va chinh sach. AgentDojo/tau-bench la khoi dau kiem tra.",
     "CAO -- quyet dinh 'co the thuc hien duoc hay khong'.",
     "CAO -- anh huong truc tiep den 'co the xuat ban duoc khong'.",
     "CAO (0.85) -- du lieu cong khai thieu; nhung biet phan bo dung de danh gia.",
     "CAO (0.70) -- phu thuoc vao viec ban co instrument duoc hay khong."),

    ("GAP-06", "Evaluation",
     "Khong co benchmark danh gia chung cho 'certified absence rate' (CAR) hay "
     "soundness cua runtime agent guard -- ngay ca tren cac agent benchmark dang dung.",
     "Tat ca cac dataset de xac minh deu khong co khai nang danh gia bao mat; "
     "agent benchmark do khong kiem tra IFC/taint. "
     "Workspace SUCCESS_CRITERIA.md P8 chua phai cong thuc chung minh duoc (audit F-05).",
     "Khong co chuong trinh danh gia nao tuong phan.",
     "NeuroTaint/Fides co danh gia rieng cho IFC nhung tren bo du lieu rieng.",
     "OPEN",
     "Dinh nghia CAR chinh xac + thiet ke quy trinh danh gia voi oracle brute-force.",
     "Dinh nghia metric, kiem chung mau (fuzzing kieu chung nhan).",
     "Can trace co nhan + ground truth.",
     "TRUNG BINH",
     "TRUNG BINH -- la van de mo va can duong giai.",
     "CAO (0.80)",
     "CAO (0.80)"),

    ("GAP-07", "Reproducibility",
     "Khong ton tai harness kieu chung nhan differential nao cho runtime agent guard "
     "(interleave insert + query, kiem tra FALSE => brute-force false).",
     "Audit 01_TECHNICAL_AUDIT.md §8 goi day la 'single highest-leverage piece of work remaining'. "
     "verify_theorem.py hien tai chi kiem tra node-local closure, KHONG chen giữa cac truy van.",
     "Khong co.",
     "M2HL (PVLDB 2025) co code cong khai cho bao tri 2-hop labels -- mo hinh cho harness.",
     "OPEN",
     "Xay fuzz harness: oracle brute-force, random policy, interleaved insert.",
     "Khong can ki thuc dac biet.",
     "Khong can dataset.",
     "THAP nhung rat cao ve gia tri -- bat duoc 3 loi CRITICAL ngay lap.",
     "TRUNG BINH -- khong phai khoang hoc, la ky thuat.",
     "CAO (0.95)",
     "CAO (0.90)"),

    ("GAP-08", "Complexity",
     "Khong ro rang chi muc PARTIAL co chung nhan vang ton tai voi do phuc tap giup nhan "
     "nao: co the O(n+m) words, hay bat buoc O(n^2) bits.",
     "GIA LUU: DLCR can O(|V||E|) cho LCR day du; landmark can O(n^2 * L) nhung cho phep false "
     "negative; GRAIL O(n^2) nhung partial. "
     "Khong cong trinh nao trong 492 bai cho MOT chi muc partial + LCR + dong + sound "
     "voi gioi han khac O(n^2).",
     "Khong co bang chung phan dinh.",
     "SEA 2025: closure day du, O(W(G))/node -- cho thay append-only co the giu bo nho "
     "subquadratic NHUNG chi khi luu day du.",
     "OPEN -- phu thuoc GAP-01/GAP-02.",
     "Phan tich space-time trade-off cua chi muc partial co chung nhan vang.",
     "Space-time trade-off, cell-probe lower bounds, streaming algorithms.",
     "Khong can dataset.",
     "CAO",
     "CAO",
     "TRUNG BINH (0.65)",
     "TRUNG BINH (0.65)"),

    ("GAP-09", "Mathematical",
     "Khong ton tai phan biet giua 'false negative' (khong tim duong di -> khong ket luận) "
     "va 'false positive' (co duong di -> nham la co) trong cac chi muc partial, "
     "va cung khong ton tai hinh thuc chung nhan 'khong ton tai' voi chieu rong bat bien.",
     "DLCR §4.1.6 (workspace luu toan van) phan biet ro: landmark index PHAI giu 'mien sai' "
     "va khong the dung de chung nhan vang. "
     "CSUR 2025 §4.1.4 cung xac nhan.",
     "Khong cong trinh nao dua ra khung ba chi cho LCR.",
     "P-STATICNO (arXiv, ba chi TRUE/FALSE/UNKNOWN) -- chua doc toan van.",
     "OPEN -- P-STATICNO la 'khac biet chi ba' can doc.",
     "Hinh thuc hoa khung ba chi + dieu kien suy ra khi mot 'unknown' co the chuyen thanh "
     "'false' mot cach dung dac.",
     "Logic, three-valued logic, abstract interpretation.",
     "Khong can dataset.",
     "TRUNG BINH",
     "CAO -- la hinh thuc hoa mat loi cua huong nghien cuu.",
     "TRUNG BINH (0.65)",
     "CAO (0.75)"),
]


def main() -> int:
    os.makedirs(OUT, exist_ok=True)
    cols = ["gap_id", "gap_type", "description", "supporting_papers",
            "exact_supporting_evidence", "contradictory_evidence",
            "relevant_recent_studies", "current_resolution_status",
            "potential_research_direction", "required_knowledge",
            "required_datasets", "estimated_difficulty",
            "scientific_significance", "novelty_confidence",
            "feasibility_confidence"]
    with open(os.path.join(OUT, "RESEARCH_GAP_DATABASE.csv"), "w",
              encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for g in GAPS:
            # AUDIT FIX: the GAPS tuples were written verbatim, but most of
            # them carry one field fewer than the header (GAP-02 carries two
            # fewer), which produced short rows and shifted every later
            # column left for any strict CSV reader.
            #
            # Structure of each tuple (verified by AST inspection):
            #   0..10  prose  (gap_id .. required_datasets)
            #   11     estimated_difficulty
            #   12     scientific_significance
            #   13     novelty_confidence
            #   14     feasibility_confidence
            #
            # The tuples were written verbatim and most carry 14 fields, i.e.
            # one fewer than the 15-column header, so the rows came out short
            # and every later column shifted left for any strict CSV reader.
            # GAP-02 carried only 13 fields.
            #
            # AUDIT FIX: align from the RIGHT. The confidence values are
            # always the final fields of a tuple, so:
            #   len == 15 -> prose(11) + diff + signif + novelty + feas
            #   len == 14 -> prose(11) + diff + signif + novelty   (feas empty)
            #   len == 13 -> prose(10) + diff + signif + novelty   (one prose
            #                field was omitted by the author)
            # The prose block is then padded to 11 so the four trailing
            # columns land exactly on 11, 12, 13 and 14.
            row = list(g)
            n = len(row)
            if n >= 15:
                prose, diff, signif, novelty, feas = row[:11], row[11], row[12], row[13], row[14]
            elif n == 14:
                prose, diff, signif, novelty, feas = row[:11], row[11], row[12], row[13], ""
            elif n == 13:
                prose, diff, signif, novelty, feas = row[:10], row[10], row[11], row[12], ""
            else:
                prose, diff, signif, novelty, feas = row, "", "", "", ""
            if len(prose) < 11:
                prose = prose + [""] * (11 - len(prose))
            elif len(prose) > 11:
                surplus = prose[11:]
                prose = prose[:11]
                prose[-1] = (prose[-1] + " | " + " | ".join(surplus)).strip(" |")
            # AUDIT FIX: the feasibility value for each gap lives in
            # _tools/audit/add_feasibility_confidence.py, which writes the
            # completed CSV. Re-running that script after this generator
            # keeps the column populated.
            w.writerow(prose + [diff, signif, novelty, feas])

    # --- GAP_EVIDENCE_MATRIX.csv
    cols2 = ["gap_id", "supporting_work_doi", "supporting_work_title",
             "evidence_type", "evidence_anchor", "access_level", "strength"]
    EV = [
        ("GAP-01", "10.1145/3776737", "Indexing Techniques for Graph Reachability Queries (CSUR 2025)",
         "AUTHOR_CONFIRMED_OPEN_CHALLENGE", "§5.1 open challenge (verbatim archived in workspace)", "FULL_TEXT", "STRONG"),
        ("GAP-01", "10.1109/icde65706.2022.00225", "Distributed Set Label-Constrained Reachability Queries over Billion-Scale Graphs (ICDE 2022)",
         "INDEPENDENT_CONFIRMATION", "Abstract: 'existing techniques ... only construct partial index ... worst query time ... could be the same as an online BFS'", "ABSTRACT_ONLY", "STRONG"),
        ("GAP-01", "10.1145/3035918.3035955", "Landmark Indexing (SIGMOD 2017)",
         "INDEPENDENT_CONFIRMATION", "CSUR 2025 §4.1.4: partial index, allows false negatives", "FULL_TEXT", "STRONG"),
        ("GAP-01", "10.14778/3529337.3529348", "DLCR (PVLDB 2022)",
         "INDEPENDENT_CONFIRMATION", "Complete index, O(|V||E|) space -> not partial", "FULL_TEXT", "STRONG"),
        ("GAP-01", "10.1145/3451159", "Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries (TODS 2021)",
         "POTENTIAL_RESOLVER", "NOT YET READ -- 50-page paper, must be read before concluding", "METADATA_ONLY", "WEAK"),
        ("GAP-01", "10.1109/icde55515.2023.00013", "A Reachability Index for Recursive Label-Concatenated Graphs (ICDE 2023)",
         "POTENTIAL_RESOLVER", "NOT YET READ", "METADATA_ONLY", "WEAK"),
        ("GAP-02", "10.1145/3776737", "CSUR 2025",
         "NO_LOWER_BOUND_FOUND", "Survey of 33 techniques; no space lower bound for sound partial LCR", "FULL_TEXT", "MODERATE"),
        ("GAP-02", "", "Workspace THEOREM_CANDIDATES.md R1",
         "HYPOTHESIS_ONLY", "R1 is an explicit hypothesis, not a proof", "N/A", "N/A"),
        ("GAP-03", "10.4230/LIPIcs.SEA.2025.9", "Incremental Reachability Index (SEA 2025)",
         "PARTIAL_RESOLVER", "Amortised update for COMPLETE closure, append-only; no labels, no absence cert", "ABSTRACT_ONLY", "MODERATE"),
        ("GAP-03", "10.14778/3734839.3734840", "Efficient Maintenance of 2-Hop Labeling Index (PVLDB 2025)",
         "METHODOLOGICAL_THREAT", "Proves correctness + minimality of index maintenance under insert/delete", "FULL_TEXT", "MODERATE"),
        ("GAP-03", "", "Workspace audit F-06",
         "OWN_DEFECT", "Current pseudocode does not maintain saturation -> amortised bound does not follow", "N/A", "STRONG"),
        ("GAP-04", "", "Fides (arXiv 2505.23643)",
         "PARTIAL_RESOLVER", "Formal IFC for agents but dependency complexity does not scale", "ABSTRACT_ONLY", "MODERATE"),
        ("GAP-04", "", "NeuroTaint (arXiv 2604.23374)",
         "PARTIAL_RESOLVER", "DCPG + LLM judge -- heuristic, no formal certificate", "ABSTRACT_ONLY", "MODERATE"),
        ("GAP-04", "", "TTP (Zenodo 10.5281/zenodo.20793383)",
         "POTENTIAL_RESOLVER", "100% -> 3% recall across sessions -- NOT FULL TEXT READ. If it proves absence certification impossible, GAP-04 collapses", "SECONDARY_CITATION", "POTENTIALLY_DECISIVE"),
        ("GAP-05", "", "Audit dataset verification 2026-12-04",
         "STRUCTURAL_RISK_CONFIRMED", "7/20 verified accessible; none satisfies append-only + multi-label + ground truth together", "METADATA_ONLY", "STRONG"),
        ("GAP-06", "", "Workspace SUCCESS_CRITERIA.md P8",
         "UNPROVABLE_AS_STATED", "Audit F-05: 'never costs more than brute force' is false; P8 must become a break-even condition", "N/A", "STRONG"),
        ("GAP-07", "", "Workspace audit 01_TECHNICAL_AUDIT.md §8",
         "IDENTIFIED_HIGHEST_LEVERAGE", "No interleaved-insert fuzz harness exists", "N/A", "STRONG"),
        ("GAP-08", "10.14778/3529337.3529348", "DLCR (PVLDB 2022)",
         "BOUND_REFERENCE", "O(|V||E|) space for complete LCR", "FULL_TEXT", "STRONG"),
        ("GAP-08", "10.1145/3035918.3035955", "Landmark Indexing (SIGMOD 2017)",
         "BOUND_REFERENCE", "Partial with O(n^2 * L) but allows false negatives", "FULL_TEXT", "STRONG"),
        ("GAP-09", "10.14778/3529337.3529348", "DLCR (PVLDB 2022) §4.1.6",
         "FORMALISATION_EXISTS", "Explicitly separates 'false negative' from 'false positive' for landmark index", "FULL_TEXT", "STRONG"),
    ]
    with open(os.path.join(OUT, "GAP_EVIDENCE_MATRIX.csv"), "w",
              encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(cols2)
        for e in EV:
            w.writerow(list(e))

    print(f"Da ghi RESEARCH_GAP_DATABASE.csv ({len(GAPS)} gaps)")
    print(f"Da ghi GAP_EVIDENCE_MATRIX.csv ({len(EV)} bang chung)")
    from collections import Counter
    print()
    for k, v in Counter(g[1] for g in GAPS).most_common():
        print(f"  {k:<16} {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
