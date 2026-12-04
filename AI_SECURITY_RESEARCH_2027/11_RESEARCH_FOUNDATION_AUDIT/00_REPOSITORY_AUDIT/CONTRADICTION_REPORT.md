# CONTRADICTION REPORT — Phase 1

**Audit date:** 2026-12-04
**Method:** Cross-read of every substantive claim in the repository, checked against the file
that is supposed to support it. Contradictions are recorded verbatim where the wording matters.

**Severity legend**
- **LOAD-BEARING** — the contradiction bears directly on the soundness of the central claim.
  Must be resolved before any manuscript is drafted.
- **MATERIAL** — a reviewer would notice and it weakens a claim.
- **COSMETIC** — notation/wording; cheap to fix.

---

## C-01 — LOAD-BEARING — The shipped pseudocode is unsound, but it is the file a reader will open

**Conflict.** Two documents specify "APEX". They disagree on whether the algorithm is sound.

| Document | Claim |
|---|---|
| `05_ALGORITHM/PSEUDOCODE.md` | Presents the algorithm with invariants I1–I3 ("Every FALSE answer is a true absence"), and `05_ALGORITHM/PROPOSED_ALGORITHM.md` §4 invariant **I4** asserts: *"we might **fail to certify** … but we can never **wrongly certify** — because a larger frontier only ever excludes fewer targets from the 'certified absent' set. **Soundness is preserved.**"* |
| `INDEPENDENT_RESEARCH_AUDIT/01_TECHNICAL_AUDIT.md` F-01/F-02/F-03 | The same algorithm produces **false-negative absence certificates**, with minimal counterexamples for each. Verdict: *"`PSEUDOCODE.md` is, as of this audit, an **unsound specification**. It must not be implemented as written."* |
| `INDEPENDENT_RESEARCH_AUDIT/05_CORRECTED_APEX_ALGORITHM.md` | The corrected specification (version/epoch gating + class merging removed). |

**Why this is load-bearing.** The *entire* contribution is that a FALSE answer is provably true.
An implementation of `PSEUDOCODE.md` breaks exactly that. The contradiction is not "two
descriptions of the same correct thing" — it is "the shipped specification and its own audit
disagree about whether the central guarantee holds".

**Resolution.** The workspace has already resolved this — correctly — by keeping the originals
untouched and adding `05_CORRECTED_APEX_ALGORITHM.md`. **But the resolution is invisible to a
reader who navigates by directory name.** `05_ALGORITHM/` is the obvious place to look, and
`INDEPENDENT_RESEARCH_AUDIT/` is where the corrections hide.

**Required action (this audit):**
1. Add a **prominent warning banner** at the top of `05_ALGORITHM/PSEUDOCODE.md` and
   `05_ALGORITHM/PROPOSED_ALGORITHM.md` pointing to the corrected version, and stating that I4 as
   written is invalid.
2. This audit has **not** modified those files (the master prompt requires preserving existing
   files) — the banners are recorded in `MISSING_INFORMATION.md` M-01 as an action item for the
   author, with the exact text.

---

## C-02 — LOAD-BEARING — The novelty differentiation depends on a property the implementation does not have

**Conflict.**

| Document | Claim |
|---|---|
| `02_NOVELTY_ANALYSIS/OVERLAP_MATRIX.csv`, P-LANDMARK row, axis `2-MathematicalModel` | *"Their summary is an under-approximation (unsound for negatives); **ours is a closed over-approximation (sound)**."* |
| `INDEPENDENT_RESEARCH_AUDIT/01_TECHNICAL_AUDIT.md` §5 | *"**Every caching mechanism in the original design under-approximates.**"* A stale frontier and a stale closure are both **under-approximations** — the exact opposite of the property the novelty claim rests on. |

**Why this is load-bearing.** The landmark index is the closest competitor, and the workspace's
*only* claimed differentiator is that the landmark index is unsound for negatives while
SARC/APEX is sound. If APEX's own cached summaries under-approximate, then **APEX is unsound for
negatives too**, and the differentiation evaporates — not in theory, but in the shipped
specification.

**This contradiction was not flagged by the prior audit**, which found F-01/F-02/F-03 as
*algorithmic* defects. It did not notice that the *novelty argument* is built on the property
those defects violate.

**Resolution.** Two layers:
1. **Immediate:** the corrected algorithm (`05_CORRECTED_APEX_ALGORITHM.md`) restores the
   over-approximation property, so the novelty claim becomes true *of the corrected design*.
   The claim must be restated as being about the corrected design, with the original
   implementation's defect explicitly acknowledged in the limitations section.
2. **The corrected claim must still be checked against the expanded corpus** — see C-05.

**Required action:** restate the P-LANDMARK differentiation to cite the corrected algorithm, and
add an explicit limitation acknowledging the original specification's defect.

---

## C-03 — LOAD-BEARING — "APEX never costs more than brute force" is stated as a proved theorem in three places, after being disproved in a fourth

**Conflict.**

| Location | Statement |
|---|---|
| `05_ALGORITHM/PSEUDOCODE.md` §3 ("Note on the cap") | *"The cap therefore bounds the worst-case cost of the method at \(O(\kappa)\) per query — i.e. **APEX never costs more than brute force on any single query**."* |
| `05_ALGORITHM/ALGORITHM_COMPARISON.md` line 243 | *"**Theorem** (proved, via the frontier cap)"* — a proved-theorem label on the same claim. |
| `06_EXPERIMENTS/SUCCESS_CRITERIA.md` **P8** | Listed as a **pre-registered success criterion**. |
| `09_PEER_REVIEW/FINAL_EDITOR_DECISION.md` §3.3 | **Disproves it**: the frontier build costs \(O(\kappa)\) *per (source-class, policy) group*, and the cap bounds the frontier *size*, not the *build cost*. The honest statement is the break-even condition \(g>1\). |
| `INDEPENDENT_RESEARCH_AUDIT/01_TECHNICAL_AUDIT.md` F-05 | Same finding: *"an unprovable claim listed as a pre-registered criterion is a **guaranteed experimental failure**."* |

**Why this is load-bearing.** A false claim labelled *"Theorem (proved)"* is a scientific-
integrity issue, not just a documentation issue. And P8 as a pre-registered criterion is
**guaranteed to fail** at week 36, which would misrepresent the research as a failure of method
rather than of pre-registration.

**Resolution.** `INDEPENDENT_RESEARCH_AUDIT/06_COMPLEXITY_ANALYSIS.md` already contains the
corrected break-even statement (correction C-5 in the audit's table). The contradiction persists
because the *original* files were deliberately left unmodified as an audit record.

**Required action:** amend P8 in `06_EXPERIMENTS/SUCCESS_CRITERIA.md` to the break-even
condition, and remove the *"Theorem (proved)"* label from `ALGORITHM_COMPARISON.md` line 243,
each with a dated annotation preserving the original wording. Recorded in
`MISSING_INFORMATION.md` M-02.

---

## C-04 — LOAD-BEARING — The workspace's own search log says OpenAlex is blocked; it is not

**Conflict.**

| Document | Statement |
|---|---|
| `01_LITERATURE_REVIEW/SEARCH_LOG.md` §0 | *"| OpenAlex | `api.openalex.org/works?search=` | **BLOCKED** | HTTP 403 via WebFetch ("site refused the request") |"* and *"| Semantic Scholar | … | **BLOCKED** | HTTP 429 across 6 attempts with exponential backoff … IP-level throttling, not transient |"* |
| This audit, `../01_SEARCH_PROTOCOL/DATABASE_COVERAGE.csv` (2026-12-04) | OpenAlex **HTTP 200** on 4 distinct endpoint forms, returning full source + work records. Semantic Scholar **still** HTTP 429 after 3 further attempts with 10 s / 25 s backoff. |

**Why this is load-bearing.** The workspace's §8.1 limitation reads:
> *"The literature review is single-screener and partially blocked. Scopus and Web of Science were
> not accessible; Semantic Scholar, DBLP and OpenAlex were blocked (429/403). Coverage of WoS-only
> ESCI journals, non-English venues, and non-indexed theses is incomplete."*

That limitation is **now materially understated**. OpenAlex is a corpus comparable to
Semantic Scholar and it was working. Every keyword search in the workspace therefore ran over
**2 of the 12 usable index databases** instead of 3+, and the workspace never ran the ~120
additional keywords that this audit's Phase-5 expansion used.

**Resolution.** Not a workspace error — an environmental change. But it invalidates the
*coverage claim*, and it is the direct cause of Finding A (missing prior art).

**Required action:** the expanded search (`../03_LITERATURE_DATABASE/`) supersedes the workspace
search as the coverage basis. `SEARCH_LOG.md` should be annotated with the 2026-12-04 re-probe
result rather than left asserting a stale state.

---

## C-05 — MATERIAL — "No reviewed work does this" is true of the reviewed set and unverified for the corpus

**Conflict.**

| Document | Statement |
|---|---|
| `README.md` / `00_EXECUTIVE_SUMMARY/FINAL_RESEARCH_DECISION.md` §5 | *"No reviewed work does this."* (about the combination of partial + no-false-negative + dynamic append-only + AI-agent provenance + security-certified-absence) |
| `FINAL_RESEARCH_DECISION.md` §8.2 | *"A paper published in the last month could overlap. The Week-8 gate exists precisely for this."* — honest |
| This audit's expanded search | Recovered **340 relevant papers** from 13 318 raw records, including **DAGGER (2013)**, **IFCA (ICDE 2023)**, **billion-scale label-constrained reachability (PVLDB 2020)**, and **Dyck-CFL reachability indexing (PACMPL 2022)** — none of which appear in the workspace's 47-entry bibliography or 19-work reviewed set. |

**Assessment.** The claim is **not false** — the workspace's own hedge (§8.2) anticipates exactly
this. The issue is that the claim is stated in the README in an unqualified form, and the
workspace's *actual* reviewed set (19 works) is far too small to support a "no work does this"
claim in a field with a 2025 survey surveying 33 indexing techniques.

**Required action:** the novelty claim must be re-derived against the expanded corpus
(`../05_NOVELTY_AUDIT/`). Until then, the claim should carry an explicit scope qualifier.

---

## C-06 — MATERIAL — The bibliography is 47 entries; the literature matrix is 28 rows; the search log claims 2 720 structured records

**Conflict.**

| Document | Claim |
|---|---|
| `00_EXECUTIVE_SUMMARY/FINAL_RESEARCH_DECISION.md` §2 | *"checked against the literature actually retrieved (**2 720 structured records + 46 full-text documents**)"* |
| `01_LITERATURE_REVIEW/REFERENCES.bib` | 47 entries |
| `01_LITERATURE_REVIEW/LITERATURE_MATRIX.csv` | 28 data rows × 34 columns |
| `02_NOVELTY_ANALYSIS/OVERLAP_MATRIX.csv` | 133 rows covering **19 distinct works** |
| This audit | 13 318 raw records → 8 807 after dedup → 340 included, from **9** working databases |

**Assessment.** Not a factual contradiction — 2 720 *raw retrieved* records reduced to 19
*analysed* works is a legitimate funnel. But the ratio (19/2 720 ≈ 0.7 %) reveals the
screening was not driven by a keyword protocol with recall goals; it was a **targeted** search
around a pre-chosen hypothesis. That is a defensible method for *discovering* prior art on a
specific idea, but it is **not** a systematic review, and the workspace's
`01_LITERATURE_REVIEW/SEARCH_PROTOCOL.md` should not be described as one.

**Required action:** the expanded search provides the missing recall guarantee. See
`../01_SEARCH_PROTOCOL/SLR_PROTOCOL.md`.

---

## C-07 — MATERIAL — TTP numbers are used in the executive decision but flagged as unverified in the theorem file

**Conflict.**

| Document | Statement |
|---|---|
| `00_EXECUTIVE_SUMMARY/FINAL_RESEARCH_DECISION.md` §2 | *"**TTP** (Zenodo 10.5281/zenodo.20793383): cross-session soundness collapses from **100 % to 3 %** recall as dependencies traverse untracked channels."* — stated as fact, and used as a load-bearing premise for the "no current agent guard can certify soundly" argument. |
| `04_MATHEMATICAL_MODEL/THEOREM_CANDIDATES.md` L10 | *"**chưa đọc toàn văn**, chỉ metadata"* and *"Các số liệu trích dẫn (100 % → 3 %) **chưa được kiểm chứng** vì toàn văn chưa được đọc — cần đọc trước khi dùng trong bản thảo."* |

**Assessment.** The theorem file is honest and even supplies the **correct title** (*"Transitive
Taint Propagation for Shared Agent State: An Empirical Evaluation"*, Andre Byrd) — a title
correction the executive summary did **not** receive, so the executive summary still names the
work by a title that is not its title.

**Required action:** (a) read the TTP full text before any draft uses the numbers; (b) correct the
title in `FINAL_RESEARCH_DECISION.md`; (c) if TTP cannot be read, the §2 argument must not rely
on it — the workspace's other two legs (Fides precision 0.505, NeuroTaint heuristic nature) are
sufficient without it.

---

## C-08 — MATERIAL — `PROPOSED_ALGORITHM.md` §2.1 contradicts the same document's §3 and the pseudocode §8 on the witness store

**Conflict.**

| Location | Statement |
|---|---|
| `05_ALGORITHM/PROPOSED_ALGORITHM.md` §2.1 | *"It never answers TRUE (it has no witness store in the minimal configuration)"* |
| `05_ALGORITHM/PROPOSED_ALGORITHM.md` §3 | A table row defining `witness[s,t]` |
| `05_ALGORITHM/PSEUDOCODE.md` §8 | A witness store is maintained |

**Assessment.** Internal inconsistency in one document, flagged as F-11d by the prior audit. It
matters because the paper's input/output specification depends on whether the index can answer
TRUE or only FALSE/UNKNOWN — and the `OVERLAP_MATRIX.csv` axis `3-InputOutput` scores SARC/APEX
as *"(s,t,Psi) -> TRUE/FALSE/UNKNOWN"* against DLCR's *"(s,t,Psi) -> boolean"*.

**Required action:** fix §2.1 to match §3/§8, or state the minimal configuration's restriction
explicitly in the input/output specification. Recorded in `MISSING_INFORMATION.md` M-04.

---

## C-09 — MATERIAL — Two different frontier conventions: `C_Ψ(s)` contains `F_Ψ(s)` vs. `s ∉ F` by convention

**Conflict.**

| Location | Convention |
|---|---|
| `05_ALGORITHM/PROPOSED_ALGORITHM.md` §4, invariant I2 | *"\(C_\Psi(s)\) contains \(F_\Psi(s)\)"* — the **class** is the container of the frontier. |
| `05_ALGORITHM/PSEUDOCODE.md` §3 | Keeps \(s\notin F\) **by convention** and uses \(F\) directly — the **frontier** is the container. |
| `04_MATHEMATICAL_MODEL/COMPLEXITY_ANALYSIS.md` §2.7 (saturation proposition) | Requires \(F_\Psi(s) \subseteq C\) **for the querying source \(s\)** — the class is the container. |

**Assessment.** Flagged as F-11e. The saturation proposition — one of the repository's genuinely
elegant results — depends on the class-container convention, while the pseudocode uses the
frontier-container convention. Under the pseudocode's convention, the saturation proposition as
stated does not apply.

**Required action:** reconcile to one convention. The prior audit notes the corrected algorithm
"adopts one convention throughout" — that resolution must be propagated to the original
documents via dated annotations.

---

## C-10 — MATERIAL — "Sound" is used for two different notions throughout the repository

**Conflict.**

| Usage A (soundness) | Usage B (exactness) |
|---|---|
| "sound negative" = no false negatives; a FALSE answer is provably true | "sound index" = returns the exact answer, no false positives either |

`INDEPENDENT_RESEARCH_AUDIT/01_TECHNICAL_AUDIT.md` F-11f flags this as *"the kind of thing that
costs a reviewer their confidence"*. The overlap matrix uses "sound" in usage A for the workspace
and usage B for some baselines; `THEOREM_CANDIDATES.md` D1 warns about it explicitly
(*"sound negatives vs. false negatives — the opposite of the usual graph-index trade-off"*).

**Required action:** adopt a fixed vocabulary. Recommendation: **"sound"** = no false negatives
(absence-certificate sense); **"exact"** = no false negatives *and* no false positives;
**"complete"** = stores the full information. Apply workspace-wide.

---

## C-11 — COSMETIC — Visible drafting artifact in a deliverable

`04_MATHEMATICAL_MODEL/COMPLEXITY_ANALYSIS.md` §2.6 contains the prose:
> *"Hmm — this needs care. Let me state the sound construction precisely."*

A working note left in a submission-bound document. Flagged as F-11b. Cheap to fix, but it is
the kind of artefact that undermines a reviewer's confidence in the surrounding mathematics.

---

## C-12 — COSMETIC — `M` is used for two different objects

`04_MATHEMATICAL_MODEL/DEFINITIONS.md` uses \(\mathcal{M}\) both for the **minimal path-label
family** (Proposition 3.3, Corollary 3.4) and elsewhere for the **"M"atching**/family notation.
Flagged as F-11c. Should be renamed to, e.g., \(\mathcal{L}(u,v)\) for the minimal family.

---

## C-13 — COSMETIC — `README.md` §4 contains a stale claim

Flagged in `INDEPENDENT_RESEARCH_AUDIT/01_TECHNICAL_AUDIT.md` row 1: *"Consistent after §6
corrections; **one stale claim (§4)**"*. Not re-derived in this audit — recorded as an item to
verify, not asserted here.

---

## C-14 — COSMETIC — Correction history is recorded in three separate places

`RESEARCH_PROGRESS.md` (46 KB), `INDEPENDENT_RESEARCH_AUDIT/12_CHANGELOG.md` (23 KB), and the
inline `⚠️ ĐÃ SỬA` note blocks. The three are consistent in content but independent. A reader
checking "was this fixed?" must consult all three.

**Recommendation:** designate `RESEARCH_PROGRESS.md` as the single authoritative ledger and have
the other two point to it.

---

## Summary

| Severity | Count | Contradictions |
|---|---:|---|
| LOAD-BEARING | 4 | C-01, C-02, C-03, C-04 |
| MATERIAL | 6 | C-05, C-06, C-07, C-08, C-09, C-10 |
| COSMETIC | 4 | C-11, C-12, C-13, C-14 |

**Resolution status:** C-01, C-02 and C-03 are **already resolved inside the workspace** by
`INDEPENDENT_RESEARCH_AUDIT/` — but the resolutions are not propagated to the primary documents,
so a directory-navigating reader still sees the unsound version. C-04 is **newly discovered** and
is the direct cause of the literature-coverage gap. C-05–C-14 remain open.

**The single most important structural recommendation:** add a **status banner** to each
primary document stating its audit status (SOUND / UNSOUND-AS-SPECIFIED / CORRECTED-IN-AUDIT /
SUPERSEDED) and pointing to the authoritative version. This is cheap, non-destructive, and
removes every LOAD-BEARING contradiction from a reader's path.

---

*Next: `MISSING_INFORMATION.md`.*
