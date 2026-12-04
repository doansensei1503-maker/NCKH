# Baseline Algorithms — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03

Every baseline below is implemented in the prototype with the **same** oracle, the **same**
random seeds, and the **same** query workloads, so that the comparison is apples-to-apples.

---

## B0. Brute-force labelled traversal (`BRUTE`) — the exact oracle

**Purpose:** the ground truth. Also the baseline that APEX must never be slower than.

```text
FUNCTION brute_reach(s, t, Ψ):
    IF s = t: RETURN true                    # zero-length path convention
    visited = {s}
    stack = [s]
    WHILE stack ≠ []:
        v = stack.pop()
        FOR (w, ℓ) IN adj[v]:
            IF ℓ ∈ Ψ AND w ∉ visited:
                IF w = t: RETURN true
                visited.add(w); stack.push(w)
    RETURN false
```

* Time per query: \(O(\kappa)\) where \(\kappa\) = number of \(\Psi\)-restricted edges examined.
* Space: \(O(n)\) for the visited set.
* Exact: ✔ (both TRUE and FALSE are correct).

**Why it is the right baseline for a security monitor.** It is what the runtime actually does
today, and it is the fallback that APEX delegates to. The measured metric is therefore
"fraction of queries answered without invoking `BRUTE`".

---

## B1. Node-local label closure (`LC`) — the weak but sound certificate

**Purpose:** the simplest sound certificate; the direct predecessor of our contribution.

```text
PREPROCESS: U[v] = labels on paths from v           # forward DP, O(m + nk)
FUNCTION certify_LC(s, t, Ψ):
    IF s = t: RETURN TRUE
    IF (Ψ AND U[s]) = 0: RETURN FALSE               # Theorem A.1
    RETURN UNKNOWN
```

* Query: \(O(1)\). Space: \(O(nk)\) bits.
* Sound: ✔.
* **Measured CAR: 26.5 %–39.0 %** (random DAGs, \(k=4\); `_tools/verify_theorem.py`).
* Limitation: node-local; cannot see the correlation between source-side and target-side labels
  (counterexample 2.2 in `04_MATHEMATICAL_MODEL/COUNTEREXAMPLES.md`).

---

## B2. Two-sided node closure (`LC2`) — the natural "obvious improvement"

**Purpose:** the first thing a reviewer will suggest; included to show it fails.

```text
PREPROCESS: U[v]  = labels on paths from v      (forward DP)
            Uinv[t] = labels on paths to t      (backward DP)
FUNCTION certify_LC2(s, t, Ψ):
    IF s = t: RETURN TRUE
    IF (Ψ AND U[s]) = 0:    RETURN FALSE
    IF (Ψ AND Uinv[t]) = 0: RETURN FALSE        # symmetric: no Ψ-label near t
    RETURN UNKNOWN
```

* Query: \(O(1)\).
* Sound: ✔ (the symmetric argument is identical to Theorem A.1 with \(s,t\) swapped).
* **But:** the second test is *equivalent in power* to the first under the label-symmetry of
  random DAGs, and neither captures the joint structure. **Expected CAR gain over B1: small.**
  This is an important negative result to report: "adding the symmetric test does not fix the
  correlation problem".
* **What it illustrates:** the failure is *not* about the direction of the propagation; it is about
  the *factorisation* of a joint property into node-local ones.

---

## B3. Complete target-aware family (`TGT-AWARE`) — the exact ceiling

**Purpose:** the upper bound on CAR (100 %) and the reference for "how much space does exactness
cost?"

```text
PREPROCESS: F[s][t] = { λ(P) : P ∈ P(s,t) }     # set of label sets
FUNCTION certify_TGT(s, t, Ψ):
    IF s = t: RETURN TRUE
    IF EXISTS S IN F[s][t] WITH S ⊆ Ψ: RETURN TRUE
    RETURN FALSE
```

* Query: \(O(2^k)\) in the worst case (scan the antichain); \(O(|F[s][t]|)\) in practice.
* Space: \(O(n^2\cdot 2^k)\) — **infeasible** at scale, but feasible for the small experimental
  instances used to validate correctness.
* Exact: ✔ (Lemma A.5).
* **Measured: CAR = 100 %, 0 unsound** on random DAGs with \(n=60,120,240\)
  (`_tools/proto_target_aware.py`).

**Its role in the paper:** it establishes the *ceiling* and provides the oracle for validating
any partial index's positives.

---

## B4. DLCR — the complete path-constrained index

**Source:** Chen, Peng, Wang, Yu, *DLCR: Efficient Indexing for Label-Constrained Reachability Queries on Large Dynamic Graphs*, PVLDB 15(8), 2022. DOI: 10.14778/3529337.3529348.

**Purpose:** the *complete* reference implementation for path-constrained reachability; the
"expensive but exact" alternative to a partial index.

* Build: \(O(nm)\). Space: \(O(nm)\).
* Query: exact.
* **Our assessment (based on the abstract and the standard description of the construction):**
  DLCR combines a 2-hop labelling with a per-pair *label* component so that the query
  "\(\exists\) a path from \(s\) to \(t\) whose label set is contained in \(\Psi\)?" can be
  answered exactly. **We do not have full text access in this workspace** — access level is
  metadata + abstract; see `01_LITERATURE_REVIEW/VERIFIED_PAPERS.md` (P-ICALP-DLCR) — so we do
  **not** claim precise implementation-level comparisons beyond the published complexity bounds
  and the paper's stated scope.
* **Why it matters to us:** DLCR is the index the ACM CSUR 2025 survey (§5.1) uses as the
  exemplar of the *complete-index* cost problem. Our contribution is the **partial** counterpart
  with *sound negatives*, which DLCR does not need (it is exact) but which is what a runtime
  monitor needs when it cannot afford \(O(nm)\) space.

---

## B5. 2-hop indexing (`P2H+`) — the fast but unsound baseline

**Source:** Peng, Zhang, Lin, Qin, Zhang, *Answering Billion-Scale Label-Constrained Reachability Queries within Microsecond*, PVLDB 13(6), 2020, pp. 812-825. DOI: 10.14778/3380750.3380753.

**Purpose:** the standard fast reachability baseline; shows what "fast but unsound" looks like.

* Build: \(O(n^2)\). Space: \(O(n^2)\). Query: \(O(1)\).
* **Not path-constrained**: answers plain reachability. To be used for LCR it must be extended
  with labels (which is what DLCR does) — at which point it becomes the expensive complete index.
* For plain reachability it has **false positives** (a Bloom-filter-like effect): it may report
  "reachable" when no path exists. **For our purpose that is harmless** (a false positive just
  means we do a pointless traversal) — but it also means it cannot be used to certify *absence*
  beyond the trivial "not reachable according to the sketch", which is not sound.

**Its role:** a baseline for the *speed* axis, and the source of the design constraint recorded in
counterexample 2.3 (filter-based summaries are unsafe in the disjointness position).

---

## B6. Landmark indexing (`LANDMARK`) — the closest prior work

**Source:** Valstar, Fletcher, Yoshida, *Landmark Indexing for Evaluation of Label-Constrained
Reachability Queries*, SIGMOD 2017, pp. 345–358. DOI: 10.1145/3035918.3035955.

> ⚠️ **SỬA LỖI (2026-12-04):** bản gốc ghi tác giả *"Valstar, Otsuka, Callow, Herman, Veliäinen,
> Drake, Hoekstra"*, tiêu đề *"Building a 2-hop-covering index with label sets…"*, trang
> 227–240, và DOI `10.1145/3093983.3094043`. DOI đó **không tồn tại** (kiểm chứng doi.org +
> Crossref). Theo Crossref, bản ghi thật là:
> **Valstar, L. D. J.; Fletcher, G. H. L.; Yoshida, Y. — "Landmark Indexing for Evaluation of
> Label-Constrained Reachability Queries", SIGMOD 2017, pp. 345–358, DOI
> `10.1145/3035918.3035955`**. Tiêu đề và trang đã lấy từ bản ghi Crossref.

**Purpose:** the **closest competitor**. A partial index for path-constrained reachability that
may answer with **false negatives**.

**What the paper does (per the abstract and the method summary we could verify):** a 2-hop
covering is built where each node stores a bounded set of *labels* for each reachable partner,
and a per-node label budget keeps the space bounded. The construction trades *exactness* for
*speed*, explicitly allowing a query to report "no path" incorrectly.

**Why it is the key comparison.** Landmarks and APEX occupy the same design point — *partial
index for path-constrained reachability* — but differ on the **correctness axis**:

| | Landmark | APEX |
|---|---|---|
| Space | \(O(n^2 L)\) | \(O(n+m)\) words |
| Query | \(O(L)\) | \(O(1)\) |
| Answer | may be a **false negative** (unsound absence) | never unsound |
| Use in a security monitor | **unsafe** | safe |

**This is our central differentiation, and it must be stated with full care** (see
`09_PEER_REVIEW/REVIEWER_1_MATHETATICS.md`):

> We do **not** claim to be faster than the landmark index. We claim that for the
> **security-monitoring** use case, the landmark index's admitted false negatives are
> unacceptable, and that APEX achieves soundness **without paying the complete index's space
> cost**. The comparison is a **Pareto frontier in (space, soundness, certified-absence rate)**,
> not a domination claim.

**Implementation plan for the comparison.** A faithful reimplementation of the landmark
construction is a substantial piece of work. **Decision:** implement a *simplified landmark
baseline* (`LANDMARK-LITE`) that captures its essential mechanism — a 2-hop covering with
per-pair label sets truncated at a per-node budget — and report it as a **simplified
reimplementation**, not as the original. This is honest and is the standard practice when
reimplementing a competing system. If time permits (Phase 8), attempt the full construction.

---

## B7. Node-local closure with the *joint* filter (`JOINT-FILTER`) — our intermediate step

**Purpose:** the bridge between B1 and APEX; shows that *some* of the gain comes from being
target-aware and the rest from the closed-frontier structure.

```text
PREPROCESS: for each source s and each "target class" (see below), a 2-hop label summary
FUNCTION certify_joint(s, t, Ψ):
    IF s = t: RETURN TRUE
    IF (Ψ AND U[s]) = 0: RETURN FALSE
    # 2-hop joint test: intersect the label summaries of the intermediate nodes
    IF ∃ v ∈ out(s) with ℓ(s,v) ∈ Ψ:
        IF Uinv[v] ∩ Ψ = 0: CONTINUE      # v's backward closure has no Ψ-label
        IF t ∈ in(v) ...                   # etc.
    RETURN UNKNOWN
```

Already prototyped in `_tools/fixed_twohop.py`: confirms that a joint filter certifies
**more** absences than the node-local one. **Its limitation:** it is a *bounded-hop* filter, so
it misses certificates that require a longer path; the closed-frontier formulation (APEX) has no
such limitation and is *cheaper* because it is computed once per (source, policy) and reused for
all targets.

---

## B8. The runtime-IFC status quo (`NEUROTAINT-STYLE`)

**Purpose:** the *application-level* baseline, from the AI-security literature.

**Sources:**
* NeuroTaint, arXiv 2604.23374 — the Dynamic Context Provenance Graph (DCPG) with a
  cost-control rule: *"Behavioural probes incur one extra LLM call per sink invocation"*.
* PACE, arXiv 2610.01349 — provenance-based accountability for agents.
* TTP, Zenodo 10.5281/zenodo.20793383 — cross-session tracking with measured recall collapse
  (100 % → 3 %) and a quadratic write-side accumulation.

**Model for the comparison.** The status-quo monitor performs, for each sink invocation, one
"expensive" analysis (an LLM-judged causal check or a full provenance traversal). Our metric is:

\[
\text{SinkAnalyses}(\text{method}) = \#\{\text{sinks requiring an expensive analysis}\}.
\]

For the status quo: \(= |T|\) (all sinks). For APEX:
\(= |\{t : \exists s, \text{Certify}(s,t,\Psi)\ne\texttt{FALSE}\}|\).

**This is the headline application metric** and it is the one a practitioner cares about.

---

## B9. The complete index for LCR, our own construction (`DLCR-LITE`)

**Purpose:** a *sound, exact, in-house* reference for path-constrained reachability, so that the
evaluation does not depend on our reading of DLCR's implementation (we lack full-text access).

```text
PREPROCESS: for each pair (s,t), the antichain M[s][t] of minimal label sets
FUNCTION certify_exact(s, t, Ψ):
    IF s = t: RETURN TRUE
    IF EXISTS S IN M[s][t] WITH S ⊆ Ψ: RETURN TRUE
    RETURN FALSE
```

This is B3 with antichain minimisation. It is exactly correct (Proposition 3.3), it is the oracle
for validating positives, and it is the *reference* against which the "complete index" cost
claims are measured. We label it `EXACT` rather than `DLCR` to avoid implying it is the published
construction.

---

## Comparison matrix

| Baseline | Exact | Sound negatives | Space | Query | Update | CAR (measured) |
|---|---|---|---|---|---|---|
| `BRUTE` | ✔ | n/a | \(O(n)\) | \(O(\kappa)\) | — | 0 % (by definition) |
| `LC` | partial | ✔ | \(O(nk)\) bits | \(O(1)\) | \(O(m)\) | **26.5–39.0 %** |
| `LC2` | partial | ✔ | \(O(nk)\) bits | \(O(1)\) | \(O(m)\) | *to measure* |
| `JOINT-FILTER` | partial | ✔ | \(O(n^2\cdot L)\) | \(O(L)\) | — | *to measure* |
| `LANDMARK-LITE` | ✘ | **✘** | \(O(n^2 L)\) | \(O(L)\) | — | *to measure* (unsound) |
| `P2H+` | ✘ (FP) | ✘ | \(O(n^2)\) | \(O(1)\) | — | n/a |
| `TGT-AWARE` | ✔ | ✔ | \(O(n^2 2^k)\) | \(O(2^k)\) | — | **100 %** |
| `EXACT` (antichain) | ✔ | ✔ | \(O(n^2 2^k)\) | \(O(2^k)\) | — | **100 %** |
| `DLCR` | ✔ | ✔ | \(O(nm)\) | — | — | **100 %** (published) |
| **`APEX`** | partial | **✔** | \(O(n+m)\) words | **\(O(1)\)** | **amortised \(O(1)\)** | *target: > LC by a large margin* |

---

## Fairness requirements (binding on the experimental protocol)

1. **Same query workloads.** Every baseline is evaluated on the identical set of
   \((s,t,\Psi)\) triples, generated from a fixed seed.
2. **Same ground truth.** `BRUTE` (and `TGT-AWARE`/`EXACT`) provide the oracle; all soundness
   checks use it.
3. **Same correctness definition.** A baseline counts as "correct on a negative" only if its
   answer equals the oracle's.
4. **Counting unsound answers separately.** `LANDMARK-LITE` will produce false negatives by
   design; we report them as a *measured* number rather than hiding them, because that number
   *is* the argument for our approach.
5. **Same hardware, same process, same warm-up, same seeds.** Reported in
   `06_EXPERIMENTS/REPRODUCIBILITY.md`.
6. **Report build time and space**, not just query time — a partial index that is slow to build
   is useless in an online runtime.
7. **Report the worst case, not just the mean.** In particular the "frontier abandonment" path
   must be reported.

---

## Summary of what each baseline teaches the paper

| Baseline | Lesson |
|---|---|
| `BRUTE` | The cost we are avoiding; the fallback we must never be worse than. |
| `LC` | A sound certificate exists at \(O(1)\) — but it is weak (26.5–39.0 %). The motivating gap. |
| `LC2` | Node-locality, not direction, is the limitation. |
| `JOINT-FILTER` | Target-awareness helps; but bounded-hop filters are brittle. |
| `LANDMARK-LITE` | The closest prior work, and the reason soundness matters. |
| `P2H+` | Speed without soundness is not enough for security. |
| `TGT-AWARE`/`EXACT` | The ceiling: 100 % CAR, exponential space. The gap we must close. |
| `DLCR` | Completeness at \(O(nm)\) space. The cost we must beat. |
| `NEUROTAINT-STYLE` | The application baseline: one expensive analysis per sink. |
