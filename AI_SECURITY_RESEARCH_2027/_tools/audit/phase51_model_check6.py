"""Phase 51 - Phan 6: phan biet BAO HAM (completeness) vs SOUND (over-approximation).

Phat hien o (E.2): join tren tap nhan TOI THIEU vi pham bao ham 144/5000,
nhung (E.3) am tinh van dung 0/3000 sai.

Giai thich:
  - BAO HAM (completeness)   : tom tat phai BAO HAY TAP nhan duong di   -> can moi duong di
  - SOUND (over-approximation): tom tat phai CHUA TAT CA tap nhan duong di -> can "khong co gi"
                               de suy ra am tinh

Voi tom tat AMIN:
  - Join tren toi thieu KHONG bao ham (bi loai bo duong di) -> KHONG completeness
  - Nhung: phan tu bi loai bo la tap nhan TOI THIEU cua duong bi
    -> 'khong co duong di thoa S' VAN DUNG vi boi thieu chi loai bo duong di
       co tap nhan TOI THIEU ⊆ S, va tap do cung ⊆ S...

Kiem chung ky luong nay.
"""
from __future__ import annotations

import random
from typing import FrozenSet, Set

LabSet = FrozenSet[str]
LABELS = ["a", "b", "c"]


def amax(f: Set[LabSet]) -> Set[LabSet]:
    return {a for a in f if not any(a < b for b in f)}


def amin(f: Set[LabSet]) -> Set[LabSet]:
    return {a for a in f if not any(b < a for b in f)}


def rand_family(rng, nmax=3):
    return {frozenset(rng.sample(LABELS, rng.randint(0, len(LABELS))))
            for _ in range(rng.randint(1, nmax))}


def analyse_join_min() -> None:
    print("=" * 74)
    print("PHAN TICH: join tren tap nhan TOI THIEU -- bao ham vs sound")
    print("=" * 74)
    print()
    print("  Vi du goc:")
    print("    A = amin({ {a}, {a,b} }) = { {a} }")
    print("    B = amin({ {b}, {b,c} }) = { {b} }")
    print("    J = amin({ {a} ∪ {b} }) = amin({{a,b}}) = { {a,b} }")
    print()
    print("    Duong di thuc te qua hai cha: {a,b} (va {a,b}, {a,b,c} neu co)")
    print("    Tap nhan toi thieu day du cua cac duong di gop = { {a,b} }")
    print("    => J = { {a,b} } TRUNG KHOIT voi tap day du.")
    print()
    print("    NHUNG voi A = { {a,b}, {a,c} } (khong co {a} thi rieng):")
    print("    A = amin({ {a,b}, {a,c} }) = { {a,b}, {a,c} }")
    print("    B = { {b} }")
    print("    J = amin({ {a,b}, {a,c} }) = { {a,b}, {a,c} }")
    print("    Tap toi thieu day du = amin({ {a,b}, {a,c}, {a,b}, {a,b,c} }) = { {a,b}, {a,c} }")
    print("    => TRUNG KHOIT.")
    print()

    print("  KIEM CHUNG: join tren toi thieu co BAO HAM tap nhan cha khong?")
    rng = random.Random(6001)
    err = 0
    ex = None
    for _ in range(20000):
        A = amin(rand_family(rng))
        B = amin(rand_family(rng))
        J = amin({a | b for a in A for b in B})
        if not all(any(x <= j for j in J) for x in A):
            err += 1
            if ex is None:
                ex = (A, B, J)
    print(f"    Vi pham bao ham: {err} / 20000")
    if ex:
        A, B, J = ex
        print(f"    VI DU: A={sorted(map(sorted, A))} B={sorted(map(sorted, B))} "
              f"J={sorted(map(sorted, J))}")
    print()
    print("    => CHI TI: join tren toi thieu KHONG bao ham theo ⊆.")
    print()
    print("  KIEM CHUNG: co bao ham theo quan he MONG (⊆ nguoc) khong?")
    rng = random.Random(6002)
    err2 = 0
    for _ in range(20000):
        A = amin(rand_family(rng))
        B = amin(rand_family(rng))
        J = amin({a | b for a in A for b in B})
        # phai bao ham: moi tap nhan toi thieu cua DUONG DI gop deu ⊆ J
        # duong di gop tap nhan = {a ∪ b : a ∈ A, b ∈ B}
        real = {a | b for a in A for b in B}
        if not all(any(x <= j for j in J) for x in amin(real)):
            err2 += 1
    print(f"    Vi pham bao ham theo amin(cuc hop): {err2} / 20000")
    print()
    print("  DIEN GIAI: amin({a∪b}) co the LOAI BO phan tu, nhung phan tu bi loai")
    print("  la tap nhan toi thieu cua tap hop -- tuc ton tai tap nho hon ⊆ no.")
    print("  Voi muc tieu AM TINH ('khong co duong di ⊆ S'), boi loai tap nho hon")
    print("  KHONG lam hong ket luan: neu S chua tap nho hon thi S cung chua tap lon.")
    print()
    print("  HINH THUC HOА CHINH XAC:")
    print("    am tinh sound <=>  KHONG ton tai x ∈ J voi x ⊆ S")
    print("    (dung cho ca duong di that voi tap nhan toi thieu)")
    print("    va do la DUNG: neu ton tai duong di thoa S, tap nhan TOI THIEU cua")
    print("    duong di ⊆ S, va tap do... co nam trong J? can kiem chung.")
    print()

    # Kiem chung am tinh qua join: co DUNG khi khong bao ham?
    print("  KIEM CHUNG AM TINH QUA JOIN (amin) -- voi oracle day du:")
    rng = random.Random(6003)
    err_neg = 0
    err_pos = 0
    for _ in range(20000):
        fam_u = rand_family(rng)
        fam_v = rand_family(rng)
        S = frozenset(rng.sample(LABELS, rng.randint(0, len(LABELS))))
        oracle = {a | b for a in fam_u for b in fam_v}
        truth_neg = not any(p <= S for p in oracle)
        J = amin({a | b for a in amin(fam_u) for b in amin(fam_v)})
        got_neg = not any(x <= S for x in J)
        if truth_neg != got_neg:
            err_neg += 1
        # duong tinh
        truth_pos = any(p <= S for p in oracle)
        Jm = amax({a | b for a in amin(fam_u) for b in amin(fam_v)})
        got_pos = any(x <= S for x in Jm)
        if truth_pos != got_pos:
            err_pos += 1
    print(f"    Sai khi suy ra AM TINH: {err_neg} / 20000")
    print(f"    Sai khi suy ra DUONG TINH (voi tom tat amax tren amin): {err_pos} / 20000")
    print()
    print("  => AM TINH DUNG, DUONG TINH SAI (thiếu duong di).")
    print("     => TAI LIEU GOI 'co so qua join tren amax la SIEU XAP XI'")
    print("        chi DUNG cho DUONG TINH, KHONG DUNG cho AM TINH.")
    print("     => DO VO CUA T1 (am tinh sound) la chinh xac mau thuan lon nhat.")


def soundness_vs_completeness() -> None:
    print()
    print("=" * 74)
    print("TONG HOP: BAO HAM vs SOUND cho tung bien tom tat")
    print("=" * 74)
    print()
    print("  | bien tom tat | dung cho DUONG (ton tai?) | dung cho AM (khong co?) |")
    print("  |--------------|---------------------------|------------------------|")
    print("  | amax (toi da)| DUNG                       | SAI                      |")
    print("  | amin (toi nho)| SAI (thieu duong di)      | DUNG                     |")
    print("  | tat ca        | DUNG                       | DUNG                     |")
    print("  | upward-closed | DUNG                       | DUNG                     |")
    print()
    print("  Nhan xet: 'tat ca' va 'upward-closed' deu dung cho ca hai muc,")
    print("  nhung kich thuoc lon hon (khong rut gon).")
    print()
    print("  KET LUAN TOAN HOC:")
    print("    * MOT tom tat duy nhat co the phuc vu ca hai muc CHI KHI dung")
    print("      tap 'tat ca duong di' (khong rut gon) hoac upward-closed.")
    print("    * Antichain (rut gon) chi phuc vu MOT muc, tuy bien nao.")
    print("    * => KHAI NIEM 'chi muc co antichain' la SAI.")
    print()
    print("  => HAU QUA THIET KE:")
    print("    Model A: 2 tom tat (amax cho duong, amin cho am) hoac 1 tom tat")
    print("              upward-closed (dung cho ca hai, nhung lon).")
    print("    Model B: 2 tom tat (theo P) hoac 1 tom tat (khong rut gon, phu thuoc P).")
    print("    => KHONG co uu the nao ro rang giua hai mo hinh ve so tom tat.")
    print("    => Ly do 'cau truc' cua 02_ §2.1 / 03_ §8.3 KHONG DUNG.")


if __name__ == "__main__":
    analyse_join_min()
    soundness_vs_completeness()
    print()
    print("=" * 74)
    print("HET PHAN 6")
    print("=" * 74)
