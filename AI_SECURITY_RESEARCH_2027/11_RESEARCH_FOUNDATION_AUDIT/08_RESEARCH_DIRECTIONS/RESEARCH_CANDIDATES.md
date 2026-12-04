# RESEARCH CANDIDATES — Phase 13

**Twelve directions**, derived from the audited gaps (`07_RESEARCH_GAPS/`), the
novelty audit (`05_NOVELTY_AUDIT/`), the dataset audit (`06_DATASET_AUDIT/`),
and the CSUR survey's own list of open challenges.

**Scores:** `RESEARCH_SCORING.csv` (1–5 per criterion, weighted).
**Ranking:** `SENSITIVITY_ANALYSIS.md`.

---

## D-A — SARC/APEX as currently framed

**Proposed title.** *Sound Absence Certificates for Label-Constrained
Reachability in Dynamic AI-Agent Provenance Graphs*

**Research problem.** Given an append-only provenance DAG of AI-agent
executions with labelled edges, answer policy-constrained reachability queries
with a guarantee that a negative answer is *certified* (no false negatives).

**Research gap.** GAP-01 (algorithmic), GAP-09 (mathematical).

**Research questions.**
1. Can a partial index on a dynamic labelled DAG certify negatives without
   materialising the closure?
2. What is the space lower bound for such an index?
3. Can maintenance be amortised under append-only insertion?

**Mathematical foundation.** Lattice of label sets (inclusion order);
monotone data-flow framework; the soundness property as a lattice homomorphism
into a three-valued domain \(\{\top, \bot, \bot_{\text{unk}}\}\).

**Proposed methodology.** Define the three-valued semantics formally; design the
partial index over antichains of admissible label sets; prove soundness by
induction on the insertion sequence; derive the space bound; implement a
prototype; validate with a differential fuzz harness.

**Potential theoretical contribution.** The first partial, dynamic,
label-constrained reachability index whose negative answers are certified; plus
a space-time characterisation of the sound-partial regime.

**Potential practical contribution.** A runtime guard for agent provenance graphs
that can answer "no policy-violating flow exists" without re-running the flow
analysis.

**Required datasets.** None for the theory. For evaluation: labelled synthetic
DAGs (generators published) plus, if the instrumentation route is taken,
instrumented agent traces.

**Required computational resources.** A single workstation; experiments are
graph-indexing scale, not deep-learning scale. No GPU.

**Required knowledge.** Graph reachability indexes; amortised analysis;
lattices/abstract interpretation; space-time lower bounds; IFC basics.

**Expected difficulties.** The label product may destroy the small-reachable-set
property that makes the sound-partial design viable in the plain case.

**Risks.** (i) TODS 2021 may already have it (THREAT-6). (ii) TTP may show
certified absence is unattainable for agents (THREAT-10). (iii) No suitable
dataset exists (GAP-05). (iv) The current prototype is not sound (F-01..F-03).

**Scope limitations.** One author, 52 weeks: single-machine, single-label-family
policy language, append-only only.

**Estimated feasibility for one researcher in 52 weeks.** Moderate. Requires
Weeks 1–4 for the three decisive readings and Weeks 9–16 for the harness before
any empirical claim.

**Potential publication venues.** IEEE S&P / USENIX Security (if the security
contribution holds), ACM TODS or PVLDB (if it is primarily an indexing result),
ICDE, VLDB Journal.

---

## D-B — Pure graph-algorithms framing

**Proposed title.** *Partial Label-Constrained Reachability Indexing with
Certified Negatives on Dynamic Graphs*

**Research problem.** Identical to D-A, minus the agent instantiation.

**Why it is a separate direction.** It removes the two largest risks — the
dataset gap (GAP-05) and the security-validity question (THREAT-10) — and
concentrates everything on the indexing contribution.

**Research gap.** GAP-01, GAP-02, GAP-03.

**Mathematical foundation.** Same as D-A.

**Required datasets.** Synthetic labelled DAGs only. This is sufficient for an
indexing paper: the baselines (DLCR, SEA 2025, Landmark, DAGGER, DBL) are all
evaluated on standard graph benchmarks, so the comparison is apples-to-apples.

**Expected difficulties.** Same technical risk as D-A (the label product), minus
the security-review risk.

**Risks.** (i) A pure-indexing paper is judged by PVLDB/TODS standards on
theory and experiments, with less tolerance for an incomplete story. (ii) The
application motivation is weaker, which affects motivation-related reviews
but not the core evaluation.

**Estimated feasibility.** Moderate-to-good. This is the **lowest-risk
full-version** of the project.

**Potential publication venues.** PVLDB, ACM TODS, ICDE, VLDB Journal, EDBT.

---

## D-C — Negative-result-first framing (risk-hedged)

**Proposed title.** *Impossibility Boundary for Sound-Negative Partial
Label-Constrained Reachability Indexes*

**Research problem.** Characterise exactly when a partial reachability index can
certify negatives on a dynamic labelled DAG, and prove where the boundary lies.

**Research gap.** GAP-02 (the lower bound), plus GAP-08.

**Methodology.**
1. Define a model: dynamic labelled DAG, partial index, sound-negative
   requirement, adversarial workload.
2. Prove an impossibility: if the label set is sufficiently expressive
   (e.g. contains a free group), no subquadratic sound-partial index exists.
3. Prove a matching constructive result under a restricted label model.
4. Characterise the boundary.

**Why this is attractive.** CE-4 (in `05_NOVELTY_AUDIT/COUNTER_EVIDENCE.md`)
identifies exactly this as the plausible outcome. If the project is going to
discover a negative result, it should be *designed* to discover one — a
characterisation paper is then a publishable contribution rather than a failed
attempt.

**Expected difficulties.** Lower-bound proofs are hard to make tight. A weak
lower bound is not publishable at a top venue.

**Risks.** (i) A tight lower bound may be out of reach for one author in 52
weeks. (ii) A negative result needs a matching positive to be a strong paper.

**Estimated feasibility.** Moderate. Lower-risk in the sense that a *partial*
result is publishable at a good venue.

**Potential publication venues.** ACM TODS, ICALP, ESA, STOC (as a stretch),
ICALP.

---

## D-D — Measurement and tooling framing (the floor)

**Proposed title.** *Three-Valued Semantics and a Differential Certification
Harness for Agent Runtime Monitors*

**Research problem.** The AI-security literature has no standard way to check
whether a runtime agent monitor's "clean" verdict is actually correct, because
there is no ground-truth oracle.

**Research gap.** GAP-06 (metrics), GAP-07 (harness), and a real part of GAP-04.

**Methodology.**
1. Define a reference semantics for provenance reasoning (TRUE/FALSE/UNKNOWN).
2. Build a differential harness: random agent-trace generator, random policy,
   instrumented reference implementation (brute-force DFS over the trace), and a
   checker that flags any monitor that answers `FALSE` when a path exists.
3. Apply the harness to existing public agent monitors (NeuroTaint, PACE, TTP
   where code is available) and report what it finds.
4. Propose a minimal reporting standard for agent security monitors
   (declare the semantics; report the soundness rate).

**Why it matters independently.** The audit found that the project's own
prototype fails its own soundness property (F-01..F-03). A harness that
detects exactly that class of defect is immediately useful, and it is needed
regardless of which of D-A/D-B/D-C is chosen.

**Risks.** Low novelty; likely a workshop or short paper on its own.

**Estimated feasibility.** **High.** This is the highest-probability deliverable
in the entire set.

**Potential publication venues.** IEEE S&P workshops, RAID, ACM CCS
workshops, ICST, or as a *tool section* within D-A/D-B.

---

## D-E — Pure security framing

**Proposed title.** *Certified Absence for Agent Provenance: Extending Fides/TTP
Information-Flow Control with a Sound Negative Answer*

**Research gap.** GAP-04.

**Rationale.** If the graph-indexing contribution is judged too narrow for a
security venue, the security contribution could carry the paper: give the
security community a *certified absence* primitive that the current heuristic
monitors (NeuroTaint's LLM judge) cannot provide.

**Risks.** (i) Blocked by THREAT-10 (TTP unread). (ii) Crowded field: Fides,
CaMeL, NeuroTaint, TTP, Progent, VEPA, ActGov, AgentArmor, VeriGuard, RoMA.
(iii) The author would be building on a rapidly moving area with no fixed
baseline.

**Estimated feasibility.** Low-to-moderate. The crowding is the problem, not the
technical difficulty.

**Potential publication venues.** IEEE S&P, USENIX Security, ACSAC, RAID.

---

## D-F — Benchmark framing

**Proposed title.** *A Benchmark for Agent Provenance Reasoning with
Ground-Truth Reachability Labels*

**Research gap.** GAP-05.

**Rationale.** GAP-05 is the project's most binding constraint. A benchmark with
*certified* ground-truth reachability labels over agent traces would (i) make
D-A's evaluation possible without a 10-week instrumentation effort, and (ii) be
useful to the community.

**Risks.** (i) A single-author benchmark is unlikely to be adopted without
community traction. (ii) Building certified ground truth requires a reference
semantics — which is D-D's work — so D-F depends on D-D. (iii) Low novelty
score.

**Estimated feasibility.** Moderate. Mostly engineering.

**Potential publication venues.** NeurIPS Datasets & Benchmarks, ICST, or as an
artefact paper (ACM artefact available).

---

## D-G — General regular path constraints (NOT RECOMMENDED)

CSUR §5.2: *"Designing reachability indexes for queries with more general path
constraints is an open research direction."* But the same survey notes that
**no existing index supports general constraints** and that existing approaches
target only alternation- or concatenation-based subclasses. Automata-heavy;
zero security content; high risk of non-completion in 52 weeks.

**Verdict: out of scope.** Retain as a "future work" citation.

---

## D-H — Streaming / sliding-window reachability (NOT RECOMMENDED)

CSUR §5.1 names the BIC model as promising for sliding-window reachability
indexes. But BIC supports edge deletion, which **contradicts the append-only
provenance model** that is the project's premise. Structurally incompatible.

**Verdict: out of scope.** Retain as a "future work" citation.

---

## D-I — Parallel / GPU index construction (NOT RECOMMENDED)

CSUR §5.4. Engineering-heavy, low novelty, requires GPU hardware the project
may not have, and zero security content.

**Verdict: out of scope.**

---

## D-J — GDBMS integration (NOT RECOMMENDED)

CSUR §5.5. Requires shipping a complete graph engine; an engineering project,
not a research contribution. The survey explicitly describes it as
*largely unexplored* — which is true, and also the reason it is unsuitable for
one author in 52 weeks.

**Verdict: out of scope.** Retain as a "future work" citation.

---

## D-K — Incremental agent-trace provenance construction (ENABLING WORK)

Instrument an agent framework (e.g. one of the seven accessible benchmark
environments: AgentDojo, tau-bench, MCP-Universe) to emit a causal provenance
DAG with edge labels and ground-truth reachability.

**Status.** Not a standalone paper. It is the artefact that makes D-A's
evaluation possible. Estimated 6–10 weeks — which is why D-A's schedule is
tight.

**Verdict: enabling work, contingent on the D-A path being taken.**

---

## D-L — Property-graph / policy-predicate reachability (FUTURE WORK)

CSUR §5.3: *"indexing property graphs for reachability has not been studied and
remains an important challenge."* A different data model; the natural
"future work" paragraph for D-B.

**Verdict: future work.**

---

## Summary table

| ID | Direction | Score | Priority | Blocks on unresolved readings? |
|---|---|---|---|---|
| D-A | SARC/APEX as framed | 4.010 | PRIMARY_CANDIDATE | Yes (THREAT-6, 10) |
| D-B | Pure graph-algorithms framing | 4.000 | PRIMARY_ALTERNATIVE | Partially (THREAT-6, 7) |
| D-C | Impossibility-boundary framing | 3.990 | RISK_HEDGED_VARIANT | Partially (THREAT-6, 7) |
| D-D | Semantics + differential harness | 3.790 | FEASIBLE_FALLBACK / FLOOR | No |
| D-F | Benchmark | 3.710 | FEASIBLE_FALLBACK | No |
| D-E | Pure security framing | 3.580 | SECURITY_FOCUSED_VARIANT | Yes (THREAT-10) |
| D-G | General regular constraints | 3.500 | OUT_OF_SCOPE | — |
| D-L | Property graphs | 3.450 | FUTURE_WORK | — |
| D-K | Trace instrumentation | 3.240 | ENABLING_WORK | — |
| D-H | Streaming / BIC | 3.190 | OUT_OF_SCOPE | — |
| D-I | Parallel / GPU | 2.580 | OUT_OF_SCOPE | — |
| D-J | GDBMS integration | 2.570 | OUT_OF_SCOPE | — |
