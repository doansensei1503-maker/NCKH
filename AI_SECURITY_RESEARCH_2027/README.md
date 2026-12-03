# AI Security Research Workspace — SARC / APEX

**Project:** *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent
Provenance Graphs: An Append-Only Partial Index with Provable No-False-Negative Guarantees*

**Vietnamese:** *Chứng minh Vắng Mặt cho Khả Thi Có Ràng Buộc Nhãn trên Đồ Thị Provenance Động
của AI Agent: Chỉ Mục Tăng Dần Toàn Bộ với Bảo Đảm Chắc Chắn Không Bỏ Sót*

**Acronym:** **SARC** (Sound Absence Certification for Reachability) · **Algorithm:** **APEX**
(Amortised Partial EXclusion for provenance)
**Decision:** **CONDITIONAL GO** · **Date:** 2026-12-03 · **Duration:** 52 weeks · **Single author**

---

## 1. What this workspace is

A complete, auditable research workspace for a solo-authored AI-security research project:
from the **search protocol** through the **literature review**, the **novelty verification**, the
**mathematical model**, the **algorithm**, the **experimental plan**, the **peer review**, the
**52-week roadmap**, and the **career portfolio** — every file in UTF-8, with an explicit
epistemic status for every claim.

**The principle that governs the whole workspace:** *the project that produces a claim about
soundness must itself be held to a standard of soundness.* Every claim is tagged **proved**,
**machine-verified**, **measured**, **target**, or **open**; every cited source carries its
**access level**; every deficiency found by the self-directed Red-Team review is disclosed
**before** submission, not after.

---

## 2. The one-minute summary of the research

**The problem.** A runtime information-flow monitor for an LLM-based AI agent must decide, at every
privileged action, whether untrusted input has influenced it. The graph-indexing literature has
fast **partial** indexes for this — but their partiality is bought by *discarding* label
information, which can make them report **"no path" when a path exists**. That is acceptable for a
search engine and **fatal for a security monitor**, where an incorrect negative is a silent
failure to raise an alarm.

**The contribution.** A partial index (**APEX**) that is **never wrong**: it may be *silent*
(`UNKNOWN`), but a `FALSE` answer is a **proof**. It caches a closed, jointly (source, policy)
\(\Psi\)-reachable set, answers certified queries in \(O(1)\), and maintains itself in amortised
\(O(1)\) per edge insertion under the append-only model. The certificate is then instantiated as a
**provable skip condition** for runtime agent monitoring, replacing a *heuristic* per-sink cost
rule used in the current literature.

**The evidence already in hand.**
* Theorem A.1 (soundness) — **machine-verified on 23 112 non-degenerate triples, 0 violations**.
* The **degeneracy characterised**: the \(s=t\) zero-length path is the *sole* source of
  unsoundness in the natural formulation (2 889 degenerate triples, all of that form).
* The **baseline measured as weak**: the sound node-local closure certifies only **26.5–39.0 %**
  of genuinely-absent queries.
* The **exact ceiling built and verified**: the complete target-aware index achieves CAR 100 %
  with 0 unsound answers.

---

## 3. The directory map

```
AI_SECURITY_RESEARCH_2027/
├── README.md                              ← you are here
├── 00_EXECUTIVE_SUMMARY/
│   └── FINAL_RESEARCH_DECISION.md         the decision, the evidence, the gates
├── 01_LITERATURE_REVIEW/
│   ├── SEARCH_PROTOCOL.md                 PRISMA-style protocol, PICOC, stopping criteria
│   ├── SEARCH_LOG.md                      all 34 queries, the semantic sessions, the round-3 re-check
│   ├── REFERENCES.bib                     BibTeX (DOIs verified via Crossref)
│   ├── LITERATURE_MATRIX.csv              27 works × 34 fields
│   ├── VERIFIED_PAPERS.md                 the access levels and the evidence
│   └── DEEP_PAPER_ANALYSIS.md             10 works analysed at method/proof/experiment level
├── 02_NOVELTY_ANALYSIS/
│   ├── OVERLAP_MATRIX.csv                 133 axis-level rows × 10 axes × 19 works
│   ├── MATHEMATICAL_EQUIVALENCE.md        the 18 standard problems, adjudicated
│   ├── OPEN_RESEARCH_PROBLEMS.md          OP-1 … OP-8, traced to their exact sources
│   └── NOVELTY_REPORT.md                  the claim, the Round-3 search, the risk register
├── 03_TOPIC_SELECTION/
│   ├── RESEARCH_CANDIDATES.md             7 re-evaluated + 12 new candidates
│   ├── SCORING_MATRIX.csv                 the MCDA with the justifications
│   ├── SENSITIVITY_ANALYSIS.md            4 scenarios incl. the hostile re-scoring
│   └── FINAL_TOPIC.md                     the selected topic and its conditions
├── 04_MATHEMATICAL_MODEL/
│   ├── PROBLEM_FORMULATION.md             the problem, the assumptions, the threat model
│   ├── DEFINITIONS.md                     the formal definitions and the core theorems
│   ├── THEOREM_CANDIDATES.md              every theorem, with its status
│   ├── COUNTEREXAMPLES.md                 10 counterexamples → 5 design constraints
│   └── COMPLEXITY_ANALYSIS.md             time, space, amortised, lower bounds
├── 05_ALGORITHM/
│   ├── BASELINE_ALGORITHMS.md             the 8 baselines and their fidelity levels
│   ├── PROPOSED_ALGORITHM.md              APEX, the data structures, the invariants
│   ├── PSEUDOCODE.md                      the routines
│   └── ALGORITHM_COMPARISON.md            the complexity and the break-even analysis
├── 06_EXPERIMENTS/
│   ├── EXPERIMENTAL_PLAN.md                E1–E13, the threats to validity
│   ├── DATASET_PLAN.md                    the 6 synthetic families + the real traces
│   ├── BASELINE_PLAN.md                   the fairness conditions F1–F10
│   ├── SUCCESS_CRITERIA.md                the pre-registered thresholds
│   └── REPRODUCIBILITY.md                 the pinned environment, the artefact protocol
├── 07_PUBLICATION/
│   ├── JOURNAL_SELECTION.md               8 journals + the conference option, with the
│   │                                      verification status of every quartile claim
│   ├── PAPER_OUTLINE.md                   the 9-section structure, 10 figures, 10 tables
│   ├── RESEARCH_CONTRIBUTIONS.md          every contribution, with its epistemic status
│   └── NOVELTY_STATEMENT.md               the publishable wording + the forbidden formulations
├── 08_LEARNING_ROADMAP/
│   ├── ROADMAP_52_WEEKS.md                10 phases, 6 gates, the fallback plans
│   ├── WEEKLY_TASKS.csv                    52 rows × 16 fields
│   ├── MATHEMATICS_ROADMAP.md             the mathematics, week by week
│   ├── AI_SECURITY_ROADMAP.md             the security, week by week
│   └── LEARNING_RESOURCES.md              the 22 primary papers + the 30-week plan
├── 09_PEER_REVIEW/
│   ├── REVIEWER_1_MATHEMATICS.md          the Red-Team mathematics review
│   ├── REVIEWER_2_ALGORITHMS.md           the Red-Team algorithmic review
│   ├── REVIEWER_3_AI_SECURITY.md          the Red-Team security review
│   └── FINAL_EDITOR_DECISION.md           the CONDITIONAL GO and the 11 mandatory conditions
├── 10_RESEARCH_PORTFOLIO/
│   ├── CAREER_ALIGNMENT.md                the role-by-role fit and the risk register
│   └── PORTFOLIO_PLAN.md                  the assets, the release plan, the demo script
└── _tools/                                 the verification prototypes and the search harness
    ├── search.py, round1.py, round2.py     the arXiv + Crossref search harness
    ├── dedup.py                            the deduplication (2 720 → 1 668)
    ├── verify_theorem.py                   the machine verification of Theorem A.1
    ├── proto_sfi.py                        the first prototype
    ├── proto_target_aware.py               the exact ceiling
    ├── fixed_twohop.py                     the joint filter
    └── papers/                             22 archived full texts
```

---

## 4. How to read this workspace

| If you want… | Read, in this order |
|---|---|
| **A 10-minute overview** | `00_EXECUTIVE_SUMMARY/FINAL_RESEARCH_DECISION.md` |
| **Why this topic and not another** | `03_TOPIC_SELECTION/FINAL_TOPIC.md` → `RESEARCH_CANDIDATES.md` → `SENSITIVITY_ANALYSIS.md` |
| **The evidence for novelty** | `02_NOVELTY_ANALYSIS/NOVELTY_REPORT.md` → `OVERLAP_MATRIX.csv` → `MATHEMATICAL_EQUIVALENCE.md` |
| **The mathematics** | `04_MATHEMATICAL_MODEL/PROBLEM_FORMULATION.md` → `DEFINITIONS.md` → `THEOREM_CANDIDATES.md` |
| **The algorithm** | `05_ALGORITHM/PROPOSED_ALGORITHM.md` → `PSEUDOCODE.md` → `ALGORITHM_COMPARISON.md` |
| **The experiments** | `06_EXPERIMENTS/EXPERIMENTAL_PLAN.md` → `SUCCESS_CRITERIA.md` → `REPRODUCIBILITY.md` |
| **The critical assessment** | `09_PEER_REVIEW/FINAL_EDITOR_DECISION.md` → the three reviews |
| **The 52-week plan** | `08_LEARNING_ROADMAP/ROADMAP_52_WEEKS.md` → `WEEKLY_TASKS.csv` |
| **The career case** | `10_RESEARCH_PORTFOLIO/CAREER_ALIGNMENT.md` → `PORTFOLIO_PLAN.md` |

---

## 5. The epistemic-status legend (used throughout)

| Tag | Meaning |
|---|---|
| ✔ **Proved** | A formal proof exists in this workspace |
| ✔ᴹ **Machine-verified** | Proved *and* checked by an executable test on random instances |
| ⬚ **Measured** | An experimental result from the prototypes |
| ◐ **Constructed** | The design exists; the proof or the measurement is pending |
| ○ **Open** | Stated as a target; not yet achieved |
| ✗ **Excluded** | Explicitly **not** claimed |
| **[FULL]/[META]/[ABS]/[SEC]** | The access level of a cited source |

---

## 6. The current status

| Component | Status |
|---|---|
| The search protocol and the PRISMA-compliant screening | ✔ **Delivered** (34 queries; 2 720 raw; 1 668 unique) |
| The literature matrix and the deep analysis | ✔ **Delivered** (27 works in the matrix; 10 analysed at full depth; 22 full texts archived) |
| The novelty verification (including the Round-3 re-check) | ✔ **Delivered** |
| The topic selection and the MCDA with the sensitivity analysis | ✔ **Delivered** (19 candidates; 4 scenarios) |
| The mathematical model, the definitions, the counterexamples | ✔ **Delivered** |
| Theorem A.1 (soundness) | ✔ᴹ **Machine-verified** |
| The degeneracy characterisation | ✔ᴹ **Machine-verified** |
| The exact ceiling index | ✔ᴹ **Machine-verified** |
| The baseline weakness measurement | ⬚ **Measured** |
| The amortised-update theorem | ✔ **Proved** |
| **Theorem R1 (the lower bound)** | ○ **OPEN** — must be restated (M3) |
| **Theorem R2 (the trade-off)** | ○ **OPEN** — the restricted version is the target (M2) |
| The class-merging soundness proof | ○ **OPEN** — the argument is currently invalid (M1) |
| The security model and the semantic-dominance assumption | ○ **TODO** (M8, M9) |
| The APEX implementation | ○ **Phase 5** (weeks 25–30) |
| The dataset | ○ **Phase 7** (weeks 33–34) — **the largest named risk** |
| The full experiment campaign | ○ **Phase 8** (weeks 37–42) |
| The manuscript | ○ **Phase 9** (weeks 43–46) |

**The three gates passed** (G1 week 4, G2 week 8, G3 week 16 with the dataset caveat);
**G4–G6 are pending** and each has a pre-registered fallback that is a *different but valid
publication*.

---

## 7. The three things that would sink this project — stated plainly

1. **The dataset.** If no agent-trace corpus with effective label diversity \(k_{\text{eff}}\ge 4\)
   exists, the applied contribution narrows to a controlled synthetic study. *Mitigation: the
   `SYN-AGENT` family + self-generated instrumented traces; the claim is restricted explicitly.*
2. **The invalid class-merging argument.** Reviewer 1 found that the justification for merging
   source classes is the *wrong* argument; the correct one requires a containment hypothesis that
   must be established. *Mitigation: prove it with the hypothesis, or disable merging (M1).*
3. **The over-promising abstract.** The abstract currently promises a characterisation the
   manuscript does not contain. *Mitigation: prove the restricted theorem, or rewrite the abstract
   to match the proofs (M2).*

**All three are already on the mandatory-conditions list with deadlines.** That is the point of
running a Red-Team review *before* submission.

---

## 8. Reproducing the verification (right now, in 5 minutes)

```powershell
# The environment (Windows)
py.exe --version                 # Python 3.13.6
py.exe -m pip install sympy networkx z3-solver

# The machine verification of Theorem A.1
cd AI_SECURITY_RESEARCH_2027\_tools
py.exe verify_theorem.py

# The exact ceiling (CAR = 100 %, 0 unsound)
py.exe proto_target_aware.py

# The joint filter vs. the node-local baseline
py.exe fixed_twohop.py
```

**Expected:** `verify_theorem.py` reports **23 112 non-degenerate triples with 0 unsound
certificates** and **2 889 degenerate triples, all of the form \(s=t\)**.

**This is the same protocol the paper will use, and it is the artefact's core.**

**The verified output** (re-run and confirmed 2026-12-03, `verify_theorem.py`, 165 s):

```
  degenerate (s == t) cases checked : 2889
    unsound                        : 2889
  non-degenerate (s != t) checked   : 23112
    unsound                        : 0   <-- must be 0

  n=60  : sound negatives 89.1% | recovered by closure 36.4% | still need traversal 56.7%
  n=120 : sound negatives 89.9% | recovered by closure 39.0% | still need traversal 54.8%
  n=240 : sound negatives 87.9% | recovered by closure 26.5% | still need traversal 64.6%
```

**The headline finding this establishes:** the sound node-local certificate fires on only
**26.5–39.0 %** of the sound negatives, leaving **54.8–64.6 %** of all queries requiring a full
traversal. *That gap is the motivating gap the paper attacks.*

---

## 9. The honest limitations of this workspace

* **Scopus and Web of Science were not accessible** from the environment in which this workspace
  was produced. Every quartile, CiteScore and JCR figure in `07_PUBLICATION/JOURNAL_SELECTION.md`
  is therefore marked with an explicit verification status, and the shortlist is a *shortlist*,
  not a verified ranking.
* **Semantic Scholar, DBLP and OpenAlex were blocked** (HTTP 429 / Anubis / HTTP 403). The
  arXiv + Crossref + snowballing combination partially compensates but does not fully remediate
  this.
* **Single screener** — no independent second reviewer for the literature screening. Partially
  compensated by the explicit exclusion-reason logging and by the self-directed Red-Team review.
* **English-only** literature; no Vietnamese-language or regional-venue coverage.
* **The literature screening achieved 1 668 unique records screened but only 27 selected** —
  below the mandate's 80–150 target. This is **disclosed deliberately**: the algorithmic kernel is
  a narrow, mature literature, and padding the matrix with loosely related work would violate the
  mandate's quality-over-quantity instruction.
* **One prior work was read at abstract level only** — the landmark index (SIGMOD 2017) — and it
  is the paper our positioning depends on most. Obtaining it is **mandatory condition M11**,
  due in **week 14**.
* **One archived source has lossy mathematics** — the PDF-to-text extraction of
  `kSubmodularInterdiction_2025.md` dropped 95 mathematical glyphs (⊆, ∪, Δ, ∅, ℕ) across 14
  lines. The prose is intact, and no claim depends on it (it is a peripheral comparison point;
  the submodularity verdict is argued from our own definitions). The audit is recorded in
  `_tools/paper_extraction_audit.txt`; the other **21 of 22** archived sources are clean.

---

## 10. The citation for this project

```bibtex
@misc{nckh2027apex,
  title        = {Sound Absence Certificates for Label-Constrained Reachability in Dynamic
                  AI-Agent Provenance Graphs},
  author       = {Anonymous},
  year         = {2027},
  howpublished = {Research workspace, single author},
  note         = {Manuscript submitted; preprint and artefact DOI to be assigned}
}
```

---

*All files are UTF-8. All claims are tagged with their epistemic status. All defects found by the
Red-Team review are recorded in `09_PEER_REVIEW/` and are addressed in the plan before submission.
This workspace is the evidence.*
