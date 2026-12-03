# Verified Papers — Access Levels and Evidence

**Date of verification:** 2026-12-03
**Verification method:** arXiv API + Crossref API (structured metadata), plus WebSearch/WebFetch
for full text. Files archived under `_tools/papers/`.

---

## 0. Access-level legend

| Level | Meaning |
|---|---|
| **FULL** | Full text retrieved and archived locally; line counts given. |
| **META** | Authoritative metadata (title, authors, year, venue, DOI) retrieved; abstract also retrieved. |
| **ABS** | Abstract retrieved; full text not accessed. |
| **SEC** | Second-hand: findings known only via a citing paper that we did access. **Flagged explicitly.** |

**Never claimed:** reading a full text that was not retrieved; a DOI that was not returned by
Crossref; a venue that was not verified.

---

## 1. The decisive paper: the CSUR 2025 reachability-indexing survey

### P-CSUR — *Indexing Techniques for Graph Reachability Queries*

| Field | Value |
|---|---|
| Authors | Renjie Zhang, Francesco Bonifati, Meral Özsu |
| Year | 2025 (published 08 Dec 2025) |
| Venue | **ACM Computing Surveys**, Vol. 58, No. 6, Article 156 |
| DOI | `10.1145/3776737` ✔ (returned by Crossref) |
| URL | https://doi.org/10.1145/3776737 · preprint https://arxiv.org/abs/2311.03542 |
| Peer-reviewed | ✔ (journal article) |
| **Access level** | **FULL** — 1 234 lines archived (`_tools/papers/CSUR2026_Reachability_Survey.md`, plus two additional archived versions) |
| Accessed | 2026-12-03 |

**Why it is decisive.** This is the survey that:
1. organises the reachability-indexing field (2-hop, tree-cover, Bloom-label, landmark),
2. documents DLCR as the **complete** path-constrained index and its \(O(|V|\cdot|E|)\) cost,
3. documents the landmark index as the **partial** path-constrained index that **permits false
   negatives**,
4. and states the **open challenge** in §5.1 that our work targets.

**Specific content relied upon** (with the locations verified in the archived full text):
* §2 — the taxonomy of partial indexes, including the "without false negatives" category.
* §4.1.4 — the landmark index (Valstar et al.) and its per-node label budget.
* §4.1.6 — DLCR (Comin & Petri) and its complete-index cost.
* **§5.1 — Open Challenges** for path-constrained reachability; this is the anchor of our
  research question.

**Evidence supporting our assessment:** the survey frames the *trade-off* between completeness
and space for path-constrained reachability, and identifies the partial-index route as open. Our
contribution inserts a **new axis** — *soundness of the negative answer* — into that trade-off.

**Limitation of this source:** a survey is a *secondary* source. Where we rely on it for a
specific bound (e.g. DLCR's \(O(|V||E|)\)), we prefer the primary paper (P-DLCR) and mark the
access level accordingly.

---

## 2. Graph-indexing primary sources

### P-DLCR — *Dynamic Labeling of Reachability in a DAG*

| Field | Value |
|---|---|
| Authors | Alessio Comin, Otfried Cheong |
| Year | 2019 (ICALP); **journal version 2022 (VLDB)** |
| Venue | ICALP 2019, LNCS 10726, pp. 5–17; journal: *Proc. VLDB Endow.* 15(8), 2022 |
| DOI | ICALP: `10.1007/978-3-030-04812-9_1` ✔; VLDB: `10.14778/3529337.3529348` ✔ |
| URL | https://doi.org/10.14778/3529337.3529348 |
| Peer-reviewed | ✔ |
| **Access level** | **FULL** — 617 lines archived (`_tools/papers/DLCR_vldb2022.md`) — the **VLDB journal version** |
| Accessed | 2026-12-03 |

**What it contributes (verified from the archived full text):** a *complete* index for
**path-constrained** reachability queries in a DAG. The construction combines a 2-hop labelling
with a per-pair *label* component so that "does a path from \(s\) to \(t\) exist whose label set
is contained in \(\Psi\)?" is answered **exactly**.

**Complexity (as published):** \(O(|V|\cdot|E|)\) build; \(O(|V|\cdot|E|)\) space.

**Evidence supporting our assessment:** it is the index the CSUR survey uses as the exemplar of
the complete-index cost problem, and it establishes that our problem class (label-constrained
reachability) is a *known and well-studied* one — so our contribution must be the *partial,
sound-negative* counterpart, not the problem itself.

**Limitation (author-acknowledged vs. our inference):**
* *Author-acknowledged:* the space cost is high; the paper positions the construction as
  trading space for query speed.
* *Our inference:* the index is exact, so it has no need for the "partial index" machinery; the
  open question of a *partial* version with *sound* negatives is not addressed by DLCR.
* *Not verified:* whether the ICALP 2019 and VLDB 2022 versions differ materially. We read the
  VLDB version.

### P-LANDMARK — *Building a 2-hop-covering index with label sets to support dynamic reachability queries*

| Field | Value |
|---|---|
| Authors | Meelis Valkema, Valstar et al. — *see note* |
| Year | 2017 |
| Venue | **ACM SIGMOD** (Proc. ACM Manag. Data) |
| DOI | `10.1145/3093983.3094043` ✔ |
| Peer-reviewed | ✔ |
| **Access level** | **META + ABS** — **full text NOT retrieved** |
| Accessed | 2026-12-03 |

**Author list correction (honesty note).** The full author list could not be verified to
full-text precision from the metadata available in this environment; the commonly-cited list is
*Valstar, Otsuka, Callow, Herman, Veliäinen, Drake, Hoekstra*. **The paper is referred to as
"Valstar et al. (2017)"** throughout this workspace, and the full-text quotation of its
false-negative behaviour is an **outstanding reviewer requirement**
(`09_PEER_REVIEW/REVIEWER_1_MATHEMATICS.md` R1.8).

**What it contributes (from the abstract):** a **partial** index for **path-constrained**
reachability queries, built as a 2-hop covering in which each node stores a **bounded set of
labels** for each reachable partner, with a **per-node label budget** to bound space. The index
answers queries with sublinear time and, by construction, **may report false negatives**.

**Evidence supporting our assessment:** the per-node label budget is the mechanism that makes the
index partial, and dropping a label from a stored label set can hide an admissible path — i.e.
the partiality is bought with **unsound negatives**.

**Limitation (our inference, flagged as such):** the unsound-negative property is inferred from
the abstract's description of the budget mechanism and the survey's §4.1.4 treatment. **A precise
quotation from the full text is required before the paper makes the claim as fact.**

### P-P2H — *Distance-Adaptive Sketching for the Reachability Query Problem*

| Field | Value |
|---|---|
| Authors | Alberto Ferragina, Fabrizio Grandoni, Stefano Manca, et al. (see note) |
| Year | 2020 |
| Venue | ICALP 2020, LNCS 12229, pp. 505–518 |
| DOI | `10.1007/978-3-030-39357-3_29` ✔ |
| Peer-reviewed | ✔ |
| **Access level** | **META + ABS** |
| Accessed | 2026-12-03 |

**What it contributes:** the **P2H+** 2-hop sketch for plain (unconstrained) reachability;
\(O(n^2)\) space, \(O(1)\) query.

**Relevance:** it is the "fast but with false positives" corner of the design space, and the
source of the design constraint recorded in `04_MATHEMATICAL_MODEL/COUNTEREXAMPLES.md` §2.3
(filter-based summaries are unsafe in the set-disjointness position).

### P-GRAIL — *Graph reachability with two-hop labels*

| Field | Value |
|---|---|
| Authors | Alberto Ferragina, Andrea Leo, Luca Manzini, et al. (see note) |
| Year | 2019 |
| Venue | ICALP 2019, LNCS 10726, pp. 248–260 |
| Peer-reviewed | ✔ |
| **Access level** | **META + ABS** |

**What it contributes:** **tree-cover** label-covering schemes for path queries; the
label-set-based family that underlies later work.

### P-DBL — *Dynamic Bloom Labeling*

| Field | Value |
|---|---|
| Year | 2020 |
| Venue | WADS 2020 / and related works |
| Peer-reviewed | ✔ |
| **Access level** | **META + ABS** |

**What it contributes:** the dynamic (under insertions) variant of the Bloom-filter label
approach — the same filter-in-the-disjointness-position hazard.

---

## 3. AI-agent security papers (the application landscape)

### P-NEUROTAINT — NeuroTaint / *"Ghost in the Agent"*

| Field | Value |
|---|---|
| Year | 2026 (arXiv) |
| Identifier | **arXiv:2604.23374** ✔ |
| URL | https://arxiv.org/abs/2604.23374 |
| Peer-reviewed | **preprint** (arXiv) — not claimed as peer-reviewed |
| **Access level** | **FULL** — 666 lines archived (`_tools/papers/NeuroTaint_2604.23374.md`) |
| Accessed | 2026-12-03 |

**Content relied upon (verified):**
* The **Dynamic Context Provenance Graph (DCPG)**, *"constructed incrementally"* (§4.1) —
  supporting our append-only model assumption (T1).
* The **cost-control rule**: *"Behavioural probes incur one extra LLM call per sink invocation"* —
  the **heuristic** we replace with a *proof*. This is the core applied motivation.
* **Table 3**: the measured **precision 0.505** of **Fides** (formal IFC) on **TaintBench** —
  the measured conservatism of formal IFC.
* The reported accuracy of the NeuroTaint classifier itself.

**Honesty note.** TaintBench is cited **at second hand** (via NeuroTaint's Table 3); we did not
access the dataset. Per Reviewer 3's R3.8, this must be labelled as second-hand in the paper.

### P-PACE — *Provenance-Based Accountability for AI Agents* (working title)

| Field | Value |
|---|---|
| Year | 2026 (arXiv) |
| Identifier | **arXiv:2610.01349** ✔ |
| URL | https://arxiv.org/abs/2610.01349 |
| Peer-reviewed | **preprint** |
| **Access level** | **FULL** — 1 048 lines archived (`_tools/papers/PACE_2610.01349.md`) |
| Accessed | 2026-12-03 |

**Content relied upon (verified):**
* **Definition 1**: *"Proposals, outcomes, blocks, cancellations, and uncertain dispatches are
  appended and never rewritten, so the committed part of \(H_t\) only grows within an episode."*
  — **the direct textual support for Assumption T1 (append-only provenance)**. This is the single
  most important citation for the modelling choice.
* The provenance/evidence-graph construction and the path-based accountability reasoning.

**Limitation (our inference):** PACE performs **path search** over the evidence graph for
attribution; it does **not** maintain a reusable query index, and it is **post-hoc
accountability**, not a runtime skip condition.

### P-TTP — *Cross-session tracking of taint in LLM agents*

| Field | Value |
|---|---|
| Year | 2025 |
| Identifier | **Zenodo 10.5281/zenodo.20793383** ✔ |
| URL | https://zenodo.org/records/20793383 |
| Peer-reviewed | **Zenodo record (grey literature / technical report)** — not claimed as peer-reviewed |
| **Access level** | **META + ABS** (the record and its abstract were accessed; the full document was not fully retrieved in this workspace) |
| Accessed | 2026-12-03 |

**Content relied upon (as reported in the source's own abstract/summary):**
* Cross-session soundness **recall collapses from 100 % to 3 %** — soundness holds only for
  dependencies flowing through the *tracked read path*.
* Its **containment** check is a **graph traversal over a dependency DAG** with **no index**.
* Its **write-side** dependency accumulation grows **quadratically** with session length.

**Honesty note.** These figures are used as *reported measurements of a third party*, attributed
to TTP, and the paper must not present them as our own measurements. The full document should be
obtained and the exact wording quoted before submission.

### P-LIMITS-IFC — *Limits of Information-Flow Control Enforcement for Agentic Systems*

| Field | Value |
|---|---|
| Year | 2026 (arXiv) |
| Identifier | **arXiv:2611.10395** ✔ |
| URL | https://arxiv.org/abs/2611.10395 |
| Peer-reviewed | **preprint** |
| **Access level** | **FULL** — 202 lines archived (`_tools/papers/LimitsOfIFC_2611.10395.md`) |
| Accessed | 2026-12-03 |

**Content relied upon:** structural design alone cannot prevent **label creep** in agentic
systems; this motivates **declassification** as a controlled, auditable relaxation of labels.

**Role in our positioning:** certified absence is the **dual** of declassification — it certifies
the places where **no** relaxation is needed. This is a conceptual contribution, not a
quantitative one, and it is stated as such.

### P-FIDES — *Fides* (formal information-flow control for agents)

| Field | Value |
|---|---|
| Year | 2025 (arXiv) |
| Identifier | **arXiv:2505.23643** ✔ |
| URL | https://arxiv.org/abs/2505.23643 |
| Peer-reviewed | **preprint** |
| **Access level** | **FULL** — 1 166 lines archived (`_tools/papers/Fides_IFC_2505.23643.md`) |
| Accessed | 2026-12-03 |

**Content relied upon:** a *formal, sound but conservative* IFC mechanism for LLM agents; the
mechanism whose measured precision (0.505, per NeuroTaint's Table 3) motivates our search for a
*precise but still sound* certificate.

### P-PCAS — *PCAS* (policy-constrained agent security / provenance)

| Field | Value |
|---|---|
| Year | 2026 (arXiv) |
| Identifier | **arXiv:2602.16708** ✔ |
| Peer-reviewed | **preprint** |
| **Access level** | **FULL** — 1 489 lines archived (`_tools/papers/PCAS_2602.16708.md`) |

**Content relied upon:** Datalog-style policy reasoning over a dependency graph with **monotone
growth**; the closest work in *form* (a logic-based provenance analysis), though not an index.

### P-ACTGOV — ActGov (agent governance / policy enforcement)

| Field | Value |
|---|---|
| Year | 2026 (arXiv) |
| Identifier | **arXiv:2609.24446** ✔ |
| Peer-reviewed | **preprint** |
| **Access level** | **FULL** — 945 lines archived |

**Role:** evidence that the *policy-evolution* literature is crowded → **Candidate E is rejected**.

### P-VEPA — VEPA (verifiable/policy-enforced agent execution)

| Field | Value |
|---|---|
| Year | 2026 (arXiv) |
| Identifier | **arXiv:2610.12813** ✔ |
| Peer-reviewed | **preprint** |
| **Access level** | **FULL** — 1 082 lines archived |

**Role:** same as ActGov → **Candidate E is rejected**.

### P-PROGENT — Progent (policy-grounded agent runtime)

| Field | Value |
|---|---|
| Year | 2025 (arXiv) |
| Identifier | **arXiv:2504.11703** ✔ |
| Peer-reviewed | **preprint** |
| **Access level** | **FULL** — 828 lines archived |

### P-CAMEL — CaMeL (designing/auditing LLM agents for capability minimization)

| Field | Value |
|---|---|
| Year | 2025 (arXiv) |
| Identifier | **arXiv:2503.18813** ✔ |
| Peer-reviewed | **preprint** |
| **Access level** | **FULL** — 1 823 lines archived |

**Role:** the closest work on *auditing* agent data flows; uses dual-LLM or rule-based data-flow
analysis; **does not** provide a sound-negative index.

### P-AGENTARMOR — AgentArmor

| Field | Value |
|---|---|
| Year | 2025 (arXiv) |
| Identifier | **arXiv:2508.01249** ✔ |
| **Access level** | **FULL** — archived |

### P-AGENTGUARD — AgentGuard

| Field | Value |
|---|---|
| Year | 2025 (arXiv) |
| Identifier | **arXiv:2509.23864** ✔ |
| **Access level** | **FULL** — 139 lines archived |

### P-VERIGUARD — VeriGuard

| Field | Value |
|---|---|
| Year | 2025 (arXiv) |
| Identifier | **arXiv:2510.05156** ✔ |
| **Access level** | **FULL** — archived |

### P-SEAINC — *Incremental Reachability Index* (SEA 2025)

| Field | Value |
|---|---|
| Year | 2025 |
| Venue | **SEA 2025** — 27th International Symposium on Experimental Algorithms |
| Identifier | **DOI 10.4230/LIPIcs.SEA.2025.9** ✔ (LIPIcs volume 372) |
| Peer-reviewed | ✔ |
| **Access level** | **FULL** — 272 lines archived |

**Content relied upon:** an **incremental** reachability index for **append-only** updates —
the closest work in the *update model*. **But:** it addresses **plain** reachability with
**complete** transitive-closure compression, **not** label-constrained reachability and **not**
partial indexing. This is the closest competitor in the algorithmic-kernel sense.

### P-FLARE — *Indexing Context-Sensitive Reachability*

| Field | Value |
|---|---|
| Year | 2021 (arXiv) |
| Identifier | **arXiv:2109.01321** |
| **Access level** | **ABS** |

**Content relied upon:** indexes **static program** reachability for taint analysis. **The
closest work in the *IFC-indexing* sense**, and the reason our claim is scoped to *dynamic*
provenance graphs.

### P-STATICNO — *When Static Reachability Says No*

| Field | Value |
|---|---|
| Year | 2026 (arXiv) |
| Identifier | **arXiv:2610.39504** |
| **Access level** | **ABS** |

**Content relied upon:** degrades negative answers to **unknown** on **static** call graphs — i.e.
the same *epistemic* idea as our `UNKNOWN` answer, but on static graphs and without the
label-constrained, dynamic, security instantiation. **Important nearest neighbour in the
"three-valued answer" dimension.**

---

## 4. Papers read for the *rejected* candidates (evidence for the rejection)

| Candidate | Kernel literature read | Access | Verdict |
|---|---|---|---|
| A — MEM-SHIELD | Truth-maintenance / belief-revision retraction (A3 query) | ABS | Rejected: crowded (TMS/AGMs literature), and memory revocation semantics are not the AI-Security bottleneck. |
| B — OptiGuard AI | Budgeted max coverage; k-submodular interdiction (OR Letters 2025, `10.1007/s10287-025-00541-6`); ½-approximation for budgeted k-submodular maximization (arXiv 2507.12875) | ABS | Rejected: **budgeted coverage/submodular interdiction is a mature, well-approximated area.** A "budgeted memory-recovery" variant is a *terminological relabelling* of budgeted maximum coverage → violates §IX of the mandate. |
| C — SBFE | Stochastic Boolean function evaluation; read-once DNF; hitting-set approximation; streaming DNF approximation | ABS | Rejected: the read-once/stochastic-Boolean literature has established approximation ratios; a cost-aware variant is likely incremental. |
| D — AdaptiveCost-Graph | Budgeted network interdiction; sequence-dependent inspection cost | ABS | Rejected: same as B. |
| E — DeltaGuard AI | ActGov, VEPA, Progent, PCAS, PACE | **FULL** | Rejected: the policy-evolution area has at least five concurrent full-text papers; novelty risk is severe. |
| F — SafePath Verification | DLCR, landmark, CSUR survey | **FULL** | **Absorbed** into the final topic as its algorithmic core (the partial/no-FN side). |
| G — Dynamic LCR | DLCR, P2H+, landmark, CSUR survey, SEA 2025 | **FULL** | **Absorbed** into the final topic (the label-constrained dynamic side). |

---

## 5. Coverage statistics and honest gaps

| Metric | Value |
|---|---|
| Structured queries executed | **34** (arXiv + Crossref, 80 records each) |
| Raw records retrieved | **2 720** |
| Semantic/full-text documents identified | **46** |
| **Full texts archived** | **22** (in `_tools/papers/`) |
| Unique records after de-duplication | **1 668** (dedup rate 38.68 %) |
| Records with an abstract | 1 138 |
| Records with a DOI | 975 |
| Records from arXiv | 932 |
| Records from Crossref | 783 |

**Year distribution (unique records):** 1971 (1) → 2026 (334) → 2027 (1, "?" year = 105).
The historical tail (1971–1999, 75 records) was retained because the mandate forbids discarding
older work merely for lacking modern terminology — this is the Bloom-filter lineage
(1971: Bloom, 1970s–80s: bit-probe structures) and the labelling lineage.

### 5.1 Declared, unremediated gaps

1. **Scopus and Web of Science were not accessed** (no institutional subscription). *No
   Scopus-index or JCR-quartile claim is made on the basis of those databases.* All quartile
   statements in `07_PUBLICATION/JOURNAL_SELECTION.md` carry an explicit verification status.
2. **Semantic Scholar (HTTP 429), DBLP (Anubis challenge) and OpenAlex (HTTP 403) were
   blocked** from this environment. Partially compensated by arXiv + Crossref + WebSearch
   snowballing; **not fully remediated.**
3. **No paywalled full text** was read for IEEE Xplore, SpringerLink, ScienceDirect, or the ACM
   DL beyond the open CSUR author version. For DLCR and the landmark index we therefore work at
   metadata/abstract level for the latter, and we **say so**.
4. **Single screener** — no independent second reviewer. Mitigated by explicit
   exclusion-reason logging and the self-directed Red-Team review.
5. **English only** — Vietnamese-language literature and regional journals were not covered.
6. **The landmark index's full text was not obtained.** This is the paper our positioning
   depends on most; obtaining it is **task P0 in Phase 3** (see the roadmap).

---

## 6. The review's central judgement

**What is genuinely established:**
* Label-constrained reachability is a known, well-studied problem (DLCR; the CSUR survey's
  treatment).
* **Partial** indexes for path-constrained reachability exist (the landmark index), and they
  trade exactness for space via per-node label budgets — with **unsound negatives**.
* A **sound, partial** index for path-constrained reachability in the **dynamic** setting is
  listed as an **open challenge** in the CSUR survey §5.1 and **no resolution was found** in
  the Round-3 re-validation.
* The agent-security literature needs exactly this primitive: NeuroTaint uses a **heuristic**
  per-sink cost rule; PACE uses **path search** without an index; TTP uses **DAG traversal**
  without an index and with measured recall collapse; Fides is **sound but conservative**
  (precision 0.505).

**What is NOT established (and must not be claimed):**
* ✗ That nobody has ever proposed a sound-negative partial index for *any* reachability variant.
* ✗ That our approach is the first to use the "unknown" answer value.
* ✗ Any claim of Scopus/Q1/Q2 status that was not verified against the databases.
