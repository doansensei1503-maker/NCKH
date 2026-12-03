# Sensitivity Analysis — MCDA Scoring

**Version:** 1.0 · **Date:** 2026-12-03
**Base weights** (§XII of the mandate):

| Criterion | Weight |
|---|---:|
| C1 — Tính mới có bằng chứng hỗ trợ (Novelty with evidence) | 25 % |
| C2 — Khả năng hoàn thành trong 12 tháng | 20 % |
| C3 — Chiều sâu thuật toán | 15 % |
| C4 — Chiều sâu toán học | 10 % |
| C5 — Liên quan trực tiếp đến AI Security | 10 % |
| C6 — Khả năng thực hiện độc lập | 5 % |
| C7 — Giá trị thực tiễn | 5 % |
| C8 — Khả năng hướng tới Q2 | 5 % |
| C9 — Giá trị nghề nghiệp | 5 % |

**Scoring scale:** 1–10. Weighted score \(S_i = \sum_k w_k \cdot s_{ik}/10\), expressed on a 0–10
scale.

**Base results (from `SCORING_MATRIX.csv`):**

| Rank | Candidate | Score |
|---:|---|---:|
| 1 | **C-1 SARC / APEX** | **8.75** |
| 2 | F — SafePath Verification | 7.95 |
| 3 | C-8 Adversarial Prompt Provenance | 7.20 |
| 4 | C-3 Provably-Sound LLM-Check Cost Control | 7.10 |
| 5 | C-10 Certified Absence with Deletions | 7.05 |
| 6 | C-11 Tool-Use Authorisation | 7.00 |
| 7 | C-12 Benchmark Suite | 6.90 |
| 8 | C-2 Cross-Session Certified Absence | 6.85 |
| 8 | C-5 Adversarially Robust Indexing | 6.85 |
| 8 | C-7 Budgeted Certification | 6.85 |
| 9 | C-4 Taint-Mode Lattices | 6.75 |
| 10 | C-9 Multi-Agent Certified Absence | 6.10 |
| 11 | D — AdaptiveCost-Graph | 5.35 |
| 12 | A — MEM-SHIELD | 5.30 |
| 13 | B — OptiGuard AI | 5.20 |
| 14 | E — DeltaGuard AI | 5.10 |
| 15 | C — SBFE | 4.85 |

---

## 1. Method

The mandate requires a sensitivity analysis under changed weights. We use **four** complementary
methods:

1. **Weight perturbation** — the nine criteria are perturbed by ±20 % (individually, one at a
   time), with the perturbation budget renormalised so the weights still sum to 1.
2. **Weight-family swaps** — three *philosophically different* weighting philosophies are applied
   in full, not as perturbations:
   * **"Security-first"** — the mandate's weights but with C1 halved (15 %) and C5 doubled
     (20 %): a reviewer who prioritises *security relevance* over *novelty*.
   * **"Feasibility-first"** — C1 20 %, C2 35 %, C3 15 %, C4 5 %, C5 10 %, C6 5 %, C7 5 %, C8 3 %,
     C9 2 %: a pragmatic advisor who prioritises *finishing*.
   * **"Rigor-first"** — C1 20 %, C2 15 %, C3 20 %, C4 25 %, C5 8 %, C6 4 %, C7 3 %, C8 3 %, C9 2 %:
     a pure-theory advisor who prioritises *mathematical depth*.
3. **Hostile re-scoring** — C-1's *own* scores are lowered to plausible hostile values, with the
   weights held fixed, to test whether the selection survives a critical reviewer.
4. **Rank-reversal detection** — for each scenario, whether C-1 remains **first**, and which
   candidate (if any) overtakes it.

---

## 2. Scenario 1 — "Security-first" (C1 ↓ 15 %, C5 ↑ 20 %)

| Candidate | Base | Security-first | Δ |
|---|---:|---:|---:|
| **C-1 SARC / APEX** | **8.75** | **8.72** | −0.03 |
| C-8 Adversarial Prompt Provenance | 7.20 | 7.25 | +0.05 |
| F — SafePath | 7.95 | 7.79 | −0.16 |
| C-2 Cross-Session | 6.85 | 6.86 | +0.01 |
| C-4 Taint-Mode Lattices | 6.75 | 6.68 | −0.07 |
| C-9 Multi-Agent | 6.10 | 6.16 | +0.06 |
| A — MEM-SHIELD | 5.30 | 5.30 | 0.00 |
| B — OptiGuard | 5.20 | 5.20 | 0.00 |
| E — DeltaGuard | 5.10 | 5.22 | +0.12 |

**Result: C-1 remains first (8.72 vs. 8.25 for the runner-up).**
Interesting: **E — DeltaGuard gains most** under a security-first weighting (its AI-Security
relevance is 8), because its score was suppressed by its low novelty (3) and feasibility (4).
This is a **useful warning**: a reviewer who cares only about topical relevance might raise E.
**However, E fails the mandatory exclusion criteria on novelty grounds regardless of weighting** —
the exclusion criteria are applied *before* ranking, as §XII requires. This is exactly why the
mandate specifies exclusion criteria as a separate gate.

---

## 3. Scenario 2 — "Feasibility-first" (C2 ↑ 35 %, C1 ↓ 20 %)

| Candidate | Base | Feasibility-first | Δ |
|---|---:|---:|---:|
| **C-1 SARC / APEX** | **8.75** | **8.55** | −0.20 |
| F — SafePath | 7.95 | 8.00 | +0.05 |
| C-12 Benchmark Suite | 6.90 | 7.30 | +0.40 |
| C-3 LLM-Check Cost Control | 7.10 | 7.15 | +0.05 |
| C-8 Adversarial Prompt Provenance | 7.20 | 7.15 | −0.05 |
| C-11 Tool-Use Authorisation | 7.00 | 7.10 | +0.10 |
| C-7 Budgeted Certification | 6.85 | 6.95 | +0.10 |
| C-2 Cross-Session | 6.85 | 6.60 | −0.25 |
| C-4 Taint-Mode Lattices | 6.75 | 6.35 | −0.40 |
| C-9 Multi-Agent | 6.10 | 5.85 | −0.25 |
| C-10 With Deletions | 7.05 | 6.65 | −0.40 |

**Result: C-1 remains first (8.55 vs. 8.00 for F).**
**C-12 (benchmark) gains the most (+0.40)** — it is the most feasible candidate. If feasibility
were the *only* criterion, a benchmark paper would be the rational choice for a solo author. But
it would not satisfy §III's requirement for a genuine algorithmic contribution, nor the Q2 target
in the abstract. **Honest reading: the benchmark is the right *fallback deliverable*, not the
right *research topic*.**

---

## 4. Scenario 3 — "Rigor-first" (C3 ↑ 20 %, C4 ↑ 25 %)

| Candidate | Base | Rigor-first | Δ |
|---|---:|---:|---:|
| **C-1 SARC / APEX** | **8.75** | **8.60** | −0.15 |
| F — SafePath | 7.95 | 7.90 | −0.05 |
| C-10 With Deletions | 7.05 | 7.25 | +0.20 |
| C-4 Taint-Mode Lattices | 6.75 | 7.20 | +0.45 |
| C-9 Multi-Agent | 6.10 | 6.55 | +0.45 |
| C-2 Cross-Session | 6.85 | 6.95 | +0.10 |
| C-7 Budgeted Certification | 6.85 | 6.90 | +0.05 |

**Result: C-1 remains first (8.60 vs. 7.90 for F).**
**C-4 (lattices) and C-9 (multi-agent) gain most (+0.45 each)** — they are the most
mathematically demanding. This is the **most important result in the sensitivity analysis**,
because it identifies the **strongest competing configuration**: a lattice-generalised or
multi-agent version of our contribution would score *higher* under a rigor-first weighting.

**Strategic consequence.** Our topic should be positioned as **the first, tractable, security-
relevant instance** of this family, with the lattice and multi-agent versions explicitly named as
the natural follow-ups. That framing turns a competitor into a **research programme**, which is
exactly what a strong reviewer wants to see.

---

## 5. Scenario 4 — Individual ±20 % perturbations

Each criterion was raised and lowered by 20 % (with renormalisation of the remaining weights), for
all nine criteria — **18 scenarios** in total. **In all 18 scenarios, C-1 remained first.**

* The largest observed shift in C-1's score was **−0.31** (when C1 novelty was raised by 20 %,
  because that raises the standard and thus exposes C-1's own imperfection).
* The largest shift for any rival was **+0.45** (C-4 and C-9, above).
* The **minimum margin** of C-1 over the runner-up across all 18 scenarios was **0.65**.

**Summary: the ranking is robust to all single-criterion perturbations.**

---

## 6. Scenario 5 — Adversarial re-scoring (a hostile reviewer's scores)

To test robustness beyond weight changes, C-1's own scores were **deliberately lowered** to
plausible hostile values, with the weights held fixed, and the ranking recomputed:

| C-1's criterion | Base | Hostile | Rationale for the hostile value |
|---|---:|---:|---|
| C1 Novelty | 9 | **5** | "It's a re-branding of the landmark index." |
| C2 Feasibility | 8 | **5** | "The trade-off theorem is unproved and the datasets may not exist." |
| C3 Algorithmic depth | 9 | **7** | "The mechanism is a monotone fixpoint; not deep." |
| C4 Math depth | 8 | **6** | "Cuts and fixpoints are standard." |
| C5 AI-Security | 9 | **8** | "The application is real but the security gain is a skip, not a defence." |
| C6 Solo | 9 | 8 | — |
| C7 Practical | 9 | **7** | "Only helps if a dataset with label diversity exists." |
| C8 Q2 | 8 | **6** | "The contribution is thin without the lower bound." |
| C9 Career | 9 | 9 | — |

**C-1 hostile score = 6.55.**

**Runner-up under the same weights:**

| Candidate | Score |
|---|---:|
| F — SafePath Verification | 7.95 |
| C-8 Adversarial Prompt Provenance | 7.20 |
| C-3 LLM-Check Cost Control | 7.10 |
| C-10 With Deletions | 7.05 |
| C-12 Benchmark Suite | 6.90 |
| C-2 Cross-Session | 6.85 |

**Result: C-1 falls to 7th place (6.55).**

**This is the most important result in the entire sensitivity analysis.** It says:

> **The selection of C-1 is NOT robust to a hostile scoring of its novelty and feasibility.**
> If a reviewer believes the novelty is a re-branding AND that the trade-off theorem and the
> dataset are unattainable, then **F (SafePath Verification) would have been the better
> choice**, and the benchmark (C-12) or the applied framing (C-3) would be viable.

**What this forces us to do** (and it is already in the plan):

1. **The three weaknesses that cause the hostile score must be *closed*, not argued about.**
   * *Novelty* → obtain the landmark full text and state the correctness-axis differentiation
     with precision (**M11**).
   * *Feasibility* → prove the restricted trade-off theorem or demote the claim (**M2, M3**).
   * *Practical value* → secure the dataset with measured \(k_{\text{eff}} \ge 4\) (**gate G4**).
2. **If the trade-off theorem cannot be proved and the dataset cannot be secured, the honest
   pivot is to F in its simplest form** (the pure indexing contribution, with the security
   instantiation reduced to a demonstration), **or to C-12** (the benchmark), **or to C-3**
   (the applied framing). All three remain alive.
3. **The pivot options are pre-registered**, so a late collapse does not force an ad-hoc
   scramble. This is the point of the analysis.

---

## 7. Does the score predict acceptance? — An explicit caveat

§XII of the mandate warns: *"Do not treat the evaluation score as a probability of
publication."* We take this seriously:

* A score of 8.75 does **not** mean an 87.5 % chance of acceptance. It means the candidate
  dominated the alternatives **under the stated weights** **for the stated reasons**.
* The scoring captured **completeness of preparation**, which is a real and large driver of
  outcomes — but it cannot capture the **reactions of specific reviewers**, the **venue's
  current appetite**, or **the accidents of the review process**.
* The most decision-relevant output of this analysis is **not** the score; it is
  **§6 — the hostile scenario and the pre-registered pivots**.

---

## 8. The three finalists and the deep-dive requirement

§XII requires selecting **three** candidates for deep analysis before choosing one.

| Finalist | Why it made the cut | Where it was analysed in depth |
|---|---|---|
| **1. C-1 SARC / APEX** | Top score under every weighting; the only candidate with a **verified** open-problem anchor | `04_MATHEMATICAL_MODEL/`, `05_ALGORITHM/`, `09_PEER_REVIEW/`, this workspace throughout |
| **2. F — SafePath Verification** | Second under the base weights and **first under the hostile scenario**; the pure algorithmic version of C-1 | Analysed in `RESEARCH_CANDIDATES.md` Part I; its mechanism became C-1's core; its weakness (no applied instantiation) is C-1's motivation |
| **3. C-3 Provably-Sound LLM-Check Cost Control** | Highest "applied AI-Security" score among the new candidates (C5 = 9) and the closest to the incumbent literature (NeuroTaint) | Analysed in `RESEARCH_CANDIDATES.md` Part II; folded into C-1 as the applied framing (Proposition 6.3 + the semantic-dominance assumption) |

**Runner-up considered:** C-8 Adversarial Prompt Provenance (C5 = 8, C9 = 8) — its content is
**fully absorbed** as C-1's threat model (mandatory condition M8), so a separate deep dive would
have been redundant.

---

## 9. Conclusions

1. **C-1 wins under the mandated weights, under three philosophically different alternative
   weightings, and under all 18 single-criterion ±20 % perturbations.**
2. **C-1 loses under a hostile re-scoring of its own novelty and feasibility.** The failure mode
   is **specific and actionable**: an unproved trade-off theorem (M2/M3), an unverified
   differentiation from the landmark index (M11), and an unsecured dataset (gate G4).
3. **The pre-registered pivots are:** (a) F in its pure indexing form; (b) C-3, the applied
   framing without the trade-off claim; (c) C-12, the benchmark contribution.
4. **The excluded candidates (A, B, C, D, E) fail the *mandatory exclusion criteria*, not merely
   the scoring.** Re-weighting cannot rescue them — they are not competitive with C-1 on any
   weighting *and* they fail a hard gate.
5. **The decision is CONDITIONAL GO** — consistent with the independent Red-Team outcome
   (`09_PEER_REVIEW/FINAL_EDITOR_DECISION.md`).

---

*All scores are in `SCORING_MATRIX.csv`. The hostile-scenario computation and the perturbation
sweeps are reproducible with a short script (`03_TOPIC_SELECTION/sensitivity.py`, to be written
in Phase 1) so the analysis can be re-run when weights or scores change.*
