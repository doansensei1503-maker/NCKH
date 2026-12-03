# Search Log — AI Security Independent Research (2027)

All searches executed **2026-12-03** from a Windows personal machine (PowerShell).
Sources: arXiv API (structured), Crossref API (structured), WebSearch (semantic/snowballing),
WebFetch (full text of specific documents).

---

## 0. Tool & Source Capability Verification (2026-12-03)

| Source | Endpoint tested | Result | Evidence |
|---|---|---|---|
| arXiv | `export.arxiv.org/api/query` | **HTTP 200, WORKING** | Parsed Atom; e.g. query `"label constrained reachability"` -> 2 hits, incl. "Grammar-Constrained (CFL) Reachability" (2602.23401) |
| Crossref | `api.crossref.org/works?query.bibliographic=` | **HTTP 200, WORKING** | `total-results: 1278559` for "stochastic boolean function" |
| Semantic Scholar | `api.semanticscholar.org/graph/v1/paper/search` | **BLOCKED** | HTTP 429 across 6 attempts with exponential backoff (6/12/24/48/96 s), and independently from PowerShell with a browser User-Agent -> IP-level throttling, not transient |
| DBLP | `dblp.org/search/publ/api?q=&format=json` | **BLOCKED** | HTTP 202 + Anubis anti-bot interstitial HTML (not JSON) |
| OpenAlex | `api.openalex.org/works?search=` | **BLOCKED** | HTTP 403 via WebFetch ("site refused the request") |
| Scopus / Web of Science | -- | **NO ACCESS** | Institutional subscription; not claimed |
| WebSearch (Cursor) | -- | **WORKING** | Returned real arXiv metadata + full abstracts; e.g. CaMeL full text 1 823 lines, ActGov 945 lines, VEPA 1 082 lines |
| WebFetch | arxiv.org/html, vldb.org, dl.acm.org, cambridge.org, drops.dagstuhl.de | **WORKING** (site-dependent) | 22 full documents retrieved into `_tools/papers/` |

**Compensating coverage.** Semantic Scholar / DBLP / OpenAlex corpora are covered indirectly by
(a) arXiv + Crossref structured APIs and (b) WebSearch, which indexes those corpora and was used
for backward/forward citation snowballing. **Declared residual gap:** WoS-only ESCI journals,
some regional journals, and non-English theses are incompletely covered.

---

## 1. Structured Search Rounds (arXiv + Crossref, 40 records/query each)

### Round 1 -- Algorithmic kernels of the 7 previously-proposed candidates (19 queries x 80 = 1 520 raw records)

| Tag | Query | Records |
|---|---|---|
| A1_andor_evidence_graph | AND-OR graph evidence dependency inference | 80 |
| A2_both_evidence_reasoning | both-cause AND cause OR inference probabilistic logic | 80 |
| A3_truth_maintenance_belief_revision | belief revision truth maintenance system retraction | 80 |
| C1_readonce_boolean | read-once Boolean function evaluation exact algorithm | 80 |
| C2_stochastic_boolean_eval | stochastic Boolean function evaluation bounded error read-once | 80 |
| C3_dnf_size_approx | approximation of DNF size stochastic read-once DNF | 80 |
| C4_dnf_hitting_set | hitting set DNF evaluation approximation ratio streaming | 80 |
| D1_st_connectivity_cost | st-connectivity queries graph edge failures inspection cost | 80 |
| D2_budgeted_connectivity | budgeted reliability network interdiction s-t connectivity | 80 |
| D3_stochastic_connectivity_cost | stochastic s-t connectivity sequence dependent cost | 80 |
| E1_incremental_verification_policy | incremental verification policy change model checking | 80 |
| E2_incremental_smt_context | incremental SAT solving assumption change context | 80 |
| E3_incremental_model_checking | incremental model checking reuse proof obligations | 80 |
| F1_dynamic_reachability_partial | dynamic reachability partial indexing no false negatives | 80 |
| F2_dynamic_label_reachability | fully dynamic label constrained reachability queries | 80 |
| F3_regular_path_query | regular path queries reachability automata labels | 80 |
| F4_incremental_transitive_closure | incremental transitive closure maintenance dynamic graph | 80 |
| G1_partial_indexing_sound | partial indexing sound negative filtering dynamic graph | 80 |
| G2_conditional_reachability | conditional reachability query subgraph constraints | 80 |

### Round 2 -- AI Security domain x algorithmic lens (15 queries x 80 = 1 200 raw records)

| Tag | Query | Records |
|---|---|---|
| S1_ifc_prompt_injection | information flow control prompt injection LLM agent taint | 80 |
| S2_agent_memory_poisoning | agent memory poisoning provenance trust RAG | 80 |
| S3_certified_robustness_lm | certified robustness large language model randomized smoothing | 80 |
| S4_nn_verification_dynamic | neural network verification incremental dynamic abstract interpretation | 80 |
| S5_abstraction_based_verif | abstraction based neural network verification soundness completeness | 80 |
| S6_graph_security_reach | graph based security analysis attack graph reachability auditing | 80 |
| S7_budget_aware_security | budget aware security analysis cost constrained coverage attack surface | 80 |
| S8_interdiction_network | network interdiction critical assets budgeted max coverage robustness | 80 |
| S9_taint_tracking_llm | taint tracking information flow LLM prompt data provenance | 80 |
| S10_runtime_monitor_policy | runtime monitoring policy enforcement agent tool call authorization | 80 |
| S11_certificate_robustness_dnn | certified robustness certificate verification bound tightness neural network | 80 |
| S12_submodular_security | submodular maximization budget coverage influence maximization attack | 80 |
| S13_agent_plan_verification | formal verification LLM agent planning trace constraint checking | 80 |
| S14_constraint_solving_security | SMT solving security policy constraints counterexample generation agent | 80 |
| S15_provenance_ai | provenance data lineage AI training data integrity attestation | 80 |

**Round 3 (novelty re-validation, section XVII of the master prompt)** -- 6 targeted queries
executed *after* the algorithm mechanism was specified. See section 4 below.

---

## 2. Semantic / Full-Text Search (WebSearch + WebFetch) -- Document-Level Log

### 2.1 AI-agent security landscape (SOTA discovery)

| Query | Key documents retrieved | Access level |
|---|---|---|
| "incremental verification LLM agent security policy update runtime monitoring 2025 2026" | Progent (arXiv 2504.11703), AgentGuard (2509.23864), ActGov (2609.24446), VEPA (2610.12813) | Full text (828/139/945/1 082 lines) |
| "information flow control AI agents provenance taint tracking non-interference incremental" | Fides (2505.23643), NeuroTaint / "Ghost in the Agent" (2604.23374), TTP Zenodo (10.5281/zenodo.20793383), "Limits of IFC Enforcement" (2611.10395) | Full text (1 166/666/--/202 lines) |
| "certified robustness LLM formal verification open problem 2025 2026" | "Is NN Verification Useful" (Allerton 2025), RoMA (2504.17723), "NLP Verification" (arXiv 2403.10144 / EJAM), "Certified Robustness Does Not (Yet) Imply Model Security" (2506.13024) | Full text / abstract |
| "dynamic reachability index AI security agent policy provenance graph updates incremental" | PCAS (2602.16708), PACE (2610.01349), Incremental Reachability Index (SEA 2025, DOI 10.4230/lipics.sea.2025.9) | Full text (1 489/1 048/272 lines) |

### 2.2 Graph-indexing frontier (the decisive source)

| Query | Key documents | Access |
|---|---|---|
| "open problems dynamic graph algorithms reachability with label constraints partial indexing 2025" | **Zhang, Bonifati, Ozsu -- "Indexing Techniques for Graph Reachability Queries", ACM CSUR 58(6) Art.156, DOI 10.1145/3776737, publ. 08 Dec 2025** (arXiv 2311.03542v2) | **Full text (1 234 lines)** |
| "partial index dynamic graph path-constrained reachability without false negatives landmark 2026 open challenge" | Same survey section 4.1.4 (landmark), 4.1.6 (DLCR), 5 Open Challenges | Full text |
| "VLDB 2026 SIGMOD 2026 dynamic label constrained reachability partial index" | DLCR (VLDB 2022, DOI 10.14778/3529337.3529348); no 2026 resolution found | Full text (DLCR 617 lines) |
| "taint tracking reachability index graph query IFC index structure performance" | FLARE / "Indexing Context-Sensitive Reachability" (arXiv 2109.01321), SparseDroid (ASE 2019), TnFix (ECOOP 2026, LIPIcs 372), SADroid (2024) | Abstract + PDF |
| "negative answers reachability queries dynamic graphs sound complete three valued information flow" | "When Static Reachability Says No" (arXiv 2610.39504), "Breaking Two Barriers for Dynamic Planar Reachability" (2610.13473), "Graph reachability queries: unified multi-metric framework" (10.1007/s11280-026-01440-9) | Abstract + PDF |

### 2.3 Budget / optimisation landscape (Candidate B, D checks)

| Query | Key documents |
|---|---|
| "budget constrained security analysis submodular interdiction coverage certification approximation" | Zheng et al., *A budgeted maximum multiple coverage model for cybersecurity*, IISE Transactions 2019; *k-submodular interdiction problems...*, OR Letters 2025 (DOI 10.1007/s10287-025-00541-6); *A 1/2-Approximation for Budgeted k-Submodular Maximization*, arXiv 2507.12875; *Separating Coverage and Submodular*, arXiv 2411.05553; *Ground-Set-Cost Budgeted Maximum Coverage* (CWI) |

---

## 3. Screening Outcome (PRISMA-style)

```
Records identified (structured, 34 queries x 2 sources) ....... 2 720
Records identified (semantic/full-text, WebSearch+WebFetch) .....   46 documents
                              (22 full texts archived in _tools/papers/)
Raw total ..................................................... 2 766
After de-duplication (DOI / arXiv-ID / normalised title / fuzzy 0.85)
   -> see _tools/pool_stats.json
```
Screening decisions, exclusion reasons, and the per-paper matrix are in
`LITERATURE_MATRIX.csv` and `VERIFIED_PAPERS.md`.

**Screening saturation:** three consecutive queries within each concept block
produced < 2 new eligible records (see section 5). The search was stopped when the
candidate ranking became stable across two independent rounds.

---

## 4. Round 3 -- Novelty Re-Validation (executed AFTER the mechanism was fixed)

| # | Query (exact) | Purpose | Result |
|---|---|---|---|
| R3-1 | `taint tracking reachability index graph query information flow control index structure performance 2024 2025 2026` | Is IFC already indexed? | FLARE (2021) indexes **static program** reachability for taint; no dynamic LLM-agent provenance index found |
| R3-2 | `"partial index" dynamic graph path-constrained reachability "without false negatives" landmark 2026 open challenge` | Has the survey's open challenge been solved? | **No** -- survey's section 5.1 challenge restated as current; no 2026 resolution |
| R3-3 | `LLM agent provenance graph dynamic updates partial reachability index sound negative answers incremental audit taint 2026` | Direct competition on the exact formulation | No work found; nearest = Incremental Reachability Index (SEA 2025, plain reachability, append-only, **complete** transitive-closure compression) |
| R3-4 | `negative answers reachability queries dynamic graphs sound complete three valued information flow 2024 2025 2026` | Is there already a sound-negative IFC on dynamic graphs? | No; nearest = "When Static Reachability Says No" (static call graphs, degrades negatives to *unknown* -- the opposite direction) |
| R3-5 | `dynamic reachability index AI security agent policy provenance graph updates incremental queries 2025 2026` | AI-security application of the index | PCAS (Datalog + dependency graph, monotone growth), PACE (append-only evidence graph + path search, **no index**) |
| R3-6 | `VLDB 2026 SIGMOD 2026 dynamic label constrained reachability partial index insertion deletion path constraint` | Venue-level race check | No 2026 VLDB/SIGMOD paper identified |

**Residual novelty risk after Round 3:** the *combination* (append-only + label-constrained +
no-false-negative partial index + AI-agent provenance/security application) is unclaimed in the
reviewed literature; each *component* is individually known. This is recorded as a **combination
novelty** claim, not a component novelty claim -- and it is exactly the kind of claim that a
Q2/Q1 reviewer will challenge. See `02_NOVELTY_ANALYSIS/NOVELTY_REPORT.md` section 5.

---

## 5. Search Log -- Deviations and Honest Limitations

1. **Single-screener.** No independent second reviewer -> real selection-bias risk. Mitigated by
   explicit exclusion-reason logging and the self-red-team pass in `09_PEER_REVIEW/`.
2. **Scopus / Web of Science not accessed.** No Scopus-index or JCR-quartile claim is made from
   this environment on the basis of the databases themselves. Quartile statements in
   `07_PUBLICATION/JOURNAL_SELECTION.md` are marked with their verification status.
3. **Semantic Scholar + DBLP + OpenAlex blocked.** Partially compensated, not fully.
4. **Grey literature sampled, not enumerated.** Theses, technical reports and patents were
   sampled through WebSearch (NDLT, ProQuest, institutional repositories, Espacenet, WIPO).
5. **No full-text access to paywalled venues.** IEEE Xplore, ACM DL (beyond open ACM CSUR
   author version), SpringerLink, ScienceDirect full texts were not read; only abstracts/metadata.
6. **Search executed in English only.** Vietnamese-language literature not covered.
