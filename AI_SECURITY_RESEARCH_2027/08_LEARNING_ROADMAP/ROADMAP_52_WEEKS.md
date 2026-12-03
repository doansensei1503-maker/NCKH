# 52-Week Research Roadmap — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03
**Total budget:** ≤ 60 h/week (adjusted to the academic calendar)
**Structure:** 10 phases, 6 Go/No-Go gates
**Machine-readable version:** `WEEKLY_TASKS.csv`

---

## 0. Operating principles

1. **The novelty and feasibility checks start in week 1**, not week 26. The literature review and
   the first prototype begin immediately.
2. **Every week produces an artefact**, not just "activity". A week with no committed artefact is
   a failed week.
3. **Every gate has a pre-registered decision rule** and a **pre-registered fallback**. The
   fallbacks are not defeats; they are alternative publications that remain valid.
4. **The gates are placed to fail early.** G1 and G2 catch an infeasible topic; G4 catches a
   non-working mechanism; G5 catches an unsound or unpublishable result.
5. **Hours are a budget, not a target.** The weekly plan assumes 45 h/week of *research* during
   the semester and 55–60 h/week during the breaks. The exam weeks are explicitly protected.
6. **Learning and research are interleaved.** Every phase pairs a *learning objective* with a
   *research deliverable*, so the mathematics is learned **because it is needed now**.

### 0.1 Weekly hour template (semester)

| Block | Hours | Activity |
|---|---:|---|
| Mathematical reading | 8 | The week's mathematics, worked examples by hand |
| Algorithm study + implementation | 12 | Reading + coding the week's algorithms |
| AI-Security reading | 6 | The week's agent-security papers |
| Literature review / novelty tracking | 4 | Continued screening + snowballing |
| Research implementation | 12 | The current phase's code |
| Writing + notes | 4 | The research log, the math notes, the manuscript fragments |
| English academic practice | 2 | Reading/writing an abstract, a related-work paragraph |
| **Total** | **48** | + 6–12 h of buffer in exam weeks |

### 0.2 The Go/No-Go gates

| Gate | Week | Question | FAIL means |
|---|---|---|---|
| **G1** | 4 | Is the topic feasible and the tooling working? | Change topic |
| **G2** | 8 | Does the prototype validate the core claim? | Narrow or change topic |
| **G3** | 16 | Is the novelty confirmed and a dataset obtainable? | Pivot to the fallback topic |
| **G4** | 24 | Does the mechanism work and beat the baseline? | Pivot to Fallback F5 (systems paper) |
| **G5** | 36 | Do the full experiments hold with 0 unsound negatives? | Fix and re-run, or pivot |
| **G6** | 44 | Is the novelty still intact and the manuscript complete? | Reframe or postpone |

---

## Phase 1 — Foundation and Research Feasibility (Weeks 1–4)

**Objective.** Close the mathematical and algorithmic gaps; verify the tooling; begin the
literature review; decide whether the topic is feasible.

### Week 1 — Environment, tooling, and the problem statement

| Field | Detail |
|---|---|
| **Knowledge goal** | Set up a reproducible research environment; learn the graph-theoretic vocabulary. |
| **Mathematics** | Graphs, digraphs, DAGs, topological order, reachability, paths, walks; the difference between a path and a walk. |
| **Algorithms** | DFS, BFS; topological sort (Kahn's algorithm); strongly connected components (Tarjan/Kosaraju). |
| **AI** | What an LLM agent *is*: the agent loop, tool use, memory, context assembly. Read the tool-calling API docs of 2 frameworks. |
| **Cybersecurity** | Information-flow control: the taint metaphor; sources, sinks, sanitizers; the confidentiality lattice; Bell–LaPadula in one paragraph. |
| **Official documentation** | Python 3.13 tutorial (ch. 3–5); NetworkX docs (Graph algorithms); SymPy docs (sets, logic, combinatorics). |
| **Papers to read** | The CSUR reachability-indexing survey, **§1–§2** (the taxonomy). |
| **Math exercises** | Prove: (i) every finite DAG has a topological order; (ii) reachability in a DAG is decidable in \(O(n+m)\); (iii) the transitive closure of a DAG is a partial order. |
| **Programming exercises** | Implement topological sort, BFS reachability, and a brute-force path enumerator (with a length cap) in Python. **The path enumerator is a future oracle — build it now.** |
| **Research task** | Write `PROBLEM_STATEMENT_v0.md`: the LCR problem, in your own words, with 5 examples including the degenerate one. |
| **Deliverable** | `research_log/week01.md`; `tools/graphlib.py`; `PROBLEM_STATEMENT_v0.md`. |
| **Self-check** | "Could I explain, in 5 minutes and without notes, what the LCR problem is and why it is not plain reachability?" |
| **Hours** | 40 (light week: the semester has just started) |

### Week 2 — Label-constrained reachability and the first counterexamples

| Field | Detail |
|---|---|
| **Knowledge goal** | Formalise LCR; find the first counterexamples by hand. |
| **Mathematics** | The minimal-family characterisation (Prop. 3.3): the upward-closed family of admissible label sets; antichains in a Boolean lattice; Sperner's theorem (statement only). |
| **Algorithms** | The 2-hop labelling idea (reachability sets at distance ≤ 2); the tree-cover labelling idea. |
| **AI** | Context windows and how agents assemble them; why a "context" is a *provenance* object. |
| **Cybersecurity** | Label-constrained reachability as an IFC query; why "the policy is a set of labels" is the simplest useful IFC fragment. |
| **Official documentation** | NetworkX: `all_simple_paths`, `descendants`, `ancestors`. |
| **Papers to read** | DLCR (VLDB 2022), **§1–§2** — the problem statement and the construction's idea. |
| **Math exercises** | For a given small DAG and label set, compute \(\mathcal{F}(s,t)\) and \(\mathcal{M}(s,t)\) by hand. Prove \(\mathcal{M}(s,t)\) is an antichain and is upward-closed. Prove the exponential-size claim for a "layered" DAG. |
| **Programming exercises** | Implement `lcr_bruteforce(s,t,Psi)` by enumerating paths; implement `lcr_family(s,t)` by DP. **Check they agree on 1 000 random small instances.** |
| **Research task** | Hand-search for counterexamples: try to find a case where "no \(\Psi\)-label on any path from \(s\)" holds but a \(\Psi\)-admissible path exists. **You will not find one** — that is the point. Then find the case where the *converse* fails. |
| **Deliverable** | `counterexamples_v0.md` (at least 4 counterexamples, each with a drawing); `tools/lcr.py`. |
| **Self-check** | "Can I state, in one sentence, why the node-local closure test is sound but weak?" |
| **Hours** | 46 |

### Week 3 — The literature-review machinery

| Field | Detail |
|---|---|
| **Knowledge goal** | Learn to run a systematic search reproducibly. |
| **Mathematics** | PRISMA-style reporting; inclusion/exclusion criteria; the PICOC framework. |
| **Algorithms** | JSON-schema querying; inverted-index deduplication; title normalisation. |
| **AI** | How to read an ML/AI-systems paper's experimental section critically (datasets, baselines, seeds, ablations). |
| **Cybersecurity** | The AI-agent threat landscape: prompt injection, tool abuse, memory poisoning, exfiltration — a taxonomy. |
| **Official documentation** | arXiv API user manual; Crossref REST API reference; the Crossref "polite pool" etiquette. |
| **Papers to read** | NeuroTaint (full text) — Sections 1–4. Note the cost rule and the DCPG construction. |
| **Math exercises** | Write the PICOC table for our problem: Population, Intervention, Comparison, Outcome, Context. |
| **Programming exercises** | Implement `search.py` (arXiv + Crossref, backoff, User-Agent); implement `dedup.py` (normalised title + DOI + arXiv-ID keys). |
| **Research task** | Execute the first 8 queries (4 algorithmic-kernel, 4 AI-security). Log every query verbatim in `SEARCH_LOG.md`. |
| **Deliverable** | `_tools/search.py`, `_tools/dedup.py`; `01_LITERATURE_REVIEW/SEARCH_PROTOCOL.md`; the first 8 logged queries. |
| **Self-check** | "Could a stranger reproduce my first 8 searches exactly?" |
| **Hours** | 48 |

### Week 4 — **GATE G1** — the feasibility decision

| Field | Detail |
|---|---|
| **Deliverables this week** | Complete the screening of the first ~400 records; write the refined problem statement; complete the toolchain check (Python, SymPy, NetworkX, z3); produce the `GATE_G1_REPORT.md`. |
| **Gate G1 checklist** | ☐ The toolchain runs (Python 3.13, z3 5.4.1, SymPy 1.14, NetworkX 3.7). ☐ At least 400 records screened with logged exclusion reasons. ☐ The 5 nearest prior works identified and read at the abstract level. ☐ The problem statement is written and is non-trivial. ☐ The mathematics required is listed with the weeks it will be learned. ☐ The topic still has an identifiable gap. |
| **FAIL plan** | If the gap disappears or the topic is not tractable: revert to Candidate F (the pure indexing version) or Candidate C-12 (the benchmark). Both are within reach in 4 weeks. |
| **Hours** | 44 |

---

## Phase 2 — Mathematical and Algorithmic Foundation (Weeks 5–8)

**Objective.** Learn the mathematics the project needs; build and verify the first prototype.

### Week 5 — Abstract interpretation and monotone fixpoints

| Field | Detail |
|---|---|
| **Knowledge goal** | Understand the abstract-interpretation vocabulary our construction lives in. |
| **Mathematics** | Lattices; partial orders; monotone maps; least fixed points; Knaster–Tarski (statement); widening/narrowing; the collecting semantics. |
| **Algorithms** | Worklist (chaotic iteration) algorithms; the difference from a topological DP; termination via a widening or a height bound. |
| **AI** | — (focus week) |
| **Cybersecurity** | Taint lattices and declassification (the classical view). |
| **Official documentation** | Cousot & Cousot 1977, §1–§3 (skim); the z3 fixedpoint / recursive-function API. |
| **Papers to read** | *Limits of IFC Enforcement for Agentic Systems* (full text) — the label-creep argument. |
| **Math exercises** | Prove the collecting semantics of the forward \(\Psi\)-propagation operator; prove that the least fixed point of a monotone operator on a finite lattice is computable by worklist iteration. |
| **Programming exercises** | Implement a generic worklist fixpoint engine over a finite lattice; instantiate it for the \(\Psi\)-reachable set; check it against the DP. |
| **Research task** | Formalise the \(\Psi\)-saturated set and try to find a graph where the saturation check passes but a \(\Psi\)-admissible path exists. **This is the key test of the central idea.** |
| **Deliverable** | `tools/fixpoint.py`; `notes/abstract_interpretation.md` (1 page, your own words). |
| **Self-check** | "Can I explain why a monotone fixpoint over a finite lattice is reachable by worklist iteration?" |
| **Hours** | 48 |

### Week 6 — The soundness theorem and its verification

| Field | Detail |
|---|---|
| **Knowledge goal** | Turn an intuition into a proof and into a machine check. |
| **Mathematics** | Proof technique: induction on path length; the notion of a *sound* over-approximation; the "over-approximation only" principle and why it is the safe direction. |
| **Algorithms** | Brute-force oracles; differential testing; the design of a fuzzing harness. |
| **AI** | — |
| **Cybersecurity** | Why "sound" and "complete" are the right axes for a security primitive. |
| **Official documentation** | `hypothesis` (property-based testing) or `pytest` + `random`; SymPy's simplification for the induction step. |
| **Papers to read** | The CSUR survey, **§4.1.4** (the landmark index) and **§5.1** (the open challenge). |
| **Math exercises** | Prove Theorem A.1 (the closure certificate is sound for \(s\neq t\)). Then find and characterise the \(s=t\) counterexample. Prove the general statement: *any* over-approximation of the label set on paths from \(s\) yields a sound disjointness test. |
| **Programming exercises** | Implement `verify_theorem.py`: enumerate random DAGs, compare the certificate's answer against the brute-force oracle, **count the violations**, and separate the degenerate ones. |
| **Research task** | Run the verification with 10 000+ triples. Record the violation count. If it is > 0, stop and analyse before proceeding. |
| **Deliverable** | `tools/verify_theorem.py`; `notes/theorem_A1.md` with the formal statement and the machine-check report. |
| **Self-check** | "Is the violation count exactly 0 on non-degenerate triples?" |
| **Hours** | 50 |

### Week 7 — The complete index as a ceiling

| Field | Detail |
|---|---|
| **Knowledge goal** | Understand what *exactness* costs, by building it. |
| **Mathematics** | The minimal family \(\mathcal{M}(s,t)\); its exponential size; the antichain structure; Sperner's theorem (full statement + proof). |
| **Algorithms** | Reverse-topological DP over path-label families; set-of-sets representation; bitset encoding of label sets. |
| **AI** | — |
| **Cybersecurity** | — |
| **Official documentation** | Python `frozenset`, `int` bitmask operations; `itertools.product` for the exponential enumeration. |
| **Papers to read** | DLCR (VLDB 2022), **§3–§4** — the construction in detail. Write down how their mechanism differs from ours. |
| **Math exercises** | Prove: the number of distinct minimal label sets can be \(\binom{k}{\lfloor k/2\rfloor}\). Construct a DAG achieving this. |
| **Programming exercises** | Implement `target_aware` (the exact family index). Verify CAR = 100 % and 0 unsound on random DAGs with \(n\in\{60,120,240\}\). Measure the space. |
| **Research task** | Measure the space blow-up as a function of \(k\). Produce the first "ceiling vs. baseline" table. |
| **Deliverable** | `tools/proto_target_aware.py`; `results/ceiling_vs_baseline.csv`. |
| **Self-check** | "Do I now have both a sound-but-weak baseline and an exact-but-expensive ceiling?" |
| **Hours** | 50 |

### Week 8 — **GATE G2** — the prototype decision

| Field | Detail |
|---|---|
| **Deliverables this week** | The complete prototype suite (`verify_theorem.py`, `proto_target_aware.py`, `fixed_twohop.py`); the measured baseline weakness (CAR 26.5–39.0 %); the degeneracy characterisation; the first version of `DEFINITIONS.md` and `THEOREM_CANDIDATES.md`. |
| **Gate G2 checklist** | ☐ Theorem A.1 machine-verified with 0 violations on ≥ 10 000 non-degenerate triples. ☐ The \(s=t\) degeneracy identified, quantified, and guarded. ☐ The exact ceiling implemented and verified. ☐ The baseline weakness **measured** (not assumed). ☐ The mechanism that fixes the weakness **sketched** (the joint/closed frontier). ☐ A written outline of the paper's §3–§5. |
| **FAIL plan** | If the soundness theorem fails, or the measured weakness is < 15 %, the motivation evaporates. Pivot to Candidate F (the pure partial-index version with the landmark baseline as the target). |
| **Hours** | 46 |

---

## Phase 3 — Literature Review and Novelty Validation (Weeks 9–16)

**Objective.** Complete the review; obtain the closest prior works in full text; confirm the gap.

### Week 9 — The algorithmic lineage

**Focus:** the 2-hop / tree-cover / Bloom-label / landmark families. Read the CSUR survey in full
(1 234 lines). Implement the 2-hop baseline. **Deliverable:** `notes/lineage.md` (a 2-page
comparison of the four families) + `tools/two_hop.py`.

### Week 10 — The closest prior work, in full

**Focus:** obtain and read the **landmark index** (Valstar et al., SIGMOD 2017) **in full** —
this is **mandatory condition M11** and the single most important literature task of the
project. Extract the precise statement of its false-negative behaviour with the page/section.
**Deliverable:** `_tools/papers/landmark_full.md` + `notes/landmark_analysis.md` (3 pages: the
construction, the budget mechanism, the exact statement about correctness, the space/query
bounds, and a paragraph of what a reviewer would say to us).

### Week 11 — The dynamic reachability lineage

**Focus:** SEA 2025 (full text); the general dynamic-reachability literature; the conditional
lower bounds. **Deliverable:** `notes/dynamic_lineage.md` + the design of the amortised-update
argument.

### Week 12 — The AI-agent security landscape

**Focus:** PACE (full text), TTP, CaMeL, PCAS, ActGov, VEPA, Progent, AgentArmor/GUARD/VeriGuard.
Extract for each: the provenance representation, the update model, the skip condition
(heuristic/conservative/none/provable), and the measured results. **Deliverable:** the
`{NeuroTaint, PACE, TTP, Fides, APEX}` contrast table (mandatory condition **M10**).

### Week 13 — The three-valued and epistemic literature

**Focus:** *When Static Reachability Says No*; FLARE; the taint-analysis indexing literature. Establish
exactly what we may and may not claim about novelty. **Deliverable:** `notes/novelty_boundary.md`.

### Week 14 — The IFC-lattice and declassification literature

**Focus:** classical IFC (Bell–LaPadula, Myers–Liskov), declassification, the limits-of-IFC paper.
Establish the lattice generalisation as future work and the declassification invalidation rule.
**Deliverable:** `notes/ifc_relationship.md` (mandatory condition **M8**'s literature half).

### Week 15 — The mathematical-equivalence audit

**Focus:** the 18 standard problems of §IX of the mandate; adjudicate each reduction rigorously;
identify the min-cut relationship and the abstract-interpretation framing.
**Deliverable:** `02_NOVELTY_ANALYSIS/MATHEMATICAL_EQUIVALENCE.md` (final).

### Week 16 — **GATE G3** — the novelty and dataset decision

| Field | Detail |
|---|---|
| **Deliverables this week** | `LITERATURE_MATRIX.csv` (final, ≥ 30 entries); `OVERLAP_MATRIX.csv` (≥ 10 axes × ≥ 15 works); `NOVELTY_REPORT.md`; `OPEN_RESEARCH_PROBLEMS.md`; the **dataset reconnaissance report**. |
| **Gate G3 checklist** | ☐ The screening target (200–500) is met or the shortfall is documented with a reason. ☐ The closest prior works are read **in full** (M11 done). ☐ The novelty statement is written and passes the forbidden-formulation checklist. ☐ **The dataset question is answered:** (a) does a public dataset with *explicit causal edges* exist? (b) does a public agent-trace dataset with *label diversity* (\(k_{\text{eff}}\ge4\)) exist? (c) is the self-generated instrumented-trace pipeline feasible? ☐ The AI-security contrast table is complete (M10). |
| **FAIL plan** | If no dataset with \(k_{\text{eff}}\ge4\) is obtainable: restrict the paper's claims to the multi-label regime, pivot the evaluation to the `SYN-AGENT` synthetic family + self-generated traces, and **record the restriction prominently**. If the novelty is gone: pivot to Candidate C-12 (the benchmark) or Candidate F. |
| **Hours** | 48 |

---

## Phase 4 — Mathematical Modelling (Weeks 17–24)

**Objective.** Freeze the model, prove the core theorems, and settle the trade-off claim.

### Week 17 — The formal model, v1

**Focus:** `PROBLEM_FORMULATION.md` and `DEFINITIONS.md` — every symbol, every assumption, every
definition, with the justification for each assumption. **Deliverable:** the two files, plus a
10-minute recorded self-explanation (a recording forces clarity).

### Week 18 — The counterexample catalogue

**Focus:** enumerate **all** the ways the natural approaches fail, with a proof or a measurement
for each. Target: 10 counterexamples / design constraints. **Deliverable:**
`04_MATHEMATICAL_MODEL/COUNTEREXAMPLES.md`.

### Week 19 — The saturation certificate and the class-merging lemma

**Focus:** the formal proof of the saturation proposition; the **correct** class-merging soundness
lemma with the containment hypothesis (mandatory condition **M1**). **This is the week the
project's main correctness risk is closed.** **Deliverable:** the two proofs + a fuzz harness
that specifically targets multi-source queries.

### Week 20 — The amortised-update theorem and the compositional-soundness theorem

**Focus:** the monotonicity argument; the accounting; the policy-revision cost; the
compositional-soundness theorem (mandatory condition **M4**); the restated lower bound
(mandatory condition **M3**). **Deliverable:** `COMPLEXITY_ANALYSIS.md` (final) + the two
theorems.

### Week 21 — The restricted trade-off theorem (Fallback F2)

**Focus:** the laminar-label-algebra special case; the antichain-to-tree reduction; the frontier
test as an ancestor test; the achievable bound. **Deliverable:** the theorem + proof. **If this
cannot be proved, execute the alternative: demote the claim and rewrite the abstract (mandatory
condition M2).**

### Week 22 — The theorem candidates and the proof strategies

**Focus:** every remaining statement we want to make; its status (proved / proved-with-machine-
check / conjectured); the proof strategy for each. **Deliverable:**
`THEOREM_CANDIDATES.md` with an explicit status column. **This document is the honest ledger
of the mathematics.**

### Week 23 — The security model

**Focus:** the adversary model, the trusted computing base, the end-to-end property, the
semantic-dominance assumption, the residual risks (mandatory conditions **M8**, **M9**).
**Deliverable:** `notes/security_model.md` + the semantic-compatibility analysis.

### Week 24 — **GATE G4** — the mechanism and dataset decision

| Field | Detail |
|---|---|
| **Deliverables this week** | The APEX prototype (the closed frontier, the worklist, the class sharing, the lazy/capped construction); the fuzz harness with 0 violations on ≥ 10 000 triples; the measured CAR vs. `LC` on identical instances; the measured group-size distribution on the available traces; the measured \(k_{\text{eff}}\); the revised complexity table. |
| **Gate G4 checklist** | ☐ The fuzz harness reports **0** violations. ☐ APEX's CAR **exceeds** `LC`'s on the same instances (with a Wilcoxon test). ☐ APEX's total work is below `BRUTE`'s on the measured group sizes (the break-even check). ☐ \(k_{\text{eff}} \ge 4\) on the primary dataset — **or** the claims are restricted accordingly. ☐ The restricted trade-off theorem is proved (M2) **or** the abstract has been rewritten. ☐ The class-merging proof is correct (M1). |
| **FAIL plan** | If APEX's CAR ≤ `LC`'s: the central claim fails. Execute **Fallback F5** — publish as a sound systems contribution with the security instantiation as the primary result and the CAR gain reported honestly as null. If the dataset fails: pivot to the `SYN-AGENT` family and frame the evaluation as a *controlled* study. |
| **Hours** | 50 |

---

## Phase 5 — Algorithm Design (Weeks 25–30)

**Objective.** Turn the model into an efficient, well-engineered implementation with the full
baseline suite.

### Week 25 — The data structures

**Focus:** the CSR adjacency; the bitmask closure; the frontier bitsets; the source classes; the
LRU eviction; the optional witness store. **Deliverable:** `tools/apex/` (the package skeleton) +
the space accounting.

### Week 26 — The incremental maintenance

**Focus:** the worklist; the saturation re-verification; the class-sharing worklist; the
topological-order invalidation handling (and the re-sort frequency measurement).
**Deliverable:** the implementation + the amortisation instrumentation.

### Week 27 — The query API and the batched evaluation

**Focus:** `Certify`, `QueryBatch`, the group-by-(source, policy) optimisation, the lazy
construction, the frontier cap, the abandonment path. **Deliverable:** the implementation +
the micro-benchmarks.

### Week 28 — The monitor integration

**Focus:** the monitor loop; the skip condition; the semantic-dominance check; the confusion-matrix
instrumentation. **Deliverable:** the integration + the trace-evaluation harness.

### Week 29 — The baseline suite

**Focus:** `BRUTE`, `LC`, `LC2`, `JOINT-FILTER`, `TGT-AWARE`/`EXACT`, `LANDMARK-LITE`, the
`APEX-BLOOM` and `APEX-DROP` variants, and the `MEMO` baseline (mandatory condition S6).
**Deliverable:** the complete suite, all sharing one oracle and one harness.

### Week 30 — The independent soundness verification

**Focus:** the path-enumeration oracle; the exhaustive small-case enumeration; the z3 differential
test (mandatory condition **M6**). **Deliverable:** the three-way agreement report.

**Deliverable of the phase:** `05_ALGORITHM/` complete, the implementation complete, the
"never worse per query" guarantee **stated conditionally** on the break-even analysis.

---

## Phase 6 — Theoretical Proof (Weeks 31–32)

**Objective.** Close the theory; write it up; check it adversarially.

### Week 31 — The proof review

**Focus:** re-read every proof as if you were Reviewer 1. Apply the Red-Team checklist:
missing assumptions, wrong models, incomplete proofs, counterexamples, unjustified complexity
claims. **Deliverable:** the revision log.

### Week 32 — The complexity finalisation and the second adversarial review

**Focus:** the master complexity table; the amortised bound; the restated lower bound; the
"proved / measured / open" table (the paper's Table 6). **Deliverable:** the final
`COMPLEXITY_ANALYSIS.md` and `THEOREM_CANDIDATES.md`.

---

## Phase 7 — Prototype Development and the Dataset (Weeks 33–36)

**Objective.** Build the dataset; harden the implementation; reach the experiment-ready state.

### Week 33 — The dataset pipeline

**Focus:** the synthetic generators (6 families); the trace extraction (the conservative
over-approximating inference rule); the manifest and the checksums. **Deliverable:**
`06_EXPERIMENTS/data/MANIFEST.json` + the generators.

### Week 34 — The self-generated traces

**Focus:** instrument an open-source agent; run the task set; extract the provenance graphs;
measure \(k_{\text{eff}}\) and the label diversity; build the benign and adversarial episode sets.
**Deliverable:** the trace corpus + the label-diversity report.

### Week 35 — The experiment harness

**Focus:** the runner; the seeds; the warm-up; the timing methodology; the memory measurement; the
raw-output schema; the analysis script. **Deliverable:** `run_benchmarks.py --smoke` passing.

### Week 36 — **GATE G5** — the experiment-readiness decision

| Field | Detail |
|---|---|
| **Gate G5 checklist** | ☐ The smoke run completes. ☐ The fuzz harness reports 0 violations on the full smoke sweep. ☐ The dataset satisfies the acceptance criteria in `DATASET_PLAN.md` §7 (or the restriction is recorded). ☐ The implementation passes the "never worse per query" check on the smoke instances. ☐ The three oracles (brute-force, path enumeration, z3) agree on 100 % of the smoke triples. ☐ The raw-output schema and the analysis script are frozen. |
| **FAIL plan** | Any soundness violation: **stop**, fix, and re-run everything from the start — and report the defect in the paper. A dataset failure: fall back to `SYN-AGENT` + the synthetic families, and re-frame the evaluation as a controlled study with the limitation stated. |
| **Hours** | 50 |

---

## Phase 8 — Experimental Evaluation (Weeks 37–42)

**Objective.** Run the full campaign; analyse; produce the figures.

### Week 37 — The synthetic sweep (E1–E8)

**Focus:** the full parameter sweep; the CAR comparison; the scalability; the amortisation check.
**Deliverable:** the raw results + `summary.csv`.

### Week 38 — The realistic-trace evaluation (E9, E10, E13)

**Focus:** the sink-analysis reduction; the wall-clock; the LLM-call count; the missed-flow count;
the confusion matrix; the benign/adversarial split; the label diversity.
**Deliverable:** the trace results.

### Week 39 — The ablations and the design-constraint experiments (E11, E12)

**Focus:** A1–A7; the `APEX-BLOOM` / `APEX-DROP` unsoundness measurements (which turn the
theoretical warnings into measured results); the `MEMO` baseline.
**Deliverable:** the ablation results.

### Week 40 — The statistics and the figures

**Focus:** the bootstrap CIs; the Wilcoxon tests; the Holm–Bonferroni correction; the effect
sizes; the 10 figures; the 10 tables. **Deliverable:** the final results section.

### Week 41 — The reproducibility package

**Focus:** the pinned environment; the checksums; the `reproduce.ps1`; the artefact archive; the
Zenodo DOI. **Deliverable:** the artefact (this also serves the conference submission).

### Week 42 — The conference workshop paper

**Focus:** a condensed version for a CCS / NDSS / IEEE-CCIS workshop; the early feedback.
**Deliverable:** the workshop submission (and, ideally, the acceptance).

---

## Phase 9 — Academic Writing (Weeks 43–46)

### Week 43 — The manuscript, part 1

**Focus:** §1 Introduction, §2 Related Work, §3 Problem Formulation. **Deliverable:** 3 700 words
in the journal's format.

### Week 44 — **GATE G6** — the novelty re-check and the manuscript

| Field | Detail |
|---|---|
| **Gate G6 checklist** | ☐ The **Round-3 novelty re-search** is re-executed with the final mechanism (6+ targeted queries). ☐ No concurrent work has been found that solves the same problem the same way. ☐ The novelty statement is finalised **after** the re-search. ☐ §3–§5 are drafted. ☐ The trade-off claim matches what is proved (M2). ☐ The lower bound matches the restatement (M3). |
| **FAIL plan** | If concurrent work is found: reframe as an *engineering + experimental* contribution, or narrow the claim to the security instantiation. If the trade-off claim cannot be defended: Pivot 2 — the systems paper. |
| **Hours** | 50 |

### Week 45 — The manuscript, part 2

**Focus:** §4 Construction, §5 Theory, §6 Evaluation, §7 Discussion, §8 Conclusion; the appendices;
the abstract (**written last**). **Deliverable:** the complete draft.

### Week 46 — The internal review and the submission

**Focus:** the adversarial self-review against the Red-Team's mandatory conditions **M1–M11**;
the cover letter; the artefact DOI; the journal checklist (`JOURNAL_VERIFICATION.md`); the
submission. **Deliverable:** the submitted manuscript + the complete artefact.

---

## Phase 10 — Submission, Response, and Portfolio (Weeks 47–52)

### Week 47–48 — The submission and the preprint

**Focus:** the submission; the preprint on arXiv (after the journal's policy allows, or
simultaneously if permitted); the DOI; the announcement. **Deliverable:** the submitted manuscript;
the arXiv preprint.

### Week 49–50 — The response to the reviewers

**Focus:** the revision; the point-by-point response; the additional experiments the reviewers
request. **Deliverable:** the revised manuscript.

### Week 51 — The portfolio

**Focus:** the repository README; the demo video/script; the research talk (20 minutes); the CV
entry; the Vietnamese executive summary. **Deliverable:** `10_RESEARCH_PORTFOLIO/` complete.

### Week 52 — The retrospective and the next programme

**Focus:** what worked, what did not, the lessons; the follow-up programme (the lattice
generalisation, the multi-agent extension, the cross-session certificate); the Viettel Digital
Talent application. **Deliverable:** the retrospective; the follow-up plan; the public release.

---

## The calendar overlay

| Period (typical Vietnamese academic year) | Weeks | Intensity | Notes |
|---|---|---|---|
| Weeks 1–4 | Sept | 40–45 h | The semester has just started; the exam weeks are protected |
| Weeks 5–8 | Oct | 46–50 h | Mid-semester |
| Weeks 9–12 | Oct–Nov | 48–50 h | The literature review is the heaviest reading phase |
| Weeks 13–16 | Nov–Dec | 48–50 h | **Final exams** — reduce to 35 h in the exam weeks |
| Weeks 17–20 | Dec–Jan | 48–52 h | **Winter break** — the winter break is the most productive period |
| Weeks 21–24 | Jan–Feb | 48–52 h | **GATE G4 falls here** — protect this period |
| Weeks 25–30 | Feb–Mar | 48–50 h | The spring semester begins; the algorithm work is the most demanding |
| Weeks 31–36 | Mar–Apr | 48–50 h | **GATE G5 falls here** |
| Weeks 37–42 | Apr–May | 48–52 h | **GATE G6's preparation**; the experiments must be finished before the final exams |
| Weeks 43–46 | May–Jun | 50–55 h | **Final exams** — the writing must be finished in the pre-exam window |
| Weeks 47–52 | Jun–Aug | 30–45 h | **Summer**: the revision, the portfolio, the applications |

**Total estimated effort:** ≈ 2 380 hours over 52 weeks (an average of ≈ 46 h/week).

**Buffer rule:** if a week's plan is not finished, **cut the reading, never the artefact.** The
artefacts are the deliverable; the reading supports them.

---

## The risk register with the pre-registered responses

| # | Risk | Probability | Impact | Pre-registered response | Trigger point |
|---|---|---|---|---|---|
| R1 | The dataset with \(k_{\text{eff}}\ge4\) does not exist | Medium | High | Restrict to the multi-label regime; pivot to `SYN-AGENT` + self-generated traces; state the restriction in the abstract | G3 (wk 16), G4 (wk 24) |
| R2 | The landmark index turns out to be **sound** (contradicting our reading) | Low | **Fatal** | Re-read its full text in week 10; if it is sound, the gap closes → pivot to Candidate C-12 or F | Week 10 (before G3) |
| R3 | A concurrent 2026/2027 paper solves it | Low–Medium | **Fatal** | The Round-3 re-search at weeks 16 and 44; pivot to the engineering/experimental framing | G3, G6 |
| R4 | The CAR gain over `LC` is not significant | Medium | High | Fallback F5 (a sound systems paper); report the null result honestly | G4 (wk 24) |
| R5 | The class-merging optimisation is unsound | Medium | High | Make the merge criterion **provably** containment-preserving; or disable merging | Week 19 (before G4) |
| R6 | The trade-off theorem cannot be proved | Medium | Medium | Pivot 2: the systems paper, with the characterisation as an open problem | Week 21 (before G4) |
| R7 | The 60 h/week is not sustainable | **High** | Medium | The phase structure means each phase is a complete unit; a dropped phase is dropped, not compressed | Continuous |
| R8 | The English writing is not good enough | Medium | Medium | The English practice block (2 h/week) from week 1; the abstract and one related-work paragraph rewritten every 2 weeks; early conference feedback | Continuous |
| R9 | Scope creep into the policy-evolution area (the Candidate E trap) | Medium | High | The scope limits are frozen in `FINAL_TOPIC.md` §6; the epoch mechanism is the *only* policy-response feature | Continuous |
| R10 | The reviewer demands a complete (not partial) index | Low | High | The conditional lower bound (the CSUR challenge) and the space argument; the Pareto positioning | G6 |
| R11 | The journal rejects for "not enough AI" | Medium | Low–Medium | The applied instantiation (the monitor, the traces, the sink-analysis reduction) is the AI-content; the security venue is chosen accordingly | G6 |

---

## The one-page year at a glance

```
wk  1  2  3  4 | 5  6  7  8 | 9 10 11 12 13 14 15 16 |17 18 19 20 21 22 23 24
   setup     | FOUNDATION    |      LITERATURE REVIEW       |  MATHEMATICAL MODEL
   [G1]      |    [G2]      |            [G3]              |        [G4]
                                              |
25 26 27 28 29 30 |31 32|33 34 35 36|37 38 39 40 41 42|43 44 45 46|47 ... 52
   ALGORITHM     |PROOF |  PROTOTYPE + DATA  |   EXPERIMENTS   |  WRITING  |SUBMISSION
                          [G5]              |                [G6]      + PORTFOLIO
```

**Every gate has a fallback that is a *different but valid paper*.** The project never ends with
nothing.
