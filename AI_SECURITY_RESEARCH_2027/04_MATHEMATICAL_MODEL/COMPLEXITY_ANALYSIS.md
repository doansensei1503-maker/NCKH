# Complexity Analysis — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03

Notation: \(n=|V|\), \(m=|E|\), \(k=\|\Sigma\|\), \(q=\) number of queries, \(B=\) index budget
(entries), \(r=\) number of stored witnesses per pair, \(w=\) graph width (max number of
simultaneously live vertices in a topological level), \(\kappa=\) average number of
\(\Psi\)-restricted edges explored per query.

---

## 1. Complexity of the problem

### 1.1 The underlying decision problem

`LCR(s, t, Ψ)` — does there exist an \(s\to t\) path whose label set is contained in \(\Psi\)?

**Membership.** The LCR problem is a special case of **regular path queries** (RPQs): the
regular expression is \(\Sigma_\Psi^{*}\) over the label alphabet, i.e. "any word over \(\Psi\)".
Therefore LCR is in **NL** (non-deterministic log-space) and, by the Immerman–Szelepcsényi
theorem, in **P**. It is **NL-complete** when restricted to appropriate witnesses? — *not
claimed here*; we note only the upper bound, which is standard and safe.

**Lower bound (conditional).** If LCR were NL-hard, then \(\text{LCR}\) would require
polynomial time for a general dynamic reachability index (SETH-based conditional lower bounds
for dynamic reachability are known in the literature). We do **not** claim hardness; we only
note that no known sub-quadratic *dynamic* index exists for plain reachability, and hence no
known sub-quadratic *dynamic* index for LCR under the standard fine-grained conjectures. **This
is the reason a partial index is the realistic target.**

### 1.2 The problem we actually solve

`SARC`: given a budget \(B\), find the partial index maximising CAR subject to soundness.

This is a **combinatorial optimisation** problem over a family of indexes. In general it is
NP-hard by the encoding we sketch in Theorem R1 (a reduction from Set Cover / Hitting Set).
Therefore we do **not** expect an exact optimum; we aim for a **provable Pareto bound** with a
matching lower bound on a restricted instance.

### 1.3 Summary of known complexities

| Method | Build | Space | Query | Sound negatives? | Exact? |
|---|---|---|---|---|---|
| Brute-force traversal | \(O(n+m)\) | \(O(1)\) extra | \(O(m)\) | n/a (exact) | ✔ exact |
| DFS/BFS with label filter | \(O(n+m)\) | \(O(n)\) | \(O(\kappa)\) | n/a | ✔ exact |
| Node-local closure \(\mathcal{I}_{\mathrm{LC}}\) | \(O(m+n k)\) | \(O(nk)\) | \(O(k)\) | ✔ **sound** | ✔ sound (partial) |
| Complete target-aware \(\mathcal{I}_{\mathrm{T}}\) | \(O(n^2 m)\) | \(O(n^2\cdot 2^k)\) | \(O(2^k)\) | ✔ sound | ✔ exact |
| DLCR (complete path index) | \(O(n m)\) | \(O(n m)\) | \(O(m)\) (worst case) | ✔ sound | ✔ exact |
| P2H+ (2-hop) | \(O(n^2)\) | \(O(n^2)\) | \(O(1)\) | ❌ (false positives) | ✘ |
| Landmark index (partial path index) | \(O(m\cdot L)\) | \(O(n^2\cdot L)\) | \(O(L)\) | ❌ **false negatives** | ✘ |
| **SARC/APEX (target)** | \(O(m\cdot\alpha + n\cdot f(B,k))\) | \(O(n\cdot f(B,k))\) | \(O(k + \text{lookup})\) | ✔ **sound** | partial |

\(L\) = per-node label budget of the landmark index (Valstar et al., SIGMOD 2017).

## 2. Complexity of our design elements

### 2.1 Label closure \(U(v)\)

Computing \(U(v)\) for all \(v\) is a **reverse-topological propagation**:

```
for v in reverse_topological_order(G):
    U[v] = ∅
    for (v,w,ℓ) in out_edges(v):
        U[v] |= {ℓ} | U[w]
```

* Time: \(O(m + n\cdot k)\) — each edge visited once, each set-union is \(O(k/w_{64})\).
* Space: \(O(n k)\) bits if stored as bitmasks (\(k\le 64\)), i.e. \(O(n)\) machine words.
* **This is the cheapest possible preprocessing**: linear in the graph.

### 2.2 Node-local certificate query

```
certify_LC(s, t, Ψ):
    if s == t: return TRUE          # degenerate case, Theorem A.2
    if Ψ & U[s] == 0: return FALSE   # Theorem A.1
    return UNKNOWN
```

* Time: **\(O(1)\)** with bitmask words (\(k\le 64\)); \(O(k/64)\) otherwise.
* This is the *ideal* latency target for our construction: any sound index that must do more
  work per query than this is paying for its extra CAR.

### 2.3 Complete target-aware family \(\mathcal{F}(s,t)\)

Computing all \(\mathcal{F}(s,t)\) by dynamic programming:

```
for v in reverse_topological_order(G):
    for (v,w,ℓ) in out_edges(v):
        for each pair (a,t) in F[v]:     # a = all sources reaching v
            F[a][t] |= {ℓ} ∪ X  for each X in F[w][t]
```

* Time: \(O(n^2 m \cdot 2^k)\) in the worst case (each pair's family has up to \(2^k\) members).
  With the set-of-sets representation and union-find-style merging, the measured prototype runs
  in minutes for \(n=240\), \(k=4\).
* Space: \(O(n^2\cdot 2^k)\) — **the cost we are avoiding**.

### 2.4 Backward label closure (candidate for \(\widehat{U}(s,t)\))

Define the *backward* closure

\[
U^{-}(t) := \{\, \ell(e) : e \text{ lies on some path ending at } t \,\},
\]

computed by forward-topological propagation. Combined with the forward closure, we get two
node-local summaries — but counterexample 2.2 proves these are **not sufficient**. So this is
the *weak* baseline (call it `LC2`), included in the experimental comparison precisely because
it is the natural first attempt.

* Time: \(O(m + nk)\); Space: \(O(nk)\) bits.

### 2.5 Target-aware witness structure

Let \(W(s,t)\) be a bounded witness set: a set of *actual paths* \(s\to t\) (stored compactly) with
their label sets. Then

\[
\widehat{U}(s,t) := \bigcup_{P\in W(s,t)} \lambda(P).
\]

**This is an UNDER-approximation** of \(U(s,t)\) (counterexample 2.5) and hence **unsound** in the
disjointness test. **Therefore this is NOT the certificate.** What *is* sound is the
**complement**:

> A *negative* certificate can be built from the witness set **only if** the witness set is
> proven to be **complete for the query's label set**, i.e. we have proven that **no**
> \(\Psi\)-admissible path exists. The witness set alone cannot establish that.

The sound construction must therefore be built from **barriers / cuts**, not from witnesses.
This is the algorithmic pivot of the paper and is developed in
`05_ALGORITHM/PROPOSED_ALGORITHM.md`:

### 2.6 Barrier-based certificate (the sound construction)

For a query \((s,t,\Psi)\), a **\(\Psi\)-barrier** is a vertex set \(C\) such that:

1. \(s\notin C\), \(t\notin C\);
2. every \(\Psi\)-labelled path from \(s\) to \(t\) passes through some vertex of \(C\);
3. every vertex of \(C\) has **no** \(\Psi\)-labelled out-edge to a vertex that is \(\Psi\)-reachable
   from \(s\) without passing through \(C\) again — i.e. \(C\) is *closed* under the \(\Psi\)
   -restricted forward reachability from \(s\).

If such a \(C\) exists and all its vertices are \(\Psi\)-dead-ends (no \(\Psi\)-out-edge), then
\(t\) is not \(\Psi\)-reachable from \(s\).

*Verification of a barrier is \(O(\kappa)\)* where \(\kappa\) = number of \(\Psi\)-restricted
edges explored — the same cost as one traversal step. **But a barrier can be cached**: a barrier
computed for one query can certify many queries with the same \(s\) and \(\Psi\).

**The key algorithmic idea.** Instead of caching per-pair label sets (the landmark approach, which
is unsound under budget pressure), we cache **per-(source-class, policy) reachability frontiers**
that are *closed* by construction:

> **Frontier closure.** For a policy \(\Psi\) and a source \(s\), compute the set
> \(R_\Psi(s) = \mathrm{reach}_{G^\Psi}(s)\) (the \(\Psi\)-reachable set). Then for **any** target
> \(t \notin R_\Psi(s)\), the query answers FALSE. This is exact but costs one full traversal per
> policy — \(O(m)\) — and it certifies **all** targets at once.

**Refinement (the partial version).** We do not need the *complete* \(R_\Psi(s)\); we need a set
\(C \subseteq R_\Psi(s)\) that is **closed** in the following *sound* sense:

\[
\text{for all } v\in C:\quad \mathrm{out}_\Psi(v)\subseteq C \quad\text{or}\quad
\mathrm{out}_\Psi(v)\cap \mathrm{out}_{\Psi'}(v)\text{ is handled elsewhere}.
\]

Hmm — this needs care. Let me state the **sound construction** precisely.

### 2.7 The sound construction: \(\Psi\)-closed reachable set

**Definition (frontier).** For a policy \(\Psi\) and source \(s\), the **\(\Psi\)-frontier**
\(F_\Psi(s)\) is the set of vertices reachable from \(s\) in \(G^\Psi\) **via at least one edge**,
i.e. \(F_\Psi(s) = \{v : \exists s\to v \text{ path, all labels in } \Psi, |P|\ge 1\}\).

**Definition (\(\Psi\)-saturation).** A set \(C\) is **\(\Psi\)-saturated at \(s\)** if
\(F_\Psi(s) \subseteq C\) and for all \(v\in C\), \(\mathrm{out}_\Psi(v)\subseteq C\).

**Proposition (soundness of the saturation certificate).** If \(C\) is \(\Psi\)-saturated at \(s\)
and \(t\notin C\), then \(Q(s,t,\Psi)=\texttt{false}\).

*Proof.* Suppose a \(\Psi\)-admissible path \(P = (s=v_0,v_1,\dots,v_\ell=t)\) exists. Since
\(s\ne t\), \(\ell\ge1\), so \(v_1\in F_\Psi(s)\subseteq C\). By induction: if \(v_i\in C\)
then \(v_{i+1}\in\mathrm{out}_\Psi(v_i)\subseteq C\). Hence \(t=v_\ell\in C\), contradicting
\(t\notin C\). ∎

**This is the sound, cheap, cached certificate.** The distinction from the naive closure
(Lemma A.4) is decisive:

| | Node-local closure \(\mathcal{I}_{\mathrm{LC}}\) | Saturation certificate |
|---|---|---|
| Condition | \(\Psi\cap U(s)=\varnothing\) | \(C\) \(\Psi\)-saturated at \(s\), \(t\notin C\) |
| Information used | labels on **any** path from \(s\) | labels on paths from \(s\), **closed** under \(\Psi\) |
| Captures the "mixed label" case | ❌ | ✔ |
| Cost | \(O(1)\) query, \(O(m)\) preprocess | \(O(\kappa)\) per **closure update**, \(O(1)\) per query |
| Sound | ✔ | ✔ |

**The mixed-label example that separates them.**

```
s --a--> x --b--> t        Ψ = {a}
s --b--> y --a--> t
```

* Node-local: \(U(s) = \{a,b\}\); \(\Psi\cap U(s) = \{a\}\neq\varnothing\) → **UNKNOWN**.
* Saturation: \(F_\Psi(s) = \{x\}\) (only the \(a\)-edge is \(\Psi\)-admissible); \(\mathrm{out}_\Psi(x)=\{t\}\)
  (the edge \(x\to t\) has label \(b\notin\Psi\), so it is *not* a \(\Psi\)-edge) → \(\mathrm{out}_\Psi(x)=\varnothing\subseteq C=\{x\}\);
  so \(C=\{x\}\) is \(\Psi\)-saturated, and \(t\notin C\) → **FALSE certified**. ✔

**The example where saturation still cannot certify.**

```
s --a--> x --b--> t
s --a--> y --a--> t        Ψ = {a}
```

* \(F_\Psi(s) = \{x,y\}\); \(\mathrm{out}_\Psi(x)=\{t\}\) (the edge \(x\to t\) is labelled \(b\notin\Psi\) → excluded),
  so \(C=\{x,y\}\) is saturated and \(t\notin C\) → **FALSE certified**. ✔ (Note the \(a\)-edge
  \(y\to t\) is labelled \(a\in\Psi\) — so the path \(s\to y\to t\) IS \(\Psi\)-admissible! **The truth
  is TRUE.** Our certificate would be **unsound**!)

Let us recheck: the edge \(y\to t\) has label \(a\in\Psi\), so \(\mathrm{out}_\Psi(y)=\{t\}\),
hence \(C=\{x,y\}\) is **not** saturated (since \(t\notin C\) but \(t\in\mathrm{out}_\Psi(y)\)).
Therefore the saturation check **fails**, and we correctly return UNKNOWN. ✔ **No unsoundness.**

**This is exactly why the saturation certificate is sound**: it checks that *every* \(\Psi\)-out-edge
of *every* vertex in the frontier stays inside \(C\). The check is a full traversal of \(G^\Psi\)
restricted to the frontier — cost \(O(\kappa)\).

### 2.8 Where the savings come from: amortisation over targets

The saturation certificate is computed **once per (source, policy)** and then certifies **all**
targets outside \(C\) with \(O(1)\) each. The saving is:

\[
\text{per-query cost} \;=\; \frac{\kappa}{|T(s,\Psi)|}
\]

where \(T(s,\Psi) = \{t : t\notin C\}\).

**With multiple policies** (Assumption T4: 1–3 policies), the total cost is
\(O(\sum_{\Psi}\kappa_\Psi + q)\).

**With multiple sources**, the frontier may be shared: if two sources \(s_1,s_2\) have the same
frontier \(C\) (a common situation when both sources feed the same document store), the closure
is computed once. This motivates a **source-class** abstraction: cluster sources by their
\(\Psi\)-frontier.

### 2.9 The dynamic (append-only) update

When a new edge \(e=(u,v,\ell)\) is inserted:

* If \(\ell\notin\Psi\), the \(\Psi\)-frontier is unchanged → **no update**.
* If \(\ell\in\Psi\), the frontier may grow: any vertex newly reachable must be added, and the
  saturation condition must be re-established for the affected region.

**Amortised worklist algorithm.**

```
worklist ← ∅
for each policy Ψ:
    if ℓ ∈ Ψ: worklist ← worklist ∪ {u}
while worklist ≠ ∅:
    w ← worklist.pop()
    for (w, z, ℓ') in out_edges(w):
        if ℓ' ∈ Ψ and z ∉ C_Ψ:
            C_Ψ ← C_Ψ ∪ {z}; worklist ← worklist ∪ {z}
```

* Per insertion: \(O(\text{size of the newly-reachable region})\).
* **Worst case per insertion:** \(O(m)\) (if the insertion makes a large region newly reachable).
* **Amortised over the whole stream:** each vertex enters each \(C_\Psi\) **at most once** per
  policy, because \(C_\Psi\) only grows (append-only!) and each entry is charged to one
  edge-scan. So:

\[
\boxed{\;\text{Total update over } m \text{ insertions} = O\bigl(m + \sum_{\Psi} |V| \cdot k\bigr)\;}
\]

i.e. **\(O(m + nk|\Psi_{\text{set}}|)\) in total** — *linear* in the stream length plus a
one-off per-policy cost. This is a strong, clean amortised bound, and it is a **concrete
provable result** we can state as Theorem R3.

**Why this is not trivial.** In the general dynamic-graph setting, deletions break monotonicity
and the frontier can *shrink*, requiring re-verification of the saturation condition (a
non-monotone fixpoint). The append-only assumption is exactly what buys the linear amortised
bound. **This makes the append-only assumption a first-class contribution rather than a
convenience** — and it is justified by the domain (PACE: *"appended and never rewritten"*;
NeuroTaint: DCPG *"constructed incrementally"*).

### 2.10 Revocation / epochs

If a source is re-classified (policy change), the affected \(C_\Psi\) must be recomputed. Cost:
\(O(m)\) per affected policy — a full rebuild. We bound the number of rebuilds by the number of
policy revisions \(p_{\text{rev}}\), giving total \(O(p_{\text{rev}}\cdot m)\). This is honest and
matches the "policy-sensitive incremental verification" concern, at a coarse granularity
(we do **not** attempt fine-grained incremental invalidation — that would be Candidate E, which
is rejected as too crowded).

## 3. Lower bounds

### 3.1 Space lower bound (Theorem R1 — OPEN)

**Target.** Any sound index that certifies **all** genuinely-absent queries on all \(n\)-vertex
graphs with \(k\) labels requires \(\Omega(n\cdot\binom{k}{\lfloor k/2\rfloor})\) entries in the
worst case.

**Why.** The truth per pair is an antichain of size up to \(\binom{k}{\lfloor k/2\rfloor}\)
(Corollary 3.4). A sound index must distinguish, for each pair, the set of *admissible* label
sets from the non-admissible ones. Distinguishing two families that differ in one element
requires the index to represent that element. A counting argument: the number of distinct
"absence profiles" of a pair is at least \(2^{\binom{k}{k/2}}\) in the worst case, so an index
of \(B\) bits per pair can distinguish at most \(2^B\) profiles, forcing \(B \ge \binom{k}{k/2}\).

**Status.** **NOT PROVED.** The counting argument needs the workload to be worst-case-adaptive;
for a fixed, small workload (our assumption T5) the lower bound is much weaker. **This is a
known weakness of the claim and must be stated in the paper.**

### 3.2 Time lower bound for exact answering

Exact LCR answering requires in the worst case \(O(m)\) per query even with a complete index
(the DLCR query time is \(O(m)\) in the worst case) — unless one assumes SETH-breaking
hypotheses. **We do not claim to beat this.** Our goal is to answer *most* queries in \(O(1)\)
and to make the *fallback* rare, not to make exact answering asymptotically faster.

### 3.3 Conditional lower bound for dynamic reachability

Known SETH-based results imply that dynamic reachability has no truly sub-quadratic update
algorithms (subject to standard conjectures). Since plain reachability is the special case
\(\Psi=\Sigma\) of LCR, the same conditional lower bound applies to LCR. **Implication:** we should
not attempt a sub-quadratic *complete* dynamic LCR index; a partial index with \(O(1)\) queries
and near-linear updates is the right target. **This is an important strategic argument** and must
go in the paper's related-work/positioning section.

## 4. Scalability analysis

### 4.1 Memory

| Component | Size | At \(n=10^5, k=16, m=5\cdot10^5\) |
|---|---|---|
| \(U[v]\) bitmask | \(n \times k\) bits | 200 KB |
| \(C_\Psi\) (frontier set) | \(n\) bits per policy | 12.5 KB × 3 policies |
| Edge list | \(m \times (u,v,\ell)\) | ~6 MB (packed) |
| Adjacency (CSR) | \(m \times 8\) bytes | 4 MB |
| Witness/certificate cache | \(n\cdot r\) entries | tunable, the main knob |

**Total: well under 100 MB** for the proposed construction, versus \(O(n m)=5\cdot10^{10}\) entries
for DLCR (≈ 400 GB even at 8 bytes/entry). **A ~4000× memory reduction** is the headline number
to verify experimentally.

### 4.2 Time

* Preprocessing (forward closure): \(O(m+nk)\) — sub-second at \(m=5\cdot10^5\).
* Per-query certification (frontier already built): **\(O(1)\)** — a bitmask test.
* Per-policy frontier build: \(O(m)\) — once per policy, plus \(O(\text{new region})\) per
  insertion (amortised linear).
* End-to-end: the monitor's per-sink cost drops from \(O(\kappa)\) to \(O(1)\) for certified
  sinks.

### 4.3 The saving in the runtime monitor

Let the monitor query a set of sinks \(T\) per episode, with \(|T| = T\), of which \(n_{\text{cert}}\)
are certified absent. The saving factor is

\[
\frac{T\cdot \kappa}{n_{\text{cert}}\cdot 1 + (T - n_{\text{cert}})\cdot \kappa}
= \frac{1}{1 - \frac{n_{\text{cert}}}{T}\left(1-\frac{1}{\kappa}\right)}
\approx \frac{1}{1 - \text{CAR}}.
\]

With CAR ≈ 0.6 → ≈ 2.5× fewer sink analyses; with CAR ≈ 0.8 → 5×. **These are the numbers the
empirical study must substantiate.**

## 5. Complexity summary for the paper

| Claim | Status | Bound |
|---|---|---|
| Label closure preprocessing | PROVED | \(O(m+nk)\) time, \(O(nk)\) bits |
| Node-local certificate query | PROVED | \(O(1)\) |
| Saturation certificate verification | PROVED | \(O(\kappa)\) per (source, policy) |
| **Amortised update, append-only** | PROVED | **\(O(m + nk\cdot|\text{Policies}|)\) total** |
| Full rebuild after policy revision | PROVED | \(O(m)\) per revision |
| Complete target-aware index build | PROVED | \(O(n^2 m 2^k)\), space \(O(n^2 2^k)\) |
| DLCR build/space | CITED | \(O(nm)\) time, \(O(nm)\) space |
| Space lower bound \(R1\) | **OPEN** | target \(\Omega(n\binom{k}{k/2})\) |
| CAR lower bound as a function of \(B\) | **OPEN** | target \(R1\) |
| Exact-answer time lower bound | CITED | \(O(m)\) worst case per query |

*The amortised-update bound (§2.9) is a genuine provable result derived here and should be
elevated to Theorem R3 in the paper — it is stronger than the currently-stated hypothesis.*
