# Reviewer 2 — Algorithms and Experimental Computer Science

**Role:** Red-Team reviewer specializing in algorithm design, data structures, benchmarking
methodology, and empirical claims.
**Verdict on the proposal:** **REVISE** (the algorithmic idea is plausible; the evaluation plan
as written would not produce publishable evidence).
**Recommendation:** accept after revision of the experimental design and a proper complexity
accounting of the amortised claims.

---

## 1. Summary of what is being reviewed

*Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance
Graphs: An Append-Only Partial Index with Provable No-False-Negative Guarantees* (SARC / APEX).

**Core technical proposal.** Maintain, per (policy \(\Psi\), source class \(c\)), a *closed
frontier* \(C_\Psi(c)\): the set of vertices reachable from the class representative through
\(\Psi\)-labelled edges, closed under \(\Psi\)-out-edges. A query \((s,t,\Psi)\) is certified
absent iff \(t\notin C_\Psi(c(s))\). The construction is maintained incrementally under edge
insertion by a worklist, giving amortised \(O(m + nk p)\) total maintenance.

---

## 2. Positive assessment

**2.1 The algorithm's shape is right for the application.** The observation that a runtime monitor
asks *many* queries about the *same* (source-class, policy) and that the expensive part can be
amortised across all targets is the correct design insight. The batching argument in
`PSEUDOCODE.md` §6 is exactly right, and it is the kind of thing papers in this area usually
miss.

**2.2 The amortisation argument is the right shape.** Using the append-only monotonicity to get
"each vertex enters each frontier at most once per epoch" is the correct mechanism, and the
resulting \(O(m+nk p)\) total is attractive and plausible.

**2.3 The evaluation plan has the right instincts.** Pre-registration of success criteria,
stratification of the query workload, Wilcoxon + bootstrap CIs, effect sizes with
Holm–Bonferroni, and an explicit threats-to-validity table — this is better methodology than
most papers in the area. **I support all of it.**

**2.4 The baseline register is honest.** Explicitly labelling `LANDMARK-LITE` and `P2H+` as
simplified reimplementations and refusing to make speed claims from them is correct and
commendable.

---

## 3. Weaknesses and required revisions

### R2.1 (MAJOR) The frontier-construction cost is not accounted for in the *query* cost

The claim "certified query = \(O(1)\)" is true only **after** the frontier has been built for
that (source class, policy). But the frontier is built *lazily, on the first query*. The first
query for a (source, policy) therefore costs \(O(\kappa)\), and the total cost over the episode
is

\[
O(\#\text{(source,policy) pairs} \times \kappa) + O(q).
\]

This is stated in the pseudocode but it is **not** reflected in the headline claims, and it is
the number that determines whether APEX beats `BRUTE`. **If \(\#\text{(source,policy)} \approx
\#\text{queries}\), APEX is strictly worse than `BRUTE`.**

**Required:**
1. State the total-work formula
   \[
   T_{\text{APEX}} = O\bigl(\text{groups}\cdot\kappa + q\bigr)
   \quad\text{vs.}\quad
   T_{\text{BRUTE}} = O(q\cdot\kappa)
   \]
   in the abstract and the complexity section.
2. Define the **break-even group size** \(g^\star = q/\text{groups}\): APEX wins iff
   \(g^\star > 1\), with a margin proportional to \(g^\star\).
3. **Empirically measure the group-size distribution** on real traces. **This is now the
   decisive measurement of the paper.** If real traces have \(g^\star \approx 1\), the method
   does not pay and the paper must say so.
4. Consider a **hybrid**: use the cheap node-local test first; only build a frontier when the
   node-local test has failed \(r\) times for the same source (an adaptive trigger). This bounds
   the wasted frontier builds.

### R2.2 (MAJOR) The class-sharing optimisation is under-specified and its benefit is unquantified

Two sources are merged when they are "similar". The manuscript does not say **how similarity is
determined**, nor how the merge is *decided* at runtime. Options are unclear: exact frontier
equality (requires building both), reachability containment (expensive), or a heuristic
(e.g. identical out-neighbour label multiset).

**Required:**
* Specify the merge criterion precisely.
* Report the **merge rate** and the **CAR cost of merging** (the number of absences lost because
  a merged class has a larger frontier than its members need).
* Add ablation A1 (already planned) with these two numbers reported.
* **Note the interaction with Reviewer 1's R1.1:** the merge criterion must guarantee the
  containment hypothesis that R1.1's proof requires. A heuristic merge criterion **cannot** do
  that — so either the merge must be conservative and *provably* containment-preserving, or the
  soundness proof must be adapted. **Recommend:** make merging *opt-in and conservative*
  (only merge sources whose \(\Psi\)-out-neighbour label sets are identical, which provably gives
  \(\mathrm{reach}^{\Psi}_{\ge1}(s_1)\subseteq\mathrm{reach}^{\Psi}_{\ge1}(s_2)\)).

### R2.3 (MAJOR) The "never worse than brute force" guarantee needs a tighter statement

The frontier cap (\(\kappa_{\text{cap}}\)) makes a single query cost \(O(\kappa_{\text{cap}})\),
which can exceed \(\kappa\) (the traversal cost) if the cap is set above the reachable set size.
More importantly, the **build cost of the abandoned frontier is already paid**.

**Required:** restate the guarantee as

> The total cost of APEX on a workload is at most
> \[
> O\bigl(\text{groups}\cdot\min(\kappa_{\text{cap}}, \kappa) + q\bigr),
> \]
> and the per-query *amortised* cost is at most the per-query brute-force cost **iff**
> \(\text{groups} \le q\) and the abandoned-frontier waste is bounded.

Or, more simply and more defensibly: **state the break-even condition explicitly** rather than
claiming an unconditional guarantee. **An unconditional "never worse" claim is not true and must
be removed.**

### R2.4 (MAJOR) The evaluation lacks a *scale* experiment at the sizes that matter

The application is a runtime monitor on an episode with \(n\) up to \(10^5\). But the plan's
"largest feasible" instances for the exact baselines are \(n\le 300\). The consequence: the
comparison with the exact/space-heavy baselines will only be **extrapolated**, and extrapolations
in the indexing literature are routinely wrong.

**Required:**
1. Run APEX, `LC`, and `BRUTE` at \(n = 10^5\) and \(n=10^6\) (these are cheap). Report real
   numbers.
2. For the exact baselines, report the **largest feasible instance** and then present the
   extrapolation **explicitly** as an extrapolation, with the growth model stated (e.g. "DLCR
   space grows as \(nm\); at \(n=10^5, m=5\cdot10^5\) the published bound gives \(5\cdot10^{10}\)
   entries"). Never present an extrapolated number in the same typography as a measured one.
3. Add a **memory-wall measurement**: run APEX at a size where the exact index does not fit, and
   show the failure.

### R2.5 (MODERATE) The query workload's "near-miss" fraction is too favourable

25 % of queries are constructed to be near-misses (reachable under \(\Sigma\), not under
\(\Psi\)). Those are precisely the queries APEX is designed to certify. Combined with 40 %
uniform queries, the workload is tilted toward the method.

**Required:** report the primary CAR on the **100 % uniform workload** as the headline, with the
mixed workload as the secondary (optimistic) figure. The current plan has this backwards — it
calls the mixed workload primary.

### R2.6 (MODERATE) The update-cost measurement must distinguish the closure from the frontier

`REBUILD_CLOSURE` is \(O(m+nk)\) and is triggered when the topological order is invalidated by an
insertion. In an append-only DAG with random insertions, **the topological order will be
invalidated constantly**, so the closure rebuild could dominate. The paper must:

* measure the **re-sort frequency**,
* report it,
* and either (a) implement a proper incremental closure (e.g. maintain a topological order with
  a bounded re-sort, or use a level-based/priority-queue approach) or (b) report the rebuild
  cost honestly and separate it from the frontier maintenance cost.

**The claim "amortised \(O(1)\) per insertion" must be broken into its two components:**
"frontier maintenance is amortised \(O(1)\); closure maintenance is \(O(m+nk)\) per re-sort,
with re-sort frequency \(f\), giving \(O(f\cdot(m+nk))\)."

### R2.7 (MODERATE) Missing: a comparison against the *trivial* production baseline

The obvious production alternative to APEX is: **do nothing clever** and run the traversal
(NeuroTaint-style) — which is what the field actually does. The paper must also compare against
the simplest sound optimisation: **cache the answer per (s,t,Ψ)** (query memoisation), which
costs \(O(q)\) space and gives \(O(1)\) on repeated queries.

**Required:** add a `MEMO` baseline. If the trace workload has many repeated queries, `MEMO`
may capture most of the benefit at a fraction of the complexity — and the paper must report this
even if it is unflattering.

### R2.8 (MODERATE) The soundness fuzzing must be a *separate* implementation

The fuzzing harness compares APEX against `BRUTE`. If both are written by the same author in the
same style, a **systematic misunderstanding of the query semantics would be invisible** (both
would be wrong in the same way).

**Required:**
1. Write the oracle in a **different style** — e.g. the oracle enumerates all paths
   (exponential, only for tiny graphs) and checks the label-set condition directly, rather than
   doing a filtered DFS. **Two semantically different implementations agreeing is real evidence;
   one implementation agreeing with itself is not.**
2. Add a **property-based test** with a small hand-checked instance set (all graphs on 4 vertices
   with up to 2 edges, exhaustively enumerated) where the expected answers are checked by hand.
3. Add a **differential test against an SMT encoding**: encode "there exists a path with
   \(\lambda(P)\sqsubseteq\Psi\)" as a bounded reachability query and check with z3. The
   `z3-solver 5.4.1` package is already available.

### R2.9 (MINOR) Reporting details

* Report **peak RSS** including the graph itself, and report the index size *separately* — the
  index is the contribution; the graph is the input.
* Report **query latency conditional on outcome** (certified vs. fallback) — they are different
  regimes.
* Report the **frontier abandonment rate** as a headline number (it bounds the waste).
* Include the **number of distinct \(\Psi\) policies** and their sizes in every table — CAR is
  strongly policy-dependent.
* Use **log-scale** axes for the scaling plots.

---

## 4. Questions to the authors

1. What is the expected group size \(g^\star\) on your trace data? What is the measured one?
2. How is the class merge criterion implemented, and what is the measured CAR cost of merging?
3. How often does the topological order get invalidated during an insertion stream, and what
   does that do to the closure rebuild cost?
4. What fraction of the total cost is the *frontier build* versus the *queries*? If the build
   dominates, the method is a caching method, not an indexing method — and should be described
   as such.
5. What is the worst case for APEX? (E.g. \(n\) sources each reaching a distinct large subgraph,
   with one query each.) **Give the worst case explicitly** — reviewers will construct it.

---

## 5. What would make me recommend acceptance

| # | Requirement | Priority |
|---|---|---|
| 1 | Break-even analysis with the group-size distribution measured on real traces (R2.1) | **Blocking** |
| 2 | Total-work formula in the abstract; conditional rather than unconditional "never worse" claim (R2.3) | **Blocking** |
| 3 | Merge criterion specified + merge rate + CAR cost reported (R2.2), consistent with R1.1's containment lemma | **Blocking** |
| 4 | Scale experiments at \(n=10^5,10^6\) for the cheap methods; explicit labelling of extrapolations (R2.4) | **Blocking** |
| 5 | Independent-oracle soundness verification (path enumeration + SMT + exhaustive small cases) (R2.8) | **Blocking** |
| 6 | Uniform workload as the primary CAR figure (R2.5) | Major |
| 7 | Closure rebuild cost separated from frontier maintenance (R2.6) | Major |
| 8 | `MEMO` baseline added (R2.7) | Major |
| 9 | Reporting details (R2.9) | Minor |

---

## 6. Overall assessment

The **idea is sound and the evaluation plan is well above the field's average**. My concerns are
not about whether the method works but about whether the **experiments as currently designed
would demonstrate that it works**:

* the cost accounting omits the dominant term (frontier construction) and the break-even
  condition;
* the workload is tilted toward the method;
* the soundness verification compares the method against a single, similarly-written oracle.

All three are fixable. **Recommendation: REVISE, then accept.** With R2.1, R2.3, R2.4, R2.8
addressed, this is a solid algorithmic contribution.

**Score: 5/10 (major revision).**
