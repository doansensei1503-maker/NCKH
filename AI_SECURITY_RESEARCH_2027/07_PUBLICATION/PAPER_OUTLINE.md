# Paper Outline — SARC / APEX

**Target length:** 9 000–11 000 words (excluding references and appendices)
**Target venue:** JISA / IJIS / P2PN&A (see `JOURNAL_SELECTION.md`)
**Structure rule:** every section answers one question and ends with a statement of what is
*not* claimed.

---

## Title

> **Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance
> Graphs: An Append-Only Partial Index with Provable No-False-Negative Guarantees**

**Running title (≤ 60 chars):** *Sound Absence Certificates for Label-Constrained Reachability*

---

## Abstract (≈ 250 words)

**Structure:** problem → gap → method → guarantee → evaluation → contribution.

> Runtime information-flow monitors for LLM-based AI agents must decide, at every privileged
> action, whether untrusted input has influenced it. Recent systems answer this by traversing the
> agent's provenance graph at each sink — an operation whose cost scales with the number of
> sinks — or by applying a **heuristic** budget rule that limits how often the expensive check
> runs. Neither approach provides a *proof* that a sink is uninfluenced.
>
> We study **sound certified absence** for **label-constrained reachability** queries on
> **append-only** provenance DAGs: an index that may be *silent* but is never *wrong*. We give a
> construction, **APEX**, that caches a **closed, jointly (source, policy)-dependent**
> \(\Psi\)-reachable set and certifies absence by **exclusion**. We prove that the certificate is
> **sound**, including the degenerate \(s=t\) case that we identify as the sole source of
> unsoundness in the natural formulation; we prove the index is maintained in **amortised
> \(O(m+nk|\mathcal{P}|)\)** total time under the append-only model; and we prove that certified
> absence for every untrusted source **licenses a sound skip** of the expensive sink-time
> analysis.
>
> We evaluate against exact, complete, and unsound-partial baselines. Across the full campaign,
> **APEX produced zero unsound certified absences**. On agent provenance graphs, the certified
> absence rate substantially exceeds a sound node-local baseline, and the resulting monitor
> performs **X % fewer expensive sink analyses** at **identical accuracy**.
>
> *To the best of our knowledge, based on the literature reviewed,* we are the first to provide a
> partial index for label-constrained reachability whose negative answers are provably true, and
> to instantiate it as a provable runtime skip for AI-agent security.

**Claims to fill in:** the CAR figures, the sink-analysis reduction %, and the query-count are
filled at the end of Phase 8. **The sentence about the related work must be added only after the
Round-3 re-search at week 44.**

---

## §1 Introduction (≈ 1 100 words)

**1.1 The setting.** An LLM-based AI agent performs a sequence of actions: it retrieves
documents, calls tools, reads and writes memory, and finally takes privileged actions (send a
message, execute a transaction, modify a repository). A runtime information-flow monitor asks:
*could untrusted content have influenced this privileged action?*

**1.2 Why the current answer is expensive.** Existing systems traverse the provenance graph per
sink, or limit the expensive check heuristically. Quote NeuroTaint's cost rule verbatim.

**1.3 The missing primitive.** What the field lacks is a **certificate of absence**: a checkable
object that *proves* no policy-relevant influence path exists, and that is cheap enough to
consult at every sink.

**1.4 Why partial indexes do not directly solve it.** The graph-indexing literature has *partial*
indexes for path-constrained reachability, but their partiality is bought with **incorrect
negative answers** — acceptable for search, fatal for a security monitor.

**1.5 Our contribution.** Four bullet points:
1. **A formal model** of *certified absence* for LCR on append-only provenance DAGs, including
   the three-valued answer discipline and the degenerate-case analysis.
2. **A construction (APEX)** with proved soundness, \(O(1)\) certified queries, and amortised
   \(O(1)\) updates.
3. **A trade-off characterisation** with a matching lower bound (restricted instance) —
   *or* a clearly marked open problem if only the restricted version is proved.
4. **A security instantiation**: certified absence as a provable skip condition, with a threat
   model and a semantic-dominance assumption.

**1.6 What we do not claim.** Explicitly: not the fastest path-constrained index; not faster than
the landmark index; not applicable to single-label regimes; not a solution to label creep.

**1.7 Contributions summary table.** A table listing each artefact and where it appears.

---

## §2 Related Work (≈ 1 200 words)

Organised by **what is being used**, not by chronology. Every subsection ends with a one-line
"difference from us".

**2.1 Path-constrained reachability indexes.** DLCR (complete, \(O(|V||E|)\)); the landmark index
(partial, unsound negatives); P2H+; tree-cover; dynamic Bloom labelling. → *"We occupy the
partial corner with the opposite correctness guarantee."*

**2.2 Incremental and dynamic reachability.** SEA 2025 (append-only, complete, plain);
the general dynamic-reachability literature and the SETH-based conditional lower bounds. → *"The
append-only model is a domain property for us, and it is what buys the amortised bound."*

**2.3 Three-valued and epistemic answers.** *When Static Reachability Says No*. → *"The
three-valued answer is known; our contribution is its label-constrained dynamic instantiation with
a security certificate."*

**2.4 Indexing for taint analysis.** FLARE (static programs). → *"Our setting is dynamic
agent provenance."*

**2.5 AI-agent information-flow control and provenance.** NeuroTaint (DCPG + heuristic cost
control + measured Fides precision); PACE (append-only evidence graph, Definition 1); TTP
(cross-session, measured recall collapse, no index); Fides (sound, conservative); PCAS
(Datalog-style monotone reasoning); ActGov, VEPA, Progent (policy evolution — our scope
boundary); CaMeL (data-flow auditing); the label-creep/declassification literature.

**2.6 The gap.** A table contrasting {DLCR, landmark, SEA-2025, FLARE, NeuroTaint, PACE, TTP,
Fides, **APEX**} on: dynamic, label-constrained, partial, **sound negatives**, index for
taint/security, **provable skip**.

**2.7 A note on search methodology.** One paragraph: 34 structured queries, 2 720 raw records,
1 668 unique, 22 archived full texts, six Round-3 re-validation queries; the databases that were
**not** accessible. **This paragraph is what makes the novelty claim auditable.**

---

## §3 Problem Formulation (≈ 1 400 words)

**3.1 Provenance DAGs.** \(G=(V,E,\Sigma,\ell)\); labels = causal mechanisms; acyclicity
(Definition T1); the append-only model.

**3.2 Label-constrained reachability.** Definition of \(Q(s,t,\Psi)\); the zero-length-path
convention; the minimal-family characterisation (Prop. 3.3) and its exponential corollary
(Cor. 3.4).

**3.3 The certified-absence problem (SARC).** The three-valued answer; the soundness definition;
the budget; the objective (maximise CAR subject to space and update cost); why soundness is a
**hard constraint** and not a tuning knob.

**3.4 Assumptions.** T1–T6, each with its justification and its source (T1 from PACE Def. 1).

**3.5 Threat model.** Trusted computing base; adversary capabilities; the end-to-end security
property; the residual risks. *(Mandatory condition M8.)*

**3.6 Relationship to classical IFC.** Noninterference is undecidable; LCR is a **decidable
fragment**; the flat label set as a degenerate taint lattice; the lattice generalisation as future
work. *(Reviewer 3, R3.7.)*

**3.7 Relationship to graph-indexing and to standard problems.** A short subsection citing
`MATHEMATICAL_EQUIVALENCE.md`: LCR ⊂ RPQ, LCR ⊂ dynamic reachability; the certificate is a
special \(s\)-\(t\) cut in \(G^\Psi\); the construction is a sound monotone fixpoint
(abstract-interpretation framing); the label-set constraint is not first-order (Datalog). **No
algorithm is inherited from any of these.** *(Reviewer 1, R1.6.)*

---

## §4 The APEX Construction (≈ 1 500 words)

**4.1 Overview.** The pipeline figure (Figure 1).

**4.2 Baseline 0: the node-local closure.** Definition, soundness theorem (**A.1**), and the
**measured weakness** (CAR 26.5–39.0 %). **This is the motivating gap.**

**4.3 The degeneracy.** The \(s=t\) counterexample (a one-vertex graph), the theorem (**A.2**),
the machine-verification evidence (23 112 triples; 2 889 degenerate; 0 unsound non-degenerate).

**4.4 Why jointness is necessary.** The counterexample refuting `out(s) ∩ in(t)`; the definition of
the joint \(\Psi\)-reachable set; the closed-frontier certificate; the **saturation proposition**
with its induction proof.

**4.5 Data structures.** The bitmask closure, the frontier bitsets, the source classes, the
worklist, the optional witness store; the space accounting table.

**4.6 The algorithms.** Pseudocode (from `05_ALGORITHM/PSEUDOCODE.md`): `InsertEdge`,
`GrowFrontier`, `GetClass`, `Certify`, `QueryBatch`, `AdvancePolicy`.

**4.7 Source classes and the one-sided approximation.** The class-merging criterion — **which must
be provably containment-preserving** — with the soundness lemma and its proof. *(Mandatory
condition M1; Reviewer 1, R1.1.)*

**4.8 The witness store (optional).** Sound positives; the \(\lambda(P)\sqsubseteq\Psi\) check.

**4.9 Failure modes.** The frontier cap; the abandonment path; the "never worse than brute force
per query" guarantee, stated **conditionally** on the break-even analysis. *(Reviewer 2, R2.3.)*

**4.10 Integration with a runtime monitor.** The monitor loop; the skip condition; the
semantic-dominance assumption; the accuracy-neutrality statement. *(Mandatory conditions M9;
Reviewer 3, R3.2, R3.3.)*

---

## §5 Theoretical Analysis (≈ 1 600 words)

**5.1 Theorem A.1 — soundness of the closure certificate.** Statement + proof + the machine
verification.

**5.2 Theorem A.2 — the degenerate case.** Statement + proof + the empirical quantification.

**5.3 Proposition 6.3 — certified absence licenses a sound skip.** Statement + proof.

**5.4 Theorem (compositional soundness).** Index + exact fallback = exact. *(Mandatory condition
M4.)*

**5.5 Theorem (amortised append-only maintenance).** \(O(m+nk|\mathcal{P}|)\) total; the
monotonicity argument; the "each vertex enters each frontier once per epoch" accounting; the
policy-revision cost.

**5.6 Theorem R2 / the restricted trade-off.** The **restricted** characterisation (laminar label
algebra, Fallback F2) — **or** an explicitly marked open problem if only F2's *statement* can be
made. *(Mandatory condition M2.)*

**5.7 Theorem R1 / the lower bound.** The **restated** lower bound with an explicit workload model
and a corrected counting argument. *(Mandatory condition M3.)*

**5.8 Complexity summary.** The master table: build, query, update, space, for every method.

**5.9 What is proved, what is measured, what is open.** A small table making the distinction
explicit — **this table is a credibility asset and must be included.**

---

## §6 Evaluation (≈ 1 800 words)

**6.1 Research questions.** RQ1–RQ7 (from `EXPERIMENTAL_PLAN.md`).

**6.2 Setup.** Hardware, software, seeds, the workload-generation protocol, the stratification
(4 query classes), the **uniform workload as primary**.

**6.3 Baselines.** The table from `BASELINE_PLAN.md`, with each baseline's **fidelity level** in
the caption.

**6.4 Soundness verification (E4).** The **independent** oracle design (brute-force + path
enumeration + z3 differential + exhaustive small cases); **zero violations** across the campaign.

**6.5 Certified-absence rate (E1–E3).** CAR vs. baseline with CIs and the Wilcoxon tests; the
Pareto curve (CAR vs. bytes).

**6.6 Scalability (E5–E8).** Build/query/update vs. \(n\); the amortisation linearity check; the
memory comparison with the complete-index bound (**with the extrapolation explicitly labelled**).

**6.7 Realistic agent traces (E9, E10, E13).** The label-diversity measurement; the
sink-analysis reduction; the wall-clock; the LLM-call count; the missed-flow count (**zero**);
the confusion matrix; benign vs. adversarial episodes reported separately.

**6.8 Design-constraint ablations (E11).** The Bloom-filter and label-dropping variants and their
**measured** unsoundness — turning a theoretical warning into a measured result.

**6.9 Full ablation suite (A1–A7).**

**6.10 Threats to validity.** The table from `EXPERIMENTAL_PLAN.md` §6.

---

## §7 Discussion (≈ 900 words)

**7.1 What the results mean.** The CAR gain; the break-even group size; the sink-analysis
reduction.

**7.2 When the method does not help.** Single-label regimes; \(\Psi=\Sigma\); dense graphs where
the frontier covers everything; the honest statement that APEX is *never worse* per query but is
not always *better* overall.

**7.3 What APEX does not address.** Label creep; semantic disguise (an injection labelled as
`tool_out`); side channels; declassification (and the invalidation rule); cross-session recall.

**7.4 Relationship to the landmark index.** A **Pareto** discussion — we are not faster; we are
sound where it is not.

**7.5 Threats to the validity of the *comparison*.** Python implementation; simplified landmark
reimplementation; dataset construction.

**7.6 Practical guidance.** When to deploy APEX; the recommended configuration (\(c_{\max}\),
\(\kappa_{\text{cap}}\)); the instrumentation requirement.

---

## §8 Conclusion (≈ 350 words)

Restate the contribution in one paragraph; list the three limitations that most constrain it; name
the two concrete follow-ups (the lattice generalisation; the multi-agent extension); repeat the
novelty statement **with its scope caveat**.

---

## References

BibTeX from `01_LITERATURE_REVIEW/REFERENCES.bib`. **Target 45–70 entries**, weighted toward the
algorithmic lineage and the AI-agent-security literature.

---

## Appendices (not counted in the length limit)

| App. | Content |
|---|---|
| **A** | Full proofs of all theorems (the main text carries the sketches). |
| **B** | The machine-verification protocol and the complete result tables (23 112 triples; the degeneracy quantification). |
| **C** | Complete pseudocode of every routine. |
| **D** | The experimental configuration file, the seeds, and the statistical test definitions. |
| **E** | The search protocol, the query log, and the PRISMA-style flow (screening, exclusion reasons). |
| **F** | The novelty overlap matrix (the 133-row axis-level table). |
| **G** | The full counterexample catalogue (10 counterexamples with proofs). |
| **H** | The complete result tables (the main text carries the selected figures). |
| **I** | The artefact-repository instructions (`REPRODUCIBILITY.md`). |

---

## Figure and table plan

| # | Type | Content | Section |
|---|---|---|---|
| Fig. 1 | Architecture | The APEX pipeline (graph → closure → frontiers → query API → monitor) | §4.1 |
| Fig. 2 | Concept | A provenance DAG with labels, a policy \(\Psi\), a certified-absent path and a policy-relevant path | §3.1 |
| Fig. 3 | Concept | The degeneracy: the one-vertex graph, \(\Psi\cap U(s)=\varnothing\), yet \(Q(s,s,\Psi)=\texttt{true}\) | §4.3 |
| Fig. 4 | Concept | The counterexample to `out(s) ∩ in(t)` | §4.4 |
| Fig. 5 | Concept | The closed frontier and the saturation certificate | §4.4 |
| Fig. 6 | Plot | CAR vs. baseline, with CIs | §6.5 |
| Fig. 7 | Plot | CAR vs. index bytes (the Pareto curve) | §6.5 |
| Fig. 8 | Plot | CAR vs. \(n\) (scaling) | §6.6 |
| Fig. 9 | Plot | Cumulative update time vs. \(m\) (linearity check) | §6.6 |
| Fig. 10 | Plot | Unsound-negative rate of `APEX-BLOOM` / `APEX-DROP` vs. the theoretical prediction | §6.8 |
| Tab. 1 | Table | Contributions and where each appears | §1.7 |
| Tab. 2 | Table | The related-work contrast (9 systems × 6 axes) | §2.6 |
| Tab. 3 | Table | Assumptions and their justification | §3.4 |
| Tab. 4 | Table | The baseline register with fidelity levels | §6.3 |
| Tab. 5 | Table | The master complexity comparison | §5.8 |
| Tab. 6 | Table | Proved / measured / open | §5.9 |
| Tab. 7 | Table | The main results (CAR, latency, space) | §6.5–6.6 |
| Tab. 8 | Table | The trace evaluation (sink analyses, LLM calls, missed flows) | §6.7 |
| Tab. 9 | Table | The ablation suite | §6.9 |
| Tab. 10 | Table | Threats to validity | §6.10 |

**Total: 10 figures, 10 tables.** Typical for this genre.

---

## Writing rules (binding)

1. **Every quantitative claim carries its CI and its test.** No bare "significantly better".
2. **Every claim is tagged** as *proved*, *measured*, *target*, or *cited*. The paper will use a
   consistent convention (e.g. a footnote marker or a dedicated column) so a reader can see the
   epistemic status of each statement at a glance.
3. **No "to the best of our knowledge" without the search scope** — the search paragraph (§2.7)
   is referenced from every novelty statement.
4. **Second-hand measurements are labelled as such** (the Fides 0.505 figure; the TTP 100 %→3 %
   figure).
5. **The limitations section is not a formality** — it must contain at least the eight scope
   limits from `FINAL_TOPIC.md` §6, each with its practical consequence.
6. **English quality target**: academic register, no inflated adjectives, no "novel framework",
   no "significant breakthrough". Academic English is also a *learning objective* of the project
   (Phase 1–2), and the manuscript is the artefact of that learning.
7. **Vietnamese:** a Vietnamese executive summary of 1–2 pages is prepared alongside the
   manuscript for the author's own use and for the portfolio — **not** for submission.

---

## Timeline for the manuscript (Phase 9, weeks 41–46)

| Week | Deliverable |
|---|---|
| 41 | §1–§3 drafted (Introduction, Related Work, Problem Formulation) |
| 42 | §4–§5 drafted (Construction, Theory) — **the heaviest weeks** |
| 43 | §6 drafted (Evaluation) |
| 44 | §7–§8 drafted; **Round-3 novelty re-search**; the abstract's novelty sentence written **last** |
| 45 | The full manuscript assembled; the appendix pack; the artefact archive built and checksummed |
| 46 | Internal review against the Red-Team's mandatory conditions M1–M11; the cover letter; the artefact DOI; **submission** |

**The abstract's novelty sentence is written in week 44, after the re-search.** Not before.
