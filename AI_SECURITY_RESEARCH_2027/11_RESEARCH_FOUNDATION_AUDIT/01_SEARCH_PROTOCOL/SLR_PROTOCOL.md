# SYSTEMATIC LITERATURE REVIEW PROTOCOL

**Version:** 1.0 · **Date:** 2026-12-04
**Standard:** PRISMA 2020 (Page et al., *BMJ* 372:n71) with systematic-mapping conventions
adapted for Computer Science.
**Register:** Not externally registered (single-author project, no institutional registry access).
The protocol is nevertheless fixed *before* the screening decisions were finalised, and the
checkpoint trail is in `../../AUDIT_PROGRESS.json`.

---

## 1. Review question

> **RQ-SLR.** In the published literature, what is known about (a) *sound certified absence* —
> the ability to answer "this flow provably does not exist" — for **label/path-constrained
> reachability** on **dynamically growing** graphs, and (b) the **soundness boundary** of
> **runtime information-flow control for AI agents**?

This review is **not** scoped to confirm the SARC/APEX hypothesis. It is scoped to the problem
area, and it is explicitly expected to return evidence *against* the hypothesis.

## 2. Scope

| Dimension | Inclusion | Exclusion |
|---|---|---|
| **Population (P)** | Peer-reviewed journal articles; top-tier conference papers; preprints with a resolvable arXiv/DOI identifier; authoritative surveys | Theses, technical reports without an identifier, patents, blog posts, vendor white papers |
| **Intervention (I)** | Dynamic/partially-indexed reachability subject to label/path constraints; runtime IFC/taint tracking for AI agents | Reachability without any dynamic or constrained dimension; agent security without any IFC/graph component |
| **Comparator (C)** | Any complete index, partial index, sound/unsound negative-certification scheme, or agent taint/IFC monitor | — |
| **Outcome (O)** | Sound certified absence (false-negative rate 0), space/update trade-off, certified-absence rate, soundness boundary of a guard | Pure throughput/latency results with no guarantee dimension |
| **Study type (S)** | Original research, survey, systematic mapping study | Opinion pieces without a technical claim |

**Time span:** Unbounded — from the earliest foundational work to the search end date
(**2026-12-04**). Foundational pre-2000 work is explicitly prioritised; the 2000–2015
method-development period, 2016–2020 specialisation period, and 2021–2026 modern period are all
covered.

**Language:** English and Vietnamese. (No non-English-language search was possible from this
environment; declared as a residual limitation.)

## 3. Research questions driving the search

| ID | Question | Primary evidence source |
|---|---|---|
| **RQ1** | Does any *sound* partial index exist for label/path-constrained reachability on dynamic graphs? | Groups A, B, C, D + Boolean BQ01, BQ02, BQ05, BQ08 |
| **RQ2** | What is the space/recall trade-off for *unsound* partial indexes (landmark, GRAIL, Bloom-label)? | Groups A, C + CSUR 2025 survey |
| **RQ3** | What guarantees do current AI-agent taint/IFC monitors provide, and where do their soundness boundaries lie? | Groups E, F + Boolean BQ03, BQ07, BQ10 |
| **RQ4** | Does a three-valued (TRUE/FALSE/UNKNOWN) answer discipline exist as prior art? | Group C + BQ12 |
| **RQ5** | What lower bounds are known for sound certified absence? | Group G + BQ11 + Boolean BQ06, BQ08 |
| **RQ6** | What public datasets exist that could support an empirical instantiation? | Dataset sweep (§3.3 below) |

## 4. Search strategy

### 4.1 Sources

**38 sources were probed** (`DATABASE_COVERAGE.csv`). 17 were usable directly; a further set was
reachable only via the `WebSearch` tool (which routes through a different network path and
reaches SCImago, JCR mirrors, and publisher pages that direct HTTP cannot). Semantic Scholar,
DBLP, Scopus, and Web of Science remain inaccessible — this is a **declared residual limitation,
not a silent omission**.

### 4.2 Query construction

Seven thematic groups (Phase 5), each expanded from synonym sets into:

1. **Term-level searches** — 143 distinct terms × 3 structured sources = 429 planned jobs,
   plus dataset-specific sweeps.
2. **Boolean composite queries** — 12 explicit Boolean expressions (`SEARCH_QUERIES.csv`),
   each run against arXiv, Crossref and OpenAlex.
3. **Iterative expansion** — terms were extended during the search with vocabulary observed in
   retrieved records (e.g. *Dyck-CFL*, *billion-scale*, *mixed monotonicity*, *community-aware*),
   per the requirement not to stop at the initial list.

### 4.3 Backward/forward snowballing

Performed from the anchor works (CSUR 2025, DLCR, landmark index, GRAIL, P2H+, SEA 2025,
NeuroTaint, PACE, Fides, TTP) and from the newly surfaced works (DAGGER, IFCA, Dyck-CFL
indexing). Stopping rule: **two consecutive rounds producing no new directly relevant work**.

### 4.4 Dataset and artifact search

Separate sweep across Hugging Face Datasets, Zenodo, Figshare, GitHub Search, IEEE DataPort,
DataCite, and Europe PMC for: agent execution traces, LLM tool-use trajectories, agent security
benchmarks, prompt-injection benchmarks, information-flow datasets, taint datasets, provenance
graphs, causal dependency graphs, dynamic labelled graph benchmarks.

## 5. Screening

Eight stages, in order:

| # | Stage | Rule |
|---|---|---|
| 1 | **Identification** | All records from all sources, with query provenance retained per record |
| 2 | **Deduplication** | (a) normalised DOI key; (b) exact normalised title; (c) near-duplicate title (token Jaccard ≥ 0.92). Canonical record = first-seen. |
| 3 | **Title screening** | Keyword classifier over 6 relevance axes + 27 out-of-domain markers |
| 4 | **Abstract screening** | Same classifier over title + abstract |
| 5 | **Eligibility** | PICOC screen (all 5 elements satisfied) |
| 6 | **Final inclusion** | Records passing eligibility |
| 7 | **Quality assessment** | Relevance score 0–19 (weighted keyword density), plus source-type tier |
| 8 | **Access classification** | `FULL_TEXT_VERIFIED` / `ACCEPTED_MANUSCRIPT` / `PREPRINT_VERIFIED` / `ABSTRACT_ONLY` / `METADATA_ONLY` / `ACCESS_BLOCKED` |

**Classification is keyword-driven and therefore imperfect.** Every record in
`FINAL_LITERATURE_SET.csv` carries its `relevance_score` and the query group that surfaced it, so
the selection can be audited and re-run by hand.

## 6. Data extraction

For each included work: title, authors, year, venue, DOI/arXiv ID, abstract, source, query
provenance, relevance score, citation count, OA status, access level.

For the **deep-analysis subset** (`../04_DEEP_ANALYSIS/papers/`), the 33-point template required
by Phase 9 is applied, with every non-obvious claim carrying a location anchor (section, page,
equation, theorem).

## 7. Risk of bias assessment

| Bias | Mitigation |
|---|---|
| **Single-screener** | Not eliminated. Mitigated by retaining every record with its classifier output, so a second screener can re-run and compare. **Declared limitation.** |
| **Language bias** | English + Vietnamese only. **Declared.** |
| **Database coverage bias** | Scopus and WoS inaccessible → coverage of ESCI-only journals, regional journals, and non-indexed venues is incomplete. **Declared.** |
| **Confirmation bias** | The classifier is keyword-based and *not* seeded with the project's own terminology; the Boolean queries were composed from published graph-indexing vocabulary, not from the SARC framing. Snowballing was run in both directions from anchors, including from works that *contradict* the hypothesis. |
| **Query-construction bias** | Mitigated by using 7 independent thematic groups with broad synonym sets rather than one query family. |
| **Publication bias** | Not assessed (no effect-size data across studies). **Declared.** |

## 8. Stopping criteria

The search stops when **all** of:

1. Every planned job in `AUDIT_PROGRESS.json` has `status = completed`.
2. Two consecutive snowballing rounds yield no new directly relevant work.
3. Every Q1/Q2 journal in `JOURNAL_UNIVERSE.csv` is marked `SEARCHED` / `PARTIALLY_SEARCHED` /
   `NO_RELEVANT_RESULTS` / `ACCESS_BLOCKED` — **no journal may remain silently unsearched**.
4. Every dataset candidate has an access-status classification.

## 9. Deviations from the protocol

| Deviation | Reason |
|---|---|
| Scopus and Web of Science not searched | No institutional access from this environment (Elsevier API 401; Clarivate subscription). All WoS-indexed journals were instead covered via SCImago/JCR mirrors through `WebSearch`. **Residual gap declared.** |
| Semantic Scholar and DBLP not searched directly | IP-level 429 (S2) and Anubis anti-bot (DBLP). Both corpora are substantially covered by Crossref + OpenAlex. **Residual gap declared.** |
| ACM DL, IEEE Xplore, ScienceDirect, Wiley, T&F, Oxford, SIAM, OpenReview not searched directly | HTTP 403/420 from this environment. Conference proceedings were covered through Crossref/OpenAlex metadata (which index ACM/IEEE proceedings). **Residual gap declared.** |
| No full-text retrieval attempted for paywalled works | Legal constraint. Metadata + verified OA locations are recorded instead. |

## 10. Reproducibility

Every artefact of this protocol is regenerable:

```powershell
cd AI_SECURITY_RESEARCH_2027
py.exe _tools/audit/probe_databases.py       # DATABASE_COVERAGE.csv
py.exe _tools/audit/run_search.py --status    # job checkpoint
py.exe _tools/audit/run_search.py             # resumes from checkpoint
py.exe _tools/audit/prisma_screen.py          # dedup + screening
py.exe _tools/audit/verify_dois.py            # DOI + access verification
```

Search state, including the exact set of completed query tags, is persisted in
`../../AUDIT_PROGRESS.json` after **every** job, so an interrupted run resumes without repeating
work.

---

*Next: `SEARCH_QUERIES.csv`.*
