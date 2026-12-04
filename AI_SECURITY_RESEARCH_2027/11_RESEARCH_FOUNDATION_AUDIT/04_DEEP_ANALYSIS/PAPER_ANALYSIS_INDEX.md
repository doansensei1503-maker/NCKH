# PAPER ANALYSIS INDEX — Phase 9

**Generated:** 2026-12-04 12:31:15 UTC  
**Final literature set:** 900 papers  

## Access-tier summary

| Tier | Meaning | Count |
|---|---|---|
| T1 | Full text read; claims are quotable with section/theorem anchors | 4 |
| T2 | Full text or preprint available but **not yet read**; or abstract-only | 3 |
| T3 | Metadata only | 893 |

> **Honesty note.** No analysis file asserts a claim that was not read. T2/T3 papers are indexed for backlog work; they are not treated as evidence.

## T1 — Fully read, quotable

| Paper | DOI | File | Evidence |
|---|---|---|---|
| P2H+ (PVLDB 2020) | `10.14778/3380750.3380753` | `papers/p2h-pvldb-2020.md` | Day la cong trinh goc cua P2H+; DOI da xac minh tu Crossref. |
| DLCR (PVLDB 2022) | `10.14778/3529337.3529348` | `papers/dlcr-pvldb-2022.md` | Da luu toan van trong workspace (_tools/papers/); §4.1.6 phan biet false negative / false positive da doc va trich dan. |
| Landmark Indexing (SIGMOD 2017) | `10.1145/3035918.3035955` | `papers/landmark-indexing-sigmod-2017.md` | Da luu toan van trong workspace. Partial index, co false negative. |
| GRAIL (PVLDB 2010) | `10.14778/1920841.1920879` | `papers/grail-pvldb-2010.md` | Da luu toan van trong workspace. Partial index, co false negative. |

## T2 — Available or abstract-level, pending full-text reading

### T2a — Priority backlog: could resolve or reopen GAP-01

| Paper | DOI | Why it matters | File |
|---|---|---|---|

### T2b — Other relevant, pending

| Paper | DOI | Access | Note |
|---|---|---|---|
| IFCA (ICDE 2023) | `10.1109/icde55515.2023.00172` | ABSTRACT_ONLY | Competitor: index-free, O(1) cho dynamic reachability. |
| Dyck-CFL (PACMPL 2022) | `10.1145/3563339` | ABSTRACT_ONLY | Context-sensitive reachability indexing. |
| SEA 2025 Incremental Reachability Index | `10.4230/lipics.sea.2025.9` | ABSTRACT_ONLY | DOI xac minh tren LIPIcs. Chi doc abstract. PHAI DOC TOAN VAN truoc khi ket luan ve bao tri amortised. |

## T3 — Metadata only (indexed, not analysed)

**893 papers.** Full listing is in `03_LITERATURE_DATABASE/FINAL_LITERATURE_SET.csv` (`included_final = True`). These are retained as candidates; no claim in this audit rests on them.

## Full-text reading backlog (ordered by decision impact)

| # | Paper | Decision it blocks |
|---|---|---|
| 1 | TODS 2021 (Chen & Singh) (`10.1145/3451159`) | Whether GAP-01 (partial + LCR + dynamic + sound) is actually open |
| 2 | ICDE 2023 Recursive Label-Concatenated (`10.1109/icde55515.2023.00013`) | Whether a sound partial LCR index on a *recursive* label structure exists |
| 3 | ICDE 2022 Distributed Set LCR (`10.1109/icde65706.2022.00225`) | Whether the partial-index-without-bound claim holds at scale |
| 4 | SEA 2025 Incremental Reachability Index (`10.4230/LIPIcs.SEA.2025.9`) | Whether append-only amortised maintenance already implies GAP-03 is closed |
| 5 | M2HL (PVLDB 2025) (`10.14778/3734839.3734840`) | Whether 'index maintenance correctness on dynamic graphs' already exists (methodological threat) |
| 6 | CSUR 2025 Survey (`10.1145/3776737`) | Already read — verify §5.1 open challenge wording against the final published version |

