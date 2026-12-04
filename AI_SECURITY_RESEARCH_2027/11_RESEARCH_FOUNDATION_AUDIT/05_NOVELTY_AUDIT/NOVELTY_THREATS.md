# NOVELTY THREATS — Phase 10

**Principle applied:** a novelty claim survives only if it survives the most
hostile reading of the closest prior art. This document enumerates every
threat found, ordered by severity. It does **not** defend SARC/APEX; where the
evidence is against the project, it says so.

**Novelty claim under assessment (as stated in the workspace):**
> *"Sound Absence Certificates for Label-Constrained Reachability in Dynamic
> AI-Agent Provenance Graphs."*

Decomposed into five checkable components:

| # | Component | Claimed novel? |
|---|---|---|
| C1 | Absence certificates for reachability | ? |
| C2 | Label-constrained reachability | No (DLCR, Landmark, P2H+) |
| C3 | Dynamic / append-only reachability | No (SEA 2025, DLCR, DAGGER, DBL) |
| C4 | Partial index with sound negatives | Partially (BFL for plain static) |
| C5 | AI-agent provenance instantiation | ? |

---

## THREAT-1 — SEA 2025 already provides an exact, append-only, O(1)-query index
**Severity: HIGH** · **Status: partially mitigated**

**Evidence (full text read, `_tools/papers/IncrementalReachabilityIndex_SEA2025.md`):**

> *"We study the reachability problem in append-only DAGs … we combine Jagadish's
> static index with Felsner's online chain-decomposition algorithm to create an
> incremental index: data associated with a node is **immutable**, guaranteeing
> that queries are answered properly even if new nodes are inserted while the
> query is processed. Its query time is **constant**."*

Also: Theorem 3 (Dilworth) grounds the chain count at the graph width \(w(G)\);
Proposition 6 gives \(O(1)\) query time; Lemma 9 gives a logarithmic
deterministic anchor-depth bound.

**Why it threatens SARC/APEX.** It occupies the "append-only + dynamic +
exact + O(1)" corner. If a reviewer reads SARC/APEX's update model and
amortised argument and sees nothing beyond this, the paper is dead. Three
properties of SEA 2025 do *not* map onto SARC/APEX:

1. **No edge labels.** SEA 2025 is a *plain* reachability index. There is no
   path constraint, no policy, no provenance semantics. This is the escape.
2. **Complete, not partial.** SEA 2025's index stores a compressed
   representation of the *full* transitive closure. SARC/APEX's claimed
   contribution is *not storing* the closure and instead certifying negatives
   without traversal.
3. **No security semantics.** There is no notion of a policy, a violation, a
   certificate, or a sound-negative guarantee.

**Mitigation required (non-optional).** The paper must contain an explicit
table distinguishing SARC/APEX from SEA 2025 on at least five axes (labels,
completeness, negative-certification, update model, security semantics), and
must cite SEA 2025 in the related-work *and* the comparison sections, not
merely as a passing citation. A reviewer who notices the omission will
disbelieve the entire novelty analysis.

**Residual risk.** Medium. The escape (labels) is genuine, but the *space*
argument for partial indexes must be made independent of SEA 2025's approach.

---

## THREAT-2 — DLCR already provides dynamic label-constrained reachability
**Severity: HIGH** · **Status: mitigated by the completeness distinction**

**Evidence.** DLCR (PVLDB 2022, `10.14778/3529337.3529348`, full text archived
in `_tools/papers/DLCR_vldb2022.md`) supports insertions *and* deletions on
label-constrained reachability, and is **complete** — every query is answered
exactly.

**Mitigation.** DLCR's cost is space: \(O(|V|\cdot|E|)\). The CSUR survey
states plainly:

> *"Although DLCR [23] can support dynamic graphs, it is a complete index, and
> the indexing cost can be high on large graphs."*

So the differentiator is **space**, not correctness, not dynamism, not labels.
Any claim of novelty phrased as "the first dynamic label-constrained reachability
index" is **false and would be caught**. The correct phrasing is "the first
*partial* dynamic label-constrained index with certified negatives".

**Residual risk.** Low, provided the paper never claims dynamic LCR novelty.

---

## THREAT-3 — Landmark Indexing already provides partial label-constrained indexing
**Severity: HIGH** · **Status: mitigated by the failure-mode distinction**

**Evidence.** Landmark Indexing (SIGMOD 2017, `10.1145/3035918.3035955`, full
text archived) is a partial index for label-constrained reachability. Its
failure mode is the *opposite* of SARC/APEX's: it can produce **false
positives**, not false negatives.

DLCR §4.1.6 draws this out explicitly (full text read):

> Landmark indexing must maintain a "false-positive-free region"; a landmark-style
> index therefore **cannot** be used to certify absence.

**Mitigation.** The paper must state the two failure modes as a table, and must
use Landmark as the *worked counterexample* showing why "partial" alone does
not give certification. This is a strength, not a weakness: Landmark is what
makes the contribution legible.

**Residual risk.** Low. This distinction is exactly the paper's wedge.

---

## THREAT-4 — BFL-family already provides sound negatives (plain, static)
**Severity: MEDIUM** · **Status: mitigated**

**Evidence.** The CSUR survey §5.1 (full text read):

> *"…more recently by partial indexes **without false negatives**, such as
> BFL [84]. Although both types of partial indexes may require graph traversal,
> the design of partial indexes without false negatives is generally preferable
> to those without false positives. This is because the reachability ratio in
> real-world graphs … is typically very low. As a result, most queries are
> likely to return False. Thus, partial indexes without false negatives can
> return the correct result without traversal in most cases."*

**Why it threatens.** The *core idea* — "prefer partial indexes without false
negatives, because most queries return False" — is already published in a
top-tier survey. A reviewer who reads only the survey could reasonably claim
that SARC/APEX re-derives a known design principle and adds engineering.

**Mitigation.** Two things are genuinely new: (i) the index is **dynamic**, and
(ii) it is **label-constrained**, and the survey's own §5.1 says explicitly:

> *"Designing partial indexes without false negatives for dynamic graphs remains
> an open challenge."*
> *"For path-constrained reachability queries, designing partial indexes without
> false negatives for dynamic graphs remains an open challenge."*

**Residual risk.** Medium. The paper must quote these sentences. A reviewer who
has not read the survey is a reviewer who will not believe the gap.

---

## THREAT-5 — The BFL design principle does not obviously survive the label product
**Severity: HIGH (novelty-relevant, not a threat to the project)** · **Status: the actual research question**

**Analysis.** BFL's sound-negative property holds because the reachable set of
each vertex is small in typical graphs. With label constraints, the object that
must be represented is not one reachable set per vertex but a *family* of
reachable sets, one per admissible label set. The space argument that makes BFL
viable does not automatically survive.

This is **not** a threat — it is the research problem. But it must be stated as
such, because if it turns out that the label product *does* preserve the
property trivially, then the contribution collapses to "apply BFL to labelled
graphs" and is a workshop paper, not a top-tier paper.

**Residual risk.** This is the project. Resolving it well *is* the thesis.

---

## THREAT-6 — TODS 2021 (Chen & Singh) — **NOT YET READ**
**Severity: POTENTIALLY DECISIVE** · **Status: UNRESOLVED**

**Paper.** "Graph Indexing for Efficient Evaluation of Label-constrained
Reachability Queries", ACM Transactions on Database Systems, 2021,
DOI `10.1145/3451159`. **50 pages.** Present in the screened corpus
(`FINAL_LITERATURE_SET.csv`) but **not read in full text**.

**Why it matters.** It is a *TODS* paper specifically about label-constrained
reachability indexing, from 2021 — i.e. between Landmark (2017) and DLCR (2022),
in the exact niche. It is the single most likely candidate to already provide a
partial, label-constrained index. Whether it is static and/or allows false
negatives determines whether GAP-01 is open.

**Current evidence.** The novelty audit matrix records this paper as
`INSUFFICIENT EVIDENCE` on all ten axes — not because the paper is unimportant
but because it has not been read. **It must not be cited as supporting or as
opposing the gap until it is read.**

**Required action.** Top-priority full-text reading. Estimated 3–4 hours.

**Residual risk.** HIGH until resolved. This is the single largest unknown in
the audit.

---

## THREAT-7 — ICDE 2023 recursive label-concatenated graphs — **NOT YET READ**
**Severity: POTENTIALLY DECISIVE** · **Status: UNRESOLVED**

**Paper.** "A Reachability Index for Recursive Label-Concatenated Graphs",
ICDE 2023, DOI `10.1109/icde55515.2023.00013`.

**Why it matters.** "Recursive label-concatenated" is a *structured* label
constraint — richer than the alternation constraints of DLCR/Landmark. If this
paper provides a partial index with sound negatives on a recursive label
structure, GAP-01 narrows to "only unstructured labels", which is a much weaker
claim.

**Required action.** Full-text reading. Estimated 2–3 hours.

---

## THREAT-8 — ICDE 2022 confirms the partial-index weakness only for *plain* graphs
**Severity: MEDIUM** · **Status: mitigated by careful reading**

**Evidence (abstract only, paywalled).** Yang, Xiao, Gao & Zhou, ICDE 2022,
`10.1109/icde65706.2022.00225`:

> *"the existing techniques for LCR queries only construct partial index for
> better scalability, and their worst query time is not guaranteed and could be
> the same as an online BFS"*

**Care required.** This is an *abstract*. It states that the existing LCR
techniques are partial and have no worst-case query bound. It does **not**
state that they are sound (no-false-negative); the CSUR survey says the
opposite about the landmark index (which is partial *with* false positives). The
paper must not cite ICDE 2022 as evidence of a sound-partial LCR index — only as
evidence that partial LCR indexes lack a worst-case bound.

**Residual risk.** Low if quoted precisely; medium if over-read.

---

## THREAT-9 — M2HL (PVLDB 2025) proves index-maintenance correctness on dynamic graphs
**Severity: MEDIUM** · **Status: unresolved (metadata only)**

**Paper.** "Efficient Maintenance of 2-Hop Labeling Index on Dynamic Small-World
Graphs", PVLDB 2025, DOI `10.14778/3734839.3734840`. **Not read in full text.**

**Why it matters.** If this paper proves that a *complete* dynamic reachability
index can be maintained with correctness *and* minimality guarantees, then a
reviewer can say "correctness of incremental index maintenance on dynamic graphs
is already established; your claim of a soundness theorem is unremarkable." The
object of study differs (2-hop distance labels vs. label-constrained absence),
but the *genre* of theorem is the same.

**Required action.** Full-text reading. Estimated 2 hours. The audit records it
as `METHODOLOGICAL_THREAT` in `GAP_EVIDENCE_MATRIX.csv`.

---

## THREAT-10 — The AI-security literature may already provide certified absence
**Severity: HIGH** · **Status: UNRESOLVED — the largest threat in the security framing**

**Paper.** TTP, Zenodo `10.5281/zenodo.20793383`. **Not read in full text.**
Reported to show cross-session soundness degrading from 100% to 3% recall.

**Why it matters.** If TTP demonstrates that *sound* absence certification for
agents is unattainable in practice (or that any certified-absence scheme is
unsound across sessions), then GAP-04 — the security-side gap — is closed, and
with it most of the applied motivation. The project would then be reduced to a
pure graph-indexing contribution with a speculative AI framing.

**Required action.** Full-text reading. Estimated 3 hours.

**Residual risk.** HIGH. This determines whether the AI-security framing
survives.

---

## THREAT-11 — Fides already provides formal IFC for AI agents
**Severity: MEDIUM** · **Status: mitigated**

**Paper.** Fides (`arXiv 2505.23643`, full text archived
`_tools/papers/Fides_IFC_2505.23643.md`). It provides a formal information-flow
control framework for LLM agents. Its stated limitation is that dependency
complexity does not scale.

**Mitigation.** Fides is *formal but unscalable*; SARC/APEX is *scalable but
currently informal*. These are complementary. The paper must cite Fides as the
formal-IFC work and position SARC/APEX as the scalability contribution, not as
"the first formal IFC for agents".

**Residual risk.** Low, but the paper must not overclaim in the security
literature.

---

## THREAT-12 — NeuroTaint / PACE already build agent provenance graphs
**Severity: LOW** · **Status: mitigated**

NeuroTaint builds a *data-centric provenance graph* over agent traces and uses
an LLM judge; PACE builds an append-only provenance graph. Neither builds an
*index*, and neither provides a *certificate*. Their provenance graphs are
inputs to SARC/APEX, not competitors. The paper should present them as the
supply side of the pipeline, which strengthens rather than weakens the
contribution.

---

## THREAT-13 — Single-name novelty searching
**Severity: MEDIUM (methodological)** · **Status: eliminated**

**Evidence of the risk.** The workspace's original 47-reference list contained
**none** of: DAGGER (2013), IFCA (ICDE 2023), Chen & Singh (TODS 2021), DLQ
(CIKM 2021 demo), Dyck-CFL (PACMPL 2022), Bulteau et al. (SEA 2025), or M2HL
(PVLDB 2025). All were surfaced only by the systematic 404-query search +
snowballing of this audit.

**Conclusion.** Name-based novelty checking is not merely weak, it is
*demonstrably unreliable*: seven relevant papers were missed. This is now
documented as an argument for the systematic protocol in
`01_SEARCH_PROTOCOL/SLR_PROTOCOL.md`, and it is the strongest justification for
the audit's existence.

---

## Threat summary

| ID | Threat | Severity | Status | Blocks the plan? |
|---|---|---|---|---|
| THREAT-1 | SEA 2025: exact append-only O(1) index | HIGH | Mitigated by labels/completeness/security axes | No |
| THREAT-2 | DLCR: dynamic label-constrained | HIGH | Mitigated by completeness | No |
| THREAT-3 | Landmark: partial label-constrained | HIGH | Mitigated by failure mode | No |
| THREAT-4 | BFL: sound negatives (plain, static) | MEDIUM | Mitigated by dynamics + labels | No |
| THREAT-5 | Label product may break BFL's argument | — | *This is the research problem* | No |
| **THREAT-6** | **TODS 2021 — not read** | **POTENTIALLY DECISIVE** | **UNRESOLVED** | **Yes** |
| **THREAT-7** | **ICDE 2023 recursive labels — not read** | **POTENTIALLY DECISIVE** | **UNRESOLVED** | **Yes** |
| THREAT-8 | ICDE 2022 partial-index weakness | MEDIUM | Mitigated by precise quoting | No |
| THREAT-9 | M2HL: maintenance correctness theorem | MEDIUM | Unresolved (metadata) | Possibly |
| **THREAT-10** | **TTP: certified absence may be unattainable** | **HIGH** | **UNRESOLVED** | **Yes** |
| THREAT-11 | Fides: formal IFC for agents | MEDIUM | Mitigated | No |
| THREAT-12 | NeuroTaint/PACE: agent provenance | LOW | Mitigated | No |
| THREAT-13 | Single-name novelty search | MEDIUM | Eliminated by protocol | No |

**Three unresolved threats (6, 7, 10) determine whether the project has a
thesis.** All three are full-text readings totalling roughly 8–10 hours. They
must be completed in Weeks 1–4, before any design work begins. This is the
basis for the **CONDITIONAL GO** verdict in `09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md`.
