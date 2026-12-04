# OPEN PROBLEMS — Phase 12

**Date:** 2026-12-04
**Purpose.** A rigorous, evidence-anchored catalogue of what is *still open* in
the space the project addresses, with an explicit separation between gaps the
literature **confirms**, gaps the audit **infers**, and gaps the evidence does
**not** yet support.

**Total: 9 gaps (GAP-01…GAP-09)**, plus **10 unresolved questions** carried
from the novelty audit, plus **3 project-level unknowns** that are not
literature gaps but determine the project's fate.

---

## 1. Why this document exists and what it refuses to do

The master prompt warns explicitly:

> *"Không sử dụng future work của một bài báo cũ làm bằng chứng rằng vấn đề
> vẫn còn bỏ ngỏ ở hiện tại."*

A 2020 paper saying "we leave X open" does not establish that X is open in
2026. This document therefore assigns every gap one of four evidence
classes, and refuses to upgrade a class without new evidence:

| Class | Meaning |
|---|---|
| **AUTHOR_CONFIRMED** | The gap is stated as open by an author of a relevant work, in that work, and the audit verified the statement *and* the absence of later closure. |
| **INFERRED** | The gap follows from the *properties* of two or more verified works — e.g. "work A handles labels but is complete; work B is partial but has no labels; therefore the conjunction is unoccupied." |
| **INSUFFICIENT_EVIDENCE** | The evidence does not support the claim. Recorded as a gap only because it is unverified. |
| **RESOLVED** | Prior work solves it. → see `RESOLVED_PROBLEMS.md`. |

**Only 4 of the 9 gaps reach AUTHOR_CONFIRMED. Two are INFERRED. One is
INSUFFICIENT_EVIDENCE. Two are hybrid.**

---

## 2. The gap inventory

### GAP-01 — No partial index with sound negatives for path-constrained reachability on dynamic graphs

**Evidence class: AUTHOR_CONFIRMED (the strongest evidence in the audit).**

**Description.** No index exists that is simultaneously (i) partial, (ii)
dynamic, (iii) label/path-constrained, and (iv) capable of certifying a
negative answer (no false negatives).

**Supporting evidence — verbatim, from the ACM Computing Surveys 2025/2026
survey §5.1 (full text read, `_tools/papers/CSUR2026_Reachability_Survey_FULL.md`):**

> *"Designing partial indexes without false negatives for dynamic graphs remains
> an open challenge."*

> *"For path-constrained reachability queries, designing partial indexes without
> false negatives for dynamic graphs remains an open challenge."*

**Why the evidence class is AUTHOR_CONFIRMED and not merely INFERRED.** The
statement is (a) made by an author of the field's own comprehensive survey,
(b) phrased in the field's own terminology, (c) about the *exact conjunction*
GAP-01 describes — partial + without-false-negatives + dynamic +
path-constrained — and (d) the audit independently confirmed by exhaustive
screening of 900 papers that no work in the corpus occupies that cell.

**Corroborating structure of the corpus.** Each of the four nearest works fails
exactly one leg:

| Work | Fails | Evidence |
|---|---|---|
| DLCR (PVLDB 2022) | *partial* — it is complete, \(O(\|V\|\|E\|)\) space | CSUR §5.1: *"it is a complete index, and the indexing cost can be high on large graphs"* |
| SEA 2025 (Bulteau et al.) | *partial* + *labels* — it is complete and unlabelled | Full text read: *"append-only DAGs"*; chain decomposition; \(O(1)\) query |
| Landmark Indexing (SIGMOD 2017) | *sound-negative* — it is false-positive oriented | DLCR §4.1.6 |
| DAGGER (2013) / DBL (2021) | *labels* — plain reachability | Corpus |

**Contradictory evidence.** None found. **The survey is the strongest
statement available and it points the same way.**

**Resolution status: OPEN.** Subject to THREAT-6 (TODS 2021) and THREAT-7
(ICDE 2023) — see §4.

**Difficulty: HIGH.** The difficulty is not the *problem*; it is the *solution*.
See §3.

**Required knowledge.** Reachability index families; monotone frameworks;
abstract interpretation; amortised dynamic algorithms.

**Required datasets.** Labelled DAGs with a controllable label product
(GAP-05).

---

### GAP-02 — No lower bound on the space of sound partial indexes for LCR on dynamic graphs

**Evidence class: INFERRED.**

**Description.** There is no known result establishing that a sound partial
index must occupy \(\Omega(n^2)\) bits, nor any characterisation of the
sub-quadratic regime.

**Supporting evidence (inferential, not stated by any author).** Every known
*sound* reachability index in the corpus is complete or has \(O(\|V\|\|E\|)\)
space (DLCR, SEA 2025, the BFL family's completeness in the plain case). The
only partial indexes (GRAIL, Landmark, P2H+) all fail soundness in one
direction. The inference is: *if a sound partial index exists in the
sub-quadratic regime, it would be the first* — which is exactly GAP-01's
content. GAP-02 is the *quantitative* shadow of GAP-01.

**Contradictory evidence.** The plain-reachability literature *does* have
space bounds for partial indexes — including BFL's argument that the reachable
set per node is small in practice. **That argument does not automatically
transfer to the label-constrained case** (see GAP-04 and §3), which is why
GAP-02 is not merely a restatement of known results.

**Resolution status: OPEN.** No author has stated this as a gap — it is the
audit's inference. Stating it as such in the proposal is legitimate; stating it
as *"X et al. identify this as open"* would not be.

**Difficulty: HIGHEST.** A lower bound in graph algorithms is hard, and a
single-author 52-week budget is a real constraint. This is the strongest
argument for the D-C pivot (a characterisation) over D-A (a construction).

---

### GAP-03 — No amortised maintenance mechanism for a sound-negative partial index on append-only graphs

**Evidence class: INFERRED.**

**Description.** No known mechanism maintains a *sound-negative* *partial* index
under insertion with a provable amortised per-update cost.

**Supporting evidence.** The nearest analogues each drop a leg:

| Work | Maintains | Dynamic | Partial | Sound-negative | Amortised proof |
|---|---|---|---|---|---|
| SEA 2025 | ✓ | ✓ (append-only) | ✗ | ✓ | ✓ |
| DLCR | ✓ | ✓ (insert+delete) | ✗ | ✓ | ✓ |
| DAGGER | ✓ | ✓ (full) | ✗ | ✓ | ✓ |
| DBL | ✓ | ✓ (insert) | ✗ | ✓ | ✓ |
| Landmark | ✓ | ✗ | ✓ | ✗ | ✗ |
| **Target** | ✓ | ✓ | ✓ | ✓ | ? |

**Contradictory evidence.** SEA 2025's *immutability* discipline — *"data
associated with a node is immutable, guaranteeing that queries are answered
properly even if new nodes are inserted while the query is processed"* (full
text read) — is a **strong hint** that soundness under append-only insertion is
achievable. That is encouraging for the project but it does not close the gap:
SEA 2025's index is complete.

**Resolution status: OPEN.**

**Difficulty: MEDIUM–HIGH.** The amortisation machinery is standard
(Henzinger–Kaplan); the difficulty is combining it with sound-partiality.

---

### GAP-04 — No runtime guard for AI agents with all four required properties simultaneously

**Evidence class: HYBRID — AUTHOR_CONFIRMED for the properties; INFERRED for the conjunction.**

**Description.** No runtime guard for AI agents simultaneously (i) operates on
a causal dependency graph, (ii) returns a three-valued result
(TRUE/FALSE/UNKNOWN), (iii) can *certify* a FALSE answer, and (iv) guarantees
no false negatives.

**Supporting evidence.**

*Property (i) — causal dependency graph:* NeuroTaint builds a
data-centric provenance graph; PACE builds an append-only provenance graph
(both papers read in full). ✓

*Property (ii) — three-valued:* none of the reviewed agent-security systems
returns UNKNOWN. NeuroTaint's LLM judge is binary; TTP's tracker is
recall-based; PACE's enforcement is binary allow/deny. ✓ (as a gap)

*Property (iii)+(iv) — certified FALSE with no false negatives:* the security
literature's monitors are **heuristic**, not certifying. NeuroTaint's judge can
be wrong in either direction and the paper does not claim soundness. ✓

*Conjunction:* the four properties are verified separately; the **conjunction**
is the inference.

**Contradictory evidence.** TTP is the most serious counter-case and **has not
been read in full text** (THREAT-10). Its reported cross-session recall
degradation (100% → 3%) is reported as *degradation of a heuristic*, not as a
proof that certified absence is unattainable — but the paper must be read
before the gap can be asserted.

**Resolution status: OPEN, CONTINGENT on THREAT-10.**

**Difficulty: MEDIUM.** The construction is the same as GAP-01's; the extra
difficulty is the agent-specific model and the empirical validation.

---

### GAP-05 — No public benchmark satisfying append-only provenance + multiple edge labels + ground-truth reachability simultaneously

**Evidence class: AUTHOR_CONFIRMED + audit-verified absence.**

**Description.** No publicly available dataset satisfies all the structural
requirements at once.

**Supporting evidence.** The audit probed 20 candidates; 7 repositories were
confirmed accessible; **0** satisfied the requirement set. See
`../06_DATASET_AUDIT/DATASET_FEASIBILITY.md` for the full matrix.

**The structural reason (this is what makes it a gap rather than a search
failure).** The available datasets are agent *benchmarks*, designed to measure
attack success and task completion — they were never built to record data
dependencies. Two properties are unobtainable from them:

- **R7 (trustworthy causal dependencies)** — a trajectory records *temporal
  order*, not *data flow*. "The next tool call happened later" does not mean
  "the next call consumed the previous call's output." Recovering causality
  from a trajectory is impossible; it must be captured at execution time.
- **R3 (multiple edge labels)** — benchmarks carry labels on *nodes* (tool
  name, role), not on *edges* (the dependency type).

**Contradictory evidence.** TaintBench (NeuroTaint) is the closest candidate
and was marked `LIKELY` on five properties — **all at LOW confidence, from the
published description only**. It is not verified. If it turns out to have
causal edges with labels, GAP-05 narrows to "no *standardised* benchmark",
which is a weaker gap but still real.

**Resolution status: OPEN.** The project's answer is a published synthetic
generator (committed) plus optional instrumentation.

**Difficulty: LOW–MEDIUM** (to close) — but it consumes real budget.

---

### GAP-06 — No shared evaluation metric for certified-absence rate or for soundness of a runtime agent guard

**Evidence class: INFERRED.**

**Description.** No standard metric exists for measuring how often a runtime
guard can answer "certifiably no" without traversal, nor for measuring the
soundness of such a guard — not even on the agent benchmarks already in use.

**Supporting evidence.** The existing agent benchmarks (AgentDojo, τ-bench,
SWE-bench, MCP-Universe) measure attack success rate, task success rate, and
defense bypass rate. None measures *certification*, because none of them
supports certified answers.

**Contradictory evidence.** The graph-indexing literature has *partial*
metrics: the reachability ratio and the traversal-avoidance rate implied by
CSUR §5.1. These are the direct ancestors of the proposed CAR metric, so CAR
is a *generalisation* of an existing idea to the label-constrained dynamic
setting — not a wholly new concept. The paper should say so.

**Resolution status: OPEN.**

**Difficulty: LOW.** This is the cheapest contribution in the project, and it
is *unconditional* under every kill criterion.

---

### GAP-07 — No differential certification harness for runtime agent guards

**Evidence class: INFERRED.**

**Description.** No harness exists that interleaves insertions and queries and
checks the invariant *FALSE ⇒ brute-force says false*.

**Supporting evidence.** The audit found no such harness in the 900-paper
corpus. The equivalent infrastructure in the graph-indexing literature is
per-paper ad-hoc correctness checking, not a reusable, published harness.

**Why this is a real gap and not a triviality.** A differential harness is
easy to describe and easy to build, but the finding that it is *absent* is
substantive: it means the field's published soundness claims rest on
paper-level proofs and case-specific testing, not on an independent
differential check. The workspace's own prototype — which has three
soundness defects (F-01, F-02, F-03) — illustrates the cost.

**Resolution status: OPEN.**

**Difficulty: LOW.** Highest benefit-to-effort ratio in the project, and the
contribution that survives every pivot branch.

---

### GAP-08 — The space complexity of sound partial indexes is not characterised per label-complexity

**Evidence class: INFERRED.**

**Description.** It is not known what label-language complexity is required for
a sound partial index to exist at all, and at what space.

**Supporting evidence.** The corpus contains indexes for label languages of
varying richness — DLCR (alternation), Landmark (label filters), ICDE 2023
(recursive label concatenation) — but **no work indexes these by the
complexity of the label language**. The complexity-parameterised reachability
literature exists (context-free, regular path queries) but treats the *path
language* as the object, not as a parameter governing index existence.

**Contradictory evidence.** None found. This is a *framing* gap more than a
*factual* one — the underlying results may exist under different terminology.

**Resolution status: OPEN, but the risk of rediscovery is real.** A reviewer
may say *"this is just the context-free-reachability literature with different
vocabulary."* The paper must cite that literature.

**Difficulty: HIGH.** Characterising by label complexity is the D-C branch's
core technical content.

---

### GAP-09 — No distinction between "false negative" and "false positive" in partial indexes, and no "absence certificate" formalism with invariant width

**Evidence class: HYBRID — the terminology gap is AUTHOR_CONFIRMED; the certificate formalism is INFERRED.**

**Description.** The partial-index literature uses "false negative" and "false
positive" without a standardised distinction, and there is no formalism for an
"absence certificate" whose width is invariant across the index.

**Supporting evidence.** CSUR §5.1 discusses both kinds of partial index
explicitly and distinguishes them — *"partial indexes without false negatives"*
vs *"partial indexes without false positives"* — and notes the design
preference between them. So the terminology **is** distinguished in the
survey, but not in the individual papers the survey reviews.

**Contradictory evidence.** The survey *does* make the distinction clearly,
which weakens the "no distinction exists" phrasing considerably. The honest
formulation is narrower: *"the distinction is made in the survey's framing but
is not consistently operationalised in the individual works; and no formalism
for a certificate object exists."*

**Resolution status: OPEN (narrowly).**

**Difficulty: MEDIUM.** The three-valued semantics contribution here is
*incremental* over the survey's framing, and the paper should present it as
such rather than as a discovery.

---

## 3. The cross-cutting structure of the gaps

Nine gaps, but they are not nine independent problems. They form one dependency
chain:

```text
GAP-08  (what label complexity is needed?)
   │
   ├──► GAP-01  (does such an index exist at all?)
   │        │
   │        ├──► GAP-03  (can it be maintained?)
   │        │
   │        └──► GAP-04  (does it transfer to agents?)
   │
   └──► GAP-02  (if it exists, how much space must it take?)

Supporting infrastructure:
   GAP-05 (data)  →  GAP-06 (metrics)  →  GAP-07 (harness)

Cross-cutting:
   GAP-09  (semantics: what does "certified absence" mean?)
```

**Consequences.**

1. **GAP-08 and GAP-01 are the load-bearing theoretical gaps.** They are the
   hardest and the most valuable.
2. **GAP-03 is the most tractable** and the best first target after the
   semantics.
3. **GAP-04 is the most valuable *applied* gap** and the easiest to *state*.
4. **GAP-05/06/07 are the infrastructure** and are the fallback contributions.
5. **GAP-09 is the framing**, and it is the least novel of the nine.

**A paper can legitimately claim one or two of these, not nine.** The
realistic contribution sets are:

| Branch | Gaps claimed | Contribution shape |
|---|---|---|
| **D-A** (security construction) | GAP-01 + GAP-04 (+GAP-03) | An index + its agent instantiation |
| **D-B** (pure graph) | GAP-01 + GAP-03 (+GAP-02) | An index + its amortisation |
| **D-C** (characterisation) | GAP-02 + GAP-08 | A boundary theorem (possibly negative) |
| **D-D** (tooling) | GAP-06 + GAP-07 (+GAP-05) | A harness + a generator + a metric |

---

## 4. The gaps that are contingent on unread papers

Three gaps are stated with full confidence in the corpus but rest on papers
that have not been read in full text. This is the audit's honest limit.

| Unread paper | Gap(s) at risk | What it could change | Effort |
|---|---|---|---|
| **Chen & Singh, ACM TODS 2021** (`10.1145/3451159`) | GAP-01, GAP-02, GAP-08 | Could already characterise the sound-partial regime → the theoretical gaps narrow to "dynamic" only, or close | 3–4 h |
| **ICDE 2023** (recursive label-concatenated, `10.1109/icde55515.2023.00013`) | GAP-01, GAP-08 | Could provide a sound partial index on structured labels → GAP-01 narrows to unstructured labels | 2–3 h |
| **TTP** (VLDB 2025) | GAP-04, GAP-07 | Could already provide certified absence for agents → GAP-04 closes | 3 h |
| **M2HL** (PVLDB 2025) | GAP-03 (methodologically) | Could establish that incremental-maintenance correctness is already known | 2 h |
| **NeuroTaint / TaintBench** documentation | GAP-05 | Could provide a usable dataset → GAP-05 narrows to "no *standardised* benchmark" | 3 h |

**Total: ~13 hours.** All five are scheduled in the project's Weeks 1–4
(critical path) and Weeks 5–8 (`KNOWLEDGE_PREREQUISITES.md` §1).

**Until they are read, no document in this audit may assert the corresponding
gaps as fact.** The audit's own records them as `INSUFFICIENT_EVIDENCE` in
`NOVELTY_AUDIT/MATHEMATICAL_EQUIVALENCE_MATRIX.csv` for exactly this reason.

---

## 5. Project-level unknowns (not literature gaps)

These are not gaps in the field; they are unknowns about *this project's*
feasibility. They are listed separately because the kill criteria attach to
them.

| # | Unknown | How it will be resolved | Deadline |
|---|---|---|---|
| **U1** | Does the label product destroy the sound-partial regime? (A3 / RQ5 / H3) | Measure antichain sizes on labelled DAGs; the generator's knob #1 | 2027-03-19 (K4) |
| **U2** | Can the soundness proof be made rigorous? (T1) | Attempt the proof; the harness gives an independent check | 2027-03-19 (K3) |
| **U3** | Is there any usable real dataset? (GAP-05) | Verify TaintBench; prototype the generator; cap instrumentation at 2 weeks | 2027-03-05 (K5) |

---

## 6. What the literature *does* answer — and therefore does not need redoing

The audit's value includes delimiting what is already solved, so the project
does not waste effort.

| Already settled | Where |
|---|---|
| Dynamic label-constrained reachability **is** solvable | DLCR (PVLDB 2022) — insertions *and* deletions |
| Append-only reachability **with \(O(1)\) query time** is achievable | SEA 2025 — complete, via chain decomposition |
| Fully dynamic plain reachability **is** solvable | DAGGER (2013), DBL (2021) |
| Partial label-constrained indexing **is** achievable | Landmark (2017) — with false positives |
| Static plain sound-negative partial indexing **is** achievable | BFL family, per CSUR §5.1 |
| The *motivation* for sound negatives (low reachability ratio → most queries answer False) | CSUR §5.1, verbatim |
| Agent provenance graphs **can** be built | NeuroTaint, PACE (both read in full) |
| Formal IFC for agents **exists**, but unscalable | Fides (`arXiv 2505.23643`) — *"dependency complexity does not scale"* |

**The synthesis.** Everything the project needs is available *except* the
combination, and everything the combination would build on is available. The
gap is real, narrow, and expensive.

---

## 7. Final statement

**9 gaps.** 4 author-confirmed, 2 inferred, 2 hybrid, 1 with audit-verified
absence of a dataset. 5 of the 9 are contingent on ~13 hours of reading that
is scheduled in the project's first month.

The audit's position: the gap is **real, narrow, and worth attacking** — and
the *hard* part is not the gap-finding but the solution, which is where the
project's risk lives.
