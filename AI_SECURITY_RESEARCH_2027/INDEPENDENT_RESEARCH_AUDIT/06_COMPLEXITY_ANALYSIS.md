# 06 — Complexity Analysis (Corrected)

**Date:** 2026-12-03 · **Supersedes** `04_MATHEMATICAL_MODEL/COMPLEXITY_ANALYSIS.md` §2.9 and
the cost claims in `05_ALGORITHM/ALGORITHM_COMPARISON.md`.

**Mandate:** *"Do not assume O(1) amortised updates. Derive the actual complexity under explicit
assumptions."*

This document does that. Every bound states its assumptions, and the bounds that the original
design claimed but could not support are corrected.

---

## 1. Notation and assumptions

| Symbol | Meaning |
|---|---|
| \(n=|V|\) | vertices |
| \(m=|E|\) | edges (after all insertions) |
| \(k=|\Sigma|\) | label alphabet size |
| \(p=|\Pi|\) | number of policies |
| \(q\) | number of queries |
| \(g\) | group size (queries sharing one \((s,\Psi)\)) |
| \(\kappa_\Psi\) | \(=\|F_\Psi(s)\|\) — the size of the \(\Psi\)-frontier of source \(s\) |
| \(\kappa\) | \(\max_\Psi \kappa_\Psi\) |
| \(d^-, d^+\) | in-degree, out-degree |
| \(c_{\max}\) | max cached per-source frontiers per policy |
| \(R\) | the number of **rebuilds** (a source evicted and later re-queried) |

### Assumptions (stated explicitly, as required)

| # | Assumption | Status |
|---|---|---|
| **A1** | The graph is a **DAG**; the provenance model is append-only. | T3 in the workspace; enforced by the cycle check at insertion. |
| **A2** | Insertions only. No deletions. | T1/T2. **Load-bearing** — see §7. |
| **A3** | \(k\le 64\), so \(U[v]\) fits in a machine word. | F8 in the workspace. |
| **A4** | The workload is a sequence of operations: insert / query / batch / policy-change. | — |
| **A5** | Policies are **static** except for explicit `AdvancePolicy` events. There are \(p_{\text{rev}}\) such events. | T4. |
| **A6** | The frontier is built **lazily**, on the first query for a \((s,\Psi)\). | Design choice. |
| **A7** | The frontier cap is `kappa_cap`; exceeding it abandons the frontier. | F5. |
| **A8** | The cache holds at most \(c_{\max}\) frontiers per policy, with LRU eviction. | Design choice. |

**A note on A5:** the workspace says "1–3 policies". The bounds below hold for any \(p\).

---

## 2. The single structural fact everything rests on

> **Monotonicity (A2).** Under append-only insertion,
> \(F_\Psi^{\text{new}}(s)\supseteq F_\Psi^{\text{old}}(s)\) and
> \(U_{\text{true}}^{\text{new}}(v)\supseteq U_{\text{true}}^{\text{old}}(v)\).

This gives two consequences:

* **Frontier entries are charged once per epoch.** A vertex \(w\) enters \(F_{s,\Psi}\) at most
  once while that frontier is cached. (If the frontier is evicted and rebuilt, the charge is
  repeated — this is why \(R\), the rebuild count, appears in the totals.)
* **Closure labels are charged once per vertex.** A label is added to \(U[v]\) at most once.

**Both are "at most once" facts, not "amortised \(O(1)\)" facts.** The difference is the
per-insertion *scan* cost, which is not constant.

---

## 3. Per-operation bounds

### 3.1 `InsertEdge(u, v, ℓ)`

| Component | Cost | Justification |
|---|---|---|
| Cycle check | \(O(\text{affected region})\) | DFS from \(v\) looking for \(u\) |
| Adjacency update | \(O(1)\) amortised | CSR with slack, or amortised doubling |
| `IncrementalClosureUpdate` | \(O(A_u)\) | \(A_u\) = affected ancestor region; each changed \((x,\delta)\) charged to one edge scan |
| Staleness marking | \(O(c_{\max}\cdot p + d^-(u))\) | conservative over-marking |

**Total:** \(O(A_u + c_{\max}p + d^-(u))\).

> **The workspace's claim was \(O(\deg(u)\cdot p)\) — i.e. effectively \(O(1)\). That is wrong
> on two counts:** (i) the closure update is not free (it was not performed at all in the
> original), and (ii) the original's staleness marking used a **reachability query** (F-07),
> which is \(O(\kappa)\), not \(O(1)\).

**The refined marking.** The conservative marking cost \(O(c_{\max}p)\) can be reduced to
\(O(\#\{\text{sources whose frontier contains } u\})\) by maintaining an inverted index
`contains[u] = { (s,Ψ) : u ∈ F_{s,Ψ} }`. This is recommended and reduces the per-insertion cost
to \(O(d^-(u) + |contains[u]| + A_u)\).

### 3.2 `IncrementalClosureUpdate` — the amortised bound

**Per insertion:** \(O(A_u)\), where \(A_u\) = the number of \((x,\delta)\) pairs actually changing
\(U[x]\).

**Over the whole stream:**

Each label \(\ell\) enters \(U[x]\) at most once, for each \(x\). So the total number of
\((x,\delta)\) changes is at most \(n\cdot k\). Each change triggers a scan of \(d^-(x)\). Thus

\[
\text{Total closure cost} \;\le\; O\!\left(\sum_x k\cdot d^-(x)\right)
   \;=\; O(k\cdot m).
\]

Hence:

\[
\boxed{\text{Total closure maintenance over the stream} = O(mk + nk)}
\]

**The original design claimed \(O(m + nk|\Pi|)\) for the *whole* update, because it did not
maintain the closure at all.** The \(k\) factor is the price of soundness (V1).

*Is the \(k\) factor tight?* In the worst case, yes: a vertex whose closure grows one label at a
time triggers \(k\) separate propagations. In practice the propagation batches the delta set and
is much cheaper. **The paper should report the measured cost, not just the bound.**

### 3.3 `GrowFrontier(s, Ψ)`

| Case | Cost |
|---|---|
| Cold (no cached frontier) | \(O(\kappa_\Psi + d^+(s))\) — one traversal of \(G^\Psi\) from \(s\) |
| Resume (stale frontier, cached) | \(O(W)\) where \(W\) = the number of **newly added** vertices |
| Abandoned (exceeds cap) | \(O(\kappa_\Psi)\) then discard |

**Amortised over an epoch (while the frontier stays cached):**

Each vertex enters \(F\) at most once. Each entry is charged to one edge scan. So the total
growth work for a given \((s,\Psi)\) over one epoch is

\[
O\!\left(\sum_{v\in F} d^+_\Psi(v)\right) \;\le\; O(m).
\]

And this is *per source per policy*. Summing over all cached frontiers in an epoch:

\[
\text{Total frontier growth} \;=\; O(R_{\text{epoch}}\cdot m)
\]

where \(R_{\text{epoch}}\) is the number of (source, policy) pairs active in the epoch.

> **This is the honest amortised bound, and it is materially weaker than the workspace's
> \(O(m + nk|\Pi|)\).** The workspace's bound was for a *single* source's frontier, silently
> generalised to all sources.

**The rebuild term \(R\).** If a frontier is evicted and later rebuilt, the work is repeated. Over
the whole stream, the total growth cost is

\[
\text{Total growth} \;=\; O\!\left(\sum_{\text{epochs}} R_{\text{epoch}}\cdot m\right).
\]

**This is a genuine weakness and must be measured.** The mitigation is that a source evicted and
re-queried pays only the *new* region (the frontier is rebuilt from scratch, so it pays the full
\(\kappa\) again — unless a cheaper "restart from the old seed" strategy is used).

**A better eviction strategy:** instead of evicting the whole frontier, evict the *cache slot*
but retain a **summary** (e.g. the closure \(U[s]\) and the set of members) that allows a
partial rebuild. This is an optimisation, not a correctness matter.

### 3.4 `Certify(s, t, Ψ)`

| Case | Cost |
|---|---|
| \(s=t\) | \(O(1)\) |
| Fast path fires (\(\Psi\cap U[s]=\varnothing\)) | \(O(1)\) |
| Frontier current | **\(O(1)\)** — a bitset test |
| Frontier stale | \(O(W)\) — the growth work; **amortised**, not worst-case |
| Frontier absent, cold | \(O(\kappa_\Psi)\) |
| Frontier abandoned | \(O(1)\) → UNKNOWN |

> **This is the correction to the workspace's headline claim.** The claim *"Certified query
> \(O(1)\)"* is true **only when the frontier is current**. The original design had no notion of
> currency, so the \(O(1)\) claim was **unconditionally** stated and was false (CE-1).

**The correct statement:**

> **Claim (corrected).** A certification query costs \(O(1)\) whenever the relevant frontier is
> current; otherwise it costs the growth work, which is **amortised** over the insertion stream.

This is still a valuable claim — it is the *batch* case that matters, and there the growth is
paid once per group and amortised over \(g\) queries.

### 3.5 `QueryBatch(Q)`

Let the workload partition into groups by \((s,\Psi)\), with group sizes \(g_1,\dots,g_h\).

\[
\text{Cost} \;=\; O\!\left(\sum_{i=1}^{h}\kappa_i + q\cdot O(1)\right)
\]

where \(\kappa_i\) is the growth cost for group \(i\).

**With a warm cache and current frontiers:** \(O(q)\) — every query is \(O(1)\).

**This is the regime the paper's amortisation claim lives in**, and it is real: the runtime
monitor evaluates a batch of sinks per episode.

### 3.6 `AdvancePolicy(Ψ_new)`

| Component | Cost |
|---|---|
| Delete affected frontiers | \(O(\#\text{cached frontiers}) = O(c_{\max}\cdot p)\) |
| Closure rebuild | **0** — the closure is policy-independent (corrected) |
| Topological re-sort | \(O(n+m)\) if the order is invalid |

The workspace claimed \(O(m+nk)\) per revision; the corrected cost is **lower**.

---

## 4. The end-to-end totals

### 4.1 Single policy, no revisions, no eviction

Let the workload have \(q\) queries over \(h\) distinct \((s,\Psi)\) groups, and let the graph
have \(m\) insertions.

\[
\boxed{
T_{\text{APEX}}
 \;=\;
 \underbrace{O(mk + nk)}_{\text{closure maintenance}}
 \;+\;
 \underbrace{O\!\left(\sum_{i=1}^{h}\kappa_i\right)}_{\text{frontier growth}}
 \;+\;
 \underbrace{O(q)}_{\text{queries}}
}
\]

where \(\kappa_i\) is the cost of building group \(i\)'s frontier (cold: \(O(\kappa_\Psi)\);
warm: \(O(W_i)\), the newly added region).

**Baseline (brute force):**

\[
T_{\text{BRUTE}} = O(q\cdot\kappa)
\]

### 4.2 The break-even condition

For a single group of \(g\) queries sharing \((s,\Psi)\):

\[
\text{APEX} = \kappa + g\cdot O(1),
\qquad
\text{BRUTE} = g\cdot\kappa.
\]

APEX is beneficial when

\[
\kappa + g \;<\; g\kappa
\quad\Longleftrightarrow\quad
g > \frac{\kappa}{\kappa - 1} \approx 1.
\]

> **Break-even condition (corrected).**
> **APEX is beneficial on a group iff \(g\ge 2\).**
> For \(g=1\), APEX costs at most \(\kappa + 1\) versus \(\kappa\) — a constant-factor loss of
> at most \((1+1/\kappa)\).

**For the whole workload:**

\[
\text{APEX beneficial} \iff
\sum_i \kappa_i < \sum_i g_i\kappa - q
\quad\iff\quad
\sum_i (g_i - 1)\kappa_i > q - \sum_i \kappa_i
\]

A simpler sufficient condition: **the mean group size \(\bar g = q/h\) exceeds 2.**

> **This replaces the workspace's false claim "APEX never costs more than brute force on any
> single query" (F-05/CE-7).** The workspace's own Red-Team review had already flagged this
> (mandatory condition M5) — but the false claim survived in two documents and was promoted to
> a pre-registered success criterion (P8), which would have guaranteed an experimental failure.

### 4.3 Multiple policies and revisions

With \(p\) policies and \(p_{\text{rev}}\) revisions:

\[
T_{\text{APEX}} = O\!\left(
   mk + nk
   + \sum_{\Psi}\sum_{i} \kappa_i^{(\Psi)}
   + q
   + p_{\text{rev}}\cdot c_{\max}p
\right)
\]

The frontier growth term scales with \(p\) because each policy has its own frontiers.

### 4.4 With eviction and rebuilds

Adding the rebuild term:

\[
T_{\text{APEX}} = O\!\left(
   mk + nk
   + \sum_{\text{epochs}} R_{\text{epoch}}\cdot m
   + q
\right)
\]

**This term dominates when rebuilds are frequent.** It is the key performance risk and must be
measured on real traces.

**Mitigation options** (in order of preference):
1. **Size-aware admission**: only cache a frontier if \(\kappa_\Psi\) is small relative to the
   expected group size \(g\). If \(g\) is unknown, use a decaying-credits scheme (as in
   Belady's MIN).
2. **Partial retention on eviction**: keep the closure and the frontier's seed so a rebuild
   resumes rather than restarts.
3. **Never evict** (unbounded space) — acceptable when \(n\) is small.

---

## 5. Space

| Component | Size | At \(n=10^5,\ m=5\cdot10^5,\ k=16,\ p=3,\ c_{\max}=64\) |
|---|---|---|
| `adj` + `rev` (CSR, packed) | \(O(m)\) | ≈ 8 MB |
| `U[v]` | \(n\times k\) bits | 200 KB |
| `contains[u]` inverted index | \(O(\text{frontier entries})\) | ≤ \(c_{\max}\cdot p\cdot n\) bits ≈ 2.4 MB |
| Frontiers | \(c_{\max}\cdot n\) bits per policy | ≈ 2.4 MB |
| Witness store | \(O(\#\text{stored paths})\) | the main knob |
| **Total (excl. witnesses)** | | **≈ 13 MB** |

**Compare with the alternatives:**

| Method | Space | Query |
|---|---|---|
| Brute force | \(O(n+m)\) | \(O(\kappa)\) |
| Complete target-aware index (Lemma A.5) | \(O(n^2\cdot 2^k)\) | exact |
| DLCR | \(O(n\cdot m)\) | exact |
| **Corrected APEX** | **\(O(m + c_{\max}pn)\) bits + witnesses** | \(O(1)\) amortised, partial |

**The corrected APEX is within a small constant of the brute-force baseline's space** while
providing \(O(1)\) amortised certifications. That is a strong and defensible position.

> **Important correction to the workspace's space analysis.** `COMPLEXITY_ANALYSIS.md` §4.1
> listed "\(C_\Psi\) (frontier set): \(n\) bits per policy" — i.e. **one** frontier per policy
> covering all sources. That is only possible with class sharing, which is unsound. The
> corrected per-source design with an LRU cap is the honest number, and it is **still small**
> because \(c_{\max}\) bounds it.

---

## 6. Comparison with the state of the art

| Method | Exact | Space | Query | Update | Notes |
|---|---|---|---|---|---|
| Brute force | ✔ | \(O(n+m)\) | \(O(\kappa)\) | — | oracle |
| BFS/DFS per query | ✔ | \(O(n)\) | \(O(\kappa)\) | — | — |
| **Memoisation (source, policy)** | ✔ | \(O(\#\text{pairs})\) | \(O(1)\) after first | rebuild on change | the strongest baseline |
| Node-local closure (LC) | partial | \(O(nk)\) bits | \(O(1)\) | \(O(m+nk)\) | CAR 26.5–39.0 % |
| DLCR (complete) | ✔ | \(O(nm)\) | \(O(m)\) worst | \(O(m)\) | expensive |
| P2H+ | ~ (false pos.) | \(O(n^2)\) | \(O(1)\) | — | not path-constrained |
| Landmark index | partial, **unsound negatives** | \(O(n^2 L)\) | \(O(L)\) | — | the closest prior art |
| **Corrected APEX** | **partial, sound negatives** | \(O(m+c_{\max}pn)\) bits | **\(O(1)\) amortised** | \(O(mk+nk+\cdots)\) | **this work** |

**Note on the "memoisation" baseline.** It is not in the workspace's baseline register but the
workspace's own Reviewer 2 asked for it (S6). It is arguably the **strongest** baseline: cache
the exact reachable set per (source, policy), which gives exact answers and \(O(1)\) queries —
at the cost of \(O(n^2)\) space and a rebuild on every relevant insertion. It deserves a
prominent place in the comparison, because APEX's advantage over it is precisely the
*sound-partial* nature: memoisation is exact but expensive; APEX is partial but sound and
bounded.

---

## 7. What breaks the bounds (the honest limitations)

| # | Condition | Effect |
|---|---|---|
| 1 | **Deletions are allowed** | The frontier can shrink. The "each vertex enters at most once" charge **breaks**: a vertex can enter and leave repeatedly, so the frontier growth is no longer amortised. The correct algorithm under deletions must re-verify saturation, which is a non-monotone fixpoint with no good amortised bound. **The append-only assumption is load-bearing.** |
| 2 | **Very frequent policy revisions** | Each revision deletes the frontiers, forcing rebuilds. The \(p_{\text{rev}}\cdot c_{\max}p\) term plus the rebuild term \(R\) can dominate. |
| 3 | **Very frequent eviction/rebuild cycles** | The \(R_{\text{epoch}}\cdot m\) term dominates. |
| 4 | **High label diversity \(k\)** | The closure maintenance cost \(mk\) grows; the antichain size grows as \(\binom{k}{k/2}\), so the *exact* alternative becomes even more expensive — this **helps** the relative position. |
| 5 | **A frontier reaching most of the graph** (\(\kappa\approx n\)) | The group must be large for break-even. This is the F4/F5 regime. |
| 6 | **Many distinct sources with small groups** | Every source pays a build; the amortisation never kicks in. **This is the worst case for APEX and it must be reported.** |

**Item 6 deserves emphasis:** the workload assumed by the paper (a runtime monitor evaluating
many sinks against the same few sources) is the *favourable* case. The paper must report the
unfavourable case too, and state the workload assumption explicitly.

---

## 8. The conditional lower bounds (workspace claims R1, R2 — still OPEN)

### 8.1 Space lower bound (R1) — still open, and the workspace's counting argument is flawed

The workspace states:

> "the number of distinct 'absence profiles' of a pair is at least \(2^{\binom{k}{k/2}}\) in the
> worst case, so an index of \(B\) bits per pair can distinguish at most \(2^B\) profiles,
> forcing \(B \ge \binom{k}{k/2}\)."

**Problems with this argument:**

1. **The counting is not a lower bound on the index size.** An index of \(B\) bits per pair
   distinguishes at most \(2^B\) *behaviours*, but an index need not *distinguish* profiles
   explicitly — it may encode them implicitly. The argument shows that an index which must
   *answer all \(2^k\) queries about a pair* needs \(\log_2(\#\text{profiles})\) bits **only if
   the index stores the profile explicitly**.
2. **The workload is undefined.** "In the worst case" over which queries? If the workload is a
   single query per pair, the lower bound collapses.
3. **The all-pairs regime changes the answer.** If the index must handle *all* pairs, the
   \(n^2\) multiplier must be accounted for — the workspace's own Reviewer 1 (R1.3) noted the
   lower bound "appears to be off by a factor of \(n\)".

**The correct statement, which is weaker but defensible:**

> **Claim (conditional, restated).** Let \(\mathcal{I}\) be a sound index that answers *every*
> query \((s,t,\Psi)\) for a fixed pair \((s,t)\) over all \(2^k\) policies, and let
> \(A(s,t)\subseteq 2^\Sigma\) be the set of admissible label sets. Then the index must be able
> to distinguish the \(2^{|A(s,t)|}\) possible "positive" policies from the rest. An explicit
> representation requires \(|A(s,t)|\) bits per pair; a non-explicit one requires, in the worst
> case, a monotone Boolean function of \(k\) variables, of which there are
> \(2^{\binom{k}{\lfloor k/2\rfloor}}\) (Dedekind's number), giving
> \(\log_2 2^{\binom{k}{\lfloor k/2\rfloor}} = \binom{k}{\lfloor k/2\rfloor}\) bits **if the
> function is stored as a truth table**.
>
> **This bounds the size of an *explicit* (truth-table) representation, not the size of any
> sound index.** Establishing a genuine lower bound for *any* sound index requires a decision-tree
> or communication-complexity argument, which is out of scope for this paper.

**Status: OPEN, and it should be demoted from a contribution to a remark.** (Mandatory
condition M3.)

### 8.2 Trade-off characterisation (R2) — still open

The workspace wants a characterisation of the CAR/space trade-off. **The audit's view: do not
attempt this in the full generality.** It is the hardest part of the paper and the evidence
(baseline measurements, prototype CAR) does not yet exist.

**A tractable restricted version** that the audit recommends as a fallback:

> **Restricted setting.** Let \(k=2\) (a binary label alphabet) and let the workload be a uniform
> random sample of \((s,t,\Psi)\). Characterise the certified-absence rate of the saturation
> certificate as a function of the frontier size \(\kappa_\Psi\) and the label distribution.

For \(k=2\) the minimal-family antichain has at most \(\binom{2}{1}=2\) elements, so the exact
index is small — and the gap between the exact and the frontier-based certificate is analysable
in closed form. **This is a publishable, honest, and achievable theorem.**

### 8.3 The conditional lower bound for dynamic reachability

The workspace's SETH-based observation is **correct and strategically important**:

> Since plain reachability is the special case \(\Psi=\Sigma\), SETH-based lower bounds for
> dynamic reachability apply to LCR.

**Implication for positioning:** do not attempt a sub-quadratic *complete* dynamic LCR index.
A partial index with \(O(1)\) amortised queries and near-linear updates is the right target.
**This should appear in the related-work/positioning section.** ✔

---

## 9. The honest summary table

| Claim | Workspace | Audit | Corrected statement |
|---|---|---|---|
| Certified query | \(O(1)\) | **Unconditional claim false** | \(O(1)\) **when the frontier is current**; amortised otherwise |
| Edge insertion | amortised \(O(1)\) | **False** | \(O(A_u + d^-(u) + |contains[u]|)\) |
| Total update | \(O(m+nk|\Pi|)\) | **Understated** | \(O(mk + nk + \sum_\Psi R\cdot m)\) |
| Frontier build | \(O(\kappa)\) per policy | **per (source, policy)** | \(O(\kappa_\Psi)\) per (source, policy) |
| Memory | \(O(n+m)\) words | **Understated** | \(O(m + c_{\max}pn)\) bits + witnesses — still small |
| "Never worse than brute force" | **claimed** | **FALSE** | Break-even: beneficial iff group size \(g\ge2\) |
| Batch query | \(O(\text{groups}\cdot\kappa+q)\) | Correct in shape | Same, with the currency gate |
| Policy revision | \(O(m+nk)\) | Overstated | \(O(c_{\max}p)\) (+ re-sort if needed) |
| Space lower bound (R1) | claimed | **Flawed counting** | Demoted to a remark (M3) |
| Trade-off (R2) | claimed | **Out of reach** | Restricted \(k=2\) version (§8.2) |

---

## 10. What must be measured (the experimental programme this implies)

The complexity claims that **cannot** be settled by analysis alone are:

1. **The group-size distribution** \(g_i\) on real traces → establishes the break-even point in
   practice. **(M5 — the single most important measurement.)**
2. **The measured closure-maintenance cost** → is it \(O(mk)\) or much better?
3. **The measured rebuild cost \(R\)** → how often are frontiers evicted and rebuilt?
4. **The frontier-size distribution \(\kappa_\Psi\)** → how close to `kappa_cap` do frontiers get?
5. **The effective label diversity \(k_{\text{eff}}\)** → the workspace's own named biggest risk.

**A note on P8 (the false success criterion).** Replace it with:

> **P8′ (corrected).** *Measured break-even:* the mean group size on real traces exceeds 2, **or**
> APEX's total wall-clock time on the realistic workload is at most 1.2× the brute-force baseline.
> This is a **measurement**, not a theorem.

---

*Next: `07_NOVELTY_AND_LITERATURE_AUDIT.md` — the independent novelty assessment.*
