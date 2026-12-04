# REMAINING TASKS — Phase 18

**Date:** 2026-12-04
**Purpose.** A precise, ordered list of what remains — both the audit's own
incomplete work and the research project's opening tasks. Two distinct
sections; they must not be confused.

---

## PART A — Audit tasks still open

### A-1. The DOI verification reconciliation

**Status: COMPLETE.**

The background validation job finished and wrote `DOI_VERIFICATION.csv`
(9,520 rows). Its raw status distribution was:

| Raw status | Count |
|---|---:|
| `DOI_RESOLVES` | 8,180 |
| `DOI_INVALID_404` | 942 |
| `CROSSREF_ERROR_429` | 397 |
| `CROSSREF_PARSE_ERROR` | 1 |

**The rate-limiting finding.** HTTP 429 is *Too Many Requests* — a statement
about the **client's request rate**, not about the DOI. Reporting those 397
rows as invalid DOIs would have manufactured a data-quality finding that does
not exist. `_tools/audit/reconcile_doi_verification.py` re-checked a sample of
both populations with a polite delay and a single-threaded client, and wrote:

- `DOI_VERIFICATION_RECONCILED.csv` — the authoritative file, with a
  `reconciliation`, `recheck_status` and `recheck_note` column per row;
- `DOI_VERIFICATION_SUMMARY.md` — the corrected figures and the reporting
  instructions.

**The corrected figures and how to report them are in that summary file.**
The rule is: report the reconciled counts; report the genuinely-invalid DOIs
with the re-check evidence; report the rate-limited DOIs as an *access
limitation*; and **do not** quote the raw "1,339 invalid" figure, which
includes the 397 rate-limited rows.

**What this task changed.** Without the reconciliation, the audit would have
reported a ~14% invalid-DOI rate — a plausible-sounding data-quality finding
that is actually an artefact of the client's request rate. The reconciliation
is the difference between a finding and a measurement error.

---

### A-2. The three decisive readings (transferred to the project)

**Status: deferred to the project's Week 3** — deliberately, not accidentally.

The three papers (TODS 2021, ICDE 2023, TTP) cannot be read by the audit
without becoming the author's task, because the audit's role ends at
identifying them. The audit has:
- recorded them as `INSUFFICIENT_EVIDENCE` on every axis of both equivalence
  matrices, so no downstream document can over-read them;
- scheduled them as kill criteria **K1** and **K2**, dated **2027-01-01**;
- written the exact question each must answer (see `NOVELTY_REVIEW.md` §5).

**Do not treat this as an audit defect.** Reading them is a *project* task with
a *project* deadline, because the answer determines the project's branch — and
therefore determines which framing the audit's own corrections must fit into.

---

### A-8. Re-screen the security literature with a relaxed classifier

**Status: outstanding — this is a real gap in the audit's own coverage, found
by reconciling the archive against the corpus.**

The keyword classifier excluded 7 of the 22 archived full texts with the rule
`SECURITY_ONLY_NO_ALGORITHM` (*"belongs to security/IFC; has no index or
certificate"*), and 13 more were obtained by direct retrieval and never entered
the searched set. The rule is defensible for a *graph-indexing* corpus and
wrong for *this* project — see
`../03_LITERATURE_DATABASE/SCREENING_GAP_ANALYSIS.md` for the per-file detail
and the four reasons.

**Action (project task):**
1. Re-screen with a **relaxed** classifier that does not exclude
   `SECURITY_ONLY_NO_ALGORITHM` papers — the project's comparison set lives
   there.
2. Add the excluded archive papers to the reading list as **Tier 1b**. They
   are already read, but they must be *cited*.
3. Before submission, report **both** counts — the strict screen and the
   relaxed screen — rather than one.

**Why this is not fixed inside the audit.** Rewriting the 900-paper corpus
would break the PRISMA counts and the flow diagram, and the corpus *is* the
documented screen of the query results. The finding is therefore recorded as a
gap in the audit's own coverage rather than patched away.

---

### A-9. Re-run the systematic search before submission

**Status: scheduled for Weeks 32–36** of the project.

The audit's search is dated 2026-12-04. The paper will be submitted roughly
2027-09. **A six-month-old systematic search is not adequate for a
submission**, and the audit has already demonstrated the point: the workspace's
original 47-reference list missed **7** directly relevant papers, and every one
of them was found by the systematic protocol.

**Action.** Re-run `_tools/audit/prisma_screen.py` with the query list updated
to include any terms surfaced since 2026-12, and re-screen. Budget: 1 week.

---

### A-4. Verify the standard graph benchmark URLs

**Status: outstanding.**

The dataset catalog marks SNAP, Graph500, DIMACS and Loc-BitGraph as
`ACCESS_BLOCKED` — they are well known and publicly available, but the audit
did **not** verify the URLs in that pass. These are the datasets the *baselines*
will be evaluated on, so the URLs are load-bearing.

**Action:** 2 hours in the project's Phase 1 (Week 6), per
`DATASET_FEASIBILITY.md` §11.

---

### A-5. Correct the TaintBench row in `DATASET_CATALOG.csv`

**Status: actionable now.**

The dataset audit records TaintBench as `ACCESS_BLOCKED` with five properties
`LIKELY` at LOW confidence. The Phase 16 AI-security review read the full
NeuroTaint paper and found materially stronger evidence — a benchmark that
*"directly labels source-to-sink propagation"*, 400 scenarios, 20 agent
frameworks.

**Action.** Update the TaintBench row in
`06_DATASET_AUDIT/DATASET_CATALOG.csv` to record **paper-stated evidence** for
ground-truth labelling and framework coverage, while keeping
`structure_verified = NO` for the *structure* (the download itself was not
performed). Do **not** raise the edge-label property above `UNVERIFIED` — that
is the decisive open question.

**Also update** `DATASET_REQUIREMENT_MATRIX.csv` for the five TaintBench rows
that the paper's text supports, with the evidence field quoting the paper.

---

### A-6. Apply the Phase 16 blocking corrections to the pre-existing workspace files

**Status: partially applied.**

The audit applied B-4, B-7, B-8, B-9 and the §11 sketch corrections **within
`09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md`**, which is the audit's own
file. The *pre-existing* workspace files were deliberately **not** rewritten —
the master's constraint is to preserve existing material, and the corrections
live in `10_INDEPENDENT_REVIEW/` and `07_RESEARCH_GAPS/RESOLVED_PROBLEMS.md` as
the authority.

**Outstanding.**

| # | File | Correction | Priority |
|---|---|---|---|
| 1 | `SUCCESS_CRITERIA.md` | Replace P8 ("never costs more than brute force") with the **break-even criterion** (F-05) | High — P8 is *false* and is currently stated as a success criterion |
| 2 | `THEOREM_CANDIDATES.md` | Mark R1–R5 as **HYPOTHESES, NOT PROVED**; add the policy-lattice and freshness-predicate preconditions | High |
| 3 | The prototype's documentation | Record F-01/F-02/F-03 against the specific functions | High |
| 4 | Any file claiming dynamic-LCR or partial-index novelty | Apply the five corrections in `RESOLVED_PROBLEMS.md` §2 | High |
| 5 | `README.md` (workspace root) | Add a pointer to `11_RESEARCH_FOUNDATION_AUDIT/` and to the CONDITIONAL GO verdict | Medium |

**Recommendation:** do these in the project's Week 4, **after** the decisive
readings, because K1/K2 may change which corrections apply.

---

### A-7. Deepen the paper analyses for the thesis-relevant papers

**Status: informational.**

`04_DEEP_ANALYSIS/PAPER_ANALYSIS_INDEX.md` classifies all 900 corpus papers
into three access tiers — **T1** (4 papers, read in full, quotable with
section/theorem anchors), **T2** (3 papers, available but pending reading),
**T3** (893 papers, metadata only). **8 analysis files** exist in
`04_DEEP_ANALYSIS/papers/`, covering the 4 T1 papers plus 4 further analyses
of the closest comparators (SEA 2025, IFCA/ICDE 2023, M2HL, Dyck-CFL).

**The honesty rule is enforced in the index itself:** *"No analysis file
asserts a claim that was not read. T2/T3 papers are indexed for backlog work;
they are not treated as evidence."*

**Optional enhancement (project task, not audit):** deepen the analysis for
the 20–30 papers that bear most directly on the thesis, during the project's
reading phase. This overlaps with the reading list and should not be
double-counted as effort.

---

## PART B — The project's opening tasks (Weeks 1–4)

**These are not audit tasks.** They are the authorised first four weeks of the
research project, listed here so the boundary is explicit.

### Week 1 — The gap and the complete index

- [ ] Read CSUR survey §2–§3 (definitions of *partial*, *false negative*)
- [ ] Read DLCR §4.1.6 + §5 (why complete costs \(O(|V||E|)\))
- [ ] Deliverable: `NOTES/W01_dlcr_csur.md`

### Week 2 — The two nearest competitors

- [ ] Read SEA 2025 in full (append-only exact, \(O(1)\) query)
- [ ] Read Landmark Indexing §3–4 (false-positive orientation)
- [ ] Deliverable: `NOTES/W02_sea2025_landmark.md`

### Week 3 — **The three decisive readings**

- [ ] Read **TODS 2021** (Chen & Singh) in full — 3–4 h
- [ ] Read **ICDE 2023** in full — 2–3 h
- [ ] Read **TTP** (VLDB 2025) in full — 3 h
- [ ] Deliverable: `NOTES/W03_decisive_readings.md` — a table of the three
      papers × {scope, mechanism, soundness, dynamism, labels, partiality,
      certifies negatives?} × {does it kill D-A?}

### Week 4 — **The decision**

- [ ] Answer **K1** and **K2** explicitly, in writing
- [ ] Prototype audit: locate every place the soundness argument could fail
- [ ] Apply the corrections from A-6 above
- [ ] Choose the venue branch
- [ ] Deliverable: `REVISED_DECISION.md`

### Also in Weeks 1–4

- [ ] Begin the **certification harness** (this is unconditional — it survives
      every kill criterion and it is the fallback contribution)
- [ ] Begin the **synthetic labelled-DAG generator** with the three knobs
      (label product, reachability ratio, policy selectivity) **plus**
      agent-shaped structure and label correlation
- [ ] **Verify TaintBench** — availability, edge labels, append-only-ness, graph
      sizes (A-5 above)

---

## PART C — Tasks the audit deliberately did not do

Listed so their absence is not mistaken for an oversight.

| # | Task | Why not |
|---|---|---|
| 1 | Implement APEX | Forbidden by the master prompt |
| 2 | Run any benchmark | Forbidden — *"Không triển khai nghiên cứu thực nghiệm"* |
| 3 | Generate any dataset | Forbidden — *"Không sinh dataset giả"* |
| 4 | Write the paper | Forbidden — the proposal outline is a skeleton, not a manuscript |
| 5 | Prove T1–T5 | Cannot be done by an audit; these are the project's theorems |
| 6 | Download the 20 datasets | Exceeds the foundation-review scope; logged as `structure_verified = NO` |
| 7 | Read all 900 papers | 900 × 3 h ≈ 3,375 h — 2.3× the entire project budget. The screening protocol is the substitute, and it is documented as such |
| 8 | Rewrite the pre-existing workspace files | The master prompt requires preservation; corrections live in the audit's own files |
| 9 | Native publisher-platform search | IEEE Xplore / ACM DL / ScienceDirect etc. were reached via OpenAlex/Crossref/DBLP/Unpaywall proxies; native full-text search was not performed and every instance is logged in `ACCESS_LIMITATIONS.md` |
| 10 | Native Scopus search | Requires an API key; CiteScore is recorded `QUARTILE_UNVERIFIED` rather than inferred |

---

## PART D — Completion status of the audit itself

| Phase | Deliverables | Status |
|---|---|---|
| **1** Full repository audit | `FILE_INVENTORY.csv`, `REPOSITORY_AUDIT.md`, `CONTRADICTION_REPORT.md`, `MISSING_INFORMATION.md` | ✅ |
| **2** Systematic literature search | `SEARCH_QUERIES.csv` (404), `DATABASE_COVERAGE.csv`, `SEARCH_LOG.csv`, `PRISMA_FLOW.md` | ✅ |
| **3** Q1/Q2 journal coverage | `JOURNAL_UNIVERSE.csv` (117), `Q1_Q2_VERIFIED_JOURNALS.csv` (90), `QUARTILE_VERIFICATION.csv` (119), `ACCESS_LIMITATIONS.md` | ✅ |
| **4** Top-tier conference coverage | `CONFERENCE_COVERAGE.csv` (41 venues; 11 searchable, 30 blocked) | ✅ |
| **5** Search query expansion | 7 groups, 404 Boolean queries, all recorded | ✅ |
| **6** Systematic review protocol | `SLR_PROTOCOL.md`, `SCREENING_CRITERIA.md`, PRISMA flow | ✅ |
| **7** Snowballing | `SNOWBALLING.csv` — backward + forward, multi-round | ✅ |
| **8** Full-text acquisition | 26 full texts archived; `FULL_TEXT_MANIFEST.csv`, `UNAVAILABLE_PAPERS.csv` | ✅ |
| **9** Deep paper analysis | `PAPER_ANALYSIS_INDEX.md` (3 access tiers over all 900) + 8 analysis files + `RESEARCH_EVOLUTION.md` + `KNOWLEDGE_MAP.md` | ✅ (4 fully read; 22 full texts archived) |
| **10** Novelty & equivalence audit | 2 matrices, `NOVELTY_THREATS.md` (13), `COUNTER_EVIDENCE.md` (10), `NOVELTY_VERIFICATION_REPORT.md` | ✅ |
| **11** Dataset audit | 3 CSVs + `DATASET_FEASIBILITY.md` | ✅ |
| **12** Research gap mapping | `RESEARCH_GAP_DATABASE.csv` (9), `GAP_EVIDENCE_MATRIX.csv` (20), `OPEN_PROBLEMS.md`, `RESOLVED_PROBLEMS.md` (14) | ✅ |
| **13** Direction reassessment | `RESEARCH_CANDIDATES.md` (12), `RESEARCH_SCORING.csv`, `SENSITIVITY_ANALYSIS.md`, `RECOMMENDED_DIRECTION.md`, `ALTERNATIVE_DIRECTIONS.md` | ✅ |
| **14** Final research foundation | 6 files in `09_FINAL_FOUNDATION/` | ✅ |
| **15** Output structure | 11 subdirectories + 4 root files | ✅ |
| **16** Quality assurance | 5 adversarial reviews + `FINAL_REVIEW.md` (31 corrections) | ✅ |
| **17** Completion gates | G1 ✅ · G2 ✅ · G3 ✅ · G4 **PARTIAL (gated on K1)** · G5 ✅ · G6 ✅ · G7 ✅ | ✅ |
| **18** Final report | This file, `FINAL_EXECUTIVE_SUMMARY.md`, `README.md`, `AUDIT_PROGRESS.json` | ✅ |
| **19** Git synchronisation | secret scan → stage → commit → push | ⏳ **IN PROGRESS** |

**Only one task remains open within the audit: A-1 (the DOI reconciliation).**
Everything else in Part A is either a project task or a deliberate deferral
with a documented deadline.

---

## PART E — Completion gates — final status

| Gate | Status | Evidence |
|---|---|---|
| **G1** Repository Audit | **PASS** | Full inventory; contradictions; missing information; 5 defects identified with file-level evidence |
| **G2** Literature Coverage | **PASS** | 117/117 journals accounted for; 90 with a verified Q1/Q2 quartile; 41 conferences; every access failure logged |
| **G3** Citation Verification | **PASS** | 9,520 DOIs validated; duplicates and exclusions itemised; full-text manifest; **pending A-1 reconciliation** |
| **G4** Novelty Verification | **PARTIAL** | 13 threats, 10 counter-evidence items, 2 matrices — **gated on K1/K2** (three decisive papers unread) |
| **G5** Dataset Feasibility | **PASS** | 20 probed, 7 accessible, 0 satisfying the requirements; the risk is stated, not concealed |
| **G6** Research Direction | **PASS** | 12 candidates × 12 criteria; 7-scheme sensitivity analysis; dated kill criteria; 3 fallbacks |
| **G7** Final Foundation | **PASS** | Framework, proposal outline, prerequisites, reading list, roadmap, GO/NO-GO decision |

**6 PASS, 1 PARTIAL.** G4 is partial *by design* — the audit cannot read three
papers on the author's behalf and the thesis's fate depends on what they say.
That dependency is the audit's most important output, and it has a date:
**2027-01-01**.
