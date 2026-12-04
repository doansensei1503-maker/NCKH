# SCREENING CRITERIA

**Version:** 1.0 · **Date:** 2026-12-04
**Applies to:** `../03_LITERATURE_DATABASE/MASTER_LITERATURE_DATABASE.csv`
**Implementation:** `_tools/audit/prisma_screen.py` (deterministic, re-runnable)

---

## 1. Deduplication (Stage 2)

Applied in order; the first rule that matches wins.

| Rule | Key | Rationale |
|---|---|---|
| `DUPLICATE_DOI` | Normalised DOI (strip `https://doi.org/`, lowercase) | Authoritative identity |
| `DUPLICATE_TITLE_EXACT` | Normalised title: lowercase, non-alphanumerics → space, collapse whitespace | Catches the same preprint under a different DOI |
| `DUPLICATE_TITLE_NEAR` | Token-set Jaccard ≥ 0.92 on normalised titles | Catches typos, subtitle variants, "Extended" / "Revised" prefixes |

**Canonical record** = first seen. Canonical selection is by source order (arXiv, then Crossref,
then OpenAlex, then the rest) and then by query order — deterministic across runs.

**All removed records are retained** in `DUPLICATE_RECORDS.csv` with both the duplicate and the
canonical row, so a merge decision can be audited or reversed.

## 2. Relevance classifier (Stages 3–4)

Six positive axes, weighted:

| Axis | Weight/term | Max | Example terms |
|---|---:|---:|---|
| `reach` | 3 | 9 | reachability, transitive closure, path query, path-constrained, label-constrained, regular path |
| `index` | 2 | 6 | index, indexing, oracle, partial index, landmark index, two-hop, tree-cover, bloom, sketch, filter, cache |
| `soundness` | 2 | 6 | sound, soundness, one-sided error, false negative, over-approximation, conservative, three-valued, unknown, certified, certificate, guarantee, proof, exactness, completeness |
| `dynamic` | 2 | 4 | dynamic graph, incremental, fully dynamic, decremental, append-only, streaming graph, monotone |
| `agent_security` | 2 | 6 | ai agent, llm agent, agentic, tool call, prompt injection, taint, information flow, ifc, provenance, dependency graph, causal graph, runtime monitor, policy enforcement, declassification, llm, agent trace |
| `graph_algo` | 1 | 3 | graph algorithm, dag, directed acyclic, worklist, fixpoint, antichain, lattice, hitting set, set cover, space-time trade-off, lower bound, cell-probe, streaming algorithm |

**Relevance score** = sum of `min(count_in_axis, cap) × weight`, range 0–34; the operational
threshold used in the flow is ≥ 6 for algorithmic inclusion.

## 3. Out-of-domain exclusion

27 domain markers are checked first (medical imaging, clinical trials, genomics, power grids,
crop yields, earthquake engineering, and similar). **Two or more distinct markers ⇒ automatic
exclusion**, before any positive scoring. This prevents the large biomedical/engineering corpora
returned by the broad reachability vocabulary from dominating the corpus.

## 4. Inclusion rules (Stage 5)

A record is **INCLUDE** when at least one rule fires:

| Rule | Condition | Rationale |
|---|---|---|
| **R1** | `reach` ∧ `index` ∧ (`soundness` ∨ `dynamic`) | The core: reachability indexing where the guarantee or the dynamism matters |
| **R2** | `agent_security` ∧ (`index` ∨ `soundness` ∨ `dynamic` ∨ `reach`) | The AI-agent IFC half, including works that bring graph machinery |
| **R3** | `graph_algo` ∧ (`dynamic` ∨ `soundness`) ∧ score ≥ 6 | Mathematical foundations that bear on the lower-bound / amortisation arguments |

## 5. Exclusion rules

| Rule | Condition | Recorded reason |
|---|---|---|
| **E1** | ≥ 2 out-of-domain markers | `OUT_OF_DOMAIN_MARKER` |
| **E2** | No `reach` and no `agent_security` axis | `NO_RELEVANCE_TERMS` |
| **E3** | `agent_security` only, no index/reach/algo machinery | `SECURITY_ONLY_NO_ALGORITHM` |
| **E4** | `reach` only, no index/algo/soundness | `ALGORITHM_ONLY_NO_INDEX` |
| **E5** | Survey venue or position-paper markers | `SURVEY_OR_POSITION` (recorded separately, **retained** for Phase 7 snowballing) |
| **E6** | Duplicate | `DUPLICATE` |

## 6. Special handling

### 6.1 Surveys and position papers
Surveys are **not** excluded from the record — they are marked `SURVEY_POSITION` and retained,
because they are the highest-yield sources for backward snowballing (the CSUR 2025 survey alone
supplied the anchor open challenge). Their *novelty* value is not claimed; they are used as
**finding aids** and as evidence of the state of the field.

### 6.2 Records with an empty abstract
OpenAlex records frequently have no abstract. The classifier therefore runs on the title alone
for those records, which biases **against** including them. This is a known, declared limitation
and is one reason a manual pass over the excluded set is recommended.

### 6.3 Datasets and artifacts
Records from Zenodo, GitHub, and Hugging Face are screened with the same rules. A dataset with no
associated paper is retained under the `D` (dataset) query group and routed to the Phase-11
dataset audit rather than the paper review.

## 7. Known limitations of this classifier

| Limitation | Effect | Mitigation |
|---|---|---|
| Keyword-based, not semantic | Misses work that uses different vocabulary for the same concept | Boolean queries + snowballing are the mitigation; manual re-screen of excluded set is still pending |
| Empty abstracts bias toward exclusion | Under-recall for OpenAlex-sourced records | Manual pass over excluded set; cross-check via Crossref for top candidates |
| English-language markers only | Non-English work may be mis-scored | Declared language limitation |
| No citation-graph expansion built into the classifier | A paper with zero hits in all 7 groups is unreachable by keyword | Backward/forward snowballing (Phase 7) covers this explicitly |

## 8. Audit trail

Every decision is reproducible from the record:

```
MASTER_LITERATURE_DATABASE.csv  ->  screening_decision
                                ->  screening_reason
                                ->  relevance_score
                                ->  query_tag (which query surfaced it)
                                ->  query_text (the exact query)
```

No record is deleted at any stage. Excluded records are written to `EXCLUDED_PAPERS.csv` with
their reason; duplicates to `DUPLICATE_RECORDS.csv` with both rows.

---

*Next: `PRISMA_FLOW.md`.*
