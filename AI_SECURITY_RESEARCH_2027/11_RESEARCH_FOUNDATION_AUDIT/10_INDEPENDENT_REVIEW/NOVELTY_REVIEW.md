# NOVELTY REVIEW — Phase 16 (Independent Adversarial Review)

**Reviewer role:** Q1/Q2 peer reviewer in the relevant venues (PVLDB / ACM
TODS / IEEE S&P / USENIX Security), acting as the referee who decides whether
the paper's novelty claim survives.
**Date:** 2026-12-04
**Scope:** the novelty claim, its decomposition, the prior-art coverage, and
the resulting novelty defence. **Not** the mathematics and **not** the
evaluation.

**Overall verdict: the *gap* survives review with a properly scoped claim. The
current framing does not — it contains five over-claims that a referee would
reject on. This document is the referee's rejection memorandum, rewritten as
the list of fixes that convert the paper into a submittable one.**

---

## 1. The referee's one-paragraph verdict

> *The paper addresses a real and currently open problem: the ACM Computing
> Surveys 2025 survey explicitly identifies "designing partial indexes without
> false negatives for dynamic graphs" as an open challenge, and explicitly
> extends this to "path-constrained reachability queries". However, the
> manuscript as currently framed claims novelty for five separate ingredients
> of the problem, each of which is established prior art: dynamic
> label-constrained reachability (DLCR, 2022), sound-negative partial
> reachability indexing (the BFL family), partial reachability indexing (GRAIL,
> 2010), the design principle preferring sound negatives (CSUR §5.1), and the
> existence of agent provenance graphs (NeuroTaint, PACE). Furthermore, three
> directly comparable papers — Chen & Singh (TODS 2021), the ICDE 2023
> recursive-label-concatenated index, and TTP (VLDB 2025) — are neither
> compared against nor discussed in a way that would reveal whether they
> already solve the problem. **Recommendation: reject in the current form;
> the work is potentially publishable after a complete reframing and after
> those three papers are read and addressed.***

---

## 2. The novelty claim as currently stated

> *"Sound Absence Certificates for Label-Constrained Reachability in Dynamic
> AI-Agent Provenance Graphs."*

**Referee's assessment of the claim's *form*.** A title that names a
construction ("Sound Absence Certificates") asserts that the artefact is
novel. If the construction turns out not to be novel, or not to be correct,
the title is the first thing a reviewer strikes through. **Recommendation:**
title the paper after the *problem* until the construction is proved. E.g.
*"Certifying Absence in Dynamic Label-Constrained Reachability: Partial
Indexes Without False Negatives on Agent Provenance Graphs."*

---

## 3. The five over-claims

These are the referee's formal objections. Each cites the prior art that
refutes it.

### OC-1 — "Sound absence certificates for reachability"

**REFUTED.** The BFL family of partial indexes *without false negatives* is
established prior art, described in the ACM Computing Surveys 2025 survey
§5.1:

> *"…more recently by partial indexes **without false negatives**, such as BFL
> [84]. … partial indexes without false negatives can return the correct result
> without traversal in most cases."*

**Required correction.** The claim must be *"sound absence certificates for
**dynamic, path-constrained** reachability"*. The words *dynamic* and
*path-constrained* are load-bearing and must not be dropped.

### OC-2 — "Dynamic label-constrained reachability"

**REFUTED.** DLCR (PVLDB 2022) supports insertions *and* deletions on
label-constrained reachability. SEA 2025 (Bulteau et al.) covers append-only
dynamic reachability with \(O(1)\) query time. DAGGER (2013) and DBL (2021)
cover fully dynamic and insertion-only plain reachability.

**Required correction.** No novelty claim for dynamic LCR. The differentiator
is **space**: DLCR is complete at \(O(|V|\cdot|E|)\).

### OC-3 — "Partial reachability indexing"

**REFUTED.** GRAIL (PVLDB 2010) introduced tree-cover partial indexes;
Landmark (SIGMOD 2017) for the label-constrained case; P2H+ (PVLDB 2020) for
the space–time trade-off.

**Required correction.** Never claim novelty for the concept. Claim it for
the *combination*, and show the combination is unoccupied.

### OC-4 — The design principle

**REFUTED as a discovery.** The CSUR §5.1 passage establishes both the
principle *and* its empirical justification:

> *"the design of partial indexes without false negatives is generally
> preferable to those without false positives. This is because the reachability
> ratio in real-world graphs … is typically very low. As a result, most
> queries are likely to return False."*

**Required correction.** Cite and *use* the principle. Do not present it as
the paper's insight. The paper's insight must be *elsewhere* — the reference
to the survey as the source of the gap is the honest move, and it makes the
paper's contribution *more* credible, not less.

### OC-5 — The AI-agent provenance instantiation as the novelty

**REFUTED.** NeuroTaint constructs a **Dynamic Context Provenance Graph**
that "records how source content enters the agent context, flows through tool
calls and memory operations, persists lineage across storage boundaries, and
rehydrates that lineage when stored content is later retrieved" (paper text,
read in full). PACE constructs an **append-only** provenance graph. Neither
builds an index or a certificate — so the *instantiation* is prior art while
the *index over it* is the contribution.

**Required correction.** Present NeuroTaint and PACE as the **supply side** of
the pipeline. The contribution is the query engine and its guarantee.

---

## 4. What survives — the referee's reconstruction of the defensible claim

**This is the claim the paper should make, and it is strong:**

> *We study sound-negative partial indexing for dynamic label-constrained
> reachability on append-only labelled provenance DAGs. The combination is
> identified as an open challenge by the ACM Computing Surveys 2025 survey
> (§5.1), which states it verbatim twice. We characterise the regime in which
> such an index can exist, provide a construction under a stated label-language
> restriction, and prove its soundness. We further develop the first
> differential certification harness for this class of runtime guard, and
> evaluate on both standard graph benchmarks and a published labelled-DAG
> generator.*

**Why this survives.** Because every claim in it is checkable:
- "the combination is an open challenge" → quote the survey;
- "we characterise" → a theorem;
- "we provide a construction under a stated restriction" → a theorem + code;
- "we prove its soundness" → a theorem;
- "the first differential certification harness" → a corpus claim, checkable
  against the 900-paper set;
- "evaluate on ..." → the datasets.

**Note the phrase "the first differential certification harness".** This is the
one *priority* claim the audit's evidence actually supports, because GAP-07 was
established by exhaustive screening, not by inference. It is also the claim
least likely to be contested.

---

## 5. The three papers the referee will demand

**This is the review's sharpest objection.** The manuscript must not be
submitted without these three papers read in full and addressed explicitly.

### 5.1 Chen & Singh, ACM TODS 2021 — `10.1145/3451159`

**Why the referee demands it.** A 50-page *TODS* paper specifically on
label-constrained reachability indexing, from 2021 — between Landmark (2017)
and DLCR (2022) — in the exact niche. It is the single most likely candidate
to already provide a partial label-constrained index.

**What the paper must state.** Either (a) it does not solve the problem and
say exactly why (it is static? it has false negatives? it is complete?), or
(b) it does, and the paper is reframed accordingly.

**Referee's warning.** A paper that does not cite or discuss TODS 2021, when
TODS 2021 exists in its exact niche, will be rejected on the grounds of
inadequate related work regardless of the rest of its quality.

### 5.2 ICDE 2023 — recursive label-concatenated graphs — `10.1109/icde55515.2023.00013`

**Why the referee demands it.** *"Recursive label-concatenated"* is a
*structured* label constraint — richer than the alternation constraints of
DLCR and Landmark. If it provides a partial index with sound negatives on a
recursive label structure, the gap narrows to unstructured labels, which is
much weaker.

**What the paper must state.** Which label languages are covered, and whether
the sound-negative property holds.

### 5.3 TTP — VLDB 2025

**Why the referee demands it.** It is the closest *agent-security* work. If it
already provides certified absence for agents, the security contribution
collapses into a subset of prior work. If it shows certified absence is
*unattainable* across sessions, the applied motivation is inverted.

**What the paper must state.** Whether it certifies absence, whether it
guarantees no false negatives, and how its reported cross-session recall
degradation interacts with the project's guarantee.

---

## 6. The comparison table the referee will require

**Requirement.** The paper must contain a single table with these columns, one
row per work:

```text
Work        | Labels | Dynamic | Update model | Partial | Compl. | Query | Space
            |        |         |              |         |        |       |
GRAIL       |  no    | no      | static       | yes     | no     | O(n²) | O(n²)
Landmark    |  yes   | no      | static       | yes     | no*    | ...   | ...
P2H+        |  no    | no      | static       | yes     | no     | ...   | ...
DLCR        |  yes   | yes     | ins+del      | no      | yes    | ...   | O(nm)
SEA 2025    |  no    | yes     | append-only  | no      | yes    | O(1)  | O(nw)
DAGGER      |  no    | yes     | full         | no      | yes    | ...   | ...
DBL         |  no    | yes     | insert       | no      | yes    | ...   | ...
BFL family  |  no    | no      | static       | yes     | yes    | ...   | ...
TODS 2021   |  ?     | ?       | ?            | ?       | ?      | ?     | ?
ICDE 2023   |  ?     | ?       | ?            | ?       | ?      | ?     | ?
TTP         |  ?     | ?       | ?            | ?       | ?      | ?     | ?
--------------------------------------------------------------
THIS WORK   |  yes   | yes     | append-only  | yes     | no     | ...   | ...
```

Two columns carry the argument: **"no false negatives"** (the soundness
column, which only a few rows can populate) and **"partial"** (the space
column). The bottom row is the only one populating both — that is the whole
paper in one table.

**Referee's instruction.** This table must be **in the introduction**, not
buried in the experiments. A reader who wants to check the novelty claim
should not have to read 15 pages to find it.

---

## 7. The scope-creep risk

**Grade: HIGH — and it is the referee's second-most-likely rejection.**

The project's breadth is a liability if it is not pruned. The audit lists
**9 gaps**. A paper claiming to close 9 gaps reads as a survey, not a
contribution, and reviewers punish survey-like papers at Q1 venues.

**Referee's prescription.**

| Keep in one paper | Move to a separate paper / future work |
|---|---|
| One gap (the core index + soundness) | The lower bound (if not the core) |
| The evaluation methodology | The characterisation by label complexity (if separable) |
| | The agent instantiation (if the graph claim stands alone) |
| | Multi-label / regular-language extensions |

**Concretely, three papers' worth of material is currently present. The
referee wants one paper's worth.** The `08_RESEARCH_DIRECTIONS/` scoring
already reflects this (D-A, D-B, D-C, D-D as distinct branches) — the author
should pick **one** and cut the rest to "future work", with one sentence
each.

---

## 8. The claim that is *not* in the paper and should be

The audit found one priority claim the corpus supports and that the project
does not currently make:

> **The first differential certification harness for runtime graph guards.**

**Why the referee likes it.** (i) It is checkable against the corpus
exhaustively — GAP-07 was established by screening 900 papers, not by
inference. (ii) It is **unconditional** under every pivot branch — it needs
only the semantics and a reference implementation, not the index. (iii) It has
an immediate, demonstrable payoff — it detects the F-01/F-02/F-03 defect
class. (iv) It is the kind of contribution that reviewers describe as
"useful to the community", which matters for borderline acceptances.

**Referee's advice.** Do not bury it in an appendix. It deserves a section,
and it deserves to be in the contribution list.

---

## 9. The referee's specific questions

A reviewer will ask these. The paper must answer all of them.

| # | Question | Where it must be answered |
|---|---|---|
| **Q1** | "What exactly is new relative to DLCR, in one sentence?" | Introduction, one sentence |
| **Q2** | "What exactly is new relative to Landmark, in one sentence?" | Introduction, one sentence |
| **Q3** | "Has the author read TODS 2021? What does it say?" | Related work + a comparison table row |
| **Q4** | "What is the complexity of the update, exactly?" | §5 (the algorithmic section) |
| **Q5** | "What is the space, exactly, in bytes per node?" | §5 + §7 (evaluation) |
| **Q6** | "Is the soundness proof complete?" | §6 (theoretical results) |
| **Q7** | "Why does the label-constrained case not have the same easy argument as the plain case?" | §5 (the design principle) — **this is the paper's intellectual centre and must be argued, not asserted** |
| **Q8** | "What happens when the policy changes?" | §5 (policy-relative freshness) |
| **Q9** | "How is the soundness claim checked empirically?" | §7 + the harness section |
| **Q10** | "What is the strongest version of this that you *cannot* do?" | §8 (limitations) — **state it; referees reward it** |

**Q7 and Q10 are the two that decide acceptances.** Q7 is the intellectual
contribution; Q10 is the honesty signal that distinguishes a mature paper.

---

## 10. Verdict

| Aspect | Verdict |
|---|---|
| The **gap** | **VERIFIED** — CSUR §5.1, verbatim, twice |
| The **current framing** | **REJECTED** — five over-claims |
| The **reframed claim** (§4) | **ACCEPTABLE** — every element checkable |
| The **prior-art coverage** | **INCOMPLETE** — 3 papers must be read and addressed |
| The **comparison table** | **REQUIRED** — in the introduction |
| The **scope** | **TOO BROAD** — one paper's worth, not three |
| The **priority claim not being made** | **The certification harness — should be a contribution** |

**Referee's final position.** *Reject and resubmit.* The underlying work
addresses a genuine, currently open, well-motivated problem, and the audit has
produced an unusually honest and complete account of what is known. But the
paper as framed would misrepresent the literature to a reader, and the three
unread papers could each independently change the conclusion. The path to
acceptance is: read the three papers (≈8 hours), fix the five over-claims,
add the comparison table, cut the scope to one contribution, and make the
harness a stated contribution.

**This is a favourable verdict for the underlying project.** It names a
specific, bounded path to a submittable paper.

---

## 11. Required corrections — checklist

1. **Retitle** to name the problem, not the construction. *(§2)*
2. **Fix all five over-claims** (OC-1 … OC-5). *(§3)*
3. **Adopt the reframed claim** in §4, verbatim, as the paper's positioning
   statement. *(§4)*
4. **Read TODS 2021, ICDE 2023, and TTP in full**; add a row for each in the
   comparison table; state what each does and does not do. *(§5)*
5. **Build the comparison table** (§6) and place it in the introduction.
   *(§6)*
6. **Cut the scope to one gap.** Move the rest to future work. *(§7)*
7. **Add the certification harness to the contribution list.** *(§8)*
8. **Answer Q1–Q10**, with Q7 and Q10 treated as the two most important.
   *(§9)*
9. **State the strongest limitation** explicitly — e.g. "we do not support
   insert-and-delete", "we do not support regular path constraints", "our
   label alphabet is fixed and small". *(§9, Q10)*
10. **Re-run the systematic search in Weeks 32–36**, before submission. The
    audit's protocol found 7 papers the original reference list missed; a
    six-month-old search will have missed more. *(General)*
