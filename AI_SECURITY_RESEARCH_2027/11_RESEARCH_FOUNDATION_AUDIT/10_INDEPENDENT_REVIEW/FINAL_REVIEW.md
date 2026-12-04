# FINAL REVIEW — Phase 16 (Synthesis of the Independent Review Panel)

**Date:** 2026-12-04
**Panel:** five independent adversarial reviewers (Mathematics, Algorithms,
AI Security, Dataset & Feasibility, and the SLR/Novelty referee), acting under
the master's Phase 16 requirement that each group *"chủ động tìm lỗi và bằng
chứng phản bác hướng nghiên cứu."*

**Purpose.** This document consolidates the five reviews into a single
adjudicated verdict, resolves the disagreements between reviewers, and states
the consolidated correction list. It does **not** repeat the individual
reviews; it adjudicates.

**Panel verdict: CONDITIONAL GO, with 31 consolidated corrections, of which 9
are blocking.**

---

## 1. Individual verdicts at a glance

| Reviewer | Verdict | One-line basis |
|---|---|---|
| **Mathematics** | **NOT READY** | 0 of 5 results proved; 2 of 5 are not well-formed statements; H4 probably false; §9.4 overclaims |
| **Algorithms** | **PROMISING, NOT READY** | Right data structure, but the `FALSE` branch is undefined and the immutability-vs-soundness tension is unresolved |
| **AI Security** | **PROMISING, NEEDS REFRAMING** | The guarantee is graph-relative and currently overclaims; 5 corrections make it stronger |
| **Dataset & Feasibility** | **SOUND STRATEGY, INCOMPLETE SPEC** | Right plan, right honesty; missing metrics, statistical rigour, generator realism |
| **SLR / Novelty referee** | **REJECT AND RESUBMIT** | Five over-claims; three unread papers; scope three papers too wide |

**No reviewer recommended NO-GO.** No reviewer found the problem uninteresting
or the gap unreal. All five found the *current framing* insufficient.

**Convergence.** Three independent reviews converged on the same single
highest-severity finding, from three different directions:

> **The project's central promise — a cheap, sound, certifying answer to "no
> policy-violating flow" — is not yet backed by a defined mechanism, a proof, or
> a measurement.** The mathematics reviewer says the soundness theorem is
> unproved; the algorithms reviewer says the branch that produces the sound
> answer is undefined; the security reviewer says the guarantee is stated
> relative to the wrong object.

**That convergence is the panel's main finding.** It is not three independent
problems — it is one problem seen three ways: **the certification mechanism is
not yet specified.** Every one of the blocking corrections below is a
consequence of that single fact.

---

## 2. Adjudication of disagreements between reviewers

The reviewers disagreed in four places. The panel resolves them.

### D-1 — Is the theoretical contribution (T3, the lower bound) feasible?

- **Mathematics:** "unlikely to be completed by one author in 26 weeks"; needs a computation model, an adversary, a hard-instance family, and a class-level argument.
- **SLR referee:** treats the lower bound as one of several gaps, without a feasibility opinion.
- **Dataset review:** silent.

**Adjudication: the mathematics reviewer's assessment prevails.** A lower
bound for *dynamic, label-constrained* reachability indexing would require
work that, to the panel's knowledge, has no close precedent in the dynamic
setting. **Resolution:** T3 is replaced in the plan by a **trade-off
theorem** (space vs. query time) or a **label-complexity characterisation**
(H2 as the headline). T3 survives only if K3 does not fire. This is reflected
in the D-C branch's ranking.

### D-2 — Should the certification harness be a headline contribution or a supporting tool?

- **Algorithms:** "a testing artefact, not an algorithmic contribution"; its strongest claim is about a *defect class*.
- **SLR referee:** "the first differential certification harness" is the one priority claim the evidence supports, and it should be in the contribution list.
- **Dataset review:** supports it as the highest benefit-to-effort item.

**Adjudication: the SLR referee's view prevails, on the algorithms reviewer's
own terms.** The algorithms reviewer's framing — *a finding about a defect
class, plus the means to detect it* — is exactly what makes it a contribution
rather than tooling. **Resolution:** the harness is stated as a contribution
in its own right, framed as *"a differential certification harness that
exposes a recurring defect class in soundness claims for dynamic labelled
graphs"*. It is also the **unconditional fallback** under every kill
criterion, which the panel notes as decisive: it is the one contribution
whose validity does not depend on any unresolved reading.

### D-3 — Is TaintBench usable?

- **Dataset review:** "materially more promising than the audit recorded"; the NeuroTaint paper states it directly labels source-to-sink propagation, 400 scenarios, 20 frameworks.
- **AI Security review:** the same evidence, but with a critical caveat — the DCPG handles *explicit* propagation via the graph and *implicit control influence* via **counterfactual probing**, not via the graph.
- **Dataset audit (the audit's own earlier finding):** `ACCESS_BLOCKED`, `structure_verified = NO`, five properties `LIKELY` at LOW confidence.

**Adjudication: both newer findings stand, and they are compatible.** TaintBench
is a **better** dataset candidate than the audit recorded, and it is **not** a
solution to the label problem. **Resolution:**
- TaintBench is **re-verified as the project's first data action** (Week 5);
- it is designated the **validity anchor**, not the scale anchor;
- its **edge-label** availability is the decisive open question, because a
  benchmark without edge labels cannot exercise the label-constrained core;
- the audit's `DATASET_CATALOG.csv` row for TaintBench is corrected from
  LOW-confidence `LIKELY` to **paper-stated evidence, structure still
  unverified**.

### D-4 — Should the project use real agent data at all?

- **AI Security:** the guarantee is graph-relative; real agent graphs have
  label-assignment noise (threat T-3), which **undermines** the binary
  soundness claim. Implies real data may be *less* useful than assumed.
- **Dataset review:** real data is needed to license the security claim;
  synthetic-only evaluation cannot support it.

**Adjudication: both are right, and the resolution is a separation.** The two
claims have different evidence requirements:

| Claim | Evidence required | Available? |
|---|---|---|
| *Graph claim* — a sound-negative partial index exists and behaves as characterised | Synthetic labelled DAGs + standard benchmarks | **Yes** |
| *Security claim* — this yields a trustworthy monitor for real agents | TaintBench and/or instrumented runs, **with a label-fidelity measurement** | **Partial** |

**Resolution: the project is explicitly split into a graph paper (guaranteed
deliverable) and a security framing that is added only if the evidence
materialises.** This is the concrete expression of the D-A/D-B branch
distinction, and it protects the 52-week schedule.

---

## 3. The consolidated blocking corrections

**These 9 must be fixed before any implementation begins.** They are all
consequences of the single finding in §1: the certification mechanism is
unspecified.

| # | Correction | Source | Why blocking |
|---|---|---|---|
| **B-1** | **Define the certification mechanism end to end**: the freshness predicate as a named, policy-relative, \(O(1)\)-checkable object; the `project` and membership operations; and their costs. | Algorithms §2.2–2.3 | The soundness proof has no subject without it |
| **B-2** | **Resolve the append-only immutability vs. sound-negative tension** — one of the three resolutions (versioned summaries / lazy re-validation / weaken the guarantee). State the cost of the chosen one. | Algorithms §3 | The two central commitments are in direct tension as written |
| **B-3** | **Merge F-01 and F-03 into a single epoch-freshness theorem** and prove it. | Mathematics §5; Algorithms §2.3 | Two of the three known defects are the same defect |
| **B-4** | **Correct `FINAL_RESEARCH_FRAMEWORK.md` §9.4** — state that over-approximation makes certification *possible in principle*, not that it makes a *partial* index *exist*. | Mathematics §6 | The framework currently claims more than the literature supports |
| **B-5** | **Read TODS 2021, ICDE 2023, and TTP in full; add them to the comparison table; state what each does and does not do.** | SLR §5 | Three papers that could each change the conclusion; ≈8 hours |
| **B-6** | **Fix all five novelty over-claims** (OC-1…OC-5) and adopt the reframed claim. | SLR §3–4 | The current framing misrepresents the literature to a reader |
| **B-7** | **Make every guarantee graph-relative**, separate *index soundness* from *model fidelity*, and scope the guarantee to explicit data flow. | Security §3 | A security reviewer will reject an unstated fidelity assumption |
| **B-8** | **State label-assignment soundness as a hard precondition** on the entire guarantee. | Security §5.4 T-3 | A binary soundness claim inherited from a heuristic labelling step is not sound |
| **B-9** | **Fix the policy lattice** (monotone / conjunctive / regular), state the monotonicity the index relies on, and formalise "non-trivial label language" in H1. | Mathematics §2.2, §4 | H1 is near-vacuous as worded; H2 is unevaluable without it |

---

## 4. The consolidated non-blocking corrections (22)

Grouped by owner.

### Mathematics (5)
- M-1: Define the certificate as a concrete finite object with a stated size, **or drop the word "certificate"** and use "certified absence" only as a property. *(Math §2.1)*
- M-2: Re-derive H4 as amortised over an insertion sequence with a stated potential function; drop the per-insertion \(O(1)\). *(Math §4)*
- M-3: Formalise H5's "maximal" — currently **M-IMPRECISE** and effectively empty. *(Math §4)*
- M-4: Give T2 a concrete \(f\), and state the computation model (bit complexity vs. words) for T3. *(Math §3)*
- M-5: State the graph-size regime in every theorem. *(Math §9)*

### Algorithms (6)
- A-1: Prove the five structural properties P1–P5 (monotonicity, normalisation preserves superset, lattice join commutativity, immutability, checkable freshness) as lemmas before any theorem statement. *(Alg §2.1)*
- A-2: Add a **parent-order-permutation test** to the harness; state the join's commutativity explicitly. *(Alg §2.1)*
- A-3: Specify `project` and the membership test with space and time. *(Alg §2.2)*
- A-4: Add a **bounded-hop index** as a baseline — the cheap *unsound* alternative, which makes the soundness argument concrete by contrast. *(Alg §5)*
- A-5: Reframe the harness as a **finding about a defect class**, not as a testing tool. *(Alg §6)*
- A-6: Extend the harness with adversarial insertion sequences that close a satisfying path between summary computation and query. *(Alg §6)*

### AI Security (7)
- S-1: Reframe as **forensic, path-sensitive, certified IFC**; state explicitly that it does not enforce or block. *(Sec §6)*
- S-2: Lead the motivation with **error asymmetry** — a heuristic's false negatives are invisible; a certified `FALSE` is trustworthy. Report a trusted-negative rate alongside precision/recall. *(Sec §7)*
- S-3: Demote "honest-but-wrong" out of the threat model; add T-1 (instrumentation trust), T-4 (cross-session memory), T-5 (concurrency). *(Sec §5.4)*
- S-4: Add the **policy-relative freshness requirement** to the algorithmic design. *(Sec §5.3)*
- S-5: Reframe the **operational value proposition** — certification supports auto-closing alerts, which heuristics never can. *(Sec §7)*
- S-6: Explicitly state the **complementarity** with NeuroTaint's counterfactual probing: graph certification for explicit flow, behavioural probing for implicit influence. *(Sec §3)*
- S-7: Replace the forbidden-claims list as a **pre-submission checklist**. *(Sec §8)*

### Dataset & Feasibility (9)
- F-1: Restate the negative finding's scope as *"of the 20 probed"*; re-probe in Weeks 32–36. *(Data §2.1)*
- F-2: Correct the trajectory framing — the trajectory graph is a **superset** of the causal graph, and every extra edge is a spurious reachability. *(Data §2.3)*
- F-3: Re-verify **TaintBench** first (availability, edge labels, append-only-ness, sizes); correct `DATASET_CATALOG.csv`. *(Data §2.4)*
- F-4: Add **agent-shaped structure and label correlation** to the generator specification — as requirements, not limitations, or a negative result on RQ5 is uninformative. *(Data §3.1)*
- F-5: Reframe **Route 2 as the ground-truth anchor** that licenses the synthetic claims. *(Data §3.2)*
- F-6: Add the six missing metrics: UNKNOWN rate, certificate cost, Pareto frontier, policy-selectivity sensitivity, insertion-order sensitivity, fidelity. *(Data §4.1)*
- F-7: Make **total-cost-under-fixed-workload** the primary metric; CAR becomes the explanatory mechanism. *(Data §4.1)*
- F-8: Add the **per-baseline measurement protocol**; report every metric as a function of the reachability ratio; control for graph width vs. SEA 2025. *(Data §4.2)*
- F-9: Add the **statistical-rigour minimum**: fixed seeds, ≥5 instances per configuration, reported variance, warm-up exclusion, p99 latency, harness as a recurring phase. *(Data §5)*

### SLR / Novelty (4)
- L-1: **Retitle** to name the problem, not the construction. *(SLR §2)*
- L-2: **Build the comparison table** (§6 of that review) and place it in the **introduction**. *(SLR §6)*
- L-3: **Cut the scope to one gap**; move the rest to future work with one sentence each. *(SLR §7)*
- L-4: **Answer Q1–Q10**; treat Q7 ("why is the constrained case not the same easy argument?") and Q10 ("what is the strongest version you cannot do?") as the two most important. *(SLR §9)*

**31 corrections total: 9 blocking + 22 non-blocking.**

---

## 5. The panel's assessment of the project's strongest assets

A review panel that only criticises is not doing its job. Four assets are
genuine and should be protected:

| # | Asset | Why it is an asset |
|---|---|---|
| **A-1** | **The gap is verified by the field's own survey, twice, verbatim.** | This is the strongest form of gap evidence available. It makes the paper's premise unarguable — if the field's comprehensive survey says the challenge is open, the paper cannot be accused of missing the literature. |
| **A-2** | **The audit's own over-claims were found and corrected.** | Five novelty over-claims, the false P8 criterion, and three soundness defects were found *by the audit*, not by a reviewer. This demonstrates the audit did its job. |
| **A-3** | **The certification harness is unconditional.** | It survives every kill criterion and it is a corpus-supported priority claim. It is the floor of the project. |
| **A-4** | **The pivot infrastructure exists.** | Four branches with dated kill criteria, three prepared fallbacks, and a sensitivity analysis proving top-3 invariance across 7 weighting schemes. The project does not have an "all or nothing" failure mode. |

---

## 6. The panel's assessment of the project's existential risks

| # | Risk | Panel's assessment | Response |
|---|---|---|---|
| **R-1** | **The sound-partial regime may be empty under label constraints.** | **The single largest risk.** The mathematics reviewer notes the load-bearing argument (BFL's small-reachable-set property) does not automatically survive the label product. If the regime is empty, the constructive thesis is void. | **K4 (2027-03-19).** The characterisation (D-C) is a real alternative outcome, not a consolation prize. |
| **R-2** | **TODS 2021 / ICDE 2023 already close the theoretical gap.** | Plausible. Both are unread. | **K1 (2027-01-01).** ≈8 hours. |
| **R-3** | **TTP already provides certified absence for agents.** | Plausible. Unread. | **K2 (2027-01-01).** |
| **R-4** | **The security guarantee cannot be transferred to a real agent.** | Now **more** likely after the security review — label-assignment noise and implicit-control influence are both outside the guarantee. | **Adopted mitigation:** split the graph claim from the security claim (D-2). The graph paper does not depend on this. |
| **R-5** | **No usable dataset.** | Reduced but not eliminated — TaintBench is promising but unverified. | **K5 (2027-03-05).** Synthetic route committed. |
| **R-6** | **The lower bound is out of reach for one author.** | Confirmed by the mathematics reviewer. | **Adopted:** T3 replaced by a trade-off theorem or a label-complexity characterisation. |
| **R-7** | **Scope creep — three papers' worth of material, one paper's worth of room.** | Confirmed by the SLR referee. | **Adopted:** L-3 — cut to one gap. |

**Note on R-4.** This is a risk that the audit *created* rather than found, by
refusing to overclaim. That is the correct trade. The security review's
corrections reduce the *ambition* of the security claim and increase its
*credibility* — which is what the panel recommends.

---

## 7. The panel's consolidated recommendation

```text
VERDICT:        CONDITIONAL GO
DURATION:       4 weeks authorised (Weeks 1-4), then a formal re-decision
PRIMARY BRANCH: D-A, with the graph/security claim split (see D-2)
FALLBACKS:      D-B (pure graph), D-C (characterisation), D-D (harness + generator)

BEFORE ANY IMPLEMENTATION:
  - B-1 .. B-9 (9 blocking corrections)
  - B-5 specifically: read TODS 2021, ICDE 2023, TTP (~8 hours)

DECISION POINTS:
  2027-01-01  K1, K2   (prior art)
  2027-03-05  K5       (dataset)
  2027-03-19  K3, K4   (theory feasibility, label product)

NEXT ARTEFACT:  REVISED_DECISION.md (Week 4)
                WEEKLY_CHECKPOINT.md (weekly)
```

**The panel's closing statement.**

The five reviews agree on one thing: **this is a real problem, in a real gap,
with a real (and rare) piece of good luck — the field's own survey states the
challenge.** They disagree, productively, on how the paper should be framed,
and their combined corrections would make it a substantially stronger and more
honest paper than the workspace currently contains.

What the panel does **not** certify is that the construction works, that it is
the first of its kind, or that the security transfer succeeds. Those are the
research questions. The audit's job was to establish that they are worth
asking — and on the evidence assembled over the last days, they are.

**Recommendation: proceed for four weeks. The readings will cost eight hours
and will determine whether the next forty-eight are worth spending.**

---

## 8. Traceability — where each correction is now reflected

| Correction | Reflected in |
|---|---|
| B-1, B-2, B-3, A-1…A-6 | `09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` §11 (needs the B-1/B-2 edits); `RESEARCH_ROADMAP.md` P2/P3 |
| B-4 | `09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` §9.4 — **needs edit** |
| B-5, L-1…L-4 | `05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` §7; `09_FINAL_FOUNDATION/RESEARCH_PROPOSAL_OUTLINE.md` §1, §2, §11 |
| B-6 | `07_RESEARCH_GAPS/RESOLVED_PROBLEMS.md` §2 — already reflected |
| B-7, B-8, S-1…S-7 | `09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` §12 — **needs edit** |
| B-9, M-1…M-5 | `09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` §9.2 — **needs edit** |
| F-1…F-9 | `06_DATASET_AUDIT/DATASET_FEASIBILITY.md` §11; `RESEARCH_ROADMAP.md` P4 — **needs edit** |
| R-1…R-7 | `09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` §5 — already reflected |

**Items marked "needs edit" are the panel's actionable residue.** They are
recorded here so that the correction is not lost, and they are applied in the
author's Week 1–4 work — *after* the three decisive readings, because B-5 may
change the framing that the edits must fit into.
