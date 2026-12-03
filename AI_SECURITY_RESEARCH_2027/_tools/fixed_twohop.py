"""FIXED reference: complete label-set family per (v,t)."""
from collections import defaultdict
from typing import Dict, FrozenSet, Set

import proto_sfi as P


def two_hop_label_sets(g: P.ProvenanceDAG):
    """fam[v][t] = { label-set of some path v -> t }  (complete, ground truth).

    fam[w][t] is a SET of frozensets; we must iterate over that set.
    """
    fam: Dict[int, Dict[int, Set[FrozenSet[str]]]] = defaultdict(lambda: defaultdict(set))
    for v in reversed(g.order):
        for (w, lab) in g.out.get(v, ()):
            fam[v][w].add(frozenset({lab}))
            for (tgt, S2set) in fam.get(w, {}).items():
                for S2 in S2set:
                    fam[v][tgt].add(frozenset(set(S2) | {lab}))
    return fam


def main() -> None:
    g = P.ProvenanceDAG()
    for _ in range(4):
        g.add_node()
    g.add_edge(0, 1, "a")
    g.add_edge(1, 2, "b")
    g.add_edge(0, 3, "c")
    fam = two_hop_label_sets(g)
    print("fam[0] =", {k: [sorted(x) for x in vv] for k, vv in fam[0].items()})
    print("fam[1] =", {k: [sorted(x) for x in vv] for k, vv in fam[1].items()})
    assert frozenset({'a','b'}) in fam[0][2], "expected {a,b}"
    print("OK: fam[0][2] contains {a,b}")


if __name__ == "__main__":
    main()
