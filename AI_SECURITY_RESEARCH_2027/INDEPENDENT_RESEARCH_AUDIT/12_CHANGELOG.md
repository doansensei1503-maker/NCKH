# 12 — Changelog

**Date:** 2026-12-03 · **The complete record of this audit's changes.**

---

## 0. The governing rule

The mandate states:

> *"Do not modify the original research documents during the initial audit. Create separate
> corrected documents and a change log."*

**This rule was followed.** No file in `00_EXECUTIVE_SUMMARY/` … `10_RESEARCH_PORTFOLIO/` was
modified by this audit. Every correction lives in `INDEPENDENT_RESEARCH_AUDIT/`.

### 0.1 The one exception, and its disclosure

**Two corrections had already been applied to the original documents before this audit began**
(they were the outcome of the earlier verification round, not of this audit):

| # | Change | Files | When |
|---|---|---|---|
| X-1 | The CAR range "25.6 %–39.2 %" → "**26.5 %–39.0 %**" (the measured values are 36.4 / 39.0 / 26.5) | 14 files | Pre-audit |
| X-2 | "31 works × 32 fields" → "**27 works × 34 fields**"; "172 overlap rows" → "**133 rows**" | 9 files | Pre-audit |
| X-3 | 6 files' encoding repaired (cp1252 → UTF-8; BOM stripped) | 6 files | Pre-audit |
| X-4 | 4 ragged CSVs repaired to consistent column counts | 4 files | Pre-audit |
| X-5 | The extracted paper's lossy mathematics documented in `README.md` §9 | 1 file | Pre-audit |

**These are disclosed here for completeness.** The audit's own changes are all confined to
`INDEPENDENT_RESEARCH_AUDIT/`.

---

## 1. Files created by this audit

All in `D:\NCKH\AI_SECURITY_RESEARCH_2027\INDEPENDENT_RESEARCH_AUDIT\`.

| # | File | Lines | Purpose |
|---|---|---|---|
| 1 | `01_TECHNICAL_AUDIT.md` | ~430 | The file-by-file audit, the security assessment, 14 findings |
| 2 | `02_MATHEMATICAL_VERIFICATION.md` | ~520 | The independent reconstruction; failure points A–D; the repair |
| 3 | `03_COUNTEREXAMPLES.md` | ~520 | 9 counterexamples, each machine-checkable |
| 4 | `04_FORMAL_SOUNDNESS_PROOF.md` | ~520 | Theorem S, the invariants V1–V5, the maintenance proofs |
| 5 | `05_CORRECTED_APEX_ALGORITHM.md` | ~560 | The normative corrected specification |
| 6 | `06_COMPLEXITY_ANALYSIS.md` | ~440 | The honest bounds, the break-even condition, the lower-bound corrections |
| 7 | `07_NOVELTY_AND_LITERATURE_AUDIT.md` | ~450 | The citation-integrity finding; the corrected reference list; the six explicit answers |
| 8 | `08_EXPERIMENTAL_PROTOCOL.md` | ~440 | The verification-first protocol; the corrected success criteria |
| 9 | `09_BASELINE_COMPARISON.md` | ~330 | The baseline register; the paired design; the fairness checklist |
| 10 | `10_REPRODUCIBILITY_GUIDE.md` | ~380 | The clean-room procedure; the blocking gates; the artefact spec |
| 11 | `11_RESEARCH_DECISION.md` | ~470 | CONDITIONAL GO, with the conditions, the plan, and the skills |
| 12 | `12_CHANGELOG.md` | (this file) | The change record |
| 13 | `_CSUR_open_challenge_verbatim.md` | ~120 | The verbatim open-challenge passage, with its locator |
| 14 | `_scratch_trace_analysis.md` | ~110 | The trace analysis that found the defects |
| 15 | `_scratch_stale_closure.md` | ~90 | The direction-of-error analysis |
| — | *(deleted)* `_scratch_*.md` | — | Superseded by `02` and `03`; retained as working notes |

### 1.1 Tooling written for the audit (in `_tools/`)

| # | File | Purpose | Executes workspace code? |
|---|---|---|---|
| T1 | `static_security_scan.py` | The read-only security scan (§2 of `01_TECHNICAL_AUDIT.md`) | **No** |
| T2 | `bib_crosscheck.py` | The bibliography ↔ archive title cross-check | **No** |
| T3 | `validate_workspace.py` | The structural validation | **No** |
| T4 | `audit_paper_extraction.py` | The extraction-loss audit | **No** |

**None of these import or execute the workspace's research code.** All write only inside
`_tools/`. The audit's execution record is in `10_REPRODUCIBILITY_GUIDE.md` §0.4.

---

## 2. Findings and where each is addressed

| Finding | Severity | Original location | Corrected in |
|---|---|---|---|
| **F-01** The stale frontier is consulted after an insertion | **CRITICAL** | `05_ALGORITHM/PSEUDOCODE.md` §5 | `05_CORRECTED_APEX_ALGORITHM.md` §3.4; CE-1 |
| **F-02** Class merging under-approximates a member's frontier | **CRITICAL** | `05_ALGORITHM/PROPOSED_ALGORITHM.md` §4 (I4) | `05_CORRECTED_APEX_ALGORITHM.md` §3.3, §4; `02_…VERIFICATION.md` §4 |
| **F-03** The stale closure is used by the fast path | **HIGH** | `05_ALGORITHM/PSEUDOCODE.md` §1, §2, §5 | `05_CORRECTED_APEX_ALGORITHM.md` §3.2; CE-3 |
| **F-04** The class-seeding rule is unspecified | HIGH | `05_ALGORITHM/PSEUDOCODE.md` §4 | `05_CORRECTED_APEX_ALGORITHM.md` §9 (removed) |
| **F-05** "Never costs more than brute force" is false | HIGH | `05_ALGORITHM/PSEUDOCODE.md` §3; `ALGORITHM_COMPARISON.md`; `SUCCESS_CRITERIA.md` P8 | `06_COMPLEXITY_ANALYSIS.md` §4.2; `08_…PROTOCOL.md` §4.1 |
| **F-06** The amortised worklist does not maintain saturation | MEDIUM | `04_MATHEMATICAL_MODEL/COMPLEXITY_ANALYSIS.md` §2.9 | `05_CORRECTED_APEX_ALGORITHM.md` §3.3; `06_…ANALYSIS.md` §3.3 |
| **F-07** `InsertEdge` performs a reachability query | MEDIUM | `05_ALGORITHM/PSEUDOCODE.md` §1 | `05_CORRECTED_APEX_ALGORITHM.md` §3.1 |
| **F-08** `QueryBatch` uses an undefined variable | MEDIUM | `05_ALGORITHM/PSEUDOCODE.md` §6 | `05_CORRECTED_APEX_ALGORITHM.md` §3.5; CE-5 |
| **F-09** 20 placeholder authors, 12 wrong titles, 1 mis-citation | **HIGH** | `01_LITERATURE_REVIEW/REFERENCES.bib` | `07_…AUDIT.md` §6 |
| **F-10** The risk register omits correctness risk | MEDIUM | `02_NOVELTY_ANALYSIS/NOVELTY_REPORT.md` | `07_…AUDIT.md` §0 |
| **F-11** Notational inconsistencies | LOW | throughout | `05_CORRECTED_APEX_ALGORITHM.md` §4 |
| **F-12** The screening yielded 27 works vs. the 80–150 target | LOW | `01_LITERATURE_REVIEW/` | **No change** — correctly disclosed; §4 of `09_…AUDIT.md` adds the related-work caution |
| **F-13** The artefact protocol is specified but not instantiated | LOW | `06_EXPERIMENTS/REPRODUCIBILITY.md` | **No change** — correctly scheduled |
| **F-14** One archived extraction is lossy | LOW | `_tools/papers/` | **No change** — already documented |
| **CE-6** `AdvancePolicy` deletes the wrong policies' frontiers | LOW | `05_ALGORITHM/PSEUDOCODE.md` §7 | `05_CORRECTED_APEX_ALGORITHM.md` §3.6 |
| **CE-9** No insertion-time cycle detection | MEDIUM | `05_ALGORITHM/PSEUDOCODE.md` §1 | `05_CORRECTED_APEX_ALGORITHM.md` §3.1 |

---

## 3. Claim-by-claim status after the audit

The mandate requires that the status of every important claim be explicit.

### 3.1 Claims that remain PROVED

| Claim | Source | Status |
|---|---|---|
| Theorem A.1 — the closure certificate is sound for \(s\ne t\) | `DEFINITIONS.md` §4 | **PROVED** (machine-verified: 23 112 triples, 0 unsound) |
| Theorem A.2 — the degeneracy | `DEFINITIONS.md` §4 | **PROVED** |
| Theorem A.3 — \(\mathcal{I}_{\mathrm{LC}}\) is sound | `DEFINITIONS.md` §4 | **PROVED** |
| Proposition 3.3 — the minimal-family exactness | `DEFINITIONS.md` §3 | **PROVED** |
| Corollary 3.4 — the exponential family size | `DEFINITIONS.md` §3 | **PROVED** |
| Theorem A.5 — the complete target-aware index is exact | `DEFINITIONS.md` §5 | **PROVED** (+ measured: CAR 100 %) |
| The saturation proposition | `COMPLEXITY_ANALYSIS.md` §2.7 | **PROVED** |
| Proposition 6.3 — certified absence ⇒ sound skip | `DEFINITIONS.md` §6 | **PROVED**, given A-TCB and A-SEM |
| Lemma A.4 — the node-local certificate is weak | `DEFINITIONS.md` §4 | **PROVED** (+ measured: CAR 26.5–39.0 %) |
| The CSUR §5.1 open-challenge passage | `_CSUR_open_challenge_verbatim.md` | **Verified verbatim** |

### 3.2 Claims that move from PROVED to DISPROVED

| Claim | Where it was claimed | New status |
|---|---|---|
| "The index is sound under insertions" (invariants I1, C7) | `PROPOSED_ALGORITHM.md` §4, §6 | **DISPROVED as specified** — CE-1, CE-3 |
| "Class merging never causes a wrong certification" (I4, C5) | `PROPOSED_ALGORITHM.md` §4, §6 | **DISPROVED** — CE-2 |
| "APEX never costs more than brute force on any single query" | `PSEUDOCODE.md` §3; `ALGORITHM_COMPARISON.md` | **DISPROVED** — CE-7 |
| "Certified query = \(O(1)\)" (unconditionally) | `PSEUDOCODE.md` §10; `COMPLEXITY_ANALYSIS.md` §4.2 | **DISPROVED as unconditional** — true only when the frontier is current |
| "Amortised update = \(O(m+nk|\Pi|)\)" | `COMPLEXITY_ANALYSIS.md` §2.9 | **DISPROVED as stated** — the closure was never maintained; the honest bound is \(O(mk+nk+\text{rebuild})\) |
| The space lower bound (R1) | `COMPLEXITY_ANALYSIS.md` §3.1 | **DEMOTED** — the counting argument is flawed; restated as a remark in `06_…ANALYSIS.md` §8.1 |
| The trade-off characterisation (R2) | `THEOREM_CANDIDATES.md` | **STILL OPEN** — a restricted \(k=2\) version is recommended |

### 3.3 Claims that remain OPEN

| Claim | Recommended treatment |
|---|---|
| The trade-off characterisation (R2) | The restricted \(k=2\) version (`06_…ANALYSIS.md` §8.2) |
| A genuine space lower bound for *any* sound index | Demoted to a remark; would need a decision-tree argument |
| The deletion case (beyond append-only) | Deferred to a follow-up paper |

### 3.4 Claims that become EXPERIMENTALLY VERIFIED once the campaign runs

| Claim | Verified by |
|---|---|
| The corrected index has 0 false negatives | The fuzz campaign (N-3) |
| The original specification has > 0 false negatives | The `fuzz-v1` run (N-4) |
| The group-size distribution | The measurement (N-6) |
| The break-even point | The break-even experiment (X8) |
| The amortised update bound holds in practice | The log-log slope (P7′) |

---

## 4. The summary of proposed algorithmic changes

| # | Change | Rationale | Priority |
|---|---|---|---|
| 1 | **Version-gate every cached frontier**; a stale frontier is never consulted | Principle O | **CRITICAL** |
| 2 | **`GrowFrontier` resumes** from the stored frontier and sets the version | Restores the amortised bound | **CRITICAL** |
| 3 | **Remove class merging**; use per-source frontiers with an LRU cap | F-02; the cap also *improves* CAR | **CRITICAL** |
| 4 | **Maintain the closure incrementally** as a superset | F-03 | **HIGH** |
| 5 | **Insert a cycle check** at insertion | CE-9; keeps T3 true | MEDIUM |
| 6 | **Use reverse adjacency** for the staleness marking | F-07; removes a reachability query from the update path | MEDIUM |
| 7 | **Fix `t = t_s` → `t = s`** in `QueryBatch` | CE-5 | MEDIUM |
| 8 | **Delete the changed policies' frontiers** on a policy revision | CE-6 | LOW |
| 9 | **Do not rebuild the closure** on a policy revision | C-3; the closure is policy-independent | LOW |
| 10 | **Add the explicit currency gate to `QueryBatch`** | CE-1 | **CRITICAL** |

**Net effect on the space/time trade:** the space becomes \(O(m+c_{\max}pn)\) bits (bounded,
small: ≈13 MB at the target scale) instead of an unsound sharing scheme; the amortised update
becomes \(O(mk+nk+\text{rebuild})\) instead of the unachievable \(O(m+nk|\Pi|)\); and the
per-query cost becomes "\(O(1)\) when current, amortised otherwise" instead of an
unconditional "\(O(1)\)".

**Net effect on the certified-absence rate:** the corrected frontiers are **tighter** than the
shared ones, so CAR should **increase**, not decrease. The only cost is the space.

---

## 5. What the audit did NOT do

Stated explicitly, because an audit that lists only its findings overstates its coverage.

| # | Not done | Why | Where it is scheduled |
|---|---|---|---|
| 1 | **No code was executed** from the workspace's research scripts during the audit | The security constraint forbids execution on the compromised host | `10_REPRODUCIBILITY_GUIDE.md` §2–3 |
| 2 | **No external literature search** was performed | The mandate's Phase IV asks for a trustworthy-source search, but the host is not authorised to make network calls; the archive already holds the sources | `07_…AUDIT.md` §9, A-1…A-9 |
| 3 | **The two genuinely unarchived references (`ttp2025`, `budgetsubmod2025`) were not retrieved** | Same reason | A-1(ii), Phase 1 week 1 |
| 4 | **The landmark index was not obtained** in full text | Same reason | M11, Phase 1 week 1–2 |
| 5 | **No performance measurement** was taken | The correctness gate must pass first | Phase 2–3 of the plan |
| 6 | **The corrected algorithm was not implemented** | Out of scope for an audit; the specification is the deliverable | Phase 2 |
| 7 | **The mathematical model was not re-derived from first principles** in the sense of an independent formalisation in a proof assistant | Beyond the mandate's scope; the proofs were checked by hand | — |
| 8 | **The 27 selected papers were not re-screened** | The screening protocol was assessed as sound | A-8, A-9 |
| 9 | **The journal quartiles were not verified** | Scopus/WoS were inaccessible (the workspace's own disclaimer) | `07_PUBLICATION/JOURNAL_SELECTION.md` — still open |
| 10 | **No correction was applied to the original documents** | The mandate forbids it during the audit | Phase 1, after the user decides |

---

## 6. The recommended sequence for applying the corrections

**Once the researcher has read this audit and accepted the findings**, the corrections should be
applied to the original documents in this order:

| Order | Target | Change | Source of truth |
|---|---|---|---|
| 1 | `01_LITERATURE_REVIEW/REFERENCES.bib` | Replace all 20 placeholder authors; correct all 12 titles (including the three *fabricated* titles for papers archived in full text: `actgov2026`, `vepa2026`, `progent2025`); fix the L1 mis-citation; verify or delete the two genuinely unarchived entries (`ttp2025`, `budgetsubmod2025`) | `07_…AUDIT.md` §0.4, §6.3, §6.4 |
| 2 | `01_LITERATURE_REVIEW/VERIFIED_PAPERS.md` | Correct the NeuroTaint/PACE/Fides/etc. titles to the real ones; use the system names only in prose | `07_…AUDIT.md` §6.2 |
| 3 | `05_ALGORITHM/PSEUDOCODE.md` | Add a **header banner**: "SUPERSEDED by `INDEPENDENT_RESEARCH_AUDIT/05_CORRECTED_APEX_ALGORITHM.md`; the version here is unsound under insertions (CE-1, CE-2, CE-3)." | This audit |
| 4 | `05_ALGORITHM/PROPOSED_ALGORITHM.md` | Correct invariant **I4**; correct the space table; replace the "never costs more" claim | `05_CORRECTED_APEX_ALGORITHM.md`, `06_…ANALYSIS.md` |
| 5 | `04_MATHEMATICAL_MODEL/COMPLEXITY_ANALYSIS.md` | Correct §2.9 (the worklist); add the currency condition; correct the amortised bound; demote R1 to a remark; remove the drafting artifact in §2.6 | `06_…ANALYSIS.md` |
| 6 | `04_MATHEMATICAL_MODEL/THEOREM_CANDIDATES.md` | Fix L1; add the corrected Theorem S; mark the superseded claims | `04_FORMAL_SOUNDNESS_PROOF.md` |
| 7 | `06_EXPERIMENTS/SUCCESS_CRITERIA.md` | P8 → P8′; P7 → P7′; add P9–P12 | `08_…PROTOCOL.md` §4.1 |
| 8 | `06_EXPERIMENTS/BASELINE_PLAN.md` | Add `RCACHE`, `RCACHE-INC`, `MEMO`, `APEX-v1` | `09_…COMPARISON.md` §2 |
| 9 | `09_PEER_REVIEW/FINAL_EDITOR_DECISION.md` | Add the audit's conditions N-1…N-9 | `11_RESEARCH_DECISION.md` §1.3 |
| 10 | `README.md` | Add a pointer to `INDEPENDENT_RESEARCH_AUDIT/` and to the superseding notices | This audit |

> **Recommendation: apply steps 1 and 3 immediately.** Step 1 is the cheapest high-risk item;
> step 3 is a one-paragraph banner that prevents anyone from implementing the unsound
> specification.

---

## 7. The record of the audit's own method

For transparency, and so that a future reader can judge whether the audit's conclusions deserve
trust:

| Phase | What was done | Evidence |
|---|---|---|
| **0. Security** | A read-only static scan of all 19 `.py` files for 12 capability classes; every write site enumerated | `01_TECHNICAL_AUDIT.md` §2 |
| **1. Inventory** | All 145 files inventoried by type and size | §1 of the audit |
| **2. Reading** | Every `.md` and `.csv` in the workspace read; every `.py` read | §1 of the audit |
| **3. Tracing** | Each pseudocode routine traced against its stated invariants | `_scratch_trace_analysis.md` |
| **4. Direction analysis** | For each cached summary, the direction of its error under insertion determined | `_scratch_stale_closure.md` |
| **5. Counterexample construction** | Each defect reduced to a minimal instance with a truth-vs-index table | `03_COUNTEREXAMPLES.md` |
| **6. Repair** | The corrected specification designed to satisfy the invariants | `05_CORRECTED_APEX_ALGORITHM.md` |
| **7. Proof** | Theorem S and the maintenance lemmas written | `04_FORMAL_SOUNDNESS_PROOF.md` |
| **8. Complexity** | Every bound re-derived under explicit assumptions; the false claims corrected | `06_COMPLEXITY_ANALYSIS.md` |
| **9. Bibliography** | Every bib entry cross-checked against the archived full text's own title | `07_…AUDIT.md` §0 |
| **10. Verification** | The open-challenge passage quoted verbatim from the archive | `_CSUR_open_challenge_verbatim.md` |
| **11. Protocol** | The experimental design rebuilt around the verification-first principle | `08_…PROTOCOL.md` |
| **12. Decision** | The conditions, the plan, the skills | `11_RESEARCH_DECISION.md` |

### 7.1 The limits of this audit

| # | Limit |
|---|---|
| 1 | **The counterexamples were traced by hand, not executed.** They are written in executable form, but the confirmation that the *implementation* fails is a Phase-1 task (gate G5). |
| 2 | **No external search was performed**, so the audit cannot rule out prior art that is neither in the archive nor found by the workspace's protocol. The gap statement is anchored to the CSUR survey, which is the strongest single piece of evidence available, but a round-3 re-check remains necessary. |
| 3 | **The audit did not re-derive the CSUR survey's taxonomy independently** — it used the survey's own categories, which is correct for positioning but not an independent classification. |
| 4 | **The audit could not verify the quartile claims** (Scopus/WoS inaccessible) — the workspace's own disclaimer stands. |
| 5 | **The audit's complexity bounds are derived, not measured.** The measurement campaign will refine them. |

---

## 7.2 Audit revision 2 — a factual correction to the audit itself

**Trigger.** During the Git-initialisation and secret-scanning pass (2026-12-03, the
`github-auto-sync` task), the archive directory `_tools/papers/` was listed directly rather
than by name-matching against bib keys. This surfaced a contradiction with the audit's own
finding.

**The contradiction.** Audit revision 1 asserted (§0.4 of `07_…AUDIT.md`) that **six** bib
entries had no archived source: `actgov2026`, `vepa2026`, `progent2025`, `ttp2025`,
`budgetsubmod2025`, `johnson2025useful`. A directory listing shows that **four of the six
*do* have archived full text**:

| Bib key | Archive file | Status in revision 1 | Actual status |
|---|---|---|---|
| `actgov2026` | `ActGov_2609.24446.md` | claimed absent | **present** |
| `vepa2026` | `VEPA_2610.12813.md` | claimed absent | **present** |
| `progent2025` | `Progent_2504.11703.md` | claimed absent | **present** |
| `johnson2025useful` | `Johnson_NNVerification_Allerton2025.md` | claimed absent | **present** |
| `ttp2025` | — | claimed absent | absent (correct) |
| `budgetsubmod2025` | — | claimed absent | absent (correct) |

**Root cause.** Revision 1 inferred "not archived" from a **bib-title mismatch** rather than
from a **file-existence check**, and it did not account for the archive's filename convention
(`<SystemName>_<arxivID>.md`), which does not reproduce the bib key.

**Correction applied.** Revision 1's *count* was wrong; its *pattern* was right and is now
sharpened:

* The finding is **not** "six papers are missing" but **"two papers are missing"**
  (`ttp2025`, `budgetsubmod2025`) — a smaller bibliographic gap.
* The finding **gains** a new and more serious dimension: for `actgov2026`, `vepa2026` and
  `progent2025` the papers **were** retrieved in full, yet `REFERENCES.bib` records **titles
  that do not exist** ("ActGov: Governance of Agent Behaviour under Evolving Policies",
  "VEPA: Verifiable Policy-Enforced Agent Execution", "Progent: Policy-Grounded Agent Runtime")
  against the **real** titles in the archive. A paper held in full text and cited under an
  invented title is **verifiable fabrication**, which is a stronger integrity problem than a
  citation gap.
* **A-1 is split**: **A-1(i)** — correct the three fabricated titles and the four
  placeholder-author lists from the archive; this needs **no network access** and is
  dischargeable today. **A-1(ii)** — verify or delete the two genuinely unarchived entries.
* `johnson2025useful`'s bib title is *nearly* correct ("Is Neural Network Verification
  Useful?" vs. the archived "Is Neural Network Verification Useful **and What Is Next?**") and
  its authors are already partially real ("Johnson, Gain and others"); it moves from the
  "unarchived" list to the "title to correct" list.

**Files changed in this revision** (all inside `INDEPENDENT_RESEARCH_AUDIT/`, so the mandate's
no-touch rule on the original documents still holds):

| File | Change |
|---|---|
| `07_NOVELTY_AND_LITERATURE_AUDIT.md` | §0.2 table — three rows now cite the real archived titles; §0.4 rewritten with the corrected count, the root-cause analysis and the two-part A-1; §1.2 qualification updated; §6 preamble updated; **§6.4 added** with the three corrected BibTeX entries (titles and author lists taken verbatim from the archive); §6.3 narrowed to the two genuinely unarchived entries; §9 A-1 row updated |
| `10_REPRODUCIBILITY_GUIDE.md` | §8.3 checklist split into A-1(i) and A-1(ii) |
| `11_RESEARCH_DECISION.md` | §1.3 A-1 row, Phase-1 week-1 task, and the blocking-conditions table updated |
| `12_CHANGELOG.md` | This section; §5 row 3; §6 step 1 |

**Effect on the verdict: none.** The decision remains **CONDITIONAL GO**. The correction
*reduces* the number of papers that must be retrieved (two instead of six — the cheapest
possible kind of fix, since it needs no network access) and *raises* the standard on the three
fabricated titles, but the blocking condition A-1 was already blocking, and the conditions
N-1…N-9, M-1…M-11 and A-2…A-9 are untouched.

---

## 8. Final statement

> **This audit changed no original document. It added 15 files, four read-only tools, and a
> complete, evidence-backed finding set.**
>
> **The headline: the workspace's mathematics is sound, its gap is real and verifiable in the
> field's own survey, its novelty is defensible, and its citation metadata is not citable. Its
> algorithm specification contains three defects — one of them the exact error the paper's own
> subject matter is about — and no executable check that would have caught them.**
>
> **The decision is CONDITIONAL GO, and the first month is worth more than the previous six.**

---

*End of the audit.*
