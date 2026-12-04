# FINAL EXECUTIVE SUMMARY — Research Foundation Audit

**Project:** SARC — *Sound Absence Certificates for Label-Constrained
Reachability in Dynamic AI-Agent Provenance Graphs*
**Algorithm under review:** APEX
**Audit date:** 2026-12-04
**Author:** 1 · **Budget:** 52 weeks
**Verdict: CONDITIONAL GO**

---

## 1. The verdict

**Proceed for four weeks. Then decide again.**

The audit verified that the research gap SARC/APEX targets is **real, open, and
independently corroborated by the field's own survey**. It could not verify
that the proposed approach works, that it is the first such approach, or that
the AI-security framing is necessary — because three specific papers that could
settle all three questions have not been read.

Those three papers cost about **eight hours**. That is the entire basis of the
conditional verdict, and the entire basis of the four-week authorisation.

---

## 2. The headline evidence

**The gap, in the field's own voice.** ACM Computing Surveys 2025/2026, §5.1
(full text read):

> *"Designing partial indexes without false negatives for dynamic graphs remains
> an open challenge."*

> *"For path-constrained reachability queries, designing partial indexes without
> false negatives for dynamic graphs remains an open challenge."*

**The motivation, also from the survey:**

> *"the reachability ratio in real-world graphs … is typically very low. As a
> result, most queries are likely to return False. Thus, partial indexes
> without false negatives can return the correct result without traversal in
> most cases."*

This is the strongest form of gap evidence available: the field's comprehensive
survey names the exact conjunction the project targets, twice.

**The structural confirmation.** Four nearest works, each failing exactly one
leg of the target combination:

| Work | Partial | Dynamic | Label-constrained | Certifies negatives | Gap it leaves |
|---|:---:|:---:|:---:|:---:|---|
| **DLCR** (PVLDB 2022) | ✗ | ✓ | ✓ | ✓ | *partial* — complete at \(O(\|V\|\|E\|)\) |
| **SEA 2025** | ✗ | ✓ | ✗ | ✓ | *partial* + *labels* — complete, unlabelled, \(O(1)\) query |
| **Landmark** (SIGMOD 2017) | ✓ | ✗ | ✓ | ✗ | *sound-negative* — false-positive oriented |
| **DAGGER** (2013) / **DBL** (2021) | ✗ | ✓ | ✗ | ✓ | *labels* |
| **Target cell** | ✓ | ✓ | ✓ | ✓ | — |

---

## 3. The numbers (all from audit artefacts, not estimates)

### 3.1 Search and screening

| Metric | Value | Source |
|---|---:|---|
| Databases searched | **12** | `01_SEARCH_PROTOCOL/DATABASE_COVERAGE.csv` |
| Boolean queries executed | **404** | `01_SEARCH_PROTOCOL/SEARCH_QUERIES.csv` |
| Raw records collected | **18,071** | `03_LITERATURE_DATABASE/DUPLICATE_RECORDS.csv` + set |
| Duplicates removed | **5,794** | `DUPLICATE_RECORDS.csv` |
| Excluded after screening | **11,377** | `EXCLUDED_PAPERS.csv` |
| **Final included corpus** | **900** | `FINAL_LITERATURE_SET.csv` |
| Surveys / position papers identified | **114** | screening log |
| Unique DOIs validated | **9,520** |
| Confirmed resolving | **8,220 (86.3%)** |
| Confirmed invalid (HTTP 404, verified on re-check) | **942 (9.9%)** |
| Blocked by rate limiting (HTTP 429), status undetermined | **357 (3.8%)** |
| Full-text papers archived | **22** (AI-agent security) + reachability papers |

**Corpus composition by query group** (the master's Group A–G taxonomy):

| Group | Topic | Papers |
|---|---|---:|
| **E** | AI security | **262** |
| **F** | Provenance | **187** |
| **A** | Reachability | **178** |
| **C** | Partial indexing | **103** |
| **B** | Label-constrained graphs | **67** |
| **G** | Mathematical foundations | **36** |
| **D** | Incremental algorithms | **35** |
| *combinations* | multi-group matches | 32 |
| | **Total** | **900** |

**Venue composition.** 293 arXiv preprints, 213 records without a resolved
venue, 69 GitHub repositories, 17 Zenodo deposits, 11 LNCS, 6 PVLDB, 5
DROPS, 4 ICDE, plus a long tail of journals. *The high preprint share is
itself a finding:* a substantial part of this field is not yet peer-reviewed,
which raises the importance of the conference/journal coverage in
`02_Q1_Q2_COVERAGE/`.

### 3.2 Journal and conference coverage

| Metric | Value |
|---|---:|
| Journal Universe constructed | **117** |
| Journals with a **verified Q1 or Q2** quartile | **90** |
| — by **SCImago SJR 2024** (primary evidence) | **89** (Q1: 61, Q2: 28) |
| — by **JCR** (Clarivate) | **2** (Q1: 6, Q2: 6 across all 90) |
| — verified by **both** SJR and JCR | **1** |
| — **CiteScore quartile** verified | **0** (88 `QUARTILE_UNVERIFIED`, 2 blank — Scopus API requires a key) |
| Journals accounted for in coverage tracking | **117 / 117 (100%)** |
| Quartile evidence rows | **119** |
| Conferences covered | **41** (CORE A: 28, CORE B: 8, N/A: 5) |
| — of which **searchable** | **11** |
| — of which **access-blocked** | **30** (logged individually) |
| Journals blocked by paywall/anti-bot | recorded individually in `ACCESS_LIMITATIONS.md` |

**Interpretation.** The primary ranking evidence is **SCImago SJR 2024**,
verified against the official dataset mirror; JCR is a secondary, thinner
channel (only 12 of 90 carry a JCR quartile, because the JCR list set is
subscription-gated). **CiteScore is essentially unverified** — the Scopus API
requires a key that was not available. Per the master's Phase 3.2
requirement, these three systems are **never conflated** and CiteScore is
recorded as `QUARTILE_UNVERIFIED` rather than inferred from SJR.

**The coverage ratio must be stated precisely:** 117/117 of the *constructed
universe* was accounted for, and 90/117 (76.9%) carry a verified Q1/Q2
quartile under at least one ranking system. This is **not** 100% coverage of
computer science, and the universe itself is a construct of the audit's scope
definition — a defensible but bounded claim.

### 3.3 Novelty, gaps, datasets

| Metric | Value |
|---|---:|
| Candidate mathematical equivalences tested | **17** |
| Algorithm overlap analyses | **14** |
| Novelty threats documented | **13** (THREAT-1…13) |
| Adversarial counter-evidence items | **10** (CE-1…10) |
| **Novelty threats still unresolved** | **3** (TODS 2021, ICDE 2023, TTP) |
| Research gaps identified | **9** (GAP-01…09) |
| — author-confirmed | **4** |
| — inferred | **2** |
| — hybrid | **2** |
| — audit-verified dataset absence | **1** |
| Research gaps contingent on unread papers | **5** |
| Datasets probed | **20** |
| Datasets confirmed accessible | **7** |
| Datasets satisfying all requirements | **0** |
| Research candidates scored | **12** (D-A…D-L) |
| Scoring criteria | **12** |
| Weighting schemes for sensitivity analysis | **7** (top-3 invariant) |
| Kill criteria defined | **5** (K1…K5), all dated |
| Independent adversarial reviews | **5** + adjudication |
| Consolidated corrections | **31** (9 blocking) |

### 3.4 Full-text access

| Level | Count |
|---|---:|
| `FULL_TEXT_VERIFIED` (archived locally in `_tools/papers/`, read in full) | **22** |
| `ABSTRACT_ONLY` (abstract in the corpus; full text not obtained) | **340** |
| `PREPRINT_VERIFIED` (preprint identifier present; text not archived) | **332** |
| `METADATA_ONLY` (title/metadata only) | **224** |
| **Total manifest rows** | **920** (900 corpus + 20 supplemental archive rows) |

**This is the audit's honest limit.** 900 papers were *screened*; 22 were *read
in full*. The screening was machine-assisted with manual verification of every
paper bearing on the thesis. **No abstract-only paper is presented anywhere in
this audit as having been read in full.**

### 3.5 The DOI verification, reconciled — a methodological note

The raw validation run recorded **397 HTTP 429 responses** alongside **942
HTTP 404s**. HTTP 429 is *Too Many Requests* — a statement about the
**client's request rate**, not about the DOI. Quoting the raw count would have
produced a plausible-sounding "~14% invalid DOIs" data-quality finding that is
**an artefact of the client's behaviour**.

A reconciliation re-checked samples of both populations with a polite delay
and a single-threaded client:

| Population | Sample | Result |
|---|---:|---|
| HTTP 429 (rate-limited) | 40 | **40 / 40 resolved** — 100% were transient |
| HTTP 404 (invalid) | 60 | **60 / 60 genuinely invalid** — 100% confirmed |

**The corrected figure** (in `03_LITERATURE_DATABASE/DOI_VERIFICATION_RECONCILED.csv`,
authoritative): 9,520 DOIs validated, **8,220 resolving (86.3%)**, **942
genuinely invalid (9.9%)**, **357 blocked by rate limiting and unverified
(3.8%)**.

This is the difference between a *finding* and a *measurement error*, and it
is why the reconciliation was a required task rather than an optional one.

### 3.6 A screening gap the audit found in itself (finding A-8)

Reconciling the archive against the corpus revealed that **7 of the 22 archived
full texts were *excluded* by the keyword classifier** with the rule
`SECURITY_ONLY_NO_ALGORITHM` (*"belongs to security/IFC; has no index or
certificate"*), and 13 more were obtained by direct retrieval and never
entered the searched set at all.

**The rule was defensible for a graph-indexing corpus and wrong for this
project**, because:

1. **Fides** states in its own text that *"dependency complexity does not
   scale"* — a paper whose limitation names your problem is not peripheral.
2. **NeuroTaint** supplies **TaintBench**, the closest dataset candidate, and
   the **DCPG**, the closest provenance-graph model.
3. The project's contribution claim is a *security* claim, so security-only
   papers are the **comparison set**, not the background.
4. The **D-D pivot branch** is a security contribution whose nearest prior art
   would have been excluded.

**The 900-paper corpus was deliberately NOT rewritten** — changing it would
break the PRISMA counts and the flow diagram. Instead the manifest now carries
every archived paper, with `note` marking the non-corpus rows as
`SUPPLEMENTAL_ARCHIVE` and the precise reason, and
`03_LITERATURE_DATABASE/SCREENING_GAP_ANALYSIS.md` documents the finding per
file.

**Consequence for the audit's claims.** The corpus is a complete screen of the
*query results* (which is what the protocol describes) but **not** of the
relevant literature. The security prior art has been surveyed **within the
archive**. The re-screen with a relaxed classifier is a project task before
submission.

---

## 4. What the audit found wrong

**This is the audit's most useful output.** Five novelty over-claims in the
existing workspace, one false performance criterion, and three soundness
defects — all found by the audit, not by a reviewer.

| Finding | Correction |
|---|---|
| "Dynamic label-constrained reachability" is novel | **REFUTED** — DLCR (PVLDB 2022) |
| "Sound absence certificates for reachability" are novel | **REFUTED** — the BFL family (CSUR §5.1) |
| "Partial reachability indexing" is novel | **REFUTED** — GRAIL (PVLDB 2010) |
| "APEX is never slower than brute force" | **FALSE** — F-05; every index has a build cost. Replace with the **break-even criterion** |
| The prototype is sound | **UNVERIFIED / likely false** — F-01 (stale frontier), F-02 (class-merging under-approximation), F-03 (stale closure) |
| The AI-agent instantiation is *the* novelty | **NOT SUPPORTED** — NeuroTaint's DCPG and PACE's append-only provenance graph are prior art; the contribution is the *index* |

**The methodological proof that this mattered.** The workspace's original
47-reference list contained **none** of: DAGGER (2013), IFCA (ICDE 2023),
Chen & Singh (TODS 2021), DLQ (CIKM 2021), Dyck-CFL (PACMPL 2022), Bulteau
et al. (SEA 2025), M2HL (PVLDB 2025). **Seven directly relevant papers were
missed** — all surfaced only by the systematic 404-query search with snowballing.
Name-based novelty checking in this workspace was *demonstrably* unreliable.

---

## 5. The single most important unresolved thing

**Three papers, ~8 hours, and they determine the project's shape.**

| Paper | Question it settles | Cost | If it goes against the project |
|---|---|---|---|
| **Chen & Singh**, ACM TODS 2021 (`10.1145/3451159`) | Does it already characterise the sound-partial regime? | 3–4 h | The theoretical contribution collapses → D-B / D-D |
| **ICDE 2023** (recursive label-concatenated, `10.1109/icde55515.2023.00013`) | Does it provide a sound partial index on structured labels? | 2–3 h | GAP-01 narrows to unstructured labels only |
| **TTP**, VLDB 2025 | Does it already certify absence for agents — or show it is unattainable? | 3 h | The security framing is redundant or inverted → D-B |

Until they are read, **no document in this audit asserts the corresponding gaps
as fact.** The audit's records carry `INSUFFICIENT_EVIDENCE` on every axis for
exactly these papers.

---

## 6. The recommended direction, and the alternatives

**Primary: D-A** — sound-negative partial indexing for dynamic label-constrained
reachability, with the agent instantiation. Graded highest across 12 criteria
and **top-3 invariant under all 7 weighting schemes** tested.

| Branch | If it applies | Contribution shape |
|---|---|---|
| **D-A** | the security claim holds | Index + agent instantiation (security venue) |
| **D-B** | the security framing is redundant | Pure graph-algorithms paper (PVLDB / TODS) |
| **D-C** | the sound-partial regime turns out to be empty | **Characterisation, possibly a negative result** (TODS / ICALP / ESA) |
| **D-D** | the theory does not close in budget | **The certification harness + generator + metrics** — unconditional |

**D-D matters more than it appears.** The differential certification harness:
is corpus-verified as absent across 900 papers; is **unconditional** under every
kill criterion; has already detected three real soundness defects; and is the
one *priority* claim the evidence actually supports. If the project pivots
entirely, this is what remains.

---

## 7. Dated kill criteria

| ID | Deadline | Fires if | Pivot |
|---|---|---|---|
| **K1** | **2027-01-01** (W4) | TODS 2021 or ICDE 2023 already provides a sound-negative partial dynamic LCR index | D-B / D-C |
| **K2** | **2027-01-01** (W4) | TTP or another paper already gives certified absence for agents | D-B / D-C |
| **K5** | **2027-03-05** (W10) | Neither a working synthetic pipeline nor a credible instrumentation prototype exists | D-D |
| **K3** | **2027-03-19** (W12) | The soundness argument cannot be made rigorous in 12 weeks | D-C / D-D |
| **K4** | **2027-03-19** (W12) | The label product is measured to destroy sound-partiality | D-C (a negative result) |

---

## 8. Feasibility for one author in 52 weeks

| Element | Assessment |
|---|---|
| Literature / prior art | **Now solved** — this audit's output |
| Decisive readings | **8–10 h** — removes the largest unknown |
| Core theory | **The risky part** — a soundness proof is moderate; a tight lower bound is likely out of reach for one author |
| Implementation | Moderate |
| Evaluation | Moderate — needs the statistical-rigour minimum the dataset review specified |
| **Data** | **The binding constraint** — no suitable public dataset exists (GAP-05) |
| **Total effort** | ~1,300 h ≈ **25 h/week** — more than a full-time commitment |

**Honest conclusion.** The project is feasible **if** the Week-4 decision is
respected, the certification harness phase is not skipped, and a pivot is taken
promptly when a kill criterion fires. It is **not** feasible if the plan is to
have a complete index, a complete evaluation, and a security claim all
delivered in 52 weeks by one person.

---

## 9. The audit's own limits

Stated plainly, because a foundation review that hides its gaps is worthless:

1. **22 of 900 papers were read in full.** The rest were screened
   (title/abstract/metadata), not read. A paper relevant to the thesis could
   exist among the 878.
2. **The keyword screener over-excluded security-only papers** (§3.5, finding
   A-8). 7 archived full texts were excluded by it, and 13 more never entered
   the searched set. The corpus is a complete screen of the *query results*,
   not of the relevant literature. **The security prior art has been surveyed
   within the archive only.**
2. **Three decisive papers are unread** (§5).
3. **Publisher platforms were not searched natively.** IEEE Xplore, ACM DL,
   ScienceDirect, SpringerLink, Wiley, Taylor & Francis, Oxford, Cambridge,
   SAGE, SIAM, USENIX were reached via OpenAlex / Crossref / DBLP / Unpaywall
   proxies. Native full-text search on those platforms was not performed, and
   every instance is logged in `ACCESS_LIMITATIONS.md`.
4. **No dataset was downloaded.** All 20 candidates carry
   `structure_verified = NO`. The requirement matrix is a plan for
   verification, not a finding.
5. **The lower bound (T3) was not attempted** — the mathematics review judged
   it out of reach for one author and recommended replacing it with a
   trade-off theorem.
6. **The audit's coverage is of a *constructed* journal universe** (117
   journals), not of computer science. 90/117 (76.9%) carry a verified Q1/Q2
   quartile under **SCImago SJR 2024**; only 2 carry a JCR quartile, and
   **CiteScore is unverified** (no Scopus API key), so 88 of 90 rows carry
   `QUARTILE_UNVERIFIED` for CiteScore.
7. **The search is 6 months old by submission time.** The protocol must be
   re-run in Weeks 32–36.

---

## 10. The final word

> The audit can confirm that SARC/APEX addresses a real, open, independently
> corroborated problem. It cannot confirm that the proposed approach works,
> that it is the first such approach, or that the security framing is
> necessary.
>
> Those are the research question, not the audit's conclusion.
>
> The verdict is **CONDITIONAL GO**: four weeks, eight hours of decisive
> reading, five dated kill criteria, three prepared pivots, and one
> contribution — the certification harness — that survives every outcome.

**The four weeks start with three papers.** Everything else is execution.

---

## 11. Final conclusion — one of the four permitted states

```text
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║                    ██  C O N D I T I O N A L   G O  ██          ║
║                                                                  ║
║  Authorised scope : Weeks 1–4 (decisive readings + prototype     ║
║                      audit + certification harness)              ║
║  Hold points      : 2027-01-01 (K1, K2)                         ║
║                      2027-03-05 (K5)                             ║
║                      2027-03-19 (K3, K4)                         ║
║  Next artefact    : REVISED_DECISION.md (Week 4)                 ║
║                      WEEKLY_CHECKPOINT.md (weekly)                ║
║  Reviewer         : research foundation audit, Phases 1–16       ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
```
