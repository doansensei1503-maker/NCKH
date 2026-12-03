# Experimental Plan — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03

**Pre-registration statement.** The metrics, the baselines, the statistical tests, the seeds, and
the success criteria in this document are fixed **before** the experiments are run. The success
criteria are copied verbatim into `SUCCESS_CRITERIA.md`. No configuration is dropped, no dataset
is swapped, and no metric is redefined after seeing results. Any deviation is reported as a
deviation.

---

## 1. Research questions the experiments answer

| RQ | Question | Where answered |
|---|---|---|
| **RQ1** | Does APEX certify more absences than the sound node-local baseline, at comparable cost? | §3 E1–E3 |
| **RQ2** | Is APEX's certified absence **sound** in all tested configurations? | §3 E4 (fuzzing) |
| **RQ3** | What are APEX's space, build, and latency costs vs. the baselines? | §3 E5–E7 |
| **RQ4** | Does the amortised-update bound hold empirically? | §3 E8 |
| **RQ5** | Does APEX reduce the number of expensive sink analyses on realistic agent traces? | §3 E9–E10 |
| **RQ6** | Do the *design constraints* (no Bloom filters in the disjointness position; no label dropping) matter empirically? | §3 E11 (ablation A7) |
| **RQ7** | How does performance vary with \(k\), \(|\Psi|\), graph width, and label diversity? | §3 E12–E13 |

---

## 2. Design

### 2.1 Independent variables

| Factor | Levels |
|---|---|
| Graph family | `SYN-CHAIN`, `SYN-LAYER`, `SYN-TREE`, `SYN-GRID`, `SYN-AGENT`, `SYN-WIDE` |
| Vertices \(n\) | \(10^2, 10^3, 10^4, 10^5\) (as memory allows) |
| Edge density \(m/n\) | \(1, 2, 5, 10\) |
| Label alphabet \(k\) | \(2, 4, 8, 16\) |
| Policy size \(|\Psi|\) | \(1, 2, 4, k\) |
| Distinct policies \(p\) | \(1, 2, 3\) |
| Source classes \(c\) | \(1, 8, 64, 1024\) |
| Frontier cap \(\kappa_{\text{cap}}\) | \(10^3, 10^4, 10^5, \infty\) |
| Method | `BRUTE`, `LC`, `LC2`, `JOINT-FILTER`, `LANDMARK-LITE`, `TGT-AWARE`, `APEX` |

### 2.2 Dependent variables

1. **CAR** — certified-absence rate (primary).
2. **Unsound-negative count** — must be **0** (hard constraint, not a metric).
3. **Index bytes.**
4. **Query latency** (median, p95, max).
5. **Build time**, **amortised update time** (µs/insertion).
6. **Sink-analysis reduction** (realistic traces only).
7. **Frontier abandonment rate.**
8. **Class-merge rate** and its CAR cost.

### 2.3 Controls

* Fixed seed set: `SEEDS = {20270101 … 20270130}` (30 seeds per configuration).
* Identical query workload for every method on a given instance.
* Warm-up: 100 queries discarded before timing.
* Single machine, single process, no other load (protocol in `REPRODUCIBILITY.md`).
* The oracle (`BRUTE`) result is computed once per query and reused by all methods.

---

## 3. Experiments

### E1 — Certified-absence rate vs. baseline (RQ1)

**Setup:** synthetic graphs, all factors swept partially (a reduced sweep for the first pass).
**Methods:** `LC`, `LC2`, `JOINT-FILTER`, `LANDMARK-LITE`, `APEX`.
**Measures:** CAR with bootstrap 95 % CI; Wilcoxon signed-rank vs. `LC`.
**Prediction:** `APEX` > `JOINT-FILTER` > `LC` ≈ `LC2`.
**Falsification condition:** if `APEX` ≤ `LC` on the same instances, the central claim fails.

### E2 — CAR vs. space budget (RQ1, RQ3)

**Setup:** vary `c_max` (number of cached classes) and `κ_cap`.
**Measures:** CAR vs. index bytes, plotted as a Pareto curve.
**Expectation:** a monotone trade-off; the knee indicates the recommended operating point.

### E3 — CAR vs. label diversity (RQ7)

**Setup:** \(k \in \{2,4,8,16\}\), \(|\Psi| \in \{1,2,4,k\}\).
**Measures:** CAR per cell.
**Hypothesis:** CAR increases with \(k\) (more label combinations → more "near-miss" absences to
certify) and with \(|\Psi|\) (more constraints → more absences). **This hypothesis is
non-obvious and must be tested, not assumed.**
**Related risk:** C10 in `COUNTEREXAMPLES.md` §2.8 — if real traces have \(k_{\text{eff}}=1\),
CAR = 0 regardless. E13 addresses this directly.

### E4 — Soundness fuzzing (RQ2) — **the critical experiment**

**Setup:** for each configuration, sample ≥ 1000 random \((s,t,\Psi)\) triples, plus **all**
adversarial triples: \(s=t\); \(t=s\); \(\Psi=\varnothing\); \(\Psi=\Sigma\); \(\Psi\) with a
single label; targets in the frontier; targets just outside it.
**Measures:** the count of triples where APEX returns FALSE but the oracle says TRUE.
**Pass criterion: exactly 0 across all configurations and all seeds.**
**Action on failure:** halt the experimental campaign, fix, re-run the full suite from the
start, and report the defect and the fix in the paper (as a limitation-development story).

### E5 — Space comparison (RQ3)

**Measures:** peak RSS and index bytes for each method at each \(n\).
**Note:** `TGT-AWARE`/`EXACT`/`DLCR` will exceed memory at large \(n\); the paper must report the
**largest feasible instance** per method rather than extrapolating silently.

### E6 — Query latency (RQ3)

**Measures:** per-query latency (µs) for certified queries vs. fallback traversals.
**Note:** the certified path must be \(O(1)\); a regression here indicates a bug in the
implementation (e.g. accidental frontier rebuilds).

### E7 — Build & update cost (RQ3, RQ4)

**Measures:** total build time for the whole insertion stream; amortised µs/insertion.
**Verification of the theorem:** the amortised total must be \(O(m + nk p)\); we plot measured
cumulative update time vs. \(m\) and check linearity.

### E8 — Amortisation check (RQ4)

**Setup:** a long insertion stream (\(m = 10^6\) edges) with periodic policy revisions.
**Measures:** cumulative update time; the number of full rebuilds (should equal the number of
revisions, exactly).
**Expected:** a piecewise-linear curve with slope \(O(kp)\) between rebuilds.

### E9 — Realistic-trace evaluation (RQ5)

**Setup:** instrumented agent traces (see `DATASET_PLAN.md`).
**Measures:** sink-analysis reduction, end-to-end monitor wall-clock, LLM-call count, missed-flow
rate (must be 0), label diversity statistics.

### E10 — Baseline monitors comparison (RQ5)

**Compares:** exact traversal monitor vs. NeuroTaint-style per-sink probe vs. APEX-augmented
monitor.
**Note:** if an LLM-judged check is used as the expensive analysis, the LLM call must be
**cached/deterministic** for the experiment (e.g. a fixed local classifier) so the comparison
measures the *monitor overhead**, not the LLM's variance. This is an honesty requirement.

### E11 — Design-constraint ablation (RQ6)

**Variants:**
* `APEX-BLOOM`: replace the exact frontier membership test with a Bloom-filter label summary.
* `APEX-DROP`: truncate per-pair label sets at a budget (the landmark mechanism).
**Measures:** unsound-negative counts.
**Expected:** both variants produce unsound negatives; `APEX-BLOOM` at a rate consistent with
\(1-(1-p)^{|\Psi|}\) (counterexample 2.3), `APEX-DROP` at a rate increasing with truncation.
**This experiment turns a theoretical warning into a measured result.**

### E12 — Ablations (A1–A7)

See `05_ALGORITHM/ALGORITHM_COMPARISON.md` §5. All mandatory.

### E13 — Effective label diversity of real traces (RQ7, risk C10)

**Setup:** compute the label distribution of real traces; compute the *effective* number of
labels under the policy (i.e. how many distinct labels occur on \(\Psi\)-reachable edges).
**Measures:** label entropy; the number of distinct \(\Psi\)-minimal label sets observed.
**Decision rule:** if the effective diversity is ≤ 1, the approach cannot help on this data and
the paper must say so plainly.

---

## 4. Dataset handling

* All data under `06_EXPERIMENTS/data/` with a `MANIFEST.json` recording, per file: source URL,
  licence, retrieval date, SHA-256 checksum, and the extraction script version.
* Every derived dataset has a **deterministic generator script** (seeded) so it can be regenerated
  exactly.
* Trace extraction is done by a **versioned, committed script**; no manual editing of data files.

---

## 5. Analysis plan

1. **Primary analysis:** CAR, per configuration, with bootstrap CIs.
2. **Comparisons:** Wilcoxon signed-rank (paired, same instances) + Holm–Bonferroni.
3. **Effect sizes:** rank-biserial correlation; Cliff's delta for unpaired.
4. **Latency:** median and p95; box plots with the raw points overlaid.
5. **Space:** peak RSS via `psutil` / `resource.getrusage`.
6. **Regression checks:** linear fit of cumulative update time vs. \(m\), report \(R^2\).
7. **Visualisation:** Pareto curves (CAR vs. bytes), scaling plots (CAR vs. \(n\)), ablation
   waterfall.

**Pre-specified interpretation rules:**
* A difference is "significant" only if the Holm-corrected \(p < 0.05\) **and** the effect size
  is not negligible (\(|\rho| \ge 0.1\) for the rank-biserial correlation).
* A null result is reported as a null result.

---

## 6. Threats to validity (to be discussed in the paper)

| Threat | Mitigation |
|---|---|
| **Construct validity** — CAR on synthetic graphs may not predict real-trace behaviour | E9 on real traces; E13 |
| **Internal validity** — implementation differences confound methods | shared harness, shared oracle, same process, same seeds |
| **External validity** — one agent framework only | multiple trace sources if possible; synthetic families as control |
| **Statistical conclusion** — many configurations → multiple comparisons | Holm–Bonferroni; pre-specified effect-size thresholds |
| **Reproducibility** — nondeterminism | fixed seeds, deterministic generators, committed scripts, SHA-256 manifest |
| **"Baseline fairness"** — a reviewer may suspect a weak landmark implementation | the landmark baseline is only used to *report unsoundness*, not to claim speed; our speed claims are vs. `LC` and `BRUTE`, both trivially fair |
| **"Self-evaluation"** — the same author wrote both | all soundness checks are against an independent brute-force oracle; the fuzzing harness is written separately from the index code |

---

## 7. Timeline (Phase 8, weeks 32–40)

| Week | Activity | Deliverable |
|---|---|---|
| 32 | Harness + data generators + `BRUTE`/`LC`/`LC2` baselines | working benchmark, smoke tests |
| 33 | `TGT-AWARE`/`EXACT` oracle, `JOINT-FILTER` | validated oracle |
| 34 | `APEX` core implementation + fuzzing harness | soundness fuzz passes |
| 35 | `LANDMARK-LITE`, `APEX-BLOOM`, `APEX-DROP` variants | ablation baselines |
| 36 | **Go/No-Go gate #4** | gate report |
| 37 | Full synthetic sweep (E1–E8, E12) | raw results + scripts |
| 38 | Realistic traces (E9, E10, E13) | trace pipeline |
| 39 | Analysis, figures, statistics | final figures + tables |
| 40 | Paper results section draft | `07_PUBLICATION/PAPER_OUTLINE.md` §Results |

---

## 8. Reporting checklist (before the results section is considered final)

- [ ] Every table has a caption stating \(n\), seeds, repetitions, and CI method.
- [ ] Every "significant" claim has a test statistic, \(p\)-value (corrected), and effect size.
- [ ] Every null result is stated.
- [ ] The unsound-negative count for APEX is 0 in every table.
- [ ] Every figure has a vector source file and a caption that states the axes and the CI method.
- [ ] All raw data and the analysis scripts are committed with checksums.
