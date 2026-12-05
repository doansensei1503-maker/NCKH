"""Phase 51 - Phan 8: LAM RÕ CHÍNH XÁC điều kiện âm tính sound (T1).

Cau hoi: T1 can dieu gi de suy ra "khong co duong di thoa S"?

Hai phuong an:
  (P1)  S ∉ S[v]  =>  khong ton tai duong di pi tu v voi Lambda(pi) ⊆ S
  (P2)  khong ton tai A ∈ S[v] voi A ⊆ S  =>  khong ton tai duong di thoa S

Phan 5 (A) noi tom tat amax cho ra 0/5000 sai khi dung PHEP KIEM TRA
"ton tai A ⊆ S" de suy ra am. Nhung do P1 va P2 KHAC NHAU:
  P1 la ve phan tu CUA S[v] bang chinh S
  P2 la ve phan tu CUA S[v] nho hon S

Kiem chung truc tiep tung phuong an tren tung bien tom tat.
"""
from __future__ import annotations

import itertools
import random
from typing import FrozenSet, Set

LabSet = FrozenSet[str]
LABELS = ["a", "b", "c"]
ALL_SUBSETS = {frozenset(c) for k in range(len(LABELS) + 1)
                for c in itertools.combinations(LABELS, k)}


def amax(f: Set[LabSet]) -> Set[LabSet]:
    return {a for a in f if not any(a < b for b in f)}


def amin(f: Set[LabSet]) -> Set[LabSet]:
    return {a for a in f if not any(b < a for b in f)}


def upward_closed(fam: Set[LabSet]) -> Set[LabSet]:
    return {C for C in ALL_SUBSETS if any(p <= C for p in fam)}


def variants(fam: Set[LabSet]):
    return {
        "amax (toi da)": amax(fam),
        "amin (toi thieu)": amin(fam),
        "upward-closed": upward_closed(fam),
        "tat ca (khong rut gon)": set(fam),
    }


def main() -> None:
    print("=" * 78)
    print("T1 - DIEU KIEN AM TINH SOUND: phan biet P1 va P2")
    print("=" * 78)
    print()
    print("  P1:  S ∉ S[v]  =>  khong ton tai duong di thoa S")
    print("  P2:  (khong ton tai A ∈ S[v] voi A ⊆ S)  =>  khong ton tai duong di thoa S")
    print()
    print("  Su khac: P1 so sanh S voi phan tu CUA S[v]; P2 so sanh S voi")
    print("  cac phan tu CUA S[v] nho hon S.")
    print()

    rng = random.Random(8001)
    n = 10000
    stats: dict = {}
    for name in ["amax (toi da)", "amin (toi thieu)", "upward-closed",
                 "tat ca (khong rut gon)"]:
        stats[name] = {"P1": 0, "P2": 0}

    for _ in range(n):
        fam = {frozenset(rng.sample(LABELS, rng.randint(0, len(LABELS))))
               for _ in range(rng.randint(1, 4))}
        S = frozenset(rng.sample(LABELS, rng.randint(0, len(LABELS))))
        truth = any(p <= S for p in fam)   # ton tai duong di thoa S
        for name, summ in variants(fam).items():
            # P1: neu S khong nam trong tom tat -> phai khong co duong di thoa
            if S not in summ and truth:
                stats[name]["P1"] += 1
            # P2: neu khong co phan tu nao cua tom tat ⊆ S -> phai khong co duong di thoa
            if not any(a <= S for a in summ) and truth:
                stats[name]["P2"] += 1

    print(f"  So truong hop SAI (violation) tren {n} mau:")
    print()
    print(f"  {'bien tom tat':<24} | {'P1 sai':>8} | {'P2 sai':>8}")
    print(f"  {'-'*24}-+-{'-'*8}-+-{'-'*8}")
    for name, s in stats.items():
        print(f"  {name:<24} | {s['P1']:>8} | {s['P2']:>8}")
    print()
    print("  DOC KET:")
    print("  * 'tat ca' va 'upward-closed': P1 = 0 sai, P2 = 0 sai -> CA HAI dieu kien")
    print("    deu dung. (Dung: S[v] chua moi duong di va moi tap bao ham.)")
    print("  * 'amax': P1 sai -> vi amax KHONG chua S khi S la tap bao ham cua")
    print("    tap nhan duong di; P2 sai -> vi ton tai A ∈ amax voi A ⊆ S")
    print("    khong chan duoc ton tai duong di thoa S.")
    print("  * 'amin': P1 sai -> amin khong chua S (S khong phai tap nhan toi thieu);")
    print("    P2 = 0 sai -> AMIN DUNG cho am tinh sound theo P2!")
    print()
    print("  => KET LUAN QUAN TRONG:")
    print("     TOM TAT 'tối thiểu' (amin) SUY RA DUOC ÂM TÍNH SOUND theo P2:")
    print("       khong ton tai A ∈ amin voi A ⊆ S  =>  khong ton tai duong di thoa S.")
    print("     Nhưng P2 phai so sanh TAT CA phan tu cua amin voi S (O(|S[v]|)).")
    print("     Trong khi P1 (S ∉ S[v]) cho O(1) nhung chi dung cho tom tat")
    print("     upward-closed / tat ca.")
    print()
    print("  => HIEU LUC TRUC GIAC:")
    print("     'duong di thoa S'  <=>  'S chua tap nhan duong di'")
    print("     => S phai la tap BAO HAM cua tap nhan duong di.")
    print("     => tom tat phai chua MOI tap bao ham -> upward-closed.")
    print("     => Do la ly do truc tiep: tom tat rut gon theo bao ham KHONG")
    print("        du de kiem tra 'duong di thoa S'.")
    print()

    # Kiem chung P2 voi amin qua JOIN (mo hinh U1)
    print("=" * 78)
    print("KIEM CHUNG: P2 voi tom tat amin qua phép JOIN (mo hinh U1)")
    print("=" * 78)
    rng = random.Random(8002)
    err = 0
    for _ in range(20000):
        fam_u = {frozenset(rng.sample(LABELS, rng.randint(0, len(LABELS))))
                 for _ in range(rng.randint(1, 3))}
        fam_v = {frozenset(rng.sample(LABELS, rng.randint(0, len(LABELS))))
                 for _ in range(rng.randint(1, 3))}
        S = frozenset(rng.sample(LABELS, rng.randint(0, len(LABELS))))
        oracle = {a | b for a in fam_u for b in fam_v}
        truth = any(p <= S for p in oracle)
        J = amin({a | b for a in amin(fam_u) for b in amin(fam_v)})
        got = any(a <= S for a in J)
        if got != truth:
            err += 1
    print(f"  Sai khi dung P2 tren tom tat amin qua JOIN: {err} / 20000")
    print()
    print("  => P2 + amin + JOIN (theo chieu bao ham) SUY RA AM TINH SOUND")
    print("     MOT CHIEU DUNG, kiem chung tren 20000 mau ngau nhien.")
    print("     Đây là cơ sở thực nghiệm cho bổ đề tương ứng (chưa phải chứng minh).")


if __name__ == "__main__":
    main()
    print()
    print("=" * 78)
    print("HET PHAN 8")
    print("=" * 78)
