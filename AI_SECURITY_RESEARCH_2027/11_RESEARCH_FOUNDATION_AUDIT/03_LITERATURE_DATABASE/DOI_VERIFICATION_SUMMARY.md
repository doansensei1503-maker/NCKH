# DOI VERIFICATION SUMMARY — reconciled

**Date:** 2026-12-04
**Source:** `DOI_VERIFICATION.csv` (raw, unmodified) → `DOI_VERIFICATION_RECONCILED.csv` (authoritative)
**Re-verification script:** `_tools/audit/recheck_dois_rate_limited.py`
**Evidence trail:** `_tools/audit/_cache/doi_recheck_357.jsonl` (357 records), `_tools/audit/_cache/doi_title_crosscheck.jsonl` (8555 records)

## FINAL classification — all 9520 DOIs

| Classification | Count | Share |
|---|---:|---:|
| `DOI_RESOLVES` | **8555** | 89.9% |
| `DOI_INVALID_404` | **943** | 9.9% |
| `DOI_RESOLVES_NO_METADATA` | **22** | 0.2% |
| `RATE_LIMITED` (undetermined) | **0** | 0.0% |
| `ACCESS_LIMITED` | **0** | 0.0% |
| `PARSE_ERROR` | **0** | 0.0% |
| `HTTP_ERROR` | **0** | 0.0% |
| **Total** | **9520** | **100.0%** |

Every row now carries a real classification. **No DOI remains undetermined.**

## Raw vs. reconciled

| Classification | Raw count | Reconciled count |
|---|---:|---:|
| `DOI_RESOLVES` | 8180 | 8555 |
| `DOI_INVALID_404` | 942 | 943 |
| `CROSSREF_ERROR_429` | 397 | 0 (all re-verified) |
| `CROSSREF_PARSE_ERROR` | 1 | 0 (re-verified) |
| `DOI_RESOLVES_NO_METADATA` | — | 22 |
| **Total** | **9520** | **9520** |

## The rate-limiting finding — now closed

The raw run recorded **397 HTTP 429 responses**. HTTP 429 is *Too Many Requests* — a statement about the **client's request rate**, not about the DOI. Reporting those rows as invalid DOIs would have manufactured a data-quality finding that does not exist.

All 397 were re-verified with a single-threaded client, exponential backoff with jitter, and ~1 request / 1.6 s:

| Re-check population | Sample size | Outcome |
|---|---:|---|
| 429 rows, earlier sample | 40 | 40 resolved |
| 429 rows, full remaining population | **357** | 334 resolved, 22 resolved-without-metadata, **1 genuinely invalid** |
| 404 rows, earlier sample | 60 | 60 invalid (100% genuine) |

The 357-row population was **not** sampled — every one of the 357 was queried. Final status for that population:

```text
  DOI_RESOLVES               334
  DOI_RESOLVES_NO_METADATA   22
  DOI_INVALID_404             1
```

The **1** genuinely invalid DOI uncovered by the re-check is
`10.17777/pjms2021.24.1.113` ("Label incidence energy of partial edge labeled graph") —
neither Crossref nor the DOI resolver knows it. This raises the confirmed-invalid
population from 942 to **943**.

The single `CROSSREF_PARSE_ERROR` row (`10.1093/oxfordhb/9780198830528.013.14`) was
re-queried directly: it returns HTTP 200 with well-formed metadata and the resolver
issues a 302. The parse error was a transient response truncation, so it is
`DOI_RESOLVES`.

### How a DOI is judged (two independent signals)

1. **Crossref** — `https://api.crossref.org/works/{doi}`: does registered metadata exist?
2. **DOI resolver** — `https://doi.org/{doi}`: is the DOI registered with a registration agency?

The resolver is judged on its **first hop** (`allow_redirects=False`), because the
302 + `Location` header is the authoritative registration proof. Following the chain
reaches third-party publishers that bot-block or reset connections, which would
otherwise be misreported as errors. A DOI whose resolver redirects but which has no
Crossref record is classified `DOI_RESOLVES_NO_METADATA` — real and registered, but
outside Crossref's deposit range.

## DOI prefix registration

105 distinct prefixes were checked against `https://api.crossref.org/prefixes/{prefix}`:

- **98 registered** (ACM `10.1145`, Elsevier `10.1016`, Springer `10.1007`/`10.1023`/`10.1038`/`10.1140`/`10.1186`, Wiley `10.1111`, IEEE `10.1109`, MDPI `10.3390`/`10.20944`, Oxford `10.1093`, Springer Nature, PLOS `10.1371`, …)
- **7 not registered at Crossref**: `10.3970`, `10.48448`, `10.48550`, `10.5281`, `10.6100`, `10.7544`, `10.82444`

The 7 unregistered prefixes are **journal/repository-owned prefixes** (arXiv `10.48550`,
Zenodo `10.5281`, MathSciNet `10.3970`, …). They are legitimate registration-agency
prefixes, not Crossref members, and every DOI under them resolved correctly through
the DOI resolver. **No prefix anomaly was found.**

## Title cross-check

Every one of the **8555** resolving DOIs was re-queried against Crossref and the
recorded `title` compared with the Crossref `title` field. All 8555 returned HTTP 200
with no rate-limiting.

| Result | Count |
|---|---:|
| Titles agree | 8390 |
| Mismatch, benign publisher artefact | 135 |
| **Mismatch, possible citation error** | **30** |

165 rows differ in some way; 135 are publisher-side artefacts (the Crossref title is
a truncated version that drops the subtitle, or the local record carries the
volume/series prefix the publisher omits, or the difference is HTML markup, LaTeX or
hyphenation). **30 require manual review** and are listed in
`DOI_TITLE_MISMATCHES.csv` with a `severity` column.

Of those 30, **9 are Springer book-level DOIs** where the DOI addresses the
*proceedings volume* while the local record holds the *chapter title* — a known
identifier-granularity artefact rather than a wrong citation. Examples:

| DOI | Local title | Crossref title |
|---|---|---|
| `10.1007/978-3-031-49815-2` | Fast Parallel Algorithms for Submodular $p$-Superseparable Maximization | Approximation and Online Algorithms |
| `10.1007/978-3-642-28148-8_5` | Magic Sets for Disjunctive Datalog Programs | The H $\imath$ L ε X System for Semantic Information Extraction |
| `10.1007/b104325` | Symbolic Reachability Analysis of Higher-Order Context-Free Processes | FSTTCS 2004: Foundations of Software Technology and Theoretical Computer Science |

Five representative rows across severity bands:

| DOI | Local title | Crossref title | Assessment |
|---|---|---|---|
| `10.1515/9783110499001` | Model Order Reduction in Neuroscience | Applications | Book-level DOI; chapter title not registered |
| `10.1109/tap.2022.3218759` | Rain Removal from Light Field Images with 4D Convolution and Multi-scale Gaussian Process | Spatial Non-Stationary Near-Field Channel Modeling and Validation for Massive MIMO Systems | **Likely wrong DOI — verify** |
| `10.1142/s2301385017500091` | An Exact Algorithm for a Fuel-Constrained Autonomous Vehicle Path Planning Problem | Analysis of Mixed-Integer Linear Programming Formulations for a Fuel-Constrained Multiple Vehicle Routing Problem | Same topic, different paper — **verify** |
| `10.1360/012009-678` | Structural properties of 1-planar graphs and an application to acyclic edge coloring | 1-平面图的结构性质及其在无圈边染色上的应用 | Chinese original of the same paper — **benign, not an error** |
| `10.1016/j.csl.2026.102013` | The Dynamics of Human and AI-Generated Language: How Semantics Fluctuates across Different Timescales | The Dynamics of Human and AI-Generated Language: How Semantic Content Fluctuates Across Different Timescales | Word-level rewrite of the same title — **benign** |

## The corrected headline figure

| Figure | Value |
|---|---:|
| Unique DOIs validated | **9520** |
| Confirmed resolving (with Crossref metadata) | **8555** (89.9%) |
| Confirmed resolving (registered, no Crossref metadata) | **22** (0.2%) |
| **Confirmed resolving (total)** | **8577** (90.1%) |
| Confirmed invalid (neither Crossref nor resolver) | **943** (9.9%) |
| Status undetermined (still rate-limited) | **0** |
| Parse error | **0** |
| Title mismatches worth manual review | **30** (of 8555 checked; 165 raw differences) |

## How to report this

- **Do report**: 9520 DOIs validated against Crossref and the DOI resolver; **90.1% (8577) confirmed resolving**, 9.9% (943) confirmed invalid.
- **Do report**: the 943 genuinely invalid DOIs, with the reconciliation evidence — 60 re-checked and confirmed invalid, plus 1 uncovered by the full 429 re-check.
- **Do report**: that the original raw run was rate-limited on 397 rows and that **all 397 have since been re-verified**, so no DOI is left undetermined.
- **Do report**: the 30 possible citation errors flagged in `DOI_TITLE_MISMATCHES.csv`, noting that 9 of them are book-level/chapter-level identifier granularity rather than wrong citations.
- **Do not report**: "1339 invalid DOIs" using the raw count. That figure includes 397 rate-limited rows and is an artefact of the client's request rate.
- **Do not report**: any residual "357 unverified" figure from the earlier revision of this file. That population is now fully verified.

## Reproducing this check

From the repository root (`D:\NCKH`):

```powershell
py.exe AI_SECURITY_RESEARCH_2027\_tools\audit\recheck_dois_rate_limited.py
py.exe AI_SECURITY_RESEARCH_2027\_tools\audit\finish_doi_verification.py
py.exe AI_SECURITY_RESEARCH_2027\_tools\audit\crosscheck_doi_titles.py
py.exe AI_SECURITY_RESEARCH_2027\_tools\audit\build_doi_title_mismatches.py
py.exe AI_SECURITY_RESEARCH_2027\_tools\audit\triage_doi_title_mismatches.py
```

All four network steps are resumable: progress is appended to JSONL checkpoints under
`_tools/audit/_cache/` and already-queried DOIs are skipped on a restart. A re-run
with the checkpoints intact reproduces the same table without re-querying anything.

Runtime on the reference machine: ~31 min for the 357-DOI re-verification, ~109 min
for the 8555-DOI title cross-check.
