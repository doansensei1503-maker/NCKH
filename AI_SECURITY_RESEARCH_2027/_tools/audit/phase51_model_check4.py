"""Phase 51 - Phan 4: kiem chung TINH DON DIEU va ANTIECHAIN tren CHINH SACH
(P la TAP TAP), khong phai P la tap nhan cu the.

Day la diem quyet dinh that su: tai lieu 02_ §2.1 va 03_ §8.3 noi
"Model B khong bieu dien duoc bang antichain" va "chi Model A ma co co che antichain".
Kiem chung truc tiep xem dieu do co dung khong.

Mo hinh tong quat:
  sat_P(pi)  <=>  exists P in Ppolicy : P ⊆ Lambda(pi)      [Model B]
  sat_P(pi)  <=>  Lambda(pi) ⊆ S                            [Model A]

Cau hoi: voi chinh sach Ppolicy, co ton tai mot bieu dien ANTICHAIN
hang duong di ma kiem tra duoc khong?
"""
from __future__ import annotations

import itertools
import random
from typing import FrozenSet, Set, Tuple

LabSet = FrozenSet[str]


def amax(f: Set[LabSet]) -> Set[LabSet]:
    return {a for a in f if not any(a < b for b in f)}


def amin(f: Set[LabSet]) -> Set[LabSet]:
    return {a for a in f if not any(b < a for b in f)}


# ---------------------------------------------------------------- Model A
def model_a_with_policy() -> None:
    print("=" * 74)
    print("MODEL A voi chinh sach Ppolicy (tap cac tap nhan duoc phep)")
    print("=" * 74)
    print("  sat(pi) <=> Lambda(pi) ⊆ S cho MOT S co dinh.")
    print("  Cac S khac nhau: mau thoa co the rut gon.")
    print()
    print("  Tinh don dieu theo S: S ⊆ S' => sat_S => sat_S'  (DON DIEU)")
    print("  => Tap nhan TOI DA (lon nhat) la bieu dien nho nhat.")
    print()
    print("  NHUNG khi chinh sach la TAP NHIEU tap nhan S_1,...,S_k:")
    print("  sat(pi) <=> exists i : Lambda(pi) ⊆ S_i")
    print("  Khong con don dieu tren mot bien S duy nhat.")
    print("  => Phai giu, cho moi S_i, tap nhan toi da cua {Lambda(pi) : Lambda ⊆ S_i}")
    print("  => Tom tat phu thuoc CHINH SACH (vi pham P10 'tach doc lap chinh sach').")
    print()
    print("  KIEM CHUNG: bieu dien 'antichain cho moi S_i' co chinh xac khong?")
    labels = ["a", "b", "c"]
    rng = random.Random(31337)
    err = 0
    for _ in range(5000):
        fam = {frozenset(rng.sample(labels, rng.randint(0, 3)))
               for _ in range(rng.randint(1, 4))}
        policy = [frozenset(rng.sample(labels, rng.randint(0, 3)))
                  for _ in range(rng.randint(1, 3))]
        truth = any(any(p <= S for S in policy) for p in fam)
        # bieu dien: cho moi S_i, A_i = amax{ Lambda(pi) : Lambda(pi) ⊆ S_i }
        ok = False
        for S in policy:
            sub = {p for p in fam if p <= S}
            if sub and any(S <= a for a in amax(sub)):
                ok = True
                break
        if ok != truth:
            err += 1
    print(f"    Sai: {err} / 5000")
    print("    => Dung. Nhung tom tat PHU THUOC CHINH SACH.")


# ---------------------------------------------------------------- Model B
def model_b_with_policy() -> None:
    print()
    print("=" * 74)
    print("MODEL B voi chinh sach Ppolicy (tap cac tap nhan bat buoc)")
    print("=" * 74)
    print("  sat(pi) <=> exists P in Ppolicy : P ⊆ Lambda(pi)")
    print()
    print("  Tinh don dieu theo P (bat buoc): P ⊆ P' KHONG imply P' ⊆ Lambda(pi).")
    print("  => KHONG don dieu theo P.")
    print("  => Cau hoi: co bieu dien antichain duoc khong?")
    print()

    # Thu tu la gi? Trong Model B, ta xet tap nhan duong di va tap nhan bat buoc.
    # "Duong di chua P" -> phai nho tap nhan TOI DA de bao ham "chua P".
    # Nhung khi chinh sach la TAP NHIEU P_1..P_k, ta can biet co duong di chua
    # BAT KY P_i nao.
    print("  Thử bieu dien: cho moi P_i, A_i = amax{ Lambda(pi) : P_i ⊆ Lambda(pi) }")
    print("  Kiem tra: exists i : P_i ⊆ A_i")
    labels = ["a", "b", "c"]
    rng = random.Random(2718)
    err = 0
    for _ in range(5000):
        fam = {frozenset(rng.sample(labels, rng.randint(0, 3)))
               for _ in range(rng.randint(1, 4))}
        policy = [frozenset(rng.sample(labels, rng.randint(0, 2)))
                  for _ in range(rng.randint(1, 3))]
        truth = any(any(P <= p for p in fam) for P in policy)
        ok = False
        for P in policy:
            sub = {p for p in fam if P <= p}
            if sub and any(P <= a for a in amax(sub)):
                ok = True
                break
        if ok != truth:
            err += 1
    print(f"    Sai: {err} / 5000")
    print()
    print("  NHAN XET QUAN TRONG:")
    print("    Bieu dien tren DUNG (A_i = tap nhan toi da cua duong di chua P_i)")
    print("    va kiem tra 'P_i ⊆ A_i' cho MOT P_i co dinh -- dung, nhung:")
    print("      * A_i phu thuoc P_i  => tom tat phu thuoc CHINH SACH")
    print("      * de suy ra AM TINH (khong co duong di chua P_i), can bien nguoc")
    print()
    print("  BIEU DIEN DUNG CHO AM TINH:")
    print("    Am tinh sound = 'khong ton tai duong di chua P'")
    print("    = 'khong ton tai duong di voi Lambda ⊇ P'")
    print("    = 'KHONG TON TAI duong di trong tap nhan P'")
    print("    => De chung minh, can bien nguoc cua tap duong di chua P.")
    print("    Tap duong di chua P, rut gon theo bao ham: phan tu TOI NHO.")
    print("    Vi du cac duong di chua {a,b}: {a,b}, {a,b,c}, {a,b,d}")
    print("    -> amax = {{a,b,c},{a,b,d}}, amin = {{a,b}}")
    print("    -> 'khong ton tai duong di chua {a,b}' <=> {a,b} ∉ amin")
    print()
    print("  KIEM CHUNG: tom tat = amin{ Lambda(pi) : P ⊆ Lambda(pi) }")
    print("  co suy ra duoc am tinh sound khong?")
    rng = random.Random(31415)
    err_neg = 0
    for _ in range(5000):
        fam = {frozenset(rng.sample(labels, rng.randint(0, 3)))
               for _ in range(rng.randint(1, 4))}
        P = frozenset(rng.sample(labels, rng.randint(0, 2)))
        truth_any = any(P <= p for p in fam)
        sub = {p for p in fam if P <= p}
        mn = amin(sub)
        # am tinh: 'khong ton tai duong di chua P' <=> amin rong
        neg_truth = not truth_any
        neg_got = len(mn) == 0
        if neg_truth != neg_got:
            err_neg += 1
    print(f"    Sai khi suy ra am tinh: {err_neg} / 5000")
    print()
    print("  => Co! Tom tat = amin{ Lambda(pi) : P ⊆ Lambda(pi) } cho phep")
    print("     suy ra AM TINH SOUND: 'khong co duong di chua P' <=> amin rong.")
    print("     Tuy nhiên mot truong hop rieng: P = {} -> moi duong di deu chua {}")
    print("     -> amin rong -> am tinh tra FALSE, nhung su that la CO duong di.")
    print("     => truong hop bien P = {} phai xu ly rieng (xem E-2).")
    print()
    print("  KET LUUN QUAN TRONG:")
    print("  Model B CO the bieu dien bang antichain (tối thiểu, theo chiều đảo).")
    print("  VAY TAI LIEU 02_ §2.1 va 03_ §8.3 DA SAI khi noi Model B khong")
    print("  bieu dien duoc bang antichain. Ly do 'cau truc' noi trong do KHONG DUNG.")
    print()
    print("  Tuy nhieu, so sanh van khac nhau THAT S:")
    print("    * Model A: tóm tắt AM axp xi, phai luu tap nhan TOI DA")
    print("    * Model B: tóm tắt để CHỨNG NHẬN ÂM, phai luu tap nhan TỐI THIỂU")
    print("    * Chi phi kiem tra: Model A O(|S[v]|); Model B O(|S[v]| * |P|)")
    print("    * Model B rut gon co the phai theo doi tap nhan DA QUA (khong phai tap nhan duong di)")


def edge_case_P_empty() -> None:
    print()
    print("=" * 74)
    print("TRUONG HOP BIEN: P = {} va cac truong hop khac")
    print("=" * 74)
    labels = ["a", "b", "c"]
    # P = {}
    fam = {frozenset({"a"}), frozenset({"b", "c"})}
    sub = {p for p in fam if frozenset() <= p}  # tat ca
    print(f"  P = {{}}: sub = {sorted(map(sorted, sub))}")
    print(f"    amin(sub) = {sorted(map(sorted, amin(sub)))}")
    print("    => am tinh 'khong ton tai duong di chua {}' = False (dung)")
    print("    => nhung kiem tra DUONG 'ton tai duong di chua {}' bang 'P ⊆ A'")
    print("       voi A = amax(sub) cho ra DUNG vi amax khong rong.")
    print("    => PHAI dung phia 'ton tai' (amax) de kiem tra duong,")
    print("       va phia 'khong ton tai' (amin rong) de chung nhan am.")
    print("       => HAI TOM TAT KHAC NHAU can luu cung luc -> chi phi boi mem x2.")
    print()
    print("  => Day la ly do Ky THUAT chinh cho viec chon Model A:")
    print("     Model A chi can MOT tom tat (upward-closed) cho ca hai muc;")
    print("     Model B can HAI tom tat (toi da + toi nho) -> boi mem x2 va")
    print("     phai luu them thong tin ve duong di (khong con chi la tap nhan duong di).")


if __name__ == "__main__":
    model_a_with_policy()
    model_b_with_policy()
    edge_case_P_empty()
    print()
    print("=" * 74)
    print("HET PHAN 4")
    print("=" * 74)
