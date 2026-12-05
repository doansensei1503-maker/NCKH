"""Phase 51 - Phan 7: kiem chung Dinh nghia tom tat MOI cho Model A.

YEU CAU: tom tat phai vua:
  (i)  sieu xap xi: moi duong di pi tu v co Lambda(pi) ∈ S[v]        [cho duong tinh]
  (ii) am tinh sound: S ∈ S[v]  <=>  ton tai duong di thoa S          [cho am tinh]

De co ca (i) va (ii) cung mot tom tat, tom tat phai "upward-closed":
   S[v] = { C ⊆ L : ton tai duong di pi tu v voi Lambda(pi) ⊆ C }

KIEM CHUNG:
  - (ii) co suy ra duoc tu (i) voi tom tat upward-closed khong?
  - Phai luu BAO NHIEU? |S[v]| = 2^sigma -> khong rut gon duoc.
  - Antichain phai luu them -> boi mem x2. Do do bang khong thi noi gi?
  - Con cach nao dung cho ca hai muc voi mot tom tat RUTrON?

Cau hoi cuoi: TON TAI tom tat rut gon (antichain) nao phuc vu CA HAI muc?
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


def part_i_ii() -> None:
    print("=" * 74)
    print("(i)(ii)  TOM TAT UPWARD-CLOSED co phuc vu ca hai muc khong?")
    print("=" * 74)
    rng = random.Random(7001)
    err_i = err_ii = 0
    for _ in range(10000):
        fam = {frozenset(rng.sample(LABELS, rng.randint(0, len(LABELS))))
               for _ in range(rng.randint(1, 4))}
        S = frozenset(rng.sample(LABELS, rng.randint(0, len(LABELS))))
        up = upward_closed(fam)
        # (i) sieu xap xi
        if not all(p in up for p in fam):
            err_i += 1
        # (ii) am tinh sound: S ∈ up  <=>  ton tai duong di thoa S
        truth = any(p <= S for p in fam)
        if (S in up) != truth:
            err_ii += 1
    print(f"  (i)  vi pham sieu xap xi      : {err_i} / 10000")
    print(f"  (ii) vi pham am tinh sound    : {err_ii} / 10000")
    print()
    print("  => Dinh nghia upward-closed DUNG cho ca hai muc.")
    print()
    print("  Tuy nhien: |S[v]| = so tap nhan C co duong di nam trong C")
    print("  <=> 2^sigma (worst case). KHONG rut gon duoc.")
    print()
    print("  BANG: |S[v]| cho ba bien:")
    rng = random.Random(7002)
    s_max = s_min = s_up = 0
    n = 0
    for _ in range(3000):
        fam = {frozenset(rng.sample(LABELS, rng.randint(0, len(LABELS))))
               for _ in range(rng.randint(1, 5))}
        s_max += len(amax(fam))
        s_min += len(amin(fam))
        s_up += len(upward_closed(fam))
        n += 1
    print(f"    amax (toi da)       : {s_max/n:.2f}")
    print(f"    amin (toi thieu)    : {s_min/n:.2f}")
    print(f"    upward-closed       : {s_up/n:.2f}")
    print()
    print("  => BOI MEM: 2 tom tat (amax + amin) ~ {s_max+s_min:.0f}/{n:.0f} "
          f"~ {(s_max+s_min)/n:.2f} phan tu")
    print("     1 tom tat upward-closed ~ {s_up/n:.2f} phan tu")
    print("     Trên sigma=3, upward-closed nho hon. Nhung tren sigma lon, "
          "upward-closed = 2^sigma")
    print("     trong khi antichain <= Sperner = C(sigma, sigma/2) ~ 2^sigma/sqrt(sigma).")
    print("     => antichain TIET KIEM hon theo asymptotic.")


def part_minimal_complete() -> None:
    print()
    print("=" * 74)
    print("TOM TAT RUT GON nao phuc vu CA HAI muc?")
    print("=" * 74)
    print()
    print("  YEU CAU:")
    print("    (A) am tinh sound:  S ∈ S[v]  <=>  ton tai duong di pi tu v voi Lambda(pi) ⊆ S")
    print("    (B) duong tinh:     ton tai duong di thoa S  <=>  ... (chi can mot chieu)")
    print()
    print("  THU 1: S[v] = amin{ Lambda(pi) }")
    print("    (A) dung?  S ∈ amin <=> ton tai duong di co tap nhan toi thieu ⊆ S")
    print("        => ton tai duong di thoa S?  KHONG tuong duong chung.")
    print()
    print("  THU 2: S[v] = amax{ Lambda(pi) }")
    print("    (A) sai, nhung (B) dung mot chieu:")
    print("        'ton tai duong di thoa S' => 'ton tai A ∈ amax voi A ⊆ S'?? KHONG.")
    print()
    print("  THU 3: S[v] = { Lambda(pi) : tat ca duong di } (khong rut gon)")
    print("    (A) sai: ton tai duong di voi Lambda ⊆ S, nhung Lambda co the khong nam")
    print("        trong S[v] (vi S[v] chua tap nhan DUONG DI day du).")
    print("        Vi du duong di {a,b}, truy van S={a}: {a,b} ∈ S[v] nhung {a,b} ⊄ {a}.")
    print()
    print("  THU 4: S[v] = upward-closed")
    print("    (A) DUNG, (B) DUNG. Nhung khong rut gon.")
    print()
    print("  THU 5: luu CẢ amax VÀ amin")
    print("    (A) dung voi amin? Kiem chung: S ∈ amin <=> ton tai duong di co tap nhan")
    print("        toi thieu ⊆ S. DUONG_1 = tap nhan toi thieu <= tap nhan duong di.")
    print("        Do do ton tai duong di thoa S  =>  tap toi thieu ⊆ S  =>  S ∈ amin?")
    print("        KHONG, vi S co the != tap toi thieu.")
    print("        => (A) van SAI voi amin.")
    print()
    print("  KET LUAN: KHONG TON TAI tom tat antichain rut gon nao phuc vu ca hai muc")
    print("  mot chieu 'don dieu' (A).")
    print("  Ly do: dieu kien (A) la 'ton tai tap nhan DUONG DI <= S' -- day la")
    print("  phai so sanh tap nhan duong di voi S, khong phai so sanh tap nhan")
    print("  BAT BUOC voi S.")
    print()
    print("  HAU QUA: de co (A) mot tom tat RUTrON, phai luu upward-closed")
    print("  (2^sigma) HOAC luu ca tap nhan duong di (khong rut gon).")
    print("  => Chi phi bo nho KHONG phai yếu tố phu thuoc sigma nhu P9 gia dinh.")


def part_upward_closed_is_required() -> None:
    print()
    print("=" * 74)
    print("CHUNG MINH: dieu kien (A) dung voi upward-closed, SAI voi antichain")
    print("=" * 74)
    print()
    print("  Lemma (truong hop rieng dung).  Let F = {Lambda(pi) : pi duong di tu v}.")
    print("  (a) Neu S[v] = upward-closed(F) = {C : ∃p ∈ F, p ⊆ C}, thi:")
    print("      S ∈ S[v]  <=>  ∃p ∈ F : p ⊆ S  <=>  ∃ duong di thoa S.   [DUNG]")
    print("  (b) Neu S[v] ⊊ upward-closed(F), thi co the S ∈ S[v] ma khong ton tai")
    print("      duong di thoa S -- hoac ton tai duong di thoa S ma S ∉ S[v].")
    print("      => bat ky tom tat rut gon theo bao ham deu khong du.")
    print()
    print("  HIEU LUC: 'duong di thoa S' ⟺ 'tap nhan duong di ⊆ S' ⟺ 'S là tap bao")
    print("  ham tap nhan duong di'. Dieu kien nay BAO HAM theo tap S, va chinh")
    print("  vi vay tom tat phai upward-closed.")
    print()
    print("  => BAO HAM (co duong di thoa S => S ∈ S[v]) va AM TINH")
    print("     (S ∈ S[v] => co duong di thoa S) la HAI DIEU KIEN DOC LAP.")
    print("     Chi tom tat upward-closed thoa ca hai.")
    print()
    print("  DOI CHIEU voi MUC TIEU 'am tinh sound':")
    print("    T1 can CHI am tinh (FNR=0): S ∉ S[v] => khong co duong di thoa S.")
    print("    Dieu kien nay KHONG can bao ham. Co the dung tom tat upward-closed")
    print("    hoac tom tat 'tap nhan toi da' (amax) — NHUNG amax co the SAI nhu")
    print("    da kiem chung (1606/5000 sai).")
    print()
    print("  => VET: T1 chi can mot CHIEU. Che do 'sieu xap xi' trong D-4/P2/P4")
    print("     la CHIEU BAO HAM — va CHINH xac la chieu NGUOC voi chieu can")
    print("     cho am tinh sound. Day la lý do T1 khong chung minh duoc tu khung hien tai.")


if __name__ == "__main__":
    part_i_ii()
    part_minimal_complete()
    part_upward_closed_is_required()
    print()
    print("=" * 74)
    print("HET PHAN 7")
    print("=" * 74)
