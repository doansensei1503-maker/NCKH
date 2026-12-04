# MATHEMATICS REVIEW — Phase 16 (Independent Adversarial Review)

**Reviewer role:** Professor of Theoretical Computer Science, acting as a hostile
referee for the mathematical content of SARC/APEX.
**Date:** 2026-12-04
**Scope of this review:** the mathematical framework, the proposed semantics, the
proposed theorems, and the proof obligations. **Not** the literature coverage
(see `NOVELTY_REVIEW.md`) and **not** the implementation.

**Overall verdict: the mathematical content is a *research programme*, not a
proof.** Nothing in the workspace has been proved. Below, every mathematical
object is graded.

---

## 1. Grading scheme

| Grade | Meaning |
|---|---|
| **M-SOUND** | Mathematically sound as stated, with a complete argument available. |
| **M-WEAK** | Plausible but with an unstated assumption or a gap that a referee would flag. |
| **M-UNPROVED** | Asserted without a proof. Not wrong — *unsubstantiated*. |
| **M-IMPRECISE** | Stated in a form that is not a mathematical claim. |
| **M-INCORRECT** | False as stated. |
| **M-UNDEFINED** | The object is not defined well enough to be a claim. |

---

## 2. Audit of the proposed semantics

### 2.1 The three-valued semantics

> `true` ⟺ ∃ path satisfying the policy; `false` ⟺ ¬∃ such path (certified);
> `unknown` ⟺ neither established.

**Grade: M-SOUND (with two caveats).**

The definition is correct and standard in shape — it is the bounded-visit /
partial-answer semantics that Fagin et al. (PODS 2012) and Chen & Singh (TODS
2021) work with. The **soundness condition** is the right formalisation of
"no false negatives":

\[
\text{Sound}(I) \iff \forall q,\; I(q) = \mathsf{false} \;\Longrightarrow\; \neg\exists \text{ path } s \mathrel{\substack{\xrightarrow{\ \lambda\ }\\ \mathcal{P}}} t
\]

**Caveat 1 — "certified" is not yet a mathematical object.** The word
"certified" appears in the framing but no certificate is specified: no object,
no format, no size, no verifier. A referee will ask "certified by what, and at
what cost?". GAP-09 identifies this. **Recommendation:** define a certificate
as a concrete finite object (e.g. a derivation in a fixed proof system) and
state its size, or drop the word "certificate" and use "certified absence"
only as a *property*.

**Caveat 2 — the semantics is not monotone under the policy lattice unless the
policy lattice is fixed.** If \(P \subseteq P'\), then any path satisfying
\(P\) satisfies \(P'\) (for the conjunctive family, read "satisfies" as
"contains"). A correct formalisation must state whether the policy is
*upward*- or *downward*-closed and prove the corresponding monotonicity, because
the whole antichain/index design depends on it. **Recommendation:** fix the
policy lattice explicitly, in the preliminaries, before anything else.

### 2.2 The label-language families

Monotone / conjunctive / regular. **Grade: M-WEAK.**

The three families are a reasonable stratification, but as written they are
overlapping and not obviously exhaustive or mutually exclusive:

- A *monotone* policy \(\mathcal{P} \subseteq 2^{\mathcal{L}}\) closed under
  union, with "path satisfies iff its label set is a **superset** of some
  \(P \in \mathcal{P}\)" — this is a *conjunctive* requirement expressed as a
  disjunction over requirements.
- A *conjunctive* policy requires **every** label in \(R\) to appear — this is
  the case \(|\mathcal{P}| = 1\).
- **Regular** policies need an automaton over the *sequence*, which is
  strictly more expressive and breaks the set-based characterisation the index
  design relies on.

**Recommendation.** Define the families **precisely** and state the inclusion
relations. As written, "monotone" and "conjunctive" overlap confusingly and a
referee will not be able to evaluate H2 ("the sound-partial regime exists for
monotone languages and fails for free-group languages") without this.

### 2.3 The append-only model

**Grade: M-SOUND.**

\(V_t \subseteq V_{t+1}\), \(E_t \subseteq E_{t+1}\), with a topological
insertion order, is the right model for provenance and matches PACE's
append-only provenance graph and SEA 2025's append-only DAG assumption.

**Caveat.** The claim that "an execution step cannot be un-executed" is a
*design* argument, not a mathematical one, and it holds only for the
append-only *audit* semantics. Real agent systems do retract tool calls, and
an audit log with retractions is no longer a DAG. **Recommendation:** state
the model as an assumption (it already is — A1) and note that retraction
requires insert-and-delete machinery (DLCR's), which is a *scope limitation*,
not a solved problem.

---

## 3. Audit of the proposed results

| # | Result | Grade | Referee's assessment |
|---|---|---|---|
| **T1** | Soundness theorem | **M-UNPROVED** | The central result. No proof exists. The framework's §11 sketch shows *where* the soundness must come from (antichain normalisation preserves the superset property; the epoch check handles staleness) — but a sketch of the mechanism is not a proof. **A referee cannot even begin to referee it without the statement.** |
| **T2** | Space characterisation | **M-UNPROVED** | \(O(|V|\cdot f(|\mathcal{P}|))\) with \(f\) unspecified. As stated this is not a theorem; it is a schema. It becomes a theorem only when \(f\) is given a concrete form and the claim is about *this* index. |
| **T3** | Lower bound | **M-UNPROVED** | The hardest object. A lower bound for a *class* of indexes needs: (a) a precise computation model (cell-probe? RAM? bit complexity?), (b) a precisely specified adversary, (c) an explicit family of hard instances. None of these is given. **As written, T3 cannot be evaluated.** |
| **T4** | Amortised update bound | **M-UNPROVED** | Needs an amortisation framework (Henzinger–Kaplan or a potential argument) and a potential function. Neither is given. |
| **T5** | Maximality of the three-valued semantics | **M-UNPROVED** | "Maximal" must be defined: maximal under what order, with respect to what class of indexes, for what language family? Without a formal order, the claim is empty. |

**Net: 0 of 5 proposed results are currently mathematics.** They are *research
objectives* stated in theorem-shaped language. The audit's prohibition on
"tuyên bố định lý đã được chứng minh nếu chưa có chứng minh hợp lệ" is
therefore binding here, and the `FINAL_RESEARCH_FRAMEWORK.md` §10 table marks
all five as PROPOSED, which is correct.

---

## 4. Audit of the hypotheses

| # | Hypothesis | Grade | Assessment |
|---|---|---|---|
| **H1** | A partial, sound-negative index exists for append-only labelled DAGs, sub-quadratic for at least one label language | **M-UNPROVED** but *well-posed* | The right kind of hypothesis. **"At least one non-trivial label language" is a weakness** — it is close to vacuous if "non-trivial" is not formalised. **Recommendation:** specify the family (e.g. "for every conjunctive policy over a label alphabet of size \(\sigma\)") and state the space bound explicitly. |
| **H2** | The sound-partial regime exists for monotone/conjunctive languages and fails for languages admitting a free group | **M-UNPROVED**, but *the best-posed hypothesis in the set* | This is a sharp, falsifiable, boundary statement and it has a genuine mathematical precedent (the context-free-reachability dichotomy: CFL reachability is in P, but the general case is NL-complete and undecidable variants exist). **Recommendation:** make this the paper's headline. It is the hypothesis with the best chance of being true *and* provable in the budget. |
| **H3** | There is a family of dynamic labelled DAGs on which no sound-partial sub-quadratic index exists | **M-UNPROVED** | A negative result — publishable on its own. But as noted under T3, it needs a computation model and an explicit hard family. |
| **H4** | Amortised \(O(1)\) per insertion with a sound-negative partial index | **M-WEAK** | The \(O(1)\) is suspicious for a *partial* index: SEA 2025 achieves \(O(1)\) queries with a *complete* index whose update is amortised by the chain decomposition. For a partial index, the per-insertion work is at least the join over all parents' antichains, which is not obviously \(O(1)\). **Referee's view: the claim is probably false as stated.** Amortise over a *sequence* of insertions rather than per-insertion, and state the potential function. |
| **H5** | The three-valued semantics is maximal | **M-IMPRECISE** | "Maximal" is undefined. What is the partial order? Under what fixed model? **Recommendation:** drop H5 or formalise it as: *"there is no sound-partial index computable in the same asymptotic class under a four-valued semantics with a weaker soundness guarantee."* |

**Referee's summary on the hypotheses: H2 is the strongest; H4 is probably
false as stated; H5 is not yet a mathematical claim.**

---

## 5. The three soundness defects — mathematical assessment

### F-01 — Stale frontier

**Grade: M-INCORRECT (as an algorithm).** A frontier computed at epoch \(t\)
used to answer at epoch \(t' > t\) can miss nodes inserted in between. Any
proof that omits the epoch/freshness predicate is therefore invalid.

**What a correct statement needs.** Let \(S[v]\) be computed at epoch
\(\tau(v)\). For a verdict `FALSE` at \(s\), the algorithm must certify that no
node inserted after \(\tau(s)\) can extend the reachable set of \(s\) under the
policy. This is a *non-trivial* condition — it depends on the label policy,
because a newly inserted node might create a *new satisfying path* even though
it does not create a new reachable pair. **The freshness predicate is not
merely "no insertions since"; it must be policy-relative.** This is the
sharpest mathematical point in the whole project and the framework does not
state it.

**Recommendation.** Make the freshness predicate an explicit, named, testable
object, and prove that it is *sound* and *checkable in \(O(1)\)*.

### F-02 — Class merging under-approximation

**Grade: M-INCORRECT (as an algorithm).** If two antichain elements are merged
into a class and the class representative is a *subset* of the true label set,
the summary stops being a superset, and the soundness condition is broken.
The fix — keeping only **maximal** elements — restores the superset property
but changes the space behaviour.

**Referee's note.** This defect and F-01 together are the *whole* difficulty of
the project, expressed concretely. **The framing document should say this.**
Presenting F-01/F-02/F-03 as "bugs to fix" undersells the project: they are
the research content.

### F-03 — Stale closure

**Grade: M-INCORRECT (as an algorithm).** Same root cause as F-01, different
manifestation: the transitive closure is not refreshed for new insertions.

**Recommendation.** Merge F-01 and F-03 into a single **epoch-freshness
theorem**, which is then the actual statement of T1.

---

## 6. The design principle — mathematical assessment

> *"Soundness of a negative answer requires storing a superset of the reachable
> structure."*

**Grade: M-SOUND as a principle, but incomplete as an argument.**

The principle is correct and it is the classical sound-over-approximation
argument from abstract interpretation. But stating it in this form does **not**
establish that a *partial* (i.e. sub-quadratic) superset representation exists.
The gap in the reasoning is exactly GAP-02/GAP-08: a superset of the reachable
set may be much larger than the reachable set, and quantifying that blow-up is
the problem.

**Referee's note.** The framework's §9.4 presents this as if the mechanism were
available and only the engineering remained. **That is the single most
misleading passage in the framework**, and it should be corrected. The correct
statement is:

> Storing a superset makes negative certification *possible in principle*.
> Whether a superset representation that is simultaneously *partial* (sub-
> quadratic) exists for the label-constrained setting is precisely the open
> question (GAP-01) and precisely hypothesis H1/H3.

**Recommendation: fix this passage.** It currently claims more than the
literature supports.

---

## 7. The lower bound — feasibility assessment

**Referee's honest assessment: T3 is unlikely to be completed by one author in
26 weeks.**

A lower bound needs:
1. a computation model (the workspace does not pick one);
2. an adversary and a distribution;
3. a hard-instance family that is *dynamic* and *labelled* (dynamism makes
   lower bounds harder, not easier — there are far fewer dynamic lower bounds
   in the literature);
4. a proof that the lower bound applies to *the class of sound-partial
   indexes*, not to one algorithm.

The literature has *dynamic* lower bounds (e.g. for dynamic connectivity) but
none for dynamic reachability indexing in the label-constrained setting that
the audit found. That is because such results are hard.

**Referee's recommendation.** Two viable framings:

- **(a) Make the characterisation the contribution.** H2/H3 framed as "we
  characterise the label-complexity threshold at which sound-partial indexes
  exist". This needs *upper and lower* bounds of a specific, tractable kind,
  not a full lower-bound theory.
- **(b) Drop T3** and substitute a **trade-off theorem**: for any sound-partial
  index in this class, either the space is \(\Omega(n^2)\) **or** the query time
  is \(\Omega(n)\) on some instance — a weaker statement that is often
  provable.

**This is the basis for the audit's D-C pivot being ranked as competitive with
D-A.** The mathematics here is the binding constraint on the whole project.

---

## 8. Verdict

| Item | Grade |
|---|---|
| The three-valued semantics | **M-SOUND** (2 caveats) |
| The label-language families | **M-WEAK** |
| The append-only model | **M-SOUND** |
| T1 (soundness) | **M-UNPROVED** |
| T2 (space) | **M-UNPROVED** (schema only) |
| T3 (lower bound) | **M-UNPROVED** + likely infeasible in budget |
| T4 (amortisation) | **M-WEAK**; H4 probably false as stated |
| T5 (maximality) | **M-IMPRECISE** |
| H1 | **M-UNPROVED**, near-vacuous as worded |
| H2 | **M-UNPROVED**, best-posed |
| H3 | **M-UNPROVED** |
| H4 | **M-WEAK**, probably false as stated |
| H5 | **M-IMPRECISE** |
| F-01 / F-02 / F-03 | **M-INCORRECT** as algorithms; they *are* the research content |
| The design principle | **M-SOUND but incomplete** — overclaims in §9.4 |

**Mathematical verdict: NOT READY.** No theorem is proved; two of five results
are not yet well-formed statements; one hypothesis is probably false as stated;
and the framework's §9.4 overclaims what the over-approximation principle
delivers.

**This is not a criticism of the project.** It is the expected state of a
project at the foundation stage, and the audit's absolute prohibition on
claiming unproved theorems is exactly what keeps this honest. The mathematics
becomes viable if and only if (a) the policy lattice is fixed, (b) the freshness
predicate is formalised, (c) H2 is promoted to the headline, and (d) T3 is
replaced by a trade-off theorem.

---

## 9. Required corrections — checklist

1. **Fix the policy lattice** (monotone vs. conjunctive vs. regular) and prove
   the monotonicity the index relies on. *(§2.1, §2.2)*
2. **Define the certificate object** or drop the term. *(§2.1)*
3. **Formalise the epoch-freshness predicate** as policy-relative, prove it
   sound, and merge F-01/F-03 into it. *(§5)*
4. **Correct §9.4** — state that over-approximation makes certification
   *possible*, not that it makes a partial index *exist*. *(§6)*
5. **Promote H2** to the headline hypothesis; formalise "non-trivial label
   language" in H1. *(§4)*
6. **Reformulate H4** as amortised-over-a-sequence with a stated potential;
   expect to weaken the \(O(1)\). *(§4)*
7. **Replace or drop T3** in favour of a trade-off theorem or a label-complexity
   characterisation. *(§7)*
8. **Give T2 a concrete \(f\)** and state the computation model for T3 (bit
   complexity vs. words).
9. **State the graph-size regime** explicitly in every theorem — the
   interesting claims are asymptotic, and asymptotic claims without a regime
   are not claims.
