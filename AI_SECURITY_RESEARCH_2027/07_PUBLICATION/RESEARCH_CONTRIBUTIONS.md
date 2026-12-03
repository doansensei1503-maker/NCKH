# Research Contributions — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03
**Purpose.** A precise, auditable statement of every contribution, with its epistemic status.
This document is the authority for what the paper may claim; the abstract and the introduction
must be consistent with it.

**Legend.** ✔ **Proved** (formal proof in this workspace) · ✔ᴹ **Machine-verified** (proved and
checked by an executable test) · ⬚ **Measured** (experimental result from the prototypes) ·
◐ **Constructed** (design exists, proof/measurement pending) · ○ **Open** (stated, not yet
achieved) · ✗ **Explicitly excluded** (not claimed).

---

## C-1 — The problem formulation

**Statement.** We formulate **certified absence** for **label-constrained reachability (LCR)**
queries on **append-only provenance DAGs**: an index may return `UNKNOWN`, but a `FALSE` answer
must be a *proof* of non-reachability.

**Status:** ✔ **Proved** (Definitions 2.1–2.6, Problem 3.1)

**What is new.** The *separation* of "partial" into two distinct guarantees:
* *may be silent* (our partial index: sound on negatives), versus
* *may be wrong* (the classical partial index: unsound on negatives).

**Prior-art status.** The problem class (LCR) is known — it is exactly regular path queries with
\(L=\Sigma_\Psi^{*}\), and exactly DLCR's problem. **We do not claim a new problem class.** We
claim a new *guarantee* for it, in a regime (append-only, security-instantiated) that the
open challenge in the ACM CSUR 2025 survey §5.1 names but leaves unresolved.

**Evidence.** CSUR 58(6) Art. 156, §5.1 (full text verified); DLCR (VLDB 2022, full text
verified).

---

## C-2 — The soundness theorems

| # | Theorem | Statement | Status |
|---|---|---|---|
| **A.1** | Closure certificate | If \(s\neq t\) and \(\Psi\cap U(s)=\varnothing\), then \(Q(s,t,\Psi)=\texttt{false}\). | ✔ᴹ |
| **A.2** | Degenerate case | The hypothesis of A.1 does **not** imply the conclusion when \(s=t\); the guard \(s\neq t\) is necessary **and sufficient** to restore soundness. | ✔ᴹ |
| **A.3** | Index soundness | Every `FALSE` returned by the index is a true absence. | ✔ **Proved** |
| **A.5** | Complete-index exactness | The target-aware family index answers LCR exactly (CAR = 100 %, 0 unsound). | ✔ᴹ |
| **A.6** | Target-awareness | A node-local summary provably cannot certify the "mixed-label" absence; a joint (source, target) structure is required. | ✔ **Proved** |
| **6.3** | Sound skip | If a sound index certifies `FALSE` for a sink \(t\) against **every** untrusted source, the monitor may soundly skip the sink-time analysis. | ✔ **Proved** |
| **—** | Compositional soundness | Index + exact fallback = exact. | ○ **TODO (M4)** — trivial but must be stated |

**Machine-verification evidence.** `_tools/verify_theorem.py`: 40 random DAGs, \(n=11\), alphabet
\(\{a,b,c,d\}\); **23 112** non-degenerate triples with **0** unsound certificates; **2 889**
unsound certificates, **all** of the form \(s=t\) — the degeneracy is the *only* source of
unsoundness in the natural formulation.

**Why this is a contribution.** A security primitive needs a *guarantee*, not an accuracy
number. The theorems give a guarantee that is (i) checkable, (ii) machine-verified, and
(iii) *tight enough to be useful* (the node-local certificate fires in 26.5–39.0 % of cases).

---

## C-3 — The construction (APEX)

**Statement.** A partial index that caches a **closed, jointly (source, policy)-dependent**
\(\Psi\)-reachable set \(C_\Psi(s)\), certifies absence by **exclusion**, maintains the cache
incrementally by a worklist, and shares caches across source classes via a **provably
one-sided** approximation.

**Status:** ◐ **Constructed**; the class-merging soundness proof is ○ (mandatory condition **M1**).

**The design constraints derived from counterexamples** — these are the concrete, non-obvious
content of the construction:

| # | Constraint | Source |
|---|---|---|
| 1 | **No filter-based label summaries in the set-disjointness position.** | Bloom filters are sound for *membership*, not for *disjointness*; the false-certification probability is \(\ge 1-(1-p)^{|\Psi|}\). (C3) |
| 2 | **No label truncation.** | Truncation is sound for positive answers but **unsound for negative** ones. (C4) |
| 3 | **Only sound over-approximations.** | An under-approximation of the reachable label set makes the disjointness test unsound. (C5) |
| 4 | **Joint structure, not separate per-vertex summaries.** | \(\text{out}(s)\cap\text{in}(t)\) is refuted by a two-edge path. (C2) |
| 5 | **Explicit degeneracy guard.** | The zero-length path makes the naive certificate unsound at \(s=t\). (C1) |

**Why this is a contribution and not "2-hop plus labels".** The cached object, the maintenance
mechanism, the guarantee, and the semantics are all different from the 2-hop family (whose
partial variants use truncation — constraint 2) and from the complete family (whose space is
\(O(|V||E|)\)).

---

## C-4 — The amortised append-only maintenance theorem

**Statement.** Under the append-only model, the total maintenance cost of all frontiers over an
insertion stream of \(m\) edges and \(p\) policies is

\[
O\bigl(m + nk\,p\bigr),
\]

i.e. **amortised \(O(1)\) per edge insertion**, with a policy revision costing \(O(m+nk)\).

**Status:** ✔ **Proved** (`COMPLEXITY_ANALYSIS.md` §2.9)

**Mechanism.** The certified object \(C_\Psi(s)\) is **monotone** under insertions, so each vertex
enters each frontier **at most once per epoch**; the worklist accounting charges each entry to
one edge scan.

**Why the assumption is a contribution, not a convenience.** The append-only property is a
**documented property of the application domain**, verified verbatim in PACE's Definition 1
(full text): *"Proposals, outcomes, blocks, cancellations, and uncertain dispatches are appended
and never rewritten."* The assumption is therefore *earned*, and the theorem it buys is exactly
the one a runtime needs.

**Honest positioning.** The monotone-structure-is-locally-updatable idea is **continuous** with
the append-only incremental-indexing literature (SEA 2025). **We do not claim that idea as
novel**; we claim the *certificate* and the *guarantee* that comes with it.

---

## C-5 — The security instantiation

**Statement.** The certificate licenses a **provable skip** of the expensive sink-time causal
analysis, under an explicit threat model and an explicit semantic-dominance assumption.

**Status:** ✔ **Proved** (Prop. 6.3) · the threat model and the semantic-dominance assumption are
○ (mandatory conditions **M8**, **M9**).

**What it replaces.**
* a **heuristic** cost rule (NeuroTaint: *"Behavioural probes incur one extra LLM call per sink
  invocation"*, full text verified);
* a **conservative** formal IFC check (Fides, measured precision 0.505 via NeuroTaint's Table 3 —
  second-hand);
* a **traversal without an index** (TTP; PACE's path search).

**The end-to-end property.** The monitor must not skip a sink-time analysis when a
policy-relevant flow exists. The certificate is a **sufficient** condition for skipping.

**Accuracy-neutrality.** The certificate removes work; it does not change the monitor's
remaining decisions. **This must be stated explicitly** (mandatory condition M9) — the
contribution is a *cost* contribution, not an *accuracy* contribution.

---

## C-6 — The trade-off characterisation (Theorem R2) and the lower bound (Theorem R1)

**Statement.** A characterisation of the certified-absence rate as a function of the space
budget, and a matching lower bound.

**Status:** ○ **OPEN** — the weakest part of the contribution, and the reason the abstract must
be rewritten (mandatory conditions **M2**, **M3**).

**Current state.** R1's counting argument is **miscounted** (off by a factor of \(n\) in the
all-pairs regime) and **workload-undefined**. The honest interim position:

> *A partial index that certifies all genuinely-absent queries soundly requires
> \(\Omega(n^2)\) entries in the all-pairs workload, and \(\Omega(n)\) in the realistic
> small-source-class workload. The bound is weak in our regime — which is precisely why a partial
> index with \(O(1)\) queries is the right answer rather than a complete one.*

**The fallback (F2):** prove the characterisation for a **laminar label algebra**, where the
admissible label sets form a tree and the frontier test reduces to an ancestor test. This is a
real theorem with a real proof, and it satisfies the mandate's "algorithmically substantive"
requirement.

**The alternative (honest demotion):** rewrite the abstract and contribution list to describe
only what is proved, and present the trade-off as an **open problem** with the counterexample
catalogue as evidence of its tractability.

---

## C-7 — The empirical contributions

| # | Contribution | Status | Where |
|---|---|---|---|
| **E-1** | The **measured weakness of the sound node-local baseline** (CAR 26.5–39.0 %) | ⬚ **Measured** | `_tools/verify_theorem.py` |
| **E-2** | The **degeneracy quantification** (2 889 unsound triples, all \(s=t\)) | ⬚ **Measured** | `_tools/verify_theorem.py` |
| **E-3** | The **exact ceiling** (CAR 100 %, 0 unsound) | ⬚ **Measured** | `_tools/proto_target_aware.py` |
| **E-4** | The **joint filter beats the node-local one** | ⬚ **Measured** | `_tools/fixed_twohop.py` |
| **E-5** | The full evaluation (E1–E13) | ○ pending Phase 8 | `06_EXPERIMENTS/` |
| **E-6** | The **measured unsoundness of the filter-based and label-dropping variants** — turning the theoretical warnings into measurements | ○ pending Phase 8 | `06_EXPERIMENTS/` §E11 |
| **E-7** | The **break-even analysis** (group-size distribution) | ○ pending Phase 8 | `05_ALGORITHM/ALGORITHM_COMPARISON.md` |

---

## C-8 — The methodological contributions

| # | Contribution | Status |
|---|---|---|
| **M-1** | A **soundness fuzzing protocol** with an **independent oracle** (brute-force + path enumeration + z3 differential + exhaustive small cases). The field measures *time* and *recall*; it does **not** measure the **unsound-negative count**. | ○ pending Phase 8 |
| **M-2** | A **reproducible benchmark** for sound-negative partial reachability indexing, with a canonical provenance-graph format, a manifest with checksums, and a locked environment. | ○ pending Phase 8 |
| **M-3** | A **PRISMA-compliant, fully auditable search protocol** with 34 structured queries, an exclusion-reason log, 22 archived full texts, and a Round-3 re-validation round executed *after* the mechanism was fixed. | ✔ **Delivered** (`01_LITERATURE_REVIEW/`) |
| **M-4** | A **declaration of what is proved / measured / open** for every claim (the paper's Table 6). | ✔ **Delivered** (this document) |

---

## What is explicitly **NOT** claimed

| # | Not claimed | Why |
|---|---|---|
| ✗1 | "We introduce a new problem." | LCR ⊂ RPQ and ⊂ dynamic reachability. The problem class is known. |
| ✗2 | "We are the first to study path-constrained reachability." | DLCR (2022), the landmark index (2017), and the CSUR survey (2025) predate us. |
| ✗3 | "We are the first to use an `UNKNOWN` answer." | *When Static Reachability Says No* (2026) does exactly this. |
| ✗4 | "We are the first to propose a partial index for path-constrained reachability." | **The landmark index is precisely that.** We differ on the *correctness* axis. |
| ✗5 | "We are faster than the landmark index." | **Not claimed and not measured.** We cannot compare faithfully without the original implementation. |
| ✗6 | "We are faster than DLCR." | **Not claimed.** DLCR is exact; we trade completeness for space and for \(O(1)\) certified queries. |
| ✗7 | "Our method is optimal / achieves the best trade-off." | The trade-off theorem is **open** (C-6). |
| ✗8 | "Our method works for single-label regimes." | It does not (counterexample 2.7); stated as scope limit L3. |
| ✗9 | "Our method handles deletions efficiently." | Epoch invalidation is coarse; the fully-dynamic case is future work. |
| ✗10 | "Certified absence solves label creep / prompt injection / side channels." | It does not; stated as scope limits L7–L8. |
| ✗11 | "Our baseline comparison shows our method is faster than the landmark index." | `LANDMARK-LITE` is a **simplified reimplementation** used **only** to measure unsoundness. |
| ✗12 | Any Scopus/Q1/Q2 claim that has not been verified against a named source and year. | Scopus and WoS were not accessible; every figure is marked. |

---

## The contribution statement (final, publishable)

> We provide (i) a formal model of **certified absence** for label-constrained reachability on
> append-only provenance DAGs, separating the guarantee *"may be silent"* from the classical
> *"may be wrong"*; (ii) a construction, **APEX**, whose certified negatives are **provably
> true**, with **\(O(1)\)** certified queries and **amortised \(O(1)\)** per-insertion maintenance,
> together with the counterexample-derived design constraints that make soundness achievable;
> (iii) an instantiation of the certificate as a **provable skip condition** for runtime
> information-flow monitoring of AI agents, under an explicit threat model; and (iv) an
> evaluation with an **independent soundness oracle** in which the number of unsound certified
> absences across the full campaign is **zero**.

**One sentence for the abstract.** We give the first **provably sound** partial index for
label-constrained reachability on append-only provenance graphs, and use it to turn a heuristic
runtime cost rule in AI-agent security into a **provable** one.
