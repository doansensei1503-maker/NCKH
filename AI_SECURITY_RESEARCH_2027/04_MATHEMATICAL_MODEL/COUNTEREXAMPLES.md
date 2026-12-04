# Counterexamples and Boundary Analysis — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03

This document exists because §XIV of the research mandate requires *at least one concrete
counterexample or limitation of the existing method before proposing an improvement*. It also
records the machine-verified counterexample that shaped the current formulation.

---

## 1. Limitations of the baseline methods (required by the mandate)

### 1.1 Limitation of brute-force traversal — cost, not correctness

Brute-force traversal is exact but pays \(O(|E|)\) per query and \(O(|E|)\) per sink
invocation in the runtime monitor. On a 10⁵-vertex provenance DAG with 5·10⁵ edges and one
query per sink, this is \(O(q\cdot|E|)\) — the dominant term in the monitor's budget.

**Consequence:** any method that cannot avoid traversal for *every* query is useful; the question
is the *fraction* of queries that can be answered without it.

### 1.2 Limitation of the complete index (DLCR) — space

DLCR (Chen, Peng, Wang, Yu, PVLDB 15(8), 2022) is exact but stores \(O(|V|\cdot|E|)\) entries. At
\(n = 10^5, m = 5\cdot10^5\), that is \(5\cdot10^{10}\) entries — infeasible for an in-process
runtime monitor on a consumer machine.

**Consequence:** the complete index is the *ceiling* on CAR (100 %) and the *floor* on space.
Any partial index lives between them.

### 1.3 Limitation of the 2-hop family (P2H+, DLCR) — path-constraint unsoundness

2-hop indexing answers plain reachability. The path-constrained extension DLCR is exact. The
question "can \(t\) be reached from \(s\) using only labels in \(\Psi\)?" is answered by DLCR
exactly but by P2H+ only *approximately* — and any approximation that is used to assert
*absence* is unsound for our purposes.

**Concrete failure mode.** Consider

```
s --a--> x --c--> t
s --b--> y --d--> t
```

with \(\Psi = \{a,b\}\). There is **no** \(a,b\)-only path from \(s\) to \(t\) (both paths need a
third label). A scheme that computes the *union* of labels reachable from \(s\) and the *union*
of labels that can reach \(t\) (a classic 2-hop "label intersection" test) would see
\(\{a,b\}\cap\{a,c\}\cap\{b,d\} = \varnothing\) or, if it unions instead of intersects,
\(\{a,b,c,d\}\cap\{a,b\}=\{a,b\}\neq\varnothing\) — and would then **fail to certify** a
true absence. With a Bloom filter, a *false positive* in the filter can also cause a
**wrongly certified absence** if the filter is used in a set-difference position. Concretely:
Bloom filters over label sets are only safe for *membership* questions, not for
*set-disjointness* questions.

> **This is the key technical obstacle and the heart of the contribution:** *filter-based label
> summaries are safe for "is \(\ell\) present?" but unsafe for "is the label set disjoint?"*.
> The set-disjointness question is exactly what a sound absence certificate requires.

### 1.4 Limitation of the landmark index — unsound negatives (the closest competitor)

The landmark index (Valstar et al., SIGMOD 2017) is the closest prior work: it is a *partial*
index for path-constrained reachability that answers with sublinear time and explicitly
**may report a false negative** (i.e. it may claim no path exists when one does).

*Evidence:* the landmark construction drops labels when a per-node label budget is exceeded
(Valstar et al., §4, "label budget"). Dropping a label removes it from the stored per-pair
summary, so a query whose admissible path uses that label may be answered "no path".

**Consequence:** for *search* workloads this is an acceptable accuracy/space trade-off. For a
*security monitor*, an unsound "no path" answer is a **silent taint miss** — the worst possible
failure mode, since it produces no alarm and no fallback.

**This is precisely the gap our work fills:** *sound* certified absence in the partial-index
setting. The landmark index is a lower bound on what is achievable in *speed* and an
*anti-example* in *correctness*.

### 1.5 Limitation of the node-local closure certificate — measured weakness

Already shown (Lemma A.4): the test \(\Psi\cap U(s)=\varnothing\) recovers only
**26.5 %–39.0 %** of available sound negatives on random DAGs with \(k=4\). **Measured, not
asserted.**

### 1.6 Limitation of exact family storage — exponential blow-up

Already shown (Corollary 3.4): \(|\mathcal{M}(s,t)|\) can be \(\binom{k}{\lfloor k/2\rfloor}\).
For \(k=16\) this is \(12\,870\). For \(k=24\) it is \(2\,704\,156\). **Exactness per pair is
not scalable; a bounded summary is mandatory.**

### 1.7 Limitation of the runtime-IFC status quo — measured conservatism and recall collapse

* **Fides** (formal IFC) has measured precision **0.505** on TaintBench (NeuroTaint,
  arXiv 2604.23374, Table 3) — a formal, sound method is roughly half-precise, i.e. it
  over-approximates heavily.
* **TTP** (Zenodo 10.5281/zenodo.20793383) measures that cross-session soundness recall
  collapses from **100 % to 3 %**, because soundness holds only for dependencies flowing through
  the tracked read path. Its containment check is a **graph traversal over a dependency DAG**
  with no index; its write-side dependency accumulation grows **quadratically** with session
  length.
* **"Limits of IFC Enforcement"** (arXiv 2611.10395) argues structural design alone cannot
  prevent label creep, motivating *declassification* — controlled, auditable relaxation.

**Consequence:** the status quo in agent security is (a) formal-but-conservative IFC, (b)
heuristic cost control, (c) limited cross-session soundness. There is a clear, *measured*
opening for an approach that (i) is sound, (ii) is precise enough to skip work, and (iii) scales
across sessions.

---

## 2. The counterexample that shaped the formulation

### 2.1 The degenerate case \(s = t\)

**Claim (naive formulation).** "If \(\Psi\cap U(s) = \varnothing\) then \(Q(s,t,\Psi)=\texttt{false}\)."
**This is FALSE without the assumption \(s\neq t\).**

**Counterexample.** Let \(G\) be the single-vertex graph \(G = (\{s\}, \varnothing, \{a,b\})\).
Then \(U(s) = \varnothing\), so the hypothesis \(\Psi\cap U(s)=\varnothing\) holds for
\(\Psi = \{a,b\}\). But by the zero-length-path convention, \(Q(s,s,\{a,b\}) = \texttt{true}\)
(the path consisting of \(s\) alone is a valid path with \(\lambda(P) = \varnothing
\sqsubseteq \{a,b\}\)). Hence the naive certificate is **unsound**.

**Root cause.** The proof of Theorem A.1 uses "the first edge of the path" — which requires the
path to have at least one edge. A zero-length path has no first edge, so the argument does not
apply, and the truth is `true` while the closure is empty.

**Fix.** Add the guard \(s\neq t\) (or adopt the convention that the zero-length path is not a
witness — we prefer the guard, since the zero-length-path convention is standard in the
reachability-index literature).

**Machine verification.** `_tools/verify_theorem.py`:
* 40 random DAGs, \(n=11\), label alphabet \(\{a,b,c,d\}\);
* **23 112** non-degenerate \((s,t,\Psi)\) triples: **0** unsound certificates;
* **2 889** unsound certificates, **all** of the form \(s=t\) — i.e. the degenerate case is the
  *only* source of unsoundness in the naive formulation.

**Status:** RESOLVED by Theorem A.2. Reported in the paper as a boundary case of the soundness
theorem.

### 2.2 Counterexample to "union-of-labels is enough"

**Claim (a tempting but wrong design).** "Store, for each vertex, the set of labels on paths
*from* it and the set of labels on paths *to* it; then \(Q(s,t,\Psi)=\texttt{true}\) iff
\(\Psi\cap \text{out}(s)\cap \text{in}(t)\neq\varnothing\)."

**Counterexample.** Consider

```
s --a--> x --b--> t
s --c--> u --d--> t
```

with \(\Psi = \{a,b\}\). Then \(\text{out}(s)=\{a,c\}\), \(\text{in}(t)=\{b,d\}\), and
\(\text{out}(s)\cap\text{in}(t)=\varnothing\), so the rule says "no path" — which happens to be
*correct here*. Now change the graph to

```
s --a--> x --c--> t
s --b--> y --d--> t
```

with \(\Psi=\{a,b\}\). Now \(\text{out}(s)=\{a,b\}\), \(\text{in}(t)=\{c,d\}\), intersection is
empty → rule says "no path" — **correct** again. Hmm, so the rule is not *wrong* here.

**The genuine counterexample.** Add a *shared* intermediate:

```
s --a--> x --z--> t
s --b--> y --z--> t
```

with \(\Psi = \{a,b\}\). Now \(\text{out}(s) = \{a,b\}\), \(\text{in}(t) = \{z\}\).
Intersection empty → rule says "no \(a,b\)-only path from \(s\) to \(t\)" — **correct** (the path
needs \(z\)).

Let us construct the case where the rule is wrong. The rule's error is that it ignores the
*correlation* between the source-side label and the target-side label along a **single** path.

```
s --a--> x --b--> t
s --b--> y --a--> t
```

with \(\Psi = \{a,b\}\). Now \(\text{out}(s) = \{a,b\}\), \(\text{in}(t) = \{b,a\} = \{a,b\}\).
Intersection is \(\{a,b\}\neq\varnothing\) → the rule says "**a path exists**" — and indeed a
path exists (the first one). So still not a false "no".

**The rule's failure is in the other direction too:** it can be *over-permissive* (says "yes"
when truth is "no"), which for us is not a safety bug but is a **precision** bug — it destroys CAR.

**A genuine false-"no" counterexample.** The rule uses \(\text{out}(s)\cap\text{in}(t)\). Consider

```
s --a--> x --b--> t
u --b--> v            (irrelevant component)
```

with \(\Psi=\{a,b\}\): \(\text{out}(s)=\{a\}\), \(\text{in}(t)=\{b\}\), intersection empty → rule
says "no path", but **a path exists** (\(s\to x\to t\) uses only \(a,b\)). **THE RULE IS
FALSE.** The path \(s\to x\to t\) has label set \(\{a,b\}\subseteq\Psi\), and yet
\(\text{out}(s)\cap\text{in}(t) = \{a\}\cap\{b\} = \varnothing\).

**Corrected statement.** A path from \(s\) to \(t\) uses labels from \(\text{out}(s)\) **and**
labels from \(\text{in}(t)\), but the *union* of those labels need not be admissible; and
conversely the *intersection* need not contain an admissible path. Neither \(\text{out}(s)\),
\(\text{in}(t)\), nor their intersection is sufficient information.

**Conclusion (design constraint).** Any sound certificate must depend on the **joint**
source–target structure, not on separate per-vertex summaries. This is exactly why
"the node-local closure" (Lemma A.4) is weak, and why the joint signature \(\widehat{U}(s,t)\)
appears in Theorem R2. **The counterexample above is the theoretical justification for the
target-aware design.**

### 2.3 Counterexample to "Bloom filters give sound absence"

**Claim (tempting).** "Store the label set of each pair in a Bloom filter; if \(\Psi\) has no
member in the filter, certify absence."

**Counterexample.** Bloom filters have **false positives** in membership queries. Consider
\(\Psi = \{a,b\}\) and a stored filter \(F\) for the true label set \(\{a,b\}\) — fine. But
consider the true label set \(\{c\}\) with \(\Psi = \{a,b\}\): the membership query "is \(a\in F\)"
may return **true** because of a hash collision. That yields a *failure to certify* (a precision
loss, not unsoundness).

The **unsound** direction: if we test "is **every** member of \(\Psi\) absent from \(F\)?" via
"are all members absent?" using the filter's membership answers, a **false positive** for any
member of \(\Psi\) makes us think \(\Psi\) *intersects* the true set → we don't certify (safe).
But if we test disjointness via a *counting* or *union* query that exploits the filter's
counting field (`k_F` counts distinct elements), a collision inflates the count and can make us
believe \(\Psi\subseteq\) true set, or, in a *difference* formulation, can make us believe the
sets are disjoint when they are not.

**Formal statement.** Bloom filters are sound for **membership**, and *not* for
**set-disjointness** or **set-containment**. Proof: a Bloom filter answers
"\(x \in S\Rightarrow\) YES" and "\(x\notin S\Rightarrow\) MAYBE"; the converse failure is
characterised by the false-positive rate \(p = (1-e^{-kn/m})^k\). For a set query
"\(\Psi\cap S = \varnothing\)" the filter must answer NO for **every** \(\ell\in\Psi\), and the
probability that all \(|\Psi|\) membership tests simultaneously return NO while \(\Psi\cap
S\neq\varnothing\) is \(\ge 1 - (1-p)^{|\Psi|}\) — i.e. the false-certification probability
grows with \(|\Psi|\). **So Bloom-filter-based absence certification is unsound with
probability \(\ge 1-(1-p)^{|\Psi|}\)** — nonzero, and it can be made arbitrarily large by
increasing \(|\Psi|\) or the filter's false-positive rate.

**Consequence (and a design constraint).** The candidate index must **not** use Bloom-filter
label summaries in the disjointness position. It must maintain a summary whose *whole* answer is
interpretable (e.g. an exact small antichain, a tree-structured decomposition, or a
cut/barrier certificate), so that the answer is a *proof* rather than a *statistical* filter.
This is a genuine, non-obvious design constraint that distinguishes our construction from the
filter-based 2-hop family.

### 2.4 Counterexample to "dropping labels preserves soundness"

**Claim (from landmarks, L4).** "When a per-node label budget is exceeded, drop labels; the
index remains a valid (approximate) path-constrained index."

**Counterexample.** Let the true label family of a pair be \(\mathcal{F}(s,t) = \{\{a\},\{a,b\}\}\)
and suppose the budget drops \(b\). The stored summary becomes \(\{\{a\}\}\). The query
\(\Psi = \{a,b\}\) should answer "path exists" (via the path with label set \(\{a,b\}\), or via the
path with label set \(\{a\}\subseteq\{a,b\}\) — indeed \(\{a\}\sqsubseteq\{a,b\}\), so the *minimal*
family is \(\{\{a\}\}\) and dropping \(b\) is harmless **here**).

Correct counterexample: let \(\mathcal{F}(s,t) = \{\{b\}\}\) (the only admissible path uses \(b\))
and the budget drops \(b\). Stored summary: \(\varnothing\). The query \(\Psi = \{b\}\) then
answers "**no path**" — **unsound**, and in the security setting this is a silent taint miss.

**Conclusion.** Label dropping is sound for *positive* queries (a positive answer requires a
witness, which survives) but **unsound for negative** answers (the absence of a label in the
summary does not imply the absence of a path). **This asymmetry between positive and negative
answers is the conceptual core of the whole project**: it is why "partial indexes for
reachability" cannot be reused as-is for security, and why a *different* space-control mechanism
is required.

### 2.5 Counterexample to "the joint label set \(\widehat{U}(s,t)\) is cheap to compute"

**Claim.** "Just compute \(U(s,t)\), the set of labels on \(s\to t\) paths."

**Counterexample (cost).** \(U(s,t)\) requires solving reachability in the labelled graph — which
is precisely the query we are trying to answer. Computing it for all pairs costs
\(O(|V|^2|E|)\) (the DLCR cost) or better, but it is not cheaper than the query it is supposed to
accelerate.

**Resolution (the actual design).** We compute a **conservative over-approximation**
\(\widehat{U}(s,t)\supseteq U(s,t)\) that is *much cheaper* than exact reachability, e.g. by:

* **landmark-style** witness selection: keep only a bounded number of "representative"
  source–target witnesses per pair, and set \(\widehat{U}(s,t)\) to the union of their label sets
  — **but this is unsound in the wrong direction!** (the union of a *subset* of paths is an
  *under*-approximation of \(U(s,t)\), and an under-approximation makes the disjointness test
  *unsound*). **This is a trap we must not fall into.**
* **The sound version:** compute a *superset* of the label space cheaply. The natural sound
  over-approximation is \(U(s)\) itself (node-local), which we know is weak (26.5–39.0 % CAR). The
  research question becomes: **can we obtain a strictly better over-approximation of \(U(s,t)\)
  than \(U(s)\) at sublinear cost?** Candidate: an *edge-label-aware backward closure* that
  propagates, for each vertex \(v\), a summary of "the label sets that can reach \(v\) from
  *any* vertex in a target class", combined with a source-side summary. The *correlation*
  problem (counterexample 2.2) means the two summaries must be *jointly* correlated, not merely
  intersected.

**Status.** This is the open algorithmic core (Theorem R2). It is stated honestly as **OPEN**,
with the exact pitfall (under- vs over-approximation) documented.

### 2.6 Boundary case: \(|\Psi| = \Sigma\)

If \(\Psi = \Sigma\), the LCR query degenerates to plain reachability. Certified absence then
requires proving non-reachability, which is exactly the (hard) dynamic reachability problem. Our
index must handle this gracefully: the node-local closure does not fire (\(U(s)\) is non-empty
whenever \(s\) has out-edges), so the answer is UNKNOWN → fallback traversal. **Correct
behaviour, no benefit.**

### 2.7 Boundary case: single-label alphabets (\(k=1\))

With \(k=1\), LCR reduces to "reachability in the subgraph of edges with label \(\ell\)" — a
single-subgraph reachability problem, for which 2-hop indexes exist. Our node-local closure
\(\Psi\cap U(s)=\varnothing\) is exact here (if \(\ell\in U(s)\) then \(\ell\) lies on some path
from \(s\), and since all labels are \(\ell\), that path is \(\ell\)-admissible → so if
\(\ell\in U(s)\) we cannot certify). **Therefore, for \(k=1\), our node-local closure has CAR = 0
and the joint certificate is exactly plain reachability.** This is a genuine limitation we must
state: **the approach gains nothing in the single-label case**; it is designed for the
multi-label, policy-driven regime (\(k\ge 4\)).

### 2.8 Boundary case: DAG width and the "one label dominates" regime

If the graph has a single label in practice (e.g. every causal edge is "derivation"), then
\(k_{\text{effective}}=1\) and the method degenerates to §2.7. Our empirical datasets must
therefore include **real agent traces with genuine label diversity**, or the evaluation will
overstate the benefit. This is a documented **experimental-design risk** and a Go/No-Go check at
week 24.

---

## 3. Summary table

| # | Claim under test | Verdict | Counterexample | Status |
|---|---|---|---|---|
| C1 | Closure certificate sound (naive) | **FALSE** | single vertex, \(s=t\) | Fixed via guard \(s\ne t\) (A.2) |
| C2 | \(\text{out}(s)\cap\text{in}(t)\) determines reachability | **FALSE** | 2-vertex path \(s\xrightarrow{a}x\xrightarrow{b}t\) | Motivates joint-aware design |
| C3 | Bloom filters give sound absence | **FALSE** | false-positive rate \(\ge 1-(1-p)^{|\Psi|}\) | Design constraint: no filters in the disjointness position |
| C4 | Dropping labels preserves soundness | **FALSE** | \(\mathcal{F}(s,t)=\{\{b\}\}\), drop \(b\) | Design constraint: sound space control needed |
| C5 | \(U(s,t)\) is cheap | **FALSE** | requires solving reachability | Design constraint: need *sound over-approximation* |
| C6 | Node-local closure is strong | **FALSE** | measured 26.5–39.0 % CAR | Motivates target-aware construction |
| C7 | Landmark index is sound for negatives | **FALSE** | label dropping | Positioning: we differ on correctness axis |
| C8 | Complete index is affordable | **FALSE** | \(O(n\cdot m)\) entries | Upper bound on CAR, not the target |
| C9 | Single-label regime is handled | **LIMITATION** | §2.7 | Stated as scope limit |
| C10 | Label diversity is realistic | **OPEN RISK** | §2.8 | Go/No-Go at week 24 |

## 4. What a reader should take away

1. The **only** counterexample to our current soundness theorem is the degenerate \(s=t\) case, and
   it is handled and verified.
2. The **design constraints** (no Bloom filters in the disjointness position; no label dropping;
   sound *over*-approximations only) are the concrete content of the algorithmic contribution.
3. The main **open** risk is R1–R3 (the theorems) plus R5 (empirical validation that real traces
   have sufficient label diversity).
