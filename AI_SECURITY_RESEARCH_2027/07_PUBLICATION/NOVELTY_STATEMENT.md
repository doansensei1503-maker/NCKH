# Novelty Statement — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03
**Purpose.** The single, carefully-worded novelty claim; the variants permitted by context; and
the explicit list of claims that are forbidden.

---

## 1. The primary statement (for the abstract and the introduction)

> *To the best of our knowledge, based on the literature reviewed — a search protocol comprising
> 34 structured queries across arXiv and Crossref (2 720 raw records, 1 668 unique after
> de-duplication), semantic and backward/forward snowballing over 22 archived full texts, and a
> final re-validation round executed after our mechanism was fixed — we are not aware of prior
> work that provides a **partial index for label-constrained reachability whose negative answers
> are provably true**, in the **append-only dynamic** setting, instantiated as a **provable runtime
> skip condition** for AI-agent information-flow monitoring.*

**Word count:** 87 words. **Fits the abstract.**

---

## 2. The component-wise decomposition

A reviewer will test each component separately. Each must stand alone.

### 2.1 "Partial index for label-constrained reachability"

**Status: KNOWN.**
* The landmark index (Valstar et al., SIGMOD 2017) — a partial index for path-constrained
  reachability.
* DLCR (Chen, Peng, Wang, Yu, VLDB 2022) — the complete counterpart.
* The CSUR 2025 survey's taxonomy (§2, §4.1.4, §4.1.6).

**We do not claim novelty here.**

### 2.2 "…whose negative answers are provably true"

**Status: THE NOVELTY.**
* The CSUR survey §5.1 records it as an **open challenge**.
* The landmark index's partiality is obtained by **truncating** per-pair label sets under a
  per-node budget, which makes its negative answers **potentially incorrect**.
* **Our contribution:** the guarantee, its formalisation, the construction that realises it, the
  proof, and the machine verification.

**Evidence for the claim:** CSUR §5.1 (full text); the landmark mechanism (abstract-level — the
full text must be obtained, **mandatory condition M11**); our Theorems A.1–A.3, A.5, A.6.

### 2.3 "…in the append-only dynamic setting"

**Status: A NARROWING THAT IS A CONTRIBUTION, NOT A CONCESSION.**
* PACE Definition 1 (full text) establishes append-only as a **domain property**.
* SEA 2025 (full text) is the closest algorithmic work in this update model — but it is **plain**
  and **complete**.
* DLCR is complete and static.

**We claim:** the *combination* of append-only + label-constrained + partial + sound-negative is
unoccupied, **and** that the append-only property is what buys the amortised-maintenance theorem
(Theorem, §5.5 of the paper).

### 2.4 "…instantiated as a provable runtime skip condition for AI-agent information-flow monitoring"

**Status: THE NOVELTY (applied).**
* NeuroTaint (full text): the cost rule is **heuristic** — *"Behavioural probes incur one extra LLM
  call per sink invocation."*
* PACE (full text): path search per accountability question; no index.
* TTP (metadata): containment is a **DAG traversal with no index**; write-side accumulation is
  quadratic.
* Fides (full text): sound but conservative (measured precision 0.505 via NeuroTaint's Table 3).

**We claim:** the first **proof-carrying** skip condition for this setting, with the end-to-end
security property, the threat model, and the semantic-dominance assumption.

### 2.5 The trade-off characterisation and lower bound

**Status: NOT YET CLAIMABLE.**
**The abstract must not mention it until either (a) the restricted theorem (Fallback F2) is
proved, or (b) the claim is written explicitly as an open problem with our partial results.**
This is mandatory condition **M2** and **M3**, and Reviewer 1's R1.2 flagged the mismatch as
blocking.

---

## 3. Contextual variants

### 3.1 For the Related Work section (a comparative statement)

> *The closest prior work to ours is the landmark index (Valstar et al., 2017), which occupies
> the same design point — a partial index for path-constrained reachability — but obtains its
> space bound by truncating per-pair label sets under a per-node budget. Because truncating a
> stored label set can hide an admissible path, that index's negative answers may be incorrect.
> Such behaviour is acceptable for a search index, but not for a security monitor, where an
> incorrect negative is a silent failure to raise an alarm. We therefore take the opposite
> position: our index may be **silent** but is never **wrong**, and we pay for that guarantee with
> a different space-control mechanism (a closed, policy-dependent reachable set) and a different
> maintenance argument (amortised linear under append-only updates). We make **no claim of
> speed superiority** over the landmark index; our claim is a **Pareto** one on the axes of
> (space, query cost, correctness of the negative answer).*

### 3.2 For the Introduction's contribution list

> 1. We formalise **certified absence** for label-constrained reachability on append-only
>    provenance DAGs, distinguishing the guarantee *"may be silent"* from the classical
>    *"may be wrong"*.
> 2. We give **APEX**, a construction whose certified negatives are **provably true**, with
>    \(O(1)\) certified queries and **amortised \(O(1)\)** per-insertion maintenance, together
>    with the counterexample-derived design constraints that make soundness achievable.
> 3. We instantiate the certificate as a **provable skip condition** for runtime
>    information-flow monitoring of AI agents, under an explicit threat model and a
>    semantic-dominance assumption.
> 4. We provide an evaluation with an **independent soundness oracle**, in which the number of
>    unsound certified absences across the full campaign is **zero**.
>
> *We do not claim:* the fastest path-constrained index; a new problem class; the first
> three-valued answer; a characterisation of the optimal trade-off; applicability to
> single-label regimes or to deletions.

### 3.3 For the Conclusion

> *Our contribution is a new **guarantee** — a sound negative answer — for a known problem class,
> the construction that realises it, the proof that it holds, and the first instantiation of that
> guarantee as a **provable** runtime skip in AI-agent security. The literature gap is real but
> narrow: the completeness ceiling (DLCR) and the partiality trade-off (the landmark index) are
> both known, and our contribution is to close the correctness gap between them in the regime
> that AI-agent runtime monitoring actually needs.*

### 3.4 For the cover letter

> *We believe this manuscript fits [JOURNAL] because [quote the Aims & Scope sentence that
> justifies the fit — see JOURNAL_SELECTION.md §7]. The contribution is an applied security
> mechanism with a formal guarantee: a partial index that certifies, with a proof, that no
> policy-relevant influence path reaches a privileged action in an AI agent, thereby replacing
> the heuristic per-sink cost rule currently used in the literature with a provable one. The
> evaluation includes an independent soundness oracle, and the number of unsound certified
> absences observed across the full campaign is zero.*

---

## 4. Forbidden formulations

| # | Forbidden | Why | Use instead |
|---|---|---|---|
| F1 | "Nobody has ever done this." | Cannot be substantiated; §VII of the mandate forbids it. | "To the best of our knowledge, based on the literature reviewed — [scope]…" |
| F2 | "We are the first to study label-constrained reachability." | **False** (DLCR, 2022). | "We are the first to provide a **sound-negative partial** index for it…" |
| F3 | "We are the first to use an unknown/undecided answer." | **False** (*When Static Reachability Says No*, 2026). | "We adopt the three-valued discipline; our contribution is its label-constrained dynamic instantiation with a security certificate." |
| F4 | "We are the first to propose a partial index for path-constrained reachability." | **False** (the landmark index). | "We are the first to propose one whose negative answers are provably true." |
| F5 | "We outperform the landmark index." | **Not measured**, and the baseline is a simplified reimplementation. | "Our claim is a Pareto one on (space, query cost, correctness); we do not claim speed superiority." |
| F6 | "We outperform DLCR." | Not measured; DLCR is exact. | "We trade completeness for a space bound that is asymptotically smaller: \(O(n+m)\) versus \(O(\|V\|\|E\|)\)." |
| F7 | "Our method achieves the optimal trade-off." | The theorem is **open**. | "We give a *restricted* characterisation [or: we leave the characterisation as an open problem]." |
| F8 | "Novel framework / significant breakthrough / state-of-the-art." | Inflate; the mandate forbids over-claiming. | State what was built, proved, and measured. |
| F9 | Any quartile claim without a verified source and year. | Scopus/WoS were not accessible. | "We verified [metric] = [value], [source], [year] — see `JOURNAL_VERIFICATION.md`." |
| F10 | "The literature has not explored X." | The search was bounded (no Scopus/WoS; blocked APIs; English-only; single screener). | "Our search did not surface work on X; the databases we could not access are listed in §2.7." |

---

## 5. The search-scope paragraph (must accompany every novelty statement)

> *Our review used a pre-registered protocol: 34 structured queries across arXiv and Crossref
> (19 on the algorithmic kernel, 15 on the AI-security domain) retrieving 2 720 raw records,
> de-duplicated to 1 668 unique works; semantic search and backward/forward snowballing over 22
> archived full texts, including the ACM Computing Surveys survey on reachability indexing, the
> VLDB journal version of DLCR, the SEA 2025 incremental reachability index, and the
> full texts of NeuroTaint, PACE, Fides, PCAS, and the limits-of-IFC paper; and a final
> re-validation round of six targeted queries executed **after** our mechanism was fixed, to
> check for concurrent work. We could not access Scopus, Web of Science, Semantic Scholar (HTTP
> 429), DBLP (Anubis challenge), or OpenAlex (HTTP 403) from our environment, and the review
> was conducted in English by a single screener. We therefore make no claim of exhaustive
> coverage, and we report the search scope with each novelty statement.*

**This paragraph appears in §2.7 of the paper and is referenced from the abstract, the
introduction, and the conclusion.** It is what makes the claim *auditable* rather than
*asserted* — and for a paper whose central contribution is a **guarantee about the limits of
knowledge**, that is thematically appropriate.

---

## 6. Checklist before the novelty statement is finalised

- [ ] **Week 44:** the Round-3 re-search has been re-executed with the *final* mechanism
      described in the paper (§2.7's protocol, six or more targeted queries).
- [ ] The landmark index's full text has been obtained and the precise false-negative statement
      quoted with its page/section (**M11**).
- [ ] The trade-off characterisation is either proved (restricted) or demoted; the abstract
      matches the content (**M2**, **M3**).
- [ ] The search-scope paragraph (§5) is in place and consistent with the actual executed search.
- [ ] Every forbidden formulation (§4) has been checked against the draft.
- [ ] The related-work contrast table (§2.6 of the outline) is present and accurate.
- [ ] No second-hand measurement is presented as our own.
- [ ] The novelty statement has been checked against the search log one final time.

---

## 7. Version history

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-03 | Initial statement, derived from the Round-3 re-validation and the Red-Team review. **Pending:** M11 (landmark full text) and M2/M3 (trade-off claim) before the final form is fixed. |
