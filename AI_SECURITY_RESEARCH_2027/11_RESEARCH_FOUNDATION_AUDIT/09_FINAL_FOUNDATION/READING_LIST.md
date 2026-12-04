# READING LIST — Phase 14

**Purpose.** The complete, ordered reading list for the project, with archive
status and the reason each item is on the list.

**Status.** Nothing on this list has been "completed" as part of the audit
except where the archive status says *Full text archived* — and even then,
"archived" means the text is in the repository, not that the author has
internalised it.

**How to use it.** Items are ordered. Do not read out of order. The order is
the dependency order.

---

## Tier 1 — Mandatory before any implementation (Weeks 1–4)

These items gate the GO decision and every subsequent design choice.

| # | Work | Venue / Year | Why on the list | Archive |
|---|---|---|---|---|
| 1 | **Reachability indexing survey** | ACM Computing Surveys 2025/2026 | The field's own statement of the open challenge (§5.1). The primary evidence for the entire project. Also the reading map for everything else. | **Full text archived** |
| 2 | **Dynamic Label-Constrained Reachability (DLCR)** | PVLDB 2022 | The complete dynamic label-constrained index — the closest competitor. §4.1.6 is the passage that explains why partial indexes cannot certify negatives. | **Full text archived** |
| 3 | **Incremental Reachability Index** (Bulteau et al.) | SEA 2025 | The closest append-only exact index. Establishes the precise boundary of the novelty claim: it does $O(1)$ queries but is complete and has no label/security semantics. | **Full text archived** |
| 4 | **Landmark Indexing** | SIGMOD 2017 | The canonical *partial* label-constrained index, and the source of the false-positive / unsound-negative distinction that the whole sound-negative framing turns on. | In corpus |

### Tier 1b — The three decisive papers (Week 3)

| # | Work | Venue / Year | Why on the list | Archive |
|---|---|---|---|---|
| 5 | **Chen & Singh** | ACM TODS 2021 | **Decisive for K1.** May already characterise the sound-partial regime. | In corpus |
| 6 | **IFCA** (Pang et al.) | ICDE 2023 | **Decisive for K1.** Dynamic label-constrained indexing; a partial variant would close the algorithmic gap. | In corpus |
| 7 | **TTP** (Zou et al.) | VLDB 2025 | **Decisive for K2.** Vertex-level, cross-session taint tracking for agents; may already give certified absence. | In corpus |

---

## Tier 2 — Core algorithm and theory (Weeks 5–16)

### 2a. Reachability index families

| # | Work | Venue / Year | Why |
|---|---|---|---|
| 8 | **GRAIL** (Yıldırım et al.) | PVLDB 2010 | The origin of tree-cover partial indexing; the source of the false-negative problem SARC must avoid. |
| 9 | **P2H+** (Peng et al.) | PVLDB 2020 | Partitioned hash-based indexing; the space–time trade-off reference. |
| 10 | **M2HL** (Zeng et al.) | PVLDB 2025 | 2-hop labelling; the survey's nearest neighbour in §5.1. |
| 11 | **DLQ** (Peng et al.) | CIKM 2021 (demo) | The DLCR demo — quick context on the DLCR system. |
| 12 | **FMR / bounded-visit reachability** (Fagin et al.) | PODS 2012 | The three-valued (TRUE/FALSE/UNKNOWN) semantics precedent. The closest thing to the proposed semantics in the literature. |

### 2b. Dynamic reachability

| # | Work | Venue / Year | Why |
|---|---|---|---|
| 13 | **DAGGER** (Yıldırım et al.) | 2013 | Fully dynamic reference baseline. |
| 14 | **DBL** (Lyu et al.) | 2021 | Insertion-only dynamic baseline. |
| 15 | **Henzinger & Kaplan** | 2005 | The amortised-analysis framework needed for H4/T4. |

### 2c. Label-constrained and path-constrained reachability

| # | Work | Venue / Year | Why |
|---|---|---|---|
| 16 | **Path-constrained reachability surveys** | CSUR 2025/2026 | The §5.2 open challenges; the scope boundary for the project. |
| 17 | **Regular path query indexing** | various | Needed only for the characterisation branch (H2), to establish the boundary. |
| 18 | **Labeled-graph reachability** (context-free / regular) | various | Same. |

### 2d. The theoretical toolkit

| # | Work | Year | Why |
|---|---|---|---|
| 19 | **Abstract Interpretation** (Cousot & Cousot) | 1977 | The sound-over-approximation framework the design principle rests on. |
| 20 | **Monotone frameworks / worklist algorithms** | classic | The mechanics of the prototype and the amortisation argument. |
| 21 | **Graph partitioning for reachability** | various | The technique behind T2/T3. |
| 22 | **Cell-probe / OMv lower bounds** | classic | Only if T3 is pursued seriously. |

---

## Tier 3 — AI-agent security and IFC (parallel, Weeks 5–26)

### 3a. The applied framing

| # | Work | Venue / Year | Why |
|---|---|---|---|
| 23 | **PACE** | 2024–25 | Policy-aware agent provenance; the closest applied framing to SARC. |
| 24 | **NeuroTaint** | 2024 | LLM-based taint propagation; the heuristic baseline whose *lack* of soundness motivates the project. |
| 25 | **Fides** | arXiv 2505.23643 | Runtime enforcement for agents; its stated scalability limitation is a citable gap. |
| 26 | **ToolEmu** | 2024 | Agent-tool-use evaluation; a possible dataset source and a baseline. |
| 27 | **AgentSpec** | 2024 | Runtime enforcement via specification; the *specified* (not *certified*) alternative. |
| 28 | **CaMeL** | 2025 | Capability-based agent control; the state of the art in prevention. |
| 29 | **Progent** | 2025 | Programmable privilege control; a prevention-side comparator. |
| 30 | **AgentDojo** | 2024 | Prompt-injection benchmark; a candidate dataset. |
| 31 | **Prompt injection / indirect injection surveys** | 2024–26 | Frame the threat model section. |

### 3b. IFC foundations

| # | Work | Year | Why |
|---|---|---|---|
| 32 | **Myers & Liskov, *A Secure Distributed Object-Oriented System*** | 1997 | The lattice IFC foundation. |
| 33 | **Schneider, *Secure Information Flow in Dynamic Systems*** | 2000 | The enforcement axioms; the baseline for "does the monitor really guarantee". |
| 34 | **Denning, *Subexile Flow Control*** | 1976 | The historical origin of information-flow control. |
| 35 | **Program dependence graph / data lineage** | classic | The provenance-graph lineage. |
| 36 | **Runtime verification** (survey) | 2018–26 | The alternative mechanism class (monitoring vs. indexing). |

---

## Tier 4 — Agent-security survey coverage (Weeks 8–20)

The 900-paper corpus filtered on Groups E (AI security) and F (provenance) is
the systematic base for this tier. Rather than list every paper, the author
should read, per paper, only the section on *runtime monitoring / taint /
absence determination*. The corpus provides the map; the author chooses the
route.

**Target: 30–40 papers at abstract/title level, 8–10 at full-text level.**

---

## Tier 5 — Graph datasets and evaluation (Weeks 27–36)

| # | Work / dataset | Why |
|---|---|---|
| 37 | **SNAP graph datasets** (Stanford) | The standard collection used by the reachability baselines. |
| 38 | **DIMACS challenge datasets** | The classic transitive-closure test sets. |
| 39 | **Real-world DAG sources** (version-control file dependency graphs, biological DAGs) | Structural diversity beyond random graphs. |
| 40 | **Labeled-graph dataset families** | Needed for the label-constrained baselines (Landmark, DLCR). |
| 41 | **Erdős–Rényi / scale-free / R-MAT / preferential attachment** generators | The synthetic-DAG route (K5). |
| 42 | **Benchmarking methodology references** | Break-even analysis, workload design, avoiding strawman baselines. |

---

## Tier 6 — Venue-specific and craft (Weeks 37–52)

| # | Item | Why |
|---|---|---|
| 43 | **CORE 2023/2024 conference rankings** | For the venue claim in the proposal. |
| 44 | **ACM artefact evaluation guidelines** | The artefact requirements. |
| 45 | **IEEE artefact evaluation** | Same, for the security venue. |
| 46 | **Examples of recent sound-partial / certificate-based systems papers** | Presentation models for the framing. |
| 47 | **Abstraction-level writing guidance for the target venues** | The graph-theory and security venues differ substantially. |

---

## 5. Counting the list

| Tier | Items | Priority | Est. hours (full read) |
|---|---|---|---|
| Tier 1 + 1b | 7 | **Blocking** | ~28 h |
| Tier 2 | 15 | High | ~62 h |
| Tier 3 | 14 | High | ~46 h |
| Tier 4 | ~40 (selective) | Medium | ~40 h |
| Tier 5 | 6 | Medium | ~25 h |
| Tier 6 | 5 | Low | ~12 h |
| **Total** | **~87** | | **~213 h** |

The `KNOWLEDGE_PREREQUISITES.md` budget of ~154 h assumes *selective* rather
than exhaustive reading of Tiers 4–6; ~213 h is the exhaustive figure.

---

## 6. Reading discipline

1. **Read with a question.** Every paper is read against one of the RQs or
   K-criteria. Unstructured reading of 900 papers is impossible and produces
   nothing usable.
2. **Take structured notes** — one page per paper with: problem, mechanism,
   soundness, dynamism, labels, partiality, space, query time, what it does
   *not* do, and "does this threaten the project?"
3. **The threat question is mandatory.** If a paper is read without answering
   it, the reading has not been done.
4. **Record the negative results.** "This paper does X, therefore the project
   must do Y-not-X" is the most valuable note a paper can produce.
5. **Cite by section.** A claim about prior art without a section-level
   pointer is unusable in a rebuttal.

---

## 7. The four readings that decide the project

If the author reads nothing else, read these four, in this order:

1. **CSUR survey §5.1** — confirms the gap is real and is the field's own
   stated open challenge.
2. **DLCR §4.1.6 + §5** — confirms what a complete dynamic label-constrained
   index costs, and why partial indexes fail to certify negatives.
3. **TODS 2021** — the first chance the theory is already done.
4. **TTP** — the first chance the security framing is already done.

After these four, the author knows whether the project is D-A, D-B, D-C, or
D-D, and the remaining items can be prioritised accordingly.
