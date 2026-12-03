# 03 — Counterexamples

**Date:** 2026-12-03 · **Companion to** `02_MATHEMATICAL_VERIFICATION.md`

Every counterexample below is written so that it can be turned directly into a unit test. The
"oracle" in each case is the brute-force ground truth \(Q(s,t,\Psi)\), computed by path
enumeration — **not** by the index under test.

**Status legend:** ✔ CONFIRMED (traced through the specified pseudocode by hand) ·
◐ REQUIRES EXECUTION (the trace is complete but has not been machine-run, because the
development host is not authorised for execution).

---

## 0. Summary

| ID | Title | Severity | Needs | Status |
|---|---|---|---|---|
| **CE-1** | Stale frontier: an insertion between two queries produces a false absence certificate | **CRITICAL** | class merging? **no** | ✔ |
| **CE-2** | Class merging: the representative's frontier under-approximates a member's | **CRITICAL** | class merging **yes** | ✔ |
| **CE-3** | Stale closure: the fast path certifies absence using a pre-insertion \(U[s]\) | **HIGH** | **no** | ✔ |
| **CE-4** | Empty-frontier guard misses the unsound case | MEDIUM | — | ✔ |
| **CE-5** | The degeneracy \(s=t\) is guarded in `Certify` but not in `QueryBatch` | MEDIUM | — | ✔ |
| **CE-6** | `AdvancePolicy` deletes the wrong policy's frontiers | LOW | — | ✔ |
| **CE-7** | The "never costs more than brute force" claim has a 2-query counterexample | HIGH | — | ✔ |
| **CE-8** | The `dirty` worklist is write-only — a specification-level defect | **HIGH** | — | ✔ |
| **CE-9** | A cycle inserted mid-episode silently invalidates the DAG premise | MEDIUM | — | ✔ |

---

## CE-1 — Stale frontier (CRITICAL)

### The claim violated

* `05_ALGORITHM/PSEUDOCODE.md` §5: `Certify` returns FALSE only if "F is \(\Psi\)-saturated at
  the class representative and \(t\notin F\)".
* `05_ALGORITHM/PROPOSED_ALGORITHM.md` §4 **I1** (soundness of certificates) and **C7**
  ("the incremental update preserves I1–I3").

### The violating code

```
// PSEUDOCODE.md §5 Certify
c = GetClass(s, Ψ)
F = Frontier[(Ψ, c)]
IF F IS EMPTY:               <-- growth triggered ONLY by emptiness
    GrowFrontier(c, Ψ)
    F = Frontier[(Ψ, c)]
IF F IS EMPTY (abandoned): RETURN UNKNOWN
IF t ∈ F: ... RETURN UNKNOWN
RETURN FALSE                  <-- certifies absence against a possibly-STALE F
```

```
// PSEUDOCODE.md §1 InsertEdge
dirty[c].push(c)              <-- written
```
`dirty` is **never read** on the query path. It is read only in `AdvancePolicy`, where it is
*cleared*. So the invalidation signal is produced and discarded.

### The minimal instance

```
Ψ = {a}

vertices: r, z, t
edges (in insertion order):
    e1 = (r, z, a)
    e2 = (r, t, a)      <-- inserted BETWEEN the two queries
```

### The trace

| Step | Action | State | Index answer | Truth | Correct? |
|---|---|---|---|---|---|
| 1 | insert \(r\xrightarrow{a}z\) | \(G_1\) | — | — | — |
| 2 | `Certify(r, t, Ψ)` | \(F_\Psi(r)=\{z\}\) | \(t\notin F\) → **FALSE** | \(Q=\text{false}\) | ✔ |
| 3 | insert \(r\xrightarrow{a}t\) | \(G_2\) | — | — | — |
| 4 | `Certify(r, t, Ψ)` | \(F\) is **non-empty and stale** \(\{z\}\); `IF F IS EMPTY` is false → **no growth** | \(t\notin F\) → **FALSE** | \(Q=\texttt{true}\) | ✘ **UNSOUND** |

### Why it is a genuine false negative

\(Q(r,t,\{a\})=\texttt{true}\): the path \(r\xrightarrow{a}t\) exists and
\(\lambda=\{a\}\sqsubseteq\{a\}\). The index certified that no policy-relevant flow reaches \(t\).
In the security instantiation, the monitor would **skip** the sink-time analysis.

### Minimality

* **1 edge is insufficient**: a single insertion cannot make a previously-absent target
  reachable *and* leave a non-empty stale frontier — the frontier would have to be non-empty
  before the insertion, which requires ≥1 prior edge.
* **2 edges suffice**, and the graph has 3 vertices. The construction is minimal in vertices
  subject to the frontier being non-empty.
* **No second source, no second policy, no class merging, no eviction** are required.

### Machine-checkable form

```python
# CE-1: stale frontier yields a false absence certificate
def test_ce1_stale_frontier():
    g = Graph(labels=["a"])
    g.add_edge("r", "z", "a")
    idx = ApexIndex(g)
    policy = frozenset({"a"})

    assert idx.certify("r", "t", policy) == FALSE     # correct: t unreachable
    assert not brute_reach(g, "r", "t", policy)        # confirm the truth

    g.add_edge("r", "t", "a")                          # insertion between queries
    assert brute_reach(g, "r", "t", policy)            # NOW reachable

    answer = idx.certify("r", "t", policy)
    assert answer != FALSE, "CE-1: certified absence of an existing flow"
```

### The fix

`Certify` must grow whenever the frontier is **stale**, not merely when it is empty. See
`05_CORRECTED_APEX_ALGORITHM.md` §3.

---

## CE-2 — Class merging (CRITICAL)

### The claim violated

`05_ALGORITHM/PROPOSED_ALGORITHM.md` §4 **I4**:

> *"if two sources are wrongly merged into a class, the frontier for that class is **larger**
> than the true frontier of some member → we might **fail to certify** … but we can never
> **wrongly certify** — because a larger frontier only ever excludes fewer targets from the
> 'certified absent' set. **Soundness is preserved.**"*

### Why the claim is false

`GrowFrontier(c, Ψ)` expands from `reps[c]`:

```
s = reps[c]                 <-- the REPRESENTATIVE
F = Frontier[(Ψ, c)]
FOR (w, ℓ) IN adj[s]:      <-- only the representative's out-edges
```

So the shared frontier is \(F_\Psi(s_c)\) **exactly** — the representative's frontier, not the
union over members. It is therefore **not** necessarily an over-approximation of a member's
frontier; it can be an **under-approximation**. The "one-sided" argument inverts.

### The minimal instance

```
Ψ = {a}

        a                    b                    a
   s --------> t        r --------> z         r --------> z2
```

Edges: \((s,t,a)\), \((r,z,b)\), \((r,z_2,a)\).
Class \(c\): representative \(r\); member \(s\).

### The trace

| Step | Action | State | Index answer | Truth | Correct? |
|---|---|---|---|---|---|
| 1 | `GrowFrontier(c, Ψ)` | expand from \(r\): the \(a\)-edge gives \(z_2\). The \(b\)-edge to \(z\) excluded (\(b\notin\Psi\)). Saturation: \(\mathrm{out}_\Psi(z_2)=\varnothing\). | \(F=\{z_2\}\) — **non-empty** | — | — |
| 2 | `Certify(s, t, Ψ)` — fast path | \(U(s)=\{a\}\); \(\Psi\cap U(s)=\{a\}\neq\varnothing\) | does not fire | — | — |
| 3 | `Certify(s, t, Ψ)` — joint path | \(F\neq\varnothing\) → **no growth, no "abandoned" branch**; \(t\notin F\) | **FALSE** | \(Q=\texttt{true}\) | ✘ **UNSOUND** |

### The two readings of the seeding rule

`GetClass` says *"seeded from an existing class whose frontier already contains s's behaviour"*.

* **Reading (A):** \(s\in F_\Psi(r_c)\). This is the *reverse* direction (\(r_c\leadsto s\)) and
  constrains nothing about what \(s\) reaches. **CE-2 applies** (add \(r\xrightarrow{a}s\) to
  satisfy the seed condition).
* **Reading (B):** \(F_\Psi(s)=F_\Psi(r_c)\) exactly. Sound — but establishing it costs
  \(O(\kappa)\) per source, **destroying the amortisation argument** that is the contribution.

**Under (A) the index is unsound; under (B) it is vacuous.**

### Machine-checkable form

```python
# CE-2: class merging certifies absence of an existing flow
def test_ce2_class_merge():
    g = Graph(labels=["a", "b"])
    g.add_edge("s", "t", "a")      # s reaches t by a Psi-edge
    g.add_edge("r", "z", "b")      # r has a NON-Psi edge
    g.add_edge("r", "z2", "a")     # r has a Psi edge  -> non-empty frontier
    idx = ApexIndex(g)
    policy = frozenset({"a"})

    # force s into r's class (the merge the algorithm performs)
    idx.force_merge(s="s", into="r")

    assert brute_reach(g, "s", "t", policy)   # the flow EXISTS

    answer = idx.certify("s", "t", policy)
    assert answer != FALSE, "CE-2: certified absence of an existing flow"
```

### The fix

Remove class merging from the initial algorithm, **or** compute the shared frontier as the
**union** over the class's members (which makes I4 valid). See
`05_CORRECTED_APEX_ALGORITHM.md` §4 and `02_MATHEMATICAL_VERIFICATION.md` §4.

---

## CE-3 — Stale closure (HIGH)

### The claim violated

`05_ALGORITHM/PSEUDOCODE.md` §5 fast path:

```
IF (policy_of[Ψ] AND U[s]) = 0: RETURN FALSE   // Theorem A.1
```

Theorem A.1 requires \(U(s)\) to be the **true** label closure.

### The violating code

```
// PSEUDOCODE.md §1 InsertEdge
mark_dirty_closure(u)          <-- written, never consumed
```
`RebuildClosure` is called **only** from `AdvancePolicy` (§7, line 263). Nowhere on the
insertion path.

### The minimal instance

```
Ψ = {a}
s --b--> x
```
then insert `s --a--> t`.

### The trace

| Step | Action | State | Index answer | Truth | Correct? |
|---|---|---|---|---|---|
| 1 | insert \((s,x,b)\) | \(U[s]=\{b\}\) | — | — | — |
| 2 | `Certify(s, t, Ψ)` | \(\Psi\cap U[s]=\{a\}\cap\{b\}=\varnothing\) → **FALSE** | \(Q=\text{false}\) | ✔ |
| 3 | insert \((s,t,a)\) | \(U[s]\) **still** \(\{b\}\) (stale) | — | — | — |
| 4 | `Certify(s, t, Ψ)` | \(\Psi\cap U[s]=\varnothing\) → **FALSE** | \(Q=\texttt{true}\) | ✘ **UNSOUND** |

### Direction analysis

Under append-only insertion, \(U_{\text{true}}(s)\supseteq U_{\text{stale}}(s)\). A stale
closure is an **under-approximation** — the unsafe direction for an absence certificate. (The
same holds for reachability, but there a false "not reachable" is caught by the fallback
traversal; for a *certified absence* there is no fallback.)

### Machine-checkable form

```python
# CE-3: stale closure fast path yields a false absence certificate
def test_ce3_stale_closure():
    g = Graph(labels=["a", "b"])
    g.add_edge("s", "x", "b")
    idx = ApexIndex(g)
    policy = frozenset({"a"})

    assert idx.certify("s", "t", policy) == FALSE     # correct
    assert not brute_reach(g, "s", "t", policy)

    g.add_edge("s", "t", "a")                          # a ∈ Psi
    assert brute_reach(g, "s", "t", policy)            # NOW reachable

    answer = idx.certify("s", "t", policy)
    assert answer != FALSE, "CE-3: fast path certified absence of an existing flow"
```

### The fix

Either maintain \(U\) incrementally (V1-a), or version-gate the fast path and **skip** it when
stale (V1-b — it must be skipped, not recomputed, because recomputation is what makes the
closure sound, not the gate).

---

## CE-4 — The empty-frontier guard does not cover the unsound case

### Observation

`Certify` has:

```
IF F IS EMPTY: GrowFrontier(c, Ψ); F = Frontier[(Ψ, c)]
IF F IS EMPTY (abandoned): RETURN UNKNOWN
```

The **"abandoned"** branch (frontier exceeded `kappa_cap`) is correctly handled: the frontier
was deleted, so `F` is empty, so UNKNOWN is returned.

**But** the guard `IF F IS EMPTY` is what triggers growth. A frontier that is non-empty but
stale bypasses it (CE-1). A frontier that is non-empty because it was **never grown** (e.g. a
class seeded from another class whose frontier exists, but this source's own frontier was never
computed) is exactly CE-2.

**Conclusion:** the empty-frontier guard is a **proxy** for "the frontier is valid", and the
proxy is wrong in both directions. It must be replaced by an **explicit validity condition**
(`F.version == G.version` and, for merged classes, a containment check).

---

## CE-5 — The degeneracy is guarded in `Certify` but not in `QueryBatch` (MEDIUM)

### The claim violated

Theorem A.2 / Corollary A.2 / invariant I5: \(s=t\) must never be certified absent.

### The violating code

```
// PSEUDOCODE.md §5 Certify
IF s = t: RETURN TRUE                 // correct

// PSEUDOCODE.md §6 QueryBatch
IF t = t_s: results += TRUE; CONTINUE   // t_s is UNDEFINED; should be t = s
```

`QueryBatch` is the path the **entire amortisation argument** rests on (grouping by \((s,\Psi)\)),
so this is the more consequential of the two.

### Machine-checkable form

```python
def test_ce5_querybatch_degeneracy():
    g = Graph(labels=["a"])
    g.add_edge("s", "x", "a")
    idx = ApexIndex(g)
    results = idx.query_batch([("s", "s", frozenset({"a"}))])
    assert results == [TRUE], "CE-5: QueryBatch mishandled s == t"
```

### The fix

`IF t = s: results += TRUE; CONTINUE`.

---

## CE-6 — `AdvancePolicy` deletes the wrong policy's frontiers (LOW)

### The code

```
// PSEUDOCODE.md §7 AdvancePolicy(Ψ_new)
epoch += 1
FOR EACH class c:
    DELETE Frontier[(Ψ_new, c)]      <-- deletes the NEW policy's frontiers
    dirty[c].clear()
```

### The problem

A policy revision *changes the membership of \(\Psi\)*. The frontiers that become **stale** are
those of the **old** policy. The frontiers of the new policy typically do not exist yet (they are
built lazily), so the deletion is a **no-op**, and the new policy's frontiers are correctly built
on demand.

**So the behaviour is correct — but by accident**, because laziness covers the gap. The code
does not express the intent, and a future change that makes frontiers eager would silently
introduce an unsoundness: a stale frontier of the old policy would remain in the cache and could
be used if the new policy reuses the same policy id.

### The fix

Delete the frontiers of **every policy whose label membership changed**, and record the policy
epoch on each frontier so that a frontier built under an older policy definition cannot be used.

### Severity

LOW now (correct by accident), but it is a latent defect with a one-line trigger.

---

## CE-7 — The "never costs more than brute force" claim is false (HIGH)

### The claim violated

* `05_ALGORITHM/PSEUDOCODE.md` §3: *"**APEX never costs more than brute force on any single
  query.**"*
* `05_ALGORITHM/ALGORITHM_COMPARISON.md`: listed as a **proved Theorem**.
* `06_EXPERIMENTS/SUCCESS_CRITERIA.md` **P8**: a pre-registered success criterion.

### The counterexample

A group of **one** query \((s,t,\Psi)\):

| Method | Cost |
|---|---|
| `BRUTE` | one traversal, \(O(\kappa)\) |
| APEX | build the frontier \(O(\kappa)\), **then** answer \(O(1)\) |

Total: \(O(\kappa)+O(1)\) versus \(O(\kappa)\). APEX is **marginally more expensive** — it pays
the build for nothing.

With a group of \(g\) queries sharing \((s,\Psi)\):

| Method | Cost |
|---|---|
| `BRUTE` | \(g\cdot\kappa\) |
| APEX | \(\kappa + g\cdot O(1)\) |

APEX wins iff \(\kappa + g < g\kappa\), i.e. roughly \(g>1\).

**The correct statement is the break-even condition, not a per-query guarantee.** The existing
Red-Team review **already identified this** (`FINAL_EDITOR_DECISION.md` §3.3, mandatory
condition M5) — but the false claim was left in two other documents and was **promoted to a
pre-registered success criterion (P8)**, which would guarantee an experimental failure.

### The fix

Replace the per-query claim with the **group-level** claim, and re-word P8 as a
break-even measurement.

---

## CE-8 — The `dirty` worklist is write-only (HIGH, specification-level)

### The observation

`dirty` is declared in the preamble:

```
GLOBAL
  dirty[class]   // worklist of classes needing frontier growth
```

It is **written** in `InsertEdge` (`dirty[c].push(c)`) and in `GetClass` (`dirty[c].push(c)`),
**cleared** in `GrowFrontier` (on abandonment) and in `AdvancePolicy` (`dirty[c].clear()`) — and
**never read to decide anything**.

### Why this is a defect in its own right

Beyond CE-1, this indicates that the specification has a **disconnected component**: the
mechanism designed to handle invalidation exists but is not wired to the mechanism that uses
cached data. A reviewer reading the pseudocode would reasonably ask *"when is `dirty` ever
consumed?"* and there is no answer.

This is a **class of defect** worth naming: *a data structure that is written but never read is
either dead code or a missing branch.* In this workspace it is the latter.

### The fix

Either (a) consume `dirty` on the query path (the corrected algorithm does this), or (b)
remove `dirty` entirely and rely on version counters.

**Recommendation:** use **version counters** for the query-path decision (O(1), no scan) and keep
`dirty` only as an optimisation for *prefetching* growth, clearly marked as such.

---

## CE-9 — A cycle inserted mid-episode silently invalidates the DAG premise (MEDIUM)

### The claim violated

Assumption **T3** (the provenance graph is a DAG) is used by Theorem A.1's proof (via the
topological-order formulation of \(U\)), by the closure DP, and by failure case **F7**
(*"Cyclic provenance (violates T3) → topological order invalid → algorithm undefined → **must
detect and fall back**"*).

### The problem

No insertion-time cycle check is specified. `RebuildClosure` mentions *"reorder on cycle
detection"* and *"topologically re-sort once"*, but:

1. `RebuildClosure` is **not called** on the insertion path (see CE-3), so the check never runs.
2. Even if it ran, re-sorting a cyclic graph **fails** — there is no topological order — so the
   "re-sort" is not a recovery strategy; it is a *detection* strategy, and the code does not say
   what happens next.

### Consequence

If a cycle is inserted, the graph is no longer a DAG. Theorem A.1's proof still works (it uses
only the existence of a path, not acyclicity) — **so the closure certificate stays sound**.
But:

* The **saturation certificate** relies on the frontier being a fixpoint of a monotone
  operator, which holds for graphs too, so it also stays sound.
* However, several **complexity** arguments and the closure DP's correctness depend on the DAG
  property, and the **topological order** becomes invalid.

**So this is a spec-completeness and assumption-validity defect rather than a soundness
defect** — but failure case F7 explicitly promises detection, and none is specified.

### The fix

Add to `InsertEdge`: a cycle check (e.g. does the new edge \(u\to v\) create a path \(v\leadsto
u\)?). If so, **reject the insertion** or **mark the index degraded** and fall back to
traversal-only mode for the affected policy.

---

## 10. The verification suite that would have caught all of these

**This is the most important deliverable of the audit.** Every counterexample above is caught by
a single harness design that the workspace does not have.

### 10.1 The gap in the existing verification

`verify_theorem.py`:
* tests **one** certificate (the node-local closure),
* on **static** graphs,
* with **no insertions between queries**,
* with **no class merging**.

**It therefore cannot detect CE-1, CE-2, CE-3, CE-5, CE-6, CE-8 or CE-9.** It is a good test of
Theorem A.1 and nothing more. The workspace's documents describe it as verifying "the soundness
of the frontier" in places — that is an overstatement that should be corrected.

### 10.2 The required harness: **interleaved dynamic fuzzing**

```
for seed in range(N_SEEDS):
    g = random_dag(labels=Sigma, n=n)
    idx = ApexIndex(g)
    ops = []
    for step in range(STEPS):
        op = random.choice(["insert", "query", "query_batch", "policy_change"])
        if op == "insert":
            u, v = random.sample(V, 2)
            l = random.choice(Sigma)
            if not creates_cycle(g, u, v):
                g.add_edge(u, v, l)
                idx.insert_edge(u, v, l)     # MUST be called too
        elif op == "query":
            s, t = random.sample(V, 2)
            Psi = random_policy(Sigma)
            ans = idx.certify(s, t, Psi)
            truth = brute_reach(g, s, t, Psi)
            if ans == FALSE:
                assert truth is False, f"CE: false absence certificate at step {step}"
        ...
```

**Three properties are essential:**

1. **The index and the oracle must see the same graph.** A harness that inserts into the graph
   but not into the index (or vice versa) tests nothing. **This is the single most common way a
   dynamic-algorithm test fails to detect a bug.**
2. **Queries must be interleaved with insertions.** Static-only testing cannot find CE-1.
3. **The oracle must be independent.** `brute_reach` (path enumeration) and an independent
   implementation (a second one) must agree.

### 10.3 Additional required checks

| Check | Catches |
|---|---|
| **Saturation invariant checker** after every insertion | CE-1, CE-4 |
| **Version/validity checker**: every cached frontier is current | CE-1, CE-8 |
| **Closure superset checker**: \(U_{\text{true}}(v)\subseteq U[v]\) recomputed from scratch | CE-3 |
| **Containment checker** (if merging is retained): \(F_\Psi(s)\subseteq F\) per member | CE-2 |
| **Degeneracy checker**: \(s=t\) never returns FALSE, in *both* `Certify` and `QueryBatch` | CE-5 |
| **Cycle checker**: every insertion preserves acyclicity | CE-9 |
| **Cost instrumentation**: per-insertion work is within the amortised bound | F-06, F-07 |

---

## 11. An additional observation on the *existing* counterexample set

The workspace's `04_MATHEMATICAL_MODEL/COUNTEREXAMPLES.md` contains 10 well-chosen
counterexamples, and they are **all valid** — they concern the *design space* (why node-local
closure is weak, why truncation is unsound, why filter-based summaries fail in the
disjointness position, the \(s=t\) degeneracy, …).

**But they are all counterexamples to the BASELINES, not to APEX.** There is **no counterexample
to APEX itself** anywhere in the workspace. That is precisely why the three CRITICAL defects
survived: the counterexample effort was aimed outward (at the prior art) rather than inward
(at the proposed construction).

**Recommendation for the research plan:** add a **§"Adversarial analysis of our own
construction"** section to the paper, containing CE-1 through CE-3 in their *fixed* form — i.e.
"*here is the way our first design was unsound, here is the precise condition under which it
becomes sound, and here is the invariant we now maintain*". Reviewers reward this; it
demonstrates the depth of the analysis and pre-empts the most damaging question.

---

## 12. The single-sentence summary

> **The original construction's certificates are sound as mathematical objects, but the
> *caches* that instantiate them are allowed to go stale, and staleness under an append-only
> graph is an under-approximation — which is the one direction in which an absence certificate
> can be wrong.**
>
> Every counterexample above is a manifestation of that one root cause, and every one of them
> is fixed by the same mechanism: **make the cache validity an explicit, checked condition
> rather than an emergent property of the data flow.**

---

*Next: `04_FORMAL_SOUNDNESS_PROOF.md` — the complete theorem and proof for the corrected index.*
