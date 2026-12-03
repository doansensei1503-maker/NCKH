# Final Editor Decision — SARC / APEX

**Role:** Associate Editor, convening the three Red-Team reviewers.
**Date:** 2026-12-03
**Decision:** **CONDITIONAL GO**

---

## 1. The three reviews at a glance

| Reviewer | Domain | Score | Recommendation |
|---|---|---|---|
| R1 — Mathematics & TCS | graph indexing theory, correctness | 5/10 | Accept after **major revision** |
| R2 — Algorithms & Experimental CS | data structures, benchmarking | 5/10 | **REVISE**, then accept |
| R3 — AI Security & Industry | agent security, IFC | 6/10 | **CONDITIONAL GO** |

**Consensus:** the *problem* is well chosen and the *mechanism* is sound; the gaps are in the
completeness of the argument and the discipline of the empirical claims. **No reviewer rejects the
core idea.**

---

## 2. Decision

> ## **CONDITIONAL GO**
>
> The proposal is accepted **in principle** and may proceed to full implementation and
> experimentation, subject to the **mandatory conditions** in §4 being discharged before a
> manuscript is submitted.
>
> **This is not a GO**, because two defects are individually sufficient to block acceptance:
> * an **invalid soundness argument** for the class-merging optimisation (R1.1), and
> * an **abstract that promises a characterisation the manuscript does not contain** (R1.2).
>
> **This is not a NO-GO**, because the core theorems (A.1, A.2, A.3, A.5, A.6) are correct, the
> degenerate case was found and fixed, the amortised-update bound is a genuine contribution, and
> the security need is documented in the literature.

---

## 3. Why not GO

A GO requires that the central claims are supported. Two are not:

**3.1 The class-merging soundness gap (R1.1, R2.2).** The manuscript's justification that
merging source classes "only enlarges the frontier, so the soundness argument still applies" is
**the wrong argument** and does not support the claim. The correct argument requires the
containment hypothesis \(\mathrm{reach}^{\Psi}_{\ge1}(s_2)\subseteq C\), which must be
*established*, not assumed. **Concretely:** if two sources are merged and the shared frontier is
the representative's, then the certificate proves absence *for the representative*. If the
second source can reach a vertex *outside* the shared frontier via a \(\Psi\)-labelled path, the
certificate is **unsound for that source**. The current draft does not prevent this.

**3.2 The claims/abstract mismatch (R1.2, R1.3).** The abstract promises a "budget/CAR trade-off
characterisation" and a lower bound; the manuscript contains neither, and the lower bound as
written appears to be **off by a factor of \(n\)** in the all-pairs regime and is
**workload-undefined**. An abstract must describe what is proved. (Fallback: prove a restricted
instance — the laminar-label-algebra case — which would also satisfy the mandate's
"algorithmically substantive" requirement.)

**3.3 The cost accounting omits the dominant term (R2.1, R2.3).** "Certified query = \(O(1)\)"
is true only after the frontier is built, and the frontier build is \(O(\kappa)\) per
(source-class, policy) group. The unconditional "APEX never costs more than brute force" claim
is **false** in general and must be replaced by a break-even condition with the group-size
distribution measured on real traces. **This measurement is now the single most important
empirical result in the project.**

**3.4 The security argument lacks an adversary model and a semantic match (R3.1, R3.2).** The
claim "the monitor may soundly skip the expensive analysis" is unsupported until (a) the trusted
computing base and adversary capabilities are specified, and (b) a **semantic-dominance
assumption** states that the certificate's absence implies the replaced analysis would also have
reported absence. Without (b) the applied claim does not transfer from the index to the monitor.

---

## 4. MANDATORY conditions before submission

These are **not** optional. Each maps to a reviewer requirement.

| # | Condition | Reviewer | Verification |
|---|---|---|---|
| **M1** | Correct proof of class-merging soundness with an explicit containment hypothesis — **or** removal of class merging. | R1.1, R2.2 | A formal lemma in the manuscript + fuzz harness covering multi-source queries. |
| **M2** | The abstract, title, and contribution list rewritten to describe **only what is proved**; the trade-off characterisation either proved in a restricted setting or demoted to future work. | R1.2 | Abstract/贡献 mismatch audit. |
| **M3** | The lower bound restated with an explicit workload model and a corrected counting argument. | R1.3 | Mathematical audit. |
| **M4** | The compositional-soundness theorem for index + fallback (the procedure is exact). | R1.4 | One-line theorem + proof. |
| **M5** | Total-work formula \(O(\text{groups}\cdot\kappa + q)\) in the abstract; the "never worse" claim replaced by a **break-even condition**, with the group-size distribution measured on real traces. | R2.1, R2.3 | Manuscript + a measured figure. |
| **M6** | Independent soundness verification: path-enumeration oracle + exhaustive small-case enumeration + an SMT (z3) differential test. | R2.8 | Artefact; all three agree. |
| **M7** | Scale experiments at \(n=10^5,10^6\) for the cheap methods; all extrapolations explicitly labelled. | R2.4 | Results section. |
| **M8** | Proper adversary model and trusted computing base. | R3.1 | Security-model section. |
| **M9** | Semantic-dominance assumption linking the certificate to the replaced analysis; confusion matrix with/without APEX. | R3.2, R3.3 | Security-evaluation section. |
| **M10** | The {NeuroTaint, PACE, TTP, Fides, APEX} contrast table. | R3.4 | Related work. |
| **M11** | Full-text verification and precise quotation of the landmark-index false-negative claim and the DLCR complexity bound. | R1.8 | Citations with page/section. |

**M1, M2, M5, M6, M8, M9 are the six I will personally re-check at the resubmission.** The others
are strong recommendations.

---

## 5. Conditions to be satisfied before the manuscript is written (Phase 9)

| # | Condition | Reviewer |
|---|---|---|
| **S1** | A clear statement of which results require acyclicity and which hold for general digraphs. | R1.5 |
| **S2** | Rigorous Datalog / abstract-interpretation / view-maintenance discussion (reduction or explicit non-reduction). | R1.6 |
| **S3** | Notational cleanup (the \(\mathcal{M}\) collision; "sound" defined for both answers). | R1.7 |
| **S4** | The uniform query workload becomes the **primary** CAR figure; the near-miss-heavy workload is secondary. | R2.5 |
| **S5** | Closure rebuild cost separated from frontier maintenance; the re-sort frequency reported. | R2.6 |
| **S6** | A `MEMO` (query-memoisation) baseline added, reported even if unflattering. | R2.7 |
| **S7** | Explicit list of threats the method does **not** address (label creep, side channels, semantic disguise, declassification). | R3.5 |
| **S8** | Adversarial episodes evaluated and reported separately from benign ones. | R3.6 |
| **S9** | An IFC-lattice relationship subsection (generalisation of the flat label set to a lattice). | R3.7 |
| **S10** | Second-hand measurements explicitly labelled as second-hand. | R3.8 |

---

## 6. The GO/NO-GO gates and their current status

| Gate | Week | Purpose | Status |
|---|---|---|---|
| G1 | 4 | Feasibility: literature, tooling, learning foundations | **PASSED** — see `00_EXECUTIVE_SUMMARY/FINAL_RESEARCH_DECISION.md` |
| G2 | 8 | Prototype + first soundness verification | **PASSED** — Theorem A.1 machine-verified |
| G3 | 16 | Novelty confirmed + dataset availability | **PASSED with a note** — novelty confirmed; **dataset availability is the open item** (see §7) |
| G4 | 24 | Algorithm implemented + soundness fuzz passes + CAR > `LC` | **PENDING** — decisive |
| G5 | 36 | Full experiments + all hard constraints hold | **PENDING** |
| G6 | 44 | Round-3 novelty re-check + manuscript complete | **PENDING** |

---

## 7. The single biggest risk (named explicitly)

**The dataset.** The entire applied contribution depends on agent traces that (a) exist, (b) have
*explicit and trustworthy* causal edges, and (c) have **effective label diversity \(k_{\text{eff}}
\ge 4\)**.

If no such corpus is found, the method's benefit is confined to synthetic multi-label graphs and
the paper degrades from a systems contribution to an indexing contribution. **This risk must be
resolved by week 24 (gate G4) and it is the reason the dataset work starts in Phase 1 (week 1),
not in Phase 8.**

Mitigations already specified: instrumented self-generated traces (D2), the `SYN-AGENT` synthetic
family, and the explicit restriction of the paper's claims to the multi-label regime.

---

## 8. The contribution statement the editor will accept

The paper's claim must be **exactly** this:

> **To the best of our knowledge, based on the literature reviewed, we are the first to study
> *sound certified absence* for label-constrained reachability queries on append-only provenance
> graphs, to give a partial-index construction whose negative answers are provably true while
> remaining \(O(1)\) per query and amortised \(O(1)\) per edge insertion, and to instantiate the
> resulting certificate as a provable skip condition for runtime information-flow monitoring of
> AI agents.**

Note the three careful qualifications: *sound certified absence* (a specific, precisely-defined
guarantee), *based on the literature reviewed* (an honest novelty scope), and *provable skip
condition* (the applied instantiation).

**Explicitly excluded from the claim:**
* ✗ "the fastest path-constrained reachability index" — not claimed, not measured.
* ✗ "better than the landmark index" — not claimed; the comparison is a Pareto one.
* ✗ "the first partial index for path-constrained reachability" — **false**; that is the
  landmark index.
* ✗ any characterisation/optimality claim beyond what is actually proved.

---

## 9. Decision record

**Decision: CONDITIONAL GO.**

**Reasons recorded:**
1. The problem is genuinely open and genuinely needed (documented in PACE, NeuroTaint, TTP, and
   the CSUR 2025 survey's open challenge).
2. The core theorems are correct and machine-verified.
3. The construction's mechanism is appropriate, and its soundness argument for the *base* method
   is complete.
4. The applied contribution is concrete and measurable.
5. The defects found by the Red Team are **repairable** within the timeline, and none of them
   invalidates the core.

**Reviewer's note to the author.** The most valuable thing you can do in the next 24 weeks is
**not** to add more theory, but to (a) close the soundness gap on class merging, (b) get the
break-even measurement on real traces, and (c) write the security model properly. **Those three
items are what stand between this proposal and a published paper.** The theory you already have
is enough for a solid contribution.

**Next checkpoint:** week 24 (G4). The editor expects a report containing: the APEX
implementation, the fuzz-harness result (0 violations), the measured CAR vs. `LC` on identical
instances, the measured group-size distribution on real traces, and a statement of whether
\(k_{\text{eff}}\ge 4\) was achieved.
