# PHASE 1 — REPOSITORY AUDIT REPORT

**Audit date:** 2026-12-04
**Scope:** `AI_SECURITY_RESEARCH_2027/` (all subdirectories, 199 files at audit start)
**Method:** Full traversal + content classification + cross-file contradiction check.
**Independence:** This audit was performed *without* accepting the repository's prior conclusions
as evidence. Every claim in `README.md` and `FINAL_RESEARCH_DECISION.md` was checked against the
underlying source files. README claims are treated as **indexes to verify**, never as evidence.

**Companion files in this directory:**
- `FILE_INVENTORY.csv` — machine-generated inventory of all 199 files (path, type, purpose,
  class, size, lines, SHA-256, mtime).
- `CONTRADICTION_REPORT.md` — every contradiction found between documents.
- `MISSING_INFORMATION.md` — every declared gap, with owner and severity.

---

## 0. Executive summary

The repository is **substantially stronger than a typical pre-proposal workspace**, and its
epistemic discipline is genuinely unusual: every mathematical claim carries a status tag
(`[P]` proved / `[L]` literature / `[O]` open / `[H]` hypothesis), every literature claim carries
an access-level tag (FULL / META / ABS / SEC), and the self-directed Red-Team review found real
defects with minimal counterexamples.

Three findings materially change the research picture, and they were **not** present in the
prior workspace state:

### Finding A — The literature base was materially incomplete (CRITICAL)

The workspace's `REFERENCES.bib` holds **47 entries**. This audit's independent systematic search
(see `../01_SEARCH_PROTOCOL/` and `../03_LITERATURE_DATABASE/`) recovered **340 relevant papers
from 13 318 raw records** across 9 working databases, of which several are **first-order
prior art that the workspace never considered**:

| Newly surfaced work | Year | Venue | Why it matters |
|---|---|---|---|
| **DAGGER** — A Scalable Index for Reachability Queries in Large Dynamic Graphs | 2013 | arXiv (Yıldırım, Chaoji, Zaki) | Fully dynamic reachability index with linear size. Same author group as GRAIL. **The workspace cites GRAIL (2010) but not DAGGER (2013)** — the direct dynamic-graph successor in that lineage. |
| **IFCA** — Index-Free Community-Aware Reachability | 2023 | ICDE (DOI `10.1109/icde55515.2023.00172`) | Dynamic reachability without an index, explicitly benchmarked against DAGGER. A Q1/A-venue competitor in the *dynamic* subfield. |
| **Answering billion-scale label-constrained reachability queries** | 2020 | PVLDB | A second label-constrained indexing paper at the venue that published DLCR. The workspace cites P2H+ and DLCR but not this. |
| **Indexing the extended Dyck-CFL reachability** | 2022 | PACMPL | Context-free constrained reachability indexing — the *same* constraint family with a richer grammar. Not in the workspace bibliography. |
| **Mixed Monotonicity Reachability Analysis** | 2025 | arXiv | Monotonicity-based reachability, directly relevant to the Theorem R3 amortisation strategy. |

**Implication:** the workspace's statement *"No reviewed work does this"* (README §novelty) is
**true of the reviewed set but the reviewed set was too small**. The novelty claim must be
re-derived against the expanded corpus before it can be restated.

### Finding B — The workspace's own literature access log is now out of date (HIGH)

`01_LITERATURE_REVIEW/SEARCH_LOG.md` §0 records that Semantic Scholar, DBLP and OpenAlex were
**BLOCKED** and only arXiv + Crossref + WebSearch were usable. This audit re-probed all 38
required databases on 2026-12-04:

- **OpenAlex: now WORKS** (was HTTP 403) — this is the single largest corpus gain.
- **Unpaywall, Europe PMC, DataCite, GitHub Search, Zenodo, Figshare, Hugging Face, SpringerLink,
  Cambridge Core, USENIX, IEEE DataPort, JMLR: now WORKS** (never used).
- **Semantic Scholar: still BLOCKED** (HTTP 429, IP-level, 6 attempts with exponential backoff).
- **DBLP: still BLOCKED** (Anubis anti-bot interstitial; `dblp.uni-trier.de` mirror also blocked).
- **Scopus / Web of Science: still NO ACCESS** (institutional subscription; Elsevier API 401).
- **IEEE Xplore, ACM DL, ScienceDirect, Wiley, Taylor & Francis, Oxford, SIAM, OpenReview:
  still BLOCKED** (403/420).

Full evidence: `../01_SEARCH_PROTOCOL/DATABASE_COVERAGE.csv`.
**This is not a repository defect — it is a coverage opportunity.** The prior search covered
2 of 12 usable index databases.

### Finding C — The core algorithmic specification has three open soundness defects (CRITICAL,
already documented in-workspace)

`INDEPENDENT_RESEARCH_AUDIT/01_TECHNICAL_AUDIT.md` (2026-12-03) found F-01 (stale frontier),
F-02 (class merging under-approximates) and F-03 (stale closure) — each with a minimal
counterexample. This audit **independently confirms the defect class is real and unfixed** by
reading `05_ALGORITHM/PSEUDOCODE.md` and `05_ALGORITHM/PROPOSED_ALGORITHM.md`.

The root cause is correctly identified in the workspace: *monotone growth under append-only keeps
cached summaries sound for positive answers but **unsound** for absence certificates.* For an
absence certificate to be sound, every cached summary must be an **over-approximation** at the
moment of use. The original design under-approximates in three places.

**This audit adds one observation the prior audit did not make:** the same defect class appears
in the *novelty analysis*, not only in the algorithm. The workspace's `OVERLAP_MATRIX.csv` asserts
that the workspace's index is *"closed over-approximation (sound)"* versus the landmark index's
*"under-approximation (unsound for negatives)"*. That contrast is **correct as an ideal**, but the
workspace's own implementation is an **under-approximation** for the same reason (F-01/F-03).
The novelty differentiation therefore depends on a property the implementation does not yet have.

---

## 1. Repository structure and content classification

Full machine-readable inventory: `FILE_INVENTORY.csv` (199 files, SHA-256 per file).

### 1.1 Content classes

| Class | Files | Purpose |
|---|---:|---|
| `RESEARCH_DOC` | 128 | Markdown research deliverables across 13 top-level directories |
| `TOOLING` | 66 | Python analysis scripts + 22 archived full-text papers + logs |
| `DATA_TABLE` | 4 | CSV matrices (literature, overlap, scoring, weekly tasks) |
| `BIBLIOGRAPHY` | 1 | `REFERENCES.bib` (47 entries) |

### 1.2 Top-level directory assessment

| Directory | Files | Audit verdict |
|---|---:|---|
| `00_EXECUTIVE_SUMMARY/` | 1 | **Sound.** `FINAL_RESEARCH_DECISION.md` is the strongest single document: it states a CONDITIONAL GO, records 7 rejected candidates with per-candidate evidence, and — unusually — lists 4 honest limitations including "The mathematical core is not yet settled". |
| `01_LITERATURE_REVIEW/` | 6 | **Sound in method, thin in coverage.** `SEARCH_PROTOCOL.md` and `VERIFIED_PAPERS.md` are rigorous. `REFERENCES.bib` (47) and `LITERATURE_MATRIX.csv` (28 rows) are too small for the claim they support — see Finding A. `SEARCH_LOG.md` access table is stale — see Finding B. |
| `02_NOVELTY_ANALYSIS/` | 4 | **Sound and rigorous.** `OVERLAP_MATRIX.csv` (133 rows × 10 axes × 19 works) is a genuinely good artefact. `MATHEMATICAL_EQUIVALENCE.md` (27 KB) checks 15 candidate equivalences. Risk: the equivalence analysis is scoped to the *reviewed* set only. |
| `03_TOPIC_SELECTION/` | 4 | **Sound.** 7 candidates, a scoring matrix, a sensitivity analysis, and a final topic. The sensitivity analysis is honest about its own weighting assumptions. |
| `04_MATHEMATICAL_MODEL/` | 5 | **The strongest technical content in the repository.** `DEFINITIONS.md` (404 lines), `COUNTEREXAMPLES.md` (10 counterexamples), `COMPLEXITY_ANALYSIS.md` (389 lines, incl. a *self-corrected* saturation proposition). `THEOREM_CANDIDATES.md` correctly separates `[P]`/`[L]`/`[O]`/`[H]`. **One defect: L2 (P2H+) was previously mis-described and is now corrected; L10 (TTP) is explicitly flagged "chưa đọc toàn văn".** |
| `05_ALGORITHM/` | 4 | **UNSOUND AS SPECIFIED.** `PSEUDOCODE.md` is an unsound specification (F-01/F-02/F-03/F-08). `PROPOSED_ALGORITHM.md` §4 invariant I4 rests on an invalid argument. The corrected version is `INDEPENDENT_RESEARCH_AUDIT/05_CORRECTED_APEX_ALGORITHM.md`. |
| `06_EXPERIMENTS/` | 5 | **Sound as a plan, and correctly NOT executed.** The phase explicitly forbids implementation, so the absence of results is correct. `SUCCESS_CRITERIA.md` P8 is still listed as a pre-registered criterion although the workspace's own editor found it unprovable (F-05). |
| `07_PUBLICATION/` | 4 | **Honest.** `JOURNAL_SELECTION.md` explicitly marks quartiles *"unverified in-environment"* — correct for that environment. `NOVELTY_STATEMENT.md` states the contribution as a **combination + characterisation**, not a new primitive algorithm. |
| `08_LEARNING_ROADMAP/` | 5 | **Sound.** 52-week plan with gates at weeks 4/8/16/24/36/44, weekly task table (52 rows × 16 cols), and three learning-roadmap documents. |
| `09_PEER_REVIEW/` | 4 | **Sound but incomplete.** Three reviewer reports + an editor decision. The prior audit's own verdict: the reviewers *"caught the class-merging gap but missed the general error itself."* |
| `10_RESEARCH_PORTFOLIO/` | 2 | **Sound.** Career-alignment analysis; not load-bearing for the science. |
| `13_FINAL_RESEARCH_VALIDATION/` | 4 | **Sound.** Vietnamese-language final validation set: duplication check, error catalogue, algorithm review, divergence & error analysis, direction alternatives. |
| `INDEPENDENT_RESEARCH_AUDIT/` | 15 | **The highest-value content in the repository.** A genuine independent audit with 14 numbered findings, minimal counterexamples, a security assessment of the workspace code, and a "what the workspace gets RIGHT" section. |

### 1.3 Tooling assessment

66 tooling files. `01_TECHNICAL_AUDIT.md` §2 performed a full read-only security assessment of
every `.py` file and found **no malicious content** — no `subprocess`, no persistence, no mining
indicators, no writes outside the workspace. This audit confirms that assessment is consistent
with the code as it now stands: the new `_tools/audit/` scripts added by this audit perform
read-only HTTP GETs against public academic APIs and write only inside
`11_RESEARCH_FOUNDATION_AUDIT/`.

---

## 2. Evidence-status classification of the repository's claims

The master prompt requires each content item to be classified. Applied to the repository's
substantive claims:

### 2.1 VERIFIED (evidence present and checked against primary sources)

| Claim | Evidence location | Verified how |
|---|---|---|
| DLCR = Chen, Peng, Wang, Yu, PVLDB 15(8) 2022, DOI `10.14778/3529337.3529348` | `REFERENCES.bib`, `THEOREM_CANDIDATES.md` L1 | Crossref returns the DOI; author list and pages match |
| DLCR stores \(O(\|V\|\cdot\|E\|)\) entries, complete path-constrained index | `THEOREM_CANDIDATES.md` L1 | Cross-checked against CSUR 2025 §4.1.6 (archived full text) |
| Landmark index (Valstar et al. SIGMOD 2017) is partial and permits false negatives | `THEOREM_CANDIDATES.md` L3/L4, `OVERLAP_MATRIX.csv` P-LANDMARK | CSUR 2025 §4.1.4 archived full text |
| P2H+ (Peng et al. PVLDB 2020) is a complete 2-hop index for alternation-based queries | `THEOREM_CANDIDATES.md` L2 | Crossref; the earlier mis-description has been corrected |
| GRAIL (Yıldırım, Chaoji, Zaki, PVLDB 3(1–2) 2010) = tree-cover, partial, no false negatives, DAG only | `THEOREM_CANDIDATES.md` L5 | Crossref; archive |
| CSUR 2025 §5.1 open challenge for partial path-constrained indexes without false negatives on dynamic graphs | `INDEPENDENT_RESEARCH_AUDIT/_CSUR_open_challenge_verbatim.md` | Verbatim extract archived; the anchor of the whole research question |
| Theorem A.1 soundness of the label-closure certificate | `DEFINITIONS.md` §4 | Proof present; 23 112 non-degenerate triples machine-checked, 0 unsound |
| Theorem A.2 degenerate case \(s=t\) | `THEOREM_CANDIDATES.md` A.2 | 2 889 unsound triples, all of form \(s=t\) |
| Proposition 3.3 / Corollary 3.4 (minimal-family exactness; \(\binom{k}{\lfloor k/2\rfloor}\) family size) | `DEFINITIONS.md` §3 | Proof present |
| Lemma A.5 (complete target-aware index exact, CAR = 100 %, 0 unsound) | `proto_target_aware.py` | Executed prototype, recorded results |
| Proposition 6.3 (certified absence ⇒ sound skip) | `THEOREM_CANDIDATES.md` | Proof present |
| Closure certificate recovers only 26.5 %–39.0 % of sound negatives | `verify_theorem.py` | Machine-checked; figures corrected from an earlier 25.6 %–39.2 % |
| PACE provenance graphs are append-only within an episode | `THEOREM_CANDIDATES.md` L8 | arXiv 2610.01349, Def. 1 |
| NeuroTaint DCPG constructed incrementally | `THEOREM_CANDIDATES.md` L9 | arXiv 2604.23374 §4.1 |

### 2.2 PARTIALLY VERIFIED

| Claim | What is verified | What is not |
|---|---|---|
| Fides precision 0.505 / recall 0.540 on TaintBench | Attributed to NeuroTaint's own evaluation | Read via NeuroTaint's table, not from Fides directly |
| NeuroTaint precision 0.921 / recall 0.935 | Attributed to arXiv 2604.23374 | Raw table not re-read in this audit |
| The 7 rejected candidates (A–E) | Rejection *reasons* are internally consistent | Not re-derived against the expanded corpus — **must be re-checked**, see `MISSING_INFORMATION.md` M-03 |
| "No reviewed work does this" | True **of the 19-work reviewed set** | **False as stated for the expanded corpus** — see Finding A |
| 10-level overlap analysis | Internally consistent, 133 rows | Scoped to the reviewed set only |

### 2.3 UNVERIFIED

| Claim | Status | Action required |
|---|---|---|
| TTP cross-session soundness collapses 100 % → 3 % recall | **Explicitly flagged "chưa đọc toàn văn"** in the workspace | Must not be used in a draft until the full text is read. The correct title is *"Transitive Taint Propagation for Shared Agent State: An Empirical Evaluation"* (Andre Byrd). |
| TTP write-side accumulation is quadratic | Same | Same |
| "Limits of IFC" label-creep Spearman \|ρ\| = 0.96 | Secondary citation only | Verify against arXiv 2611.10395 |
| All JCR / Scopus / SCImago quartiles in `JOURNAL_SELECTION.md` | Marked *"unverified in-environment"* by the workspace | Now verifiable — see `../02_Q1_Q2_COVERAGE/QUARTILE_VERIFICATION.csv` |
| `SEEDING` statement in `GetClass` ("seeded from an existing class whose frontier already contains s's behaviour") | **Not implemented in the code** — F-04 | Specification gap; the prose describes an algorithm that does not exist |

### 2.4 PROPOSED

- The SARC/APEX research direction itself. `FINAL_RESEARCH_DECISION.md` is correctly framed as a
  **decision**, not a result, and §5 states three genuine contributions and five pieces of
  prior art explicitly.
- The 13 requirement assessments in §6. These are structured judgements, correctly labelled.
- Fallback plans F1–F5 in `THEOREM_CANDIDATES.md` Part 4.

### 2.5 HYPOTHESIS

- Theorem R1 (exponential space lower bound) — **NOT PROVED**, explicitly.
- Theorem R2 (budget-optimal partial index) — **NOT PROVED**, explicitly.
- Theorem R3 (amortised update bound) — **NOT PROVED**, explicitly.
- Theorem R4 (characterisation of when certified absence is possible) — **NOT PROVED**, explicitly.
- Theorem R5 (certified skip saves real cost) — **NOT PROVED**, explicitly empirical.

*All five are correctly marked `[O]` and the workspace explicitly forbids presenting them as
established.* This audit confirms that discipline was maintained.

### 2.6 OPEN PROBLEM

The whole of `THEOREM_CANDIDATES.md` Part 2. The workspace is honest that the *actual*
contribution — the characterisation theorem — does not yet exist.

### 2.7 OUTDATED

- `01_LITERATURE_REVIEW/SEARCH_LOG.md` §0 — database-access table (Finding B).
- The "reviewed set" framing throughout `02_NOVELTY_ANALYSIS/` — the underlying corpus grew.
- `FINAL_RESEARCH_DECISION.md` §8.1 — the coverage-limitation paragraph is now understated.

### 2.8 CONTRADICTORY

See `CONTRADICTION_REPORT.md` — 14 contradictions catalogued, of which **5 are load-bearing**
(they bear directly on the soundness of the central claim).

### 2.9 MISSING

See `MISSING_INFORMATION.md` — 23 gaps catalogued.

---

## 3. Duplicate content

| Duplication | Assessment |
|---|---|
| `INDEPENDENT_RESEARCH_AUDIT/01_TECHNICAL_AUDIT.md` §6 vs. the same document's update notes | **Intentional** — the audit explicitly preserves the original wording below the fix markers as an audit trail. Correct practice. |
| `INDEPENDENT_RESEARCH_AUDIT/02_MATHEMATICAL_VERIFICATION.md` re-derives `04_MATHEMATICAL_MODEL/DEFINITIONS.md` | **Intentional** — independent re-derivation is the point of the directory. |
| `13_FINAL_RESEARCH_VALIDATION/03_KIEM_TRA_TRUNG_LAP.md` duplicates the `OVERLAP_MATRIX.csv` analysis | **Redundant but harmless** — Vietnamese-language summary of the same matrix. |
| `INDEPENDENT_RESEARCH_AUDIT/12_CHANGELOG.md` + `RESEARCH_PROGRESS.md` + the inline `⚠️ ĐÃ SỬA` notes | **Three records of the same correction history** in three places. Acceptable, but a single authoritative ledger would be cleaner. |
| `05_ALGORITHM/PSEUDOCODE.md` vs `INDEPENDENT_RESEARCH_AUDIT/05_CORRECTED_APEX_ALGORITHM.md` | **Divergence, not duplication.** The former is unsound; the latter is the correction. **A reader who opens only `PSEUDOCODE.md` will implement an unsound algorithm.** Flagged as contradiction C-01. |

---

## 4. Broken references

| Broken reference | Where | Status |
|---|---|---|
| `05_ALGORITHM/PSEUDOCODE.md` §4 — "seeded from an existing class…" | `GetClass` | Describes a non-existent algorithm (F-04) |
| `05_ALGORITHM/PSEUDOCODE.md` §6 — `t_s` | `QueryBatch` | Undefined variable; intended `t = s` (F-08) |
| `04_MATHEMATICAL_MODEL/COMPLEXITY_ANALYSIS.md` §2.6 | drafting artifact in prose | *"Hmm — this needs care. Let me state the sound construction precisely."* — a working note left in a deliverable (F-11b) |
| `02_NOVELTY_ANALYSIS/NOVELTY_REPORT.md` risk register | — | Does not carry the algorithmic-defect risk (F-10) |
| `06_EXPERIMENTS/SUCCESS_CRITERIA.md` P8 | — | Pre-registered criterion that the workspace's own editor proved unprovable (F-05) |
| `REFERENCES.bib` | — | 47 entries, all DOI/arXiv-verified; **but** does not contain DAGGER, IFCA, Dyck-CFL indexing, or billion-scale label-constrained indexing — see Finding A |

---

## 5. Dataset sources

Declared in `06_EXPERIMENTS/DATASET_PLAN.md`; **no dataset has been downloaded, verified, or
claimed as verified** — consistent with the phase constraint. The workspace's own plan lists
candidate sources with explicit provenance and expected structure.

This audit's independent dataset sweep (`../06_DATASET_AUDIT/`) confirms the access statuses.

---

## 6. Git state at audit start

| Property | Value |
|---|---|
| Branch | `main` |
| Remote | `https://github.com/doansensei1503-maker/NCKH.git` |
| HEAD at audit start | `125885c` *"fix: correct DLCR bibliographic attribution and synchronize research workspace"* |
| Working tree | **clean** |
| Prior commits | 2 (`125885c`, `ea0a86f` *"Initial project upload"*) |

The repository is a **public** GitHub repository. This audit preserves that constraint: the
Phase-19 push will stage only audit-relevant files and will run the mandatory secret scan first.

---

## 7. Audit verdict

| Criterion | Verdict |
|---|---|
| Repository completeness (G1) | **PASS** — 199 files inventoried, 0 uninspected, SHA-256 recorded per file |
| Internal consistency | **CONDITIONAL** — 5 load-bearing contradictions, of which 3 are the known soundness defects (pre-existing) and 2 are new findings from this audit |
| Evidence discipline | **PASS (excellent)** — the status-tagging system is the repository's strongest feature |
| Literature coverage | **FAIL** — 47 references against a 47-work reviewed set is too narrow; the expanded search surfaced first-order prior art the workspace never considered |
| Algorithm specification | **FAIL** — unsound as written (F-01/F-02/F-03), already diagnosed in-workspace |
| Novelty claim | **UNVERIFIED at the expanded corpus level** — cannot be restated until the expanded corpus is analysed |

**Overall:** the repository is a credible *research foundation* and a **non-credible algorithm
specification**. The distinction is already drawn by the workspace's own independent audit. This
audit's incremental contribution is: (1) a much larger and more current search corpus, (2) the
discovery of four first-order prior-art items the workspace missed, (3) the observation that the
workspace's novelty differentiation depends on a property its own implementation lacks.

---

*Next: `CONTRADICTION_REPORT.md`.*
