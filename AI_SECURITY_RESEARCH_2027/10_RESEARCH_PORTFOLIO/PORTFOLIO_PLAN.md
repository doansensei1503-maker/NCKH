# Portfolio Plan — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03
**Purpose.** §XX of the mandate requires a designed portfolio spanning a GitHub repository, the
paper, mathematical notes, the implementation, the benchmark, the results, the documentation, a
demo, a research presentation, and a CV research entry — with a precise distinction between
*submitted*, *preprint*, *accepted* and *published*.

---

## 1. The distinction the mandate demands (applied literally)

| Status | Meaning | When it is reached | How it is labelled |
|---|---|---|---|
| **Submitted manuscript** | Sent to a journal; under review; **not accepted** | Week 46 | *"Submitted to \<journal\> (Month Year); under review."* |
| **Preprint** | Publicly available on arXiv (or another preprint server); **not peer-reviewed** | Week 48 | *"Preprint: arXiv:\<id\> (Month Year)."* — **never** "published" |
| **Accepted manuscript** | A journal has accepted it, but it is **not yet typeset or published** | Depends on the venue's process | *"Accepted by \<journal\> (Month Year); in production."* |
| **Published paper** | It has a **DOI, a volume, an issue and pages** (or an article number) | Depends | *"Published in \<journal\> \<vol\>(<issue>), <pages>, <year>. DOI: …"* |

**The rule that must never be broken:** a submitted manuscript is **not** a publication. The CV
entry says *"submitted"*. A preprint is **not** peer-reviewed, and the README says so. **Inflating
the status is the single fastest way to lose an employer's trust in an AI-security role, where
integrity of claims *is* the job.**

**A permitted middle ground (and only this):** a **workshop paper** that has been **published in
the proceedings** is genuinely published (with a DOI), and it should be labelled as such — *"Workshop
paper, published in \<proceedings\> (Year)"* — with the fact that it is a workshop noted. This is
why the workshop paper at week 42 is strategically valuable: it converts a "submitted" CV line
into a "published" one within the project's own timeline.

---

## 2. The portfolio assets

### A-1 — The GitHub repository

**Name:** `apex-sarc` (or `sound-absence-certificates`)
**License:** MIT (or Apache-2.0) — **permissive, so others can use it**.
**Visibility:** public from week 41; a private repo until then.

```
apex-sarc/
├── README.md                     # the front door (see §3)
├── LICENSE
├── CITATION.cff
├── requirements-lock.txt
├── reproduce.ps1 / Makefile
├── docs/
│   ├── THEOREMS.md               # every theorem, its proof, and its machine check
│   ├── ARCHITECTURE.md           # the design, with the diagrams
│   ├── SECURITY_MODEL.md         # the TCB, the adversary, the property
│   ├── SCOPE.md                  # what this does NOT protect against
│   └── REPRODUCE.md              # step by step
├── apex/                         # the implementation
│   ├── __init__.py
│   ├── graph.py                  # the CSR graph, the label bitmasks
│   ├── closure.py                # the forward label closure
│   ├── frontier.py               # the closed Psi-reachable frontier
│   ├── classes.py                # the source classes and the merge criterion
│   ├── index.py                  # APEX itself
│   ├── baselines.py              # BRUTE, LC, LC2, JOINT-FILTER, TGT-AWARE, LANDMARK-LITE, MEMO
│   ├── oracle.py                 # the independent oracles
│   ├── monitor.py                # the runtime monitor integration
│   └── trace.py                  # the trace extraction
├── tests/
│   ├── test_theorem_a1.py        # the soundness tests
│   ├── test_oracles.py           # the three-oracle agreement
│   ├── test_degeneracy.py        # the s=t case
│   └── test_small_graphs.py      # the exhaustive small-case enumeration
├── tools/                        # the verification prototypes (verify_theorem.py, …)
├── experiments/                  # the harness (see A-4)
├── data/
│   ├── MANIFEST.json
│   └── traces/                   # the corpus
├── results/
│   ├── raw/ figures/ tables/ summary.csv
├── notes/                        # the mathematical and paper notes (A-2)
└── paper/                        # the manuscript, the appendices, the slides
```

**The README is the most important file.** It must answer, in the first screen:
1. What is this? (one paragraph)
2. Why does it exist? (the problem, in two sentences, with the citation to the open challenge)
3. What is the guarantee? (the theorem, in one box)
4. How do I run it? (three commands)
5. What did you measure? (the headline numbers)
6. **What does this NOT protect against?** (the scope limits — honestly)
7. How do I cite it? (the CITATION.cff)

---

### A-2 — The mathematical notes

**Where:** `notes/` in the repository (public) + `notes/mathematics/` in the workspace.
**What:**
* `notes/mathematics/` — one section per topic: the definition in your own words, a worked
  example, one proved result, one open question. The topics: sets and lattices, graph theory,
  paths and the zero-length path, antichains and Sperner, monotone fixpoints and abstract
  interpretation, cuts and barriers, complexity and amortised analysis, conditional lower bounds,
  the IFC lattice and declassification, the statistics used.
* `notes/papers/` — the 20+ one-page paper notes (the template in `AI_SECURITY_ROADMAP.md` §3.1).
* `notes/security_model.md`, `notes/ifc_relationship.md`, `notes/lineage.md`,
  `notes/dynamic_lineage.md`, `notes/novelty_boundary.md`, `notes/class_merging_proof.md`,
  `notes/restricted_tradeoff.md`.

**Why this is a portfolio asset.** Most candidates' CVs contain *claims*; this contains
*derivations*. A reviewer, a hiring manager, or a supervisor can read `notes/class_merging_proof.md`
and see the author's actual mathematical reasoning — including the parts that are still open.
**It is the single best demonstration of "this person can do research".**

---

### A-3 — The research paper

| Stage | Asset | Status label | Week |
|---|---|---|---|
| **Working draft** | `paper/manuscript.tex` | — | 43–45 |
| **Submitted** | The submitted PDF + the cover letter | *"Submitted"* | 46 |
| **Preprint** | The arXiv PDF + the DOI | *"Preprint"* | 48 |
| **Accepted** | The acceptance letter + the revised PDF | *"Accepted"* | depends |
| **Published** | The final version of record | *"Published"* | depends |
| **Slides** | `paper/talk.pdf` (20 min) | — | 51 |
| **One-page summary** | `paper/summary.pdf` (for Viettel and for interviews) | — | 51 |

---

### A-4 — The benchmark and the experiment harness

**Where:** `experiments/` in the repository.
**What:**
* the six synthetic generators (seeded, reproducible);
* the trace extraction pipeline and the manifest with SHA-256 checksums;
* the runner, the analysis script, and the statistics;
* `results/raw/**` (every run as JSON), `results/figures/**`, `results/tables/**`,
  `results/summary.csv`.

**Why it is a first-class asset.** A **reusable benchmark** is a citable artefact, and the
benchmark for *soundness* of negative answers is a genuine gap (no existing benchmark measures
the unsound-negative count). **The `MEMO` baseline and the `LANDMARK-LITE` baseline make the
harness usable by others** — someone can drop in their own partial index and measure its
soundness. That is what makes a benchmark valuable rather than a private script.

---

### A-5 — The implementation

**Where:** `apex/` in the repository.
**What:** the index, the baselines, the oracles, the monitor integration, the tests.
**Quality bar:** type hints, docstrings, a 90 %+ test coverage on the core modules, a
`ruff`-clean style, and a docstring on every public function that states its **complexity** and
its **guarantee**.

**The docstring convention (a nice touch that shows maturity):**

```python
def certify(self, s: int, t: int, psi: int) -> bool | None:
    """Return False if it is PROVEN that no Psi-admissible path s -> t exists.

    Soundness: if this returns False, then no path from s to t has all labels in Psi.
               (Theorem A.1; machine-verified by tests/test_theorem_a1.py.)
    Returns True only when a witness path is stored; None (UNKNOWN) otherwise.
    Complexity: O(1) word operations after the frontier for (s, psi) is built.
    """
```

---

### A-6 — The technical documentation

| Document | Audience | Purpose |
|---|---|---|
| `README.md` | Everyone | The front door |
| `docs/THEOREMS.md` | A reviewer | Every theorem, its proof, its machine check |
| `docs/ARCHITECTURE.md` | A new contributor | The design and the data structures |
| `docs/SECURITY_MODEL.md` | A security reviewer | The TCB, the adversary, the property |
| `docs/SCOPE.md` | A practitioner | **What this does not protect against** |
| `docs/REPRODUCE.md` | A reproducer | Step by step, with the expected runtime |
| `paper/manuscript.tex` + the appendices | A reviewer | The paper |
| The research log (`research_log/`) | A supervisor | The weekly record — **the honesty evidence** |

**The `research_log/` deserves special mention.** A weekly log that shows the *failures* (the
degeneracy found in week 6, the miscounted lower bound, the invalid class-merging argument found
by the self-review) is **more convincing to a supervisor than a clean results file.** It
demonstrates the review process that produced the result.

---

### A-7 — The demo

**What it must show, in 90 seconds:**
1. An agent trace with a provenance graph (rendered).
2. A policy \(\Psi\).
3. A query that is **certified absent** → the certificate is shown, and the monitor **skips** the
   expensive analysis.
4. A query that is **not** certifiable → the monitor **runs** the analysis.
5. A **counterexample hunt**: the demo tries to find an unsound certificate and **fails**.

**Format:** a 2-minute screen recording (with subtitles) + a Jupyter notebook that runs
offline. **The notebook is the durable artefact**; the video is for the conference and the
applications.

**Where:** `docs/demo.ipynb` + `docs/demo.mp4`.

---

### A-8 — The research presentation

| Format | Length | Audience | Purpose |
|---|---|---|---|
| **The 3-minute pitch** | 3 min | Viettel Digital Talent; a recruiter | The story: the bug, the proof, the demo |
| **The 20-minute talk** | 20 min | A workshop; a lab seminar; a course | The full research narrative |
| **The 45-minute seminar** | 45 min | A research group | The full technical version, with the proofs |

**The 3-minute pitch, written out:**
> "Reachability indexes are used everywhere to answer 'can A reach B?'. In AI-agent security, the
> same indexes are used to answer 'could untrusted content have influenced this privileged
> action?'. The standard fast partial index achieves this by *discarding* label information to
> save space — and that can make it say **'no' when the answer is 'yes'**. For a search engine
> that's a recall problem. For a security monitor, it's a silent failure to raise an alarm.
>
> I re-derived the reachability-indexing literature, proved exactly when that discard is
> unsound, and built a different index that is **never wrong** — it may be silent, but a 'no' is
> always a proof. I verified the guarantee mechanically against an independent implementation on
> 23 000+ test cases: **zero violations**. And I turned it into a runtime skip condition for
> AI-agent monitors, converting a heuristic cost rule used in the literature into a provable one."

---

### A-9 — The CV research entry

**The entry (fill in the numbers at week 46):**

> **Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance
> Graphs.** *Submitted to \<journal\> (Month Year).* Preprint: arXiv:\<id\>.
> *Single author.*
> • Designed a partial index (APEX) for label-constrained reachability on append-only
> provenance graphs whose **negative answers are provably true**, with \(O(1)\) certified queries
> and amortised \(O(1)\) per-insertion maintenance.
> • Proved soundness, including the characterisation of the sole source of unsoundness in the
> natural formulation; **machine-verified on 23 000+ test cases against an independent oracle
> with zero violations**.
> • Instantiated the certificate as a **provable skip condition** for runtime information-flow
> monitoring of AI agents, reducing the expensive sink-time analyses by **X %** at identical
> accuracy.
> • Artefact: \<DOI\> (open-source, MIT licence, fully reproducible).

**Two versions of the CV are maintained:** one with the paper as *submitted* (until the decision)
and one with the updated status. **Never both at once.**

---

## 3. The README's front screen (the draft)

```markdown
# APEX — Sound Absence Certificates for Label-Constrained Reachability

> A partial index for label-constrained reachability on append-only provenance graphs whose
> **negative answers are provably true**. It may be *silent*; it is never *wrong*.

**Status:** implementation complete · manuscript submitted · preprint available
**Licence:** MIT · **Artefact:** Zenodo DOI · **Paper:** DOI / arXiv

## The problem
Runtime information-flow monitors for AI agents must decide, at every privileged action,
whether untrusted input has influenced it. Fast partial reachability indexes solve this by
*discarding* label information — which can make them report **"no path" when a path exists**.
Acceptable for a search engine. Not acceptable for a security monitor.

## The guarantee
> **Theorem A.1.** If s ≠ t and the forward Ψ-closure of s contains no Ψ-label, then there is no
> path from s to t whose label set is contained in Ψ.
>
> *Machine-verified: 23 112 non-degenerate triples, 0 violations; the s = t degeneracy fully
> characterised.*

## Quick start
    pip install -r requirements-lock.txt
    python -m apex.demo                # a 90-second demonstration
    python -m experiments.run_benchmarks --smoke

## What this does NOT protect against
See [`docs/SCOPE.md`](docs/SCOPE.md) — label creep, semantically disguised flows (injection
carried in a non-taint-labelled tool output), side channels, and post-declassification flows.

## Status
| | |
|---|---|
| Soundness violations across the full campaign | **0** |
| Certified-absence rate vs. the sound node-local baseline | **+X %** |
| Expensive sink analyses avoided | **X %** |
| Index space at n = 10^5 | **X MB** (vs. O(\|V\|\|E\|) for the complete index) |
```

---

## 4. The release plan

| Week | Release | Contents | Visibility |
|---|---|---|---|
| 20 | The `notes/` and the `research_log/` | The learning in public | Public |
| 30 | The implementation + the tests | The core | Public |
| 36 | The fuzzing harness + the three oracles | The verification | Public |
| 41 | The full artefact (the data, the results, the paper draft) | Everything | Public + the Zenodo DOI |
| 46 | The submitted manuscript | The paper | Public as a preprint |
| 48 | The arXiv preprint | The preprint | Public |
| 51 | The demo video + the talk | The presentation | Public |

**Release early, release often.** A repository with 40 weeks of history is more credible than one
that appears at the end — and if the project stalls, the partial work is still visible.

---

## 5. The demonstration script (the 90 seconds)

```
[00:00]  "This is an agent trace: a tool call, a document retrieval, a memory write, and a
          privileged action. Here's its provenance graph."
          [the graph renders, with the edge labels]

[00:15]  "The policy says: anything labelled read_doc or mem_read is untrusted. The question is
          whether untrusted content reached the privileged action."
          [the policy highlights the relevant labels]

[00:25]  "Query: does read_doc reach the final send action? The index says: NO — and here is
          the certificate."
          [the frontier renders, the source is shown outside it, and the certificate appears]

[00:40]  "Because the certificate is a proof, the monitor can SKIP the expensive causal
          analysis. That's the whole win — and it's sound."
          [the monitor log shows the skip]

[00:50]  "Now the other direction: mem_read DOES reach the send action. The index can't certify
          that, so it says UNKNOWN and the monitor runs the full analysis."
          [the monitor log shows the analysis running]

[01:05]  "Last: I spent 23 000 test cases trying to break the soundness guarantee. "
          [the fuzzing output scrolls: 23 112 triples, 0 violations]
          "Zero."

[01:20]  "The guarantee is machine-checked, the code is open, and the paper is at <DOI>."
```

---

## 6. The portfolio completeness checklist

| Asset | Target | Status at week 52 |
|---|---|---|
| GitHub repository | Public, MIT, with the README front screen | ☐ |
| The paper | Submitted + preprint + the slides | ☐ |
| The mathematical notes | `notes/mathematics/` + `notes/papers/` | ☐ |
| The implementation | `apex/` with tests and docstrings | ☐ |
| The benchmark | `experiments/` + the data + the results | ☐ |
| The experimental results | `results/` with the raw JSON and the figures | ☐ |
| The technical documentation | `docs/` — 7 documents | ☐ |
| The demo | `docs/demo.ipynb` + `docs/demo.mp4` | ☐ |
| The research presentation | 3-min, 20-min, 45-min versions | ☐ |
| The CV research entry | With the exact status label | ☐ |
| The Zenodo DOI | The versioned artefact archive | ☐ |
| The research log | The weekly record, public | ☐ |

---

## 7. The honest-portfolio principle

**Everything in the portfolio must be true and verifiable.**

| Practice | Prohibited |
|---|---|
| Label the paper's status precisely | Writing "published" for a submitted manuscript |
| Publish the null results | Hiding the failed configurations |
| Publish the `LANDMARK-LITE` simplification label | Presenting it as the original system |
| Publish the scope limits prominently | Letting the guarantees be read as broader than they are |
| Publish the research log including the failures | Curating a narrative with no setbacks |
| State the search scope with the novelty claim | Writing "nobody has done this" |

**For an AI-security role, this is not a stylistic preference — it is the job.** A candidate who
can write a precise, bounded, honestly-scoped claim about a security mechanism is demonstrating
**exactly the skill the employer is hiring for**. The portfolio is therefore not a display of
achievements; it is a **demonstration of the discipline**.
