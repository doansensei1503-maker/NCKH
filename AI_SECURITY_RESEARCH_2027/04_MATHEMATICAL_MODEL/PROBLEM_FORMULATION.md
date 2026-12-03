# Problem Formulation — Sound Absence Certification for Label-Constrained Reachability

**Version:** 1.0 · **Date:** 2026-12-03

---

## 1. The operational problem

A runtime information-flow monitor for an AI agent must decide, **at each sink invocation**,
whether the sink's arguments are tainted by an untrusted source. Doing this exactly requires a
reachability search over the episode's provenance DAG with the policy's taint-bearing label set
\(\Psi\). On real episodes the DAG grows to thousands of vertices, and the naive traversal
dominates the monitor's cost — the reason NeuroTaint falls back to a *heuristic* cost-control
rule ("one extra LLM call per sink invocation") rather than to a principled skip condition.

The monitor therefore needs a **cheap, sound** way to answer:

> "Given source \(s\), sink \(t\), and taint-bearing label set \(\Psi\), is there **no**
> policy-relevant influence path from \(s\) to \(t\)?"

When the answer is *no* **with certainty**, the monitor may skip the expensive analysis. The
crucial word is *with certainty*: an unsound skip is a security breach.

## 2. Formal statement

### Problem SARC (Sound Absence Certification for Reachability)

**Input.**
* A provenance DAG \(G=(V,E,\Sigma)\) built incrementally by edge insertions.
* A workload \(\mathcal{W}=\{(s_i,t_i,\Psi_i)\}_{i=1}^m\) of LCR queries (source, sink, policy
  label set).
* A **memory budget** \(B\) (number of index entries), and an optional per-query time budget.

**Output.** A data structure \(\mathcal{I}\) answering each query with TRUE / FALSE / UNKNOWN, such
that

\[
\boxed{\;\mathcal{I}.query(s,t,\Psi)=\texttt{FALSE}\;\Rightarrow\;Q(s,t,\Psi)=\texttt{false}\;}
\tag{Soundness}
\]

(TRUE must also be truthful; UNKNOWN obliges the caller to traverse.)

**Objective.** Maximise the *certified-absence rate*

\[
\text{CAR}(\mathcal{I},G,\mathcal{W}) =
\frac{\#\{i:\ \mathcal{I}.query_i=\texttt{FALSE}\ \wedge\ Q_i=\texttt{false}\}}
     {\#\{i:\ Q_i=\texttt{false}\}}
\]

subject to \(|\mathcal{I}| \le B\), while minimising

\[
\text{ResidualCost}(\mathcal{I},G,\mathcal{W}) =
\frac{\#\{i:\ \mathcal{I}.query_i=\texttt{UNKNOWN}\}}{\#\{i:\ Q_i=\texttt{false}\}}
= 1-\text{CAR},
\qquad
\text{Latency}(\mathcal{I}) = \text{amortised per-query cost}.
\]

**Dynamic version.** After each edge insertion \(e_m\), the index must be updated; we charge the
update cost to the amortised per-query latency.

### Remark 2.1 (Why "partial" and "no false negatives" together is the right design point)

Three regimes exist for answering LCR queries:

| Regime | Cost | Guarantee |
|---|---|---|
| Brute-force traversal | \(O(|E|)\) per query | exact |
| Complete index (DLCR-style) | \(O(|V|\cdot|E|)\) build, \(O(|V|^2)\) space | exact |
| **Partial index** | tunable | **sound negatives only** (no false negatives) |

The complete index is exact but expensive: the path-constrained variant DLCR
(Comin & Petri, ICALP 2019, LNCS 10726, pp. 5–17) stores \(O(|V|\cdot|E|)\) entries — the
\(\Theta(|V|\cdot|E|)\) bound is exactly the DLCR bound. It is also *the* index the CSUR 2025
survey (§5.1 open challenge) singles out as the exemplar of the "complete index" cost problem.
The partial index with sound negatives occupies the useful middle: it may not answer every query
but it never answers wrongly, and it is *dramatically* cheaper. **The research question is how to
maximise CAR at a given budget B — that is the algorithmic core.**

## 3. The three research questions

**RQ1 (Construction).** *For a given budget \(B\), what index \(\mathcal{I}_B\) maximises CAR?*
This is the main algorithmic contribution. The answer must be stated as a theorem, not a heuristic.

**RQ2 (Optimality).** *What is the worst-case space lower bound for any sound index?*
Without this, RQ1 has no notion of "good". This is the mathematical contribution.

**RQ3 (Security instantiation).** *Does certified absence actually convert into a provable skip in
a real agent runtime, and at what cost saving?*
This is the empirical contribution and the reason the paper matters to AI Security.

## 4. Threat model

### Assumption T1 (Append-only provenance). The provenance graph is a DAG that grows by edge
insertion. Edges are never deleted within an episode. Rationale and evidence: PACE
(arXiv 2610.01349) Definition 1 — *"Proposals, outcomes, blocks, cancellations, and uncertain
dispatches are appended and never rewritten"*; NeuroTaint (arXiv 2604.23374) §4.1 — DCPG is
*"constructed incrementally"*. This is a property of the domain, not a convenience.

### Assumption T2 (Static label alphabet). The label set \(\Sigma\) is fixed for the episode and
small (\(k = \|\Sigma\| \in [4, 16]\) in our instantiation). Label changes (e.g. re-classifying a
source as trusted) are modelled by *epochs* (see `DEFINITIONS.md` §7).

### Assumption T3 (DAG, not general digraph). Provenance is acyclic in time: an event cannot
cause itself. This gives a topological order and enables reverse-topological dynamic programming.

### Assumption T4 (Policy-anchored queries). Each query's label set \(\Psi\) comes from a *policy*,
and the set of distinct policies is small (typically 1–3 per deployment). This is the key
*workload* assumption: it means we may **partition the query set by policy** and specialise.

### Assumption T5 (Bounded working set). A single episode has at most \(n = |V| \le 10^5\) events
and \(m = |E| \le 5\cdot10^5\) causal edges; the number of distinct (source, sink) pairs queried
is \(q \ll nm\).

## 5. Non-goals

* **Not** a complete exact LCR index (DLCR already is; and it is expensive).
* **Not** a full dynamic index supporting deletions (would break the append-only model; epoch
  mechanism covers revocation approximately — see `DEFINITIONS.md` §7).
* **Not** a semantic/embedding-based taint analysis (that is the AI-security contribution of
  NeuroTaint/PACE; our contribution is the *systems/algorithms* layer underneath).
* **Not** a runtime-verification engine replacement; we produce a *query index* to be embedded in
  one.
* **Not** a claim about LLM-output correctness. We certify *absence of influence paths*, which is
  a strictly weaker (and sound) claim than "the sink is safe".

## 6. Relation to standard problems

The LCR query family is a special case of **regular path queries** (RPQ) — here the regular
expression is the label set \(\Psi\) interpreted as "any word over \(\Psi\)". The no-false-negative
partial indexing problem for RPQs is precisely the open challenge recorded in:

> Zhang, Bonifati & Özsu, *Graph Reachability Queries: A Practical Survey*, **ACM CSUR** 58(6),
> Art. 156, 2025, §5.1 (open challenges for path-constrained reachability) — access level:
> metadata + full text retrieved; see `01_LITERATURE_REVIEW/VERIFIED_PAPERS.md` (P-CSUR).

Therefore our problem is **not new as a formal problem class**; the contribution is
(a) the **security instantiation** with an explicit *certified-absence* semantics suited to agent
runtimes, and (b) the **budget-optimal partial construction with a matching lower bound**, which
— to the best of our knowledge, based on the literature reviewed — has not been provided for the
label-constrained case in the append-only dynamic setting.

### Table 6.1 — Reduction map to standard problems

| Standard problem | Reduction | Status |
|---|---|---|
| Dynamic reachability | \(\Psi = \Sigma\) | Strictly special case |
| RPQ | \(\Psi\) ↔ regular expression over labels | Strictly special case |
| DLCR (complete path index) | — | **Upper bound** on CAR (=100 %) and space |
| Node-local closure test | \(\Psi\cap U(s)=\varnothing\) | **Weaker**; recovers only 26.5–39.0 % of negatives |
| Complete target-aware family \(\mathcal{F}(s,t)\) | — | **Upper bound**, exponential in \(k\) |
| Set Cover / Hitting Set | over candidate label sets | Candidate *relaxation*, not an equivalence (needs verification) |
| Abstract Interpretation | conjunctive/boolean domain over labels | Candidate *framing* (§7 of `NOVELTY_REPORT.md`) |
| Datalog / Incremental View Maintenance | — | Framing only; no equivalence claimed |

## 7. The central conjecture

> **Conjecture SARC-1 (Budget-optimal certified absence).**
> There exists a family of partial indexes \(\{\mathcal{I}_B\}_{B\ge1}\) on append-only labelled
> DAGs such that (i) every \(\mathcal{I}_B\) is sound, (ii) \(|\mathcal{I}_B| = O(n\cdot f(k,B))\),
> and (iii) for any sound index \(\mathcal{J}\) with \(|\mathcal{J}| \le B\),
> \[
> \text{CAR}(\mathcal{J},G,\mathcal{W}) \;\le\; \text{CAR}(\mathcal{I}_B,G,\mathcal{W}) + \varepsilon_B(k),
> \]
> with \(\varepsilon_B(k)\to0\) as \(B\to\infty\).
>
> *Status:* **UNPROVED.** This is the paper's central theorem target. It is stated at the level of
> a Pareto bound rather than an exact optimum because the general problem is combinatorial and an
> exact optimum is not expected; the reviewer's demand (see `09_PEER_REVIEW/REVIEWER_1_MATHEMATICS.md`)
> is for a **provable instance of it** (e.g. restricted label algebra), not the full generality.

## 8. Evaluation criteria (pre-registered)

Fixed **before** experiments, to prevent post-hoc selection:

1. **CAR** (certified-absence rate) — primary metric, on genuinely-absent queries.
2. **Soundness violation count** — must be **exactly 0** on every dataset; a single violation
   invalidates the whole approach (the fallback is then unsound).
3. **Space** (index entries, bytes).
4. **Amortised per-query latency** (µs/query), including update cost amortised over insertions.
5. **Build/update time** for the full insertion stream.
6. **End-to-end monitor saving**: wall-clock reduction of the security monitor on agent traces.

Metrics 1–5 are compared against DLCR (complete, exact), brute-force traversal, the node-local
closure test, and the 2-hop-style weak filters (DLCR/P2H+ family). Metric 6 is compared against
NeuroTaint-style per-sink LLM probing.

## 9. Deliverable scope of the paper

The paper will deliver:

1. A **formal model** of certified absence for LCR queries on append-only provenance DAGs
   (`04_MATHEMATICAL_MODEL/DEFINITIONS.md`).
2. A **lower bound** (RQ2): the cost of sound certified absence in the worst case.
3. A **construction** (RQ1) with a **soundness proof** and a **budget/CAR** trade-off theorem.
4. An **amortised update** analysis for the append-only stream.
5. A **security instantiation** with a provable skip rule and an end-to-end evaluation on public
   agent traces.
6. An **open-source, reproducible** implementation with all experiments scripted.

*This document is the formal problem statement. It supersedes earlier informal formulations and is
the authoritative reference for the mathematical model directory.*
