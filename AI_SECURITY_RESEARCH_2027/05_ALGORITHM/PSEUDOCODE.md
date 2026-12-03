# Pseudocode — APEX

**Version:** 1.0 · **Date:** 2026-12-03
Notation follows `04_MATHEMATICAL_MODEL/DEFINITIONS.md`.

---

## 0. Preamble

```text
CONSTANTS
  c_max          // maximum number of cached source classes (tunable)
  kappa_cap      // maximum frontier size before abandoning a class
  witness_limit  // maximum witnesses per (s,t) pair (0 = disabled)

DATA STRUCTURES
  adj[v]         // CSR out-adjacency: list of (w, label)
  U[v]           // bitmask: labels on paths from v          (forward DP)
  policy_of[ℓ]   // bitmask: which policies include label ℓ
  Frontier       // map: (policy_id, class_id) -> bitset of vertices
  class_of[s]    // map: source vertex -> class id (or NONE)
  reps[class]    // map: class id -> representative source vertex
  witness[s,t]   // map: (s,t) -> list of (path, label_mask)   [optional]
  epoch[policy]  // map: policy_id -> current epoch counter

GLOBAL
  dirty[class]   // worklist of classes needing frontier growth
```

---

## 1. `INSERT_EDGE(G, u, v, ℓ)` — append-only ingestion

```text
PROCEDURE InsertEdge(u, v, ℓ):
    adj[u].append((v, ℓ))

    // 1. Forward label closure: U[u] must include ℓ and the closure of v.
    //    Because G is a DAG and we may not have a valid topological order
    //    incrementally, we maintain U lazily and recompute on demand
    //    (see REBUILD_CLOSURE); for correctness of the frontier we do NOT
    //    rely on U being fresh.
    mark_dirty_closure(u)

    // 2. For each policy Ψ containing ℓ: the frontier of every class
    //    whose representative can reach u may grow.
    FOR EACH policy Ψ IN policies_containing(ℓ):
        FOR EACH class c IN classes_whose_representative_reaches(u, Ψ):
            dirty[c].push(c)

    // 3. Fast path: if u is itself in the frontier of c, grow now
    //    (deferred otherwise; see GROW_FRONTIER).
    RETURN
```

**Correctness note.** Step 2 conservatively schedules *every* class whose representative
might reach \(u\); a class that in fact cannot reach \(u\) will be skipped when the growth
worklist runs (the reachability check inside `GROW_FRONTIER` fails). This over-scheduling is
**sound** (it only costs time) and **simple**, which matters because a wrong *unsound*
shortcut would break the whole construction.

---

## 2. `REBUILD_CLOSURE(G)` — forward label closure (baseline, also used for the weak fast path)

```text
PROCEDURE RebuildClosure(G):
    // Requires a topological order. For an append-only DAG we maintain a
    // topological order incrementally via the standard "reorder on cycle
    // detection" method: on insertion, if the new edge violates the order,
    // we topologically re-sort once (cost O(n+m)) and mark it.
    IF topological_order_invalid:
        topo = TopologicalSort(G)      // O(n+m)
        topological_order_invalid = false

    FOR v IN reverse_topological_order(topo):
        mask = 0
        FOR (w, ℓ) IN adj[v]:
            mask |= (1 << ℓ) | U[w]
        U[v] = mask
```

*Complexity:* \(O(m+nk)\) time, \(O(nk)\) bits.
*Role:* provides the **node-local weak certificate** (baseline `LC`) and the fast path in
`CERTIFY`.

---

## 3. `GROW_FRONTIER(class c, policy Ψ)` — the core incremental worklist

```text
PROCEDURE GrowFrontier(c, Ψ):
    s = reps[c]
    F = Frontier[(Ψ, c)]           // bitset of vertices; may be empty
    changed = false

    // Ensure s is in the frontier if it has any Ψ-out-edge.
    // (Convention: F contains vertices reachable from s via >= 1 Ψ-edge.
    //  We also keep s OUT of F, and handle the "zero-length" case by
    //  treating s separately: F_sat = F ∪ {s} is used for saturation.)

    work = []                       // worklist of newly added vertices
    FOR (w, ℓ) IN adj[s]:
        IF ℓ ∈ Ψ AND w ∉ F:
            F[w] = 1; work.push(w); changed = true

    // Saturation closure: every Ψ-out-edge of every vertex in F must stay in F.
    WHILE work ≠ []:
        v = work.pop()
        FOR (w, ℓ) IN adj[v]:
            IF ℓ ∈ Ψ AND w ∉ F:
                F[w] = 1; work.push(w); changed = true

    // Guard against pathological frontiers (Failure case F5).
    IF |F| > kappa_cap:
        DELETE Frontier[(Ψ, c)]        // abandon: fall back to traversal
        class_of[reps[c]] = NONE       // unclassify the representative
        dirty[c].clear()
        RETURN changed=false            // sound: absence => traversal

    Frontier[(Ψ, c)] = F
    RETURN changed
```

**Invariant maintained.** After `GrowFrontier` returns, for the class \(c\) and policy \(\Psi\):

* \(F \supseteq F_\Psi(s)\) — every \(\Psi\)-reachable vertex (via ≥1 edge) is in \(F\);
* for all \(v\in F\), \(\mathrm{out}_\Psi(v)\subseteq F\) — **saturation**.

**Soundness.** If \(t\notin F\), then no \(\Psi\)-admissible path \(s\to t\) exists:
suppose such a path exists; its second vertex is in \(F_\Psi(s)\subseteq F\); inductively every
vertex on it is in \(F\), including \(t\) — contradiction. ∎

**Note on the zero-length path.** \(s\notin F\) by convention. Since we only ever certify
\(t\notin F\) for \(t\ne s\) (guarded in `CERTIFY`), and \(Q(s,s,\Psi)=\texttt{true}\), the
convention is safe.

**Note on the cap.** Abandoning a frontier is **sound**: the caller falls back to the exact
traversal. The cap therefore bounds the *worst-case* cost of the method at \(O(\kappa)\) per
query — i.e. **APEX never costs more than brute force on any single query**.

---

## 4. `GET_CLASS(s, Ψ)` — source-class resolution with sound merging

```text
FUNCTION GetClass(s, Ψ):
    c = class_of[s]
    IF c ≠ NONE AND Frontier contains (Ψ, c):
        RETURN c
    IF c ≠ NONE AND NOT Frontier contains (Ψ, c):
        // the class exists but has no frontier for this policy yet
        dirty[c].push(c)
        RETURN c
    // s has no class: create one, seeded from an existing class whose
    // frontier already contains s's behaviour, or create a fresh class.
    IF FrontierCacheFull():                 // |classes| >= c_max
        EvictLeastRecentlyUsedClass()       // sound: evicted => traversal

    c = NewClass(representative = s)
    class_of[s] = c
    dirty[c].push(c)
    RETURN c
```

**Soundness of class merging (Invariant I4).** Merging sources into one class makes the shared
frontier potentially **larger** than any individual member's true frontier. A larger frontier
excludes fewer targets from the certified-absent set, so we may **fail to certify** where we
should certify — a **precision loss, never a wrong certification**. The direction of the
approximation is deliberate.

**Soundness of eviction.** An evicted class has no frontier ⇒ `CERTIFY` returns UNKNOWN ⇒ exact
traversal. Sound.

---

## 5. `CERTIFY(s, t, Ψ)` — the certified-absence query

```text
FUNCTION Certify(s, t, Ψ):
    // ---- Degenerate case (Theorem A.2): s == t is always TRUE ----
    IF s = t:
        RETURN TRUE

    // ---- Fast weak path: node-local closure (sound, cheap) ----
    IF (policy_of[Ψ] AND U[s]) = 0:
        RETURN FALSE                       // Theorem A.1

    // ---- Joint path: frontier exclusion ----
    c = GetClass(s, Ψ)
    F = Frontier[(Ψ, c)]
    IF F IS EMPTY:
        GrowFrontier(c, Ψ)                 // lazy, demand-driven
        F = Frontier[(Ψ, c)]
    IF F IS EMPTY (abandoned):
        RETURN UNKNOWN                     // fallback: exact traversal

    IF t ∈ F:
        // t is Ψ-reachable from the class representative.
        // We cannot certify absence; try the witness store for a positive answer.
        IF witness[s,t] EXISTS with λ(P) ⊆ Ψ:
            RETURN TRUE
        RETURN UNKNOWN                     // exact traversal will decide

    // t ∉ F and F is saturated ⇒ certified absence.
    RETURN FALSE
```

**Theorem (soundness of `CERTIFY`).** `Certify` returns FALSE only if \(Q(s,t,\Psi)=\texttt{false}\).

*Proof.* Two cases.
(i) The fast path fires: \(\Psi\cap U(s)=\varnothing\), so by Theorem A.1 no \(\Psi\)-admissible
path from \(s\) exists — in particular none to \(t\). ✔
(ii) The joint path fires: \(F\) is \(\Psi\)-saturated at the class representative and
\(t\notin F\). Any \(\Psi\)-admissible path from \(s\) to \(t\) would (by the saturation
induction) place \(t\) in \(F\). Contradiction. ✔
Note that in case (ii) the frontier is that of the *representative* \(s_c\), and merging makes
\(F\) an over-approximation of the true frontier of \(s\) — so the argument still applies
(a \(\Psi\)-admissible path from \(s\) would place \(t\) in the representative's frontier too,
since merging only enlarges frontiers). ✔

The `s = t` guard prevents the degenerate unsoundness of Theorem A.2. ✔

---

## 6. `QUERY_BATCH(queries)` — batched evaluation with amortisation

```text
PROCEDURE QueryBatch(Q):        // Q = list of (s, t, Ψ)
    results = []
    group Q by (s, Ψ)                       // exploit frontier reuse
    FOR EACH (s, Ψ) group:
        c = GetClass(s, Ψ)
        F = Frontier[(Ψ, c)]
        IF F IS EMPTY: GrowFrontier(c, Ψ); F = Frontier[(Ψ, c)]
        IF F IS EMPTY: results += UNKNOWN for all in group; CONTINUE
        FOR EACH (s, t, Ψ) in group:
            IF t = t_s: results += TRUE; CONTINUE
            IF (policy_of[Ψ] AND U[s]) = 0: results += FALSE; CONTINUE
            IF t ∉ F: results += FALSE; CONTINUE
            results += UNKNOWN
    RETURN results
```

**Why batching matters.** The frontier build is \(O(\kappa)\) per \((s,\Psi)\) pair; the per-target
test is \(O(1)\). Grouping by \((s,\Psi)\) turns a workload of \(q\) queries into at most
\(q\) frontier builds and \(q\) constant-time tests. **This is where the amortisation gain
comes from** and it must be reflected in the experimental protocol: the runtime monitor
evaluates a *batch* of sinks per episode, not one at a time.

---

## 7. `ADVANCE_POLICY(Ψ_new)` — policy revision / revocation

```text
PROCEDURE AdvancePolicy(Ψ_new):
    epoch += 1
    FOR EACH class c:
        DELETE Frontier[(Ψ_new, c)]
        dirty[c].clear()
    // All certificates for the old policy are invalidated.
    // (Sound: a certificate is a proof about a specific graph+policy.)
    REBUILD_CLOSURE(G)          // labels may be reinterpreted
```

**Cost:** \(O(m + nk)\) per revision. Honest and simple; we do **not** attempt fine-grained
incremental invalidation (that is the rejected Candidate E's concern, and the policy-evolution
literature — ActGov, VEPA, Progent — is crowded).

---

## 8. `WITNESS_STORE` — optional positive-answer accelerator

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
means it is a \(\Psi\)-admissible witness. ✔ **Note:** the witness path must be recorded *at the
time of traversal* — if the graph later gains edges the old path remains valid (append-only). ✔

---

## 9. `MONITOR_INTEGRATION` — the runtime loop

```text
PROCEDURE MonitorStep(episode):
    FOR EACH event e IN episode.events:
        InsertEdge(...)                        // causal edges of e
        IF e is a sink invocation:
            Ψ = current_policy.taint_labels
            sources = episode.untrusted_sources_reaching(e)
            // Certify each (source, e, Ψ) jointly
            IF ALL Certify(s, e, Ψ) = FALSE FOR ALL s IN sources:
                SKIP the expensive sink-time causal analysis
                // (sound: no policy-relevant flow reaches this sink)
            ELSE:
                RUN the expensive analysis (exact traversal or LLM-judged check)
```

**Soundness of the skip.** If every untrusted source is certified absent for \((s,e,\Psi)\),
then no \(\Psi\)-admissible path from any untrusted source reaches \(e\). Hence no
policy-relevant influence reaches the sink, and skipping is sound. ✔
This is Proposition 6.3 in `DEFINITIONS.md`.

---

## 10. Complexity summary of the pseudocode

| Routine | Time | Space |
|---|---|---|
| `InsertEdge` | \(O(\deg(u)\cdot p)\) | \(O(1)\) |
| `RebuildClosure` | \(O(m+nk)\) | \(O(nk)\) bits |
| `GrowFrontier` | \(O(\kappa)\) amortised over the whole stream (each vertex enters each frontier at most once per epoch) | \(O(n)\) bits per (policy, class) |
| `GetClass` | \(O(1)\) amortised (+ eviction \(O(1)\) LRU) | \(O(n)\) |
| `Certify` | **\(O(1)\)** once the frontier exists | \(O(1)\) |
| `QueryBatch` | \(O(\#\text{groups}\cdot\kappa + q)\) | \(O(q)\) |
| `AdvancePolicy` | \(O(m+nk)\) | — |
| `MonitorStep` | \(O(|sources|)\) per sink after caching | — |

**Total over an episode (single policy, no revision):**

\[
\boxed{\;O\bigl(m + nk + \#\text{sources}\cdot\kappa + q\bigr)\;}
\]

versus the brute-force baseline's \(O(q\cdot\kappa)\). **The saving factor is
\(q/(q/\text{group-size})\)** — i.e. it grows with the number of sinks sharing a source and
policy, which is exactly the agent-runtime regime.

---

## 11. Invariant checker (for the prototype)

```text
PROCEDURE CheckInvariants(G, Ψ):
    ASSERT for each (Ψ, c): F = Frontier[(Ψ, c)]
        // saturation
        FOR EACH v IN F:
            FOR EACH (w, ℓ) IN adj[v]:
                ASSERT (ℓ ∉ Ψ) OR (w ∈ F)
        // coverage: F ⊇ F_Ψ(rep)
        reached = BFS from rep in G^Ψ (>= 1 edge)
        ASSERT reached ⊆ F
        // soundness, empirically:
        FOR EACH (s, t, Ψ) sampled:
            IF Certify(s, t, Ψ) = FALSE:
                ASSERT brute_reach(s, t, Ψ) = false     // MUST NEVER FAIL
```

The last assertion is the **fuzzing harness** used in the prototype: it samples random triples
and compares against the exact brute-force oracle. **Zero violations is the pass criterion.**
