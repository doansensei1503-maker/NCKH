# ALGORITHM REVIEW — Phase 16 (Independent Adversarial Review)

**Reviewer role:** Senior Research Scientist, Graph Algorithms — a hostile
referee for the algorithmic design, the data structures, and the complexity
claims of SARC/APEX.
**Date:** 2026-12-04
**Scope:** the algorithm sketch, the index structure, the update model, the
baselines, and the complexity claims. **Not** the literature coverage and
**not** the security framing.

**Overall verdict: the algorithm is a *direction*, and its central data
structure is chosen correctly — but the sketch in the framework has a
correctness hole at exactly the point the project claims to be novel.**

---

## 1. Grading scheme

| Grade | Meaning |
|---|---|
| **A-CORRECT** | Sound as stated. |
| **A-WEAK** | Sound in outline; a specific gap must be closed. |
| **A-UNPROVED** | Plausible, no argument given. |
| **A-INCORRECT** | Broken as stated. |
| **A-UNDEFINED** | Not specified enough to evaluate. |
| **A-UNKNOWN** | Cannot be assessed without the underlying paper. |

---

## 2. Assessment of the algorithm sketch

The framework's §11 sketch:

```text
INDEX_INSERT(G, v):
    S[v] ← ∅
    for each (u, λ) ∈ parents(v):
        S[v] ← S[v] ⊔ contribute(S[u], λ)      # lattice join, monotone
    S[v] ← antichain_normalise(S[v])            # keep only maximal elements

QUERY(G, s, t, P):
    cand ← ∧_{P ∈ P} project(S[s], P)
    if ∃ σ ∈ cand with t ∈ reach_closure(σ):  return TRUE
    if S[s] is closed under the update epoch:  return FALSE
    return UNKNOWN
```

### 2.1 The antichain-of-label-sets structure

**Grade: A-CORRECT for the design choice; A-UNPROVED for its properties.**

An antichain over \(2^{\mathcal{L}}\) — i.e. a family of label sets, kept in
antichain form so only maximal elements survive — is **the right data
structure** for this problem, and the choice is well-motivated:

- Storing **supersets** of the true reachable label sets is exactly what makes
  a `FALSE` verdict certifiable.
- Keeping only **maximal** elements preserves the superset property while
  dominating every dominated element: if \(A \subseteq B\) with \(A, B\) both
  present, then \(B\) dominates \(A\), and any query satisfied by \(A\) is also
  satisfied by \(B\). So dropping \(A\) loses nothing.
- The antichain is a **finite distributive lattice** (the set of maximal
  elements of a down-set), so the join is well-defined and the normalisation
  is a canonical form.

This is standard, correct, and — importantly — it is *not* the kind of thing
that could be mistaken for a novel contribution. It is the natural structure.

**The unproved properties** that the design requires and that the sketch does
not establish:

| # | Required property | Why it is needed |
|---|---|---|
| **P1** | `contribute(S[u], λ)` is **monotone**: \(S \subseteq S' \Rightarrow \text{contribute}(S,\lambda) \subseteq \text{contribute}(S',\lambda)\) | Soundness of accumulation |
| **P2** | `antichain_normalise` preserves the **superset** property | The entire soundness argument |
| **P3** | The join is **associative and commutative** (it is a lattice join) | Order-independence of insertion — critical, since the insertion order must not affect the result |
| **P4** | The summary is **immutable** after insertion and yet remains sound | The append-only discipline (SEA 2025's insight) |
| **P5** | The "closed under the update epoch" predicate is **checkable in \(O(1)\)** and **policy-relative** | The `FALSE` verdict's cost and its correctness |

**P3 deserves emphasis.** The framework's sketch computes \(S[v]\) by joining
the contributions of \(v\)'s parents **in the order they appear in the
parent list**. If the join were not commutative and associative, two
insertions of the same graph with different parent orders would yield
different summaries — a *non-determinism bug* that a differential harness would
catch immediately. It should be stated explicitly that the join is a lattice
join and hence order-independent, and the harness should include a
**parent-order-permutation test**.

**P4 is the deep one, and it is where the sketch breaks.** See §3.

### 2.2 The `project` and `reach_closure` operations

**Grade: A-UNDEFINED.**

`project(S[s], P)` — projecting an antichain of label sets by a policy — and
`reach_closure(σ)` — the set of nodes reachable under a label constraint —
are the two operations that determine query cost, and neither is specified.
Their cost is *the* performance claim.

**Referee's assessment.** As written, `reach_closure(σ)` looks like it
requires traversing the graph, which would defeat the entire purpose
(certifying without traversal). The design must make clear how a `FALSE`
verdict is reached **without** traversing the reachable subgraph — that is, how
the stored antichain rules out the pair \((s,t)\).

**The most likely mechanism** (and the one the design implicitly assumes) is:
for a *false-positive-free* region (the concept DLCR §4.1.6 attributes to
landmark indexing), the summary of \(s\) directly records the nodes reachable
under each admissible label set — and the summary is *smaller* than the full
closure because only *maximal* label sets are retained and because the
per-label-set reachable set is itself compressed.

**Recommendation.** Specify `project` and the membership test precisely, and
give the **space and time** of each. A referee cannot evaluate the CAR metric
without them.

### 2.3 The `FALSE` branch

**Grade: A-UNDEFINED — the sketch's central gap.**

The branch reads `if S[s] is closed under the update epoch: return FALSE`.
This predicate is doing *all* the work and it is not defined.

**Three separate questions hide in it:**

1. **What does "closed" mean?** Is it "no node was inserted since \(S[s]\) was computed"? That is **not sufficient**: a node inserted elsewhere may still extend \(s\)'s reachable set.
2. **Is it policy-relative?** Consider a node \(w\) inserted after \(S[s]\) was computed, with an edge \(w \to t\) labelled `untrusted`. Under a policy that *excludes* `untrusted` paths, \(w\) does **not** affect the answer. Under a policy that includes them, it does. So freshness must be **evaluated per policy**, which makes the predicate potentially expensive.
3. **Is it decidable in \(O(1)\)?** If the predicate requires scanning the insertion log, the `FALSE` branch is not cheap, and the CAR metric changes meaning.

**This is not a nitpick — it is the central technical problem.** The whole
project is "certify a negative *soundly*, quickly, in a dynamic graph", and
this predicate is the certificate's validator.

**Recommendation.** Define the predicate as an explicit object with a stated
cost, and make it the subject of the soundness theorem. It is also the natural
subject of the characterisation/lower-bound analysis: *how expensive is
sound freshness?*

---

## 3. The append-only immutability conflict

**Grade: A-INCORRECT as currently argued.**

The framework states (A1, §9.5): *"Each node's summary is computed once at
insertion and thereafter immutable."* And SEA 2025's design is cited as
precedent for exactly this discipline.

**But SEA 2025's immutability works because its index is complete and its
query is \(O(1)\) by the chain decomposition.** The immutability there is
compatible with answering correctly after insertion because the query does not
depend on the summary's freshness — it depends on the chain structure, which is
maintained globally.

For a **partial, sound-negative** index, the situation is different:

- If \(S[s]\) is frozen at epoch \(\tau(s)\) and a later node \(w\) creates a
  new satisfying path \(s \leadsto w \leadsto t\), then \(S[s]\) is stale, and
  a `FALSE` verdict from it is **unsound**.
- Freezing \(S[s]\) is therefore **incompatible** with sound `FALSE` verdicts
  in the presence of later insertions, *unless* the freshness predicate
  detects exactly this situation.

**Referee's conclusion: the immutability discipline and the sound-negative
guarantee are in direct tension, and the design must resolve that tension
explicitly.** Three possible resolutions:

| Resolution | Cost | Note |
|---|---|---|
| **(a)** Versioned summaries: keep the summary plus an "epoch tail" of insertions since \(\tau(v)\); the freshness predicate checks the tail against the policy | Memory for tails | Most promising |
| **(b)** Lazy re-validation: mark the summary dirty and recompute on demand | Amortised cost becomes policy-dependent | Needs an amortisation argument |
| **(c)** Weaken the guarantee: `FALSE` means "no satisfying path existed *as of* epoch \(\tau(s)\)" | **Destroys the security claim** | Not acceptable for a runtime monitor |

**This tension is a *finding*, and it should be presented as the paper's
technical core.** It is also a strong reason the framework's §9.4 overclaims:
the over-approximation principle does not settle it.

---

## 4. Complexity claims

| Claim | Grade | Assessment |
|---|---|---|
| Query time \(O(1)\) | **A-UNPROVED** | Not derived. Follows from a compression scheme not yet specified (see §2.2). |
| Build time \(O(|V|\cdot|E|)\) | **A-WEAK** | Probably achievable but not derived; the antichain size dominates. |
| Amortised update \(O(1)\) | **A-INCORRECT as stated** | Matches the reviewer's concern in `MATHEMATICS_REVIEW.md` §4 — a per-insertion join over parents' antichains is not \(O(1)\) in general. State it as amortised over an insertion sequence with a potential function. |
| Space \(O(|V|\cdot f(|\mathcal{P}|))\) | **A-UNPROVED** | \(f\) unspecified. The real question is how the antichain size grows with the label alphabet and the policy family. **This is the load-bearing quantity and it is unmeasured.** |

**The dominant missing measurement.** The size of `antichain_normalise(S[v])`
as a function of \(|V|\), \(|E|\), \(|\mathcal{L}|\), and \(|\mathcal{P}|\) is
the quantity that decides whether the whole project works. It is exactly the
"label product" question (RQ5 / A3 / H3). **The generator's knob #1 measures
precisely this** — which is why the dataset plan is not a side-issue but the
central experiment.

**Referee's recommendation: build the generator and measure the antichain size
before writing any theorem.** The measurement is cheaper than the theory and
it determines which theory is worth writing.

---

## 5. Baselines — adequacy

| Baseline | Verdict | Comment |
|---|---|---|
| **Brute-force DFS** | **Adequate** | The oracle. Must be a *correct* implementation of the semantics, independently written from the index. |
| **DLCR** (PVLDB 2022) | **Adequate** | The complete dynamic label-constrained reference. Space is the axis. |
| **SEA 2025** | **Adequate** | The most dangerous comparison. It is *complete*, so its advantage is space; its disadvantage is that a complete index cannot be partial. It must be implemented with its chain decomposition. |
| **Landmark** (SIGMOD 2017) | **Adequate and essential** | It is the worked counterexample for the false-positive/unsound-negative distinction. |
| **DAGGER** (2013) | **Weak relevance** | Fully dynamic but *plain*. Include if time permits; it is not where the comparison bites. |
| **DBL** (2021) | **Weak relevance** | Same. Lowest priority. |

**Missing baseline — a referee will ask for it.** There is **no partial,
dynamic, sound-negative index** — obviously, because that is the contribution.
But there *is* a relevant family of **negative/complement-style** indexes and
**bounded-visit** mechanisms (the FMR line, and the "bounded-hop" family). A
bounded-hop index answers "no" when the hop bound is exceeded — it is
**unsound in the negative direction** (it produces false negatives), which is
precisely the failure mode the project avoids. It is a *cheap* baseline with a
*sharp* story: *bounded-hop is the cheap way to get `FALSE`, and it is exactly
the unsound way.*

**Recommendation: add a bounded-hop index as a baseline.** It is nearly free to
implement and it makes the soundness argument concrete by contrast.

---

## 6. The certification harness as an algorithmic contribution

**Grade: A-WEAK but valuable.**

A differential harness that interleaves insertions and queries, and checks
`FALSE ⇒ brute-force says false`, is simple to specify and simple to build —
and the audit confirms that no such harness exists in the 900-paper corpus
(GAP-07). That is a real, verifiable gap.

**But the harness as described is a *testing* artefact, not an algorithmic
contribution.** Its value to the paper is indirect: it (a) validates the
implementation, (b) demonstrates the F-01/F-02/F-03 defect class is real and
detectable, (c) is publishable as an artefact.

**Referee's note.** The harness's strongest claim is not "we built a tester" —
it is **"we show that a specific class of soundness defects in this design
space is real, and we provide the means to detect them."** That claim is
publishable on its own and it is unconditional under every pivot branch. It
should be written up that way rather than as a supporting tool.

**Required harness features beyond the obvious:**

1. **Parent-order permutation test** — the join must be order-independent.
2. **Label-policy randomisation** — the same graph under many policies; this is
   what catches policy-relative staleness.
3. **Epoch-boundary stress** — insertions precisely between the summary
   computation and the query.
4. **Adversarial insertion sequences** — insert a node that closes a satisfying
   path that was previously absent. This is the targeted attack on freshness.
5. **Property-based checks** — not just differential, but invariant checks:
   monotonicity of the summary under insertion; idempotence of normalisation.

---

## 7. Verdict

| Component | Grade |
|---|---|
| Antichain-of-label-sets data structure | **A-CORRECT** (choice) |
| Monotonicity / normalisation / lattice properties | **A-UNPROVED** (P1–P5) |
| `project` / `reach_closure` semantics and cost | **A-UNDEFINED** |
| The `FALSE`/freshness predicate | **A-UNDEFINED** — the central gap |
| Append-only immutability vs. sound negatives | **A-INCORRECT as argued** — a real tension, unresolved |
| Query-time claim | **A-UNPROVED** |
| Amortised \(O(1)\) update claim | **A-INCORRECT as stated** |
| Space claim | **A-UNPROVED**, with the key quantity unmeasured |
| Baseline set | **Adequate**, missing bounded-hop |
| Harness concept | **A-WEAK but publishable** |

**Algorithmic verdict: PROMISING, NOT READY.** The design direction is right and
the data structure is correctly chosen — which is more than most projects at
this stage achieve. But the sketch's central branch (`FALSE`) is undefined, and
the framework's central tension (immutability vs. soundness) is not resolved.

**The good news.** That tension is exactly the *content* of the paper. A
reviewer will not reject a paper for having a hard core problem; they will
reject it for not noticing it.

---

## 8. Required corrections — checklist

1. **Define `project` and the membership test**, with their space and time.
   *(§2.2)*
2. **Define the freshness predicate** as an explicit, policy-relative,
   \(O(1)\)-checkable object — and make it the subject of the soundness
   theorem. *(§2.3)*
3. **Resolve the immutability-vs-soundness tension** explicitly, with one of
   the three resolutions in §3, and state the cost of the chosen one.
   *(§3)*
4. **Prove P1–P5** as lemmas before writing any theorem statement. *(§2.1)*
5. **Add a parent-order-permutation test** to the harness; state the
   commutativity of the join explicitly. *(§2.1)*
6. **Restate the update bound** as amortised over an insertion sequence with a
   stated potential function; drop the per-insertion \(O(1)\). *(§4)*
7. **Measure the antichain size** on synthetic labelled DAGs *before* writing
   T2 or T3 — this measurement decides which theory is worth writing. *(§4)*
8. **Add a bounded-hop index as a baseline.** *(§5)*
9. **Reframe the harness** as a finding about a *defect class*, not as a
   testing tool. *(§6)*
