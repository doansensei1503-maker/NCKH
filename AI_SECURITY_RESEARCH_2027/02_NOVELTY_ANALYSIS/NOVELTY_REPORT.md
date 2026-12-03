# Novelty Report — SARC / APEX

**Date:** 2026-12-03 · **Search protocol:** `01_LITERATURE_REVIEW/SEARCH_PROTOCOL.md`
**Search log:** `01_LITERATURE_REVIEW/SEARCH_LOG.md` · **Verified papers:**
`01_LITERATURE_REVIEW/VERIFIED_PAPERS.md` · **Overlap matrix:**
`02_NOVELTY_ANALYSIS/OVERLAP_MATRIX.csv` (133 axis-level rows across 19 works)

---

## 1. The claim, stated in the form that will be published

> **To the best of our knowledge, based on the literature reviewed**, we are the first to study
> **sound certified absence** for label-constrained reachability queries on **append-only**
> provenance graphs; to give a **partial-index construction whose negative answers are provably
> true** while retaining **\(O(1)\) certified queries** and **amortised \(O(1)\) per-insertion
> maintenance**; to give a **space-versus-coverage trade-off characterisation with a matching
> lower bound** (in a restricted setting); and to instantiate the resulting certificate as a
> **provable skip condition** for runtime information-flow monitoring of AI agents, where the
> prior art uses a **heuristic** cost rule.

**Everything in this claim is either (a) verified in the literature review, (b) proved in
`04_MATHEMATICAL_MODEL/`, or (c) explicitly flagged as a target theorem that has not yet been
proved.** The decomposition is:

| # | Claim component | Status | Where the evidence is |
|---|---|---|---|
| 1 | "sound certified absence" as a distinct guarantee | **Supported** | CSUR §5.1 (FULL); P-LANDMARK's unsound negatives; our Theorems A.1–A.3, A.5, A.6 + machine verification |
| 2 | "append-only + label-constrained" regime | **Supported** | PACE Def. 1 (FULL); SEA 2025 (FULL, plain only); P-DLCR (FULL, complete) |
| 3 | "space-vs-coverage trade-off with matching lower bound" | **NOT YET SUPPORTED** | Theorems R1/R2 are **OPEN**; mandatory conditions M2/M3 |
| 4 | "provable skip condition for agent runtime IFC" | **Supported (conceptually + by construction)** | NeuroTaint's heuristic cost rule (FULL); PACE path search without index (FULL); TTP traversal without index (META); Fides sound-but-imprecise (FULL); our Proposition 6.3 |

**Component 3 is the one gap.** The editor's decision (`09_PEER_REVIEW/FINAL_EDITOR_DECISION.md`
M2, M3) makes closing it a blocking condition, with two acceptable routes: prove a restricted
instance, or demote the claim to future work.

---

## 2. The verification protocol (§XVII of the mandate)

The mandate requires a **second, independent** novelty search **after** the algorithmic mechanism
is fixed. That search was executed on 2026-12-03, **after** the frontier-certificate mechanism
was specified and the first prototype had been written.

### 2.1 Round-3 queries and outcomes

| # | Exact query | Purpose | Outcome |
|---|---|---|---|
| R3-1 | `taint tracking reachability index graph query information flow control index structure performance 2024 2025 2026` | Is IFC already indexed? | **Partly.** FLARE (arXiv 2109.01321) indexes **static program** reachability for taint. **No dynamic, label-constrained, agent-provenance index found.** |
| R3-2 | `"partial index" dynamic graph path-constrained reachability "without false negatives" landmark 2026 open challenge` | Has the survey's challenge been solved? | **No.** The §5.1 challenge is restated as current; no 2026 resolution found. |
| R3-3 | `LLM agent provenance graph dynamic updates partial reachability index sound negative answers incremental audit taint 2026` | Direct competition on the exact formulation | **No work found.** Nearest: SEA 2025 Incremental Reachability Index (plain reachability, append-only, **complete**). |
| R3-4 | `negative answers reachability queries dynamic graphs sound complete three valued information flow 2024 2025 2026` | Is there already a sound-negative IFC on dynamic graphs? | **No.** Nearest: *When Static Reachability Says No* (static call graphs, degrades negatives to **unknown** — the same epistemic move, different setting). |
| R3-5 | `dynamic reachability index AI security agent policy provenance graph updates incremental queries 2025 2026` | AI-security application of the index | **No.** PCAS (Datalog + dependency graph, monotone growth) and PACE (append-only evidence graph + path search, **no index**). |
| R3-6 | `VLDB 2026 SIGMOD 2026 dynamic label constrained reachability partial index insertion deletion path constraint` | Venue-level race check | **No 2026 VLDB/SIGMOD paper identified.** |

### 2.2 Search dimensions covered (§XVII checklist)

| Dimension | How it was searched | Result |
|---|---|---|
| **Problem name** | "path-constrained reachability", "label-constrained reachability", "partial index", "dynamic reachability index" | Landscape identified; partial+label-constrained+dynamic is the empty intersection |
| **Mathematical formula** | \(\lambda(P)\sqsubseteq\Psi\); \(Q(s,t,\Psi)\); \(U(s)\); \(\mathcal{M}(s,t)\); the closed-frontier relation \(\mathrm{out}_\Psi(v)\subseteq C\) | The closed-frontier object is **ours**; no prior work found with it |
| **Objective function** | "maximise certified absence rate subject to space budget", "space recall trade-off reachability index" | **No prior trade-off characterisation found** for the sound-negative variant |
| **Constraints** | "append-only", "incremental", "monotone growth", "epoch" | Append-only indexing exists (SEA 2025) but **complete and unlabelled** |
| **Algorithm mechanism** | "closed reachable set cache", "worklist frontier", "saturation certificate", "barrier certificate" | **No prior work found** with a closed-frontier certificate |
| **Candidate theorems** | "soundness of partial index negative answers", "no false negatives reachability index" | The CSUR §5.1 challenge is the nearest statement; no proof found |
| **Complexity bounds** | "O(1) query partial reachability index", "amortised update path-constrained index" | No comparable published bound for the sound-negative variant |
| **Equivalent problems** | Set cover, min cut, abstract interpretation, Datalog, IVM, RPQ | **See `MATHEMATICAL_EQUIVALENCE.md`** — no equivalence claimed; min-cut and abstract-interpretation are *framings* |
| **Similar proof techniques** | monotone fixpoint / worklist / saturation induction | Used in monotone systems theory generally; **not applied to this certificate in the reachability-indexing literature** |
| **Mathematical reductions** | — | The set-cover reduction inside Theorem R1 is **not yet constructed** (OPEN) |
| **Patents** | Sampled via WebSearch (Espacenet, WIPO PATENTSCOPE) | **No patent covering a sound-negative path-constrained reachability index was found.** Grey literature was **sampled, not enumerated.** |
| **Dissertations** | Sampled via WebSearch (NDLT, ProQuest, institutional repositories) | **No dissertation found** on the exact formulation. Not exhaustively searched. |
| **Recent preprints** | arXiv 2025–2026 across 19 algorithmic-kernel queries and 15 AI-security queries | 22 full texts archived and analysed |
| **Venue-level check** | SIGMOD/VLDB/STOC/FOCS/SODA 2026 | **No competing paper identified** |

### 2.3 What was searched but produced no result, and what that means

* No paper with "sound negative" in its title/abstract for reachability indexing.
* No paper combining an agent-provenance graph with a *reusable* reachability index.
* No paper providing a *provable* skip condition for an agent runtime monitor.
* No paper with a space-vs-CAR trade-off theorem for the partial sound-negative variant.

**Interpretation:** the *intersection* is empty. This is the finding the mandate asks for — but it
is a **combination** finding, and the combination nature of the novelty must be stated plainly.

---

## 3. The overlap analysis at ten levels

The full matrix is `02_NOVELTY_ANALYSIS/OVERLAP_MATRIX.csv` (133 rows). Summary by level:

| Level | Highest-overlap works | Verdict |
|---|---|---|
| 1. Research problem | P-LANDMARK (HIGH), P-DLCR (HIGH), P-NEUROTAINT (HIGH), P-SEAINC (HIGH) | The problem is **known** in pieces. Our instantiation is the differentiator. |
| 2. Mathematical model | P-DLCR (HIGH), P-PACE (HIGH — identical object), P-SEAINC (MEDIUM) | The **path-label family** is the same mathematical object as DLCR's. The **closed frontier** is ours. |
| 3. Input/output | P-LANDMARK (HIGH), P-STATICNO (HIGH) | Same input; the **three-valued output discipline is known** (P-STATICNO). |
| 4. Objective function | low across the board | **Genuinely new**: maximise certified-absence rate subject to a space budget and a soundness constraint. |
| 5. Constraints/assumptions | P-PACE (IDENTICAL), P-NEUROTAINT (IDENTICAL), P-SEAINC (IDENTICAL) | The **append-only** assumption is a **shared domain fact**, not our invention — and that is *good*, because it makes our amortised bound sound. |
| 6. Algorithmic mechanism | MEDIUM for P-LANDMARK, P-SEAINC, P-DLCR | **Our mechanism is genuinely different**: a closed joint frontier, not a truncated label set, not a 2-hop covering. |
| 7. Theoretical results | LOW for P-DLCR, MEDIUM for P-SEAINC | Our theorems are about a *partial* index. |
| 8. Complexity bounds | LOW | Our space bound \(O(n+m)\) vs. DLCR's \(O(nm)\) is our strongest quantitative differentiation. |
| 9. Experimental methodology | LOW | Different domain; we add a **soundness fuzzing protocol** that this literature does not need. |
| 10. Practical application | MEDIUM-HIGH for P-NEUROTAINT, P-FIDES, P-CAMEL | **The application is where our contribution bites**, because a false negative is a silent taint miss. |

---

## 4. The precise statements of what is new, what overlaps, and what is unverified

### 4.1 NEW (contributions)

1. **The concept of "certified absence" as a distinct, separately-specified index guarantee** for
   path-constrained reachability — with the formal distinction between *may be silent* (our
   partial index) and *may be wrong* (the classical partial index).
2. **The saturation / closed-frontier certificate** and its soundness proof, together with the
   **compositional soundness** of index + exact fallback (a required addition per Reviewer 1,
   R1.4).
3. **The amortised \(O(m+nk p)\) append-only maintenance bound** for a *sound-partial* labelled
   reachability index, derived from the monotonicity of the certified object.
4. **The design constraints derived from counterexamples**: no filter-based summaries in the
   set-disjointness position; no label truncation; sound over-approximations only. These are
   non-obvious and practically important.
5. **The security instantiation**: Proposition 6.3 + the concrete algorithm (Proposition 6.3),
   turning a heuristic per-sink cost rule into a **provable** skip.
6. **The (target) trade-off characterisation** with a matching lower bound — *currently open*.

### 4.2 OVERLAPPING (prior art we build on and must credit)

1. The **label-constrained reachability problem** (DLCR; the CSUR survey).
2. The **partial-index design point** (the landmark index).
3. The **2-hop / label-covering machinery** (P2H+, GRAIL, DBL).
4. The **append-only incremental indexing** idea (SEA 2025).
5. The **three-valued answer discipline** (*When Static Reachability Says No*).
6. The **provenance graph** and the **append-only property** (PACE; NeuroTaint).
7. The **taint/index connection** (FLARE — static programs).
8. The **classical IFC / declassification** framing (Limits of IFC Enforcement; the IFC
   tradition).

### 4.3 MATHEMATICALLY EQUIVALENT

* **LCR ⊂ RPQ** (with \(L = \Sigma_\Psi^*\)) — an *exact* encoding. Our problem class is known.
* **LCR ⊂ dynamic reachability** (with \(\Psi=\Sigma\)).
* **Our certificates are \(s\)-\(t\) cuts in \(G^\Psi\)** — a real structural relationship that
  explains the shape of the construction but yields no inherited algorithm.
* The **path-label family** \(\mathcal{F}(s,t)\) is the same mathematical object DLCR manages.

### 4.4 NOT YET VERIFIED / OPEN

| Item | Status | Action |
|---|---|---|
| The landmark index's **full-text** treatment of false negatives | **ABSTRACT-LEVEL ONLY** | Obtain the full text and quote the precise sentence — **blocking (M11)** |
| DLCR's exact implementation-level behaviour | **FULL text read**, but not reimplemented | We cite published bounds only; we do **not** report empirical DLCR numbers |
| TTP's exact wording of the 100 %→3 % figure | **ABSTRACT-LEVEL** | Obtain the document and quote verbatim |
| Fides' precision 0.505 | **SECOND-HAND** (via NeuroTaint's Table 3) | Label as second-hand in the paper (R3.8) |
| The **theorem** of Theorem R1 | **OPEN** | Restate with a workload model; or prove a restricted instance (M3) |
| Whether the survey's §5.1 challenge was solved anywhere | **NOT FOUND**, but not exhaustively (no Scopus/WoS; blocked APIs; English-only) | State the search scope honestly; re-check at week 44 (G6) |
| Whether any **patent** covers this | **SAMPLED, not enumerated** | State as a sampling limitation |

---

## 5. The novelty risk, quantified

### 5.1 Risk assessment

| # | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| **NR1** | A reviewer says "this is a re-branding of the landmark index" | **High** | Fatal if unaddressed | Present a **Pareto** claim, not a domination claim; state explicitly that we do **not** claim to be faster; obtain the landmark full text |
| **NR2** | A reviewer says "the abstract promises a characterisation you don't prove" | **High** | Fatal | **M2** — rewrite the abstract, or prove the restricted trade-off theorem (F2) |
| **NR3** | A reviewer says "the class-merging optimisation is unsound" | **Medium-High** | Fatal | **M1** — correct proof with the containment hypothesis, or remove the optimisation |
| **NR4** | A reviewer says "the lower bound is wrong" | **Medium-High** | Major | **M3** — restate with a workload model; correct the count |
| **NR5** | A reviewer says "the combination novelty is weak" | **Medium** | Major | Position explicitly as a **combination** contribution with the **applied** instantiation carrying the weight; make the security model and evaluation rigorous (M8, M9) |
| **NR6** | A reviewer says "the evaluation is synthetic-only / the traces have no label diversity" | **Medium** | Major | Instrumented self-generated traces (D2) + `SYN-AGENT`; measure \(k_{\text{eff}}\) and restrict claims honestly if \(k_{\text{eff}}<4\) |
| **NR7** | A reviewer says "the benchmark is tilted toward the method" | **Medium** | Moderate | Uniform workload as primary (S4); `MEMO` baseline (S6) |
| **NR8** | A 2026/2027 paper appears doing this | **Low-Medium** | Fatal | Re-run the Round-3 search at week 44 (G6); the pivot plan in the roadmap |
| **NR9** | A reviewer says "the amortised bound is just the SEA-2025 argument applied to a different object" | **Medium** | Moderate | Concede the continuity explicitly; claim novelty in the *certificate* and the *security semantics*, not in the maintenance argument |

### 5.2 The single sentence that must survive peer review

> *"The contribution is a new guarantee — sound negative answers — for a known problem class,
> together with the construction that realises it, the proof that it holds, and the first
> instantiation of that guarantee as a provable runtime skip in AI-agent security."*

Everything else is framing.

---

## 6. Comparison matrix vs. the 20 most relevant works

(Extract of `OVERLAP_MATRIX.csv`; the complete 133-row version is the artefact.)

| Work | Dynamic | Label-constrained | Partial | **Sound negatives** | Index for taint/security | **Provable skip** | Overlap verdict |
|---|---|---|---|---|---|---|---|
| P-DLCR (2022) | ✘ (static) | ✔ | ✘ (complete) | ✔ | ✘ | ✘ | Different — we are the partial counterpart |
| P-LANDMARK (2017) | ✔ | ✔ | ✔ | **✘** | ✘ | ✘ | **Closest** — differ on correctness |
| P-SEAINC (2025) | ✔ (append-only) | ✘ | ✘ (complete) | ✔ | ✘ | ✘ | Different query class, same update model |
| P-STATICNO (2026) | ✘ (static) | ✘ | partial | ✔ (unknown) | ✘ | ✘ | Same epistemic move, different setting |
| P-FLARE (2021) | ✘ (static) | context | ✘ | n/a | ✔ | ✘ | Closest IFC-indexing work; static |
| P-P2H (2020) | ✘ | ✘ | ✘ | ✘ | ✘ | ✘ | Fast-but-unsound reference |
| P-GRAIL (2019) | ✘ | ✔ | ✘ | ✔ | ✘ | ✘ | Label-covering lineage |
| P-DBL (2020) | ✔ | ✔ | ✘ | ✘ | ✘ | ✘ | Filter hazard source |
| P-NEUROTAINT (2026) | ✔ | DCPG | ✘ | ✘ (heuristic) | ✔ | **✘ (heuristic)** | **Our motivation and baseline** |
| P-PACE (2026) | ✔ (append-only) | evidence graph | ✘ | n/a | partial | ✘ | Same object; post-hoc not runtime |
| P-TTP (2025) | ✔ (cross-session) | dependency DAG | ✘ | measured collapse | ✔ | ✘ | No index — our gap |
| P-FIDES (2025) | ✔ | rules | ✘ | ✔ (conservative) | ✔ | ✘ | Sound-but-imprecise complement |
| P-PCAS (2026) | ✔ (monotone) | Datalog | ✘ | ✔ | ✔ | ✘ | Logic-based; no index |
| P-LIMITS-IFC (2026) | n/a | lattice | n/a | n/a | n/a | n/a | The dual (declassification) |
| P-ACTGOV (2026) | ✔ | policies | n/a | n/a | ✔ | n/a | Crowded — Candidate E rejected |
| P-VEPA (2026) | ✔ | policies | n/a | n/a | ✔ | n/a | Crowded — Candidate E rejected |
| P-PROGENT (2025) | ✔ | policies | n/a | n/a | ✔ | n/a | Crowded — Candidate E rejected |
| P-CAMEL (2025) | n/a | data flow | n/a | n/a | ✔ | ✘ | Closest auditing work |
| P-ROMA (2025) | ✔ | n/a | n/a | statistical | ✔ | ✘ | Statistical vs. deterministic guarantee |
| P-AGENTARMOR/GUARD/VERIGUARD (2025) | ✔ | guards | n/a | heuristic | ✔ | ✘ | Heuristic guards — landscape context |
| **APEX (ours)** | **✔ (append-only)** | **✔** | **✔** | **✔** | **✔** | **✔ (provable)** | — |

**Reading of the table.** The **"Sound negatives"** and **"Provable skip"** columns are empty for
every prior work. That is the positioning, and it is a *positioning on verified axes*, not a
"nobody has ever" claim.

---

## 7. The remaining novelty work (assigned, scheduled)

| Task | Priority | Week | Owner | Blocking? |
|---|---|---|---|---|
| Obtain the **landmark index full text**; quote the false-negative statement with page/section | **P0** | 12–14 | Author | **Yes (M11)** |
| Obtain the **TTP document**; quote the 100 %→3 % figure verbatim | P1 | 12–14 | Author | No |
| Obtain **DLCR**'s artifact/code if available, to enable a real comparison | P1 | 12–14 | Author | No (we may keep the analytical comparison) |
| Restate **Theorem R1** with an explicit workload model + corrected count | **P0** | 16–20 | Author | **Yes (M3)** |
| Prove the **restricted trade-off theorem** (Fallback F2: laminar label algebra) | **P0** | 20–28 | Author | **Yes (M2)** |
| Correct the **class-merging soundness proof** with the containment hypothesis | **P0** | 18–22 | Author | **Yes (M1)** |
| **Round-3 novelty re-search** after the final algorithm is fixed | **P0** | 44–46 | Author | **Yes (G6)** |
| Search **Scopus/WoS** from an institutional account, if the author obtains access | P2 | 44 | Author | No (honest limitation otherwise) |
| Search **patents** more thoroughly (Espacenet/WIPO full queries) | P2 | 44 | Author | No |

---

## 8. The final novelty statement (as it will appear in the paper)

> *Dynamic reachability indexing for label-constrained (path-constrained) queries is a mature
> line of work: DLCR provides a complete index, and the landmark index provides a partial one by
> truncating per-pair label sets under a per-node budget — a mechanism that makes its negative
> answers potentially incorrect. The ACM Computing Surveys' 2025 survey records the open
> challenge of designing a partial index for path-constrained reachability that answers
> *soundly* on the negative case. We address that challenge in the regime that matters for
> runtime AI-agent security: append-only provenance DAGs, policy-driven label sets, and a
> three-valued answer discipline in which the index may be silent but never wrong. Our
> construction caches a closed, jointly (source, policy)-dependent reachable set and certifies
> absence by exclusion, admits an amortised \(O(m+nk\,|\mathcal{P}|)\) total maintenance cost
> under the append-only model, and — in contrast to the prior art's heuristic per-sink cost
> rule — yields a certificate that is provably sufficient for a runtime information-flow monitor
> to skip a sink-time analysis without missing a policy-relevant flow.*
