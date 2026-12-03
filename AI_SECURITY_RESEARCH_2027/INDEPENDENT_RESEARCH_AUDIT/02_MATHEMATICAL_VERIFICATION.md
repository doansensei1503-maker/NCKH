# 02 — Mathematical Verification

**Independent reconstruction of the SARC/APEX mathematical model.** · **Date:** 2026-12-03
**Scope:** Phase II — soundness of the caching mechanisms under dynamic graph updates.

---

## 0. Verdict in one line

> The **query semantics, the minimal-family characterisation, and the saturation certificate are
> all correct.** The **caching layer that is supposed to realise them is unsound**: it caches
> summaries that under-approximate the truth, and under-approximation is the unsafe direction for
> an absence certificate.
>
> This document states the repair precisely and proves it.

---

## 1. Independent reconstruction of the model

I re-derived the model from the definition of the query, without assuming the workspace's
formulations, then compared.

### 1.1 The query

For a labelled digraph \(G=(V,E,\Sigma)\), a label set \(\Psi\subseteq\Sigma\), and \(s,t\in V\):

\[
Q(s,t,\Psi) \;:=\; \exists\, P=(v_0=s,\dots,v_m=t)\ \text{with}\ \lambda(P)\sqsubseteq\Psi,
\qquad \lambda(P)=\{\ell(e):e\in P\}.
\]

This matches `DEFINITIONS.md` Definition 2.1. **Correct.**

### 1.2 The decision to certify

An index \(\mathcal{I}\) returns one of {TRUE, FALSE, UNKNOWN}. The soundness requirement is

\[
\mathcal{I}.query(s,t,\Psi)=\texttt{FALSE}\ \Longrightarrow\ Q(s,t,\Psi)=\texttt{false}.
\tag{S}
\]

**Note the asymmetry that the whole design turns on.** FALSE is *terminal* — it tells the monitor
to **skip** an analysis. UNKNOWN is *not* terminal — it tells the monitor to **run** the analysis.

Therefore, for a cached summary \(X\) used to certify absence, the only safe relationship is

\[
\boxed{\quad X \supseteq X_{\text{true}}\quad} \tag{OA}
\]

where \(X_{\text{true}}\) is the true set being approximated. If \(X \subsetneq X_{\text{true}}\),
there exists an element of \(X_{\text{true}}\) that the certificate wrongly excludes, and that
element will be certified absent.

### 1.3 Two candidate certificates

**Certificate 1 — node-local label closure.**

\(U(s):=\{\ell(e): e \text{ lies on some path from } s\}\).
Rule: if \(\Psi\cap U(s)=\varnothing\) then \(Q(s,t,\Psi)=\text{false}\).

*Soundness*: suppose a \(\Psi\)-admissible path \(P=(s=v_0,\dots,v_m=t)\) with \(m\ge1\) exists.
The first edge carries \(\ell\in\lambda(P)\sqsubseteq\Psi\), and \(\ell\in U(s)\). So
\(\Psi\cap U(s)\neq\varnothing\) — contradiction.

This is **Theorem A.1** and it is **correct**. The condition \(s\neq t\) is exactly the
degeneracy: for \(m=0\) the "first edge" argument has no first edge, and \(Q(s,s,\Psi)=\text{true}\).

**Certificate 2 — saturation / frontier.**

\(F_\Psi(s):=\{v:\exists s\to v \ \text{path with all labels in }\Psi,\ |P|\ge1\}\).
A set \(C\) is **\(\Psi\)-saturated at \(s\)** if \(F_\Psi(s)\subseteq C\) and
\(\mathrm{out}_\Psi(v)\subseteq C\) for all \(v\in C\).
Rule: if \(C\) is \(\Psi\)-saturated at \(s\) and \(t\notin C\) then \(Q(s,t,\Psi)=\text{false}\).

*Soundness*: suppose a \(\Psi\)-admissible path \(P=(s=v_0,\dots,v_\ell=t)\) with \(\ell\ge1\)
exists. \(v_1\in F_\Psi(s)\subseteq C\). By induction \(v_i\in C\Rightarrow v_{i+1}\in
\mathrm{out}_\Psi(v_i)\subseteq C\). Hence \(t\in C\), contradicting \(t\notin C\).

This is the saturation proposition in `COMPLEXITY_ANALYSIS.md` §2.7 and it is **correct**.

### 1.4 The observation the original design missed

Both certificates are correct **as properties of a \(C\) that is saturated at the querying
source \(s\)**. The original design's error is in assuming that the \(C\) it has cached
satisfies that hypothesis at query time.

In particular, Certificate 2 requires the hypothesis

\[
\tag{H}\quad F_\Psi(s)\subseteq C,
\]

**where \(s\) is the querying source**. Note that (H) is an *inclusion of the true reachable set
in the cached set* — i.e. the cached set is an **over-approximation** of \(F_\Psi(s)\). This is
exactly (OA).

So the design question is precisely:

> **Does the implementation guarantee (H) at every moment it answers a query?**

The workspace's answer is: **no, for three separate reasons** (F-01, F-02, F-03).

---

## 2. Failure point A — stale closure

> *Can `Certify` or `QueryBatch` return FALSE using an outdated \(U[s]\) after `InsertEdge` marks
> the closure dirty?*

### 2.1 Answer: YES

`InsertEdge` (PSEUDOCODE.md §1) calls `mark_dirty_closure(u)`. Nothing ever consumes that mark.
`RebuildClosure` is called only from `AdvancePolicy` (§7). Therefore \(U[s]\) is frozen at the
last policy revision.

### 2.2 Direction of the error

Under append-only insertion, the true closure satisfies

\[
U_{\text{true}}(s) \supseteq U_{\text{stale}}(s),
\]

with strict inclusion possible: inserting \((s,w,a)\) adds \(a\) to \(U_{\text{true}}(s)\).
So the stale value is an **under-approximation** — the unsafe direction per (OA).

### 2.3 Counterexample

```
Ψ = {a}
s --b--> x                       U[s] = {b};  Ψ ∩ U[s] = ∅   →  certify FALSE for any t.
INSERT s --a--> t                (a ∈ Ψ)
U[s] is still {b}                →  fast path still certifies FALSE.
TRUTH: Q(s,t,Ψ) = true.          UNSOUND.
```

### 2.4 The cache-validity invariant that repairs it

> **Invariant V1 (closure validity).** For every vertex \(v\), the stored \(U[v]\) satisfies
> \(U_{\text{true}}(v)\subseteq U[v]\) **at all times**.
>
> Equivalently: \(U\) must be a **superset** of the true closure at every query, which under
> append-only insertion means it must be updated **eagerly** on every insertion, never lazily.

Two ways to establish V1:

* **(V1-a) Incremental maintenance.** On inserting \((u,v,\ell)\): set
  \(U[u]\supseteq U[u]\cup\{\ell\}\cup U[v]\), then propagate to the **predecessors** of \(u\)
  via a reverse-adjacency worklist. Each vertex's closure grows monotonically, and the
  propagation is the standard incremental transitive-closure technique. Cost: \(O(\text{affected
  region})\), amortised \(O(m + nk)\) over the stream.
* **(V1-b) Version gating.** Store `closure_version`; on each insertion increment
  `G.version`. `Certify` may use \(U[s]\) only if `closure_version == G.version`. Otherwise
  rebuild. This is simpler but **defeats the purpose**: it makes every query pay \(O(m+nk)\).
  **V1-a is strongly preferred.**

Note that (V1-b) is the "right" fix if the closure is only used as a *weak fast path* whose
failure merely loses a certification opportunity — but it is **not** right if the fast path can
fire on stale data, because then it produces **unsound** certificates. Under V1-b the fast path
must be **skipped**, not merely recomputed, whenever the version is stale.

---

## 3. Failure point B — incremental frontier propagation

> *Can inserting an edge originating from a vertex already in the frontier fail to propagate newly
> reachable vertices?*

### 3.1 Answer: YES — and this is the most serious defect

`Certify` (§5) contains:

```
IF F IS EMPTY: GrowFrontier(c, Ψ); F = Frontier[(Ψ, c)]
```

Growth is triggered **only** by emptiness. A frontier that is non-empty but **out of date**
is used directly.

`InsertEdge` does `dirty[c].push(c)` for affected classes — but `dirty` is **never read on the
query path**. It is a write-only variable. (It is read in `AdvancePolicy`, where it is
*cleared*.) This is a straightforward specification bug: the mechanism for invalidation exists
but is not connected to the mechanism for use.

### 3.2 Direction of the error

Under append-only insertion \(F_\Psi^{\text{new}}(s)\supseteq F_\Psi^{\text{old}}(s)\). A stale
frontier is an **under-approximation** — the unsafe direction. And the certificate rule
"certify absence when \(t\notin F\)" turns an under-approximation directly into a false
negative.

### 3.3 Minimal counterexample

```
Ψ = {a}
Initially:   r --a--> z                 F_Ψ(r) = {z}      (non-empty)
Query (r, t, Ψ) with t ≠ z:                              t ∉ F → FALSE.   [correct]
INSERT:      r --a--> t                t is now Ψ-reachable from r.
Query (r, t, Ψ):                     F = {z} is non-empty AND STALE;
                                       no GrowFrontier call; t ∉ F → FALSE.
TRUTH:       Q(r,t,Ψ) = true.                          UNSOUND.
```

**This defect requires no class merging, no multi-source, no policy change, and no
adversarial input.** A single edge insertion between two queries breaks it.

### 3.4 Why the workspace's own verification missed it

`verify_theorem.py` verifies **Theorem A.1** — the node-local closure certificate — on
**static** graphs. It never inserts an edge between two queries, and it never exercises the
frontier path at all. The defect lives entirely in the *dynamic* layer, which the existing
verification does not reach.

This is the most important methodological lesson of the audit:

> **A verification harness that tests one certificate on static graphs cannot validate a
> dynamic-algorithm specification.** The frontier certificate was, in effect, **unverified**.

### 3.5 The cache-validity invariant that repairs it

> **Invariant V2 (frontier validity).** For every policy \(\Psi\) and every source class \(c\)
> with representative \(s_c\), the cached set \(F\) satisfies:
>
> **(V2a) \(F_\Psi(s_c)\subseteq F\)** — the frontier contains every currently
> \(\Psi\)-reachable vertex (saturation + coverage);
> **(V2b) \(F\) is \(\Psi\)-saturated** — \(\mathrm{out}_\Psi(v)\subseteq F\) for all \(v\in F\);
> **(V2c) \(F\) is up to date** — \(F\) reflects the current graph, i.e.
> `F.version == G.version`.

(V2c) is the missing piece. The repair is:

```
Certify(s, t, Ψ):
    ...
    c = GetClass(s, Ψ)
    F = Frontier[(Ψ, c)]
    IF F IS EMPTY OR F.version ≠ G.version:
        GrowFrontier(c, Ψ)          // RESUMES from F, does not rebuild
        F = Frontier[(Ψ, c)]
```

and `GrowFrontier` must **resume** from the stored frontier rather than recompute from scratch:

```
GrowFrontier(c, Ψ):
    F = Frontier[(Ψ, c)]            // keep what is already known
    work = []
    FOR (w, ℓ) IN adj[s_c]:
        IF ℓ ∈ Ψ AND w ∉ F: F[w]=1; work.push(w)
    WHILE work ≠ []:
        v = work.pop()
        FOR (w, ℓ) IN adj[v]:
            IF ℓ ∈ Ψ AND w ∉ F: F[w]=1; work.push(w)
    F.version = G.version
```

**Why resuming matters for the amortised bound.** Because \(F\) only grows and never shrinks
(append-only), a vertex is added to \(F\) **at most once per epoch**. Each addition is charged
to one edge scan. Resuming from the stored frontier is what makes the total work
\(O(\sum_\Psi n + m)\) rather than \(O(\text{queries}\cdot m)\).

**But resuming alone is not enough** — it fixes the *cost*, not the *correctness*. The
correctness fix is that the growth must be **triggered** whenever the graph has changed in a way
that could affect the frontier. Two designs:

* **(V2c-i) Global version.** One counter `G.version`, incremented on every insertion.
  `Certify` compares. **Simple, correct, conservative.** Cost: a frontier may be rebuilt
  unnecessarily (if the inserted edge is unrelated to this frontier), but *correctness* holds.
* **(V2c-ii) Per-frontier epoch with reverse adjacency.** Increment a per-policy counter only
  when a \(\Psi\)-labelled edge is inserted; maintain reverse \(\Psi\)-adjacency so the affected
  frontiers are identified in \(O(\text{in-degree})\). **Precise, and preserves the amortised
  bound tightly.**

**Recommendation: implement (V2c-ii)**, with (V2c-i) as the reference implementation for
correctness cross-checking. This is the design that makes the amortised claim honest *and*
achieves it.

### 3.6 A subtlety that (V2c) alone does not fix

Suppose the frontier for class \(c\) is up to date, but the **querying source** \(s\) is a
*member* of \(c\) whose own frontier \(F_\Psi(s)\) is **not** contained in \(F\). Then (H) fails
for \(s\), and the certificate is unsound for \(s\) even though every cached object is fresh.
This is F-02 (class merging) and is treated separately in §4.

**Therefore V2 must be stated per *source*, not per class**, unless merging is removed:

> **Invariant V2′ (per-source frontier validity).** For every source \(s\) with a cached frontier
> \(F_s\): \(F_\Psi(s)\subseteq F_s\), \(F_s\) is \(\Psi\)-saturated at \(s\), and \(F_s\) is up to
> date.

If class merging is retained, the per-class frontier must satisfy
\(F_\Psi(s)\subseteq F\) **for every member \(s\)** — an explicit containment requirement.

---

## 4. Failure point C — class merging

> *Does merging multiple sources preserve the required reachability containment relationship?*

### 4.1 Answer: NO — the stated argument is invalid

`PROPOSED_ALGORITHM.md` invariant I4 asserts that merging makes the shared frontier **larger**
than any member's true frontier, so the one-sided argument protects soundness.

**This is false for the implemented algorithm.** `GrowFrontier(c, Ψ)` expands from
`reps[c]` — the **representative** — so the shared frontier equals \(F_\Psi(s_c)\), the
representative's *exact* frontier, **not** the union over members.

If a member \(s\) has \(F_\Psi(s)\supsetneq F_\Psi(s_c)\), then the shared frontier
**under-approximates** \(F_\Psi(s)\): the one-sided argument inverts and the index can
**wrongly certify**.

### 4.2 Minimal counterexample

```
        a                    b                    a
   s --------> t        r --------> z         r --------> z2
   Ψ = {a}
```

Class \(c\): representative \(r\), member \(s\).

1. `GrowFrontier(c,Ψ)`: from \(r\), the \(a\)-edge yields \(z_2\in F\); the \(b\)-edge to \(z\) is
   excluded. \(F=\{z_2\}\) — **non-empty**, saturated.
2. `Certify(s,t,Ψ)`: fast path does not fire (\(U(s)=\{a\}\cap\Psi\neq\varnothing\)). Joint
   path: \(F\neq\varnothing\) so **no `GrowFrontier` call, no "abandoned" branch**.
   \(t\notin F\) → **RETURN FALSE**.
3. **TRUTH:** \(Q(s,t,\Psi)=\texttt{true}\) (\(s\xrightarrow{a}t\), \(\lambda=\{a\}\sqsubseteq
   \Psi\)). **UNSOUND.**

### 4.3 The two readings of the seeding rule

`GetClass`'s comment says the class is *"seeded from an existing class whose frontier already
contains s's behaviour"*.

| Reading | Test | Sound? | Useful? |
|---|---|---|---|
| **(A)** "the representative's frontier contains \(s\)" | \(s\in F_\Psi(r)\) | **NO** — \(s\in F_\Psi(r)\) is the *reverse* direction (\(r\leadsto s\)); it says nothing about what \(s\) reaches. The counterexample above applies (add \(r\xrightarrow{a}s\)). | yes |
| **(B)** "\(s\) and \(r\) have identical frontiers" | \(F_\Psi(s)=F_\Psi(r)\) | yes | **NO** — establishing this costs \(O(\kappa)\) per source, which destroys the amortisation argument that *is* the contribution. |

**So under the only reading that makes the merging useful, the index is unsound.**

### 4.4 The repair

> **Lemma (safe merging).** If all members \(s\in c\) satisfy \(F_\Psi(s)\subseteq F_\Psi(s_c)\)
> — i.e. the representative's frontier is a **superset** of every member's — then using
> \(F_\Psi(s_c)\) for any member \(s\) is sound.
>
> *Proof.* By Lemma (H) applied at \(s_c\): \(F_\Psi(s_c)\) is \(\Psi\)-saturated at \(s_c\).
> For the member \(s\), \(F_\Psi(s)\subseteq F_\Psi(s_c)\) and
> \(\mathrm{out}_\Psi(v)\subseteq F_\Psi(s_c)\) for \(v\in F_\Psi(s)\subseteq F_\Psi(s_c)\).
> Hence \(F_\Psi(s_c)\) is \(\Psi\)-saturated at \(s\), and by the saturation proposition,
> \(t\notin F_\Psi(s_c)\Rightarrow Q(s,t,\Psi)=\text{false}\).

**The containment condition is checkable but not free.** Testing
\(F_\Psi(s)\subseteq F_\Psi(s_c)\) requires knowing \(F_\Psi(s)\) — which is the thing we were
trying to avoid computing.

### 4.5 Recommendation

> **Remove class merging from the initial algorithm.** (This is mandatory condition **M1**,
> option 1, already written by the workspace's own Reviewer 1 — the audit independently reaches
> the same conclusion, by a different argument.)
>
> Rationale: merging buys *space* (one frontier instead of \(n\)); it costs *correctness
> assurance* and *the amortisation argument*. **The contribution is a time/amortisation result,
> not a space result.** Trading an unprovable space optimisation for a provable time result is
> clearly correct.
>
> The space cost without merging: one bitset of \(n\) bits per (source, policy) pair, i.e.
> \(O(n^2)\) bits worst case for \(n\) sources and \(p\) policies — at \(n=10^5,\ p=3\),
> \(3 \times 10^5 \times 10^5 / 8\) bytes ≈ 3.75 GB. **That is genuinely large** and must be
> addressed by a *sound* space mechanism, not by an unsound one. See §6.
>
> If merging is to be retained for the space benefit, the merge rule must be:
> **merge \(s\) into \(c\) only if \(F_\Psi(s)\subseteq F_\Psi(s_c)\) can be certified**, e.g.
> by maintaining, for each class, the *set of members* and re-verifying containment after every
> growth. Containment can be re-verified incrementally: when \(F\) grows by \(W\), a member's
> containment can fail only if \(s\) gained reachability outside the old \(F\); equivalently,
> membership must be checked against the new \(W\). This is implementable but materially more
> complex.

---

## 5. Failure point D — policy semantics

> *Verify that label constraints, source-target relationships, graph updates, and policy changes
> are mathematically consistent.*

### 5.1 Label constraints — CONSISTENT

\(\Psi\subseteq\Sigma\) with \(\lambda(P)\sqsubseteq\Psi\) is well-formed. The lattice of
admissible label sets is the Boolean lattice \(2^\Sigma\), and the minimal-family characterisation
(Proposition 3.3) is correct.

### 5.2 Source–target relationships — CONSISTENT with one caveat

The security instantiation fixes \(s\in\text{sources}\), \(t\in\text{sinks}\), and
\(\Psi=\Psi_{\text{policy}}\). The index is **source-agnostic**, which is fine.

**Caveat (C-1):** Proposition 6.3 ("certified absence ⇒ sound skip") reasons that any flow into
\(t\) "would have to originate outside the untrusted-source set or use only non-taint-bearing
labels, and in either case it is by definition not a policy-relevant flow". This is correct
**given** that the untrusted-source set is complete. If an untrusted input arrives at an event
that is **not** tagged as a source (a mislabelled provenance edge), the proposition's
premise fails. This is a **TCB assumption**, not a mathematical error, but it must be stated as
an explicit assumption — the workspace already plans this under **M8**, and the audit confirms
it is necessary.

### 5.3 Graph updates — CONSISTENT, with the append-only caveat

Insertions preserve the DAG property only if the inserted edge respects the topological order.
`RebuildClosure` handles order invalidation by re-sorting. **However:**

**Caveat (C-2):** the topological order is used for the closure DP only; the frontier
computation is a worklist and does not need it. But `RebuildClosure` is also where the order is
maintained, and `RebuildClosure` is only called from `AdvancePolicy` — so **the order itself
goes stale** during an episode. Under (V1-a) incremental maintenance the order is no longer
needed for the closure, but it **is** needed for the "reverse-topological DP" fallback and for
cycle detection (failure case F7, "must detect and fall back"). **A cycle must be detected on
insertion**, otherwise the DAG assumption (T3) silently fails and several proofs lose their
premise. The workspace does not specify where this check happens. **Add it to `InsertEdge`.**

### 5.4 Policy changes — CONSISTENT

`AdvancePolicy` bumps the epoch, deletes all frontiers for the policy, and rebuilds the
closure. Sound (a certificate is a proof about a specific graph + policy). Cost \(O(m+nk)\).

**Caveat (C-3):** `AdvancePolicy` deletes the frontier for `Ψ_new` — but a policy *revision*
also affects the **closure** \(U\), which is policy-independent, so rebuilding it is unnecessary
work. Minor efficiency point, not a correctness issue.

**Caveat (C-4):** `AdvancePolicy` is called with `Ψ_new`, and it deletes `Frontier[(Ψ_new, c)]`
— but a policy revision typically *changes* the membership of \(\Psi\), so frontiers for the
**old** policy are the ones that become stale, and frontiers for the new policy may not yet
exist. The deletion is a no-op in that case, and the new policy's frontiers are built lazily by
`GetClass`. So the behaviour is correct **by accident** (laziness saves it), but the code does
not express the intent. The corrected version should delete **all** policies' frontiers whose
label membership changed.

### 5.5 The degeneracy — CONSISTENT and correctly handled

\(s=t\Rightarrow Q(s,s,\Psi)=\text{true}\) under the zero-length-path convention. The guard
exists in `Certify` (§5) but is **buggy in `QueryBatch`** (F-08: `t = t_s` instead of `t = s`).
Fix and it is consistent.

---

## 6. A sound space mechanism to replace class merging

Since merging is removed (or restricted), the space problem must be addressed soundly. The
correct primitive is **the LRU eviction that is already in the design** — but it must be applied
to **per-source** frontiers, not per-class:

* Maintain up to \(c_{\max}\) **per-source** frontiers \((s,\Psi)\mapsto F\).
* On eviction, the evicted source's queries fall back to exact traversal.
* **Soundness:** eviction removes a *cached* set; the query then has no certificate and falls
  back. There is no certificate left to be wrong.
* **Space:** \(O(c_{\max}\cdot n)\) bits per policy — bounded and predictable.
* **Cost:** a source evicted and later re-queried pays a rebuild. Under the version-gated
  scheme this is charged to the epoch, so the amortised bound survives (each vertex enters each
  frontier at most once per epoch).

This preserves **all** the time-side guarantees and gives up only the *sharing* of frontiers
between sources — which is a precision-neutral loss (sharing only ever enlarges frontiers, so
dropping it makes certificates *tighter*, never unsound).

**Note the important reversal:** dropping class sharing makes the frontier **smaller and more
accurate**, which *increases* CAR, not decreases it. The only cost is space. So the trade is:
**space for both correctness and precision.** That is a good trade, and it should be stated
plainly in the paper.

---

## 7. The corrected soundness theorem

Stated in full in `04_FORMAL_SOUNDNESS_PROOF.md`. Its skeleton:

> **Theorem S (Soundness of the corrected index).**
> Let \(\mathcal{I}\) be the index of `05_CORRECTED_APEX_ALGORITHM.md`, satisfying:
> **(V1)** \(U[v]\supseteq U_{\text{true}}(v)\) for all \(v\), at all times;
> **(V2′)** for every source \(s\) with a cached frontier \(F_s\): \(F_\Psi(s)\subseteq F_s\),
> \(F_s\) is \(\Psi\)-saturated at \(s\), and \(F_s\) is up to date;
> **(V3)** no certificate is derived from a witness path that is not a genuine path of \(G\).
>
> Then for all \(s,t,\Psi\), \(\mathcal{I}.query(s,t,\Psi)=\texttt{FALSE}\Rightarrow
> Q(s,t,\Psi)=\texttt{false}\), **at every point in the insertion stream**, and the TRUE branch
> is also exact.

---

## 8. Summary of the mathematical audit

| Item | Original status | Audit status | Action |
|---|---|---|---|
| Query semantics (Def 2.1) | PROVED | **Confirmed correct** | — |
| Soundness def. (Def 2.3) | PROVED | **Confirmed correct** | — |
| Minimal family exactness (Prop 3.3) | PROVED | **Confirmed correct** | — |
| Exponential size (Cor 3.4) | PROVED | **Confirmed correct** | — |
| **Theorem A.1** (closure soundness) | PROVED + machine-verified | **Confirmed correct** | — |
| **Theorem A.2** (degeneracy) | PROVED | **Confirmed correct** | — |
| Saturation proposition (§2.7) | PROVED | **Confirmed correct** | — |
| **Theorem A.5** (target-aware exactness) | PROVED | **Confirmed correct** | — |
| **Proposition 6.3** (sound skip) | PROVED | **Correct given the TCB assumption** | State the assumption (M8) |
| **Closure soundness under insertions** | *not claimed* | **FALSE — F-03** | Version-gate or incremental \(U\) |
| **Frontier soundness under insertions** | *claimed via I1/C7* | **FALSE — F-01** | Version-gate + resume growth |
| **Class merging soundness** | *claimed via I4* | **FALSE — F-02** | Remove, or prove containment |
| **"never costs more than brute force"** | *claimed as Theorem* | **FALSE — F-05** | Break-even condition |
| Amortised update bound (R3) | "derived", Theorem R3 | **Plausible but unproven as specified (F-06)** | Correct the worklist, then prove |
| Lower bound (R1) | OPEN | **Still OPEN** | Restate with workload (M3) |
| Trade-off characterisation (R2) | OPEN | **Still OPEN** | Restricted version (M2) |

**Net: the mathematics that was actually proved is correct. The mathematics that was *asserted
about the algorithm* was not.**

---

*Next: `03_COUNTEREXAMPLES.md` — the counterexamples in isolation, with the exact pseudocode
lines they violate, and the machine-checkable form of each.*
