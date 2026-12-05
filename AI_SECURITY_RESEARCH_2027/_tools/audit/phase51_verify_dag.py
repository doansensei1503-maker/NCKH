"""Phase 51 - KIEM TRA LAI: amax co that su suy ra am tinh sound duoc khong?

Y do dang ngoac: 
  am tinh sound <=>  khong ton tai duong di thoa S
                 <=>  khong ton tai p in F voi p subset S
  PHEP B tren amax:  khong ton tai x in amax(F) voi x subset S
  => amax(F) subset F  =>  amx(F) co x subset S  =>  F co x subset S
  => PHEP B tren amax DUNG (mot chieu) !!

Neu dung, thi bao cao "3 281 / 10000" la SAI, va ket luan cua audit
ve viec tach S+ / S- can xem lai.

Bai nay kiem chung truc tiep voi ORACLE day du tren do thi ngau nhien
(thu viet tat ca duong di), khong dung mau tap nhan gia lap.
"""
from __future__ import annotations

import itertools
import random
from collections import defaultdict

ALPHA = ["a", "b", "c"]


def all_subsets():
    return [frozenset(c) for k in range(len(ALPHA) + 1)
            for c in itertools.combinations(ALPHA, k)]


ALL = all_subsets()


def amax(fam):
    fs = list(fam)
    return {x for x in fs if not any(x < y for y in fs)}


def amin(fam):
    fs = list(fam)
    return {x for x in fs if not any(y < x for y in fs)}


def upward(fam):
    return {C for C in ALL if any(p <= C for p in fam)}


def rand_dag(rng, n_nodes=8, n_edges=14):
    """Sinh DAG nhan, tra (n, out_edges) voi out_edges[u] = list (v, label)."""
    edges = []
    for v in range(n_nodes):
        for u in range(v):
            if rng.random() < 0.45:
                edges.append((u, v, rng.choice(ALPHA)))
    return n_nodes, edges


def paths_from(n, edges, src):
    """Tra ve tap nhan cua TAT CA duong di tu src (khong rong)."""
    out = defaultdict(list)
    for u, v, lab in edges:
        out[u].append((v, lab))
    seen = set()
    res = set()

    def dfs(node, acc):
        if (node, frozenset(acc)) in seen:
            return
        seen.add((node, frozenset(acc)))
        if node != src:
            res.add(frozenset(acc))
        for v, lab in out[node]:
            dfs(v, acc | {lab})

    dfs(src, set())
    return res


def main() -> None:
    rng = random.Random(31337)
    N = 4000
    viol = {"amax": 0, "amin": 0, "upward": 0}
    viol_member = {"amax": 0, "amin": 0, "upward": 0}
    total_false_cases = 0
    for _ in range(N):
        n, edges = rand_dag(rng)
        src = 0
        fam = paths_from(n, edges, src)
        if not fam:
            continue
        S = rng.choice(ALL)
        exists = any(p <= S for p in fam)
        if exists:
            continue
        total_false_cases += 1
        # PHEP B: khong ton tai x in S[v] voi x subset S
        if any(x <= S for x in amax(fam)):
            viol["amax"] += 1
        if any(x <= S for x in amin(fam)):
            viol["amin"] += 1
        if any(x <= S for x in upward(fam)):
            viol["upward"] += 1
        # PHEP A (thanh vien): S in S[v]
        if S in amax(fam):
            viol_member["amax"] += 1
        if S in amin(fam):
            viol_member["amin"] += 1
        if S in upward(fam):
            viol_member["upward"] += 1

    print("=" * 74)
    print("KIEM CHUC TRUC TIEP TREN DAG (oracle day du, tat ca duong di)")
    print("=" * 74)
    print(f"So truong hop co duong di (khong the suy ra am tinh): {N - total_false_cases}")
    print(f"So truong hop KHONG co duong di thoa S (phai suy ra am tinh): {total_false_cases}")
    print()
    print(f"{'bien':<12}{'PHEP B (no x subset S)':>26}{'PHEP A (S in S[v])':>24}")
    for k in ("amax", "amin", "upward"):
        print(f"{k:<12}{viol[k]:>26}{viol_member[k]:>24}")
    print()
    print("=> Neu PHEP B = 0 cho amax, thi amax SUY RA DUOC am tinh sound,")
    print("   va luu do la GIA RE hon (chi mot bien tom tat).")
    print("=> PHEP A (thanh vien) chi dung cho upward-closed.")
    print()

    # ---- Kiem tra phan biet "am" va "duong" cho tung bien ----
    print("=" * 74)
    print("HAI CHI EU: PHEP KIEM TRA DUONG TINH")
    print("=" * 74)
    # duong tinh: ton tai duong di thoa S  <=>  S in upward(F)  <=>  ?
    # Voi amax: ton tai p in F voi p subset S  <=>  ?
    err = {"amax": 0, "amin": 0}
    rng2 = random.Random(999)
    for _ in range(N):
        n, edges = rand_dag(rng2)
        fam = paths_from(n, edges, 0)
        if not fam:
            continue
        S = rng2.choice(ALL)
        truth = any(p <= S for p in fam)
        # phép duong tinh tuong duong: ton tai x in S[v] voi x subset S
        if any(x <= S for x in amax(fam)) != truth:
            err["amax"] += 1
        if any(x <= S for x in amin(fam)) != truth:
            err["amin"] += 1
    print(f"  PHEP B tren amax, dung cho DUONG TINH: sai {err['amax']} / {N}")
    print(f"  PHEP B tren amin, dung cho DUONG TINH: sai {err['amin']} / {N}")
    print()
    print("=> PHEP B la mot PHEP DUNG CHO CA HAI CHIEU tren tap nhan,")
    print("   NHUNG chi dung tren bien tom tat nao?")


if __name__ == "__main__":
    main()
