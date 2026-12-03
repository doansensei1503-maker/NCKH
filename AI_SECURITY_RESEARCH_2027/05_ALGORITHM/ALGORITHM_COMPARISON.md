# Algorithm Comparison — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03

**Note on status.** The "Measured" column contains only figures that have actually been produced
by the prototypes in `_tools/`. All other entries are **targets** or **published bounds** and are
marked as such. **No measured value is a projection.**

---

## 1. Master comparison table

| Method | Exact | Sound negatives | Space | Build | Query | Update (append-only) | CAR (measured) | CAR (target) |
|---|---|---|---|---|---|---|---|---|
| `BRUTE` | ✔ | n/a | \(O(n)\) | \(O(n+m)\) | \(O(\kappa)\) | — | 0 % | — |
| `LC` | partial | ✔ | \(O(nk)\) bits | \(O(m+nk)\) | \(O(1)\) | \(O(m+nk)\) | **26.5–39.0 %** | — |
| `LC2` | partial | ✔ | \(O(nk)\) bits | \(O(m+nk)\) | \(O(1)\) | \(O(m+nk)\) | — | ~same as `LC` |
| `JOINT-FILTER` | partial | ✔ | \(O(n^2 L)\) | \(O(mL)\) | \(O(L)\) | — | — | > `LC` |
| `LANDMARK-LITE` | ✘ | **✘** | \(O(n^2 L)\) | \(O(mL)\) | \(O(L)\) | — | — | (unsound by design) |
| `P2H+` | ✘ (FP) | ✘ | \(O(n^2)\) | \(O(n^2)\) | \(O(1)\) | — | n/a | n/a |
| `TGT-AWARE` | ✔ | ✔ | \(O(n^2 2^k)\) | \(O(n^2m2^k)\) | \(O(2^k)\) | — | **100 %** | — |
| `EXACT` (antichain) | ✔ | ✔ | \(O(n^2 2^k)\) | \(O(n^2m2^k)\) | \(O(2^k)\) | — | **100 %** | — |
| `DLCR` (published) | ✔ | ✔ | \(O(nm)\) | \(O(nm)\) | \(O(m)\) worst | — | 100 % | — |
| **`APEX`** | partial | **✔** | \(O(n+m)\) words + \(O(n c_{\max})\) bits | \(O(m+nk)\) + frontier cost | **\(O(1)\)** | **amortised \(O(1)\)** | — | **≥ 70 %** |

**Measured sources:** `LC` and `TGT-AWARE` figures from `_tools/verify_theorem.py` and
`_tools/proto_target_aware.py`; all other rows are either published bounds or targets.

---

## 2. The three axes that matter

### 2.1 Axis 1 — Correctness on negatives (the axis on which APEX is unique)

| Method | Unsound negatives? | Failure mode in a security monitor |
|---|---|---|
| `BRUTE`, `LC`, `LC2`, `TGT-AWARE`, `EXACT`, `DLCR` | No | — |
| `LANDMARK-LITE` | **Yes, by construction** | **Silent taint miss** — no alarm, no fallback |
| `P2H+` | No (false positives are harmless here) | wasted traversals only |
| **`APEX`** | **No** | — |

**This is the differentiating contribution.** It is a *correctness* claim, not a performance
claim, and it is the one the AI-security venue cares about.

### 2.2 Axis 2 — Space

For the reference instance \(n = 10^5\), \(m = 5\cdot10^5\), \(k = 16\):

| Method | Entries | Rough bytes (packed) |
|---|---|---|
| `BRUTE` | \(O(n)\) | ~0.8 MB |
| `LC` | \(n\) bitmasks | ~200 KB |
| `P2H+` | \(O(n^2)\) | ~10 GB (at 1 byte/entry compressed) |
| `LANDMARK-LITE` | \(O(n^2 L)\) | ≫ 10 GB |
| `EXACT`/`TGT-AWARE` | \(O(n^2 2^k)\) | astronomically large |
| `DLCR` | \(O(nm) = 5\cdot10^{10}\) | ~400 GB at 8 bytes |
| **`APEX`** | \(O(n+m)\) + \(O(n c_{\max})\) bits | **~10 MB** |

**Claim to verify experimentally:** APEX uses **~40× less** memory than DLCR at this scale and
**~1000× less** than the exact antichain index. These are *projections from the complexity
bounds*, not measurements — the paper must measure the actual reduction factor on the largest
feasible instance and extrapolate explicitly (with the extrapolation labelled as such).

### 2.3 Axis 3 — Certified-absence rate

This is the headline *effect* metric. The design expectation:

```
   CAR
1.0 |                                          EXACT / DLCR / TGT-AWARE
    |                              ·
    |                    ·
0.8 |              ·
    |        ·
0.6 |     ·
    |   ·
0.4 |  ·
    | ·
0.2 | LC (measured 26.5–39.0 %)
    |
0.0 +------------------------------------------------
      brute   LC    JOINT   APEX    EXACT
```

*Target:* APEX ≥ 70 % at a space cost of \(O(n+m)\) words. **If APEX lands near `LC`'s
25–39 %, the paper has no contribution** and the Go/No-Go gate at week 24 must fail the
project. This is stated explicitly so the criterion is pre-registered.

**Why we expect a large gain.** `LC` certifies absence only when **no** \(\Psi\)-label occurs
anywhere near \(s\). In a real agent trace, the source almost always has *some* \(\Psi\)-labelled
in-edge (that is what makes it a source!), so `LC` should fire **rarely** on realistic traces —
possibly even more rarely than the 25–39 % measured on random DAGs. APEX, in contrast, asks the
*joint* question and is designed to fire often in exactly that regime. **The realistic-trace
experiment (R5) is the decisive test.**

---

## 3. Pareto view

```
        Space (log)
            │
            │   DLCR ●                    (exact, huge)
            │      ╲
            │       ╲
            │        ● EXACT              (exact, exponential)
            │          ╲
            │           ╲
            │    ● LANDMARK  (fast, UNSOUND negatives)
            │      ╲
            │       ╲
            │        ★ APEX              (O(1) query, SOUND, partial)
            │        │
            │   ● LC │                  (O(1) query, SOUND, weak)
            │        │
            │   ● P2H+ (unsound positives)
            │
            └────────────────────────────────────►
                Certified-absence rate (CAR)
```

**APEX's claimed position:** strictly better than `LC` in CAR at comparable space and query
time; strictly better than `LANDMARK` in soundness at comparable space; much cheaper than
`DLCR`/`EXACT` at a small CAR cost.

---

## 4. Micro-benchmark plan (Phase 8)

All micro-benchmarks use the **same generated instances**, the **same query workloads**, and the
**same seeds**. Reported: median, p95, max over ≥ 30 repetitions.

### 4.1 Synthetic instance families

| Family | Parameters | Purpose |
|---|---|---|
| `SYN-CHAIN` | chain of \(n\), random labels, width 1 | best case (frontier = whole chain) |
| `SYN-LAYER` | \(w\) layers of \(n/w\) nodes, edges between consecutive layers | realistic DAG shape |
| `SYN-TREE` | random tree | sparse; high frontier/target ratio |
| `SYN-GRID` | \(\sqrt n \times \sqrt n\) grid | high width, long paths |
| `SYN-AGENT` | simulated agent episode (tool calls, reads, memory) | closest to the application |
| `SYN-WIDE` | dense random DAG, \(m = 5n\) | worst case (frontier = everything) |

### 4.2 Swept parameters

* \(n \in \{10^3, 10^4, 10^5\}\)
* \(m/n \in \{1, 2, 5, 10\}\)
* \(k \in \{2, 4, 8, 16\}\)
* \(|\Psi| \in \{1, 2, 4, k\}\)
* number of distinct policies \(p \in \{1, 2, 3\}\)
* number of distinct source classes \(c \in \{1, 8, 64, 1024\}\)
* frontier cap \(\kappa_{\text{cap}} \in \{10^3, 10^4, 10^5, \infty\}\)

### 4.3 Metrics per configuration

1. CAR (with 95 % CI over queries)
2. **unsound-negative count** (must be 0; a single violation invalidates the run)
3. index bytes
4. median / p95 query latency (µs)
5. build time (s) and update time (µs/insertion, amortised)
6. frontier abandonment rate (frequency of failure case F5)
7. class-merge rate and its CAR cost (ablation)

---

## 5. Ablation studies (mandatory)

| # | Ablation | Question answered | Expected finding |
|---|---|---|---|
| A1 | No class sharing (one class per source) | how much does source-class merging buy? | large space saving, small CAR loss |
| A2 | No frontier cap (build fully) | how often does the cap trigger? | rare in realistic traces |
| A3 | No witness store | cost of losing \(O(1)\) TRUE answers | small end-to-end effect |
| A4 | Node-local only (`LC`) | how much of the gain is from jointness? | most of it — this is the key ablation |
| A5 | Separate frontiers per policy vs shared | value of the policy partition | moderate |
| A6 | Eager vs lazy frontier construction | F5 mitigation effectiveness | lazy is necessary |
| A7 | Bloom-filter label summaries instead of exact frontiers | is the filter approach sound? | **unsound** — expect violations; this validates counterexample 2.3 |

**A7 is important.** It is the experiment that *proves* our design constraint empirically: we
implement the "obvious" Bloom-filter variant, and the fuzzing harness detects false negatives.
Reporting this failure with its measured rate is a strong contribution to the paper's argument
and directly demonstrates the value of soundness.

---

## 6. Statistical protocol

* Every configuration is repeated with **≥ 30 random seeds** (graphs) and **≥ 1000 queries**
  (or all queries if fewer).
* **Wilcoxon signed-rank** test for paired comparisons of CAR between methods on the same
  instance set (non-parametric; the distributions are not normal).
* **Bootstrap 95 % confidence intervals** (10 000 resamples) for CAR and latency.
* **Holm–Bonferroni** correction for multiple comparisons across the ablation suite.
* Effect sizes reported as **rank-biserial correlation** (paired) and **Cliff's delta**
  (unpaired), with the raw paired differences plotted.
* No result is reported without its CI. No configuration is dropped after seeing results.

---

## 7. Realistic-trace evaluation (the decisive experiment, R5)

### 7.1 Trace sources

| Source | Access | Availability | Caveat |
|---|---|---|---|
| Public agent-trajectory datasets (e.g. tool-use / web-agent traces) | must be verified during Phase 3 | to be determined | may lack explicit causal edges |
| **Self-generated episodes** via an instrumented open-source agent | full | under our control | realistic but self-selected |
| **Simulated episodes** from a generative model of agent behaviour | full | under our control | not real-world |

**Honesty requirement.** If no public dataset with *explicit causal edges* is found, the paper
must say so and must label the evaluation as being on **instrumented self-generated traces**,
with the provenance-graph extraction method described in full and its limitations acknowledged.
This is the kind of limitation the mandate requires to be reported rather than hidden.

### 7.2 Metrics

1. **Sink-analysis reduction:** \(\frac{\#\text{sinks analysed by APEX}}{\#\text{sinks in episode}}\).
2. **End-to-end wall-clock** of the monitor with and without APEX.
3. **LLM-call count** (the metric NeuroTaint's cost-control rule targets).
4. **Missed-flow rate:** must be **0** vs the exact monitor.
5. **Label diversity:** the number of distinct causal labels observed and the label entropy — this
   is the F5/C10 risk (counterexample 2.8). **If effective \(k=1\), the method cannot help and
   the evaluation must say so.**

### 7.3 The reference monitors

* **Exact provenance monitor:** full traversal at every sink (the ground truth).
* **NeuroTaint-style cost-control:** one LLM probe per sink (the practical baseline).
* **Formal IFC (Fides-style):** conservative, expected high precision loss (NeuroTaint reports
  Fides precision 0.505 on TaintBench).

---

## 8. Summary of the honest claim structure

| Claim | Strength | Evidence |
|---|---|---|
| APEX's certified absences are **sound** | **Theorem** (proved) + machine verification | `04_MATHEMATICAL_MODEL/` |
| APEX's query is \(O(1)\) and its update is amortised \(O(1)\) | **Theorem** (proved) | `COMPLEXITY_ANALYSIS.md` §2.9 |
| APEX's space is \(O(n+m)\) words | **Theorem** (proved) | `COMPLEXITY_ANALYSIS.md` §4.1 |
| APEX's CAR exceeds `LC`'s by a large margin | **Hypothesis** — to be measured | Phase 8 |
| APEX's CAR ≥ 70 % | **Target** — pre-registered Go/No-Go | Phase 8 |
| APEX reduces sink analyses by ≥ 50 % on realistic traces | **Target** — to be measured | Phase 8 |
| APEX never costs more than brute force per query | **Theorem** (proved, via the frontier cap) | `COMPLEXITY_ANALYSIS.md` §2.7, F5 |
| APEX dominates the landmark index | **Partially false** — we do not claim speed dominance; we claim soundness dominance | `09_PEER_REVIEW/` |

*The last row is deliberate: stating a partially-false claim as a hypothesis is a form of
misleading. The paper's positioning is a **Pareto** claim.*
