# 09 — Baseline Comparison

**Date:** 2026-12-03 · **The baseline register and the comparison design.**

---

## 1. Why the baseline set must change

The workspace's `06_EXPERIMENTS/BASELINE_PLAN.md` registers seven baselines. The audit keeps all
of them and makes two changes:

| # | Change | Reason |
|---|---|---|
| **C1** | **Add the memoisation baseline explicitly** (`MEMO` per \((s,t,\Psi)\)). | Reviewer 2's S6. |
| **C2** | **Add the original APEX (v1.0) as a baseline**, and make "it fails" a reported result. | It is the strongest possible demonstration that the contribution is real, and it is the baseline that most resembles the naive reading of the idea. |

**A third change is a *re-design*, not an addition:** the comparison must be **paired** (the same
instances for every method) and must report **end-to-end total time** as the headline, not
per-query time.

---

## 2. The baseline register

| ID | Name | Semantics | Exact? | Negative answers | Notes |
|---|---|---|---|---|---|
| **B0** | `ORACLE` | exhaustive path enumeration | ✔ | exact | **not a competitor** — the reference |
| **B1** | `BRUTE` | BFS over \(G^\Psi\) from \(s\) per query | ✔ | exact | the simplest strong baseline |
| **B2** | `BFS-POLICY` | BFS over \(G^\Psi\), per query, with early exit | ✔ | exact | same as B1; keep only if it differs in implementation |
| **B3** | `MEMO` | cache \((s,t,\Psi)\to\) answer | ✔ | exact | the workspace's S6 |
| **B4** | `RCACHE` | cache the **exact** \(\Psi\)-reachable set per \((s,\Psi)\) | ✔ | exact | **the strongest baseline** |
| **B5** | `RCACHE-INC` | B4 + incremental maintenance on insertion | ✔ | exact | the true comparison for a sound method |
| **B6** | **`APEX-v1`** | the original specification (`05_ALGORITHM/PSEUDOCODE.md`) | partial | **UNSOUND — false negatives** | **the demonstration baseline** |
| **B7** | `LC` | node-local label closure (Theorem A.1) | partial | sound, **weak** | the workspace's `LC` |
| **B8** | **`APEX-v2`** | the corrected specification | partial | **sound** | **the contribution** |
| **B9** | `TGT-AWARE` | the complete target-aware index (Lemma A.5) | ✔ | exact | **the ceiling** |

### 2.1 Notes on the key baselines

**`RCACHE` (B4)** is the one the audit adds emphasis to. It caches the **exact**
\(\Psi\)-reachable set for each \((s,\Psi)\) — the same object `APEX-v2` caches — but
**without a cap and without eviction**. It therefore:

* gives **exact** answers (so it certifies absence correctly — its CAR is 100 %);
* has **\(O(1)\)** queries after the build;
* costs **\(O(n^2\cdot p)\) bits** of space;
* requires a **full rebuild** on any relevant insertion.

**This is the honest strong competitor**, and it is *not* in the workspace's register. The
contribution's advantage over it is precisely: **bounded space** (via the cap and eviction) and
**incremental maintenance** (via the amortised bound). The comparison must make this explicit,
because a reviewer who thinks of `RCACHE` will ask why not use it.

**`TGT-AWARE` (B9)** is the ceiling from Lemma A.5 — CAR 100 %, exact, \(O(n^2\cdot 2^k)\)
space. It is the workspace's own reference point and should be shown to bound the result.

**`APEX-v1` (B6)** is run on the **same instances** as `APEX-v2` and must be shown to produce
false negatives. **The number of instances on which it fails is a result.** Report it in the
abstract-adjacent summary.

### 2.2 The baseline the workspace already has

The workspace's `BASELINE_ALGORITHMS.md` registers: `BRUTE`, `LC`, `LC2`, `TGT-AWARE`, `DLCR`,
`LANDMARK-LITE`, `P2H+`, `NEUROTAINT-STYLE`. These map onto the audit's register:

| Workspace | Audit | Note |
|---|---|---|
| `BRUTE` | B1 | ✔ |
| `LC` | B7 | ✔ |
| `LC2` | B7 variant | the two-hop-style joint filter |
| `TGT-AWARE` | B9 | ✔ |
| `DLCR` | *(feasibility only)* | **excluded from the timing comparison** — its space is \(O(nm)\); it cannot be built at the scales of interest. Report it as a *feasibility* reference, not a speed competitor. |
| `LANDMARK-LITE` | *(feasibility only)* | **must be flagged as producing false negatives.** It is the closest prior art, and its unsoundness is the paper's motivating observation. Reporting it is essential; timing it against a sound method without the flag would be misleading. |
| `P2H+` | *(excluded)* | it answers **plain** reachability, not path-constrained. It cannot answer \(Q(s,t,\Psi)\) at all. Report it in related work, not in the comparison table. |
| `NEUROTAINT-STYLE` | B1 (policy-filtered) | ✔ |

> **The exclusion of `DLCR` and `P2H+` from the timing table must be stated explicitly**, with
> the reason, in the caption. A reader who sees them in related work and not in the table needs
> to know why.

---

## 3. The comparison design

### 3.1 Paired design

For every instance \(I\) (a graph + a query workload), **every** baseline is run on **exactly**
the same \(I\). This enables paired statistical comparison and removes graph-instance variance
from the CAR difference.

**Mandatory:** the instance generator emits a **deterministic instance ID**, and every result row
carries it. This is what makes the paired analysis possible after the fact.

### 3.2 The metrics table

The paper's headline table:

| Method | CAR | **False negatives** | Query p95 (µs) | Update p95 (µs) | **Total time (s)** | Memory (MB) | Rebuilds |
|---|---|---|---|---|---|---|---|
| `BRUTE` | 100 % | 0 | — | — | — | — | — |
| `MEMO` | 100 % | 0 | | | | | |
| `RCACHE` | 100 % | 0 | | | | | |
| `RCACHE-INC` | 100 % | 0 | | | | | |
| `LC` | 26.5–39.0 % | 0 | | | | | |
| `APEX-v1` | *measured* | **>0** ⚠ | | | | | |
| **`APEX-v2`** | *measured* | **0** | | | | | |
| `TGT-AWARE` | 100 % | 0 | | | | | |
| `LANDMARK-LITE` | *measured* | **>0** ⚠ | | | | | |

**Two columns carry the paper's argument:**

1. **False negatives** — the safety column. A method with a non-zero count is marked ⚠ and
   **cannot be used for the security purpose**, regardless of its speed. This is stated in the
   caption in bold.
2. **Total time** — the honesty column. Per-query time hides the build cost.

### 3.3 The fairness checklist

| # | Rule | Enforced how |
|---|---|---|
| F1 | Same graph, same queries, same order for all methods | the harness drives all methods |
| F2 | Same language, same bitset representation | one shared bitset library |
| F3 | The oracle's time is excluded from the comparison | it is a reference, not a competitor |
| F4 | Identical warm-up and measurement protocol | one harness, one loop |
| F5 | **Maintenance costs are charged to the method that pays them** | the harness charges every method its update cost |
| F6 | Report the **worst case**, not only the mean | the p99 / max columns |
| F7 | A timeout or memory-cap hit is **reported as a result** | recorded as "OOM at \(n=\dots\)" |
| F8 | **No method is given a head start on the first query** | the build cost is inside the timed region |

> **F5 and F8 are where papers in this area most often mislead.** The comparison must include
> the *first* query on a cold cache. A frontier-based method that ignores its build time looks
> arbitrarily fast.

### 3.4 The critical comparison: `APEX-v2` vs `RCACHE-INC`

This is the comparison that determines whether the contribution is real, and it must be in the
paper as a named subsection.

| | `RCACHE-INC` | `APEX-v2` |
|---|---|---|
| Answer | exact | partial (sound) |
| Query | \(O(1)\) after the build | \(O(1)\) after the build |
| Space | \(O(n^2 p)\) bits — unbounded | \(O(c_{\max} n p)\) bits — **bounded** |
| Insertion | rebuild the affected frontier | **incremental, amortised** |
| Eviction | not supported | supported, falls back to traversal |

**The contribution's claim over `RCACHE-INC`:** bounded space *and* incremental maintenance, at
the cost of partiality (which is acceptable because the partial answers are **sound** — the
method never certifies a false absence).

**The counter-argument the paper must address:** `RCACHE-INC` is exact, so it also certifies
absence — it just uses more space. **The paper's answer:** at \(n=10^5\), `RCACHE-INC`'s space is
\(10^{10}\) bits per policy ≈ 1.25 GB per policy, which is unaffordable for a per-episode runtime
monitor; `APEX-v2`'s is ≈ 2.4 MB.

**This is the paper's strongest practical argument and it must be made explicitly.** The
workspace's baseline register does not currently include `RCACHE`, so the argument is currently
missing.

---

## 4. The per-scenario expectations

A pre-registered table of what should happen, so that a result that deviates is investigated
rather than explained away.

| Scenario | Expected ranking | Expected CAR | Why |
|---|---|---|---|
| **S1** exhaustive small | all sound methods equal | 100 % for exact; see the fuzz results | small graphs |
| **S2** random DAG | `APEX-v2` > `LC` | `APEX-v2` ≫ `LC` | the joint structure |
| **S3** sparse | `APEX-v2` > `LC`; `RCACHE-INC` affordable | high | — |
| **S4** dense | `LC` ≈ `APEX-v2` (frontier ≈ \(V\)) | moderate | **the F4 regime** |
| **S5** dynamic | `APEX-v1` **fails**; `APEX-v2` clean | — | **the defect demonstration** |
| **S6** multi-source | `APEX-v2` wins | high | the group effect |
| **S7** multi-policy | `APEX-v2` wins per policy | high | — |
| **S8** adversarial | `APEX-v2` worst case | lower | the cap path |
| **S9** invalidation | `RCACHE-INC` worse (full rebuild) | — | the incremental advantage |
| **S10** empty frontier | all equal | — | degenerate |
| **S11** \(s=t\) | all TRUE | — | the convention |
| **S12** repeated | `MEMO`/`RCACHE` win | — | memoisation dominates |
| **S13** worst-case frontier | `APEX-v2` falls back to traversal | — | the cap |
| **S14** **near-miss** | **`APEX-v2` ≫ `LC`** | **high** | **the motivating scenario** |
| **S15** uniform | `LC` surprisingly good | moderate | most targets are unreachable |

> **S12 is a scenario where APEX loses.** Repeated identical queries are exactly what
> `MEMO` and `RCACHE` are designed for. **This must be reported** — it is the strongest argument
> for including them as baselines, and hiding it would be a credibility failure.

> **S14 is the scenario where APEX wins decisively,** and it is the scenario that corresponds to
> the paper's motivating example (the mixed-label case). **It deserves prominence.**

---

## 5. The statistical comparison

| # | Rule |
|---|---|
| T1 | Paired by instance ID. |
| T2 | The primary endpoint is **CAR**, with the **paired difference** `CAR(APEX-v2) − CAR(LC)` per instance. |
| T3 | **Wilcoxon signed-rank** on the paired differences (non-parametric; CAR differences are skewed). Report the median difference and the 95 % bootstrap CI. |
| T4 | The secondary endpoint is **total time**, analysed the same way. |
| T5 | The **false-negative count is a hard constraint, not a statistical test.** It must be exactly 0; no CI, no p-value. |
| T6 | Correct for multiple comparisons across scenarios (the paper tests ~15 scenarios × ~8 baselines). Report the number of comparisons and the correction (Holm). |
| T7 | Pre-register the primary endpoint, the exclusion rules, and the analysis method **before** the run, as a dated artefact. |

---

## 6. The baseline the workspace is missing — summary

| Priority | Baseline | Why it matters |
|---|---|---|
| **1** | `APEX-v1` (original spec) | Demonstrates the defect; justifies the contribution; the strongest section in the paper |
| **2** | `RCACHE` / `RCACHE-INC` | The strongest sound competitor; the paper's practical argument is *bounded space + incremental maintenance* |
| **3** | `MEMO` | Reviewer 2's request; the strongest baseline in the repeated-query scenario |
| 4 | `LANDMARK-LITE` | The closest prior art — **must appear**, flagged unsound |
| 5 | `DLCR` | Feasibility reference only (space) |
| — | `P2H+` | Related work only (cannot answer path-constrained queries) |

---

## 7. The comparison table template

To be filled with measured values. **The cells marked ⚠ must show non-zero values in the
false-negative column** — if they do not, the defect demonstration has failed and the paper's
central claim is not supported.

| Method | CAR | FN | Query p50/p95 (µs) | Update p50/p95 (µs) | Total (s) | Mem (MB) | Rebuilds |
|---|---|---|---|---|---|---|---|
| `BRUTE` | | 0 | | | | | |
| `MEMO` | | 0 | | | | | |
| `RCACHE` | | 0 | | | | | |
| `RCACHE-INC` | | 0 | | | | | |
| `LC` | | 0 | | | | | |
| `APEX-v1` | | ⚠ **>0** | | | | | |
| **`APEX-v2`** | | **0** | | | | | |
| `TGT-AWARE` | | 0 | | | | | |
| `LANDMARK-LITE` | | ⚠ **>0** | | | | | |

---

## 8. The fairness statement for the paper

> *All methods were implemented in the same language, using the same bitset representation, and
> were evaluated on identical graph instances and identical query workloads in a paired design.
> The maintenance cost of each method is charged to that method. The first query on a cold cache
> is inside the timed region for every method. The oracle used to compute ground truth is
> excluded from the timing comparison. Methods that exceeded the memory cap or the time limit are
> reported as such rather than omitted.*

**Every sentence of that statement must be true.** It is the statement a reviewer will check
against the artefact.

---

*Next: `10_REPRODUCIBILITY_GUIDE.md` — including the clean-room execution protocol required by
the security constraints.*
