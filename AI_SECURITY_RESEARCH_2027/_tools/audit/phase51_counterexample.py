"""Phase 51 - tim phan biet VI DU PHAN BAC cho amax voi phep B.

Cau hoi: ton tai hay khong ton tai bo F va tap S sao cho:
  (i)  ton tai p in F voi p subset S   (co duong di thoa S)
  (ii) khong ton tai x in amax(F) voi x subset S   (phep B bao "khong co")
Neu ton tai => phep B tren amax SAI cho am tinh sound.
"""
from __future__ import annotations

import itertools

ALPHA = ["a", "b", "c"]
ALL = [frozenset(c) for k in range(len(ALPHA) + 1)
       for c in itertools.combinations(ALPHA, k)]


def amax(fam):
    fs = list(fam)
    return {x for x in fs if not any(x < y for y in fs)}


def amin(fam):
    fs = list(fam)
    return {x for x in fs if not any(y < x for y in fs)}


def check(fam, S):
    fam = set(fam)
    S = frozenset(S)
    has_path = any(p <= S for p in fam)
    am = amax(fam)
    an = amin(fam)
    pB_amax = any(x <= S for x in am)
    pB_amin = any(x <= S for x in an)
    return has_path, pB_amax, pB_amin, am, an


def main() -> None:
    print("=" * 74)
    print("TIM VI DU PHAN BAC (toan bo tat ca tap con 2^ALPHA)")
    print("=" * 74)
    counter_am = 0
    counter_an = 0
    total = 0
    for k in range(1, len(ALL) + 1):
        for fam in itertools.combinations(ALL, k):
            fam = set(fam)
            for S in ALL:
                total += 1
                has_path, pB_amax, pB_amin, am, an = check(fam, S)
                if has_path and not pB_amax:
                    counter_am += 1
                    if counter_am <= 3:
                        print(f"  [PHAN BAC amax] fam={sorted(map(sorted,fam))} "
                              f"S={sorted(S)} amax={sorted(map(sorted,am))}")
                if has_path and not pB_amin:
                    counter_an += 1
    print()
    print(f"  Tong so cap (fam, S): {total}")
    print(f"  So phan bac cho phep B tren AMAX: {counter_am}")
    print(f"  So phan bac cho phep B tren AMIN: {counter_an}")
    print()

    if counter_am == 0:
        print("  => KHONG co phan bac: phep B tren amax DUNG cho am tinh sound.")
        print("     Ly do: neu x in amax(F) va x subset S thi x in F va x la duong di")
        print("     thoa S -> dung. Nguoc lai: neu ton tai p in F, p subset S, thi")
        print("     p khong nhat thieu co trong amax(F)? KHONG CHAC.")
        print()
        print("     Argument chinh xac cho phep B tren amax:")
        print("       am tinh sound <=> khong ton tai p in F voi p subset S")
        print("       phep B tren amax: khong ton tai x in amax(F) voi x subset S")
        print("       => amax(F) subset F, nen tap hop {x subset S : x in amax(F)}")
        print("          subset tap hop {x subset S : x in F}")
        print("       => phep B tren amax CO THE SAI (it hon) chu khong the sai nhieu.")
        print("       => Thuc te: 'khong ton tai x subset S trong amax(F)'")
        print("          KHONG suy ra 'khong ton tai p subset S trong F'.")
    else:
        print("  => TON TAI phan bac: phep B tren amax SAI cho am tinh sound.")


if __name__ == "__main__":
    main()
