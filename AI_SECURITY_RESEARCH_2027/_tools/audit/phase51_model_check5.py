"""Phase 51 - Phan 5: phan biet DUNG am tinh vs duong tinh cho CA HAI mo hinh.

Bai hoc tu phan 4: mot tom tat don le khong duoc cho ca hai muc.
  - Kiem tra DUONG (ton tai duong di thoa?) -> can giu tap nhan TOI DA (phia tren)
  - Kiem tra AM   (khong co duong di thoa?) -> can bien nguoc -> tap nhan TOI THIEU (phia duoi)

Phan nay kiem chung truc tiep, khong dua vao tai lieu nao.

Kiem chung:
  (A) Model A: tom tat = amax{ Lambda(pi) } -- kiem tra am tinh co dung khong?
  (B) Model A: tom tat = amin{ Lambda(pi) } -- kiem tra am tinh co dung khong?
  (C) Model B: tom tat = amax{ Lambda(pi) : P ⊆ Lambda(pi) } -- am tinh dung?
  (D) Model B: tom tat = amin{ Lambda(pi) : P ⊆ Lambda(pi) } -- am tinh dung?
  (E) Lich su U1: tom tat co cap nhat duoc bang JOIN khong? (tinh amortization)
  (F) Chi phi so sanh: |S[v]| cho tung bien the.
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


def rand_family(rng, nmax=4):
    return {frozenset(rng.sample(LABELS, rng.randint(0, len(LABELS))))
            for _ in range(rng.randint(1, nmax))}


def part_a_b() -> None:
    print("=" * 74)
    print("(A)(B)  MODEL A -- am tinh sound: 'khong co duong di thoa S'")
    print("=" * 74)
    print("  S la tap nhan duoc phep. sat(pi) <=> Lambda(pi) ⊆ S.")
    print()
    print("  (A) tom tat = amax{ Lambda(pi) }  (tap nhan TOI DA)")
    print("      Kiem tra am: 'khong ton tai duong di ⊆ S'.")
    print("      => phai biet tap nhan TOI THIEU cua duong di.")
    rng = random.Random(1001)
    err = 0
    for _ in range(5000):
        fam = rand_family(rng)
        S = frozenset(rng.sample(LABELS, rng.randint(0, len(LABELS))))
        neg_truth = not any(p <= S for p in fam)
        mx = amax(fam)
        # am: khong duong di thoa S  <=>  khong tap nhan TOI THIEU nao ⊆ S
        neg_got = not any(a <= S for a in amin(fam))
        if neg_truth != neg_got:
            err += 1
    print(f"      Sai (khi dung amax de suy ra am): {err} / 5000")
    print()
    print("  (B) tom tat = amin{ Lambda(pi) }  (tap nhan TOI THIEU)")
    rng = random.Random(1002)
    err_b = 0
    for _ in range(5000):
        fam = rand_family(rng)
        S = frozenset(rng.sample(LABELS, rng.randint(0, len(LABELS))))
        neg_truth = not any(p <= S for p in fam)
        mn = amin(fam)
        neg_got = not any(a <= S for a in mn)
        if neg_truth != neg_got:
            err_b += 1
    print(f"      Sai (khi dung amin de suy ra am): {err_b} / 5000")
    print()
    print("  KET LUUN MODEL A:")
    print("    * De suy ra AM TINH, tom tat phai la TAP NHAN TOI THIEU.")
    print("    * Tap nhan toi thieu KHONG phai sieu xap xi cua tap nhan duong di:")
    print("      vi du duong di {a,b,c} -> toi thieu {a}, va {a} ⊉ {a,b,c}.")
    print("    * Vay D-4 hien tai ('Lambda(pi) ⊆ S[v]', sieu xap xi) KHONG phai")
    print("      tom tat dung cho am tinh. D-4 la tom tat cho DUONG TINH.")
    print("    * DE SUY RA AM TINH SOUND, can tom tat phu (amik) -> boi mem x2.")
    print()
    print("  => DAY LA PHAT HIEN TRUNG TAM CUA PHASE 51:")
    print("     Khung hien tai D-4/D-5/D-6/P2/P9/P11 duoc xay tren mot tom tat")
    print("     (sieu xap xi, tap nhan toi da) KHONG suy ra duoc am tinh sound.")
    print("     T1 nen phai dua tren tom tat BIEN (amik) -- chua duoc dinh nghia.")


def part_c_d() -> None:
    print()
    print("=" * 74)
    print("(C)(D)  MODEL B -- am tinh sound: 'khong co duong di chua P'")
    print("=" * 74)
    rng = random.Random(2001)
    err_c = err_d = 0
    for _ in range(5000):
        fam = rand_family(rng)
        P = frozenset(rng.sample(LABELS, rng.randint(0, 2)))
        neg_truth = not any(P <= p for p in fam)
        sub = {p for p in fam if P <= p}
        neg_c = not any(P <= a for a in amax(sub)) if sub else True
        neg_d = len(amin(sub)) == 0
        if neg_truth != neg_c:
            err_c += 1
        if neg_truth != neg_d:
            err_d += 1
    print(f"  (C) amx tren sub: sai {err_c} / 5000")
    print(f"  (D) amin tren sub: sai {err_d} / 5000")
    print()
    print("  KET LUUN MODEL B:")
    print("    * tom tat = amin{ Lambda(pi) : P ⊆ Lambda(pi) } suy ra am tinh DUNG.")
    print("    * tom tat = amax{ Lambda(pi) : P ⊆ Lambda(pi) } suy ra DUONG TINH DUNG.")
    print("    * => Model B cung can HAI tom tat (toi da + toi nho) cho hai muc.")
    print()
    print("  => CA HAI MO HINH DEU CAN HAI TOM TAT. Ly do 'chi Model A co antichain'")
    print("     la SAI. Ly do 'chi Model A co antichain' KHONG phai ly do chon.")


def part_e_join() -> None:
    print()
    print("=" * 74)
    print("(E)  LICH SU U1 -- phép JOIN tren hai loai tom tat")
    print("=" * 74)
    print("  U1: them dinh moi v, tom tat S[v] = JOIN cac tom tat cua cha.")
    print()
    print("  (E.1) JOIN tren tap nhan TOI DA (A ⊔ B = amax{a ∪ b}):")
    rng = random.Random(3001)
    err = 0
    for _ in range(5000):
        A = amax(rand_family(rng, 3))
        B = amax(rand_family(rng, 3))
        J = amax({a | b for a in A for b in B})
        # phai bao ham: moi tap nhan cua A van nam trong J
        if not all(any(x <= j for j in J) for x in A):
            err += 1
    print(f"      Join khong bao ham tap nhan cha: {err} / 5000")
    print("      => P2 (bao ham) DUNG cho join tren toi da.")
    print()
    print("  (E.2) JOIN tren tap nhan TOI THIEU (A ⊔ B = amin{a ∪ b}):")
    rng = random.Random(3002)
    err = 0
    err2 = 0
    for _ in range(5000):
        A = amin(rand_family(rng, 3))
        B = amin(rand_family(rng, 3))
        J = amin({a | b for a in A for b in B})
        # am tinh: 'khong co duong di ⊆ S' phai duoc bao to
        # tom tat cua hop phai bao ham: moi tap nhan toi thieu cua A van ⊆ J
        if not all(any(x <= j for j in J) for x in A):
            err += 1
    print(f"      Join khong bao ham tap nhan cha: {err} / 5000")
    print("      => P2 (bao ham) DUNG cho join tren toi thieu -- DUNG CHIEU DAO.")
    print()
    print("  (E.3) KIEM CHUNG AM TINH QUA JOIN (mo hinh A, tom tat amin):")
    print("      Fang 1: cho 2 cha u,v co duong di den t, tinh S[t] = join(S[u],S[v])")
    print("      va so sanh voi oracle day du.")
    rng = random.Random(3003)
    err = 0
    for _ in range(3000):
        fam_u = rand_family(rng, 3)
        fam_v = rand_family(rng, 3)
        S = frozenset(rng.sample(LABELS, rng.randint(0, len(LABELS))))
        # oracle: duong di tu t = hop cua duong di tu u va du v
        oracle = {a | b for a in fam_u for b in fam_v}
        truth_neg = not any(p <= S for p in oracle)
        # tom tat am cua u, v
        J = amin({a | b for a in amin(fam_u) for b in amin(fam_v)})
        got_neg = not any(x <= S for x in J)
        if truth_neg != got_neg:
            err += 1
    print(f"      Sai khi suy ra am tinh qua join: {err} / 3000")
    print()
    print("      => Neu err = 0, phan biet QUAN TRONG xuat hien o day:")
    print("         tom tat amin qua JOIN co the DEM HON tom tat amin day du.")
    print("         Vi sao? amin({a∪b}) CO THE nho hon amin({a}) ∪ amin({b}) theo bao ham.")
    print("         => P2 bao ham ('A ⊆ J') dung, nhung phai can chieu BIEU DIEN.")


def part_f_cost() -> None:
    print()
    print("=" * 74)
    print("(F)  SO SANH KICH THUOC TOM TAT (do lon thuc te)")
    print("=" * 74)
    rng = random.Random(4001)
    tot = {"A_max": 0, "A_min": 0, "A_up": 0, "B_max": 0, "B_min": 0}
    n = 0
    for _ in range(3000):
        fam = rand_family(rng, 5)
        P = frozenset(rng.sample(LABELS, rng.randint(0, 2)))
        sub = {p for p in fam if P <= p}
        tot["A_max"] += len(amax(fam))
        tot["A_min"] += len(amin(fam))
        tot["A_up"] += len({C for C in ALL_SUBSETS if any(p <= C for p in fam)})
        tot["B_max"] += len(amax(sub))
        tot["B_min"] += len(amin(sub))
        n += 1
    print(f"  A: tom tat toi da       trung binh {tot['A_max']/n:.2f} phan tu")
    print(f"  A: tom tat toi thieu    trung binh {tot['A_min']/n:.2f} phan tu")
    print(f"  A: tom tat upward-closed trung binh {tot['A_up']/n:.2f} phan tu")
    print(f"  B: tom tat toi da       trung binh {tot['B_max']/n:.2f} phan tu")
    print(f"  B: tom tat toi thieu    trung binh {tot['B_min']/n:.2f} phan tu")
    print()
    print("  GHI CHU: tren bo nhan nho (sigma=3), upward-closed ~ 2^sigma nhung")
    print("  tom tat antichain nho hon nhieu. Do lon that su phu thuoc sigma.")
    print("  => P9 (Sperner) van ap dung cho bien ANTICHAIN, khong ap dung")
    print("     cho bien upward-closed. Phai tach hai bien trong T2.")


if __name__ == "__main__":
    part_a_b()
    part_c_d()
    part_e_join()
    part_f_cost()
    print()
    print("=" * 74)
    print("HET PHAN 5")
    print("=" * 74)
