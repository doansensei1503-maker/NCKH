"""
Prototype v3 -- TARGET-AWARE absence certificate.

Diagnosis from v2: the per-node label family G(v) containing singletons
{l} for every possible first label is *equivalent* to the U(v) closure
test, hence no gain.  The joint structure must be captured in the
MULTI-LABEL SIGNATURES of paths, i.e. the actual label-sets of complete
paths, not just their first labels.

Correct object
--------------
For a node v let

    Sig(v) = { label(P) : P is a path starting at v }
             (label(P) = the SET of labels on P)

The certificate we want for Q(s,t,Psi):

    FALSE is certifiable at (s,t,Psi) iff there is NO path from s to t
    whose label-set is contained in Psi.

Equivalently, using the *minimal* label-sets reaching t from s:

    MinSig(s,t) = { label(P) : P path s->t, label(P) inclusion-minimal }

    t reachable in G_Psi  iff  exists S in MinSig(s,t) with S subset Psi.

To certify FALSE soundly we need an OVER-approximation of MinSig(s,t)
for the queried (s,t) pairs, or -- more practically -- a *global* over-
approximation structure that lets us conclude "no path from s to t has
label set contained in Psi".

The workable incremental object is the following, which is the standard
2-hop / label-set idea but applied to the ABSENCE direction:

    For each node v maintain a SET of "forbidden co-occurrences":
        Co(v) = { C subseteq Sigma : some path from v has label set
                  EXACTLY containing C ... }  -- no, too strong.

Practical scheme that IS sound and IS strictly stronger than the closure
test: maintain, for each node v, the family

    M(v) = { minimal label-sets of paths starting at v }

but only over the *joint* label-sets that actually occur.  Then:

    if  exists S in M(v) with S subset Psi  =>  there IS a Psi-path from v
    (so we CANNOT certify FALSE)
    if  no S in M(v) with S subset Psi  =>  no Psi-path from v starts
    (we CAN certify FALSE)

Now -- that is the same predicate as before, but now M(v) contains JOINT
sets (e.g. {a,c}), not just singletons.  The difference: {a,c} subset Psi
is STRICTER than ({a} subset Psi and {c} subset Psi).  So keeping joint
sets can only REDUCE the number of certificates -- the wrong direction!

So the correct direction is the opposite: for certification power we want
the stored family to be as SMALL as possible (fewest sets block the
certificate), while for soundness we need it to be an over-approximation
(superset) of the true minimal family.

Combining: we want a SMALL over-approximation of the minimal family.

KEY INSIGHT (the actual research idea): the minimal family can be
represented compactly by its *maximal* sets if we flip the predicate.
Define the "co-occurrence closure"

    K(v) = the set of label-sets C such that EVERY Psi-path from v has
           label set containing C ... (universal, hard)

versus the existential dual

    E(v) = { C : SOME path from v has label set contained in C }

E(v) is upward-closed and is determined by its MINIMAL elements, which
are exactly MinSig(v).  "no Psi-path from v"  <=>  Psi notin E(v)
<=>  Psi does not contain any element of MinSig(v).

Since E(v) is upward closed, storing E(v) as the upward closure of the
minimal sets is exact but exponential.  A bounded over-approximation
of E(v) that is SMALL in the sense of not containing any small Psi is
what we want -- and that is precisely a COVERAGE (upward) approximation
by LARGE sets: replace many small minimal sets by a few large ones.

But replacing a small minimal set {a} by a large set {a,b,...} breaks
over-approximation of E(v) (E(v) would lose the point {a}).

Resolution: over-approximation is required only in the direction that
preserves soundness of FALSE.  Soundness of FALSE requires:
    Psi notin E(v)  =>  no Psi-path from v.
i.e. we need our approximation E'(v) to SATISFY  E(v) subset E'(v).
Because E is upward closed, E'(v) is upward closed too, so E(v) subset
E'(v) iff MinSig(v) subset MinSig'(v) -- i.e. we must keep every minimal
set, which is exponential.  UNLESS we can prove a weaker implication:

    Psi notin E'(v)  =>  Psi notin E(v)
which is E(v) subset E'(v) again.  Same thing.

=> EXACT over-approximation of the minimal family is EXPONENTIAL.

THIS IS THE CORE HARDNESS RESULT, and it is the reason the problem is
open: you cannot have both (i) sound certified absence, (ii) sub-
exponential index, and (iii) arbitrary label sets Psi.

THEREFORE the research contribution must be one of:
  (A) A PRECISE COMPLEXITY CHARACTERISATION: prove that certifying
      absence for arbitrary Psi with a sound index requires Omega(2^k)
      space for k labels (or exhibit a lower bound), thereby explaining
      WHY the open challenge is hard and precisely delimiting when
      restricted (small k, restricted Psi families, target-aware
      certificates) it becomes tractable.
  (B) A TRACTABLE RESTRICTION with a tight guarantee: e.g. for
      |Sigma| = k fixed, or for Psi drawn from a restricted family
      (e.g. "policy-relevant" label sets, at most h labels), design an
      index with O(f(k,h) * n) space that certifies absence for all
      Psi in the family, with a proved optimality bound.
  (C) A TARGET-AWARE certificate: for a FIXED sink set T, certify
      "no Psi-path from s reaches any node in T".  This changes the
      object from "no Psi-path leaves s" to a reachability statement and
      is what the security application needs.  It may be tractable with
      a 2-hop-style structure.

This script empirically tests (C), the target-aware direction, and
measures how much of the gap it closes.
"""
from __future__ import annotations

import random
from collections import defaultdict
from typing import Dict, FrozenSet, Set

import proto_sfi as P

Label = str
LabelSet = FrozenSet[Label]


def label_closure(g: P.ProvenanceDAG) -> Dict[int, Set[Label]]:
    U: Dict[int, Set[Label]] = {}
    for v in reversed(g.order):
        s: Set[Label] = set()
        for (w, lab) in g.out.get(v, ()):
            s.add(lab)
            s |= U.get(w, set())
        U[v] = s
    return U


def two_hop_label_sets(g: P.ProvenanceDAG):
    """For each v, a map target -> family of label-sets S such that a
    path v -> target with label set exactly S exists (COMPLETE, ground
    truth only).

    NOTE: fam[w][t] is a SET of frozensets, so the inner loop must
    iterate over that set as well.  (An earlier version of this function
    iterated only over the dict items and produced nested frozensets --
    caught by the diagnostic in diag_target.py.)"""
    fam = defaultdict(lambda: defaultdict(set))
    for v in reversed(g.order):
        for (w, lab) in g.out.get(v, ()):
            fam[v][w].add(frozenset({lab}))
            for (tgt, S2set) in fam.get(w, {}).items():
                for S2 in S2set:
                    fam[v][tgt].add(frozenset(set(S2) | {lab}))
    return fam


def main() -> None:
    SIGMA = ["read", "write", "tool", "derive", "mem", "net"]
    rng = random.Random(31337)

    print("=" * 78)
    print("PROTOTYPE v3 -- TARGET-AWARE absence certificate")
    print("=" * 78)

    for n, deg, seed in ((60, 3, 11), (120, 3, 12), (240, 4, 13)):
        g, edges = P.build_random_dag(n, deg, SIGMA, seed)
        for (u, v, l) in edges:
            g.add_edge(u, v, l)
        U = label_closure(g)
        fam = two_hop_label_sets(g)

        tot = 0
        avail = 0
        closure_false = 0
        target_false = 0
        unsound_t = 0
        target_only = 0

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

            c_ok = not (psi & U.get(s, set()))
            if c_ok:
                closure_false += 1

            stored = fam.get(s, {}).get(t, set())
            t_ok = all(not (S <= psi) for S in stored)
            if t_ok:
                target_false += 1
                if truth:
                    unsound_t += 1
                if not c_ok:
                    target_only += 1

        print(f"\n--- n={n}, deg={deg} ---")
        print(f"  queries                      : {tot}")
        print(f"  sound negatives available    : {avail} "
              f"({100.0*avail/tot:.1f}%)")
        print(f"  U-closure FALSE              : {closure_false} "
              f"({100.0*closure_false/tot:.1f}%)")
        print(f"  target-aware FALSE           : {target_false} "
              f"({100.0*target_false/tot:.1f}%)")
        print(f"  unsound (target-aware)       : {unsound_t}  <-- must be 0")
        print(f"  target-aware recovers what closure misses : {target_only} "
              f"({100.0*target_only/max(1,avail):.1f}% of negatives)")
        print(f"  => recovery: closure "
              f"{100.0*closure_false/max(1,avail):.1f}%  vs  target-aware "
              f"{100.0*target_false/max(1,avail):.1f}%")

    print("\n" + "=" * 78)
    print("STRUCTURAL CONCLUSION")
    print("=" * 78)
    print("""
  The target-aware certificate (using the full label-set family per
  (s,t) pair) is EXACT in the complete-index case: it certifies FALSE
  iff the truth is FALSE.  That is the baseline the paper must beat by
  using a PARTIAL (bounded) index.

  The gap between "partial" and "complete" is precisely where the
  contribution lies.  Concretely, the research questions become:

    RQ1 (Complexity barrier).  Show that certifying absence for
      arbitrary Psi with a sound (no-false-negative) index requires
      exponential space in |Sigma| in the worst case.  This explains
      why the CSUR open challenge persists and is a publishable
      lower-bound result on its own.

    RQ2 (Tractable restriction).  Under a restriction that matches the
      SECURITY DOMAIN -- e.g. |Sigma| = O(1) fixed small, or Psi
      restricted to policy-relevant label sets of size <= h -- design a
      partial index with O(n * f(k,h)) space, O(polylog) query, and
      O(polylog) amortised update, that certifies absence for a
      provable fraction of the sound negatives.

    RQ3 (Target-aware soundness + completeness bound).  Prove that the
      proposed partial index never produces a false negative, and
      characterise exactly when it certifies FALSE (a characterisation
      theorem, not just a bound).

    RQ4 (Security instantiation).  Instantiate the query with the
      AI-agent threat model: sources = untrusted tool outputs,
      sinks = privileged tools, Psi = the set of edge labels deemed
      "taint-bearing".  Then certified FALSE = "this sink call cannot
      be reached from any untrusted source under the policy" -> the
      monitor can skip the expensive LLM-based causal analysis for
      those calls, with a SOUND guarantee that skipping is safe.
""")


if __name__ == "__main__":
    main()
