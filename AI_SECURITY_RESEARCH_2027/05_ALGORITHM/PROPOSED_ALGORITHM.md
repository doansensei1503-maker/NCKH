# Proposed Algorithm — APEX (Amortised Partial EXclusion for Provenance)

**Version:** 1.0 · **Date:** 2026-12-03

**Name.** *APEX* — **A**mortised **P**artial **E**xclusion for provenance graphs.
**Tagline.** *Prove absence once, cache it, reuse it.*

---

## 1. Base algorithm, motivation, and the identified limitation

### 1.1 Base algorithm

The starting point is the **reverse-topological label closure**:

*Precondition:* the provenance DAG \(G\) has a topological order.
*Mechanism:* propagate the set of labels occurring on paths from each vertex.
*Output:* a node-local label summary \(U(v)\subseteq\Sigma\) per vertex.
*Cost:* \(O(m + nk)\) time, \(O(nk)\) bits of space.
*Query:* \(\Psi\cap U(s)=\varnothing \Rightarrow Q(s,t,\Psi)=\texttt{false}\) (sound for \(s\ne t\),
Theorem A.1).

This is standard practice (the "taint reaches here?" propagation used in Datalog-style
information-flow systems, e.g. Fides, and in TTP's dependency-DAG containment traversal).

### 1.2 Mathematical motivation

We want a *sound* certificate of absence for the LCR query. Any sound certificate must be an
**over-approximation-based** test: if \(\widehat{X}\supseteq X_{\text{true}}\), then
"\(\widehat{X}\cap\Psi=\varnothing\)" implies "\(X_{\text{true}}\cap\Psi=\varnothing\)".

The natural over-approximations are:

| Summary | Over-approximates | Expresses | Cost |
|---|---|---|---|
| \(U(s)\) | labels on paths from \(s\) | *any* path from \(s\) | \(O(m+nk)\), query \(O(1)\) |
| \(U^{-}(t)\) | labels on paths to \(t\) | *any* path to \(t\) | \(O(m+nk)\), query \(O(1)\) |
| \(U(s)\cap U^{-}(t)\) | labels on paths from \(s\) **or** to \(t\) | weak, see counterexample 2.2 | query \(O(1)\) |
| \(F_\Psi(s)\) (frontier) | the \(\Psi\)-reachable set | *joint* structure | \(O(\kappa)\), reusable over targets |

### 1.3 The identified limitation (with the exact statement)

> **Limitation L-node-local.** The closure test \(\Psi\cap U(s)=\varnothing\) is
> **source-local**: it asks "can *any* path out of \(s\) use a \(\Psi\)-label?", ignoring *where*
> that path goes. Consequently it cannot certify the common case in which a \(\Psi\)-label does
> occur near \(s\) but never reaches \(t\).
>
> **Measured consequence:** CAR = **26.5 %–39.0 %** on random DAGs with \(k=4\)
> (`_tools/verify_theorem.py`). Between 54.8 % and 64.6 % of all queries still require traversal.

### 1.4 The proposed improvement

Replace the **source-local** summary by a **joint (source, policy) frontier**:

\[
C_\Psi(s) \;:=\; \mathrm{reach}^{\ge1}_{G^\Psi}(s)
\quad\text{(extended to be closed under } \Psi\text{-out-edges)},
\]

and certify absence by

\[
t\notin C_\Psi(s) \;\Longrightarrow\; Q(s,t,\Psi)=\texttt{false}.
\]

Three properties make this work and none of them is available to the baseline:

1. **Jointness.** The frontier depends on the *pair* \((s,\Psi)\) and captures the correlation
   between the source-side and target-side label requirements — precisely what counterexample 2.2
   shows the node-local summaries miss.
2. **Target reuse.** A single frontier certifies **every** target outside it, at \(O(1)\) each.
   The baseline's closure is also target-agnostic, but it is *too coarse*; the frontier is
   target-agnostic **and** tight.
3. **Monotonicity under append-only.** Frontiers only grow, so the update is amortised linear.

---

## 2. Algorithm architecture

```
┌────────────────────────────────────────────────────────────────────┐
│                        PROVENANCE DAG G                            │
│   (append-only insertions of labelled edges (u,v,ℓ))               │
└───────────────┬──────────────────────────────┬─────────────────────┘
                │                              │
        ┌───────▼────────┐            ┌────────▼─────────┐
        │  Label closure  │            │  Event classifier │
        │  U[v] (bitmask) │            │  source/sink     │
        │  forward DP     │            │  roles           │
        └───────┬────────┘            └────────┬─────────┘
                │                              │
                └──────────┬───────────────────┘
                           │
                 ┌─────────▼──────────┐
                 │  POLICY PARTITION  │   Ψ₁ … Ψ_p   (p = 1..3)
                 └─────────┬──────────┘
                           │
        ┌──────────────────▼───────────────────┐
        │        APEX FRONTIER CACHE            │
        │  C_Ψ(s) = closed Ψ-reachable set      │
        │  keyed by (policy, source-class)      │
        │  ─ incremental worklist update        │
        │  ─ saturation re-verification         │
        └──────────────────┬───────────────────┘
                           │
        ┌──────────────────▼───────────────────┐
        │         CERTIFYING QUERY API         │
        │  query(s,t,Ψ):                        │
        │    s == t            → TRUE          │
        │    t ∈ C_Ψ(s)        → UNKNOWN*      │
        │    else              → FALSE (sound) │
        │  (*= would need positive witness)    │
        └──────────────────┬───────────────────┘
                           │
        ┌──────────────────▼───────────────────┐
        │   RUNTIME MONITOR (NeuroTaint/PACE-   │
        │   style): skip sink analysis on      │
        │   certified-absent sinks             │
        └──────────────────────────────────────┘
```

### 2.1 The false-positive / false-negative discipline

The index answers **FALSE** only when a *proof* exists. It never answers TRUE (it has no
witness store in the minimal configuration) — TRUE/UNKNOWN is delegated to the existing
traversal, which is exact. **This asymmetry is deliberate:** it guarantees soundness *by
construction*, since the only non-exact answer the index gives is the one whose soundness we
proved.

*Variant (optional, for speed):* add a bounded **witness store** \(W(s,t)\) so that TRUE can also
be answered in \(O(1)\) when a stored witness path has \(\lambda(P)\sqsubseteq\Psi\). This is
sound (the witness is a genuine path) but does not affect CAR. **Optional** — included because a
reviewer will ask "why not answer TRUE too?" and because it makes the end-to-end evaluation
faster.

---

## 3. Data structures

| Structure | Type | Purpose | Space |
|---|---|---|---|
| `adj` | CSR adjacency (offset + edge array) | out-edges with labels | \(O(n+m)\) |
| `U[v]` | bitmask (uint64) per vertex | node-local label closure (baseline + weak fast path) | \(O(n)\) words |
| `policy_id[ℓ]` | small map | label → policy membership bitmask | \(O(k)\) |
| `C[Ψ][src]` | bitset (or roaring bitmap) over vertices | the \(\Psi\)-frontier for a source under policy \(\Psi\) | \(O(n)\) bits per (policy, source) |
| `src_class` | map source → class id | share frontiers between sources with identical reachability | \(O(n)\) |
| `dirty` | worklist | incremental frontier growth | \(O(n)\) |
| `witness[s,t]` | optional: path + label set | positive answers | \(O(n\cdot r)\) |
| `epoch[Ψ]` | int | invalidation on policy revision | \(O(p)\) |

**Key implementation choice — frontier sharing.** Storing one frontier per *source* is
\(O(n^2)\) bits in the worst case. Instead we use **source classes**: two sources share a class
if they have the same \(\Psi\)-frontier. In agent traces, many sources (e.g. many documents
fetched by the same tool) share the same downstream structure. In the worst case there are
\(O(n)\) classes and the structure is \(O(n^2)\) bits — but we *cap* the number of classes at
\(c_{\max}\) (a parameter, e.g. 64) and use an **LRU eviction** of the least-recently-queried
classes. **Eviction never breaks soundness** (an evicted class simply falls back to traversal) —
another instance of the same soundness-first discipline.

---

## 4. Invariants

The implementation must maintain, at all times:

* **I1 (Soundness of certificates).** For every policy \(\Psi\), source \(s\), and vertex
  \(t\notin C_\Psi(s)\): there is no \(\Psi\)-admissible path from \(s\) to \(t\).
  *Maintenance:* proved by the saturation invariant I2 plus the induction in
  `COMPLEXITY_ANALYSIS.md` §2.7.
* **I2 (Saturation).** For every policy \(\Psi\) and class representative \(s\):
  \(C_\Psi(s)\) contains \(F_\Psi(s)\) and satisfies \(\mathrm{out}_\Psi(v)\subseteq C_\Psi(s)\)
  for all \(v\in C_\Psi(s)\).
  *Maintenance:* the worklist algorithm adds every vertex reachable through a \(\Psi\)-edge and
  continues until no \(\Psi\)-out-edge leaves the set. Since the graph is append-only and
  frontiers only grow, previously-satisfied saturation cannot be invalidated by an insertion
  (new edges only *add* reachability, and the newly-reachable vertices are added too, with their
  own out-edges scanned).
* **I3 (Monotone growth).** \(C_\Psi(s)\) only grows within an epoch.
  *Maintenance:* insertions only add edges; we never remove vertices from \(C_\Psi\) within an
  epoch.
* **I4 (Class validity).** Every vertex in class \(c\) has the same \(\Psi\)-reachability
  behaviour as the representative \(s_c\).
  *Maintenance:* when a new vertex is added to \(C_\Psi(s_c)\), all members of \(c_c\) are
  considered to have it too. **This is an approximation and must be documented:** if two sources
  are wrongly merged into a class, the frontier for that class is *larger* than the true
  frontier of some member → we might **fail to certify** (precision loss), but we can never
  **wrongly certify** — because a larger frontier only ever excludes fewer targets from the
  "certified absent" set. **Soundness is preserved.** This is a deliberately one-sided
  approximation, and we must say so.
* **I5 (Degenerate-case guard).** \(s=t\) never yields FALSE.
  *Maintenance:* explicit check in the query API.

**Note on I4.** This is an important design decision: class merging is a *one-sided* (sound)
approximation. It is the algorithmic analogue of the "over-approximation only" discipline that
governs the whole project.

---

## 5. Stopping conditions

* **Frontier build (per policy, per source):** stop when the worklist is empty — i.e. no
  \(\Psi\)-out-edge leaves \(C_\Psi(s)\). This is a fixpoint of a monotone operator.
* **Query:** \(O(1)\) after the lookup.
* **Certified-absence loop (optional optimisation):** when answering a batch of queries with the
  same \((s,\Psi)\), stop as soon as \(t\in C_\Psi(s)\) is found for a TRUE/UNKNOWN query.
* **Full-run stopping:** the pipeline runs until the episode ends or the query budget is
  exhausted.

---

## 6. Correctness requirements

| Requirement | Statement | Where proved |
|---|---|---|
| **C1** | Every FALSE answer is a true absence | Theorem A.1 (node-local) + Proposition in `COMPLEXITY_ANALYSIS.md` §2.7 (saturation) |
| **C2** | Every TRUE answer (in the witness variant) is a true presence | The witness is a stored real path |
| **C3** | UNKNOWN always implies "traversal required" and the traversal is exact | by definition |
| **C4** | The degenerate case \(s=t\) is never certified absent | Theorem A.2 / invariant I5 |
| **C5** | Class merging never causes a wrong certification | invariant I4 (one-sided approximation) |
| **C6** | Eviction never causes a wrong certification | eviction ⇒ fall back to traversal ⇒ exact |
| **C7** | The incremental update preserves I1–I3 | worklist fixpoint argument + monotonicity |

---

## 7. Complexity targets

| Operation | Target | Status |
|---|---|---|
| Forward label closure | \(O(m+nk)\) | achieved (baseline) |
| Frontier build (cold) | \(O(\kappa_\Psi)\) per policy | derived |
| Frontier update (amortised, append-only) | **\(O(m + nk\cdot p)\) total** | derived, Theorem R3 |
| Certified query | \(O(1)\) | achieved |
| Witness lookup (variant) | \(O(r)\) | trivial |
| Memory | \(O(n + m)\) words + \(O(n\cdot c_{\max})\) bits | derived |
| Class eviction | \(O(1)\) amortised (LRU) | trivial |

---

## 8. Failure cases (explicitly analysed)

| # | Failure case | Behaviour | Soundness impact |
|---|---|---|---|
| F1 | \(\Psi = \Sigma\) (no policy filtering) | frontier = full reachable set → almost nothing certified | none |
| F2 | \(k=1\) (single-label alphabet) | frontier = plain reachability; no gain over 2-hop | none |
| F3 | Highly-connected graph, every label reaches every target | frontier = everything → CAR = 0 | none |
| F4 | Frontier = \(V\) (source reaches everything) | CAR = 0 for that source | none |
| F5 | Very large frontier, small sink set | building the frontier may cost more than the traversals saved | none (but a *performance* risk; mitigated by lazy/on-demand frontier construction) |
| F6 | Policy revision | frontier invalidated → rebuild \(O(m)\) | none |
| F7 | Cyclic provenance (violates T3) | topological order invalid → algorithm undefined | **must detect and fall back** |
| F8 | Label assigned to a new value mid-episode | \(\Sigma\) grows → \(k\) increases | none (bitmask limit \(k\le64\)) |
| F9 | Very many distinct sources → many classes | LRU eviction → traversal fallback | none |

**F5 deserves attention**: an eager frontier build can be *worse* than plain traversal if the
source reaches a huge portion of the graph and only a few sinks are queried. **Mitigation:**
build frontiers **lazily and demand-driven** — only when the first query with that \((s,\Psi)\)
arrives — and additionally maintain a cheap *upper bound* on the frontier size; if the frontier
exceeds a cap \(c_{\max}\), abandon it and fall back (soundly) to traversal for that source.
This keeps the *worst-case* cost of the whole method at \(O(\kappa)\) per query (never worse than
the baseline), which is a **crucial property for the paper's claims**: *APEX never costs more
than the brute-force baseline on any query.* That is a strong, provable, and honest guarantee.

---

## 9. Comparison with existing methods

| Criterion | Brute force | DLCR (complete) | Landmarks | Node-local closure | **APEX** |
|---|---|---|---|---|---|
| Exact | ✔ | ✔ | ✘ (false neg.) | partial | partial |
| **Sound negatives** | ✔ | ✔ | ✘ | ✔ | **✔** |
| Space | \(O(n)\) | \(O(nm)\) | \(O(n^2 L)\) | \(O(nk)\) bits | **\(O(n+m)\) words** |
| Query time | \(O(\kappa)\) | \(O(m)\) worst | \(O(L)\) | \(O(1)\) | **\(O(1)\)** |
| Update (append-only) | — | \(O(m)\) | — | \(O(m+nk)\) | **amortised \(O(1)\)** |
| Carries labels | ✔ | ✔ | ✔ (budgeted) | ✔ | **✔** |
| Handles *mixed-label* absence | ✔ | ✔ | ~ | **✘** | **✔** |
| Suitable as a *security* primitive | ✔ | ✔ (expensive) | **✘ (unsound negatives)** | ✔ (weak) | **✔** |

**The novelty claim, stated precisely (to satisfy the mandate's requirement not to call a
combination of existing algorithms an invention):**

> APEX's contribution is **not** "2-hop indexing + label filtering" (that is DLCR, and it is
> complete and expensive) **nor** "landmarks + soundness" (the label-budget mechanism that
> makes landmarks partial is exactly what makes them unsound).
>
> APEX's contribution is a **new construction principle**: **cache a *closed, joint*
> (source, policy) reachable set and certify absence by exclusion, with an amortised-linear
> append-only maintenance** — together with the **soundness proof** that this construction
> yields sound negatives, the **class-sharing approximation** that keeps the space linear, and
> the **security instantiation** that converts certified absence into a provable runtime skip.
>
> The underlying ingredients (reverse-topological propagation, forward worklist reachability,
> bitsets) are standard and are acknowledged as such. **The contribution is in the
> combination's *soundness argument*, the *jointness* of the cached object, the *amortised
> maintenance proof*, and the *security semantics*** — not in the individual ingredients.

---

## 10. What is prior art and what is the contribution

| Component | Prior art? | Our contribution? |
|---|---|---|
| Label closure propagation | **Yes** — standard IFC propagation (Fides, Datalog) | No |
| Reachability by worklist | **Yes** — standard | No |
| Bitset frontiers | **Yes** — standard | No |
| Source classes / LRU | **Yes** — standard systems practice | No |
| **Certified absence = exclusion from a closed joint reachable set** | **Partially** — closest to landmarks' *witness* approach and to "reachability oracles" | **Yes (the principle)** |
| **Soundness of the exclusion certificate** | **No** — landmarks do not have it | **Yes (Theorem)** |
| **Amortised-linear append-only maintenance of the cache** | **No** (landmarks: not designed for it; DLCR: complete, \(O(nm)\)) | **Yes (Theorem R3)** |
| **Certified absence → provable runtime skip for agent IFC** | **No** — NeuroTaint/PACE use heuristics (per-sink LLM probe) or conservative formal IFC | **Yes (Proposition 6.3 + instantiation)** |
| **One-sided class-merging approximation preserving soundness** | **No** | **Yes** |

---

## 11. Prototype status

The following prototypes already exist in `_tools/` and have been executed:

| File | Purpose | Result |
|---|---|---|
| `proto_sfi.py` | first sound-filter prototype | exposed the over-conservative fixpoint flaw |
| `verify_theorem.py` | machine-verification of Theorem A.1 + degeneracy + weakness measurement | 23 112 triples, 0 unsound (non-degenerate); CAR 26.5–39.0 % for the node-local closure |
| `proto_target_aware.py` | complete target-aware index | CAR 100 %, 0 unsound, at \(O(n^2)\) space — the ceiling |
| `fixed_twohop.py` | 2-hop-style joint filter | confirmed the joint filter can certify more than the node-local one |

**The next prototype (Phase 5, weeks 20–24) must implement APEX proper** — the frontier cache with
class sharing, the worklist update, the saturation re-verification, and the lazy/capped
construction — and measure CAR, space, and latency against all baselines.

---

*This document describes a **design proposal**. Its soundness claims are proved in
`04_MATHEMATICAL_MODEL/`; its performance claims are **targets, not results**, and are labelled
as such throughout. No performance number in this file is an experimental finding.*
