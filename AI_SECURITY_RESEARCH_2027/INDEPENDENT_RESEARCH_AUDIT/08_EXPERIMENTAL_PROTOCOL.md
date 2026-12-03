# 08 — Experimental Protocol

**Date:** 2026-12-03 · **Independent design.** Supersedes the *protocol* aspects of
`06_EXPERIMENTS/EXPERIMENTAL_PLAN.md`; the workspace's dataset and baseline plans remain
valid inputs.

---

## 0. The central change from the workspace's protocol

The workspace's protocol is well designed for the questions it asks. It has one blind spot, and
the audit found it:

> **The workspace's protocol verifies the *baseline*. It never verifies the *proposed method under
> dynamics*.**

`verify_theorem.py` tests Theorem A.1 — the **node-local closure**, a baseline — on **static**
graphs. The frontier certificate, which is the paper's actual contribution, is **never executed
anywhere in the workspace**. It is specified in pseudocode and asserted to be sound in prose.

**This is why three soundness defects survived.** And it is why the *first* experiment must not
be a performance experiment.

> **Protocol principle P.** *Correctness before performance, and correctness means the dynamic
> case.* A paper whose central claim is "this certificate is sound under insertions" must
> demonstrate soundness under insertions **before** it demonstrates speed.

---

## 1. The verification layer (must run first)

### 1.1 The oracle

**Requirement:** an independent, obviously-correct ground truth.

```text
brute_reach(G, s, t, Ψ):
    # BFS over G^Ψ from s, tracking the set of labels used
    visited = {s}; frontier = [(s, ∅)]
    while frontier not empty:
        (v, used) = frontier.pop()
        for (w, ℓ) in out_edges(v):
            if ℓ ∉ Ψ: continue
            new = used ∪ {ℓ}
            if w == t: return True
            if w not in visited:
                visited.add(w); frontier.push((w, new))
    return False
```

**M6 requires THREE independent oracles that agree:**

| Oracle | Method | Why |
|---|---|---|
| **O1** | `brute_reach` — BFS with label tracking | the reference |
| **O2** | **path enumeration** — enumerate all paths up to a length bound, test each | catches BFS bugs; agrees with O1 on small graphs |
| **O3** | **SMT (z3)** — encode the query as: does there exist a path \(s=v_0\to\cdots\to v_m=t\) with all labels in \(\Psi\)? | a genuinely different formalisation |

The z3 encoding: introduce Booleans for each candidate path in the (finite) DAG, assert the
path constraints, and ask for satisfiability. For \(n\le12\) with bounded path length this is
tractable.

**Assertion:** O1 ≡ O2 ≡ O3 on every small case. **Any disagreement blocks everything else.**

### 1.2 The interleaved dynamic fuzz harness — the central instrument

```text
for seed in 1..N_SEEDS:
    G  = random_dag(n = random(5..40), labels = random(2..5))
    idx = APEX(G)                       # the index starts from the SAME graph
    for step in 1..STEPS:
        op = weighted_choice([insert 0.4, query 0.35, batch 0.15, policy_change 0.10])

        if op == insert:
            (u, v, ℓ) = random_edge()
            if not creates_cycle(G, u, v):
                G.add_edge(u, v, ℓ)
                idx.insert_edge(u, v, ℓ)          # <-- BOTH, or the test is void

        if op in (query, batch):
            Qs = sample_queries(G, k = random(1..10))
            answers = idx.query_batch(Qs)
            for (s, t, Ψ), ans in zip(Qs, answers):
                truth = brute_reach(G, s, t, Ψ)     # computed on the SAME G
                if ans == FALSE:
                    assert truth == False, f"FALSE-NEGATIVE at seed {seed} step {step}"
                if ans == TRUE:
                    assert truth == True,  f"FALSE-POSITIVE at seed {seed} step {step}"

        # --- invariant checks, every step ---
        assert_closure_superset(G, idx)            # V1
        assert_frontier_saturated(G, idx)           # V2'-b
        assert_frontier_covers(G, idx)              # V2'-a
        assert_no_stale_frontier_consulted(G, idx)  # V2'-c
```

### 1.3 The three properties that make the harness meaningful

| # | Property | What it prevents |
|---|---|---|
| **1** | **The index and the oracle see the same graph.** `G.add_edge` and `idx.insert_edge` are always called together. | The single most common way a dynamic test fails to detect a bug: the harness inserts into the graph but not the index. **CE-1 would survive such a harness.** |
| **2** | **Queries are interleaved with insertions.** | CE-1 is invisible to static-only testing. |
| **3** | **The oracle is independent.** | A shared bug between the index and the oracle is invisible. |

**Property 1 deserves emphasis:** the workspace's `CheckInvariants` pseudocode calls
`brute_reach(s, t, Ψ)` on `G` — but nothing in the design guarantees the index and the oracle
have the same graph. The harness must assert it.

### 1.4 The regression suite

A permanent file of the audit's counterexamples, each as an executable test:

| Test | Asserts |
|---|---|
| `test_ce1_stale_frontier` | the frontier certificate never certifies absence after an intervening insertion |
| `test_ce2_class_merge` | (if merging is retained) the merged frontier is a superset of each member's |
| `test_ce3_stale_closure` | the fast path never certifies absence using a pre-insertion closure |
| `test_ce5_querybatch_degeneracy` | `s=t` returns TRUE in both `Certify` and `QueryBatch` |
| `test_ce9_no_cycle` | every insertion preserves acyclicity |
| `test_v1_closure_superset` | \(U[v]\supseteq U_{\text{true}}(v)\) |
| `test_v2_saturation` | the saturation invariant holds after every operation |

**These tests must be in the artefact.** A reviewer will look for them, and their presence is
itself evidence of rigour.

### 1.5 The pass criteria

| Criterion | Threshold | Action on failure |
|---|---|---|
| False-negative absence certificates | **0** | **BLOCKING** |
| False-positive TRUE answers | **0** | **BLOCKING** |
| O1 ≡ O2 ≡ O3 | 100 % agreement | **BLOCKING** |
| Invariant violations | **0** | **BLOCKING** |
| Fuzz seeds executed | ≥ 10 000 | — |
| Total operations | ≥ 10⁶ | — |

> **A finite number of successful tests is not a mathematical proof.** The fuzz harness is
> *evidence*, not *proof*. The proof is `04_FORMAL_SOUNDNESS_PROOF.md`; the harness is what
> checks that the **implementation** matches the proof. The paper must say this explicitly —
> it is a mark of maturity, not a weakness.

---

## 2. The measurement layer

### 2.1 Metrics

| Metric | Definition | Notes |
|---|---|---|
| **CAR** | certified absences / genuinely absent queries | the headline |
| **False-negative certificates** | certified absent but actually present | **must be 0** |
| **Query latency** | per query, p50/p95/p99 | split by branch (fast path / frontier / fallback) |
| **Update latency** | per insertion | split into closure update / marking / growth |
| **Preprocessing** | index construction from scratch | |
| **Memory** | RSS + the index's own accounting | |
| **Cache hit rate** | queries answered without growth | |
| **Rebuild cost** | time and count of frontier rebuilds after eviction | **new — the audit's F-05/R term** |
| **Throughput** | queries/second, edges/second | |
| **Amortised cost** | total time / total operations | and **total time vs. \(m\)** (the log-log slope, for P7) |
| **Group-size distribution** | the number of queries per \((s,\Psi)\) | **the single most important measurement** |

### 2.2 The group-size distribution — the decisive measurement

**Why it is decisive.** The break-even condition is \(g\ge2\) (see `06_COMPLEXITY_ANALYSIS.md`
§4.2). If the mean group size on real traces is below 2, APEX does not win on that workload, and
the paper's applied claim collapses. **This must be measured before the performance experiments
are designed around it.**

**Instrumentation:** for every policy \(\Psi\) and every source \(s\), count the number of queries
issued against \((s,\Psi)\) during one episode. Report:
the histogram of \(g\), the mean, the median, the **fraction of queries in groups with \(g\ge2\)**,
and the **fraction of total query-time saved** as a function of \(g\).

**Report the unfavourable case too.** The workspace's assumptions favour APEX (a monitor
evaluating many sinks against a few sources). **The paper must report the workload where each
source is queried once** — APEX loses there by a constant factor, and saying so is what makes
the rest of the claims credible.

### 2.3 Test scenarios (the mandate's list, made concrete)

| # | Scenario | Construction | What it stresses |
|---|---|---|---|
| **S1** | Small exhaustive | all DAGs on \(n\le6\), \(k\le3\), all \(\Psi\) | **exhaustive proof of soundness on a finite class** — the strongest available |
| **S2** | Random DAGs | Erdős–Rényi, edge prob \(p\in[0.05,0.3]\) | the baseline |
| **S3** | Sparse | \(m\approx n\) | frontier size, update cost |
| **S4** | Dense | \(m\approx n^2/10\) | frontier ≈ \(V\); the F4 regime |
| **S5** | Dynamic insertions | interleave \(m\) insertions with queries | **the defect-hunting scenario** |
| **S6** | Multiple sources | \(k_s\) sources sharing structure | the group-size effect |
| **S7** | Multiple policies | 1–3 policies with different label sets | the per-policy space and the invalidation path |
| **S8** | Adversarial updates | insert edges that **maximise** the frontier growth | worst case, not average |
| **S9** | Cache invalidation | force evictions and rebuilds | the \(R\) term |
| **S10** | Empty frontier | a source with no \(\Psi\)-out-edges | the empty-frontier guard |
| **S11** | \(s=t\) | deliberate degenerate queries | the degeneracy |
| **S12** | Repeated queries | the same \((s,t,\Psi)\) many times | the memoisation effect |
| **S13** | Worst-case frontier expansion | a source reaching everything | the `kappa_cap` path |
| **S14** | **Near-miss-heavy** | \(t\) is reachable but not \(\Psi\)-admissibly | **the scenario that separates the methods** |
| **S15** | **Uniform** | \(t\) uniformly random | the workspace's S4 "primary" workload |

> **Scenario S14 is where the methods separate.** A random target is usually *not* reachable, so
> the node-local closure does surprisingly well; a *near-miss* target (reachable in the graph but
> blocked by the label constraint) is exactly the case the joint certificate handles and the
> node-local one cannot. **The workspace's S4 correctly makes the uniform workload primary, but
> S14 must be reported prominently too** — it is the scenario that corresponds to the paper's
> actual motivating example, and a reviewer will ask for it.

### 2.4 The dataset

The workspace's D1–D4 dataset plan stands. The audit adds two requirements:

| # | Requirement | Why |
|---|---|---|
| **D-a** | **The dataset must carry explicit causal edges with trustworthy labels.** | A dataset with inferred edges (the workspace's R-INF rule) measures the *inference* rule as much as the index. Report results separately for **explicit** and **inferred** edges. |
| **D-b** | **A fallback if no real dataset is found.** The workspace's "SYN-AGENT" synthetic family is the right answer, and the paper must then **explicitly restrict its claims to synthetic graphs** — the workspace's own named biggest risk. |

---

## 3. The baseline layer

### 3.1 The required baselines (the mandate's list, all seven)

| # | Baseline | Purpose | Notes |
|---|---|---|---|
| **B1** | Exact BFS/DFS | the oracle's basis | |
| **B2** | Policy-filtered reachability | BFS restricted to \(G^\Psi\) | the obvious strong baseline |
| **B3** | Query memoisation | cache \((s,t,\Psi)\to\) answer | the workspace's S6 (Reviewer 2 asked for it) |
| **B4** | Exact reachability caching by (source, policy) | cache \(F_\Psi(s)\) exactly | **the strongest baseline — and the closest in spirit to the corrected APEX** |
| **B5** | Incremental reachability caching | B4 + incremental maintenance | the true comparison |
| **B6** | **Original APEX (v1.0)** | the pre-correction specification | **run it to demonstrate the defects** |
| **B7** | **Corrected APEX (v2.0)** | the contribution | |

### 3.2 B6 is a required baseline — and this is a novel contribution

> **Running the original APEX specification and showing that it produces false-negative
> certificates is a publishable result in its own right, and it should be in the paper.**

It does three things at once:
1. **Empirically demonstrates the audit's finding** — the defects are real, not hypothetical.
2. **Justifies the corrected design** — the paper's contribution is "we found the failure mode
   and fixed it", which is a *stronger* contribution than "we built an index".
3. **Positions the paper against the most obvious naive reading of the idea.**

**Recommended framing** (a dedicated section, "§7 Adversarial analysis of our own construction"):

> *We first specify the most natural version of our construction — a cached \(\Psi\)-reachable
> set, certified by exclusion. We then show that it is unsound under insertions, exhibit
> minimal counterexamples, identify the general principle (over-approximation), and give the
> corrected construction with a complete soundness proof.*

**This is the paper's strongest structural asset and it is currently unused.**

### 3.3 Fairness constraints

| # | Constraint |
|---|---|
| F1 | All baselines see the **same** graph and the **same** queries. |
| F2 | All baselines use the **same** language and data structures (bitsets for the set-based ones). |
| F3 | The **oracle** is excluded from the timing comparison (it is the reference, not a competitor). |
| F4 | Warm-up iterations are discarded; the measurement protocol is identical for all. |
| F5 | **The measurement includes the index's maintenance cost.** A baseline that does not maintain an index must be charged the equivalent. |
| F6 | The **worst case** is reported, not only the mean — especially for the baselines with lazy behaviour. |
| F7 | If a baseline times out or exceeds a memory cap, that is **reported as a result**, not silently omitted. |

> **F5 is the one most often violated.** Comparing "APEX query time" against "brute force query
> time" without charging APEX for its frontier construction is the comparison the workspace's
> reviewer 2 (R2.1) warned about. **The headline number must be end-to-end total time.**

### 3.4 Metrics per baseline

The comparison table must have one row per baseline and one column per metric, with **CAR** and
**false-negative count** as the first two columns. A baseline with a non-zero false-negative
count must be **marked as unsafe for the security use case**, regardless of its speed. **This is
the whole point of the paper**, and the table should make it visually obvious.

---

## 4. The experiment schedule

| Block | Experiment | Question | Gate |
|---|---|---|---|
| **X1** | Oracle agreement (O1/O2/O3) | is the ground truth right? | **blocking** |
| **X2** | Exhaustive small cases (S1) | is the certificate sound on a finite class? | **blocking** |
| **X3** | Interleaved dynamic fuzz (S5) | is it sound *under insertions*? | **blocking** |
| **X4** | Regression suite (CE-1…CE-9) | are the known defects fixed? | **blocking** |
| **X5** | **Original APEX (B6) on the same instances** | **do the defects reproduce?** | **blocking** |
| **X6** | Group-size distribution on real traces | is \(g\ge2\)? | **decisive** |
| **X7** | CAR vs. the baselines | is the joint certificate better than node-local? | high |
| **X8** | Break-even measurement | where is the crossover? | high |
| **X9** | Latency/memory/update cost | do the bounds hold? | high |
| **X10** | Scaling (\(n=10^5,10^6\)) | do the extrapolations hold? | medium |
| **X11** | Adversarial and unfavourable workloads | where does APEX lose? | **high — required for honesty** |
| **X12** | End-to-end: sink analyses skipped | does it reduce the actual LLM cost? | high |

**X1–X5 are blocking and come first.** If X3 or X5 fail, the project stops and the paper is not
written.

### 4.1 The corrected success criteria

The workspace's `SUCCESS_CRITERIA.md` needs three amendments:

| # | Original | Problem | Correction |
|---|---|---|---|
| **P8** | "APEX never costs more than `BRUTE` per query (worst case)" | **not provable** (F-05/CE-7) — the workspace's own editor said so | **P8′ (measurement).** *The mean group size on real traces exceeds 2, **or** APEX's total wall-clock time on the realistic workload is at most 1.2× the brute-force baseline.* A **measurement**, not a theorem. |
| **P6** | "p95 certified-query time must not grow with \(n\) (Spearman \(|\rho|<0.3\))" | **falsifiable and good** — keep | Add the split by branch, since the frontier branch is the interesting one. |
| **P7** | "cumulative update time is linear in \(m\) (log-log \(R^2\ge0.95\))" | **the bound is now \(O(mk+nk+\text{rebuild})\)**, not \(O(m)\) | **P7′.** Cumulative update time is **\(O(m)\) within a constant factor** for a fixed \(k\), i.e. the log-log slope lies in \([0.9, 1.1]\). Report the constant as a function of \(k\). |

**New criteria:**

| # | Criterion | Threshold |
|---|---|---|
| **P9** | False-negative absence certificates | **0** (hard constraint, H-class) |
| **P10** | Original APEX (B6) **does** produce false negatives on the same instances | **≥1** — this is the paper's demonstration |
| **P11** | The group-size mean on real traces | **≥2**, or the applied claim is restricted |
| **P12** | The corrected APEX's CAR strictly exceeds `LC`'s on every workload | **> 26.5–39.0 %** |

---

## 5. The statistical protocol

The workspace's plan is sound. The audit adds:

| # | Rule | Why |
|---|---|---|
| S1 | Report the **median and the 95 % CI** (bootstrap, ≥ 10 000 resamples) for the CAR. | CAR on a single graph is a binomial proportion; the CI is easy and expected. |
| S2 | Use the **paired** comparison (same instances for all baselines) and report the **paired difference** with its CI. | Unpaired comparisons across different random graphs are meaningless here. |
| S3 | Use a **Wilcoxon signed-rank** test for the paired CAR difference (not a t-test — CAR is a proportion and the distribution is skewed). | The workspace's plan already specifies non-parametric tests; this specifies which one and why. |
| S4 | **Pre-register** the hypothesis, the primary metric (CAR), the exclusion rules, and the analysis method **before** running. | The workspace already commits to this; the audit insists it must be an actual dated artefact, not an intention. |
| S5 | Report **every** run, including the unfavourable ones. | See §2.2. |
| S6 | The **oracle** must be validated *before* it validates anything else. | X1 is blocking. |
| S7 | Report the **number of violations** even when it is zero, with the seed range and the machine spec. | "0 violations" without the search space is not evidence. |

---

## 6. The reproducibility protocol

The workspace's `REPRODUCIBILITY.md` is well specified. The audit adds the missing pieces.

### 6.1 Determinism

| # | Requirement |
|---|---|
| R1 | **All randomness from a single seeded PRNG per experiment**, recorded in the output. |
| R2 | The **iteration order** of any hash-based structure must be deterministic (use sorted iteration, not set iteration). |
| R3 | **Timing** must be reported with the machine spec, the Python version, and the process isolation. |
| R4 | **Bit-exact determinism** is required for the *correctness* runs (the oracle comparison), and is *not* required for the timing runs (which report distributions). |

### 6.2 The artefact

| # | Item |
|---|---|
| A1 | The source, at the exact commit used. |
| A2 | A `requirements.txt` with **pinned versions** and a `constraints.txt`. |
| A3 | The **raw output** of every run (JSON), not just the aggregates. |
| A4 | The **regression suite** (CE-1…CE-9) — it is the artefact's most valuable component. |
| A5 | A **Dockerfile** or a documented native setup (this is a Windows project; the container should be Linux, and the paper should say so). |
| A6 | A `Makefile` or `run_all.ps1` that reproduces **every** table and figure from scratch. |
| A7 | A **checksum manifest** of the artefact. |
| A8 | The **seed list** used for every experiment. |
| A9 | The **oracle's** source and its own test suite. |

### 6.3 The isolated-environment protocol

**Required because the development host is not authorised for execution** (see
`10_REPRODUCIBILITY_GUIDE.md`).

---

## 7. What the paper's results section must contain

| Section | Content | Source |
|---|---|---|
| §8.1 | Setup, machine, software, datasets, the pre-registration | X0 |
| §8.2 | **Soundness verification** — 0 false negatives, the oracle agreement, the invariant checks | X1–X4 |
| §8.3 | **The original construction fails** — the demonstration with the counterexamples | **X5** |
| §8.4 | Certified-absence rate vs. the baselines | X7 |
| §8.5 | **The break-even analysis** — the group-size distribution | **X6, X8** |
| §8.6 | Update, query and memory costs; the amortised bounds | X9 |
| §8.7 | Scaling and extrapolation | X10 |
| §8.8 | **Adversarial and unfavourable workloads — where APEX loses** | **X11** |
| §8.9 | End-to-end: sink analyses skipped | X12 |

**§8.3 and §8.8 are the sections that will earn the reviewers' trust.** A paper that reports only
favourable results, and that hides the failure of its own first design, will be read defensively.
A paper that reports both will be read as careful.

---

## 8. The protocol's own limitations

Stated honestly, because a protocol that claims completeness is not credible.

| # | Limitation |
|---|---|
| 1 | **Fuzzing is not proof.** It bounds the *probability* of a defect surviving, not the existence of a defect. The proof is Theorem S; the harness checks that the *implementation* matches it. |
| 2 | **Exhaustive testing (S1) covers only \(n\le6, k\le3\).** The defect space is much larger. |
| 3 | **Realistic datasets may not exist.** The workspace's named biggest risk. |
| 4 | **The z3 oracle is only tractable for small graphs**, so it validates the small regime only. |
| 5 | **Timing on a personal PC is not a production measurement.** The paper should report the machine spec and avoid absolute-performance claims. |
| 6 | **The workloads are synthetic unless a real dataset is found.** The applied claim is conditional on the workload's realism. |

---

## 9. The one-paragraph summary

> **Run the correctness experiments first, on the dynamic case, with three independent oracles
> and a harness that interleaves insertions with queries — and run the *original* specification
> on the same instances to demonstrate that it fails. Then measure the group-size distribution,
> because that single number decides whether the applied claim holds. Only then measure speed,
> and report the workloads where the method loses.**

---

*Next: `09_BASELINE_COMPARISON.md` — the baseline register and the comparison design.*
