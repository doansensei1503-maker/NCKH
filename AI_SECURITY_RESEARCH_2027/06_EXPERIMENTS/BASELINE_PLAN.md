# Baseline Plan — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03

**Principle.** A baseline that is not implemented faithfully is worse than no baseline, because it
produces a number that looks like evidence. Therefore this plan specifies, for each baseline:
what it is, how faithfully we can implement it, what we will *not* claim from it, and the
fairness conditions that apply.

---

## 1. Baseline register

| ID | Name | Source | Fidelity | Used to claim |
|---|---|---|---|---|
| `BRUTE` | exact labelled DFS/BFS | our oracle | exact | the ground truth; the cost to beat |
| `LC` | node-local label closure | standard IFC propagation | exact (simple) | the weak sound baseline |
| `LC2` | two-sided node closure | our variant | exact | a negative result (symmetry does not help) |
| `JOINT-FILTER` | bounded-hop joint filter | our variant | exact | the intermediate step |
| `TGT-AWARE` | complete path-label family | our construction (exact) | exact | the CAR ceiling (100 %) |
| `EXACT` | complete minimal-family antichain | our construction (exact) | exact | the CAR ceiling; the space cost of exactness |
| `LANDMARK-LITE` | simplified landmark index | Valstar et al., SIGMOD 2017 | **simplified reimplementation** | **only** to measure unsoundness — never a speed comparison |
| `P2H+` | 2-hop index | Ferragina et al., ICALP 2020 | simplified reimplementation | the "fast but unsound" reference |
| `DLCR-REF` | complete path-constrained index | Chen, Peng, Wang, Yu, PVLDB 15(8), 2022 | **not implemented — cited** | the published \(O(nm)\) bound |
| `NEUROTAINT-STYLE` | per-sink expensive analysis | NeuroTaint, arXiv 2604.23374 | **simulated** | the application-level baseline |

---

## 2. Implementation notes per baseline

### 2.1 `BRUTE` — the oracle

```python
def brute_reach(adj, s, t, psi_mask, label_of, n):
    if s == t:
        return True                      # zero-length path convention
    visited = bytearray(n)
    visited[s] = 1
    stack = [s]
    while stack:
        v = stack.pop()
        for (w, l) in adj[v]:
            if psi_mask & label_of[l] and not visited[w]:
                if w == t:
                    return True
                visited[w] = 1
                stack.append(w)
    return False
```

**Fairness:** this is the exact procedure the runtime monitor would run today, so it is the
correct baseline for the application claim. It is *not* optimised; the paper must state that the
`BRUTE` timings are a **plain Python reference implementation**, not a tuned system. Any speed
comparison against it must therefore be phrased as *"certified queries avoid the traversal
entirely"* (a structural claim), not as a wall-clock speedup factor.

**Honesty note:** Python is ~50–100× slower than C++ for this kind of loop. The paper's
performance claims must be framed accordingly (see §4).

### 2.2 `LC` — node-local label closure

Forward DP over a topological order; bitmask per vertex.

**Fidelity:** this is *exactly* the standard information-flow propagation used in Datalog-based
IFC systems and in Fides-style monitors. Fully faithful, no simplification.

**Note:** \(U[v]\) must be maintained correctly under insertions. Because insertion can invalidate
the topological order, we use the approach in `05_ALGORITHM/PSEUDOCODE.md` §2 (re-sort on
violation, mark dirty). We count re-sorts as part of the build cost and report them.

### 2.3 `LC2` — two-sided node closure

`LC` plus the symmetric test using the backward closure \(U^{-}(t)\).

**Purpose:** a deliberate **negative-result baseline**. If `LC2 ≈ LC`, we have empirical evidence
that the limitation of `LC` is *node-locality*, not *direction*. This is a valuable, publishable
observation.

### 2.4 `JOINT-FILTER` — bounded-hop joint filter

For each source \(s\) and each 2-hop intermediate \(v\in \mathrm{out}(s)\), store the backward label
closure of \(v\). A query \((s,t,\Psi)\) certifies absence if, for every \(\Psi\)-labelled
out-edge \((s,v)\) with \(v\neq t\), the backward closure of \(v\) has no \(\Psi\)-label **and**
\(t\notin\mathrm{in}(v)\) via a \(\Psi\)-labelled edge.

**Fidelity:** a faithful implementation of the *spirit* of a 2-hop label filter, not of any
specific published construction. **Must be labelled as such.**

**Already prototyped** in `_tools/fixed_twohop.py`.

### 2.5 `TGT-AWARE` and `EXACT` — the exact ceiling

Compute \(\mathcal{F}(s,t)\) (set of label sets of paths) by reverse-topological DP, and
`EXACT` additionally minimises it to the antichain \(\mathcal{M}(s,t)\).

**Purpose:** (i) the CAR ceiling (both are 100 %), (ii) the **oracle for validating positives**
of any partial index, (iii) the space-cost reference.

**Limitations to state:** the family is exponential in \(k\); these are feasible only for small
instances (\(n\le 300\), \(k\le 6\)). The paper reports the **largest feasible instance** and
does not extrapolate silently.

**Already prototyped:** `_tools/proto_target_aware.py` (CAR = 100 %, 0 unsound, \(n=60,120,240\)).

### 2.6 `LANDMARK-LITE` — the critical baseline, and the fairness trap

**What the original does (per the abstract and method summary we could verify):** Valstar et al.
build a 2-hop-covering index in which each node stores, for each reachable partner, a **bounded
set of labels**; a **per-node label budget** bounds the space. The index answers path-constrained
reachability queries quickly and **permits false negatives**.

**Our reimplementation (simplified):**

```text
For each vertex v, maintain a budget L (labels per partner).
Build a 2-hop covering: for each (s,t) pair reachable in <= 2 hops, store the label set
of a witness path, truncated to L labels (arbitrary truncation order).
Query(s,t,Ψ): if (s,t) is covered and the stored label set ⊆ Ψ and the witness path is
               Ψ-admissible → TRUE (if we kept a witness) else "no path" (FALSE).
               The truncation is what makes it unsound.
```

**FAIRNESS RULES (binding):**

1. The `LANDMARK-LITE` baseline is used **only** to (a) measure the rate of unsound negatives and
   (b) show that space control via label truncation is fundamentally unsound for our purpose.
2. **No speed comparison against `LANDMARK-LITE` is reported.** A simplified reimplementation
   cannot support a speed claim, and reporting one would be misleading.
3. The paper states, in the results, verbatim: *"LANDMARK-LITE is a simplified reimplementation
   of the label-budget mechanism of Valstar et al. (2017); its query timings are not
   representative of the original construction and are not used for any performance claim."*
4. If time permits (Phase 8, week 35+), attempt the full landmark construction; only then may a
   speed comparison be considered — and it must then be reported with the original authors' own
   code if available.

### 2.7 `P2H+` — 2-hop indexing

**Simplified reimplementation:** a 2-hop labelling with an \(n\times n\) bitset and a per-pair
filter. **Used only** to demonstrate the "fast but unsound" corner of the design space and to
provide the space reference. Same fairness rules as `LANDMARK-LITE`.

### 2.8 `DLCR-REF` — cited, not implemented

**Reason:** we have **metadata + abstract** access to Chen, Peng, Wang, Yu (PVLDB 15(8), 2022), not the full
text, and reimplementing a published system from an abstract would be unsound scholarship.
**We therefore cite the published bounds** (\(O(nm)\) build and space) and do **not** report
empirical DLCR numbers. The paper's space comparison against DLCR is therefore an
**analytical comparison of published complexity bounds**, and must be labelled as such.

**This is a deliberate limitation, reported honestly** (see `01_LITERATURE_REVIEW/VERIFIED_PAPERS.md`).

### 2.9 `NEUROTAINT-STYLE` — the application baseline

**Model:** a monitor that runs one "expensive analysis" per sink invocation. In NeuroTaint's
cost-control rule this is *"one extra LLM call per sink invocation"* (arXiv 2604.23374).

**Simulation:** we do **not** need to actually call an LLM to compare *counts*. The metric is the
**number of expensive analyses**. We report:
* `NEUROTAINT-STYLE`: \(|T|\) expensive analyses (one per sink).
* `APEX`: \(\#\{t : \exists s, \text{Certify}(s,t,\Psi)\neq\text{FALSE}\}\).

**If** we also report wall-clock, the expensive analysis must be a **deterministic, cached local
component** so the comparison measures the monitor's overhead rather than LLM latency variance.
This is stated in the paper.

---

## 3. Fairness conditions (binding on the whole campaign)

| # | Condition |
|---|---|
| F1 | Every method is evaluated on the **identical** query workload of each instance. |
| F2 | The ground truth is computed **once** per query by the oracle and reused. |
| F3 | Every method runs in the **same process**, on the **same machine**, with the **same seeds**, in the **same** random order. |
| F4 | Timing includes **all** method-specific work (preprocessing amortised over the stream, and separately reported). |
| F5 | Memory is measured as **peak RSS** and as the method's own **index bytes**; both are reported. |
| F6 | Warm-up iterations are discarded and their number is stated. |
| F7 | Unsound answers are counted per method and **reported**, never suppressed. |
| F8 | Simplified reimplementations are **labelled as such** in every table and figure where they appear. |
| F9 | No method is tuned on the test instances; tuning happens on a **held-out** configuration set, and the tuning procedure is documented. |
| F10 | Python vs. compiled-language caveats are stated wherever a timing appears. |

---

## 4. Honest framing of the performance claims

Given that everything is implemented in Python, the paper must **not** claim "APEX is 40× faster
than DLCR". The defensible claims are:

1. **Structural (strongest, language-independent):** a certified query performs **zero graph
   traversals**; it is a constant number of memory probes. This holds in any implementation.
2. **Algorithmic:** the total work over an episode is \(O(m + nk p + q)\) instead of
   \(O(q\cdot m)\). Language-independent.
3. **Empirical (Python-specific, but valid within the harness):** the measured CAR, the measured
   index bytes, and the measured reduction in the number of expensive sink analyses. **The
   CAR and the analysis-count reduction are language-independent; only the wall-clock ratios are
   language-bound.**

**The paper's headline metric should therefore be CAR and the sink-analysis reduction, not
wall-clock speedup.** This is a deliberate, defensible choice and it is stated explicitly.

---

## 5. Optional strengthening: a compiled core

If the wall-clock comparison is judged important by reviewers, a **small compiled core** (C++ or
Rust) can be written for the hot path (bitmask test + frontier lookup) behind a Python binding.
**Decision:** deferred to Phase 8, week 39, *only if* the Python results are complete and
time permits. The paper will note its presence if used. This avoids jeopardising the core
deliverable for a secondary result.

---

## 6. Baseline checklist (for the results section)

- [ ] `BRUTE` verified against `EXACT` on small instances (agreement on 100 % of queries).
- [ ] `LC` verified sound: 0 unsound negatives over the full fuzz suite.
- [ ] `LC2` verified sound: 0 unsound negatives.
- [ ] `JOINT-FILTER` verified sound: 0 unsound negatives.
- [ ] `TGT-AWARE` / `EXACT` agree with `BRUTE` on 100 % of queries (both directions).
- [ ] `LANDMARK-LITE` **demonstrably** produces unsound negatives (otherwise the baseline is
      wrong and the point is lost) — and the rate is reported.
- [ ] `P2H+` simplification labelled in every table.
- [ ] `DLCR` appears only as published bounds, never as empirical numbers.
- [ ] `NEUROTAINT-STYLE` reported as counts, not timings (unless with a deterministic substitute).
- [ ] Fairness conditions F1–F10 verifiable from the harness code.
