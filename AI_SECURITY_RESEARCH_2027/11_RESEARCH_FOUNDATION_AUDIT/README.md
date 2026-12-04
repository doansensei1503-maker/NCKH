# RESEARCH FOUNDATION AUDIT — SARC / APEX

**Project:** Sound Absence Certificates for Label-Constrained Reachability in
Dynamic AI-Agent Provenance Graphs
**Audit date:** 2026-12-04
**Verdict:** **CONDITIONAL GO** — see
[`09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md`](09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md)
**Author:** 1 · **Budget:** 52 weeks

---

## What this directory is

An **auditable foundation review** of a research project that has not yet
produced any results. It answers one question:

> *Is there a real, open, tractable research problem here, and is this the
> right problem for one author in 52 weeks?*

It is **not** a paper, **not** an implementation, and **not** a results
report. No experimental result, dataset, metric, or proof is asserted here that
was not verified. Where something is unknown, the document says so.

---

## The one-paragraph answer

**The gap is real.** The ACM Computing Surveys 2025 survey states, twice and
verbatim, that *"designing partial indexes without false negatives for dynamic
graphs"* and *"for path-constrained reachability queries"* remains *"an open
challenge."* An exhaustive search — 404 queries, 18,071 raw records, 900 papers
after PRISMA screening — found **no** index that is simultaneously partial,
dynamic, label-constrained, and able to certify a negative answer.

**The solution is unverified.** Three papers — Chen & Singh (TODS 2021), the
ICDE 2023 recursive-label index, and TTP (VLDB 2025) — could each refute the
thesis and have not been read. They cost about eight hours. That is the entire
reason the verdict is *conditional* rather than a plain GO.

**The strongest contribution may not be the index.** An adversarial review
panel of five found that the project's real strength is its **honesty** — it
found five novelty over-claims in the workspace's own framing, proved one
performance criterion false, and identified three soundness defects in the
existing prototype.

---

## Directory map

| # | Directory | Contents |
|---|---|---|
| **00** | [`00_REPOSITORY_AUDIT/`](00_REPOSITORY_AUDIT/) | Full file inventory, contradiction report, missing information, and the 5 defects (F-01…F-05) |
| **01** | [`01_SEARCH_PROTOCOL/`](01_SEARCH_PROTOCOL/) | SLR protocol (PRISMA 2020 + PICOC), 404 search queries, database coverage, search log, screening criteria |
| **02** | [`02_Q1_Q2_COVERAGE/`](02_Q1_Q2_COVERAGE/) | 117-journal universe, 90 journals with a verified Q1/Q2 quartile (SCImago SJR 2024 primary; JCR/CiteScore distinguished), conference coverage (41 venues), access limitations |
| **03** | [`03_LITERATURE_DATABASE/`](03_LITERATURE_DATABASE/) | Master database, DOI verification + reconciliation, duplicates, exclusions, full-text manifest, BibTeX (900 entries), screening-gap analysis |
| **04** | [`04_DEEP_ANALYSIS/`](04_DEEP_ANALYSIS/) | Paper analysis index (3 access tiers over all 900) + 8 analysis files, 40-year research evolution, knowledge map |
| **05** | [`05_NOVELTY_AUDIT/`](05_NOVELTY_AUDIT/) | Equivalence matrices, 13 novelty threats, 10 counter-evidence items, verification report |
| **06** | [`06_DATASET_AUDIT/`](06_DATASET_AUDIT/) | 20-dataset catalog, access verification, requirement matrix, feasibility report |
| **07** | [`07_RESEARCH_GAPS/`](07_RESEARCH_GAPS/) | 9-gap database, evidence matrix, open problems, resolved problems |
| **08** | [`08_RESEARCH_DIRECTIONS/`](08_RESEARCH_DIRECTIONS/) | 12 scored candidates, sensitivity analysis, recommendation, alternatives |
| **09** | [`09_FINAL_FOUNDATION/`](09_FINAL_FOUNDATION/) | Research framework, proposal outline, prerequisites, reading list, roadmap, GO/NO-GO |
| **10** | [`10_INDEPENDENT_REVIEW/`](10_INDEPENDENT_REVIEW/) | Five adversarial reviews + adjudicated final review |

**Root files.** [`FINAL_EXECUTIVE_SUMMARY.md`](FINAL_EXECUTIVE_SUMMARY.md) ·
[`REMAINING_TASKS.md`](REMAINING_TASKS.md) ·
[`AUDIT_PROGRESS.json`](AUDIT_PROGRESS.json)

---

## The audit's headline findings

### 1. The gap is verified by the field's own survey

> *"Designing partial indexes without false negatives for dynamic graphs remains
> an open challenge."*
> *"For path-constrained reachability queries, designing partial indexes without
> false negatives for dynamic graphs remains an open challenge."*
> — ACM Computing Surveys 2025/2026, §5.1 (full text read)

### 2. Four nearest works, each failing exactly one leg

| Work | Partial | Dynamic | Label-constrained | Certifies negatives |
|---|:---:|:---:|:---:|:---:|
| DLCR (PVLDB 2022) | ✗ | ✓ | ✓ | ✓ |
| SEA 2025 | ✗ | ✓ | ✗ | ✓ |
| Landmark (SIGMOD 2017) | ✓ | ✗ | ✓ | ✗ (false-positive oriented) |
| DAGGER (2013) / DBL (2021) | ✗ | ✓ | ✗ | ✓ |
| **Target cell** | ✓ | ✓ | ✓ | ✓ |

### 3. Five novelty over-claims in the existing workspace were found and corrected

| Over-claim | Status |
|---|---|
| "Dynamic label-constrained reachability" | **REFUTED** — DLCR 2022 |
| "Sound absence certificates for reachability" | **REFUTED** — BFL family |
| "Partial reachability indexing" | **REFUTED** — GRAIL 2010 |
| "The design principle" | **REFUTED** — CSUR §5.1 states it |
| "APEX is never slower than brute force" | **FALSE** — F-05; needs a break-even criterion |

See [`07_RESEARCH_GAPS/RESOLVED_PROBLEMS.md`](07_RESEARCH_GAPS/RESOLVED_PROBLEMS.md).

### 4. Three soundness defects in the existing prototype

F-01 (stale frontier), F-02 (class-merging under-approximation), F-03 (stale
closure). These are not bugs to patch — they *are* the research content, and
they are what the differential certification harness will detect.

### 5. No suitable public dataset exists

20 candidates probed, 7 accessible, **0** satisfying the seven structural
requirements. Every accessible one is an *agent execution trajectory*, which
records temporal order, not data flow. **This is a verified research gap
(GAP-05)**, not a search failure.

### 6. The right contribution may be the harness, not the index

A differential certification harness for runtime graph guards is:
corpus-verified as absent (900 papers); unconditional under every kill
criterion; and the one priority claim the evidence actually supports.

### 7. The audit found two problems in itself

**The DOI rate-limiting artefact.** The raw validation run recorded **397 HTTP
429 responses** next to **942 HTTP 404s**. HTTP 429 is *Too Many Requests* — a
statement about the client's request rate, not about the DOI. Quoting the raw
count would have produced a plausible-sounding "~14% invalid DOIs" finding that
was purely an artefact. Re-checking samples of both populations with a polite
delay resolved the ambiguity decisively: **40/40** of the rate-limited rows
resolved, and **60/60** of the 404 rows were genuinely invalid. The corrected
figure is **8,220 / 9,520 resolving (86.3%)**, **942 invalid (9.9%)**, **357
rate-limited and unverified (3.8%)**.

**A screening gap.** Reconciling the archive against the corpus showed that
**7 of the 22 archived full texts were excluded by the keyword classifier**
with the rule `SECURITY_ONLY_NO_ALGORITHM` — *"belongs to security/IFC; has no
index or certificate"* — and **13 more never entered the searched set**.

That rule is wrong for this project: Fides names the scalability limit the
project attacks, NeuroTaint supplies the closest dataset and the closest
provenance model, and the security papers are the *comparison set*. The
900-paper corpus was deliberately not rewritten (that would break the PRISMA
counts); the finding is documented per file in
[`03_LITERATURE_DATABASE/SCREENING_GAP_ANALYSIS.md`](03_LITERATURE_DATABASE/SCREENING_GAP_ANALYSIS.md).

---

## How to use this audit

**If you are the author, starting now:**
1. Read [`09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md`](09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md) — the kill criteria and the four-week authorisation.
2. Read [`09_FINAL_FOUNDATION/RESEARCH_ROADMAP.md`](09_FINAL_FOUNDATION/RESEARCH_ROADMAP.md) — Week 1 starts with the three decisive readings.
3. Read [`05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md`](05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md) §7 — the corrected novelty statement to use.
4. Read [`10_INDEPENDENT_REVIEW/FINAL_REVIEW.md`](10_INDEPENDENT_REVIEW/FINAL_REVIEW.md) — the 31 consolidated corrections.

**If you are reviewing this audit:**
- The protocol is in [`01_SEARCH_PROTOCOL/SLR_PROTOCOL.md`](01_SEARCH_PROTOCOL/SLR_PROTOCOL.md).
- The evidence for each gap is in [`07_RESEARCH_GAPS/GAP_EVIDENCE_MATRIX.csv`](07_RESEARCH_GAPS/GAP_EVIDENCE_MATRIX.csv).
- The gap is in [`05_NOVELTY_AUDIT/MATHEMATICAL_EQUIVALENCE_MATRIX.csv`](05_NOVELTY_AUDIT/MATHEMATICAL_EQUIVALENCE_MATRIX.csv).
- Every access failure is recorded in [`02_Q1_Q2_COVERAGE/ACCESS_LIMITATIONS.md`](02_Q1_Q2_COVERAGE/ACCESS_LIMITATIONS.md).

---

## Honesty statement

This audit was conducted under the constraint that **no unverified claim may be
presented as verified**. Concretely, that means:

- No experimental result appears anywhere in this directory.
- No dataset record count or structural property is asserted without direct
  inspection; the dataset catalog records `structure_verified = NO` for all 20
  candidates.
- Every quartile claim carries its ranking system (JCR / CiteScore / SJR),
  year, and source, and is never conflated across systems.
- The three unread decisive papers are recorded as `INSUFFICIENT_EVIDENCE` on
  every axis, so no downstream document can over-read them.
- The verdict is **CONDITIONAL GO**, not GO — because three specific papers
  could refute the thesis, and they have not been read.
- The proposed theorems are labelled PROPOSED throughout. **None has been
  proved.**

The audit's own most uncomfortable output is the list of things it found
*wrong* — including five claims the workspace was making. That list is the
reason to trust the rest.

---

*Generated 2026-12-04 as part of the Comprehensive Research Foundation Audit
and Systematic Literature Review. All existing workspace files were preserved;
this directory is purely additive.*
