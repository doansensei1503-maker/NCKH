# Research Candidates — 12 topics across 8 subfields

**Version:** 1.0 · **Date:** 2026-12-03
**Purpose.** §XI of the mandate requires at least **10 candidate topics** grounded in the
literature, distributed across several subfields, each with a full profile. Candidates are
**not** limited to the seven previously proposed; the seven are re-evaluated from scratch and
their absorption is documented.

**Notation.** ★ marks a candidate that was **derived from a verified literature gap** (a source
is cited). Candidates marked "rejected" were considered and dropped, with the reason.

---

## Part I — Re-evaluation of the seven previously proposed candidates

The mandate requires re-evaluating these from scratch, without trusting prior AI assertions.
Each verdict below is backed by the Round-1/Round-2 literature searches recorded in
`01_LITERATURE_REVIEW/SEARCH_LOG.md`.

### Candidate A — MEM-SHIELD: Alternative-Evidence-Aware Memory Revocation for LLM Agents

| Field | Assessment |
|---|---|
| **English title** | Alternative-Evidence-Aware Memory Revocation for LLM Agents |
| **Vietnamese title** | Thu hồi bộ nhớ có xét đến nguồn bằng chứng thay thế cho AI Agent |
| **Research problem** | When an agent's memory entry is revoked, determine which other entries remain justified given alternative evidence. |
| **Nearest literature** | Truth-maintenance systems / belief revision (AGMs), retraction semantics; Round-1 query A3 retrieved 80 records. |
| **Scientific gap** | Weak. The AGM retraction machinery is decades old and well developed. |
| **Base algorithm** | ATMS / TMS retraction with dependency graphs. |
| **Limitation of existing work** | Designed for classical logical databases, not for LLM agent memory with probabilistic, embedding-based justification. |
| **Candidate improvement** | AND–OR evidence dependency graphs over embeddings. |
| **Mathematics needed** | Non-monotonic logic; belief revision; possibility theory. |
| **Candidate theorem** | Soundness of the alternative-evidence retraction w.r.t. a semantic entailment relation. |
| **Difficulty** | High (non-monotonic reasoning semantics). |
| **Hardware** | Trivial. |
| **Data** | Synthetic memory stores. |
| **Baselines** | Full-retrieval; naive delete; TMS-style retraction. |
| **Solo feasibility** | Medium. |
| **52-week feasibility** | **Yes but risky.** |
| **Career value** | Low–medium (agent memory is a real product area). |
| **Q2 fit** | Low–medium (needs an ML venue, not a security one). |
| **Overlap risk** | **HIGH.** The "alternative evidence" framing is a terminological relabelling of belief revision. |
| **Failure risk** | High. |
| **Scope reduction** | Possible but the core is already mature. |
| **VERDICT** | **❌ REJECTED.** The contribution is a relabelling of a mature area (§IX of the mandate forbids treating a terminological change as a new algorithm), and it is not directly an AI-Security problem — memory poisoning defense is better addressed by provenance reasoning. |

### Candidate B — OptiGuard AI: Budget-Constrained Verified Memory Recovery in AI Agents Using AND–OR Evidence Graphs

| Field | Assessment |
|---|---|
| **English title** | Budget-Constrained Verified Memory Recovery in AI Agents Using AND–OR Evidence Graphs |
| **Vietnamese title** | Khôi phục bộ nhớ có kiểm chứng dưới ràng buộc ngân sách cho AI Agent bằng đồ thị bằng chứng AND–OR |
| **Research problem** | Select which memories to re-verify given a limited verification budget. |
| **Nearest literature** | Budgeted maximum coverage; \(k\)-submodular interdiction (OR Letters 2025, DOI 10.1007/s10287-025-00541-6); ½-approximation for budgeted \(k\)-submodular maximisation (arXiv 2507.12875). |
| **Scientific gap** | **None of the required kind.** The budgeted-coverage machinery is mature and has approximation guarantees. |
| **Base algorithm** | Greedy submodular maximisation with a ½-approximation ratio. |
| **Limitation** | The generic greedy guarantee ignores the *structure* of the AND–OR evidence graph. |
| **Candidate improvement** | Exploit the AND–OR structure to beat the generic ½ ratio. |
| **Mathematics needed** | Submodularity; approximation ratios; matroid intersection. |
| **Candidate theorem** | A better approximation ratio exploiting AND–OR structure. |
| **Difficulty** | Medium–high. |
| **Hardware** | Trivial. |
| **Data** | Synthetic; public agent memory traces (scarce). |
| **Baselines** | Generic greedy; random; cheapest-first; exhaustive (small). |
| **Solo feasibility** | Medium. |
| **52-week feasibility** | Yes. |
| **Career value** | Medium (optimisation skills). |
| **Q2 fit** | Medium–high if the approximation gain is real. |
| **Overlap risk** | **HIGH.** The shape is exactly budgeted maximum coverage with a different name. |
| **Failure risk** | High (beating a ½-approximation needs real structure). |
| **Scope reduction** | Possible; but the "AND–OR" structure may not deliver a better ratio. |
| **VERDICT** | **❌ REJECTED.** §IX explicitly forbids treating a terminological change of a known mathematical model as a new algorithm. The budgeted-coverage problem is well-approximated, and "verify which memories" is budgeted maximum coverage. **See `MATHEMATICAL_EQUIVALENCE.md` §1.4.** |

### Candidate C — SBFE: Cost-Aware Adaptive Evaluation of Read-Once Boolean Security Policies

| Field | Assessment |
|---|---|
| **English title** | Cost-Aware Adaptive Evaluation of Read-Once Boolean Security Policies |
| **Vietnamese title** | Đánh giá thích ứng có xét đến chi phí cho chính sách bảo mật Boolean chỉ-đọc-một-lần |
| **Research problem** | Evaluate a read-once Boolean policy with per-variable costs, stochastically, within bounded error. |
| **Nearest literature** | Stochastic Boolean function evaluation; read-once DNF; hitting-set approximation; streaming DNF approximation (Round-1 queries C1–C4, 320 records). |
| **Scientific gap** | Weak — cost-aware/stochastic variants are a well-populated area. |
| **Base algorithm** | Hitting-set / DNF evaluation with approximation ratios. |
| **Limitation** | Existing ratios assume uniform cost. |
| **Candidate improvement** | Non-uniform costs. |
| **Mathematics needed** | Probabilistic method; approximation ratios; read-once function structure. |
| **Candidate theorem** | A cost-weighted approximation ratio. |
| **Difficulty** | High (read-once + non-uniform cost + stochastic is a hard combination). |
| **Hardware** | Trivial. |
| **Data** | Synthetic formulas. |
| **Baselines** | Uniform-cost hitting set; exhaustive for small; random sampling. |
| **Solo feasibility** | Medium. |
| **52-week feasibility** | Marginal. |
| **Career value** | Medium (theoretical CS skills). |
| **Q2 fit** | Low–medium. |
| **Overlap risk** | **HIGH.** |
| **Failure risk** | High. |
| **Scope reduction** | Possible; the "cost-aware" part may be an easy corollary of known results. |
| **VERDICT** | **❌ REJECTED.** The problem is a **stochastic Boolean function evaluation** instance with non-uniform costs (`MATHEMATICAL_EQUIVALENCE.md` §1.8), and the SBFE literature already has approximation ratios. It is also the weakest AI-Security link of the seven. |

### Candidate D — AdaptiveCost-Graph: Adaptive Stochastic s-t Connectivity Verification with Sequence-Dependent Inspection Costs

| Field | Assessment |
|---|---|
| **English title** | Adaptive Stochastic s-t Connectivity Verification with Sequence-Dependent Inspection Costs |
| **Vietnamese title** | Xác minh kết nối s-t ngẫu nhiên thích ứng với chi phí kiểm tra phụ thuộc thứ tự |
| **Research problem** | Decide s–t connectivity when inspecting an edge has a cost that depends on inspection order. |
| **Nearest literature** | Budgeted network interdiction; sequence-dependent costs; stochastic connectivity (Round-1 queries D1–D3, 240 records). |
| **Scientific gap** | The *sequence dependence* is a genuine modelling refinement, but the underlying optimisation is budgeted interdiction. |
| **Base algorithm** | Budgeted interdiction / greedy. |
| **Limitation** | Classical interdiction assumes order-independent costs. |
| **Candidate improvement** | Order-dependent adaptive strategies. |
| **Mathematics needed** | MDPs; stochastic optimisation; dynamic programming. |
| **Candidate theorem** | A regret/approximation bound for order-dependent inspection. |
| **Difficulty** | High. |
| **Hardware** | Trivial. |
| **Data** | Synthetic networks. |
| **Baselines** | Order-independent greedy; random; exhaustive (small). |
| **Solo feasibility** | Medium. |
| **52-week feasibility** | Marginal. |
| **Career value** | Medium. |
| **Q2 fit** | Low–medium. |
| **Overlap risk** | **HIGH** (same reason as B). |
| **Failure risk** | High. |
| **Scope reduction** | Possible. |
| **VERDICT** | **❌ REJECTED.** Same structural objection as B: budgeted interdiction with a cost refinement. The AI-Security link is indirect (network reliability ≠ agent security). |

### Candidate E — DeltaGuard AI: Policy-Sensitive Incremental Verification under Joint Plan and Provenance-Policy Updates in Tool-Using LLM Agents

| Field | Assessment |
|---|---|
| **English title** | Policy-Sensitive Incremental Verification under Joint Plan and Provenance-Policy Updates in Tool-Using LLM Agents |
| **Vietnamese title** | Kiểm chứng gia tăng nhạy cảm chính sách dưới cập nhật đồng thời kế hoạch và chính sách provenance cho AI Agent dùng công cụ |
| **Research problem** | Reuse verification results when both the agent's plan and the provenance policy change. |
| **Nearest literature** | **At least five full texts read**: ActGov (arXiv 2609.24446, 945 lines), VEPA (arXiv 2610.12813, 1 082 lines), Progent (arXiv 2504.11703, 828 lines), PCAS (arXiv 2602.16708, 1 489 lines), PACE (arXiv 2610.01349, 1 048 lines). |
| **Scientific gap** | **The area is crowded.** Five concurrent papers in 2025–2026 occupy the policy-update space. |
| **Base algorithm** | Datalog-style monotone reasoning over a dependency graph (PCAS). |
| **Limitation** | Each paper addresses a slice; the *joint* plan+policy update case may be open. |
| **Candidate improvement** | Joint invalidation semantics. |
| **Mathematics needed** | Datalog; incremental computation; belief revision. |
| **Candidate theorem** | Soundness of the joint invalidation rule. |
| **Difficulty** | High. |
| **Hardware** | Trivial. |
| **Data** | Public agent frameworks. |
| **Baselines** | Full re-verification; PCAS; PACE. |
| **Solo feasibility** | Low–medium (requires beating five systems). |
| **52-week feasibility** | **No** — the differentiation surface is too thin for a solo author in one year. |
| **Career value** | Medium. |
| **Q2 fit** | Low — a Q2 reviewer will ask "what does this add to ActGov/VEPA/Progent?" |
| **Overlap risk** | **VERY HIGH.** |
| **Failure risk** | Very high. |
| **Scope reduction** | Possible, but the reduced scope is no longer distinctive. |
| **VERDICT** | **❌ REJECTED.** The crowded-ness is established by **full-text** evidence, not assertion. This is the clearest rejection in the set. |

### Candidate F — SafePath Verification: Incremental Partial Reachability Indexing with No False Negatives for Security-Constrained AI Agent Workflows

| Field | Assessment |
|---|---|
| **English title** | Incremental Partial Reachability Indexing with No False Negatives for Security-Constrained AI Agent Workflows |
| **Vietnamese title** | Chỉ mục reachability gia tăng một phần không bỏ sót cho quy trình AI Agent có ràng buộc bảo mật |
| **Research problem** | Maintain a partial reachability index under insertions that never returns a wrong negative. |
| **Nearest literature** | **P-LANDMARK** (SIGMOD 2017) — the same design point with the opposite guarantee; **P-DLCR** (VLDB 2022) — complete; **P-CSUR §5.1** — the open challenge. |
| **Scientific gap** | **REAL and recorded in the literature.** The CSUR survey's §5.1 challenge is exactly this. |
| **Base algorithm** | Landmark index / 2-hop covering; but with the **label-budget mechanism replaced** by a sound space-control mechanism. |
| **Limitation** | The landmark index's truncation is unsound for negatives. |
| **Candidate improvement** | Closed joint frontier; sound over-approximation only; amortised append-only maintenance. |
| **Mathematics needed** | Graph theory; monotone fixpoints; complexity. |
| **Candidate theorem** | Soundness of the certificate; amortised update bound; space/coverage lower bound. |
| **Difficulty** | Medium–high. |
| **Hardware** | Trivial. |
| **Data** | Synthetic graphs; agent traces. |
| **Baselines** | `BRUTE`, `LC`, `TGT-AWARE`, `LANDMARK-LITE`. |
| **Solo feasibility** | **High.** |
| **52-week feasibility** | **Yes.** |
| **Career value** | **High** (algorithms + security). |
| **Q2 fit** | **High.** |
| **Overlap risk** | **Medium-High** — mitigated by the correctness-axis differentiation. |
| **Failure risk** | Medium (the CAR gain is empirical). |
| **Scope reduction** | Available via Fallbacks F2/F5. |
| **VERDICT** | **✅ ACCEPTED — absorbed as the algorithmic core of the final topic.** It supplies the *mechanism*; it lacked the *problem framing* and the *applied instantiation*. |

### Candidate G — Dynamic Label-Constrained Reachability: Fully Dynamic Partial Indexing for Label-Constrained Reachability with Sound Negative Filtering

| Field | Assessment |
|---|---|
| **English title** | Fully Dynamic Partial Indexing for Label-Constrained Reachability with Sound Negative Filtering |
| **Vietnamese title** | Chỉ mục một phần động hoàn toàn cho reachability có ràng buộc nhãn với lọc âm tính chắc chắn |
| **Research problem** | Maintain a partial label-constrained reachability index under insertions **and deletions**, with sound negatives. |
| **Nearest literature** | Same as F, plus **P-SEAINC** (SEA 2025, append-only incremental reachability). |
| **Scientific gap** | Real, but **"fully dynamic" is where the difficulty lies**. |
| **Base algorithm** | Landmark/DLCR mechanisms. |
| **Limitation** | The append-only assumption is what makes the amortised bound work; **"fully dynamic" removes it**. |
| **Candidate improvement** | Monotone frontier + epoch invalidation for revocation. |
| **Mathematics needed** | Dynamic graph algorithms; non-monotone fixpoints. |
| **Candidate theorem** | Amortised bound under append-only; **no comparable bound under deletions**. |
| **Difficulty** | **High** — the fully-dynamic version is where the whole difficulty concentrates. |
| **Hardware** | Trivial. |
| **Data** | Synthetic graphs. |
| **Baselines** | Same. |
| **Solo feasibility** | Medium for append-only; **Low for fully dynamic**. |
| **52-week feasibility** | Append-only: yes. Fully dynamic: **no**. |
| **Career value** | High. |
| **Q2 fit** | High. |
| **Overlap risk** | Medium-High. |
| **Failure risk** | **High** if "fully dynamic" is retained. |
| **Scope reduction** | **Drop "fully dynamic"; keep append-only + epoch invalidation.** The domain justifies append-only (PACE Def. 1). |
| **VERDICT** | **✅ ACCEPTED — absorbed with a narrowed scope.** The "fully dynamic" ambition is replaced by the append-only model, which is a *documented domain property*, not a retreat. |

### Summary of the re-evaluation

| Candidate | Verdict | Decisive reason |
|---|---|---|
| A — MEM-SHIELD | ❌ | Terminological relabelling of belief revision; weak AI-Security link |
| B — OptiGuard AI | ❌ | Budgeted maximum coverage — mature, well-approximated |
| C — SBFE | ❌ | Stochastic Boolean function evaluation with non-uniform costs |
| D — AdaptiveCost-Graph | ❌ | Budgeted interdiction with a cost refinement |
| E — DeltaGuard AI | ❌ | Five concurrent full texts in the policy-evolution space |
| F — SafePath Verification | ✅ absorbed | Real literature gap; supplies the mechanism |
| G — Dynamic LCR | ✅ absorbed (narrowed) | Real gap; "fully dynamic" → append-only + epochs |

---

## Part II — New candidates developed during this review

These were generated by intersecting the *verified* literature gaps (OP-1 … OP-8) with the
mandate's subfield list. They are the ones the MCDA actually scores.

### C-1 ★ SARC / APEX — Sound Absence Certification for Label-Constrained Reachability in Append-Only AI-Agent Provenance Graphs

| Field | Assessment |
|---|---|
| **English title** | *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs: An Append-Only Partial Index with Provable No-False-Negative Guarantees* |
| **Vietnamese title** | *Chứng minh Vắng Mặt cho Khả Thi Có Ràng Buộc Nhãn trên Đồ Thị Provenance Động của AI Agent: Chỉ Mục Tăng Dần Toàn Bộ với Bảo Đảm Chắc Chắn Không Bỏ Sót* |
| **Subfield** | Algorithmic AI Security + Graph-Based AI Security |
| **Research problem** | How can a runtime monitor of an AI agent **prove** that a privileged sink is not influenced by untrusted input, cheaply enough to skip the expensive analysis? |
| **Nearest literature** | P-CSUR §5.1 (FULL), P-DLCR (FULL), P-LANDMARK (META), P-NEUROTAINT (FULL), P-PACE (FULL), P-TTP (META), P-FIDES (FULL) |
| **Scientific gap** | **OP-1** (CSUR §5.1) + **OP-3** (precise *and* sound IFC) + **OP-4** (agents need an index, not a traversal). |
| **Base algorithm to improve** | The landmark index's 2-hop-covering structure, with its unsound label-budget mechanism replaced by a **sound closed-frontier certificate**. |
| **Limitation of the existing algorithm** | Truncating per-pair label sets under a per-node budget makes the *negative* answer unsound — unacceptable in a security monitor (a false negative is a silent taint miss). |
| **Candidate improvement mechanism** | Cache a **closed, jointly (source, policy)-dependent \(\Psi\)-reachable set** \(C_\Psi(s)\) and certify absence by **exclusion**; maintain it incrementally by a worklist, giving amortised \(O(m+nk|\mathcal{P}|)\) total maintenance; share frontiers across source classes via a **sound one-sided** approximation. |
| **Mathematics needed** | Graph theory (cuts, barriers, topological orders); monotone fixpoints / abstract interpretation; complexity; probability (for the experimental statistics); logic (for the security property statements). |
| **Research hypothesis** | H1: a sound-partial index can certify a large majority of genuinely-absent policy-relevant flows at a space cost asymptotically below the complete index. H2: the certified-absence rate is significantly higher than the sound node-local baseline. H3: the certificate converts a heuristic per-sink cost rule into a provable skip without missing any flow. |
| **Provable theorems** | **Achieved:** soundness of the closure certificate (A.1, machine-verified on 23 112 triples); degeneracy handling (A.2); soundness of the index (A.3); exactness of the complete target-aware index (A.5); certified-absence ⇒ sound skip (6.3); amortised update bound. **Target:** space/coverage lower bound (R1); restricted trade-off theorem (R2). |
| **Difficulty** | Medium–high |
| **Hardware requirement** | A personal PC is sufficient (Python; graphs up to \(10^6\) edges fit in memory). |
| **Experimental data** | Synthetic provenance DAGs (6 families); instrumented agent traces; public agent datasets if locatable. |
| **Baselines** | `BRUTE`, `LC`, `LC2`, `JOINT-FILTER`, `TGT-AWARE`/`EXACT`, `LANDMARK-LITE`, `P2H+`-style, `DLCR` (published bounds), `NEUROTAINT-STYLE`, `MEMO`. |
| **Solo feasibility** | **High** |
| **52-week feasibility** | **Yes** |
| **Career value** | **Very high** — AI Security Engineer / AI Security Researcher / Algorithm Engineer. |
| **Q2 fit** | **High** (algorithmic-security or security-systems venues). |
| **Overlap risk** | Medium-High; mitigated by the correctness-axis positioning. |
| **Failure risk** | Medium — chiefly the CAR gain and the dataset's label diversity. |
| **Scope-reduction fallback** | F5: publish as a *sound systems contribution* with the theory limited to the soundness theorems and the amortised bound. |
| **STATUS** | **✅ SELECTED** |

---

### C-2 ★ Certified Absence for *Cross-Session* Agent Memory Dependencies

| Field | Assessment |
|---|---|
| **English title** | Sound Certified Absence for Cross-Session Agent Memory Dependencies |
| **Vietnamese title** | Chứng minh Vắng Mặt cho Phụ Thuộc Bộ Nhớ Liên Phiên của Agent |
| **Subfield** | AI Agent Security + Formal Verification |
| **Research problem** | Certify that a memory written in session \(i\) cannot influence a sink in session \(j>i\). |
| **Nearest literature** | P-TTP (META) — the closest, with measured recall collapse 100 %→3 % and no index. |
| **Scientific gap** | **OP-7.** TTP explicitly lacks an index and has quadratic write-side accumulation. |
| **Base algorithm** | Cross-session dependency DAG (TTP-style). |
| **Limitation** | The monotone-growth argument breaks when the graph shrinks (memory eviction). |
| **Candidate improvement** | Epoch-tagged certificates with a sound invalidation rule; amortised bound per epoch. |
| **Mathematics** | Dynamic graphs; non-monotone fixpoints; amortised analysis. |
| **Candidate theorem** | Amortised bound per epoch; soundness under epoch invalidation. |
| **Difficulty** | **High** |
| **Solo feasibility** | Low–medium |
| **52-week feasibility** | Marginal |
| **Career value** | High |
| **Q2 fit** | Medium–high |
| **Overlap risk** | Medium |
| **Failure risk** | **High** |
| **Scope reduction** | Possible: restrict to "no eviction within an epoch". |
| **STATUS** | ❌ **Deferred to future work.** The mechanism is included in C-1 as the epoch/invalidation extension, but it is not the primary contribution. |

---

### C-3 ★ Provably-Sound Cost Control for LLM-Judged Agent Security Checks

| Field | Assessment |
|---|---|
| **English title** | Provably Sound Cost Control for LLM-Judged Agent Security Checks |
| **Vietnamese title** | Kiểm soát chi phí có chứng minh chắc chắn cho các kiểm tra bảo mật AI Agent do LLM phán xét |
| **Subfield** | AI Agent Security + Formal AI Security |
| **Research problem** | Replace a heuristic "skip the expensive LLM check" rule by a provably sufficient skip condition. |
| **Nearest literature** | P-NEUROTAINT (FULL) — *"Behavioural probes incur one extra LLM call per sink invocation"*; P-ROMA (FULL) — statistical guarantees with false-alarm bounds. |
| **Scientific gap** | **OP-3.** Nobody provides a *proof-carrying* skip condition for a probabilistic checker. |
| **Base algorithm** | NeuroTaint's DCPG + per-sink probes. |
| **Limitation** | The cost rule is a heuristic; no guarantee is attached. |
| **Candidate improvement** | C-1's certificate as the skip condition; a semantic-dominance assumption linking the certificate to the LLM check's semantics. |
| **Mathematics** | Logic; probability (for the LLM check's error model); amortised analysis. |
| **Candidate theorem** | End-to-end monitor soundness under the semantic-dominance assumption; accuracy-neutrality. |
| **Difficulty** | Medium |
| **Solo feasibility** | Medium–high |
| **52-week feasibility** | Yes |
| **Career value** | High |
| **Q2 fit** | Medium–high |
| **Overlap risk** | **Medium** — close to P-NEUROTAINT; must be clearly framed as a *primitive* they could adopt. |
| **Failure risk** | Medium |
| **Scope reduction** | Available. |
| **STATUS** | ❌ **Not selected as a separate topic — it is the *applied framing* of C-1.** Selecting it separately would duplicate C-1 with a weaker algorithmic core. |

---

### C-4 ★ Taint-Mode Lattices: Label-Constrained Reachability over a Declassification Lattice

| Field | Assessment |
|---|---|
| **English title** | Label-Constrained Reachability over a Taint-Mode Lattice with Declassification Points |
| **Vietnamese title** | Khả Thi Có Ràng Buộc Nhãn trên Lattice Chế Độ Ô Nhiễm với các Điểm Giảm Mức Phân Loại |
| **Subfield** | Formal Verification + AI Agent Security |
| **Research problem** | Extend the flat label set to a lattice with joins and declassification. |
| **Nearest literature** | P-LIMITS-IFC (FULL); the classical IFC tradition (Bell–LaPadula; Myers–Liskov). |
| **Scientific gap** | **OP-5 / OP-8.** |
| **Base algorithm** | C-1's frontier, generalised from a bitmask to a monotone closure over a lattice. |
| **Limitation** | The exactness lemma (antichain characterisation) breaks over a lattice. |
| **Mathematics** | Lattice theory; monotone fixpoints; declassification semantics. |
| **Candidate theorem** | Soundness of the lattice-generalised frontier; the declassification invalidation rule. |
| **Difficulty** | **High** |
| **Solo feasibility** | Low |
| **52-week feasibility** | **No** |
| **Career value** | High |
| **Q2 fit** | Medium–high |
| **Overlap risk** | Medium |
| **Failure risk** | High |
| **Scope reduction** | The *declassification invalidation rule* alone is a small, publishable add-on. |
| **STATUS** | ❌ **Deferred to future work** (included in C-1's limitations and the epoch mechanism). |

---

### C-5 ★ Adversarially Robust Partial Indexing: Certified Absence Under a Misleading-Index Adversary

| Field | Assessment |
|---|---|
| **English title** | Certified Absence Under a Misleading-Index Adversary: Robust Partial Reachability Indexing for Agent Security |
| **Vietnamese title** | Chứng minh Vắng Mặt Dưới Kẻ Tấn Công Gây Nhiễu Chỉ Mục |
| **Subfield** | Adversarial Machine Learning + Algorithmic AI Security |
| **Research problem** | What if the adversary can influence the provenance graph's *structure* (e.g. tool-call ordering) to defeat the index's caching? |
| **Nearest literature** | P-NEUROTAINT; P-PACE; adversarial ML literature on index poisoning. |
| **Scientific gap** | Real but **unverified** — no work found; this is a *negative* search result. |
| **Base algorithm** | C-1's index. |
| **Limitation** | The class-merging heuristic could be gamed by an adversary who arranges tool calls to create misleading source classes. |
| **Candidate improvement** | Make the merging criterion *provably* containment-preserving (identical \(\Psi\)-out-neighbour label sets), so no adversarial structure can break it. |
| **Mathematics** | Adversarial reasoning; the containment lemma; game-theoretic framing. |
| **Candidate theorem** | Soundness is preserved for **any** graph structure, adversarially chosen — a universal quantifier over graphs. |
| **Difficulty** | Medium |
| **Solo feasibility** | Medium |
| **52-week feasibility** | Yes (as part of C-1's proof obligations) |
| **Career value** | Medium–high |
| **Q2 fit** | Medium |
| **Overlap risk** | Low–medium |
| **Failure risk** | Low |
| **Scope reduction** | Already scoped as a *proof obligation* inside C-1 (M1). |
| **STATUS** | ❌ **Not selected separately — it is the *correctness discipline* inside C-1.** Making the merge criterion adversarial-proof is exactly what Reviewer 1's M1 demands. |

---

### C-6 ★ Certified Absent Subgraphs: A Shared, Sound Subgraph Pruning Primitive for Agent Provenance

| Field | Assessment |
|---|---|
| **English title** | Certified Absent Subgraphs: Sound Pruning of Agent Provenance for Multi-Query Security Analysis |
| **Vietnamese title** | Đồ thị con Vắng Mặt Được Chứng Minh: Cắt Tỉa An Toàn cho Provenance Agent |
| **Subfield** | Graph-Based AI Security |
| **Research problem** | Prune a provenance DAG so that all remaining flows are guaranteed taint-bearing — enabling a smaller, faster downstream analysis. |
| **Nearest literature** | P-CAMEL (data-flow auditing); P-PCAS; the taint-analysis literature (hybrid + kill-point analysis). |
| **Scientific gap** | The taint-analysis literature has *kill-point* analysis, but it is **static** and **program-specific**; the agent-runtime, multi-query, sound-negative setting is not covered. |
| **Base algorithm** | Hybrid taint analysis (sinks, sanitizers, kill points). |
| **Limitation** | Static; no incremental maintenance; no reuse across queries. |
| **Candidate improvement** | C-1's certified-absent regions as sound *kill sets* for the downstream analysis. |
| **Mathematics** | Data-flow analysis; dominators; lattice-based flow equations. |
| **Candidate theorem** | Soundness of the pruned-graph analysis w.r.t. the unpruned one. |
| **Difficulty** | Medium |
| **Solo feasibility** | Medium |
| **52-week feasibility** | Yes |
| **Career value** | Medium–high |
| **Q2 fit** | Medium |
| **Overlap risk** | **Medium-High** — kill-point analysis is old; the novelty must be the *incremental, certified* version. |
| **Failure risk** | Medium |
| **Scope reduction** | Available. |
| **STATUS** | ❌ **Not selected.** It is a plausible *second* paper building on C-1, but as a standalone topic it overlaps the mature taint-analysis literature more than C-1 does. |

---

### C-7 ★ Budgeted Certification: A Cost-Aware Frontier Trade-off for Agent Security Monitors

| Field | Assessment |
|---|---|
| **English title** | Budgeted Sound Certification: A Cost-Aware Frontier Trade-off for Agent Security Monitors |
| **Vietnamese title** | Chứng minh Có Ngân Sách: Đánh đổi Theo Chi phí cho Bộ Giám sát Bảo mật Agent |
| **Subfield** | Optimization for AI Security |
| **Research problem** | Given a *cost* model (index space, build time, per-query latency) choose the frontier configuration maximising certified absence. |
| **Nearest literature** | Budgeted submodular literature (OR Letters 2025); the CSUR survey's trade-off discussion. |
| **Scientific gap** | The trade-off for the **sound-negative** variant is uncharacterised. |
| **Base algorithm** | C-1's index with a tunable class count / frontier cap. |
| **Limitation** | The optimal configuration is unknown. |
| **Candidate improvement** | An empirical and (restricted) analytical characterisation of the trade-off curve. |
| **Mathematics** | Convex/combinatorial optimisation; empirical characterisation. |
| **Candidate theorem** | Monotonicity of CAR in the class budget; a restricted optimality result. |
| **Difficulty** | Medium |
| **Solo feasibility** | Medium–high |
| **52-week feasibility** | Yes — **and it is already inside C-1's experimental plan (E2)** |
| **Career value** | Medium |
| **Q2 fit** | Medium |
| **Overlap risk** | **Medium-High** — the "budgeted" framing collides with the mature budgeted-optimisation literature. |
| **Failure risk** | Medium |
| **Scope reduction** | Available. |
| **STATUS** | ❌ **Not selected as a separate topic.** It is the *cost-model half* of C-1's contribution, folded in as Theorem R1/R2 and experiment E2. |

---

### C-8 ★ Adversarial Prompt Provenance: Sound Label Assignment under Agent-Controlled Tool Naming

| Field | Assessment |
|---|---|
| **English title** | Adversarially Robust Provenance Labelling: Sound Label Assignment for Agent Tool Instrumentation |
| **Vietnamese title** | Gán Nhãn Provenance Chống Tấn Công: Gán Nhãn Chắc Chắn cho Thiết bị Ghi Nhận Công cụ Agent |
| **Subfield** | AI Agent Security + Cybersecurity |
| **Research problem** | If the *agent* can influence how events are labelled (e.g. by choosing tool names), can the label-based analysis be subverted? |
| **Nearest literature** | P-NEUROTAINT; P-PACE; the instrumentation-trust literature. |
| **Scientific gap** | Real but unverified; the trust boundary of agent instrumentation is under-specified in the literature. |
| **Base algorithm** | The instrumented runtime's labelling. |
| **Limitation** | Unspecified trusted computing base. |
| **Candidate improvement** | A formal trusted-computing-base specification + a sound label-assignment protocol + an adversarial evaluation. |
| **Mathematics** | Security models; trust bootstrapping; information-flow control. |
| **Candidate theorem** | Soundness of the monitor under the specified TCB. |
| **Difficulty** | Medium |
| **Solo feasibility** | Medium |
| **52-week feasibility** | Yes — **as the security-model section of C-1** (mandatory condition M8) |
| **Career value** | **High** (AI Security Engineer roles value exactly this) |
| **Q2 fit** | Medium–high |
| **Overlap risk** | Low–medium |
| **Failure risk** | Low |
| **Scope reduction** | Available. |
| **STATUS** | ❌ **Not selected separately — it is the *threat model* of C-1** (Reviewer 3's M8). |

---

### C-9 ★ Certified Absence for Multi-Agent Systems: Inter-Agent Flow Constraints in Append-Only Protocol Traces

| Field | Assessment |
|---|---|
| **English title** | Sound Certified Absence for Multi-Agent Interaction Flows in Append-Only Protocol Traces |
| **Vietnamese title** | Chứng minh Vắng Mặt cho Luồng Tương Tác Đa Agent trên Dấu Vết Giao Thức Tăng Dần |
| **Subfield** | AI Agent Security + Multi-Agent Systems |
| **Research problem** | Certify that agent \(A\) cannot influence agent \(B\) through the message-passing protocol. |
| **Nearest literature** | Multi-agent communication-trust literature; P-NEUROTAINT (single agent). |
| **Scientific gap** | Plausible but **not verified** — a negative search result. |
| **Base algorithm** | C-1's index over the union of the agents' provenance graphs. |
| **Limitation** | Cross-agent edges break the single-session append-only assumption. |
| **Candidate improvement** | Extend the frontier to a federated, multi-agent setting with per-agent epochs. |
| **Mathematics** | Distributed systems; epoch/failure models; distributed fixpoints. |
| **Candidate theorem** | Soundness under partial synchrony. |
| **Difficulty** | **High** |
| **Solo feasibility** | Low |
| **52-week feasibility** | **No** |
| **Career value** | High |
| **Q2 fit** | Medium |
| **Overlap risk** | Medium |
| **Failure risk** | High |
| **Scope reduction** | Would remove the interesting part. |
| **STATUS** | ❌ **Deferred.** Named as future work. |

---

### C-10 ★ Certified Absence with Deletions: Partially Dynamic Sound Indexing for Agent Memory Revocation

| Field | Assessment |
|---|---|
| **English title** | Certified Absence under Deletion: Sound Partially Dynamic Indexing for Revocable Agent Provenance |
| **Vietnamese title** | Chứng minh Vắng Mặt Khi Có Xóa: Chỉ Mục Động Một Phần Cho Provenance Có Thu Hồi |
| **Subfield** | Dynamic Graph Algorithms + AI Agent Security |
| **Research problem** | Maintain sound certified absence when edges are *removed* (memory revocation, source re-classification). |
| **Nearest literature** | P-SEAINC (append-only); the dynamic-graph indexing literature. |
| **Scientific gap** | Real — the append-only assumption excludes revocation. |
| **Base algorithm** | C-1's index + epoch invalidation. |
| **Limitation** | Revocation forces a full rebuild in our design. |
| **Candidate improvement** | Incremental frontier *shrinking* with re-verification of saturation. |
| **Mathematics** | Non-monotone fixpoints; incremental data structures; amortised analysis with deletions. |
| **Candidate theorem** | Amortised bound with deletions (the hard part). |
| **Difficulty** | **High** |
| **Solo feasibility** | Low–medium |
| **52-week feasibility** | **No** as the primary topic; yes as an *extension* |
| **Career value** | High |
| **Q2 fit** | Medium–high |
| **Overlap risk** | Medium |
| **Failure risk** | High |
| **Scope reduction** | The epoch mechanism (coarse but sound) — already inside C-1. |
| **STATUS** | ❌ **Deferred**; the epoch mechanism is included in C-1 as an explicitly-limited extension. |

---

### C-11 ★ Certified Absence for Tool-Use Authorisation: Integrating with Capability-Based Agent Security

| Field | Assessment |
|---|---|
| **English title** | Certified Absence for Tool-Use Authorisation: Integrating Sound Negative Certificates with Capability-Based Agent Security |
| **Vietnamese title** | Chứng minh Vắng Mặt cho Phân Quyền Dùng Công Cụ: Tích Hợp Chứng Chỉ Âm Tính Chắc Chắn với Bảo Mật Dựa Trên Năng Lực |
| **Subfield** | AI Agent Security + Cybersecurity |
| **Research problem** | Use certified absence to make capability/authorisation decisions cheaper *and* to justify denials with a proof. |
| **Nearest literature** | P-CAMEL (capability minimization); P-AGENTARMOR/GUARD/VERIGUARD; the capability-security literature. |
| **Scientific gap** | Plausible but unverified. |
| **Base algorithm** | Capability/authorisation policies (CaMeL-style). |
| **Limitation** | Policy evaluation is per-request; no reuse of causal analysis. |
| **Candidate improvement** | Use the certified-absence frontier to short-circuit authorisation checks and to produce an *explainable denial* ("no influence path exists"). |
| **Mathematics** | Logic; policy reasoning. |
| **Candidate theorem** | Equivalence of the short-circuited decision with the full decision. |
| **Difficulty** | Medium |
| **Solo feasibility** | Medium |
| **52-week feasibility** | Yes |
| **Career value** | High |
| **Q2 fit** | Medium |
| **Overlap risk** | **Medium-High** |
| **Failure risk** | Medium |
| **Scope reduction** | Available. |
| **STATUS** | ❌ **Not selected.** Overlaps C-1's applied contribution without adding a distinct algorithmic core; best deployed as a *demonstration* in C-1's evaluation. |

---

### C-12 ★ Benchmark Contribution: A Public Suite for Sound-Negative Partial Reachability Indexing

| Field | Assessment |
|---|---|
| **English title** | A Reproducible Benchmark for Sound-Negative Partial Reachability Indexing on Agent Provenance Graphs |
| **Vietnamese title** | Bộ Chuẩn Đánh Giá Tái Lập Được cho Chỉ Mục Reachability Âm Tính Chắc Chắn trên Đồ Thị Provenance Agent |
| **Subfield** | Systematic methodology + Algorithmic AI Security |
| **Research problem** | The field lacks a benchmark measuring **soundness** of negative answers (not just speed/recall). |
| **Nearest literature** | No benchmark found for the sound-negative property. |
| **Scientific gap** | **Real.** |
| **Base algorithm** | n/a (methodological). |
| **Limitation** | Existing benchmarks measure time and recall, not soundness violations. |
| **Candidate improvement** | A benchmark + a fuzzing protocol + an oracle suite (brute-force, path enumeration, SMT) that reports **unsound-negative counts**. |
| **Mathematics** | — |
| **Candidate theorem** | — |
| **Difficulty** | Low–medium |
| **Solo feasibility** | High |
| **52-week feasibility** | Yes |
| **Career value** | Medium–high (a dataset + harness is a citable artefact) |
| **Q2 fit** | Low alone; high **as a companion artefact** |
| **Overlap risk** | Low |
| **Failure risk** | Low |
| **Scope reduction** | — |
| **STATUS** | ❌ **Not selected as a standalone paper — adopted as C-1's experimental infrastructure and its released artefact.** This is a deliberate choice: a benchmark paper alone rarely reaches Q2, but a benchmark *accompanying* a strong algorithm paper is highly valued by reviewers. |

---

## Part III — The candidate set that was scored

| ID | Short name | Subfield | Status |
|---|---|---|---|
| **C-1** | **SARC / APEX** | Algorithmic AI Security + Graph-Based AI Security | ✅ **SELECTED** |
| C-2 | Cross-Session Certified Absence | AI Agent Security + Formal Verification | Deferred |
| C-3 | Provably-Sound LLM-Check Cost Control | AI Agent Security + Formal AI Security | Folded into C-1's framing |
| C-4 | Taint-Mode Lattices | Formal Verification | Deferred |
| C-5 | Adversarially Robust Indexing | Adversarial ML | Folded into C-1's proof obligations |
| C-6 | Certified Absent Subgraphs | Graph-Based AI Security | Deferred (second paper) |
| C-7 | Budgeted Certification | Optimization for AI Security | Folded into C-1 (R1/R2, E2) |
| C-8 | Adversarial Prompt Provenance | AI Agent Security + Cybersecurity | Folded into C-1's threat model |
| C-9 | Multi-Agent Certified Absence | Multi-Agent Systems | Deferred |
| C-10 | Certified Absence with Deletions | Dynamic Graph Algorithms | Deferred (epoch mechanism in C-1) |
| C-11 | Tool-Use Authorisation | AI Agent Security + Cybersecurity | Deferred (demonstration in C-1) |
| C-12 | Benchmark Suite | Systematic Methodology | Folded into C-1's artefact |

**Total candidates: 12 new + 7 re-evaluated = 19.** Scored in `SCORING_MATRIX.csv`.
