# Reviewer 3 — AI Security and Industrial Applications

**Role:** Red-Team reviewer specializing in AI-agent security, information-flow control, and the
industrial relevance of the contribution.
**Verdict on the proposal:** **CONDITIONAL GO** (the application need is real and the
contribution is well-aimed; the security argument and the evaluation framing need to be made
sharper and the novelty relative to the *agent-security* literature must be nailed down).
**Recommendation:** accept subject to the revisions below.

---

## 1. Summary of what is being reviewed

*Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance
Graphs: An Append-Only Partial Index with Provable No-False-Negative Guarantees* (SARC / APEX).

**Proposal in one paragraph.** Build a partial index over an AI agent's episode provenance graph
that can *certify* — with a proof, not a heuristic — that no policy-relevant influence path
connects an untrusted source to a privileged sink. Use the certificate to let a runtime
information-flow monitor **soundly skip** the expensive sink-time causal analysis.

---

## 2. Positive assessment

**2.1 The problem is real and current.** The agent-security literature is converging on
provenance-graph-based runtime accountability (PACE, arXiv 2610.01349; NeuroTaint, arXiv
2604.23374; TTP, Zenodo 10.5281/zenodo.20793383), and all three are limited by the cost of
causal analysis at sink invocations. NeuroTaint's own cost-control rule is explicitly
*heuristic*: *"Behavioural probes incur one extra LLM call per sink invocation."* A **provable**
skip condition is exactly the missing primitive. This is a well-targeted contribution.

**2.2 The "soundness-first" framing is the right security framing.** In information-flow
control, the asymmetry between false positives and false negatives is not a tuning matter — it is
a matter of whether the system has a hole. The proposal's insistence that the index may answer
`UNKNOWN` but never a wrong `FALSE` is exactly the discipline that a security reviewer should
demand, and it is well matched to the measured conservatism of formal IFC (Fides precision
0.505 on TaintBench, per NeuroTaint's Table 3) and to the measured cross-session soundness
collapse in TTP (100 % → 3 % recall).

**2.3 The security instantiation is correctly scoped.** Proposition 6.3 (certified absence for
*every* untrusted source ⇒ sound skip) is the right formal statement, and it correctly excludes
the common error of certifying a single source and skipping on the whole sink.

**2.4 The paper correctly positions itself against the label-creep literature.** The connection to
"Limits of IFC Enforcement for Agentic Systems" (arXiv 2611.10395) is apt: certified absence is
the **dual** of declassification — it certifies the places where *no* relaxation is needed.
This framing is honest and adds conceptual value.

**2.5 The append-only justification is well-argued.** Citing PACE's Definition 1
("appended and never rewritten") and NeuroTaint's incremental DCPG construction is the right way
to turn an assumption into a domain fact.

---

## 3. Weaknesses and required revisions

### R3.1 (MAJOR) The security threat model needs to be stated as a real adversary model

The proposal has a *data-flow* threat model (untrusted sources, privileged sinks, taint-bearing
labels) but **not an adversary model**. A security reviewer will ask:

* Who controls the labels? If the *agent* chooses which label to attach to a causal edge, then an
  adversary can mislabel a `read_doc` edge as `self` and defeat the entire analysis. **Is the
  labelling done by a trusted instrumented runtime, or by the agent?**
* Is the provenance graph itself adversarial? Can the agent influence which edges exist (e.g. by
  ordering tool calls) so as to make the index's caching incorrect?
* What is the trusted computing base? The instrumentation? The policy?

**Required:** a proper threat model section specifying:
1. the **trusted computing base** (the instrumented runtime that assigns edge labels and the
   provenance edges);
2. the **adversary capabilities** (controls content of untrusted inputs; may influence tool
   ordering; may not modify the instrumentation);
3. the **security property** stated as an end-to-end property of the monitor (not just the
   index): *the monitor must not skip a sink-time analysis when a policy-relevant flow exists*;
4. the **residual risks** (e.g. a compromised instrumentation; a mis-specified policy; the
   declassification/label-creep problem, which certified absence does **not** solve).

### R3.2 (MAJOR) The "sound skip" must be stated relative to the *analysis it replaces*

The claim "the monitor may soundly skip the expensive sink-time causal analysis" is only
meaningful if the expensive analysis is **itself sound** and if its semantics match the
certificate's. Specifically:

* If the expensive analysis is an **LLM-judged** causal check (NeuroTaint-style), it is
  **probabilistic**, not sound. Skipping it based on a sound certificate changes the error
  profile: previously you had (sound index ∪ probabilistic check); now you have (sound index ∪
  probabilistic check on the remainder). **This must be analysed**, not glossed over: the
  certificate can only *remove* work, so it cannot introduce errors — but the paper must state
  this formally.
* If the expensive analysis is a **formal IFC** check (Fides-style), it is sound but
  conservative (precision 0.505). Replacing it with our certificate changes the semantics:
  Fides over-approximates taint (reports *possible* flows), whereas our certificate reasons
  about *exact* label-constrained reachability. **Are the two semantics the same?** If the
  policy's taint semantics is a *subset* of our label semantics, the substitution is sound;
  otherwise it is not.

**Required:** a section on **semantic compatibility** between the certificate and the analysis
it replaces, with an explicit assumption:

> **Assumption (semantic dominance).** The expensive analysis \(A\) computes a sound over-
> approximation of the set of policy-relevant flows, and the certificate's semantics (exact
> label-constrained reachability) is **at least as strong**: if the certificate certifies absence,
> then \(A\) would also have reported absence.

Without this assumption, the security claim does not transfer.

### R3.3 (MAJOR) The end-to-end evaluation must include a *false-alarm* analysis

The paper reports CAR and the number of skipped analyses. But the practitioner cares about:

* **missed flows** (must be 0) — planned ✔;
* **false alarms** — how often does the monitor still fire when there is no real flow? The
  certificate does not change the *precision* of the monitor's remaining analyses, but it changes
  the *composition*. If the certificate is used to skip, the monitor's remaining alarms are
  unchanged. **Say so explicitly**, and report the FPR/FNR of the overall monitor with and
  without APEX, so the reader sees that APEX is *workload-reducing* rather than
  *accuracy-improving*.

**Required:** report the full confusion matrix for the monitor with and without APEX, and state
that APEX is accuracy-neutral by construction.

### R3.4 (MODERATE) The relationship to the existing agent-security systems must be sharpened

The proposal is positioned as "the algorithmic layer underneath NeuroTaint/PACE". A reviewer will
ask: **why not just use NeuroTaint's or PACE's existing provenance machinery, which already has
the provenance graph?** The answer must be explicit:

* NeuroTaint's DCPG is **constructed for the analysis**, not queried by a general index. The
  contribution is making the provenance graph a **queryable, incrementally-maintained index**
  with a **provable** skip condition.
* PACE provides **accountability** (post-hoc attribution), not a runtime skip.
* TTP provides **cross-session tracking** but has **measured** recall collapse and **no index**.

**Required:** a table contrasting {NeuroTaint, PACE, TTP, Fides, APEX} on: provenance
representation, update model, runtime vs. post-hoc, cross-session, **skip condition
(heuristic / conservative / none / provable)**, measured soundness, and cost. **This table is
essential for the AI-security venue** and is currently missing.

### R3.5 (MODERATE) Threats that the method does **not** address must be listed

The paper should explicitly say that certified absence does **not** address:

1. **Label creep** (arXiv 2611.10395): if the policy itself is too broad, certification of
   absence for the *narrow* policy says nothing about the true risk.
2. **Indirect exfiltration through non-taint channels** (e.g. timing, side channels) — outside
   the data-flow model.
3. **Semantically disguised flows**: a tool that returns malicious *instructions* rather than
   malicious *data* — the label-based model may classify it as `tool_out` (not taint-bearing)
   while it is in fact an injection vector. **This is a genuine limitation of label-based IFC
   and must be stated.**
4. **Declassification**: if a component declassifies taint, our certificate is computed on the
   pre-declassification labels and may certify an absence that does not hold post-declassification.
   **The certificate must be invalidated at declassification points.** This is a real engineering
   requirement.

### R3.6 (MODERATE) The evaluation must use an **attacker-controlled** dataset, not only benign ones

If all traces are benign, the monitor never needs to fire and every method looks perfect. The
evaluation must include **adversarial episodes** in which:
* a poisoned document is fetched and its content flows to a sink;
* an injected instruction tries to trigger a sink;
* the "near-miss" case is exercised (a source reaches a sink only via a non-taint label).

**Required:** report the results **separately** for benign and adversarial episodes.

### R3.7 (MODERATE) Positioning against the *information-flow-control* literature must be explicit

The paper is, in effect, "an index for a restricted IFC query language". A security reviewer who
knows the IFC literature will ask about **Bell–LaPadula / Myers–Liskov**, **taint modes**, and
**the decidability of noninterference**. The right answer:

* The certificate decides a *reachability* question, not noninterference. **Noninterference is
  undecidable in general; label-constrained reachability is decidable and is the right
  decidable fragment.**
* The label set \(\Psi\) is the taint-mode lattice in the simplest possible form (a flat set,
  not a lattice). Extending to a **lattice of labels** (e.g. `public ⊑ internal ⊑ secret`)
  would generalise the construction; the frontier approach extends naturally (use a *monotone*
  closure over the lattice rather than a bitmask).

**Required:** add a short subsection on the relationship to classical IFC and note the lattice
generalisation as future work. This will markedly improve the paper's reception in a security
venue.

### R3.8 (MINOR) Terminology and framing

* Avoid "TaintBench" unless the dataset is actually accessed and its licence and contents are
  verified — it is currently cited at second hand (via NeuroTaint's Table 3). **Second-hand
  measurements must be labelled as such.**
* The paper should not describe itself as "AI Security" in the abstract without specifying the
  sub-area — a reviewer needs to know it is an *AI-agent information-flow control* paper.
* Explain the relationship between the certificate and **declassification** more crisply
  (R3.5 item 4).

---

## 4. Questions to the authors

1. Who assigns the edge labels? If the agent can influence the labelling, what stops it from
  mislabelling? (R3.1)
2. What is the trusted computing base, and what is the consequence of an instrumentation
  compromise? (R3.1)
3. When the expensive analysis is LLM-based and thus probabilistic, how do you state the
   end-to-end security property? (R3.2)
4. Does the monitor's *precision* change when you substitute the certificate? (R3.3)
5. What happens at a **declassification point**? (R3.5.4)
6. How do you handle the case where a flow is semantically an injection but is labelled
   `tool_out` (not taint-bearing)? (R3.5.3)
7. Will the release include the **instrumentation** for an open-source agent, so that others can
   produce traces? **This is the single most valuable artefact you could release** and it would
   materially increase the paper's impact.

---

## 5. What would make me recommend acceptance

| # | Requirement | Priority |
|---|---|---|
| 1 | Proper adversary model and trusted computing base (R3.1) | **Blocking** |
| 2 | Semantic-dominance assumption linking the certificate to the replaced analysis (R3.2) | **Blocking** |
| 3 | Confusion matrix with/without APEX; accuracy-neutrality stated (R3.3) | **Blocking** |
| 4 | The NeuroTaint/PACE/TTP/Fides/APEX contrast table (R3.4) | **Blocking** |
| 5 | Explicit list of non-addressed threats (R3.5) | Major |
| 6 | Adversarial episodes in the evaluation, reported separately (R3.6) | Major |
| 7 | IFC-lattice relationship subsection (R3.7) | Major |
| 8 | Second-hand measurements labelled as such (R3.8) | Minor |

---

## 6. Overall assessment

**This is a well-chosen problem with a well-chosen mechanism.** The security need is documented in
the literature, the mechanism is the right one (a *proof* of absence rather than a heuristic
skip), and the formalisation is careful. The main gaps are in the **security argument's
completeness** — the adversary model, the semantic match to the replaced analysis, and the
boundary of what the certificate does not cover — not in the core idea.

**Recommendation: CONDITIONAL GO.** Address R3.1–R3.4 and this is a paper I would want to see
published in a security venue. The release of the instrumentation (R3.4 item 7) would make it
substantially more valuable.

**Score: 6/10 (conditional accept).**
