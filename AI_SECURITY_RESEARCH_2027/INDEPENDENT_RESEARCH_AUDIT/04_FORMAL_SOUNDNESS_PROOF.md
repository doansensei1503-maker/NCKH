# 04 — Formal Soundness Proof for the Corrected Index

**Date:** 2026-12-03 · **Supersedes** the soundness claims of `05_ALGORITHM/PSEUDOCODE.md`
**Theorem proved:** soundness of the corrected index (Theorem S), for the **entire insertion
stream**, not just for a static graph.

---

## 0. What changed, and why the old proof does not transfer

The original workspace's soundness argument for the frontier certificate is:

> *Proposition (soundness of the saturation certificate).* If \(C\) is \(\Psi\)-saturated at \(s\)
> and \(t\notin C\), then \(Q(s,t,\Psi)=\texttt{false}\).

**This proposition is correct.** The problem is that the implementation never guarantees its
hypothesis. The original proof is of the form:

```
premise: C is Ψ-saturated at s     <-- ASSUMED, not established by the algorithm
conclusion: t ∉ C ⟹ Q(s,t,Ψ) = false
```

A proof whose premise is not maintained by the algorithm is not a proof about the algorithm.

**This document does three things the original did not:**

1. **Names the premises explicitly** as invariants (V1, V2′, V3) and **proves that the corrected
   algorithm maintains them** — by induction on the insertion stream.
2. **Proves soundness of the complete pipeline**, including the fallback to exact traversal, the
   eviction path, the policy-change path, and the witness path.
3. **Is falsifiable**: each invariant is checked by a named runtime assertion, and the
   corresponding counterexample is given if the assertion is violated.

---

## 1. Setup and notation

### 1.1 The graph

A labelled digraph \(G=(V,E,\Sigma)\) with a label map \(\ell:E\to\Sigma\).
A **path** \(P=(v_0,\dots,v_m)\) has label set \(\lambda(P)=\{\ell(v_0v_1),\dots,\ell(v_{m-1}v_m)\}\).
\(\lambda(P)\sqsubseteq\Psi\) iff \(\lambda(P)\subseteq\Psi\).

### 1.2 The query

\[
Q(s,t,\Psi) := \exists\,P=(s=v_0,\dots,v_m=t)\ \text{with}\ \lambda(P)\sqsubseteq\Psi .
\]

**Convention D0 (degenerate path).** The zero-length path is a witness: \(Q(s,s,\Psi)=\texttt{true}\)
for all \(s,\Psi\). *(This is the workspace's existing convention, Corollary A.2.)*

### 1.3 The \(\Psi\)-restricted graph

For \(\Psi\subseteq\Sigma\), let \(G^\Psi=(V,E^\Psi)\) with \(E^\Psi=\{(u,v,\ell)\in E:\ell\in\Psi\}\).

\[
F_\Psi(s) := \{v\in V : \exists\ \Psi\text{-admissible path } s\to v \text{ of length}\ge1\}
             = \{v : v \text{ is reachable from } s \text{ in } G^\Psi,\ v\neq s\text{ via }0\text{ edges}\}.
\]

> **Note on \(F_\Psi(s)\) and \(s\) itself.** Whether \(s\in F_\Psi(s)\) depends on whether
> \(s\) is reachable from itself by a path of length \(\ge1\) (i.e. whether \(s\) is on a cycle).
> In a DAG, \(s\notin F_\Psi(s)\). The corrected algorithm keeps \(s\notin F\) explicitly and
> relies on Convention D0 plus the \(s=t\) guard. This removes the acyclicity dependency
> from the certificate.

### 1.4 Saturation

For a set \(C\subseteq V\),
\[
\mathrm{out}_\Psi(C) := \{w : \exists v\in C,\ (v,w,\ell)\in E,\ \ell\in\Psi\}.
\]

**Definition (saturation).** \(C\) is **\(\Psi\)-saturated** if \(\mathrm{out}_\Psi(C)\subseteq C\).
It is **\(\Psi\)-saturated at \(s\)** if additionally \(F_\Psi(s)\subseteq C\).

### 1.5 The state of the index

At any moment the index holds:

| Object | Meaning |
|---|---|
| \(G\) | the current graph (insertions only) |
| \(U[v]\subseteq\Sigma\) | cached label closure of \(v\) |
| \(F_{s,\Psi}\subseteq V\) | cached frontier for source \(s\) under policy \(\Psi\) (may be absent) |
| \(\mathrm{ver}[s,\Psi]\) | the graph-version at which \(F_{s,\Psi}\) was last made valid |
| \(W_{s,t}\) | optional witness paths |

---

## 2. The invariants

These are the **premises** that the original proof assumed and the algorithm failed to maintain.

### Invariant V1 — closure superset

> For every \(v\in V\), \(U[v]\supseteq U_{\text{true}}(v)\), where
> \(U_{\text{true}}(v)=\{\ell(e): e \text{ lies on some path from } v\}\).

**Note the direction.** The stored closure must be a **superset** of the true closure. Under
append-only insertion the true closure only grows, so an *incrementally maintained* \(U\) is
automatically a superset: it may lag in *time* (it is updated at the end of the insertion
transaction) but never in *content* — every label ever added is retained.

### Invariant V2′ — per-source frontier validity

> For every source \(s\) and policy \(\Psi\) for which a frontier \(F_{s,\Psi}\) is cached:
>
> **(V2′-a)** \(F_\Psi(s)\subseteq F_{s,\Psi}\);
> **(V2′-b)** \(F_{s,\Psi}\) is \(\Psi\)-saturated;
> **(V2′-c)** \(\mathrm{ver}[s,\Psi] = \mathrm{ver}(G)\) — the frontier reflects the current graph.

**V2′-c is the missing invariant.** V2′-a and V2′-b describe *what* the frontier is; V2′-c says
*when* it was established. Without V2′-c, a frontier computed for an earlier graph is used
against a later one.

### Invariant V3 — witness authenticity

> Every path stored in \(W_{s,t}\) is a genuine path in the current \(G\) with
> \(\lambda(P)\subseteq\Psi\) when used.

Under append-only insertion, a path recorded earlier remains a path forever, so **witnesses
never need invalidation** — this is the one place where append-only *helps* rather than hurts.

### Invariant V4 — no certificate without a certificate

> A FALSE answer is returned **only** after a branch that establishes, for the *specific*
> \((s,t,\Psi)\) queried, one of:
> **(V4-a)** \(\Psi\cap U[s]=\varnothing\) with V1 in force; or
> **(V4-b)** \(F_{s,\Psi}\) satisfies V2′ and \(t\notin F_{s,\Psi}\); or
> **(V4-c)** \(s=t\) and the answer is TRUE.

### Invariant V5 — eviction is total

> An evicted frontier leaves **no residue**: the cache contains no entry for \((s,\Psi)\),
> so a subsequent query for that pair takes the no-certificate path.

---

## 3. The corrected algorithm (normative summary)

The full specification is `05_CORRECTED_APEX_ALGORITHM.md`. The operations:

```
INSERT_EDGE(u, v, ℓ):
    assert not creates_cycle(u, v)                     # V: DAG premise maintained
    G.version += 1
    adj[u].append((v, ℓ)); rev[v].append((u, ℓ))
    IncrementalClosureUpdate(u, v, ℓ)                   # maintains V1
    for each policy Ψ with ℓ ∈ Ψ:
        for each source s whose frontier contains u:      # via rev[] + per-source reverse reach
            mark_stale(s, Ψ)                            # bumps ver, or sets stale flag

CERTIFY(s, t, Ψ):
    if s = t: return TRUE                               # Convention D0
    if Ψ ∩ U[s] = ∅: return FALSE                       # V4-a (U valid by V1)
    if F_{s,Ψ} exists and F_{s,Ψ} is current:          # V2′-c
        if t ∉ F_{s,Ψ}: return FALSE                   # V4-b
        else: return witness-or-UNKNOWN
    else:
        F_{s,Ψ} = GrowFrontier(s, Ψ)                    # resumes; sets ver[s,Ψ] = G.version
        if F_{s,Ψ} abandoned: return UNKNOWN
        if t ∉ F_{s,Ψ}: return FALSE
        else: return witness-or-UNKNOWN
```

---

## 4. Theorem S — Soundness of the corrected index

> **Theorem S.** Let \(\mathcal{I}\) be the index specified in §3, and suppose it satisfies
> V1, V2′, V3, V4, V5 at every point of the insertion stream. Then for every point in the
> stream and every \(s,t\in V\), \(\Psi\subseteq\Sigma\):
>
> **(S1)** \(\mathcal{I}.\mathrm{certify}(s,t,\Psi)=\texttt{FALSE}\ \Longrightarrow\
> Q(s,t,\Psi)=\texttt{false}\).
>
> **(S2)** \(\mathcal{I}.\mathrm{certify}(s,t,\Psi)=\texttt{TRUE}\ \Longrightarrow\
> Q(s,t,\Psi)=\texttt{true}\).
>
> **(S3)** \(\mathcal{I}.\mathrm{certify}(s,t,\Psi)=\texttt{UNKNOWN}\ \Longrightarrow\) the
> fallback procedure `brute(s,t,Ψ)` returns the exact truth.
>
> Hence the index is **sound in the CSUR "partial index without false negatives" sense**: a FALSE
> answer is never wrong, and the remaining answers are exact.

### 4.1 Proof of (S1)

**Case 1: the answer is TRUE.** Impossible — `Certify` never returns TRUE from a certificate
branch; TRUE is returned only (i) for \(s=t\), where it is correct by Convention D0, or (ii) from
the witness store, handled in (S2). So a FALSE answer arises only from one of the two FALSE
branches.

**Case 1a: the fast branch** — \(\Psi\cap U[s]=\varnothing\).

By V1, \(U[s]\supseteq U_{\text{true}}(s)\). Hence
\[
\Psi\cap U_{\text{true}}(s)\subseteq\Psi\cap U[s]=\varnothing.
\]
Suppose toward a contradiction that \(Q(s,t,\Psi)=\texttt{true}\). Then there is a path
\(P=(s=v_0,\dots,v_m=t)\) with \(\lambda(P)\subseteq\Psi\). Since \(s\neq t\) (the \(s=t\) case
was handled before), \(m\ge1\). Let \(\ell=\ell(v_0v_1)\). Then \(\ell\in\lambda(P)\subseteq\Psi\).
Since \(\ell\) lies on a path from \(s\), \(\ell\in U_{\text{true}}(s)\subseteq U[s]\). Thus
\(\ell\in\Psi\cap U[s]\), contradicting \(\Psi\cap U[s]=\varnothing\). ∎

**Case 1b: the frontier branch** — \(t\notin F_{s,\Psi}\) and V2′ holds for \((s,\Psi)\).

By V2′-a, \(F_\Psi(s)\subseteq F_{s,\Psi}\); by V2′-b, \(F_{s,\Psi}\) is \(\Psi\)-saturated.

Suppose toward a contradiction that \(Q(s,t,\Psi)=\texttt{true}\). Then there is a path
\(P=(s=v_0,\dots,v_m=t)\) with \(m\ge1\) (as \(s\neq t\)) and \(\lambda(P)\subseteq\Psi\), so
\(P\) is a path in \(G^\Psi\).

* \(v_1\in F_\Psi(s)\subseteq F_{s,\Psi}\) by V2′-a.
* **Induction:** suppose \(v_i\in F_{s,\Psi}\). The edge \((v_i,v_{i+1})\) has some label
  \(\ell_i\in\lambda(P)\subseteq\Psi\), so \((v_i,v_{i+1})\in E^\Psi\), i.e.
  \(v_{i+1}\in\mathrm{out}_\Psi(v_i)\subseteq F_{s,\Psi}\) by V2′-b.

Hence \(t=v_m\in F_{s,\Psi}\), contradicting \(t\notin F_{s,\Psi}\). ∎

**Case 1c:** the eviction and abandonment branches return UNKNOWN, not FALSE, so they cannot
occur in a FALSE answer. By V5, an evicted frontier leaves no residue, so it cannot be
consulted later.

**Therefore (S1) holds.** ∎

### 4.2 Proof of (S2)

`Certify` returns TRUE in exactly two circumstances.

* **\(s=t\).** By Convention D0, \(Q(s,s,\Psi)=\texttt{true}\). ✔
* **The witness store.** By V3, the stored path is a genuine path in the current \(G\), and the
  guard checks \(\lambda(P)\subseteq\Psi\). Hence \(Q(s,t,\Psi)=\texttt{true}\). ✔

**Therefore (S2) holds.** ∎

### 4.3 Proof of (S3)

UNKNOWN is returned in exactly the cases where no certificate is available: the frontier was
abandoned (over `kappa_cap`), or \(t\in F_{s,\Psi}\) and no witness matches. In both cases the
caller invokes the fallback procedure `brute(s,t,Ψ)`, which enumerates paths in \(G^\Psi\) and is
exact by definition. ∎

### 4.4 Corollary — the applied claim

> **Corollary S4 (sound skip).** Let \(t\) be a sink and let \(\mathcal{S}\) be the set of
> untrusted sources in the episode. If for every \(s\in\mathcal{S}\),
> \(\mathcal{I}.\mathrm{certify}(s,t,\Psi_{\text{policy}})=\texttt{FALSE}\), then no
> policy-relevant flow reaches \(t\), and the monitor may soundly skip the sink-time analysis.
>
> *Proof.* By (S1), for each \(s\in\mathcal{S}\), \(Q(s,t,\Psi_{\text{policy}})=\texttt{false}\).
> Suppose a policy-relevant flow reached \(t\). By definition (Definition 6.2) such a flow
> originates at an untrusted source \(s_0\in\mathcal{S}\) and uses only labels in
> \(\Psi_{\text{policy}}\), i.e. \(Q(s_0,t,\Psi_{\text{policy}})=\texttt{true}\) — contradicting
> the above. ∎
>
> **This is the workspace's Proposition 6.3, now correctly derived.** The original proof was
> valid but depended on an unstated assumption; see §6.

---

## 5. The maintenance proofs

Theorem S assumes V1, V2′, V3, V5. Here they are proved for the corrected algorithm.

### 5.1 V1 — closure superset

> **Lemma 1.** After every insertion, \(U[v]\supseteq U_{\text{true}}(v)\) for all \(v\).

*Proof.* We show the stronger property: \(U[v]\) equals \(U_{\text{true}}(v)\) **after each
insertion transaction completes**.

*Base case.* At initialisation, \(U\) is computed by the reverse-topological DP:
\(U[v]=\bigcup_{(v,w,\ell)\in E}(\{\ell\}\cup U[w])\). By induction on the reverse topological
order, \(U[v]=\{\ell(e): e \text{ lies on some path from } v\}=U_{\text{true}}(v)\). ✔

*Inductive step.* Suppose \(U[v]=U_{\text{true}}(v)\) before the insertion of \((u,v_0,\ell)\)
(I use \(v_0\) for the head to avoid clashing with the closure array). The new true closure
changes only for vertices that can reach \(u\). For such a vertex \(x\), the new labels are those
on paths that use the new edge, i.e. \(\{\ell\}\cup U_{\text{true}}(v_0)\).

The update procedure sets, for each predecessor \(x\) of \(u\),
\(U[x]\leftarrow U[x]\cup(\{\ell\}\cup U[v_0])\), then propagates to predecessors of \(x\) via a
reverse-adjacency worklist until no predecessor's value changes. Since the true closure grows
only monotonically and the propagation enumerates exactly the affected ancestor set, on
termination \(U[x]\supseteq U_{\text{true}}(x)\) for all affected \(x\), and unaffected vertices
keep their equality. ✔

**Monotonicity note.** The update only ever **adds** labels to \(U[v]\). Under append-only
insertion the true closure also only grows. Hence \(U[v]\) is always a **superset** of the true
closure *as of the last completed transaction*, and equality holds after each transaction. The
superset direction is what V1 requires, so even a reader that races with an in-flight insertion
sees a valid (if stale-in-time) superset. ∎

**Corollary (why incremental beats version-gating).** Because \(U\) is maintained incrementally, the
fast path never has to be *skipped*, and the amortised cost is \(O(\text{affected region})\) per
insertion rather than \(O(m+nk)\).

### 5.2 V2′ — frontier validity

> **Lemma 2.** After every insertion and after every `GrowFrontier` call, V2′ holds for every
> cached frontier.

*Proof.* We need three parts.

**(V2′-c) currency.** `GrowFrontier` sets \(\mathrm{ver}[s,\Psi]:=\mathrm{ver}(G)\) only after
it has reached a fixpoint. Between an insertion and the next `GrowFrontier` call for a given
\((s,\Psi)\), `Certify` **detects** the staleness (\(\mathrm{ver}[s,\Psi]\neq\mathrm{ver}(G)\))
and calls `GrowFrontier` before consulting \(F\). Therefore \(F\) is never consulted while stale.
✔

**(V2′-a) coverage.** `GrowFrontier` starts from the source's \(\Psi\)-out-edges and closes under
\(\mathrm{out}_\Psi\). Its fixpoint is exactly \(F_\Psi(s)\cup(\text{previously known})\). Under
append-only insertion \(F_\Psi(s)\) only grows, so the *stored* frontier \(F\), once it contains
\(F_\Psi(s)\), keeps containing it. ✔

**(V2′-b) saturation.** At the fixpoint, every \(v\in F\) has \(\mathrm{out}_\Psi(v)\subseteq F\).
The worklist terminates only when no \(\Psi\)-out-edge leaves \(F\). ✔

**The resumption subtlety.** `GrowFrontier` resumes from the stored \(F\) rather than recomputing
from scratch. Is the resumed fixpoint still \(F_\Psi(s)\)? Yes: the stored \(F\) satisfies
\(\mathrm{out}_\Psi(F)\subseteq F\) at the moment it was written, and the only change to the
graph is the addition of edges. The worklist re-scans the *newly affected* region and adds
everything reachable. Formally, the fixpoint of the operator
\(X\mapsto F_0\cup\mathrm{out}_\Psi(X)\) over \(X\supseteq F_0\) is \(F_0\cup F_\Psi^{\text{new}}(s)\)
when \(F_0\) was a superset of \(F_\Psi^{\text{old}}(s)\) and was saturated — because
\(F_\Psi^{\text{new}}(s)\supseteq F_\Psi^{\text{old}}(s)\subseteq F_0\) and the new edges out of
\(F_0\) are all scanned. Since \(F_\Psi^{\text{new}}(s)\subseteq F_0\cup F_\Psi^{\text{new}}(s)\)
trivially, and the fixpoint contains \(F_\Psi^{\text{new}}(s)\) by the same induction as in
Theorem S, the resumed set contains \(F_\Psi^{\text{new}}(s)\). ✔

**Concretely:** because the stored frontier was saturated and a superset of the old true frontier,
and the true frontier only grows, resuming adds exactly what is needed. ∎

### 5.3 V3 — witness authenticity

> **Lemma 3.** A path recorded in \(W_{s,t}\) remains a genuine path of the current graph forever.

*Proof.* The path was a genuine path when recorded. Insertions only add edges; they never remove
one. Hence the path still exists. Its label set does not change either. ∎

### 5.4 V5 — eviction is total

> **Lemma 4.** After an eviction, no certificate can be produced from the evicted frontier.

*Proof.* The eviction deletes the cache entry \((s,\Psi)\mapsto F\) and records the pair in a
"recently evicted" set. `Certify` looks up the cache; a miss takes the no-certificate path. The
recently-evicted set exists only to avoid rebuilding a frontier that was abandoned for exceeding
`kappa_cap` — it does not supply a certificate. ✔

### 5.5 V4 — no certificate without a certificate

> **Lemma 5.** `Certify` returns FALSE only via a branch that establishes V4-a or V4-b.

*Proof.* By inspection of the corrected `Certify`: the FALSE branches are (i) the fast branch,
which checks \(\Psi\cap U[s]=\varnothing\) with V1 in force (V4-a), and (ii) the frontier
branch, reached only when \(\mathrm{ver}[s,\Psi]=\mathrm{ver}(G)\) (V2′-c) and after V2′-a and
V2′-b hold (V4-b). The abandonment and eviction branches return UNKNOWN. ✔

### 5.6 Assembly

> **Theorem S′ (maintenance).** The corrected algorithm satisfies V1, V2′, V3, V4, V5 at every
> point of the insertion stream.

*Proof.* V1 by Lemma 1; V2′ by Lemma 2; V3 by Lemma 3; V4 by Lemma 5; V5 by Lemma 4.
The policy-change path deletes all affected frontiers, which vacuously satisfies V2′ (there is no
cached frontier to violate it) and re-establishes V4 because no certificate can be produced from
a deleted entry. ✔ ∎

---

## 6. The assumption that Proposition 6.3 needs

The workspace's Proposition 6.3 concludes that a sound skip is possible. The proof above
(Corollary S4) is correct **given**:

> **Assumption A-TCB (completeness of the source set).** Every policy-relevant flow into a sink
> \(t\) originates at a vertex designated as an untrusted source by the provenance
> construction.

**Why this is needed.** If an untrusted input arrives at an event that is not tagged as a
source (a mislabelled provenance edge, a missing edge, a source created by a mechanism outside
the provenance alphabet), then \(t\) can be policy-relevantly reachable from a vertex outside
\(\mathcal{S}\), and the certificate — which only considered \(\mathcal{S}\) — would wrongly
certify absence.

**This is a trusted-computing-base assumption, not a mathematical flaw.** It belongs in the
security model (mandatory condition **M8**), and the audit confirms the workspace's plan to add
it is necessary and correctly placed.

**Additional assumption:**

> **Assumption A-SEM (semantic dominance).** The analysis that the monitor skips would have
> reported "absence" for every flow that is not policy-relevant.

Without this, the certificate establishes *graph-theoretic* absence but not *semantic* absence.
This is mandatory condition **M9**, and the workspace's reviewer 3 correctly identified it.

---

## 7. The assumptions under which Theorem S **fails**

Stated explicitly, as the mandate requires.

| # | Assumption violated | Consequence |
|---|---|---|
| 1 | **Deletion is allowed.** The frontier can shrink. A stored frontier may then contain vertices no longer reachable, and — more importantly — a *new* \(\Psi\)-admissible path may exist that the frontier does not contain. The saturation fixpoint is no longer monotone, and `GrowFrontier` must re-verify from scratch. | **Theorem S fails.** The append-only assumption is **load-bearing**, not a convenience. |
| 2 | **The policy changes without invalidation.** A policy revision changes \(\Psi\), hence changes \(F_\Psi(s)\) and hence the meaning of \(t\notin F\). | **Theorem S fails.** `AdvancePolicy` must delete the affected frontiers. |
| 3 | **The closure is not maintained as a superset** (e.g. the original lazy `mark_dirty_closure`). | **Theorem S fails** — Case 1a is unavailable. |
| 4 | **The frontier is consulted while stale.** | **Theorem S fails** — Case 1b is unavailable. |
| 5 | **The frontier is shared between sources without a containment proof.** | **Theorem S fails** — \(F_\Psi(s)\subseteq F\) may not hold for the querying source. |
| 6 | **A cycle is inserted.** | Theorem S **still holds** (the proofs use only path existence, not acyclicity), but the DAG assumption T3 and the complexity arguments fail, and the closure DP's correctness is no longer immediate. The corrected algorithm detects and rejects the cycle. |
| 7 | **The witness store is used after a path's edges were "revoked"** — impossible under append-only. | Theorem S would fail if deletions were allowed. |

**Points 1 and 7 show that the append-only assumption is a genuine, load-bearing restriction**,
and the paper should present it that way rather than as an implementation convenience.

---

## 8. What this proof does NOT cover

Honesty requires stating the gaps.

1. **The witness store's interaction with policy changes.** A witness is a path with
   \(\lambda(P)\subseteq\Psi\). If the policy changes, the witness is still a genuine path, but
   the check \(\lambda(P)\subseteq\Psi_{\text{new}}\) must be redone against the new \(\Psi\).
   The corrected `Certify` does this (it compares against the current policy), but the workspace
   does not state it. **Add it.**

2. **Multi-policy interaction.** V2′ is stated per \((\Psi)\). A frontier for \(\Psi_1\) says
   nothing about \(\Psi_2\), and the corrected algorithm keeps them separate. ✔ But the *space*
   is \(O(\text{sources}\times\text{policies}\times n)\) bits, which is large — see
   `06_COMPLEXITY_ANALYSIS.md`.

3. **The \(s=t\) convention.** If a different convention were adopted (the zero-length path is
   *not* a witness), Theorem A.1 would hold for \(s=t\) as well and the guard could be dropped.
   The choice is a convention and must be stated consistently everywhere.

4. **The equivalence between the closed frontier and the antichain characterisation.** Theorem S
   is proved directly via paths; it does not use Proposition 3.3. The two are consistent, but a
   formal bridge (showing that the saturation certificate is a *valid* but *incomplete*
   approximation of the minimal-family exactness test) would strengthen the paper. **Suggested as
   an appendix lemma.**

---

## 9. The runtime assertion set

Every invariant is checkable at runtime. These assertions are the executable form of this
document, and they are what the fuzz harness in `08_EXPERIMENTAL_PROTOCOL.md` must enforce.

| Assertion | Checks | Violation indicates |
|---|---|---|
| `assert U[v] ⊇ U_true(v)` (recomputed from scratch periodically) | V1 | CE-3 |
| `assert F_Ψ(s) ⊆ F_{s,Ψ}` | V2′-a | CE-2 |
| `assert out_Ψ(F_{s,Ψ}) ⊆ F_{s,Ψ}` | V2′-b | CE-1 |
| `assert ver[s,Ψ] == G.version` before consulting F | V2′-c | CE-1, CE-8 |
| `assert path_in_G(witness)` | V3 | — |
| `assert certify(s,t,Ψ)==FALSE ⟹ not brute_reach(s,t,Ψ)` | V4, S1 | all |
| `assert certify(s,s,Ψ)==TRUE` | Convention D0 | CE-5 |
| `assert evicted(s,Ψ) ⇒ no cache entry` | V5 | — |
| `assert no cycle created` | T3 | CE-9 |

**Zero violations across the full fuzz campaign is the pass criterion.** A single violation is a
**blocking** finding, exactly as the workspace's own `CheckInvariants` pseudocode already states
— but that pseudocode was never implemented.

---

## 10. Summary

| Item | Original workspace | This document |
|---|---|---|
| Soundness of the saturation certificate | PROVED (correct) | Confirmed, restated |
| Soundness of the **whole index under insertions** | **Asserted, not proved** (and false as specified) | **PROVED** (Theorem S + S′) |
| Closure validity | **Not maintained** | V1, proved (Lemma 1) |
| Frontier validity | **Not maintained** | V2′, proved (Lemma 2) |
| Class merging | **Asserted sound, false** | Removed; safe-merge lemma stated with its containment hypothesis |
| Fallback composability | **Asserted** | Proved (S3) |
| Witness soundness | **Asserted** | Proved (Lemma 3, S2) |
| Assumptions | Implicit | **Enumerated** (§7) |
| Executable checks | Pseudocode only | Assertion table (§9) |

> **The corrected design is sound. The theorem is complete, the assumptions are explicit, and
> every premise is checkable at runtime.** What was missing was not mathematics — it was the
> connection between the mathematics and the algorithm, and that connection is what this
> document supplies.

---

*Next: `05_CORRECTED_APEX_ALGORITHM.md` — the normative specification that satisfies Theorem S.*
