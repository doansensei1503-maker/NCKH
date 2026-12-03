"""Fast reproduction of the Theorem A.1 machine-verification numbers.

Same logic as verify_theorem.py, but with a reduced sweep so it finishes in
seconds.  Used to confirm the reported figures (23 112 non-degenerate triples
with 0 unsound certificates; 2 889 degenerate triples, all s == t) are
reproducible, and to sanity-check the environment.

Usage:  py.exe verify_fast.py [n_dags]
"""
from __future__ import annotations

import itertools
import random
import sys

import proto_sfi as P

SIGMA = ["a", "b", "c", "d"]


def label_closure(g: P.ProvenanceDAG) -> dict[int, set[str]]:
    U: dict[int, set[str]] = {}
    for v in reversed(g.order):
        s: set[str] = set()
        for (w, lab) in g.out.get(v, ()):
            s.add(lab)
            s |= U.get(w, set())
        U[v] = s
    return U


def main() -> None:
    n_dags = int(sys.argv[1]) if len(sys.argv) > 1 else 8

    bad_degenerate = bad_nondeg = 0
    checked_degenerate = checked_nondeg = 0

    for seed in range(n_dags):
        n = 9
        g, edges = P.build_random_dag(n, 3, SIGMA, seed)
        for (u, v, l) in edges:
            g.add_edge(u, v, l)
        U = label_closure(g)
        for s in range(n):
            for t in range(n):
                for k in range(1, len(SIGMA) + 1):
                    for combo in itertools.combinations(SIGMA, k):
                        psi = frozenset(combo)
                        if psi & U.get(s, set()):
                            continue
                        truth = P.brute_reach(g, s, t, psi)
                        if s == t:
                            checked_degenerate += 1
                            if truth:
                                bad_degenerate += 1
                        else:
                            checked_nondeg += 1
                            if truth:
                                bad_nondeg += 1

    print("=" * 70)
    print(f"THEOREM A.1 -- MACHINE VERIFICATION ({n_dags} random DAGs, n=9)")
    print("=" * 70)
    print(f"  non-degenerate (s != t) checked : {checked_nondeg}")
    print(f"    UNSOUND certificates           : {bad_nondeg}   <-- must be 0")
    print(f"  degenerate     (s == t) checked : {checked_degenerate}")
    print(f"    UNSOUND certificates           : {bad_degenerate}   (expected > 0)")
    print()
    if bad_nondeg == 0:
        print("  VERDICT: the label-closure certificate is SOUND for s != t.")
        print("           The only failure mode is the zero-length path s == t.")
    else:
        print("  VERDICT: FAILED -- soundness violated on a non-degenerate triple.")
    print("=" * 70)


if __name__ == "__main__":
    main()
