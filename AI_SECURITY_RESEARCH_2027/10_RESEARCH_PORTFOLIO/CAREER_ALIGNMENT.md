# Career Alignment — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03
**Targets:** AI Security Engineer · AI Security Researcher · AI Research Engineer · Algorithm
Engineer · Cybersecurity Researcher · Formal Verification Engineer · **Viettel Digital Talent 2028**

---

## 1. The strategic argument in one paragraph

The project is **not** chosen because it "looks impressive". It is chosen because the
**skill stack it builds** is the stack that the target roles actually hire for, and because the
**deliverables** it produces are the artefacts those roles recognise.

| What the role needs | What this project produces | Gap |
|---|---|---|
| Can you reason about *security guarantees*, not just detection rates? | A **proved and machine-verified** soundness guarantee, plus the theorem that the guarantee is *not* enough by itself | **Closed** |
| Can you build *algorithmic* systems, not just applications? | A new index construction with a complexity analysis and an implementation | **Closed** |
| Can you read the research literature critically? | A PRISMA-compliant review with 34 structured queries, 22 archived full texts, a 133-row overlap matrix, and a self-directed Red-Team review | **Closed** |
| Can you do *security evaluation* rigorously? | An independent-oracle fuzzing protocol, adversarial episodes, a confusion matrix, and a **zero** violation count | **Closed** |
| Can you *write*? | A manuscript, a technical talk, and a 2 000-line implementation with tests | **Closed** |
| Do you have a *research record*? | A submitted paper, a preprint, a DOI, a public artefact | **Open — Phase 10** |

**The compound effect.** Most candidates for these roles have *either* an implementation *or* a
paper. This project produces **both**, plus the unusual third item: a **publicly auditable
soundness artefact**. For a security role, an artefact that demonstrates *"I can prove my own
system is sound, and I checked it against an independent implementation"* is a **strong
differentiator**.

---

## 2. Role-by-role analysis

### 2.1 AI Security Engineer

| Dimension | Fit | Evidence |
|---|---|---|
| **Core relevance** | ★★★★★ | The work *is* a security mechanism for AI agents, with a formal guarantee and a runtime integration. |
| **What it demonstrates** | Threat modelling; trust boundaries; an instrumented runtime; an adversarial evaluation; the awareness of what a mechanism does **not** protect against | §3.5 of the paper; the instrumented agent; the benign/adversarial evaluation |
| **What a hiring manager asks** | "Can you build something that detects attacks and *prove it works*?" | The 0-violation fuzzing result; Theorem A.1 |
| **Interview questions it prepares for** | "How do you prevent prompt injection?" "How do you reason about taint in an agent?" "What is a trusted computing base?" | The security model; the IFC notes |
| **Gap** | Some roles expect offensive security (pentesting, exploitation). We do **not** train that. | **Accepted** — this is a *defensive / formal* AI-security profile, which is a distinct and increasingly common specialisation. |
| **Verdict** | **Excellent fit.** The strongest of the target roles. | — |

### 2.2 AI Security Researcher

| Dimension | Fit | Evidence |
|---|---|---|
| **Core relevance** | ★★★★★ | The output *is* a research contribution: a new guarantee, a construction, a proof, an evaluation. |
| **What it demonstrates** | Independent problem selection; novelty verification with an auditable protocol; a Red-Team self-review; the ability to *discard* five of seven proposed ideas on evidence | `03_TOPIC_SELECTION/RESEARCH_CANDIDATES.md`; `09_PEER_REVIEW/` |
| **What a hiring manager asks** | "How do you know your idea is new?" | The search protocol; the Round-3 re-validation; the forbidden-formulation list |
| **Interview questions** | "How would you decide a topic is infeasible?" "What is a conditional lower bound and why does it matter here?" | The gates; the sensitivity analysis |
| **Gap** | A research role may prefer a **published** paper. A *submitted* manuscript is not yet a published one. | **Managed** — Phase 10 includes the preprint, the workshop paper, and the revision. |
| **Verdict** | **Excellent fit, pending the publication record.** | — |

### 2.3 AI Research Engineer

| Dimension | Fit | Evidence |
|---|---|---|
| **Core relevance** | ★★★☆☆ | The project is an *AI-systems* contribution rather than a modelling one. |
| **What it demonstrates** | Building an instrumented agent; production-quality Python; a reproducible harness; the ability to measure rather than assume | The implementation; the artefact |
| **Gap** | This role often expects deep ML modelling (training, architectures, evaluation of learning methods). **We have none of that.** | **Real gap.** If this role is the target, add a small, coherent ML component: e.g. compare the certificate against an LLM-judged taint classifier on the same traces (**which is already experiment E10's baseline!**). That converts the gap into a strength: *"our structural certificate vs. their learned classifier."* |
| **Verdict** | **Good fit with a deliberate adjustment** — lean into the structural-vs-learned comparison. | — |

### 2.4 Algorithm Engineer

| Dimension | Fit | Evidence |
|---|---|---|
| **Core relevance** | ★★★★☆ | The construction, the complexity analysis, the amortised bound, the benchmarking methodology. |
| **What it demonstrates** | Complexity reasoning; data-structure design; performance engineering; the discipline of a fair benchmark | §5 of the paper; the baseline suite; the fair-timing methodology |
| **Gap** | Many algorithm-engineering roles want **large-scale systems** (distributed, GPU, terabyte-scale). We work at \(n\le10^6\) on one PC. | **Accepted** — the *reasoning* is what is being demonstrated; the scale is stated honestly. |
| **Interview questions** | "Explain an amortised analysis." "How do you benchmark fairly?" "When is a partial index better than a complete one?" | The amortised proof; the fairness conditions F1–F10; the Pareto discussion |
| **Verdict** | **Strong fit.** | — |

### 2.5 Cybersecurity Researcher

| Dimension | Fit | Evidence |
|---|---|---|
| **Core relevance** | ★★★☆☆ | The domain is AI-agent security, not classical network security. |
| **What it demonstrates** | Security research methodology; a formal guarantee; a threat model | The security model; the threat taxonomy |
| **Gap** | Classical CV work (binary exploitation, network protocols, reverse engineering) is absent. | **Accepted.** The trajectory is AI-security, and a specialised researcher profile is more valuable than a generalist one at the entry level. |
| **Verdict** | **Adjacent fit.** The AI-security specialisation is the differentiator. | — |

### 2.6 Formal Verification Engineer

| Dimension | Fit | Evidence |
|---|---|---|
| **Core relevance** | ★★★★☆ | Soundness proofs, an SMT-based differential oracle, an abstract-interpretation framing, a machine-verification harness. |
| **What it demonstrates** | The ability to state and check a property; to build an *independent* checker; to know the limits of what a guarantee covers | `verify_theorem.py`; the z3 oracle; the "proved / measured / open" table |
| **Gap** | The role may expect model checking, theorem provers (Coq/Lean/Isabelle), or hardware verification. We use **z3** but not a proof assistant. | **Accepted for now; a possible future step.** A **Lean/Coq formalisation of Theorem A.1** would close this gap — it is a well-scoped 2–4-week side project in Phase 5 or 6 that would materially strengthen the formal-verification application. **Recommended as an optional stretch.** |
| **Verdict** | **Strong fit with a cheap available upgrade** (the Lean formalisation). | — |

### 2.7 Viettel Digital Talent 2028

| Dimension | Fit | Evidence / preparation |
|---|---|---|
| **What the programme values** | Technical depth, problem framing, an original contribution, the ability to explain it, and **individual initiative** | Everything above |
| **The distinguishing factor** | **A single author produced a peer-review-grade research contribution from scratch**, with a documented method, an auditable novelty claim, and a self-directed adversarial review. | The whole workspace |
| **How to present it (3 minutes)** | "I found an open challenge in the ACM Computing Surveys' reachability-indexing taxonomy. I re-derived the prior work, found that the existing partial indexes can give *wrong* security answers, designed and proved a sound alternative, verified it against an independent implementation on 23 000+ test cases with zero failures, and instantiated it as a runtime skip condition for AI-agent security." | The 3-minute talk (see `PORTFOLIO_PLAN.md` §5) |
| **Preparation gap** | Viettel competitions often value a **working demo** and a **non-academic framing**. | Build the demo (§5 of the portfolio plan) |
| **Verdict** | **Highly competitive if the artefact and the demo are ready.** The story — "a subtle correctness bug in a known optimisation, found and fixed by a formal argument" — is exactly what a technical jury rewards. | — |

---

## 3. The skill matrix (what is acquired, and where it is evidenced)

| Skill | Level acquired | Evidence artefact | Interview-usable? |
|---|---|---|---|
| **Formal specification** | Advanced | `DEFINITIONS.md`; the theorem ledger | ✔ "State the problem precisely before solving it" |
| **Theorem proving** | Intermediate–advanced | Theorem A.1; the amortised bound; the compositional theorem | ✔ |
| **Machine verification / differential testing** | Advanced | `verify_theorem.py`; the 3-oracle harness; z3 | ✔ **A strong differentiator** |
| **Graph algorithms** | Advanced | The index construction; the frontier algorithm; the closure DP | ✔ |
| **Complexity analysis** | Intermediate–advanced | The amortised bound; the lower bound; the complexity table | ✔ |
| **Algorithm design & implementation** | Advanced | The implementation; the baseline suite; the fair benchmarking | ✔ |
| **Performance engineering** | Intermediate | The break-even analysis; the timing methodology; the memory accounting | ✔ |
| **Statistics & experimental design** | Intermediate | The pre-registered criteria; the CIs; the tests; the effect sizes | ✔ |
| **Systematic literature review** | Advanced | The protocol; the log; the matrix; the PRISMA flow | ✔ **Rare and valued** |
| **Novelty verification** | Advanced | The Round-3 re-search; the 133-row overlap matrix | ✔ **A core research skill** |
| **AI-agent security** | Advanced | The threat model; the instrumented agent; the evaluation | ✔ |
| **Information-flow control** | Intermediate–advanced | The IFC notes; the lattice correspondence | ✔ |
| **Python (advanced)** | Advanced | The codebase; the tooling; the artefact | ✔ |
| **Systems/security engineering** | Intermediate | The instrumentation; the manifest; the checksums | ✔ |
| **Academic writing (English)** | Intermediate→Advanced | The manuscript; the notes; the talk | ✔ |
| **Project management** | Advanced | The 52-week plan; the 6 gates; the fallbacks | ✔ **Very relevant to a research-engineer role** |

**Note what is *not* listed:** LLM training, model fine-tuning, RL, GPU engineering, distributed
systems, low-level systems programming. **Those are deliberate exclusions** for a 52-week solo
project. Claiming them would be dishonest; a hiring manager who probes will find out.

---

## 4. The portfolio's role in each application

| Application | What to submit | The differentiator |
|---|---|---|
| **Viettel Digital Talent 2028** | The 3-minute talk + the demo + the 1-page paper summary | "A subtle correctness bug in a known optimisation, found by a formal argument and verified on 23 000 cases" |
| **AI Security Engineer (startup)** | The CV + the artefact link + a 5-minute walkthrough of the security model | "I can build a security mechanism **and prove** what it does and does not protect against" |
| **AI Security Researcher (lab)** | The CV + the manuscript/preprint + the notes directory | An auditable research process, including the parts we got wrong and fixed |
| **Algorithm Engineer** | The CV + the implementation + the benchmark | A rigorous benchmarking methodology, including a *fairness conditions* list that most candidates cannot produce |
| **Graduate studies (MS/PhD) applications** | The CV + the publication record + a research statement | A coherent research programme: the lattice generalisation, the multi-agent extension, the cross-session certificate |

---

## 5. The risks to the career plan, and the mitigations

| # | Risk | Impact | Mitigation |
|---|---|---|---|
| **CR1** | **The paper is rejected.** | The "published paper" credential is missing | **Three mitigations, pre-registered:** (a) the **workshop paper** at week 42 (a CCS/NDSS/IEEE-CCIS workshop) gives an early, cheaper acceptance; (b) the **preprint** on arXiv gives a citable DOI immediately; (c) the **artefact** (Zenodo DOI) is citable on its own and demonstrates the work independently of the paper's fate. **A rejected submission with a public artefact and a workshop paper is still a strong candidate.** |
| **CR2** | **The project overruns.** | The paper is not submitted in 52 weeks | The phase structure makes each phase a **complete unit**; the gates force early pivots; the pivots produce *smaller but valid* papers (Pivot 1/2/3) |
| **CR3** | **The dataset fails** (no \(k_{\text{eff}}\ge4\) corpus). | The applied contribution weakens | The `SYN-AGENT` synthetic family + self-generated traces + the explicit claim restriction; disclosed in the abstract |
| **CR4** | **The English is not good enough.** | Desk rejection at an English-language journal | The 2 h/week practice block from week 1; the fortnightly paragraph rewrites; the abstract written three times; the early workshop feedback |
| **CR5** | **One person, no co-author, no supervisor.** | Some labs and competitions expect a team | **Position it as a strength**: *"the entire pipeline — from the search protocol to the machine verification — was designed and executed by one author"* is a **demonstration of independence**, which is what an AI-security researcher role is testing. Do **not** hide the single-author status; **lead with it**. |
| **CR6** | **The paper's contribution looks incremental.** | Weak applications | The **correctness-axis** argument (the landmark index's negatives can be wrong; ours cannot) is a *first-principles* argument, not a percentage claim. Lead with it. |
| **CR7** | **The scope is too narrow** ("only one AI-agent framework"). | A reviewer asks for generality | The framework-independence claim: the method operates on a **provenance DAG**, and the *extraction* is the only framework-specific part. The `SYN-AGENT` family and the multi-framework traces support this. |

---

## 6. The 12-month positioning (how to describe it)

**One line for the CV:**
> *Designed, proved and implemented APEX — a provably sound partial index for label-constrained
> reachability on append-only AI-agent provenance graphs — yielding a certified skip condition
> for runtime information-flow monitoring. Soundness machine-verified on 23 000+ test cases with
> zero violations. (Single-author.)*

**One line for a cover letter:**
> *I re-derived the reachability-indexing literature from scratch, identified that the standard
> partial-index mechanism can produce **incorrect negative answers** — acceptable for search,
> fatal for a security monitor — and built, proved and verified a sound alternative that costs
> \(O(1)\) per certified query and amortised \(O(1)\) per edge insertion, then instantiated it as
> a provable runtime skip in AI-agent security.*

**The 30-second answer to "what did you actually do?":**
> *"I found a subtle correctness problem in a published optimisation strategy, wrote the proof
> showing where it breaks, designed a replacement with a guarantee I could verify mechanically,
> and turned that guarantee into a real speedup for AI-agent security monitoring."*

---

## 7. The follow-on research programme (the PhD conversation)

The three deferred candidates form a coherent programme — this is what makes the CV read as a
**direction** rather than a one-off:

| Paper | The question | Prerequisite |
|---|---|---|
| **Paper 1 (this project)** | Sound certified absence for label-constrained reachability on append-only provenance graphs | — |
| **Paper 2** | The **lattice generalisation**: label sets → taint-mode lattices with joins and declassification (OP-5, OP-8) | Paper 1's machinery + the IFC lattice theory |
| **Paper 3** | **Multi-agent and cross-session** certified absence: federated frontiers under partial synchrony (OP-7, OP-9) | Paper 1's epoch mechanism + distributed-systems reasoning |
| **Paper 4 (or a benchmark)** | The **open benchmark** for sound-negative partial reachability indexing (C-12) | Paper 1's harness |

**The through-line:** *how do we make security decisions about AI agents both **sound** and
**cheap**, and what does that require from the underlying data structures?* — a coherent research
question that a supervisor would recognise as viable.

---

## 8. The honest self-assessment

| Strength | Weakness |
|---|---|
| A genuinely open problem, anchored in a verified survey challenge | The problem is in a **narrow** literature — an advantage for depth, a disadvantage for reach |
| A **formal** contribution with machine verification | The trade-off theorem is **not yet proved** — the paper's weakest claim |
| A **complete pipeline** from search to artefact | **Single author**: no co-author's perspective, no lab's infrastructure |
| A **concrete** applied gain (the skipped sink analyses) | The **dataset** is the biggest unknown; it may not exist with the right label diversity |
| The **discipline** to know what is not claimed | The **English** is not native; it will need more revision than a native speaker's |
| A **self-directed Red-Team review** that found real defects before submission | That review also means the **first draft has known gaps** — which is a *feature* if the process is described honestly |

**The overall judgement.** The project is **well-suited to a solo author with 45–60 h/week over
12 months**, and it produces the artefacts that the target roles recognise. Its main risk is not
ambition but **dataset availability**, and that risk is explicitly named, monitored at two gates,
and has a pre-registered pivot.
