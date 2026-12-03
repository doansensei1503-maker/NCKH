# 11 — Research Decision

**Date:** 2026-12-03 · **Independent audit decision on SARC / APEX**

---

## 1. The decision

> # **CONDITIONAL GO**
>
> The research has genuine potential and a sound core, but it has **three unresolved defects** —
> two of them CRITICAL — that must be fixed before a manuscript is written, and **one
> research-integrity problem** (the bibliography) that must be fixed before anything else.

### 1.1 Why not GO

A GO requires that the central claims are supported. They are not, for three reasons:

1. **The algorithm as specified can certify the absence of a flow that exists.** The workspace's
   own Red-Team review found one instance of this (the class-merging argument, R1.1/M1). The
   audit found **two more**, and they are *more fundamental* because they occur **without class
   merging at all**:
   * **F-01** — a stale frontier is consulted after an insertion (CE-1);
   * **F-03** — a stale label closure is consulted after an insertion (CE-3).

   All three have the same root cause, and the root cause is a **false general principle** in
   the design: *"monotone growth under append-only ⇒ cached summaries stay sound."* That is
   sound for the **positive** answer and **unsound** for the **negative** answer, because a
   certified absence is precisely the answer that suppresses the fallback traversal.

2. **The closest prior art was read at abstract level only.** The landmark index is the paper
   the entire positioning depends on, and the survey's own §5.1 says it is *"a partial index
   without false positives"* — which corroborates the workspace's claim independently — but the
   workspace's own reviewer flagged this as **M11**, and it remains unaddressed.

3. **The bibliography is not citable.** 20 of 37 entries have `author = {Various authors}`; at
   least 12 titles do not match the archived papers; six cited works have **no archived source
   at all**. This is a research-integrity issue that is treated as severe by editors and will
   block acceptance on its own, regardless of the science.

### 1.2 Why not NO-GO

A NO-GO requires the central contribution to be invalid, insufficiently novel, or indefensible.
**None of those holds.**

| The core | Audit verdict |
|---|---|
| The **query semantics**, the **minimal-family characterisation** (Prop 3.3), the **exponential-size** corollary (Cor 3.4) | **All correct** |
| **Theorem A.1** (soundness of the label-closure certificate) | **Correct, and machine-verified** (23 112 triples, 0 unsound) |
| **Theorem A.2** (the degeneracy) | **Correct** |
| The **saturation proposition** | **Correct and elegant** — and the workspace even contains a self-correction where a first-draft counterexample appeared to break it and the author correctly re-checked |
| **Theorem A.5** (the target-aware ceiling) | **Correct** |
| **Proposition 6.3** (certified absence ⇒ sound skip) | **Correct**, given the TCB assumption (which must be stated) |
| The **gap** the research targets | **Verified verbatim** from the CSUR survey §5.1 |
| The **novelty** | **Defensible**, with the qualifiers the workspace already uses |

**And crucially:** the defects are **in the algorithm specification**, not in the **problem**,
not in the **core theorem**, and not in the **contribution**. They are repairable with localised,
well-understood changes — a version-gating mechanism, the removal of class merging, and an
incremental closure maintenance. `04_FORMAL_SOUNDNESS_PROOF.md` supplies the complete corrected
theorem, and `05_CORRECTED_APEX_ALGORITHM.md` supplies the specification that satisfies it.

### 1.3 The decisive comparison to the workspace's own decision

The workspace's editor already returned **CONDITIONAL GO** with mandatory conditions M1–M11. The
audit **agrees with the decision** and **extends the condition list**. The audit's independent
contribution to the condition list is:

| # | Condition | New? | Severity |
|---|---|---|---|
| **M1** | Class-merging soundness — or removal | *existing* | CRITICAL |
| **M11** | The landmark index verified in full text | *existing* | HIGH |
| **M5** | The break-even condition replaces "never costs more" | *existing* | HIGH |
| **A-1** | **A-1(i): fabricated titles/authors corrected for `actgov2026`, `vepa2026`, `progent2025`, `johnson2025useful` (archived, no network needed). A-1(ii): `ttp2025` and `budgetsubmod2025` verified or removed** | **NEW** | **BLOCKING** |
| **A-2** | **All placeholder authors and incorrect titles corrected** | **NEW** | **BLOCKING** |
| **N-1** | **The stale-frontier defect (F-01) fixed and verified** | **NEW** | **CRITICAL** |
| **N-2** | **The stale-closure defect (F-03) fixed and verified** | **NEW** | **HIGH** |
| **N-3** | **The interleaved dynamic fuzz harness built and passing 0 violations** | **NEW** | **BLOCKING** |
| **N-4** | **The original APEX (v1) run on the same instances, demonstrating the failure** | **NEW** | **HIGH** |
| **N-5** | **`RCACHE` / `RCACHE-INC` added as baselines** | **NEW** | **HIGH** |
| **N-6** | **The group-size distribution measured on real traces** | **NEW** | **DECISIVE** |
| **N-7** | **P8 restated as a measurement (P8′); P7 restated as P7′** | **NEW** | MEDIUM |
| **N-8** | **The CSUR open challenge quoted verbatim with a locator** | **NEW** | MEDIUM |
| **N-9** | **The AI-security related work expanded beyond 11 systems** | **NEW** | MEDIUM |

**N-3 and N-4 together are the single highest-leverage pair of work in the project.** They would
have caught every defect the audit found, and N-4 turns the defect into a *published result*
rather than a silent correction.

---

## 2. The evidence for the decision

### 2.1 What the audit verified as correct

| Item | Where | Status |
|---|---|---|
| Theorem A.1 (closure soundness) | `DEFINITIONS.md` §4 | **PROVED + machine-verified** |
| Theorem A.2 (degeneracy) | `DEFINITIONS.md` §4 | **PROVED** |
| Theorem A.3 (index soundness) | `DEFINITIONS.md` §4 | **PROVED** |
| Proposition 3.3 (minimal-family exactness) | `DEFINITIONS.md` §3 | **PROVED** |
| Corollary 3.4 (exponential size) | `DEFINITIONS.md` §3 | **PROVED** |
| Theorem A.5 (target-aware exactness) | `DEFINITIONS.md` §5 | **PROVED + measured** |
| Proposition 6.3 (sound skip) | `DEFINITIONS.md` §6 | **PROVED**, given A-TCB |
| The saturation proposition | `COMPLEXITY_ANALYSIS.md` §2.7 | **PROVED** |
| The CSUR §5.1 open challenge | `_CSUR_open_challenge_verbatim.md` | **Verified verbatim** |
| The workspace's security posture (no malicious code) | `01_TECHNICAL_AUDIT.md` §2 | **Verified by static analysis** |

### 2.2 What the audit found broken

| ID | Finding | Severity | Fixed in |
|---|---|---|---|
| **F-01** | The stale frontier is consulted after an insertion | **CRITICAL** | `05_CORRECTED_APEX_ALGORITHM.md` §3.4 |
| **F-02** | Class merging under-approximates a member's frontier | **CRITICAL** | §3.3, §4 — removed |
| **F-03** | The stale closure is used by the fast path | **HIGH** | §3.2 — incremental maintenance |
| **F-04** | The class-seeding rule is unspecified | HIGH | §3.3 — removed with the merge |
| **F-05** | "Never costs more than brute force" is false | HIGH | `06_COMPLEXITY_ANALYSIS.md` §4.2 |
| **F-06** | The amortised worklist does not maintain saturation | MEDIUM | §3.3 |
| **F-07** | `InsertEdge` performs a reachability query | MEDIUM | §3.1 — reverse adjacency |
| **F-08** | `QueryBatch` uses an undefined variable | MEDIUM | §3.5 |
| **F-09** | 20 placeholder authors, 12 wrong titles, 1 mis-citation | **HIGH** | `07_NOVELTY_AND_LITERATURE_AUDIT.md` §6 |
| **F-10** | The novelty risk register omits correctness risk | MEDIUM | `02_NOVELTY_AND_LITERATURE_AUDIT.md` |
| **F-11** | Notational inconsistencies | LOW | throughout |
| **CE-6** | `AdvancePolicy` deletes the wrong policies' frontiers | LOW | §3.6 |
| **CE-9** | No insertion-time cycle detection | MEDIUM | §3.1 |

### 2.3 The root cause, stated once

> **The design reasoned "monotone growth ⇒ cached summaries stay sound". For *absence*
> certificates that is false: staleness is an under-approximation, and under-approximation is
> the direction in which an absence certificate can be wrong.**
>
> One principle repairs all three defects: **every cached summary must be an over-approximation
> of the relevant true set at the moment of use.** The repair is a version/validity condition
> plus incremental closure maintenance plus the removal of class merging.

---

## 3. The five most important remaining problems

| # | Problem | Why it is the most important | Blocking? |
|---|---|---|---|
| **1** | **Build the interleaved dynamic fuzz harness and run it.** (N-3) | It is the instrument that would have found every defect, and it is the evidence the paper's central claim rests on. A paper asserting soundness under insertions with no such harness is not defensible. | **YES** |
| **2** | **Fix and verify the three soundness defects.** (N-1, N-2, M1) | Without them the paper's central claim is false, and false claims about security primitives are worse than no paper. | **YES** |
| **3** | **Correct the bibliography.** (A-1, A-2) | A wrong bibliography is treated as an integrity signal and will be rejected before the science is read. The data to fix it is already in the archive. | **YES** |
| **4** | **Measure the group-size distribution on real traces.** (N-6) | It is one measurement, and it decides whether the applied claim holds. If \(\bar g<2\), the paper must be reframed as an indexing contribution rather than a runtime-monitoring contribution. | **YES (for the framing)** |
| **5** | **Demonstrate that the original construction fails.** (N-4) | It converts a silent correction into a published finding, and it is the section that will make the paper memorable. | No — but it is the highest-value non-blocking item. |

**Two more, just below the line:**

6. **Obtain the landmark index in full text** (M11) — the positioning depends on it.
7. **Add `RCACHE`/`RCACHE-INC` as baselines** (N-5) — otherwise the paper's strongest competitor
   is never confronted, and a reviewer who thinks of it will raise it.

---

## 4. The recommended research direction

### 4.1 The direction

> **Reframe the paper from "a new index" to "a soundness result with an index".**

The most defensible version of this work is:

> **Section 1 — the problem.** Sound certified absence for label-constrained reachability on
> append-only provenance graphs is needed (the CSUR §5.1 gap; the NeuroTaint/Fides precision
> deficit). It is not obtainable from the existing partial indexes, because they are unsound in
> the negative direction.
>
> **Section 2 — the trap.** The natural construction — cache a \(\Psi\)-reachable set, certify by
> exclusion — is **unsound under insertions**. We give three minimal counterexamples and the
> general principle: *under-approximation is the unsafe direction for an absence certificate*.
>
> **Section 3 — the correction.** We give the corrected construction, the complete soundness
> theorem for the whole insertion stream, and the executable invariant set.
>
> **Section 4 — the measurement.** We give the certified-absence rate against the strongest
> baselines, the break-even analysis, and the workloads where the method loses.

**Why this framing is stronger.** The paper's contribution is no longer "we built an index that
is 10 % faster than brute force". It is **"we identified and corrected a subtle unsoundness in
the natural construction of an idea that the field has open, and we give the sound version with
a proof and a measured cost"** — which is a contribution a reviewer in *this* area recognises as
substantial, because the field's indexes are full of exactly this kind of subtlety, and because
a security primitive's soundness claim is not a small thing.

**And it is a contribution the author is uniquely positioned to make:** the workspace already has
the mathematical model, the verified baseline, the machine-checked theorem, the honest
epistemics, and — now — the counterexamples.

### 4.2 What to drop

| Drop | Reason |
|---|---|
| The trade-off characterisation (R2) in full generality | Out of reach; the restricted \(k=2\) version is the honest alternative. |
| The space lower bound (R1) as a contribution | The counting argument is flawed (see `06_COMPLEXITY_ANALYSIS.md` §8.1); demote to a remark with the corrected statement. |
| The "never costs more than brute force" claim | False. |
| "Amortised \(O(1)\) edge insertion" | False; the honest bound is \(O(mk+nk+\text{rebuild})\). |
| Class merging | Unsound; the space problem is better solved by the LRU cap, which also *improves* CAR. |
| Any Q1 ambition, for now | The theory does not support it yet. The \(k=2\) characterisation is the upgrade path. |

### 4.3 The target venue, revised

| Tier | Venue | Fit | Notes |
|---|---|---|---|
| **Primary** | *Journal of Information Security* (or *Int. J. Information Security*) | Strong | An applied security contribution with a soundness theorem fits well. **The quartile must be re-verified** (the workspace's own disclaimer says Scopus/WoS were not accessible). |
| **Primary alt.** | *Computing* / *Theoretical Computer Science* | Medium | Only if the \(k=2\) characterisation lands. |
| **Backup** | *ACM Computing Surveys* follow-up | Low now | The survey's §5.1 gap makes a *survey* on certified absence attractive later, once the primary work exists. |
| **Workshop** | IEEE S&P / USENIX Security workshops, CCS WiV, RAID | **High, and early** | **A workshop paper is a good intermediate milestone**: it forces the counterexamples and the soundness theorem into a short, verifiable form, and it gives feedback before the journal version. |
| **Not yet** | CCS, NDSS, IEEE S&P, USENIX Security | — | These require a security argument with an adversary model and a convincing attack/evaluation story. **M8 and M9 are not yet discharged.** |

> **Recommendation:** target a **workshop first** (RAID, WiV, or a security workshop), then the
> journal. The workshop paper is the natural home for §2 (the trap and the counterexamples) and
> the soundness theorem; the journal paper adds the full experimental campaign.

---

## 5. A realistic 12-month development plan

**Assumption:** the researcher is a single student with ~25–30 effective hours/week on this
project (the workspace's roadmap assumed up to 60; this audit assumes less, which is more
realistic and produces a safer plan).

### Phase 1 — Weeks 1–3: **Stop the bleeding** (the blocking fixes)

| Week | Task | Deliverable |
|---|---|---|
| 1 | **Correct the bibliography** (A-1, A-2): extract the real titles/authors/DOIs from the archive — this includes the three papers archived in full text but cited under invented titles (`actgov2026`, `vepa2026`, `progent2025`); verify or delete the two genuinely unarchived entries (`ttp2025`, `budgetsubmod2025`); fix the L1 mis-citation. | A citable `REFERENCES.bib`. **Start here — it is the cheapest high-risk item and it blocks every citation.** |
| 1–2 | Obtain the **landmark index** full text (M11); extract the exact false-negative statement with a page/section locator. | A quoted, located citation. |
| 2 | Build the **oracle** (O1/BFS, O2/enumeration) and the **z3 oracle** (O3); the agreement test. | `test_oracle_agreement.py` passing. |
| 2–3 | Build the **interleaved dynamic fuzz harness** (N-3), including the assertion set from `04_FORMAL_SOUNDNESS_PROOF.md` §9. | The harness, running against the **original** specification. |
| 3 | Run the harness against **APEX-v1**; confirm it produces false negatives (N-4). | **The demonstration.** If it does not, stop and re-derive the audit's analysis. |

> **Week 3 is the pivotal checkpoint.** If the harness does not reproduce the defects, the audit's
> central finding is wrong and the plan below changes.

### Phase 2 — Weeks 4–8: **The corrected implementation**

| Week | Task |
|---|---|
| 4–5 | Implement the corrected index: incremental closure (V1), version-gated frontiers (V2′-c), resumable growth, per-source frontiers with LRU eviction, cycle detection at insertion. |
| 5–6 | Implement the baselines: `BRUTE`, `MEMO`, `RCACHE`, `RCACHE-INC`, `LC`, `TGT-AWARE`, `LANDMARK-LITE`. |
| 6–7 | The regression suite CE-1…CE-9 as executable tests; the exhaustive sweep (\(n\le6, k\le3\)). |
| 7–8 | The fuzz campaign at scale (≥10 000 seeds); fix every violation until zero. |
| 8 | **Gate A:** zero false negatives; zero invariant violations; the oracle agreement holds. |

### Phase 3 — Weeks 9–16: **The data and the decisive measurement**

| Week | Task |
|---|---|
| 9–11 | **The dataset** (N-6): search for public agent traces with explicit causal edges; build the instrumented self-generation harness as the fallback; build the `SYN-AGENT` family. |
| 11–12 | **The group-size measurement** on whatever traces are available — even synthetic ones. **This decides the paper's framing.** |
| 12–14 | The full experimental matrix: 15 scenarios × 9 baselines, paired, with the instance registry. |
| 14–15 | The scaling runs (\(n=10^5, 10^6\)); the memory profile. |
| 15–16 | The end-to-end evaluation: sink analyses actually skipped, and the LLM-call cost saved. |
| 16 | **Gate B:** the break-even measured; the pre-registration archived and dated. |

### Phase 4 — Weeks 17–24: **The paper**

| Week | Task |
|---|---|
| 17–18 | The manuscript: §1 problem, §2 the trap and the counterexamples, §3 the corrected construction, §4 the soundness proof. |
| 19–20 | §5 the experiments; the tables; the figures. |
| 21 | §6 the security model (M8: TCB and adversary) and the semantic-dominance assumption (M9). |
| 22 | §7 limitations; §8 conclusion. **The limitations section must include the defects in the first design.** |
| 23 | Internal review: re-run the audit's method on the new manuscript. |
| 24 | **Submit to the workshop.** |

### Phase 5 — Weeks 25–36: **The journal version**

| Week | Task |
|---|---|
| 25–30 | Extend with the full experimental campaign, the scaling study, and the expanded related work (N-9). |
| 31–33 | **The \(k=2\) restricted characterisation** (the R2 substitute) — the main theoretical upgrade. |
| 34–35 | The artefact: the Docker image, the DOI, `REPRODUCE.md` tested by a second person. |
| 36 | **Submit to the journal.** |

### Phases 6–12 — Months 7–12

* **Months 7–8:** the review response; the camera-ready; the artefact publication.
* **Months 9–10:** the **workshop → journal** extension; the k=2 theorem; a follow-up on the
  **deletion** case (the one thing the append-only assumption excludes) — a good second paper.
* **Months 11–12:** the Viettel Digital Talent submission; the portfolio update.

### 5.1 The risk register for this plan

| # | Risk | Probability | Impact | Mitigation |
|---|---|---|---|---|
| R1 | **No real dataset** | **HIGH** | The applied claim degrades to synthetic | The fallback is built in Phase 3; the claims are explicitly restricted |
| R2 | The harness does **not** reproduce the defects | LOW | The paper's premise changes | Week 3 is a hard checkpoint; the plan has a branch |
| R3 | The group-size mean is **< 2** | MEDIUM | The framing becomes "indexing", not "runtime monitoring" | Measured in Phase 3; the paper is reframed honestly |
| R4 | The related work moves on | MEDIUM | The novelty narrows | The round-3 re-check at month 8; the gap is a survey-stated open challenge, which is stable |
| R5 | Scope creep into the \(k=2\) theorem | MEDIUM | The journal version slips | It is explicitly deferred to Phase 5 |
| R6 | The single-author load | **HIGH** | Everything slips | The plan assumes 25–30 h/wk, not 60 |
| R7 | The clean-room setup is delayed | MEDIUM | Everything blocks | Do it in Phase 1, not later — it is a 1-day task |

---

## 6. The publication strategy

| Stage | Venue | Length | Timeline | Gate |
|---|---|---|---|---|
| **1** | **A workshop** (RAID, CCS WiV, IEEE S&P workshop, or a security workshop) | 6–8 pages | **Month 6** | Zero false negatives; the counterexamples demonstrated; the soundness theorem complete |
| **2** | **The journal** (JISA / IJIS / *Computing*) | 25–35 pages | **Month 9** | The full campaign; the scaling study; the expanded related work; the k=2 theorem |
| **3** | **A follow-up** on the deletion case | — | Month 12+ | The append-only limitation removed |

### 6.1 The rules for the manuscript

| # | Rule |
|---|---|
| 1 | **Claim only what is proved.** The workspace's M2 already says this; the audit insists. Every complexity claim must match `06_COMPLEXITY_ANALYSIS.md`. |
| 2 | **Include §"Adversarial analysis of our own construction"** — the three counterexamples and the corrected invariant. |
| 3 | **Report the workloads where the method loses.** |
| 4 | **Quote the CSUR open challenge verbatim with a locator.** |
| 5 | **State the TCB and the adversary model** (M8) and the semantic-dominance assumption (M9). |
| 6 | **Report the fuzzing scope**, and say plainly that fuzzing is evidence, not proof. |
| 7 | **Do not use system names as paper titles.** |

---

## 7. The skills and mathematical foundations the researcher must acquire

**Assessed against the workspace's stated profile** (3rd-year SE student, basic Python,
willing to learn). The audit's assessment is more demanding than the workspace's roadmap implies,
because the defects show that the *verification* skill matters more than the *implementation*
skill.

### 7.1 Essential (blocking for the next 8 weeks)

| # | Skill | Why | Concrete target |
|---|---|---|---|
| **S1** | **Reading a formal specification adversarially** — tracing a pseudocode against a stated invariant, and finding where they diverge | **This is the single skill that would have prevented all three defects.** The audit's method: pick an invariant, ask "what does the code do when this is false?", and check whether the code can observe it. | Trace 3 published algorithms this way. |
| **S2** | **Differential and property-based testing** | The harness is the deliverable; the skill is building one that *can fail*. | Write a harness with a mutation-test: deliberately break the index and confirm the harness catches it. |
| **S3** | **Graph theory: reachability, transitivity, DAG algorithms, topological order** | Needed for the frontier, the closure, and the cycle check. | Graham, Knuth & Patashnik ch. 10; Diestel ch. 2–3. |
| **S4** | **Proof technique: induction over an operation sequence** | Theorem S is an induction over the insertion stream. | Write the induction for a simpler case (the closure only). |
| **S5** | **The CSUR taxonomy of partial indexes** — false positives vs. false negatives, and which direction a security primitive needs | The paper's entire framing. | Re-read the survey's §2 and §5.1 and reproduce the workspace's gap statement from it. |
| **S6** | **Reading a systems security paper critically** — threat model, TCB, semantic gap | M8, M9. | Read the Fides and PACE papers and write the TCB for each. |

### 7.2 Important (blocking for the journal version)

| # | Skill | Why | Target |
|---|---|---|---|
| **S7** | **Enumerative combinatorics**: the Sperner theorem, the antichain bound \(\binom{k}{\lfloor k/2\rfloor}\), monotone Boolean functions | Corollary 3.4 and the \(k=2\) characterisation. | Learn the Sperner bound and its proof; then the Dedekind numbers. |
| **S8** | **Z3 / SMT** | The third oracle (M6). | The z3 Python API; encode the path-existence query. |
| **S9** | **Amortised analysis** — the potential method | The update bound, the rebuild term. | Notes by Tarjan; the CLRS amortised chapter. |
| **S10** | **Academic English and citation hygiene** | A wrong bibliography blocks acceptance. | Every citation checked against the source. |
| **S11** | **Experimental design**: paired comparison, non-parametric testing, pre-registration | The protocol in `08_EXPERIMENTAL_PROTOCOL.md`. | The pre-registration as an actual dated artefact. |

### 7.3 Useful (for the second paper and the follow-up)

| # | Skill | Why |
|---|---|---|
| S12 | **Dynamic graph algorithms** — the incremental transitive-closure technique, and what breaks under deletions | The follow-up paper; and the "what breaks the bounds" section. |
| S13 | **Abstract interpretation / monotone Datalog** | The reviewer asked for a rigorous reduction-or-non-reduction discussion (S2). |
| S14 | **Information-flow lattices** | The flat label set generalises to a lattice (S9 of the workspace's editor). |
| S15 | **Statistics for systems experiments** | The CI and the power analysis. |

### 7.4 The critical observation

> **The audit's three defects are not knowledge deficits in graph theory or security. They are
> defects in *verification discipline* — the failure to check an implementation against its own
> stated invariants.**
>
> The researcher has, commendably, invested in mathematics (the model is rigorous), in literature
> work (the protocol is sound), and in planning (the roadmap is detailed). What was missing was
> the step that connects them: **machine-checking the implementation against the invariants.**
>
> **The most valuable single skill to acquire in the next three months is therefore not a new
> theorem or a new algorithm — it is the habit of writing an executable assertion for every
> invariant, and running it.** The workspace's `CheckInvariants` pseudocode already exists and was
> never implemented. **Implementing it would have caught all three defects.**

---

## 8. The final statement

> **The research is worth doing, the mathematics is largely right, the gap is real and
> verifiable in the field's own survey, and the failure mode the audit found is exactly the kind
> of subtle unsoundness that makes a security-index contribution valuable.**
>
> **But it is not ready.** Two CRITICAL defects remain in the algorithm specification, the
> bibliography is not citable, and — most importantly — **there is no executable verification
> that the implementation matches the mathematics.** The original design's strongest idea was
> right; its management of the cache was not.
>
> **The decision is CONDITIONAL GO, with the conditions listed in §1.3, and with the first month
> spent entirely on the blocking items: the bibliography, the oracle, and the harness.** The
> workspace's own editor wrote that *"the theory you already have is enough for a solid
> contribution."* The audit agrees — and adds: **the theory is enough; the verification is not
> yet.**

---

## Appendix — the condition list, consolidated

### Blocking (must be discharged before a manuscript is drafted)

| # | Condition | Verification |
|---|---|---|
| **A-1** | The fabricated titles/authors for `actgov2026`, `vepa2026`, `progent2025`, `johnson2025useful` corrected from the archived full text; and `ttp2025` and `budgetsubmod2025` verified (full text archived) or removed, with every dependent claim removed | A citation audit; the artefact's `REFERENCES.bib` has no placeholder authors, no fabricated titles, and no unarchived entry |
| **A-2** | All 20 placeholder authors and all incorrect titles corrected | A bibliography check that fails on "Various authors" or a missing DOI |
| **M11** | The landmark index obtained in full text; its false-negative property quoted with a page/section locator | The quoted passage in the manuscript |
| **N-1** | The stale-frontier defect fixed: a version-gated frontier and resumable growth | CE-1 in the regression suite, passing |
| **N-2** | The stale-closure defect fixed: incremental closure maintenance as a superset | CE-3 in the regression suite, passing |
| **M1** | Class merging removed, or a proved containment lemma | I4 deleted; the space argument re-derived |
| **N-3** | The interleaved dynamic fuzz harness built; ≥10 000 seeds; **0** false negatives; **0** invariant violations; O1 ≡ O2 ≡ O3 | `results/fuzz.json` |
| **N-4** | The original APEX (v1) run on the same instances; **≥1** false negative demonstrated | `results/fuzz-v1.json` |
| **M5** | The break-even condition replaces "never costs more"; the group-size distribution measured | The measured distribution + the corrected claim |
| **M8** | The TCB and the adversary model stated | The security-model section |
| **M9** | The semantic-dominance assumption stated; the confusion matrix produced | The security-evaluation section |

### Required (before submission)

| # | Condition |
|---|---|
| **N-5** | `RCACHE` / `RCACHE-INC` / `MEMO` added as baselines |
| **N-6** | The group-size distribution measured on real traces |
| **N-7** | P8 → P8′ (a measurement), P7 → P7′ (a slope within [0.9, 1.1]) |
| **M2** | The abstract and contribution list describe only what is proved |
| **M3** | The lower bound restated as a remark, with the corrected counting argument |
| **M4** | The compositional-soundness theorem for the index + fallback |
| **M6** | The three oracles agree |
| **M7** | The scale experiments, with the extrapolations labelled |
| **M10** | The {Fides, PACE, NeuroTaint, PCAS, AgentGuard, APEX} contrast table |
| **N-8** | The CSUR open challenge quoted verbatim with a locator |
| **N-9** | The AI-security related work expanded beyond 11 systems |
| **S1–S10** | The workspace's own pre-manuscript conditions |

---

*Next: `12_CHANGELOG.md` — the complete record of what this audit changed, and what it did not.*
