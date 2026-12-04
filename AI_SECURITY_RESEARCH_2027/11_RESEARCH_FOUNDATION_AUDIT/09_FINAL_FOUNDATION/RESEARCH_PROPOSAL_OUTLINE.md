# RESEARCH PROPOSAL OUTLINE — Phase 14

**Purpose.** A structural outline for the proposal the author will write after
the Week-4 decision point. It is a *skeleton with content guidance and
defensive notes*, not a draft paper. No results, no data, no claims.

**Framing warning.** The outline below is written for the **primary direction
(D-A)**. If K1 or K2 fires, use §8's pivot tables — the section *order* changes
materially between a graph-theory paper and a security paper.

---

## 1. Front matter (pages 1–2)

- **Title.** Working: *"Certified Absence: Sound-Negative Indexes for Dynamic Label-Constrained Reachability in AI-Agent Provenance Graphs."*
  - Note the title deliberately leads with the *property* (certified absence),
    not the acronym. If the D-B pivot fires, drop the agent clause.
- **Abstract** — 150–200 words. Must contain: problem, why negatives are the
  common case, the gap, the contribution *as an intention*, the evaluation
  *plan*.
  - **Defensive note:** do not write "we show" / "we prove" in the abstract
    until the proofs exist. Write "we investigate" / "we formalise" / "we
    characterise" — and revise upward only when warranted.
- **CCS concepts.** Graph algorithms; Security and privacy → Information flow
  control; Software and its engineering → Software testing; Theory → Graph
  algorithms.
- **Keywords.** reachability indexing; label-constrained reachability; sound
  negative answers; dynamic graphs; AI agent security; information flow control.

---

## 2. Introduction (1.5 pages)

Structure, in order:

1. **Setting.** AI agents take tool calls; each execution step causally depends
   on earlier steps; the resulting graph is an append-only labelled DAG.
2. **The task.** A monitor must decide whether a flow violating a stated policy
   connects two steps.
3. **Why "no" is the hard answer.** Cite the CSUR 2025 survey §5.1: the
   reachability ratio is low, so most queries answer False. *This is the single
   most important sentence in the paper* — it justifies certifying negatives
   rather than positives.
4. **Why existing indexes cannot.** Four sentences, one per comparator:
   - complete indexes (DLCR, SEA 2025) → space \(O(|V||E|)\);
   - tree-cover indexes (GRAIL) → **false negatives**, so their "no" proves
     nothing;
   - landmark indexes → **false positives**, so they can certify a "yes" but not
     a "no";
   - dynamic-but-unlabelled (DAGGER, DBL) → no policy dimension.
5. **The gap.** Quote the survey verbatim (§5.1, both sentences).
6. **Contributions.** As a list of *intended* contributions, with the branch
   caveat.
7. **Scope and non-claims.** State explicitly what is not claimed (no
   deployment, no real-agent evaluation unless K5 succeeds, no comparison on
   proprietary data).
8. **Organisation.**

**Defensive notes.**
- A hostile reviewer will ask *"isn't this just DLCR with a different
  summary?"* — §2.4 and §5 must answer this crisply.
- Another will ask *"why not just run the analysis?"* — the answer is
  asymptotic + certification; make it concrete with the break-even metric.

---

## 3. Background and related work (2 pages)

| Subsection | Content | Must cite |
|---|---|---|
| 3.1 Reachability indexing | tree-cover → landmark → hash-based; the space/time/precision trade | GRAIL, Landmark, P2H+, DLCR |
| 3.2 Dynamic reachability | insertion-only vs. insert-and-delete; amortisation | SEA 2025, DAGGER, DBL |
| 3.3 Label-constrained reachability | monotone/conjunctive/regular label languages; the product construction | DLCR, TODS 2021, M2HL |
| 3.4 Certified / partial answers | bounded-visit semantics, three-valued answers | FMR, TODS 2021 |
| 3.5 AI-agent security monitoring | taint tracking for agents; the heuristic-vs-certified distinction | NeuroTaint, TTP, Fides, PACE, NeuroTaint |
| 3.6 IFC and provenance | static lattice IFC vs. dynamic path-sensitive | Myers–Liskov, Schneider, the provenance-DAG lineage |

**Defensive note.** Related work is where novelty claims get falsified by a
reviewer. Cite the *closest* competitor and state the difference explicitly.
Do not bury TODS 2021 or TTP — burying them makes the rejection worse, not
better.

---

## 4. Preliminaries (1 page)

- Notation: \(G_t = (V_t, E_t, \lambda_t)\), append-only.
- Label languages \(\mathcal{L}\), policy \(\mathcal{P}\).
- The three-valued semantics: TRUE / FALSE / UNKNOWN, with the **soundness
  condition** as a boxed definition.
- The index abstraction: store \(S\), decision procedure \(\pi\); the soundness
  requirement on \(\pi\).
- Explicit statement: **this is a re-formalisation of existing semantics**, not
  a new one, unless §5 claims otherwise.

**Defensive note.** Do not over-claim novelty in the preliminaries. A reviewer
who spots that the semantics is FMR's bounded-visit semantics under a new name
will discount the whole paper. Position it as *"the semantics generalises
bounded-visit reachability to the label-constrained setting; the contribution
is the index and the characterisation, not the semantics."* — unless the
generalisation is itself non-trivial, in which case say so with a lemma.

---

## 5. The approach (2.5–3 pages)

This is the paper's technical centre. Structure:

### 5.1 Design principle

> Soundness of a *negative* answer requires storing a **superset** of the
> reachable structure. This is the same requirement that makes
> abstract-interpretation over-approximations sound, and it is why partial
> sound-negative indexes are possible at all — and why they cost space.

State it as a *design principle*, with a one-paragraph justification, and cite
the over-approximation lineage.

### 5.2 The index

- The summary structure: per-node antichains over label sets.
- The join operation and its monotonicity.
- The antichain normalisation and why it preserves the *superset* property.
- Space: \(O(|V| \cdot f(|\mathcal{P}|))\).

### 5.3 Maintenance

- Append-only insertion in topological order.
- The immutability discipline: each node's summary computed once.
- The **epoch/freshness condition** — the mechanism that keeps `FALSE` sound
  after later insertions. Present it as a named, checkable predicate.

### 5.4 Query processing

- The three-way branch: TRUE / FALSE / UNKNOWN, with the FALSE branch carrying
  the certification argument.
- Complexity: query time and the FALSE-detection condition.

### 5.5 Worked example

One small labelled DAG, 6–8 nodes, showing: the query, the summaries, the
three outcomes, and — importantly — one query that correctly returns
**UNKNOWN**. The UNKNOWN case must be shown, because it is the honest
limitation and reviewers will look for it.

**Defensive notes.**
- The soundness argument must appear *here*, informally, and formally in §6.
  A soundness property that only appears as a theorem statement is a red flag.
- Do not present the algorithm pseudocode without stating its worst-case cost
  and its amortised cost separately.

---

## 6. Theoretical results (2 pages) — *or the pivot*

| Result | Statement | Notes |
|---|---|---|
| **T1** | Soundness theorem | Must be complete. Any gap here is fatal to the paper. |
| **T2** | Space characterisation | \(O(|V| \cdot f(|\mathcal{P}|))\) |
| **T3** | Lower bound / impossibility | If H3 holds, this is the paper's headline |
| **T4** | Amortised update bound | If H4 holds |
| **T5** | Maximality of the three-valued semantics | Stretch goal; cut if time-constrained |

**Defensive notes.**
- If the proof of T1 does not close, **do not submit the constructive paper**.
  Pivot to the D-C characterisation, where a partial result is still a result.
- Every lemma needs its own proof; "it is easy to see that" is the sentence a
  reviewer hunts for.
- State the assumptions of every result *in the theorem statement*, not in the
  prose before it.

---

## 7. Evaluation plan (2 pages)

**Write this as a plan, not as results.** The proposal precedes the
experiments.

### 7.1 Metrics

- **CAR** (Certified Absence Rate) — the primary metric, with its definition
  and the note that the definition is itself a contribution.
- **Soundness rate** — must be 1.0; a hard constraint.
- True-answer latency; FALSE-answer latency; UNKNOWN rate.
- Index space (bytes/node) vs. DLCR.
- Amortised per-insertion cost.
- **Break-even point** vs. brute-force DFS.

### 7.2 Baselines

Brute-force DFS (oracle) · DLCR · SEA 2025 · Landmark · DAGGER · DBL.

### 7.3 Datasets

- Standard graph benchmark families (as used by the baselines).
- **Synthetic labelled DAGs** with a published generator and controllable
  label-product size (the committed floor, per K5).
- Agent traces — *only if* the instrumentation route succeeds; otherwise
  explicitly out of scope with the reason given.

### 7.4 Threats to validity

State them yourself, first: label-product representativeness, synthetic-graph
unrealism, baseline configuration fairness, the fact that the certified-negative
benefit depends on the reachability ratio, and the fact that the security claim
is conditional on the provenance model being faithful.

**Defensive note.** A proposal that lists its own threats to validity is
stronger than one that lists only successes. It also pre-empts the reviewer's
question, so they spend their effort on something else.

---

## 8. Pivot tables by branch

| Branch | Primary venue | Section order changes | What gets cut |
|---|---|---|---|
| **D-A** (security claim holds) | IEEE S&P / USENIX Security | §5 → agent model & threat model first; §7 → agent-relevant datasets first | Graph-space discussion; exhaustive index taxonomy |
| **D-B** (pure graph) | PVLDB / ACM TODS | §5 leads with the index; §3 shortens the security subsection to one paragraph | The whole agent framing; the security threat model |
| **D-C** (characterisation) | ACM TODS / ICALP / ESA | §5 becomes a *boundary* analysis, not an algorithm; §6 becomes the paper | The constructive algorithm; the evaluation plan shrinks to case studies |
| **D-D** (tooling) | Artefact / ICST / RAID | Paper becomes a *specification + harness* paper; §5 = the harness; §6 = the defects found | The index; the theory |

**Under no branch write a hybrid paper.** The audit's assessment stands: a
paper aimed simultaneously at graph-algorithm and security reviewers fails both.

---

## 9. Conclusion (0.5 page)

Restate: the gap (quoted from the survey), what was contributed, what was
*not* claimed, and the open problems left. No hype, no "we are the first to".

---

## 10. Appendices

- A: Full proofs of the lemmas.
- B: The reference semantics and the harness specification.
- C: The synthetic generator's parameters and the label-product control knobs.
- D: The complete baseline configuration.
- E: The reproducibility checklist (artefact evaluation).
- F: The negative results — what was tried and did not work. **Include this;
  it is unusual and it is valuable.**

---

## 11. Writing discipline (for the author)

1. **Write T1's proof first**, before any prose. If it does not close, the
   framing changes before the prose is written.
2. **Never write "first", "novel", "no prior work".** Write "to our knowledge,
   in the literature surveyed under the protocol in `01_SEARCH_PROTOCOL/`" and
   footnote the scope. The audit's evidence supports a *gap*, not a priority
   claim.
3. **Every claim about the state of the art gets a citation with a page/section.**
4. **Every number in the final paper comes from a run.** No illustrative
   numbers, even in a draft, unless flagged as hypothetical.
5. **Include the UNKNOWN cases.** The paper's credibility comes from stating
   what it cannot do.
6. **Keep the acronym usage minimal.** "SARC" and "APEX" appear in the
   proposal; they should appear at most once each in the final paper. Papers
   that lean on project acronyms read as marketing.
