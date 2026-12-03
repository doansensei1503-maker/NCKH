# Mathematics Roadmap — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03
**Starting point:** "nền tảng toán học hiện chưa vững" — a software-engineering student with basic
Python. The goal is **not** to become a mathematician; it is to become a researcher who can
**state a problem precisely, prove or refute a claim, and read a CS paper's proof section
without being lost**.

---

## 0. The philosophy: learn mathematics *because it is needed this week*

The single biggest risk in a 52-week solo project is learning mathematics "in general" and never
applying it. Every item below is therefore **anchored to a week, a proof, or a piece of code**.
Nothing on this roadmap is "read a textbook chapter" for its own sake.

**Three levels of mathematical competence are enough for this project:**

| Level | What it means | Where it is needed |
|---|---|---|
| **L1 — Fluency** | Can compute with it, use the notation correctly, implement it | The label bitmasks; the closure DP; the worklist |
| **L2 — Reasoning** | Can prove simple statements about it, find the gaps in a proof | The soundness theorem; the amortised bound; the counterexamples |
| **L3 — Critique** | Can read a paper's proof, spot an unjustified step, and reformulate the result | The Red-Team review; the lower-bound restatement; the journal response |

**This project needs L2 as the floor and L3 in specific places.** The roadmap marks each item with
its target level.

---

## 1. Prerequisites (weeks 1–2) — the "hidden" mathematics

These are the assumptions almost everyone makes and almost nobody can justify. They are cheap to
learn and they are used in every proof.

| # | Topic | Level | Why it matters here |
|---|---|---|---|
| M0.1 | **Sets, subsets, powersets, the Boolean lattice \(2^\Sigma\)** | L1 | \(\Psi\subseteq\Sigma\) is the policy; \(\mathcal{M}(s,t)\) is an antichain in \(2^\Sigma\) |
| M0.2 | **Inclusion, union, intersection, difference; the De Morgan laws** | L1 | "no \(\Psi\)-label on any path" is a disjointness statement |
| M0.3 | **Partially ordered sets; chains and antichains** | L2 | The minimal-family characterisation (Prop. 3.3) |
| M0.4 | **Functions, images of sets, and the notation \(f(X)=\{f(x):x\in X\}\)** | L1 | The label-set image of a path |
| M0.5 | **Induction on natural numbers (and on path length)** | L2 | Every soundness proof in the paper |
| M0.6 | **Proof by contradiction; proof contrapositive** | L2 | The soundness theorem; the counterexamples |
| M0.7 | **Big-O, \(\Theta\), \(\Omega\); amortised analysis** | L2 | The entire complexity section |
| M0.8 | **The pigeonhole principle; counting arguments** | L2 | The exponential-size lemma; the lower bound |
| M0.9 | **Logical notation: \(\Rightarrow, \Leftrightarrow, \forall, \exists\)** | L1 | Every theorem statement |

**Exercises (week 1–2).**
1. Prove that \(2^\Sigma\) with \(\subseteq\) is a lattice, and name its meet and join.
2. Prove that the intersection of two upward-closed subsets of \(2^\Sigma\) is upward-closed.
3. Prove that the union of two upward-closed subsets need **not** be an antichain-free family —
   then find the condition under which it is.
4. Write the negation of "there exists a path from \(s\) to \(t\) whose labels are all in \(\Psi\)"
   in formal quantifier notation.
5. Prove that a DAG's transitive closure is a partial order.

---

## 2. Graph theory (weeks 1–4, then continuously)

**Target level: L2.**

| # | Topic | Key definitions to internalise | Where it is used |
|---|---|---|---|
| G1 | Directed graphs; in/out-degree; adjacency | | The provenance DAG |
| G2 | **Paths, walks, simple paths; path length** | The zero-length path convention (the degeneracy) | **Critical** — the \(s=t\) case |
| G3 | **Reachability; the transitive closure** | \(R = \{(u,v): u \leadsto v\}\) | Prop. A.5 |
| G4 | **DAGs; topological orders** | Kahn's algorithm; a topological order is a *linear extension* | The forward closure DP; the amortised bound |
| G5 | **Antichains; the width of a poset** | Sperner's theorem | The exponential family size |
| G6 | **Cuts and separators** | An \(s\)-\(t\) vertex cut; a **barrier** | The certificate is a special cut (`MATHEMATICAL_EQUIVALENCE.md` §1.3) |
| G7 | **Dominators and barriers** | Optional — the certificate's cousins | Optional reading |
| G8 | **Labelings and colourings** | The edge-label map \(\ell: E\to\Sigma\) | The policy semantics |
| G9 | **Tree decompositions; tree-cover** | Why a tree structure supports fast queries | The GRAIL/landmark lineage |
| G10 | **Dynamic graphs; the incremental model** | Insertions, deletions, monotonicity | The append-only model |

**Key results to know (with proofs where possible):**
* Every finite DAG has a topological order. *(Prove it.)*
* Reachability in a DAG is decidable in \(O(n+m)\). *(Prove it.)*
* The transitive closure of a DAG is a partial order. *(Prove it.)*
* The family of minimal label sets of an upward-closed family is an antichain. *(Prove it.)*
* The number of elements of the largest antichain of \(2^{[k]}\) is \(\binom{k}{\lfloor k/2\rfloor}\).
  *(State it; prove it only if time allows.)*

**Exercise highlight (week 2, essential).** Draw the smallest graph on which the node-local
certificate fails to certify an absence that is certifiable by a joint method. **This drawing
becomes Figure 4 of the paper.**

---

## 3. Logic and formal methods (weeks 3, 14, 23, 31)

**Target level: L2–L3.**

| # | Topic | Why |
|---|---|---|
| L1 | **Propositional logic; CNF/DNF; satisfiability** | The "the policy is a conjunction over labels" framing; the comparison with SAT |
| L2 | **First-order logic; quantifiers; the restriction to Herbrand terms** | Why the label-set constraint is **not** first-order (`MATHEMATICAL_EQUIVALENCE.md` §1.16) |
| L3 | **Datalog; least fixed-point semantics; monotone programs** | PCAS; the comparison with our monotone fixpoint |
| L4 | **Abstract interpretation: abstract domains, soundness, the collecting semantics** | **The theoretical home of our construction** |
| L5 | **Hoare logic; the weakest-precondition calculus** | Optional; for reading the Fides/PCAS papers |
| L6 | **The IFC lattice; declassification; the noninterference property** | The security framing; the scope limits |

**Exercises.**
1. Write the LCR query as a Datalog program over the reachability relation. Then show why the
   label-set constraint cannot be added without either an extended predicate or a
   \(2^k\)-fold product. *(This is the argument for §1.16 of the equivalence analysis.)*
2. Define the abstract domain \(\mathcal{D}_\Psi = \{C\subseteq V : \mathrm{out}_\Psi(C)\subseteq C\}\)
   and prove it is a complete lattice under \(\subseteq\). *(This is a genuine exercise, not a
   formality: the closure operator is the meet.)*
3. Show that our frontier computation is a sound abstract interpretation of the concrete
   reachability semantics.
4. State the semantic-dominance assumption for the monitor integration in formal notation and
   give a concrete counterexample when it fails.

---

## 4. Probability and statistics (weeks 20, 37–40)

**Target level: L1–L2** — enough to run and *report* statistics correctly, not to invent them.

| # | Topic | Where it is used |
|---|---|---|
| P1 | Random variables; expectations; variance | The run-time distributions |
| P2 | The binomial distribution | The Bloom-filter false-certification probability \(1-(1-p)^{|\Psi|}\) |
| P3 | **Sampling; the bootstrap; percentile CIs** | Every CI in the paper |
| P4 | **Hypothesis testing; p-values; the meaning of significance** | The Wilcoxon test |
| P5 | **Non-parametric tests: the Wilcoxon signed-rank and signed-rank-permutation tests** | The paired comparison of methods |
| P6 | **Multiple-comparison correction: Holm–Bonferroni** | The ablation suite |
| P7 | **Effect sizes: the rank-biserial correlation; Cliff's delta** | The "significant **and** meaningful" rule |
| P8 | **Linear regression and \(R^2\)** | The amortisation-linearity check |
| P9 | Confidence intervals; the difference between a CI and a prediction interval | The reporting discipline |

**Critical lesson to internalise (from the statistical module of a proper research-methods course):**
> A p-value is **not** the probability that the null hypothesis is true, and it is **not** a
> measure of practical importance. **Never report "significantly better" without an effect size.**

**Exercises.**
1. Compute \(P[\text{false certification}]\) for a Bloom filter with false-positive rate \(p\)
   and a policy of size \(|\Psi|\). Verify the formula against a simulation.
2. Simulate the bootstrap CI for a proportion and check the coverage over 200 repetitions.
3. By hand, compute the Wilcoxon signed-rank statistic for 6 paired observations and compare
   with a library.

---

## 5. Complexity theory (weeks 3, 11, 20, 32)

**Target level: L2.**

| # | Topic | Why |
|---|---|---|
| C1 | **Decision vs. optimisation problems; reductions** | The equivalence audit (§IX of the mandate) |
| C2 | **P, NP, NP-completeness; the Cook–Levin intuition** | Why the outer budget problem is expected to be hard |
| C3 | **The class P and the hardness of Hamiltonian path** | The reduction target for a lower bound |
| C4 | **Conditional lower bounds (SETH, ETH) and fine-grained complexity** | The dynamic-reachability lower bounds — **why a sub-quadratic complete index is hopeless** |
| C5 | **The W[1]-hierarchy** | Optional; only if the lower-bound route is pursued seriously |
| C6 | **Space complexity: the logspace reduction; the reachability space bound** | The lower-bound argument |
| C7 | **Parameterised complexity; FPT vs. XP** | Optional; the \(2^k\) family size is an XP-boundary phenomenon |
| C8 | **Fine-grained trade-offs and the amortised cost model** | The append-only model |

**Key insight to internalise:**
> **Dynamic reachability has conditional lower bounds (SETH-based) that rule out a sub-quadratic
> *complete* index in the general dynamic setting.** This is *why* the literature's partial
> indexes exist, and it is *why* our partial index with \(O(1)\) queries is not a naive attempt to
> beat an impossible bound — it is the standard, sanctioned escape route, taken with a **soundness**
> guarantee that the existing partial indexes do not offer.

**Exercises.**
1. Write the formal reduction from Hamiltonian path to dynamic reachability (or state why it
   fails for the append-only model).
2. Explain, in one paragraph, why the complete index must store \(\Omega(n^2)\) entries and what
   the complete path-label index must store instead.
3. Take the lower bound from the paper and check it against three small instances by brute force.

---

## 6. Optimisation (weeks 21, 39)

**Target level: L1–L2.**

| # | Topic | Why |
|---|---|---|
| O1 | **Linear programming; LP duality; the dual variables as certificates** | A cut certificate is dual to a flow — the min-cut relationship |
| O2 | **Integer programming; relaxation bounds** | The budget problem |
| O3 | **Combinatorial optimisation: greedy algorithms and approximation ratios** | The contrast with the budgeted-coverage literature |
| O4 | **Submodularity, diminishing returns, matroids** | To show our problem is **not** submodular (a required distinction) |
| O5 | **Laminar families and trees** | **The Fallback F2 restricted theorem** |
| O6 | **Pareto optimality and the notion of a trade-off curve** | The E2 experiment |

---

## 7. Numerical / computational considerations

**Target level: L1.**

| # | Topic | Why |
|---|---|---|
| N1 | Floating point vs. exact arithmetic; the hazards of `==` on floats | The timing measurements |
| N2 | **Bitmask arithmetic on Python ints** | The label sets — the core data structure |
| N3 | Hashing and the hash-adversary problem | The caches; the `PYTHONHASHSEED` control |
| N4 | Big-O for bitmask operations (word vs. arbitrary precision) | **Honest** complexity claims — Python's ints are arbitrary-precision, so an \(O(k)\)-word operation is \(O(k)\) machine words, not \(O(1)\) |

**N4 is important and often forgotten:** the paper's "O(1) query" claim must be qualified as
"O(1) **word operations** on a label bitmask of \(k\) bits", and the implementation must state the
actual cost. **Getting this right is worth credibility.**

---

## 8. The learning method (this is the part that matters most)

### 8.1 The rule: **"one theorem per week, proved by hand, then checked by code"**

For every theorem in the paper:
1. **State it in your own words** (no copying).
2. **Prove it by hand** on paper — a photographed/scanned page is fine.
3. **Implement a checker** in Python that either confirms it on random instances or produces a
   counterexample.
4. **Record the three artifacts** (statement, proof, checker) in the research log.

**This is the single most effective way to build the mathematical competence the project needs**,
and it produces exactly the evidence a reviewer wants.

### 8.2 The proof-reading protocol (for every paper in the literature)

When reading a proof in the DLCR, CSUR, Fides, or PACE papers:
1. Write down the **statement** in your own notation.
2. Identify the **quantifiers** — especially any implicit "for all graphs" or "for all policies".
3. Find the **step** where the argument relies on something not yet established.
4. Decide: does the paper's claim survive your scrutiny? Does it need the assumptions we lack?
5. Record the answer in the literature matrix's *Evidence* column.

**By week 16 this protocol will have made you a genuinely independent reviewer.**

### 8.3 The mathematical notes (the portfolio artefact)

Maintain `notes/mathematics/` as a **single, growing document** with one section per topic,
each containing: the definition (in your words), a worked example, the proof of one result, and
one open question. **This becomes a public artefact and a strong portfolio item** — a hiring
manager can see the depth of your understanding directly.

---

## 9. The mathematics timeline at a glance

| Weeks | Topic | Level | The deliverable |
|---|---|---|---|
| 1–2 | Prerequisites; graph theory; paths | L1–L2 | `PROBLEM_STATEMENT_v0.md`; the first counterexample drawings |
| 3 | Logic basics; complexity basics | L1 | The PICOC table; the reduction targets |
| 5 | **Abstract interpretation; monotone fixpoints** | L2 | `notes/abstract_interpretation.md`; the fixpoint engine |
| 6–7 | Induction; antichains; Sperner | L2 | Theorem A.1 proved and machine-verified; the ceiling index |
| 9–11 | 2-hop coverings; conditional lower bounds | L2–L3 | `notes/lineage.md`; `notes/dynamic_lineage.md` |
| 14 | The IFC lattice; declassification | L2 | `notes/ifc_relationship.md` |
| 15 | Reductions; the equivalence audit | L3 | `MATHEMATICAL_EQUIVALENCE.md` |
| 17–20 | The formal model; the counterexamples; the proofs | L2–L3 | `DEFINITIONS.md`; `COUNTEREXAMPLES.md`; the two theorems |
| 21 | **Laminar families; the restricted theorem** | L2–L3 | `notes/restricted_tradeoff.md` |
| 23 | The security model; semantic dominance | L2 | `notes/security_model.md` |
| 31–32 | The adversarial proof review | L3 | The proof revision log; Table 6 |
| 37–40 | Statistics; the effect sizes | L1–L2 | The results section |

---

## 10. What "good enough" looks like for this project

**The bar is not "a mathematician".** The bar is:

* ✔ Every theorem in the paper has a proof I wrote, that I can explain without notes, that a
  machine has checked on random instances, and that survives the Red-Team checklist.
* ✔ Every complexity claim is precise about the model (word operations vs. bit operations).
* ✔ Every "the literature has not shown X" claim is backed by a search scope I can describe.
* ✔ Every use of a mathematical structure (antichain, cut, lattice, fixpoint) is one I can
  define in two sentences and connect to our construction.

**That is the competence an AI Security Researcher / Algorithm Engineer needs, and it is
achievable in 52 weeks at 45 h/week.** Anyone who claims to have it in three months is either
already at a much higher starting point or is not doing the verification work.
