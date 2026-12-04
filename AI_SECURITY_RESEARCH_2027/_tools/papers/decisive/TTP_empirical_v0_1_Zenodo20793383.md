         Transitive Taint Propagation for Shared Agent State:
                       An Empirical Evaluation
 Measured Accuracy, the Soundness Boundary, and Performance of a Reference Implementation

                                               Andre Byrd
                          Six Sense Enterprise Services LLC (Odingard Security)
                                       andre.byrd@odingard.com



Abstract
We report an empirical evaluation of a reference implementation of Transitive Taint Propagation (TTP)
[1], the primitive for tracing and containing the downstream consequences of a poisoned write across a
shared field of agent state. The implementation realizes TTP as an extension to the L4 provenance ledger
of an existing runtime guard: at write time it records each write’s observed-read dependencies as edges
in a persistent dependency DAG under a SHA-256 content-and-dependency commitment; on detection
of a poisoned write p it computes the forward blast radius B(p) by graph traversal; and it contains B(p)
with atomic, append-only quarantine annotations. We measure accuracy, the soundness boundary, and
performance against synthetic workloads whose true dependencies are known by construction. Within a
session, containment recall is 100%—every true descendant of a poisoned write is contained—at the cost of
conservative over-approximation: because dependencies are captured as observed reads, B(p) is an upper
bound on contamination, and measured precision falls from 38.7% to 17.6% as incidental reads rise, with the
no-clear read scope the dominant source of over-containment. We then characterize the soundness boundary
directly: cross-session recall degrades from 100% to 3% as the fraction of dependencies carried across a
session boundary without a re-read rises from 0 to 1, establishing that soundness holds only for dependencies
that flow through the tracked read path, not for those carried via untracked channels. On performance, the
cryptographic commitment is negligible (≈0.002 ms/write); the dominant cost is the write-side accumulation
of dependency edges under the no-clear scope, which grows quadratically with session length (≈12× a
no-tracking baseline at 400 writes, though under 2 ms in absolute terms and above 500 writes/s); containment
is linear in blast-radius size with no observed cliff through 10,000 nodes. We state the limits plainly: ground
truth is synthetic, over-containment magnitude is topology-dependent, and the write-side quadratic cost is the
primary scaling limit. This work is the Demonstrated and Measured rungs of the primitive’s maturity ladder;
all figures are reproducible from a seeded harness.

Index Terms: transitive taint propagation, shared agent state, provenance, blast radius, containment, over-
approximation, soundness boundary, empirical evaluation, performance, agentic AI.

1. Introduction
The theory companion to this paper [1] defines TTP and specifies the primitive. A write w = (id, author, content, deps, t)
records the prior writes it depended on; these dependencies form a directed acyclic trust-dependency graph G;
the blast radius of a poisoned write p is its forward reachable set B(p); and containment marks B(p) without
re-verifying the whole field. That paper argues informally for three properties—containment soundness
(P1: every transitive descendant of p is in B(p)), bounded over-containment (P2), and audit preservation
(P4)—and explicitly defers proof and measurement.
This paper supplies the measurement. We built a reference implementation and a measurement harness, and

                                                       1
we report what the primitive actually does when it runs: how completely it contains true contamination, how
much it over-contains, where its soundness holds and where it stops, and what it costs.

1.1 What This Paper Measures (and What It Does Not)
We measure three things against workloads with known ground truth: accuracy (containment recall and preci-
sion), the soundness boundary (the precise condition under which recall is complete), and the performance
envelope (per-write overhead, containment latency, and storage). We do not claim generalization beyond
synthetic workloads, we do not build the scale optimizations the measurements motivate, and we do not solve
the adversarial problems the theory paper leaves open—we characterize where they bite. Every claim is
scoped to what was measured, with its operating envelope.

2. Reference Implementation
TTP is realized over the persistent L4 provenance ledger of a runtime guard for agentic systems. The relevant
mechanics:
Dependency capture. The framework observes memory reads and writes. Each write claims, as its
dependencies, the memory nodes read in the current session that remain in scope. The read scope is not
cleared on each write (the host has no context-eviction model, so a prior read may still inform a later
write); it is cleared only on session reset. Consequently the captured dependency set is a conservative
over-approximation of true data dependencies—it includes reads the write did not actually use—so B(p) is
an upper bound on contamination.
Integrity. Content is hashed with SHA-256, and each record carries a commitment SHA-256(contentHash ∥
sorted(deps)) binding content to claimed dependencies. This is a tamper-evident commitment (assurance
level AL2), not an authenticated per-agent signature (AL3, future work).
Persistence and traversal. Records and dependency edges are stored in SQLite; B(p) is computed by
forward breadth-first traversal over the persisted edges. Containment appends quarantine annotations in a
single transaction (all-or-nothing, never mutating the original records), preserving a tamper-evident audit
trail.

3. Methodology
3.1 The Oracle: Synthetic Ground Truth
Precision and recall cannot be scored against the framework’s own captured dependencies—that would be
the system grading itself. We therefore use a seeded generator that authors a true dependency DAG by
construction and emits the read/write drive stream that exercises it. The generator decides which prior writes
each write truly derives from (recorded as ground-truth edges), and additionally issues ignored reads—real
reads the write does not depend on, never recorded as truth. Ignored reads are what make over-containment
measurable: with none, the only over-approximation is the no-clear scope accumulation. The true blast
radius B(p) is computed purely from authored edges; the framework’s B(p) comes only from the ledger’s
traversal; the two are produced by separate components and never cross. The workload topology is a forest
of independent derivation chains: a single hub would make B(p) already cover the session and hide all
over-containment.




                                                      2
3.2 Metrics
For a poison p with true blast radius B(p) and framework blast radius B(p):

                                       |B(p) ∩ B(p)|                       |B(p) ∩ B(p)|
                            recall =                 ,       precision =                 ,
                                          |B(p)|                              |B(p)|

and over-containment = 1 − precision. Recall is undefined (excluded) where a node has no true descendants;
precision where the framework flags nothing.

3.3 Performance Harness
Performance is measured against a no-tracking baseline (memory tracking disabled, no ledger constructed), so
the delta is attributable to TTP rather than the harness. The primary store is file-backed SQLite in WAL mode
(the durable production path), with an in-memory configuration reported as a lower-bound reference. Each
figure is a median over ≥ 20 trials after warm-up, reported with spread; all runs are seeded and reproducible,
and committed configurations and result artifacts accompany the code. Environment: AMD EPYC 7763 (2
vCPUs visible to the run), 7.8 GB RAM, Linux x64; Node.js v22.12.0; better-sqlite3 12.6.2 (bundled SQLite
3.51.2); file-backed SQLite in WAL mode (TRUNCATE-checkpointed). The in-memory backend, where
reported, is a labeled lower-bound reference only.

4. Accuracy
4.1 Within-Session Recall (Soundness, the Easy Case)
Within a single session, measured containment recall is 100%: every true descendant of a poisoned write is
contained. This confirms P1 under measurement, but it is the easy case and should be read as such—because
the no-clear scope means a write inherits all prior in-scope reads, every true descendant is necessarily captured
by construction. The case where recall can actually fail is cross-session (Section 5), not within-session.

4.2 Precision and Over-Containment
Over-approximation shows up as precision below 100%. Table 1 reports mean scenario precision as the ratio
of ignored reads to true dependencies rises.

                     Ignored-read ratio        Mean precision      Mean over-containment

                               0                    38.7%                      61.3%
                               1                    21.5%                      78.5%
                               3                    17.6%                      82.4%

Table 1. Precision and over-containment vs. the ignored-read ratio (forest topology). At ratio 0 (no ignored reads)
precision is already 38.7%, so the no-clear scope sweep is the dominant source of over-containment; ignored reads add
on top.

Two points are load-bearing. First, the dominant source of over-containment is the no-clear scope policy, not
incidental reads: even with zero ignored reads, precision is only 38.7%, because every write inherits all prior
in-scope reads. Second, over-containment magnitude is topology-dependent. A forest of independent chains
is the high-over-containment end (maximally independent writes are maximally over-swept); workloads with
more genuinely shared dependencies would over-contain less. The worst case we measured—an early poison

                                                         3
in a long session—reaches roughly 92% over-containment (7.7% precision), the containment denial-of-service
shape: a single early poison saturates the session’s blast radius. These numbers should never be quoted
without their topology.

5. The Soundness Boundary: Cross-Session Recall
The within-session 100% recall does not establish cross-session soundness. We tested the boundary directly.
The host clears the read scope on session reset, and a write’s dependencies come only from the current
scope’s observed reads; capture occurs only on an observed read. Therefore a dependency that crosses a
session boundary is recovered only if it is re-read in the later session. A dependency carried across the
boundary by other means—carried context, a summary injected into the new session, or an orchestrator
passing state—is never observed as a read, records no edge, and is missed. This is the same mechanism as
the dependency-hiding adversary of the theory paper: an untracked dependency is a true edge whose read is
never emitted.
We measured recall as a function of the fraction of cross-session dependencies carried without a re-read
(Table 2).

                              Carry fraction              0.00     0.25    0.50    0.75    1.00

                        Mean cross-session recall        100%      83%     65%     35%      3%

Table 2. Cross-session recall vs. the fraction of cross-session dependencies carried without a re-read. Recall degrades
monotonically; the residual at carry 1.00 reflects within-session portions of cross-session chains, which remain tracked.

The result yields a precise, citable bound:

       Cross-session containment soundness holds only for dependencies re-read through the tracked
       read path; it does not hold for dependencies carried via untracked channels.

This is a property of instrumentation coverage, not a fundamental flaw: the untracked surface shrinks as more
carry channels are instrumented as tracked reads. That extension is future work; here we report the boundary
as it stands.

6. Performance Envelope
All figures are TTP-on vs. the no-tracking baseline, file-backed WAL, medians over ≥ 20 trials.

6.1 Per-Write Overhead vs. Session Length
Because the read scope is never cleared within a session, dependencies per write—and thus persisted edges
per write—grow as the session runs; the edge count grows quadratically with session length. Table 3 reports
the endpoints of a single-session sweep (intermediate points are in the committed results).

6.2 Cost Decomposition
Splitting the per-write cost identifies what dominates: the SHA-256 commitment is negligible (≈0.002 ms);
the record insert is ≈0.06 ms; each edge insert is ≈0.005 ms, so at 167 dependencies/write the edges account
for ≈0.87 ms. The cost is the no-clear edge accumulation, not the cryptography.



                                                           4
              Writes     Deps/write       Edges     ms/write (on)      ms/write (off)     Throughput

                 10           3.9           39             0.41             0.016             2,400/s
                400           167        66,909            1.95              0.17              510/s

Table 3. Per-write overhead vs. session length (single session, no reset). Edges grow ≈ O(n2 ) in writes; per-write
latency is ≈12× the baseline at 400 writes (and ≈22× at short sessions, where the baseline is smallest), but stays under
2 ms in absolute terms and above 500 writes/s.


6.3 Containment Latency
Containment cost has two parts, measured separately: the forward traversal computing B(p), and the append-
only annotation writes. Both are linear in blast-radius size with no observed cliff through 10,000 nodes
(Table 4).

                          |B(p)| (nodes)     Traversal (ms)       Annotation writes (ms)

                               1,000                4.8                       3.3
                               5,000                24.0                     11.6
                              10,000                49.0                     24.2

Table 4. Containment latency vs. blast-radius size (sparse-chain microbenchmark, 25-trial medians). Traversal
≈4.8 µs/node; annotation writes ≈2.4 µs/node after batching the inserts into one transaction. Both linear; the traversal
dominates.

Two notes on these figures. First, the traversal issues one query per node (N round-trips); this is a constant-
factor cost, not a complexity cliff (an earlier single-sample reading suggested super-linear growth past 5,000
nodes, but the 25-trial median is linear—a recursive-CTE rewrite would collapse the round-trips into one
query but is not required at these scales). Second, this is a sparse-chain microbenchmark chosen to isolate
traversal at a precise |B(p)|; a real no-clear graph visits more edges per node, so production containment
latency is ≥ these figures—read them as a lower bound, not a ceiling. The dense write-side cost is captured
separately in Sections 6.1 and 6.4.

6.4 Storage
Persisted edges accumulate with the no-clear scope: durable on-disk size grows from 49 KB at 10 writes to
7.1 MB at 400 writes in a single session (≈106 bytes per edge), tracking the O(n2 ) edge growth.

7. Limitations (The Honest Ledger)
 • Synthetic ground truth. Accuracy is measured against authored synthetic workloads. Real agent sessions
   carry no ground-truth “which write derived from which read,” so they cannot score precision/recall; a
   real-trace realism layer (does the synthetic session length and read fan-in resemble practice?) would
   require new read/write trace capture and is future work.
 • Topology dependence. Over-containment magnitude depends on workload topology; the reported numbers
   are the high (independent-chain) end and must be quoted with their topology.



                                                            5
     • Cross-session bound. Containment soundness holds only for dependencies re-read through the tracked
       path; untracked-channel carries are missed (Section 5). The fix is broader channel instrumentation, not a
       redesign.
     • Write-side quadratic cost. The no-clear scope makes per-write and storage cost grow O(n2 ) in session
       length. This is the primary scaling limit and motivates bounded-depth and provenance-summary variants,
       which are deliberately not built here.
     • Tamper-evident, not tamper-resistant. The commitment binds content to dependencies (AL2); authenti-
       cated per-agent signatures (AL3) are future work.
     • Containment-DoS shown, not solved. The early-poison worst case exhibits the containment denial-
       of-service shape (≈92% over-containment); a dedicated adversarial study and mitigation are out of
       scope.

    8. Conclusion
    A reference implementation of Transitive Taint Propagation runs on a shared-memory agent ledger and,
    under measurement, contains every true descendant of a poisoned write within a session (recall 100%) while
    conservatively over-approximating (B(p) an upper bound); the soundness boundary is precise—complete for
    tracked-path dependencies, degrading to near-zero recall as dependencies are carried across sessions without
    a re-read; and the cost is linear for containment and quadratic, on the write side, for the no-clear scope, with
    cryptography negligible. These are the Demonstrated and Measured rungs of the primitive: it runs, and we
    know what it does and where it stops. The scale variants its numbers motivate, the cross-session channel
    instrumentation, and authenticated signatures are the named next steps. All figures are reproducible from a
    seeded harness.

    References
[1] Byrd, A. (2026). Transitive Taint Propagation for Shared Agent State: A Trust Primitive for the Verified Field.
       Zenodo. DOI: 10.5281/zenodo.20786402 (also SSRN 6973658).
[2] Byrd, A. (2026). VERDICT WEIGHT: Calibrated Multi-Source Confidence with Adversarial Robustness for
       Autonomous AI Systems. SSRN 6728903. Series: SSRN 6532658; SSRN 6687659; archived at Zenodo
       DOI: 10.5281/zenodo.19447546.
[3] Byrd, A. (2026). DSA: Provable Execution-Admission Standard (DSA-PEAS), v0.1. Odingard Security,
       working draft.
[4] Byrd, A. (2026). The Execution Boundary: Engineering the Brakes for Agentic AI. ISBN 979-8-9965652-1-4.
[5] Byrd, A. (2026). Runtime Attention-Anomaly Circuit Breaker (empirical archive). Zenodo. DOI: 10.5281/zen-
       odo.20772442.


    Empirical companion to [1]. Reference implementation realized on the Cerberus L4 provenance ledger. All figures
    reproducible from a seeded harness; configurations and result artifacts accompany the code. Intended for deposit on
    Zenodo under CC-BY-4.0 as a continuation of the TTP and Verdict Weight records.




                                                            6
