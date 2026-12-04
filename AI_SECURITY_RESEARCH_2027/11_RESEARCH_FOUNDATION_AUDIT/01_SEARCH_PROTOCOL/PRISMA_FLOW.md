# PRISMA 2020 FLOW DIAGRAM

**Generated:** 2026-12-04 12:30:48 UTC ·
**Search end date:** 2026-12-04
**Protocol:** `SLR_PROTOCOL.md`

---

## Identification

| Stage | Count | Source |
|---|---:|---|
| Records identified from **structured API searches** | **18071** | arXiv, Crossref, OpenAlex, Europe PMC, DataCite, Zenodo, GitHub, Hugging Face, zbMATH |
| Distinct **databases/sources** queried | **6** | `DATABASE_COVERAGE.csv` |
| Distinct **query executions** | **312** | `SEARCH_QUERIES.csv` |
| — of which term-level searches | 287 | 7 thematic groups |
| — of which Boolean composite queries | 13 | 12 Boolean expressions |
| — of which dataset/artifact sweeps | 12 | Phase 11 |
| Records added by **manual/agent-assisted discovery** | **18071** (same pool) | snowballing via `WebSearch`/`WebFetch` |

### Records by source

| Source | Records |
|---|---:|
| Crossref | 6240 |
| arXiv | 5521 |
| OpenAlex | 4260 |
| GitHub | 1132 |
| EuropePMC | 906 |
| HuggingFace | 12 |

### Records by query group

| Group | Meaning | Records |
|---|---|---:|
| E | AI Security | 3518 |
| F | Provenance | 2616 |
| C | Partial indexing | 2520 |
| D | Incremental algorithms | 2516 |
| A | Reachability | 2340 |
| B | Label-constrained graphs | 2160 |
| G | Mathematical foundations | 1680 |
| B+D | B+D | 61 |
| A+B | A+B | 60 |
| A+C | A+C | 60 |
| E+F | E+F | 60 |
| A+C+D | A+C+D | 60 |
| C+G | C+G | 60 |
| E+C | E+C | 60 |
| A+B+G | A+B+G | 60 |
| D+G | D+G | 60 |
| F+E | F+E | 60 |
| A+D+G | A+D+G | 60 |
| C+E | C+E | 60 |

---

## Screening

| Stage | n | Records removed |
|---|---:|---:|
| 1. Identification | 18071 | — |
| 2. Deduplication (DOI / exact title / near-title Jaccard≥0.92) | 12277 | 5794 |
| 3–4. Title + abstract screening | 12277 | 0 |
| 5. Eligibility assessment (PICOC) | 11377 | — |
| 6. **Final inclusion** | **900** | 11377 excluded |

**Final included: 900** of 18071 raw records (4.98 %).

---

## Exclusion reasons (top)

| Reason | n |
|---|---:|
| NO_RELEVANCE_TERMS | 7839 |
| SECURITY_ONLY_NO_ALGORITHM | 2277 |
| ALGORITHM_ONLY_NO_INDEX | 1122 |
| SURVEY_OR_POSITION | 114 |
| OUT_OF_DOMAIN_MARKER | 25 |

---

## Notes and caveats

1. **Single screener.** All screening was performed by one classifier (one agent, one protocol).
   Every excluded record retains its decision, its reason, and its relevance score in
   `EXCLUDED_PAPERS.csv`, so the screen is fully auditable and re-runnable by a second screener.
2. **Keyword classifier, not human judgement.** The screening classifier is transparent and
   deterministic, which aids reproducibility but has lower recall than two human screeners.
   **A manual pass over the excluded set is recommended before the novelty claim is finalised**,
   particularly for records scoring near the threshold.
3. **Search-end date is 2026-12-04.** Records published after this date are not included.
4. **Coverage is not universal.** Scopus, Web of Science, Semantic Scholar and DBLP were
   inaccessible from this environment. See `../02_Q1_Q2_COVERAGE/ACCESS_LIMITATIONS.md`.
