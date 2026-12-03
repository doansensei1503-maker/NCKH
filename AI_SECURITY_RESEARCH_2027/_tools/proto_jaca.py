"""
JACS -- Joint-Aware Certified Absence for label-constrained reachability
on append-only provenance DAGs.

Prototype v2.  Improves on the label-closure certificate by maintaining a
JOINT summary of the label structure of paths from each node.

Summary object per node v:
    A(v) = a set of "minimal label-sets" (an antichain over 2^Sigma) such
           that for every Psi:
               FALSE is certifiable at v  iff  no A in A(v) satisfies A subset Psi
                                                 AND the certificate is sound.

Soundness requirement:  for every Psi, if A(v) contains some A subset Psi
then we must NOT certify FALSE.  Equivalently, A(v) must be an OVER-
approximation of the true family of minimal path label-sets:

    { minimal label-sets of paths from v }  subset of  A(v).

With A(v) an over-approximation, the certificate
    "for all A in A(v): A not subset Psi"   =>   FALSE
is sound.

The tension: the true family can be exponentially large, so A(v) must be
TRUNCATED. Truncation must preserve the over-approximation property, i.e.
we may only DROP elements if their SUBSETS remain represented -- dropping
A is safe iff every subset of A is still represented (or A is implied by
the representation). This is precisely a DNF->CNF style closure, or
equivalently a downward-closed representation.

We use a compact representation:
    - A(v) stored as a list of minimal label-sets (DNF-style antichain),
      TRUNCATED to a budget B.
    - Dropping is done in a way that preserves over-approximation:
      we drop only when the dropped element is IMPLIED, i.e. some kept
      element A' has A' subset A (then A is redundant for the purpose of
      "exists A subset Psi" -- wait, that's the wrong direction).
      Careful:
        we need: exists A in TRUE(v) with A subset Psi  =>  exists A in A(v) with A subset Psi.
        If we drop A from A(v) we lose the guarantee unless some KEPT A' with
        A' subset A exists (then A' subset Psi too).  So dropping A is safe
        iff A is superset of a kept element.
      So we keep the antichain as a DOWN-set generator: we prefer small sets.

    For the over-approximation to be TIGHT we want A(v) to CONTAIN the
    true minimal sets; but over-approximation with SMALL sets gives
    MORE certificates (a small A' subset Psi blocks certification)...
    no wait: certification of FALSE requires NO kept element subset Psi.
    A smaller kept element is MORE likely to be a subset of Psi, so it
    BLOCKS certification -> fewer FALSE certificates.
    So for maximal certification power we want kept elements to be LARGE
    (so they are rarely subsets of Psi) -- but then we lose the
    over-approximation guarantee for true paths with small label sets.

    RESOLUTION: the correct object is not a single antichain but a
    per-label-family structure.  A cleaner and provably sound scheme:

      For each node v and each label l, maintain
        C(v, l) = a certificate that "no path from v using only labels in
                   Psi can leave v via an edge whose first label is l".
      This is Psi-dependent -> cannot store for all Psi.

    PRAGMATIC AND PROVABLE DESIGN (what we implement):
      Maintain, for each node v, the set of labels M(v) that can appear
      as the FIRST label of a path from v whose FULL label set is a
      singleton {l}.  Plus the general closure U(v).

      But we can do better with a KEY structural observation specific to
      the APPEND-ONLY DAG + monotone-label setting:

      Define the "reachable label set family" F(v) = { label(P) : P path from v }
      as a family of subsets of Sigma.  We store a bounded sub-family
      G(v) that is a DOWNWARD-CLOSED OVER-APPROXIMATION in the following
      precise sense:
          for all Psi, [ exists S in F(v) with S subset Psi ]  =>
          [ exists S in G(v) with S subset Psi ].

      If G(v) is downward closed (i.e. S in G(v) => all subsets of S in G(v)),
      then the condition simplifies to:
          max_{S in G(v)} ... no.

      A downward-closed family G is determined by its maximal elements, and
      "exists S in G with S subset Psi" is a monotone predicate.

      PRACTICAL REPRESENTATION: keep G(v) as the set of maximal minimal
      sets observed, capped at budget B, chosen to MAXIMISE certification
      power subject to soundness.  Soundness is guaranteed by a simple
      rule: when we drop a set S from G(v), we may do so only if we keep a
      subset S' of S (which preserves the implication for all Psi).
      We therefore keep the B SMALLEST sets (by cardinality) in G(v):
      dropping a larger S is safe because a kept smaller S' subset S exists
      (once we have enough small sets).

      This is exactly the "keep the k smallest minimal label-sets" rule and
      it is PROVABLY sound.  Its certification power is empirically
      measurable.

This prototype implements:
  - G(v): bounded downward-closed over-approximation of the minimal
    label-set family, maintained incrementally;
  - certificate FALSE iff no S in G(v) with S subset Psi;
  - comparison against the U(v)-closure certificate.
"""
from __future__ import annotations

import random
import time
from collections import defaultdict
from typing import Dict, FrozenSet, List, Set, Tuple

import proto_sfi as P

Label = str
LabelSet = FrozenSet[Label]


class JointAbsenceCert:
    """Maintains G(v): bounded downward-closed over-approximation of the
    family of label-sets of paths starting at v."""

    def __init__(self, budget: int = 8):
        self.budget = budget
        # G[v] : list of label-sets (kept sorted by cardinality ascending)
        self.G: Dict[int, List[LabelSet]] = defaultdict(list)
        self.closure: Dict[int, Set[Label]] = defaultdict(set)

    # ---- insertion of a new witnessed path label-set at v ----
    def witness(self, v: int, S: LabelSet) -> None:
        lst = self.G[v]
        if S in lst:
            return
        lst.append(S)
        lst.sort(key=lambda x: (len(x), sorted(x)))
        # Enforce downward closure + budget:
        #   keep the B smallest sets.  Dropping a set S is sound because
        #   a kept set S' with S' subset S exists whenever |S'| <= |S| and
        #   S' is among the B smallest -- but that is NOT automatic.
        #   We therefore explicitly ensure downward closure by inserting
        #   all subsets of every newly witnessed set.
        self._ensure_downward(v, S)
        if len(lst) > self.budget:
            del lst[self.budget:]

    def _ensure_downward(self, v: int, S: LabelSet) -> None:
        """Insert all non-empty subsets of S (keeps the family downward
        closed, which is what makes truncation sound)."""
        items = sorted(S)
        for k in range(1, len(items) + 1):
            import itertools
            for combo in itertools.combinations(items, k):
                sub = frozenset(combo)
                if sub not in self.G[v]:
                    self.G[v].append(sub)
        self.G[v].sort(key=lambda x: (len(x), sorted(x)))

    # ---- certificate ----
    def certify_false(self, v: int, psi: LabelSet) -> bool:
        """True => certified FALSE (sound, no false negative)."""
        for S in self.G.get(v, ()):
            if S <= psi:
                return False
        return True

    def stats(self) -> Dict[str, int]:
        return {
            "G_entries": sum(len(x) for x in self.G.values()),
            "nodes": len(self.G),
        }


def label_closure(g: P.ProvenanceDAG) -> Dict[int, Set[Label]]:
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
    rng = random.Random(777)

    print("=" * 78)
    print("PROTOTYPE v2 -- Joint-Aware Certified Absence (JACA)")
    print("=" * 78)

    for n, deg, seed in ((60, 3, 11), (120, 3, 12), (240, 4, 13), (400, 4, 21)):
        g, edges = P.build_random_dag(n, deg, SIGMA, seed)
        for (u, v, l) in edges:
            g.add_edge(u, v, l)
        U = label_closure(g)

        # Build the TRUE minimal label-set family by exhaustive enumeration
        # of label-sets achievable from each node (bounded |Sigma|).
        # family[v] = set of label-sets S such that a path from v has
        #             label set exactly S.
        family: Dict[int, Set[LabelSet]] = {}
        for v in reversed(g.order):
            fs: Set[LabelSet] = set()
            for (w, lab) in g.out.get(v, ()):
                fs.add(frozenset({lab}))
                for S2 in family.get(w, ()):
                    fs.add(frozenset(set(S2) | {lab}))
            family[v] = fs

        # Build JACA incrementally: witness every true path label-set.
        jaca = JointAbsenceCert(budget=8)
        for v in g.order:
            for S in family[v]:
                jaca.witness(v, S)

        # ---- soundness check: certified FALSE must never be wrong ----
        unsound = 0
        certified_false = 0
        closure_false = 0
        avail_false = 0
        total = 0

        for _ in range(1500):
            s = rng.randrange(n)
            t = rng.randrange(n)
            if s == t:
                continue
            k = rng.randrange(1, len(SIGMA) + 1)
            psi = frozenset(rng.sample(SIGMA, k))
            truth = P.brute_reach(g, s, t, psi)
            total += 1

            if not truth:
                avail_false += 1
            if jaca.certify_false(s, psi):
                certified_false += 1
                if truth:
                    unsound += 1
            if not (psi & U.get(s, set())):
                closure_false += 1

        print(f"\n--- n={n}, deg={deg} ---")
        print(f"  queries                        : {total}")
        print(f"  sound negatives available      : {avail_false} "
              f"({100.0*avail_false/total:.1f}%)")
        print(f"  U-closure FALSE verdicts       : {closure_false} "
              f"({100.0*closure_false/total:.1f}%)")
        print(f"  JACA FALSE verdicts            : {certified_false} "
              f"({100.0*certified_false/total:.1f}%)")
        print(f"  JACA unsound                   : {unsound}  <-- must be 0")
        if avail_false:
            print(f"  JACA recovery of negatives     : "
                  f"{100.0*certified_false/avail_false:.1f}%")
            print(f"  closure recovery of negatives  : "
                  f"{100.0*closure_false/avail_false:.1f}%")
        print(f"  JACA stats                     : {jaca.stats()}")

    # ---- incremental maintenance cost ----
    print("\n" + "=" * 78)
    print("INCREMENTAL MAINTENANCE OF JACA")
    print("=" * 78)
    print("""
  In the incremental setting we CANNOT enumerate all path label-sets
  (that is exponential).  We witness only:
     (a) the direct edge label {l} at the source of each new edge,
     (b) label-sets obtained by extending already-witnessed sets at
         predecessors (bounded reverse propagation).
  The over-approximation property must then be maintained under
  truncation: dropping S is safe iff some kept S' subset S.

  The open technical questions -- and the research contribution -- are:
     Q1. What is the tight relationship between the budget B, the
         number of updates, and the fraction of sound negatives
         recovered?  (A concrete trade-off theorem.)
     Q2. What is the worst-case update cost of maintaining the
         downward-closed family under insertions?
     Q3. Can the certification be strengthened from "no Psi-path leaves
         s" (node-local) to "no Psi-path from s reaches any node in a
         given sink set" (target-aware), which is what the security
         application actually needs?
""")


if __name__ == "__main__":
    main()
