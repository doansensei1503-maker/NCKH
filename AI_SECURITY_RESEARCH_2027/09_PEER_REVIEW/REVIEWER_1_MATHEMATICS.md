# Reviewer 1 — Mathematics and Theoretical Computer Science

**Role:** Red-Team reviewer, specializing in graph algorithms, indexing theory, and the
correctness of the proposed theorems.
**Verdict on the proposal:** **MAJOR REVISION** (the mathematics is promising but two central
lemmas are asserted where proofs are required, and the "novelty" of the construction needs a
sharper argument).
**Recommendation:** conditional acceptance once the revisions below are made.

---

## 1. Summary of what is being reviewed

*Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance
Graphs: An Append-Only Partial Index with Provable No-False-Negative Guarantees* (SARC / APEX).

**Claimed contributions.**
1. A formal model of *certified absence* for label-constrained reachability (LCR) queries on
   append-only provenance DAGs.
2. A new partial-index construction (APEX) with **provable no-false-negatives**, \(O(1)\) queries,
   and amortised \(O(1)\) updates.
3. A budget/CAR trade-off characterisation (claimed, Theorem R1/R2).
4. A security instantiation converting certified absence into a provable runtime skip.

---

## 2. Positive assessment

**2.1 The soundness discipline is real and unusual.** Most partial-index papers report recall
loss as a tuning knob. This proposal treats *unsoundness* as a **hard constraint** and derives
the entire design from that discipline — no Bloom filters in the disjointness position, no label
dropping, one-sided (sound) approximations only. That is a genuinely good idea and it is
**visible in the code and the proofs**, not just asserted.

**2.2 The degenerate case was found.** The \(s=t\) zero-length-path degeneracy is a real
counterexample to the naive label-closure certificate (I re-derived it: single-vertex graph,
empty edge set, \(U(s)=\varnothing\), yet \(Q(s,s,\Psi)=\texttt{true}\)). Finding it, quantifying
it (2 889 unsound triples), and fixing it with a guard is exactly the kind of stress-testing the
mathematics needs. **Theorem A.1 as stated (with the \(s\neq t\) hypothesis) is correct.**

**2.3 The amortised-update bound is a genuine contribution.** The observation that, under an
append-only model, the \(\Psi\)-frontier only *grows*, so each vertex enters each frontier at
most once and the total maintenance cost is \(O(m + nk p)\), is correct and non-trivial. It is
the right theorem for a *runtime* index, and it is the right answer to the "dynamic" part of the
title. **The appendix proof sketch is adequate.**

**2.4 The counterexample against `out(s) ∩ in(t)` is correct.** The two-edge path
\(s\xrightarrow{a}x\xrightarrow{b}t\) with \(\Psi=\{a,b\}\) refutes the rule
\(\text{out}(s)\cap\text{in}(t)=\varnothing\Rightarrow\) "no admissible path". I verified this
myself. This is the right justification for target-awareness.

**2.5 Proposition 6.3 (certified absence ⇒ sound skip) is correct** and is the right formal
statement of the applied contribution.

---

## 3. Weaknesses and required revisions

### R1.1 (MAJOR) The core construction's correctness argument is incomplete as written

The saturation certificate says: if \(C\) is \(\Psi\)-saturated at \(s\) and \(t\notin C\), then
no \(\Psi\)-admissible path \(s\to t\) exists. The proof is a two-line induction — fine. **But
the paper then relies on this certificate for the *class-sharing* optimisation**, and there the
argument is not given.

Specifically: two sources \(s_1,s_2\) are merged into one class with a shared frontier \(C\). The
certificate then proves: *no \(\Psi\)-admissible path from \(s_1\) (the representative) to \(t\)*.
But the query may be about \(s_2\)! The claim that "merging only enlarges the frontier, so the
soundness argument still applies" needs to be made precise.

**Required:** a formal statement and proof that class merging preserves soundness. The correct
statement is:

> **Lemma (class-merging soundness).** Let \(C\) be \(\Psi\)-saturated at \(s_1\) and let \(s_2\)
> be any vertex with \(\mathrm{reach}^{\Psi}_{\ge1}(s_2)\subseteq C\). Then for every
> \(t\notin C\), there is no \(\Psi\)-admissible path from \(s_2\) to \(t\).
>
> *Proof.* Suppose \(s_2=v_0\to v_1\to\cdots\to v_\ell=t\) is \(\Psi\)-admissible, \(\ell\ge1\).
> Then \(v_1\in\mathrm{reach}^{\Psi}_{\ge1}(s_2)\subseteq C\), and inductively
> \(v_{i+1}\in\mathrm{out}_\Psi(v_i)\subseteq C\), so \(t\in C\). Contradiction. ∎

Note that this requires the **containment hypothesis**
\(\mathrm{reach}^{\Psi}_{\ge1}(s_2)\subseteq C\), which is *not* automatic. In the draft it is
asserted that merging "only enlarges frontiers" — but that is the wrong direction of argument
and it is not what is needed. **Either (i) maintain the containment invariant explicitly
(and pay for verifying it), or (ii) restrict class merging to sources that are *provably*
equivalent (e.g. identical one-step neighbourhoods), and prove equivalence implies containment.**

**As it stands, the draft's justification for class sharing is invalid.** This is the single most
serious mathematical defect I have found.

### R1.2 (MAJOR) The "budget-optimal" claim is not supported by any theorem

The abstract and §1 promise a "budget/CAR trade-off characterisation". The manuscript contains:
* a *lower bound* (R1) that is **explicitly labelled as an open hypothesis**,
* an *upper bound* (R2) that is **explicitly labelled as an open hypothesis**,
* and a note that "an exact optimum is not expected".

**This is a serious mismatch between the abstract and the content.** Two options:
* **(a)** Rewrite the abstract and title to describe what is actually proved (a sound partial
  index with \(O(1)\) queries and amortised-linear updates, plus an empirical CAR measurement),
  and move the trade-off characterisation to the "open problems" section as future work; **or**
* **(b)** Prove at least a restricted instance of the trade-off theorem, e.g. under a **laminar
  label algebra** (where the admissible label sets form a tree, and the frontier test reduces to
  an ancestor test), or for a **single-policy, single-source** workload.

I recommend (b) for the "algorithmically substantive" requirement, with (a) as the fallback.

### R1.3 (MAJOR) The lower bound (Theorem R1) as stated is probably false in the stated generality

The hypothesis claims \(\Omega(n\binom{k}{\lfloor k/2\rfloor})\) entries are necessary *for a
sound index*. Two problems:

1. **Workload dependence.** The lower bound is stated for "a query workload \(\mathcal{W}\)" but
   the bound does not depend on \(\mathcal{W}\). A workload with a single query trivially needs
   \(O(1)\) space. The bound must either be worst-case over workloads (and then it must say so
   and handle the adversary) or be stated for a specific workload model (e.g. "all pairs, all
   \(\Psi\)").
2. **A counterexample to the per-pair exponential claim.** For a *fixed* pair \((s,t)\), a sound
   index need not store the full antichain: it needs only to answer the queries actually asked.
   For the worst-case workload "all pairs \(\times\) all \(\Psi\)", the count is
   \(\Omega(n^2)\) *at least*, and the \(\binom{k}{k/2}\) factor applies per pair only if the
   index must certify each pair against *every* label set. But a single per-pair *antichain*
   of size \(\binom{k}{k/2}\) already suffices — so the bound is \(\Omega(n^2\binom{k}{k/2})\)
   for the all-pairs workload, not \(\Omega(n\binom{k}{k/2})\). **The stated bound is therefore
   off by a factor of \(n\) in that regime.**

**Required:** restate the lower bound precisely with an explicit workload model, and fix the
counting argument. If the corrected bound is only \(\Omega(n^2)\) for the all-pairs workload and
\(\Omega(n)\) for the realistic workload (small source set), then the honest conclusion is
**"the lower bound is weak in our regime, which is precisely why a partial index is the right
answer"** — which is still a fine thing to say, but it must be said accurately.

### R1.4 (MAJOR) Soundness of the *fallback* is not analysed

The index returns `UNKNOWN` and the caller then performs the exact traversal. The paper is
silent on whether the *whole procedure* (index + fallback) is sound — it obviously is, but the
composition must be stated as a theorem, because the whole claim rests on it:

> **Theorem (compositional soundness).** Let \(\mathcal{I}\) be a sound index and let
> \(\texttt{brute}\) be an exact oracle. Then the procedure
> `answer(s,t,Ψ) = I.query(s,t,Ψ) if ≠ UNKNOWN else brute(s,t,Ψ)` is exact.

This is trivial but it is the theorem that the *application* section relies on, and it is absent.

### R1.5 (MODERATE) The DAG assumption is used but its role is not quantified

Several claims ("reverse-topological DP", "the frontier grows monotonically") depend on the
DAG structure. The paper should say explicitly:

* which results hold for general digraphs (e.g. the soundness theorem, the saturation
  certificate) — **answer: all of them; soundness is structural and does not need acyclicity**;
* which need acyclicity (the linear-time closure, the monotone-growth argument, the amortised
  update bound) — **answer: these three**.

This distinction strengthens the paper: the *correctness* contribution is general, only the
*performance* contribution uses the DAG.

### R1.6 (MODERATE) The relationship to Datalog / abstract interpretation is asserted, not argued

§IX of the mandate asks for a check of whether the problem reduces to Datalog, abstract
interpretation, incremental view maintenance, etc. The manuscript lists these in a table with
"framing only" entries. This is insufficient for a rigorous audience. Please add, for each:

* the precise reason the reduction does **not** hold (e.g. for Datalog: the LCR query is a
  *conjunctive query with a path pattern*; the existence of a homomorphism from a path to a
  graph is decided in polynomial time, but the *label-set* constraint is not expressible in
  plain Datalog without an explicit reachability predicate — so the index is best understood as
  a **materialised view maintenance** problem for a specific query family);
* or a genuine reduction with an explicit mapping.

### R1.7 (MINOR) Notational hygiene

* \(\mathcal{M}(f)\) is used both for "minimal elements of \(f\)" and for the antichain
  \(\mathcal{M}(u,v)\). Rename one.
* The definition of "sound" (Definition 2.3) only constrains the FALSE answer; the paper should
  also require that the TRUE answer, if given, is truthful — and note that APEX never gives TRUE
  except via the witness store.
* The paper uses "reachability", "reach", and "path existence" interchangeably. Fix one.

### R1.8 (MINOR) Citation hygiene

The claim that the landmark index "may report false negatives" is central to the paper's
positioning and is currently supported by an *abstract-level* reading of Valstar et al. (2017).
**Please obtain the full text and quote the precise sentence**, with its page/section. The
entire novelty argument leans on this, and an editor will check it. The same applies to the DLCR
complexity bound and to the TTP / NeuroTaint measurements that are quoted.

---

## 4. Questions to the authors

1. In the class-merging setting, how is the containment hypothesis
   \(\mathrm{reach}^{\Psi}_{\ge1}(s_2)\subseteq C\) maintained and verified? If it is not
   maintained, then R1.1's proof does not apply and the soundness argument has a hole.
2. Does the amortised \(O(m+nk p)\) bound survive the class-merging optimisation? Merging
   classes means one frontier must absorb the growth of several sources — does the
   "each vertex enters each frontier once" argument still hold, or does merging cause repeated
   re-scans?
3. What happens when an insertion adds a \(\Psi\)-edge from a vertex *inside* \(C\) to a vertex
   *outside* \(C\)? The worklist must then add the new vertex — but the new vertex may be
   reachable from a *different* class too, and the "each vertex enters once" accounting must not
   double count.
4. Is the frontier cap (\(\kappa_{\text{cap}}\)) a *soundness*-neutral mechanism? Yes, by
   abandonment. But is it *performance*-neutral? A cap that is hit often turns APEX into
   `BRUTE` plus overhead. How is this measured and reported?
5. Is there a lower bound on the *number of sources* that must share a frontier for the method to
   pay off? I.e. when is \(O(\kappa)\) per (source, policy) cheaper than \(O(\kappa)\) per query?

---

## 5. What would make me recommend acceptance

| # | Requirement | Priority |
|---|---|---|
| 1 | A correct proof of class-merging soundness (R1.1), or removal of class merging | **Blocking** |
| 2 | Compositional-soundness theorem for index + fallback (R1.4) | **Blocking** |
| 3 | Abstract rewritten to match what is actually proved (R1.2), **or** a restricted trade-off theorem | **Blocking** |
| 4 | Lower bound restated with an explicit workload model and a corrected counting argument (R1.3) | **Blocking** |
| 5 | Full-text verification and precise quotation of the landmark-index false-negative claim (R1.8) | **Blocking** |
| 6 | A clear statement of which results need acyclicity (R1.5) | Major |
| 7 | Rigorous Datalog / abstract-interpretation discussion (R1.6) | Major |
| 8 | Notational cleanup (R1.7) | Minor |

---

## 6. Overall assessment

**The core idea is good.** The soundness-first discipline — "we may answer UNKNOWN, but a FALSE
must be a proof" — is the right idea for a security primitive, it is unusual, and it yields a
clean, correct, and *useful* theorem set (A.1, A.2, A.3, A.5, A.6, and the amortised-update
bound). The counterexamples are correct and well chosen.

**The problems are in the gap between the claims and the proofs, not in the core.** The class-
merging argument is currently invalid; the lower bound is misstated; the abstract promises a
characterisation that is not proved. All three are fixable within the timeline.

**Recommendation: accept after major revision.** With R1.1–R1.5 addressed, this is a
publishable contribution to a Q1/Q2 venue in the indexing or security-systems area.

**Score: 5/10 (borderline accept / major revision).** As submitted I would reject for the
abstract/claims mismatch (R1.2) and the class-merging gap (R1.1).
