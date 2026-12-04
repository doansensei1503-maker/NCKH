# Theorem Candidates — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03

Legend for status:
**[P]** = proved in this workspace (proof + machine verification where applicable).
**[L]** = already in the literature (cited; not a contribution).
**[O]** = open — the research contribution.
**[H]** = hypothesis / conjectured, not yet supported.

---

## Part 1 — Established results (proved here, or already known)

### Theorem A.1 — Soundness of the label-closure certificate **[P]**

*Statement.* Let \(G\) be a provenance DAG, \(s\ne t\in V\), and \(\Psi\subseteq\Sigma\).
If \(\Psi\cap U(s)=\varnothing\) then \(Q(s,t,\Psi)=\texttt{false}\), where
\(U(s)=\{\ell(e): e \text{ lies on some path from } s\}\).

*Proof.* Given in `DEFINITIONS.md` §4. Contrapositive of "the first edge of any \(s\to t\) path
carries a label in \(\lambda(P)\subseteq\Psi\), and that label lies in \(U(s)\)".

*Status:* Proved and machine-verified. See `COUNTEREXAMPLES.md` §2.

### Theorem A.2 — Degenerate case \(s=t\) **[P]**

*Statement.* With the zero-length-path convention, \(Q(s,s,\Psi)=\texttt{true}\) for every \(\Psi\).
Hence the closure certificate is sound **only** for \(s\ne t\); the number of unsound certificates
in the naive implementation equals the number of \(s=t\) queries.

*Verification.* 2 889 unsound triples in the experiment, **all** of the form \(s=t\). After the
guard, 0 unsound.

### Proposition 3.3 — Minimal-family exactness **[P]**

*Statement.* \(Q(u,v,\Psi)=\texttt{true}\iff \exists S\in\mathcal{M}(u,v): S\sqsubseteq\Psi\).

*Status:* Proved. This is the bridge between the *query* and the *index*.

### Corollary 3.4 — Exponential family size **[P]**

*Statement.* \(|\mathcal{M}(u,v)|\) can be \(\binom{k}{\lfloor k/2\rfloor}\).

*Consequence:* exact per-pair storage is infeasible for large \(k\); a bounded summary is required.

### Lemma A.5 — Complete target-aware index is exact **[P]**

*Statement.* Storing \(\mathcal{F}(s,t)\) exactly certifies FALSE **iff** the truth is FALSE
(CAR = 100 %, sound).

*Status:* Proved + measured (prototype CAR = 100 %, 0 unsound, on \(n = 60,120,240\)).

### Lemma A.4 — Weakness of the node-local certificate **[P]**

*Statement.* \(\mathcal{I}_{\mathrm{LC}}\) certifies FALSE only when **no** label of \(\Psi\)
occurs on **any** path from \(s\). Strictly weaker than truth: there are \((s,t,\Psi)\) with
\(Q=\texttt{false}\) but \(\Psi\cap U(s)\neq\varnothing\).

*Measured:* CAR 26.5 %–39.0 % on random DAGs with \(k=4\).

### Proposition 6.3 — Certified absence ⇒ sound skip **[P]**

*Statement.* If a sound index certifies FALSE for a sink \(t\) against **every** untrusted source
in the episode, then no policy-relevant flow reaches \(t\), and the monitor may soundly skip the
expensive sink-time causal analysis.

*Status:* Proved. This is the applied contribution.

### [L] Known literature results we rely on (not contributions)

| Id | Result | Source |
|---|---|---|
| L1 | DLCR stores \(O(\|V\|\cdot\|E\|)\) entries; exact path-constrained index | Chen, Peng, Wang, Yu — PVLDB 15(8), 2022 |
| L2 | P2H+ stores \(O(n^2)\) entries; **complete** 2-hop index for alternation-based (label-constrained) queries | Peng, Zhang, Lin, Qin, Zhang — PVLDB 13(6), 2020 |
| L3 | Landmark index: partial index for path-constrained reachability, **may return false negatives** | Valstar, Fletcher, Yoshida — SIGMOD 2017 |
| L4 | Landmark index uses per-pair label sets with per-node label budgets | Valstar, Fletcher, Yoshida — SIGMOD 2017 |
| L5 | Tree-Cover / GRAIL: label-covering schemes for path queries; **partial, no false negatives**, DAG only | Yıldırım, Chaoji, Zaki — PVLDB 3(1–2), 2010 |
| L6 | Bloom-filter labels: false positives (i.e. false *positives* for reachability) | Bloom, 1970 |
| L7 | DBL & O'Reach: **partial 2-hop** indexes; DBL on general graphs supports **insertion only** | Lyu, Li, He, Gong — DBSAA 2021; Hanauer, Schulz, Trummer — ACM JEA 2022 |
| L8 | PACE: provenance graphs are append-only within an episode | arXiv 2610.01349, Def. 1 |
| L9 | NeuroTaint DCPG: constructed incrementally | arXiv 2604.23374, §4.1 |
| L10 | TTP: cross-session soundness recall collapses 100 % → 3 %; containment = DAG traversal; write-side accumulation quadratic | Zenodo 10.5281/zenodo.20793383 — **chưa đọc toàn văn**, chỉ metadata |

> ⚠️ **ĐÃ SỬA LỖI (2026-12-04):** bảng cột "Nguồn" trong bản gốc gán sai tác giả cho
> L1, L2, L5, L6, L7 — trong đó "Comin & Petri, ICALP 2019" (cho DLCR),
> "Ferragina et al., ICALP 2020" (cho P2H+), "Ferragina et al., ICALP 2019" (cho GRAIL)
> và "Barati et al." (cho DBL) đều **không tồn tại** với nội dung đó.
> Đã xác minh lại qua Crossref/arXiv + danh mục tham khảo gốc của CSUR.
>
> ⚠️ **Lưu ý về L2:** bản gốc mô tả P2H+ là "answers reachability but **not** path-constrained
> reachability" — **SAI**. P2H+ là chỉ mục **cho truy vấn alternation-based**, tức là **có**
> ràng buộc nhãn. Mô tả này đã sửa ở trên.
>
> ⚠️ **L10:** bản gốc quy "TTP: cross-session taint tracking…" — đúng về mặt *ý nghĩa* nhưng
> sai về *tiêu đề*. Công trình thật là *"Transitive Taint Propagation for Shared Agent
> State: An Empirical Evaluation"* (Andre Byrd). Các số liệu trích dẫn (100 % → 3 %) **chưa
> được kiểm chứng** vì toàn văn chưa được đọc — cần đọc trước khi dùng trong bản thảo.

---

## Part 2 — Open contributions (the paper's theorems)

### Theorem R1 — Lower bound for sound certified absence **[O]**

**Hypothesis.** Let \(\mathcal{J}\) be any sound index for LCR queries on append-only labelled
DAGs, and let \(\mathcal{W}\) be a query workload. Then there exist instances on which

\[
|\mathcal{J}| \;\ge\; \Omega\!\left(n \cdot \binom{k}{\lfloor k/2\rfloor}\right)
\]

entries are necessary to certify all genuinely-absent queries (i.e. to achieve CAR = 1), and
for CAR \(\ge 1-\varepsilon\) a bound of \(\Omega\!\left(n\cdot \binom{k}{k/2}\cdot \varepsilon^{\dots}\right)\)
entries is necessary.

**Why this is plausible.** Corollary 3.4 shows the *truth* requires exponential description per
pair. Any sound index must distinguish the "all label sets are admissible" case from the
"only these are" case, so it must encode a family whose antichain can be exponentially large.

**Known partial results.** Landmarks (L3) already show a space/recall trade-off exists but with
*unsound* (false-negative) negatives. We need the *sound* analogue.

**Proof strategy.**
1. Reduction from **Set Cover / Hitting Set**: construct a DAG in which certifying the absence
   of a query \(Q(s,t,\Psi)\) amounts to showing that no member of a family
   \(\{\Psi_1,\dots,\Psi_p\}\) is contained in \(\Psi\). Then a sound index is a hitting-set
   certificate system; the space needed to certify all negatives relates to the size of the
   hitting set.
2. Information-theoretic argument: a sound index of size \(B\) distinguishes at most \(f(B)\)
   distinct "absence profiles" of a vertex pair, so the adversary picks a graph whose profile
   count exceeds \(f(B)\).
3. Communication-complexity style reduction: a sound index that certifies absence for a query
   must transmit a proof distinguishable from the true-positive instance.

**Status:** **NOT PROVED.** Requires: (a) a precise query-workload model, (b) an explicit
adversary construction, (c) a counting argument. Target: a *restricted* theorem (e.g. \(k=3\) or
\(k=4\), or bounded-width label alphabets) provable in the timeframe. See §"Fallback" below.

### Theorem R2 — Budget-optimal partial index **[O]**

**Hypothesis (construction).** There is an index \(\mathcal{I}_B\) with

* \(|\mathcal{I}_B| = O\bigl(n\cdot k\cdot B\bigr)\) entries (or similar),
* soundness (Theorem A.1-style argument generalised),
* \(\text{CAR}(\mathcal{I}_B) \ge \varphi(B,k)\) where \(\varphi\) is monotone increasing in \(B\),
* and \(\varphi(B,k) \to 1\) as \(B\to\infty\).

**Candidate mechanism (this is the algorithmic core — see `05_ALGORITHM/PROPOSED_ALGORITHM.md`).**
The central idea: instead of storing the full antichain \(\mathcal{M}(s,t)\), store a **bounded
witness set** \(W(s,t)\subseteq 2^\Sigma\) together with a **closure map**, such that

* every stored witness is a *true* path-label set (so the index can always answer TRUE for it), and
* the *absence* of any \(S\in\mathcal{M}(s,t)\) with \(S\sqsubseteq\Psi\) is certified by a
  **label-closure over the joint (source, target) signature**.

**Why the node-local closure fails and the joint signature succeeds.** The node-local test
\(\Psi\cap U(s)=\varnothing\) treats all out-neighbours of \(s\) as equivalent. But reachability
from \(s\) to \(t\) is determined by the *joint* structure: which labels can reach \(t\) *from
\(s\)*. Concretely define the **joint reachability label set**

\[
U(s,t) \;:=\; \{\, \ell(e) : e \text{ lies on some path from } s \text{ to } t \,\}.
\]

Then a *stronger, still sound* certificate is

\[
\Psi \cap U(s,t) = \varnothing \;\Longrightarrow\; Q(s,t,\Psi)=\texttt{false}
\quad(s\ne t).
\]

Wait — this is trivially the same argument as A.1 and it is **also sound** (same proof). But is it
*useful*? \(U(s,t)\) requires computing reachability, which is what we are trying to avoid. The
crux: **we compute a *conservative over-approximation* \(\widehat{U}(s,t)\supseteq U(s,t)\) cheaply,
such that the test \(\Psi\cap\widehat{U}(s,t)=\varnothing\) still fires often.**

This is the right formulation and it is the crux of the contribution.

**Proof strategy.** Soundness of the joint test follows from the A.1 argument with \(U(s,t)\) in
place of \(U(s)\), provided \(\widehat{U}(s,t)\supseteq U(s,t)\) — *over*-approximation is
exactly the safe direction. The construction's correctness reduces to proving that the computed
\(\widehat{U}\) indeed over-approximates.

### Theorem R3 — Amortised update bound **[O]**

**Hypothesis.** Under \(m\) edge insertions into a DAG on \(n\) vertices, \(\mathcal{I}_B\) is
maintained with total update time \(O(m\cdot \alpha(k,B) + n\cdot k\cdot B)\) where
\(\alpha(k,B)\) is the amortised per-insertion cost of the maintenance scheme, and per-query
latency is \(O(k + \text{lookup cost of the witness set})\).

**Candidate schemes to compare.**
* *Recompute-on-policy-change*: rebuild lazily; cost \(O(\text{one reverse-topological pass})\).
* *Incremental closure*: maintain \(U\) values in reverse topological order; but insertion can
  invalidate the topological order.
* *Amortised fixpoint / worklist*: recompute only the affected region; the affected region is
  bounded by the "dirty set" of ancestors of the inserted edge's head.
* *Label-budget trick (from landmarks, L4)*: allocate per-node label budgets and drop
  overflowing labels — **but dropping labels breaks soundness**; see §"Critical distinction".

### Theorem R4 — When is certified absence possible at all? **[O]**

**Characterisation.** For which graphs \(G\) and queries \((s,t,\Psi)\) is there a *cheap* sound
certificate of absence? Trivially, if \(s\) has no out-edges at all, or if \(t\) has no in-edges.
More interesting: the characterisation in terms of **label connectivity** between the
\(\Psi\)-labelled subgraph.

**Proposed formulation.** Let \(G^{\Psi}\) be the \(\Psi\)-restricted subgraph. \(Q(s,t,\Psi)=\texttt{false}\)
means \(t\notin\mathrm{reach}_{G^{\Psi}}(s)\). A certificate of absence is a proof that the
\(\Psi\)-restricted search from \(s\) does not reach \(t\). The cheapest such proofs are:
* *empty-frontier*: no out-edge of \(s\) has label in \(\Psi\) (the A.1 case);
* *dead-end*: every \(\Psi\)-reachable vertex from \(s\) has no \(\Psi\)-labelled out-edge and is
  not \(t\);
* *cut*: a small vertex cut in \(G^\Psi\) separating \(s\) from \(t\), expressed as a
  "label-cut certificate".

**The interesting case is the third**, and it suggests the algorithmic idea: store **small
label-cuts** (or "barriers") per query, so that absence is certified by exhibiting a barrier
rather than by exploring.

### Theorem R5 — Security instantiation: certified skip saves real cost **[O, empirical]**

**Statement to be tested.** On public agent traces with a runtime IFC monitor in the loop,
replacing the per-sink fallback analysis by a sound certified-absence skip yields
(a) **zero** increase in missed taint flows, and (b) a measurable reduction in end-to-end monitor
latency / LLM-call count.

**Predicted effect.** If CAR ≈ 0.5–0.8 at a moderate budget, then the number of sink-time
LLM probes falls by the same factor on the certified-absent queries. This is the metric that
matters to an AI-security practitioner, and it is the metric NeuroTaint's heuristic aims at
without a guarantee.

---

## Part 3 — Critical distinctions the paper MUST make (reviewer requirements)

These are the traps a reviewer will probe. Each must be addressed explicitly.

### D1. Sound negatives vs. false negatives — the opposite of the usual graph-index trade-off

In classic graph indexing, "partial index" usually means *may return false positives* (Bloom
filters) or *may return false negatives* (landmarks, L3). Our requirement is the **exact
opposite**: we may answer UNKNOWN, but a FALSE must be **provably true**.

Therefore: **the landmark index (L3) is NOT a competitor that we beat — it is a competitor that we
beat on a different axis.** It answers path-constrained queries with sublinear time but *may
report absence when a path exists* — an unsound negative for security. We must state this
explicitly, and we must show that our index's FALSE answers are *stronger* than landmarks' (we
never lie), while ours may be slower or answer UNKNOWN more often. The comparison is a
**Pareto frontier**, not a domination claim.

### D2. The label-budget trick is unsound for our purpose

Landmarks (L4) control space by dropping labels when a per-node budget is exceeded. This yields
*unsound* negatives (dropped labels ⇒ an admissible path may be hidden ⇒ an absence is wrongly
certified). For security, unsound is fatal. Our construction must therefore use a **sound**
space-control mechanism: e.g. *drop whole queries* rather than *drop labels*; or maintain a
**coarser but complete** summary (like a "maximal label-set" summary) whose loss is *provably
only* in CAR, not in correctness.

### D3. We are not "combining two existing algorithms"

The combination of 2-hop-style reachability with label filtering is known (DLCR is precisely
label-constrained 2-hop indexing). Our contribution must be stated as: **a new sound-negative
partial-index family with a matching budget/CAR trade-off and a security-driven instantiation** —
not as "we combine A and B".

### D4. "Append-only" is a domain fact, not a convenience

We must cite PACE (arXiv 2610.01349) and NeuroTaint (arXiv 2604.23374) explicitly to show the
model is imposed by the domain, and we must state the revocation/epoch extension honestly as an
approximation.

### D5. The zero-length path must be handled

Theorem A.2: \(s=t\) is a genuine counterexample to the naive closure certificate. We have
already found it, quantified it, and fixed it. This is a *strength* — it shows the proof was
stress-tested — and must be reported.

---

## Part 4 — Fallback plans (if the main theorems fail)

The reviewer (see `09_PEER_REVIEW/`) insists on a **provable instance**, not a full-general
claim. Ordered fallbacks:

| Fallback | Statement | Feasibility |
|---|---|---|
| **F1** | Theorem R1 restricted to \(k=3\): a counting/entropy lower bound | Medium; a clean pigeonhole argument is plausible |
| **F2** | Theorem R2 restricted to a **laminar label algebra** (labels organised in a tree; admissible sets are downward-closed subtrees) | High; closure computation becomes a tree-ancestor test, cheap and provable |
| **F3** | Theorem R2 restricted to **single-source policies** (all queries share the same \(\Psi\) and the same source set) | High; becomes a per-policy reachability-with-witness problem |
| **F4** | Theorem R3 with a **recompute-on-change** update rule: \(O(m\cdot n)\) worst case but amortised \(O(m)\) per insertion with periodic rebuilds | High; a real, honest amortised bound |
| **F5** | Theorem R5 alone, as an **empirical systems paper**: sound certified absence + measured monitor saving, with the theory limited to soundness proofs | High; a publishable contribution on its own for a strong Q2 venue |

**F5 is the guaranteed fallback**: it requires only the already-proved soundness (Theorem A.1) and
the target-aware certificate, plus an empirical study. The theory ambitions (R1–R4) are upside.

---

## Part 5 — Proof-status ledger (to be updated as work proceeds)

| Item | Claim | Status | Evidence |
|---|---|---|---|
| A.1 | Closure certificate sound for \(s\ne t\) | **PROVED** | proof in `DEFINITIONS.md`; `_tools/verify_theorem.py` |
| A.2 | \(s=t\) degenerate case | **PROVED** | `_tools/verify_theorem.py` §2 |
| A.3 | \(\mathcal{I}_{\mathrm{LC}}\) sound | **PROVED** | `DEFINITIONS.md` §4 |
| A.4 | Closure certificate weak (26.5–39.0 % CAR) | **PROVED** | `_tools/verify_theorem.py` §2 |
| A.5 | Complete target-aware index exact (100 % CAR) | **PROVED** | `_tools/proto_target_aware.py` |
| A.6 | Target-awareness required | **PROVED** | Proposition 6.3 |
| 3.3 | Minimal-family exactness | **PROVED** | `DEFINITIONS.md` §3 |
| 3.4 | Exponential family size | **PROVED** | `DEFINITIONS.md` §3 |
| R1 | Space lower bound | **OPEN** | target |
| R2 | Budget-optimal construction | **OPEN** | target |
| R3 | Amortised update | **OPEN** | target |
| R4 | Characterisation | **OPEN** | target |
| R5 | Security instantiation | **OPEN** | target |

*Nothing in this table may be presented in the paper as an established result unless it appears as
**[P]** with a proof or machine verification attached.*
