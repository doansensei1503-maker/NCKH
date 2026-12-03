# Open Research Problems — SARC / APEX

**Purpose.** §X of the mandate requires that open problems be traced to their **exact source**,
with the location cited, the assumption scope checked, subsequent work searched for, and the
difficulty and solo-feasibility assessed.

**Honesty statement.** Every entry below records: the source (with access level), the location,
the scope of the hypotheses, whether a later solution was found in our search, and an assessment.
Entries whose source was only accessible at abstract level are marked.

---

## OP-1 — A partial index for path-constrained reachability that is *sound on negatives*

### Source

> Zhang, R., Bonifati, F., & Özsu, M. (2025). *Indexing Techniques for Graph Reachability
> Queries.* **ACM Computing Surveys 58(6), Art. 156.** DOI 10.1145/3776737.
> **§5.1** (open challenges for path-constrained reachability).
> Preprint: arXiv:2311.03542v2.

**Access level:** **FULL** — 1 234 lines archived.

### The problem as stated there

The survey identifies, for path-constrained (label-constrained) reachability in **dynamic**
graphs, the challenge of designing a **partial** index that still answers queries **soundly**:
the space saving must be achieved without making the *negative* answer incorrect.

### Scope of the hypotheses

* **General** path-constrained reachability on dynamic graphs.
* The survey's framing does **not** restrict to append-only, to agent provenance, or to a
  security application. **Our work addresses a restricted regime** of this problem.

### Has it been solved since?

**Round-3 re-validation (2026-12-03), six targeted queries.** Results:
* R3-2 (`"partial index" dynamic graph path-constrained reachability "without false negatives"
  landmark 2026 open challenge`): **no resolution found.** The challenge is restated as current.
* R3-3 (`LLM agent provenance graph dynamic updates partial reachability index sound negative
  answers incremental audit taint 2026`): **no work found** on the formulation.
* R3-6 (`VLDB 2026 SIGMOD 2026 dynamic label constrained reachability partial index insertion
  deletion path constraint`): **no 2026 VLDB/SIGMOD paper identified.**
* Round 1, query F1 (`dynamic reachability partial indexing no false negatives`) and G1
  (`partial indexing sound negative filtering dynamic graph`): 160 raw records; none on the
  formulation.

**Searched venues covered:** arXiv (all of 2025–2026 in the query result sets), Crossref,
SIGMOD/VLDB 2026 (venue-level check), STOC/FOCS/SODA (via the round-1/2 result sets),
and the CSUR survey's own bibliography.

### Assessment

| Dimension | Assessment |
|---|---|
| Difficulty | **High** in general; **Medium** in the restricted regime we target. |
| Can it be narrowed to a 12-month problem? | **Yes** — see Fallback F2 (laminar label algebra) and F5. |
| Solo feasibility | **Yes for the construction + soundness + amortised bound** (already achieved in part). |
| AI-Security relevance | **High** — the certificate becomes a provable runtime skip. |
| Base algorithm to improve | The landmark index's *structure*, with its **label-budget mechanism replaced** by a **sound** space-control mechanism. |

**Status: OPEN, and it is the anchor of our project.**

---

## OP-2 — Sound *negative* answers for static taint analysis

### Source

> *When Static Reachability Says No* (arXiv:2610.39504, 2026).
> The idea: on **static** call graphs, a negative reachability answer should sometimes be
> degraded to **"unknown"** rather than asserted.

**Access level:** **ABS** — abstract retrieved; full text not obtained.

### The problem

Static reachability analyses produce **false negatives** (claiming no path when one exists) and
**false positives**. The work proposes an **epistemic** discipline: admit "don't know".

### Scope

* **Static** call graphs.
* Not label-constrained in our sense; not dynamic; not a security instantiation.

### Has it been solved since?

n/a — this *is* the recent work.

### Assessment

| Dimension | Assessment |
|---|---|
| Relation to our work | **The closest neighbour in the epistemic dimension.** It means we **cannot** claim novelty for "introducing the UNKNOWN answer". Our claim is narrowed accordingly. |
| What we inherit | The *epistemological insight* — that absence of proof is not proof of absence. |
| What remains open | **Dynamic**, **label-constrained**, and **security-instantiated**. |
| Difficulty | Our regime is arguably harder (dynamic + labels) but the *soundness* direction is *easier* than the static case, because in the static case the false negatives come from the analysis, whereas in our case we simply never assert an unproven absence. |
| Solo feasibility | **High** — and largely already achieved. |

**Status: OPEN in the dynamic+labelled+security regime; ours to address.**

---

## OP-3 — Precise *and* sound information-flow control for AI agents

### Source

Multiple, converging:

**(a)** NeuroTaint (arXiv:2604.23374), §cost control and Table 3.
**Access:** FULL (666 lines).
> The heuristic cost rule *"Behavioural probes incur one extra LLM call per sink invocation"*;
> the measured **precision 0.505** of **Fides** (formal IFC) on TaintBench (**second-hand**).

**(b)** TTP (Zenodo 10.5281/zenodo.20793383).
**Access:** META + ABS.
> Cross-session soundness **recall falls from 100 % to 3 %**; the **containment** check is a **graph
> traversal over a dependency DAG with no index**; **write-side** accumulation is **quadratic**.

**(c)** *Limits of IFC Enforcement for Agentic Systems* (arXiv:2611.10395).
**Access:** FULL (202 lines).
> Structural design alone cannot prevent **label creep**; **declassification** is the pragmatic
> response.

**(d)** Fides (arXiv:2505.23643).
**Access:** FULL (1 166 lines).
> Formal IFC is sound but conservative.

### The problem

Agent runtimes need to decide, cheaply and **soundly**, whether a privileged action is
influenced by untrusted input. The existing approaches are (i) **sound but imprecise**
(Fides), (ii) **precise but heuristic/unsound** (NeuroTaint's cost-controlled checks), or
(iii) **precise but incomplete across sessions** (TTP).

### Scope

Runtime, per-sink, agent provenance graphs, with LLM-judged components.

### Has it been solved since?

Round 1, query S1 (`information flow control prompt injection LLM agent taint`) — 80 records;
S9 (`taint tracking information flow LLM prompt data provenance`) — 80 records; S15
(`provenance data lineage AI training data integrity attestation`) — 80 records. Plus the semantic
searches. **No work providing a sound *and* precise *and* indexed* solution was found.**

### Assessment

| Dimension | Assessment |
|---|---|
| Difficulty | The *precise-and-sound* combination is the hard part; **indexing is the enabling technology**. |
| Narrowing to 12 months | **Yes.** Certified absence is the tractable half: it is a *sufficient* condition for skipping, not a complete taint analysis. |
| Solo feasibility | **High.** |
| AI-Security relevance | **Very high.** |
| Base algorithm to improve | The provenance graph + path analysis already present in PACE and NeuroTaint. |

**Status: OPEN. Our contribution supplies the missing *primitive*, not a complete IFC system.**

---

## OP-4 — Runtime accountability for agents requires an *index*, not a traversal

### Source

> PACE (arXiv:2610.01349), §path-based accountability reasoning.
> **Access:** FULL (1 048 lines).
> TTP (Zenodo), §containment.
> **Access:** META + ABS.

### The problem

Both systems answer repeated questions over the **same growing provenance/dependency graph** by
**re-traversing** it. Neither maintains a reusable query structure. TTP's write-side dependency
accumulation grows **quadratically** with session length.

### Scope

Append-only provenance graphs; repeated per-sink queries.

### Has it been solved since?

Round 3, R3-5: *"dynamic reachability index AI security agent policy provenance graph updates
incremental queries 2025 2026"* — the nearest work found was the **SEA 2025 Incremental
Reachability Index** (plain reachability, complete, append-only). **No label-constrained,
security-instantiated index was found.**

### Assessment

| Dimension | Assessment |
|---|---|
| Difficulty | **Medium** — the algorithmic core is a monotone fixpoint; the difficulty is in the *guarantee*. |
| Narrowing | **Yes.** |
| Solo feasibility | **High** — largely achieved. |
| AI-Security relevance | **High.** |
| Base algorithm to improve | Incremental reachability indexing (SEA 2025) + path-constrained indexing (DLCR). |

**Status: OPEN. This is the practical gap our construction fills.**

---

## OP-5 — Generalising label sets to a *lattice* of taint modes

### Source

> *Limits of IFC Enforcement for Agentic Systems* (arXiv:2611.10395) — **FULL**.
> Classical IFC: Bell–LaPadula, Myers–Liskov, and the taint-mode lattice tradition.

### The problem

Our label set \(\Psi\subseteq\Sigma\) is a **flat set**, not a **lattice**. Classical IFC uses
lattices (\(\mathtt{public}\sqsubseteq\mathtt{internal}\sqsubseteq\mathtt{secret}\)) with
joins and declassification. A label-constrained reachability query with a **lattice** of modes
would be a strictly more expressive problem.

### Assessment

| Dimension | Assessment |
|---|---|
| Difficulty | **High** — the frontier construction generalises (replace the bitmask by a monotone closure over the lattice), but the *minimal-family* exactness (Prop. 3.3) breaks because downward-closed families over a lattice are not described by an antichain in the same way. |
| Narrowing | Yes — the flat case is our main result; the lattice case is a clearly-stated extension. |
| Solo feasibility | **Low for a full treatment**; the flat case is the right scope for a solo paper. |
| AI-Security relevance | **High** — it is the natural "next paper". |

**Status: OPEN, explicitly out of scope for this paper; named as future work.**

---

## OP-6 — A space-versus-coverage lower bound for partial reachability indexes

### Source

The corollary of the CSUR survey's §5.1 challenge; no single paper states this bound.
The classical analogues are in the covering/approximation literature (e.g. the budgeted
\(k\)-submodular interdiction literature, OR Letters 2025, DOI 10.1007/s10287-025-00541-6), whose
**existence of good approximation ratios** is itself evidence that trade-off questions in this
family are well posed.

### The problem

For a family of partial indexes on dynamic graphs, what is the **minimum space** required to
certify a given fraction of the genuinely-absent queries **soundly**?

### Assessment

| Dimension | Assessment |
|---|---|
| Difficulty | **High** — the general bound is not expected to be tight; a restricted instance is the realistic target. |
| Narrowing | Yes — Fallback F2 (laminar label algebra) or F1 (\(k=3\) counting). |
| Solo feasibility | **Medium** — a restricted instance is feasible. |
| AI-Security relevance | Indirect but real (it quantifies the cost of soundness). |

**Status: OPEN. This is our Theorem R1 and it is currently the weakest part of the novelty
claim (mandatory condition M3).**

---

## OP-7 — Cross-session certified absence

### Source

> TTP (Zenodo 10.5281/zenodo.20793383) — **META + ABS**.
> Reported: cross-session soundness recall **100 % → 3 %**.

### The problem

Our certificate is computed per episode and invalidated at policy revisions
(`DEFINITIONS.md` §7). Extending it across sessions — where the dependency structure
accumulates quadratically — is open.

### Assessment

| Dimension | Assessment |
|---|---|
| Difficulty | **High** — the monotone-growth argument that gives the amortised bound **breaks** when the graph can shrink (a session's memory is forgotten). |
| Narrowing | Yes — the *epoch* mechanism gives a coarse but sound approximation, which we implement and report. |
| Solo feasibility | **Low** for a full treatment. |
| AI-Security relevance | **Very high** — cross-session is where agent security is hardest. |

**Status: OPEN. Our epoch mechanism is an honest, coarse, sound approximation; the full problem
is future work.**

---

## OP-8 — Declassification-aware certification

### Source

> *Limits of IFC Enforcement* (arXiv:2611.10395) — **FULL**.
> The declassification concept from classical IFC.

### The problem

If a component **declassifies** taint, then a certificate computed on the pre-declassification
labels may certify an absence that does not hold afterwards. **Certificates must be invalidated
at declassification points.**

### Assessment

| Dimension | Assessment |
|---|---|
| Difficulty | **Medium** — an engineering requirement plus a clean formal statement. |
| Narrowing | Yes — we state it as a limitation and as an invalidation rule. |
| Solo feasibility | **High.** |
| AI-Security relevance | **High** — it is precisely the boundary of our guarantee. |

**Status: OPEN but partially handled — the invalidation rule is specified
(`DEFINITIONS.md` §7); the full treatment is future work.**

---

## Summary table

| ID | Open problem | Source (access) | Narrowable to 12 months? | Solo-feasible? | Our role |
|---|---|---|---|---|---|
| **OP-1** | Sound-negative partial index for path-constrained reachability | CSUR §5.1 (**FULL**) | ✔ | ✔ | **Our core contribution** |
| **OP-2** | Sound negatives in static taint analysis | arXiv:2610.39504 (**ABS**) | ✔ | ✔ | Closest neighbour; our scope is the dynamic+labelled case |
| **OP-3** | Precise *and* sound IFC for agents | NeuroTaint (**FULL**), TTP (**META**), LimitsOfIFC (**FULL**), Fides (**FULL**) | ✔ | ✔ | We supply the missing primitive |
| **OP-4** | Agents need an index, not a traversal | PACE (**FULL**), TTP (**META**) | ✔ | ✔ | **Our construction** |
| **OP-5** | Label sets → taint-mode lattices | LimitsOfIFC (**FULL**) | ✘ (too hard alone) | ✘ | Named as future work |
| **OP-6** | Space↔coverage lower bound | (derived; CSUR §5.1 corollary) | ✔ (restricted) | ✔ | **Our Theorem R1 — currently open** |
| **OP-7** | Cross-session certified absence | TTP (**META**) | partially | ✘ | Epoch mechanism; future work |
| **OP-8** | Declassification-aware certification | LimitsOfIFC (**FULL**) | ✔ | ✔ | Partially handled; stated as a limit |

---

## Honest statement on the strength of the "open problem" claim

**What we can assert:** as of the searches executed on 2026-12-03 (34 structured queries over
arXiv + Crossref returning 2 720 raw records, 1 668 unique; six Round-3 novelty queries; 22
archived full texts), **no work was found** that simultaneously provides
(a) a *partial* index for *label-constrained* reachability,
(b) whose *negative* answers are *provably true*,
(c) on an *append-only* provenance graph, and
(d) instantiated as a *provable runtime skip* for agent security.

**What we cannot assert:**
* ✗ that no such work exists anywhere (Scopus/WoS were not accessed; Semantic Scholar, DBLP and
  OpenAlex were blocked; grey literature was sampled, not enumerated; the search was English-only);
* ✗ that OP-1's general form is unsolved by anyone — only that we found no resolution;
* ✗ that our own lower bound (OP-6) is correct in the stated generality — it is currently
  miscounted and must be restated.

**Therefore the paper's wording will be:**

> *"To the best of our knowledge, based on the literature reviewed — a search protocol with 34
> structured queries across arXiv and Crossref, semantic and backward/forward snowballing over
> 22 archived full texts, and a final re-validation round executed after the mechanism was
> fixed — we are not aware of prior work that provides a partial index for label-constrained
> reachability whose negative answers are provably true, in the append-only dynamic setting,
> instantiated as a provable runtime skip condition for AI-agent information-flow monitoring."*
