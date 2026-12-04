# RESOLVED PROBLEMS — Phase 12

**Date:** 2026-12-04
**Purpose.** A catalogue of what the literature **has already solved** in the
space the project addresses. Its purpose is adversarial: it exists to stop the
project from (a) claiming as novel something already published, and (b) wasting
52 weeks re-deriving a known result.

**Total: 14 resolved problems**, in 5 categories. 5 of them were **explicitly
claimed as novel by the existing workspace** before the audit, and each is
recorded here with the correction required.

---

## 1. Why this document exists

The master prompt requires:

> *"Phân biệt: khoảng trống được tác giả bài báo xác nhận, khoảng trống được
> suy luận, khoảng trống chưa đủ bằng chứng, **khoảng trống đã được giải
> quyết**."*

The fourth category is where the project's own draft is weakest. Every entry
below is a place where a plausible-sounding novelty claim is **already
refuted** by verified prior art.

---

## 2. Resolved problems that the workspace currently over-claims

These five are the highest-priority corrections. Each appears in the
workspace's existing framing as if it were an open contribution.

### RP-01 — "Dynamic label-constrained reachability" is solved

**Status: RESOLVED (2022).**

**Prior art.** DLCR, *Dynamic Label-Constrained Reachability*, PVLDB 2022,
`10.14778/3529337.3529348` — full text archived at
`_tools/papers/DLCR_vldb2022.md`. Supports **insertions and deletions** on
label-constrained reachability, with a **complete** (exact) index.

**Additional support.** SEA 2025 (Bulteau et al.) covers append-only dynamic
reachability with \(O(1)\) query time. DLQ (CIKM 2021) is the DLCR system
demo.

**Required correction.** Delete any phrasing of the form *"the first dynamic
label-constrained reachability index"*, *"novel dynamic LCR"*, or equivalent.
The correct differentiator is **space**: DLCR is complete at
\(O(|V|\cdot|E|)\).

**Evidence.** CSUR 2025 survey §5.1: *"Although DLCR [23] can support dynamic
graphs, it is a complete index, and the indexing cost can be high on large
graphs."*

---

### RP-02 — "Sound absence certificates for reachability" is solved (plain, static)

**Status: RESOLVED (pre-2025).**

**Prior art.** The BFL family of partial indexes *without false negatives*,
described in the CSUR 2025 survey §5.1. These certify negatives on plain
static reachability.

**Verbatim, from the survey §5.1:**

> *"…more recently by partial indexes **without false negatives**, such as BFL
> [84]. Although both types of partial indexes may require graph traversal, the
> design of partial indexes without false negatives is generally preferable to
> those without false positives. This is because the reachability ratio in
> real-world graphs … is typically very low. As a result, most queries are
> likely to return False. Thus, partial indexes without false negatives can
> return the correct result without traversal in most cases."*

**Required correction.** The claim *"we are the first to certify absence for
reachability"* is **false**. The claim *"we are the first to certify absence
for **path-constrained, dynamic** reachability"* is the supportable one.

**Note.** The same quotation establishes the *motivation* — which the project
may cite as established, and must not re-derive as a discovery.

---

### RP-03 — "Partial reachability indexing" is solved

**Status: RESOLVED (2010 onward).**

**Prior art.** GRAIL (PVLDB 2010) introduced tree-cover partial indexes;
Landmark Indexing (SIGMOD 2017) for the label-constrained case; P2H+
(PVLDB 2020) for the hash-based space–time trade-off. The entire design space
is well populated and surveyed.

**Required correction.** Never claim novelty for "partial indexing" as a
concept. The paper's contribution is *the combination*, not the idea.

---

### RP-04 — "The design principle: prefer sound negatives because most queries answer False" is solved

**Status: RESOLVED (published in the survey).**

**Prior art.** The same CSUR §5.1 quotation as RP-02. The design principle is
**stated in the literature**, in a top-tier survey, with the empirical
justification.

**Required correction.** This is the subtlest over-claim, because the
principle is the *intellectual core* of the project's motivation and it feels
like an insight. It is not new. The paper may **cite and use** it; it may not
**claim** it.

**How to position it.** *"We adopt the design principle established by the
survey (§5.1) and study its realisation under the dynamic, label-constrained
setting that the survey identifies as an open challenge."*

---

### RP-05 — "APEX is never slower than brute force" is false as stated

**Status: RESOLVED BY REFUTATION — the claim is false, not open.**

**Analysis (audit finding F-05).** Every index has a construction cost. A
partial index that answers queries without traversal still pays
build + amortised-update cost. The statement is therefore false for all
graphs smaller than the break-even point — and in particular at the graph sizes
where the certificate first becomes useful.

**Required correction.** Replace the absolute claim with the **break-even
criterion**:

> The index is beneficial iff
> \[
> T_{\text{build}} + \sum_{t} c_{\text{update}}(t) + |Q|\cdot T_q
> < |Q|\cdot T_{\text{DFS}},
> \]
> evaluated as a function of \(|V|\), \(|E|\), the policy selectivity, and the
> query mix.

This is not a weakening for convenience; it is the scientifically correct
statement, and it is *measurable* (the `RESEARCH_FRAMEWORK.md` §18 metric
table). It also happens to be a better contribution than the original claim,
because a break-even curve is a real result and "never slower" is not.

---

## 3. Resolved problems in the graph-indexing space

### RP-06 — Append-only reachability with \(O(1)\) query time is solved

**Status: RESOLVED (2025).**

**Prior art.** Bulteau et al., *Incremental Reachability Index*, SEA 2025 —
full text archived at `_tools/papers/IncrementalReachabilityIndex_SEA2025.md`.

**Verbatim:** *"We study the reachability problem in append-only DAGs … we
combine Jagadish's static index with Felsner's online chain-decomposition
algorithm to create an incremental index: data associated with a node is
**immutable**, guaranteeing that queries are answered properly even if new nodes
are inserted while the query is processed. Its query time is **constant**."*

Theorem 3 (Dilworth) grounds the chain count at the graph width \(w(G)\);
Proposition 6 gives \(O(1)\) query; Lemma 9 gives a logarithmic deterministic
anchor-depth bound.

**Required correction.** Do not claim novelty for append-only dynamic
reachability or for constant-time queries. **Use it as a baseline** — it is
the single most dangerous comparison in the paper, and it must be implemented
and measured, not merely cited.

---

### RP-07 — Fully dynamic plain reachability is solved

**Status: RESOLVED (2013–2021).**

**Prior art.** DAGGER (Yıldırım et al., 2013) — fully dynamic; DBL (Lyu
et al., 2021) — insertion-only dynamic. Both must be baselines.

---

### RP-08 — The \(O(|V|\cdot|E|)\)-space complete index is solved

**Status: RESOLVED (2022).**

**Prior art.** DLCR, PVLDB 2022. The space bound is the entire basis of the
project's efficiency argument, so it must be stated precisely and cited.

**Implication for the paper.** The comparison table must show, side by side:
DLCR's \(O(|V||E|)\) space, SEA 2025's width-bounded complete space, and the
project's intended partial space — **with actual measured bytes per node**,
not just asymptotic notation.

---

### RP-09 — The "false positive vs. false negative" distinction in partial indexes is solved (as a distinction)

**Status: RESOLVED (survey-level).**

**Prior art.** The CSUR 2025 survey §5.1 discusses both kinds of partial index
explicitly and explains which is preferable and why. DLCR §4.1.6 makes the
same point from the label-constrained side (landmark-style indexes maintain a
false-positive-free region and therefore cannot certify absence).

**Required correction.** The gap is **not** "nobody distinguishes false
negatives from false positives" — the survey does. The narrower, supportable
gap is: *"the distinction is drawn in the survey's framing but is not
operationalised as a certificate object with invariant width in the individual
works."*

**This is the weakest of the project's nine gaps** and should be presented as a
refinement, not a discovery.

---

### RP-10 — Formal IFC for AI agents is solved (but unscalable)

**Status: RESOLVED (2025) — with an explicit scalability limitation.**

**Prior art.** Fides, `arXiv 2505.23643` — full text archived at
`_tools/papers/Fides_IFC_2505.23643.md`. Provides a formal information-flow
control framework for LLM agents. Its stated limitation is that **dependency
complexity does not scale**.

**Required correction.** Do not claim *"the first formal IFC for AI agents"*.
Position the project as the **scalability** contribution — which is a real gap
that Fides itself documents.

**This is a favourable finding.** The closest formal-IFC paper states in its
own text that it does not scale, which is exactly the problem the project
attacks. That is the strongest kind of gap evidence: a prior author naming the
limitation.

---

## 4. Resolved problems in the agent-security space

### RP-11 — Agent provenance graphs can be built

**Status: RESOLVED.**

**Prior art.** NeuroTaint (full text archived) builds a data-centric provenance
graph over agent traces with an LLM judge; PACE (full text archived) builds an
**append-only** provenance graph — the same append-only model the project
adopts.

**Implication.** The project must **cite these as the supply side** of the
pipeline, and must **not** claim to invent the provenance-graph construction
for agents. Its claim is about the *query engine* over such a graph.

---

### RP-12 — Runtime tool-use enforcement for agents is solved (as an enforcement mechanism)

**Status: RESOLVED — by several papers in the archive.**

**Prior art.** AgentSpec, CaMeL, Progent, VeriGuard, AgentGuard, AgentArmor
(all with full-text archives in `_tools/papers/`). These provide runtime
enforcement, capability control, privilege control, or guard mechanisms.

**Required correction.** The project must not claim novelty for "runtime
monitoring of AI agents". Its claim is the *certified-absence guarantee* and
the *index* — properties none of these provides.

---

### RP-13 — Prompt-injection and agent-safety benchmarks exist

**Status: RESOLVED.**

**Prior art.** AgentDojo (MIT, verified accessible), τ-bench, SWE-bench,
MCP-Universe, ToolBench, plus the broader corpus.

**Implication.** These are **not** provenance datasets (see
`../06_DATASET_AUDIT/DATASET_FEASIBILITY.md` §3), and they are usable as
instrumentation inputs. They do not close GAP-05.

---

### RP-14 — Static code taint analysis and IFC baselines are solved

**Status: RESOLVED.**

**Prior art.** The static program-analysis lineage (Denning 1976 → Myers–Liskov
1997 → Schneider 2000) and the code-taint datasets (InterCode/CodeQL,
Arista). These establish the *conceptual* baseline for information-flow
guarantees and must be cited when framing the security contribution.

**Implication.** The project's novelty is not "information flow control for
agents" but "a **scalable, certifying** index for the dynamic, path-sensitive,
provenance-graph instance of it".

---

## 5. Consolidated view — what remains after subtracting everything solved

| The project may claim | The project may **not** claim |
|---|---|
| The *combination* is unoccupied in the surveyed corpus | Any individual ingredient is new |
| Sound negatives under **dynamic + label-constrained** conditions | Sound negatives per se (BFL) |
| A **certified** FALSE with a three-valued outcome | Three-valued semantics per se (FMR / bounded-visit) |
| An index for **append-only** agent provenance | Append-only dynamic reachability (SEA 2025) |
| An **evaluation methodology** (CAR, soundness rate, break-even, harness) | Evaluation of agents per se |
| A **characterisation** of when sound-partiality is possible | The existence of partial indexes |
| The **scalability** gap left open by Fides | Formal IFC for agents (Fides) |
| A **synthetic labelled-DAG generator** as a reusable artefact | The existence of agent benchmarks |

---

## 6. The eight corrections this document forces

| # | Correction | Where it lands |
|---|---|---|
| 1 | Remove "first dynamic label-constrained reachability index" | `FINAL_RESEARCH_FRAMEWORK.md` §7; proposal outline §2 |
| 2 | Remove "first sound absence certificates for reachability" | Same |
| 3 | Remove "first partial reachability index" | Same |
| 4 | Cite the survey's design principle as established, not as a discovery | Proposal outline §2.3, §3 |
| 5 | Replace P8 ("never slower than brute force") with the break-even criterion | `FINAL_RESEARCH_FRAMEWORK.md` §20; `SUCCESS_CRITERIA.md` |
| 6 | Reposition against Fides as *scalability*, not as "first formal IFC" | Proposal outline §3.5 |
| 7 | Present NeuroTaint/PACE as the provenance supply side | Proposal outline §3.5 |
| 8 | Narrow the false-negative/false-positive gap to the certificate formalism | `OPEN_PROBLEMS.md` GAP-09 |

**All eight corrections are already reflected in the audit's own documents.**
The remaining risk is in the *older* workspace files, which this audit
preserves rather than rewrites — the corrections live here as the authority
for the proposal.

---

## 7. Final statement

**14 resolved problems.** 5 of them refuted claims the workspace was making.
The project's defensible novelty is a **conjunction** of solved ingredients —
which is exactly the kind of novelty that is real, checkable, and hard to
contest, provided the paper is written to that standard.

**A note of caution.** The fact that every individual ingredient is solved is
*why* the audit was necessary. A reader who had only the original 47-reference
list would have believed five of the five over-claims above. The systematic
protocol found 7 further directly relevant papers and refuted 5 novelty claims
— which is the strongest available justification for the effort spent here.
