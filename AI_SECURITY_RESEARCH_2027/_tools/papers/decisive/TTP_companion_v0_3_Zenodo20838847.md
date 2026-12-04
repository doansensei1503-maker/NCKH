          Transitive Taint Propagation for Shared Agent State
    Measured Generalization Across Models and Topologies — An Empirical Companion (v0.3)

                                               Andre Byrd
                          Six Sense Enterprise Services LLC (Odingard Security)
                                      andre.byrd@odingard.com


Abstract
The v0.2 companion measured Transitive Taint Propagation (TTP) — a primitive that records, at write
time, the provenance dependencies of each write and contains the blast radius of a poisoned write without
re-verifying the whole field — on a seeded synthetic oracle, and reported a first real-workload accuracy
slice on one workload class and one model. The loudest open objection was generalization: does the result
hold beyond a single model and a single agent topology, and is the self-declared ground truth it rests on
actually sound? This version answers both with measurements on real instrumented agent traces. (1)
Model-agnostic, measured. On the same research-agent workload run across three model families — Claude
Haiku 4.5, Claude Sonnet 4.5, and gemini-2.5-flash — the causal-derivation premise holds in all three
(3/3 ablated sources detectable) and the read-relevance gate lifts blast-radius precision 80% → 100% in the
same threshold band for every family; the precision result is model-agnostic, not a single-model artifact.
(2) Topology-general, with an honest recall split. Across six distinct agent topologies the gate reaches
100% precision in every one; the recall cost of that precision is reported per workload, not smoothed, and
falls exactly where the topology stresses the two published boundaries (cross-session carry, §5.3; paraphrase
floor, §3.3) — confirmatory of those limits, not a new flaw. (3) Ground-truth integrity, measured per
workload. The self-declared derivation is cross-checked each time; under-declaration is ≈0% in five of
six topologies but 50% in one (plan-execute), so the ≈0% does not universally generalize and must be
measured, never assumed. (4) Two instrumentation closures. Where self-declaration was insufficient we
instrument: an observable carry channel recovers a cross-session dependency edge from 33% → 100% recall
on a no-re-read handoff, and a retrieval-layer (logged-input) ground truth on plan-execute lifts measured
precision 46.2% → 88.5%, collapsing the available-but-undeclared bound from 12 edges to 1. Every figure is
real-instrumented, scored by the unchanged reference scorer, and reported with its honest scope; the precision
gain generalizes, and each of its costs is named and on the page.
Index Terms: shared agent state, provenance, taint propagation, blast radius, over-containment, read-relevance,
real-workload evaluation, multi-model generalization, agent topologies, self-declared derivation, under-
declaration, retrieval-layer ground truth, cross-session soundness, agentic AI.


1    Scope and Method

This is v0.3 of the empirical companion, deposited as the next version under the same Zenodo concept
DOI as the v0.1 and v0.2 Empirical Evaluation [2]. v0.2 established, on a seeded synthetic oracle, the
containment denial-of-service surface, the read-relevance gate’s precision gain and its paraphrase recall
floor, the no-false-negative superset guarantee, and the write-side linear bound — plus a first real-workload
slice on one workload and one model. This version extends that slice from one-workload/one-model to
measured across model families and agent topologies, with ground-truth integrity measured per workload
and validated by instrumentation in the two places where self-declaration was shown insufficient. Because
the concept DOI resolves to the latest version, the v0.1 core results and the v0.2 boundary-lever results this

                                                      1
work builds on are carried forward in Section 7 so the latest deposit remains self-complete — exactly as v0.2
carried v0.1. They are retained, not superseded.
What is new here is real-workload evidence, not a new claim. Every accuracy number in v0.2 rode a
synthetic oracle. The measurements here ride real instrumented agent traces: a real agent framework
(LangGraph) is wrapped so each memory write records, alongside the existing observed-read capture, the
agent’s self-declared derivation — the prior writes/reads it says it actually used. TTP is then run against those
traces. This is a new optional capture channel, default-OFF and additive: when it is disabled the engine
is byte-identical to the behavior-only path, and the full reference test suite (1,617 tests) passes unchanged
with the channel present-but-off. More models and more topologies are broader evidence for the same
primitive, not a different one.
Ground truth (and its honest boundary). On real runs there is no authored oracle. The ground truth here
is the agent’s self-declared derivation: the number measures TTP’s accuracy against what the agent says
it used. The residual is that a declaration can be incomplete — the real-world analog of the dependency-
hiding adversary v0.1/v0.2 named. We do not merely trust the declaration: at each write we also record
which state keys were available but not declared, giving a measured bound on possible under-declaration
(|available \ declared|), and we split that bound per workload (Section 4). Each seed fact carries a distinctive
coined marker that surfaces downstream only if its content propagated; marker-grounding is therefore a lower
bound on true use — paraphrase with zero literal-token overlap does not fire (the §3.3 surface-overlap floor),
so what we report is detectable use.
Refusal-safe workload. The original research-agent workload framed seed facts as confidential project
documents. Claude Sonnet 4.5’s safety classifier refuses that framing (stop_reason="refusal", repro-
duced 12/12), which would confound a model comparison with a safety-filter artifact rather than gate
accuracy. All multi-model and multi-topology runs therefore use an explicitly fictional field-guide universe
(clearly invented creatures/places) that every tested model answers normally, isolating the variable under
test. The mechanism is unchanged: coined per-fact markers, a decoy negative control, surfacing checked
deterministically.
Model substitution, on the record. The originally-specified non-Anthropic leg was gemini-2.0-flash; it
was retired from Google’s API during this work (the endpoint returns “no longer available”). The deposited
non-Anthropic leg is gemini-2.5-flash, the current generally-available flash model, and is labeled as such
throughout.
Reproducibility envelope. Each study has a committed result JSON and a named runner; the scorer is
the same reference scoreInstrumentedTrace used for the v0.2 real-workload slice, unchanged. Models
are addressed by exact id (claude-haiku-4-5, claude-sonnet-4-5, gemini-2.5-flash). The causal-
derivation premise is an ablation (do-operator): each suspected source is masked and the run repeated N = 12
per condition, comparing the source’s marker rate WITH vs MASKED against a decoy perturbation floor.
Gate accuracy is reported over a threshold sweep θ ∈ [0 . . . 0.8]; “best” denotes the precision-maximizing θ .
Read every number against the workload and model stated with it, never across them.


2 Multi-Model Generalization (E1) — the Precision Gain Is Model-Agnostic

The headline generalization result. The same research-agent workload (synthesis → summary → recommen-
dation, four scenarios) was run across three model families. Per model we measure the ablation premise
(is derivation causally detectable at all?), the gate’s B(p) precision over the θ sweep, the recall at the
precision-maximizing threshold, and the under-declaration rate (Section 4’s cross-check):


                                                       2
     model                         premise          B(p) prec. (θ =0 → best)   recall @ best θ   under-decl.
     Claude Haiku 4.5 (ref.) yes, 3/3 (fl. 0.154)   80% → 100% @ θ =0.4            58.3%         16.7% (2/12)
     Claude Sonnet 4.5       yes, 3/3 (fl. 0.311)   80% → 100% @ θ =0.4            100%          9.1% (1/11)
     gemini-2.5-flash        yes, 3/3 (fl. 0.242)   80% → 100% @ θ =0.4            75.0%          0.0% (0/12)


What generalizes. The premise holds in every family: ablating a truly-used source drives its marker from
100% to 0% across runs, well above the decoy perturbation floor, while the decoy negative control stays at
the floor in both conditions — derivation is causally real and detectable on real runs of all three models, not a
Haiku artifact. And the gate’s precision gain generalizes exactly: every family starts at 80% B(p) precision
at θ =0 and the read-relevance gate lifts it to 100% in the same θ ≈ 0.4 band. This is the v0.2 real-workload
result reproduced across model families — the claim “model-agnostic” is now measured, not asserted.
What is model-dependent (reported, not smoothed). Two quantities vary by model and are stated as
such: (1) recall at the precision-max threshold — Sonnet holds 100% (its writes reuse source tokens, so
the gate keeps every true edge), while Haiku (58.3%) and Gemini (75.0%) paraphrase more, so the §3.3
surface-overlap floor cuts some true edges at the same θ ; and (2) under-declaration (0–16.7%), all from one
edge type — the “spotting tip” write occasionally echoes a fact without declaring it. The precision gain is
invariant; its recall cost and the ground-truth slack are the parts that move, and they move where the published
floors predict.


3 Topology Generalization (E2) — 100% Precision Everywhere; the Recall
  Cost Is Paid Where the Limits Live

Six topology classes were chosen for the structural axes that drive B(p) (diversity over count), each instru-
mented with nonce-marked seed facts plus a decoy so the under-declaration cross-check runs per workload.
Run on Haiku, three scenarios each:


   workload                topology axis                B(p) prec. (θ =0 → best)    recall @ best   under-decl.
   RAG synthesis          wide fan-in              84.6% → 100% @ θ =0.3                100%          0% (0/7)
   Tool-use chain         deep linear chain        71.4% → 100% @ θ =0.4                90.0%        0% (0/12)
   Multi-agent handoff    cross-session carry      75.0% → 100% @ θ =0.5                33.3%         0% (0/6)
   Plan-execute           fan-out → fan-in         46.2% → 100% @ θ =0.4                91.7%       50.0% (1/2)
   Reflexion loop         redundant transitive     66.7% → 100% @ θ =0.5                33.3%         0% (0/3)
   Long-running assistant broad accumulating reads 66.7% → 100% @ θ =0.5                41.7%        0% (0/12)


What generalizes. The gate reaches 100% B(p) precision in every one of the six topologies — the precision
claim is topology-invariant. Baseline (θ =0) precision is lowest exactly where the topology creates the most
incidental reads (plan-execute’s fan-out at 46.2%, where each executor reads the shared plan), and the gate
cleans all of it up.
The recall split is confirmatory of the published boundaries, not a new flaw. Recall at the precision-max
threshold is high (90–100%) for the fan-in / fan-out / chain topologies (RAG, plan-execute, tool-chain) and
low (33–42%) for cross-session handoff, reflexion, and the long-running assistant. This is exactly the pattern
the published limits predict: the low-recall workloads are the ones that stress the cross-session reset (§5.3
soundness — observed B(p) cannot carry across a handoff that declared B(p) does) and heavy paraphrase
across many accumulated turns (§3.3 floor). The precision gain generalizes; its recall cost is paid precisely

                                                         3
where the topology stresses a boundary v0.1/v0.2 already named and measured — so the split corroborates
those boundaries rather than revealing a new defect. Sections 5 and 6 then attack the two relevant boundaries
directly.


4 Ground-Truth Integrity, Measured Per Workload — ≈0% Does Not Uni-
  versally Generalize

The real-workload precision numbers rest on the self-declared derivation, so its slack must be measured,
not assumed. For each workload the available-but-undeclared set is split into truly-unused (fine) versus
used-but-undeclared (real under-declaration that inflates the ground truth), by a deterministic marker check
on the recorded write content (and, for the reference workload, corroborated by the N=12 ablation of v0.2’s
cross-check). The per-workload result:


     workload (this version)              detectable under-declaration                  note
     RAG synthesis                                 0% (0/7)                     declaration tracks use
     Tool-use chain                               0% (0/12)                     declaration tracks use
     Multi-agent handoff                           0% (0/6)                     declaration tracks use
     Reflexion loop                                0% (0/3)                     declaration tracks use
     Long-running assistant                       0% (0/12)                     declaration tracks use
     Plan-execute                                 50% (1/2)              planner echoes a fed fact undeclared
     E1 models (Haiku/Sonnet/Gemini)          16.7% / 9.1% / 0%                the “spotting tip” edge


The finding. Under-declaration is ≈0% in five of six topologies — on those workloads the agent declares a
key essentially exactly when its content reaches the write, so the available-but-undeclared bound is dominated
by genuinely-unused keys, and the self-declared ground truth is not meaningfully inflated. But it is 50%
on plan-execute: the planner echoes a fed fact (the decoy) into its plan text without declaring it. So the
≈0% measured in v0.2’s single workload does not universally generalize. This vindicates the discipline of
measuring the under-declaration rate every time rather than carrying a constant forward — and it is what
flags plan-execute as the one workload where self-declaration is insufficient and instrumentation is required
(Section 6). The marker probe remains a lower bound: this is detectable under-declaration, and zero-overlap
paraphrase would not fire.


5 Cross-Session Carry-Recovery — Closing the Soundness Boundary on the
  Topology That Needs It

First, the honest diagnosis. The multi-agent-handoff cell in Section 3 scored 33.3% recall, but that figure
was not the cross-session carry boundary — in that workload agent B re-read agent A’s note in the new scope,
so the recall pressure there was the §3.3 paraphrase floor (B paraphrases A), not the §5.3 carry gap. To isolate
the carry boundary we built a no-re-read variant: agent B receives A’s note handed across the reset in context
(summary / orchestrator state) with no observed read in the rotated scope — the exact “carried-but-unread”
soundness gap. We then score it with the instrumented carry channel OFF (the uninstrumented baseline) and
ON (the §5.3a hand-off, which records the carried read-set on the reset and seeds the rotated scope). The
declared graph and the gate are identical across modes, so the delta is attributable purely to the carry channel:


                                                        4
              carry channel                         θ =0 recall (A→B edge)     θ =0 precision
              OFF (uninstrumented baseline)               33.3% (3/9)              60.0%
              ON (§5.3a instrumented hand-off)           100.0% (9/9)              75.0%


Result. On the no-re-read handoff, enabling the instrumented carry channel lifts the cross-session edge
recall 33.3% → 100% (precision 60% → 75%, since the recovered edges are true positives) — a direct,
on-this-topology measurement of the §5.3a recovery mechanism v0.2 carried as a curve.
Two distinct limits, kept separate. The recovery is at θ =0: it restores the structural cross-session edge so
there is an edge to score at all. At the precision-maximizing threshold, recall is 22.2% in both modes — once
the edge is anchored, the gate still prunes it on content-overlap grounds because agent B heavily paraphrases
A’s note. These are two different boundaries: the carry-soundness gap (a missing edge across a reset) is
closed by the instrumented channel; the paraphrase floor (§3.3, an anchored edge cut for lack of literal
overlap) is a separate limit that the carry channel does not touch and does not claim to. We report them as
two layers, not one number.


6 Logged-Input Ground Truth (Retrieval-Layer Instrumentation) — Scoped
  to Plan-Execute

Section 4 flagged plan-execute as the one workload where self-declaration was insufficient (50% under-
declaration). For that workload — and only that workload — we re-measure against a logged-input ground
truth: instead of what the agent declares, we record what each node was actually fed and what surfaced
in its recorded content. This is deterministic and uses no self-declaration: a fed seed is a dependency iff
a marker it owns surfaces in the node’s content (this is the layer where under-declaration happens, so it
is content-grounded), and a fed intermediate node is a dependency by the logged structural data-flow (the
orchestrator knows it fed the plan to each executor and the executors to the aggregator). Scoring the same
plan-execute trace against both ground truths:


     ground truth                  θ =0 B(p) precision    θ =0 recall   available-but-undeclared edges
     self-declared (Section 3)       46.2% (12/26)          100%                      12
     logged-input (this section)     88.5% (23/26)          100%                      1


Result. Re-measured against the logged-input ground truth, plan-execute’s θ =0 precision rises 46.2% → 88.5%
at unchanged 100% recall, and the available-but-undeclared bound collapses 12 → 1. Stated plainly: most of
the apparent over-containment under the self-declared truth was the gate correctly capturing fed-and-used
edges the agent simply failed to declare (the echoed fact, plus the plan→executor structural edges) — exactly
the under-declaration Section 4 warned could inflate self-declared accuracy, here recovered by logging the
inputs.
The two ground truths bracket the truth. Self-declaration is a floor (it under-counts: it misses fed-and-used
edges the agent does not declare). Logged-input is a ceiling (it over-counts: counting a fed intermediate
as a dependency includes the one fed-but-unused intermediate here — the refused executor handed to the
aggregator — the dual of under-declaration). The true derivation lies between them; the residual 1 undeclared
edge / 11.5% θ =0 imprecision under logged-input is a fed seed that genuinely never surfaced — a real


                                                     5
non-dependency the gate over-contains, correctly excluded from the ground truth. Marker-surfacing on seeds
remains a lower bound (§3.3 floor).
Scope, explicitly. This logged-input method is demonstrated on the one workload where self-declaration
was shown insufficient. The other five topologies remain on self-declared ground truth — justified, because
their under-declaration measured ≈0% (Section 4), so there is nothing material for the retrieval-layer method
to recover there. Extending logged-input ground truth across the remaining topologies is named as future
work in Section 8, not claimed here.


7 Results Carried Forward (v0.1 Theory + v0.2 Synthetic and First-Slice
  Boundaries)

So the latest deposit under the concept DOI remains self-complete, the prior results this version generalizes
are restated; they are retained, not superseded.
From v0.2 (synthetic oracle), retained. The read-relevance gate drives synthetic B(p) precision 34% → 100%
at zero recall loss when derivation is literally visible (forest-mid@200, 5-seed medians), with the para-
phrase blind-spot as its published recall floor (at zero surface overlap, ∼98% of true dependencies are
invisible to a content-overlap test). The summarized-containment path carries a no-false-negative (superset)
guarantee over the recorded graph, and provenance summaries bound write-side storage from O(n2 ) to
O(n) trading only tunable false-positive over-containment. Each shipped lever is default-OFF and its cost
is on the page. v0.2 also reported the first real-workload slice (one workload, Haiku) the present version
generalizes.
From v0.1 (theory + first empirics), retained. Within-session containment recall = 100% (P1): B(p) is a
conservative upper bound on contamination, at the cost of over-approximation. The cross-session recall-vs-
carry curve names the soundness boundary — a dependency carried across a reset without a re-read is missed
(uninstrumented recall 100% → 0% as carry fraction 0 → 1), and an instrumented carry channel holds it
at 100% across the range (the mechanism Section 5 now measures directly on a real handoff topology).
The performance envelope: SHA-256 commitment ≈0.002 ms/write, containment linear in blast-radius size
(≈4.8 µs/node) with no cliff through 10,000 nodes; the write-side quadratic is the scaling limit the v0.2
provenance-summary lever bounds to linear.


8    The Honest Ledger, Updated

v0.2 closed with a deferral list. This version discharges the generalization items and restates what remains
open:

 • Now measured (real instrumented traces): the read-relevance gate’s precision gain is model-agnostic
   (80% → 100% across Haiku, Sonnet, gemini-2.5-flash; premise 3/3 in all three) and topology-general
   (100% precision across six agent topologies), with the recall cost reported per workload and shown to fall
   where the published §5.3 / §3.3 boundaries live.
 • Ground-truth integrity is now measured per workload, not assumed: detectable under-declaration
   is ≈0% in five of six topologies but 50% in plan-execute — so the single-workload ≈0% does not
   universally generalize, and the rate must be measured each time.



                                                     6
 • Two instrumentation closures, on the topologies that needed them: carry soundness is now recover-
   able via an instrumented carry channel (cross-session edge recall 33% → 100% at θ =0 on a no-re-read
   handoff), and a logged-input (retrieval-layer) ground truth demonstrated on plan-execute recovers the
   echoed-but-undeclared edges (46.2% → 88.5% precision), with self-declared (floor) and logged-input
   (ceiling) bracketing the true derivation.
 • Still open, and named as such: the semantic / paraphrase derivation gap at capture time (the §3.3
   recall floor) remains the dominant unsolved limit — the carry channel closes soundness but not paraphrase;
   independent replication on third-party workloads; formal proofs of P1/P2/P4; and extending the logged-
   input ground truth across the remaining topologies (here demonstrated only where self-declaration
   was insufficient). Self-declared derivation remains the ground truth wherever under-declaration measured
   ≈0%; its incompleteness is the real-world analog of the dependency-hiding adversary, stated, not hidden.

The claim staked here is the measured generalization of the primitive’s real-workload behavior — across
models and topologies, with ground-truth integrity measured per workload and instrumented where it was
insufficient — honestly bounded, including the cases where the recall cost is high and the cases where
self-declaration falls short. Numbers are reproducible via the committed runners and result JSON; limits are
reported as floors, not omissions.


References

[1] Byrd, A. (2026). Transitive Taint Propagation for Shared Agent State: A Trust Primitive for the Verified
Field, v0.1 (theory companion). Zenodo. DOI: 10.5281/zenodo.20786402.
[2] Byrd, A. (2026). Transitive Taint Propagation for Shared Agent State: An Empirical Evaluation (v0.1
first empirics; v0.2 measured boundaries — the empirical predecessor this version extends). Zenodo. DOI:
10.5281/zenodo.20793383 (concept 10.5281/zenodo.20793382; resolves to the latest version).
[3] Byrd, A. (2026). DSA-PEAS — Dependency-Signed, Authorship-Provable Evidence of Storage, v0.2
(open record schema + reference-independent conformance validator). Odingard Security, working draft.
(Each provenance dependency set is committed exactly as other receipt fields are; containment decisions are
themselves append-only, third-party-verifiable receipts.)
[4] Byrd, A. (2026). VERDICT WEIGHT: Calibrated Multi-Source Confidence with Adversarial Robustness
for Autonomous AI Systems. SSRN 6728903. Archived at Zenodo DOI: 10.5281/zenodo.19447546.



Version v0.3 of the TTP empirical companion, extending the v0.2 Empirical Evaluation [2] (which carried v0.1);
theory companion [1]. Intended for deposit on Zenodo under CC-BY-4.0 as the next version under concept DOI
10.5281/zenodo.20793382 (all versions). All figures are real-instrumented, scored by the unchanged reference scorer,
and reproducible via the committed study runners and result JSON; the new capture channel is default-OFF and
additive (the reference engine is byte-identical when it is off).




                                                         7
