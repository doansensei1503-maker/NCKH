"""
Diagnose the target-aware 'unsound' certificates by independent recomputation.
"""
from __future__ import annotations

import random
from typing import Dict, FrozenSet, Set

import proto_sfi as P
from proto_target_aware import two_hop_label_sets


def independent_family(g: P.ProvenanceDAG, v: int) -> Dict[int, Set[FrozenSet[str]]]:
    """Brute-force: all label sets of all paths v -> t, by explicit
    enumeration of simple paths (exponential but exact for small graphs)."""
    res: Dict[int, Set[FrozenSet[str]]] = {}
    stack = [(v, frozenset(), frozenset([v]))]
    while stack:
        (x, acc, visited) = stack.pop()
        for (w, l) in g.out.get(x, ()):
            if w in visited:
                continue
            acc2 = acc | {l}
            res.setdefault(w, set()).add(acc2)
            stack.append((w, acc2, visited | {w}))
    return res


def main() -> None:
    SIGMA = ["read", "write", "tool", "derive", "mem", "net"]
    rng = random.Random(31337)

    n, deg, seed = 60, 3, 11
    g, edges = P.build_random_dag(n, deg, SIGMA, seed)
    for (u, v, l) in edges:
        g.add_edge(u, v, l)
    fam = two_hop_label_sets(g)

    print("=" * 78)
    print("STEP 1: is fam[v][t] complete?  Compare vs brute-force paths")
    print("=" * 78)
    mismatch = 0
    checked = 0
    missing_examples = []
    for v in list(g.order)[:12]:
        ref = independent_family(g, v)
        got = fam.get(v, {})
        for t in set(list(ref.keys()) + list(got.keys())):
            checked += 1
            a = ref.get(t, set())
            b = got.get(t, set())
            if a != b:
                mismatch += 1
                if len(missing_examples) < 3:
                    missing_examples.append((v, t, a, b))
    print(f"  (v,t) pairs checked : {checked}")
    print(f"  families differing  : {mismatch}")
    for (v, t, a, b) in missing_examples:
        print(f"\n  v={v} t={t}")
        print(f"    brute-force family ({len(a)}): "
              f"{[sorted(x) for x in list(a)[:6]]}")
        print(f"    two-hop family    ({len(b)}): "
              f"{[sorted(x) for x in list(b)[:6]]}")
        print(f"    missing from two-hop: "
              f"{[sorted(x) for x in list(a - b)[:6]]}")

    print("\n" + "=" * 78)
    print("STEP 2: locate an actual 'unsound' case and check membership")
    print("=" * 78)
    found = 0
    for _ in range(6000):
        s = rng.randrange(n)
        t = rng.randrange(n)
        if s == t:
            continue
        k = rng.randrange(1, len(SIGMA) + 1)
        psi = frozenset(rng.sample(SIGMA, k))
        truth = P.brute_reach(g, s, t, psi)
        stored = fam.get(s, {}).get(t, set())
        t_ok = all(not (S <= psi) for S in stored)
        if t_ok and truth:
            found += 1
            if found <= 4:
                stack = [(s, frozenset(), frozenset([s]))]
                actual = None
                while stack and actual is None:
                    (x, acc, vis) = stack.pop()
                    for (w, l) in g.out.get(x, ()):
                        if l not in psi or w in vis:
                            continue
                        acc2 = acc | {l}
                        if w == t:
                            actual = acc2
                            break
                        stack.append((w, acc2, vis | {w}))
                print(f"\n  CASE s={s} t={t} psi={sorted(psi)}")
                print(f"    actual psi-path label set : "
                      f"{sorted(actual) if actual else None}")
                print(f"    actual subset of psi       : "
                      f"{actual <= psi if actual else 'n/a'}")
                print(f"    actual IN fam[s][t]       : "
                      f"{actual in stored if actual else 'n/a'}")
                print(f"    fam[s][t] size             : {len(stored)}")
                print(f"    fam[s][t] sample           : "
                      f"{[sorted(x) for x in list(stored)[:8]]}")
    print(f"\n  unsound cases found: {found}")


if __name__ == "__main__":
    main()
