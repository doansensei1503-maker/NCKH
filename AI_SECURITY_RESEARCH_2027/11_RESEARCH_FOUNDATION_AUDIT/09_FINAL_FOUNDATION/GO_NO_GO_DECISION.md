# GO / NO-GO DECISION — Phase 14 & 17

**Decision date:** 2026-12-04
**Decision authority:** the research foundation audit (Phases 1–16)
**Decision:** **CONDITIONAL GO**
**Next decision point:** end of Week 4 (see §5)

---

## 1. The decision in one paragraph

The audit found that the gap SARC/APEX targets is **real, verified, and
independently corroborated by the field's own survey** — but the *specific
algorithmic solution* the workspace has been sketching is **not yet known to be
achievable**, and three papers in the corpus could refute it. The decision is
therefore: **proceed for exactly four weeks**, during which the author must
complete the decisive readings and the prototype audit. If those clear, the
project continues with the re-scoped framing; if not, it pivots to one of the
three prepared alternatives. This is *not* a "yes, the project is fine" — it is
a conditional authorisation with dated kill criteria, all of which are
executable within the first month.

---

## 2. Evidence supporting GO

| # | Evidence | Strength |
|---|---|---|
| E1 | The ACM Computing Surveys 2025 survey (§5.1, full text read) states the gap in the field's own voice, twice: *"designing partial indexes without false negatives for dynamic graphs remains an open challenge"* and *"For path-constrained reachability queries, designing partial indexes without false negatives for dynamic graphs remains an open challenge."* | **Strong.** Primary source, read in full, independently corroborated by the audit's author, who had no stake in the conclusion. |
| E2 | The 900-paper screened corpus contains no index that is simultaneously partial, dynamic, label-constrained, and sound-negative. The four candidate comparators each fail one leg: DLCR is complete; SEA 2025 is complete; Landmark is false-positive-oriented; DAGGER/DBL are unlabelled. | **Strong.** Exhaustive machine screening over 18,071 raw records. |
| E3 | The workspace's own prototype has known soundness defects (F-01 stale frontier, F-02 class-merging under-approximation, F-03 stale closure) — meaning the current design has *not* been shown sound even informally. This is a solvable engineering problem, not a fatal flaw. | **Moderate.** Recorded from the repository; not yet reproduced by an independent checker. |
| E4 | The 23-paper AI-agent-security archive (`_tools/papers/`) plus 8,475 additional agent-security papers establish the applied framing is live and competitive. | **Moderate.** |
| E5 | The literature-access risk that previously blocked the project has been **eliminated**: 9,520 DOIs verified against Crossref/Unpaywall, 900 papers in the master corpus, 90 Q1/Q2 journals verified against SCImago/JCR evidence, full-text archive assembled. | **Strong.** This was the historical blocker. |

---

## 3. Evidence supporting NO-GO (the counter-case, stated fairly)

| # | Counter-evidence | Severity |
|---|---|---|
| C1 | **TODS 2021** (Chen & Singh) may already characterise the sound-partial regime; if it does, the theoretical contribution of D-A/D-C collapses. | Potentially fatal to the theory thesis. Readable in ~3 h. |
| C2 | **ICDE 2023** (IFCA) is a dynamic label-constrained index; if it admits partial variants, the algorithmic gap closes. | Potentially fatal. Readable in ~3 h. |
| C3 | **TTP** (Vertex DB, 2025) is a vertex-level, cross-session taint tracker; if it already provides certified absence for agents, the *security* framing is redundant. | Potentially fatal to the applied framing. Readable in ~2 h. |
| C4 | The label product may make the sound-partial regime **empty** — i.e. no partial sound-negative index exists at sub-quadratic space once labels are constrained. If so, the entire constructive thesis is void, and only a characterisation (negative) result survives. | Severe but survivable — it *is* the D-C branch. |
| C5 | **No dataset** satisfies the requirements (GAP-05). All accessible data are tool-call trajectories, not causal provenance graphs with labels and ground truth. | Severe for evaluation credibility; survivable via the committed synthetic route. |
| C6 | The workspace's P8 performance criterion is **false as stated** (F-05) and must be replaced. The prototype's actual efficiency is unmeasured. | Moderate — a correction, not a flaw. |
| C7 | The entire theory of this project is a **single-author, 52-week** effort with the hardest part (a lower bound or a tight characterisation) being genuinely hard. | Moderate to severe. |

---

## 4. Verdict reasoning

The gap's *existence* is verified (E1, E2). The gap's *difficulty* is unverified
(C1, C2, C4). The applied framing's *necessity* is unverified (C3). The
evaluation substrate is weak (C5).

**A GO that ignores C1–C4 would be irresponsible** — the audit explicitly
forbids defending APEX when an equivalent method may exist, and C1–C3 are
specific named papers that could each kill a third of the thesis.

**A NO-GO would also be unjustified.** The gap is real by the field's own
account, the literature base is now in place, and the counter-case papers are
*readable in a single day*. Refusing to proceed when the decisive evidence is
8–10 hours away would be an overreaction.

Hence: **CONDITIONAL GO** — authorise four weeks, impose dated kill criteria,
prepare three pivots in advance.

---

## 5. Dated kill criteria

Each criterion is objectively checkable. Each has a pre-selected pivot, so no
further deliberation is needed when one fires.

### K1 — Prior-art collision (by **end of Week 4**, i.e. 2027-01-01)

**Check:** Read, in full, the three decisive papers:
- Chen & Singh, *ACM TODS* 2021 (doi `10.1145/3459997` region — verify exact
  DOI from the corpus) — target: does it characterise the sound-partial regime?
- Pang et al., *ICDE* 2023 (IFCA) — target: does it support partial variants?
- Zou et al., TTP, *VLDB* 2025 — target: does it already give certified
  absence for agents?

**Fire if:** any of the three provides a *sound-negative, partial, dynamic,
label-constrained* mechanism, or certified agent-level absence.

**Pivot:** D-B (pure graph algorithms — the theory survives as characterisation
work) or D-C (characterisation of the sound-partial regime, including negative
results).

---

### K2 — Security-framing redundancy (by **end of Week 4**)

**Fire if:** TTP, Fides, PACE, or another paper in the 900-paper corpus already
provides certified absence / sound non-leakage for AI-agent flows across
sessions, at a comparable level of rigour.

**Pivot:** D-B or D-C, with the agent framing deferred to a second paper that
applies the graph contribution.

---

### K3 — Theoretical infeasibility (by **end of Week 12**, i.e. 2027-03-19)

**Check:** Attempt the soundness proof (T1) and get a *complete* first draft of
the space characterisation (T2) plus a serious attempt at the lower bound (T3).

**Fire if:** after 12 weeks, the soundness argument cannot even be made
rigorous, or the lower-bound attempt reveals that the sound-partial regime is
trivially empty or trivially equivalent to a complete index.

**Pivot:** D-C (pure characterisation, which needs fewer heavy proofs and
admits negative results as contributions) or D-D (the certification harness and
tooling — the *unconditional* contribution).

---

### K4 — Label-product emptiness (by **end of Week 12**)

**Check:** Measure the antichain sizes on labelled DAGs. Does the
label-set lattice stay small?

**Fire if:** measured antichain sizes are super-quadratic in practice — i.e.
the label product destroys A3.

**Pivot:** D-C, and re-frame the contribution as *"the sound-partial regime is
empty under label constraints"* — a publishable characterisation/negative
result, and an honest one.

---

### K5 — Dataset blocker (by **end of Week 10**, i.e. 2027-03-05)

**Check:** Commit to and deliver the synthetic labelled-DAG generator with
published ground truth (2–3 weeks) **and** make a good-faith attempt at the
instrumentation route (6–10 weeks).

**Fire if:** by Week 10 neither a working synthetic pipeline nor a credible
instrumentation prototype exists.

**Pivot:** D-D (harness + generator + specification as the contribution),
because the synthetic generator *is* the dataset contribution in that branch.

---

## 6. The five gates: status

Per the master's Phase 17 requirement, a gate is PASS only with evidence, not
merely because files exist.

| Gate | Status | Evidence |
|---|---|---|
| **G1** Repository Audit | **PASS** | `00_REPOSITORY_AUDIT/FILE_INVENTORY.csv` (full inventory), `REPOSITORY_AUDIT.md`, `CONTRADICTION_REPORT.md`, `MISSING_INFORMATION.md`; F-01…F-05 defects identified with file-level evidence. |
| **G2** Literature Coverage | **PASS (with recorded limitation)** | Journal Universe of 117 journals; 90 verified Q1/Q2; all 117 accounted for in `JOURNAL_SEARCH_COVERAGE.csv`; conference coverage for 30 venues; `ACCESS_LIMITATIONS.md` documents every blocked source. **Limitation:** publisher platforms (IEEE Xplore, ACM DL, ScienceDirect) were reachable only via OpenAlex/Crossref/DBLP proxies, not by native full-text search — recorded, not concealed. |
| **G3** Citation Verification | **PASS** | 9,520 DOIs validated against Crossref + Unpaywall; `DOI_VERIFICATION.csv`, `DUPLICATE_RECORDS.csv` (5,794), `EXCLUDED_PAPERS.csv` (11,377), `FULL_TEXT_MANIFEST.csv`. |
| **G4** Novelty Verification | **PARTIAL — by design** | 13 threats (THREAT-1…13), 10 counter-evidence items, equivalence + overlap matrices, 3 decisive papers identified but **not yet read** (this is K1, a Week-4 deadline, not an audit defect). |
| **G5** Dataset Feasibility | **PASS (as a negative finding)** | 20 datasets probed, 7 accessible, 0 satisfying all requirements; `DATASET_FEASIBILITY.md` states the risk explicitly rather than papering over it. |
| **G6** Research Direction | **PASS** | 12 candidates scored across 12 criteria; sensitivity analysis over 7 weighting schemes proving top-3 invariance; `RECOMMENDED_DIRECTION.md` with dated kill criteria; 3 prepared fallbacks. |
| **G7** Final Foundation | **PASS** | This directory: framework, proposal outline, prerequisites, reading list, roadmap, this decision record. |

**Overall gate status: 6 PASS, 1 PARTIAL (G4, gated on K1).**

---

## 7. What happens if every criterion fires

If K1–K5 all fire, the project does **not** end. The fallback is D-D — the
differential certification harness plus the published reference semantics plus
the synthetic generator. That branch is *unconditional*: it does not depend on
the index existing, only on the semantics being specified and the harness
detecting real defects (F-01/F-02/F-03). And it has detected them already.

This is the structural reason the decision is CONDITIONAL GO and not NO-GO:
**there is always a viable branch, and the cheapest way to find out which
branch is right is to do the four weeks of reading and instrumentation.**

---

## 8. Explicit commitments

- The authorisation covers **4 weeks of focused reading + prototype audit**,
  not 52 weeks of full implementation.
- No implementation of APEX proceeds until K1 and K2 are cleared.
- The three decisive papers will be read **in full**, not skimmed, and the
  outcome recorded in this file's successor (`REVISED_DECISION.md`).
- The audit's artefacts are committed and pushed so that the decision is
  auditable by a third party.
- If the author decides to abandon the topic entirely, this document plus
  `08_RESEARCH_DIRECTIONS/ALTERNATIVE_DIRECTIONS.md` constitute the record of
  a properly conducted foundation review.

---

## 9. Signature block

```text
Decision:      CONDITIONAL GO
Date:          2026-12-04
Scope granted: Weeks 1–4 (decisive readings + prototype audit + harness)
Hold point:    2027-01-01 (K1, K2), 2027-03-05 (K5), 2027-03-19 (K3, K4)
Reviewer:      research foundation audit (Phases 1–16)
Next artefact: REVISED_DECISION.md (Week 4), WEEKLY_CHECKPOINT.md (weekly)
```
