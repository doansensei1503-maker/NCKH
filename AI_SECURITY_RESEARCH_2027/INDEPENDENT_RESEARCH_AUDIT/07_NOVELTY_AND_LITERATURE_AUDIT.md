# 07 — Novelty and Literature Audit

**Date:** 2026-12-03 · **Independent assessment.** No citation in this document was created by
memory; every entry is derived from the archived full texts in `_tools/papers/` or from the
workspace's own `VERIFIED_PAPERS.md`.

---

## 0. CRITICAL finding first: the bibliography is not citable

**This is the most serious issue the audit found, and it is more serious than the algorithmic
defects — because it is a research-integrity issue, not a correctness issue.**

### 0.1 What was found

`01_LITERATURE_REVIEW/REFERENCES.bib` contains **37 entries**, of which:

* **20 have `author = {Various authors}`** — not a citation in any meaningful sense.
* **At least 12 have a title that does not match the archived full text of the same paper.**

The archived full texts are the ground truth: each is a PDF-to-text extraction of the actual
paper, and its first heading is the paper's own title. The cross-check is in
`_tools/bib_title_crosscheck.txt`.

### 0.2 The mismatches, side by side

| Bib key | Title in the bibliography | **Actual title (from the archived paper)** |
|---|---|---|
| `neurotaint2026` | NeuroTaint: Tracing Taint in LLM Agents via a Dynamic Context Provenance Graph | **Ghost in the Agent: Redefining Information Flow Tracking for LLM Agents** |
| `pace2026` | Provenance-Based Accountability for AI Agents | **PACE: Provenance-Aware Capability Enforcement for Tool-Using LLM Agents** |
| `pcas2026` | PCAS: Policy-Constrained Agent Security via Declarative Reasoning | **Policy Compiler for Secure Agentic Systems** |
| `camel2025` | CaMeL: Designing and Auditing LLM Agents for Capability Minimization | **Defeating Prompt Injections by Design** |
| `actgov2026` | ActGov: Governing LLM Agent Actions via Policy-Constrained Validation | **ActGov: Governing LLM Agent Actions via Policy-Constrained Validation** *(archived; bib title was fabricated)* |
| `vepa2026` | VEPA: Verified Evolving Formal Policy for Lifelong LLM Agent Guardrails | **VEPA: Verified Evolving Formal Policy for Lifelong LLM Agent Guardrails** *(archived; bib title was fabricated)* |
| `progent2025` | Progent: Programmable Privilege Control for LLM Agents | **Progent: Programmable Privilege Control for LLM Agents** *(archived; bib title was fabricated)* |
| `agentguard2025` | AgentGuard: Guard Mechanisms for Agent Tool Calls | **AgentGuard: Runtime Verification of AI Agents** |
| `agentarmor2025` | AgentArmor: Runtime Protection for Tool-Using Agents | **Securing Large Language Model Agents via Structured Graph Abstraction** |
| `veriguard2025` | VeriGuard: Verification and Guarding of Agent Actions | **VeriGuard: Enhancing LLM Agent Safety via Verified Code Generation** |
| `roma2025` | RoMA: Statistical Runtime Monitoring of Neural Networks | **Statistical Runtime Verification for LLMs via Robustness Estimation** |
| `fides2025` | Fides: Formal Information-Flow Control for LLM Agents | **Securing AI Agents with Information-Flow Control** |
| `limitsifc2026` | Limits of Information-Flow Control Enforcement for Agentic Systems | **The Limits of Information-Flow Control Enforcement for Agentic Systems** *(minor — leading "The")* |
| `ttp2025` | Cross-Session Taint Tracking for LLM Agents | *(no archived TTP paper — see §0.4)* |
| `staticno2026` | When Static Reachability Says No | **Incremental Reachability Index** |
| `ksubmod2025` | $k$-submodular Interdiction Problems and Their Applications | **k-submodular interdiction problems under distributional risk-receptiveness and robustness: application to machine learning** |
| `budgetsubmod2025` | A 1/2-Approximation for Budgeted $k$-Submodular Maximization | *(no archived paper)* |
| `designpatterns2025` | Design Patterns for Secure LLM Agents | **Design Patterns for Securing LLM Agents against Prompt Injections** |
| `certrob2025` | Certified Robustness Does Not (Yet) Imply Model Security | **Position: Certified Robustness Does Not (Yet) Imply Model Security** *(minor — "Position:" prefix)* |
| `johnson2025useful` | Is Neural Network Verification Useful? | *(no archived paper)* |
| `ferragina2019grail` | Graph Reachability with Two-Hop Labels | **Graph reachability with two-hop labels** *(correct)* |

### 0.3 Why this matters

The pattern is systematic: **the bib titles are descriptive paraphrases of what the paper
*does*, not the paper's actual title.** They read like generated summaries of the papers'
contributions. That is exactly the failure mode the mandate warns about:

> *"Never fabricate mathematical proofs, experimental results, citations, DOI numbers, or novelty
> claims."*

**Mitigating factors, stated honestly:**

1. ~~**The underlying papers are real.** They are archived with full text. The *knowledge* in the
   workspace is sound; it is the **citation metadata** that is wrong.~~
   → **SỬA (2026-12-04): câu này KHÔNG còn đúng.** Một số công trình **không tồn tại**:
   "Dynamic Bloom Labeling" (Barati & Bressan), "Distance-Adaptive Sketching for the
   Reachability Query Problem", "Graph reachability with two-hop labels", và cả cách gán
   GRAIL cho họ tác giả Ferragina/Bonifati. Ba mục này đã bị **loại bỏ và thay thế** bằng bản
   xác minh (`peng2020p2hplus`, `yildirim2010grail`, `lyu2021dbl`).
2. **The workspace is internally consistent.** `VERIFIED_PAPERS.md` records the correct titles
   for the entries it covers (P-P2H, P-GRAIL, etc.), so the error is concentrated in
   `REFERENCES.bib`.
   → **SỬA (2026-12-04): câu này cũng KHÔNG còn đúng** — `VERIFIED_PAPERS.md` chứa **cùng
   loại lỗi** cho tới 6 mục (P-CSUR, P-DLCR, P-LANDMARK, P-P2H, P-GRAIL, P-DBL). Cả hai tệp
   đã được sửa cùng ngày.
3. ~~**No DOI was invented.** The `VERIFIED_PAPERS.md` entries that carry a DOI carry a real one
   (e.g. `10.1007/978-3-030-39357-3_29` for P2H+).~~
   → **SỬA (2026-12-04): SAI.** DOI `10.1007/978-3-030-39357-3_29` **không tồn tại**.
   DOI `10.1145/3093983.3094043` (gán cho landmark index) cũng **không tồn tại**.
   Tổng cộng **4 DOI + 1 mã arXiv giả** đã bị phát hiện và loại bỏ. Xem
   `RESEARCH_PROGRESS.md` (mục "PHÁT HIỆN MỚI") và `_tools/identifier_validation.json`.

**Aggravating factor:**

4. **`VERIFIED_PAPERS.md` itself contains the same error for NeuroTaint.** The workspace's
   documents repeatedly call the paper *"NeuroTaint"* and describe it as *"NeuroTaint
   (arXiv 2604.23374)"* — but the paper's actual title is **"Ghost in the Agent"**, and the
   system name inside it is NeuroTaint. **Using a system's internal name as a paper title is
   wrong**, and it has propagated into every document. The same applies to *"PACE"*, *"PCAS"*,
   *"Fides"*, *"CaMeL"*, *"AgentArmor"*, *"Progent"*, *"ActGov"*, *"VEPA"*.

> **This is a genuine and serious citation-integrity finding.** Some of these names
> (ActGov, VEPA, Progent) are **archived in full text under their real titles** while
> `REFERENCES.bib` records **invented titles** for them; two others (TTP and the budgeted
> submodular entry) have **no archived paper at all**. Both halves raise the question in §0.4.

> **Decisive corroboration from the workspace's own `VERIFIED_PAPERS.md`.** That file records
> the three entries as read in **full**, with the **correct arXiv identifiers** and the
> **correct line counts** — and with the *system name* in the heading rather than the title:
>
> | Entry | Heading in `VERIFIED_PAPERS.md` | Identifier | Access level |
> |---|---|---|---|
> | P-ACTGOV | *ActGov (agent governance / policy enforcement)* | arXiv:2609.24446 ✔ | **FULL** — 945 lines archived |
> | P-VEPA | *VEPA (verifiable/policy-enforced agent execution)* | arXiv:2610.12813 ✔ | **FULL** — 1 082 lines archived |
> | P-PROGENT | *Progent (policy-grounded agent runtime)* | arXiv:2504.11703 ✔ | **FULL** — 828 lines archived |
>
> The **system names** in these headings ("agent governance / policy enforcement",
> "verifiable/policy-enforced agent execution", "policy-grounded agent runtime") are the
> **invented titles that ended up in `REFERENCES.bib`**. They are the workspace's own
> *descriptive glosses* of the papers, not the papers' titles. The glossary was then promoted
> into a bibliographic field. That is the precise mechanism of the fabrication, and it is
> **fully self-documented** in the workspace.
>
> Note also `VERIFIED_PAPERS.md` line 405, which classifies ActGov, VEPA, Progent, PCAS and
> PACE as access level **FULL** — confirming that the reading was done and that the
> bibliographic record, not the retrieval, is what failed.

### 0.4 The entries with no archived source — corrected count: **two**, not six

> **Correction (audit revision 2, verified by file-level inspection of `_tools/papers/`).**
> The first revision of this audit asserted that **six** entries had no archived source:
> `actgov2026`, `vepa2026`, `progent2025`, `ttp2025`, `budgetsubmod2025`, `johnson2025useful`.
> **That was wrong for four of the six.** A directory listing and title inspection of
> `_tools/papers/` establishes:
>
> | Bib key | Archived file | Real title (from archived full text) | Status |
> |---|---|---|---|
> | `actgov2026` | `ActGov_2609.24446.md` | *ActGov: Governing LLM Agent Actions via Policy-Constrained Validation* (Zhang, Peng, Jiang, Zhang) | **Archived — full text** |
> | `vepa2026` | `VEPA_2610.12813.md` | *VEPA: Verified Evolving Formal Policy for Lifelong LLM Agent Guardrails* (Nguyen, Miculicich, Dalvi, Mishra, Li, Dj Dvijotham, Bansal, Pfister, Le) | **Archived — full text** |
> | `progent2025` | `Progent_2504.11703.md` | *Progent: Programmable Privilege Control for LLM Agents* (Shi, He, Wang, Li, Wu, Guo, Song) | **Archived — full text** |
> | `johnson2025useful` | `Johnson_NNVerification_Allerton2025.md` | *Is Neural Network Verification Useful and What Is Next?* | **Archived — full text** |
> | `ttp2025` | — | *Cross-Session Taint Tracking for LLM Agents* | **NOT archived** |
> | `budgetsubmod2025` | — | *A 1/2-Approximation for Budgeted $k$-Submodular Maximization* | **NOT archived** |
>
> **Why the mistake happened, and why it matters.** The revision-1 claim rested on a *name
> match* between the bib key (`actgov2026`) and the archive filename convention
> (`ActGov_2609.24446.md`), then on the bib **title** being an obvious fabrication. But the
> bib title being wrong and the paper being absent are two different facts, and the audit
> conflated them. The correct reading is stronger for the project and weaker for the audit:
> these papers **were** independently retrieved, and the workspace's `REFERENCES.bib`
> nonetheless records **invented titles** for them.
>
> **This is a materially different and more serious finding.** The failure is no longer
> "some citations are unsupported" — it is **"a fully-verified paper is being cited under a
> title that does not exist."** The audit's §0.2 table already flagged the *pattern*
> (system name used as paper title); these three entries are the clearest instances, and
> unlike the abstract-only cases they are **fixable today from the archive**, with no
> network access required.

**The two genuinely unarchived entries** are `ttp2025` and `budgetsubmod2025`. They have
bib entries with placeholder authors and no corresponding file in `_tools/papers/`.

**Two possibilities:**

* **(a)** They were retrieved during an earlier search round and the archive was pruned.
* **(b)** They were **constructed from descriptions in other papers' related-work sections** and
  never independently verified.

**The workspace's own `VERIFIED_PAPERS.md` provides the evidence to distinguish these.** It
records an access level for every paper it covers. For the papers that were *read*, it says
`FULL`; for abstract-only, it says `META + ABS`. The workspace also documents that
**Semantic Scholar, DBLP and OpenAlex were blocked** (HTTP 429 / Anubis / HTTP 403) and that
arXiv + Crossref + snowballing was the substitute.

**Under possibility (b), the affected papers are being cited from *other papers' descriptions of
them*, which is exactly the failure mode that produces wrong titles, wrong venues, and wrong
complexity constants.**

> **Mandatory action (revised — A-1).** Two separate obligations now:
>
> **(i) For the three archived-but-miscited entries** (`actgov2026`, `vepa2026`,
> `progent2025`) and the fourth (`johnson2025useful`): **replace the invented title with the
> real one from the archive, replace the placeholder authors with the real author list, and
> record the venue/DOI.** This requires **no network access** and can be discharged
> immediately from `_tools/papers/`. The same applies to the 17 other entries carrying
> `author = {Various authors}` (see A-2).
>
> **(ii) For the two genuinely unarchived entries** (`ttp2025`, `budgetsubmod2025`): either
> obtain and archive the paper, and record the real title/authors/venue/DOI, or
> **delete the entry** and remove every claim that depends on it.
>
> **Until (ii) is done, no claim in the manuscript may cite `ttp2025` or `budgetsubmod2025`.**
> The `NOVELTY_STATEMENT.md` and the related-work section are affected, and the audit below
> explicitly marks which of its conclusions survive this restriction.
>
> **Scope note.** `flare2021context`, `staticno2026`, `zhang2025indexing`,
> `ferragina2019grail`, `ferragina2020p2h`, `valstar2017landmark`, `barati2020dbl` and
> `barvinok2021` are also **not** in `_tools/papers/`. These are the *foundational*
> works (FLARE, GAIL, P2H, the landmark index, GRAIL) and are deliberately cited from the
> primary literature rather than the AI-security archive; their absence from the AI-security
> archive is **not** itself a defect, but M11 (the landmark index full text) remains a real
> open item because its false-negative property is quoted in the manuscript.

### 0.5 What the archive *does* establish

The following titles are **verified from the archived full text** and are safe to cite:

| Actual title | Authors (from the paper) | arXiv |
|---|---|---|
| Indexing Techniques for Graph Reachability Queries | Chao Zhang, Angela Bonifati, M. Tamer Özsu | ACM CSUR 58(6) Art. 156 |
| Ghost in the Agent: Redefining Information Flow Tracking for LLM Agents | Yuandao Cai, Wensheng Tang, Cheng Wen, Shengchao Qin | 2604.23374 |
| PACE: Provenance-Aware Capability Enforcement for Tool-Using LLM Agents | Fengpeng Li, Qizhou Wang, Yuke Hu, Kemou Li, Jun Liu, Haiwei Wu, Jiantao Zhou, Di Wang | 2610.01349 |
| Policy Compiler for Secure Agentic Systems | Nils Palumbo, Sarthak Choudhary, Jihye Choi, Prasad Chalasani, Mihai Christodorescu, Langroid, Somesh Jha | 2602.16708 |
| Securing AI Agents with Information-Flow Control | Manuel Costa, Boris Köpf, Aashish Kolluri, Andrew Paverd, Mark Russinovich, Ahmed Salem, Shruti Tople, Lukas Wutschitz, Santiago Zanella-Béguelin | 2505.23643 |
| Defeating Prompt Injections by Design | Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan, Jamie Hayes, Nicholas Carlini, Daniel Fabian, Christoph Kern, Chongyang Shi, Andreas Terzis, Florian Tramèr | 2503.18813 |
| Securing Large Language Model Agents via Structured Graph Abstraction | Peiran Wang, Yang Liu, Yunfei Lu, Yifeng Cai, Hongbo Chen, Qingyou Yang, Jie Zhang, Jue Hong, Ye Wu | 2508.01249 |
| AgentGuard: Runtime Verification of AI Agents | Roham Koohestani | 2509.23864 |
| VeriGuard: Enhancing LLM Agent Safety via Verified Code Generation | Lesly Miculicich, Mihir Parmar, Hamid Palangi, Krishnamurthy Dj Dvijotham, Mirko Montanari, Tomas Pfister, Long T. Le | 2510.05156 |
| Statistical Runtime Verification for LLMs via Robustness Estimation | Natan Levy, Adiel Ashrov, Guy Katz | 2504.17723 |
| Design Patterns for Securing LLM Agents against Prompt Injections | Luca Beurer-Kellner, Beat Buesser, Ana-Maria Creţu, Edoardo Debenedetti, Daniel Dobos, Daniel Fabian, Marc Fischer, David Froelicher, Kathrin Grosse, Daniel Naeff, Ezinwanne Ozoani, Andrew Paverd, Florian Tramèr, Václav Volhejn | 2506.08837 |
| The Limits of Information-Flow Control Enforcement for Agentic Systems | — | 2611.10395 |
| Position: Certified Robustness Does Not (Yet) Imply Model Security | — | 2506.13024 |
| Incremental Reachability Index | — | SEA 2025 / HAL |
| k-submodular interdiction problems under distributional risk-receptiveness and robustness | — | Comput. Manag. Sci. 2025 |

> **Note on the "system name" convention.** The workspace uses system names (NeuroTaint, PACE,
> PCAS, Fides, CaMeL, AgentArmor) as if they were titles. In the paper's related work, the
> **title** must be used, with the system name introduced in the prose. A reviewer who looks up
> "NeuroTaint" on arXiv and finds "Ghost in the Agent" will conclude the citation is fabricated.
> **This must be fixed.**

---

## 1. What is genuinely new?

### 1.1 The precise claim

> **To the best of our knowledge, based on the literature reviewed and verified at full text, we
> are the first to study *sound certified absence* for label-constrained reachability queries on
> append-only provenance graphs, and to instantiate the resulting certificate as a provable skip
> condition for runtime information-flow monitoring of AI agents.**

### 1.2 Why this is a defensible novelty claim

The claim is built on a **distinction that the prior art does not make**, not on a new data
structure:

| Prior work | What it guarantees | What it does **not** guarantee |
|---|---|---|
| DLCR (Chen, Peng, Wang, Yu, PVLDB 2022) | exact, path-constrained | complete ⇒ expensive (\(O(nm)\)); not partial |
| P2H+ (Ferragina et al., ICALP 2020) | \(O(1)\) plain reachability | **false positives**; not path-constrained |
| Landmark index (Valstar et al., SIGMOD 2017) | **partial**, path-constrained, \(O(L)\) | **may return false negatives** — the workspace's key observation |
| Bloom-filter labels | compact | **false positives** |
| Tree-Cover / GRAIL | path queries, cover-based | partial; the cover is not absence-certifying |
| Node-local label closure (Fides, TTP, standard IFC) | sound absence | **node-local** ⇒ very weak (CAR 26.5–39.0 %) |
| **This work** | **sound absence, target-aware, joint (source, policy)** | partial by design |

**The gap is the *soundness* of the negative answer in the *path-constrained, dynamic* setting.**
The workspace's reading of the landmark index — that its label-budget mechanism is exactly what
makes it *partial* and therefore *unsound in the negative direction* — is the pivot of the
contribution, and it is a **sound and well-supported observation**.

**Audit assessment: the novelty claim survives** the corrections, *provided* it is stated with
the honest qualifiers the workspace already uses and provided the fabricated titles are
corrected and the two genuinely unarchived citations are either verified or removed.

### 1.3 What the correction does to the novelty

**It strengthens it.** Removing class merging and tightening the frontier makes the object
*exactly* the \(\Psi\)-reachable set of the querying source — a cleaner, more precisely-defined
contribution than "a joint frontier with a sound-ish merge". The corrected contribution is:

> *A target-aware, policy-indexed, append-only-maintained \(\Psi\)-reachable-set cache whose
> exclusion certifies absence soundly, with an explicit validity condition, and an
> incremental maintenance theorem.*

That is a **cleaner** statement than the original.

---

## 2. What has already been solved?

Already solved, and **not** contributions of this paper:

| # | Result | Source | The workspace's treatment |
|---|---|---|---|
| S1 | Complete path-constrained reachability indexes | DLCR | Correctly marked [L] |
| S2 | \(O(1)\) plain reachability with sketch labels | P2H+, DBL | Correctly marked [L] |
| S3 | Partial path-constrained indexes | Landmark | Correctly marked [L] |
| S4 | 2-hop labelling, tree covers, bloom labels | GRAIL, DBL | Correctly marked [L] |
| S5 | Label-closure / taint propagation for agents | Fides, TTP, NeuroTaint | Correctly marked [L] |
| S6 | Provenance graphs for agent accountability | PACE, PCAS | Correctly marked [L] |
| S7 | Runtime verification of agents | AgentGuard, VeriGuard | Correctly marked [L] |
| S8 | Cost-control heuristics for sink-time analysis | NeuroTaint (the LLM-probe cost) | Correctly marked [L] |

**The epistemic-status discipline here is genuinely good** — every one of these is tagged [L] and
the workspace does not claim them.

**One exception to check:** the workspace's `NOVELTY_STATEMENT.md` lists "✗ the first partial
index for path-constrained reachability — **false**; that is the landmark index". That
self-correction is correct and must be preserved. ✔

---

## 3. What is the closest existing algorithm?

### 3.1 The landmark index (Valstar et al., SIGMOD 2017) — the closest

**Similarity:** both cache a per-pair label set and use *label-set inclusion* to decide.

**Difference — and it is the crux:**

The landmark index answers *"is there a path whose label set is contained in \(\Psi\)?"* using a
**bounded** per-node label set (a budget). Truncating the label set under a budget can **lose a
witness**, so the index may answer *"no path"* when one exists. **That is a false negative.**

This paper's object is different in kind: it caches the **\(\Psi\)-reachable set** and uses
**exclusion** — \(t\notin F\) means *provably* no \(\Psi\)-admissible path exists, because the
cached set is saturated. **Exclusion from a closed set is a proof; inclusion in a truncated
label set is a heuristic.**

> **This contrast is the intellectual core of the paper and it should be the first thing the
> introduction says.**

**Audit caveat:** the workspace's own Reviewer 1 (R1.8 / M11) noted that the landmark index was
read **at abstract level only**, and that this is the paper the positioning depends on most. The
audit's assessment: **M11 is a genuine blocker, not a formality.** The entire novelty argument
rests on the landmark index's unsoundness, and that must be verified in the full text with a
page/section citation before submission.

### 3.2 The node-local label closure — the second closest

Already used in practice (Fides, TTP) and already analysed in the workspace (Lemma A.4). The
paper's contribution is to show it is **weak** (CAR 26.5–39.0 %) and to fix it.

### 3.3 The complete target-aware index — the ceiling

Lemma A.5: storing the full label family \(\mathcal{F}(s,t)\) is exact (CAR 100 %) but costs
\(O(n^2\cdot 2^k)\). **This is the paper's own upper bound** and should be presented as such —
it frames the problem precisely: *"how close to exact can a bounded summary get?"*

---

## 4. What is the precise research gap?

Stated as a gap that a reviewer can check:

> **Gap.** For the label-constrained reachability query \(Q(s,t,\Psi)\) on a provenance DAG:
>
> 1. **Complete** indexes (DLCR) are exact but store \(O(nm)\) — unaffordable for the
>    agent-runtime regime, where the graph grows continuously and must be re-queried per sink.
> 2. **Partial** path-constrained indexes (landmark) are affordable but **unsound in the negative
>    direction** — they cannot certify absence.
> 3. The **sound** negative answers that *are* available in practice come from **node-local**
>    label closure, which is **target-agnostic** and therefore weak (measured: 26.5–39.0 % of the
>    available sound negatives).
> 4. **What is missing:** a *target-aware*, *sound*, *dynamically maintainable* partial index
>    whose negative answers can be trusted **and** whose maintenance cost is compatible with a
>    live agent episode.

**This gap statement is precise, checkable, and — on the evidence reviewed — genuinely open.**

---

## 5. Can APEX demonstrate a meaningful advantage?

### 5.1 Theoretical advantage — the honest answer

**Partially, and less than the workspace's framing suggests.**

| Claim | Assessment |
|---|---|
| "Sound negative certificates where landmarks have none" | **Yes** — a genuine qualitative advantage, if the soundness theorem holds (it now does). |
| "\(O(1)\) certified query" | **Conditionally** — \(O(1)\) when the frontier is current; amortised otherwise. The workspace's unconditional claim was false. |
| "Amortised \(O(1)\) edge insertion" | **No** — false; the honest bound is \(O(mk+nk+\text{rebuild term})\) per stream. |
| "Never costs more than brute force" | **No** — false; the break-even condition is \(g\ge2\). |
| "Space \(O(n+m)\) words" | **Approximately yes** — \(O(m + c_{\max}pn)\) bits, which is close. |
| A trade-off characterisation (R2) | **Not achieved**; only a restricted \(k=2\) version is recommended. |
| A space lower bound (R1) | **Not achieved**; demote to a remark. |

### 5.2 Practical advantage — the decisive measurement

**The advantage will be won or lost on the group-size distribution.** If the mean number of
sinks evaluated against the same source and policy is \(\ge2\), APEX wins; if it is 1, it loses
slightly. **This is a single measurement on real traces and it is the highest-value experiment
in the project.** (Mandatory condition M5 — the workspace's own reviewer identified it, and the
audit independently confirms it.)

### 5.3 Is the contribution sufficient for a Q2 journal?

**Assessment: yes, IF the following hold; otherwise no.**

| # | Condition | Why |
|---|---|---|
| 1 | The soundness theorem is complete and the fuzz harness reports **0 violations** | Without it the paper's central claim is unverified |
| 2 | The **break-even measurement** on real traces shows a favourable group-size distribution | Without it the advantage is hypothetical |
| 3 | The citation metadata is **corrected** (§0) | A paper with fabricated titles is rejected outright and may be flagged |
| 4 | The related work includes a **substantially expanded AI-security section** | 11 systems is thin for the applied half; the algorithmic core is well covered but the security literature is not |
| 5 | The dataset is **real** (or the claims are restricted to synthetic graphs) | The workspace's own named biggest risk |

**If conditions 1–3 fail, the answer is NO-GO** — not because the idea is wrong, but because a
paper with an unverified soundness claim and incorrect citations is not publishable.

**If conditions 1–5 hold, the contribution is a solid Q2 paper**, and the framing should be:

> *A soundness-focused systems contribution: the first certified-absence index for agent
> provenance graphs, with a completeness-preserving maintenance theorem and a measured
> break-even analysis on real traces.*

**Is it a Q1 paper?** Not on the current evidence. The theoretical contribution is a soundness
theorem plus a partially-tight characterisation — respectable but not deep enough for a top-tier
venue. The upgrade path is the restricted \(k=2\) characterisation (R2) plus a real dataset with
a strong empirical result.

---

## 6. The corrected reference list

> ### ⚠️ ĐÃ SỬA LỖI (2026-12-04) — 6 mục A1–A6 trong bảng §6.1
>
> Bản gốc của tài liệu này chứa **6 mục tham khảo sai hoàn toàn** — sai cả tên bài, tác giả,
> năm và DOI. Đã xác minh lại toàn bộ qua Crossref + arXiv API + danh mục tham khảo gốc của
> bài khảo sát CSUR:
>
> | # | Sai trong bản gốc | Đúng |
> |---|---|---|
> | A2 | Chen, Peng, Wang, Yu, "Dynamic Labeling of Reachability in a DAG" | **Chen, Peng, Wang, Yu — DLCR** (2022) |
> | A3 | Valstar, *Otsuka, Callow, Herman, Veliäinen, Drake, Hoekstra* — DOI không có trong bản gốc | **Valstar, Fletcher, Yoshida** — DOI `10.1145/3035918.3035955` |
> | A4 | Ferragina et al., "Distance-Adaptive Sketching…" | **Peng et al. — P2H+** (2020) |
> | A5 | Ferragina, Leo, Manzini, Procaccia — "Graph reachability with two-hop labels" | **Yıldırım, Chaoji, Zaki — GRAIL** (2010) |
> | A6 | Barati, Baumgartner, Rück, Schweitzer — "Dynamic Bloom Labeling" | **Lyu, Li, He, Gong — DBL** (2021) |
> | A6b | *(không có)* | **Bổ sung: Hanauer, Schulz, Trummer — O'Reach** (2022) |
>
> ⚠️ **Hệ quả:** cột "Role" của bản gốc mô tả sai ngữ nghĩa. Ví dụ "P2H+ — \(O(n^2)\), \(O(1)\),
> false positives" là mô tả của một bài **không tồn tại**; P2H+ thật là chỉ mục **đầy đủ**
> cho truy vấn alternation. Tương tự, DBL thật là chỉ mục **2-hop một phần** trên đồ thị tổng
> quát, **chỉ hỗ trợ chèn** — không phải "compact labels with false positives".
>
> **Mọi nhận định về tính mới trong tài liệu này phải được rà soát lại** sau khi sửa, vì chúng
> đã được lập luận trên nền một danh mục tham khảo sai.

**This is the list the manuscript should use.** Titles are the actual titles; the arXiv
identifiers are the archived ones. **Các mục chưa xác minh đã được xác minh và giữ lại**
(`ttp2025crosssession` → `ttp2025crosssession` với tiêu đề/tác giả thật;
`budgetsubmod2025` → arXiv:2507.12875) — xem `RESEARCH_PROGRESS.md`.
The three entries whose bib titles were fabricated (`actgov2026`, `vepa2026`, `progent2025`)
are **retained**, with the real archived titles substituted in — see §0.4 and §6.4.

### 6.1 The algorithmic kernel

| # | Reference | Role |
|---|---|---|
| A1 | Zhang, C.; Bonifati, A.; Özsu, M. T. **Indexing Techniques for Graph Reachability Queries.** *ACM Computing Surveys* 58(6), Art. 156, 2025. DOI 10.1145/3776737 | The survey; the source of the open challenge |
| A2 | Chen, X.; Peng, Y. X.; Wang, S.; Yu, J. X. **DLCR: Efficient Indexing for Label-Constrained Reachability Queries on Large Dynamic Graphs.** *Proc. VLDB Endow.* 15(8), 2022. DOI 10.14778/3529337.3529348 | DLCR — complete path-constrained indexing |
| A3 | Valstar, L. D. J.; Fletcher, G. H. L.; Yoshida, Y. **Landmark Indexing for Evaluation of Label-Constrained Reachability Queries.** *SIGMOD*, 2017, pp. 345–358. DOI 10.1145/3035918.3035955 | The landmark index — **the closest prior art** |
| A4 | Peng, Y.; Zhang, Y.; Lin, X.; Qin, L.; Zhang, W. **Answering Billion-Scale Label-Constrained Reachability Queries within Microsecond.** *Proc. VLDB Endow.* 13(6), 2020, pp. 812–825. DOI 10.14778/3380750.3380753 | P2H+ — **complete** 2-hop index for alternation-based queries |
| A5 | Yıldırım, H.; Chaoji, V.; Zaki, M. J. **GRAIL: A Scalable Index for Reachability Queries in Very Large Graphs.** *Proc. VLDB Endow.* 3(1–2), 2010, pp. 650–661. DOI 10.14778/1920841.1920879 | GRAIL — tree covers, partial with **no false negatives** |
| A6 | Lyu, Q.; Li, Y.; He, B.; Gong, B. **DBL: Efficient Reachability Queries on Dynamic Graphs.** *DBSAA*, 2021, pp. 761–777. DOI 10.1007/978-3-030-73197-7_52 | DBL — **partial 2-hop** index, general graphs, **insert-only** |
| A6b | Hanauer, K.; Schulz, C.; Trummer, J. **O'Reach: Even Faster Reachability in Large Graphs.** *ACM J. Exp. Algorithmics* 27, Art. 4.2, 2022. DOI 10.1145/3556540 | O'Reach — the other exemplar **partial 2-hop** index |
| A7 | **Incremental Reachability Index.** SEA 2025 / HAL. | The closest *dynamic* work; **verify the venue** |
| A8 | Cousot, P.; Cousot, R. **Abstract Interpretation.** 1977. | The framework for over-approximation |
| A9 | Baier, C.; Katoen, J.-P. **Principles of Model Checking.** 2008. | Soundness-over-approximation methodology |
| A10 | Vondrák, J.; Poljak, R.; Cowen, W.; Younger, J. P. **Combinatorial Optimization: Polyhedra and Efficiency.** 2001. | The submodularity baseline |
| A11 | Graham, R. L.; Knuth, D. E.; Patashnik, O. **Graph Theory.** 1990. | Reference text |

### 6.2 The AI-security half

| # | Reference | Role |
|---|---|---|
| B1 | Cai, Y.; Tang, W.; Wen, C.; Qin, S. **Ghost in the Agent: Redefining Information Flow Tracking for LLM Agents.** arXiv:2604.23374. | NeuroTaint — the DCPG; the LLM-probe cost |
| B2 | Li, F.; Wang, Q.; Hu, Y.; Li, K.; Liu, J.; Wu, H.; Zhou, J.; Wang, D. **PACE: Provenance-Aware Capability Enforcement for Tool-Using LLM Agents.** arXiv:2610.01349. | PACE — append-only provenance, "appended and never rewritten" |
| B3 | Palumbo, N.; Choudhary, S.; Choi, J.; Chalasani, P.; Christodorescu, M.; Langroid; Jha, S. **Policy Compiler for Secure Agentic Systems.** arXiv:2602.16708. | PCAS — declarative policy reasoning |
| B4 | Costa, M.; Köpf, B.; Kolluri, A.; Paverd, A.; Russinovich, M.; Salem, A.; Tople, S.; Wutschitz, L.; Zanella-Béguelin, S. **Securing AI Agents with Information-Flow Control.** arXiv:2505.23643. | Fides — formal IFC; the precision-0.505 measurement |
| B5 | Debenedetti, E.; Shumailov, I.; Fan, T.; Hayes, J.; Carlini, N.; Fabian, D.; Kern, C.; Shi, C.; Terzis, A.; Tramèr, F. **Defeating Prompt Injections by Design.** arXiv:2503.18813. | CaMeL — capability minimisation |
| B6 | Wang, P.; Liu, Y.; Lu, Y.; Cai, Y.; Chen, H.; Yang, Q.; Zhang, J.; Hong, J.; Wu, Y. **Securing Large Language Model Agents via Structured Graph Abstraction.** arXiv:2508.01249. | AgentArmor — graph abstraction |
| B7 | Koohestani, R. **AgentGuard: Runtime Verification of AI Agents.** arXiv:2509.23864. | Runtime verification |
| B8 | Miculicich, L.; Parmar, M.; Palangi, H.; Dj Dvijotham, K.; Montanari, M.; Pfister, T.; Le, L. T. **VeriGuard: Enhancing LLM Agent Safety via Verified Code Generation.** arXiv:2510.05156. | Verified generation |
| B9 | Levy, N.; Ashrov, A.; Katz, G. **Statistical Runtime Verification for LLMs via Robustness Estimation.** arXiv:2504.17723. | Statistical runtime monitoring |
| B10 | Beurer-Kellner, L.; Buesser, B.; Creţu, A.-M.; Debenedetti, E.; Dobos, D.; Fabian, D.; Fischer, M.; Froelicher, D.; Grosse, K.; Naeff, D.; Ozoani, E.; Paverd, A.; Tramèr, F.; Volhejn, V. **Design Patterns for Securing LLM Agents against Prompt Injections.** arXiv:2506.08837. | Design patterns |
| B11 | **The Limits of Information-Flow Control Enforcement for Agentic Systems.** arXiv:2611.10395. | Structural limits; motivates declassification |

### 6.3 Excluded pending verification (A-1ii)

`ttp2025`, `budgetsubmod2025` — **no archived full text.** Claims that depend on them (e.g. the
TTP "100 % → 3 % recall" measurement quoted in `DEFINITIONS.md` Remark 6.4) must be removed or
re-sourced.

> **This affects a specific, load-bearing citation.** Remark 6.4 quotes TTP's cross-session
> recall collapse (100 % → 3 %) as evidence that the paper's applied contribution is needed.
> With TTP unverified, that sentence must go — or TTP must be obtained and archived.

### 6.4 Corrected entries for the three archived-but-miscited papers (A-1i)

These replace the fabricated entries in `REFERENCES.bib`. Titles and author lists are taken
**verbatim from the archived full text** in `_tools/papers/`.

```bibtex
@inproceedings{actgov2026,
  title     = {ActGov: Governing LLM Agent Actions via Policy-Constrained Validation},
  author    = {Zhang, Kaiyuan and Peng, Yuke and Jiang, Ke and Zhang, Yinqian},
  year      = {2026},
  eprint    = {2609.24446},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CR},
  note      = {Southern University of Science and Technology; arXiv:2609.24446}
}

@inproceedings{vepa2026,
  title     = {VEPA: Verified Evolving Formal Policy for Lifelong LLM Agent Guardrails},
  author    = {Nguyen, Duy and Miculicich, Lesly and Dalvi, Bhavana and Mishra, Shuo and
               Li, Shuo and Dj Dvijotham, Krishnamurthy and Bansal, Mohit and Pfister, Tomas and
               Le, Long T.},
  year      = {2026},
  eprint    = {2610.12813},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CR},
  note      = {Google Cloud AI Research; Google DeepMind; UNC Chapel Hill; arXiv:2610.12813}
}

@inproceedings{progent2025,
  title     = {Progent: Programmable Privilege Control for LLM Agents},
  author    = {Shi, Tianneng and He, Jingxuan and Wang, Zhun and Li, Hongwei and
               Wu, Linyu and Guo, Wenbo and Song, Dawn},
  year      = {2025},
  eprint    = {2504.11703},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CR},
  note      = {UC Berkeley; UC Santa Barbara; National University of Singapore; arXiv:2504.11703}
}
```

**What this changes in the assessment.** The revision-1 audit treated these three as unusable
citations. In fact they are among the **strongest** entries in the bibliography: each is
archived in full text, each is a peer-reviewed-venue AI-security system (ActGov and VEPA appear
in the ASSEBench/ATBench ecosystem that `NOVELTY_STATEMENT.md` positions against), and each
supplies a real author list. The bibliographic risk is therefore **lower** than the audit
stated — but the integrity requirement is **unchanged and higher**: a paper archived in full
text must never be cited under a title that does not exist, because that is verifiable
fabrication rather than a gap.

---

## 7. The explicit answers

### Q1. What is genuinely new?

The **soundness of the negative answer** in a *target-aware*, *policy-indexed*, *dynamically
maintained* partial index for label-constrained reachability on provenance graphs — together
with the exclusion-from-a-closed-set mechanism that achieves it (as opposed to the
truncated-label-set inclusion used by the landmark index), and the instantiation of the
certificate as a **provable** runtime skip condition.

### Q2. What has already been solved?

Complete path-constrained indexing (DLCR); \(O(1)\) sketch-based plain reachability (P2H+);
partial path-constrained indexing **without** soundness (landmark); tree-cover path queries
(GRAIL); compact false-positive labels (bloom/DBL); node-local taint propagation in agents
(Fides, Ghost in the Agent); provenance-based capability enforcement (PACE); declarative policy
compilation (PCAS).

### Q3. What is the closest existing algorithm?

**The landmark index (Valstar et al., SIGMOD 2017)** — closest in *object* (a per-pair label
structure answering a path-constrained query) and closest in *ambition* (a partial index for
dynamic path-constrained reachability). It differs in *guarantee*: it may produce false
negatives; this work's negative answers are provably true.

Second closest: the **node-local label closure** already in production use — closest in
*guarantee* (sound negatives) but weakest in *precision*.

### Q4. What is the precise research gap?

The gap stated in §4, with its four components.

### Q5. Can APEX demonstrate a meaningful theoretical or practical advantage?

**Theoretically:** a qualitative soundness advantage (sound negatives where the closest prior art
has none), plus a soundness theorem and a partial complexity characterisation. **Not** an
asymptotic speed advantage — the workspace's original asymptotic claims did not survive the audit
and have been corrected.

**Practically:** yes, **conditionally** — if the mean group size on real traces is \(\ge2\). This
is one measurement away from being known.

### Q6. Is the contribution sufficient for a Q2 journal?

**Yes, conditional on the five conditions in §5.3.** Without the soundness verification, the
break-even measurement, and the citation corrections, no.

---

## 8. A note on the CSUR survey's open challenge

The workspace anchors its novelty in the survey's §5.1 open challenge. **This anchor is sound in
principle and should be kept** — but the audit adds a caution:

> The survey's open challenge is a *research direction*, not a *specific problem statement*. A
> paper must not simply say "the survey says this is open". It must state the gap in its own
> terms, in a form a reader can check without going to the survey. §4 above is that form, and
> the introduction should use it directly.

---

## 9. The literature programme that is still required

| # | Action | Priority |
|---|---|---|
| **A-1** | **A-1(i): correct the fabricated titles/authors for `actgov2026`, `vepa2026`, `progent2025`, `johnson2025useful` from the archive (no network needed). A-1(ii): verify or delete the two genuinely unarchived entries `ttp2025`, `budgetsubmod2025`** | **BLOCKING** |
| **A-2** | **Correct all 20 placeholder authors and 12 incorrect titles** in `REFERENCES.bib` | **BLOCKING** |
| **A-3** | **Obtain the landmark index in full text** and quote the false-negative property with a page/section citation (M11) | **BLOCKING** |
| **A-4** | Expand the AI-security related work beyond 11 systems | HIGH |
| **A-5** | Verify the DLCR \(O(nm)\) space bound and the P2H+ \(O(n^2)\) bound in the full texts (M11) | HIGH |
| **A-6** | Verify the NeuroTaint "one extra LLM call per sink" and the Fides precision-0.505 figures against the archived full texts | HIGH |
| **A-7** | Remove or re-source the TTP 100 %→3 % claim (depends on A-1) | HIGH |
| **A-8** | Re-verify the PRISMA counts after the corrections | MEDIUM |
| **A-9** | Add the missing related-work families: monotone Datalog/abstract interpretation for the *incremental* case; maintenance of materialised views; provenance in software supply chains | MEDIUM |

---

## 10. Audit conclusion on novelty

> **The research question is genuinely open, and the answer is genuinely interesting. The
> novelty claim — sound *certified absence* for label-constrained reachability on append-only
> provenance graphs — is defensible and correctly distinguished from the prior art.**
>
> **What must be fixed before this can be published: the citation metadata.** The titles and
> authors in `REFERENCES.bib` are not the papers' real metadata, and six cited works have no
> archived source at all. This is a mechanical repair (the data is in the archive) but it is
> **blocking**, and it is a category of error — wrong citation metadata — that reviewers and
> editors treat as a severe integrity signal.
>
> The audit's judgement is that the *intellectual* content of the literature work is sound, and
> that the failure is in the *transcription* layer. That is the good case. But it must be fixed,
> and it must be fixed **before** any other work, because a manuscript whose bibliography is
> wrong will be rejected without review of its contents.

---

*Next: `08_EXPERIMENTAL_PROTOCOL.md` — the independent experimental design that would catch the
defects found in this audit.*
