# FINAL RESEARCH FRAMEWORK — Phase 14

**Status of everything in this document:** *proposed*. Nothing here is a proven
result, a completed contribution, or a validated implementation. The audit's
constraints forbid presenting proposals as achievements, and this document
follows that rule literally: every contribution is written as an intended
contribution, every theorem as an intended theorem.

**Audit:** 2026-12-04 · **Verdict:** CONDITIONAL GO (see
`GO_NO_GO_DECISION.md`).

---

## 1–2. Research field and domain

**Field:** Computer Science.
**Domains:** Graph Algorithms; Information Flow Control; AI Agent Security.

**Positioning.** The project sits at the seam of three established communities.
That seam is the opportunity *and* the risk: the algorithmic contribution is
judged by graph-algorithm reviewers, the security contribution by security
reviewers, and the applied framing by systems reviewers. The research design
below commits to a **primary venue** (decided in Week 1, see
`../08_RESEARCH_DIRECTIONS/RECOMMENDED_DIRECTION.md` §7) precisely because a
paper judged by all three benches at once fails all three.

---

## 3–4. Research problem and motivation

**Problem.** Given a dynamically-growing, edge-labelled causal provenance DAG
of AI-agent executions, answer policy-constrained reachability queries —
"does a flow satisfying this policy connect these two steps?" — and do so with a
guarantee that a negative answer is *certified* rather than merely probable.

**Why negative answers are the interesting case.** The CSUR 2025 survey (§5.1,
full text read) states the reason explicitly: the reachability ratio in real
graphs is very low, so *"most queries are likely to return False."* An index
that only certifies positives therefore does almost no work on the common case.
The valuable primitive is a **certified negative**: an answer that says "no
policy-violating flow exists" and can be trusted without re-running the flow
analysis.

**Why this is hard.** Standard reachability indexes trade soundness for space.
Tree-cover indexes (GRAIL, PVLDB 2010) can produce **false negatives** — they
say "no path" when one exists — so their negatives prove nothing. Landmark
Indexing (SIGMOD 2017) inverts the failure mode and produces **false positives**
instead, so it can certify a *positive* but not a *negative*. DLCR (PVLDB 2022)
is exact and dynamic and label-constrained, but it is a **complete** index
costing \(O(|V|\cdot|E|)\) space. No index in the 900-paper screened corpus
combines **partiality**, **dynamism**, **label constraints**, and **certified
negatives**.

---

## 5. Research gap

**GAP-01 (primary).** No index exists that is simultaneously partial, dynamic,
label-constrained, and sound-negative.

**Corroboration.** The ACM Computing Surveys 2025 survey (§5.1) states the gap
twice, independently and in the field's own voice:

> *"Designing partial indexes without false negatives for dynamic graphs remains
> an open challenge."*

> *"For path-constrained reachability queries, designing partial indexes without
> false negatives for dynamic graphs remains an open challenge."*

**Supporting gaps.** GAP-02 (no space lower bound), GAP-03 (no amortised
maintenance for this combination), GAP-06 (no standard metric), GAP-07 (no
differential certification harness), GAP-09 (no formal three-valued semantics for
LCR).

---

## 6–7. Research objectives and questions

### Objectives

| # | Objective | Type |
|---|---|---|
| **O1** | Formalise three-valued, sound-negative semantics for dynamic label-constrained reachability | Theoretical |
| **O2** | Design a partial index that certifies negatives on an append-only labelled provenance DAG, and prove its soundness | Theoretical + algorithmic |
| **O3** | Derive the space–time characterisation and a lower bound for the sound-partial regime | Theoretical |
| **O4** | Establish amortised update cost under append-only insertion | Algorithmic |
| **O5** | Build a differential certification harness and use it to validate the implementation | Empirical / methodological |
| **O6** | Evaluate CAR, soundness rate, and break-even against DLCR, SEA 2025, Landmark, DAGGER, DBL | Empirical |
| **O7** | Instantiate on agent provenance graphs | Applied |

### Research questions

- **RQ1.** What semantics admits an index that certifies negatives while
  remaining partial under label constraints?
- **RQ2.** How large must such an index be? (space lower bound)
- **RQ3.** Can its maintenance be amortised under append-only insertion, and at
  what per-insertion cost?
- **RQ4.** What is the certified-absence rate achievable in practice, and how
  does it compare to brute-force traversal in total cost?
- **RQ5.** Does the soundness property survive the label product — i.e. does the
  small-reachable-set property that makes BFL viable persist when reachable sets
  become families indexed by label set?

**RQ5 is the one that can kill the project.** It is deliberately a research
question and not an assumption.

---

## 8. Research hypotheses

All are **hypotheses**; none is a theorem. The workspace's
`THEOREM_CANDIDATES.md` R1–R5 are the starting material.

| ID | Hypothesis | Status |
|---|---|---|
| **H1** | There exists a partial index \(I\) on an append-only labelled DAG such that (i) every `FALSE` answer from \(I\) is correct, and (ii) for every **conjunctive** policy over a label alphabet of size \(\sigma\), the space is \(O(|V| \cdot f(\sigma,k))\) for some \(f\) sub-quadratic in \(|V|\). | HYPOTHESIS — *corrected per B-9; the original wording ("at least one non-trivial label language") was near-vacuous* |
| **H2** | The sound-partial regime is *non-empty but narrow*: it exists for conjunctive and monotone policies and fails for regular policies whose automaton can encode a free group. | HYPOTHESIS — **the best-posed hypothesis in the set** (mathematics review) |
| **H3** | There is a family of dynamic labelled DAGs on which no sound-partial index with sub-quadratic space exists. | HYPOTHESIS — if true, this is a publishable negative result on its own |
| **H4** | Amortised over an insertion *sequence* with a stated potential function, a sound-negative partial index admits a bounded total maintenance cost under append-only insertion. | HYPOTHESIS — *corrected per M-2: the per-insertion \(O(1)\) form was probably false* |
| **H5** | There is no sound-partial index computable in the same asymptotic class under a four-valued semantics with a weaker soundness guarantee — i.e. the three-valued semantics is maximal for this class. | HYPOTHESIS — *corrected per M-3: "maximal" was undefined* |

---

## 9. Mathematical framework

### 9.1 Graph model

Let \(G_t = (V_t, E_t, \lambda_t)\) be a DAG at time \(t\), where:

- \(V_t\) is the set of provenance nodes (agent steps);
- \(E_t \subseteq V_t \times V_t\) is the causal dependency relation, with
  \(u \to v\) meaning "v's execution causally depends on u";
- \(\lambda_t : E_t \to \mathcal{L}\) assigns each edge a label from a finite
  alphabet \(\mathcal{L}\) (data-flow type, tool category, trust level, …);
- \(V_t \subseteq V_{t+1}\) and \(E_t \subseteq E_{t+1}\): **append-only**.

Append-only is the natural model for agent provenance: an execution step cannot
be un-executed, and rewriting history would break auditability.

### 9.2 Label languages

**Correction B-9 (applied after the Phase 16 review panel).** The families
below were previously overlapping and informal, which made H1 near-vacuous and
H2 unevaluable. They are now stated precisely, with their inclusion relations.
The policy is a set \(\mathcal{P} \subseteq 2^{\mathcal{L}}\) of *required
label sets*; a path with label set \(L\) **satisfies** \(\mathcal{P}\) iff
\(\exists P \in \mathcal{P}\) with \(P \subseteq L\).

| Family | Definition | Closure | Example |
|---|---|---|---|
| **Singletons** | \(\mathcal{P} = \{\{l_1\},\dots,\{l_k\}\}\) — each required label must appear | minimal | "flow must include a `pii` edge and an `untrusted` edge" |
| **Conjunctive** | \(\mathcal{P} = \{\{l_1,\dots,l_k\}\}\) — one required set, all of whose labels must appear | \(|\mathcal{P}|=1\) | "flow must carry both `pii` and `credential`" |
| **Monotone** | \(\mathcal{P}\) closed under **union**: \(P,Q\in\mathcal{P} \Rightarrow P\cup Q\in\mathcal{P}\) | under union | "flow must include at least one `untrusted` edge *or* at least one `pii` edge" |
| **Regular** | satisfaction defined by a regular automaton \(\mathcal{A}\) over the label **sequence** | — | "flow must match `tool.login → tool.pay → tool.read`" |

**Inclusion relations.** `Singleton` ⊂ `Conjunctive` ⊂ `Monotone` (both
closed under union). `Regular` is **not** contained in any of them and is
strictly more expressive: it constrains the *order* of labels, which the
set-based characterisation the index relies on cannot express.

**The monotonicity the index relies on.** For any policy \(\mathcal{P}\), if
\(P \subseteq Q\) then every path satisfying \(Q\) also satisfies \(P\) — the
satisfying-path set is **downward-closed in the label set**. Equivalently,
the satisfaction predicate is **monotone in the label set**. This is the
property that makes the antichain representation sound: an antichain of
*maximal* admissible label sets determines the set of all satisfying paths.

**Why this matters for the policy-change requirement.** Under a *different*
policy \(\mathcal{P}'\), the projection \(\text{project}(S, \mathcal{P}')\) is a
different antichain — so the index must retain the label *sets*, not a
per-policy verdict. This is the technical reason the policy-drift threat is
handled by design.

**Label-alphabet size \(\sigma = |\mathcal{L}|\)** is a second, independent
parameter of the space bound, and — like the policy family — it must be stated
in every theorem.

**H1 formalisation.** As originally worded ("at least one non-trivial label
language") H1 was near-vacuous. **Corrected form:**

> There exists a partial index \(I\) on append-only labelled DAGs such that
> (i) every `FALSE` answer from \(I\) is correct; (ii) for every
> **conjunctive** policy over a label alphabet of size \(\sigma\), the space is
> \(O(|V| \cdot f(\sigma, k))\) for some \(f\) sub-quadratic in \(|V|\).

**H2 is now evaluable:** *"the sound-partial regime exists for conjunctive and
monotone policies and fails for regular policies whose automaton can encode a
free group."*

### 9.3 Three-valued semantics

The central formal object. A query is \(Q = (s, t, \mathcal{P})\).

```text
  true      ⟺  ∃ path s ⇝ t whose label set satisfies P
  false     ⟺  ¬∃ path s ⇝ t whose label set satisfies P        [CERTIFIED]
  unknown   ⟺  neither is established by the index
```

**Soundness condition (the property under study).**

\[
\text{Sound}(I) \;\iff\; \forall q,\; I(q) = \mathsf{false} \;\Longrightarrow\; \neg\exists \text{ path } s \mathrel{\substack{\xrightarrow{\ \lambda\ }\\ \mathcal{P}}} t
\]

Equivalently, in the terms of the existing literature: **no false negatives**.
This is exactly the property that a landmark-style index (false-positive
oriented) *cannot* provide, which DLCR §4.1.6 explains.

**Index formulation.** An index \(I\) is a pair \((S, \pi)\) where \(S\) is a
store of per-node label-set summaries and \(\pi\) is a decision procedure.
Soundness is a property of \(\pi\) relative to \(S\); the design problem is to
choose \(S\) so that (a) soundness is decidable, (b) \(|S|\) is sub-quadratic,
(c) the false-negative rate is zero.

### 9.4 Why soundness is expensive — and the design principle

The soundness condition forces \(I\) to be able to prove a *global* negative.
Any partial summary that omits a reachable pair must be compensated by a
mechanism that can still certify the absence. The two known mechanisms:

1. **Exact reachable-set materialisation** (DLCR, and the complete route) —
   costs \(O(|V||E|)\).
2. **Conservative over-approximation with an antichain/lattice structure** —
   the summary stores *superset* information, so a "not in the superset"
   verdict is a proof of absence.

Mechanism 2 is the one that can be partial while remaining sound, because
storing a *superset* of the reachable set makes "no path" certifiable at the
cost of storing *more* than strictly necessary. This is the classical
sound-over-approximation trade from abstract interpretation.

**Critical correction (audit correction B-4 — applied after the Phase 16
review panel).** The over-approximation principle establishes that certifying a
negative is *possible in principle*. It does **not** establish that a
*partial* (sub-quadratic) sound-negative index **exists**. The blow-up
between the true reachable set and any superset representation may itself be
super-quadratic — and quantifying that blow-up is precisely the open question
(GAP-02, GAP-08) and precisely hypothesis H1/H3.

Therefore, the correct statement is:

> Sound over-approximation makes *certification possible*; whether a
> *simultaneously partial* representation exists under label constraints is
> the research question, not a solved preliminary.

**The research content is making mechanism 2 survive the label product and the
dynamic update model simultaneously** — which is why the lattice structure of
admissible label sets is the natural data structure, and why the space lower
bound (H3) is non-trivial.

**Implementation consequence.** The framework's §11 sketch must be read
together with the Phase 16 algorithm review's finding that the `FALSE` branch
of the sketch is **undefined**: the freshness predicate is not specified, and
the append-only immutability discipline is in direct tension with the
sound-negative guarantee. See `../10_INDEPENDENT_REVIEW/ALGORITHM_REVIEW.md`
§2.3 and §3 — the three candidate resolutions (versioned summaries, lazy
re-validation, weakening the guarantee) must be chosen before any
implementation begins. This is blocking correction **B-2**.

### 9.5 Update model

Append-only insertion in topological order (the provenance-natural order). Each
node's summary is computed once at insertion and thereafter immutable — the
same discipline SEA 2025 uses. The open question is whether soundness survives
immutability: if node \(v\)'s summary was computed before some later node was
inserted, then a "no path" verdict at \(v\) must remain valid.

**This is exactly the workspace's F-01/F-03 defect class**, and it is why
soundness cannot be asserted from the design sketch — it must be proved and
then verified by the harness.

---

## 10. Theoretical foundations (intended)

| # | Intended result | Depends on | Status |
|---|---|---|---|
| T1 | Soundness theorem: the proposed index returns `false` only for genuinely unsatisfiable queries | H1, §9.3 | PROPOSED — no proof exists |
| T2 | Space characterisation: \(|S| = O(|V| \cdot f(|\mathcal{P}|))\) for a family of label languages | H1 | PROPOSED |
| T3 | Lower bound (H3): no sound-partial index with sub-quadratic space exists for languages encoding a free group | H3 | PROPOSED |
| T4 | Amortised bound (H4): total insertion cost \(O(|V| \cdot a)\) with \(a\) the amortised per-insertion cost | H4 | PROPOSED |
| T5 | Maximality of the three-valued semantics (H5) | H5 | PROPOSED |

**None of T1–T5 has been proved.** The workspace's `THEOREM_CANDIDATES.md`
R1–R5 are hypotheses with informal arguments at best. The audit's
`02_REPOSITORY_AUDIT/MISSING_INFORMATION.md` records the precise gaps.

---

## 11. Proposed algorithmic direction

**Sketch, not a specification.** *Corrections B-1 and B-2 (applied after the
Phase 16 review panel) are marked below. The sketch as originally written had
an undefined `FALSE` branch and an unresolved tension between immutability and
soundness; both are now flagged explicitly rather than papered over.*

```text
INDEX_INSERT(G, v):
    # v is a new node; all its parents already exist (topological order)
    S[v] ← ∅
    for each (u, λ) ∈ parents(v):
        S[v] ← S[v] ⊔ contribute(S[u], λ)      # lattice join, monotone
    S[v] ← antichain_normalise(S[v])            # keep only maximal elements
    # note: antichain_normalise is what makes the summary a SUPERSET
    # LEMMA P3: the join is associative and commutative → the result is
    #           independent of the order in which parents are processed.
    #           (the harness must test this: parent-order permutation test)

QUERY(G, s, t, P):
    cand ← project(S[s], P)                    # B-1: must be specified,
                                                #   with its space and time
    if ∃ σ ∈ cand with t ∈ members(σ):         # B-1: "members" must be
        return TRUE                            #   specified — NOT a traversal
    if FRESH(s, P):                            # B-1: DEFINED OBJECT — see below
        return FALSE                            #   CERTIFIED: soundness
    return UNKNOWN
```

**B-1 — The freshness predicate `FRESH(s, P)` is the certificate's validator
and is currently the largest unspecified object in the design.** It must be
defined as a named, checkable predicate with a stated cost, satisfying:

1. **Policy-relative.** A node inserted after \(S[s]\) was computed may create
   a *new satisfying path* without creating a new reachable pair — so freshness
   cannot be a property of the graph alone. `FRESH(s, P)` must be a function of
   \((s, P, \text{insertion log})\).
2. **Sound.** `FRESH(s, P)` ⟹ no \(\mathcal{P}\)-satisfying path \(s \leadsto t\)
   was created after \(S[s]\) was computed. (This is the subject of the
   epoch-freshness theorem, merging the workspace's F-01 and F-03 defects.)
3. **Checkable at a stated cost.** If the predicate requires scanning the
   insertion log, the `FALSE` branch is not cheap, and the meaning of the CAR
   metric changes.

**B-2 — The append-only immutability discipline is in direct tension with the
sound-negative guarantee, and the design must resolve it explicitly.** If
\(S[s]\) is frozen at epoch \(\tau(s)\), then a node \(w\) inserted later can
create a satisfying path \(s \leadsto w \leadsto t\) that \(S[s]\) does not
know about, and a `FALSE` verdict from \(S[s]\) is then unsound.

Three candidate resolutions, of which **one must be chosen** before
implementation:

| Resolution | Mechanism | Cost | Note |
|---|---|---|---|
| **(a)** | **Versioned summaries** — keep \(S[s]\) plus an *epoch tail* of insertions since \(\tau(s)\); `FRESH` checks the tail against the policy | Memory for tails | Most promising; makes `FRESH` \(O(|\text{tail}|)\) |
| **(b)** | **Lazy re-validation** — mark the summary dirty and recompute on demand | Update cost becomes policy-dependent | Requires an amortisation argument over the query sequence |
| **(c)** | **Weaken the guarantee** — `FALSE` means "no satisfying path existed *as of* epoch \(\tau(s)\)" | — | **Destroys the security claim.** Not acceptable for a runtime monitor. |

**Design decisions embedded above, each of which is a research risk:**

1. **Lattice join** — soundness requires monotone accumulation. The join must
   be over a lattice of label-set antichains; the choice of lattice determines
   both space and precision.
2. **Antichain normalisation** — this is what keeps the summary a *superset*,
   hence what makes `FALSE` certifiable. It is also where the space cost lives.
3. **The epoch check** — the `FALSE` verdict requires that no node inserted
   since \(S[s]\) was computed could extend the reachable set. This is F-03's
   fix, and its correctness is the crux of T1.
4. **`UNKNOWN` as a first-class outcome** — the whole point. An index that must
   always answer TRUE/FALSE degenerates to a complete index.
5. **Lemmata P1–P5 must precede any theorem statement** (algorithm review
   §2.1): monotonicity of `contribute`, superset-preservation of
   `antichain_normalise`, associativity/commutativity of the join,
   immutability-compatibility, and checkability of `FRESH`.

---

## 12. Proposed security framework

**Correction B-7 and B-8 (applied after the Phase 16 review panel).** The
original text of this section stated the guarantee without the two qualifications
a security reviewer will require. Both are now explicit.

### 12.1 The guarantee, stated correctly

**Defence model.** Agent provenance graph \(G_t\) with policy \(\mathcal{P}\)
(a set of admissible label-set constraints). The monitor must determine whether
a policy-violating flow exists between two steps.

**The guarantee is graph-relative.** The monitor certifies:

> No \(\mathcal{P}\)-satisfying path exists **in the provenance graph \(G_t\)
> as constructed**.

It does **not** certify anything about the real agent system directly. The
step from "the graph" to "the system" is an *instrumentation fidelity*
property, which is **empirical**, not theoretical.

**Two separate properties, never conflated:**

| # | Property | Type | Where established |
|---|---|---|---|
| **S-1** | **Index soundness** — the `FALSE` answer is correct with respect to \(G_t\) and \(\mathcal{P}\) | **theoretical** | Theorem T1 |
| **S-2** | **Model fidelity** — \(G_t\) faithfully represents the real system's dependencies | **empirical** | The evaluation (§18) |

**Conflating S-1 and S-2 is the classic failure of IFC papers.** A theorem
about S-1 is not a theorem about the system.

### 12.2 The hard precondition: label-assignment soundness

**Correction B-8.** The entire guarantee is **conditional on the soundness of
label assignment**. If an edge that carries `pii` is labelled `public` by a
heuristic classifier, then the graph is wrong, and a certified `FALSE` is
unsound *with respect to the system* even though it is sound *with respect to
the graph*.

Therefore the security claim must be stated as:

> **Precondition.** Edge labels are assigned soundly with respect to the
> policy's semantics — that is, a label \(\ell\) is assigned to an edge \(e\)
> only if every path using \(e\) genuinely carries the property \(\ell\)
> denotes. Given this precondition, and given model fidelity S-2, the monitor's
> `FALSE` is a certificate that no policy-violating flow occurred.

**Note the consequence.** This makes the index's soundness a *compositional*
property: soundness of labels + soundness of the index ⇒ soundness of the
monitor. It also means that a project deploying SARC/APEX must validate its
labelling step with the same rigour as the index. **This is a substantive
finding, not a formality** — and it is the reason the security review
recommended restricting the guarantee's scope (see §12.3).

### 12.3 Scope: explicit data flow only

**Correction S-6.** NeuroTaint's own text identifies the limitation that
bounds any graph-based approach:

> *"The core problem is not payload copying but decision hijacking: the
> malicious source changes which sink is invoked. Rigid variable- and path-based
> IFC does not reveal that causal dependence inside the LLM's reasoning
> process."*

NeuroTaint handles this case by **counterfactual probing** — re-running the
agent with the tainted content replaced and observing a behavioural change.
That is a *behavioural* signal, not a graph edge.

**Therefore the project's guarantee covers explicit data flow only.** The
paper must state this explicitly and cite NeuroTaint's counterfactual
technique as the **complementary** mechanism for implicit control influence.
The two are complementary, not competing: the graph certificate answers
"is there a path?", the counterfactual answers "did the content change the
decision?".

### 12.4 The relationship to IFC

Classical IFC (Myers–Liskov; Schneider) is a static lattice-based analysis
enforcing allow/deny at a program point. This project differs along four axes:

| Dimension | Classical IFC / Fides | This project |
|---|---|---|
| Granularity | Variable / program-point | Whole-trace, post-hoc, **forensic** |
| Path sensitivity | Low | High — the policy applies to the label *sequence* |
| Dynamics | Static, or restart-on-change | Append-only, incremental |
| Outcome | Allow / deny | TRUE / FALSE / UNKNOWN, with **certification** on FALSE |

**Explicitly: this project is not an enforcement mechanism.** It does not
block anything. Fides (`arXiv 2505.23643`) is the formal-IFC work, and its own
stated limitation — *"dependency complexity does not scale"* — is the gap this
project attacks.

### 12.5 Threat model (corrected per S-3)

**In scope:**

| # | Threat | Response |
|---|---|---|
| T-A | Adversary choosing tool invocations and content to cause a policy-violating flow | The certificate covers *all* paths in \(G_t\), so there is no path left to evade |
| T-B | Policy drift — the policy changes between queries | The index stores label *sets*, not per-policy verdicts; the freshness predicate is policy-relative |
| T-C | Instrument subversion — the adversary influences what is recorded | **Out of scope**: the instrumentation is trusted (standard IFC assumption). Stated explicitly. |
| T-D | Cross-session / persistent-memory propagation | Handled by the append-only model over the *whole* trace, not per session. NeuroTaint's DCPG and TTP's reported recall collapse make this a required evaluation case. |
| T-E | Label mis-assignment | **Precondition**, not a defence — see §12.2 |
| T-F | Concurrency / interleaved agents sharing a store | **Out of scope**: the graph is per-agent-trace. Stated as a scope limitation. |
| T-G | Implicit control influence (decision hijacking) | **Out of scope**: see §12.3. Complementarity with counterfactual probing is stated. |

**Removed from the threat model:** "honest-but-wrong" agent behaviour. That is
not an adversary; it is a *false-positive* concern and belongs in the
evaluation's error analysis, not the threat model.

### 12.6 The value proposition: error asymmetry

**Correction S-2/S-5.** The value proposition must not be "we are more
accurate". It is:

> A **heuristic** monitor's false negatives are **invisible** — a missed
> propagation is never reported, so the operator cannot know to distrust it.
> A **certified** monitor's `FALSE` is **trustworthy**, so it can be used as
> the basis for action (closing an alert, clearing an incident) — which
> heuristics can never support. The certified monitor's cost is `UNKNOWN`
> answers, which are **visible and actionable** (fall back to the expensive
> analysis).

This is the same argument the CSUR survey makes in the graph setting: most
queries answer False, so certification is what avoids traversal. The paper
must report a **trusted-negative rate** alongside precision/recall, so the
asymmetry is measurable.

---

## 13. Research assumptions

| # | Assumption | Status | If it fails |
|---|---|---|---|
| A1 | The provenance graph is append-only | ASSUMED — matches PACE's model | The update model changes; DLCR's insert+delete machinery becomes necessary |
| A2 | The policy is expressible as a set of label-set constraints (conjunctive or monotone) | ASSUMED | Scope narrows further; the regular-language case (H2) becomes the whole problem |
| A3 | The reachable sets are small enough for the antichain representation to be sub-quadratic | ASSUMED — the BFL argument | The contribution degenerates to a complete index → kill criterion K4 |
| A4 | The edge labels come from a finite, small alphabet | ASSUMED | The label-set lattice grows; H1's space bound may fail |
| A5 | The benchmark graphs have a low reachability ratio | ASSUMED — CSUR §5.1 | The motivation for sound-negative certification weakens (but does not vanish) |
| **A6** | **Edge labels are assigned soundly** with respect to the policy's semantics | **ASSUMED — hard precondition (correction B-8)** | The certificate is sound about the graph but not about the system; the security claim is void while the graph claim survives |
| **A7** | **The provenance graph faithfully represents the system's real dependencies** (model fidelity, S-2) | **ASSUMED — empirical, not theoretical** | Same as A6: the graph claim survives; the security claim does not |

**A3 is the load-bearing assumption for the *graph* claim and it is exactly
RQ5.** It must not be assumed into existence; it must be *measured*.

**A6 and A7 are the load-bearing assumptions for the *security* claim.** They
are not assumptions about the algorithm — they are assumptions about the
*instrumentation*, and they are the reason the Phase 16 review panel
recommended splitting the project into a graph paper (guaranteed deliverable)
and a security framing (conditional). See §12.1–§12.2.

---

## 14. Scope

**In scope.** Single-machine, single-label-family policy language, append-only
updates, static-graph benchmarks plus (if achievable) instrumented agent
traces, an open-source implementation of the index and the certification
harness.

**Out of scope.** Distributed or parallel index construction (CSUR §5.4);
GDBMS integration (CSUR §5.5); general regular path constraints (CSUR §5.2);
streaming/sliding-window reachability (CSUR §5.1, BIC model); property-graph
indexes (CSUR §5.3); multi-agent collusion analysis.

---

## 15–16. Dataset requirements and availability

**Requirements.** (i) Append-only provenance semantics; (ii) DAG structure;
(iii) multiple edge labels; (iv) ground-truth reachability; (v) policy-dependent
queries; (vi) trustworthy causal dependencies.

**Availability — the honest finding (GAP-05).** 20 candidate datasets were
probed; 7 are accessible. **None satisfies the requirements simultaneously.**
All accessible ones are *tool-call trajectories*, which are **not** causal
provenance graphs with edge labels and ground truth.

**Consequence.** Two committed routes:
1. **Synthetic labelled DAGs** (committed floor; 2–3 weeks; generator published).
2. **Instrumented agent traces** (enhancement; 6–10 weeks).

---

## 17. Proposed methodology

```text
Phase 0  (W1–4)    Decisive readings: TODS 2021, ICDE 2023, TTP, M2HL.
                    → select framing per RECOMMENDED_DIRECTION.md §3.
Phase 1  (W5–8)    Formal semantics (O1). Reference implementation of the
                    oracle semantics (brute-force DFS) as ground truth.
Phase 2  (W9–16)   Differential certification harness (O5). Run it against the
                    EXISTING prototype → expect F-01/F-02/F-03 to surface.
                    Fix. Re-run until clean over ≥10^5 trials.
Phase 3  (W17–26)  Index design + soundness proof (O2, O3, O4). Negative
                    result is an acceptable outcome → pivot to D-C.
Phase 4  (W27–34)  Evaluation (O6): CAR, soundness rate, break-even curves.
                    Baselines: DLCR, SEA 2025, Landmark, DAGGER, DBL.
Phase 5  (W35–52)  Write-up, artefact release, artefact evaluation.
```

---

## 18. Proposed evaluation framework

**Metrics (GAP-06 — the definitions are themselves a contribution).**
*Corrections F-6 and F-7 (applied after the Phase 16 review panel): six
metrics were missing, and the primary metric was changed.*

| Metric | Definition | Purpose |
|---|---|---|
| **Total cost under fixed workload** | build + amortised update + query time to answer the **entire** query workload | **THE PRIMARY METRIC** — the honest end-to-end comparison |
| **CAR** (Certified Absence Rate) | fraction of queries answered `FALSE` **without** graph traversal | the explanatory mechanism behind the primary metric |
| **UNKNOWN rate** | fraction of queries answered `UNKNOWN` | **the cost of the soundness guarantee** — without it, CAR is uninterpretable |
| **Soundness rate** | fraction of `FALSE` answers that are correct; **must be 1.0** | a hard constraint, not an optimisable metric |
| **True-answer latency** | query time for genuinely-satisfiable queries | completeness of the index |
| **FALSE-answer latency** | query time for certified-negative queries | the cost of the certificate |
| **Certificate cost / size** | size of the certificate object and its verification cost | the operational side of GAP-09 |
| **Break-even point** | graph size / policy selectivity at which total cost equals brute-force DFS | the falsifiable efficiency comparison |
| **Index space** | bytes per node, vs. DLCR's \(O(\|V\|\|E\|)\) | the space claim |
| **Amortised update cost** | measured per-insertion cost | the H4 claim |
| **Space–time Pareto frontier** | the *curve* over the index's internal trade-off parameter | not a single point |
| **Fidelity** | how much of an instrumented graph's dependency structure the synthetic generator reproduces | licenses the synthetic claims |

**Required reporting dimensions.** Every metric must be reported **as a
function of**, not at a single point of:

- the **reachability ratio** (the dominant variable in reachability latency);
- the **policy selectivity**;
- the **insertion order** (topological vs. adversarial) — the entire freshness
  problem is about insertion order, and a single-order evaluation would miss
  the defect class the project is about;
- the **graph width** \(w(G)\) — required to compare fairly with SEA 2025,
  whose chain count is width-dependent.

**Correction F-7 — why total cost is primary.** A monitor that certifies almost
nothing has CAR ≈ 0, which *looks* like failure even if the monitor is
excellent. Total cost under a fixed workload is unambiguous; CAR explains
*why* it is low or high.

**Note.** CAR is the workspace's existing term and is retained for continuity;
its formal definition (above) is the contribution.

**Baselines.** DLCR (PVLDB 2022) — complete, dynamic, label-constrained;
SEA 2025 (Bulteau et al.) — append-only, exact, O(1) query; Landmark Indexing
(SIGMOD 2017) — partial label-constrained, false-positive-oriented; DAGGER
(2013) — fully dynamic; DBL (2021) — dynamic plain; **bounded-hop** — the
cheap *unsound* alternative, which makes the soundness argument concrete by
contrast; plus brute-force DFS as the oracle.

**Per-baseline protocol (correction F-8).** For each baseline, the following
must be reported, or the comparison is inconclusive:

| Baseline | Required measurements |
|---|---|
| Brute-force DFS | Total cost for the full query workload; cost per query |
| DLCR | Build time, **index size in bytes**, query latency, update latency |
| SEA 2025 | The same, **plus** the graph width \(w(G)\) it depends on |
| Landmark | Its false-positive rate; and the fact that it **cannot** certify negatives |
| DAGGER / DBL | The same metrics (lower priority) |
| Bounded-hop | Its false-negative rate — the quantified cost of the cheap unsound alternative |

**Statistical rigour (correction F-9).** Minimum requirements for every
reported number:

1. Fixed, logged seeds.
2. **≥5 random graph instances** per configuration — a single instance is a
   single sample; the variance across instances is the error bar.
3. **Reported variance**, not means alone.
4. Warm-up iterations excluded from timings.
5. **p99 latency**, not just the average — a monitor with an unbounded tail is
   a denial-of-service vector, and the security reviewer will ask for it.
6. The certification harness runs as a **recurring phase**, not only during
   development.

**Datasets.** Two families, both required:

| Family | Purpose | Caveat |
|---|---|---|
| **Standard graph benchmarks** (SNAP, Graph500, DIMACS, labelled variants) | comparability with the literature and the baselines | mostly **unlabelled** — they do not exercise the contribution |
| **Synthetic labelled DAGs** (published generator) | exercise the actual contribution — label product, reachability ratio, policy selectivity | must model **agent-shaped structure** and **label correlation**, or a negative result on RQ5 is uninformative |
| **TaintBench / instrumented runs** (if available) | the validity anchor — ground truth and fidelity | not the scale anchor; 400 scenarios is small |

Reporting only the standard benchmarks would measure the wrong thing; reporting
only synthetic would be incomparable. Both are required, and the paper must
state which conclusion rests on which.

**Reproducibility.** Published generator, published harness, published
implementation, artefact-evaluation submission.

---

## 19. Proposed baselines

| Baseline | Why it is a baseline |
|---|---|
| **Brute-force DFS** | The oracle; defines the break-even point |
| **DLCR** (PVLDB 2022) | The complete dynamic label-constrained reference point |
| **SEA 2025** | The closest append-only exact index — the most dangerous comparison |
| **Landmark Indexing** (SIGMOD 2017) | The partial label-constrained reference point; also the false-positive counterexample |
| **DAGGER** (2013) | The fully dynamic reference point |
| **DBL** (2021) | The insertion-only dynamic reference point |

---

## 20. Proposed evaluation metrics

As tabulated in §18. The **soundness rate of 1.0 is a constraint, not a
metric to optimise** — a soundness rate below 1.0 invalidates the entire
contribution.

**Correction to the existing workspace criteria.** `SUCCESS_CRITERIA.md` P8
("never costs more than brute force") is **false as stated** (audit F-05): any
index has a construction cost, so it always costs more at small scale. It must
be replaced by the **break-even condition** in §18.

---

## 21. Potential contributions

**Intended.** Phrased as intentions because none is achieved:

1. *Intended theoretical contribution.* A formalisation of three-valued,
   sound-negative semantics for dynamic label-constrained reachability (O1).
2. *Intended algorithmic contribution.* A partial index that certifies negatives
   on an append-only labelled provenance DAG, with a soundness proof (O2).
3. *Intended theoretical contribution.* A space–time characterisation and lower
   bound delimiting the regime in which such an index can exist (O3), or the
   converse characterisation if H3 holds.
4. *Intended algorithmic contribution.* An amortised update procedure for the
   sound-partial regime (O4).
5. *Intended methodological contribution.* A differential certification harness
   and a reference semantics for agent-provenance reasoning (O5) — *unconditional
   under every kill-criterion branch*.
6. *Intended evaluation contribution.* The first CAR / soundness-rate /
   break-even evaluation for this problem class (O6).
7. *Intended applied contribution.* An instantiation on agent provenance graphs
   (O7) — contingent on K2.

---

## 22. Research limitations

1. Single author, 52 weeks — no parallel workstreams.
2. Append-only only; insert-and-delete variants would need DLCR-style machinery.
3. One label-family assumption (monotone/conjunctive) in the constructive
   result; the regular-language case is characterisation-only, if at all.
4. No real agent dataset unless the instrumentation route succeeds.
5. The label-product property (A3/RQ5) is measured, not guaranteed.
6. Benchmarks are the standard graph families; agent-specific graphs may have
   different structure (hubs, long chains, few labels).

---

## 23. Research risks

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| TODS 2021 / ICDE 2023 already close the gap | ~30% | **Fatal to the indexing thesis** | K1: read them in Week 1; pivot to D-C |
| TTP shows certified absence is unattainable for agents | ~35% | Fatal to the *security* framing | K2: read it in Week 1; pivot to D-B |
| The label product destroys A3 (sound-partial infeasible) | ~40% | Fatal to the constructive result | K4; the negative result *is* the D-C contribution |
| No dataset | ~60% | Major (evaluation credibility) | Commit to synthetic first (K5) |
| The proof techniques are beyond reach in 52 weeks | ~30% | Major | D-C's characterisation framing needs fewer heavy proofs; K3/K4 catch this early |
| Venue mismatch (security reviewers vs. graph reviewers) | ~50% | Major | Choose the venue in Week 1; do not write a hybrid paper |
| Scope creep into D-G/D-H/D-I/D-J | ~60% | Moderate | The scope list in §14 is explicit; CSUR §5's other challenges are future work |

---

## 24. Prerequisite knowledge

See `KNOWLEDGE_PREREQUISITES.md` for the detailed, prioritised list with
sources and estimated effort.

---

## 25. Learning resources

See `KNOWLEDGE_PREREQUISITES.md` §5. The five mandatory readings are: the
CSUR 2025 survey (archived, full text), DLCR (archived, full text), SEA 2025
(archived, full text), the CSUR 2025 survey's bibliography as a reading map, and
the workspace's own `_tools/papers/` archive (23 full-text papers on AI-agent
security).

---

## 26. Research feasibility

| Element | Assessment |
|---|---|
| Core technical problem | Non-trivial but well-scoped; the design space is understood from the literature |
| Theory | **The risky part.** A tight lower bound is hard; a soundness proof is moderate |
| Implementation | Moderate — the index is not large; the harness is |
| Evaluation | Moderate — needs careful experimental design |
| Data | **The binding constraint** — GAP-05 |
| Literature | **Now solved** — 900-paper screened corpus, 9,520 DOIs verified |
| Prior art risk | **Bounded** — 4 papers, ~8–10 hours, decide it |

**Overall for the primary direction (D-A): moderate.** For D-B: good. For D-C:
moderate. For D-D: high.

---

## 27. Publication strategy

| Branch | Primary | Secondary | Artefact |
|---|---|---|---|
| D-A (security claim holds) | IEEE S&P, USENIX Security | ACM CCS, NDSS, ACSAC | Yes — harness + generator |
| D-B (pure graph) | PVLDB, ACM TODS | ICDE, EDBT, VLDB Journal | Yes |
| D-C (characterisation) | ACM TODS, ICALP, ESA | STOC (stretch), LICS | Yes |
| D-D (tooling) | IEEE S&P workshops, RAID, ICST | Artefact paper | Yes |

**One paper, one venue.** The audit's assessment is that a hybrid
"graph-indexing + AI-security" paper is the weakest option available.

---

## 28. Research roadmap

See `RESEARCH_ROADMAP.md` for the week-by-week plan.

---

## 29. Go/No-Go criteria

See `GO_NO_GO_DECISION.md` for the dated kill criteria (K1–K5) and the
decision record.

---

## 30. Outstanding questions

1. Does a partial, sound-negative index exist for the label product at all?
   (H1/RQ5/A3 — the load-bearing unknown)
2. Does TODS 2021 or ICDE 2023 already answer this? (K1)
3. Is certified absence attainable for agents across sessions? (K2/THREAT-10)
4. What is the right boundary between `FALSE` and `UNKNOWN` — and is the
   three-valued semantics maximal? (H5)
5. Can a sound-negative index be maintained with amortised O(1) insertions while
   node summaries stay immutable? (H4)
6. Would the community adopt the certification harness? (D-F's viability
   depends on it)
7. Is the agent framing worth the extra 15% of the budget, or should it be
   deferred to a second paper?

---

## Closing statement

This framework is **complete as a plan** and **empty as a result**. It rests
on one verified, independently corroborated finding — the ACM Computing Surveys
2025 survey states the gap in two sentences — and on three unresolved readings
that will confirm or refute it within the first four weeks. Nothing in this
document should be cited as an achieved contribution.
