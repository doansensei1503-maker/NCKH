# Success Criteria — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03

**These criteria are pre-registered.** They are copied verbatim from the experimental plan and
fixed **before** any experiment is run. Failure to meet a criterion is reported as a failure, not
redefined.

---

## 1. Hard constraints (violation = the approach is invalid)

| ID | Criterion | Verification |
|---|---|---|
| **H1** | **Zero unsound certified absences** across the entire fuzz suite (all configurations, all seeds, all adversarial triples). | Fuzz harness counts violations; must be exactly 0. |
| **H2** | **Zero missed policy-relevant flows** on real agent traces vs. the exact monitor. | Trace-level comparison; must be exactly 0. |
| **H3** | The degenerate case \(s=t\) is **never** certified absent. | Explicit test case + property check. |
| **H4** | Every published complexity claim is either proved in the paper or cited to a verified source. | Manual audit against `COMPLEXITY_ANALYSIS.md`. |
| **H5** | Every "we compare with X" baseline is labelled with its fidelity level, and simplified reimplementations are never used for a performance claim. | Checklist in `BASELINE_PLAN.md`. |

**A violation of H1 or H2 is fatal.** No amount of positive performance results compensates for
unsoundness, because unsoundness is precisely what the paper claims to eliminate.

---

## 2. Primary performance criteria

| ID | Criterion | Threshold | Rationale |
|---|---|---|---|
| **P1** | **CAR of APEX > CAR of `LC`** on the primary synthetic configuration, with a Holm-corrected Wilcoxon \(p < 0.05\) and rank-biserial \(|\rho| \ge 0.2\). | significant improvement | APEX must beat the sound baseline; otherwise the contribution is void |
| **P2** | **CAR of APEX ≥ 70 %** on the primary synthetic configuration (moderate budget: `c_max` = 64, `κ_cap` = ∞). | 70 % | the pre-registered operating point |
| **P3** | **CAR of APEX ≥ 55 %** on real agent traces (or on the synthetic `SYN-AGENT` family if no real traces are available — **with the substitution explicitly stated**). | 55 % | the realistic regime is harder |
| **P4** | **Sink-analysis reduction ≥ 50 %** vs. `NEUROTAINT-STYLE` on the primary trace dataset. | 50 % | the application-level effect |
| **P5** | **Index space** at \(n = 10^5, m = 5\cdot10^5\): APEX ≤ 50 MB, i.e. **≥ 2 orders of magnitude** below the \(O(nm)\) bound of DLCR and **≥ 3 orders** below the exact antichain index. | 50 MB | the space claim |
| **P6** | **Certified-query latency** = \(O(1)\): the p95 certified-query time must not grow with \(n\) (Spearman correlation between latency and \(n\) must be \(|\rho| < 0.3\), with a flat trend). | \(|\rho| < 0.3\) | verifies the \(O(1)\) claim empirically |
| **P7** | **Amortised update**: cumulative update time is linear in \(m\) (linear fit \(R^2 \ge 0.95\) on the log-log slope of cumulative time vs. \(m\) over the range \(m \in [10^4, 10^6]\)). | \(R^2 \ge 0.95\) | verifies the amortised bound |
| **P8** | **APEX never costs more than `BRUTE` per query** (worst case, including frontier-abandonment cases). | ≤ 100 % | the "never worse" guarantee |

---

## 3. Comparative criteria (vs. the closest prior work)

| ID | Criterion | Threshold | Note |
|---|---|---|---|
| **C1** | APEX's space is **strictly better** than the complete-index bound: \(O(n+m)\) vs. \(O(nm)\). | provable | **not** an empirical criterion — a theorem |
| **C2** | APEX's certified absences are sound; the landmark mechanism's are not (measured unsound rate > 0). | measured | the differentiating axis |
| **C3** | APEX's CAR is **strictly greater** than `LC`'s (which is 26.5–39.0 % measured). | > 39.0 % | ties to the measured baseline |
| **C4** | APEX's space is **≤** `LC`'s × 10 (both are small), so the extra power is not bought with disproportionate space. | ≤ 10× | sanity check |

**Explicitly NOT claimed (see the honest-claim structure in `05_ALGORITHM/ALGORITHM_COMPARISON.md`
§8):**
* ✗ "APEX is faster than the landmark index" — **not claimed**, not measured, not true in general.
* ✗ "APEX is faster than DLCR" — **not claimed**; DLCR's published query cost is not
  empirically reproduced by us.
* ✗ "APEX is applicable to general (non-DAG) graphs" — **not claimed**; the DAG assumption is
  used.
* ✗ "APEX works when label diversity is 1" — **explicitly out of scope** (counterexample 2.7).

---

## 4. Theory criteria

| ID | Criterion | Status |
|---|---|---|
| **T1** | The soundness theorem is proved **and** machine-verified on a large sample. | **✔ already achieved** (23 112 triples, 0 unsound) |
| **T2** | The degenerate case is identified, quantified, and fixed. | **✔ already achieved** |
| **T3** | The amortised-update bound is proved. | **✔ already achieved** (`COMPLEXITY_ANALYSIS.md` §2.9) |
| **T4** | A **space lower bound** is proved (Theorem R1), at least in a restricted setting. | **target**; if not achieved, the paper is submitted as a *systems/empirical* contribution with a clearly marked open problem |
| **T5** | A **budget/CAR trade-off theorem** (Theorem R2) is proved, at least in a restricted setting (e.g. laminar label algebra, Fallback F2). | **target**; same fallback logic as T4 |
| **T6** | The construction is **not** merely a combination of two published algorithms; the novelty decomposition is documented. | **✔ in `05_ALGORITHM/PROPOSED_ALGORITHM.md` §10** — must survive the Red-Team review |

**Note on T4/T5.** The editor's decision (see `09_PEER_REVIEW/FINAL_EDITOR_DECISION.md`) is
**CONDITIONAL GO** precisely because T4 and T5 are not yet proved. The fallback (F5: an empirical
systems contribution with the soundness theorems) is a **publishable outcome on its own**. The
paper will state clearly which of T4/T5 were achieved.

---

## 5. Go/No-Go decision rules

### 5.1 At the week-24 gate (end of Phase 5 — algorithm design)

| Condition | Decision |
|---|---|
| APEX prototype implemented and passes the fuzz harness with 0 violations on ≥ 10⁴ random triples | **continue** |
| Prototype cannot achieve CAR > `LC`'s CAR on any configuration | **FAIL** — narrow to Fallback F5 (empirical systems paper) or reconsider |
| No dataset with \(k_{\text{eff}} \ge 4\) found | **CONDITIONAL** — restrict claims to the multi-label regime, proceed with synthetic + `SYN-AGENT` |
| Amortised-update proof not achievable | **CONDITIONAL** — use the recompute-on-change bound (Fallback F4) |

### 5.2 At the week-36 gate (end of Phase 8 — experiments)

| Condition | Decision |
|---|---|
| H1 violated anywhere | **FAIL — stop and fix**; the campaign must be re-run |
| P1 not met | **FAIL** — the contribution is void; write up the negative result honestly and consider a different topic |
| P2 and P3 both missed but P4 met | **CONDITIONAL** — a systems paper with an application-level effect |
| P4 missed on real traces | **CONDITIONAL** — report on `SYN-AGENT` only, with the limitation stated |
| All of H1–H5, P1–P4 met | **GO — write the paper** |

### 5.3 At the week-44 gate (end of Phase 9 — writing)

| Condition | Decision |
|---|---|
| The novelty round-3 search finds a paper that solves the same problem with the same method | **FAIL / pivot** — reconsider the framing; if the overlap is partial, reframe as an engineering + empirical contribution |
| All results reproducible from the committed scripts | **GO — submit** |

---

## 6. What counts as "publication-worthy" (the honest threshold)

The paper is worth submitting if **any** of the following holds:

* **(A)** H1–H5 hold, P1–P5 hold, and T1–T3 hold → a **complete algorithms contribution**
  (index construction + soundness + amortised bound + experiments). Target: Q1/Q2 algorithms or
  index journals.
* **(B)** H1–H5 hold, P1, P4, P6–P8 hold, T1–T3 hold, but T4/T5 are not proved → a **sound
  systems contribution** with an explicitly stated open problem. Target: Q2 security / systems
  journals (e.g. *Journal of Information Security and Applications*, *International Journal of
  Information Security*, *Peer-to-Peer Networking and Applications*, *Cluster Computing*).
* **(C)** H1–H5 hold, P6–P8 hold, and the real-trace evaluation is unavailable → a **prototype and
  analysis paper** with a full formal soundness treatment. Target: workshops, *arXiv*, or a
  lower-tier venue. **This is the weakest acceptable outcome.**

**Not acceptable:** submitting with an unsound certificate (H1 violated), with an unreproducible
result, or with a novelty claim that a Round-3 search has contradicted.

---

## 7. Reporting commitment

Regardless of outcome, the paper will report:
1. the number of configurations run and the number excluded (with reasons);
2. all failures of the hard constraints, even if they were fixed later (with the fix described);
3. null results;
4. the fidelity level of every baseline;
5. the exact scope limits (DAG-only, append-only-only, multi-label-only);
6. the reviewer-identified weaknesses that remain unaddressed.
