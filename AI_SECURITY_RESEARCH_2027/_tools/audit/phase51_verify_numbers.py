"""Phase 51 - kiem chung lai cac con so trong SEMANTIC_CONSISTENCY_AUDIT.md.

Tach rieng:
  (1) am tinh sound tren cac bien tom tat tren 10000 mau (audit §2.3)
  (2) phan biet Model A/B tren 20000 mau (audit §1.2)
  (3) join tren tom tat toi thieu: bao ham co giu khong? am tinh co giu khong? (audit §2.4)
"""
from __future__ import annotations

import itertools
import random
from typing import Iterable

SIGMA = 3
ALPHA = ["a", "b", "c"]
ALL = list(itertools.chain.from_iterable(
    itertools.combinations(ALPHA, r) for r in range(SIGMA + 1)))
SETS = [frozenset(s) for s in ALL]
N = 10_000
SEED = 20261205


def amax(fam: Iterable[frozenset]) -> list[frozenset]:
    """Tap phan tu TOI DA (khong con phan tu nao chua no)."""
    fs = list(fam)
    out = []
    for x in fs:
        if not any(x < y for y in fs):
            out.append(x)
    return out


def amin(fam: Iterable[frozenset]) -> list[frozenset]:
    """Tap phan tu TOI THIEU (khong con phan tu nao nam trong no)."""
    fs = list(fam)
    out = []
    for x in fs:
        if not any(y < x for y in fs):
            out.append(x)
    return out


def upward(fam: Iterable[frozenset]) -> set[frozenset]:
    """Tong hop upward-closed."""
    fs = list(fam)
    return {C for C in SETS if any(p <= C for p in fs)}


def main() -> None:
    rng = random.Random(SEED)

    # ---------------------------------------------------------------
    print("=" * 70)
    print("(1) AM TINH SOUND tren cac bien tom tat - 10000 mau")
    print("=" * 70)
    stats = {
        "amax": 0,
        "amin": 0,
        "upward": 0,
        "all": 0,
    }
    for _ in range(N):
        k = rng.randint(1, 4)
        fam = [rng.choice(SETS) for _ in range(k)]
        S = rng.choice(SETS)
        exists = any(p <= S for p in fam)  # ton tai duong di thoa S

        if not exists:
            # phai suy ra "khong co duong di thoa S"
            if any(x <= S for x in amax(fam)):
                stats["amax"] += 1
            if any(x <= S for x in amin(fam)):
                stats["amin"] += 1
            if S in upward(fam):
                stats["upward"] += 1
            if S in set(fam):
                stats["all"] += 1

    print(f"  Vi pham am tinh sound (truong hop KHONG co duong di thoa S):")
    print(f"    amax       : {stats['amax']:>6} / {N}")
    print(f"    amin       : {stats['amin']:>6} / {N}")
    print(f"    upward     : {stats['upward']:>6} / {N}")
    print(f"    tat ca     : {stats['all']:>6} / {N}")
    print()
    print(f"  -> Audit §2.3 ghi: amax = 3281 / 10000. Khop? {stats['amax'] == 3281}")
    print(f"  -> Audit §2.3 ghi: amin = 0 / 10000.      Khop? {stats['amin'] == 0}")

    # ---------------------------------------------------------------
    print()
    print("=" * 70)
    print("(2) PHAN BIET MODEL A / MODEL B - 20000 mau")
    print("=" * 70)
    diff = 0
    N2 = 20_000
    for _ in range(N2):
        L = rng.choice(SETS)
        S = rng.choice(SETS)
        P = rng.choice(SETS)
        a = L <= S          # Model A: Lambda(pi) ⊆ S
        b = P <= L          # Model B: P ⊆ Lambda(pi)
        if a != b:
            diff += 1
    print(f"  So truong hop hai mo hinh tra loi KHAC nhau: {diff} / {N2}")
    print(f"  -> Audit §1.2 ghi 12438 / 20000. Khop? {diff == 12438}")

    # ---------------------------------------------------------------
    print()
    print("=" * 70)
    print("(3) JOIN tren tom tat TOI THIEU - bao ham? am tinh?")
    print("=" * 70)
    viol_subs = 0
    viol_sound = 0
    N3 = 20_000
    for _ in range(N3):
        famA = [rng.choice(SETS) for _ in range(rng.randint(1, 3))]
        famB = [rng.choice(SETS) for _ in range(rng.randint(1, 3))]
        joined = [a | b for a in famA for b in famB]
        J = amin(joined)
        S = rng.choice(SETS)
        # (a) bao ham: neu ton tai duong di thoa S trong joined thi S phai co
        #     phan tu trong J bao ham S
        if any(p <= S for p in joined):
            if not any(j <= S for j in J):
                viol_subs += 1
        # (b) am tinh: neu khong co duong di thoa S trong joined thi
        #     khong duoc co phan tu nao cua J nam trong S
        if not any(p <= S for p in joined):
            if any(j <= S for j in J):
                viol_sound += 1
    print(f"  Vi pham BAO HAM (subseteq-subsumption): {viol_subs} / {N3}")
    print(f"  Vi pham AM TINH SOUND                   : {viol_sound} / {N3}")
    print(f"  -> Audit §2.4 ghi: bao ham 522 / 20000, am tinh 0 / 20000")


if __name__ == "__main__":
    main()
