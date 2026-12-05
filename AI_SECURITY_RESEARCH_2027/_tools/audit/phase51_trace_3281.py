"""Phase 51 - truy nguyen con so '3 281 / 10000' trong audit.

Ung vien:
 (U1) amax, phep thanh vien  S in amax(F)
 (U2) amax, phep bao ham nguoc, CO duong di rong
 (U3) amax, phep bao ham nguoc, BO duong di rong
 (U4) amax, phep thanh vien, BO duong di rong
 (U5) tap tat ca duong di, phep thanh vien
"""
from __future__ import annotations

import itertools
import random

ALPHA = ["a", "b", "c"]
ALL = [frozenset(c) for k in range(len(ALPHA) + 1)
       for c in itertools.combinations(ALPHA, k)]


def amax(fam):
    fs = list(fam)
    return {x for x in fs if not any(x < y for y in fs)}


def amin(fam):
    fs = list(fam)
    return {x for x in fs if not any(y < x for y in fs)}


def main() -> None:
    print("=" * 74)
    print("TRUY NGUYEN CON SO 3281 / 10000")
    print("=" * 74)
    N = 10_000
    rng = random.Random(4242)

    res = {k: 0 for k in ("U1", "U2", "U3", "U4", "U5")}
    n_cases = 0
    for _ in range(N):
        fam = {rng.choice(ALL) for _ in range(rng.randint(1, 4))}
        S = rng.choice(ALL)
        fam_nr = {p for p in fam if p}
        if any(p <= S for p in fam):
            continue
        n_cases += 1
        am = amax(fam)
        an = amin(fam)
        if S in am:
            res["U1"] += 1
        if any(x <= S for x in am):
            res["U2"] += 1
        if any(x <= S for x in amax(fam_nr)):
            res["U3"] += 1
        if S in amax(fam_nr):
            res["U4"] += 1
        if S in fam:
            res["U5"] += 1
    print(f"  So truong hop can kiem tra (khong co duong di thoa S): {n_cases}")
    for k in ("U1", "U2", "U3", "U4", "U5"):
        print(f"    {k}: {res[k]:>6} / {N}")
    print()
    print("  GHI CHU: 3 281 / 10 000 = 32.81%")
    print()

    print("=" * 74)
    print("BIEN THE: SAI O CHIEU DUONG TINH (truth = co duong di thoa S)")
    print("=" * 74)
    res2 = {k: 0 for k in ("amax_sub", "amax_member", "amin_sub", "amin_member")}
    rng2 = random.Random(4242)
    for _ in range(N):
        fam = {rng.choice(ALL) for _ in range(rng.randint(1, 4))}
        S = rng.choice(ALL)
        truth = any(p <= S for p in fam)
        am = amax(fam)
        an = amin(fam)
        if (any(x <= S for x in am)) != truth:
            res2["amax_sub"] += 1
        if (S in am) != truth:
            res2["amax_member"] += 1
        if (any(x <= S for x in an)) != truth:
            res2["amin_sub"] += 1
        if (S in an) != truth:
            res2["amin_member"] += 1
    for k, v in res2.items():
        print(f"    {k:<14}: {v:>6} / {N}")
    print()
    print("  -> 3281 co the la 'amin_sub' (sai o chieu duong tinh)?")


if __name__ == "__main__":
    main()
