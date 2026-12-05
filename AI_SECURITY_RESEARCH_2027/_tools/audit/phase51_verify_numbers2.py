"""Phase 51 - phan biet hai phep kiem tra am tinh tren tom tat amax.

Phep A (thanh vien):   am tinh sound  <=>  S not in S[v]
Phep B (bao ham nguoc): am tinh sound  <=>  khong ton tai x in S[v] voi x subset S

Cau hoi: phep nao dung voi amax? ket qua co phu thuoc cau truc hay khong?
"""
from __future__ import annotations

import itertools
import random

ALPHA = ["a", "b", "c"]
ALL = [frozenset(c) for k in range(len(ALPHA) + 1)
       for c in itertools.combinations(ALPHA, k)]


def amax(fam):
    fs = list(fam)
    return [x for x in fs if not any(x < y for y in fs)]


def amin(fam):
    fs = list(fam)
    return [x for x in fs if not any(y < x for y in fs)]


def upward(fam):
    return {C for C in ALL if any(p <= C for p in fam)}


def rand_family(rng, maxlen=4):
    return {frozenset(rng.sample(ALPHA, rng.randint(0, len(ALPHA))))
            for _ in range(rng.randint(1, maxlen))}


def main() -> None:
    print("=" * 72)
    print("PHAN BIET HAI PHEP KIEM TRA AM TINH (20 000 mau)")
    print("=" * 72)
    rng = random.Random(20261205)
    N = 20_000
    # phep thanh vien: S not in S[v]
    mem = {"amax": 0, "amin": 0, "upward": 0}
    # phep bao ham nguoc: khong ton tai x in S[v] voi x subset S
    sub = {"amax": 0, "amin": 0, "upward": 0}
    for _ in range(N):
        fam = rand_family(rng)
        S = rng.choice(ALL)
        exists = any(p <= S for p in fam)  # ton tai duong di thoa S
        if exists:
            continue  # chi xet truong hop KHONG co duong di thoa S
        # phep thanh vien
        if S in set(amax(fam)):
            mem["amax"] += 1
        if S in set(amin(fam)):
            mem["amin"] += 1
        if S in upward(fam):
            mem["upward"] += 1
        # phep bao ham nguoc
        if any(x <= S for x in amax(fam)):
            sub["amax"] += 1
        if any(x <= S for x in amin(fam)):
            sub["amin"] += 1
        if any(x <= S for x in upward(fam)):
            sub["upward"] += 1

    print("Vi pham am tinh sound (truong hop khong co duong di thoa S):")
    print(f"{'bien':<12}{'phep A (S in S[v])':>22}{'phep B (khong co x subset S)':>30}")
    for k in ("amax", "amin", "upward"):
        print(f"{k:<12}{mem[k]:>22}{sub[k]:>30}")
    print()
    print("GHI CHU: 'upward' o phep B luon tra loi dung vi upward-closed")
    print("chua MOI tap bao ham -> 'khong co x subset S' tuong duong")
    print("'S khong thuoc tap bao ham'.")
    print()

    # ---- vi du cuc the cho phep B voi amax ----
    print("=" * 72)
    print("VI DU CUC THE cho phep B voi amax (tinh phan tich)")
    print("=" * 72)
    found = 0
    rng2 = random.Random(7)
    for _ in range(200000):
        fam = rand_family(rng2)
        S = rng2.choice(ALL)
        exists = any(p <= S for p in fam)
        if not exists and any(x <= S for x in amax(fam)):
            print(f"  fam  = {sorted(map(sorted, fam))}")
            print(f"  S    = {sorted(S)}")
            print(f"  amax = {sorted(map(sorted, amax(fam)))}")
            print(f"  -> co x subset S trong amax, nhung khong duong di nao thoa S.")
            found += 1
            if found >= 3:
                break
    if not found:
        print("  KHONG tim thay vi du -> phep B co the DUNG voi amax trong mau nay.")
    print()

    # ---- chung minh bang truong hop goc ----
    print("=" * 72)
    print("PHAN TICH CAU TRUC")
    print("=" * 72)
    fam = {frozenset({"a"}), frozenset({"a", "b"})}
    print(f"  fam = {sorted(map(sorted, fam))}")
    print(f"  amax(fam) = {sorted(map(sorted, amax(fam)))}   (chi giu {a,b})")
    print(f"  amin(fam) = {sorted(map(sorted, amin(fam)))}   (chi giu {a})")
    print(f"  S = {{a}}")
    print(f"    -> duong di thoa S? {any(p <= frozenset({'a'}) for p in fam)}")
    print(f"    -> phep B voi amax: co x={{a,b}} subset S={{a}}? "
          f"{any(x <= frozenset({'a'}) for x in amax(fam))}  -> SAI? "
          f"{any(x <= frozenset({'a'}) for x in amax(fam)) and not any(p <= frozenset({'a'}) for p in fam)}")
    print(f"    -> phep B voi amin: co x subset S? "
          f"{any(x <= frozenset({'a'}) for x in amin(fam))}")
    print()
    print("  => amax mat phan tu toi thieu -> phep B co the SAI.")
    print("  => amin giu phan tu toi thieu -> phep B DUNG.")


if __name__ == "__main__":
    main()
