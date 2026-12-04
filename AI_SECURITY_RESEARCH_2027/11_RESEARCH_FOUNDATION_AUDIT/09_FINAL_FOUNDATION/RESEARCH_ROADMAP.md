# RESEARCH ROADMAP — Phase 14

**Duration:** 52 weeks from project start (assume **2027-01-04**, Monday).
**Author count:** 1.
**Structure:** 6 phases, 3 hard decision points, 1 buffer phase.

**Status:** a plan. Nothing here has been started.

**Week numbering convention.** Week 1 = 2027-01-04 to 2027-01-10. All dates
assume a Monday start.

---

## 1. Phase overview

| Phase | Weeks | Dates | Focus | Exit criterion |
|---|---|---|---|---|
| **P0** Decisive readings | 1–4 | 2027-01-04 → 2027-01-31 | Read the 4 Tier-1 papers; audit the prototype | **K1, K2 decided** → `REVISED_DECISION.md` |
| **P1** Semantics & oracle | 5–8 | 2027-02-01 → 2027-02-28 | Formal three-valued semantics; brute-force reference implementation | Semantics document + oracle passing self-consistency tests |
| **P2** Certification harness | 9–16 | 2027-03-01 → 2027-04-25 | Differential harness; run against the existing prototype; fix defects | Harness runs green over ≥10^5 trials; F-01/02/03 fixed or documented |
| **P3** Index design & theory | 17–26 | 2027-04-26 → 2027-07-04 | Index, soundness proof, characterisation, amortisation | **K3, K4 decided** |
| **P4** Evaluation & data | 27–36 | 2027-07-05 → 2027-09-05 | Baselines, synthetic generator, instrumentation attempt, measurement | **K5 decided**; full evaluation table produced |
| **P5** Writing & artefact | 37–52 | 2027-09-06 → 2027-12-26 | Paper, artefact package, submission, artefact evaluation | Submitted + artefact released |

**Buffer:** Weeks 45–48 (2027-11-15 → 2027-12-06) are unallocated slack inside
P5.

---

## 2. Phase P0 — Decisive readings (Weeks 1–4)

**This phase decides the project.** It is the highest-leverage four weeks in the
entire timeline and must not be diluted by implementation work.

### Week 1 (2027-01-04)

- Read **R1** (CSUR survey) §2–§3 in full. Write a 1-page note on the exact
  definition of "partial index" and "false negative" as *this literature* uses
  them. → **K-1a**
- Read **R2** (DLCR) §4.1.6 (the false-negative passage) and §5 (the index
  construction). Note the space bound. → **K-1b**
- **Deliverable:** `NOTES/W01_dlcr_csur.md`

### Week 2 (2027-01-11)

- Read **R3** (SEA 2025) in full — the append-only exact index. Establish the
  precise boundary: what it does, at what cost, and why it does not certify
  negatives in a partial regime. → **K-1c**
- Read **R4** (Landmark Indexing) §3–4. Note the false-positive direction.
  → **K-1d**
- **Deliverable:** `NOTES/W02_sea2025_landmark.md`

### Week 3 (2027-01-18)

- Read **R5** (TODS 2021) in full. → **K-2a**
- Read **R6** (ICDE 2023, IFCA) in full. → **K-2b**
- Read **R7** (TTP) in full. → **K-2c**
- **Deliverable:** `NOTES/W03_decisive_readings.md` — a table of the three
  papers × {scope, mechanism, soundness, dynamism, labels, partiality,
  certificates negatives?} × {does it kill D-A?}

### Week 4 (2027-01-25)

- **Decision meeting with yourself.** Answer K1 and K2 explicitly, in writing.
- Prototype audit: read the existing implementation; list every place the
  soundness argument could fail. Cross-check against F-01/F-02/F-03.
- **Deliverable:** `REVISED_DECISION.md` — the branch is fixed.
- If D-A: begin the venue shortlist. If D-B/D-C: begin the theory reading list
  (Tier 2 R9–R13).

### Risk in P0

- **The readings might reveal a collision.** That is the *purpose* of P0, and
  it is why it is a decision point rather than a task. If it happens, the
  pivot is prepared and costs one week, not the project.

---

## 3. Phase P1 — Semantics & oracle (Weeks 5–8)

**Goal:** a precise, executable definition of what the index will answer, plus
an independent implementation of the semantics that the index will later be
checked against. This phase contains no index design.

### Week 5 (2027-02-01)

- Formalise the three-valued semantics (O1). Define the label languages
  (monotone, conjunctive, regular). State the soundness condition.
- **Deliverable:** `PAPER/semantics.md` — theorem-ready, with the soundness
  condition as a boxed definition.

### Week 6 (2027-02-08)

- Implement the **reference semantics**: brute-force DFS over all paths,
  returning the set of satisfiable label sets per (s,t) pair. Small graphs
  only; correctness over speed.
- Include an independent brute-force *set-of-paths* implementation as a
  cross-check for the *set-of-label-sets* implementation.

### Week 7 (2027-02-15)

- Property tests for the oracle: `TRUE` ⟺ ∃ path; `FALSE` ⟺ ¬∃ path; and the
  monotone-language consistency property (if \(P \in \mathcal{P}\) then
  \(P' \subseteq P\) also matches any path matching \(P\)).
- Fuzz against random small DAGs.

### Week 8 (2027-02-22)

- Write the **brute-force baseline** properly — it is both the oracle *and* a
  published baseline for the evaluation. Measure its cost profile (it is the
  break-even reference).
- **Deliverable:** `src/oracle/`, `src/baselines/dfs/`, passing test suite.

---

## 4. Phase P2 — Certification harness (Weeks 9–16)

**This phase is unconditional.** It is the contribution that survives every
kill criterion (K1–K5). It is also the fastest way to *discover* whether the
intended design is sound, because a differential harness finds soundness
defects that a paper proof will not.

### Week 9–10 (2027-03-01 → 2027-03-14)

- Build the harness: random graph generator (labelled DAGs, controllable label
  product), random query generator, differential comparison between the
  prototype index and the oracle.
- **Deliverable:** `src/harness/` with a CLI.

### Week 11 (2027-03-12) — **K5 checkpoint (partial)**

- Attempt the **synthetic labelled-DAG generator** as a standalone, publishable
  artefact (separate from the harness). If the generator is working by
  2027-03-12, the dataset risk is materially reduced.

### Week 12 (2027-03-19) — **K3/K4 checkpoint**

- Run the harness against the **existing** prototype.
- **Expected outcome:** F-01 (stale frontier), F-02 (class-merging
  under-approximation), and F-03 (stale closure) surface. This is a success
  for the harness, not a failure of the project.
- Fix what is fixable in the prototype. Whatever remains, document precisely.

### Week 13–14 (2027-03-22 → 2027-04-02)

- Extend the generator: label-product size control, reachability-ratio control,
  policy selectivity control. These three knobs are what make the evaluation
  meaningful.

### Week 15–16 (2027-04-05 → 2027-04-16)

- Scale the harness to ≥10^5 trials; get it green.
- Write the harness as a standalone specification document — it is an artefact
  contribution in its own right.
- **Deliverable:** `src/harness/`, `harness/SPEC.md`, defect log.

### **K5 decision — 2027-03-05 (Week 10)**

Fire if neither a working synthetic pipeline nor a credible instrumentation
prototype exists. Pivot to D-D.

---

## 5. Phase P3 — Index design & theory (Weeks 17–26)

The core research phase. Nothing before this phase may begin index design.

### Week 17–19 (2027-04-19 → 2027-05-07)

- Implement the candidate index (antichain-of-label-sets per node).
- Run it against the harness daily. A design that cannot pass the harness
  within three weeks is not a design.
- Work on **T1** (the soundness proof) in parallel — the proof and the
  implementation check each other.

### Week 20–22 (2027-05-10 → 2027-05-28)

- **T2**: space characterisation.
- **T3**: the lower bound / impossibility attempt. This is the hardest part of
  the project. Approach it adversarially: try to *construct* a hard family
  where any sound-partial index must be complete.

### Week 23–24 (2027-05-31 → 2027-06-11)

- **T4**: amortised update bound.
- **T5**: maximality of the three-valued semantics (stretch; cut if needed).

### Week 25–26 (2027-06-14 → 2027-06-25)

- Consolidate the results. Write the theoretical section skeleton with real
  proofs (or a precise statement of what failed).
- **Deliverable:** `PAPER/theory.md` with every lemma proved.

### **K3 / K4 decision — 2027-03-19 (Week 12), revisited at 2027-07-04 (end of Week 26)**

- **K3 fires** if T1 cannot be made rigorous.
- **K4 fires** if the label product is measured to destroy sound-partiality.
- Both → pivot to D-C or D-D.

---

## 6. Phase P4 — Evaluation & data (Weeks 27–36)

### Week 27–29 (2027-07-05 → 2027-07-25)

- Implement the baselines: DLCR (or a faithful re-implementation with the
  original authors' structure), SEA 2025, Landmark, DAGGER, DBL.
  - **Note:** re-implementing five baselines is 3 weeks of work. If time
    pressures, prioritise: brute-force DFS → DLCR → SEA 2025 → Landmark. The
    first two are the ones that decide the paper's claim.
- Assemble the standard graph benchmark datasets.

### Week 30–32 (2027-07-26 → 2027-08-15)

- Run the evaluation: CAR, soundness rate, latency curves, break-even points,
  index space, amortised update cost.
- Sweep the three generator knobs (label product, reachability ratio, policy
  selectivity).

### Week 33–34 (2027-08-16 → 2027-08-29)

- **Instrumentation attempt.** Build an agent-trace collector that emits a
  *causal provenance DAG with labels* from a real agent session. Budget-capped
  at 2 weeks. This is the enhancement, not the floor — abandon it if it is not
  working.

### Week 35–36 (2027-08-30 → 2027-09-12)

- Analyse. Write the evaluation section. Record the **negative results**
  explicitly — where the index loses to brute force, where it loses to DLCR.
- **Deliverable:** `PAPER/evaluation.md`, all raw results under `results/`.

### **K5 final — 2027-03-05 (Week 10); reinforcement 2027-09-05 (Week 36)**

---

## 7. Phase P5 — Writing & artefact (Weeks 37–52)

| Weeks | Dates | Activity |
|---|---|---|
| 37–38 | 2027-09-13 → 2027-09-26 | Full first draft of the paper |
| 39–40 | 2027-09-27 → 2027-10-10 | Figures, tables, the worked example; artefact README |
| 41–42 | 2027-10-11 → 2027-10-24 | **Internal adversarial review** — apply the `10_INDEPENDENT_REVIEW/` checklists to your own draft |
| 43–44 | 2027-10-25 → 2027-11-07 | Revision; prepare artefact package; check reproducibility from a clean checkout |
| 45–48 | 2027-11-08 → 2027-12-05 | **Buffer** — camera-ready, licence, DOI, artefact submission |
| 49–50 | 2027-12-06 → 2027-12-19 | Submission + artefact evaluation submission; camera-ready if accepted |
| 51–52 | 2027-12-20 → 2027-12-26 | Post-submission: package release, documentation, repository cleanup |

**Note on the submission venue.** The venue is chosen in Week 4, once the
branch is known. Deadlines are external to this roadmap and must be checked
at the time.

---

## 8. Critical path

```text
W1──W4   P0 readings ──┬── K1/K2 ──► branch fixed ──┐
                        │                              │
W5──W8   P1 semantics ──┼──────────────────────────────┤
                        │                              │
W9──W16  P2 harness ───┼── K3/K4/K5 ──────────────►──►┤
                        │                              │
W17──W26 P3 theory  ───┴── index + proofs ─────────────┤
                                                       │
W27──W36 P4 evaluation ────────────────────────────────┤
                                                       │
W37──W52 P5 writing + artefact ────────────────────────┘
```

**The critical path runs through P0 and P2.** If P0 decides the branch and P2
delivers the harness, the project is viable in every scenario. Everything else
is execution.

---

## 9. Effort allocation across 52 weeks

| Activity | Hours/wk (peak) | Total est. |
|---|---|---|
| Reading & notes | 8–12 (P0–P3) | ~330 |
| Implementation | 10–20 (P1–P4) | ~600 |
| Theory / proofs | 10–15 (P3) | ~130 |
| Evaluation | 15–20 (P4) | ~110 |
| Writing | 10–15 (P5) | ~140 |
| **Total** | | **~1,300 h** |

1,300 h over 52 weeks ≈ 25 h/week. **This is more than a full-time
commitment.** The plan is feasible only if:
- P0's decision is respected — no parallel "just start coding" attempt;
- the harness phase is not skipped — it is the fastest soundness check;
- one of the pivots is taken promptly if K1/K2/K3/K4 fires, rather than
  attempting to make the original thesis work.

**If the author has fewer than ~20 h/week available, the D-D branch (tooling +
harness + semantics) is the one that fits.** D-D needs roughly 600 h total.

---

## 10. Weekly checkpoint template

To be used for all 52 weeks. Copy into `NOTES/CHECKPOINT_YYYY-Www.md`.

```text
Week:            YYYY-Www
Branch:          D-A | D-B | D-C | D-D
Phase:           P0..P5

Completed this week:
- ...

Read this week:
- <paper> — <one-sentence takeaway>

Decisions made:
- <decision> — rationale

Open risks (updated):
- <risk> — <status change>

Next week:
- ...

Kill criteria status:
- K1: PENDING/DECIDED  K2: ...  K3: ...  K4: ...  K5: ...
```

---

## 11. What the author should never do

1. **Start implementing the index before the Week-4 decision.** The existing
   prototype already contains three soundness defects that a two-hour reading
   of DLCR §4.1.6 would have caught.
2. **Skip the harness.** It is unconditional, it finds real defects, and it is
   the fallback contribution.
3. **Write "we are the first"** anywhere. The audit supports a *gap*, not a
   priority claim.
4. **Report numbers that were not measured.** Not in a draft, not in a
   meeting, not as "illustrative".
5. **Continue past a fired kill criterion without writing the pivot
   decision.** The cost of pivoting late is the whole project.
6. **Let the security framing contaminate the graph framing.** They are
   different papers with different reviewers. One paper, one venue.
