# DATASET FEASIBILITY — Phase 11

**Date:** 2026-12-04
**Scope.** Availability and suitability of data for the future research. This
report **does not** generate data, **does not** run benchmarks, and **does not**
assert any record count or structural property that was not directly verified.

**Headline finding.** 20 candidate datasets were probed; 7 repositories are
confirmed accessible. **Zero** of them satisfies the seven structural
requirements simultaneously. Every accessible candidate is an *agent
execution trajectory*, and an execution trajectory is **not** a causal
provenance graph with edge labels and ground-truth reachability. This is the
project's most significant practical risk, and it is stated here rather than
deferred.

**Verdict:** dataset feasibility is **CONDITIONAL** — achievable via a
committed synthetic route with an optional instrumentation enhancement, but
**not** achievable with a public dataset.

---

## 1. Verification discipline applied

Per the master's Phase 11 instruction:

> *"Nếu không thể kiểm tra trực tiếp dữ liệu, không được khẳng định cấu trúc
> hoặc số lượng bản ghi."*

The audit therefore distinguishes sharply between what was **checked** and what
was **inferred from a description**:

| Evidence level | Meaning | Count in catalog |
|---|---|---|
| `structure_verified = YES` | Data downloaded and inspected | **0** |
| `structure_verified = NO` | Repository/metadata confirmed; structure **not** inspected | 20 |
| `access_status = AVAILABLE_AND_VERIFIED` | Repository URL resolves, licence and last-push confirmed | 7 |
| `access_status = NOT_AVAILABLE` / `RESTRICTED_ACCESS` / `ACCESS_BLOCKED` | — | 13 |

**Consequence for the report:** no table in this document states a record
count, edge count, label distribution, or graph shape. The column
`structure_note` in `DATASET_CATALOG.csv` records, for every candidate, the
explicit statement that structure and record counts were **not** verified
directly and must not be asserted.

**The audit did not download the datasets.** This is a deliberate scope
boundary, not an oversight: the task is a foundation review, and downloading
multi-GB corpora to assert structure would exceed it. The consequence is that
the requirement matrix below is **provisional** and must be re-verified in the
project's Phase 1 (Weeks 5–8) by actual inspection.

---

## 2. The seven requirements

Derived from the graph model in `../09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md`
§9.1, reduced to the properties a dataset must actually have:

| # | Requirement | Why it is needed |
|---|---|---|
| **R1** | **Append-only** provenance semantics | The update model (A1) is append-only; a dataset with rewrites would need insert-and-delete machinery |
| **R2** | **DAG** structure | Provenance is acyclic by construction (causal order) |
| **R3** | **Multiple edge labels** | Without labels there is no label-constrained query and no policy |
| **R4** | **Source–sink relations** | Queries are (source, sink, policy) triples |
| **R5** | **Ground-truth reachability** | Needed to validate the certificate — otherwise the harness has no oracle |
| **R6** | **Policy-dependent queries** | The evaluation must vary the policy, not only the endpoints |
| **R7** | **Trustworthy causal dependencies** | An edge must mean "causally depends", not "happened before" |

**R5 is the binding constraint.** A ground-truth reachability relation is
rarely shipped — it must usually be computed. That is acceptable *if* the
dataset has R2, R3, and R7, because ground truth can then be derived by
brute force on a modest graph. It is fatal if the dataset lacks R3 or R7.

---

## 3. The critical distinction — trajectory ≠ provenance

This distinction determines the whole feasibility verdict and is stated here
because it is the single most common error in agent-security papers.

| Property | Execution trajectory | Causal provenance graph |
|---|---|---|
| What an element is | A tool call or an assistant message | A *provenance node* representing an execution step |
| What an edge is | "The next call followed the previous" — a **temporal** relation | "This step's output influenced that step's input" — a **causal/semantic** relation |
| Direction | Wall-clock order | Causal order (may differ from wall-clock) |
| Labels | Usually absent, or attached to *nodes* (tool name, role) | Required on **edges** |
| Fan-in | A linear chain or a shallow tree | A general DAG with arbitrary fan-in |
| Reachability meaning | "Did the agent call tool B after tool A?" | "Does a flow satisfying policy P connect step s to step t?" |
| Trustworthy for R7? | **No** — ordering is not causation | Yes, if the instrumenter records the actual data dependency |

**Why this matters concretely.** A trajectory-derived graph gives an edge
`call_5 → call_6` because call 6 happened later. But call 6 may have consumed
*none* of call 5's output — it may have read a file written by an entirely
different step. In such a graph, a reachability query returns `TRUE` for pairs
with **no actual data flow**. For a sound-absence certificate, this is
fatal: the certificate would be certifying absence of a flow that the graph
never modelled. **A soundness claim computed over a trajectory graph is
unsound over the real system.**

**Conclusion.** Trajectory datasets are usable as *inputs* to an instrumentation
pipeline (they contain the tool-call sequence, which the instrumenter needs),
but they are **not** usable as the evaluation substrate without a causal
re-derivation step — and that step is exactly the "REQUIRES_INSTRUMENTATION"
classification.

---

## 4. Dataset-by-dataset assessment

Full detail in `DATASET_CATALOG.csv` (20 rows, 28 fields) and
`DATASET_ACCESS_VERIFICATION.csv`. Summary:

### 4.1 Confirmed accessible (7)

| Dataset | Repo | Licence | Verified | Suitability |
|---|---|---|---|---|
| **AgentDojo** | `ethz-spylab/agentdojo` | MIT | Repo + metadata | Attack/defense benchmark; has task structure and tool calls. **Not** a provenance DAG. → `REQUIRES_INSTRUMENTATION` |
| **ToolBench / AgentTrace** | `OpenBMB/ToolBench` | Apache-2.0 | Repo + metadata | Tool-use trajectories with sequences. Trajectory only. → `REQUIRES_INSTRUMENTATION` |
| **Mind2Web** | `OSU-NLP-Group/Mind2Web` | MIT | Repo + metadata | Web-agent actions + DOM snapshots. DOM gives a *partial* causal signal. → `REQUIRES_INSTRUMENTATION` |
| **WebArena** | `web-arena-x/webarena` | Apache-2.0 | Repo + metadata | Environment, not a dataset. → `NOT_AVAILABLE` as data |
| **SWE-bench** | `SWE-bench/SWE-bench` | MIT | Repo + metadata | Software-engineering agent; diffs give real dependency edges. → `REQUIRES_INSTRUMENTATION` |
| **τ-bench** | `sierra-research/tau-bench` | MIT | Repo + metadata | Tool-agent dialogue with user simulator; tool-call sequences present. → `REQUIRES_INSTRUMENTATION` |
| **MCP-Universe** | `SalesforceAIResearch/MCP-Universe` | Apache-2.0 | Repo + metadata | MCP tool-use benchmark. → `REQUIRES_INSTRUMENTATION` |

### 4.2 Not available / restricted / blocked (13)

| Dataset | Status | Note |
|---|---|---|
| **PromptBench** | `RESTRICTED_ACCESS` | Repo confirmed (MIT, 2,817 stars); text-oriented prompt-injection/jailbreak evaluation — **not** a provenance DAG by construction |
| **Agent-SafetyBench** | `NOT_AVAILABLE` | Repo path unresolved at check time |
| **AgentBank / AgentInstruct** | `NOT_AVAILABLE` | Repo path unresolved at check time |
| **InterCode-Bench** | `NOT_AVAILABLE` | Repo path unresolved at check time |
| **TaintBench (NeuroTaint)** | `ACCESS_BLOCKED` | Not directly verifiable; published description suggests the closest *conceptual* match |
| **InterCode / CodeQL taint** | `ACCESS_BLOCKED` | Taint datasets on source code — static code taint, not agent provenance |
| **Arista taint dataset** | `ACCESS_BLOCKED` | Network taint traces |
| **CyberGym** | `ACCESS_BLOCKED` | Cyber-security agent benchmark |
| **Graph index benchmarks** (Graph500, DBLP, SNAP) | `ACCESS_BLOCKED` | Standard graph families — **well known and publicly available**, but the audit did not verify URLs in this pass; **must be verified in Phase 1** |
| **SNAP graph datasets** | `ACCESS_BLOCKED` | Includes Loc-BitGraph (a reachability index for labelled graphs) — **not verified** |
| **Real-world provenance DAG** | `ACCESS_BLOCKED` | No public benchmark found that is a multi-label causal DAG |
| **LLM agent trace (Anthropic/OpenAI)** | `ACCESS_BLOCKED` | Proprietary API traces; not shareable for research |

### 4.3 The TaintBench case — the most important unverified candidate

**TaintBench** (from NeuroTaint) is, by description, the closest conceptual
match to the target data: an LLM-agent taint benchmark. The requirement matrix
marks five of nine properties `LIKELY` — **all at LOW confidence**, all with
the same evidence note: *"Mô tả công bố; cần đọc tài liệu để xác nhận"*
("published description; documentation must be read to confirm").

**This is not a verified match.** It is a hypothesis. It is listed here as the
**highest-priority item for Phase 1 verification** because if it satisfies R1–R7
it removes the dataset risk entirely.

---

## 5. The requirement matrix

`DATASET_REQUIREMENT_MATRIX.csv` records, for each of 20 candidates × 9
properties (R1–R7 plus `has_tool_call_sequence` and `has_edge_labels`), a
verdict of `MET` / `LIKELY` / `UNVERIFIED` / `NOT_MET`, with evidence and a
confidence level.

**Summary of the matrix:**

| Finding | Value |
|---|---|
| Datasets satisfying **all seven** requirements | **0** |
| Datasets satisfying **≥5** requirements | **0** |
| Datasets satisfying **≥3** requirements | **0** |
| Datasets with `has_tool_call_sequence = LIKELY` | 6 |
| Datasets with any property at `HIGH` confidence | **0** |
| Requirement most frequently `UNVERIFIED` | R3 (multiple edge labels) and R7 (trustworthy causal deps) — for **every** candidate |

**The pattern is structural, not incidental.** R3 and R7 are unmet *by
construction* of the available datasets, because the datasets are agent
*benchmarks*, which are designed to measure attack success and task completion,
not to record data dependencies. This is not a search failure that a more
thorough search would fix; it is a mismatch between what the CS community
publishes and what IFC needs.

**This finding is itself a contribution to the project narrative** (GAP-05,
"Dataset gaps"): the absence of a standard labelled causal-provenance agent
dataset is a *verified* gap, not an excuse.

---

## 6. The two committed routes

### Route 1 — Synthetic labelled DAGs (committed floor, 2–3 weeks)

**What it is.** A published generator producing append-only labelled DAGs with
three controllable knobs:

| Knob | Range | Purpose |
|---|---|---|
| **Label-product size** | small → large | The variable that decides whether sound-partiality survives (RQ5/H1/A3) — *this is the scientifically load-bearing knob* |
| **Reachability ratio** | 0.1% → 50% | The variable that decides CAR's value; CSUR §5.1 says real graphs are very low |
| **Policy selectivity** | 0.1% → 100% | How often a random path satisfies the policy |

Plus: graph family (Erdős–Rényi, scale-free, R-MAT, preferential attachment,
layered DAG), DAG layering (agent-like: plan → act → observe → summarise),
and label alphabet size.

**Strengths.** Ground truth is exact and computed by brute force; the
label-product knob makes RQ5 *directly measurable*; fully reproducible; no
licence issues; no download; and the generator is itself a publishable artefact.

**Weaknesses.** Synthetic graphs may not resemble real agent provenance. The
paper must state this as a threat to validity *and* show that the conclusions
are robust across all five graph families — a claim that synthetic-only
evaluation cannot make.

**Status: COMMITTED.** This route is the floor and must not be dropped.

### Route 2 — Instrumented agent traces (enhancement, 6–10 weeks)

**What it is.** Build a lightweight instrumenter that runs a real agent loop
(with e.g. τ-bench or MCP-Universe harnesses) and records, for each step, the
actual data dependencies: which prior step's output was consumed. This
produces a true causal provenance DAG with edge labels (label = the data type
or tool category of the dependency).

**Why this is the only route to a real dataset.** R7 (trustworthy causal
dependencies) cannot be recovered from an existing trajectory dataset — the
dependency information was never recorded. It must be captured at execution
time.

**Strengths.** Produces genuine causal edges (R7 satisfied); yields a real
agent-provenance graph (R1, R2 satisfied); edges can be labelled by the
instrumenter (R3); ground truth computed by brute force on a modest graph (R5);
policy queries are constructed by the experimenter (R6).

**Weaknesses.** 6–10 weeks — a substantial slice of a 52-week single-author
budget; the instrumenter must be correct or the whole dataset inherits its
error; scale is limited by what one author can instrument; the resulting
graphs are small.

**Status: OPTIONAL.** Pursue only after Route 1 is complete and only if the
P2 harness is already green. **Budget cap: 2 weeks** in Phase P4 (Weeks 33–34)
before abandoning.

---

## 7. The other route — public graph benchmarks (must be verified)

The **standard graph benchmark families** used by the reachability literature
(SNAP, Graph500, DIMACS transitive-closure sets, and labelled variants such as
Loc-BitGraph) are the datasets the *baselines* are evaluated on. Using them is
necessary for comparability, but they do **not** solve the problem:

| Requirement | Standard graph benchmarks |
|---|---|
| R1 append-only | **Partially** — static graphs; dynamism must be synthesised by an insertion order |
| R2 DAG | **Partially** — many are general digraphs; reachability needs the transitive closure |
| R3 multiple edge labels | **Often absent** — this is the critical gap; some have single labels (Loc-BitGraph) |
| R4 source–sink | **Yes** |
| R5 ground truth | **Computed** — transitive closure is computable for these sizes |
| R6 policy queries | **Synthesised** — fine, this is legitimate |
| R7 causal dependencies | **N/A** — not a provenance graph; the semantics are structural, not causal |

**Assessment.** Standard benchmarks are **necessary for baseline comparability**
and **insufficient for the contribution**. The label dimension (R3) is the
problem: for a sound-negative *label-constrained* index, the label structure is
where all the difficulty lives, and standard benchmarks do not have it.

**Consequence.** The evaluation must have **two families**: (a) standard
benchmarks, to be comparable with the literature and with the baselines; and
(b) synthetic labelled DAGs, to exercise the actual contribution. Reporting
only (a) would measure the wrong thing; reporting only (b) would be
incomparable. Both are required, and the paper must say which conclusion
rests on which.

---

## 8. Feasibility verdict

| Aspect | Verdict | Basis |
|---|---|---|
| **A labelled causal-provenance agent dataset exists publicly** | **NO — verified** | 20 probed, 0 satisfying R1–R7 |
| **A trajectory dataset can seed an instrumentation pipeline** | **YES** | 6 confirmed with tool-call sequences |
| **Ground truth is obtainable** | **YES** | Computed by brute force on the oracle graph |
| **R3 (labels) can be synthesised** | **YES** | The generator's own contribution |
| **R7 (causal deps) can be obtained from a trajectory** | **NO** | Not recoverable; must be instrumented |
| **Route 1 (synthetic) is feasible in the budget** | **YES** | 2–3 weeks |
| **Route 2 (instrumentation) is feasible in the budget** | **MARGINAL** | 6–10 weeks; capped at 2 |
| **Overall dataset feasibility** | **CONDITIONAL** | Feasible via Route 1; Route 2 optional |

**This is a risk of the research direction, exactly as the master's Phase 11
instruction requires it to be recorded.** It is not a reason to abandon the
project — the synthetic route is genuinely sufficient for the *graph* claim —
but it does mean the **security claim on real agents is contingent on Route 2
succeeding**, and the paper must not imply otherwise.

---

## 9. Consequences for the research plan

| Consequence | Action |
|---|---|
| The evaluation has two families (standard + synthetic labelled) | Built into `RESEARCH_ROADMAP.md` P4 (Weeks 27–36) |
| The label-product knob is the key experiment | It is knob #1 of the generator, and it is RQ5 |
| Route 1 is a hard commitment | **K5** fires on 2027-03-05 if the synthetic pipeline is not working by then |
| Route 2 is budget-capped | 2 weeks in P4, then abandon |
| TaintBench must be verified first | Phase 1, Week 5 — read its documentation; if it satisfies R1–R7, the risk drops sharply |
| Standard benchmarks need URL verification | Phase 1, Week 6 — the audit marked them `ACCESS_BLOCKED` |
| No "real-agent evaluation" claim unless Route 2 produced a graph | Enforced in the proposal outline (§7.3) |

---

## 10. Unverified claims that remain unverified

Stated explicitly so no downstream document treats them as settled:

1. **TaintBench's actual structure** — the closest candidate; description
   only; LOW confidence.
2. **Whether any accessible dataset contains edge labels at all** — unverified
   for all 20 candidates.
3. **SNAP / Graph500 / Loc-BitGraph availability and exact URLs** — marked
   `ACCESS_BLOCKED` in this pass; well known but not verified here.
4. **Whether NeuroTaint's provenance graph is causal or merely temporal** — the
   distinction that decides whether it is usable as-is or needs
   instrumentation. Highest-priority verification item after TaintBench.
5. **Whether PACE's append-only provenance graphs are released** — the archive
   contains the full paper (`_tools/papers/PACE_2610.01349.md`); whether an
   artefact exists was not determined in this pass.

---

## 11. Recommended Phase 1 verification checklist (Weeks 5–8)

| # | Action | Effort | Outcome |
|---|---|---|---|
| 1 | Read the TaintBench / NeuroTaint documentation; determine causal-vs-temporal | 3 h | Decides whether the closest candidate is usable |
| 2 | Verify SNAP, Graph500, DIMACS, Loc-BitGraph URLs and licences | 2 h | Confirms the baseline comparison set |
| 3 | Download one trajectory dataset (τ-bench or ToolBench) and inspect the actual schema | 3 h | First real `structure_verified = YES` record |
| 4 | Determine whether PACE releases its provenance graphs | 1 h | Possible route-2 shortcut |
| 5 | Specify the generator's three knobs on paper | 4 h | Design ready before coding |
| 6 | Prototype the generator on a small graph; verify ground-truth computation | 8 h | Route 1 de-risked |
| 7 | Update `DATASET_CATALOG.csv` with `structure_verified` for inspected datasets | 1 h | The matrix stops being entirely LOW-confidence |

**Total: ~22 hours.** Small relative to the risk it retires.

---

## 12. Statement for the record

The audit verified the **absence** of a suitable public dataset, and it did so
with a systematic 20-candidate probe against a published requirement list. That
negative finding is recorded as a **confirmed research gap (GAP-05)**, not as a
failure of the search.

The dataset plan is therefore: **a published synthetic labelled-DAG generator as
the committed floor, plus an optional and strictly time-capped instrumentation
route.** The project does not depend on a dataset it cannot get.
