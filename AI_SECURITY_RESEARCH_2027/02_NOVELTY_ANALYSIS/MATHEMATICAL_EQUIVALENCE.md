# Mathematical Equivalence Analysis — SARC / APEX

**Purpose.** §IX of the mandate requires an explicit check of whether the proposed problem reduces
to any of a specified list of standard problems, and a statement of exactly what remains
unresolved if a reduction holds. This document performs that check rigorously and honestly.

**Verdict summary.** The proposed problem is **a strict special case** of *regular path queries*
and of *dynamic reachability*, and is **mathematically equivalent** to two more specialised
problems: **path-constrained reachability with a label-set constraint** (exactly DLCR's problem)
and **three-valued dynamic reachability** (a known answer discipline). It is **not** equivalent to
budgeted maximum coverage, submodular interdiction, SAT/SMT, ILP, or abstract interpretation. The
**novel content is the combination** of (i) a *sound-negative* answer discipline, (ii) the
*append-only + label-constrained* specialisation, (iii) a *space/CAR trade-off with a matching
lower bound*, and (iv) the *security instantiation*.

---

## 1. The list of candidate reductions, adjudicated

### 1.1 Shortest Path — **NOT EQUIVALENT**

**Test.** Can the LCR query be decided by a shortest-path computation?
**Finding.** The LCR query asks whether there is a path whose **label set** is contained in
\(\Psi\). This is a **regular-language reachability** condition, not a length or weight condition.
A shortest path with respect to any non-negative weight does not characterise it: the
\(\Psi\)-admissible path may be arbitrarily long.

**Formal witness.** Take \(s \xrightarrow{a} x \xrightarrow{b} z \xrightarrow{c} t\) and
\(s \xrightarrow{a} y \xrightarrow{d} t\), with \(\Psi=\{a,b,c\}\). The shortest path
(\(a,d\), length 2) is **not** \(\Psi\)-admissible; the longer path (\(a,b,c\), length 3) **is**.
Any weight function making the length-2 path shortest therefore gives the wrong answer.

**What would be equivalent.** A shortest-path computation over a state-expanded graph
\((v, L)\) where \(L\) is the set of labels used so far — i.e. the *subset-construction* product
automaton, which has \(2^k\) states per vertex. This is **not** a shortest-path algorithm in the
usual sense; it is exponential in \(k\) and is the reason the exact problem is expensive.

**Conclusion.** Not a shortest-path problem. **Unresolved part:** none — the reduction does not
apply.

---

### 1.2 Maximum Flow — **NOT EQUIVALENT**

**Test.** Can the LCR query be decided by a max-flow computation?
**Finding.** Max-flow decides *existence of a flow of value ≥ 1*, i.e. plain reachability in the
underlying graph. The LCR query restricts to \(\Psi\)-labelled edges, so it is plain reachability
**in the subgraph \(G^\Psi\)** — which *can* be decided by max-flow, but that is a tautological
reformulation, not a structural equivalence: max-flow is overkill and slower than a DFS.

**Conclusion.** No structural equivalence. The interesting structure is the *label-set
containment*, which max-flow cannot express.

---

### 1.3 Minimum Cut — **NOT EQUIVALENT**, but the *closest structural analogue*

**Test.** Is a certificate of absence a minimum cut?
**Finding — this is an important and useful observation.** Our *saturation certificate* (§2.7 of
`COMPLEXITY_ANALYSIS.md`) is a **\(\Psi\)-barrier**: a set \(C\) of vertices such that (i) every
\(\Psi\)-admissible path from \(s\) to \(t\) passes through \(C\), and (ii) every vertex of \(C\) is
\(\Psi\)-dead-ended. So **our certificate is a (not necessarily minimum) \(s\)-\(t\) cut in the
\(\Psi\)-restricted subgraph**, restricted to the special case of a *cut whose removal side is
already \(\Psi\)-closed*.

**Formally.** In \(G^\Psi\), \(Q(s,t,\Psi)=\texttt{false}\) iff there exists an \(s\)-\(t\) **vertex
cut** \(C\) with \(C \cap \{s,t\} = \varnothing\). Our certificate is a special kind of cut.

**What remains unresolved / differs.**
1. We do **not** compute a minimum cut — we compute a **\(\Psi\)-closed reachable set** \(C\)
   (the set of vertices \(\Psi\)-reachable from \(s\)), whose complement is an \(s\)-\(t\) cut in
   \(G^\Psi\) whenever \(t\notin C\). The *size* of this cut is not minimised.
2. **Minimum cut is not a lower bound for our problem**: the minimum \(s\)-\(t\) cut in \(G^\Psi\)
   may be much larger than the certificate we can produce, and our certificates are not
   parameterised by cut size.
3. Therefore the classical \(O(mn)\)-time min-cut machinery gives us **nothing** — our
   certificate is derived from a *reachability* computation, which is strictly cheaper in the
   relevant regime.

**Conclusion.** **A partial structural relationship exists** (certificates are cuts), and it is
worth stating in the paper because it explains *why* the frontier construction is the right shape.
It is **not** an equivalence, and no min-cut algorithm is inherited.

**Unresolved part:** a precise characterisation of the family of cuts our construction can
produce, versus the family of minimum cuts. **This is a candidate theorem (Theorem R4).**

---

### 1.4 Set Cover / Maximum Coverage — **NOT EQUIVALENT** (important)

**Test.** Is the "certify absence" problem a set-cover problem?
**Finding.** The *upper-bound* direction of Theorem R1 does use a covering argument, and this is
the strongest relationship in this family.

**The reduction that does hold (in one direction).** Fix a vertex \(v\) and a family of label
sets \(\{S_1,\dots,S_p\}\subseteq 2^\Sigma\). To certify that no \(S_i\) is \(\Psi\)-admissible
at \(v\) is to certify that \(v\) is *covered* by the constraint "some \(S_i\) is excluded". So
**certifying a family of absences at one vertex is a hitting-set / set-cover-style obligation.**

**Why it is not an equivalence.**
1. **The universe is not a set to be covered.** In set cover, we choose elements to cover
   requirements. Here, the *obligation* is to produce a proof, and the proof is a **structural
   property of a graph** (a closed reachable set), not a selection from a catalogue.
2. **No approximation guarantee transfers.** A \(\ln n\)-approximation for set cover tells us
   nothing about CAR, because CAR is not an approximation ratio of a covering solution.
3. **The optimisation is different.** Set cover minimises the number of chosen sets; we maximise
   CAR under a *space* budget. There is no shared objective.
4. **The hard part is the graph structure, not the combinatorial selection.** Set cover already
   gives a constant-factor approximation; the open problem is the *space/CAR trade-off in the
   graph setting*, which set cover does not address.

**Conclusion.** Not equivalent. The set-cover connection appears **only inside the lower-bound
argument** of Theorem R1, and it must be presented as an ingredient of a proof, not as an
identity of problems. **This is precisely the kind of distinction §IX of the mandate asks for,
and we state it explicitly so that no reviewer can accuse us of dressing up a set-cover
instance.**

**Unresolved part:** the exact reduction from a set-cover/hitting-set instance to a
reachability-certification instance is **not yet constructed**. It is a required ingredient for
Theorem R1 and is marked **OPEN**.

---

### 1.5 Knapsack — **NOT EQUIVALENT**

**Test.** Is the budget \(B\) a knapsack budget?
**Finding.** No. There is no per-item value/weight ratio and no additive feasibility constraint;
the "budget" in our problem is a **space bound on a data structure**, and the objective is a
coverage rate. The only superficial similarity is "optimise under a resource limit".

**Conclusion.** Not equivalent; no knapsack machinery is inherited.

---

### 1.6 SAT / SMT — **NOT EQUIVALENT** (with an important caveat)

**Test.** Can the query be encoded as an SMT formula?
**Finding — yes, it can be encoded, but encoding is not equivalence.** For a *bounded* graph, the
existential statement

\[
\exists\, P = (v_0=s,\dots,v_\ell=t):\quad \bigwedge_{i<\ell}\bigl(\mathrm{edge}(v_i,v_{i+1}) \wedge \ell(v_i,v_{i+1})\in\Psi\bigr)
\]

is a quantifier-free formula over an unrolled path of bounded length \(\ell\le n\). So:

* **For bounded instances**, an SMT solver is a *reference oracle* — and we use exactly this as
  the **differential test** in the fuzzing harness (Reviewer 2, R2.8; z3-solver 5.4.1 is
  already installed).
* **For unbounded instances**, the encoding requires quantifier alternation or an automaton
  product and is *not* an efficient decision procedure.

**Why it is not an equivalence for our purpose.** SMT solving is a **complete decision procedure
for each instance** — it gives no reusable structure, no amortised update, and no \(O(1)\) query.
Our contribution is precisely a **reusable, incrementally maintained** structure. An SMT
encoding is a *fallback*, not a solution.

**Conclusion.** Not equivalent. **But:** we adopt the SMT encoding as the **independent
verification oracle** — which is a real methodological gain, not a reduction.

---

### 1.7 Integer Linear Programming — **NOT EQUIVALENT**

**Finding.** The frontier/certificate construction is a **set-theoretic fixpoint**, not a linear
program. There is no constraint matrix and no integrality gap to analyse. The only ILP-flavoured
object is the *lower-bound* reduction target (set cover / hitting set has an ILP formulation),
which is again an ingredient of one theorem, not an identity of problems.

**Conclusion.** Not equivalent.

---

### 1.8 Stochastic Boolean Function Evaluation — **NOT EQUIVALENT** (this kills former Candidate C)

**Test.** Is the LCR query a stochastic Boolean function evaluation (SBFE) instance?
**Finding.** SBFE asks for the value of a Boolean function of *independent random* inputs.
Our query is **deterministic** and its "inputs" are not random: \(\Psi\) is a fixed label set and
the graph is fixed. There is no probability measure anywhere in our formulation.

**Why the resemblance arises (and why it is misleading).** One can write
\(Q(s,t,\Psi) = \bigvee_{P\in\mathcal{P}(s,t)} [\lambda(P)\sqsubseteq\Psi]\), a disjunction over
paths — and one might read this as a DNF. But the disjunction is over a **structured, path-
constrained** family, not over free variables, and there is no stochasticity.

**Conclusion.** **Not equivalent.** This is the formal reason former Candidate C (SBFE) is
rejected: it would be a *terminological relabelling* of a well-studied stochastic-evaluation
problem, which §IX of the mandate forbids treating as new.

---

### 1.9 Dynamic Reachability — **STRICT SPECIAL CASE** (our problem is *inside* it)

**Test.** Is LCR a special case of dynamic reachability?
**Finding — yes, and this is the cleanest relationship we have.**

Set \(\Psi = \Sigma\). Then

\[
Q(s,t,\Sigma) = \texttt{true} \iff \exists\, s\to t \text{ path} \iff \text{plain dynamic reachability}.
\]

**Therefore:** dynamic reachability \(\supseteq\) LCR \(\supseteq\) plain reachability.

**Consequences.**
1. **Our problem is at least as hard as plain dynamic reachability.** Any lower bound for dynamic
   reachability applies.
2. **The known SETH-based conditional lower bounds for dynamic reachability apply to us** —
   which is why we do **not** attempt a sub-quadratic *complete* dynamic LCR index, and why a
   *partial* index with \(O(1)\) queries and near-linear updates is the correct target. **This is
   a strategic argument that belongs in the paper's positioning.**
3. **Our contribution is the LCR-specific layer**: the label dimension, the sound-negative
   discipline, and the security instantiation.

**Unresolved part:** none — this is a clean, provable inclusion, and it is stated as such.

---

### 1.10 Regular Path Queries — **STRICT SPECIAL CASE** (and the closest standard framing)

**Test.** Is LCR an instance of RPQ?
**Finding — yes.** An RPQ asks whether there is a path from \(s\) to \(t\) whose edge-label word
belongs to a regular language \(L\). Take \(L = \Sigma_\Psi^{*}\), i.e. "any word over the
labels in \(\Psi\)". Then

\[
Q(s,t,\Psi) \iff \exists\, s\to t \text{ path with word in } \Sigma_\Psi^{*}.
\]

**This is an exact encoding, and it is the most standard framing of our problem.**

**What this implies about novelty.**
* LCR is a **known problem class**, studied under the name *path-constrained reachability* and as
  a special case of RPQ.
* DLCR (P-DLCR) is the **complete** index for it.
* The **partial** version with **sound negatives** is the open challenge recorded in the CSUR
  2025 survey §5.1.

**Therefore our novelty claim CANNOT be "we solve a new problem".** It must be:

> a new **construction with a soundness guarantee** for a known problem class, in a
> dynamically-extended, append-only specialisation, with a space/CAR trade-off and a
> security instantiation.

That is a **legitimate and publishable** claim — and it is the claim the editor's decision
requires (`FINAL_EDITOR_DECISION.md` §8).

---

### 1.11 Markov Decision Processes — **NOT EQUIVALENT**

**Finding.** No stochastic transitions, no rewards, no policies. Our query is a **deterministic**
reachability question over a labelled DAG. The only relationship is *analogy* (both admit
partial-state caching), which is not a mathematical equivalence.

---

### 1.12 Constrained Optimisation — **PARTIAL RELATIONSHIP** (the objective)

**Finding.** The *outer* problem — "choose a partial index maximising CAR subject to a space
budget" — **is** a constrained optimisation, and more specifically it has the flavour of a
**combinatorial optimisation over a lattice of index configurations**. But:
* the feasible set is not a polytope, so LP/ILP duality does not apply;
* the objective is a ratio (a coverage rate), so it is not concave;
* the constraints are combinatorial (which label sets to store).

**Conclusion.** The outer problem is a **combinatorial optimisation** but not a *convex* one, and
not equivalent to any standard tractable class. This is why Theorem R1 is stated as a
**Pareto/lower-bound** result rather than an exact optimum — an exact optimum would require
solving an NP-hard outer problem.

**Honesty requirement.** This must be stated in the paper: *we do not claim to find an optimal
index; we claim a provable instance of the trade-off plus a matching lower bound on a restricted
setting.*

---

### 1.13 Dynamic Programming — **PARTIAL RELATIONSHIP** (a tool, not an equivalence)

**Finding.** Several computations in our design are dynamic programs:
* the forward label closure \(U[v]\) (reverse-topological DP);
* the exact path-label family \(\mathcal{F}(s,t)\) (reverse-topological DP);
* the frontier growth (a monotone worklist = a fixpoint computation).

**But** dynamic programming applies to *the exact computation*, and the whole point of our
contribution is to **avoid** the exact computation. So DP is a **baseline and a tool**, not an
equivalence of the problem. **The mechanism of our contribution is a monotone fixpoint over a
closed set, which is closer to abstract interpretation than to DP.**

---

### 1.14 Abstract Interpretation — **THE MOST INTERESTING RELATIONSHIP** (a framing, not a reduction)

**Test.** Is our frontier construction an abstract interpretation?
**Finding — yes, and this is a valuable framing.**

Our construction computes a **monotone, sound over-approximation** of a semantic property:
\[
\widehat{R}_\Psi(s) = \text{ the set of vertices \(\Psi\)-reachable from } s
\]
is the concrete semantics, and the *closed* version \(C_\Psi(s)\) (which satisfies
\(\mathrm{out}_\Psi(v)\subseteq C_\Psi(s)\) for all \(v\in C_\Psi(s)\)) is an abstract domain
element that is **sound** (never under-approximates the concrete reachable set).

The classical abstract-interpretation ingredients are all present:
* a **concrete domain** \(\mathcal{P}(V)\) (subsets of vertices);
* an **abstract domain** = subsets closed under \(\Psi\)-out-edges;
* an **order** = \(\subseteq\);
* an **operator** = forward propagation of \(\Psi\)-edges;
* a **fixpoint** = the least closed set containing the \(\Psi\)-successors of \(s\);
* **soundness** = the abstract element over-approximates the concrete reachable set.

**Why this is a framing and not a reduction.**
* The **concrete semantics** of our problem (existence of a \(\Psi\)-admissible path) is not a
  standard abstract-interpretation problem; it is an RPQ.
* The abstract-interpretation machinery gives us the **propagation and fixpoint** but not the
  **partiality**: the whole point of our index is to *not* compute the exact answer for a query,
  i.e. to be **incomplete with respect to the property** while remaining sound with respect to
  the *absence* claim.
* The standard abstract-interpretation trade-off is *precision vs. cost*. Ours is *coverage
  (CAR) vs. space*, with soundness of the negative answer as a hard constraint. **Different
  trade-off, related machinery.**

**What this gives us.**
1. A **legitimate theoretical home** for the construction, which makes the paper legible to the
   verification community.
2. A **generalisation route**: the frontier domain can be enriched (e.g. to a domain over
   *label sets* rather than vertices), which is exactly how the restricted trade-off theorem
   (Fallback F2: laminar label algebra) would be proved.
3. A **vocabulary** for the paper: "soundness domain", "widening/narrowing" for the frontier cap.

**Conclusion.** **Framing, not equivalence.** The paper will use this vocabulary and will
**explicitly say** that no abstract-interpretation result is inherited. This is what Reviewer 1
asked for in R1.6.

---

### 1.15 Incremental View Maintenance — **PARTIAL RELATIONSHIP**

**Finding.** Our index is an **incrementally maintained view** of the query relation
\(\{(s,t,\Psi): Q(s,t,\Psi)=\texttt{false}\}\) under edge insertions. The relevant machinery —
**incremental view maintenance** with **anti-monotone** (deletion) or **monotone** (insertion)
dependencies — is directly applicable.

**Why it is not an equivalence.**
* The dependency of the *relation* is not simply monotone: inserting an edge can change the
  relation in both directions (new paths appear, so new absences disappear). Our *cached
  object* is monotone (the frontier only grows) but the *relation* it certifies is not.
* Standard IVM techniques assume a fixed query language and derive maintenance rules
  syntactically. We instead maintain a **summary** (the frontier) from which a *proof* is
  derived, which is a stronger requirement than maintaining the relation itself.

**Conclusion.** Partial relationship; the machinery informs the worklist design but is not
inherited as a theorem.

---

### 1.16 Datalog — **PARTIAL RELATIONSHIP** (and a real expressiveness limit)

**Finding.** Our reachability relation is **transitively closed** and thus definable in Datalog
(`reach(X,Y) :- edge(X,Y).  reach(X,Z) :- reach(X,Y), edge(Y,Z).`). A policy query over the
provenance graph (as in PCAS) is likewise a Datalog-style monotone query.

**Why it is not an equivalence — and this is a substantive point.**
* **The label-set constraint is not first-order.** The condition \(\lambda(P)\sqsubseteq\Psi\)
  quantifies over the *set* of labels on the path. Expressing "there exists a path whose label
  set is contained in \(\Psi\)" in plain Datalog requires either
  (i) a **reachability predicate with an annotation** (i.e. an extension beyond first-order
  Datalog), or
  (ii) the **subset-construction product**: a relation over \((v, L)\) with \(L\subseteq\Sigma\),
  which has \(2^k\) times more facts.
* This is exactly why our index is best understood as a **materialised view** of a query family
  that plain Datalog cannot express compactly.

**Conclusion.** Partial relationship, with a clear expressiveness argument. **This is the answer
to Reviewer 1's R1.6 for the Datalog row.**

---

### 1.17 Submodular Optimisation — **NOT EQUIVALENT**

**Finding.** No submodularity, no diminishing returns, no nested/laminar structure is used or
required. The class of admissible label sets \(\mathcal{E}(s,t)\) is upward-closed in the
Boolean lattice, but **upward-closedness is not submodularity** and the antichain structure of
\(\mathcal{M}(s,t)\) is *not* a submodular function. The coverage function "fraction of absent
queries certified" is a **ratio** over a set of queries, and is not submodular in the budget.

**Conclusion.** Not equivalent. (This is the formal reason former Candidate B / D are rejected:
budgeted coverage *is* the submodular setting, and our problem is not.)

---

### 1.18 Neural-Network Verification Problems — **NOT EQUIVALENT**

**Finding.** No network, no perturbation, no certification method (CROWN/DeepZ, abstract
interpretation over ReLU regions, etc.). The only connection is *methodological*: the
certification discipline (a proof object that is checked independently of the model) and the
"certified robustness ≠ security" lesson (P-CERTROB), which motivates our insistence that a
*certificate* must be checked against a *semantics* — hence Reviewer 3's semantic-dominance
requirement.

---

## 2. The reduction map (summary)

| Standard problem | Relationship | Inherited? |
|---|---|---|
| Shortest path | Not equivalent | ✘ |
| Maximum flow | Not equivalent | ✘ |
| **Minimum cut** | **Certificate is a special \(s\)-\(t\) cut in \(G^\Psi\)** | **Partially — informs the construction shape** |
| Set cover / max coverage | Not equivalent (appears only inside the R1 lower-bound argument) | ✘ |
| Knapsack | Not equivalent | ✘ |
| SAT / SMT | Not equivalent (but usable as an independent oracle) | ✘ (used as a tool) |
| ILP | Not equivalent | ✘ |
| Stochastic Boolean function evaluation | Not equivalent | ✘ |
| **Dynamic reachability** | **Strict special case (\(\Psi=\Sigma\))** | **Conditional lower bounds apply** |
| **Regular path queries** | **Strict special case (\(L=\Sigma_\Psi^{*}\))** | **The standard framing; the problem class is known** |
| MDP | Not equivalent | ✘ |
| Constrained optimisation | Partial (the outer problem is combinatorial optimisation) | Framing only |
| Dynamic programming | Partial (tool / baseline) | Tool |
| **Abstract interpretation** | **Partial — the construction is a sound monotone fixpoint over a closed-set domain** | **Framing + generalisation route** |
| Incremental view maintenance | Partial (the index is an incrementally maintained view) | Informs the worklist design |
| **Datalog** | **Partial — the relation is transitive-closed, but the label-set constraint is not first-order** | **Explains why an index is needed** |
| Submodular optimisation | Not equivalent | ✘ |
| NN verification | Not equivalent | ✘ |

---

## 3. What the analysis proves about the novelty claim

### 3.1 The claim we **cannot** make

> ✗ "We introduce a new problem."
> ✗ "We solve path-constrained reachability for the first time."
> ✗ "We are the first to use an 'unknown' answer."
> ✗ "Our problem is a new covering problem."

### 3.2 The claim we **can** make, precisely

> **To the best of our knowledge, based on the literature reviewed**, we are the first to study
> **sound certified absence** for label-constrained reachability queries on **append-only**
> provenance graphs; to give a **partial-index construction whose negative answers are provably
> true** while retaining **\(O(1)\) certified queries** and **amortised \(O(1)\) per-insertion
> maintenance**; to give a **space-versus-coverage trade-off characterisation with a matching
> lower bound** (in a restricted setting); and to instantiate the resulting certificate as a
> **provable skip condition** for runtime information-flow monitoring of AI agents, where the
> prior art uses a **heuristic** cost rule.

### 3.3 The four components of the claim, each with its own evidence

| # | Component | Evidence |
|---|---|---|
| 1 | *Sound certified absence* as a distinct guarantee, distinct from "partial index" | CSUR §5.1 open challenge; landmark index's unsound negatives (P-LANDMARK); our Theorems A.1–A.3, A.5, A.6 with machine verification |
| 2 | *Append-only + label-constrained* specialisation | PACE Definition 1 (FULL); SEA 2025 (FULL, plain reachability only); DLCR (FULL, complete and static) |
| 3 | *Space/coverage trade-off with lower bound* | **Our own contribution — currently OPEN (Theorems R1, R2).** This is the weakest part of the claim and must be downgraded to "restricted instance" or to future work. |
| 4 | *Security instantiation* | NeuroTaint's heuristic cost rule (FULL); PACE path search without an index (FULL); TTP traversal without an index (META); Fides sound-but-imprecise (FULL); our Proposition 6.3 |

**Honest assessment:** components 1, 2 and 4 are supported by the evidence we have verified.
**Component 3 is not yet proved** — and the editor's decision (M2, M3) makes fixing this a
blocking condition.

---

## 4. The residual risk register

| Risk | Severity | Mitigation |
|---|---|---|
| A reviewer argues "the landscape index already gives you sound negatives if you set \(L=\infty\)" | **Medium** | With \(L=\infty\) the space becomes \(O(n^2\cdot 2^k)\) — i.e. the exact index. **This is the correct rebuttal**: soundness without space cost is exactly the complete index. Our claim is the *trade-off*. |
| A reviewer argues "the CSUR challenge is broader and you solve a special case" | **Medium** | Accept it: state that we address a **restricted regime** (append-only, agent provenance, security instantiation) and present the general case as open. |
| A reviewer argues "this is just Datalog/abstract interpretation with extra steps" | **Medium** | Answer with §1.14 and §1.16: the label-set constraint is not first-order, and the novelty is in the *sound-partial* answer discipline, not the propagation mechanism. |
| A reviewer argues "the class-merging optimisation breaks soundness" | **High** | **Already identified by Reviewer 1 (R1.1).** Must be fixed before submission (mandatory condition M1). |
| A reviewer argues "the lower bound is wrong" | **High** | **Already identified (R1.3).** Restate with a workload model (mandatory condition M3). |
| A reviewer argues "this is a re-branding of the landmark index" | **High** | Answer with the **correctness axis** and a **Pareto**, not a domination, claim. Obtain the landmark full text (M11). |
| A reviewer argues "the benchmark is too favourable" | **Medium** | Report the uniform workload as primary (S4); add the `MEMO` baseline (S6). |
