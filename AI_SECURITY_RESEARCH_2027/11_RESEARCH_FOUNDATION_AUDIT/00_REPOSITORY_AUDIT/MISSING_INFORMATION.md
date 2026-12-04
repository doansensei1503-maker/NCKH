# MISSING INFORMATION — Phase 1

**Audit date:** 2026-12-04
**Scope:** Every gap, unverified claim, and absent artefact identified in the repository audit.

**How to read the columns**
- **Owner** — who must act (AUTHOR = the researcher; AUDIT = resolved by this audit's deliverables).
- **Blocks** — which completion gate or manuscript section is blocked while the item is open.
- **Severity** — `CRITICAL` (invalidates a claim) · `HIGH` (blocks acceptance) ·
  `MEDIUM` (weakens a claim) · `LOW` (hygiene).

---

## A. Gaps in the mathematical foundation

| ID | Missing | Owner | Blocks | Sev |
|---|---|---|---|---|
| **M-A1** | **Theorem R1 — space lower bound.** The actual contribution. `THEOREM_CANDIDATES.md` R1 is a hypothesis with a proof *strategy*, not a proof. | AUTHOR | G4, G6, G7 | CRITICAL |
| **M-A2** | **Theorem R2 — budget-optimal partial index.** The construction \(\mathcal{I}_B\) with soundness + CAR bound \(\varphi(B,k)\). Not built. | AUTHOR | G4, G6, G7 | CRITICAL |
| **M-A3** | **Theorem R3 — amortised update bound.** The \(O(m\cdot\alpha(k,B)+n\cdot k\cdot B)\) claim. The prior audit's F-06 shows the specified worklist does not establish saturation, so the bound does not follow from the current pseudocode. | AUTHOR | G4 | CRITICAL |
| **M-A4** | **Theorem R4 — characterisation.** For which \((G, s, t, \Psi)\) is a cheap sound certificate of absence possible? The "label-cut certificate" idea is proposed but not formalised. | AUTHOR | G4 | HIGH |
| **M-A5** | **Theorem R5 — security instantiation.** "Certified skip saves real cost" is empirical and unmeasured. | AUTHOR | G4, G5 | HIGH |
| **M-A6** | **The query-workload model.** R1's proof strategy is explicitly blocked on *"a precise query-workload model"*. No such model is specified anywhere. | AUTHOR | M-A1 | HIGH |
| **M-A7** | **The adversary construction** for R1 (explicitly listed as required). | AUTHOR | M-A1 | HIGH |
| **M-A8** | **The over-approximation correctness proof.** The crux of R2 is that the computed \(\widehat{U}(s,t)\supseteq U(s,t)\). `THEOREM_CANDIDATES.md` says *"The construction's correctness reduces to proving that the computed \(\widehat{U}\) indeed over-approximates"* — not done. | AUTHOR | M-A2 | CRITICAL |
| **M-A9** | **The number of labels \(k\) is unbounded in the model.** Corollary 3.4 gives exponential family size in \(k\), and the exponential lower bound R1 inherits that. A usable result needs a bounded-\(k\) theorem (fallback F1 restricts to \(k=3\)). | AUTHOR | M-A1, M-A2 | HIGH |
| **M-A10** | **Fallback F2 is unimplemented.** The *laminar label algebra* restriction (labels in a tree, admissible sets downward-closed subtrees) is the highest-feasibility fallback (rated "High") and would make closure computation a tree-ancestor test. No write-up exists. | AUTHOR | G6 | HIGH |

---

## B. Gaps in the algorithm specification

| ID | Missing | Owner | Blocks | Sev |
|---|---|---|---|---|
| **M-B1** | **The differential fuzz harness.** `01_TECHNICAL_AUDIT.md` §8 calls it *"the single highest-leverage piece of work remaining"*. It must assert `Certify(s,t,Ψ)=FALSE ⟹ brute_reach(s,t,Ψ)=false` under **interleaved insertions and queries**, and must exercise **class merging**. Neither exists. The existing `verify_theorem.py` tests only the node-local closure and never inserts between queries. | AUTHOR | G4, G6 | CRITICAL |
| **M-B2** | **Version/epoch gating implementation.** The repair for F-01 and F-03 is specified in prose in `05_CORRECTED_APEX_ALGORITHM.md` but not implemented or specified at the pseudocode level with enough precision to code from. | AUTHOR | G4 | CRITICAL |
| **M-B3** | **Class merging decision.** Option (a) remove merging, or option (b) union-over-members. The audit recommends (a). **Not decided.** | AUTHOR | G4 | CRITICAL |
| **M-B4** | **The reverse Ψ-edge adjacency** required by the F-06/F-07 repair (the standard incremental-reachability technique). Not specified. | AUTHOR | M-A3 | HIGH |
| **M-B5** | **The `GetClass` seeding procedure.** `PSEUDOCODE.md` §4 describes "seeding from an existing class whose frontier already contains s's behaviour" — a procedure that is neither defined nor implemented. The membership test required to make it sound is itself a reachability query. | AUTHOR | G4 | HIGH |
| **M-B6** | **The break-even group-size distribution.** F-05/M5 require measuring the distribution of queries per (source-class, policy) group on real traces. Without it, the cost claim cannot be stated honestly. | AUTHOR | G6 | HIGH |
| **M-B7** | **The `t_s` undefined variable** in `PSEUDOCODE.md` §6. Trivial, but in the batch path that the amortisation argument rests on. | AUTHOR | G4 | MEDIUM |
| **M-B8** | **A single notational convention** for the frontier/class relationship (C-09) and for "sound" vs "exact" (C-10). | AUTHOR | G7 | MEDIUM |

---

## C. Gaps in the literature base

| ID | Missing | Owner | Blocks | Sev |
|---|---|---|---|---|
| **M-C1** | **Four first-order prior-art items not in the 47-entry bibliography:** DAGGER (2013, Yıldırím/Chaoji/Zaki, arXiv 1301.0977); IFCA (ICDE 2023, DOI `10.1109/icde55515.2023.00172`); "Answering billion-scale label-constrained reachability queries" (PVLDB 2020); "Indexing the extended Dyck-CFL reachability" (PACMPL 2022). **All four bear directly on the novelty claim.** | AUDIT (this audit) → AUTHOR (to cite) | G4, G7 | CRITICAL |
| **M-C2** | **The TTP full text.** `THEOREM_CANDIDATES.md` L10 flags the 100 % → 3 % recall figures as unverified; the executive summary nevertheless uses them as a load-bearing premise. Correct title: *"Transitive Taint Propagation for Shared Agent State: An Empirical Evaluation"* (Andre Byrd). | AUTHOR | G3 | HIGH |
| **M-C3** | **The "Limits of IFC" paper's label-creep correlation** (Spearman \|ρ\| = 0.96) — cited second-hand only (arXiv 2611.10395). | AUTHOR | G3 | MEDIUM |
| **M-C4** | **Fides' precision/recall read from Fides itself**, not only from NeuroTaint's evaluation table. | AUTHOR | G3 | MEDIUM |
| **M-C5** | **NeuroTaint's raw Table 3** re-read. | AUTHOR | G3 | MEDIUM |
| **M-C6** | **A defensible recall statement for the literature review.** 19 analysed works out of 2 720 retrieved is a 0.7 % yield — adequate for hypothesis-driven discovery, inadequate for a systematic-review claim. The expanded search in `../03_LITERATURE_DATABASE/` supplies the missing protocol. | AUDIT (done) | G2 | CRITICAL |
| **M-C7** | **Scopus and Web of Science coverage.** Still inaccessible (Elsevier API 401; Clarivate requires institutional subscription). WoS-only ESCI journals and non-English venues are **not covered** by this audit either. Must be declared as a residual limitation, not silently omitted. | — (environment) | G2, G3 | HIGH |
| **M-C8** | **DBLP coverage.** Blocked by an Anubis anti-bot interstitial on both `dblp.org` and the `dblp.uni-trier.de` mirror. Crossref + OpenAlex cover the same venue metadata, so the residual gap is small but non-zero. | — (environment) | G2 | MEDIUM |
| **M-C9** | **Semantic Scholar coverage.** HTTP 429, IP-level, confirmed again on 2026-12-04 with 3 further attempts. | — (environment) | G2 | MEDIUM |
| **M-C10** | **Every quartile claim in `07_PUBLICATION/JOURNAL_SELECTION.md`** was marked *"unverified in-environment"* by the workspace. Now verifiable via WebSearch → SCImago/JCR. This audit verified 26 journals; the remainder are listed in `../02_Q1_Q2_COVERAGE/JOURNAL_UNIVERSE.csv` as `QUARTILE_UNVERIFIED` and remain the author's task. | AUDIT (partial) → AUTHOR (remainder) | G3 | HIGH |
| **M-C11** | **Backward/forward snowballing to exhaustion.** The workspace did targeted expansion but did not run the two-consecutive-round stopping rule the master prompt requires. | AUDIT (this audit, Phase 7) | G4 | HIGH |
| **M-C12** | **Special-issue and survey-in-journal sweeps.** Phase 3.3 requires checking surveys and special issues per journal; the workspace did not do this systematically. | AUDIT (this audit) | G2, G4 | MEDIUM |

---

## D. Gaps in the dataset plan

| ID | Missing | Owner | Blocks | Sev |
|---|---|---|---|---|
| **M-D1** | **No dataset is verified as obtainable.** `06_EXPERIMENTS/DATASET_PLAN.md` is a plan with candidate sources; **nothing has been downloaded, opened, or structurally confirmed.** The master prompt requires: *"If you cannot inspect the data directly, do not assert structure or record counts."* | AUDIT (this audit, Phase 11) → AUTHOR (acquisition) | G5 | CRITICAL |
| **M-D2** | **No public dataset is known to have the three properties the method needs simultaneously:** (a) append-only provenance, (b) multiple edge labels, (c) ground-truth reachability. Real agent traces give (a) and (b); benchmark graphs give (c) but not the labels or the agent semantics. This is the **structural risk of the whole direction** and must be stated as such. | AUDIT (this audit) → AUTHOR (mitigation) | G5, G6 | CRITICAL |
| **M-D3** | **The mapping from a real agent trace to a labelled DAG is unvalidated.** `FINAL_RESEARCH_DECISION.md` §8.4 states this plainly. Without it the paper becomes "pure graph theory with an illustrative application". | AUTHOR | G6, G7 | HIGH |
| **M-D4** | **No taint-labelling function.** Which edge labels are "taint-bearing" is policy-dependent; no labelling function is specified. | AUTHOR | G6 | HIGH |
| **M-D5** | **The TaintBench / agent-security benchmark landscape** has not been enumerated for Phase 11. | AUDIT (this audit) | G5 | MEDIUM |
| **M-D6** | **Artifact repositories (GitHub / Zenodo / Figshare / HF)** have not been surveyed for the *artifacts of the specific papers* under comparison, only for generic dataset names. | AUDIT (this audit) | G5, G6 | MEDIUM |

---

## E. Gaps in the experimental plan

| ID | Missing | Owner | Blocks | Sev |
|---|---|---|---|---|
| **M-E1** | **No experiments exist.** Correct for this phase (the mandate forbids implementation). | — | — | n/a |
| **M-E2** | **P8 is unprovable as written** and must be replaced by the break-even condition before it is pre-registered (C-03). | AUTHOR | G7 | HIGH |
| **M-E3** | **No baseline is implemented**, including the two the workspace itself identifies as necessary: the **landmark index** (nearest competitor) and **DAGGER / IFCA** (dynamic reachability). | AUTHOR | G6 | HIGH |
| **M-E4** | **No soundness-fuzzing protocol in the experimental plan.** The workspace's own audit says a differential harness is the highest-leverage work. | AUTHOR | G6 | HIGH |
| **M-E5** | **CAR is not defined as an evaluation metric with a precise estimator.** The workspace uses "CAR" throughout; the formal definition (and its relationship to "certified-absence rate") is not pinned down in one place. | AUTHOR | G6 | MEDIUM |

---

## F. Gaps in the publication and positioning documents

| ID | Missing | Owner | Blocks | Sev |
|---|---|---|---|---|
| **M-F1** | **The novelty statement must be re-derived** against the expanded corpus (C-05, M-C1). The current text is scoped to a 19-work reviewed set. | AUDIT (this audit) → AUTHOR (restate) | G4, G7 | CRITICAL |
| **M-F2** | **The correction is not propagated.** C-01/C-02/C-03 require dated annotation banners on `05_ALGORITHM/PSEUDOCODE.md`, `05_ALGORITHM/PROPOSED_ALGORITHM.md`, `05_ALGORITHM/ALGORITHM_COMPARISON.md`, `06_EXPERIMENTS/SUCCESS_CRITERIA.md`. | AUTHOR | G4 | HIGH |
| **M-F3** | **The `READ THIS FIRST` orientation is absent.** A reader entering `05_ALGORITHM/` finds the unsound specification. | AUTHOR | G4 | HIGH |
| **M-F4** | **Venue selection rests on unverified quartiles.** `JOURNAL_SELECTION.md` is honest about this but the target list is therefore provisional. | AUTHOR | G7 | MEDIUM |
| **M-F5** | **No artifact/DOI is registered.** For a 52-week project with a reproducibility commitment, an early software-artifact DOI (Zenodo) makes the later reproducibility claim checkable. | AUTHOR | G7 | LOW |

---

## G. Gaps this audit closes

| ID | Was missing | Now provided by |
|---|---|---|
| **M-G1** | A full, checksummed inventory of every file in the repository | `00_REPOSITORY_AUDIT/FILE_INVENTORY.csv` (199 files, SHA-256 each) |
| **M-G2** | A cross-file contradiction register | `00_REPOSITORY_AUDIT/CONTRADICTION_REPORT.md` (14 contradictions) |
| **M-G3** | A current database-access map (38 sources, probed) | `01_SEARCH_PROTOCOL/DATABASE_COVERAGE.csv` |
| **M-G4** | An expanded, systematic keyword protocol across 7 topic groups + 12 Boolean queries | `01_SEARCH_PROTOCOL/SEARCH_QUERIES.csv` |
| **M-G5** | A deduplicated master corpus with PRISMA screening | `03_LITERATURE_DATABASE/` (13 318 raw → 8 807 dedup → 340 included) |
| **M-G6** | A DOI verification registry | `03_LITERATURE_DATABASE/DOI_VERIFICATION.csv` |
| **M-G7** | A Q1/Q2 journal universe with verified quartiles for 26 journals | `02_Q1_Q2_COVERAGE/JOURNAL_UNIVERSE.csv` |
| **M-G8** | A conference coverage table with CORE/CCF ranks (not mislabelled as quartiles) | `02_Q1_Q2_COVERAGE/CONFERENCE_COVERAGE.csv` |
| **M-G9** | A dataset access verification | `06_DATASET_AUDIT/` |
| **M-G10** | A novelty/equivalence re-derivation against the expanded corpus | `05_NOVELTY_AUDIT/` |

---

## H. Priority order for the author

Ranked by the ratio of claim-risk-removed to effort.

**Tier 1 — do before anything else (blocks the correctness of the central claim)**
1. **M-B1** — build the differential fuzz harness. It is cheap, it is decisive, and it would have
   caught F-01/F-02/F-03 immediately.
2. **M-B2 + M-B3** — implement version gating; decide the class-merging question.
3. **M-F2 + M-F3** — add the status banners. Purely editorial, removes 3 LOAD-BEARING
   contradictions from the reader's path, costs minutes.

**Tier 2 — do before drafting (blocks the novelty claim)**
4. **M-C1** — read and cite DAGGER, IFCA, billion-scale label-constrained, Dyck-CFL indexing;
   re-run the overlap matrix on the expanded corpus.
5. **M-C2** — read TTP; fix the title; or drop the argument.
6. **M-A10** — write up fallback F2 (laminar label algebra). Highest-feasibility concrete
   theorem available today.

**Tier 3 — do during weeks 1–8 (blocks the go/no-go)**
7. **M-A1 + M-A6 + M-A7** — the lower bound: workload model, adversary, counting argument.
8. **M-D2 + M-D3** — settle the dataset risk. This is the single largest *existential* risk to the
   direction, and it is independent of the mathematics.
9. **M-D4** — specify the taint-labelling function.

**Tier 4 — hygiene**
10. **M-B5, M-B6, M-B7, M-B8, M-C12, M-E2, M-F4, M-F5.**

---

## I. What this audit deliberately did NOT do

To respect the task constraints:

- **Did not implement APEX** or any part of it.
- **Did not write a manuscript**, an abstract, or a contribution statement.
- **Did not create or fabricate any dataset, benchmark, metric, or experimental result.**
- **Did not modify any existing repository file.** All corrections are recorded as *action items*
  with exact text, in this document and in the audit's own deliverables.
- **Did not run any benchmark** against a real dataset.
- **Did not assert any quartile that was not verified against a named source.**
- **Did not assert a novelty verdict** until the expanded corpus is analysed in Phase 10.

---

*End of Phase 1. Next: `../01_SEARCH_PROTOCOL/SLR_PROTOCOL.md`.*
