# Dataset Plan — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03

**Honesty requirement.** This document distinguishes *planned* datasets from *obtained*
datasets. Nothing here asserts that a dataset was successfully retrieved unless it is recorded in
`data/MANIFEST.json`. Where retrieval is pending, that is stated explicitly.

---

## 1. Dataset categories

### D1 — Public agent-trace datasets (real-world)

**Purpose:** the decisive evaluation (E9, E13). These provide real causal structure and real
label diversity.

**Candidate sources to be verified in Phase 3 (weeks 12–16):**

| Candidate | Type | What it gives us | Status |
|---|---|---|---|
| Public web-agent / tool-use trajectory datasets | trajectories | event sequences with tool calls | **to verify** |
| Open agent-framework trace logs (e.g. from open-source agents run in a documented benchmark) | logs | full execution traces | **to verify** |
| Software-call-graph / provenance datasets (e.g. static analysis corpora) | call graphs | labelled call/return edges | **to verify** |
| Datasets from the taint-analysis literature (e.g. TaintBench, referenced by NeuroTaint) | taint labels | ground-truth taint flows | **to verify** |
| Cyber-security provenance datasets (e.g. APT attack traces, provenance in provenance graphs) | provenance | multi-source causal graphs | **to verify** |

**Extraction problem (must be documented honestly).** Most public agent datasets record a
*sequence* of actions, **not** an explicit causal graph. To build \(G_{\text{agent}}\) we must
**infer** causal edges. Our inference rule must be stated precisely and its error rate reported:

*Rule R-INF (conservative causal inference).* For events \(e_i \prec e_j\) in the trace, add an
edge \(e_i\to e_j\) with label \(\ell\)(context) if:
1. \(e_i\) produced the return value that \(e_j\) consumed, **or**
2. \(e_i\) wrote to a memory/state location that \(e_j\) read, **or**
3. \(e_i\to e_j\) is a control-flow successor **and** no intervening event consumed \(e_i\)'s
   output.

**Under-approximation vs over-approximation.** Rule R-INF must be chosen carefully:
* an **over-approximation** of the causal graph (adding edges that aren't real) makes the
  reachability queries **more likely true** → the certified-absence rate is **under-estimated**
  → our method looks worse than it is (conservative, acceptable);
* an **under-approximation** makes certified absences **wrong** → **unsound** → unacceptable.

**Therefore we use an over-approximating inference rule**, and we additionally report the
sensitivity of the results to the inference rule (2–3 alternative rules). This is an honesty and
robustness requirement.

**Minimum requirement:** ≥ 2 distinct public sources, OR ≥ 1 public source + a documented
self-generated corpus, with the limitation stated in the paper.

### D2 — Self-generated instrumented traces

**Purpose:** full control of the causal structure, guaranteeing that every edge's label is known
exactly (no inference error).

**Method.** Run an **open-source agent framework** (to be selected in Phase 3) against a set of
tasks in a sandboxed environment, with an **instrumentation layer** that emits:
* every tool invocation (source, sink, arguments),
* every tool result,
* every memory read/write,
* every LLM generation,
* the **explicit data dependencies** between them.

The instrumentation is the ground truth for the causal graph — **no inference needed**, which
removes D1's main weakness.

**Tasks:** a mix of
* web-retrieval-and-summarise episodes (external content → sink),
* multi-tool workflows (read → transform → write),
* memory-using episodes (cross-session reads/writes),
* deliberately **adversarial** episodes where a poisoned document is fetched and then reaches a
  sink (these give *true* positives, so the monitor cannot be trivially "correct" by never
  firing).

**Reproducibility:** the task set, seeds, agent configuration, and the instrumentation source are
all committed.

### D3 — Synthetic provenance graphs

**Purpose:** controlled experiments on structure (E1–E8, E12); the only way to sweep \(n\) up to
\(10^5\) and to control \(k\), \(|\Psi|\), width, and density precisely.

| Family | Generator | Controlled property |
|---|---|---|
| `SYN-CHAIN` | chain, random labels | width 1; frontier = whole chain (best case for APEX) |
| `SYN-LAYER` | \(w\) layers of \(n/w\) nodes; random edges between consecutive layers | controllable width and path length |
| `SYN-TREE` | random rooted tree | sparse, high frontier/target ratio |
| `SYN-DAG` | random DAG from a random permutation (forward edges only) | generic |
| `SYN-GRID` | \(\sqrt n \times \sqrt n\) grid | long paths, high width |
| `SYN-WIDE` | dense random DAG, \(m = 10n\) | worst case: frontier = everything |
| `SYN-BRANCH` | layered with a small "core" of high-degree hubs | mimics agent traces where a few tools dominate |
| `SYN-ANTICHAIN` | every node a source and sink | degenerate: tests the guard logic |

All generators are **seeded** and committed; each writes a `MANIFEST` entry with the seed and
checksum.

### D4 — Standard graph benchmarks (context, not primary)

Useful for showing the method scales on "real" graph structure, but they lack labels, so they
are used with a **synthetic label assignment** and the paper must say so:

* SNAP datasets (causal, p2p, social networks) — network structure, no labels.
* SuiteSparse matrix collection — long-chain structure.

**Limitation to state:** labels on these are arbitrary, so CAR numbers on them are **not**
meaningful for the security claim; they only demonstrate **scalability**.

---

## 2. Label alphabet design

This is the single most important dataset design decision, because the method's benefit depends
on **label diversity** (risk C10, counterexample 2.8).

### 2.1 The label vocabulary

Based on `04_MATHEMATICAL_MODEL/DEFINITIONS.md` §6.1:

| Label | Meaning | Taint-bearing (default policy) |
|---|---|---|
| `read_doc` | retrieval / web-fetch / file read result | **yes** |
| `read_msg` | inbound message / e-mail / chat | **yes** |
| `mem_read` | read from persistent memory | **yes** |
| `mem_write` | write to persistent memory | no (carrier) |
| `tool_out` | output of an untrusted side-effecting tool | policy-dependent |
| `derive` | model reasoning over prior context | carrier |
| `arg` | argument passed between tool calls | carrier |
| `self` | the agent's own prior action | no |

⇒ \(k = 8\) for the standard configuration; sweeps at \(k\in\{2,4,8,16\}\).

### 2.2 Policies

| Policy | \(\Psi\) | Rationale |
|---|---|---|
| `P-strict` | \(\{\mathtt{read\_doc},\mathtt{read\_msg},\mathtt{mem\_read}\}\) | external-input taint only |
| `P-standard` | `P-strict` ∪ \(\{\mathtt{tool\_out}\}\) | the default in our experiments |
| `P-broad` | all labels except `self` | maximal policy |
| `P-narrow` | \(\{\mathtt{read\_doc}\}\) | single-label control |

The experiment must report results **per policy**, since CAR depends strongly on \(|\Psi|\).

### 2.3 The label-diversity requirement (a Go/No-Go item)

**Requirement:** in the primary dataset, the **effective** label diversity must satisfy
\(k_{\text{eff}} \ge 4\), where \(k_{\text{eff}}\) = the number of distinct labels occurring on
\(\Psi\)-reachable edges.

**Why:** with \(k_{\text{eff}}=1\), LCR degenerates to plain reachability and APEX has **no
advantage** over a 2-hop index (counterexample 2.7). Publishing results on a
single-label-effective dataset would be a misleading contribution.

**Measurement:** E13 computes \(k_{\text{eff}}\) and the label entropy on every real trace
before the main experiments are run. **If \(k_{\text{eff}} < 4\) on all real traces, the paper
must state that the method applies only to the multi-label regime and restrict its claims
accordingly** — this is a Go/No-Go item at week 24 (see `08_LEARNING_ROADMAP/ROADMAP_52_WEEKS.md`).

---

## 3. Query workload generation

The workload is a **design choice** that strongly affects CAR, so it must be specified precisely
and reported.

### 3.1 Query sampling protocol

For each instance, generate \(q = 1000\) queries:

1. **40 %** — (source, sink) pairs drawn uniformly from the vertex set.
2. **25 %** — pairs chosen to be **"near misses"**: the sink *is* reachable from the source under
   \(\Sigma\) but *not* under \(\Psi\) (the case where certification is most valuable).
3. **20 %** — pairs with **no path at all** (both under \(\Sigma\) and \(\Psi\)).
4. **10 %** — **adversarial**: \(s=t\); \(\Psi=\varnothing\); \(\Psi=\Sigma\).
5. **5 %** — pairs derived from the *actual* source/sink roles of the trace (for real traces).

### 3.2 Reporting requirement

CAR **must** be reported:
* **overall** (over all queries), and
* **stratified** by query class (1–4 above).

The overall number is the headline; the stratification shows *where* the method helps and
exposes any cherry-picking.

**Note on the "near-miss" fraction.** Choosing 25 % of queries to be near-misses makes the
benchmark *favourable* to certification methods. This is stated openly, and the stratified
report makes the effect visible. A **second workload** with 100 % uniform sampling is also
reported as the "unbiased" figure.

---

## 4. Data management

```
06_EXPERIMENTS/
├── data/
│   ├── MANIFEST.json          # per-file: source, licence, retrieved date, sha256, generator
│   ├── synthetic/             # generated by scripts/generate_synthetic.py
│   ├── traces/                # instrumented agent traces
│   │   ├── raw/               # original logs (unmodified)
│   │   └── graphs/            # extracted provenance DAGs (canonical JSON/CSV)
│   └── benchmark/             # SNAP / SuiteSparse, if used
├── scripts/
│   ├── generate_synthetic.py
│   ├── extract_provenance.py
│   ├── run_benchmarks.py
│   ├── fuzz_soundness.py
│   └── analyze.py
├── results/
│   ├── raw/<experiment>/<seed>.json
│   ├── figures/
│   └── tables/
└── notebooks/
```

### 4.1 Canonical provenance-graph format

A plain, tool-agnostic format so that the data outlives any particular framework:

```json
{
  "meta": {"episode_id": "...", "source": "...", "license": "...", "sha256": "...",
           "inference_rule": "R-INF-v1", "generator": "...", "seed": 20270101},
  "labels": ["read_doc", "read_msg", "mem_read", "mem_write", "tool_out", "derive", "arg", "self"],
  "nodes": [{"id": 0, "role": "tool_call", "name": "web_fetch", "t": 12.34},
            {"id": 1, "role": "sink", "name": "send_email", "t": 45.67}],
  "edges": [[0, 1, "derive"], [0, 2, "read_doc"]]
}
```

`role` ∈ {`source`, `sink`, `tool_call`, `tool_result`, `mem_read`, `mem_write`, `llm_gen`,
`internal`}. The `source`/`sink` roles define the security queries.

### 4.2 Integrity

* SHA-256 for every file, recorded in `MANIFEST.json`.
* A `verify_data.py` script re-checks all checksums.
* Raw data is **never edited**; all transformations are scripted.

---

## 5. Licensing and ethics

* Only **permissively licensed** datasets (MIT, Apache-2.0, CC-BY, CC0, or explicitly
  research-licensed) will be used. The licence is recorded per file.
* Trace collection involves only **our own** sandboxed agent runs and **public** datasets — no
  scraping of private systems, no unauthorized access.
* If any trace contains personal data, it is removed or the trace is excluded, and the exclusion
  is documented.
* **Cost discipline:** all datasets must be obtainable without a paid API beyond a small, capped
  LLM budget for generating self-traces (a hard cap is set in the roadmap). If the LLM budget
  proves prohibitive, the synthetic and public data suffice for the core claims, and the
  self-generated traces become a robustness supplement.

---

## 6. Data risks and mitigations

| Risk | Mitigation |
|---|---|
| No public dataset with **explicit causal edges** exists for agents | D2 (instrumented self-traces) as the primary ground truth; D1 as a robustness check with a documented inference rule |
| Real traces have \(k_{\text{eff}}=1\) | measure early (E13, week 24 gate); restrict claims if so |
| Traces too small (\(n<100\)) | combine many episodes; report per-episode and aggregate results |
| Traces too large to replay deterministically | record the *provenance graph* rather than the full trace — the graph is the actual input to the method |
| Inference errors in D1 | over-approximating rule (conservative); report sensitivity to 2–3 rules |
| LLM-generated traces are unrepresentative | report the task set and agent configuration; use multiple agent configurations if feasible |

---

## 7. Minimum dataset acceptance criteria (for the week-24 gate)

- [ ] ≥ 1 public dataset **or** a documented, reproducible self-generated corpus, with a
      `MANIFEST.json` and checksums.
- [ ] Provenance graphs with **explicit, trustworthy** edges for the primary evaluation.
- [ ] Measured \(k_{\text{eff}} \ge 4\) on the primary dataset (or the claims are restricted).
- [ ] ≥ 2 distinct policies with different \(|\Psi|\).
- [ ] Both *true* positives and *true* negatives present (so the monitor cannot trivially pass).
- [ ] The synthetic generator can produce \(n = 10^5\) instances deterministically.
