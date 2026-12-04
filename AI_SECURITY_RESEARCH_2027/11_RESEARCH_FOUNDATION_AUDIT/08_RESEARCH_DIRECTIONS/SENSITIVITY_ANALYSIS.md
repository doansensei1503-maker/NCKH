# SENSITIVITY ANALYSIS — Phase 13

**Question:** does the recommended direction change when the evaluation weights
change? If the answer is "no, for every plausible weighting", the recommendation
is robust. If the answer is "it depends", the recommendation is fragile and the
audit must say so.

**Method.** Twelve candidate directions (D-A … D-L) were scored 1–5 on twelve
criteria with published weights (`RESEARCH_SCORING.csv`). Seven weighting
schemes were then applied to the *same* score matrix, and the resulting
rankings compared.

**Data:** `RESEARCH_SCORING.csv`, `SENSITIVITY_ANALYSIS.csv`.

---

## 1. The seven weighting variants

| Variant | What it changes | Rationale |
|---|---|---|
| `baseline` | Published weights (see `RESEARCH_SCORING.csv`) | The declared evaluation policy |
| `novelty_dominant` | Novelty ×2, all others ×0.85 | A reviewer who judges only originality |
| `feasibility_dominant` | Dataset + compute + solo + reproducibility ×2 | A single author with 52 weeks must deliver |
| `security_dominant` | AI-security relevance + significance ×2 | An IEEE S&P / USENIX Security programme chair |
| `math_dominant` | Mathematical + algorithmic depth ×2 | A PVLDB / TODS programme chair |
| `drop_dataset_penalty` | Dataset-accessibility weight set to **zero** | Tests whether the verdict is being driven purely by GAP-05 |
| `equal_weights` | All criteria weighted 1/12 | Removes the author's prior entirely |

---

## 2. Results

| Variant | Top 1 | Top 2 | Top 3 | D-A rank | D-C rank | D-D rank |
|---|---|---|---|---|---|---|
| `baseline` | **D-A** (4.010) | D-B (4.000) | D-C (3.990) | 1 | 3 | 4 |
| `novelty_dominant` | **D-A** | D-B | D-C | 1 | 3 | 4 |
| `feasibility_dominant` | **D-A** | D-B | D-C | 1 | 3 | 4 |
| `security_dominant` | **D-A** | D-B | D-C | 1 | 3 | 4 |
| `math_dominant` | **D-A** | D-B | D-C | 1 | 3 | 4 |
| `drop_dataset_penalty` | **D-A** | D-B | D-C | 1 | 3 | 4 |
| `equal_weights` | **D-A** | D-B | D-C | 1 | 3 | 4 |

**The ordering of the top three is invariant across all seven weightings.**

---

## 3. What the invariance actually proves — and what it does not

### What it proves

The ranking is **not** an artefact of the author's weight choices. A reviewer who
reweights toward feasibility, toward novelty, toward security, toward
mathematics, or removes the dataset penalty entirely, reaches the same top
three. The *set* of viable directions is robust.

### What it does NOT prove — the honest caveat

**The margin between the top three is 0.02 out of 5.00** — that is 0.4%. This is
**inside the noise** of a 1–5 subjective scoring matrix. A single one-point
change in any single score would reorder D-A, D-B and D-C.

So the invariance result must be read as:

> *"D-A, D-B and D-C are indistinguishable in this scoring model, and all three
> dominate the remaining nine directions under every weighting."*

It must **not** be read as:

> *"D-A is the best direction."*

The audit therefore does **not** select D-A on score. It selects a **decision
procedure** instead, and D-A/D-B/D-C are three *framings of the same core
project* that are chosen **late**, by evidence, not early, by preference.

See `RECOMMENDED_DIRECTION.md` for that procedure.

---

## 4. Directions that are robustly excluded

The nine excluded directions were excluded for reasons that **no reweighting
rescues**:

| Direction | Why no weighting rescues it |
|---|---|
| **D-G** General regular path constraints | CSUR §5.2 warns *no existing index supports general constraints*; automata-heavy; zero security content; score is low on `ai_security_relevance` (1) under **every** weighting |
| **D-H** Streaming / BIC sliding window | Requires add+delete, contradicting the append-only provenance model that is the project's premise. Structurally incompatible |
| **D-I** Parallel / GPU index construction | Engineering-heavy, low novelty, needs GPU hardware the project may not have (`compute_feasible` = 2) |
| **D-J** GDBMS integration | Requires a complete graph engine; explicitly framed by CSUR §5.5 as *largely unexplored* — but it is an engineering project, not a research contribution, and `publication_potential` = 3 under every weighting |
| **D-F** Benchmark paper | Scores well on feasibility but only 2 on novelty and 3 on publication potential — a single-author benchmark is unlikely to be adopted; **retained as enabling work, not as the thesis** |
| **D-L** Property-graph indexes | A different data model; natural "future work" paragraph |
| **D-K** Trace instrumentation | Not a standalone paper — it is the enabling artefact for D-A's evaluation |
| **D-E** Pure security framing | Blocked by the unread TTP paper; crowded field (Fides, CaMeL, NeuroTaint, TTP) |
| **D-D** Measurement/tooling framing | Only 2 on novelty; a workshop paper in the worst case — but retained as the **fallback** and as the enabling work for GAP-06/GAP-07 |

**D-D deserves a note.** It ranks #4 in every weighting, which sounds
unremarkable. But it is the *only* direction whose deliverable is not
conditional on the three unresolved full-text readings (THREAT-6, THREAT-7,
THREAT-10) — because the differential fuzz harness (GAP-07) is needed
regardless of which framing wins. D-D is therefore not merely a fallback; it is
the **floor** of the project: it is work that must happen anyway and that
produces a publishable artefact on its own if the higher-risk directions fail.

---

## 5. The decisive sensitivity that the scoring model cannot express

The scoring matrix assigns point scores. But the audit's central finding is that
**three binary unknowns** dominate every continuous score:

| Unknown | If it resolves *against* the project | If it resolves *for* it |
|---|---|---|
| **THREAT-6** TODS 2021 already has partial+sound+dynamic+LCR | The *indexing* thesis collapses → fall back to D-D / D-E | D-B/D-C confirmed as open |
| **THREAT-7** ICDE 2023 recursive-label index is partial+sound+dynamic | The gap narrows to unstructured labels only → weaker but survives | Gap confirmed |
| **THREAT-10** TTP shows certified absence unattainable across sessions | The *security* thesis collapses → fall back to D-B (pure graph) | Security framing confirmed |

These are **not** captured by the 1–5 scoring model, and no weighting scheme
can express them. They are the reason the final verdict is **CONDITIONAL GO**
rather than GO, and the reason `GO_NO_GO_DECISION.md` defines explicit
week-by-week kill criteria rather than a single up-front judgement.

---

## 6. Conclusion

| Question | Answer |
|---|---|
| Is the ranking weight-dependent? | **No.** The top-three *set* and order is invariant across 7 schemes. |
| Is D-A robustly the best? | **No** — the margin over D-B/D-C is 0.4%, inside scoring noise. |
| Is D-A robustly *a* leading candidate? | **Yes.** It leads under every scheme tested. |
| What actually selects the direction? | The three full-text readings (THREAT-6/7/10) and the fuzz-harness result — not the score. |
| Are the nine excluded directions robustly excluded? | **Yes**, for structural reasons that no reweighting changes. |
