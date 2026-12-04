# RESEARCH EVOLUTION — Phase 9

**Scope:** the 40-year arc of reachability indexing, filtered through the lens of one
question: *has anyone built a partial reachability index that returns a certified
negative (no false negatives) on a dynamic graph?*

**Sources for this narrative:** the ACM Computing Surveys 2025/2026 survey
(`10.1145/3776737`, full text archived in `_tools/papers/CSUR2026_Reachability_Survey_FULL.md`),
DLCR (PVLDB 2022, full text archived), SEA 2025 *Incremental Reachability Index*
(full text archived), and the 900-paper screened corpus
(`03_LITERATURE_DATABASE/FINAL_LITERATURE_SET.csv`).

---

## 1. The arc in five phases

### Phase A (1989–2005) — exact indexes, brutal space

The problem starts with **complete** transitive-closure materialisation. Agrawal,
Borgida, Hosaghar, Jagadish & Vijayshankar (SIGMOD Record 1989) introduced the
"chain-based" ancestor–descendant representation; the same chain decomposition
still anchors today's work (SEA 2025 builds on it).

Everything in this era is *exact*: the index answers every query, correctly, with
zero traversal. The price is space proportional to the transitive closure, i.e.
\(O(|V|^2)\) in the worst case. This is the fundamental trade that the entire
literature then spends forty years trying to relax.

### Phase B (2005–2013) — tree-cover and 2-hop: structure instead of closure

**Tree-cover with interval labeling** (Aggarwal & Vitter 1989;BARÁNY et al.;
GRAIL, PVLDB 2010) replaces the closure with a *search tree* over the graph: a
path from \(s\) to \(t\) exists iff the tree-cover paths intersect in the right
way. The index stores intervals, so space drops to \(O(|V| \cdot L)\) for
\(L\) trees — but the answer becomes **probabilistic**: GRAIL can report a false
negative, so a negative answer is *not* a proof of absence.

**2-hop labeling** (DAGGER, 2013; the M2HL line, PVLDB 2025) stores for each
vertex \(v\) a set of "hub" vertices and the hops to them. Two-hop labels are
substantially more compact than tree-covers and support **path constraints**
naturally, because the label sets can carry automaton states.

Both families are *partial* in the sense that they can under-approximate
reachability — but the failure mode is **false negatives**. This is the key
fact that the rest of the arc turns on.

### Phase C (2013–2022) — label-constrained reachability becomes its own field

**Landmark Indexing** (SIGMOD 2017) is the first index to target
*label-constrained* reachability directly. It picks a small set of "landmark"
vertices, computes their label-constrained ancestor sets, and answers a query by
intersecting. It is explicitly a **partial index without false positives** — it
may claim a path exists when none does, but a negative answer is only sound when
the query is fully resolved. This is the exact opposite failure mode from
GRAIL's, and the two cannot be combined without care.

**P2H+** (PVLDB 2020, "Answering billion-scale label-constrained reachability
queries") pushes the *complete* route to scale using a hub-and-spoke
decomposition plus a reachability oracle, achieving microsecond queries at
billion-edge scale. The companion system demo is **DLQ** (CIKM 2021).

**DLCR** (PVLDB 2022) makes label-constrained reachability *dynamic*. It combines
a reachability-oracle design with label-set containment. DLCR is a **complete**
index: it answers every query exactly, and it supports insertions and deletions.
Its cost is high — \(O(|V|\cdot|E|)\) space — which is precisely why it does not
resolve the practical problem.

The parallel **plain-graph** line matters too, because its techniques transfer:
**BFL** (partial index *without false negatives*), **GRIPP** (partial index
*without false positives*), and **DBL** (dynamic reachability via block
decomposition, insertion-only).

### Phase D (2022–2025) — the partial-without-false-negatives pivot

This is where the field's centre of gravity moves, and it is the single most
important observation in this audit.

The CSUR survey describes the evolution precisely:

> *"Early plain reachability indexes were complete, such as tree cover and
> 2-hop labeling. These were followed by partial indexes without false
> positives, such as GRIPP, and more recently by partial indexes without false
> negatives, such as BFL. Although both types of partial indexes may require
> graph traversal, the design of partial indexes without false negatives is
> generally preferable to those without false positives. This is because the
> reachability ratio in real-world graphs … is typically very low. As a result,
> most queries are likely to return False. Thus, partial indexes without false
> negatives can return the correct result without traversal in most cases."*

The reason is structural, not aesthetic: **most reachability queries return
False**, so the common case is the *negative* case. An index that can certify a
negative without traversal is worth far more than one that can merely avoid
false alarms. This is the same intuition behind SARC/APEX — but the field has
already articulated it, four years earlier, in a top-tier survey.

### Phase E (2022–2025) — dynamic arrives, but incomplete

Three efforts attack dynamism:

1. **DAGGER** (2013) — fully dynamic reachability with 2-hop-style labels.
   Published by the GRAIL authors. Public code. Must be a baseline.
2. **DBL** (2021) — dynamic reachability via block decomposition; **insertion-only**.
3. **SEA 2025, *Incremental Reachability Index*** — append-only DAGs, combining
   Jagadish's static index with Felsner's online chain decomposition. Node data is
   **immutable**, so "queries are answered properly even if new nodes are
   inserted while the query is processed". Query time is **constant**. Theorem 3
   (Dilworth) grounds the chain count at the graph width \(w(G)\).

**SEA 2025 is the closest prior art in the plain-graph dynamic setting.** It is
append-only, it is exact, and it is O(1) per query. What it does *not* have is
edge labels. This is the single most important fact for the novelty assessment
(see `05_NOVELTY_AUDIT/NOVELTY_THREATS.md`).

---

## 2. The gap, stated by the field's own survey

The CSUR survey's §5.1 states the gap in two consecutive sentences, and it is
worth quoting both in full because they define the exact target:

> *"The main challenge for plain reachability indexes is that partial indexes
> without false negatives are mainly designed for static graphs, and a recent
> work, i.e., DBL [62], can only support insertion-only graphs. **Designing
> partial indexes without false negatives for dynamic graphs remains an open
> challenge.**"*

> *"For path-constrained reachability queries, designing partial indexes
> without false negatives for dynamic graphs remains an open challenge."*

The second sentence is the SARC/APEX gap, verbatim, stated by an
*ACM Computing Surveys* paper in 2025, and corroborated earlier and
independently by ICDE 2022:

> *"the existing techniques for LCR queries only construct partial index for
> better scalability, and their worst query time is not guaranteed and could be
> the same as an online BFS"*
> — Yang, Xiao, Gao & Zhou, ICDE 2022 (`10.1109/icde65706.2022.00225`)

**Assessment.** The gap is real, is independently attested by three sources
(CSUR 2025 §5.1; ICDE 2022 abstract; the workspace's own DLCR §4.1.6 reading),
and is *not* an artefact of poor searching. The novelty claim in SARC/APEX is
therefore **substantively defensible** — provided the contribution is stated as
*"first partial, dynamic, label-constrained index with sound (no-false-negative)
negatives"*, not as *"first dynamic reachability index"* or *"first sound
absence certificate"*, both of which are already taken.

---

## 3. What the arc says SARC/APEX must beat

| Prior art | What it already achieves | What SARC/APEX must add |
|---|---|---|
| SEA 2025 (plain) | append-only, exact, O(1) query, immutable node data, amortised chain decomposition | **edge labels + policy constraints**; a sound *negative* path that avoids traversal |
| DLCR (PVLDB 2022) | label-constrained, dynamic (insert+delete), complete, exact | **partial** index (space) + **sound negatives** (traversal avoidance) |
| Landmark (SIGMOD 2017) | label-constrained, partial, *without false positives*, static | **dynamic** + *without false negatives* (the two failure modes are complementary, not interchangeable) |
| BFL / DBL (plain) | partial *without false negatives*; DBL insertion-only | **path constraints** |
| DAGGER (2013) | fully dynamic 2-hop labels, public code | **label constraints** + **soundness guarantee** |

The intersection that remains open is precisely:
**dynamic** ∧ **label-constrained** ∧ **partial** ∧ **sound negatives**.

---

## 4. The parallel AI-security arc (2019 → 2026)

The second literature the project sits on has moved faster and in a different
direction — toward *heuristic* runtime monitors rather than *certified* ones.

- **NeuroTaint** (`arXiv 2604.23374`) — builds a *data-centric provenance graph*
  (DCPG) over agent traces and uses an LLM judge to classify flows. Heuristic:
  an LLM can be wrong, so a "clean" verdict is not a proof.
- **Fides** (`arXiv 2505.23643`) — formal IFC for agents; the paper's own
  limitation is that dependency complexity does not scale.
- **PACE** (`arXiv 2610.01349`) — an append-only provenance graph for agents,
  matching SARC/APEX's update model.
- **TTP** (Zenodo `10.5281/zenodo.20793383`) — reports cross-session soundness
  degradation (100% → 3% recall). **This paper has not been read in full text
  and is the single largest threat to GAP-04**: if it proves that certified
  absence is unattainable across sessions, the security framing changes.
- **CaMeL** (`arXiv 2503.18813`), **Progent**, **VEPA**, **ActGov**,
  **AgentArmor**, **VeriGuard**, **RoMA** — the design-pattern and
  verification-based counterpoint family: enforce capabilities rather than
  monitor flows afterwards.

**The structural observation.** The AI-security literature has *runtime
monitoring with heuristics*, and the graph-indexing literature has *exact
indexes without labels or without dynamism*. **Nobody has combined them.** That
combination is SARC/APEX's contribution — and it is also exactly why the
project sits at the seam of two fields, and why a reviewer from either field
will push back hard.

**The risk this creates.** The AI-security reviewer will say: *"you built a
graph index; where is the security contribution?"* The graph-algorithm reviewer
will say: *"DLCR and SEA 2025 already have your update model; where is the
algorithmic contribution?"* Both objections are answerable, but only if the
paper leads with the **combination** and states explicitly which single
ingredient is new.

---

## 5. Timeline summary

```text
1989  Agrawal et al. (SIGMOD Rec.)   chain-based ancestor/descendant  [complete]
1989  Aggarwal & Vitter               tree cover, interval labeling    [complete]
1999  Bender et al.                   level-based / BFS                 [complete]
2005  Bernstein, Goodman, Porat       backward search labels
2010  GRAIL (PVLDB)                   tree cover, probabilistic        [FALSE NEGATIVES]
2013  DAGGER                          2-hop, fully dynamic, public code
2013  Akiba et al. (SIGMOD)           pruned landmark labeling (dist)
2017  Landmark Indexing (SIGMOD)      label-constrained, partial        [FALSE POSITIVES]
2020  P2H+ (PVLDB)                    label-constrained at billion scale[complete]
2021  DBL                             dynamic reachability, insertion-only
2021  DLQ (CIKM demo)                 P2H+ system demo
2021  Chen & Singh (TODS, 50 pp)      *** NOT YET READ — could close the gap ***
2022  DLCR (PVLDB)                    label-constrained + dynamic       [complete]
2022  Dyck-CFL (PACMPL)               context-sensitive reachability
2023  IFCA (ICDE)                     index-free, O(1) dynamic reach.
2023  ICDE recursive label-concat.    *** NOT YET READ — could close the gap ***
2025  CSUR survey                     *** states the gap explicitly ***
2025  SEA 2025                        append-only exact O(1) index    [plain]
2025  M2HL (PVLDB)                    2-hop maintenance, dynamic small-world
2025  BFL                             partial, no false negatives, static
2026  NeuroTaint / PACE / Fides       agent provenance + runtime monitoring
```

---

## 6. Methodological note on this document

- Every survey quotation above is from the archived full text
  (`_tools/papers/CSUR2026_Reachability_Survey_FULL.md`), read in this audit.
- The SEA 2025 characterisation is from the archived full text
  (`_tools/papers/IncrementalReachabilityIndex_SEA2025.md`), read in this audit.
- The ICDE 2022 statement is from the **abstract** only (paywalled); it is
  labelled as such in `05_NOVELTY_AUDIT/COUNTER_EVIDENCE.md`.
- TODS 2021 (`10.1145/3451159`) and ICDE 2023 (`10.1109/icde55515.2023.00013`)
  are marked **NOT YET READ** and are the top items of the full-text reading
  backlog in `04_DEEP_ANALYSIS/PAPER_ANALYSIS_INDEX.md`.
