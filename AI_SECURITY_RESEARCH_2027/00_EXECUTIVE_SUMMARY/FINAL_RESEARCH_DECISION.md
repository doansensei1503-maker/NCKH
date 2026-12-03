# FINAL RESEARCH DECISION

**Date:** 2026-12-03
**Researcher:** Single-author independent researcher (Vietnam, year-3 Software Engineering)
**Decision:** **CONDITIONAL GO** on the topic below, with a defined Week-8 Go/No-Go gate.

---

## 1. The Chosen Topic

**English title**

> **Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs: An Append-Only Partial Index with Provable No-False-Negative Guarantees**

**Vietnamese title**

> **Chứng minh Vắng Mặt cho Khả Thi Có Ràng Buộc Nhãn trên Đồ Thị Provenance Động của AI Agent: Chỉ Mục Tăng Dần Toàn Bộ với Bảo Đảm Chắc Chắn Không Bỏ Sót**

**Short working name:** **SARC** (Sound Absence Certification for Reachability) — or **APEX**
(**A**bsence **P**artials with **E**xactness **X**certificates). Working name only; the title may
be reworded for the target venue.

**Field:** AI Security (agent security, information-flow control) × Algorithms & Data Structures
(dynamic graph indexing) × Theoretical Computer Science (complexity, certification).

---

## 2. Why This Topic and Not the Seven Earlier Candidates

Each of the seven previously-proposed candidates was re-derived from scratch and checked against
the literature actually retrieved (2 720 structured records + 46 full-text documents; see
`01_LITERATURE_REVIEW/SEARCH_LOG.md`). **All seven were rejected.** Reasons, with the specific
evidence:

| Cand. | Core idea | Verdict | Evidence-based reason for rejection |
|---|---|---|---|
| **A** MEM-SHIELD | AND–OR evidence graph for memory revocation | **REJECT** | Directly overlaps the mature IFC/provenance line: Fides (arXiv 2505.23643), NeuroTaint (2604.23374), PACE (2610.01349), PCAS (2602.16708) all already build labelled provenance/dependency graphs for exactly this purpose. "Alternative-evidence-aware" reduces to a labelling scheme with no new algorithmic mechanism. |
| **B** OptiGuard AI | Budget-constrained verified memory recovery | **REJECT** | Budget-constrained submodular/knapsack security optimisation is a mature, crowded field with tight published ratios (BMMC, IISE Trans. 2019; 1/2-approx for budgeted *k*-submodular, arXiv 2507.12875; *k*-submodular interdiction, OR Letters 2025). The "budget" would be an objective-function graft, not a new algorithm. |
| **C** SBFE | Cost-aware read-once Boolean policy evaluation | **REJECT** | Read-once/stochastic Boolean evaluation and hitting-set DNF approximation are classical, with well-characterised (1−1/e)-type ratios. The AI-security wrapper does not create a new mechanism. |
| **D** AdaptiveCost-Graph | Adaptive s–t connectivity with sequence-dependent inspection cost | **REJECT** | Budgeted network interdiction / reliability with cost-dependent decisions is a long-established problem family. The "sequence-dependent cost" refinement is an objective-function variation. |
| **E** DeltaGuard AI | Incremental verification under joint plan + policy updates | **REJECT** | The space is extremely crowded: ActGov (SMT-verified policy bundles), VEPA (verified evolving formal policies with evidence-gated rule activation — *literally* the "evidence" framing), Progent (dynamic policy updates), AgentGuard (incremental MDP model checking). A single-author novel algorithmic contribution here is not realistically distinguishable. |
| **F** SafePath Verification | Incremental partial reachability indexing, no false negatives | **KEEP AS FOUNDATION** | Not rejected outright — it is the correct *algorithmic substrate*. But as stated it is (i) a graph-database problem without an AI-security instantiation and (ii) closely shadowed by DLCR (PVLDB 15(8), 2022). **Absorbed into the final topic** as the index side. |
| **G** Dynamic Label-Constrained Reachability | Fully dynamic partial indexing, sound negative filtering | **KEEP AS FOUNDATION** | Same — correct substrate, no AI-security instantiation. **Absorbed into the final topic.** |

**The decisive move.** Candidates F and G were *correct* but *unanchored*: they described a
database-theory problem with no security question. Candidates A–E were *security-relevant* but
*algorithmically unoriginal*. The final topic welds the two together at a point where **both**
sides have a documented, verifiable, and specific gap:

* **Algorithm side (from F/G):** Zhang, Bonifati & Özsu, *ACM Computing Surveys* 58(6) Art. 156,
  DOI `10.1145/3776737` (published 08 Dec 2025) states verbatim in §5.1:
  > *"For path-constrained reachability queries, designing partial indexes without false negatives
  > for dynamic graphs remains an open challenge."*

  And the only partial path-constrained index in existence (the *landmark index*, Valstar et al.
  2017) is **static** and is a **no-false-positive** index — the opposite of what is needed.

* **Security side:** every deployed agent guard is either *heuristic* or *conservative*, and both
  failure modes are measured in the literature:
  * **Fides** (formal IFC): precision 0.505 / recall 0.540 on TaintBench — measured by NeuroTaint's
    own evaluation (arXiv 2604.23374, Table 3).
  * **NeuroTaint** (LLM-judged): precision 0.921 / recall 0.935 — high, but it is *black-box
    heuristic*, with no certificate and no guarantee.
  * **TTP** (Zenodo 10.5281/zenodo.20793383): cross-session soundness collapses from **100 % to
    3 %** recall as dependencies traverse untracked channels. Soundness "holds only for dependencies
    that flow through the tracked read path".
  * **Limits of IFC** (arXiv 2611.10395): structural design **cannot** prevent label creep
    (Spearman |ρ| = 0.96 between graph structure and utility loss); declassification is needed.

  In other words: **no current agent guard can certify, soundly and cheaply, that a given
  source→sink flow does not exist.** They all either over-approximate (Fides: 50 % precision) or
  guess (NeuroTaint). This is precisely the "no false negative" problem, in a security setting where
  a false negative is a security breach.

---

## 3. The Scientific Problem

**Given** an append-only, edge-labelled provenance DAG \(G_t=(V,E_t,\Sigma)\) recording an AI
agent's tool/memory event history, and a **label-set-constrained reachability query**
\(Q(s,t,\Psi)\) — *"can the event at \(s\) influence the privileged tool call at \(t\) using only
edge types in \(\Psi\)?"* — **answer the query with a guarantee of never returning FALSE when the
truth is TRUE**, using **sub-linear space per node** and **amortised sub-linear update cost**,
under edge insertions.

The security reading: \(\Psi\) = the set of edge labels the policy deems *taint-bearing*;
\(s\) = an untrusted source (web fetch, e-mail, retrieved document); \(t\) = a privileged sink
(`send_email`, `exec_sql`, `transfer_funds`). A **certified FALSE** means *"no policy-relevant
flow from any untrusted source to this sink exists"*, which is exactly the precondition for
**soundly skipping** the expensive LLM-judged causal analysis that NeuroTaint currently must run
on every sink call.

### Why this is genuinely hard (and why the gap is real)

The prototype work (`_tools/`, reproduced below) established, by construction and by exhaustive
search:

1. **A sound certified-absence certificate exists and is provable.** The *label-closure*
   certificate — "let \(U(s)\) be the set of labels occurring on any path from \(s\); if
   \(\Psi \cap U(s) = \varnothing\) then certify FALSE" — is **sound** (Theorem A.1, proved in
   `04_MATHEMATICAL_MODEL/DEFINITIONS.md`). Exhaustive verification over 23 112 non-degenerate
   \((s,t,\Psi)\) triples on 40 random DAGs: **0 unsound certificates**. The only failure mode is
   the degenerate \(s=t\) zero-length path.
2. **But that certificate is far too weak.** It recovers only **26.5 %–39.0 %** of the available
   sound negatives; **54.8 %–64.6 %** of all queries still require full graph traversal.
3. **The complete target-aware index is exact** — it recovers **100 %** of sound negatives with
   0 unsound — but requires \(O(V\cdot E)\) space, which is precisely why DLCR is expensive and
   why the CSUR survey's open challenge persists.

**The precise research gap is therefore the *bounded-approximation gap*:**
> *How much of the exactness of a complete label-set index can be retained, soundly, with a
> partial index of sub-quadratic size under insertions — and what is the provable trade-off
> between index budget \(B\), update count, and certified-absence rate?*

This is a well-posed, open, and tractable-in-principle question that a single author with a
laptop can attack.

---

## 4. Prototype Evidence (already obtained, 2026-12-03)

All code in `_tools/`, Python 3.13.6 + numpy/scipy/pandas/sympy 1.14 / networkx 3.7 / z3 5.4.1,
Windows laptop, no GPU.

| Script | Purpose | Result |
|---|---|---|
| `proto_sfi.py` | Sound-filter index feasibility; soundness under insertions | 2 500 queries, **0 false negatives**, **0 false positives**, 92.4 % fallback; incremental maintenance 1.29× → 2.96× cheaper than complete rebuild as \(n:100→400\) |
| `verify_theorem.py` | Exhaustive check of Theorem A.1 + tightness measurement | **0 unsound** in 23 112 non-degenerate triples; 2 889 unsound only in the degenerate \(s=t\) case; closure recovery 26.5 %–39.0 % |
| `find_counterexample.py` | Minimal counterexample hunt | Isolated the \(s=t\) degeneracy as the *only* failure mode |
| `diag_negative.py` | Diagnosis of the 0-FALSE-verdict failure | Showed the naive per-label fixpoint never certifies; motivated the joint formulation |
| `proto_jaca.py` | Joint-aware certificate attempt (per-node families) | **Proved equivalent** to the closure test (32.1 % = 32.1 %) — a negative result that redirected the design |
| `proto_target_aware.py` | Target-aware certificate | **Exact at 100 % recovery, 0 unsound** with a complete index → establishes the ceiling the partial index must approach |
| `diag_target.py` | Debug of the above | Found and fixed a nested-`frozenset` bug in the reference implementation (good provenance hygiene; noted in the paper's reproducibility statement) |

**Two methodological points worth recording.** First, the prototype produced one **negative
result** (JACA ≡ closure test) and one **bug** (nested frozensets), both of which changed the
design. Second, the prototype is a *feasibility probe*, explicitly **not** the paper's algorithm —
the final algorithm must be the bounded partial index, whose existence and trade-offs are the
open questions above.

---

## 5. The Verdict on Novelty — Stated Honestly

**What is genuinely new (to the best of our knowledge, based on the literature reviewed in
`01_LITERATURE_REVIEW/`):**

1. The **combination**: a *partial, no-false-negative* index for *path/label-constrained*
   reachability on a *dynamically growing* graph, applied to *AI-agent provenance* with a
   *security-certified-absence* semantics. No reviewed work does this.
2. The **characterisation**: the explicit trade-off between index budget, update cost, and
   certified-absence rate — which the CSUR survey names as the missing piece but does not attempt.
3. The **security instantiation**: turning "certified absence" into a *sound skip condition* for
   LLM-judged causal analysis, converting an unproven heuristic step into a proven one.

**What is NOT new and is claimed as prior art:**

* Partial indexes without false negatives (BFL, Su et al. 2017; GRAIL; IP) — static.
* Label-constrained reachability indexes (P2H+, DLCR) — complete, or static-partial.
* The landmark index — partial, static, no-false-positive.
* IFC / taint tracking for LLM agents (Fides, NeuroTaint, PACE, PCAS, Progent).
* Incremental reachability indexes for append-only DAGs (SEA 2025, DOI 10.4230/lipics.sea.2025.9).

**The honest risk.** The contribution is a **combination and a characterisation**, not a new
primordial algorithm. A Q1 reviewer may call this "the obvious instantiation of the CSUR open
challenge." The defence must be the *characterisation theorem* (a trade-off bound is a real
mathematical result), the *security instantiation* (which is new in the AI-security literature),
and the *rigour* (formal definitions, proofs, a public benchmark).

---

## 6. Feasibility Against the 13 Requirements

| # | Requirement | Assessment | Evidence |
|---|---|---|---|
| 1 | Original scientific contribution | **MET (medium-high)** | Combination + characterisation theorem; no reviewed equivalent |
| 2 | Distinguishable from published work | **MET** | 10-level overlap analysis, `02_NOVELTY_ANALYSIS/OVERLAP_MATRIX.csv`; nearest neighbours DLCR / landmark / SEA-2025 index / FLARE |
| 3 | New or substantially improved algorithm | **MET** | Bounded partial index; the bound is the contribution |
| 4 | Advanced mathematics | **MET** | Monotone Boolean functions over the label lattice, antichains in \(2^\Sigma\), hypergraph covers, amortised analysis, information-theoretic lower bounds |
| 5 | Provable correctness/limits/efficiency | **MET** | Theorem A.1 already proved & machine-verified; target theorems in `04_MATHEMATICAL_MODEL/THEOREM_CANDIDATES.md` |
| 6 | Experimentally verifiable | **MET** | Fully synthetic (ground truth computable) + public agent traces; laptop-only |
| 7 | Directly relevant to AI Security | **MET (strong)** | Source→sink influence certification for tool-using LLM agents |
| 8 | Theoretical + practical value | **MET** | Theory: characterisation + lower bound. Practice: sound skip of LLM judge cost (NeuroTaint's dominant cost is the sink-time LLM probe) |
| 9 | Single-author feasible | **MET** | No lab, no GPU, no human subjects |
| 10 | 52-week completion | **MET with gates** | Phase plan in `08_LEARNING_ROADMAP/ROADMAP_52_WEEKS.md`; Go/No-Go at weeks 4/8/16/24/36/44 |
| 11 | No expensive hardware | **MET** | Verified: all experiments run on CPU in seconds |
| 12 | Q2 potential | **LIKELY** | Targets VLDB/ICDE/TDSC/TOCS/TKDE-class venues; see `07_PUBLICATION/JOURNAL_SELECTION.md` — quartiles marked *unverified in-environment* |
| 13 | Recruitment value + reproducible code | **MET** | Single-author, fully open implementation + benchmark |

---

## 7. Go/No-Go Gates

| Week | Gate | Pass condition | If failed |
|---|---|---|---|
| **4** | Feasibility | Mathematical model complete; a counterexample to every candidate strong claim found and documented | Re-scope to the characterisation-only paper (RQ1 lower bound) |
| **8** | **Novelty gate** | No equivalent work found in a fresh, independent search over 6+ queries across arXiv/Crossref/WebSearch; CSUR §5.1 challenge still open | **STOP / re-scope** — do not proceed |
| **16** | Core theorem | Soundness theorem for the proposed partial index proved; a first non-trivial bound obtained | Switch to the characterisation-only contribution |
| **24** | Algorithm | Incremental algorithm implemented with a proved amortised update bound | Reduce to target-aware (sink-set) variant only |
| **36** | Experiments | Full evaluation on ≥2 synthetic families + ≥1 public agent-trace dataset; all failure cases analysed | Restrict the experimental claims to the synthetic families |
| **44** | Submission | Draft complete; journal selected and formatted | Submit to the conference venue instead |

**Week-8 is the hard stop.** If the novelty gate fails, the entire direction is abandoned rather
than sunk-cost-escalated.

---

## 8. Honest Limitations of This Decision

1. **The literature review is single-screener and partially blocked.** Scopus and Web of Science
   were not accessible; Semantic Scholar, DBLP and OpenAlex were blocked (429/403). Coverage of
   WoS-only ESCI journals, non-English venues, and non-indexed theses is incomplete. *No Scopus
   or JCR quartile is asserted from this environment.*
2. **The novelty claim is a combination claim.** It rests on the CSUR survey's explicit open
   challenge plus six independent targeted searches. A paper published in the last month could
   overlap. The Week-8 gate exists precisely for this.
3. **The mathematical core is not yet settled.** The characterisation theorem — the actual
   contribution — does not exist yet. What exists is a soundness theorem for a *weak* certificate,
   the proof that a *strong* certificate is exact but quadratic, and a prototype showing a
   60-point gap between them. That is a promising start, not a finished result.
4. **The AI-security instantiation is under-specified.** Which edge labels are "taint-bearing" is
   policy-dependent, and the mapping from a real agent trace to a labelled DAG has not been
   validated against any published dataset. Week 8–16 must settle this or the paper becomes pure
   graph theory with an illustrative application.
5. **Q2 acceptance is not guaranteed and is not claimed as likely.** The score in §12 is a
   structured judgement, not a probability.

---

## 9. Immediate Next Actions (Week 1)

1. Set up the Python research environment reproducibly (`requirements.txt`, `pyproject.toml`, Z3
   model-checking harness, `pytest`).
2. Read, in full and with method notes: Zhang–Bonifati–Özsu (CSUR, 33 techniques surveyed) §§3–5;
   Valstar et al. 2017 (landmark index); Chen et al. 2022 (DLCR); the SEA-2025 incremental
   reachability index; FLARE (arXiv 2109.01321).
3. Read for the security semantics: Fides §§2–3; NeuroTaint §§4–5; PACE §§3–4 (esp. Proposition 1,
   Theorem 2); TTP's soundness-boundary measurement.
4. Formalise the problem in `04_MATHEMATICAL_MODEL/PROBLEM_FORMULATION.md` and prove the
   **exponential lower bound** (RQ1) as the first concrete theorem — it is the piece that most
   directly answers the CSUR open challenge.
5. Start the Week-4 gate checklist in parallel.

---

*Prepared as part of `AI_SECURITY_RESEARCH_2027/`. All literature claims are traceable to
`01_LITERATURE_REVIEW/SEARCH_LOG.md` and `01_LITERATURE_REVIEW/VERIFIED_PAPERS.md`; all numerical
claims are reproducible via `_tools/`.*
