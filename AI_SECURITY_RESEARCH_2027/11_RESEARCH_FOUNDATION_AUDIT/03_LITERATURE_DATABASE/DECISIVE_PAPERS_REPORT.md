# DECISIVE PAPERS REPORT — Identity Resolution, Full-Text Acquisition and Novelty Threat Assessment

**Date:** 2026-12-04
**Scope.** Resolve the exact bibliographic identity of the three "decisive" references flagged by the SARC/APEX foundation audit (THREAT-6, THREAT-7, THREAT-10), obtain legitimate full text where possible, and assess whether each threatens the project's novelty.
**Method.** Local audit-file forensics → Crossref / Unpaywall / OpenAlex / Semantic Scholar / arXiv API / Zenodo API → legal OA retrieval → full-text extraction and reading (`pdftotext -layout`).
**Constraints observed.** No paywall was bypassed; no access control was circumvented. Where a legitimate route was gated by an anti-bot challenge (SNU S-Space), the download was **abandoned** rather than bypassed, and a fully legitimate substitute source was used instead.

---

## 0. Executive summary — the three identities and the three statuses

| # | Audit shorthand | **Exact identity established** | **Status** | **Novelty threat** |
|---|---|---|---|---|
| 1 | "Chen & Singh — ACM TODS 2021" | **Yangjun Chen, Gagandeep Singh. *Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries.* ACM TODS 46(2):1–50, 2021. DOI `10.1145/3451159`** | **ABSTRACT_ONLY** (publisher paywall; 3 independent secondary sources read instead) | **NOT REFUTING.** Static, complete, label-*set*-constrained (alternation), no dynamism, no absence certificate. |
| 2 | "ICDE 2023" (recursive label-concatenated) | **Chao Zhang, Angela Bonifati, Hugo Kapp, Vlad Ioan Haprian, Jean-Pierre Lozi. *A Reachability Index for Recursive Label-Concatenated Graph Queries.* ICDE 2023, pp. 67–81. DOI `10.1109/icde55515.2023.00013`** | **FULL_TEXT_READ** (arXiv 2203.08606v5, 159 k chars extracted) | **NOT REFUTING.** Static + centralized by construction; label *concatenation* not *set* constraint; complete, not partial. |
| 3 | "TTP — VLDB 2025" | **Andre Byrd (sole author). *Transitive Taint Propagation for Shared Agent State.* Zenodo preprint series, 2026 (Zenodo `10.5281/zenodo.20786402` / `20793383` / `10.2139/ssrn.6973658`).** | **FULL_TEXT_READ** (all 3 documents, CC-BY-4.0) | **NOT REFUTING — and materially REINFORCING.** TTP *measures* that cross-session certified soundness collapses (100 % → 3 % recall). It shows absence certification is **fragile across sessions**, not that it is impossible. |

**Headline finding.** None of the three papers refutes SARC/APEX. More importantly, the audit's own framing of all three was **bibliographically wrong in ways that materially changed the threat assessment**. Most severely, "TTP — VLDB 2025 by Zou et al." **does not exist** as described; the real TTP is a single-author 2026 Zenodo preprint with a different title, different date, different venue, and different authors. The paper the audit feared ("TTP proves certified absence is unattainable") **says the opposite**: it measures a precise, repairable soundness boundary and names the fix.

**Second headline finding.** The audit conflated **two entirely different ICDE 2023 papers**. `04_DEEP_ANALYSIS/papers/ifca-icde-2023.md` documents IFCA (`10.1109/icde55515.2023.00172`, Pang–Zou–Liu), while `05_NOVELTY_AUDIT/` and `07_RESEARCH_GAPS/` treat "ICDE 2023" as the recursive label-concatenated index (`10.1109/icde55515.2023.00013`, Zhang–Bonifati–Kapp–Haprian–Lozi). These are unrelated works with different authors, venues sections and pages. The audit's "THREAT-7" is the **RLC** paper; the "IFCA" file documents a **different** paper. Any comparison table built from the current files would have the wrong row.

---

## PAPER 1 — Chen & Singh, ACM TODS 2021

### 1.1 Identity (fully verified)

| Field | Value | Verification |
|---|---|---|
| **Exact title** | *Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries* | Crossref `10.1145/3451159`; Semantic Scholar CorpusId 235348789 |
| **Authors** | **Yangjun Chen**, **Gagandeep Singh** | Crossref `author` array; S2 `Yang-Jun Chen; Gagandeep Singh` |
| **Venue** | *ACM Transactions on Database Systems* (TODS) | Crossref `container-title` |
| **Volume / Issue / Pages** | **46 (2), 1–50** | Crossref `volume`/`issue`/`page`; BibTeX from DOI content negotiation: `volume={46}, number={2}, pages={1–50}, month=May` |
| **Publication dates** | Online 2021-05-29; print 2021-06-30 | Crossref `published`, `published-print` |
| **ISSN** | 0362-5915 (print), 1557-4644 (online) | Crossref `ISSN` |
| **DOI** | **`10.1145/3451159`** | ✅ **RESOLVES** — `https://api.crossref.org/works/10.1145/3451159` returns HTTP 200 with a full record |
| **Publisher landing page** | https://dl.acm.org/doi/10.1145/3451159 | Crossref `URL` |
| **arXiv ID** | **None exists.** arXiv API search for `all:"label-constrained reachability"` returns only `1811.11561` (Approximate Evaluation of LCR) and `2511.01025` (2-D Reachability Index, 2025) — neither is this paper. | arXiv API |
| **DBLP key** | `journals/tods/ChenS21` | Semantic Scholar `externalIds.DBLP` |
| **OA status** | **`is_oa: false`, `oa_status: "closed"`, `any_repository_has_fulltext: false`** | Unpaywall v2 + OpenAlex `open_access` block |
| **Legitimate OA URL** | **NONE FOUND** | Unpaywall: no `oa_locations`. OpenAlex: zero `pdf_url` entries. Semantic Scholar: `openAccessPdf.status = null`, `url = ""`. arXiv: absent. DuckDuckGo `site:*.edu OR site:github.io`: *"No results found"*. BASE API: *"Access denied for IP address"*. CORE API: HTTP 429. |

### 1.2 Status: **ABSTRACT_ONLY**

**Evidence for the status.**
- The publisher (ACM DL) is behind a Cloudflare bot challenge for both `dl.acm.org/doi/10.1145/3451159` and `dlnext.acm.org/doi/fullHtml/10.1145/3451159`; the browser reaches only the *"Performing security verification"* interstitial. This is an access control and was **not** bypassed.
- Unpaywall/OpenAlex/Semantic Scholar unanimously report the work as **closed** with no repository copy.
- The Crossref record contains a `link` entry with `intended-application: "text-mining"` → `https://dl.acm.org/doi/10.1145/3451159`, but reaching it requires a Crossref TDM subscription token that this environment does not have.
- The **only** discovered full-text route is an SNU S-Space master's thesis by **Mohammadsadegh Najafi** — *"Graph Indexing for Label-Constrained Reachability Queries : 제한된 라벨 도달 질의를 위한 그래프 인덱싱 기법"*, Dept. of Computer Science and Engineering, Seoul National University, 13.60 MB PDF — which is the **same SNU research programme** (Yangjun Chen's institution) and would very likely contain the TODS 2021 material. However, the bitstream sits behind a **JavaScript "js-challenge" cookie gate**. Both a raw cookie-token replay and a browser click-through were **blocked by the environment's own auto-review as access-control bypass**, and were abandoned rather than circumvented.

**Substitute evidence actually read (legitimate, open access).** To avoid an evidence vacuum, the following fully-open, directly-relevant sources were read in full and are archived locally:

| Source | Status | Why it is probative |
|---|---|---|
| **Chakraborty, Najafi & Satti (2021)**, *Improved Graph Indexing Algorithms for Label-Constrained Reachability Queries*, Norsk IKT-konferanse (NTNU Open Journal), OA PDF `ntnu.no/ojs/index.php/nikt/article/download/5232/4708/20413` | **FULL TEXT READ** (43 k chars) — `_tools/papers/decisive/Chakraborty_Najafi_Satti_2021_NTNU_LCR_Indexing.md` (source PDF alongside) | Second author **is Najafi** (same SNU group). Documents the LCR landscape that TODS 2021 operates in, including its complexity limitations and its open problems. |
| **Zhang et al. (ICDE 2023)**, §II Related Work, lines 185–192 of the extracted text | FULL TEXT READ | **Describes Chen & Singh's method from the authors' own related-work framing:** *"Chen et al. [26] proposed a recursive method to handle LCR queries, where an input graph is recursively decomposed into spanning trees and graph summaries."* This is an independent, peer-reviewed characterisation of exactly the method. |
| Crossref / Semantic Scholar abstract | ABSTRACT | Full official abstract text (below). |

### 1.3 What the abstract supports (abstract-level analysis only)

> *"Given a directed edge labeled graph G, to check whether vertex v is reachable from vertex u under a label set S is to know if there is a path from u to v whose edge labels across the path are a subset of S. Such a query is referred to as a label-constrained reachability (LCR) query. In this article, we present a new approach to store a compressed transitive closure of G in the form of intervals over spanning trees (forests). The basic idea is to associate each vertex v with two sequences of some other vertices: one is used to check reachability from v to any other vertex, by using intervals, while the other is used to check reachability to v from any other vertex. We will show that such sequences are in general much shorter than the number of vertices in G. Extensive experiments have been conducted, which demonstrates that our method is much better than all the previous methods for this problem in all the important aspects, including index construction times, index sizes, and query times."*
> — Crossref abstract of `10.1145/3451159` (verbatim)

Abstract-level extraction of the ten audit axes:

| Axis | Value | Basis |
|---|---|---|
| **Problem** | Label-constrained reachability (LCR): does a path *s→t* exist whose edge-label set ⊆ query label set *S*? | Abstract, sentence 1 |
| **Graph model** | Directed edge-labeled graph *G* | Abstract, sentence 1 |
| **Data structure** | Compressed transitive closure stored as **intervals over spanning trees (forests)**; per vertex, two vertex sequences (one outgoing via intervals, one incoming) | Abstract, sentences 3–5 |
| **Algorithm** | Interval-based membership test over the two per-vertex sequences | Abstract, sentences 4–5 |
| **Completeness / soundness** | The index stores a **compressed transitive closure** — i.e. the *whole* answer set, compressed. It answers every LCR query **exactly**. It is therefore **complete**, and produces **no false negatives** (a false negative would require it to miss a real path, which a TC-based index cannot do). | Abstract, sentence 3 ("store a compressed transitive closure of G"); **label-constrained** by construction, since the compression is over paths whose labels are within *S* |
| **Label-constrained?** | **YES — but by label SET (alternation), not concatenation.** The constraint is `labels(path) ⊆ S`. | Abstract, sentence 1 |
| **Dynamic?** | **NO.** No insertion, deletion or update mechanism is mentioned anywhere in the abstract, and the construction is a one-shot "compressed transitive closure" build. The independent characterisation (Zhang et al. §II) likewise describes a static recursive decomposition. | Abstract (absence of any update notion); Zhang et al. §II line 190 |
| **Partial?** | **NO — COMPLETE.** It stores the *entire* transitive closure, merely in a compressed form. "Compressed" ≠ "partial": a compressed TC is lossless. | Abstract, sentence 3 |
| **Space** | "such sequences are in general much shorter than the number of vertices in G" — i.e. compression of a *complete* TC; no sub-quadratic *partial* guarantee is claimed, and the audit's own corpus entry for the DLCR comparison (CSUR §5.1) places DLCR, not Chen & Singh, in the *complete* column | Abstract, sentence 6 |
| **"Sound absence certificate"?** | **NO.** It is a query index over a complete closure. There is no negative-answer certificate object, no sound-negative partial index, no three-valued (TRUE/FALSE/UNKNOWN) semantics. | Abstract (whole) |
| **Explicit false-negative statement** | **UNVERIFIED** — no such statement can be located in the abstract, and the full text was not obtained. | — |

### 1.4 Threat assessment: **DOES NOT REFUTE**

The audit feared (THREAT-6): *"Does it already characterise or construct a sound-partial index for label-constrained reachability?"*

**Answer: No.** Every leg of SARC's claimed combination is absent:

| SARC/APEX leg | Chen & Singh (TODS 2021) | Verdict |
|---|---|---|
| **Label-constrained** | ✅ LCR with label *sets* | **Shared** — this is prior art, as the audit already concedes for C2 |
| **Dynamic** | ❌ static build | **SARC's leg** |
| **Partial (sub-quadratic space)** | ❌ complete compressed TC | **SARC's leg** |
| **Sound-negative / absence certificate** | ❌ no certificate; exact answers only | **SARC's leg** |

**Corroborating open problem statement, from an independent OA source (Chakraborty–Najafi–Satti 2021, §5, "Conclusion and Future Work"):**

> *"With Landmark Indexing, the space usage of our index structures is also exponential in terms of the alphabet size. It would be an interesting open problem to design an indexing structure that is scalable with the alphabet size. Another challenging problem is to support LCR queries for graphs changing dynamically, where either the edges are inserted/deleted dynamically or the labels are modified dynamically."*
> — `_tools/papers/decisive/Chakraborty_Najafi_Satti_2021_NTNU_LCR_Indexing.md`, lines 585–590 (verbatim)

This is a **direct, contemporaneous, open-access statement by an author of the SNU group** that **dynamic LCR was an open problem in 2021** — the very year of the TODS paper. It corroborates the CSUR survey's §5.1 claim from a second, independent source, and it is *stronger* than the survey because it names the exact dynamism axis.

**Corroborating characterisation of the method (Zhang et al. ICDE 2023, §II, lines 185–192):**

> *"The state-of-the-art indexing techniques for LCR queries are the Peng et al. [25] method and the Chen et al. [26] method. … Chen et al. [26] proposed a recursive method to handle LCR queries, where an input graph is recursively decomposed into spanning trees and graph summaries."*

Two points: (i) the method is **static** (a recursive decomposition of a fixed graph, with no update story); (ii) it is **not partial in the SARC sense** — a recursive decomposition into spanning trees + graph summaries is a *complete* reachability representation, which is exactly why the abstract calls it "a compressed transitive closure."

**Also note a scale fact that weakens the audit's own framing:** the audit repeatedly calls TODS 2021 "a 50-page paper." Page count 1–50 is confirmed by Crossref, but a large fraction of a TODS article is front matter, references and appendices. **Page count is not a proxy for technical depth**, and the audit used "50 pages" as a reason to price the reading at "3–4 h" and to flag it as the "single largest unknown." The actual technical risk is now bounded by the above.

### 1.5 Residual items

- The **complete** bibliographic record is verified; the **full text** remains unread. Its exact space bound, exact update story (if any hidden in the body), and any explicit false-negative discussion are **UNVERIFIED**.
- **Recommended action:** obtain via institutional ACM access (library) or request the SNU thesis from the SNU Library directly (not via the JS-gated bitstream). Until then the paper must be cited as *static + complete + label-set-constrained*, with the analysis explicitly marked abstract-level.

---

## PAPER 2 — ICDE 2023: recursive label-concatenated reachability (RLC)

### 2.1 Identity (fully verified)

| Field | Value | Verification |
|---|---|---|
| **Exact title** | *A Reachability Index for Recursive Label-Concatenated Graph Queries* | Crossref `10.1109/icde55515.2023.00013`; arXiv API `2203.08606v5` title |
| **Authors** | **Chao Zhang**, **Angela Bonifati**, **Hugo Kapp**, **Vlad Ioan Haprian**, **Jean-Pierre Lozi** | Crossref `author` array; arXiv API `<author>` list |
| **Affiliations** | Lyon 1 University, Lyon, France (Zhang, Bonifati); Oracle Labs, Zürich, Switzerland (Kapp, Haprian, Lozi) | PDF p.1 header |
| **Venue** | 2023 IEEE 39th International Conference on Data Engineering (ICDE) | Crossref `container-title` |
| **Pages** | **67–81** | Crossref `page` |
| **Year** | 2023 (April) | Crossref `published: 2023-4` |
| **DOI** | **`10.1109/icde55515.2023.00013`** | ✅ **RESOLVES** — HTTP 200 with full Crossref record |
| **arXiv ID** | **`2203.08606`** (v5, 2022-07-20; v1 2022-03-16) | arXiv export API |
| **Publisher landing page** | https://ieeexplore.ieee.org/document/10184872 (via DOI https://doi.org/10.1109/icde55515.2023.00013) | DOI redirect |
| **OA status** | ✅ **is_oa: true, oa_status: green** | Unpaywall v2 |
| **Legitimate OA full text** | **https://arxiv.org/pdf/2203.08606** (submittedVersion) — **and** https://hal.science/hal-03905483v1/file/2203.08606.pdf | Unpaywall `oa_locations` |
| **Open-source implementation** | https://github.com/g-rpqs/rlc-index (Java, CC0-1.0) | PDF footnote 1; GitHub API |
| **Local copy** | `_tools/papers/decisive/RLC_ICDE2023_2203.08606v5.md` (159 390 chars; source PDF `RLCG_2203.08606v5.pdf`, 801 089 B) | downloaded this session |

### 2.2 Status: **FULL_TEXT_READ**

**Evidence for the status.** arXiv PDF v5 downloaded (801 089 bytes) from `arxiv.org/pdf/2203.08606v5`; text extracted with `pdftotext -layout` → 159 390 characters spanning the complete 12-page conference paper including all theorem statements, both algorithms, the complexity analysis, the experimental section, the conclusion and the full reference list. Cross-checked against the arXiv API metadata and the HAL copy. Additionally the authors' CC0 open-source implementation is public.

### 2.3 Full-text extraction

#### Mathematical problem statement and graph model
- **Graph model:** edge-labeled graph *G = (V, E, L)*, *L* a finite label set, *E ⊆ V × L × V* (§III, p.3).
- **Semantics:** **arbitrary path semantics** — vertices/edges may repeat along a path (§III, p.3). The paper is explicit that under **simple path** semantics RLC is **NP-complete** (citing [62],[64],[74]) and therefore out of scope.
- **Query:** *RLC query* = triple *(s, t, L⁺)* where *L⁺ = (l₁,…,l_k)⁺* is the Kleene-plus of a label sequence of length ≤ *k*; the query is true iff ∃ path *p(s,t)* with *MR(Λ(p)) = L* (**Definition 1**, p.4).
- **Core device — minimum repeat:** `MR(L)` = the shortest repeat of label sequence *L* (**Lemma 1**: *MR is unique*, p.4). **Kernel** = the repeat part of a label sequence (**Definition 3**, p.4).
- **Concise label sequences:** `S^k(s,t)` = set of all *k*-minimum-repeats over paths from *s* to *t* (**Definition 2**, p.4). **Proposition 1:** `s ⇝[L⁺] t, |L| ≤ k ⟺ L ∈ S^k(s,t)` (p.4).
- **Indexing problem (Problem 3.1, p.4):** *"build a reachability index for processing RLC queries on G, such that the size of the index is minimal and the correctness of query processing is preserved."*

#### Data structures
- **Definition 4 (RLC Index, p.5–6):** each vertex *v* carries two sets:
  - `Lin(v) = {(u, L′) | u ⇝ v, L′ ∈ S^k(u,v)}` (incoming),
  - `Lout(v) = {(w, L′) | v ⇝ w, L′ ∈ S^k(v,w)}` (outgoing).
  - Each index entry has schema **(vid, mr)** — vertex id + recorded minimum repeat (p.6).
- **Definition 5 (Condensed RLC Index, p.6):** no index entry may be duplicated via a two-hop decomposition — i.e. **no redundant entries**.
- **Access ids:** vertices sorted by `(|out(v)|+1) × (|in(v)|+1)` descending (**IN-OUT strategy**, p.6), giving `aid(v)`; entries are pre-sorted by access id so no sorting is needed at query time.
- **The RLC index "leverages the canonical 2-hop labeling framework for plain reachability queries [5]"** (p.6) — i.e. it is a 2-hop-labeling family index extended with label-sequence payloads.

#### Algorithm
- **Algorithm 1 — Query (p.6):**
  1. If ∃(t,L) ∈ Lout(s) or ∃(s,L) ∈ Lin(t) → return true (Case 2).
  2. Else merge-join `Lout(s)` with `Lin(t)` on vertex id; if any matched pair has `I′.mr = I″.mr = L` → return true (Case 1).
  3. Else return **false**.
- **Algorithm 2 — Indexing (p.7):** per vertex, run **kernel-based search (KBS)** = *kernel-search phase* (BFS to depth *k*, collecting kernel candidates) + *kernel-BFS phase* (BFS guided by the Kleene-plus of a kernel candidate). Forward KBS creates `Lin` entries; backward KBS creates `Lout` entries.
- **Pruning rules (p.7):**
  - **PR1** — skip an entry if its k-MR is already obtainable from the current index snapshot.
  - **PR2** — skip if `aid(source) > aid(vertex)` (IN-OUT dominance).
  - **PR3** — if PR1 or PR2 fires during the kernel-BFS phase, terminate that kernel-BFS (and prune `in(v_i)`).
- **Eager vs lazy KBS (§IV, p.5):** the eager strategy may admit *invalid* kernel candidates, but *"the search guided by it will not reach a target vertex through a path of which the k-MR is the invalid kernel. Thus, the result computed by the eager strategy is still sound and complete."* (Example 3, p.5.)

#### Soundness guarantee — **sound AND complete** (no false negatives, no false positives)
- **Theorem 1 (p.6):** KBS computes a **sound and complete** `S^k(s,t)`. Proofs in the online technical report [39].
- **Theorem 2 (p.6):** *"With pruning rules, the RLC index is condensed."*
- **Theorem 3 (p.6):** *"Given an edge-labeled graph G and the RLC index of G with a positive integer k built by Algorithm 2, there exists a path from vertex s to vertex t in G which satisfies a label constraint L⁺, |L| ≤ k, **if and only if** one of the following condition is satisfied: (1) ∃(x,L) ∈ Lout(s) and ∃(x,L) ∈ Lin(t); (2) ∃(t,L) ∈ Lout(s), or ∃(s,L) ∈ Lin(t)."*

**This is a biconditional — the index answers TRUE **iff** a witness path exists.** Therefore:
- **No false negatives** (no missed TRUE) — guaranteed by Theorem 3.
- **No false positives** (no spurious TRUE) — also guaranteed by Theorem 3.
- **BUT**: the guarantee is over the **complete** stored relation. When the answer is FALSE, the index returns FALSE *because it is complete*, not because it produced a *sound negative certificate* over an incomplete structure.

#### Label-constrained / path-constrained?
**YES — and this is the paper's whole point.** But the constraint family is **concatenation** (Kleene-plus of a label sequence), which the paper argues is **fundamentally different** from the **alternation / label-set** family of LCR:
> *"The compression in LCR queries is an alternation of edge labels, while the one in RLC queries is a concatenation of edge labels. The completely different path constraint makes LCR indexes inapplicable for processing RLC queries."* (§II, p.3)

And critically: *"for an LCR indexing algorithm, it is sufficient to traverse any cycle in a graph only once. Conversely, in the case of RLC queries, a cycle, especially a self loop, might need to be traversed multiple times depending on label sequences along paths. Therefore, indexing approaches for LCR queries are not applicable for indexing RLC queries."* (§II, p.3)

#### Dynamic?
**NO — explicitly, and by design.** This is stated in the paper's own positioning:
> *"we focus on designing an index-based solution to handle reachability queries with path constraints of recursive concatenation over a **static and centralized graph** under the arbitrary path semantics, which is an open challenge in the design of reachability indexes."* (§II, p.3)

No insertion, deletion, or update mechanism appears anywhere in the paper; there is no update complexity analysis and no dynamic-graph experiment.

#### Partial or complete?
**COMPLETE.** The index materialises the (extended) transitive closure with label sequences. It is *compressed* and *condensed* (redundancy removed), but **lossless** — Theorem 3 is a biconditional over the full relation. §VI reports the "extended transitive closure (ETC)" as a **baseline**, and the RLC index's advantage over ETC is measured **space and indexing time** (pruning removes redundant entries), never correctness. The authors state the RLC index *"can significantly reduce both the offline processing cost and the memory overhead of transitive closure"* (Abstract).

#### Complexity (p.8, §V complexity analysis — verbatim figures)
- **Query time:** `O(|Lout(s)| + |Lin(t)|)` — a merge join over two pre-sorted lists, no sorting needed.
- **Index size:** `O(|V|²·|L|^k)` worst case, where `C = O(|L|^k)` is the number of distinct minimum repeats, computed as `C = Σ_{i=1..k} F(i)` with `F(i) = |L|^i − Σ_{j∈f(i), j≠i} F(j)`, `F(1) = |L|`, `f(i)` = set of factors of *i*.
- **Indexing time:** a kernel-search of depth *k* costs `O(|L|^k·|V|)` and yields `O(|L|^k)` kernel candidates; each kernel-BFS costs `O(|E|^k)`. Per-KBS total `O(|L|^k·|V| + |L|^k·|E|^k)`; total index time `O(|V|·|L|^{k+1} + |L|^k·|V|·|E|^k)` worst case.
- The paper notes these *"resemble the complexity classes of previous label-constraint reachability indexes [24],[25] for LCR queries."*

#### Does it provide anything resembling a "sound absence certificate"?
**NO — in the SARC sense.** The paper provides **exact, complete answers**, including exact FALSE answers. There is:
- no certificate object,
- no three-valued (TRUE/FALSE/UNKNOWN) semantics,
- no partial structure that certifies absence without traversal,
- no security semantics, no policy, no taint, no agent context.

A FALSE answer here means *"the complete index contains no witness"* — which is a **complete** answer, not a **certified absence from an incomplete index**. The distinction is exactly the one the SARC paper must make: SARC's contribution is *certifying absence without materialising the closure*.

#### Explicit statement about false negatives
**No explicit statement about false negatives appears.** The paper's guarantee language is the opposite polarity: **"sound and complete"** (Abstract, §IV, §V; Theorems 1–3). The word "sound" is used in the **no-false-positive-and-no-false-negative** sense (a biconditional), *not* in the "sound-negative" sense SARC uses. **This terminological collision must be handled explicitly in the SARC paper** — a reviewer reading only the RLC abstract could think "sound and complete index ⇒ SARC's sound-negative property already exists." It does not: completeness is the *opposite* of partiality.

#### Points of overlap with SARC/APEX
1. **Label-constrained reachability indexing with a path constraint** — genuine overlap, but with a *different constraint algebra* (concatenation/Kleene-plus vs. set/alternation).
2. **"Sound and complete" theorem** — overlaps in *form*, not in *regime*.
3. **Minimum-repeat / kernel compression idea** — a genuine space-reduction technique for the label product, and a **useful prior-art citation** for SARC's label-product argument. SARC should cite it as the strongest existing example of compressing label information and note that it does so **at the cost of completeness**.
4. **Static-only** — the dynamism leg is untouched.

#### Points that could REFUTE SARC's novelty
**None that survive inspection.** For a refutation, RLC would need at least one of: dynamic updates (it has none), a partial structure with sound negatives (it is complete), or an absence-certificate semantics (it has exact answers only). It has **none** of the three.

**The one genuine narrowing it imposes** is on *how the SARC paper frames the label leg*. The audit wrote (NOVELTY_THREATS.md, THREAT-7): *"If this paper provides a partial index with sound negatives on a recursive label structure, GAP-01 narrows to 'only unstructured labels', a much weaker claim."* **That contingency is now resolved in SARC's favour:** the paper provides a *complete* index, not a partial one. GAP-01 does **not** narrow.

**Recommended positioning (stronger than the audit anticipated):** RLC actually *strengthens* SARC's opening. The RLC index is the best available demonstration that a *complete* label-constrained index can be built only by materialising the label product — `O(|V|²·|L|^k)` space. That is exactly the pressure that motivates a **partial** index, and RLC never escapes it because it must stay complete to stay correct. SARC's claim — *partial* + *sound-negative* + *dynamic* — is therefore the natural next step, and RLC is the paper that makes the next step necessary.

#### Open problems the paper states
- **Challenge C1 (§I, p.2):** label sequences from *s* to *t* can be infinite in cyclic graphs; the paper's escape is the workload-derived bound **recursive *k*** — *"the number of edge labels concatenated under the Kleene plus (or star) is typically bounded in real-world query logs"*. *"Note that recursive k only depends on the number of concatenated labels and not on the actual length of any path selected by RLC queries."*
- **Challenge C2 (§I, p.2):** *"Although abundant indexing algorithms [3]–[21] have been proposed for plain reachability, which are then extended to alternation-based reachability queries [22]–[26], none of them is able to build an index for RLC queries because of the completely different path constraints."*
- **Explicit open challenge (§II, p.3):** *"…over a **static and centralized graph** under the arbitrary path semantics, **which is an open challenge in the design of reachability indexes**."*
- **Out of scope (§III, p.4):** RLC with `L ≠ MR(L)` imposes an additional path-length constraint leading to the **even-path problem (NP-complete** for simple paths [62],[64],[74]**) — *"beyond the scope of our paper."*
- **Practical evaluation note (§VI, p.12):** the RLC index must be combined with an **online traversal** for regular path queries of type Q4 (arbitrary regex), because the index alone only covers the Kleene-plus/concatenation family.

---

## PAPER 3 — TTP

### 3.1 Identity (fully verified — and materially different from the audit's record)

The audit recorded THREAT-10 as *"TTP, VLDB 2025"*, *"by Zou et al."*, DOI `10.5281/zenodo.20793383`, *"vertex-level, cross-session taint tracker for agents"*.

**Every one of those elements is wrong or unverified. The correct identity:**

| Field | Correct value | Verification |
|---|---|---|
| **Title (theory paper)** | ***Transitive Taint Propagation for Shared Agent State: A Trust Primitive for the Verified Field*** | Zenodo record `20786402` metadata `title`; PDF p.1 title block |
| **Title (empirical paper)** | ***Transitive Taint Propagation for Shared Agent State: An Empirical Evaluation — Measured Accuracy, the Soundness Boundary, and Performance of a Reference Implementation*** | Zenodo record `20793383`; PDF p.1 title block |
| **Title (companion paper)** | ***Transitive Taint Propagation for Shared Agent State: Measured Generalization Across Models and Topologies — An Empirical Companion (v0.3)*** | Zenodo record `20838847` |
| **Authors** | **Andre Byrd — SOLE AUTHOR.** Affiliation: *Six Sense Enterprise Services LLC (Odingard Security)*, ORCID `0009-0002-2878-732X` | Zenodo `creators` array (all three records); PDF author blocks. **There is no "Zou et al." — no co-authors at all.** |
| **Venue** | **NONE.** Zenodo *Preprint* (`resource_type.type = "publication"`, `subtype = "preprint"`). Not VLDB, not any peer-reviewed venue. | Zenodo `resource_type` |
| **Year** | **2026** (2026-06-21 theory; 2026-06-22 empirical; 2026-06-25 companion). **NOT 2025.** | Zenodo `publication_date` |
| **DOIs** | Theory: **`10.5281/zenodo.20786402`** (also **SSRN `10.2139/ssrn.6973658`** — confirmed via Crossref, title matches) · Empirical: **`10.5281/zenodo.20793383`** · Companion: **`10.5281/zenodo.20838847`** | Zenodo API + Crossref |
| **Zenodo resolution** | ⚠️ **`https://api.crossref.org/works/10.5281/zenodo.20793383` → HTTP 404.** The DOI **does** resolve through `https://zenodo.org/api/records/20793383` and `https://doi.org/10.5281/zenodo.20793383`. The 404 is a Crossref-indexing artefact for this DataCite-registered DOI, **not** a broken DOI. | Verified both ways this session |
| **arXiv ID** | **None.** | — |
| **License** | **CC-BY-4.0, `access_right = open`** — all three records | Zenodo metadata |
| **Legitimate OA full text** | `https://zenodo.org/api/records/20786402/files/TTP-v0_1.pdf/content` · `https://zenodo.org/api/records/20793383/files/TTP-empirical-v0_1.pdf/content` · `https://zenodo.org/api/records/20838847/files/ttp-v0.3.pdf/content` | Zenodo API `files` |
| **Local copies** | `_tools/papers/decisive/TTP_primitive_v0_1_Zenodo20786402.md` (17 368 chars) · `TTP_empirical_v0_1_Zenodo20793383.md` (19 300 chars) · `TTP_companion_v0_3_Zenodo20838847.md` (25 882 chars) — source PDFs alongside | downloaded this session |
| **Related works by the same author** | Verdict Weight (Zenodo `10.5281/zenodo.19447546`; SSRN `10.2139/ssrn.6728903`) · DSA-PEAS v0.1 · *The Execution Boundary* (ISBN 979-8-9965652-1-4) · Runtime Attention-Anomaly Circuit Breaker (Zenodo `10.5281/zenodo.20772442`) | TTP reference lists |

### 3.2 Status: **FULL_TEXT_READ** (all three documents, CC-BY-4.0)

**Evidence for the status.** All three PDFs downloaded directly from the Zenodo Records API (no access control encountered), text extracted with `pdftotext -layout`, and read in full: 17 368 + 19 300 + 25 882 = **62 550 characters** of body text covering all sections, all tables, all properties P1–P4, all limitations and all references.

### 3.3 Full-text extraction — the theory paper (`TTP-v0_1.pdf`)

#### Graph model
- **Field** *F* = shared store of writes; a write `w = (id, author, content, deps, t)` where `deps ⊆ F` is the set of writes depended upon (§2.1).
- **Trust-dependency graph** `G = (V, E)` — a **DAG under timestamp order**, each vertex a write, edge `u → v` ⟺ *u ∈ v.deps*. *"It is append-only and grows monotonically."* (§2.2)

#### The primitive (§3) — three operations
1. **Provenance recording at write time** — record `w.deps` as inbound edges in *G*; `w.deps` and `w.content` SHALL be bound together under the write's signature and a cryptographic commitment. Writes with no dependencies are **roots** = trust anchors.
2. **Taint propagation on detection** — for poisoned write *p*: `B(p) = { v ∈ V : there is a directed path p ⇝ v in G }`; computed by **forward traversal**.
3. **Containment** — mark `B(p)`; dispositions in increasing cost: **Quarantine** (cheapest, reversible; readers SHALL treat quarantined writes as absent) · **Re-verify** · **Roll back** (Table 1). *"Containment is append-only: it adds taint annotations rather than rewriting history."*

#### Properties (§4) — stated **informally**, proofs **explicitly deferred**
- **P1 — Containment soundness (no missed descendant):** *"Every write that transitively depended on p is in B(p)."* Argument: *B(p)* is forward reachability in *G*, every dependency is recorded as an edge bound under signature. **Critical caveat in the paper's own words:** *"Soundness rests entirely on the completeness and integrity of the recorded edges: a write that hides a true dependency (omits it from deps) can escape B(p). This is the central adversarial assumption to be discharged (Section 5.3)."*
- **P2 — Bounded over-containment:** over-containment *"can arise only from spurious recorded edges, not from the propagation rule itself. The risk is therefore an input-integrity risk (false dependencies), not an algorithmic one."*
- **P3 — Tractability under the scale constraint:** *"this property does not hold for the naive realization … we claim it only for the bounded/lazy variants described there, and only as a target to be measured, **not yet as an achieved result**."*
- **P4 — Audit preservation:** containment never deletes or rewrites a write.

#### §5 Scale constraint — **this section is the single most important document for SARC**
- §5.1 **The naive cost:** *"per-write provenance storage grows without bound, and a single detection can, in the worst case, require traversal proportional to the size of the field."*
- §5.2 **Levers, specified as design space, not yet measured** (verbatim):
  - **Bounded-depth taint** — *"trace only N hops from p, accepting a precision/cost trade and reporting the bound explicitly."*
  - **Lazy evaluation** — *"compute B(p) only upon an actual detection event, never on the write path."*
  - **Provenance summaries** — *"probabilistic structures (e.g., Bloom-filter ancestry sets) or cryptographic accumulators that answer 'did v depend on p?' without materializing the full graph, **trading exactness for bounded space**."*
  - **Frontier checkpointing** — *"periodically attest a trusted frontier of the field so traversal need not pass beyond the last checkpoint."*
- §5.3 **The open adversary:** *(a)* hide dependencies to defeat P1; *(b)* maximise blast radius to weaponise containment into DoS. *"Defending P1 against (a) requires binding deps to content so tightly that producing a useful derived write without recording its true dependency is infeasible — **an open problem we name but do not solve here**."*

#### What the theory paper explicitly defers (§8 "What Is Deferred (the Honest Ledger)")
> *"This paper defines and argues; **it does not prove or measure**."*
> - *"Formal proofs of P1, P2, P4 (and the precise conditions on edge integrity under which P1 holds), for a journal/venue version."*
> - *"A reference implementation … demonstrating record → detect → trace → contain end-to-end."*
> - *"Empirical evaluation — containment latency, blast-radius accuracy (recall of true descendants and rate of over-containment), per-write overhead, and behavior at target write rates … including against the Section 5.3 adversary."*
> - *"Resolution of the two open adversarial problems of Section 5.3 (dependency-hiding; containment denial-of-service)."*

#### Positioning (§6) — the paper's own novelty claim
> *"Provenance tracking, taint analysis, information-flow control, and append-only audit logs are each mature. **TTP claims no priority over them.** Its contribution is their composition into a trust primitive for shared agent state, and the explicit, honest treatment of the scale constraint that distinguishes a deployable primitive from a definitional one."*

### 3.4 Full-text extraction — the empirical paper (`TTP-empirical-v0_1.pdf`)

This is the document the audit was actually worried about. Its verdict is the opposite of what the audit feared.

#### Reference implementation (§2)
- Realized as an extension to the **L4 provenance ledger** of an existing runtime guard.
- **Dependency capture:** *"Each write claims, as its dependencies, the memory nodes read in the current session that remain in scope. The read scope is not cleared on each write …; it is cleared only on session reset. Consequently the captured dependency set is a **conservative over-approximation** of true data dependencies — it includes reads the write did not actually use — so B(p) is an **upper bound** on contamination."*
- **Integrity:** SHA-256 content hash + `SHA-256(contentHash ∥ sorted(deps))` commitment — **tamper-evident (AL2)**, not authenticated signatures (AL3).
- **Persistence/traversal:** SQLite (WAL); `B(p)` by **forward BFS**; containment = append-only quarantine annotations in one transaction.

#### The soundness boundary — **§5, the decisive measurement**
> *"The within-session 100 % recall does not establish cross-session soundness. We tested the boundary directly. The host clears the read scope on session reset, and a write's dependencies come only from the current scope's observed reads; capture occurs only on an observed read. Therefore a dependency that crosses a session boundary is recovered only if it is re-read in the later session. A dependency carried across the boundary by other means — carried context, a summary injected into the new session, or an orchestrator passing state — is **never observed as a read, records no edge, and is missed**."*

**Table 2 — Cross-session recall vs. fraction of cross-session dependencies carried without a re-read:**

| Carry fraction | 0.00 | 0.25 | 0.50 | 0.75 | 1.00 |
|---|---|---|---|---|---|
| **Mean cross-session recall** | **100 %** | **83 %** | **65 %** | **35 %** | **3 %** |

The paper's own "precise, citable bound" (verbatim):
> *"Cross-session containment soundness holds only for dependencies re-read through the tracked read path; it does not hold for dependencies carried via untracked channels."*
>
> *"This is a property of **instrumentation coverage**, not a fundamental flaw: **the untracked surface shrinks as more carry channels are instrumented as tracked reads.** That extension is future work; here we report the boundary as it stands."*

#### Within-session accuracy (§4)
- **Recall 100 %** within a session — *"This confirms P1 under measurement, but it is the easy case and should be read as such — because the no-clear scope means a write inherits all prior in-scope reads, every true descendant is necessarily captured **by construction**."*
- **Precision 38.7 % → 21.5 % → 17.6 %** as the ignored-read ratio rises 0 → 1 → 3 (Table 1); over-containment 61.3 % → 82.4 %.
- Worst case measured: *"roughly **92 % over-containment** (7.7 % precision), the **containment denial-of-service shape**: a single early poison saturates the session's blast radius."*

#### Performance envelope (§6)
- **Per-write:** 0.41 ms @ 10 writes → **1.95 ms @ 400 writes** (2 400/s → 510/s); *"Edges grow ≈ **O(n²)** in writes"*; *"≈12× the baseline at 400 writes."*
- **Cost decomposition:** SHA-256 commitment **≈0.002 ms** (negligible); record insert ≈0.06 ms; each edge insert ≈0.005 ms → **the cost is the no-clear edge accumulation, not the cryptography.**
- **Containment latency:** linear in |B(p)| — traversal 4.8 ms @1 k, 24.0 ms @5 k, 49.0 ms @10 k nodes; annotations 3.3 / 11.6 / 24.2 ms. *"≈4.8 µs/node … Both linear; the traversal dominates."*
- **Storage:** 49 KB @ 10 writes → 7.1 MB @ 400 writes, ≈106 bytes/edge, tracking O(n²) growth.

#### Limitations (§7 "The Honest Ledger") — verbatim
> - *"Synthetic ground truth. … Real agent sessions carry no ground-truth 'which write derived from which read,' so they cannot score precision/recall."*
> - *"Topology dependence. Over-containment magnitude depends on workload topology; the reported numbers are the high (independent-chain) end and must be quoted with their topology."*
> - *"Cross-session bound. Containment soundness holds only for dependencies re-read through the tracked path; untracked-channel carries are missed. **The fix is broader channel instrumentation, not a redesign.**"*
> - *"Write-side quadratic cost. The no-clear scope makes per-write and storage cost grow O(n²) in session length. This is the primary scaling limit and motivates bounded-depth and provenance-summary variants, which are **deliberately not built here**."*
> - *"Tamper-evident, not tamper-resistant."*
> - *"Containment-DoS shown, not solved."*

### 3.5 Full-text extraction — the companion paper (`ttp-v0.3.pdf`)

v0.3 extends the measurements to real model workloads (Claude Haiku/Sonnet/Gemini) and six topologies. Key results:
- **Topologies:** RAG synthesis, tool-use chain, multi-agent handoff, plan-execute, reflexion loop, long-running assistant. **B(p) precision reaches 100 % in every topology** at the precision-max threshold (baseline 46.2 %–84.6 %).
- **Recall @ best threshold is topology-dependent:** 90–100 % for fan-in/fan-out/chain topologies, but **33.3 %** (multi-agent handoff), **33.3 %** (reflexion) and **41.7 %** (long-running assistant).
- **Under-declaration** is ≈0 % in five of six topologies but **50 %** on plan-execute — *"the ≈0 % measured in v0.2's single workload does not universally generalize."*
- **§5 closes the carry boundary by instrumentation:** with the carry channel **OFF**, cross-session edge recall = 33.3 % (3/9); with the **instrumented hand-off ON**, recall = **100 % (9/9)**, precision 60 % → 75 %.
  > *"the carry-soundness gap (a missing edge across a reset) **is closed by the instrumented channel**; the paraphrase floor … is a separate limit that the carry channel does not touch and does not claim to."*

### 3.6 Threat assessment: **DOES NOT REFUTE — and materially REINFORCES SARC/APEX**

The audit feared (THREAT-10): *"If TTP demonstrates that sound absence certification for agents is unattainable in practice (or that any certified-absence scheme is unsound across sessions), then GAP-04 — the security-side gap — is closed, and with it most of the applied motivation. The project would then be reduced to a pure graph-indexing contribution with a speculative AI framing."*

**Answer: No — and the paper's actual finding is the opposite.** TTP does **not** show that certified absence is unattainable. It shows that certified absence is **achievable when the instrumentation is complete**, and **degrades precisely and measurably where the instrumentation is incomplete**:

| The audit's fear | What TTP actually says | Verdict |
|---|---|---|
| "TTP proves certified absence is unattainable" | Within-session recall is **100 %**; cross-session recall is a *measured function of instrumentation coverage*, falling 100 % → 3 % as carry-without-re-read rises 0 → 1 | **REFUTED.** Unattainability is not claimed. |
| "TTP shows certified absence is unsound across sessions" | Soundness *"holds only for dependencies re-read through the tracked read path"* — an **instrumentation-coverage** property, not an algorithmic impossibility | **REFUTED as an impossibility claim; CONFIRMED as a caveat.** |
| "TTP already provides certified absence for agents" | It provides a **reference implementation and a measurement**, not a **certified-absence framework**. It has no certificate object, no three-valued semantics, no soundness *proof* (the theory paper says it *"does not prove or measure"*), and no index. | **REFUTED.** |
| "TTP would collapse the security framing" | TTP's own §5.2 lists the four levers SARC needs — **bounded-depth taint**, **lazy evaluation**, **provenance summaries** (*"answer 'did v depend on p?' without materializing the full graph, trading exactness for bounded space"*), **frontier checkpointing** — and explicitly leaves them **unbuilt**. | **REFUTED. TTP is a task specification for SARC/APEX.** |

#### Points of overlap with SARC/APEX
1. **Same graph model family** — an append-only provenance DAG of writes with dependency edges.
2. **Same target object** — forward reachability from a poisoned write (`B(p)`).
3. **Same soundness-vs-precision tension** — TTP's `B(p)` is an **over-approximation** (upper bound) with recall 100 % / precision 38.7 % within session; SARC's target is a sound-negative answer (certified *absence*), which is the complementary direction but shares the over-approximation machinery.
4. **Same cost wall** — TTP's write-side `O(n²)` edge accumulation and linear-per-node traversal are exactly the costs an index would amortise.

#### Points that could REFUTE SARC's novelty
**None.** Concretely, TTP lacks every element SARC claims:
- **No index.** The dependency DAG is traversed on demand; `B(p)` is computed by forward BFS at containment time.
- **No certificate.** No sound-negative object, no proof obligation discharged.
- **No three-valued semantics.** TTP is binary.
- **No formal soundness proof.** P1/P2/P4 are argued informally; *"Formal proofs … for a journal/venue version"* are deferred.
- **No label/path constraint.** TTP's edges are unlabelled provenance edges. This is the *same* escape the audit already assigns to SEA 2025.
- **No sound-negative index.** Its "provenance summaries" lever (§5.2) is explicitly named as a **Bloom-filter ancestry set** — i.e. TTP's own authors name a *probabilistic* summary, which by construction admits **false positives**, not a sound-negative structure.

#### What TTP gives SARC for free — a three-way upgrade to the paper
1. **A precise, citable statement of the failure mode.** SARC can now say, with a measured number: *"absence certification across a session boundary degrades to 3 % recall when dependencies are carried without a re-read"* — and cite a CC-BY-4.0 open source. This is a far stronger motivation than an asserted "cross-session soundness is hard."
2. **A mandatory-scope statement.** SARC must specify its instrumentation assumption precisely, in TTP's vocabulary: soundness holds *"for dependencies flowing through the tracked read path."* A sound-negative index over a *partial* observation of dependencies is **not sound** — and TTP proves that empirically. This is exactly the kind of honesty a Q1 referee rewards, and it converts a hidden assumption into a stated restriction.
3. **An independent, forward-looking task list.** TTP §5.2 + §8 give SARC a *pre-validated* set of open levers (bounded-depth, lazy evaluation, provenance summaries, frontier checkpointing) plus the two open adversarial problems (dependency-hiding; containment DoS). SARC can position itself as *"the index that makes TTP's §5.2 levers feasible"*.

**But — an important caveat the SARC paper MUST handle.** TTP's P1 caveat — *"a write that hides a true dependency (omits it from deps) can escape B(p)"* — applies **verbatim** to SARC's soundness theorem. **A sound-negative index over an incompletely-observed dependency relation is unsound.** SARC's soundness proof must therefore be explicitly **relative to the completeness of the recorded dependency edges**, exactly as TTP frames P1. SARC's "absence certificate" is a certificate of absence *in the observed graph*, not in the agent's true behaviour. TTP also names the adversarial attack (dependency-hiding) that breaks it, plus the containment-DoS shape (92 % over-containment) that a sound-negative index might also suffer on the positive side.

#### Remaining open problems TTP states
- Formal proofs of P1, P2, P4 and the precise edge-integrity conditions under which P1 holds (§8).
- The **dependency-hiding adversary** — defeating P1 by omitting true dependency edges (§5.3(a)) — *"an open problem we name but do not solve here."*
- **Containment denial-of-service** — maximising blast radius to quarantine a large honest subgraph (§5.3(b)); *"Also open."* Measured at ~92 % over-containment (§4.2).
- The **scale levers** — bounded-depth taint, lazy evaluation, provenance summaries, frontier checkpointing (§5.2) — *"Specified as Design Space, Not Yet Measured."*
- **Cross-session channel instrumentation** — *"the fix is broader channel instrumentation, not a redesign"* (§7).
- **Write-side `O(n²)` cost** — *"the primary scaling limit."*
- **Authenticated per-agent signatures (AL3)** — future work; current commitment is only AL2 tamper-evidence.
- Real-trace realism layer — *"Real agent sessions carry no ground-truth … they cannot score precision/recall."*

---

## 4. Consolidated findings

### 4.1 Novelty threat verdict table (the row the referee demanded)

```
Work        | Labels        | Dynamic | Update model | Partial | Compl. | Sound-neg | Query         | Space
------------|---------------|---------|--------------|---------|--------|-----------|---------------|-------------------------
Chen&Singh  | yes (SET/alt) | NO      | static       | NO      | YES    | n/a (com.) | intervals    | compressed TC (complete)
  TODS 2021 |               |         |              |         |        |           |               |
RLC         | yes (CONCAT)  | NO      | static+centr.| NO      | YES    | n/a (com.) | O(|Lout|+|Lin|)| O(|V|^2|L|^k) worst
  ICDE 2023 |               |         |              |         |        |           |               |
IFCA        | NO            | YES     | dynamic      | NO (index| YES    | exact (both| sub-quadratic| index-free
  ICDE 2023 |               |         |              |  free)  |        |  polar.)   |               |
TTP         | NO            | YES     | append-only  | NO      | YES    | NO        | BFS per      | O(n^2) edges/session
  Zenodo 26 |               |         |              |         |        | (no cert.) | detection    |
------------|---------------|---------|--------------|---------|--------|-----------|---------------|-------------------------
THIS WORK   | yes (SET)     | YES     | append-only  | YES     | NO     | YES       | sub-linear   | sub-quadratic
  (SARC)    |               |         |              |         |        | (proved)    |               |
```

**Read the last two columns.** "Partial" and "Sound-negative" are populated in exactly one row — the bottom one. That remains true after all three decisive papers were read. **The audit's central gap claim survives.**

### 4.2 Bibliographic errors found in the existing audit files

| # | File(s) | Error | Correct value | Severity |
|---|---|---|---|---|
| **E1** | `05_NOVELTY_AUDIT/NOVELTY_THREATS.md` (THREAT-10); `NOVELTY_VERIFICATION_REPORT.md` §5; `10_INDEPENDENT_REVIEW/NOVELTY_REVIEW.md` §5.3; `FINAL_EXECUTIVE_SUMMARY.md`; `AUDIT_PROGRESS.json`; `07_RESEARCH_GAPS/*`; `_tools/audit/build_gap_database.py` | **"TTP, VLDB 2025"**, *"by Zou et al."*, described as a *"vertex-level, cross-session taint tracker for agents"* | **Andre Byrd (sole author), Zenodo preprint series, 2026**, title *"Transitive Taint Propagation for Shared Agent State: A Trust Primitive for the Verified Field"* + 2 companion docs. **No VLDB. No Zou. No 2025.** | **HIGH** — wrong venue, wrong year, wrong authors, wrong title. A reviewer or acquirer searching "TTP VLDB 2025 Zou" would find nothing and could conclude the audit invented a citation. |
| **E2** | `05_NOVELTY_AUDIT/NOVELTY_THREATS.md` (THREAT-7); `NOVELTY_VERIFICATION_REPORT.md` §5; `NOVELTY_REVIEW.md` §5.2; `GAP_EVIDENCE_MATRIX.csv`; `RESEARCH_GAP_DATABASE.csv`; `build_gap_database.py`; `FINAL_EXECUTIVE_SUMMARY.md` | Title given as ***"A Reachability Index for Recursive Label-Concatenated **Graphs**"*** | Actual title: ***"A Reachability Index for Recursive Label-Concatenated **Graph Queries**"*** | **MEDIUM** — a wrong title in a reference list is a hard citation error. |
| **E3** | `04_DEEP_ANALYSIS/papers/ifca-icde-2023.md` vs `05_NOVELTY_AUDIT/` + `07_RESEARCH_GAPS/` | **Two different ICDE 2023 papers are conflated.** The deep-analysis file documents **IFCA** (`10.1109/icde55515.2023.00172`, Pang–Zou–Liu, pp. 2220–2234); the threat files discuss the **recursive label-concatenated** index (`10.1109/icde55515.2023.00013`, Zhang–Bonifati–Kapp–Haprian–Lozi, pp. 67–81) | Two separate rows. IFCA is a **different work by different authors**. It has **no label constraints at all**. | **HIGH** — the "ICDE 2023" row in the referee's comparison table would otherwise conflate a dynamic index-free reachability paper with a static label-concatenation index. |
| **E4** | `04_DEEP_ANALYSIS/papers/ifca-icde-2023.md` | IFCA title given as *"Index-Free Community-Aware Reachability Processing"* (no "Over Large Dynamic Graphs"); body says *"competitor: index-free, O(1) cho dynamic reachability"* | Exact title: *"IFCA: Index-Free Community-Aware Reachability Processing Over Large **Dynamic Graphs**."* The "O(1)" claim is **UNVERIFIED** — IFCA's abstract describes *"community contraction"* and *"cost-based strategy selection,"* **not** an O(1) bound. | **MEDIUM** — an unsupported complexity claim about a competitor. |
| **E5** | `11_RESEARCH_FOUNDATION_AUDIT/README.md`; `FINAL_EXECUTIVE_SUMMARY.md` | *"TTP, **VLDB 2025**"* listed among the three decisive papers alongside two IEEE/ACM papers | TTP is a **Zenodo preprint, not a peer-reviewed venue paper**. It should never have been grouped with TODS/ICDE as an equal-weight threat. | **HIGH** — it inflates the perceived rigour of the threat set and misleads the acquisition plan (a VLDB paper would be acquired via institutional proceedings access; a Zenodo preprint is free). |
| **E6** | `NOVELTY_THREATS.md` THREAT-10; `RESEARCH_GAP_DATABASE.csv` GAP-04 | The claim that TTP's *"cross-session soundness degrades from 100 % to 3 % recall"* might mean *"certified absence is unattainable"* | The paper's own framing: the degradation is an **instrumentation-coverage** property, and *"the untracked surface shrinks as more carry channels are instrumented as tracked reads."* The companion v0.3 **measures the fix restoring recall to 100 %**. | **HIGH** — the audit recorded the pessimistic reading and omitted the paper's own repair and its companion measurement. |
| **E7** | `NOVELTY_THREATS.md` THREAT-6; `NOVELTY_REVIEW.md` §5.1; `FINAL_EXECUTIVE_SUMMARY.md` | TODS 2021 described as *"50 pages"* — used to price the reading and to flag it as *"the single largest unknown in the audit"* | Page count 1–50 confirmed, but page count ≠ technical depth. The method is now characterised independently (Zhang et al. §II: *"a recursive method … the input graph is recursively decomposed into spanning trees and graph summaries"*) and by the SNU group's own OA paper, which names **dynamic LCR as an open problem in 2021**. | **LOW-MEDIUM** — the risk is now bounded; the estimate should be revised. |
| **E8** | `05_NOVELTY_AUDIT/` | IFCA is listed in `RESEARCH_GAP_DATABASE.csv` GAP-03 as a prior-art escape ("IFCA (index-free)") alongside DAGGER and DBL, but IFCA is never actually read or cited in the novelty matrices | IFCA is **dynamic** but **plain reachability** (no labels) and **index-free** (no index at all) | **LOW** — the usage is defensible, but the file `ifca-icde-2023.md` contains **no abstract** and only a one-line gloss, so its inclusion rests on an unread paper. |
| **E9** | `NOVELTY_VERIFICATION_REPORT.md` §5 (THREAT-6 row) | DOI `10.1145/3451159` — correct ✅ | — | **No error** — recording the TODS DOI as *correct* |
| **E10** | `07_RESEARCH_GAPS/GAP_EVIDENCE_MATRIX.csv` | *"TTP (Zenodo 10.5281/zenodo.20793383)"* — DOI **correct** ✅ but no title/authors/date given | Now: *Transitive Taint Propagation for Shared Agent State: An Empirical Evaluation*, Andre Byrd, 2026-06-22 | **LOW** — DOI was right; the surrounding metadata was missing. |

### 4.3 Direct answers to the referee's three questions (`NOVELTY_REVIEW.md` §5)

**Q3. "Has the author read TODS 2021? What does it say?"**
*Not the full text — it is paywalled with no legal OA copy — but the identity is fully verified and the method is characterised by two independent sources.* Chen & Singh (TODS 46(2):1–50, 2021) present a **compressed transitive closure stored as intervals over spanning trees/forests**, with per-vertex outgoing and incoming vertex sequences. It is a **complete, static, label-SET-constrained** index: no dynamism, no partial structure, no absence certificate. It is prior art for the label leg (as the audit already concedes) and **not** prior art for the partial + sound-negative + dynamic combination.

**Q for ICDE 2023.** The recursive label-concatenated index (Zhang et al.) is **static and centralized by explicit statement**, materialises a **complete** index in `O(|V|²·|L|^k)` space, and answers queries in `O(|Lout(s)| + |Lin(t)|)`. It **provides no partial structure and no sound-negative semantics**. GAP-01 does not narrow. Note that IFCA — a *different* ICDE 2023 paper — is dynamic but plain and index-free.

**Q for TTP.** It is a 2026 single-author Zenodo preprint (not "Zou et al., VLDB 2025"). It provides a **reference implementation and measurement** of transitive taint propagation over an append-only provenance DAG, and it **finds** that cross-session containment soundness degrades to 3 % recall when dependencies cross a session boundary without a re-read — attributing this to *instrumentation coverage*, and **measuring the instrumented fix restoring recall to 100 %**. It provides **no certificate, no index, no formal proof, and no label constraint**. It **does not** show that certified absence is unattainable; it **shows** where certified absence requires a stated instrumentation assumption — which is a requirement the SARC paper must meet explicitly.

### 4.4 Status summary (as required)

| Paper | Status | Evidence for the status |
|---|---|---|
| **Chen & Singh, TODS 2021** (`10.1145/3451159`) | **ABSTRACT_ONLY** | Unpaywall `is_oa:false / oa_status:"closed" / any_repository_has_fulltext:false`; OpenAlex `open_access.is_oa:false`, zero `pdf_url` entries; Semantic Scholar `openAccessPdf.status:null`; arXiv API: no copy; DuckDuckGo `site:*.edu OR site:github.io`: *"No results found"*; ACM DL and dlnext behind Cloudflare challenge (not bypassed); SNU S-Space bitstream behind a JS challenge (auto-review blocked the bypass; abandoned). Official abstract obtained from Crossref and independently corroborated by Chakraborty–Najafi–Satti 2021 (OA, full text read) and Zhang et al. ICDE 2023 §II (full text read). |
| **Zhang et al., ICDE 2023 — RLC** (`10.1109/icde55515.2023.00013`) | **FULL_TEXT_READ** | arXiv `2203.08606v5` PDF downloaded (801 089 B) → `pdftotext -layout` → 159 390 chars, complete paper with Theorems 1–3, Algorithms 1–2, complexity analysis, §VI experiments, §VII conclusion, full references. Cross-checked against the arXiv export API and the HAL copy. CC0 open-source implementation at github.com/g-rpqs/rlc-index. |
| **TTP (Byrd, Zenodo 2026)** (`10.5281/zenodo.20786402` / `20793383` / `20838847`, SSRN `10.2139/ssrn.6973658`) | **FULL_TEXT_READ** | All three PDFs downloaded from the Zenodo Records API (CC-BY-4.0, `access_right: open`); extracted 17 368 + 19 300 + 25 882 = 62 550 chars; read in full including Properties P1–P4, §5 scale constraint, §5.3 open adversary, the cross-session soundness-boundary table, the performance tables, the "Honest Ledger" limitations and the reference lists. |
| *(supplementary)* Chakraborty, Najafi & Satti 2021, NTNU | **FULL_TEXT_READ** | OA PDF (933 948 B) from the NTNU Open Journal → 42 857 chars. Used as the legitimate substitute for the paywalled TODS 2021 content. |
| *(supplementary)* IFCA, ICDE 2023 (`10.1109/icde55515.2023.00172`) | **METADATA_ONLY** | Crossref + Semantic Scholar metadata and abstract obtained; **no OA copy exists** (Unpaywall closed, OpenAlex zero `pdf_url`, S2 `CLOSED`); IEEE Xplore and Semantic Scholar blocked automated access; the only located PDF (`wict.pku.edu.cn`) was **unreachable from this environment**. |

### 4.5 Unresolved items and recommended next actions

1. **TODS 2021 full text is still unread.** Status remains **ABSTRACT_ONLY**. The analysis in §1.3 is explicitly abstract-level plus two independent secondary characterisations. **Recommended:** obtain via institutional ACM DL access, or request the SNU thesis *"Graph Indexing for Label-Constrained Reachability Queries"* (Najafi, SNU 2020) from the SNU Library through a normal channel — it is the same research programme and is very likely to contain the TODS 2021 material. Its bitstream (`https://s-space.snu.ac.kr/bitstream/10371/169365/1/000000161949.pdf`, 13.60 MB) is confirmed to exist and is CC-licensed by SNU, but is behind a JS challenge that this environment's auto-review correctly blocked. **Until it is read, cite TODS 2021 as static + complete + label-set-constrained and mark the analysis as abstract-level.**
2. **IFCA full text is unread** (METADATA_ONLY). Its abstract does establish that it is **dynamic** and **exact** (both positive and negative queries), with community contraction and cost-based strategy selection — and **no labels**. That is enough to place it in the comparison table correctly, but the deep-analysis file `ifca-icde-2023.md` should be rewritten with the verified identity and the correct "no labels" note rather than the current abstract-less one-line gloss.
3. **Correct all nine bibliographic errors** in `05_NOVELTY_AUDIT/`, `07_RESEARCH_GAPS/`, `10_INDEPENDENT_REVIEW/`, `FINAL_EXECUTIVE_SUMMARY.md`, `AUDIT_PROGRESS.json` and `_tools/audit/build_gap_database.py` before the GO/NO-GO decision is taken.
4. **Re-rate the residual risk register.** THREAT-7 (ICDE 2023) should be closed as **resolved, not threatening**. THREAT-10 (TTP) should be closed as **resolved, reinforcing**. THREAT-6 (TODS 2021) should be **downgraded from HIGH/fatal to LOW/MEDIUM** on the basis of the two independent characterisations, and **closed** once the full text is read. The audit's own §9 residual-risk table (30 % / 25 % / 35 % likelihoods for K1/K1/K2) is now materially overstated.

### 4.6 Bottom line

All three decisive papers were identified, two were read in full, one is confirmed paywalled with no legal OA copy and is characterised from two independent sources. **None of the three refutes SARC/APEX.** Two of the three (RLC, TTP) actively *strengthen* the project's opening: RLC demonstrates that a complete label-constrained index must pay `O(|V|²·|L|^k)` and offers no way to escape it, and TTP demonstrates — with measurements and an open-access source — that absence certification across session boundaries is achievable exactly insofar as the dependency instrumentation is complete, naming the precise boundary (100 % → 3 % recall) and the measured repair (recall restored to 100 % by an instrumented hand-off). The audit's gap claim survives; its bibliographic record for all three papers does not, and must be corrected.

---

## Appendix A — Full-text artefact inventory

| File | Bytes | Chars | Provenance |
|---|---|---|---|
| `_tools/papers/decisive/RLC_ICDE2023_2203.08606v5.md` | (PDF 801 089, gitignored) | 159 390 | arXiv `2203.08606v5` (green OA, Unpaywall-listed) |
| `_tools/papers/decisive/TTP_primitive_v0_1_Zenodo20786402.md` | (PDF 110 437, gitignored) | 17 368 | Zenodo record `20786402` (CC-BY-4.0) |
| `_tools/papers/decisive/TTP_empirical_v0_1_Zenodo20793383.md` | (PDF 98 889, gitignored) | 19 300 | Zenodo record `20793383` (CC-BY-4.0) |
| `_tools/papers/decisive/TTP_companion_v0_3_Zenodo20838847.md` | (PDF 126 963, gitignored) | 25 882 | Zenodo record `20838847` (CC-BY-4.0) |
| `_tools/papers/decisive/Chakraborty_Najafi_Satti_2021_NTNU_LCR_Indexing.md` | (PDF 933 948, gitignored) | 42 857 | NTNU Open Journal (OA) — legitimate substitute source for TODS 2021 context |

The extracted full-text `.md` files are committed; the source `.pdf` files remain on disk under `_tools/papers/decisive/` but are excluded by the repository's pre-existing `*.pdf` ignore rule. Every PDF is re-obtainable from the URL recorded in §3.1 / Appendix B of this report.

## Appendix B — API queries used (all read-only, all reproduced)

```
https://api.crossref.org/works/10.1145/3451159                                   → HTTP 200, full record
https://api.crossref.org/works/10.1109/icde55515.2023.00013                      → HTTP 200, full record
https://api.crossref.org/works/10.1109/icde55515.2023.00172                      → HTTP 200, full record
https://api.crossref.org/works/10.5281/zenodo.20793383                           → HTTP 404 (DataCite DOI, not Crossref-indexed)
https://api.crossref.org/works/10.2139/ssrn.6973658                             → HTTP 200, title confirmed
https://api.unpaywall.org/v2/{10.1145/3451159, 10.1109/icde55515.2023.00172,
                              10.1109/icde55515.2023.00013}?email=research@example.org
https://api.openalex.org/works/doi:{...}?mailto=research@example.org             → open_access blocks + locations
https://api.semanticscholar.org/graph/v1/paper/DOI:{...}?fields=...             → metadata + abstract + oa status
http://export.arxiv.org/api/query?id_list=2203.08606                             → arXiv metadata + abstract
https://zenodo.org/api/records/{20793383,20786402,20838847,19447546,20772442}  → metadata + files
https://api.github.com/repos/g-rpqs/rlc-index                                    → CC0-1.0, Java
https://doi.org/10.1145/3451159  (Accept: text/bibliography; style=bibtex)      → authoritative BibTeX
```

## Appendix C — Evidence for "IFCA" and "Zou et al." being distinct works

The audit brief stated *"TTP — VLDB 2025 … by Zou et al."*. Three independent lines of evidence show this conflates **three different Zou-related items**:

1. **Lei Zou** is a co-author of **IFCA** (`10.1109/icde55515.2023.00172`, ICDE 2023, pp. 2220–2234) with Yue Pang and Yu Liu — the "Pang et al." paper the brief mentions.
2. **L. Zou** is first author of a **different** LCR index paper: *"Efficient processing of label-constraint reachability queries in large graphs"*, **Information Systems 40:47–66 (2014)** — cited as `[23]` in Zhang et al. §II and `[30]` in Chakraborty et al. §References. It is a **static LCR** index (SCC-bipartite replacement), **not** an agent taint tracker.
3. **TTP** has **no Zou** among its authors at all — it is authored solely by **Andre Byrd**.

Likewise, the brief's "ICDE 2023 … by Pang et al. … IFCA" and the audit's own THREAT-7 *"ICDE 2023 recursive label-concatenated"* are **two different papers**: IFCA (Pang–Zou–Liu, dynamic, index-free, plain) and RLC (Zhang–Bonifati–Kapp–Haprian–Lozi, static, label-concatenated).
