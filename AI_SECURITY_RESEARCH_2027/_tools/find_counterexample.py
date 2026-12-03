"""
Find and explain a minimal counterexample to the label-closure negative
certificate.

Claim under test:
    If Psi & U(s) = {}  then  Q(s,t,Psi) = FALSE,  where
    U(v) = set of labels appearing on ANY path starting at v.

Why this is WRONG:  U(s) is the set of labels appearing on paths from s,
but the relevant object is not "labels that appear" but "the set of labels
that MUST all be present simultaneously on some path".  A path from s
might use labels {a} OR {b} but never a path using only {a}.  So
Psi = {a} with a in U(s) is not certified; but Psi={a,b} where a and b
appear on DIFFERENT paths is also not excluded by the intersection test
even though no path uses both.

Wait - that direction is about FALSE POSITIVES of the test (test says
'not excluded' when it should exclude), which is SAFE.

The unsoundness must come from the other side. Let me actually find it.
"""
from __future__ import annotations

import itertools
import random
from typing import Dict, Set

import proto_sfi as P


def label_closure(g: P.ProvenanceDAG) -> Dict[int, Set[str]]:
    U: Dict[int, Set[str]] = {}
    for v in reversed(g.order):
        s: Set[str] = set()
        for (w, lab) in g.out.get(v, ()):
            s.add(lab)
            s |= U.get(w, set())
        U[v] = s
    return U


def find_min_counterexample(seed: int, n: int = 7):
    SIGMA = ["a", "b", "c"]
    g, edges = P.build_random_dag(n, 2, SIGMA, seed)
    for (u, v, l) in edges:
        g.add_edge(u, v, l)
    U = label_closure(g)
    for s in range(n):
        for t in range(n):
            for k in range(1, len(SIGMA) + 1):
                for combo in itertools.combinations(SIGMA, k):
                    psi = frozenset(combo)
                    if not (psi & U.get(s, set())):
                        if P.brute_reach(g, s, t, psi):
                            return g, edges, U, s, t, psi
    return None


def main() -> None:
    print("=" * 78)
    print("MINIMAL COUNTEREXAMPLE HUNT")
    print("=" * 78)

    for seed in range(200):
        res = find_min_counterexample(seed)
        if res is None:
            continue
        g, edges, U, s, t, psi = res
        print(f"\n*** COUNTEREXAMPLE FOUND (seed={seed}) ***")
        print(f"  s = {s}, t = {t}, Psi = {sorted(psi)}")
        print(f"  U(s) = {sorted(U.get(s, set()))}")
        print(f"  Psi & U(s) = {sorted(psi & U.get(s, set()))}  (empty => test says FALSE)")
        print(f"  brute_reach(s,t,Psi) = {P.brute_reach(g, s, t, psi)}  (TRUE!)")
        print("  edges:")
        for (u, v, l) in edges:
            mark = "  <-- on a path" if u == s or v == s else ""
            print(f"    {u} --{l}--> {v}{mark}")
        print("  path from s to t with labels in Psi:")
        # reconstruct
        stack = [(s, [])]
        seen = {s}
        found = False
        while stack:
            v, path = stack.pop()
            for (w, l) in g.out.get(v, ()):
                if l in psi:
                    if w == t:
                        print(f"    {' -> '.join(map(str,[s]+[x[0] for x in path]+[w]))}"
                              f"  labels={[x[1] for x in path]+[l]}")
                        found = True
                        break
                    if w not in seen:
                        seen.add(w)
                        stack.append((w, path + [(w, l)]))
            if found:
                break
        print("\n  ANALYSIS:")
        print("    The label-closure U(s) was computed as the union of labels")
        print("    on ALL paths from s. But 'a in U(s)' means SOME path from s")
        print("    uses label 'a' -- possibly a path that leaves s via a")
        print("    label NOT in Psi. Therefore Psi & U(s) = {} does NOT imply")
        print("    that no Psi-path leaves s.")
        print("    The correct object is: for each label l, whether there is a")
        print("    path from s ALL of whose labels lie in Psi AND which")
        print("    starts with l -- i.e. a Psi-restricted closure.")
        return

    print("  no counterexample found in 200 seeds")


if __name__ == "__main__":
    main()
