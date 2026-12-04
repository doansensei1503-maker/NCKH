# DATASET REVIEW — Phase 16 (Independent Adversarial Review)

**Reviewer role:** research specialist in datasets, benchmarks, and evaluation
methodology — a hostile referee for the data plan and the evaluation design.
**Date:** 2026-12-04
**Scope:** the dataset audit, the evaluation framework, the metrics, the
baselines, and reproducibility. **Not** the graph theory and **not** the
security framing.

**Overall verdict: the dataset plan is the project's weakest link, but the
audit is honest about it and the committed synthetic route is the right
response. Two specific corrections are needed, and one of them improves the
project.**

---

## 1. Grading scheme

| Grade | Meaning |
|---|---|
| **D-CORRECT** | Sound and verified. |
| **D-WEAK** | Plausible; needs a specific strengthening. |
| **D-UNVERIFIED** | Claimed without verification. |
| **D-INCORRECT** | False as stated. |
| **D-MISSING** | A required element is absent. |
| **D-MISDIRECTED** | The measure does not answer the question. |

---

## 2. Assessment of the audit's dataset findings

### 2.1 The headline negative finding

> 20 candidates probed; 7 accessible; **0** satisfying the seven requirements.

**Grade: D-CORRECT as a statement of the audit's search; D-UNVERIFIED as a
statement of the world.**

The audit is careful and correct to say *"of the 20 candidates we probed."* It
is *not* a claim that no such dataset exists anywhere — and it must not become
one. The README of the dataset feasibility report says *"a publicly available
dataset satisfying..."*, which reads slightly more absolutely than the evidence
supports. **Correction:** the finding should be stated as *"no candidate in the
20 probed, which covered the main agent-security benchmarks, satisfies..."*
and the search should be repeated in Weeks 32–36 before submission.

### 2.2 The zero-confidence requirement matrix

**Grade: D-CORRECT and commendable.** Every property in
`DATASET_REQUIREMENT_MATRIX.csv` is `UNVERIFIED` or `LIKELY` at LOW
confidence, and `structure_verified = NO` for all 20 candidates. The audit
refuses to assert record counts or structures it did not verify. This is the
correct discipline and it is exactly what the master prompt demanded.

**The consequence, stated plainly:** the requirement matrix is currently a
*plan for verification*, not a finding. The audit says so. Good.

### 2.3 The trajectory ≠ provenance distinction

**Grade: D-CORRECT — and this is the audit's strongest dataset finding.**

The argument is right and it is well-constructed: a trajectory edge means
"happened after", a provenance edge must mean "data flowed", and a
reachability query over a temporal graph answers a *different question* than
one over a causal graph. The audit's specific example — that a later call may
consume none of the earlier call's output — is the correct argument, and it is
not obvious to most reviewers.

**One correction.** The audit's §3 table says a provenance graph's direction
"may differ from wall-clock". This is right in general but risks over-claiming
for the agent case: in an agent trace, causal order and temporal order are
*usually* aligned (a step cannot consume a later step's output). The real
distinction is not direction but **edge existence**: the trajectory graph has
*many more* edges than the causal graph, and each extra edge is a potential
**false positive**. **Correction:** state it as "the trajectory graph is an
over-approximation of the causal graph; every extra edge is a spurious
reachability", which is sharper and more defensible.

### 2.4 TaintBench — the audit under-recorded it

**Grade: D-MISDIRECTED (mildly).** The full-text NeuroTaint paper (read for
the AI-security review) states:

> *"Since we are unaware of an existing benchmark that directly labels
> source-to-sink propagation in LLM-agent executions, we build our main
> empirical evaluation around a new benchmark, TaintBench."*

> *"our 400-scenario benchmark across 20 real-world agent frameworks"*

The audit recorded TaintBench as `ACCESS_BLOCKED` with `structure_verified =
NO` and five `LIKELY` properties at LOW confidence. The paper's own text
supports more than LOW confidence on **ground-truth labelling** and on
**graph coverage**.

**Correction.** Re-verify TaintBench as the project's **first** data action.
Specifically check: (a) is it publicly downloadable, (b) does the DCPG carry
**edge labels**, (c) is the DCPG **append-only**, (d) how large are the graphs?
These four answers determine whether TaintBench can serve as the *validity
anchor* for the whole evaluation.

**Note on scale.** 400 scenarios is small for graph-indexing evaluation. Even
if TaintBench is fully suitable, it cannot be the scale anchor — synthetic
graphs remain necessary. This is a useful conclusion: it means the synthetic
route is not a fallback, it is *part of the design*, and should be presented
that way rather than apologetically.

---

## 3. Assessment of the two committed routes

### 3.1 Route 1 — synthetic labelled DAGs

**Grade: D-CORRECT as a strategy; D-WEAK on realism.**

**Strengths (correctly identified).**
- Ground truth is exact by construction (brute force on the oracle).
- The three knobs — label product, reachability ratio, policy selectivity —
  map exactly onto the project's scientific variables (RQ5, the CSUR §5.1
  motivation, and the evaluation axes).
- Fully reproducible; no licence risk; no download.

**Weaknesses the audit understates.**

| # | Weakness | Assessment |
|---|---|---|
| **W-1** | **Synthetic DAGs do not have agent structure** | An agent provenance graph has a distinctive shape: a *plan* phase, a *tool-call* phase with fan-out to external services, an *observation* phase pulling results back in, and *memory* operations creating cross-session edges. A generic Erdős–Rényi or scale-free DAG has none of this. **The evaluation must include an agent-shaped generator family**, not just generic ones. |
| **W-2** | **Label semantics** | If labels are assigned i.i.d. uniformly, the label-product question is answered in a regime that may be unrepresentative. Real edge labels are *correlated* with structure (a `pii` edge appears on data-carrying edges; a `tool_call` edge on control edges). A generator that assigns labels independently will produce a different answer to RQ5 than reality would. **The generator must model label-structure correlation.** |
| **W-3** | **No baseline datasets** | The audit notes that standard benchmarks are "necessary for comparability" but does not include them in the committed route. They must be. |

**Correction to W-1 and W-2 is important.** These are not "limitations to be
acknowledged" — they are **generator design requirements**. A generator that
does not model agent-shaped structure and label correlation may produce a
**misleading negative** on RQ5: it might show "the label product destroys
sound-partiality" for a reason that has nothing to do with label complexity
as such. **The generator must be designed so that a negative result is
informative.**

### 3.2 Route 2 — instrumentation

**Grade: D-CORRECT as a plan; the budget is the risk.**

The audit's reasoning that R7 (trustworthy causal dependencies) *cannot* be
recovered from an existing trajectory is correct and is the crux.

**One correction — the value of instrumented data is higher than the audit
credits.** An instrumented agent run produces a provenance DAG whose edges are
*known causal dependencies* — which means it can serve as the **ground-truth
oracle** for validating the index, in a way a synthetic graph cannot. It also
means the evaluation can report a **fidelity** number: how much of the real
dependency structure the synthetic generator captures. That makes Route 2 the
*validity anchor* for Route 1, not merely an extra dataset.

**Recommendation: reframe Route 2's role** from "an extra dataset" to "the
ground-truth anchor that licenses the synthetic claims". This raises its
priority in the budget and makes the 2-week cap more defensible — a partially
instrumented run is still an anchor.

---

## 4. Assessment of the evaluation framework

### 4.1 The metrics

| Metric | Grade | Assessment |
|---|---|---|
| **CAR** (Certified Absence Rate) | **D-WEAK** | Well-motivated and correctly defined. **But** CAR is a *ratio of certified negatives*, and a monitor that certifies almost nothing has CAR ≈ 0 — which looks like failure even if the monitor is excellent. **CAR must be reported together with the UNKNOWN rate and the total cost**, so that a low CAR with a low total cost is distinguishable from a low CAR with a high total cost. The break-even metric does this; CAR alone does not. **Recommendation:** make the *primary* metric the **total cost under a fixed query workload** (or time-to-answer-all-queries), with CAR as the explanatory mechanism. |
| **Soundness rate** | **D-CORRECT** | Correctly identified as a *constraint* (must be 1.0), not an optimisable metric. |
| **Break-even point** | **D-CORRECT and the best metric in the set** | It is the honest, falsifiable comparison, and it replaces the false P8 claim. **Make it the headline.** |
| **Index space (bytes/node)** | **D-CORRECT** | Necessary and directly comparable to DLCR's \(O(\|V\|\|E\|)\). |
| **Amortised update cost** | **D-CORRECT** | Directly tests H4/T4. |
| **True-answer latency** | **D-CORRECT** | Necessary for completeness. |

**Missing metrics — a reviewer's list.**

| # | Missing metric | Why it is needed |
|---|---|---|
| **M-1** | **UNKNOWN rate** | The cost of the soundness guarantee. Without it, CAR is uninterpretable. **Essential.** |
| **M-2** | **Certificate cost / size** | If a certificate is an object, its size and verification cost must be measured. **This is GAP-09's operational side.** |
| **M-3** | **Space–time Pareto frontier** | Not a single point but the *curve* over the index's internal trade-off parameter. A reviewer will want the curve. |
| **M-4** | **Policy selectivity sensitivity** | CAR must be reported as a function of the policy's selectivity, not at one value. |
| **M-5** | **Insertion-pattern sensitivity** | The append-only model has an insertion *order*. Results depend on it (topological vs. adversarial). **Must be swept.** |
| **M-6** | **Fidelity metric** (Route 2) | How much of the instrumented graph's dependency structure the synthetic generator reproduces. |

**M-1 and M-5 are the two I would insist on.** M-1 because CAR without UNKNOWN
is misleading; M-5 because the entire freshness problem is about insertion
order, and an evaluation that only uses one order would miss the defect class
the project is about.

### 4.2 The baselines

**Grade: D-WEAK — the set is right but the requirement is wrong.**

The six baselines listed (brute-force DFS, DLCR, SEA 2025, Landmark, DAGGER,
DBL) are the right set. But the framework does not state **what must be
measured for each**, and without that the comparison will be inconclusive.

**Required per-baseline protocol.**

| Baseline | What must be reported | Otherwise the comparison fails |
|---|---|---|
| **Brute-force DFS** | Total cost for the full query workload; cost per query | Break-even is meaningless without the DFS cost curve |
| **DLCR** | Build time, **index size in bytes**, query latency, update latency | Space is DLCR's whole weakness; report bytes, not asymptotics |
| **SEA 2025** | Same, **plus** the graph width \(w(G)\) it depends on | Its chain count is width-dependent; the graph families differ in width, so the comparison must control for it |
| **Landmark** | Its false-positive rate, and the fact that it **cannot** certify negatives | This is the *counterexample*, not a performance competitor |
| **DAGGER / DBL** | Same metrics | Lower priority |
| **Bounded-hop** *(missing)* | Its false-negative rate — the quantified cost of the cheap unsound alternative | This is the sharpest possible contrast: cheap but unsound vs. sound but slower |

**Critical methodological point.** Comparing a *partial* index against a
*complete* index on different graph families is meaningless without
controlling for the family's structure. Reachability latency depends strongly
on the reachability ratio, and the reachability ratio differs wildly across
SNAP families. **Recommendation:** report every metric as a function of the
reachability ratio, not at a single point.

### 4.3 Reproducibility

**Grade: D-CORRECT.** The plan (published generator, published harness,
published implementation, artefact submission) is right and appropriate.

---

## 5. Statistical rigour — a reviewer's concern

**Grade: D-MISSING.**

The evaluation framework specifies *what* to measure but not *how* to measure it
reliably. For a single-author project with limited compute, the following
minimum is required and is absent from the plan:

| # | Requirement | Why |
|---|---|---|
| **S-1** | **Fixed seeds, logged** | Reproducibility |
| **S-2** | **≥5 random graph instances per configuration** | A single instance per point is a single sample; the variance across instances is the error bar |
| **S-3** | **Report variance, not just means** | Otherwise a difference of 3% may be noise |
| **S-4** | **Warm-up iterations excluded** | Standard, and it changes results measurably for JIT-compiled code |
| **S-5** | **Worst-case, not average, query latency** | A monitor with an unbounded tail is a DoS vector; the security reviewer will ask for p99 |
| **S-6** | **The harness runs as a separate phase**, not only during development | Soundness checking is not a one-time event |

**S-2 and S-3 are non-negotiable.** A single-instance-per-point evaluation in a
project whose central claim is about *certification* would be criticised as
careless, and it would undercut the very soundness discipline the project
advocates.

---

## 6. The dataset risk assessment

| Risk | Grade | Assessment |
|---|---|---|
| **No suitable public dataset** | **D-CORRECT** | Verified within the probed set |
| **The synthetic route is sufficient for the graph claim** | **D-CORRECT** | Yes — a published generator with ground truth is sufficient for a graph-indexing paper |
| **The synthetic route is sufficient for the security claim** | **D-INCORRECT** | No. A security claim about agents validated only on synthetic graphs is weak. **The security claim requires Route 2 or TaintBench.** |
| **Route 2 fits the budget** | **D-WEAK** | 6–10 weeks against a 52-week budget, with the theory phase also needing 10 weeks. Marginal. The 2-week cap is right, but the *probability* of success should be stated honestly. |

**The corrected risk statement.** The project has **two** claims with **two**
different evidence requirements:

| Claim | Required evidence | Available? |
|---|---|---|
| *Graph claim:* a sound-negative partial index exists and behaves as characterised | Synthetic labelled DAGs + standard benchmarks | **YES** |
| *Security claim:* this yields a trustworthy monitor for real agents | TaintBench **and/or** instrumented runs | **PARTIAL** — TaintBench promising but unverified; instrumentation marginal |

**Recommendation: separate the claims explicitly in the paper.** The graph
paper can be written and submitted without Route 2. The security framing can
then be a second paper, or a section, depending on what Route 2 yields. This
is the concrete expression of the D-A/D-B branch distinction and it protects
the schedule.

---

## 7. Verdict

| Component | Grade |
|---|---|
| The dataset audit's honesty about verification | **D-CORRECT** |
| The trajectory ≠ provenance distinction | **D-CORRECT** (one phrasing correction) |
| TaintBench's characterisation | **D-MISDIRECTED** — under-recorded; re-verify first |
| Route 1's strategy | **D-CORRECT** |
| Route 1's realism | **D-WEAK** — agent-shaped structure and label correlation are missing requirements |
| Route 2's plan and role | **D-CORRECT**, under-credited; reframe as the ground-truth anchor |
| The metric set | **D-WEAK** — UNKNOWN rate, certificate cost, Pareto frontier, order sensitivity missing |
| The baseline set and protocol | **D-WEAK** — right set, missing per-baseline requirements and bounded-hop |
| Statistical rigour | **D-MISSING** — seeds, replicates, variance, warm-up, tail latency |
| Reproducibility plan | **D-CORRECT** |
| The dataset risk assessment | **D-WEAK** — conflates the graph and security evidence requirements |

**Dataset verdict: SOUND STRATEGY, INCOMPLETE SPECIFICATION.** The audit
found the right problem, chose the right response, and was appropriately
honest. What it needs is a specification upgrade: an agent-shaped and
label-correlated generator, six missing metrics, a per-baseline protocol, a
statistical-rigour minimum, and an explicit separation of the graph claim's
evidence from the security claim's evidence.

---

## 8. Required corrections — checklist

1. **Restate the negative finding's scope**: "of the 20 probed", not "no
   dataset exists". Re-probe in Weeks 32–36. *(§2.1)*
2. **Correct the trajectory-over-approximation phrasing**: the trajectory graph
   is a *superset* of the causal graph, and every extra edge is a spurious
   reachability. *(§2.3)*
3. **Re-verify TaintBench first** — availability, edge labels, append-only-ness,
   graph sizes. Update `DATASET_CATALOG.csv`. *(§2.4)*
4. **Add agent-shaped structure and label-correlation to the generator
   specification** — these are requirements, not limitations, or a negative
   result on RQ5 will be uninformative. *(§3.1 W-1, W-2)*
5. **Reframe Route 2 as the ground-truth anchor** that licenses the synthetic
   claims. *(§3.2)*
6. **Add the six missing metrics**: UNKNOWN rate (M-1), certificate cost (M-2),
   Pareto frontier (M-3), policy-selectivity sensitivity (M-4),
   insertion-order sensitivity (M-5), fidelity (M-6). *(§4.1)*
7. **Make total-cost-under-fixed-workload the primary metric**, with CAR as the
   explanatory mechanism. *(§4.1)*
8. **Add a per-baseline measurement protocol** and add the bounded-hop
   baseline. *(§4.2)*
9. **Report every metric as a function of the reachability ratio**, and control
   for graph width when comparing against SEA 2025. *(§4.2)*
10. **Add the statistical-rigour minimum**: fixed seeds, ≥5 instances per
    configuration, reported variance, warm-up exclusion, p99 latency, and the
    harness as a recurring phase. *(§5)*
11. **Separate the graph claim's evidence from the security claim's evidence**
    explicitly in the proposal and in the roadmap. *(§6)*
