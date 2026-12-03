# Reproducibility Protocol — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03

**Objective.** Any third party, on a comparable machine, with Python 3.13, must be able to
regenerate every number in the paper from the committed scripts, byte-for-byte where the
environment allows.

---

## 1. Environment specification

### 1.1 Hardware used (to be recorded at run time)

| Item | Value (fill at run time) |
|---|---|
| CPU | e.g. AMD Ryzen 7 / Intel Core i7 |
| Cores / threads | e.g. 8 / 16 |
| RAM | e.g. 32 GB |
| OS | Windows 11 (10.0.26200) |
| Storage | e.g. NVMe SSD |

### 1.2 Software stack

| Component | Version | Notes |
|---|---|---|
| Python | 3.13.6 | via `py.exe` launcher on Windows |
| SymPy | 1.14.0 | for symbolic checks |
| NetworkX | 3.7 | graph generation helpers |
| z3-solver | 5.4.1 | optional, for SMT-based verification of small instances |
| NumPy | (record) | statistics |
| SciPy | (record) | Wilcoxon, bootstrap |
| pandas | (record) | result tables |
| matplotlib | (record) | figures |
| psutil | (record) | peak RSS |

**Dependency pinning.** A `requirements-lock.txt` with exact pinned versions must be committed
before the final experimental run. The environment used for the paper's numbers must be
reproducible via `pip install -r requirements-lock.txt`.

### 1.3 Determinism controls

| Source of nondeterminism | Control |
|---|---|
| Random graphs | `random.Random(seed)` with explicit per-instance seeds; seeds recorded in the output JSON |
| Hash-order iteration | iterate over **sorted** collections wherever order affects results; use `PYTHONHASHSEED=0` for the final runs |
| Set iteration | never iterate a `set` where order affects results — always `sorted(...)` |
| Floating point | deterministic on the same platform; cross-platform differences are noted in the results |
| Parallelism | experiments run **single-process** for timing runs; a parallel runner is allowed only for non-timed sweeps and must produce identical outputs |
| Dict ordering | Python 3.7+ guarantees insertion order — still, sorted iteration is used for reproducibility |

**Mandatory:** `PYTHONHASHSEED=0 python -m experiments.run_all --seed 20270101`.

---

## 2. Repository layout for the experimental code

```
06_EXPERIMENTS/
├── scripts/
│   ├── generate_synthetic.py     # seeded instance generators
│   ├── extract_provenance.py     # trace → provenance DAG
│   ├── build_index.py            # BRUTE, LC, LC2, JOINT-FILTER, TGT-AWARE, EXACT, LANDMARK-LITE, APEX
│   ├── fuzz_soundness.py         # H1/H3 verification
│   ├── run_benchmarks.py         # E1–E8, E12
│   ├── run_traces.py             # E9, E10, E13
│   ├── analyze.py                # statistics, tables, figures
│   └── verify_data.py            # checksum verification
├── results/
│   ├── raw/                      # one JSON per (experiment, seed)
│   ├── figures/                  # PDF + PNG
│   ├── tables/                   # CSV + LaTeX
│   └── summary.csv               # the canonical summary table
└── notebooks/                    # exploratory analysis (not used for headline numbers)
```

---

## 3. Data provenance

### 3.1 Manifest

`06_EXPERIMENTS/data/MANIFEST.json`:

```json
{
  "entries": [
    {
      "path": "traces/graphs/episode_0001.json",
      "source": "self-generated / open-source-agent v0.x / task set v1",
      "source_url": null,
      "license": "MIT (framework); generated data CC0",
      "retrieved": "2026-XX-XX",
      "sha256": "…",
      "generator": "extract_provenance.py@v1.2",
      "seed": 20270101,
      "inference_rule": "R-INF-v1"
    }
  ]
}
```

### 3.2 Verification

```bash
python 06_EXPERIMENTS/scripts/verify_data.py --manifest 06_EXPERIMENTS/data/MANIFEST.json
```

Exit code 0 iff all checksums match. **This script is run and its output is included in the
paper's artefact repository.**

### 3.3 No manual editing

All derived data is produced by scripts. Raw files are stored read-only (chmod 444 on POSIX;
`attrib +R` on Windows).

---

## 4. Running the experiments

### 4.1 Smoke test (2 minutes)

```bash
python 06_EXPERIMENTS/scripts/run_benchmarks.py --smoke
```

Expected: completes, writes `results/raw/smoke/`, and asserts 0 unsound negatives.

### 4.2 Full sweep (many hours)

```bash
python 06_EXPERIMENTS/scripts/run_benchmarks.py --all --out results/raw
```

**Runtime estimate (to be refined after the smoke test):** the full sweep over
6 graph families × 4 sizes × 4 densities × 4 label counts × 4 policy sizes × 3 policy counts ×
30 seeds ≈ 10⁵ configurations is **not** feasible. The **realistic reduced sweep** is:

| Factor | Reduced levels |
|---|---|
| Graph family | 4 (`SYN-LAYER`, `SYN-TREE`, `SYN-AGENT`, `SYN-WIDE`) |
| Sizes \(n\) | 3 (\(10^3, 10^4, 10^5\)) |
| Densities | 2 (2, 10) |
| \(k\) | 3 (4, 8, 16) |
| \(|\Psi|\) | 2 (2, 4) |
| Seeds | 10 |

⇒ \(4\cdot3\cdot2\cdot3\cdot2\cdot10 = 14\,400\) configurations, each with ~1000 queries and
7 methods. **This is the plan; the exact numbers are set after the smoke test and recorded in
`results/RUN_CONFIG.json`.**

### 4.3 Trace experiments

```bash
python 06_EXPERIMENTS/scripts/run_traces.py --data 06_EXPERIMENTS/data/traces/graphs --out results/raw/traces
```

### 4.4 Analysis

```bash
python 06_EXPERIMENTS/scripts/analyze.py --raw results/raw --out results
```

### 4.5 One-command reproduction

A `Makefile` (or `reproduce.ps1` on Windows) with targets `smoke`, `data`, `bench`, `traces`,
`analysis`, `figures`, `all`, and `verify`.

---

## 5. Output format

Every experiment writes a **JSON** file:

```json
{
  "meta": {
    "experiment": "E1",
    "timestamp_utc": "2026-XX-XXTXX:XX:XXZ",
    "git_commit": "<hash or 'not-a-repo'>",
    "python": "3.13.6",
    "platform": "Windows-…",
    "seed": 20270101
  },
  "config": {"family": "SYN-LAYER", "n": 10000, "m": 50000, "k": 8,
             "psi_size": 4, "policies": 2, "c_max": 64, "kappa_cap": null},
  "method": "APEX",
  "metrics": {"car": 0.7831, "car_ci95": [0.7712, 0.7949],
              "unsound_negatives": 0, "index_bytes": 4194304,
              "build_s": 1.83, "update_us_per_edge": 2.41,
              "query_us_median": 0.9, "query_us_p95": 1.4,
              "frontier_abandon_rate": 0.0},
  "checks": {"h1_unsound": 0, "h3_degenerate": 0}
}
```

**Every results file carries the environment metadata and the seed.** The `summary.csv` is
generated deterministically from the raw files by `analyze.py` — **no manual editing of results
anywhere**.

---

## 6. Timing methodology

| Rule | Detail |
|---|---|
| Timer | `time.perf_counter_ns()` |
| Warm-up | 100 queries discarded per (method, config) |
| Repetitions | ≥ 30 for microbenchmarks; 10 seeds for sweeps |
| Reported statistic | median and p95 (not the mean — the distribution is skewed by frontier builds) |
| Whole-process timing | for the end-to-end monitor comparison, use `time.perf_counter()` around the whole episode |
| Peak memory | `psutil.Process().memory_info().rss` sampled every 50 ms, peak retained |
| Interference | no other heavy processes; the machine state is recorded |
| Language caveat | **stated in every results table**: "Python 3.13.6; wall-clock figures are not representative of compiled implementations and are used only for relative comparisons within this harness." |

---

## 7. Artefact repository (for submission)

The submission package will include:

```
artifact/
├── README.md                 # how to reproduce; environment; expected runtime
├── requirements-lock.txt
├── reproduce.ps1 / Makefile
├── 06_EXPERIMENTS/scripts/**
├── 06_EXPERIMENTS/data/MANIFEST.json
├── 06_EXPERIMENTS/results/raw/**      # all raw JSON
├── 06_EXPERIMENTS/results/figures/**
├── 06_EXPERIMENTS/results/tables/**
├── _tools/**                 # the verification prototypes
└── CHECKSUMS.txt
```

**License:** the code is released under a permissive licence (MIT or Apache-2.0) so the
artifact can be used by others. **Data** retains its original licence, recorded per file.

**Archive:** a single `.zip` (or `.tar.gz`) with a SHA-256 checksum, uploaded as a supplementary
file or to a public repository (e.g. Zenodo — an archived DOI is a strong plus for a
reproducibility-conscious reviewer).

---

## 8. Verification of the proofs themselves

The mathematical claims are additionally backed by executable checks, shipped with the artefact:

| Script | Verifies |
|---|---|
| `_tools/verify_theorem.py` | Theorem A.1 soundness (23 112 triples, 0 unsound) and the degeneracy characterisation |
| `_tools/proto_target_aware.py` | Lemma A.5 (CAR = 100 %, 0 unsound) |
| `_tools/fixed_twohop.py` | the joint filter's advantage over the node-local one |
| `_tools/dedup.py` | the literature-search deduplication |
| `_tools/search.py` | the arXiv + Crossref search harness |

**These are part of the artefact and must run cleanly.** Their outputs are included in the paper
as an appendix (the machine-verification evidence).

---

## 9. Reviewer-facing reproducibility statement (draft for the paper)

> *All experiments are reproducible from a public artefact repository. The environment is pinned
> (`requirements-lock.txt`), all instances are generated by seeded scripts, all raw results are
> committed as JSON with per-run environment metadata, and the analysis pipeline is fully
> automated (`analyze.py` produces every table and figure from the raw files). The soundness of
> the proposed index is additionally verified by an independent fuzzing harness written against
> a brute-force oracle; the corresponding verification scripts are included in the artefact.
> The number of unsound certified absences observed across the full experimental campaign is
> **zero**.*

---

## 10. Checklist before submission

- [ ] `requirements-lock.txt` committed and a clean-environment run succeeds.
- [ ] `verify_data.py` exits 0.
- [ ] `run_benchmarks.py --smoke` succeeds from a clean checkout.
- [ ] `analyze.py` regenerates every table and figure in the paper from the raw files alone.
- [ ] `results/RUN_CONFIG.json` records the exact final sweep configuration.
- [ ] All `_tools/` scripts run without error.
- [ ] The artefact archive has a SHA-256 checksum.
- [ ] The paper's numbers are cross-checked against `results/summary.csv` (an automated check
      script `check_paper_numbers.py` verifies each number quoted in the manuscript — added if
      time permits; at minimum, a manual cross-check is performed and recorded).
