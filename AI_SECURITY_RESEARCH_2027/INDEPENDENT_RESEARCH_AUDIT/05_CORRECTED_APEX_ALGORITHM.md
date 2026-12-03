# 05 — Corrected APEX Algorithm

**Version:** 2.0 (corrected) · **Date:** 2026-12-03
**Supersedes:** `05_ALGORITHM/PSEUDOCODE.md` v1.0 and
`05_ALGORITHM/PROPOSED_ALGORITHM.md` v1.0 as the **normative** specification.
**Soundness:** `04_FORMAL_SOUNDNESS_PROOF.md`, Theorem S.

> **Status of the original documents.** They are retained unchanged as the historical record. This
> document is the specification to implement. The differences are itemised in §12.

---

## 1. What changed, and the one principle behind all of it

The original design reasoned: *"monotone growth under append-only ⇒ cached summaries stay
sound."*

**That implication is false for absence certificates.** Monotone growth is sound for the
**positive** answer (reachability) — a stale under-approximation may cause a false "not
reachable", which the fallback traversal then corrects. It is **unsound** for the **negative**
answer (certified absence), because a stale under-approximation causes a false "definitely not
reachable" and **the traversal is skipped precisely because of it**.

> ### Principle O (over-approximation)
> **Every cached summary used to certify absence must be an over-approximation of the
> corresponding true set at the moment of use.**
>
> Equivalently: the cache's *validity* must be an **explicit, checked condition**, not an
> emergent property of the data flow.

Five changes follow from this principle:

| # | Change | Fixes |
|---|---|---|
| 1 | The closure \(U\) is maintained **incrementally** as a superset | F-03 |
| 2 | Frontiers carry a **version**; a stale frontier is never consulted | F-01, CE-1 |
| 3 | `GrowFrontier` **resumes** from the stored frontier | F-01, restores the amortised bound |
| 4 | **Class merging is removed** from the initial algorithm | F-02, CE-2 |
| 5 | The reverse adjacency replaces the reachability test in `InsertEdge` | F-07 |

---

## 2. Data structures

```text
CONSTANTS
  kappa_cap        // maximum frontier size before abandoning (default: 4*n)
  c_max            // maximum number of cached per-source frontiers (default: 64)
  witness_limit    // maximum witnesses per (s,t) pair (0 = disabled)

GLOBAL
  G.version        // incremented on every insertion          [NEW]
  adj[v]           // CSR out-adjacency: (w, label)
  rev[v]           // CSR in-adjacency:  (u, label)           [NEW]
  U[v]             // bitmask: label closure of v (superset of truth, always)
  policy_of[ℓ]     // bitmask: which policies include label ℓ
  frontier[s,Ψ]    // bitset over V  +  ver[s,Ψ]                [restructured]
  evicted[s,Ψ]     // set of pairs whose frontier was abandoned [NEW]
  witness[s,t]     // path + label_mask
  topo             // topological order (for the initial build + cycle detection)
```

### 2.1 What changed and why

* **`rev[v]` (new).** The reverse adjacency is what lets `InsertEdge` find the affected
  frontiers in \(O(\text{in-degree})\) instead of performing a reachability query
  (F-07). It is also what makes the incremental closure update possible.
* **`frontier[s,Ψ]` instead of `frontier[Ψ, class]`.** Class merging is removed, so the cache is
  keyed by source. **Consequence:** the space bound changes from \(O(c_{\max}\cdot n)\) bits to
  \(O(c_{\max}\cdot n)\) bits *per source* — see §7 for the real number.
* **`ver[s,Ψ]` (new).** The version at which the frontier was last made valid. This is the
  explicit realisation of Principle O.
* **`evicted[s,Ψ]` (new).** Records that a frontier was abandoned for exceeding `kappa_cap`, so
  it is not rebuilt immediately. This is an optimisation; it never affects soundness.
* **No `src_class`, no `reps`, no `dirty` as a correctness mechanism.** `dirty` is retained only as
  an *optional prefetch hint*, clearly marked as not load-bearing.

---

## 3. The core operations

### 3.1 `INSERT_EDGE(u, v, ℓ)` — append-only ingestion

```text
PROCEDURE InsertEdge(u, v, ℓ):
    // --- precondition checks -------------------------------------------------
    IF creates_cycle(G, u, v):                 // via rev[] + DFS, O(affected region)
        REJECT the insertion                   // keeps T3 (DAG) true  [fixes CE-9]
        RETURN FALSE

    // --- mutation ------------------------------------------------------------
    adj[u].append((v, ℓ))
    rev[v].append((u, ℓ))
    G.version += 1

    // --- maintain V1: the closure stays a SUPERSET of the truth -------------
    IncrementalClosureUpdate(u, v, ℓ)

    // --- maintain V2'-c: mark affected frontiers stale ----------------------
    // A frontier F_{s,Ψ} is affected iff the new edge can extend it, i.e. iff
    // u is Ψ-reachable from s, i.e. iff u ∈ F_{s,Ψ}  (given V2'-a).
    // Finding such s exactly is a reachability question; finding them
    // CONSERVATIVELY is enough, because over-marking only costs time.
    FOR EACH policy Ψ WITH ℓ ∈ Ψ:
        FOR EACH cached frontier (s, Ψ'):
            IF s == u OR u ∈ frontier[s,Ψ']:
                mark_stale(s, Ψ')            // ver[s,Ψ'] := 0  (forces growth)
        // The reverse adjacency gives the direct predecessors of u; a frontier
        // containing a predecessor of u may also need growth.
        FOR EACH (p, ℓ') IN rev[u]:
            IF p ∈ frontier[s,Ψ] for some s:  mark_stale(s, Ψ)

    RETURN TRUE
```

**Why the staleness marking is conservative but sound.** Marking too many frontiers stale costs
time (they will be re-grown) but never produces a wrong certificate, because `Certify` re-grows
any stale frontier before consulting it. Marking too few would be unsound. The rule above marks
every frontier that *could* be affected (it uses membership in the cached frontier, which is an
over-approximation of reachability), so it is on the safe side.

**Cost.** The loop over cached frontiers is \(O(c_{\max})\) per policy per insertion, plus
\(O(\deg^{-}(u))\) for the reverse-adjacency term. This is the honest cost; the original
\(O(\deg(u)\cdot p)\) claim was based on a reachability query that is itself \(O(\kappa)\).

**A cheaper exact alternative.** Maintaining, for each policy, the set of sources whose frontier
contains a given vertex (an inverted index) reduces the marking cost to \(O(\text{sources
containing } u)\). This is recommended for the implementation.

### 3.2 `INCREMENTAL_CLOSURE_UPDATE(u, v, ℓ)` — maintaining V1

```text
PROCEDURE IncrementalClosureUpdate(u, v, ℓ):
    // The new edge (u,v,ℓ) means: every ancestor of u gains ℓ and the labels
    // on paths from v.  Propagate along the REVERSE adjacency.
    //
    // delta[x] = the set of labels that must be added to U[x]
    work = [(u, {ℓ} ∪ U[v])]

    WHILE work ≠ []:
        (x, delta) = work.pop()
        IF delta ⊆ U[x]:            // already known: nothing to do
            CONTINUE
        U[x] ← U[x] ∪ delta
        FOR EACH (p, _) IN rev[x]:   // p is a predecessor of x
            work.push((p, delta))
```

**Correctness of V1.** The procedure only ever **adds** labels to \(U[x]\), so \(U[x]\) is
monotonically non-decreasing. Under append-only insertion the true closure is also
non-decreasing, and the procedure propagates exactly the labels that the new edge introduces
to exactly the ancestor set of \(u\). On termination, \(U[x]\supseteq U_{\text{true}}(x)\) for
every \(x\) — indeed \(U[x]=U_{\text{true}}(x)\) after the transaction. The **superset** property
holds at *every* instant during the propagation, which is stronger than needed and is what V1
requires. ∎

**Cost.** Each \((x,\delta)\) pair that changes \(U[x]\) is charged to one edge scan. Since
labels are only ever added, \(U[x]\) changes at most \(k\) times, giving a total of \(O(nk)\)
label-additions and \(O(mk)\) edge scans over the stream — amortised \(O(mk+nk)\). In practice
the affected region is much smaller.

**Note the change from the original.** The original called `mark_dirty_closure(u)` and never
maintained the closure. The original also used a *reverse-topological DP*, which requires a
valid topological order. The incremental update does not require the order — which is good,
because the order goes stale (C-2).

### 3.3 `GROW_FRONTIER(s, Ψ)` — the corrected core

```text
PROCEDURE GrowFrontier(s, Ψ):
    // RESUME from the stored frontier.  This is what preserves the amortised
    // bound: a vertex enters F at most once per epoch.
    IF frontier[s,Ψ] EXISTS:
        F = frontier[s,Ψ]
        work = []
    ELSE:
        F = ∅
        work = []

    // Seed: the source's own Ψ-out-edges.
    FOR EACH (w, ℓ') IN adj[s]:
        IF ℓ' ∈ Ψ AND w ∉ F:
            F[w] = 1; work.push(w)

    // Saturation closure: every Ψ-out-edge of every vertex in F stays in F.
    WHILE work ≠ []:
        v = work.pop()
        FOR EACH (w, ℓ') IN adj[v]:
            IF ℓ' ∈ Ψ AND w ∉ F:
                F[w] = 1; work.push(w)

    // Guard against pathological frontiers (failure case F5).
    IF |F| > kappa_cap:
        DELETE frontier[s,Ψ]
        evicted[s,Ψ] = TRUE         // do not immediately retry
        RETURN ABANDONED             // sound: no certificate => traversal

    frontier[s,Ψ] = F
    ver[s,Ψ] = G.version            // V2'-c: now current
    evicted[s,Ψ] = FALSE
    RETURN F
```

**Three changes from the original:**

1. **It resumes from the stored frontier** instead of starting from `∅`. Without this, every
   version bump would trigger a full rebuild and the amortised bound would collapse to
   \(O(\text{queries}\cdot m)\).
2. **It sets `ver[s,Ψ] = G.version`** on success. Without this, no frontier is ever known to be
   current (F-01).
3. **It operates on a per-source key**, not a class key (F-02).

**Note on `s ∉ F`.** The convention that the source is not in its own frontier is retained; the
\(s=t\) guard in `Certify` covers the degenerate case.

**Note on resumption correctness.** The resumed set is the fixpoint of
\(X\mapsto F_0\cup\mathrm{out}_\Psi(X)\) over \(X\supseteq F_0\). Since \(F_0\) was saturated
and a superset of the old true frontier, and the true frontier only grows, the fixpoint is
\(F_0\cup F_\Psi^{\text{new}}(s)\), which contains \(F_\Psi^{\text{new}}(s)\). Proven in
`04_FORMAL_SOUNDNESS_PROOF.md`, Lemma 2.

### 3.4 `CERTIFY(s, t, Ψ)` — the corrected query

```text
FUNCTION Certify(s, t, Ψ):
    // ---- Degenerate case (Theorem A.2, Convention D0) ---------------------
    IF s = t:
        RETURN TRUE

    // ---- Fast weak path: node-local closure -------------------------------
    // U[s] is maintained as a SUPERSET of the truth by V1, so this is sound.
    IF (policy_of[Ψ] AND U[s]) = 0:
        RETURN FALSE                     // V4-a

    // ---- Joint path: frontier exclusion ------------------------------------
    IF NOT frontier[s,Ψ] EXISTS:
        IF evicted[s,Ψ]:
            RETURN UNKNOWN               // recently abandoned; do not thrash
        GrowFrontier(s, Ψ)

    IF NOT frontier[s,Ψ] EXISTS:         // abandoned by the cap
        RETURN UNKNOWN

    // ---- CURRENCY GATE  (the fix for F-01 / CE-1) --------------------------
    IF ver[s,Ψ] ≠ G.version:
        GrowFrontier(s, Ψ)
        IF NOT frontier[s,Ψ] EXISTS:
            RETURN UNKNOWN

    F = frontier[s,Ψ]

    IF t ∈ F:
        // t is Ψ-reachable: cannot certify absence.
        IF witness[s,t] EXISTS WITH (mask AND NOT policy_of[Ψ]) = 0:
            RETURN TRUE
        RETURN UNKNOWN

    // t ∉ F and F is Ψ-saturated at s and current  =>  certified absence.
    RETURN FALSE                         // V4-b
```

**The currency gate is the whole point of the correction.** Without it, a frontier computed for
an older graph is consulted against a newer one, and because frontiers only grow, the stale
frontier excludes *more* targets — producing false absence certificates (CE-1).

**The `GrowFrontier` call placement matters.** The frontier is grown **before** the membership
test, never after. And the growth is triggered by *staleness*, not by emptiness.

### 3.5 `QUERY_BATCH(Q)` — the corrected batch path

```text
PROCEDURE QueryBatch(Q):                 // Q = list of (s, t, Ψ)
    results = []
    group Q by (s, Ψ)                   // exploit frontier reuse

    FOR EACH (s, Ψ) IN group:
        // Ensure a current frontier exists for this (s, Ψ).
        IF NOT frontier[s,Ψ] EXISTS AND NOT evicted[s,Ψ]:
            GrowFrontier(s, Ψ)

        IF NOT frontier[s,Ψ] EXISTS:
            FOR EACH (s, t, Ψ) IN group: results += UNKNOWN
            CONTINUE

        IF ver[s,Ψ] ≠ G.version:
            GrowFrontier(s, Ψ)
            IF NOT frontier[s,Ψ] EXISTS:
                FOR EACH (s, t, Ψ) IN group: results += UNKNOWN
                CONTINUE

        F = frontier[s,Ψ]

        FOR EACH (s, t, Ψ) IN group:
            IF t = s:                                     // FIX for CE-5
                results += TRUE; CONTINUE
            IF (policy_of[Ψ] AND U[s]) = 0:
                results += FALSE; CONTINUE
            IF t ∉ F:
                results += FALSE; CONTINUE
            IF witness[s,t] EXISTS WITH (mask AND NOT policy_of[Ψ]) = 0:
                results += TRUE; CONTINUE
            results += UNKNOWN

    RETURN results
```

**Fixes applied:** `t = t_s` → `t = s` (CE-5); the currency gate is added; the per-source
frontier replaces the class frontier.

### 3.6 `ADVANCE_POLICY(Ψ_new)` — the corrected policy revision

```text
PROCEDURE AdvancePolicy(Ψ_new):
    epoch += 1

    // A policy revision changes the MEANING of Ψ, so every frontier whose
    // policy membership changed becomes stale.  Under append-only insertion
    // the frontier CONTENT is still a valid over-approximation of the OLD
    // Ψ's reachable set — but it says nothing about the new Ψ, so it must go.
    FOR EACH policy Ψ WHOSE label membership changed:
        FOR EACH source s:
            DELETE frontier[s,Ψ]          // drop the stale certificate
            ver[s,Ψ] = 0
            evicted[s,Ψ] = FALSE

    // The closure U is policy-INDEPENDENT, so it does NOT need rebuilding.
    // (The original rebuilt it — unnecessary work.)   [fixes C-3]
    //
    // Witness masks are policy-relative; the check in Certify is redone
    // against the current policy, so witnesses survive safely.  [fixes gap 1
    // in 04_FORMAL_SOUNDNESS_PROOF.md §8]

    // Topological order may be invalid if the episode inserted out-of-order
    // edges; refresh it only if it is needed (it is needed for the initial
    // build and for cycle checks).
    IF topological_order_invalid:
        topo = TopologicalSort(G)
        topological_order_invalid = FALSE
```

**Fixes applied:** the deletion targets the *changed* policies rather than `Ψ_new` (CE-6, C-4);
the closure is not needlessly rebuilt (C-3).

### 3.7 `WITNESS_STORE`

```text
PROCEDURE RecordWitness(s, t, path):
    IF |witness[s,t]| < witness_limit:
        label_mask = OR over edges of path of (1 << ℓ)
        witness[s,t].append((path, label_mask))

FUNCTION WitnessSatisfies(s, t, Ψ):
    FOR EACH (path, mask) IN witness[s,t]:
        IF (mask AND NOT policy_of[Ψ]) = 0:      // λ(P) ⊆ Ψ
            RETURN TRUE
    RETURN FALSE
```

**Soundness.** A stored witness is a genuine path in the graph; \(\lambda(P)\sqsubseteq\Psi\)
means it is a \(\Psi\)-admissible witness. Under append-only insertion the path remains valid
forever, so witnesses need no invalidation. The policy check is redone against the **current**
policy on every use, so a policy revision cannot make a stale witness look admissible. ✔

---

## 4. The invariants, restated for the corrected algorithm

| Id | Invariant | Maintained by | Checked by |
|---|---|---|---|
| **V1** | \(U[v]\supseteq U_{\text{true}}(v)\) at all times | `IncrementalClosureUpdate` | periodic recomputation from scratch |
| **V2′-a** | \(F_\Psi(s)\subseteq F_{s,\Psi}\) | `GrowFrontier` fixpoint | set comparison against a fresh BFS |
| **V2′-b** | \(\mathrm{out}_\Psi(F_{s,\Psi})\subseteq F_{s,\Psi}\) | `GrowFrontier` fixpoint | saturation assertion |
| **V2′-c** | \(\mathrm{ver}[s,\Psi]=\mathrm{ver}(G)\) before use | currency gate in `Certify` | version assertion |
| **V3** | every witness is a genuine path of \(G\) | append-only | path-existence check |
| **V4** | a FALSE answer has a certificate | `Certify` structure | oracle differential test |
| **V5** | eviction leaves no residue | `DELETE` + `evicted` set | cache-emptiness check |

**The workspace's original invariants I1–I5 map onto these as follows.** I1 becomes V4; I2 becomes
V2′-a ∧ V2′-b; I3 (monotone growth) becomes V1 for the closure and the resumption property for
frontiers; **I4 (class validity) is DELETED** — class merging is removed, so the question does
not arise; I5 (the degenerate-case guard) is retained.

---

## 5. Failure cases (revised)

| # | Failure case | Behaviour | Soundness impact | Change |
|---|---|---|---|---|
| F1 | \(\Psi=\Sigma\) | frontier = full reachable set; little certified | none | — |
| F2 | \(k=1\) | frontier = plain reachability | none | — |
| F3 | Every label reaches every target | CAR = 0 | none | — |
| F4 | Frontier = \(V\) | CAR = 0 for that source | none | — |
| F5 | Frontier exceeds `kappa_cap` | **abandon**; fall back to traversal | none | — |
| F6 | Policy revision | delete affected frontiers; lazy rebuild | none | **fixed C-4** |
| F7 | Cyclic provenance | **reject the insertion at `InsertEdge`** | none | **fixed CE-9** |
| F8 | \(\Sigma\) grows mid-episode | \(k\) increases; bitmask limit | none | — |
| F9 | Many sources | **per-source** frontiers with LRU eviction | none | **restructured** |
| **F10** | **A frontier is stale** | **the currency gate forces growth before use** | **prevents CE-1** | **NEW** |
| **F11** | **The closure is stale** | **impossible: V1 maintains it eagerly** | **prevents CE-3** | **NEW** |
| **F12** | **A source is evicted** | fall back to traversal | none | **NEW** |

---

## 6. The security integration

```text
PROCEDURE MonitorStep(episode):
    FOR EACH event e IN episode.events:
        InsertEdge(...)                      // causal edges of e
        IF e is a sink invocation:
            Ψ = current_policy.taint_labels
            sources = episode.untrusted_sources_reaching(e)
            all_absent = TRUE
            FOR EACH s IN sources:
                IF Certify(s, e, Ψ) ≠ FALSE:
                    all_absent = FALSE; BREAK
            IF all_absent:
                SKIP the expensive sink-time causal analysis
            ELSE:
                RUN the expensive analysis
```

**Soundness of the skip.** By Theorem S (S1), `Certify(s,e,Ψ)=FALSE` implies \(Q(s,e,\Psi)=\text{false}\).
By Corollary S4, if this holds for every untrusted source, no policy-relevant flow reaches \(e\).
**Subject to A-TCB** (the source set is complete) and **A-SEM** (semantic dominance) — see
`04_FORMAL_SOUNDNESS_PROOF.md` §6.

---

## 7. Space

The honest number, now that class merging is removed.

| Component | Size | At \(n=10^5, p=3, c_{\max}=64\) |
|---|---|---|
| `adj` + `rev` (CSR) | \(O(m)\) | \(2\times 5\cdot10^5\times 8\) B ≈ 8 MB |
| `U[v]` | \(n\times k\) bits | 200 KB |
| Frontiers, \(c_{\max}\) per policy | \(c_{\max}\times n\) bits per policy | \(64\times10^5/8\times3\) ≈ **2.4 MB** |
| Witness store | tunable | the main knob |
| **Total (excl. witnesses)** | | **≈ 11 MB** |

**This is dramatically better than the original estimate.** The original space table in
`COMPLEXITY_ANALYSIS.md` §4.1 assumed **one** frontier per policy for **all** sources
(\(O(n)\) bits per policy), which understated the cost of *not* sharing. With per-source
frontiers capped at \(c_{\max}\) and LRU eviction, the space is **bounded and small**.

**And the per-source frontiers are *tighter* than shared ones**, so CAR goes **up**, not down.
This is the key realisation: class merging was solving a space problem that the LRU cap already
solves, and it was doing so at the cost of soundness.

**The residual risk:** LRU eviction means a source that is queried rarely pays a rebuild each
time it returns. This is a *performance* risk, bounded by the amortised argument (each vertex
enters each frontier at most once per epoch). It must be measured.

---

## 8. Complexity — the honest summary

| Operation | Cost | Notes |
|---|---|---|
| `InsertEdge` | \(O(c_{\max}\cdot p + \deg^{-}(u))\) + closure update | **not** \(O(1)\) |
| `IncrementalClosureUpdate` | \(O(\text{affected region})\) | amortised \(O(mk+nk)\) |
| `GrowFrontier` (cold) | \(O(\kappa_\Psi)\) | one traversal of \(G^\Psi\) from \(s\) |
| `GrowFrontier` (resume) | \(O(\text{newly added region})\) | **amortised \(O(n)\) per (source, policy) per epoch** |
| `Certify` (frontier current) | \(O(1)\) | a bitset test |
| `Certify` (frontier stale) | \(O(\text{new region})\) | amortised, not worst case |
| `QueryBatch` | \(O(\#\text{groups}\cdot\kappa + q)\) | as before |
| `AdvancePolicy` | \(O(\#\text{sources with cached frontiers})\) | **not** \(O(m)\) — the closure is not rebuilt |
| **Total over an episode** | \(O(mk + nkp + \#\text{groups}\cdot\kappa + q)\) | |

**The headline correction:** the amortised update bound is now
\[
O\bigl(mk + nk|\Pi| + \textstyle\sum_{\Psi} n\cdot p_{\Psi}\bigr),
\]
not \(O(m + nk|\Pi|)\). The extra \(mk\) comes from the incremental closure maintenance, which
the original design did not perform (and could not, because its closure was never maintained).
**This is the price of soundness, and it must be stated in the paper.**

**The break-even condition** (replacing the false "never costs more" claim):

> A group of \(g\) queries sharing \((s,\Psi)\) costs
> \(\text{APEX} = \kappa + g\cdot O(1)\) versus \(\text{BRUTE} = g\cdot\kappa\).
> APEX wins iff \(g \ge 2\) (approximately); for \(g=1\) it is at most a constant factor worse.

See `06_COMPLEXITY_ANALYSIS.md` for the full derivation.

---

## 9. What was removed, and why

| Removed | Reason |
|---|---|
| **Class merging** (`src_class`, `reps`, `GetClass` seeding) | Unsound as implemented (F-02/CE-2). The space problem it solves is better solved by the LRU cap. |
| **`RebuildClosure` from the insertion path** | Replaced by incremental maintenance (F-03/CE-3). |
| **The `dirty` worklist as a correctness mechanism** | It was write-only (CE-8). Replaced by the version gate. |
| **The topological re-sort on insertion** | Not needed once the closure is incremental; cycle detection is done directly (C-2/CE-9). |
| **"APEX never costs more than brute force"** | False (F-05/CE-7). Replaced by the break-even condition. |
| **The closure rebuild in `AdvancePolicy`** | Unnecessary — the closure is policy-independent (C-3). |

---

## 10. What was kept

* The **node-local closure fast path** — Theorem A.1 is correct and the fast path is genuinely
  cheap.
* The **saturation certificate** — the central idea, and it is sound.
* The **frontier representation** — a closed \(\Psi\)-reachable set as the cached object.
* The **lazy, demand-driven construction** — build the frontier only when first needed.
* The **cap and abandonment** — with the sound fallback.
* **Witness store** — for positive answers.
* **Batch grouping by \((s,\Psi)\)** — the source of the amortisation gain.
* **The security instantiation and Proposition 6.3** — with the TCB assumptions added.

---

## 11. Implementation order

The order matters: each step is verifiable before the next depends on it.

| Step | What | Verification gate |
|---|---|---|
| **1** | `brute_reach` oracle + an **independent second oracle** | They agree on all small cases (M6) |
| **2** | `IncrementalClosureUpdate` | \(U[v]\supseteq U_{\text{true}}(v)\) (periodic full recompute) |
| **3** | `GrowFrontier` with the version gate | saturation + coverage assertions |
| **4** | `Certify` / `QueryBatch` | **the interleaved dynamic fuzz harness** — zero violations |
| **5** | The **break-even instrumentation** | the group-size distribution (M5) |
| **6** | The baselines | fairness checks per `09_BASELINE_COMPARISON.md` |
| **7** | The SMT differential test (z3) | agrees with the oracle (M6) |

**Step 4 is where the bugs will be found, and it must come before any performance work.**
The audit's three CRITICAL/HIGH defects would all have been caught at step 4.

---

## 12. Difference table against the original specification

| Item | Original v1.0 | Corrected v2.0 | Finding |
|---|---|---|---|
| Closure maintenance | lazy, never drained | incremental, eager | F-03 |
| Frontier trigger | `IF F IS EMPTY` | `IF ver ≠ G.version` | F-01 |
| `GrowFrontier` start | `F = Frontier[…]` (resumes) + re-seeds | resumes (kept) + sets `ver` | F-01 |
| Frontier key | \((\Psi,\text{class})\) | \((s,\Psi)\) | F-02 |
| Class merging | present, asserted sound | **removed** | F-02 |
| `GetClass` seeding | described, not implemented | removed | F-04 |
| `InsertEdge` scheduling | reachability query | reverse adjacency | F-07 |
| `Certify` currency gate | absent | present | F-01 |
| `QueryBatch` degeneracy | `t = t_s` | `t = s` | CE-5 |
| `QueryBatch` currency gate | absent | present | F-01 |
| `AdvancePolicy` deletion | `Ψ_new` | changed policies | CE-6 |
| `AdvancePolicy` closure rebuild | yes | no | C-3 |
| Cycle detection | unspecified | at insertion | CE-9 |
| "Never costs more" | claimed | break-even condition | F-05 |
| Amortised update bound | \(O(m+nk|\Pi|)\) | \(O(mk+nk|\Pi|+nkp)\) | F-06 |

---

## 13. The honest summary of the correction

> **The corrected algorithm is the same idea with three defects removed.** The core insight —
> cache a closed \(\Psi\)-reachable set and certify absence by exclusion — is sound and is
> implemented exactly as the original intended. What was wrong was the *management of the
> cache*: it was allowed to go stale, and staleness is the unsafe direction.
>
> **The correction costs:** an extra \(O(mk)\) in the amortised update bound, the removal of
> class sharing, and the LRU eviction's performance risk.
>
> **The correction buys:** a theorem that holds for the whole insertion stream (Theorem S), an
> executable assertion for every premise, and the ability to state the contribution honestly.

---

*Next: `06_COMPLEXITY_ANALYSIS.md` — the full derivation of the bounds above, under explicit
assumptions.*
