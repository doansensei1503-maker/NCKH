# COUNTER EVIDENCE — Phase 10

**Mandate (Master Prompt, Phase 10):** *"Chủ động tìm bằng chứng chống lại tính mới
của đề tài. Không cố bảo vệ APEX nếu phát hiện phương pháp tương đương đã tồn tại."*

This document is the adversarial half of the novelty audit. Every entry below is
evidence **against** SARC/APEX, collected deliberately.

---

## CE-1 — The core design principle was published in 2025, in a top-tier survey

**Evidence.** ACM Computing Surveys (`10.1145/3776737`), §5.1, full text read:

> *"…more recently by partial indexes **without false negatives**, such as BFL
> [84]. Although both types of partial indexes may require graph traversal, the
> design of partial indexes without false negatives is generally preferable to
> those without false positives. This is because the reachability ratio in
> real-world graphs … is typically very low. As a result, most queries are
> likely to return False. Thus, partial indexes without false negatives can
> return the correct result without traversal in most cases."*

**Counter-claim this supports.** The *idea* that a reachability index should
certify negatives (rather than merely avoid false alarms), together with the
*reason* (low reachability ratio ⇒ most queries are negative), is not the
project's insight. It is the published state of the art's understanding of
plain-graph reachability indexing, articulated in a *Computing Surveys* paper.

**Consequence.** SARC/APEX cannot be framed as discovering this principle. The
contribution must be framed as *extending* a known principle to the
label-constrained dynamic case — which the same survey also says is open. This
is a defensible framing but a **weaker** one, and the paper must not pretend
otherwise.

---

## CE-2 — The gap is stated by the field — which cuts both ways

**Evidence.** Same survey, §5.1:

> *"Designing partial indexes without false negatives for dynamic graphs remains
> an open challenge."*
> *"For path-constrained reachability queries, designing partial indexes without
> false negatives for dynamic graphs remains an open challenge."*

**Counter-claim this supports — the adverse reading.** An open challenge
listed by a survey is a **challenge**, not a **guaranteed solution**. Surveys
also list challenges that turn out to be intractable, ill-posed, or already
solved by concurrent work the survey missed. Specifically:

1. **It may be intractable.** The same survey that lists the challenge also
   documents the space cost of complete indexes (DLCR: \(O(|V||E|)\)). If the
   only way to certify negatives is to represent the reachable set exactly, then
   the "partial" requirement may be incompatible with the "sound" requirement
   in the labelled case, and the challenge may be open *because it is
   impossible*.
2. **It may be subsumed.** DLCR (2022) and SEA 2025 (2025) both post-date or
   neighbour the survey's analysis of the plain-graph case. If a *concurrent*
   line of work has already closed the plain-graph case (SEA 2025 is an
   append-only exact index with O(1) queries — arguably closing it by a
   different route), the survey's "open challenge" label may be stale for the
   plain case while remaining accurate for the labelled case.
3. **The survey's own framing is GDBMS-oriented.** §5 is titled *"Open Challenges"*
   and opens with *"…significant challenges remain in integrating full-fledged
   indexes into modern GDBMSs."* The challenges are framed as *systems
   integration* problems, not as pure-algorithm open problems. A reviewer may
   therefore read the "open challenge" sentence as a systems wish-list rather
   than a theorem-shaped research problem.

**Consequence.** The survey sentence is strong evidence that the gap is *real*.
It is **not** evidence that the gap is *solvable*, and it is not evidence that
the solution is *novel in the way the project claims*. The project's own
"Theorem Candidates" are labelled hypotheses; this audit found **no proof** of
any of them.

---

## CE-3 — The closest prior art in the update model is *plain*, and a reviewer will call that out

**Evidence.** SEA 2025 (full text read):
- append-only DAGs, insertion in topological order;
- node data **immutable** → "queries are answered properly even if new nodes are
  inserted while the query is processed";
- **constant** query time;
- Theorem 3 (Dilworth), Proposition 6 (\(O(1)\) query), Lemma 9 (logarithmic
  anchor depth);
- node data is keyed by the node's *insertion rank*.

**Counter-claim this supports.** The workspace's proposed APEX update model —
append-only provenance graph, node-local labels, epoch/versioned closures — is
*the same model* SEA 2025 already occupies, minus the labels. A reviewer from
the graph-algorithms community will see:

| APEX ingredient | SEA 2025 equivalent |
|---|---|
| append-only insertion in topological order | identical |
| node-local immutable state | identical |
| amortised per-insertion cost | chain decomposition, \(\Omega(w(G)^2)\) |
| O(1)-ish query | identical (constant) |
| **edge labels** | **absent** |
| **sound-negative certificate** | **absent** (complete index instead) |

**Consequence.** The claim "we designed an append-only dynamic index with
amortised updates" is **not novel**. The claim "we designed one that is
partial, label-constrained, and certifies negatives" **is** novel relative to
SEA 2025 — but only on the third and fourth axes. Three of the five ingredients
are shared with a 2025 conference paper that the workspace's original reference
list did not contain.

---

## CE-4 — The partial-with-sound-negatives property may be unobtainable under labels

**Evidence.** Logical, and consistent with the whole literature arc:

- BFL achieves sound negatives on plain static graphs by exploiting that
  reachable sets are small.
- Label-constrained reachability requires reasoning over *families* of reachable
  sets (one per admissible label set). The set of label sets admissible under a
  policy is potentially exponential.
- DLCR's complete route costs \(O(|V||E|)\); Landmark's partial route
  sacrifices soundness.

**Counter-claim this supports.** There is a plausible negative result here: a
partial index with sound negatives for label-constrained reachability on a
dynamic graph may be **impossible except by degenerating to a complete index**
— in which case the honest research outcome is an impossibility result plus a
conditional construction, not a new index.

**Consequence.** A 52-week single-author project betting everything on a
constructive result risks spending 26 weeks discovering a negative result. The
audit's Phase-13 scoring reflects this: a *negative-result-first* framing (prove
the impossibility boundary, then give the construction that survives it) is
strictly safer and is also a legitimate publishable contribution.

---

## CE-5 — The "soundness" of the existing prototype is already known to be broken

**Evidence.** The workspace's own technical audit (red-team findings) records:

- **F-01** — stale frontier: the incremental closure does not re-expand a
  frontier whose reachability set was later extended.
- **F-02** — class merging under-approximation: merging label classes loses
  distinctions, so the "no path" verdict is not justified.
- **F-03** — stale closure: a closure computed at epoch \(e\) is returned
  after the graph has advanced to epoch \(e+1\).

**Counter-claim this supports.** The soundness theorem that the project intends
to prove is **not true of the current implementation**. Any empirical claim
about "sound absence certificates" that is generated by the existing prototype
is therefore false. The workspace's `SUCCESS_CRITERIA.md` P8 ("never costs more
than brute force") is also independently false (audit F-05).

**Consequence.** There is currently **no working artefact** behind the claim.
The 52-week plan must budget Weeks 9–16 for the differential fuzz harness
before any performance claim can be made — and until that harness passes, the
project has no evidence that its central property holds even in its own
implementation.

---

## CE-6 — The evaluation plan rests on a metric that is not currently definable

**Evidence.** No dataset in the audited catalogue satisfies the requirements
simultaneously: append-only provenance ∧ DAG ∧ multiple edge labels ∧
ground-truth reachability. Seven of twenty candidate datasets are accessible, but
all are *tool-call trajectories*, not causal provenance graphs with labels.

**Counter-claim this supports.** "Có đủ nguồn dữ liệu để nghiên cứu trong tương lai"
(the Master Prompt's own question 7) currently has the answer **no** for a
benchmark-free evaluation. The project must either (i) instrument an agent
framework to collect labelled provenance (a 6–10 week engineering cost), or
(ii) evaluate on synthetic labelled DAGs only (weaker but honest, and defensible
if the synthetic generator is published and the break-even analysis is the
contribution).

**Consequence.** The dataset gap (GAP-05) is a **structural risk**, not a
searching gap. No further literature search will close it.

---

## CE-7 — The AI-security framing may be redundant

**Evidence.** The audited AI-security corpus already contains:
- **Fides** — formal IFC for LLM agents (full text archived).
- **CaMeL** — capability-based design patterns for agent security (full text
  archived).
- **NeuroTaint** — data-centric provenance graph + LLM judge (full text
  archived).
- **PACE** — append-only agent provenance graph (full text archived).
- **TTP** — reports cross-session soundness collapse (not read).
- **Progent**, **VEPA**, **ActGov**, **AgentArmor**, **VeriGuard**,
  **RoMA** — further design-pattern and verification work.

**Counter-claim this supports.** A reviewer in the AI-security venue will ask:
*what does SARC/APEX enable that CaMeL's capability patterns, or Fides' formal
IFC, or NeuroTaint's DCPG do not?* If the answer is "we can answer the query
faster", that is a **graph-algorithms** contribution wearing an AI-security
costume, and it will be rejected by IEEE S&P / USENIX Security as insufficiently
security-specific. If the answer is "we can *certify* absence", that is a
genuinely security-relevant capability — but it depends entirely on the
unresolved TTP question (CE-8).

**Consequence.** The project must **choose a venue** and commit. A hybrid
"we contribute to both fields" framing is the weakest option and is what most
single-author papers that straddle two communities get rejected for.

---

## CE-8 — The single most damaging unread paper

**Evidence.** TTP, Zenodo `10.5281/zenodo.20793383`. Reported cross-session
soundness collapse (100% → 3% recall). **Not read in full text.**

**Counter-claim this supports.** If TTP establishes that any *sound* absence
determination degrades to near-uselessness across sessions — and it is a
*security* paper doing so — then the core promise of SARC/APEX ("sound absence
certificates for agents") is **empirically false in the target application**.
The graph-indexing contribution would survive; the security contribution, which
is what motivates the project, would not.

**Consequence.** This must be read before anything else is designed. It is
listed first in `04_DEEP_ANALYSIS/PAPER_ANALYSIS_INDEX.md`.

---

## CE-9 — Seven relevant papers were missed by the original reference list

**Evidence.** Comparing the workspace's 47 references with the 900-paper
screened corpus: **DAGGER** (2013), **IFCA** (ICDE 2023), **Chen & Singh**
(TODS 2021), **DLQ** (CIKM 2021 demo), **Dyck-CFL** (PACMPL 2022), **Bulteau
et al.** (SEA 2025) and **M2HL** (PVLDB 2025) were **all absent** from the
original list. Several are directly on-topic. DLCR's own paper, the SEA 2025
paper, and the CSUR survey were likewise absent from the reference list even
though they are now the project's three closest comparators.

**Counter-claim this supports.** The workspace's pre-audit novelty assessment
cannot be relied upon for anything. It was based on a reference list that missed
~40% of the directly comparable work, and it did not include a single systematic
search protocol.

**Consequence.** This audit supersedes the workspace's earlier novelty
assessment in full. Any earlier statement in the repository that "no prior work
does X" should be treated as unverified until re-checked here.

---

## CE-10 — The Q1/Q2 claim cannot be fully substantiated

**Evidence.** `02_Q1_Q2_COVERAGE/ACCESS_LIMITATIONS.md`: JCR has no public API
and was verified for only 12 of 117 journals; Scopus CiteScore has no public API
and no *quartile* was verified at all; 3 journals have no SCImago record; 3 have
no Crossref ISSN record.

**Counter-claim this supports.** Any institutional or journal-targeting claim
based on "Q1/Q2 coverage" in this repository is, for 105 of 117 journals,
verified **only against SCImago/SJR**. If the target venue's editorial board
requires JCR quartiles (as ACM does not, but many national evaluation systems
do), the claim is incomplete.

**Consequence.** The Q1/Q2 evidence is *good enough for journal selection
strategy* and *not good enough for a formal institutional claim*. Stated
plainly in `ACCESS_LIMITATIONS.md` §2 and §6.

---

## Net assessment

| Claim in the workspace | Verdict from the counter-evidence |
|---|---|
| "First dynamic label-constrained reachability index" | **FALSE** — DLCR (2022), DAGGER (2013), SEA 2025 |
| "First partial label-constrained reachability index" | **FALSE** — Landmark (2017) |
| "First append-only incremental reachability index with amortised updates" | **FALSE** — SEA 2025 |
| "First index with sound negatives for reachability" | **FALSE** — BFL-family, CSUR §5.1 |
| "First index with sound negatives for *dynamic, label-constrained* reachability" | **SURVIVED** — CSUR §5.1 states it as an open challenge; corroborated by ICDE 2022 |
| "First certified absence scheme for AI agents" | **UNRESOLVED** — depends on TTP (CE-8) |
| "Sound absence certificates are implementable" | **CONTRADICTED by the project's own prototype** (F-01, F-02, F-03) |
| "Sufficient data exists for evaluation" | **FALSE** — GAP-05 is structural |
| "Feasible for one author in 52 weeks" | **CONDITIONAL** — depends on Weeks 1–4 full-text readings and on fixing the prototype |

**The project has a thesis, but it is narrower than the workspace currently
claims:** *the first partial, dynamic, label-constrained reachability index
whose negative answers are certified.* Everything else in the framing is
either already published or not yet demonstrated.
