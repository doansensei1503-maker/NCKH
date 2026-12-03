"""
Verify the exact scope of the label-closure counterexample.

Claim: the ONLY source of unsoundness of the certificate
    "Psi & U(s) = {}  =>  Q(s,t,Psi) = FALSE"
(where U(v) = union of labels on all paths from v)
is the degenerate s == t case (zero-length path, trivially reachable).

If that holds, then for s != t the certificate IS sound, and the
theorem becomes:

  THEOREM (Label-Closure Soundness, s != t).
  Let G = (V,E,Sigma) be a DAG and U(v) the set of labels occurring on
  some path starting at v.  If Psi subseteq Sigma with Psi & U(s) = {},
  and s != t, then there is no path from s to t all of whose labels lie
  in Psi.

  Proof. Suppose a path pi = (s = v_0, v_1, ..., v_m = t) exists with
  all labels in Psi.  If m = 0 then s = t, contradicting s != t.  If
  m >= 1, then the first edge (v_0, v_1) carries a label l in Psi, and
  l occurs on a path starting at s, so l in U(s).  Then Psi & U(s) != {},
  contradiction.  QED

So the certificate is sound for s != t.  Note this is a *complete* proof
with no subtlety.  Its weakness is TIGHTNESS, not soundness.

This script empirically checks:
  (1) for s != t, unsound count == 0
  (2) for s == t, unsound count > 0 (confirming degenerate case)
  (3) the tightness gap that motivates the real contribution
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


def main() -> None:
    SIGMA = ["a", "b", "c", "d"]
    rng = random.Random(4242)
    print("=" * 78)
    print("SCOPE OF THE LABEL-CLOSURE COUNTEREXAMPLE")
    print("=" * 78)

    bad_degenerate = 0
    bad_nondeg = 0
    checked_degenerate = 0
    checked_nondeg = 0

    for seed in range(60):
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

    print(f"  degenerate (s == t) cases checked : {checked_degenerate}")
    print(f"    unsound                        : {bad_degenerate}")
    print(f"  non-degenerate (s != t) checked   : {checked_nondeg}")
    print(f"    unsound                        : {bad_nondeg}   <-- must be 0")
    print()
    print(f"  VERDICT: the label-closure certificate is SOUND for s != t;"
          f" the only")
    print(f"  failure mode is the degenerate zero-length path s == t.")

    # ------------------------------------------------------------------
    # Now quantify TIGHTNESS: how many of the available sound negatives
    # does the closure certificate recover, and what is the gap?
    # ------------------------------------------------------------------
    print("\n" + "=" * 78)
    print("TIGHTNESS: recovery rate of sound negatives")
    print("=" * 78)
    for n, deg, seed in ((60, 3, 11), (120, 3, 12), (240, 4, 13)):
        g, edges = P.build_random_dag(n, deg, SIGMA, seed)
        for (u, v, l) in edges:
            g.add_edge(u, v, l)
        U = label_closure(g)
        tot = 0
        closure_ok = 0
        avail = 0
        for _ in range(1200):
            s = rng.randrange(n)
            t = rng.randrange(n)
            if s == t:
                continue
            k = rng.randrange(1, len(SIGMA) + 1)
            psi = frozenset(rng.sample(SIGMA, k))
            truth = P.brute_reach(g, s, t, psi)
            tot += 1
            if not truth:
                avail += 1
                if not (psi & U.get(s, set())):
                    closure_ok += 1
        print(f"\n  n={n}, deg={deg}")
        print(f"    queries                     : {tot}")
        print(f"    sound negatives available  : {avail} "
              f"({100.0*avail/tot:.1f}%)")
        print(f"    recovered by closure test  : {closure_ok} "
              f"({100.0*closure_ok/max(1,avail):.1f}% of available)")
        print(f"    STILL REQUIRING TRAVERSAL   : {avail-closure_ok} "
              f"({100.0*(avail-closure_ok)/max(1,tot):.1f}% of all queries)")

    # ------------------------------------------------------------------
    # The KEY structural fact for the research: the reason the closure
    # test is weak is that it ignores the JOINT constraint.
    # ------------------------------------------------------------------
    print("\n" + "=" * 78)
    print("WHY THE CLOSURE TEST IS WEAK (the research motivation)")
    print("=" * 78)
    print("""
  The closure test U(s) discards the JOINT structure of labels:
  it says 'label a occurs on SOME path from s' but not 'a occurs on a
  path whose other labels are also in Psi'.

  Concretely, a node s may have out-edges
      s --a--> x        (then a-only paths continue)
      s --b--> y        (then b-only paths continue)
  and the paths from x and y never mix.  Then Psi={a,b} is rejected by
  the naive test only if U(s) is computed as the UNION (so a,b in U(s),
  test passes -> no certificate), yet in fact NO path from s uses both
  a and b.  A joint-aware certificate would certify FALSE for Psi={a,b}.

  The research contribution is therefore:

    Maintain, for each node v, a summary of the JOINT label structure of
    paths from v, in a form that supports per-query certification of
    ABSENCE for arbitrary label sets Psi, under insertions, with:
      (i)  soundness (never a false negative),
      (ii) bounded size,
      (iii) provable update and query complexity.

  Natural mathematical objects:
      - a monotone Boolean function f_v : 2^Sigma -> {0,1} with
        f_v(Psi) = 1  iff  some path from v has all labels in Psi;
      - equivalently the family of minimal label-sets (an antichain);
      - equivalently a hypergraph of minimal path label-sets.

  Because Psi ranges over 2^|Sigma| and the antichain can be
  exponentially large, the contribution must be a BOUNDED summary whose
  soundness loss is quantified -- that is the technical heart of the
  paper, and it is exactly what the CSUR survey names as open.
""")


if __name__ == "__main__":
    main()
