         Transitive Taint Propagation for Shared Agent State
                                 A Trust Primitive for the Verified Field

                                               Andre Byrd
                          Six Sense Enterprise Services LLC (Odingard Security)
                                       andre.byrd@odingard.com



Abstract
Autonomous AI agents are moving from coordination by message-passing between nodes to coordination
through shared state—a common field of memory that many agents read from and write to. Every such
system today verifies who writes (authentication) and manages when writes happen (concurrency), but none
verifies whether a write is trustworthy before it becomes shared reality, and none traces the downstream
consequences once a write is later found to be poisoned. We call this the unverified-writer gap. Because
trust in a shared field is transitive—an honest agent may read a poisoned write and, in good faith, produce a
derived write of its own—a single corrupted write can launder itself through honest agents and contaminate
the field broadly before detection. This paper defines Transitive Taint Propagation (TTP): a primitive that
(1) records, at write time, the provenance dependencies of each write as edges in a trust-dependency graph;
(2) on detection of a poisoned write, computes its blast radius—the set of downstream writes that transitively
depended on it—and (3) applies a containment operation that quarantines the tainted subgraph without
requiring re-verification of the entire field. We specify the model, the propagation rule, and the containment
operation; argue informally for the properties a correct implementation must satisfy (containment soundness,
bounded over-containment, and tractability under a scale constraint); and state precisely what remains to be
proven formally and demonstrated empirically. TTP is positioned as a normative extension to an existing
execution-admission standard [2]; authentication of writers is treated as solved prior work and is not the
contribution.

Index Terms: shared agent state, provenance, taint propagation, trust-dependency graph, blast radius, contain-
ment, information-flow control, agentic AI, append-only audit, execution-admission standard.

1. Introduction
1.1 From Nodes to a Field
Agent systems are shifting from Intelligence-as-a-Node (discrete agents that call one another via APIs, A2A,
or MCP) to Intelligence-as-a-Field (agents that coordinate through a shared substrate of state—a blackboard,
shared memory, or context fabric). The shift is the same one distributed systems have always made under
coordination pressure: when message-passing between many parties produces drift and incoherence, the field
stops passing messages and shares the state.

1.2 The Unverified-Writer Gap
Shared-state systems are engineered around two questions: who is writing (authentication) and when do writes
happen (concurrency control—ordering, collisions, stale writes). Both are well studied. A third question is
not asked: is the write itself trustworthy, before it becomes part of the shared reality every other agent will
read? A writer may be authenticated and authorized and still be compromised, manipulated, or simply wrong.


                                                      1
Its write enters the field unverified as to trustworthiness, and from that moment it is indistinguishable from
ground truth to every reader.
In a message-passing system, a poisoned message harms its recipients. In a shared field, a poisoned write
harms everyone who reads the field, immediately. Worse, the harm propagates: an honest agent that reads the
poisoned write and produces a derived conclusion writes that conclusion back into the field, now carrying the
contamination under a fully valid signature. Trust in a shared field is transitive, and so is taint.

1.3 What This Paper Contributes, and What It Does Not
This paper contributes a defined, named primitive—Transitive Taint Propagation (TTP)—for recording trust
dependencies among writes and, upon detection of a poisoned write, tracing and containing its transitive
downstream consequences across the field.
It does not contribute a writer-authentication mechanism: proving who wrote, with what delegated authority,
is solved by existing two-tier certificate and signed-delegation machinery (e.g., [1], [2]) and is treated here as
cited prior work. A certificate authority proves provenance of origin, not provenance of trustworthiness; an
authorized agent can sign poison. TTP addresses everything after “who wrote”: what a write depended on,
and what must happen when one of those dependencies is later found to be false.
The contribution is the composition and the lane, not the individual ingredients: provenance graphs, taint
analysis, hash-chained records, and quarantine are each established elsewhere. The novelty is their composi-
tion into a verifiable trust primitive for shared agent state, and the honest treatment of the scale constraint that
makes the naive version intractable (Section 5).

2. System Model and Threat Model
2.1 The Field
A field F is a shared store of writes. A write w is a tuple

                                       w = (id, author, content, deps, t)

where id is a unique identifier, author is the authenticated identity of the writing agent (established by prior
work), content is the written state, deps ⊆ F is the set of writes the author depended upon in producing
content, and t is a timestamp. Agents read subsets of F and write new writes whose deps record which reads
informed them.

2.2 The Trust-Dependency Graph
The writes of F form a directed acyclic graph G = (V, E) (a DAG under the timestamp order), where each
vertex is a write and an edge (u → v) means “write v depended on write u” (i.e., u ∈ v.deps). G is the
trust-dependency graph. It is append-only and grows monotonically.

2.3 Threat Model
We assume: writer authentication is sound (a write’s author is genuine—prior work). The adversary’s
capability is to cause at least one poisoned write to enter F—a write whose content is false or malicious—via
a compromised, manipulated, or erroneous (but authenticated) agent. Poison is not assumed detectable
at write time; detection may occur arbitrarily later, by any means (an out-of-band signal, a downstream
contradiction, a sensor such as the circuit breaker of [3] (empirical archive [4]), or human report). The
adversary may also attempt to evade taint tracing—e.g., by crafting deps that omit the true dependency, or


                                                         2
by structuring writes to maximize blast radius (a denial-of-service via over-containment). These adversarial
cases are named here and treated as open problems (Sections 5.3 and 8), not solved.
We explicitly do not address: confidentiality of field contents; availability of the field under load; key
compromise of the authentication layer (prior work’s concern); or the correctness of the poison-detection
signal itself (TTP consumes a detection event; it does not produce it).

3. The Primitive
TTP comprises three operations.

3.1 Provenance Recording (at Write Time)
When an agent commits a write w, it records w.deps—the identifiers of the writes it read and relied upon—as
inbound edges in G. The integrity of this record is the load-bearing requirement: w.deps and w.content SHALL
be bound together under the write’s signature and a cryptographic commitment, so that a write cannot later
disown or alter the dependencies it claimed. (This is where an existing receipt format applies directly: the
dependency set is committed exactly as other receipt fields are—see [2]. Note: an implementation whose
provenance hash is non-cryptographic provides change-detection only, not a commitment, and does not
satisfy this requirement.)
A write that declares no dependencies is a root (e.g., a direct sensor reading or an externally-attested input).
Roots are the trust anchors of the field.

3.2 Taint Propagation (on Detection)
Let p be a write detected as poisoned. The blast radius B(p) is the set of all writes reachable from p along
directed edges of G:
                           B(p) = { v ∈ V : there is a directed path p ⇝ v in G }.
Operationally, B(p) is computed by forward traversal from p over the trust-dependency edges. Every write in
B(p) is tainted: it transitively depended on a poisoned input, however many honest agents lie between it and
p.

3.3 Containment (the Response)
Given B(p), a containment operation marks the tainted subgraph so that no agent treats a tainted write as
trustworthy going forward. The standard names three containment dispositions, in increasing cost (Table 1).
Containment is append-only: it adds taint annotations rather than rewriting history, preserving the field’s
tamper-evident audit trail.

4. Properties a Correct Implementation Must Satisfy
We state the properties informally and argue for them; formal proofs are deferred (Section 8).
P1 — Containment soundness (no missed descendant). Every write that transitively depended on p is in
B(p). Argument: B(p) is defined as forward-reachability in G, and every dependency is recorded as an edge
bound under signature (Section 3.1); therefore any write that actually depended on p—directly or through
intermediaries—has a directed path from p and is included. Soundness rests entirely on the completeness and
integrity of the recorded edges: a write that hides a true dependency (omits it from deps) can escape B(p).
This is the central adversarial assumption to be discharged (Section 5.3).



                                                       3
    Disposition          Cost profile                Semantics

    Quarantine           Cheapest; reversible        Flag every write in B(p) as untrusted; readers SHALL
                                                     treat quarantined writes as absent.
    Re-verify            Higher; precise             Re-evaluate each write in B(p); those whose content
                                                     survives re-verification independent of the poisoned
                                                     dependency may be released.
    Roll back            Highest; lossy              Remove B(p) from the field’s trusted state entirely.

                               Table 1. Containment dispositions, in increasing cost.


P2 — Bounded over-containment. B(p) contains only writes reachable from p; an honest write that did not
depend on p is never tainted. Argument: reachability is exact over the recorded graph, so over-containment
can arise only from spurious recorded edges, not from the propagation rule itself. The risk is therefore an
input-integrity risk (false dependencies), not an algorithmic one.
P3 — Tractability under the scale constraint. Computing and containing B(p) must be feasible at field
scale (Section 5). Argument: this property does not hold for the naive realization and is the subject of
Section 5; we claim it only for the bounded/lazy variants described there, and only as a target to be measured,
not yet as an achieved result.
P4 — Audit preservation. Containment never deletes or rewrites a write; it annotates. Argument: all
containment dispositions (Table 1) are append-only, so the field remains tamper-evident and a third party can
later verify both the original writes and the containment decisions.

5. The Scale Constraint (Why This Is Hard)
5.1 The Naive Cost
The naive realization records the full dependency set per write and, on detection, traverses the entire
reachable subgraph. Two costs make this intractable at population scale (thousands of writes/second over a
monotonically growing graph): per-write provenance storage grows without bound, and a single detection
can, in the worst case, require traversal proportional to the size of the field. A trust primitive that becomes the
field’s bottleneck will not be deployed.

5.2 Levers (Specified as Design Space, Not Yet Measured)
We name the levers a tractable implementation will draw on; quantifying them is the empirical work
(Section 8):
 • Bounded-depth taint—trace only N hops from p, accepting a precision/cost trade and reporting the bound
   explicitly.
 • Lazy evaluation—compute B(p) only upon an actual detection event, never on the write path, so the
   steady-state cost of provenance is recording-only.
 • Provenance summaries—probabilistic structures (e.g., Bloom-filter ancestry sets) or cryptographic accu-
   mulators that answer “did v depend on p?” without materializing the full graph, trading exactness for
   bounded space.


                                                         4
 • Frontier checkpointing—periodically attest a trusted frontier of the field so traversal need not pass beyond
   the last checkpoint.

5.3 Adversarial Scale (the Open Adversary)
A capable adversary will (a) hide dependencies to defeat P1 (omit the true deps edge), or (b) maximize blast
radius to weaponize containment into denial-of-service (structure writes so a single poison flag quarantines a
large honest subgraph). Defending P1 against (a) requires binding deps to content so tightly that producing a
useful derived write without recording its true dependency is infeasible—an open problem we name but do
not solve here. Defending against (b) requires containment policies that bound collateral quarantine—also
open.

6. Relationship to Prior Work (Positioning, Not Novelty of the Parts)
Provenance tracking, taint analysis, information-flow control, and append-only audit logs are each mature.
TTP claims no priority over them. Its contribution is their composition into a trust primitive for shared agent
state, and the explicit, honest treatment of the scale constraint that distinguishes a deployable primitive from
a definitional one. Writer authentication and single-action execution-admission are prior work, including the
author’s own ([1], [2]); TTP is the cross-write, transitive layer those do not provide. Detection of poison is
orthogonal and out of scope; TTP consumes a detection event and is agnostic to its source. A full related-work
treatment with citations accompanies the formal version.

7. Integration: TTP as a DSA-AL Extension
TTP is positioned as the cross-agent provenance layer of the Attested Field assurance level (DSA-AL4) in
[2]: a write’s dependency set is committed exactly as other receipt fields are, and containment decisions are
themselves append-only, third-party-verifiable receipts. In the assurance ladder, single-write admission is
AL1–AL2; TTP is the mechanism by which the field, not just the individual write, becomes verifiable. This
placement makes TTP conformance-testable: an implementation either records integrity-bound dependencies
and produces sound, audit-preserving containment, or it does not.

8. What Is Deferred (the Honest Ledger)
This paper defines and argues; it does not prove or measure. Explicitly deferred:
 • Formal proofs of P1, P2, P4 (and the precise conditions on edge integrity under which P1 holds), for a
   journal/venue version.
 • A reference implementation—TTP realized over an existing provenance ledger, with the non-cryptographic
   content hash upgraded to a cryptographic commitment, demonstrating record → detect → trace → contain
   end-to-end.
 • Empirical evaluation—containment latency, blast-radius accuracy (recall of true descendants and rate of
   over-containment), per-write overhead, and behavior at target write rates, each reported with its operating
   envelope and failure points, including against the Section 5.3 adversary.
 • Resolution of the two open adversarial problems of Section 5.3 (dependency-hiding; containment denial-
   of-service).
The claim staked here is the primitive and its specification, honestly bounded. Demonstration and measure-
ment follow; this document exists so that the primitive—and its name—are defined first.


                                                       5
    References
[1] Byrd, A. (2026). VERDICT WEIGHT: Calibrated Multi-Source Confidence with Adversarial Robustness
       for Autonomous AI Systems. SSRN 6728903. DOI: 10.2139/ssrn.6728903. Series: SSRN 6532658
       (foundational); SSRN 6687659 (adversarial trajectory / Shapley); archived at Zenodo DOI: 10.5281/zen-
       odo.19447546. Code: github.com/Odingard/verdict-weight.
[2] Byrd, A. (2026). DSA: Provable Execution-Admission Standard (DSA-PEAS), v0.1. Odingard Security,
       working draft.
[3] Byrd, A. (2026). The Execution Boundary: Engineering the Brakes for Agentic AI. ISBN 979-8-9965652-1-4.
[4] Byrd, A. (2026). Runtime Attention-Anomaly Circuit Breaker (empirical archive). Zenodo. DOI: 10.5281/zen-
       odo.20772442 (all versions).



   Working pre-print, v0.1. Intended for deposit on Zenodo under CC-BY-4.0 as a continuation of the Verdict Weight and
   circuit-breaker records.




                                                           6
