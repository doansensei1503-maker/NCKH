"""
Diagnostic: why does the certified-absence (FALSE) test never fire?

Hypothesis H1: the per-label "blocked" definition is too strong.
  l is blocked at v  iff  for EVERY out-edge (v,w,l'), l is blocked at w.
  This requires l to be blocked along ALL continuations, including
  continuations whose FIRST edge has a different label l'. But the
  correct semantics for a *label-set* query Psi is different:

  The right notion is not per-label blocking but per-(node, label-set)
  reachability. Define:

      Reach(v, Psi) = set of nodes reachable from v by a Psi-labelled path.

  A sound FALSE certificate for Q(s,t,Psi) is:  t notin Reach(s,Psi)
  AND we can certify Reach(s,Psi) = {} (no Psi-labelled path leaves s).

  The natural certificate is the *label-closure* fixpoint:

      C(v) = { l in Sigma : NO Psi-labelled path from v can start with l }
      computed with Psi as a parameter.

  i.e. l is Psi-blocked at v iff every out-edge (v,w,l') with l' in Psi
  leads to a node w where l is Psi-blocked AND ... this still mixes labels.

  Cleaner formulation: define the Psi-restricted subgraph G_Psi = (V, E_Psi)
  where E_Psi = { (u,v,l) in E : l in Psi }. Then the question
  "is t reachable from s in G_Psi" is plain reachability in a filtered DAG.

  A SOUND, TIGHT negative certificate therefore requires summarising
  reachability in G_Psi. Since Psi varies per query, we cannot precompute
  per-Psi summaries for all 2^|Sigma| Psi.

  The research insight: we can maintain a *single* summary structure that
  answers "is t reachable from s in G_Psi" for all Psi, by summarising
  paths by their LABEL SET. Specifically, for each node v maintain the
  set of label-sets S such that a path from v exists with label set S.
  Then:

      t reachable from s in G_Psi  iff  exists S in SPLS(s,t) with S subset Psi

  where SPLS(s,t) is the family of label-sets of paths from s to t.

  A SOUND partial index stores a SUBSET of SPLS(s,t) (under-approximation)
  =>  the index may answer FALSE while the truth is TRUE. That is a
  FALSE NEGATIVE -- exactly what we must avoid.

  The standard fix in the "no false negatives" literature: the index
  stores an OVER-approximation of the label-set family (a superset), so
  "no stored S subset Psi" => "no path with label set subset Psi" => FALSE
  is sound. But an over-approximation of a family of subsets is exactly a
  *monotone Boolean function* over the label lattice, which can be
  represented compactly as a monotone CNF/DNF, and THIS is where the
  mathematical contribution lives.

  So the correct design is:

    For each node v, maintain an UPPER BOUND U(v) on the set of labels
    that can appear on a path from v:  U(v) = union of labels on
    out-edges of v, closed transitively.

    Then: if Psi intersect U(s) = {} then no Psi-labelled path leaves s
    => FALSE is sound.   (This is the "label closure" test.)

    This is MUCH weaker than the per-label fixpoint but is still sound
    and, crucially, TIGHT in a useful sense: U(s) is the exact set of
    labels appearing on any path from s (computable in one DAG sweep).

  This diagnostic script tests:
    (a) the tightness of the label-closure test U(s),
    (b) the tightness of the exact per-query filter (ground truth),
    (c) how much of the UNKNOWN mass each eliminates.
"""
from __future__ import annotations

import itertools
import random
from typing import Dict, FrozenSet, List, Set

import proto_sfi as P

Label = str
LabelSet = FrozenSet[Label]


def label_closure(g: P.ProvenanceDAG) -> Dict[int, Set[Label]]:
    """U(v) = set of labels appearing on ANY path starting at v.
    Exact, computed in reverse topological order. O(V*|Sigma| + E)."""
    U: Dict[int, Set[Label]] = {}
    for v in reversed(g.order):
        s: Set[Label] = set()
        for (w, lab) in g.out.get(v, ()):
            s.add(lab)
            s |= U.get(w, set())
        U[v] = s
    return U


def main() -> None:
    SIGMA = ["read", "write", "tool", "derive", "mem", "net"]
    rng = random.Random(2024)

    print("=" * 78)
    print("DIAGNOSTIC: tightness of sound-negative certificates")
    print("=" * 78)

    for n, deg, seed in ((50, 3, 0), (100, 3, 1), (200, 4, 2)):
        g, edges = P.build_random_dag(n, deg, SIGMA, seed)
        for (u, v, l) in edges:
            g.add_edge(u, v, l)
        U = label_closure(g)

        closure_false = 0
        closure_correct = 0
        closure_unsound = 0
        exact_false = 0

        total = 0
        truth_true = 0
        for _ in range(1500):
            s = rng.randrange(n)
            t = rng.randrange(n)
            k = rng.randrange(1, len(SIGMA) + 1)
            psi = frozenset(rng.sample(SIGMA, k))
            truth = P.brute_reach(g, s, t, psi)
            total += 1
            if truth:
                truth_true += 1

            if not (psi & U.get(s, set())):
                closure_false += 1
                if not truth:
                    closure_correct += 1
                else:
                    closure_unsound += 1

            if not truth:
                exact_false += 1

        print(f"\n--- n={n}, avg_deg={deg} ---")
        print(f"  queries                       : {total}")
        print(f"  truly TRUE                    : {truth_true} "
              f"({100.0*truth_true/total:.1f}%)")
        print(f"  label-closure FALSE verdicts  : {closure_false} "
              f"({100.0*closure_false/total:.1f}%)")
        print(f"    of which CORRECT (t unreach) : {closure_correct}")
        print(f"    of which UNSOUND             : {closure_unsound}"
              f"   <-- must be 0")
        print(f"  exact-filter FALSE verdicts   : {exact_false} "
              f"({100.0*exact_false/total:.1f}%)")
        print(f"  => closure test recovers "
              f"{100.0*closure_correct/max(1,exact_false):.1f}% of the "
              f"available sound negatives")

    print("\n" + "=" * 78)
    print("PROOF-CHECK (exhaustive on small instances): is the label-closure")
    print("negative certificate ALWAYS sound?")
    print("=" * 78)
    bad = 0
    checked = 0
    for seed in range(40):
        n = 11
        g, edges = P.build_random_dag(n, 2, SIGMA, seed)
        for (u, v, l) in edges:
            g.add_edge(u, v, l)
        U = label_closure(g)
        for s in range(n):
            for t in range(n):
                for k in range(1, len(SIGMA) + 1):
                    for combo in itertools.combinations(SIGMA, k):
                        psi = frozenset(combo)
                        checked += 1
                        if not (psi & U.get(s, set())):
                            if P.brute_reach(g, s, t, psi):
                                bad += 1
    print(f"  (s,t,Psi) triples checked : {checked}")
    print(f"  unsound certificates      : {bad}   <-- must be 0")
    print(f"  VERDICT                   : "
          f"{'SOUND' if bad == 0 else 'UNSOUND -- BUG'}")

    print("\n" + "=" * 78)
    print("Tightness of U(v): |U(v)| vs. actual labels on paths from v")
    print("=" * 78)
    for n, deg, seed in ((100, 3, 5),):
        g, edges = P.build_random_dag(n, deg, SIGMA, seed)
        for (u, v, l) in edges:
            g.add_edge(u, v, l)
        U = label_closure(g)
        exact = {}
        for v in reversed(g.order):
            s = set()
            for (w, lab) in g.out.get(v, ()):
                s.add(lab)
                s |= exact.get(w, set())
            exact[v] = s
        same = sum(1 for v in g.order if U[v] == exact[v])
        print(f"  nodes where U(v) == exact label set : {same}/{n}")
        avg = sum(len(U[v]) for v in g.order) / n
        print(f"  average |U(v)|                      : {avg:.2f} "
              f"of |Sigma|={len(SIGMA)}")


if __name__ == "__main__":
    main()
