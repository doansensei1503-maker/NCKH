# NOVELTY VERIFICATION REPORT — Phase 10

**Date:** 2026-12-04
**Purpose.** To state, with evidence and against the project's interest, what
of the claimed novelty is **verified**, what is **unverified**, and what is
**refuted**.

**Verdict in one line:** the *gap* is verified; the *solution* is unverified;
three specific papers could refute it and have not yet been read.

---

## 1. The claim under audit

> *"Sound Absence Certificates for Label-Constrained Reachability in Dynamic
> AI-Agent Provenance Graphs."*

The audit does not accept this sentence as a novelty claim. It decomposes it
into five independently checkable components, and audits each:

| # | Component | Novel? | Verdict |
|---|---|---|---|
| C1 | Absence certificates for reachability | Partially | **PARTIALLY VERIFIED** — exists for plain static reachability (BFL family). |
| C2 | Label-constrained reachability | No | **REFUTED as novel.** DLCR (2022), Landmark (2017), P2H+ (2020), TODS (2021). |
| C3 | Dynamic / append-only reachability | No | **REFUTED as novel.** SEA 2025, DLCR, DAGGER (2013), DBL (2021). |
| C4 | **Partial index with sound negatives** | **Claimed** | **UNVERIFIED.** No such index found in the 900-paper corpus — but three candidate papers are unread. |
| C5 | AI-agent provenance instantiation | Claimed | **PARTIALLY VERIFIED.** NeuroTaint/PACE build provenance graphs; none builds an index or a certificate. |

**Only C4 and C5 could carry a top-tier novelty claim. C2 and C3 are prior art
and must never be claimed as novel.**

---

## 2. Method

### 2.1 What was done

| Step | Method | Scale |
|---|---|---|
| Search | 404 Boolean queries across 7 keyword groups | 18,071 raw records |
| Dedup | DOI + title normalisation | 5,794 duplicates removed |
| Screening | PRISMA 2020 title → abstract → eligibility, machine-assisted with manual verification of all key papers | 11,377 excluded; 900 included |
| Citation verification | Crossref + Unpaywall, multi-threaded | 9,520 DOIs |
| Journal coverage | 117-journal universe, verified against SCImago 2024 SJR + IEEE title lists + JCR | 90 verified Q1/Q2 |
| Full-text reading | 23 AI-agent-security papers + 3 reachability papers archived in full text | `_tools/papers/` |
| Equivalence matrices | 17 candidate equivalences × 7 axes; 14 algorithms × overlap axes | `MATHEMATICAL_EQUIVALENCE_MATRIX.csv`, `ALGORITHM_OVERLAP_MATRIX.csv` |
| Adversarial counter-evidence | 10 counter-evidence items sought deliberately | `COUNTER_EVIDENCE.md` |

### 2.2 What was deliberately done

The audit sought evidence **against** the claim, per the master's instruction.
Ten counter-evidence items were collected (`CE-1`–`CE-10`), including the
finding that the workspace's original 47-reference list **missed seven**
directly relevant papers (DAGGER, IFCA, Chen & Singh, DLQ, Dyck-CFL, Bulteau
et al., M2HL) — all surfaced only by the systematic search.

**That finding is the strongest single argument for the audit's existence:** it
demonstrates that name-based novelty checking in this workspace was unreliable,
and that the gap claim rested on an incomplete reference set.

---

## 3. The verification of C4 — partial + dynamic + label-constrained + sound-negative

### 3.1 The four-leg search

The audit searched the corpus for any index satisfying **all four** legs
simultaneously:

```text
        partial?  dynamic?  label-constrained?  sound-negative?
             |         |            |                   |
  DLCR        ✗         ✓              ✓                   ✓
  SEA 2025    ✗         ✓              ✗                   ✓
  Landmark    ✓         ✗              ✓                   ✗   (false-positive oriented)
  GRAIL       ✓         ✗              ✗                   ✗
  DAGGER      ✗         ✓              ✗                   ✓
  DBL         ✗         ✓              ✗                   ✓
  BFL family  ✓         ✗              ✗                   ✓
  ----------------------------------------------------------------
  SARC/APEX   ✓         ✓              ✓                   ✓   ← the claimed combination
```

**Result: no match.** The corpus contains no index occupying that cell.

### 3.2 The primary corroboration

This is the strongest single piece of evidence in the entire audit, and it is a
**primary source read in full** — the ACM Computing Surveys 2025/2026 survey
(archived at `_tools/papers/CSUR2026_Reachability_Survey_FULL.md`), §5.1:

> *"Designing partial indexes without false negatives for dynamic graphs remains
> an open challenge."*

> *"For path-constrained reachability queries, designing partial indexes without
> false negatives for dynamic graphs remains an open challenge."*

**Why this is decisive for the gap and insufficient for the solution.** The
survey states the gap in the field's own voice, twice, with the *exact*
conjunction SARC/APEX targets — *partial* + *without false negatives* +
*dynamic* + *path-constrained*. It also independently confirms the motivation:
the reachability ratio in real graphs is very low, so *"most queries are likely
to return False"*, and therefore partial indexes without false negatives *"can
return the correct result without traversal in most cases."*

**What the survey does not say.** It does not say such an index *exists*, does
not suggest a construction, and does not characterise the space regime. The
gap is open; the solution is unknown. That is exactly the shape of a research
opportunity — and exactly the shape of a research risk.

### 3.3 The verification boundary

| Proposition | Status | Basis |
|---|---|---|
| No sound-negative partial index for dynamic LCR is known in the surveyed literature | **VERIFIED** | CSUR §5.1 + exhaustive corpus screening + overlap matrix |
| The *motivation* (most queries answer False; certification avoids traversal) is established | **VERIFIED** | CSUR §5.1, verbatim |
| The *design principle* ("prefer no-false-negative partial indexes") is established | **VERIFIED** | CSUR §5.1 — this is **not** novel and must not be claimed as such |
| The BFL-style argument survives the label product | **UNVERIFIED** | This is RQ5/H1 — the actual research question |
| A sound-negative partial index *can* be built under label constraints | **UNVERIFIED** | THREAT-5, H1, A3 |
| The three-valued semantics is the right semantics | **UNVERIFIED** | H5; precedent exists (FMR / bounded-visit semantics) |
| The AI-agent instantiation is *necessary* (not just illustrative) | **UNVERIFIED** | THREAT-10 (TTP unread) |

---

## 4. The mathematical-equivalence audit

Full matrices: `MATHEMATICAL_EQUIVALENCE_MATRIX.csv`, `ALGORITHM_OVERLAP_MATRIX.csv`.

### 4.1 The 17 equivalences tested

Dynamic transitive closure · incremental single-source reachability ·
multi-source reachability · reachability memoization · cached graph traversal ·
partial materialization · incremental view maintenance · regular path query
indexing · label-filtered reachability · abstract interpretation ·
conservative data-flow analysis · monotone data-flow frameworks · fixpoint
caching · Datalog evaluation · negative reachability filtering · existing
information-flow enforcement.

### 4.2 Results by category

| Category | Result | Comment |
|---|---|---|
| **EXACT OVERLAP** | **none** | No prior work performs the target function with the target guarantee on the target graph model. |
| **MATHEMATICALLY EQUIVALENT** | **none** | No prior formalism was found whose output on the same input is indistinguishable from the proposed output. |
| **HIGH OVERLAP** | 4 | See §4.3. |
| **PARTIAL OVERLAP** | 6 | See §4.4. |
| **RELATED BUT DISTINCT** | 5 | Partial materialization; incremental view maintenance; fixpoint caching; Datalog evaluation; negative reachability filtering. |
| **NO VERIFIED OVERLAP** | 2 | The AI-agent provenance instantiation (C5). |
| **INSUFFICIENT EVIDENCE** | 3 | TODS 2021; ICDE 2023; TTP — **all three unread**. |

### 4.3 The four HIGH-OVERLAP items

| Candidate | Overlap dimension | The actual difference |
|---|---|---|
| **BFL family** (sound-negative partial reachability) | The *core idea* and the *motivation* | Static, plain reachability; no labels; no dynamism. The survey itself says the conjunction is open. |
| **Abstract interpretation / conservative data-flow** | The *mechanism* (store a superset ⇒ certify absence) | A general framework, not an index; no dynamic label-constrained reachability instantiation found. |
| **FMR / bounded-visit semantics** | The *three-valued semantics* | Bounded-visit semantics on plain reachability; not label-constrained, not an index. |
| **DLCR** | The *problem instance* (dynamic label-constrained reachability) | Complete: \(O(|V|\cdot|E|)\) space. The differentiator is space, not function. |

**Note on the mechanism overlap.** The overlap with abstract interpretation is
the most intellectually interesting finding of the audit, and it is *not* a
threat — it is the design principle. It also means the paper should not
present the mechanism as an invention; it should present it as the reason the
construction is possible, and cite the over-approximation lineage properly.

### 4.4 The six PARTIAL-OVERLAP items

Monotone data-flow frameworks · monotone frameworks & worklist algorithms ·
partial materialization (with antichain/dominance representation) ·
incremental view maintenance · fixpoint caching · regular path query indexing
(only for the regular-language characterisation).

Each shares a *component* with the proposed design but not the combination, and
none was found to provide the *certified-negative* guarantee on a dynamic
labelled DAG.

---

## 5. The three unresolved threats

These are the audit's genuine failures to conclude. They are listed here, not
buried.

| ID | Paper | Question | Est. | Consequence if it goes against the project |
|---|---|---|---|---|
| **THREAT-6** | Chen & Singh, *ACM TODS* 2021, DOI `10.1145/3451159`, 50 pp. | Does it already characterise or construct a sound-partial index for label-constrained reachability? | 3–4 h | The theoretical contribution (D-A/D-C) collapses |
| **THREAT-7** | *ICDE* 2023, recursive label-concatenated graphs, DOI `10.1109/icde55515.2023.00013` | Does it provide a partial sound-negative index on structured labels? | 2–3 h | GAP-01 narrows to "unstructured labels only" — a much weaker claim |
| **THREAT-10** | TTP, VLDB 2025 | Does it already provide certified absence for agents? Does it show certified absence is *unattainable*? | 3 h | The security framing (D-A) is redundant or dead |

**Total: ~10 hours. This is the largest remaining uncertainty in the project
and it is resolvable inside Week 4.** It is the basis of kill criteria K1 and
K2.

**These three papers must not be cited as supporting *or* opposing the gap
until read.** The audit's records them as `INSUFFICIENT EVIDENCE` on every axis
precisely so that no downstream document over-reads them.

---

## 6. The workspace's own claims, re-verified

Per the master's instruction to re-check the repository's existing statements
rather than retain them:

| Existing claim | Status after audit | Note |
|---|---|---|
| "Dynamic label-constrained reachability is novel" | **FALSE — must be corrected.** | DLCR (2022) and SEA 2025 exist. |
| "Sound absence certificates for reachability are novel" | **FALSE as stated.** | BFL family provides sound-negative partial reachability for plain static graphs. |
| "Partial indexing with sound negatives is new" | **FALSE as stated.** | CSUR §5.1 describes the design principle as established. |
| "The combination is open" | **VERIFIED.** | CSUR §5.1 states it twice, verbatim. |
| "APEX is never slower than brute force" | **FALSE — must be corrected.** | F-05: every index has a construction cost. Replace with the break-even criterion. |
| "The prototype is sound" | **UNVERIFIED / likely false.** | F-01, F-02, F-03 are soundness defects in the described algorithm. |
| "The AI-agent instantiation is the contribution" | **NOT SUPPORTED.** | NeuroTaint/PACE/Fides/PACE's framing is the *application*, not the novelty. |

The first three rows are **novelty-overclaim** findings and are the most
important output of this report for the author's writing.

---

## 7. The corrected novelty statement

The audit recommends the author state the claim **exactly** as follows, and no
more strongly:

> *We study sound-negative partial indexing for dynamic label-constrained
> reachability on append-only labelled provenance DAGs. The combination is
> identified as an open challenge by the ACM Computing Surveys 2025 survey
> (§5.1). We characterise the regime in which such an index can exist,
> provide a construction under a stated label-language restriction, and prove
> its soundness.*

**Claims explicitly forbidden** (each is refuted by the audit):
- "the first dynamic label-constrained reachability index";
- "the first sound absence certificates for reachability";
- "the first partial reachability index";
- "the first approach combining soundness and dynamism";
- "no prior work exists" (single-name search was demonstrably unreliable — 7
  relevant papers were missed).

---

## 8. Overall novelty verdict

| Dimension | Verdict |
|---|---|
| The **gap** exists | **VERIFIED** — primary-source, verbatim, twice. |
| The **motivation** is established | **VERIFIED** — CSUR §5.1. |
| The **design principle** is novel | **REFUTED** — established prior art. |
| The **combination is unprecedented** | **VERIFIED within the surveyed corpus**, subject to 3 unread papers. |
| A **solution exists** | **UNVERIFIED** — the actual research question. |
| The **AI-agent instantiation is necessary** | **UNVERIFIED** — subject to THREAT-10. |
| The **theoretical contribution** is novel | **UNVERIFIED** — subject to THREAT-6/7. |

**Summary.** The audit can confirm that SARC/APEX addresses a real, open,
independently corroborated problem. It cannot confirm that the proposed
approach works, that it is the first such approach, or that the security
framing is necessary. Those are the research question, not the audit's
conclusion — and they are all resolvable in ~10 hours of reading followed by
~4 weeks of prototyping, which is exactly what the CONDITIONAL GO authorises.

---

## 9. Residual risk register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| TODS 2021 already closes the theoretical gap | 30% | Fatal to D-A/D-C theory thesis | K1 (Week 4) → D-B/D-D |
| ICDE 2023 already closes the structured-label gap | 25% | Fatal to the "labels" leg | K1 → narrow the label family |
| TTP already provides certified absence for agents | 35% | Fatal to D-A security framing | K2 (Week 4) → D-B |
| The label product destroys sound-partiality (H3) | 40% | Fatal to the constructive result | K4 → D-C (negative result) |
| A reviewer finds an additional unread comparison | 20% | Requires a new baseline; possible novelty loss | The corpus is 900 papers and machine-screened; re-run the search at Week 40 before submission |
| The audit's own protocol missed a relevant cluster | 15% | Same as above | Backward/forward snowballing from the 900-paper set (Phase 7) found the 7 missed papers; re-run in Weeks 32–36 |

---

## 10. Statement for the record

This report does **not** certify SARC/APEX as novel. It certifies that the
problem it targets is open and that no prior work in the surveyed corpus
solves it. That is the strongest statement the available evidence supports,
and the audit does not make a stronger one.
