"""Phase 51 - XAC MINH CHAT CHAN VAO THU TU ROL CUA amax / amin.

Nhan biet can xac minh:
  Model A: duong di pi thoa S  <=>  Lambda(pi) subset S
  F[v] = { Lambda(pi) : pi duong di tu v }   (tap tat ca duong di)

  PHEP KIEM TRA DUONG TINH:  ton tai duong di thoa S ?
     -> can biet co p in F voi p subset S
  PHEP KIEM TRA AM TINH:     suy ra "khong co duong di thoa S"
     -> can biet KHONG ton tai p in F voi p subset S

Bai nay dung ORACLE DAY DU tren DAG ngau nhien (enumerating tat ca duong di),
va doi chieu 4 to hop:
  (1) amax + phep thanh vien      (S in amax)
  (2) amax + phep bao ham nguoc   (khong co x in amax voi x subset S)
  (3) amin + phep thanh vien
  (4) amin + phep bao ham nguoc

Ket luan se cho biet bien nao lo duoc:
  - phai dung o CHIEU DUONG (khong bo duong di thoa)
  - phai dung o CHIEU AM (khong bo qua duong di thoa)
"""
from __future__ import annotations

import itertools
import random
from collections import defaultdict

ALPHA = ["a", "b", "c"]
ALL = [frozenset(c) for k in range(len(ALPHA) + 1)
       for c in itertools.combinations(ALPHA, k)]


def amax(fam):
    fs = list(fam)
    return {x for x in fs if not any(x < y for y in fs)}


def amin(fam):
    fs = list(fam)
    return {x for x in fs if not any(y < x for y in fs)}


def rand_dag(rng, n_nodes, n_edges):
    edges = []
    for v in range(n_nodes):
        for u in range(v):
            if rng.random() < 0.5:
                edges.append((u, v, rng.choice(ALPHA)))
    return n_nodes, edges


def all_paths(n, edges, src, include_empty=True):
    out = defaultdict(list)
    for u, v, lab in edges:
        out[u].append((v, lab))
    res = set()
    stack = [(src, frozenset())]
    seen = set()
    while stack:
        node, acc = stack.pop()
        if (node, acc) in seen:
            continue
        seen.add((node, acc))
        if node != src or include_empty:
            res.add(acc)
        for v, lab in out[node]:
            stack.append((v, acc | {lab}))
    return res


def truth_of(fam, S):
    """Model A: ton tai duong di pi thoa S  <=>  Lambda(pi) subset S.

    KHONG dem duong di rong (Lambda = {}) vi do luon ton tai va luon thoa
    moi tap S, lam sai lech cac truong hop am tinh.
    """
    return any(p and p <= S for p in fam)


def main() -> None:
    rng = random.Random(20251205)
    N = 6000
    ctr = {
        ("amax", "member", "pos"): 0,
        ("amax", "member", "neg"): 0,
        ("amax", "subset", "pos"): 0,
        ("amax", "subset", "neg"): 0,
        ("amin", "member", "pos"): 0,
        ("amin", "member", "neg"): 0,
        ("amin", "subset", "pos"): 0,
        ("amin", "subset", "neg"): 0,
    }
    n_pos = n_neg = 0
    for _ in range(N):
        n = rng.randint(4, 9)
        n, edges = rand_dag(rng, n, n)
        src = 0
        fam = all_paths(n, edges, src, include_empty=True)
        # chon S de tao ca hai truong hop: lay mot tap con cua mot tap nhan
        # duong di (thi co duong di thoa) va mot tap khong phai con cua tap
        # nhan duong di nao (thi khong co duong di thoa)
        if rng.random() < 0.5 and fam:
            base = rng.choice(sorted(fam, key=len))
            sub = {frozenset(c) for k in range(len(base) + 1)
                   for c in itertools.combinations(sorted(base), k)}
            S = rng.choice(sorted(sub, key=lambda x: (len(x), sorted(x))))
        else:
            S = rng.choice(ALL)
        truth = truth_of(fam, S)
        am = amax(fam)
        an = amin(fam)
        if truth:
            n_pos += 1
        else:
            n_neg += 1
        # phet duong tinh: phai tra loi TRUE khi truth
        if truth:
            if S in am:
                ctr[("amax", "member", "pos")] += 1
            if any(x <= S for x in am):
                ctr[("amax", "subset", "pos")] += 1
            if S in an:
                ctr[("amin", "member", "pos")] += 1
            if any(x <= S for x in an):
                ctr[("amin", "subset", "pos")] += 1
        # phet am tinh: khi truth=False, phai suy ra "khong co"
        # -> "khong co" duoc suy ra khi phet KIEM tra phat hien KHONG co phan tu
        if not truth:
            if not (S in am):
                ctr[("amax", "member", "neg")] += 1
            if not (any(x <= S for x in am)):
                ctr[("amax", "subset", "neg")] += 1
            if not (S in an):
                ctr[("amin", "member", "neg")] += 1
            if not (any(x <= S for x in an)):
                ctr[("amin", "subset", "neg")] += 1

    print("=" * 78)
    print("XAC MINH: BIEN TOM TAT NAO DUNG O CHIEU DUONG, BIEN NAO O CHIEU AM?")
    print(f"(oracle day du tren DAG; {N} lan; {n_pos} co duong di, {n_neg} khong)")
    print("=" * 78)
    print()
    print("CHIEU DUONG TINH (phai tra loi TRUE dung khi co duong di thoa S):")
    print(f"{'bien':<8}{'phep':<10}{'dung':>10}{'sai':>10}{'ty le sai':>12}")
    for var in ("amax", "amin"):
        for mode in ("member", "subset"):
            good = ctr[(var, mode, "pos")]
            tot = n_pos
            bad = tot - good
            print(f"{var:<8}{mode:<10}{good:>10}{bad:>10}{bad/tot*100:>11.2f}%")
    print()
    print("CHIEU AM TINH (phai suy ra 'khong co duong di' khi khong co):")
    print(f"{'bien':<8}{'phep':<10}{'dung':>10}{'sai':>10}{'ty le sai':>12}")
    for var in ("amax", "amin"):
        for mode in ("member", "subset"):
            good = ctr[(var, mode, "neg")]
            tot = n_neg
            if tot == 0:
                print(f"{var:<8}{mode:<10}{good:>10}{'-':>10}{'n/a':>12}")
                continue
            bad = tot - good
            print(f"{var:<8}{mode:<10}{good:>10}{bad:>10}{bad/tot*100:>11.2f}%")
    print()
    print("DOC:")
    print("  'dung' = so lan phet tra loi DUNG (khong bo duong di thoa / khong bo qua)")
    print("  CHIEU AM: 'sai' = lan bo qua mot duong di thoa (am tinh gia)")
    print()
    print("  => Bien PHAI DUNG o ca hai chieu thi moi lam duoc ca TRUE va FALSE.")


if __name__ == "__main__":
    main()
