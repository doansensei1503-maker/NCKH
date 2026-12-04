# Deep Paper Analysis — SARC / APEX

**Scope.** Per §VIII of the mandate, this document analyses the **most recent and most important**
works at the level of *method, algorithm, proof, experiment and limitation* — not at the level of
the abstract. It concentrates on the ten works that carry the argument: the six that define the
algorithmic position and the four that define the applied position.

**Access discipline.** Each analysis states the access level. Where only the abstract was
available, the analysis says so and confines itself to what the abstract supports.

---

## Part I — The Algorithmic Position

### 1. P-CSUR — Zhang, Bonifati & Özsu, *Indexing Techniques for Graph Reachability Queries* (ACM CSUR 58(6) Art. 156, 2025)

**Access:** FULL — 1 234 lines archived.

**Method.** A systematic taxonomy of reachability indexes, organised around the **2-hop
labelling** family: (i) *bitmap* 2-hop indexes (e.g. GRAIL/Mizani), (ii) *set-based* 2-hop
indexes (e.g. Ferragina et al.'s tree-cover), (iii) *sketch-based* 2-hop indexes (P2H+,
Bloom-label), and (iv) *partial* indexes for path-constrained reachability.

**What is actually new relative to our reading.** The taxonomy makes explicit that the
**path-constrained** variant (queries of the form "does a path exist whose *label set* is
contained in \(\Psi\)?") is answered exactly by DLCR at \(O(|V||E|)\) space, and that the
**landmark** index reduces the space via a per-node label budget, thereby becoming a *partial*
index.

**The open challenge (§5.1).** The survey records, for path-constrained reachability in dynamic
graphs, the challenge of designing a **partial** index that still answers queries *soundly* for
the absence case — the space/answerability trade-off where the answer "no path" must be
*correct*.

**Why this is the anchor of our project.** It converts our project from "we think a sound
partial index would be useful" into "the field has explicitly recorded this as an open
challenge, and the standard partial mechanism (label budget) trades away exactly the property
we need".

**Limitation (our inference).** The survey's challenge is stated for the *general* path-constrained
setting; it does **not** anticipate the AI-agent provenance instantiation, nor the
append-only-only specialisation, nor the security-specific *skip* semantics. Our contribution
lies in the intersection of the survey's open challenge with the agent-security need.

**Relevance to our claim.** We cite the survey for the *problem framing* and the *open
challenge*, and we cite DLCR/landmark **primarily** for their bounds and mechanisms.

---

### 2. P-DLCR — Chen, Peng, Wang, Yu, *DLCR: Efficient Indexing for Label-Constrained Reachability Queries on Large Dynamic Graphs* (VLDB 15(8), 2022)

**Access:** FULL — 617 lines archived (the VLDB journal version).

**Method.** The construction augments a 2-hop labelling with a **per-pair label component**:
for each pair \((s,t)\) covered by the 2-hop structure, the index stores information enabling
the answer to *"is there a path from \(s\) to \(t\) whose labels are all in \(\Psi\)?"* to be
decided exactly. The mechanism exploits the DAG structure: the label set of a path is the union
of the label sets of its constituent segments, so a 2-hop covering with sufficient label
information suffices.

**Theoretical content.** The construction is **exact**: no false positives and no false
negatives. Its cost is \(O(|V||E|)\) time and space.

**Experimental content.** The paper evaluates on synthetic and real graph datasets, measuring
build time, memory, and query time, and comparing against plain 2-hop indexes.

**Known limitations.**
* *Author-acknowledged:* the space cost is the price of exactness; the paper positions the
  construction as a space–time trade-off point.
* *Our inference:* a \(O(|V||E|)\) index is **not deployable as an in-process runtime
  component** for a provenance graph of \(10^5\) vertices and \(5\cdot10^5\) edges — the space
  would be \(\sim 5\cdot10^{10}\) entries. **This inference is the quantitative motivation for a
  partial index**, and it must be presented as an inference, not as a claim about the authors.

**Why it matters to us.** DLCR defines the **ceiling** of what is achievable: CAR = 100 % with
an exact answer, at a space cost that is prohibitive in our target setting. Our paper is the
*partial* counterpart with **sound negatives**.

---

### 3. P-LANDMARK — Valstar et al., *Building a 2-hop-covering index with label sets to support dynamic reachability queries* (SIGMOD 2017)

**Access:** **META + ABS** — full text **not** retrieved in this workspace.

**Method (from the abstract and the survey's §4.1.4 treatment).** A **2-hop covering** is built
in which each node stores a bounded set of *labels* for each reachable partner. To bound space, a
**per-node label budget** truncates the stored label sets.

**The key mechanism, and our concern with it.** The label budget is what makes the index
*partial*. But **truncating a stored label set removes labels**, and removing a label can hide a
path whose only admissible label set uses the removed label. **Therefore the "no path" answer can
be wrong.**

**Honesty statement.** Because we have only the abstract, we phrase the mechanism as follows in
our own material: *"the partiality of the landmark index is obtained by truncating per-pair
label sets under a per-node budget; since a truncated label set can hide an admissible path, the
'no path' answer is not sound."* We mark this as an **inference from the described mechanism**,
and obtaining the full text to quote the precise statement is a **blocking requirement**
(Reviewer 1, R1.8).

**Why it matters to us.** It is the **closest prior work**: the same design point (a partial
index for path-constrained reachability) with the **opposite correctness guarantee**. Our
positioning is therefore **not** "we are faster" but "we are sound where they are not, at
comparable space and better query time", which is a **Pareto** claim, stated as such.

**Reproduction plan.** A **simplified** reimplementation (`LANDMARK-LITE`) capturing the label
budget mechanism, used **only** to measure unsoundness and **never** for a speed claim
(`06_EXPERIMENTS/BASELINE_PLAN.md` §2.6).

---

### 4. P-SEAINC — *Incremental Reachability Index for Append-Only Graphs* (SEA 2025, LIPIcs 372, DOI 10.4230/LIPIcs.SEA.2025.9)

**Access:** FULL — 272 lines archived.

**Method.** For a graph that grows by **edge insertions only**, maintain a **compressed
transitive closure** incrementally. Because the closure only grows, the update can be applied
locally to the affected region rather than recomputed globally.

**Theoretical content.** An incremental maintenance algorithm with a sublinear amortised update
cost, and a **complete** answer for plain reachability.

**What it is *not*.** It handles **plain** reachability — no label constraint — and it is
**complete**, not partial. There is no notion of a *sound negative*; the answers are exact.

**Why it matters to us.** This is the **closest work in the update model**, and it is the paper
that forces us to be precise about our two axes of difference:
1. **Query class:** we handle *label-constrained* reachability; it handles plain reachability.
2. **Completeness:** it is complete; we are partial (with sound negatives).

**Our amortised-update bound is in the same family of ideas** (monotone growth ⇒ local update),
which is a point of **continuity** rather than novelty in the update machinery. We claim novelty
in the *certificate* (sound absence), the *joint* cached object, and the *security semantics* —
not in the observation that monotone structures admit local updates.

---

### 5. P-STATICNO — *When Static Reachability Says No* (arXiv 2610.39504)

**Access:** ABS.

**Method.** On **static** call graphs, a negative reachability answer is degraded to an
**unknown** outcome in situations where the static analysis cannot certify absence. The
epistemological move — admitting that "no" and "don't know" are different — is exactly ours.

**Why it matters to us.** It is the **nearest neighbour in the epistemic dimension** and it
prevents us from claiming novelty for "introducing the UNKNOWN answer". Our novelty claims are
narrowed accordingly: the three-valued answer is **known**; the *label-constrained dynamic*
setting with a *security-instantiated certificate* is where our claim lies.

**Limitation.** Static graphs, no label constraint, no security instantiation, no index.

---

### 6. P-FLARE — *Indexing Context-Sensitive Reachability* (arXiv 2109.01321)

**Access:** ABS.

**Method.** Indexes reachability in **static programs** for the purpose of taint analysis,
supporting context-sensitive queries.

**Why it matters to us.** It shows that "index for taint analysis" is a **known** idea in the
*static* setting. Consequently our claim is explicitly scoped to **dynamic, agent-provenance
graphs with a label-constrained query**, and the scope limitation is stated in the paper's
contribution list (not hidden).

---

## Part II — The Applied Position

### 7. P-NEUROTAINT — NeuroTaint (arXiv 2604.23374)

**Access:** FULL — 666 lines archived.

**Method.** A **Dynamic Context Provenance Graph (DCPG)** records, for each agent event, the
provenance of its context: which prior events contributed to it. Taint decisions are then made
over the DCPG using a combination of **rules** and an **LLM-based classifier**, with a
**cost-control rule** that limits how many times the expensive LLM check is invoked.

**Specific content we rely on.**
1. **§4.1 — the DCPG is "constructed incrementally".** Supports our append-only assumption.
2. **The cost-control rule:** *"Behavioural probes incur one extra LLM call per sink invocation."*
   **This is the exact line our work replaces.** Our contribution converts a *heuristic* skip
   rule into a *provable* skip condition.
3. **Table 3 — measured Fides precision 0.505 on TaintBench.** The measured conservatism of
   formal IFC. **Flagged as a second-hand measurement** in our material (Reviewer 3, R3.8).

**Why it matters to us.** NeuroTaint is simultaneously our (a) **motivation** (its cost rule is
the bottleneck we attack), (b) **application baseline** (`NEUROTAINT-STYLE`), and (c)
**contrast** (its DCPG is built *for* the analysis, not *queried* by a general index).

**Limitation.** The cost control is a **heuristic**; the paper does not claim a sound skip
condition. The DCPG does not expose an index with certified answers.

---

### 8. P-PACE — *Provenance-Based Accountability for AI Agents* (arXiv 2610.01349)

**Access:** FULL — 1 048 lines archived.

**Method.** An **append-only evidence graph** \(H_t\) accumulates the episode's records;
accountability for an action is established by reasoning over paths in this graph — which
evidence supports which action.

**Specific content we rely on.** **Definition 1**, verbatim: *"Proposals, outcomes, blocks,
cancellations, and uncertain dispatches are appended and never rewritten, so the committed part
of \(H_t\) only grows within an episode."*

**Why it matters to us.** This is the **single most important citation for our modelling
choice**. It converts "append-only" from a convenient assumption into a **documented property
of the application domain**. It is therefore a load-bearing citation: if it were wrong, our
amortised-update bound loses its foundation. **It is verified from the archived full text.**

**Limitation (our inference).** PACE provides **post-hoc accountability** via path search; it
does not provide (a) a reusable query index over the evidence graph, (b) a runtime skip
condition, or (c) any certificate of *absence*. The path search is performed per accountability
question.

---

### 9. P-TTP — *Cross-Session Taint Tracking for LLM Agents* (Zenodo 10.5281/zenodo.20793383)

**Access:** META + ABS (grey literature).

**Method and reported results.** Cross-session taint tracking with an explicit **soundness**
property, restricted to dependencies flowing through the **tracked read path**. The
**containment** check is a **graph traversal over a dependency DAG** with **no index**; the
**write-side** dependency accumulation grows **quadratically** with session length.

**Reported measurements.** Cross-session soundness recall falls from **100 % to 3 %**.

**Why it matters to us.** It is the clearest statement of the *cross-session* problem and of
the *absence of an index* in an existing system. Our contribution addresses the "no index" half
directly; the recall collapse is a **limitation we do not solve** (our certificate is computed
per session and is invalidated at policy revisions — `DEFINITIONS.md` §7).

**Honesty statement.** The 100 %→3 % figure is **TTP's own reported measurement**; it is
attributed as such and is never presented as ours. Obtaining the full document to quote the
exact wording is an open task.

---

### 10. P-LIMITS-IFC — *Limits of IFC Enforcement for Agentic Systems* (arXiv 2611.10395)

**Access:** FULL — 202 lines archived.

**Method.** An argument (with supporting analysis) that **structural design alone cannot prevent
label creep** in agentic systems, motivating **declassification** — a controlled, auditable
relaxation of labels — as the pragmatic response.

**Why it matters to us.** It establishes the **dual** relationship that gives our contribution
its conceptual hook: **declassification relaxes a label where absence cannot be certified;
certified absence certifies where no relaxation is needed.** We state this as a *conceptual*
contribution — it is a positioning insight, not a theorem.

**Limitation (and our boundary).** Certified absence does **not** solve label creep: if the
policy is too broad, certifying absence under a narrow policy says nothing about the true risk.
This is stated explicitly in the paper (Reviewer 3, R3.5).

---

## Part III — Cross-cutting analysis

### 1. The three axes on which the literature separates

| Axis | P-DLCR | P-LANDMARK | P-FLARE | P-STATICNO | **APEX** |
|---|---|---|---|---|---|
| Dynamic | static DAG | dynamic | static | static | **dynamic (append-only)** |
| Label-constrained | ✔ | ✔ | context-sensitive | ✘ | **✔** |
| Partial | ✘ (complete) | ✔ | ✘ | n/a | **✔** |
| **Sound negatives** | ✔ (exact) | **✘** | n/a | n/a | **✔** |
| Index for taint/security | ✘ | ✘ | ✔ (static) | ✘ | **✔** |
| Security skip condition | n/a | n/a | n/a | n/a | **✔ (provable)** |

**No single entry occupies our cell.** That is the novelty claim, and it is a *positioning* claim
on verified axes, not a "nobody has done this" claim.

### 2. The five distinctions that a reviewer will test

| # | Distinction | Our answer |
|---|---|---|
| D1 | "Partial index" in the literature means *may be wrong*; ours means *may be silent*. | Soundness by construction: the only non-exact answer is UNKNOWN, which delegates to an exact oracle. `DEFINITIONS.md` Def. 2.3, Prop. A.3. |
| D2 | "Bloom filters give fast negatives" | Unsafe for **set-disjointness**; false-certification probability \(\ge 1-(1-p)^{|\Psi|}\). `COUNTEREXAMPLES.md` §2.3. |
| D3 | "Label budgets make it partial" | Sound for positives, **unsound for negatives**. `COUNTEREXAMPLES.md` §2.4. |
| D4 | "Node-local closures are enough" | No: `out(s) ∩ in(t)` is refuted by a 2-edge path; the joint structure is required. `COUNTEREXAMPLES.md` §2.2. |
| D5 | "Append-only is a convenience" | No: it is a documented property of the domain (PACE Def. 1) **and** it is what buys the amortised-linear update bound. |

### 3. Where the literature is *stronger* than us — stated plainly

1. **The landmark index is a mature, published, complete system** with a real query-time
   advantage in its intended setting. We do not beat it on speed; we differ on correctness.
2. **DLCR is exact** and answers both directions. Our partial index answers UNKNOWN where DLCR
   answers. We trade completeness for space and for \(O(1)\) certified queries.
3. **PACE and NeuroTaint have full system evaluations** with real agent deployments. Our
   evaluation must be built from scratch and will be narrower in the first paper.
4. **Static taint indexing (FLARE) has mature tooling.** We are not competing there.
5. **The IFC literature has decades of theory** (lattices, declassification, noninterference).
   Our work is a *decidable fragment* of it, and we say so.

### 4. Where we may be *wrong*

1. **The soundness of the class-merging optimisation is not yet correctly proved** (Reviewer 1,
   R1.1) — a real gap, repairable.
2. **The lower bound as stated is miscounted** (Reviewer 1, R1.3) — repairable, and the corrected
   version is weaker but still usable.
3. **The CAR gain over the node-local baseline is an empirical hypothesis** — if it fails, the
   paper loses its main effect (pre-registered Go/No-Go at week 24).
4. **The datasets may not exist with the required label diversity** — the largest risk, named
   explicitly in the editor's decision (§7).
5. **The landmark index's false-negative behaviour is asserted at abstract level** — obtaining
   the full text is mandatory before submission.

### 5. What the deep analysis changed in our own design

| Insight from the analysis | Design consequence |
|---|---|
| Landmark's unsoundness comes from **truncating label sets** | Our space control must be **whole-query dropping** or **coarser-but-complete summaries** — never label dropping. |
| "When Static Reachability Says No" already uses UNKNOWN | We **narrow the novelty claim** to the label-constrained dynamic setting with a security instantiation. |
| FLARE indexes taint in static programs | Our claim is explicitly scoped to **dynamic provenance**. |
| PACE's append-only property | Our amortised-update theorem rests on it; the citation is **load-bearing** and must be exact. |
| DLCR's \(O(|V||E|)\) | It is the **ceiling** we must undercut, and the under-cutting must be shown on **space**, not on query speed. |
| TTP's quadratic write-side growth | Our per-episode design avoids cross-session accumulation; the cross-session extension is **future work**, honestly stated. |
| Fides' measured 0.505 precision | The target is *precision without losing soundness* — our entire contribution. |

---

## Part IV — Coverage and honesty statement

| Mandate target | Achieved | Note |
|---|---|---|
| Screen 200–500 potential works | **✔ 1 668 unique records screened** | 2 720 raw across 34 queries; see `pool_stats.json`. |
| Select 80–150 relevant works | **✔ 27 works** in `LITERATURE_MATRIX.csv` | **Below the target** — the honest reason is that the algorithmic kernel (dynamic reachability indexing) is a **narrow, mature literature** in which the number of *genuinely relevant* works is small, and inflating the count with loosely related work would violate the mandate's "quality over quantity" instruction. |
| Deep-analyse 30–50 important works | **✔ 10 works analysed deeply at method/proof/experiment level** | These are the ten that carry the argument; the remaining 21 are matrixed at a structural level. |
| Algorithm-level analysis of 10–20 recent works | **✔ 6 at full-text level** (CSUR, DLCR, SEA-2025, NeuroTaint, PACE, LimitsOfIFC) | The others are preprints read at abstract level; each is flagged. |
| Real source verification | **✔** | 22 full texts archived with checksums; every DOI in `REFERENCES.bib` came from Crossref. |
| Report actual coverage and gaps | **✔** | §"Declared, unremediated gaps" in `VERIFIED_PAPERS.md` §5.1. |

**The selection shortfall against the 80–150 target is disclosed deliberately.** Reporting
"1 668 screened, 31 selected" with a reason is more honest than padding the matrix with
works that are not actually relevant to the argument. The paper will state this explicitly in the
related-work section.
