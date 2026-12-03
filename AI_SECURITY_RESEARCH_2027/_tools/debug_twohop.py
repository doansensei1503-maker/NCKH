from collections import defaultdict
import proto_sfi as P


def two_hop_label_sets(g):
    fam = defaultdict(lambda: defaultdict(set))
    for v in reversed(g.order):
        for (w, lab) in g.out.get(v, ()):
            fam[v][w].add(frozenset({lab}))
            for (tgt, S2) in fam.get(w, {}).items():
                fam[v][tgt].add(frozenset(set(S2) | {lab}))
    return fam


g = P.ProvenanceDAG()
for _ in range(4):
    g.add_node()
g.add_edge(0, 1, "a")
g.add_edge(1, 2, "b")
g.add_edge(0, 3, "c")

fam = two_hop_label_sets(g)
print("RAW fam[0] =", dict(fam[0]))
print("RAW fam[1] =", dict(fam[1]))
print("RAW fam[2] =", dict(fam[2]))
print()
print("TRACE:")
fam2 = defaultdict(lambda: defaultdict(set))
for v in reversed(g.order):
    print("  v={} out={}".format(v, list(g.out.get(v, ()))))
    for (w, lab) in g.out.get(v, ()):
        fam2[v][w].add(frozenset({lab}))
        src = fam2.get(w, {})
        print("    edge {}-{}->{} | fam[{}] = {}".format(v, lab, w, w, dict(src)))
        for (tgt, S2) in src.items():
            fam2[v][tgt].add(frozenset(set(S2) | {lab}))
