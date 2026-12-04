# KNOWLEDGE MAP — Phase 9

**Purpose:** a dependency map of the knowledge SARC/APEX requires, and a map of
*where the literature sits* on each node. A node marked **⚠ GAP** is one where
the literature does *not* contain a ready answer and the project must supply it.

---

## 1. The dependency graph

```text
                    ┌──────────────────────────────────────┐
                    │  D1  Dynamic transitive closure      │
                    │      (complete closure semantics)    │
                    └───────────────┬──────────────────────┘
                                    │ relaxes "complete"
                                    ▼
      ┌────────────────────────────────────────────────────────────────┐
      │ D2  PARTIAL reachability index                                │
      │     · D2a sound negatives  (no false negatives)  ← KEY AXIS   │
      │     · D2b unsound negatives (GRAIL, BFL-family)                │
      └───────────────┬───────────────────────┬────────────────────────┘
                      │ adds                 │ adds
                      ▼                       ▼
   ┌──────────────────────────┐   ┌──────────────────────────────────┐
   │ D3  LABEL-CONSTRAINED    │   │ D4  DYNAMIC / APPEND-ONLY update  │
   │     (path constraints)    │   │     model                        │
   │  · D3a alternation-based  │   │  · D4a insert-only / append-only │
   │  · D3b concatenation      │   │  · D4b insert+delete             │
   └───────────────┬──────────┘   │  · D4c amortised maintenance      │
                   │              └───────────────┬──────────────────┘
                   └──────────────┬───────────────┘
                                  ▼
        ┌─────────────────────────────────────────────────────────────┐
        │  ⚠ GAP-01  D2a ∧ D3 ∧ D4  —  partial + labels + dynamic   │
        │           with certified (sound) negatives                  │
        │  ⚠ GAP-02  space lower bound for D2a ∧ D3 ∧ D4              │
        │  ⚠ GAP-03  amortised maintenance for D2a ∧ D3 ∧ D4          │
        └───────────────┬─────────────────────────────────────────────┘
                        │ instantiates on
                        ▼
   ┌─────────────────────────────────────────────────────────────────┐
   │  D5  AI-AGENT PROVENANCE  (append-only causal DAG, labels)     │
   │      · D5a provenance graph construction                        │
   │      · D5b runtime taint / IFC monitoring                       │
   │      · D5c policy language for label semantics                  │
   └───────────────┬─────────────────────────────────────────────────┘
                   ▼
   ┌─────────────────────────────────────────────────────────────────┐
   │  D6  THREE-VALUED SEMANTICS  (TRUE / FALSE / UNKNOWN)           │
   │      · D6a formalisation of "certified absence"      ⚠ GAP-09   │
   │      · D6b soundness proof: FALSE ⇒ genuinely unreachable       │
   │      · D6c soundness proof: no false negatives                  │
   └───────────────┬─────────────────────────────────────────────────┘
                   ▼
   ┌─────────────────────────────────────────────────────────────────┐
   │  D7  EVALUATION  —  CAR, soundness rate, break-even            │
   │      · D7a metric definition                          ⚠ GAP-06   │
   │      · D7b differential fuzz harness (oracle brute-force)⚠ GAP-07│
   └─────────────────────────────────────────────────────────────────┘
```

---

## 2. Node-by-node literature placement

| Node | State of the art | Key papers | Status for SARC/APEX |
|---|---|---|---|
| **D1** Dynamic transitive closure | Fully solved, general (insert+delete), amortised | DAGGER (2013), DBL (2021), SEA 2025 (append-only) | **Solved.** Use as a tool, not a contribution. |
| **D2a** Partial index, sound negatives | Solved for **plain, static** graphs (BFL) | BFL; CSUR §5.1 | **Partially solved.** Extension to dynamic+labels is the gap. |
| **D2b** Partial index, unsound negatives | Solved (GRAIL, tree-cover family) | GRAIL (2010), CSUR §4 | **Solved.** Must be cited as the failure-mode counterexample. |
| **D3a** Label-constrained, alternation | Solved, static and dynamic but **complete** | Landmark (2017), P2H+ (2020), DLCR (2022) | **Solved** (complete route). DLCR is the baseline. |
| **D3b** Label-constrained, concatenation | Partial | Dyck-CFL (2022), ICDE 2023 | **Partially solved.** |
| **D3c** General regular constraints | Open | CSUR §5.2 | **Open** — a natural extension, not required for the thesis. |
| **D4a** Append-only | Solved exactly, O(1) query | **SEA 2025** | **Solved** — and it is the closest prior art. Must be a baseline. |
| **D4b** Insert + delete | Solved | DLCR (2022), DAGGER (2013) | **Solved.** |
| **D4c** Amortised maintenance | Solved for complete indexes | SEA 2025, M2HL (2025) | **Gap for the partial+sound variant only.** |
| **D5a** Agent provenance graphs | Emerging, unstructured | NeuroTaint (2026), PACE (2026) | **Available but heuristic.** |
| **D5b** Runtime IFC for agents | Formally explored, does not scale | Fides (2025), TTP, CaMeL (2025) | **Open.** ⚠ GAP-04 |
| **D5c** Policy label semantics | Weakly formalised | CSUR §5.3 (property graphs) | **Design contribution.** |
| **D6a** Three-valued semantics | Not formalised for LCR | DLCR §4.1.6 (distinguishes the two failure modes) | **Formalisation contribution.** ⚠ GAP-09 |
| **D6b/c** Soundness proofs | — | — | **The core theoretical deliverable.** ⚠ GAP-02 |
| **D7a** Metrics | No standard | Workspace `SUCCESS_CRITERIA.md` P8 | **Must fix P8** (audit F-05). ⚠ GAP-06 |
| **D7b** Differential harness | Absent | Workspace audit §8 | **Must build.** ⚠ GAP-07 |

---

## 3. The three "must-have" ingredients, and what makes each hard

### Ingredient 1 — a partial index with *sound* negatives on a dynamic labelled DAG

**Why it is hard.** The sound-negative property means the index must never
under-approximate reachability. Concretely: whenever the index says "no path",
there must be no path. That forces the index to represent the *entire* reachable
set for the nodes it claims are unreachable — which is exactly the space blow-up
that made complete indexes (DLCR: \(O(|V||E|)\)) impractical, and exactly what
partial indexes (GRAIL, Landmark) escape by giving up soundness.

**The known escape hatch.** BFL-family indexes achieve this on static plain
graphs by observing that the reachability ratio is low, so most nodes' reachable
sets are small enough to store. The design question SARC/APEX must answer is:
*does this survive when (i) the graph grows, (ii) paths are label-constrained, and
(iii) the reachable sets must be re-derived incrementally rather than
precomputed?*

**Key sub-problem.** With labels, "the reachable set" is not one set but a family
of sets indexed by label set. The space argument that rescues BFL (small reachable
sets) does not automatically survive the label product.

### Ingredient 2 — the three-valued semantics

Standard reachability returns a boolean. SARC/APEX needs:

| Answer | Meaning | Guarantee |
|---|---|---|
| `TRUE` | a satisfying path was found | witnessed (path or certificate) |
| `FALSE` | no satisfying path exists | **certified** — zero false negatives |
| `UNKNOWN` | the index cannot decide | no guarantee, but no false alarm either |

The `FALSE` row is the entire contribution. DLCR's §4.1.6 already draws the
distinction between *false negative* (landmark-style: "I say no, but a path
exists") and *false positive* (SARC-style: "I say yes, but no path exists") —
and explains that a landmark-style index therefore **cannot** be used for sound
absence certification. That is the theoretical wedge SARC/APEX inserts.

### Ingredient 3 — the evaluation story

The project currently has no defensible empirical claim, and its success
criteria contain a known-unprovable statement (audit finding F-05: *"never costs
more than brute force"* is false). The evaluation must be reframed as a
**break-even / certified-absence-rate** measurement:

- **CAR** (Certified Absence Rate): fraction of queries answered `FALSE` with a
  valid certificate, **without** graph traversal.
- **Soundness rate**: fraction of `FALSE` answers that are correct — must be
  **1.0** by construction, and verified by differential fuzzing.
- **Break-even**: the graph size / policy selectivity at which the index's total
  cost (build + amortised update + query) equals brute-force DFS.

---

## 4. Knowledge prerequisites, ranked by necessity

| # | Area | Why it is needed | Concrete source |
|---|---|---|---|
| 1 | **Graph algorithms: reachability indexes** | The entire baseline landscape | CSUR 2025 (full text archived); GRAIL; DLCR; SEA 2025 |
| 2 | **Amortised analysis** | GAP-03; the amortised bound | Felsner et al. (online chain decomposition); SEA 2025 §Node insertion |
| 3 | **Lattices / antichains / monotone frameworks** | Three-valued semantics; the "sound partial" property | Davey & Priestley, *Introduction to Lattices and Order* |
| 4 | **Abstract interpretation / data-flow analysis** | Connecting "sound over-approximation" to "no false negatives" | Cousot & Cousot; Nielson, Nielson & Hankin, *Principles of Program Analysis* |
| 5 | **Space–time trade-offs and lower bounds** | GAP-02, GAP-08 — the strongest theoretical contribution | Bentwein & Munro; cell-probe lower bounds |
| 6 | **IFC and taint analysis** | The security framing | Myers & Liskov; Schneider (2000) |
| 7 | **Automata / regular languages** | Label constraints; alternation vs concatenation | Hopcroft, Motwani & Ullman |
| 8 | **Incremental computation** | Append-only maintenance | Gupta & Mumick; `BIC` model (CSUR §5.1) |
| 9 | **LLM-agent provenance and IFC** | The application domain | Fides, NeuroTaint, PACE, CaMeL (all archived in `_tools/papers/`) |
| 10 | **Empirical method & fuzzing** | The missing harness (GAP-07) | Property-based testing; differential testing |

---

## 5. Knowledge the project **does not** need

Stating this explicitly prevents scope creep during a 52-week single-author
project:

- **Distributed/parallel index construction** — CSUR §5.4 is an open challenge,
  but solving it is not the thesis.
- **GDBMS integration** — CSUR §5.5. An engineering project, not a
  contribution.
- **General regular path constraints** (CSUR §5.2) — a natural *future work*
  paragraph, not a requirement.
- **Property-graph indexes** (CSUR §5.3) — adjacent, requires a different data
  model.
- **Streaming/sliding-window reachability** (CSUR §5.1, BIC model) — the
  `BIC` model is a natural extension and a good "future work" citation, but
  attempts to combine it will consume the project without strengthening the
  core claim.
- **Machine-learning-based reachability** — orthogonal; only relevant as a
  baseline comparison point.

---

## 6. The critical path

```text
  W1-4   Read TODS 2021 + ICDE 2023 + ICDE 2022 full texts   ← decides if GAP-01 is real
    │      (MUST happen first; a negative result invalidates the plan)
    ▼
  W5-8   Formal model: three-valued semantics + lattice of label sets
    │      + soundness lemma (FALSE ⇒ no path)
    ▼
  W9-16  Differential fuzz harness (oracle brute-force)        ← GAP-07
    │      + validate the CURRENT prototype, find the F-01..F-03 defects
    ▼
  W17-26 Design the partial sound-negative index + amortised maintenance
    │      + prove soundness; derive the space bound
    ▼
  W27-34 Evaluation: CAR, soundness rate, break-even curves
    │      on synthetic labelled DAGs + (if obtainable) agent traces
    ▼
  W35-52 Write-up: ACM TODS / PVLDB / IEEE S&P track
```

**The single point of failure is W1–W4.** If TODS 2021 or ICDE 2023 already
provides a partial, dynamic, label-constrained index with sound negatives, then
the indexing contribution evaporates and the project must pivot to the
security-only formulation (GAP-04 / GAP-06 / GAP-07), which is weaker but still
publishable.

This is why the audit's recommendation is **CONDITIONAL GO**, not GO.
