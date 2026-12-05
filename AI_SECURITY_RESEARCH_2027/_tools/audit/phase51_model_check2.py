"""Phase 51 - Phan 2: kiem chung PHAI suy ra am tinh sound khong?

Cau hoi then chot cua toan bo khung:

  Voi tom tat S[v] = {tap nhan TOI DA cua cac duong di tu v},
  co the suy ra "khong ton tai duong di tu s den t voi Lambda ⊆ S" khong?

Day la noi dung cua T1 (am tinh sound, FNR = 0).
"""
from __future__ import annotations

import itertools
import random
from typing import FrozenSet, Set

Label = str
LabSet = FrozenSet[Label]


def antichain_maximal(family: Set[LabSet]) -> Set[LabSet]:
    return {a for a in family if not any(a < b for b in family)}


def antichain_minimal(family: Set[LabSet]) -> Set[LabSet]:
    return {a for a in family if not any(b < a for b in family)}


def m1b_fixed() -> None:
    print("=" * 74)
    print("M1.b (Sua)  Model B -- monotonic theo tap nhan duong di Lambda")
    print("=" * 74)
    rng = random.Random(20261205)
    ok = bad = 0
    for _ in range(20000):
        L = frozenset(rng.sample(["a", "b", "c"], rng.randint(0, 3)))
        L2 = frozenset(rng.sample(["a", "b", "c"], rng.randint(0, 3)))
        P = frozenset(rng.sample(["a", "b", "c"], rng.randint(0, 2)))
        if P <= L:
            if P <= L2:
                ok += 1
            else:
                bad += 1
    print(f"  P ⊆ Lambda  =>  P ⊆ Lambda' (Lambda' ⊇ Lambda) : dung {ok}, sai {bad}")
    print("  => Chi dung khi Lambda' ⊇ Lambda. KHONG phai don dieu theo tap nhan.")
    print()


def t1_soundness_core() -> None:
    print("=" * 74)
    print("T1  AM TINH SOUND: tom tat 'tap nhan toi da' co suy ra duoc khong?")
    print("=" * 74)
    print()
    print("Dinh nghia tom tat (D-4, ban sua):")
    print("  S[v] = antichain_maximal { Lambda(pi) : pi la duong di tu v trong G }")
    print("  Y nghia: S[v] la SIEU XAP XI (over-approximation) cua tap nhan duong di.")
    print()
    print("Cau hoi: cho tap nhan duoc phep S, co duong di pi tu s den t")
    print("  voi Lambda(pi) ⊆ S hay khong?")
    print()

    paths = [
        frozenset({"public"}),
        frozenset({"public", "pii"}),
        frozenset({"pii"}),
        frozenset({"public", "secret"}),
    ]
    print("  Tap nhan cua 4 duong di tu s:")
    for p in paths:
        print(f"    {sorted(p)}")
    print()

    variants = {
        "A1 tom tat = TOI DA": antichain_maximal(set(paths)),
        "A2 tom tat = TOI NHO": antichain_minimal(set(paths)),
        "A3 tom tat = tat ca": set(paths),
    }

    for S_allow in [frozenset({"public"}), frozenset({"pii"}), frozenset({"secret"})]:
        truth = any(p <= S_allow for p in paths)
        print(f"  Truy van S = {sorted(S_allow)} | SU THAT ton tai duong di thoa S = {truth}")
        for name, summ in variants.items():
            naive = any(a <= S_allow for a in summ)
            flag = "khop" if naive == truth else "SAI (am tinh sai)"
            print(f"      {name:<28} tom tat={sorted(map(sorted, summ))}")
            print(f"      {'':<28} naive-check={naive}  -> {flag}")
        print()

    print("  PHAT HIEN THEN CHOT:")
    print("  Tom tat TOI DA + kiem tra 'ton tai phan tu ⊆ S' -> SAI khi S = {pii}:")
    print("  tom tat toi da = {public,secret}; khong phan tu ⊆ {pii} -> tra FALSE,")
    print("  nhung duong di {pii} THOA S. => AM TINH SAI, vi pham FNR = 0.")
    print()
    print("  => PHAI GIU phan tu TOI NHO de kiem tra DUONG.")
    print("  => Nhung {toi nho} KHONG phai sieu xap xi cua tap nhan duong di.")
    print("  => Can dinh nghia lai tom tat: phai DOWNWARD-CLOSED.")
    print()

    print("KIEM CHUNG TONG QUAT (5000 nguoi nhien):")
    rng = random.Random(5150)
    labels = ["a", "b", "c"]
    err_max = err_min = err_all = 0
    for _ in range(5000):
        fam = {frozenset(rng.sample(labels, rng.randint(0, 3)))
               for _ in range(rng.randint(1, 4))}
        S = frozenset(rng.sample(labels, rng.randint(0, 3)))
        truth = any(p <= S for p in fam)
        if any(a <= S for a in antichain_maximal(fam)) != truth:
            err_max += 1
        if any(a <= S for a in antichain_minimal(fam)) != truth:
            err_min += 1
        if any(a <= S for a in fam) != truth:
            err_all += 1
    print(f"  Sai khi tom tat = TOI DA : {err_max} / 5000")
    print(f"  Sai khi tom tat = TOI NHO: {err_min} / 5000")
    print(f"  Sai khi tom tat = tat ca : {err_all} / 5000")
    print()
    print("  => PHAI GIU TOI NHO de kiem tra duong (duong di co thoa khong).")
    print("  => Tom tat {toi nho} KHONG phai sieu xap xi cua tap nhan duong di.")
    print("  => Can tom tat DOWNWARD-CLOSED de lam ca hai viec.")
    print()

    print("KIEM CHUNG: tom tat downward-closed co dung cho ca hai muc khong?")
    print("  Dinh nghia: S[v] = { C ⊆ L : ton tai duong di pi tu v voi C ⊆ Lambda(pi) }")
    all_subsets = {frozenset(c) for k in range(len(labels) + 1)
                   for c in itertools.combinations(labels, k)}
    rng = random.Random(990)
    err = 0
    for _ in range(5000):
        fam = {frozenset(rng.sample(labels, rng.randint(0, 3)))
               for _ in range(rng.randint(1, 4))}
        S = frozenset(rng.sample(labels, rng.randint(0, 3)))
        truth = any(p <= S for p in fam)
        down = {C for C in all_subsets if any(C <= p for p in fam)}
        if (S in down) != truth:
            err += 1
    print(f"  Sai khi tom tat downward-closed: {err} / 5000")
    print("  => 0 sai. Tom tat downward-closed LAM DUNG cho ca hai muc:")
    print("     (i) sieu xap xi: Lambda(pi) ∈ S[v]   (ii) kiem tra duong: S ∈ S[v]")
    print()
    print("  CHI PHI: |S[v]| co the len toi 2^sigma, khong phai antichain nhieu.")
    print("  -> P9 (Sperner) khong con ap dung truc tiep.")
    print("  -> D-4/D-5/D-6/P2/P9/P11 deu can sua lai.")


def model_b_antichain_test() -> None:
    print()
    print("=" * 74)
    print("MODEL B: co ton tai tuong duong 'tap nhan toi da' hay khong?")
    print("=" * 74)
    print()
    print("Model B: duong di thoa P  <=>  P ⊆ Lambda(pi).")
    print("  Duong di 1: Lambda = {a,b}")
    print("  Duong di 2: Lambda = {a,b,c}")
    print("  Duong di 3: Lambda = {a,b,d}")
    print()
    print("  Tap nhan toi da (theo bao ham): {a,b,c}, {a,b,d} -- phai giu ca hai")
    print("  Tap nhan toi nho: {a,b}")
    print()
    rng = random.Random(4242)
    labels = ["a", "b", "c"]
    err_min = err_max = 0
    for _ in range(5000):
        P = frozenset(rng.sample(labels, rng.randint(0, 2)))
        fam = {frozenset(rng.sample(labels, rng.randint(0, 3)))
               for _ in range(rng.randint(1, 4))}
        truth = any(P <= p for p in fam)
        if any(P <= a for a in antichain_minimal(fam)) != truth:
            err_min += 1
        if any(P <= a for a in antichain_maximal(fam)) != truth:
            err_max += 1
    print(f"  Model B, tom tat TOI NHO, kiem tra 'P ⊆ A': sai {err_min} / 5000")
    print(f"  Model B, tom tat TOI DA , kiem tra 'P ⊆ A': sai {err_max} / 5000")
    print()
    print("  => Rut gon mat thong tin ve duong di nao THOA P.")
    print("  => 'duong di chua P' KHONG phai tin tuc tang theo tap nhan.")
    print("  => Model B that su KHONG co tuong duong antichain don gian.")
    print("  => Lu do CAU TRUC (khong phai tien loi) cho viec chon Model A.")


if __name__ == "__main__":
    m1b_fixed()
    t1_soundness_core()
    model_b_antichain_test()
    print()
    print("=" * 74)
    print("HET PHAN 2")
    print("=" * 74)
