# RECOMMENDED DIRECTION — Phase 13

## Verdict: **CONDITIONAL GO**

The project should proceed — but not on the framing it currently uses, and not
without a specific, dated set of kill criteria.

---

## 1. The recommendation in one paragraph

**Proceed with the SARC/APEX research programme, but restructure it as a
decision procedure rather than a fixed plan.** The core technical project —
*partial, dynamic, label-constrained reachability indexing with certified
negatives* — is supported by independent, top-tier evidence: the ACM Computing
Surveys 2025 survey (§5.1) states the exact gap in two sentences, and ICDE 2022
independently confirms the weakness of existing partial LCR indexes. However,
the framing must be narrowed (below), the AI-security claim must be made
conditional on reading one unread paper, and three dated kill criteria must be
in place before any design work begins.

---

## 2. What changes in the framing

### The claim as currently written (not supportable)

> *"Sound Absence Certificates for Label-Constrained Reachability in Dynamic
> AI-Agent Provenance Graphs"* — read as "the first such method".

### The claim that is supportable

> *"The first **partial**, **dynamic**, **label-constrained** reachability index
> whose **negative answers are certified** (no false negatives), with an
> amortised append-only update cost."*

Every one of the four adjectives is load-bearing, and every one of them is
already claimed by prior art individually:

| Ingredient | Already claimed by | Our differentiator |
|---|---|---|
| partial | Landmark (SIGMOD 2017), BFL-family | — |
| dynamic | DAGGER (2013), DBL (2021), SEA 2025 | — |
| label-constrained | Landmark (2017), P2H+ (2020), DLCR (2022) | — |
| certified negatives | BFL-family (plain, static) | **+ dynamic + labels** |
| **combination** | — | **not claimed by anyone** |

The paper must lead with the combination, and must include a table showing each
competitor's position on all five axes. This is not a cosmetic fix: the
combination is the entire contribution, and stating it precisely is what
distinguishes a top-tier paper from a rejected one.

### The three sentences to delete or rewrite

| Current text | Problem | Rewrite |
|---|---|---|
| "first dynamic label-constrained reachability index" | **False** — DLCR 2022 | "the first *partial* one" |
| "the first index with sound absence certificates" | **False** — BFL-family (CSUR §5.1) | "the first with certified negatives *for dynamic, label-constrained* reachability" |
| "guarantees the absence of any policy-violating flow" | Unproven; contradicted by the project's own F-01..F-03 defects | "is designed to certify the absence of a policy-violating flow, subject to the soundness theorem of §X and the empirical verification of §Y" |

---

## 3. The recommended structure (D-A → D-B/C, with D-D as the floor)

The score matrix could not separate D-A, D-B and D-C (margin 0.4%, inside
noise — see `SENSITIVITY_ANALYSIS.md` §3). The recommendation therefore is a
**structure**, not a single option:

```text
                    ┌──────────────────────────────────────────┐
                    │  PHASE 0 (Weeks 1–4)  DECISIVE EVIDENCE  │
                    │                                          │
                    │  • Read TODS 2021 (10.1145/3451159)      │
                    │  • Read ICDE 2023 (…2023.00013)          │
                    │  • Read TTP (10.5281/zenodo.20793383)    │
                    │  • Read M2HL (10.14778/3734839.3734840)  │
                    │                                          │
                    │  → These 4 readings select the framing.  │
                    └──────────────────┬───────────────────────┘
                                       │
        ┌──────────────────────────────┼──────────────────────────────┐
        │                              │                              │
   THREAT-6 & 7                 THREAT-10                    All clear
   clear                        negative                     (majority)
        │                              │                              │
        ▼                              ▼                              ▼
┌───────────────┐            ┌───────────────┐            ┌───────────────┐
│  D-B / D-C    │            │  D-B (pure    │            │  D-A (full    │
│  graph-only   │            │  graph) +    │            │  SARC/APEX)   │
│  framing      │            │  D-D          │            │  + D-D + D-K  │
└───────────────┘            └───────────────┘            └───────────────┘
```

**D-D (the differential certification harness) is unconditional.** It is needed
under every branch, it closes GAP-07, and it is a publishable artefact on its
own. It is the floor of the project, not a fallback.

---

## 4. Kill criteria (dated, specific, pre-committed)

These are written **before** the work starts so that the decision is not made
under sunk-cost pressure.

| # | Checkpoint | Criterion | If failed |
|---|---|---|---|
| **K1** | End of Week 4 | TODS 2021 and ICDE 2023 do **not** provide a partial, dynamic, label-constrained index with sound negatives | The indexing thesis is closed → **REVISE RESEARCH DIRECTION** to D-D + D-E, or **NO-GO** if the author does not want a tooling paper |
| **K2** | End of Week 4 | TTP does **not** establish that certified absence is unattainable for agents across sessions | The AI-security framing survives → proceed with D-A. If TTP **does** establish it → pivot to D-B (pure graph), and treat the security result as a *motivating negative finding* in the intro |
| **K3** | End of Week 16 | The differential fuzz harness finds **no** soundness violation in the (rewritten) prototype after the F-01/F-02/F-03 fixes, across ≥ 10⁵ randomized interleaved-insert/query trials | The soundness theorem is not achievable at this scale → **REVISE** toward D-C (impossibility/characterisation framing), which converts the failure into the contribution |
| **K4** | End of Week 26 | A sound-negative partial index exists **and** its space is sub-quadratic in the labelled case | The contribution degenerates to a complete index → **REVISE** toward D-C's characterisation result |
| **K5** | End of Week 34 | Either (a) a labelled evaluation dataset exists (via D-K instrumentation), or (b) the synthetic-generator + break-even analysis is judged sufficient by a co-author/advisor | The evaluation is not credible → narrow the venue to a workshop, or extend to D-F |

**Note on K3.** K3 is deliberately phrased so that *finding* a violation is not
a failure of the project — it is a successful outcome of the harness and a
trigger for D-C. The failure condition is "the violations cannot be fixed",
which would indicate the whole approach is unsound.

---

## 5. Why this is GO and not NO-GO

| Criterion | Assessment |
|---|---|
| Is the gap real? | **Yes** — stated by CSUR 2025 §5.1 in two sentences, corroborated by ICDE 2022, and consistent with the whole literature arc. This is the strongest finding of the audit. |
| Is the gap likely to be already closed? | **Unknown but bounded** — three specific papers, ~8–10 hours of reading, decide it. No other unknown has this profile. |
| Is the contribution publishable if the gap holds? | **Yes** — the combination (partial ∧ dynamic ∧ label-constrained ∧ certified) is not claimed by any of the 900 screened papers. |
| Is it feasible for one author in 52 weeks? | **Yes for D-B/D-C/D-D; moderate for D-A.** D-D alone is comfortably feasible. |
| Is there a floor if the risky parts fail? | **Yes** — D-D (harness + semantics) is unconditional and independently publishable. |

**Why this is not GO:** three decisive facts are unresolved, and one of them
(THREAT-10, TTP) could invalidate the *motivation* of the whole project. The
audit's own rules forbid marking a gate PASS without evidence.

---

## 6. The risk that cannot be scored away

**The dataset gap (GAP-05) is structural.** No further searching will close it.
Seven of twenty candidate datasets are accessible; all are tool-call
trajectories, not causal provenance graphs with edge labels and ground-truth
reachability. The choices are:

| Option | Cost | Consequence |
|---|---|---|
| **(a) Synthetic labelled DAGs only** | 2–3 weeks | Evaluation is on the same family as the baselines (standard graph benchmarks). Defensible for a PVLDB/TODS-style indexing paper. **Weakens the agent claim.** |
| **(b) Instrument an agent framework** | 6–10 weeks | Enables the agent evaluation. Costs ~15% of the budget. High variance. |
| **(c) Both** | 9–13 weeks | Best paper; tight schedule. |

**Recommendation: (c), with (a) as the committed floor.** Deliver (a) first and
treat (b) as an enhancement; if (b) slips, the paper is still complete. This
ordering is deliberate: it makes the schedule robust rather than optimistic.

---

## 7. Venue commitment

The project currently spans two communities. **A hybrid paper is the weakest
option** and is what most single-author papers straddling two communities get
rejected for. Commit to one:

| If the security claim survives (K2 passes) | Venue family |
|---|---|
| Primary | IEEE S&P or USENIX Security |
| Fallback | ACM CCS, NDSS, ACSAC |
| If the security claim fails (K2 fails) | |
| Primary | PVLDB or ACM TODS |
| Fallback | ICDE, EDBT, VLDB Journal |

Choosing the venue **before** writing determines which reviewer bench the
argument must satisfy, and therefore which framing (D-A vs D-B) is correct.

---

## 8. Immediate next actions (Week 1)

1. **Read the four decisive papers** (TODS 2021, ICDE 2023, TTP, M2HL). This
   is the single highest-value activity available. Everything else waits on it.
2. **Build the differential fuzz harness** (GAP-07) against the existing
   prototype. It will find the F-01/F-02/F-03 defects and it is the floor of
   the project.
3. **Rewrite the novelty claim** in `README.md` and the workspace framing
   documents using the four-adjective formulation in §2 above.
4. **Fix `SUCCESS_CRITERIA.md` P8** — replace "never costs more than brute
   force" (audit F-05: false) with a break-even condition.
5. **Choose the venue** (§7) and align the framing accordingly.
6. **Do not** begin the APEX implementation. Weeks 1–16 are evidence and
   infrastructure, not algorithm.

---

## 9. Final statement

> **CONDITIONAL GO.**
>
> Proceed. The gap is real and independently attested by a top-tier survey. The
> framing must be narrowed to the exact, supportable claim. Three dated kill
> criteria govern the first four weeks. The differential certification harness is
> unconditional and constitutes the project's floor. The dataset gap is
> structural and must be addressed by commitment to synthetic evaluation first,
> instrumentation second.
>
> This is a good project. It is not yet a proven project, and the difference
> between those two states is eight hours of reading.
