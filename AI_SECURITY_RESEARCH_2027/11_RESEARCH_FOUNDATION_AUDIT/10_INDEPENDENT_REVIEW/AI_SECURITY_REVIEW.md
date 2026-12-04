# AI SECURITY REVIEW — Phase 16 (Independent Adversarial Review)

**Reviewer role:** Principal Investigator, AI Security — a hostile referee for
the *security* content of SARC/APEX: the threat model, the guarantees, the
relation to information-flow control, and the applied framing.
**Date:** 2026-12-04
**Scope:** the security claims, the IFC positioning, the agent-security
landscape, and the threat model. **Not** the graph theory and **not** the
literature coverage.

**Overall verdict: the security *gap* is real and well-aimed, but the security
*claim* as currently framed has a specific defect — it promises a guarantee
that the underlying provenance model cannot support. This is fixable, and the
fix makes the claim stronger.**

---

## 1. Grading scheme

| Grade | Meaning |
|---|---|
| **S-CORRECT** | Sound as stated. |
| **S-WEAK** | Directionally right, needs a specific strengthening. |
| **S-UNSUPPORTED** | Asserted without the evidence to support it. |
| **S-INCORRECT** | False as stated. |
| **S-MISFRAMED** | True in substance, wrong in the claim made. |
| **S-OVERCLAIMED** | The underlying work exists but the stated contribution exceeds it. |

---

## 2. The security claim, decomposed

The project's security claim is that the monitor can return a **FALSE** answer
that *certifies* the absence of a policy-violating flow, with **no false
negatives**.

| # | Component | Grade | Assessment |
|---|---|---|---|
| **SEC-1** | A runtime monitor for agent provenance exists | **S-CORRECT** | NeuroTaint (offline provenance auditor over a DCPG), PACE (append-only provenance + policy), AgentSpec, CaMeL, Progent, VeriGuard, AgentGuard, AgentArmor — 8+ systems in the archive |
| **SEC-2** | The existing monitors do **not** certify negatives | **S-CORRECT** | NeuroTaint reports Precision 0.921 / Recall 0.935 / F1 0.928 on TaintBench — **a recall of 0.935 means 6.5% of true propagations are missed.** Its negatives are *not* certified |
| **SEC-3** | The existing monitors operate on a provenance graph | **S-CORRECT** | NeuroTaint's **Dynamic Context Provenance Graph (DCPG)** "records how source content enters the agent context, flows through tool calls and memory operations, persists lineage across storage boundaries, and rehydrates that lineage when stored content is later retrieved" |
| **SEC-4** | A three-valued outcome is novel | **S-OVERCLAIMED** | Three-valued semantics is standard (bounded-visit / partial answers). The *combination* is the novelty, not the ternary logic |
| **SEC-5** | Certified absence with no false negatives is novel for agents | **S-WEAK** | No prior work provides it (GAP-04). But the claim rests on THREAT-10 (TTP, unread) and on the *fidelity of the provenance model* — see §4 |
| **SEC-6** | The project's guarantee is *stronger* than prior art | **S-UNSUPPORTED** | The guarantee is only as strong as the provenance graph it operates on. If the graph is a **temporal** approximation of causality, the guarantee is only about the graph |
| **SEC-7** | The framing is IFC | **S-MISFRAMED** | See §3 — the guarantee is *about the monitor*, not about the system being protected |

---

## 3. The central security finding: the guarantee is relative to the graph

**This is the review's most important point.**

The project proposes to certify *"no policy-violating flow exists."* But the
algorithm operates on a provenance graph \(G_t\). It can only certify:

> **No policy-violating flow exists *in the graph as constructed*.**

Whether that implies *"no policy-violating flow exists in the real agent
system"* depends entirely on the **fidelity** of the provenance construction.

**The concrete failure mode.** NeuroTaint's own text identifies the difficulty:

> *"Auditing an LLM agent can be viewed as reconstructing a provenance graph:
> untrusted external inputs are sources, privileged tool calls are sinks, and
> the hard part is recovering the data and control dependencies between them."*

And on the *implicit control* case specifically:

> *"The core problem is not payload copying but decision hijacking: the malicious
> source changes which sink is invoked. Rigid variable- and path-based IFC does
> not reveal that causal dependence inside the LLM's reasoning process."*

> *"NeuroTaint asks whether the redirected http_exfil call still occurs once the
> poisoned search result is replaced with neutral content; the behavioral change
> provides counterfactual evidence that the tainted source influenced the sink
> decision."*

**Referee's analysis.** NeuroTaint detects implicit/control influence by
**counterfactual probing** — re-running the agent with the tainted content
replaced and observing a behavioural change. That is a *behavioural*, not a
*graph-structural*, signal. It is evidence of influence, but it is not an edge
in a provenance DAG.

This is fatal to a naive soundness claim. If the implicit-control dependency
exists in the *system* but not in the *graph*, then a certified `FALSE` from
the index is **wrong about the system** while being perfectly sound about the
graph.

**Consequences — three required corrections:**

1. **State the guarantee graph-relative, explicitly.** The theorem's statement
   must read: *"For the provenance graph \(G_t\) and policy \(\mathcal{P}\), the
   index certifies that no \(\mathcal{P}\)-satisfying path exists in \(G_t\)."*
   Any claim beyond that is a claim about the instrumentation, not the index.

2. **Separate the two soundness notions.** The paper needs:
   - **index soundness** — the index's `FALSE` is correct *with respect to
     \(G_t\)*; and
   - **model fidelity** — \(G_t\) faithfully represents the real system's
     dependencies.
   The second is an *empirical* property of the instrumentation, not a theorem.
   Conflating them is the classic failure of IFC papers, and the reviewer will
   catch it.

3. **Either (a) restrict the threat model to explicit data flows, or (b) state
   that the graph covers explicit flows and that implicit control influence is
   outside the guarantee.** Option (a) is honest and defensible: explicit
   propagation is the case where a provenance DAG is the right model. Option
   (b) is what the paper must do if it wants NeuroTaint's capability.

**Referee's verdict on this point: the fix makes the contribution *more*
defensible, not less.** A security reviewer trusts a paper that says "our
guarantee is about explicit data flow, and here is the measurement of how well
the graph captures it." A paper that claims the guarantee covers decision
hijacking, with a graph-based index, will be rejected on the spot.

---

## 4. TaintBench — the dataset question is not as closed as the audit recorded

**Referee's note — a correction to the audit's own finding.**

The audit's `DATASET_FEASIBILITY.md` records TaintBench as `ACCESS_BLOCKED`
with `structure_verified = NO` and marks five of nine requirements `LIKELY` at
LOW confidence. The full-text NeuroTaint paper (now read for this review)
contains materially more information than the audit recorded:

> *"Since we are unaware of an existing benchmark that directly labels
> source-to-sink propagation in LLM-agent executions, we build our main
> empirical evaluation around a new benchmark, TaintBench."*

> *"our 400-scenario benchmark across 20 real-world agent frameworks,
> NeuroTaint achieves Precision = 0.921, Recall = 0.935, and F1 = 0.928 for
> source-to-sink propagation detection, compared with F1 = 0.522 for FIDES, an
> IFC-style baseline for LLM agents."*

**What this establishes, and what it does not.**

| Property | Status | Basis |
|---|---|---|
| A benchmark **directly labelling source-to-sink propagation** exists | **LIKELY** | The paper's own words |
| It has ground truth | **LIKELY** | "directly labels"; and the reported precision/recall are measured against it |
| It covers **20 real-world agent frameworks** | **LIKELY** | Stated |
| It has **400 scenarios** | **LIKELY** (paper-stated; not independently verified) | Stated |
| The graph is the **DCPG** | **LIKELY** | The DCPG is the paper's own provenance structure |
| The DCPG edges are **explicit data-flow only** | **LIKELY** | The implicit-control channel is handled by counterfactual probing, *not* by the graph |
| The DCPG carries **multiple edge labels** | **UNVERIFIED** | The paper's structure section was not checked line-by-line for edge-label semantics |
| The DCPG is **append-only** | **UNVERIFIED** | The name "Dynamic Context Provenance Graph" suggests it; not confirmed |
| The dataset is **publicly downloadable** | **UNVERIFIED** | The audit could not reach it |

**Referee's conclusion.** TaintBench is materially more promising than the
audit's LOW-confidence records suggest, and it must be re-verified as the
**first** action of the project's Phase 1. Two caveats survive:

1. **Scale.** 400 scenarios is small for graph-indexing evaluation. The
   project's evaluation will still need synthetic graphs; TaintBench is the
   *validity* anchor, not the *scale* anchor.
2. **The label dimension.** If TaintBench's DCPG has no edge labels, it does
   not support label-constrained queries — the project's core. This must be
   checked specifically.

**This is an upgrade to the dataset situation, not a resolution of it.**

---

## 5. Threat model assessment

The framework's threat model lists three adversary classes. Graded:

### 5.1 "Honest-but-wrong" agent behaviour

**Grade: S-MISFRAMED.** This is not an *adversary*; it is a misconfiguration.
It belongs in the evaluation's *false-positive* analysis, not the threat model.
Revise: "the monitor's `FALSE` must not be used to justify suppressing a
legitimate action; a wrong `FALSE` is an availability/usability failure."

### 5.2 "Adversarial agent choosing paths to evade the policy"

**Grade: S-WEAK — and it exposes a scope problem.** If the adversary chooses
*paths*, then the adversary knows the graph and the policy and is optimising
against the monitor. Against a **certified** monitor, path-evasion is exactly
what certification defeats: the monitor proves absence over *all* paths, so
there is no path to find. This is the strongest form of the argument and it
should be stated in those terms.

But the realistic adversary is different: the adversary chooses **tool
invocations and content**, not paths through a graph the adversary cannot see.
The honest framing is that the *index* provides the guarantee, and the
*instrumentation* provides the coverage. See §3.

### 5.3 "Policy drift"

**Grade: S-CORRECT, and it is a real design driver.** It justifies storing
label *sets* rather than a per-policy verdict. It also means the freshness
predicate (§2.3 of the algorithm review) must be **policy-relative** — a
policy change can make a previously-stale summary stale or fresh. This is a
genuine and non-obvious requirement that the framework does not currently
state. **Recommend adding it explicitly.**

### 5.4 Missing threats — a reviewer's list

A security reviewer will expect these; the framework omits them:

| # | Missing threat | Why it matters | Response needed |
|---|---|---|---|
| **T-1** | **Adversary controlling the instrumentation** | If the agent can influence what gets recorded, the graph is wrong | State that the instrumentation is trusted (standard IFC assumption) |
| **T-2** | **Prompt injection that alters the agent's *reasoning*, not its data flow** | NeuroTaint's own point: decision hijacking is invisible to path-based IFC | Either exclude from the guarantee (§3) or add a counterfactual channel |
| **T-3** | **Label mis-assignment** | An edge labelled `public` when it should be `pii` breaks soundness | The policy depends on labels; a mislabel is an unsoundness. **The index cannot tolerate label noise.** State this as a hard precondition |
| **T-4** | **Persistent memory / cross-session state** | NeuroTaint's DCPG explicitly handles store-and-retrieve lineage; TTP's reported recall collapse (100% → 3%) is in the cross-session setting | The project's append-only model **should** handle this — but the framework's per-session framing does not mention it |
| **T-5** | **Concurrency / interleaved agents** | Two agents sharing a store; the graph is no longer a DAG per agent | Scope limitation; state it |

**T-3 is the most important.** A sound-negative index is *only* as sound as
the labels. If label assignment is heuristic, the whole guarantee inherits
the heuristic's error rate — and the guarantee is a *binary* claim. This must
be stated prominently: **the index's soundness is conditional on
label-assignment soundness.**

---

## 6. IFC positioning

**Grade: S-MISFRAMED, but the fix is straightforward.**

The framework positions the project against classical IFC (Myers–Liskov;
Schneider). The audit's `RESOLVED_PROBLEMS.md` RP-10 correctly notes that
Fides already provides formal IFC for agents and states its own scalability
limitation (*"dependency complexity does not scale"*).

**Referee's precise positioning.** The difference between this project and
classical IFC is **not** the lattice — it is the *path sensitivity and
dynamism*:

| Dimension | Classical IFC (Myers–Liskov, Schneider, Fides) | This project |
|---|---|---|
| Enforcement granularity | Variable / program-point | Whole-trace, post-hoc, forensic |
| Path sensitivity | Low (typically point-to-point) | High — the policy applies to the *sequence* of labels on a path |
| Dynamics | Static, or restart-on-change | Append-only, incremental |
| Result | Allow / deny at a point | TRUE / FALSE / UNKNOWN over the whole graph, with certification |
| Scalability | Fides: does not scale | The project: aims to |

**The sharpest framing.** Classical IFC asks *"may this value flow to this
point?"* and answers at a point. This project asks *"is there **any** path
from this source to this sink satisfying policy P?"* and answers about the
whole trace — and can say "no" **with a proof**.

**Recommendation.** Position the paper as *"forensic, path-sensitive,
certified IFC for dynamic agent provenance"* and explicitly state that it is
**not** an enforcement mechanism — it does not block anything. This is honest,
and it distinguishes the work from AgentSpec/CaMeL/Progent (enforcement) rather
than competing with them.

---

## 7. The applied value proposition — is it real?

**Referee's honest assessment.** The value proposition currently reads:
*"existing monitors are heuristic; ours certifies."* That is **true and
important**, but a security reviewer will push on the operational value:

> *"If my monitor is 99.5% accurate, is a 100%-sound-but-sometimes-UNKNOWN
> monitor actually better for operations?"*

**The answer the paper must give.** The value is in the **asymmetry of the
error**:
- A **heuristic** monitor's false negatives are **invisible** — a missed
  propagation is never reported.
- A **certified** monitor's `FALSE` is **trustworthy**, so `FALSE` can be used
  as a *basis for action* (clearing an alert, closing an incident) — which
  heuristics can never support.
- The certified monitor's cost is `UNKNOWN` answers, which are *visible* and
  *actionable* (fall back to the expensive analysis).

**This is the real argument, and it is a strong one.** It should be the paper's
security motivation in full: **the value of a security monitor is not its
accuracy but the trustworthiness of its negative answers.** The CSUR survey's
corresponding observation — most queries answer False, so certification is
what avoids traversal — is the same argument in the graph setting.

**Recommendation.** Make the asymmetry explicit and quantify it: report
**trusted-negative rate** alongside precision/recall, and show how many
heuristic alerts can be safely auto-closed with a certified `FALSE`.

---

## 8. What must not be claimed

| Forbidden claim | Why |
|---|---|
| "The first IFC for AI agents" | Fides (arXiv 2505.23643) — read in full |
| "The first runtime monitor for AI agents" | AgentSpec, CaMeL, Progent, VeriGuard, AgentGuard, AgentArmor — all in the archive |
| "The first provenance graph for AI agents" | NeuroTaint's DCPG; PACE's append-only provenance graph |
| "The first three-valued taint analysis" | Three-valued semantics is standard in the graph literature |
| "Certified absence for agents" | Must be qualified by the graph-relativity of §3 |
| "Guarantees the absence of agent attacks" | An attack may not manifest as a data flow; the guarantee is about flows |
| "Sound" without the label precondition | T-3: soundness is conditional on label-assignment soundness |

---

## 9. Verdict

| Component | Grade |
|---|---|
| The security gap exists (no prior certified absence for agents) | **S-CORRECT** (contingent on THREAT-10) |
| The monitoring landscape is correctly surveyed | **S-CORRECT** |
| The index's soundness → the system's security | **S-UNSUPPORTED** — the conflation that must be fixed |
| The threat model | **S-WEAK** — missing 5 threats, one of which (T-3) is a hard precondition |
| The IFC positioning | **S-MISFRAMED** — fixable in one paragraph |
| The operational value proposition | **S-UNPROVED as written**, but **strong when framed as error asymmetry** |
| The dataset situation | **S-WEAK but improving** — TaintBench is materially better than the audit recorded |

**Security verdict: PROMISING, NEEDS REFRAMING.** The security contribution is
real and the gap is genuine. But the paper must (1) make the guarantee
graph-relative and separate index soundness from model fidelity, (2) restrict
or explicitly scope out implicit control influence, (3) state the
label-assignment precondition, (4) reframe the value proposition as error
asymmetry, and (5) position the work as *forensic* IFC rather than enforcement.

**These five corrections are all cheap and all make the paper stronger.**
That is the reviewer's clearest advice: the security framing is not the
project's problem; the *precision* of the security framing is.

---

## 10. Required corrections — checklist

1. **Make every guarantee graph-relative**; state index soundness and model
   fidelity as two separate properties. *(§3)*
2. **Scope the guarantee to explicit data flow**, or add an explicit statement
   that implicit control influence is outside it. Cite NeuroTaint's
   counterfactual-probing approach as the complementary technique. *(§3, §5.4
   T-2)*
3. **State label-assignment soundness as a hard precondition** on the whole
   guarantee. *(§5.4 T-3)*
4. **Revise the threat model**: demote "honest-but-wrong" out of it; add T-1
   (instrumentation trust), T-4 (cross-session memory — cite NeuroTaint's DCPG
   and TTP's recall collapse), T-5 (concurrency). *(§5)*
5. **Reframe as forensic, path-sensitive, certified IFC**; state explicitly
   that it does not enforce or block. *(§6)*
6. **Lead the motivation with error asymmetry**, and report a
   trusted-negative rate alongside precision/recall. *(§7)*
7. **Re-verify TaintBench as the project's first data action** — check edge
   labels, append-only-ness, and public availability; correct
   `DATASET_CATALOG.csv` accordingly. *(§4)*
8. **Add the policy-relative freshness requirement** to the algorithmic
   design (cross-link to `ALGORITHM_REVIEW.md` §2.3). *(§5.3)*
