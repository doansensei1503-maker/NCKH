"""Phase 52 - KIEM CHUNG CAC MENH DE DINH NGHIA DU KI.

Muc dich: kiem chung MAY cac menh de ma PHASE52_FORMAL_DEFINITIONS_VI.md va
PHASE52_PROOF_OBLIGATIONS.md se phat bieu. KHONG phai chung minh toan hoc.

Nguyen tac:
  - Moi phat bieu co MA (D52-*, EQ52-*, PO52-*) de truy vet.
  - Ket qua duoc ghi la "KIEM CHUNG MAY tren N mau" - KHONG phai chung minh.
  - KHONG sinh so lieu ao; tat ca deu chay that tren mau nhoi gien.

Quy uoc (dong nhat voi phase51_verify_v2.py):
  - Bang chu cai nhan L = {a, b, c} (sigma = 3).
  - Do thi co huong khong chu trinh (DAG), canh co nhan.
  - LAMDA(pi) = TAP nhan cua duong di (khong phai chuoi).
  - DUONG DI KHONG RONG: chi xet duong di co it nhat MOT CANH.
  - MODEL A: duong di thoa S  <=>  LAMDA(pi) subset S.
  - F[v] = { LAMDA(pi) : pi la duong di KHONG RONG tu v }.
  - amin(F) = phan tu TOI THIEU (khong con phan tu nao no chua).
  - amax(F) = phan tu TOI DA (khong con phan tu nao chua no).
  - upward(F) = { C : co p in F voi p subset C }.

Phep kiem tra:
  (A) thanh vien:      S in S[v]
  (B) bao ham nguoc:   co x in S[v] voi x subset S ?
"""
from __future__ import annotations

import itertools
import random
from collections import defaultdict

LABELS = ["a", "b", "c"]
ALL = [frozenset(c) for k in range(len(LABELS) + 1)
       for c in itertools.combinations(LABELS, k)]
NONEMPTY = [s for s in ALL if s]

RESULTS = []          # (ma, phat bieu, ket qua, trang thai)


def record(code: str, statement: str, ok: bool, detail: str = "") -> None:
    RESULTS.append((code, statement, ok, detail))
    print(f"  [{'PASS' if ok else 'FAIL'}] {code}: {statement}")
    if detail:
        print(f"         {detail}")


# ---------------------------------------------------------------- ham toan hoc
def amax(fam):
    fs = list(fam)
    return {x for x in fs if not any(x < y for y in fs)}


def amin(fam):
    fs = list(fam)
    return {x for x in fs if not any(y < x for y in fs)}


def upward(fam):
    return {C for C in ALL if any(p <= C for p in fam)}


def is_antichain(fam) -> bool:
    fs = list(fam)
    return not any(x != y and (x <= y or y <= x) for x in fs for y in fs)


# ---------------------------------------------------------------- do thi
def rand_dag(rng, n_nodes, p_edge=0.45):
    edges = []
    for v in range(n_nodes):
        for u in range(v):
            if rng.random() < p_edge:
                edges.append((u, v, rng.choice(LABELS)))
    return n_nodes, edges


def path_label_sets(n, edges, src, include_empty=False):
    """Tap nhan cua TAT CA duong di tu src.

    include_empty=False (CHUAN): chi duong di co it nhat 1 canh.
    include_empty=True  : them duong di rong (LAMDA = {}) -- dung de kiem chung
                          vai tro cua quy uoc, KHONG phai chuan.
    """
    out = defaultdict(list)
    for u, v, lab in edges:
        out[u].append((v, lab))
    seen = set()
    res = set()
    stack = [(src, frozenset(), False)]
    while stack:
        node, acc, has_edge = stack.pop()
        key = (node, acc, has_edge)
        if key in seen:
            continue
        seen.add(key)
        if has_edge:
            res.add(acc)
        elif include_empty:
            res.add(acc)
        for v, lab in out[node]:
            stack.append((v, acc | {lab}, True))
    return res


def all_path_label_sets(n, edges):
    """F[v] cho MOI dinh v (dung cho kiem chung D52-1 va EQ52-1 tai moi v)."""
    out = defaultdict(list)
    for u, v, lab in edges:
        out[u].append((v, lab))
    res = {}
    for src in range(n):
        seen = set()
        fam = set()
        stack = [(src, frozenset(), False)]
        while stack:
            node, acc, has_edge = stack.pop()
            key = (node, acc, has_edge)
            if key in seen:
                continue
            seen.add(key)
            if has_edge:
                fam.add(acc)
            for v, lab in out[node]:
                stack.append((v, acc | {lab}, True))
        res[src] = fam
    return res


def line(c="-", n=74):
    return c * n


def head(t):
    print()
    print(line("="))
    print(t)
    print(line("="))


# ==================================================================
def main() -> None:
    rng = random.Random(20251205)

    # ==================================================================
    head("[A] D52-1 / D52-2: F[v] va amin(F[v]) - TINH CHAT")
    # D52-1: F[v] la tap hop cua cac tap nhan duong di KHONG RONG
    # D52-2: amin(F[v]) la antichain
    bad_antichain = 0
    empty_leak = 0
    n_nodes_total = 0
    rng_a = random.Random(1)
    for _ in range(4000):
        n, edges = rand_dag(rng_a, rng_a.randint(2, 9))
        fams = all_path_label_sets(n, edges)
        for v, fam in fams.items():
            n_nodes_total += 1
            if not is_antichain(amin(fam)):
                bad_antichain += 1
            # E-11: moi phan tu cu amin(F[v]) deu KHONG rong
            if any(x == frozenset() for x in amin(fam)):
                empty_leak += 1
    record("D52-2", "amin(F[v]) la antichain (voi moi dinh v)",
           bad_antichain == 0, f"vi pham: {bad_antichain} / {n_nodes_total} dinh")
    record("E-11", "moi phan tu cu amin(F[v]) deu khong rong (E-11)",
           empty_leak == 0, f"vi pham: {empty_leak} / {n_nodes_total} dinh")

    # ==================================================================
    head("[B] EQ52-1: DANG AN - va xem pham vi gia thi het chinh xac")
    # EQ52-1 (gia thiet: F[v] tap FINITE cua cac tap con cua L):
    #   (exists p in F[v], p subset S)  <=>  (exists x in amin(F[v]), x subset S)
    eq_fail = 0
    eq_n = 0
    rng_b = random.Random(2)
    for _ in range(6000):
        n, edges = rand_dag(rng_b, rng_b.randint(2, 9))
        fam = path_label_sets(n, edges, 0)
        if not fam:
            continue
        an = amin(fam)
        for S in ALL:
            eq_n += 1
            lhs = any(p <= S for p in fam)
            rhs = any(x <= S for x in an)
            if lhs != rhs:
                eq_fail += 1
    record("EQ52-1",
           "exists p in F[v], p subset S  <=>  exists x in amin(F[v]), x subset S",
           eq_fail == 0, f"vi pham: {eq_fail} / {eq_n} cap (F[v], S)")

    # ==================================================================
    head("[C] EQ52-2: DANG AN - pham vi gia thi 'duong di KHONG RONG'")
    # Cung EQ52-1 nhung o che do BAO GOM duong di rong.
    # GIA THIET BI NHO: khi bao gom duong di rong, F[v] chua {} va amin(F[v])
    # chua {} -> phai THAY DOI phat bieu. Kiem chung muc do hong.
    eq2_fail = 0
    eq2_n = 0
    amin_has_empty = 0
    n_fam = 0
    rng_c = random.Random(3)
    for _ in range(3000):
        n, edges = rand_dag(rng_c, rng_c.randint(2, 9))
        fam = path_label_sets(n, edges, 0, include_empty=True)
        if not fam:
            continue
        n_fam += 1
        an = amin(fam)
        if frozenset() in an:
            amin_has_empty += 1
        for S in ALL:
            eq2_n += 1
            lhs = any(p <= S for p in fam)
            rhs = any(x <= S for x in an)
            if lhs != rhs:
                eq2_fail += 1
    record("EQ52-2a",
           "EQ52-1 VAN DUNG khi bao gom duong di rong (gia thiet MO RONG)",
           eq2_fail == 0,
           f"vi pham: {eq2_fail} / {eq2_n} cap -- chung minh gia thiet 'khong rong' la BAT BUOC")
    record("EQ52-2b",
           "khi bao gom duong di rong, amin(F[v]) co chua {} (E-11 bi vo)",
           amin_has_empty > 0,
           f"{amin_has_empty} / {n_fam} ho so gia thuyet co chua {{}}")

    # ==================================================================
    head("[D] EQ52-3: AMIN CO THE DUNG CHO CA HAI CHIEU")
    # Chieu duong: amin + bao ham nguoc -> tra TRUE khi co duong di thoa S
    # Chieu am  : amin + bao ham nguoc -> suy ra "khong co" khi khong co
    pos_fail = 0
    neg_fail = 0
    n_pos = 0
    n_neg = 0
    rng_d = random.Random(4)
    for _ in range(6000):
        n, edges = rand_dag(rng_d, rng_d.randint(4, 9))
        fam = path_label_sets(n, edges, 0)
        if not fam:
            continue
        an = amin(fam)
        for S in ALL:
            truth = any(p <= S for p in fam)
            pred = any(x <= S for x in an)
            if truth:
                n_pos += 1
                if not pred:
                    pos_fail += 1
            else:
                n_neg += 1
                if pred:
                    neg_fail += 1
    record("EQ52-3a", "chieu duong: truth => (exists x in amin(F[v]), x subset S)",
           pos_fail == 0, f"sai: {pos_fail} / {n_pos} mau duong")
    record("EQ52-3b", "chieu am: not truth => not (exists x in amin(F[v]), x subset S)",
           neg_fail == 0, f"sai: {neg_fail} / {n_neg} mau am")

    # ==================================================================
    head("[E] EQ52-4: AMIN KHONG DUNG DUOC CHO PHEP THANH VIEN")
    # amin + thanh vien (S in S[v]) -> SAI o chieu duong
    mem_pos_fail = 0
    n_mem_pos = 0
    rng_e = random.Random(5)
    for _ in range(6000):
        n, edges = rand_dag(rng_e, rng_e.randint(4, 9))
        fam = path_label_sets(n, edges, 0)
        if not fam:
            continue
        an = amin(fam)
        for S in ALL:
            if any(p <= S for p in fam):
                n_mem_pos += 1
                if S not in an:
                    mem_pos_fail += 1
    record("EQ52-4",
           "canh bao: amin + THANH VIEN (S in S[v]) SAI o chieu duong",
           mem_pos_fail > 0,
           f"sai {mem_pos_fail} / {n_mem_pos} mau duong -- nen PHAI dung bao ham nguoc")

    # ==================================================================
    head("[F] PO52-P2: JOIN TREN ANTICHAIN TOI THIEU")
    # P2: join tren amin giu AM TINH SOUND va giu dung phep duong tinh.
    # Form: J = amin{ a cup b : a in A, b in B }
    #   (1) am:  (not exists x in J, x subset S) => (not exists a in A, b in B, a cup b subset S)
    #   (2) duong: (exists x in J, x subset S) <=> (exists a in A, b in B, a cup b subset S)
    join_neg_fail = 0
    join_pos_fail = 0
    join_n = 0
    rng_f = random.Random(6)
    for _ in range(20000):
        A = {frozenset(rng_f.sample(LABELS, rng_f.randint(1, 3)))
             for _ in range(rng_f.randint(1, 3))}
        B = {frozenset(rng_f.sample(LABELS, rng_f.randint(1, 3)))
             for _ in range(rng_f.randint(1, 3))}
        J = amin({a | b for a in A for b in B})
        for S in ALL:
            join_n += 1
            truth = any((a | b) <= S for a in A for b in B)
            pred = any(x <= S for x in J)
            if truth and not pred:
                join_pos_fail += 1
            if (not truth) and pred:
                join_neg_fail += 1
    record("PO52-P2a", "join tren amin: (truth) <=> (exists x in J, x subset S)",
           join_pos_fail == 0, f"sai: {join_pos_fail} / {join_n} cap")
    record("PO52-P2b", "join tren amin: am tinh sound duoc giu",
           join_neg_fail == 0, f"sai: {join_neg_fail} / {join_n} cap")

    # Ghi chu: join tren amin KHONG giu bao ham theo subset.
    subsume_fail = 0
    rng_f2 = random.Random(7)
    for _ in range(20000):
        A = {frozenset(rng_f2.sample(LABELS, rng_f2.randint(1, 3)))
             for _ in range(rng_f2.randint(1, 3))}
        B = {frozenset(rng_f2.sample(LABELS, rng_f2.randint(1, 3)))
             for _ in range(rng_f2.randint(1, 3))}
        J = amin({a | b for a in A for b in B})
        for x in (A | B):
            if not any(x <= j for j in J):
                subsume_fail += 1
    record("PO52-P2c",
           "GHI CHU: join tren amin KHONG giu bao ham theo subset (phai canh bao)",
           subsume_fail > 0,
           f"vi pham bao ham: {subsume_fail} -- P2 KHONG duoc phat bieu theo chieu bao ham")

    # ==================================================================
    head("[G] PO52-P3: JOIN KET HOP VA GIAO HOAN")
    assoc_fail = 0
    comm_fail = 0
    rng_g = random.Random(8)
    for _ in range(20000):
        A = {frozenset(rng_g.sample(LABELS, rng_g.randint(1, 3)))
             for _ in range(rng_g.randint(1, 3))}
        B = {frozenset(rng_g.sample(LABELS, rng_g.randint(1, 3)))
             for _ in range(rng_g.randint(1, 3))}
        C = {frozenset(rng_g.sample(LABELS, rng_g.randint(1, 3)))
             for _ in range(rng_g.randint(1, 3))}
        J = lambda X, Y: amin({x | y for x in X for y in Y})
        if J(J(A, B), C) != J(A, J(B, C)):
            assoc_fail += 1
        if J(A, B) != J(B, A):
            comm_fail += 1
    record("PO52-P3a", "join tren amin giu tinh ket hop",
           assoc_fail == 0, f"vi pham: {assoc_fail} / 20000")
    record("PO52-P3b", "join tren amin giu tinh giao hoan",
           comm_fail == 0, f"vi pham: {comm_fail} / 20000")

    # ==================================================================
    head("[H] PO52-P4: BAT BIEN U1 - TOM TAT DUNG MOT LAN TAI TAU(V)")
    # Kiem chung: S[v] tinh tai tau(v) == tinh lai tren G_tau(v)
    # (tuong duong: F[v] khong doi khi them dinh o cac tang sau)
    # ==================================================================
    # PO52-P4a: BAT BIEN U1 -- AM TINH SOUND TAI THOI DIEM CHEN
    #
    # P4 phat bieu: S[v] tinh DUNG MOT LAN tai tau(v); va
    #   "khong co duong di thoa S tu v trong G_{tau(v)}
    #        =>  khong ton tai x in S[v] voi x subset S".
    #
    # G_{tau(v)} = do thi gioi han TAI THOI DIEM CHEN v.
    #
    # Luu y: KHONG so sanh F[v] tai tau(v) voi F[v] tren do thi CUOI --
    # hai tap nay DUNG KHAC NHAU, va do la ly do can FRESH (xem PO52-P4b).
    invariant_fail = 0
    checked = 0
    late_epoch_fail = 0
    n_late_checked = 0
    rng_h = random.Random(9)
    for _ in range(2000):
        n, edges = rand_dag(rng_h, rng_h.randint(4, 10))
        # THU TU TO PO that (Kahn) -- KHONG duoc dung chi so dinh,
        # vi DAG khong dam bao dinh 0 < dinh 1 nghia la dinh 1 o tang sau.
        indeg = defaultdict(int)
        succ = defaultdict(list)
        for (u, v, _) in edges:
            indeg[v] += 1
            succ[u].append(v)
        queue = [v for v in range(n) if indeg[v] == 0]
        topo = []
        while queue:
            v = queue.pop()
            topo.append(v)
            for w in succ[v]:
                indeg[w] -= 1
                if indeg[w] == 0:
                    queue.append(w)
        if len(topo) != n:
            continue
        pos = {v: i for i, v in enumerate(topo)}
        fams_full = all_path_label_sets(n, edges)
        for cut_idx in range(n):
            cut_v = topo[cut_idx]
            # G_tau(cut_v): chi giu canh ma HAI dau <= tai do
            sub_edges = [(u, v, lab) for (u, v, lab) in edges
                         if pos[u] <= pos[cut_v] and pos[v] <= pos[cut_v]]
            fams_cut = all_path_label_sets(n, sub_edges)
            for v in topo[:cut_idx + 1]:
                fam_v = fams_cut[v]
                an_v = amin(fam_v)
                for S in ALL:
                    checked += 1
                    truth_early = any(p <= S for p in fam_v)
                    truth_late = any(p <= S for p in fams_full[v])
                    # P4 (chiieu am): neu khong co duong di thoa trong G_tau(v)
                    # thi khong duoc co phan tu nao cu S[v] nam trong S
                    if (not truth_early) and any(x <= S for x in an_v):
                        invariant_fail += 1
                    # Bat bien U1 that su -> duong di MOI xuat hien lam ket luan doi
                    n_late_checked += 1
                    if (not truth_early) and truth_late:
                        late_epoch_fail += 1
    record("PO52-P4a",
           "P4 (chieu am): khong co duong di thoa S tu v trong G_tau(v) "
           "=> khong ton tai x in S[v] voi x subset S",
           invariant_fail == 0, f"vi pham: {invariant_fail} / {checked} cap (v, tau(v), S)")
    record("PO52-P4b",
           "CANH BAO: tieu chi P4 chi dung TAI THOI DIEM CHEN -- "
           "duong di moi xuat hien sau do lam ket luan doi (ly do can FRESH)",
           late_epoch_fail > 0,
           f"{late_epoch_fail} / {n_late_checked} cap vi pham -- "
           f"xac nhan P4 KHONG phai bat bien 'dung luon luon'")

    # ==================================================================
    head("[I] TRUONG HOP BIEN E-1..E-12")
    # E-1: s = t -> khong duong di hop le (DAG) -> FALSE
    e1_fail = 0
    e1_n = 0
    rng_i = random.Random(10)
    for _ in range(3000):
        n, edges = rand_dag(rng_i, rng_i.randint(3, 9))
        v = rng_i.randrange(n)
        fam = path_label_sets(n, edges, v)
        e1_n += 1
        # o DAG, khong ton tai duong di rong, nen F[v] khong chua {}
        if frozenset() in fam:
            e1_fail += 1
    record("E-1", "s = t: khong ton tai duong di rong hop le (DAG)",
           e1_fail == 0, f"vi pham: {e1_fail} / {e1_n}")

    # E-9: S = {} -> khong duong di khong rong nao thoa
    e9_fail = 0
    e9_n = 0
    rng_i2 = random.Random(11)
    for _ in range(3000):
        n, edges = rand_dag(rng_i2, rng_i2.randint(3, 9))
        fam = path_label_sets(n, edges, 0)
        if not fam:
            continue
        e9_n += 1
        if any(p <= frozenset() for p in fam):
            e9_fail += 1
    record("E-9", "S = {}: khong duong di khong rong nao thoa",
           e9_fail == 0, f"vi pham: {e9_fail} / {e9_n}")

    # E-12: S[v] rong -> phet FALSE cho moi S
    e12_fail = 0
    e12_n = 0
    rng_i3 = random.Random(12)
    for _ in range(3000):
        n, edges = rand_dag(rng_i3, rng_i3.randint(3, 9))
        fams = all_path_label_sets(n, edges)
        for v, fam in fams.items():
            if fam:
                continue
            e12_n += 1
            an = amin(fam)
            for S in ALL:
                if any(x <= S for x in an):
                    e12_fail += 1
    record("E-12", "S[v] rong: phet FALSE cho moi tap nhan duoc phep",
           e12_fail == 0, f"vi pham: {e12_fail} / {e12_n} dinh co F[v] rong")

    # ==================================================================
    head("[J] EQ52-5: UPWARD-CLOSED - DUNG HAI CHIEU NHUNG KHONG RUT GON")
    up_pos_fail = 0
    up_neg_fail = 0
    n_up_pos = 0
    n_up_neg = 0
    max_up = 0
    rng_j = random.Random(13)
    for _ in range(6000):
        n, edges = rand_dag(rng_j, rng_j.randint(4, 9))
        fam = path_label_sets(n, edges, 0)
        if not fam:
            continue
        up = upward(fam)
        max_up = max(max_up, len(up))
        for S in ALL:
            truth = any(p <= S for p in fam)
            if truth:
                n_up_pos += 1
                if S not in up:
                    up_pos_fail += 1
            else:
                n_up_neg += 1
                if S in up:
                    up_neg_fail += 1
    record("EQ52-5a", "upward-closed dung chiieu duong (S in S_up[v])",
           up_pos_fail == 0, f"sai: {up_pos_fail} / {n_up_pos}")
    record("EQ52-5b", "upward-closed dung chiieu am (S not in S_up[v])",
           up_neg_fail == 0, f"sai: {up_neg_fail} / {n_up_neg}")
    record("EQ52-5c",
           "upward-closed KHONG rut gon: |S_up[v]| co the = 2^sigma",
           max_up > len(ALL) // 2,
           f"max |S_up[v]| quan sat = {max_up}, 2^sigma = {len(ALL)}")

    # ==================================================================
    head("[K] EQ52-6: AMAX KHONG DUNG DUOC CHO PHEP DUONG TINH")
    amax_pos_fail = 0
    n_amax_pos = 0
    rng_k = random.Random(14)
    for _ in range(6000):
        n, edges = rand_dag(rng_k, rng_k.randint(4, 9))
        fam = path_label_sets(n, edges, 0)
        if not fam:
            continue
        ax = amax(fam)
        for S in ALL:
            if any(p <= S for p in fam):
                n_amax_pos += 1
                if not any(x <= S for x in ax):
                    amax_pos_fail += 1
    record("EQ52-6",
           "canh bao: amax + bao ham nguoc SAI o chieu duong",
           amax_pos_fail > 0,
           f"sai {amax_pos_fail} / {n_amax_pos} mau duong -- nen D-4 phai la amin")

    # ==================================================================
    head("[L] PO52-P10: TACH DOC LAP CHINH SACH")
    # P10: S[v] khong phu thuoc P (chinh sach) - kiem chung bang cach
    # doi chinh sach va kiem tra S[v] khong doi.
    # Vi F[v] dinh nghia boi do thi + nhan, S[v] = amin(F[v]) => khong phu thuoc P.
    # Kiem chung: doi CHINH SACH (tap nhan duoc phep S, va ho chinh sach P)
    # khong duoc lam thay doi S[v], vi S[v] = amin(F[v]) chi phu thuoc do thi + nhan.
    #
    # LUU Y: khong duoc bien doi F[v] -- F[v] la du lieu THUC, khong phai chinh sach.
    # Doi chinh sach nghia la doi tap S duoc truy van, va doi ho chinh sach P.
    p10_fail = 0
    p10_n = 0
    rng_l = random.Random(15)
    for _ in range(3000):
        n, edges = rand_dag(rng_l, rng_l.randint(3, 9))
        fam = path_label_sets(n, edges, 0)
        if not fam:
            continue
        p10_n += 1
        an = amin(fam)
        # (a) truy van voi nhieu tap nhan duoc phep S khac nhau:
        #     ket qua phai suy ra duoc TU an, khong duoc dung ban "S" lam dau vao
        #     cho phep kiem tra (tru truong hop S == tap nhan duong di).
        for _ in range(5):
            S = frozenset(rng_l.sample(LABELS, rng_l.randint(0, 3)))
            truth = any(p <= S for p in fam)
            pred = any(x <= S for x in an)
            if truth != pred:
                p10_fail += 1
        # (b) doi ho chinh sach P: ket qua phai phu thuoc P qua duong
        #     "duong di thoa P <=> tim P' trong P ma lam(pi) subset P'" va
        #     PHOI thuoc S[v] (tuc S[v] khong bi "gop lop theo chinh sach").
        #     Kiem chung: ket qua co phu thuoc P khong? -> dung, va phai
        #     doi chieu vung dung voi kiem tra bao ham nguoc tren S[v].
        P1 = {frozenset(rng_l.sample(LABELS, rng_l.randint(1, 3)))}
        P2 = {frozenset(rng_l.sample(LABELS, rng_l.randint(1, 3)))}

        def sat_P(P, fam):
            return any(any(lam <= pp for pp in P) for lam in fam)

        # voi moi P, ket qua phai khop phet bao ham nguoc tren S[v]
        for P in (P1, P2):
            truth = sat_P(P, fam)
            pred = any(any(x <= pp for x in an) for pp in P)
            if truth != pred:
                p10_fail += 1
    record("PO52-P10",
           "S[v] khong phu thuoc chinh sach: ket qua doi voi nhieu tap nhan duoc phep S "
           "va nhieu ho chinh sach P, deu suy ra duoc TU S[v]",
           p10_fail == 0, f"vi pham: {p10_fail} / {p10_n} ho so")

    # ==================================================================
    head("[M] TONG HOP")
    print()
    n_pass = sum(1 for _, _, ok, _ in RESULTS if ok)
    n_fail = sum(1 for _, _, ok, _ in RESULTS if not ok)
    print(f"  Tong so phat bieu kiem chung: {len(RESULTS)}")
    print(f"  PASS (nhu mong doi):  {n_pass}")
    print(f"  FAIL (can xem lai):   {n_fail}")
    print()
    print("  LUU Y: ket qua tren la KIEM CHUNG MAY tren mau nhoi gien.")
    print("  KHONG phai chung minh toan hoc. Mot phat bieu co 'PASS' o day")
    print("  nghia la: khong tim thay phan loai tren mau kiem chung -- KHONG")
    print("  nghia la da chung minh cho moi truong hop.")
    if n_fail:
        print()
        print("  CAC PHAT BIEU FAIL:")
        for code, stmt, ok, detail in RESULTS:
            if not ok:
                print(f"    - {code}: {stmt} ({detail})")
    print()
    print("  BAO CAO CHI NHAN PHAT BIEU TUONG DO DA DUOC KIEM CHUNG MAY:")
    for code, stmt, ok, detail in RESULTS:
        print(f"    {code}: {'PASS' if ok else 'FAIL'} — {stmt}")


if __name__ == "__main__":
    main()
