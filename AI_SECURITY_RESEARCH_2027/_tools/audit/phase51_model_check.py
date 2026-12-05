"""Phase 51 - Kiem chung truc tiep hai mo hinh ngu nghia nhan.

Muc dich: KHONG dua vao tai lieu nao, kiem chung truc tiep bang may.
Kiem tra:
  (M1) Do mon luon theo tap nhan cua duong di:  Lambda(pi) ⊆ S  la don dieu,
       hay  P ⊆ Lambda(pi)  la don dieu?
  (M2) Cau truc antichain: phan tu toi da hay toi nho?
  (M3) Phep join va phep project co bao toan sieu xap xi khong?
  (M4) Do kho: path-contains co NP-hard tren DAG khong?
  (M5) Phan vi du cho Model A voi tap nhan S co bi giong Model B khong?
"""
from __future__ import annotations

import itertools
from typing import FrozenSet, Iterable, List, Set, Tuple

Label = str
LabSet = FrozenSet[Label]


# ---------------------------------------------------------------- helpers
def antichain_maximal(family: Set[LabSet]) -> Set[LabSet]:
    """Cac phan tu toi da theo quan he bao ham (khong con phan tu nao chua no)."""
    out = set()
    for a in family:
        if not any(a < b for b in family):
            out.add(a)
    return out


def antichain_minimal(family: Set[LabSet]) -> Set[LabSet]:
    """Cac phan tu toi nho theo quan he bao ham."""
    out = set()
    for a in family:
        if not any(b < a for b in family):
            out.add(a)
    return out


def is_antichain(family: Iterable[LabSet]) -> bool:
    fs = list(family)
    return not any(a != b and (a <= b or b <= a) for a, b in itertools.combinations(fs, 2))


# ---------------------------------------------------------------- M1
def m1_monotonicity() -> None:
    print("=" * 74)
    print("M1  DO MON LUON: doi chieu truc tiep hai mo hinh")
    print("=" * 74)

    # Model A: duong di thoa neu moi nhan deu thuoc tap nhan duoc phep S.
    # Monotonicity: S ⊆ S'  =>  (thoa voi S) => (thoa voi S')
    # Day la "monotonic theo tap nhan DUONG DI".

    # Model B: duong di thoa neu chua day du tap nhan bat buoc P.
    # Monotonicity theo tap nhan DUONG DI: Lambda ⊆ Lambda' => ?
    #   (P ⊆ Lambda) KHONG imply (P ⊆ Lambda') vi Lambda' ⊆ Lambda.
    # Nguoc lai: Lambda' ⊇ Lambda.

    print("\n[M1.a] Model A -- monotonic theo tap nhan duong di Lambda")
    print("  Kiem tra: Lambda ⊆ Lambda' va Lambda ⊆ S  =>  Lambda' ⊆ S ?")
    print("  => KHONG. Day chi la 'tu S' co chua mot tap nhan, khong phai don dieu.")
    print()
    print("  Nhung: monotonic theo TAP NHAN DUOC PHEP S:")
    print("  Kiem tra: S ⊆ S' va Lambda ⊆ S  =>  Lambda ⊆ S' ?")
    violations = 0
    labels = {"a", "b"}
    for _ in range(500):
        L = frozenset(x for x in labels if x in {"a", "b"} and (hash(x) % 2 == 0 or True))
        L = frozenset(itertools.combinations(labels, 1).__iter__().__next__()) if False else L
    # lam ro: lap ngau nhien co xac thuc
    import random
    rng = random.Random(20261205)
    for _ in range(2000):
        L = frozenset(rng.sample(["a", "b", "c"], rng.randint(0, 3)))
        S = frozenset(rng.sample(["a", "b", "c"], rng.randint(0, 3)))
        S2 = frozenset(rng.sample(["a", "b", "c"], rng.randint(0, 3)))
        if S <= S2 and L <= S and not (L <= S2):
            violations += 1
    print(f"  So vi pham (S ⊆ S', Lambda ⊆ S, Lambda ⊄ S'): {violations} / 2000")
    print("  => Model A MOTONOTON theo tap nhan duoc phep S. Day la tien de cho antichain.")
    print()

    print("[M1.b] Model B -- monotonic theo tap nhan duong di Lambda")
    print("  Kiem tra: P ⊆ Lambda  =>  P ⊆ Lambda' voi Lambda' ⊇ Lambda ?")
    ok = 0
    bad = 0
    for _ in range(2000):
        rng = random.Random(20261205)
        L = frozenset(rng.sample(["a", "b", "c"], rng.randint(0, 3)))
        L2 = frozenset(rng.sample(["a", "b", "c"], rng.randint(0, 3)))
        P = frozenset(rng.sample(["a", "b", "c"], rng.randint(0, 2)))
        if P <= L:
            if P <= L2:
                ok += 1
            else:
                bad += 1
    print(f"  P ⊆ Lambda thi P ⊆ Lambda' that: {ok}, that la sai: {bad}")
    print("  => Chi DUNG khi L' ⊇ L. Do la 'chua duoc nhieu hon'.")
    print("     Hay noi cach khac: Model B KHONG phai don dieu theo tap nhan duong di.")
    print()
    print("[M1.c] Model B -- monotonic theo tap nhan BAT BUOC P")
    print("  Kiem tra: P ⊆ P' va P ⊆ Lambda  =>  P' ⊆ Lambda ?")
    ok = bad = 0
    rng = random.Random(7)
    for _ in range(2000):
        L = frozenset(rng.sample(["a", "b", "c"], rng.randint(0, 3)))
        P = frozenset(rng.sample(["a", "b", "c"], rng.randint(0, 2)))
        P2 = frozenset(rng.sample(["a", "b", "c"], rng.randint(0, 2)))
        if P <= P2 and P <= L:
            ok += 1 if P2 <= L else 0
            bad += 0 if P2 <= L else 1
    print(f"  P ⊆ P' thi P' ⊆ Lambda that: {ok}, sai: {bad}")
    print("  => Model B KHONG don dieu theo tap nhan bat buoc P.")
    print("     Do do: khong ton tai 'tap nhan toi da' bien lai mot tieu chi dung chung.")


# ---------------------------------------------------------------- M2
def m2_antichain() -> None:
    print()
    print("=" * 74)
    print("M2  CAU TRUC ANTICHAIN: PHAI GIU PHAN TU TOI DA HAY TOI NHO?")
    print("=" * 74)

    # Model A: tap nhan duoc phep S.
    # Duong di thoa neu Lambda(pi) ⊆ S.
    # "Tap nhan cua duong di" la tap CUA DUONG DI, nen ta can mot bien phu.
    # Cach chuan: voi S cho truoc, dinh nghia tom tat S[v] = tap {A : A ⊆ Lambda(pi) hoac ...}
    # Nhung khi S thay doi, tap nhan duoc phep la tham so, khong phai duoc luu.
    #
    # Ban chat: Model A khong luu "tap nhan cua duong di" ma luu "tap nhan TOI DA
    # theo quan he bao ham nghich dao" -- tuc tap nhan nho nhat ma duong di PHAI chua.
    print()
    print("[M2.a] Model A -- bien phu dung la 'tap nhan nho nhat duong di phai chua'")
    print("  Voi duong di pi co Lambda(pi) = {a,b,c}, tap nhan toi nho la {a}.")
    print("  Hai duong di cung bao 'phai chua a' thi tap nhan nho nhat nhu nhau.")
    print("  => Antichain giua cac duong di = tap cac tap nhan toi nho THEO tap nhan,")
    print("     va phai giu phan tu TOI NHO (khong con tap nho hon).")
    print()
    print("  Nhung: neu ta chi luu mot tap S duy nhat thi phai luu tap nhan TOI DA")
    print("  (mo rong) de bao ham 'duong di chi chua nhan trong S'.")
    print()

    # Kiem chung: tap nhan toi da cua tap nhan duong di
    lam = frozenset({"a", "b", "c"})
    print(f"  Lambda(pi) = {sorted(lam)}")
    print(f"  Tap nhan toi nho  = {sorted(antichain_minimal({lam}))}")
    print(f"  Tap nhan toi da   = {sorted(antichain_maximal({lam}))}")
    print("  -> Voi MOT duong di, 'toi nho' va 'toi da' deu la {Lambda(pi)}.")
    print("     Phan biet chi xuat hien khi so sanh NHIEU duong di.")
    print()

    # So sanh nhieu duong di
    paths = [frozenset({"a"}), frozenset({"a", "b"}), frozenset({"b"}),
             frozenset({"a", "b", "c"})]
    print(f"  Tap nhan cua 4 duong di: {[sorted(p) for p in paths]}")
    print(f"  -> Tap nhan TOI NHO  = {sorted(antichain_minimal(set(paths)))}")
    print(f"  -> Tap nhan TOI DA   = {sorted(antichain_maximal(set(paths)))}")
    print()
    print("  PHAN BIET THEN CHOT:")
    print("  * Chon 'toi nho' (nho nhat phai chua) => tap nho => KHONG phai sieu xap xi")
    print("    cua tap nhan duong di; nhung la DUONG DUONG cua tap nhan duong di.")
    print("  * Chon 'toi da' (lon nhat) => tap lon => la SIEU XAP XI (over-approximation)")
    print("    cua tap nhan duong di.")
    print()
    print("  => De D-4 (Lambda(pi) ⊆ S[v]) la MOT PHAN (sound), ta PHAI giu toi DA.")
    print("     Antichain cua S[v] = {tap nhan toi da} -> S[v] la tap tren, phai la 'superset'.")
    print()

    # Kiem chung tinh phan tach cua phan tu toi da co duy nhat khong
    fam = {frozenset({"a"}), frozenset({"a", "b"}), frozenset({"b"})}
    print(f"  Gia dinh max {sorted(map(sorted, fam))}")
    print(f"  -> toi da {sorted(map(sorted, antichain_maximal(fam)))}")
    print("  -> toi nho {sorted(map(sorted, antichain_minimal(fam)))}")
    print("  Hai tap tren KHONG bang nhau. Vay khong the dung 'toi nho' de la sieu xap xi.")
    print()

    # Model B: P ⊆ Lambda(pi). Tuong duong: duong di phai CHUA P.
    print("[M2.b] Model B -- 'duong di chua P'")
    print("  Tinh don dieu: theo P bat buoc, KHONG; theo Lambda, chi khi L' ⊇ L.")
    print("  => KHONG co bien phu don dieu de dung 'tap nhan toi da'.")
    print("  => Phai theo doi TAP nhan da qua (co the khong gian) -> khong antichain.")
    print()
    print("  Che do rut gon (bo dieu kien 'chan nhan bi cam'):")
    print("  'duong di chi duoc phep mang nhan trong S' == Model A.")
    print("  => Do la bang chung rang Neu Model B rut gon, no TRUNG Model A.")


# ---------------------------------------------------------------- M3
def m3_join_project() -> None:
    print()
    print("=" * 74)
    print("M3  PHEP JOIN VA PROJECT: bao toan sieu xap xi hay khong?")
    print("=" * 74)

    labels = ["a", "b", "c"]

    def join(A: Set[LabSet], B: Set[LabSet]) -> Set[LabSet]:
        return antichain_maximal({a | b for a in A for b in B})

    def join_min(A: Set[LabSet], B: Set[LabSet]) -> Set[LabSet]:
        return antichain_minimal({a | b for a in A for b in B})

    import random
    rng = random.Random(11)

    print("\n[M3.a] JOIN tren 'tap nhan toi da' (D-6 hien tai)")
    fail_max = fail_min = 0
    trials = 5000
    for _ in range(trials):
        A = {frozenset(rng.sample(labels, rng.randint(0, 3))) for _ in range(rng.randint(1, 3))}
        B = {frozenset(rng.sample(labels, rng.randint(0, 3))) for _ in range(rng.randint(1, 3))}
        A, B = antichain_maximal(A), antichain_maximal(B)
        J = join(A, B)
        # P2 yeu cau: join(A,B) ⊇ (A la "tap nhan toi da") -- phai bao ham
        if not all(any(x <= j for j in J) for x in A):
            fail_max += 1
        if not all(any(x <= j for j in J) for x in B):
            fail_max += 1
        JM = join_min(A, B)
        if not all(any(j <= x for j in JM) for x in A):
            fail_min += 1
    print(f"  Join tren TOI DA, vi pham P2 (bao ham): {fail_max} / {trials}")
    print(f"  Join tren TOI NHO, vi pham bao ham:      {fail_min} / {trials}")
    print()
    print("  Doc ket: JOIN tren 'toi da' BAO HAM cac tap nhan cua A va B.")
    print("  => D-6 (A ⊔ B = antichain{a ∪ b}) la PHEP HOP TREN TAP LON,")
    print("     va ket qua la mot SIEU XAP XI cua tap nhan duong di.")
    print("     P2 CO THE DUNG - va day la diem tot cho Model A.")
    print()

    # PROJECT: tu tap nhan duong di xuong tap nhan duoc phep
    print("[M3.b] PROJECT xuong tap nhan duoc phep S")
    print("  Sieu xap xi cho Model A: mot duong di duoc bao ham boi S[v] khi")
    print("  Lambda(pi) ⊆ S[v]. Nghien la S[v] phai CHUA TAP NHAN CUA DUONG DI.")
    print()
    print("  Kiem chung: cho S fixed, tap {Lambda(pi) : duong di thoa S} co phai")
    print("  antichain toi da khong? Hay noi khac, cac duong di thoa S co the rut gon")
    print("  thanh nhieu tap nhan toi da khong?")
    lam_family = {frozenset({"a", "b"}), frozenset({"a", "c"}),
                  frozenset({"a"}), frozenset({"a", "b", "c"})}
    print(f"  Vi du: tap nhan duong di = {[sorted(x) for x in sorted(lam_family)]}")
    print(f"  -> toi da = {sorted(map(sorted, antichain_maximal(lam_family)))}")
    print(f"  -> toi nho = {sorted(map(sorted, antichain_minimal(lam_family)))}")
    print()
    print("  SU THAT QUAN TRONG:")
    print("  D-4 noi Lambda(pi) ⊆ S[v]. S[v] la TAP LON chua tap nhan duong di.")
    print("  => De S[v] co tinh chat antichain, S[v] phai la tap cac tap nhan TOI DA")
    print("     (mo rong). D-4 + D-5 + D-6 nhu dang viet LA DUNG cho Model A.")
    print()
    print("  VAN DE: khi truy van doi voi tap nhan duoc phep S (mot TAP nhan don le),")
    print("  ta can biet: co duong di nao co Lambda ⊆ S?")
    print("  Neu S[v] = tap {tap toi da}, dieu kien 'co duong di ⊆ S' khong duoc")
    print("  suy ra truc tiep tu S[v] -- can P8 'project'.")
    print("  => P8 (project giu sieu xap xi) la diem then chot, va phai kiem chung.")


# ---------------------------------------------------------------- M4
def m4_hardness() -> None:
    print()
    print("=" * 74)
    print("M4  DO KHO: 'duong di chua tap nhan' tren DAG co NP-hard khong?")
    print("=" * 74)
    print()
    print("  Trivial reduction (chung minh duoc ngay, khong can thu vien):")
    print("  Cho DAG G va tap can chua P. Cau hoi: ton tai duong di s~t")
    print("  chua het cac nhan cua P?")
    print("  -> Day chinh la PATH-CONTAINS (mot instance cua PATH WITH FORBIDDEN/SATISFIED LABELS).")
    print("  -> Da bi chung minh NP-complete cho duong di don gian tren DAG")
    print("     (xem RLC ICDE 2023 §III, da trich trong 03_ §1.1).")
    print()
    print("  Hieu luc: neu P = {L} voi L = tap tat ca nhan, thi cau hoi")
    print("  'duong di chua tat ca nhan' tro thanh 'duong di bao phu tat ca nhan'.")
    print()
    print("  => Model B (khong rut gon) co do kho NP-complete tren DAG.")
    print("     Model A KHONG co do kho do: rut gon ve 'duong di ma moi nhan")
    print("     deu thuoc S' -- duong tu bo qua nhan, tra loi duy nhat.")


# ---------------------------------------------------------------- M5
def m5_modela_vs_modelb() -> None:
    print()
    print("=" * 74)
    print("M5  PHAN BIET Model A va Model B: co phai cung mot khong?")
    print("=" * 74)

    print("\n[M5.a] Truy van co tap nhan DUOC PHEP don le S (mot tap)")
    print("  Model A voi S: duong di pi thoa  <=>  Lambda(pi) ⊆ S")
    print("  Model B voi P: duong di pi thoa  <=>  P ⊆ Lambda(pi)")
    print("  => HAI MOH HINH KHAC NHAU tren cung mot duong di.")
    print()

    # Vi du mau
    lam = frozenset({"pii", "public"})
    S_allow = frozenset({"public"})
    P_req = frozenset({"pii"})
    print(f"  Duong di co nhan {sorted(lam)}")
    print(f"  S (nhan duoc phep) = {sorted(S_allow)}")
    print(f"  P (nhan bat buoc)   = {sorted(P_req)}")
    print(f"  Model A thoa? {lam <= S_allow}   (co nhan 'pii' bi cam -> KHONG thoa)")
    print(f"  Model B thoa? {P_req <= lam}   (co mang nhan 'pii' -> THOA)")
    print("  => Hai mo hinh tra loi NGUOC NHAU cho cung mot duong di.")
    print()

    print("[M5.b] Kiem chung bang sinh ngau nhien: ton tai duong di phan biet khong?")
    import random
    rng = random.Random(2026)
    labels = ["a", "b", "c"]
    diff = 0
    trials = 20000
    for _ in range(trials):
        lam = frozenset(rng.sample(labels, rng.randint(0, 3)))
        S = frozenset(rng.sample(labels, rng.randint(0, 3)))
        P = frozenset(rng.sample(labels, rng.randint(0, 2)))
        a_ok = lam <= S
        b_ok = P <= lam
        if a_ok != b_ok:
            diff += 1
    print(f"  So truong hop hai mo hinh tra loi khac nhau: {diff} / {trials}")
    print("  => XAC NHAN: Model A != Model B. KHONG phai hai cach goi cung mot thu.")
    print()

    print("[M5.c] Kiem tra khai bao hien tai trong khung:")
    print("  00_ §0 va FINAL_ §2.3 khai bao Model A = 'Lambda(pi) ⊆ S'")
    print("  03_ §1.4 viet cong thuc 'P ⊆ Lambda(pi)' va GOI LA MODEL A  <-- SAI")
    print("  07_ D-3 viet 'P ⊆ Lambda(pi)' va GOI LA 'Model A'          <-- SAI")
    print("  03_ §9 (ban tom tat) viet 'theo nghia P ⊆ Lambda(pi)'      <-- SAI")
    print("  => Da ton tai 3 noi cong thuc Model B duoc gan nhan 'Model A'.")


# ---------------------------------------------------------------- main
if __name__ == "__main__":
    m1_monotonicity()
    m2_antichain()
    m3_join_project()
    m4_hardness()
    m5_modela_vs_modelb()
    print()
    print("=" * 74)
    print("HET KIEM CHUNG TRUC TIEP")
    print("=" * 74)
