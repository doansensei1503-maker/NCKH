# KNOWLEDGE PREREQUISITES & LEARNING RESOURCES — Phase 14

**Purpose.** A prioritised, effort-estimated curriculum for the single author
of this 52-week project. It is scoped to what is *actually needed* for the
chosen direction — not to a generic graph-algorithms curriculum.

**Status.** A plan. No item here has been completed.

---

## 1. Critical-path knowledge (must acquire in Weeks 1–4)

These four items gate the GO decision. Without them the project cannot be
steered.

| # | Knowledge | Why critical | Effort | Source |
|---|---|---|---|---|
| **K-1** | The sound-partial reachability regime: what "partial index", "false negative", "false positive", "budget-constrained" mean *precisely* in this literature, and the frontier of what is known | The entire contribution is inside this regime; misreading it invalidates the framing | 6 h | DLCR §4.1.6; Landmark Indexing §3–4; the CSUR 2025 survey §2–§3 (archived in `_tools/papers/`) |
| **K-2** | Three-valued / certificate semantics for path-constrained queries | The semantics is contribution #1 | 4 h | TODS 2021; FMR (Fagin et al.) — see §5 |
| **K-3** | Agent-provenance graph models and the difference between *execution trajectory* and *causal provenance graph* | The applied framing; also the dataset problem (GAP-05) | 4 h | The 23-paper archive in `_tools/papers/`; PACE; NeuroTaint |
| **K-4** | The current state of agent-security runtime monitoring | Decides whether the security framing is redundant (K2) | 3 h | TTP; Fides; PACE; the 900-paper corpus filtered on Group E/F |

**Total: ~17 hours.** This is the highest-leverage time in the whole project.

---

## 2. Core algorithmic knowledge (Weeks 5–16)

| # | Topic | Specifics to master | Effort | Why |
|---|---|---|---|---|
| **K-5** | Reachability indexing families | Tree-cover (GRAIL), label-free & label-based; landmark; DAG-chain; hash-based; DLCR's complete scheme | 12 h | The comparison set and the design space |
| **K-6** | Dynamic / incremental reachability | Insertion-only vs. insert-and-delete; amortised vs. worst-case; the amortisation framework (Henzinger–Kaplan) | 8 h | H4 / T4; the update model |
| **K-7** | Label-constrained / path-constrained reachability | Monotone vs. conjunctive vs. regular label languages; the product construction; the "regular-path-query" family | 10 h | RQ5 / A2 / H2 — the load-bearing distinction |
| **K-8** | Abstract interpretation & sound over-approximation | Lattice joins/meets, widening, the soundness argument for over-approximations; the connection to data-flow analysis | 10 h | The mechanism §9.4 depends on |
| **K-9** | Monotone frameworks & worklist algorithms | Fixpoint computation, incremental fixpoint, differential dataflow; the efficiency argument for monotone propagation | 8 h | The prototype's actual mechanics and its amortisation |
| **K-10** | Partial materialisation & antichain representation | Dominance, maximal-element pruning, the space/precision trade; why antichains are the right summary | 6 h | The index's core data structure |
| **K-11** | Graph partitioning & space–time trade-offs | The general technique behind reachability lower bounds; the "index size vs. query time" argument | 8 h | T2/T3 |

**Subtotal: ~62 hours.** Spread over 12 weeks, this is ~5 h/week on top of the
reading and implementation — comfortable for one author.

---

## 3. Supporting knowledge (Weeks 17–52, as needed)

| # | Topic | Effort | Trigger |
|---|---|---|---|
| **K-12** | Information flow control | Myers–Liskov lattice; Schneider's enforcement axioms; static vs. dynamic IFC; why path-sensitivity matters | 10 h | Before §12 of the framework |
| **K-13** | Lower-bound techniques in graph algorithms | Cell-probe / OMv lower bounds; adversarially-constructed hard instances | 12 h | Only if T3 is pursued seriously |
| **K-14** | Graph dataset generation | Erdős–Rényi / scale-free / R-MAT / preferential-attachment; labelled-DAG generators with controllable label-product size | 6 h | Before K5 (the synthetic route) |
| **K-15** | Benchmarking methodology | Workload design, break-even analysis, avoiding strawman baselines, reporting negative results | 6 h | Before Phase 4 |
| **K-16** | Formal methods for the harness | Differential/metamorphic testing; property-based testing; reference-implementation semantics | 6 h | Phase 2 — needed early |
| **K-17** | LLM/agent instrumentation | Capturing tool-call traces with causal edges and labels | 10 h | Only if the K5-instrumentation route is taken |
| **K-18** | Publication craft for this venue mix | How a graph-theory paper and a security paper differ in framing, baselines, and threat models | 6 h | Before writing |
| **K-19** | Artefact evaluation | Current ACM/IEEE artefact requirements | 3 h | Week 40 |

**Subtotal: ~75 hours**, mostly on-demand.

---

## 4. Knowledge NOT needed (explicitly deprioritised)

Naming these prevents the classic single-author failure mode of over-reading.

- Distributed / parallel reachability indexing (CSUR §5.4) — out of scope.
- GDBMS and SQL integration (CSUR §5.5) — out of scope.
- Graph database internals — out of scope unless D-B is chosen.
- Streaming / sliding-window reachability (CSUR §5.1 BIC model) — a different
  problem; not a first paper.
- Property graphs (CSUR §5.3) — not a first paper.
- Model-internal attacks, adversarial ML, prompt-injection *mitigation* — the
  project is about *monitoring*, not *defending* the model.
- Full formal-verification toolchains (TLA+, Dafny, VeriFast) — useful but not
  required; hand proofs plus a differential harness suffice for the intended
  contributions.

---

## 5. Reading list

### Tier 1 — Mandatory, full text, before Week 5

| # | Work | Why | Archive status |
|---|---|---|---|
| R1 | **ACM Computing Surveys 2025/2026** — reachability indexing survey | The field's own statement of the open challenge; §5.1 is the primary evidence for the entire project | **Full text archived** (`CSUR2026_Reachability_Survey_FULL.md`) |
| R2 | **DLCR** — *Dynamic Label-Constrained Reachability* (PVLDB 2022) | The complete dynamic label-constrained index; the closest competitor; §4.1.6 explains why landmark-style partial indexes cannot certify negatives | **Full text archived** |
| R3 | **SEA 2025** — *Incremental Reachability Index* (Bulteau et al.) | The closest append-only exact index; establishes the boundary of the novelty claim | **Full text archived** |
| R4 | **Landmark Indexing** (SIGMOD 2017) | The canonical partial label-constrained index; source of the false-positive/unsound-negative distinction | In corpus |
| R5 | **TODS 2021** (Chen & Singh) | Decisive reading for K1; possible prior-art collision | In corpus |
| R6 | **ICDE 2023** (IFCA) | Decisive reading for K1 | In corpus |
| R7 | **TTP** (VLDB 2025) | Decisive reading for K2; the closest agent-security work | In corpus |
| R8 | **CSUR survey bibliography** | The reading map for everything else | Archived |

### Tier 2 — Required before the index design (Weeks 5–16)

| # | Work | Why |
|---|---|---|
| R9 | **GRAIL** (PVLDB 2010) — tree-cover indexing | The origin of partial reachability indexes; the source of the false-negative problem |
| R10 | **DAGGER** (2013) | Fully dynamic reference |
| R11 | **DBL** (2021) | Insertion-only dynamic reference |
| R12 | **FMR** (Fagin et al., PODS 2012) — *Fast monorepo* / bounded-visit reachability semantics | The three-valued (TRUE/FALSE/UNKNOWN) semantics precedent |
| R13 | **P2H+** (PVLDB 2020) | Partitioned hash-based indexing; the space–time trade-off reference |
| R14 | **M2HL** (PVLDB 2025) — 2-hop labeling | Recent label-scheme work; §5.1's neighbour |
| R15 | **NeuroTaint**, **PACE**, **Fides** | The AI-agent-security framing baseline |
| R16 | **Myers & Liskov** (1997) | IFC foundations |
| R17 | **Schneider** (2000) — *secure information flow in dynamic systems* | Enforcement axioms |
| R18 | **Henzinger & Kaplan** — amortised dynamic algorithms | The amortisation framework for H4 |
| R19 | **P2682 / P2H+ space-time trade-off literature** | For T2/T3 |

### Tier 3 — Agent-security reading list (from the 23-paper archive)

`_tools/papers/` holds 23 full-text papers on AI-agent security. Priority order:

1. **PACE** — policy-aware agent provenance; the closest applied framing.
2. **NeuroTaint** — LLM-based taint propagation; the heuristic baseline.
3. **TTP** — cross-session vertex-level taint; the decisive paper for K2.
4. **Fides** — runtime enforcement; the scalability limitation to cite.
5. **AgentSpec**, **CaMeL**, **Progent**, **ToolEmu** — policy/specification and
   evaluation frameworks.
6. The remainder — background and related-work coverage.

### Tier 4 — Background / historical (for `04_DEEP_ANALYSIS/RESEARCH_EVOLUTION.md`)

Already covered by the archived `RESEARCH_EVOLUTION.md`. Read for framing, not
for method.

---

## 6. Effort budget

| Tier | Effort | Window |
|---|---|---|
| Tier 1 (critical path) | 17 h | Weeks 1–4 |
| Tier 2 (core algorithm) | 62 h | Weeks 5–16 |
| Supporting knowledge | 75 h | Weeks 17–52, on demand |
| **Total** | **~154 h** | Over 52 weeks ≈ **3 h/week** |

This fits comfortably alongside implementation and writing. **The risk is not
the reading load — it is under-reading the four decisive papers.** Those get
uninterrupted, first-in-the-day attention.

---

## 7. Gaps in the author's background (assessed from the repository)

Assessed from the artefacts present in `D:\NCKH`, not from the author's
self-report. These are inferences and are labelled as such.

| Suspected gap | Evidence | Priority |
|---|---|---|
| **Lower bounds in graph algorithms** | The workspace's theorem candidates are stated without lower-bound arguments; `MISSING_INFORMATION.md` records the absence | High if T3 pursued; the D-C pivot accepts this |
| **Lattice theory / abstract interpretation formalism** | The soundness argument is sketched in prose, not in lattice terms | High — K-8 |
| **Adversarial instance construction** | No hard-instance family appears in the workspace | Medium — K-13, only if needed |
| **Amortised analysis** | The prototype's update cost is asserted, not amortised | Medium — K-6, K-9 |
| **Statistical rigour in evaluation** | The workspace has no measurement-plan document | Medium — K-15 |
| **System-level evaluation hygiene** | P8 is false as stated (F-05) | Medium — K-15 |

**None of these is disqualifying.** They are all learnable in the 154-hour
budget, and the D-C/D-D pivots are less demanding on the hardest of them.

---

## 8. How to verify the curriculum was sufficient

At the end of each phase, the author should be able to answer the phase's
question *in their own words and with citations*. If not, the gap goes back on
the list. Concretely:

| After | The author must be able to |
|---|---|
| Week 4 | State the sound-partial frontier precisely, citing the survey and DLCR §4.1.6; state whether K1/K2 fired |
| Week 12 | Write the soundness argument for the intended index without gaps, or declare the failure and pivot |
| Week 26 | Explain why the label product does (or does not) destroy the sound-partial regime, with a proof sketch or a measurement |
| Week 40 | Justify the evaluation design against the three objections a hostile reviewer would raise |

---

## 9. Standing instruction for the author

> Do not begin designing the index before the four Tier-1 readings are complete
> and written up. The workspace's existing design already contains three
> soundness defects (F-01, F-02, F-03) that a two-hour reading of DLCR §4.1.6
> would have caught. Reading first is not overhead; it is the cheapest possible
> way to avoid redesigning.
