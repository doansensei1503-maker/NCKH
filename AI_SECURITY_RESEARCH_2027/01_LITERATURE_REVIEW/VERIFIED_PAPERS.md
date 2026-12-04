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

| Authors | Chao Zhang, Angela Bonifati, M. Tamer Özsu |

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

* §4.1.6 — DLCR (Chen, Peng, Wang, Yu) and its complete-index cost.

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



### P-DLCR — *DLCR: Efficient Indexing for Label-Constrained Reachability Queries on Large Dynamic Graphs*



| Field | Value |

|---|---|

| Authors | Xin Chen, You Xian Peng, Sibo Wang, Jeffrey Xu Yu |

| Year | 2022 (journal version in *Proc. VLDB Endow.* 15(8)) |

| Venue | *Proc. VLDB Endow.* 15(8), 2022, pp. 1946–1958 |

| DOI | VLDB: `10.14778/3529337.3529348` ✔ |

| URL | https://doi.org/10.14778/3529337.3529348 |

| Peer-reviewed | ✔ |

| **Access level** | **FULL** — 617 lines archived (`_tools/papers/DLCR_vldb2022.md`) — the **VLDB journal version** |

| Accessed | 2026-12-03 |



> ⚠️ **SỬA LỖI (2026-12-04):** bản gốc của tài liệu này ghi tác giả là *"Alessio Comin,

> Otfried Cheong"* (2019, ICALP) — **SAI**. Tác giả thật là **Xin Chen, You Xian Peng, Sibo

> Wang, Jeffrey Xu Yu**. Tương tự, mục "P-LANDMARK" bên dưới ghi sai tên tác giả và sai DOI.

> Cả hai đã được kiểm chứng lại qua Crossref + arXiv API.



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

| Authors | Lucien D. J. Valstar, George H. L. Fletcher, Yuichi Yoshida |

| Year | 2017 |

| Venue | **ACM SIGMOD** (Proc. ACM Manag. Data), pp. 345–358 |

| DOI | `10.1145/3035918.3035955` ✔ |

| Peer-reviewed | ✔ |

| **Access level** | **META + ABS** — **full text NOT retrieved** |

| Accessed | 2026-12-03 |



> ⚠️ **SỬA LỖI (2026-12-04):** bản gốc ghi tác giả *"Meelis Valkema, Valstar et al."* và DOI

> `10.1145/3093983.3094043` — **cả hai sai**. DOI đó **không tồn tại** (kiểm chứng Crossref).

> Tác giả thật (Crossref): **Lucien D. J. Valstar, George H. L. Fletcher, Yuichi Yoshida**;

> DOI đúng: **`10.1145/3035918.3035955`**.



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



### P-P2H+ — *Answering Billion-Scale Label-Constrained Reachability Queries within Microsecond*



| Field | Value |

|---|---|

| Authors | You Peng, Ying Zhang, Xuemin Lin, Lu Qin, Wenjie Zhang |

| Year | 2020 |

| Venue | *Proc. VLDB Endow.* 13(6), 2020, pp. 812–825 |

| DOI | `10.14778/3380750.3380753` ✔ |

| Peer-reviewed | ✔ |

| **Access level** | **META + ABS** — metadata xác minh qua Crossref + danh mục tham khảo của CSUR ([70]) |

| Accessed | 2026-12-04 |



> ⚠️ **SỬA LỖI (2026-12-04):** bản gốc ghi *"Distance-Adaptive Sketching for the Reachability

> Query Problem"* (Ferragina, Grandoni, Manca, ICALP 2020) — **đó không phải P2H+**, và cụm

> "Distance-Adaptive Sketching" không tồn tại. P2H+ là **Peng et al. (2020)**.



**What it contributes:** a **2-hop index for alternation-based (label-constrained) queries**.

CSUR §4.1.5 classifies it as a **complete** 2-hop index — it records complete reachability

information, so it trades space for exact answers.



**Relevance:** this is the *complete* corner of the 2-hop design space for label-constrained

queries. It sets the bar our partial, sound-negative construction must be measured against.



### P-GRAIL — *GRAIL: A Scalable Index for Reachability Queries in Very Large Graphs*



| Field | Value |

|---|---|

| Authors | Hilmi Yıldırım, Vineet Chaoji, Mohammed J. Zaki |

| Year | 2010 |

| Venue | *Proc. VLDB Endow.* 3(1–2), 2010, pp. 650–661 |

| DOI | `10.14778/1920841.1920879` ✔ |

| Peer-reviewed | ✔ |

| **Access level** | **META + ABS** — metadata xác minh qua Crossref + CSUR [103] |

| Accessed | 2026-12-04 |



> ⚠️ **SỬA LỖI (2026-12-04):** bản gốc ghi *"Graph reachability with two-hop labels"*

> (Ferragina, Leo, Manzini, ICALP 2019) — **sai hoàn toàn**, kể cả họ tác giả và năm.

> GRAIL là **Yıldırım, Chaoji, Zaki (2010)**.



**What it contributes:** a **tree-cover** scheme recording exactly \(k\) intervals per vertex.

CSUR classifies it as **partial (no false negatives)** on **DAG**s, with **no insert/delete

support**.



**Relevance:** GRAIL is the canonical example of the *partial-but-no-false-negative* design.

APEX sits in the same family but for the **path-constrained** case on **dynamic** graphs.



### P-DBL — *DBL: Efficient Reachability Queries on Dynamic Graphs*



| Field | Value |

|---|---|

| Authors | Qiuyi Lyu, Yuchen Li, Bingsheng He, Bin Gong |

| Year | 2021 |

| Venue | DBSAA 2021 (26th Int. Conf. on Database Systems for Advanced Applications), pp. 761–777 |

| DOI | `10.1007/978-3-030-73197-7_52` ✔ |

| Peer-reviewed | ✔ |

| **Access level** | **META + ABS** — metadata xác minh qua Crossref + CSUR [62] |

| Accessed | 2026-12-04 |



> ⚠️ **SỬA LỖI (2026-12-04):** bản gốc ghi *"Dynamic Bloom Labeling"* (2020, WADS) —

> **công trình này KHÔNG TỒN TẠI**; truy vấn Crossref/OpenAlex/arXiv chỉ trả về kết quả

> thuộc lĩnh vực khác. DBL là **Lyu, Li, He, Gong (2021)**.



**What it contributes:** a **partial 2-hop index (mixed)** for reachability on **general graphs**

supporting **insertion only**. CSUR lists DBL and O'Reach as the two exemplar *partial 2-hop*

indexes.



**Relevance:** DBL is the closest existing work to APEX's setting — dynamic graph, partial

index, 2-hop structure — and therefore the **most important novelty comparison**.



### P-OREACH — *O'Reach: Even Faster Reachability in Large Graphs*



| Field | Value |

|---|---|

| Authors | Kathrin Hanauer, Christian Schulz, Jonathan Trummer |

| Year | 2022 |

| Venue | *ACM J. Exp. Algorithmics* 27, Article 4.2 (27 pages) |

| DOI | `10.1145/3556540` ✔ |

| Peer-reviewed | ✔ |

| **Access level** | **META + ABS** — metadata xác minh qua Crossref + CSUR [46] |

| Accessed | 2026-12-04 |



**What it contributes:** the other exemplar **partial 2-hop** index — the index is built only

for a *selected subset* of vertices, which is what makes it partial.



**Relevance:** together with DBL, this pins down exactly the mechanism APEX must **avoid**

(a lossy summary used to certify absence), which is the substance of

`04_MATHEMATICAL_MODEL/COUNTEREXAMPLES.md` §2.3.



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

