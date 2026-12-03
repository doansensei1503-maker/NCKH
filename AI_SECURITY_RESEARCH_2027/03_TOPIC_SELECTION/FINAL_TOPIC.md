# Final Topic — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03 · **Decision:** **CONDITIONAL GO**

---

## 1. The topic

### English title (final)

> **Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance
> Graphs: An Append-Only Partial Index with Provable No-False-Negative Guarantees**

**Acronym:** **SARC** — *Sound Absence Certification for Reachability*
**Algorithm name:** **APEX** — *Amortised Partial EXclusion for provenance*

### Vietnamese title (final)

> **Chứng minh Vắng Mặt cho Khả Thi Có Ràng Buộc Nhãn trên Đồ Thị Provenance Động của AI
> Agent: Chỉ Mục Tăng Dần Toàn Bộ với Bảo Đảm Chắc Chắn Không Bỏ Sót**

### Subfield

**Algorithmic AI Security** (primary) ∩ **Graph-Based AI Security** (secondary) ∩
**AI-Agent Information-Flow Control** (application venue).
Formally: **dynamic graph algorithms** × **information-flow control**.

---

## 2. The one-sentence statement

> A runtime information-flow monitor for an AI agent must decide, at every privileged action,
> whether untrusted input has influenced it. This work provides an **append-only partial index**
> over the agent's provenance graph that **proves** — rather than heuristically assumes — that no
> policy-relevant influence path exists, so the monitor can **soundly skip** the expensive
> analysis; the index answers certified queries in **\(O(1)\)** and is maintained in **amortised
> \(O(1)\)** per edge insertion.

---

## 3. Why this topic and not another

| Decision input | Evidence |
|---|---|
| **A real, recorded open problem** | ACM CSUR 58(6) Art. 156 (2025), **§5.1** — open challenge for *partial* path-constrained reachability with **sound** negatives. **Full text verified.** |
| **A real, measured application need** | NeuroTaint (arXiv 2604.23374, **full text**): *"Behavioural probes incur one extra LLM call per sink invocation"* — a **heuristic** cost rule. TTP (Zenodo): containment is a **DAG traversal with no index**. Fides (arXiv 2505.23643, **full text**): sound but **precision 0.505**. |
| **The modelling assumption is a domain fact** | PACE (arXiv 2610.01349, **full text**), Definition 1: *"Proposals, outcomes, blocks, cancellations, and uncertain dispatches are appended and never rewritten."* |
| **The strongest competitor is understood and differentiated** | P-LANDMARK (SIGMOD 2017) — the same design point with **unsound negatives**. Our claim is a **Pareto** claim on the **correctness axis**, never a speed-domination claim. |
| **The completeness ceiling is known** | P-DLCR (VLDB 2022, **full text**): exact, \(O(\|V\|\|E\|)\) space — infeasible for a runtime component. |
| **The closest update-model work is understood** | SEA 2025 Incremental Reachability Index (**full text**): append-only + incremental, but **plain** and **complete**. |
| **Dominance under all weightings** | `SENSITIVITY_ANALYSIS.md` §2–§5: first under the mandated weights, three alternative philosophies, and all 18 ±20 % perturbations. |
| **Rejected alternatives fail hard gates** | A, B, C, D, E fail §XII's **mandatory exclusion criteria** (equivalent-method / no-distinct-contribution), evidenced by full-text reads of the crowding literature (ActGov, VEPA, Progent, PCAS) and the budgeted-optimisation literature (OR Letters 2025). |

---

## 4. The formal problem, in brief

**Input.** An append-only provenance DAG \(G=(V,E,\Sigma)\) (labels = causal mechanisms), a
workload of **label-constrained reachability** queries \((s,t,\Psi)\) where \(\Psi\) is a policy's
taint-bearing label set, and a space budget \(B\).

**Output.** Per query: `TRUE` / `FALSE` / `UNKNOWN`, with

\[
\mathcal{I}.query(s,t,\Psi)=\texttt{FALSE}\;\Longrightarrow\;Q(s,t,\Psi)=\texttt{false}.
\]

**Objective.** Maximise the **certified-absence rate** \(\text{CAR}\) subject to
\(|\mathcal{I}|\le B\), while minimising residual traversal cost and amortised update cost.

**Mechanism (APEX).** Cache a **closed, jointly (source, policy)-dependent** \(\Psi\)-reachable
set \(C_\Psi(s)\), maintained incrementally by a worklist, and certify absence by **exclusion**.

---

## 5. What is already proved (in this workspace)

| # | Result | Evidence |
|---|---|---|
| **A.1** | The label-closure certificate is **sound** for \(s\ne t\) | Proof in `04_MATHEMATICAL_MODEL/DEFINITIONS.md` §4; **machine-verified on 23 112 triples, 0 unsound** (`_tools/verify_theorem.py`) |
| **A.2** | The degenerate \(s=t\) case is identified, quantified (2 889 unsound triples), and fixed | `_tools/verify_theorem.py` §2 |
| **A.3** | The index is sound | `DEFINITIONS.md` Prop. A.3 |
| **A.4** | The node-local baseline is **weak**: CAR 26.5 %–39.0 % | `_tools/verify_theorem.py` §2 |
| **A.5** | The complete target-aware index is **exact**: CAR 100 %, 0 unsound | `_tools/proto_target_aware.py` |
| **A.6** | Target-awareness is **required** by the application | `DEFINITIONS.md` Remark A.6 |
| **6.3** | Certified absence ⇒ **sound skip** | `DEFINITIONS.md` Prop. 6.3 |
| **§2.9** | **Amortised \(O(m+nk\,|\mathcal{P}|)\) total maintenance** under the append-only model | `COMPLEXITY_ANALYSIS.md` §2.9 |
| **3.3/3.4** | Minimal-family exactness; **exponential** family size | `DEFINITIONS.md` §3 |
| — | **10 counterexamples / design constraints**, each with a proof or a measurement | `04_MATHEMATICAL_MODEL/COUNTEREXAMPLES.md` |

**What is NOT proved (and is stated as such everywhere):**
* **Theorem R1** — the space/coverage **lower bound** (currently miscounted; mandatory condition
  **M3**).
* **Theorem R2** — the **restricted trade-off theorem** (mandatory condition **M2**).
* The **compositional-soundness theorem** (index + exact fallback = exact) — required by
  Reviewer 1 R1.4 (**M4**).
* The **correct class-merging soundness proof** — Reviewer 1 R1.1 (**M1**).

---

## 6. The applied contribution

**Proposition 6.3.** If a sound index certifies FALSE for a sink \(t\) against **every**
untrusted source in the episode, then no policy-relevant flow reaches \(t\), and the monitor may
**soundly skip** the expensive sink-time causal analysis.

**What this replaces.** A **heuristic** cost rule (NeuroTaint: one extra LLM call per sink) or a
**conservative** formal IFC check (Fides: precision 0.505). The certificate is
**accuracy-neutral** by construction — it removes work, it does not change the monitor's
remaining decisions.

**Measurable effect.** The metric is the **number of expensive sink analyses avoided**, and it
is *language-independent* (unlike wall-clock speedup). Pre-registered target: ≥ 50 % reduction
(`06_EXPERIMENTS/SUCCESS_CRITERIA.md` P4).

---

## 7. Scope limits (stated in the paper, not hidden)

| # | Limit | Consequence |
|---|---|---|
| L1 | **DAG only** (acyclic provenance) | Soundness is general; only the *performance* theorems need acyclicity (Reviewer 1 R1.5) |
| L2 | **Append-only** within an episode | Revocation is handled by **epochs** (rebuild on policy revision), which is coarse but sound |
| L3 | **Multi-label regimes only** (\(k_{\text{eff}}\ge4\)) | With \(k=1\), LCR degenerates to plain reachability and the method adds nothing (counterexample 2.7) |
| L4 | **Policy-anchored queries** (1–3 policies) | A workload assumption, stated as T4 |
| L5 | **Per-episode, not cross-session** | Cross-session certified absence is future work (OP-7) |
| L6 | **Flat label set, not a lattice** | The lattice generalisation is future work (OP-5) |
| L7 | **Does not solve label creep or semantic disguise** | Certified absence is the *dual* of declassification, not a replacement (OP-8) |
| L8 | **Data-flow model only** | Side channels, timing exfiltration are out of scope |

---

## 8. The decision and its conditions

### Decision: **CONDITIONAL GO**

**Already discharged (G1–G3):**
* **G1 (week 4)** — tooling verified (Python 3.13.6, SymPy 1.14, NetworkX 3.7, z3 5.4.1);
  search protocol written; PRISMA-compliant screening executed.
* **G2 (week 8)** — prototype written; **Theorem A.1 machine-verified**; the degenerate case
  found and fixed; the weak-baseline measurement (26.5–39.0 % CAR) obtained.
* **G3 (week 16)** — novelty confirmed via 34 structured queries (2 720 raw, 1 668 unique) and
  six Round-3 re-validation queries; **22 full texts archived**; the crowding literature for
  Candidate E read in full. *Note: dataset availability is the open item.*

**Outstanding (mandatory, from the Red-Team decision):**

| ID | Condition | Deadline |
|---|---|---|
| **M1** | Correct class-merging soundness proof with an explicit containment hypothesis — or remove the optimisation | Week 22 |
| **M2** | Rewrite the abstract/claims to match what is proved — **or** prove the restricted trade-off theorem | Week 28 |
| **M3** | Restate Theorem R1 with an explicit workload model and a corrected count | Week 20 |
| **M4** | Compositional-soundness theorem (index + fallback = exact) | Week 20 |
| **M5** | Total-work formula + break-even condition in the abstract; measure the group-size distribution | Week 34 |
| **M6** | Independent soundness verification (path enumeration + exhaustive small cases + z3 differential) | Week 34 |
| **M7** | Scale experiments at \(n=10^5,10^6\); label all extrapolations | Week 37 |
| **M8** | Adversary model + trusted computing base | Week 24 |
| **M9** | Semantic-dominance assumption; confusion matrix with/without APEX | Week 34 |
| **M10** | The {NeuroTaint, PACE, TTP, Fides, APEX} contrast table | Week 30 |
| **M11** | Full-text verification and precise quotation of the landmark index's false-negative behaviour | **Week 14** |

**Pre-registered pivots** (from `SENSITIVITY_ANALYSIS.md` §6), if M2/M3 fail *and* the dataset
gate fails:
* **Pivot 1** — publish as a **pure indexing contribution** (the mechanism of former Candidate F),
  with the security instantiation reduced to a worked example.
* **Pivot 2** — publish as a **sound systems contribution** (Fallback F5): the soundness theorems
  + the amortised bound + the empirical evaluation, with the trade-off characterisation demoted
  to future work.
* **Pivot 3** — publish the **benchmark + fuzzing protocol** as the primary artefact (Candidate
  C-12).

---

## 9. Target venue

Primary and backup venues are analysed in `07_PUBLICATION/JOURNAL_SELECTION.md`, with an
explicit **verification status** for every Scopus/JCR/score claim (Scopus and Web of Science were
**not accessible** from this environment, so no quartile claim is made without a stated source
and year).

---

## 10. What success looks like at week 52

1. A **complete, reproducible artefact**: the implementation, the benchmark harness, the fuzzing
   suite with an independent oracle, the traces, and every raw result.
2. A **submitted manuscript** with:
   * the soundness theorems and their machine-verification evidence;
   * the amortised-update theorem;
   * the trade-off characterisation (restricted, if necessary — honestly labelled);
   * the security model with the adversary and the trusted computing base;
   * the empirical results with the soundness-violation count of **zero**;
   * the explicit scope limits.
3. **Three conference presentations / a workshop paper** to build the profile before the journal
   submission.
4. A **public repository** with a permissive licence and a DOI (Zenodo) — a citable artefact.
5. **A portfolio** (`10_RESEARCH_PORTFOLIO/`) demonstrating the mathematical notes, the index
   implementation, the benchmark, the demo, and the research talk.

---

## 11. A note on honesty

This workspace deliberately records, in every relevant file:
* which results are **proved**, which are **machine-verified**, which are **measured**, which are
  **targets**, and which are **unverified**;
* the **access level** of every cited source (FULL / META / ABS / SEC);
* the **declared gaps** in the literature review (no Scopus/WoS; blocked APIs; English-only;
  single screener);
* the **known deficiencies** identified by the Red Team, including the invalid class-merging
  argument and the miscounted lower bound — **found by us, disclosed by us, before submission**.

That discipline is itself part of the contribution's credibility: the paper claims a *soundness*
guarantee, and the project that produces it is held to the same standard.
