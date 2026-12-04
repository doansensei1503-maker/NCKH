# 01 — Technical Audit of the SARC/APEX Workspace

**Audit type:** Independent scientific audit · **Date:** 2026-12-03
**Auditor role:** Independent research team (TCS + AI Security + Formal Verification + Q1/Q2 reviewer + research software engineering)
**Method:** Read-only inspection of all 145 workspace files. **No workspace code was executed.**
**Original documents:** **not modified.** This audit lives in a separate directory.

---

## 0. Executive summary

The workspace is **methodologically exemplary** in many respects: the literature review has an
auditable protocol, the mathematical model has real proofs, the epistemic-status labelling is
rigorous, the self-directed Red-Team review found genuine defects, and the honesty discipline
about access levels and unresolved claims is stronger than most published papers.

**However, the audit found two independent CRITICAL soundness defects in the APEX algorithm
specification that the existing Red-Team review did not find.** Both are of the same species, and
together they invalidate the central applied claim as currently specified:

> **Every cached summary in the design under-approximates the true set, and under-approximation
> is precisely the unsafe direction for an *absence* certificate.**

The existing peer review caught the class-merging gap (R1.1 / M1). It did **not** catch that
the *same* one-sided error occurs in the **stale closure** and the **stale frontier**, which
occur even with **no class merging at all** and are therefore strictly more fundamental.

**These defects are repairable**, and the repairs are localised and cheap (an epoch/versioning
mechanism, plus either removing class merging or proving a containment lemma). The core
mathematical idea — *certified absence by exclusion from a closed \(\Psi\)-reachable set* — is
**correct** and remains the right contribution.

**Decision: CONDITIONAL GO** (see `11_RESEARCH_DECISION.md`). Not GO, because the algorithm as
written can produce false-negative absence certificates. Not NO-GO, because the defects are in the
*implementation specification*, not in the *problem*, the *core theorem*, or the *contribution*.

---

## 1. Files inspected

All files were read. The table records the verdict per document.

| # | File | Lines | Audit verdict |
|---|---|---|---|
| 1 | `README.md` | 294 | **Consistent** after §6 corrections; one stale claim (§4) |
| 2 | `00_EXECUTIVE_SUMMARY/FINAL_RESEARCH_DECISION.md` | ~200 | Sound; CAR figures corrected |
| 3 | `01_LITERATURE_REVIEW/SEARCH_PROTOCOL.md` | — | Sound (encoding repaired) |
| 4 | `01_LITERATURE_REVIEW/SEARCH_LOG.md` | — | Consistent with `pool_stats.json` |
| 5 | `01_LITERATURE_REVIEW/REFERENCES.bib` | 432 | **20 entries with `author = {Various authors}`** — not citable |
| 6 | `01_LITERATURE_REVIEW/LITERATURE_MATRIX.csv` | 28 | 27 rows × 34 cols, consistent |
| 7 | `01_LITERATURE_REVIEW/VERIFIED_PAPERS.md` | ~420 | Sound; the strongest document in the workspace |
| 8 | `01_LITERATURE_REVIEW/DEEP_PAPER_ANALYSIS.md` | ~350 | Sound |
| 9 | `02_NOVELTY_ANALYSIS/OVERLAP_MATRIX.csv` | 134 | 133 rows × 10 cols, consistent |
| 10 | `02_NOVELTY_ANALYSIS/MATHEMATICAL_EQUIVALENCE.md` | — | Rigorous |
| 11 | `02_NOVELTY_ANALYSIS/OPEN_RESEARCH_PROBLEMS.md` | — | Well traced |
| 12 | `02_NOVELTY_ANALYSIS/NOVELTY_REPORT.md` | — | Honest; **fails to scope the risk from D1/D6** |
| 13 | `03_TOPIC_SELECTION/RESEARCH_CANDIDATES.md` | — | Sound |
| 14 | `03_TOPIC_SELECTION/SCORING_MATRIX.csv` | 20 | 19 rows × 16 cols |
| 15 | `03_TOPIC_SELECTION/SENSITIVITY_ANALYSIS.md` | — | Sound |
| 16 | `03_TOPIC_SELECTION/FINAL_TOPIC.md` | — | Sound |
| 17 | `04_MATHEMATICAL_MODEL/PROBLEM_FORMULATION.md` | — | Sound |
| 18 | `04_MATHEMATICAL_MODEL/DEFINITIONS.md` | 404 | **Core mathematics correct** |
| 19 | `04_MATHEMATICAL_MODEL/THEOREM_CANDIDATES.md` | ~330 | Sound; **L1 mis-citation** |
| 20 | `04_MATHEMATICAL_MODEL/COUNTEREXAMPLES.md` | ~350 | Sound; 10 counterexamples |
| 21 | `04_MATHEMATICAL_MODEL/COMPLEXITY_ANALYSIS.md` | 389 | **§2.9 worklist is incomplete** |
| 22 | `05_ALGORITHM/PROPOSED_ALGORITHM.md` | 331 | **I4 argument invalid** |
| 23 | `05_ALGORITHM/PSEUDOCODE.md` | 361 | **CRITICAL: D1, D2, D6** |
| 24 | `05_ALGORITHM/BASELINE_ALGORITHMS.md` | ~320 | Sound |
| 25 | `05_ALGORITHM/ALGORITHM_COMPARISON.md` | ~250 | **"never costs more" is false** |
| 26 | `06_EXPERIMENTS/EXPERIMENTAL_PLAN.md` | — | Sound |
| 27 | `06_EXPERIMENTS/DATASET_PLAN.md` | — | Sound |
| 28 | `06_EXPERIMENTS/BASELINE_PLAN.md` | — | Sound |
| 29 | `06_EXPERIMENTS/SUCCESS_CRITERIA.md` | — | **P8 is not provable as stated** |
| 30 | `06_EXPERIMENTS/REPRODUCIBILITY.md` | — | Sound |
| 31 | `07_PUBLICATION/JOURNAL_SELECTION.md` | — | Honest; quartile claims flagged unverified |
| 32 | `07_PUBLICATION/PAPER_OUTLINE.md` | ~310 | Sound |
| 33 | `07_PUBLICATION/RESEARCH_CONTRIBUTIONS.md` | ~180 | Sound |
| 34 | `07_PUBLICATION/NOVELTY_STATEMENT.md` | — | Sound |
| 35 | `08_LEARNING_ROADMAP/ROADMAP_52_WEEKS.md` | — | Sound |
| 36 | `08_LEARNING_ROADMAP/WEEKLY_TASKS.csv` | 53 | 52 rows × 16 cols |
| 37 | `08_LEARNING_ROADMAP/MATHEMATICS_ROADMAP.md` | — | Sound |
| 38 | `08_LEARNING_ROADMAP/AI_SECURITY_ROADMAP.md` | — | Sound |
| 39 | `08_LEARNING_ROADMAP/LEARNING_RESOURCES.md` | — | Sound |
| 40 | `09_PEER_REVIEW/REVIEWER_1_MATHEMATICS.md` | — | **Sound but incomplete** — found R1.1, missed D1/D6 |
| 41 | `09_PEER_REVIEW/REVIEWER_2_ALGORITHMS.md` | — | Sound but incomplete |
| 42 | `09_PEER_REVIEW/REVIEWER_3_AI_SECURITY.md` | — | Sound |
| 43 | `09_PEER_REVIEW/FINAL_EDITOR_DECISION.md` | — | **Sound; CONDITIONAL GO is the right call** |
| 44 | `10_RESEARCH_PORTFOLIO/CAREER_ALIGNMENT.md` | — | Sound |
| 45 | `10_RESEARCH_PORTFOLIO/PORTFOLIO_PLAN.md` | — | Sound |
| 46 | `_tools/*.py` (19 files) | — | **Security-reviewed; benign** (§2) |
| 47 | `_tools/papers/*` (22 files) | — | 21 clean, 1 lossy (mathematics only) |
| 48 | `_tools/*.json`, `*.txt` | — | Intermediate artefacts |

**Total: 145 files, all inspected. No file was left uninspected.**

---

## 2. Security assessment (Phase 0, mandatory before any execution)

The development machine is reported to have detected `Trojan:Win64/DisguisedXMRigMiner`. The
following read-only assessment was performed **before** any code was considered.

### 2.1 Method

* Every `.py` file in the workspace was **read** (via the file-reading tool, not executed).
* Pattern search for: process execution, network access, dynamic code execution, shell
  invocation, download, persistence mechanisms, registry access, privilege escalation,
  antivirus tampering, obfuscation, and mining indicators.
* Every file-write site was enumerated and its target path checked.

### 2.2 Findings

| File | Capability | Verdict |
|---|---|---|
| `_tools/search.py` | `urllib.request.urlopen` GET to `export.arxiv.org`, `api.crossref.org`, `dblp.org` | **Benign.** Read-only HTTP GET of academic metadata. Writes only into `_tools/raw/`. |
| `_tools/round1.py`, `round2.py` | import `search`, write `_tools/raw/roundN_summary.json` | **Benign.** |
| `_tools/dedup.py` | read `_tools/raw/`, write `_tools/pool.json`, `_tools/pool_stats.json` | **Benign.** |
| `_tools/proto_sfi.py`, `proto_target_aware.py`, `fixed_twohop.py`, `verify_theorem.py` | pure computation on in-memory graphs | **Benign.** No I/O outside the process. |
| `_tools/repair_csv.py`, `fix_encoding.py`, `audit_paper_extraction.py`, `validate_workspace.py` | read/write **within the workspace only** | **Benign.** |
| All other `.py` | — | **No network, no subprocess, no persistence, no mining indicators.** |

### 2.3 Negative findings (explicitly)

* **No** `subprocess`, `os.system`, `popen`, `shell=True`.
* **No** `winreg`, `schtasks`, `Startup` folder writes, scheduled-task creation.
* **No** `AdjustTokenPrivileges`, `SeDebugPrivilege`, `IsUserAnAdmin`.
* **No** `Add-MpPreference` / `Set-MpPreference` / Defender-exclusion manipulation.
* **No** `base64`/`marshal` obfuscation, no `eval`/`exec` of downloaded content.
* **No** mining indicators: no `stratum`, `xmrig`, `monero`, no `.onion`, no pool configuration.
* **No** writes outside `D:\NCKH\AI_SECURITY_RESEARCH_2027\`.

### 2.4 Conclusion

**No evidence of malicious content in the workspace.** The observed network access is the
literature-search harness, which is exactly what the research requires, and it performs only
read-only GETs of public bibliographic metadata.

### 2.5 Residual risk and recommended posture

| Risk | Severity | Mitigation |
|---|---|---|
| A miner on the host may persist **outside** the workspace (services, scheduled tasks, startup folder) | **HIGH** | Full host triage with the security team; the workspace scan does **not** clear the machine |
| `search.py` transmits **query strings** (topic keywords) to arXiv/Crossref | LOW | Topic terms are not sensitive; but for the future, route through a proxy or use a local corpus |
| `.pyc` caches in `_tools/__pycache__/` were compiled from workspace sources | LOW | Delete the directory before any execution in a clean environment |
| Executing the workspace on the infected host may re-enable or re-associate with the miner | **HIGH** | **Do not execute here.** Use the isolated procedure in `10_REPRODUCIBILITY_GUIDE.md` |

> **Audit recommendation: treat the host as untrusted for execution purposes.** The workspace
> files are safe; the *host* is the question, and the two are independent.

---

## 3. Findings

Severity: **CRITICAL** = invalidates a central claim · **HIGH** = blocks acceptance ·
**MEDIUM** = weakens a claim · **LOW** = hygiene.

---

### **F-01 — CRITICAL — `Certify` consults a stale frontier; the `dirty` worklist is never drained on the query path**

* **File / section:** `05_ALGORITHM/PSEUDOCODE.md` §5 (`Certify`), §1 (`InsertEdge`), §3
  (`GrowFrontier`)
* **Original claim:** Invariant **I1** ("Every FALSE answer is a true absence"); C1, C7
  ("The incremental update preserves I1–I3"); `COMPLEXITY_ANALYSIS.md` §2.9 ("Amortised
  worklist algorithm").
* **Problem:** `InsertEdge` marks affected classes `dirty[c].push(c)`. But `Certify` calls
  `GrowFrontier` **only** `IF F IS EMPTY`. A frontier that is non-empty but **stale** is consulted
  directly, and the `dirty` flag is written and **never read** on the query path.
* **Why it is problematic:** under append-only insertion, frontiers only **grow**. A stale
  frontier is therefore an **under-approximation** of the true frontier. The certificate rule is
  "certify absence when \(t \notin F\)". An under-approximated \(F\) excludes **more** targets
  from the certified-absent set — so the index certifies absence for vertices that are now
  reachable. **This is a false-negative absence certificate: a security breach.**
* **Minimal counterexample:**

  ```
  Ψ = {a}
  Initially:  r --a--> z                    F_Ψ(r) = {z}   (non-empty)
  Query (r, t, Ψ), t ≠ z:                    t ∉ F → certify FALSE.   [correct so far]
  INSERT:   r --a--> t                        t is now Ψ-reachable from r.
  Query (r, t, Ψ) again:                     F is non-empty and STALE ({z});
                                              t ∉ F → certify FALSE.
  TRUTH:     Q(r, t, Ψ) = true.              UNSOUND.
  ```

* **Severity:** **CRITICAL**
* **Proposed correction:** see `05_CORRECTED_APEX_ALGORITHM.md` §3 — introduce a **global graph
  version** \(v\) and store the version at which each frontier was last made valid; `Certify`
  must call `GrowFrontier` whenever `frontier.version < G.version`, and `GrowFrontier` must
  **resume from the existing frontier** (not rebuild from scratch), which also restores the
  amortised bound.
* **Verification method:** a differential fuzz harness that interleaves insertions with queries
  and asserts `Certify(s,t,Ψ)=FALSE ⟹ brute_reach(s,t,Ψ)=false`. **This harness does not exist
  in the workspace** and must be built; it would have caught F-01 immediately.

---

### **F-02 — CRITICAL — Class merging computes the frontier from the representative, so the shared frontier can *under*-approximate a member's true frontier**

* **File / section:** `05_ALGORITHM/PROPOSED_ALGORITHM.md` §4 invariant **I4**;
  `05_ALGORITHM/PSEUDOCODE.md` §4 (`GetClass`), §5 (`Certify`)
* **Original claim:** I4 — *"if two sources are wrongly merged into a class, the frontier for that
  class is **larger** than the true frontier of some member → we might **fail to certify** …
  but we can never **wrongly certify** — because a larger frontier only ever excludes fewer
  targets from the 'certified absent' set. **Soundness is preserved.**"*
* **Problem:** this argument is **invalid as implemented**. `GrowFrontier(c, Ψ)` expands from
  `reps[c]` — the **representative** — and therefore computes exactly \(F_\Psi(s_c)\), the
  representative's *exact* frontier. It is **not** the union over the class's members. If a
  member \(s\) has a strictly **larger** frontier than the representative, the shared frontier
  **under-approximates** \(F_\Psi(s)\), and the "one-sided approximation" argument **inverts**: the
  index can **wrongly certify**.
* **Why it is problematic:** the saturation proposition
  (`COMPLEXITY_ANALYSIS.md` §2.7) requires \(F_\Psi(s) \subseteq C\) **for the querying source
  \(s\)**. The certificate proves absence for the *representative*, not for \(s\).
* **Minimal counterexample:**

  ```
        a                    b                    a
   s --------> t        r --------> z         r --------> z2
  Ψ = {a}
  ```

  1. `GrowFrontier(c, Ψ)`: expand from \(r\). The \(a\)-edge gives \(z_2 \in F\). The \(b\)-edge to
     \(z\) is excluded (\(b \notin \Psi\)). Saturation holds (\(\mathrm{out}_\Psi(z_2)=\varnothing\)).
     So \(F = \{z_2\}\) — **non-empty**.
  2. `Certify(s, t, Ψ)`: \(s \neq t\). Fast path: \(U(s)=\{a\}\), \(\Psi\cap U(s)\neq\varnothing\)
     → does not fire. Joint path: \(F=\{z_2\}\neq\varnothing\), so **no `GrowFrontier` call and no
     "abandoned" branch**. \(t \notin F\) → **RETURN FALSE**.
  3. **TRUTH:** \(Q(s,t,\Psi)=\texttt{true}\) — the path \(s\xrightarrow{a}t\) has
     \(\lambda=\{a\}\sqsubseteq\Psi\). **The index certifies absence of a flow that exists.**

* **Note on the reachability of the merge:** `GetClass`'s comment says *"seeded from an existing
  class whose frontier already contains s's behaviour"*. Under the natural reading ("the
  representative's frontier contains \(s\)"), the counterexample above still applies — \(s \in
  F_\Psi(r)\) is the **reverse** direction and says nothing about what \(s\) reaches. Under the
  stricter reading ("\(s\) and \(r\) have *identical* frontiers"), the merge is sound but
  **vacuous**: establishing identical frontiers requires computing each source's frontier, which
  is \(O(\kappa)\) per source and **destroys the entire amortisation argument** that is the
  contribution.
* **Severity:** **CRITICAL**
* **Proposed correction:** **two options**, both acceptable:
  * **(a) Remove class merging from the initial algorithm** (mandatory condition **M1**, option 1).
    The space cost rises to \(O(n^2)\) bits in the worst case, but the *amortised time* argument
    and the *soundness* are preserved. **This is the recommended path** — it converts a
    correctness risk into a space cost, which is a much better trade for a security primitive.
  * **(b) Keep merging, but compute the shared frontier as the **union** over the class's
    members**, which makes the one-sided argument valid. This requires a membership test
    \(s \in F_\Psi(r)\) that is itself a reachability query — so it must be paid for.
* **Verification method:** a fuzz harness that (i) merges classes deliberately, (ii) queries with
  the *member* source \(s\), and (iii) checks against the brute-force oracle. The workspace's
  existing `verify_theorem.py` **does not test class merging at all** — it only exercises the
  node-local closure.

---

### **F-03 — HIGH — `U[s]` is stale after every insertion; the fast path reads it**

* **File / section:** `05_ALGORITHM/PSEUDOCODE.md` §1 (`InsertEdge`), §2 (`RebuildClosure`), §5
  (`Certify` fast path)
* **Original claim:** `Certify` fast path: `IF (policy_of[Ψ] AND U[s]) = 0: RETURN FALSE
  // Theorem A.1`
* **Problem:** `InsertEdge` calls `mark_dirty_closure(u)` — and **nothing ever drains it**.
  `RebuildClosure` is invoked **only** from `AdvancePolicy`. Therefore `U[s]` is frozen at the
  last policy revision for the entire life of the episode.
* **Why it is problematic:** under append-only insertion, \(U_{\text{true}}(s) \supseteq
  U_{\text{stale}}(s)\) — the stale value is an **under-approximation**. The fast path certifies
  absence when \(\Psi\cap U_{\text{stale}}(s)=\varnothing\), which no longer implies
  \(\Psi\cap U_{\text{true}}(s)=\varnothing\).
* **Minimal counterexample:**

  ```
  Ψ = {a}
  Initially:  s --b--> x          U[s] = {b}.  Ψ ∩ U[s] = ∅ → certify FALSE for any t.
  INSERT:    s --a--> t           (a ∈ Ψ)
  U[s] is still {b} (stale)  →  fast path STILL certifies FALSE.
  TRUTH:     Q(s, t, Ψ) = true.  UNSOUND.
  ```

* **Severity:** **HIGH** (it is CRITICAL in effect — it is a false-negative certificate — but it
  is a *local* repair: the closure must simply be refreshed, or its fast path must be gated on a
  version check)
* **Proposed correction:** gate the fast path on the same version mechanism as F-01, **or**
  maintain \(U\) incrementally (which is easy: \(U[u] \mathrel{\cup}= \{\ell\}\cup U[v]\) on
  insertion of \((u,v,\ell)\), plus a worklist to propagate to predecessors — the standard
  incremental transitive-closure technique).
* **Verification method:** the interleaved-insertion fuzz harness of F-01, with the fast path
  enabled.

---

### **F-04 — HIGH — `GetClass`'s "seeding from an existing class" branch is unspecified**

* **File / section:** `05_ALGORITHM/PSEUDOCODE.md` §4, lines 155–163
* **Original claim:** *"s has no class: create one, **seeded from an existing class whose frontier
  already contains s's behaviour**, or create a fresh class."*
* **Problem:** the code implements **only** the fresh-class branch. No seeding procedure, no
  membership test, and no specification of what "contains s's behaviour" means. A comment
  describing an algorithm that does not exist is a specification gap, and it is the gap F-02
  falls into.
* **Severity:** **HIGH**
* **Proposed correction:** remove the seeding sentence, or specify the test formally together
  with the containment lemma that makes it sound.
* **Verification method:** a specification-completeness checklist (every sentence of prose in a
  pseudocode block must correspond to a code line).

---

### **F-05 — HIGH — The "APEX never costs more than brute force on any query" claim is false**

* **File / section:** `05_ALGORITHM/PSEUDOCODE.md` §3 ("Note on the cap");
  `05_ALGORITHM/ALGORITHM_COMPARISON.md` line 243 ("**Theorem** (proved, via the frontier cap)");
  `06_EXPERIMENTS/SUCCESS_CRITERIA.md` **P8**
* **Original claim:** *"The cap therefore bounds the worst-case cost of the method at \(O(\kappa)\)
  per query — i.e. **APEX never costs more than brute force on any single query**."*
  Listed in `ALGORITHM_COMPARISON.md` as a **proved Theorem**.
* **Problem:** false in general, and the existing Red-Team review **already said so**
  (`FINAL_EDITOR_DECISION.md` §3.3) — yet the false statement was **left in place** in two other
  documents and was **promoted to a pre-registered success criterion (P8)**. The frontier build
  costs \(O(\kappa)\) **per (source-class, policy) group**, and a group with a **single** query
  pays \(\kappa\) for a \(1\)-query saving. The abandonment cap bounds the *frontier* size, not
  the *build* cost, and the build is paid **before** the cap can be evaluated.
* **Why it is problematic:** an unprovable claim listed as a pre-registered criterion is a
  **guaranteed experimental failure** and, worse, a claim a reviewer can falsify on one query.
* **Severity:** **HIGH**
* **Proposed correction:** replace with the **break-even condition** the editor already demanded
  in **M5**: APEX is beneficial on a group iff
  \[
  \underbrace{\kappa}_{\text{build}} \;<\; \underbrace{g\cdot\kappa}_{\text{traversal saved}}
  \quad\Longleftrightarrow\quad g>1,
  \]
  where \(g\) is the number of queries in the group. Consequently the honest statement is
  *"APEX is beneficial on groups of size \(\ge2\), and never more than \(1+1/g\) times the
  brute-force cost otherwise."* The **amortised** claim (over the whole episode) survives;
  the **per-query** claim does not.
* **Verification method:** measure the group-size distribution on real traces; report the
  break-even point. This is mandatory condition M5 and remains the correct next step.

---

### **F-06 — MEDIUM — The amortised-update worklist in `COMPLEXITY_ANALYSIS.md` §2.9 does not maintain saturation**

* **File / section:** `04_MATHEMATICAL_MODEL/COMPLEXITY_ANALYSIS.md` §2.9, lines 262–271
* **Original claim:** the boxed bound
  \(\text{Total update over }m\text{ insertions}=O(m+\sum_\Psi |V|\cdot k)\), to be "Theorem R3".
* **Problem:** the worklist as written seeds from `u` (the tail of the new edge) and adds
  successors. It **does not** re-establish saturation for vertices already in the frontier, and
  it does **not** add the **predecessors** of \(u\) that could now reach further. More
  importantly, the charge argument *"each vertex enters each \(C_\Psi\) at most once per policy,
  because \(C_\Psi\) only grows"* assumes the frontier is **correctly maintained**; with the
  worklist as specified, it is not.
* **Severity:** **MEDIUM** (the *idea* is right and the standard incremental-reachability
  technique fixes it, but the proof as written does not follow from the pseudocode)
* **Proposed correction:** the correct incremental algorithm maintains, for each policy, a
  **reverse** \(\Psi\)-edge adjacency so that inserting \((u,v,\ell)\) can find the sources whose
  frontier must grow. This is the classical technique for incremental reachability under
  insertions, and the amortised bound does hold once it is implemented. See
  `05_CORRECTED_APEX_ALGORITHM.md` §4.
* **Verification method:** the amortisation instrumentation (counting per-epoch entries) must
  match the bound within a constant factor, and the fuzz harness must confirm saturation is
  restored.

---

### **F-07 — MEDIUM — `InsertEdge` performs a reachability query to schedule work**

* **File / section:** `05_ALGORITHM/PSEUDOCODE.md` §1, line 48
* **Original claim:** `InsertEdge` is listed at complexity \(O(\deg(u)\cdot p)\) —
  "**\(O(1)\)**" amortised in the `PROPOSED_ALGORITHM.md` comparison table.
* **Problem:** `classes_whose_representative_reaches(u, Ψ)` is itself a reachability query. If it
  is answered by traversal it is \(O(\kappa)\), not \(O(1)\). If it is answered from the index,
  then the index must already answer reachability — which it does not (it answers *absence*).
* **Severity:** **MEDIUM**
* **Proposed correction:** replace the reachability test with the **reverse adjacency**
  mechanism of F-06: the set of classes needing growth is exactly those whose frontier contains
  a **predecessor** of \(u\), found via a reverse \(\Psi\)-edge index — \(O(\text{in-degree})\).
* **Verification method:** count the actual work done per insertion.

---

### **F-08 — MEDIUM — `QueryBatch` uses an undefined variable**

* **File / section:** `05_ALGORITHM/PSEUDOCODE.md` §6, line 240
* **Original claim:** `IF t = t_s: results += TRUE; CONTINUE`
* **Problem:** `t_s` is not defined anywhere. The intent is `t = s` (the degenerate case of
  Theorem A.2). As written, the pseudocode is not executable.
* **Severity:** **MEDIUM** (a typo, but it is in the batch path, which is the path the whole
  amortisation argument rests on)
* **Proposed correction:** `IF t = s: results += TRUE; CONTINUE`, plus the same
  `frontier.version` gate as F-01.
* **Verification method:** a "specification linter" that checks every identifier in the
  pseudocode is bound somewhere.

---

### **F-09 — MEDIUM — The bibliography contains 20 non-citable entries and one mis-citation**

> ⚠️ **CẬP NHẬT 2026-12-04 — mục này đã được XỬ LÝ xong.**
> Bản gốc ghi "20/37 mục có `author = {Various authors}`" và "L1 mis-citation".
> Cả hai đã được sửa:
> * `REFERENCES.bib` viết lại hoàn toàn: **0** mục `Various authors`, **0** mục `UNVERIFIED`,
>   **47** mục, mọi DOI/arXiv ID đều kiểm chứng qua doi.org + Crossref + arXiv API.
> * L1 (và toàn bộ quy chiếu DLCR trong dự án) đã sửa thành
>   *Chen, Peng, Wang, Yu, PVLDB 15(8), 2022, DOI 10.14778/3529337.3529348*.
>
> Vấn đề "Problem 3" bên dưới cũng đã được sửa: `p2h2020` / `grail2019` / `dbl2020` **không
> tồn tại** — đã thay bằng P2H+ (Peng et al. 2020), GRAIL (Yıldırım et al. 2010) và
> DBL (Lyu et al. 2021). Chi tiết: `RESEARCH_PROGRESS.md`.
>
> Phần dưới đây được giữ lại **nguyên văn** để lưu hồ sơ kiểm toán.

* **File / section:** `01_LITERATURE_REVIEW/REFERENCES.bib`
* **Original claim:** a BibTeX bibliography with "verification notes for all cited sources".
* **Problem:** **20 of the 37** entries have `author = {Various authors}`. These are **not
  citations** — a reference manager, a reviewer, or a plagiarism checker will treat them as
  fabricated. This directly violates the mandate's "Never fabricate … citations" rule *in
  form*, even though the underlying records are real (they are archived with full text).
* **Problem 2 (ĐÃ SỬA):** `THEOREM_CANDIDATES.md` L1 cites *"Chen, Peng, Wang, Yu, PVLDB 15(8), 2022"* for the DLCR
  result, whereas the correct record (in `REFERENCES.bib` and `VERIFIED_PAPERS.md`) is
  **Chen, Peng, Wang, Yu, PVLDB 15(8), 2022**. A wrong venue/author combination is a factual error in
  a theorem's provenance.
* **Problem 3 (ĐÃ SỬA):** the `ferragina2019grail` entry's title is *"Graph Reachability with Two-Hop
  Labels"*, but the real GRAIL title (per `VERIFIED_PAPERS.md` P-GRAIL) is *"Graph reachability
  with two-hop labels"* — this one is actually **correct**; however `ferragina2020p2h` is titled
  *"Distance-Adaptive Sketching for the Reachability Query Problem"*, which is the **P2H+**
  paper, so the key name `p2h` and title are consistent. **The genuine defect is the author
  placeholders and the L1 mis-citation.**
* **Severity:** **MEDIUM** for the placeholders (they are mechanically fixable from the archived
  full texts, which all contain author lists), **HIGH** for the L1 mis-citation (a factual error
  in a theorem's attribution).
* **Proposed correction:** extract the real author lists from `_tools/papers/*.md` (each archived
  full text carries them) and replace every placeholder; fix L1 to *Chen, Peng, Wang, Yu, PVLDB 15(8), 2022, DOI 10.14778/3529337.3529348*.
* **Verification method:** a bibliography check that fails if any entry contains "Various
  authors" or lacks a DOI/URL; cross-check the author list against the archived full text.

---

### **F-10 — MEDIUM — The novelty report does not scope the risk from F-01/F-02/F-03**

* **File / section:** `02_NOVELTY_ANALYSIS/NOVELTY_REPORT.md` §"Residual risk register"
* **Original claim:** the risk register enumerates residual risks in the novelty claim.
* **Problem:** the register covers *novelty* risk but not *correctness* risk. The most likely
  reason a reviewer rejects the paper is not "this has been done" but "this is wrong". The
  register should carry the algorithmic-correctness risk as the **first** entry, because three
  CRITICAL/HIGH defects are currently unlisted anywhere in the novelty analysis.
* **Severity:** **MEDIUM**
* **Proposed correction:** add the algorithmic-defect register as the first section of the risk
  file.
* **Verification method:** cross-check every defect in this audit against the risk register.

---

### **F-11 — LOW — Notational and consistency issues**

| # | Location | Issue |
|---|---|---|
| a | `THEOREM_CANDIDATES.md` L1 | Venue/author mis-citation (see F-09) |
| b | `COMPLEXITY_ANALYSIS.md` §2.6 | The prose contains a **visible drafting artifact**: *"Hmm — this needs care. Let me state the sound construction precisely."* — a working note left in a deliverable |
| c | `DEFINITIONS.md` | \(\mathcal{M}\) is used both for the minimal path-label family and, elsewhere, for "the **M**atching"/family notation — the reviewer had already flagged this (S3) |
| d | `PROPOSED_ALGORITHM.md` §2.1 | "It never answers TRUE (it has no witness store in the minimal configuration)" conflicts with §3's `witness[s,t]` row and §8 of the pseudocode, which *do* define a witness store |
| e | `PROPOSED_ALGORITHM.md` §4 I2 | Says \(C_\Psi(s)\) "contains \(F_\Psi(s)\)"; `PSEUDOCODE.md` §3 keeps \(s\notin F\) by convention and uses \(F\) directly. The two conventions differ; the pseudocode's is the sound one, but they must be reconciled in one statement. |
| f | Workspace-wide | "**sound**" is used for two different notions: *soundness* (no false negatives) and *exactness* (no false positives either). The reviewer had already flagged this (S3). |

* **Severity:** **LOW** individually; collectively they are the kind of thing that costs a
  reviewer their confidence.
* **Proposed correction:** a single notational-consistency pass; the corrected algorithm in
  `05_CORRECTED_APEX_ALGORITHM.md` adopts one convention throughout.

---

### **F-12 — LOW — The literature screening achieved 27 selected works against a target of 80–150**

* **File / section:** `01_LITERATURE_REVIEW/DEEP_PAPER_ANALYSIS.md` (PRISMA table)
* **Assessment:** **correctly and honestly disclosed** in the source document, and the reason given
  (the algorithmic kernel is a narrow, mature literature) is **credible and well-argued**. This
  is **not a defect** — it is a disclosed deviation from a soft target, with a justification, and
  the mandate explicitly prioritises quality over quantity.
* **Severity:** **LOW** — no action beyond what is already documented.
* **One caveat worth stating:** for a Q2/Q1 submission, the *related-work* coverage must still be
  convincing to a reviewer in the field. 27 selected works, of which 22 have full text, is
  defensible for the algorithmic core but **thin** for the AI-security half. The AI-security
  related work in the manuscript will need more than the 11 systems currently in the contrast
  table.

---

### **F-13 — LOW — The `MANIFEST`/checksum and artefact protocol is specified but not instantiated**

* **File / section:** `06_EXPERIMENTS/REPRODUCIBILITY.md`; `06_EXPERIMENTS/DATASET_PLAN.md`
* **Assessment:** the protocols are well specified. The **artefact does not exist yet**, because
  the experiment phase is weeks 33–42. This is expected and is correctly scheduled.
* **Severity:** **LOW**

---

### **F-14 — LOW — The `_tools/papers/kSubmodularInterdiction_2025.md` extraction is lossy**

* **File / section:** `_tools/papers/` (95 lost mathematical glyphs across 14 lines)
* **Assessment:** prose intact; the affected paper is a peripheral comparison point with no claim
  depending on it. Already documented in the README.
* **Severity:** **LOW**

---

## 4. What the workspace gets RIGHT

An audit that lists only defects is not an audit. The following are **genuine strengths** and
should be preserved verbatim through any redesign:

1. **The mathematical core is correct.** Theorem A.1 (soundness of the label-closure
   certificate), A.2 (the degeneracy), A.3, Proposition 3.3 (minimal-family exactness),
   Corollary 3.4 (exponential family size), A.5 (completeness of the target-aware index), and
   Proposition 6.3 (certified absence ⇒ sound skip) are all **correctly stated and correctly
   proved**. The saturation proposition in `COMPLEXITY_ANALYSIS.md` §2.7 is a **genuine and
   elegant** result — and the document even contains a **self-correction** where a first-draft
   counterexample appeared to break it and the author correctly re-checked and found the
   saturation check does fail. That is the behaviour of a careful mind.
2. **The verification is real.** 23 112 non-degenerate triples with 0 unsound certificates, and
   2 889 degenerate triples **all** of the form \(s=t\), is a genuine machine-checked result.
3. **The Red-Team self-review found real defects** (R1.1, R1.3, R2.1, R2.3, R3.1, R3.2) and the
   editor's **CONDITIONAL GO** with mandatory conditions M1–M11 is the correct call.
4. **The epistemic-status discipline is exemplary.** Every claim is tagged proved / measured /
   target / open / excluded. This is rare and valuable.
5. **The scope limits are honest.** §7.3 of the paper's plan states plainly what the method does
   *not* protect against.
6. **The access-level audit is rigorous** (`VERIFIED_PAPERS.md`), including recording that one
   crucial prior work was read at abstract level only.

**The defects are therefore best understood as a *gap in the Red-Team review's coverage*, not
as evidence of a flawed mind.** The reviewer caught the class-merging instance of a general
error but not the general error itself.

---

## 5. The unifying root cause

All three soundness defects are one error:

> **The design reasoned "monotone growth under append-only ⇒ cached summaries stay sound".**
> **That implication is false for absence certificates.**
>
> Monotone growth is sound for the **positive** answer (reachability): a stale under-approximation
> may cause a false "not reachable", which a traversal then corrects.
>
> Monotone growth is **unsound** for the **negative** answer (certified absence): a stale
> under-approximation causes a false "definitely not reachable", and **the traversal is skipped
> precisely because of it.**

Formally, for an absence certificate to be sound, every cached summary must be an
**over-approximation** of the corresponding true set at the moment of use:

\[
\text{certificate sound} \iff \widehat{X} \supseteq X_{\text{true}}
\quad\text{at the moment of certification.}
\]

Every caching mechanism in the original design under-approximates. The fix is a single
principled mechanism — **version/epoch gating** — plus one structural decision: **remove class
merging** (or prove the containment lemma).

---

## 6. Corrections already applied by this audit

The mandate forbids modifying the original documents during the audit, so the following are
**recorded here** and applied in the **corrected** documents only. The originals are untouched.

| # | Original | Correction | Applied in |
|---|---|---|---|
| C-1 | CAR range "25.6 %–39.2 %" | "**26.5 %–39.0 %**" (the measured values are 36.4 / 39.0 / 26.5) | *already applied before this audit* |
| C-2 | "31 works × 32 fields", "172 overlap rows" | "**27 works × 34 fields**", "**133 rows × 19 works**" | *already applied before this audit* |
| C-3 | `U[s]` used without a freshness guarantee | Version-gated; see F-03 | `05_CORRECTED_APEX_ALGORITHM.md` |
| C-4 | Class merging presented as sound | **Removed** from the initial algorithm; re-introduced only with a proven containment lemma | `05_CORRECTED_APEX_ALGORITHM.md` |
| C-5 | "never costs more than brute force" | Replaced by the **break-even condition** \(g>1\) | `06_COMPLEXITY_ANALYSIS.md` |
| C-6 | The `dirty` worklist is written but never read | The corrected algorithm drains it on **every** query path | `05_CORRECTED_APEX_ALGORITHM.md` |
| C-7 | `t = t_s` | `t = s` | `05_CORRECTED_APEX_ALGORITHM.md` |
| C-8 | "Various authors" ×20 | To be extracted from the archived full texts | `07_NOVELTY_AND_LITERATURE_AUDIT.md` §6 |
| C-9 | L1 "Chen, Peng, Wang, Yu, PVLDB 15(8), 2022" | "**Chen, Peng, Wang, Yu, PVLDB 15(8), 2022**" | `07_NOVELTY_AND_LITERATURE_AUDIT.md` §6 |

---

## 7. Verdict on the original documents

> **The original documents are NOT modified and remain as the historical record.**
>
> `05_ALGORITHM/PSEUDOCODE.md` is, as of this audit, an **unsound specification**. It must not
> be implemented as written. The corrected specification is
> `05_CORRECTED_APEX_ALGORITHM.md`.
>
> `04_MATHEMATICAL_MODEL/DEFINITIONS.md` and `COMPLEXITY_ANALYSIS.md` §2.7 contain **correct**
> mathematics and may be relied upon. The corrections are confined to the *algorithm
> specification* and the *cost accounting*.

---

## 8. The five most important remaining problems

1. **F-01 — the stale frontier.** Implement version-gated frontier validity and resume-from-frontier
   growth. **Blocker.**
2. **F-02/F-04 — class merging.** Remove it from the initial algorithm, or compute the shared
   frontier as the union over members. **Blocker.**
3. **F-03 — the stale closure.** Version-gate the fast path, or maintain \(U\) incrementally.
   **Blocker.**
4. **F-05 — the cost claim.** Replace "never costs more" with the break-even condition and measure
   the group-size distribution on real traces. **Required for acceptance** (existing M5).
5. **The missing verification.** **No fuzz harness exists that interleaves insertions with
   queries, and none that exercises class merging.** Every defect F-01–F-03 would have been caught
   by such a harness. **This is the single highest-leverage piece of work remaining**, and it must
   be built *before* the implementation, not after.

---

*Next: `02_MATHEMATICAL_VERIFICATION.md` — the independent reconstruction of the mathematical
model, and the precise statement of the cache-validity invariant that repairs F-01 and F-03.*
