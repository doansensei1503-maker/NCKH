# Learning Resources — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03

**Scope note.** This list covers only the resources the project actually needs. §XXIII of the
mandate explicitly warns against using complexity for its own sake; a 200-item reading list would
be the wrong answer. Every entry below states **why it is on the list** and **when it is used**.

**Accessibility note.** Every paper listed as "FULL" in `01_LITERATURE_REVIEW/VERIFIED_PAPERS.md`
was retrieved through an open channel in this environment and is archived under `_tools/papers/`.
Resources marked **[paywalled]** require the author's own institutional access and are listed so
the author can plan for them.

---

## 1. The papers that carry the project

These are not "further reading" — they are the **primary inputs** to the paper.

| # | Work | Access | Role | Weeks |
|---|---|---|---|---|
| 1 | **Zhang, Bonifati & Özsu — *Indexing Techniques for Graph Reachability Queries***, ACM CSUR 58(6) Art. 156, 2025. DOI 10.1145/3776737 · preprint arXiv:2311.03542 | **FULL** (archived, 1 234 lines) | The **anchor**: the taxonomy and the **§5.1 open challenge** | 1, 8, 9 |
| 2 | **Chen, Peng, Wang, Yu — *DLCR: Efficient Indexing for Label-Constrained Reachability Queries on Large Dynamic Graphs***, PVLDB 15(8), 2022. DOI 10.14778/3529337.3529348 | **FULL** (archived, 617 lines) | The **complete** counterpart; the space ceiling \(O(\|V\|\|E\|)\) | 2, 7, 9 |
| 3 | **Valstar, Fletcher & Yoshida — *Landmark Indexing for Evaluation of Label-Constrained Reachability Queries***, SIGMOD 2017, pp. 345–358. DOI 10.1145/3035918.3035955 | **[paywalled] — MANDATORY (M11)** | The **closest prior work**; the correctness-axis differentiation | **10** |
| 4 | **NeuroTaint — arXiv:2604.23374** | **FULL** (archived, 666 lines) | The **motivation**; the heuristic cost rule; the DCPG | 3, 12 |
| 5 | **PACE — arXiv:2610.01349** | **FULL** (archived, 1 048 lines) | The **append-only property (Definition 1)**; the provenance graph | 12, 14 |
| 6 | **TTP — Zenodo 10.5281/zenodo.20793383** | **[UNVERIFIED-FULL]** (record + abstract) | The cross-session problem; the "no index" gap | 12, 16 |
| 7 | **Fides — arXiv:2505.23643** | **FULL** (archived, 1 166 lines) | The sound-but-conservative baseline | 12 |
| 8 | **Limits of IFC Enforcement for Agentic Systems — arXiv:2611.10395** | **FULL** (archived, 202 lines) | The label-creep limit; the declassification dual | 5, 14 |
| 9 | **PCAS — arXiv:2602.16708** | **FULL** (archived, 1 489 lines) | The declarative-approach comparison | 12, 15 |
| 10 | **CaMeL — arXiv:2503.18813** | **FULL** (archived, 1 823 lines) | The data-flow-auditing comparison | 12 |
| 11 | **Incremental Reachability Index — SEA 2025, LIPIcs 372**. DOI 10.4230/LIPIcs.SEA.2025.9 | **FULL** (archived, 272 lines) | The closest work in the **update model** | 11 |
| 12 | **When Static Reachability Says No — arXiv:2610.39504** | **[ABS]** | The **closest neighbour** in the epistemic dimension | 13 |
| 13 | **FLARE — arXiv:2109.01321** | **[ABS]** | The closest IFC-indexing work (static) | 13 |
| 14 | **P2H+ — *Answering Billion-Scale Label-Constrained Reachability Queries within Microsecond***, PVLDB 13(6), 2020, pp. 812–825. DOI 10.14778/3380750.3380753 | **[ABS]** | The fast-but-unsound reference | 9 |
| 15 | **ActGov — arXiv:2609.24446** | **FULL** | The crowding evidence (rejects Candidate E) | 12 |
| 16 | **VEPA — arXiv:2610.12813** | **FULL** | The crowding evidence | 12 |
| 17 | **Progent — arXiv:2504.11703** | **FULL** | The crowding evidence | 12 |
| 18 | **AgentArmor / AgentGuard / VeriGuard — arXiv:2508.01249 / 2509.23864 / 2510.05156** | **FULL** | The heuristic-guard landscape | 12 |
| 19 | **RoMA — arXiv:2504.17723** | **FULL** | The statistical-guarantee contrast | 12 |
| 20 | **Certified Robustness Does Not Imply Model Security — arXiv:2506.13024** | **FULL** | The conceptual parallel | 14 |

**Total full texts to read: 22.** That is a realistic 12-week reading load at ~5 h/week.

---

## 2. Mathematics

### 2.1 Graph theory

| Resource | Why | Weeks |
|---|---|---|
| **Diestel, *Graph Theory*, 5th ed., Springer, 2017** — chapters on trees, cuts, and connectivity | The cut/barrier relationship that explains our certificate's shape | 1–4 |
| **Diestel, *Graph Theory*, 5th ed. — Chapter 2** (basic concepts, paths) | The path/walk distinction; the zero-length path | 1 |
| **Chartrand & Zhang, *A First Course in Graph Theory*** | An alternative, gentler treatment if Diestel is too dense | 1–3 |
| **The CSUR survey's own graph-theoretic sections** | The precise terminology the community uses — **use this vocabulary in the paper** | 9 |

### 2.2 Lattices, orders, and abstract interpretation

| Resource | Why | Weeks |
|---|---|---|
| **Cousot & Cousot (1977), *Abstract Interpretation: Frameworks for Building Static Analysis Tools*** | The theoretical home of the construction | 5 |
| **Nielson, Nielson & Hankin, *Principles of Program Analysis*, MIT Press, 2005** — the abstract-interpretation chapters | A more accessible modern treatment | 5 |
| **Davey & Priestley, *Introduction to Lattices and Order Theory*** | Lattices from scratch | 5 |
| **Davey & Priestley, *Introduction to the Theory of Lattices and Order* — the anti-chain section** | The \(\mathcal{M}(s,t)\) characterisation | 7 |

### 2.3 Complexity

| Resource | Why | Weeks |
|---|---|---|
| **Arora & Barak, *Computational Complexity: A Modern Approach*, Cambridge, 2009** — chapters 1, 7, 8 (NP-completeness, space, fine-grained) | The reduction vocabulary; the space-bound arguments | 3, 20 |
| **Saks & Wigderson, or the standard dynamic-reachability lower-bound notes** | The conditional lower bounds that frame the whole project | 11 |
| **Hemaspaandra & Spinelli — the dynamic reachability lower-bound papers** | The specific conditional lower bounds for dynamic reachability | 11 |
| **Sperner's theorem (a standard combinatorics textbook, e.g. Anderson, *A First Course in Combinatorial Mathematics*)** | The exponential family size | 7 |

### 2.4 Statistics (the minimum needed)

| Resource | Why | Weeks |
|---|---|---|
| **Wasserman, *All of Statistics*, Springer, 2004** — the bootstrap and the hypothesis-testing chapters | Enough to run and *report* the statistics correctly | 37–40 |
| **The SciPy `scipy.stats` documentation** (wilcoxon, bootstrap) | The implementation reference | 37–40 |
| **Any university lecture notes on the bootstrap and the Wilcoxon signed-rank test** | The interpretation, which is where mistakes happen | 37–40 |

### 2.5 Discrete maths for the "hidden" prerequisites

| Resource | Why | Weeks |
|---|---|---|
| **Rosen, *Discrete Mathematics and Its Applications*, 8th ed.** — chapters on sets, relations, partial orders, and induction | The prerequisite gaps, filled quickly | 1–2 |

**Explicit recommendation:** do **not** try to read a rigorous "Abstract Algebra" or "Measure Theory"
text. The mathematics this project needs is **discrete**, and the roadmap in
`MATHEMATICS_ROADMAP.md` is the curriculum.

---

## 3. Algorithms and data structures

| Resource | Why | Weeks |
|---|---|---|
| **Cormen, Leiserson, Rivest & Stein, *Introduction to Algorithms*, 4th ed., MIT Press, 2022** — Part I (the fundamentals), ch. 22 (graph algorithms), ch. 20 (DP) | The base; the graph-algorithm sections are the ones to read carefully | 1–3 |
| **Roughgarden, *Algorithms Illuminated* (series)** | The intuition-first companion; useful when CLRS is too formal | 1–4 |
| **Mitzenmacher & Upfal, *Probability and Computing*, 2nd ed.** — the hashing chapter | The Bloom-filter false-positive analysis (counterexample 2.3) | 9 |
| **Clausen, "Basic Concepts in Cryptography"** — *not* needed; instead: **the Bloom-filter paper (Bloom, 1970), ACM SIGMOD Record 1(2)** | The original source of the false-positive bound we use | 9 |
| **Alstrup, "The amortised complexity of union-find"** — *not* needed | — |

---

## 4. AI-agent security (the applied half)

### 4.1 The primary sources

See §1 above — the 11 agent-security papers are the curriculum. **They are read in the order
given in `AI_SECURITY_ROADMAP.md` §1.3, not in the order in the table.**

### 4.2 The background (only what is actually needed)

| Resource | Why | Weeks |
|---|---|---|
| **A paper on prompt injection (e.g. the "Not what you've signed up for" / indirect-injection line of work, or Greshake et al., arXiv:2302.12173)** | The threat taxonomy; the direct-vs-indirect distinction | 3–5 |
| **The agent framework's own documentation** (the one we instrument) | The hook points | 6–10 |
| **The NIST AI Risk Management Framework (AI RMF 1.0, 2023)** | The vocabulary of the threat-model section; the TCB idea | 23 |
| **The MITRE ATLAS framework** | The adversary-technique taxonomy for the evaluation | 23, 34 |
| **OWASP Top 10 for LLM Applications (2025)** | The application-level threat list; the language for the industry audience | 5, 23 |

**Deliberately not on the list:** the general ML-security textbook material (adversarial examples,
backdoor attacks, membership inference). **This project is not about those**, and §6 of
`AI_SECURITY_ROADMAP.md` explains the discipline of declining them.

---

## 5. Formal verification and tools

| Resource | Why | Weeks |
|---|---|---|
| **Baier & Katoen, *Principles of Model Checking*, MIT Press, 2008** — chapters 1–3 | The soundness/completeness decomposition used in the security-property statements | 30 |
| **The z3 Python API documentation** (`z3-solver` 5.4.1) | The differential oracle (mandatory condition M6) | 30 |
| **SymPy documentation** — the sets, logic and combinatorics modules | The symbolic checks in the verification scripts | 6 |
| **NetworkX documentation** — the graph algorithms section | The generators and the oracles | 1–3 |
| **The `hypothesis` documentation** | Property-based testing for the fuzzing harness | 6, 30 |
| **A short introduction to SMT / SAT** (e.g. the "MiniSat"/"z3" tutorials) | Understanding what the oracle is actually doing | 30 |

---

## 6. Academic writing and publication (the "English" objective)

The mandate lists academic English as a learning objective. These are the resources that make
that objective concrete.

### 6.1 The mechanics

| Resource | Why | Weeks |
|---|---|---|
| **The target journal's "Guide for Authors"** (JISA / IJIS) | The actual format requirements, the section conventions, the abstract style | 43 |
| **A recent article from the target journal** (2–3 of them) | The house style, the register, the level of formality | 43 |
| **The CSUR survey, as a model of how to write a taxonomy and an open challenge** | It is a model of rigorous survey writing | 8 |
| **"How to Write a Mathematical Proof" (various university notes)** | The proof-writing conventions | 6 |

### 6.2 The practice plan (2 h/week, from week 1)

| Cadence | Task |
|---|---|
| Weekly | Write a 150-word technical summary of one paper, in English, in the "IMRaD" register |
| Fortnightly | Rewrite one paragraph of the manuscript in better academic English; keep both versions |
| Monthly | Read one paper outside computing (a well-written one) and note its style |
| End of Phase 3 | Write the 250-word abstract of the paper and get it critiqued |
| End of Phase 5 | Write the full introduction and get it critiqued |
| Weeks 43–46 | The final manuscript, in the journal's register throughout |

**The concrete English exercises (weeks 1–20).** Write:
1. A 100-word definition of "label-constrained reachability".
2. A 150-word summary of the CSUR survey's taxonomy.
3. A 200-word related-work paragraph on the landmark index.
4. A 250-word summary of NeuroTaint's cost rule and why it is a heuristic.
5. A 300-word statement of your own contribution, revised three times.
6. A 100-word "what we do not claim" paragraph — **harder than it looks, and highly valuable.**

---

## 7. The tools (the environment, verified)

| Tool | Version (verified 2026-12-03) | Role | Install |
|---|---|---|---|
| **Python** | **3.13.6** (via `py.exe`) | Everything | `python.org` |
| **SymPy** | **1.14.0** | Symbolic verification of the induction steps | `pip install sympy` |
| **NetworkX** | **3.7** | Graph generation and manipulation | `pip install networkx` |
| **z3-solver** | **5.4.1** | The SMT differential oracle | `pip install z3-solver` |
| **NumPy / SciPy / pandas / matplotlib** | to be pinned | The statistics and the figures | `pip install numpy scipy pandas matplotlib` |
| **psutil** | to be pinned | Peak-RSS measurement | `pip install psutil` |
| **Zotero** (or any reference manager) | — | The bibliography | `zotero.org` |
| **LaTeX + a journal template** | — | The manuscript | MiKTeX / TeX Live |
| **Git + GitHub** | — | The artefact repository | — |
| **Zenodo** | — | The artefact DOI | — |

**Environment pinning (mandatory before the final run).** `pip freeze > requirements-lock.txt`,
committed, and the final experiments re-run in a clean environment.

---

## 8. What we deliberately do **not** read

| Not reading | Why |
|---|---|
| The full CSUR survey's algorithmic half in one sitting | It is 1 234 lines; it is read **against a purpose** (§4.1, §4.1.4, §4.1.6, §5.1), not linearly |
| Every paper on dynamic graph algorithms | Only the parts that bear on the update model |
| Adversarial-ML papers | Off-topic (see `AI_SECURITY_ROADMAP.md` §6) |
| The formal-verification textbooks beyond ch. 1–3 | We need the concepts, not the machinery |
| Bayesian statistics, measure theory, stochastic processes | Not needed |
| Anything about LLM training, fine-tuning, or RLHF | Not our layer |
| The whole taint-mode lattice theory | Deferred (OP-5) |

**A 52-week project at 45 h/week is ≈ 2 340 hours. That is roughly 20–25 full papers read
carefully, not 200 skimmed.** The list above is sized for that reality.

---

## 9. The reading log (a required artefact)

Every paper read gets a **one-page note** in `notes/papers/` using the template in
`AI_SECURITY_ROADMAP.md` §3.1. The notes are:

* the **evidence base** for the literature matrix;
* the **raw material** for the related-work section;
* the **portfolio artefact** (a public `notes/` directory demonstrates the reading depth);
* the **audit trail** for the novelty claim.

**The "Would I accept this paper?" question at the end of each note is the point of the
exercise.** It converts reading into reviewing.

---

## 10. Resources we will create (the project's own outputs)

These are as valuable as the inputs, and they are what makes the portfolio.

| Artefact | Description | Week |
|---|---|---|
| `notes/mathematics/` | The mathematical notes: every definition, worked example and proof in our own words | 1–32 |
| `notes/papers/` | The 20+ one-page paper notes | 9–16 |
| `notes/security_model.md` | The threat model | 23 |
| `tools/verify_theorem.py` | The machine verification of the soundness theorem | 6, 19, 30 |
| `tools/` (the full implementation) | The index, the baselines, the oracle | 25–30 |
| `06_EXPERIMENTS/` | The benchmark, the fuzzing harness, the dataset, the raw results | 33–41 |
| The **paper** | The manuscript + the appendices | 43–46 |
| The **artefact** (Zenodo DOI) | The reproducible package | 41 |
| The **research talk** (20 min) | The presentation | 51 |
| The **Vietnamese executive summary** | For the author's own use and for the applications | 51 |

---

## 11. The one-page resource plan

| Phase | Weeks | What is read | What is produced |
|---|---|---|---|
| **1 — Foundation** | 1–4 | The Python/NetworkX docs; the CSUR survey §1–2; the DLCR problem section; the NeuroTaint Sections 1–4 | The toolchain; the problem statement; the first 8 searches |
| **2 — Math & algorithms** | 5–8 | CLRS Parts I & ch. 20/22; the abstract-interpretation intro; the CSUR survey in full | The fixpoint engine; the verification harness; the ceiling index |
| **3 — Literature** | 9–16 | The landmark index (full); SEA 2025; the 11 agent-security papers; the epistemic and IFC literature | The literature matrix; the contrast table; the novelty report; the open-problems map |
| **4 — Modelling** | 17–24 | The classical IFC sources; the complexity sources; the reference material for the proofs | The definitions; the counterexamples; the two theorems; the threat model |
| **5 — Algorithm** | 25–30 | The z3/SymPy/NetworkX documentation; the implementation references | The implementation; the baselines; the three oracles |
| **6–7 — Proof & prototype** | 31–36 | The remaining reference material only | The reviewed proofs; the dataset; the harness |
| **8 — Experiments** | 37–42 | The SciPy statistics documentation | The results; the figures; the artefact |
| **9–10 — Writing** | 43–52 | The target journal's guide; 2–3 recent articles from it | The manuscript; the talk; the portfolio |

**Total reading load: ≈ 24 papers read in full + ≈ 8 documentation sets + 1 journal style guide.**
That is the honest, achievable number for this project — and it is enough.
