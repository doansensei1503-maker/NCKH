# 10 — Reproducibility Guide

**Date:** 2026-12-03 · **Includes the clean-room execution protocol required by the security
constraints.**

---

## 0. The security situation, and what it means for execution

### 0.1 What was found

The development host is reported to have detected `Trojan:Win64/DisguisedXMRigMiner`. The audit
performed a **read-only** inspection of the entire workspace before any code was considered
(`01_TECHNICAL_AUDIT.md` §2).

**Result: the workspace files are clean.** Specifically, across all 19 `.py` files:

| Capability | Present? | Detail |
|---|---|---|
| Process execution (`subprocess`, `os.system`, `popen`, `shell=True`) | **No** | — |
| Network access | **Yes, in one file** | `_tools/search.py` — read-only GETs to arXiv / Crossref / DBLP |
| Dynamic code execution (`eval`, `exec`, `compile`) | **No** | — |
| Download-and-execute | **No** | — |
| Persistence (registry, scheduled tasks, startup folder) | **No** | — |
| Privilege escalation | **No** | — |
| Antivirus / Defender tampering | **No** | — |
| Obfuscation (`base64`, `marshal`) | **No** | — |
| Mining indicators (`stratum`, `xmrig`, `monero`, `.onion`) | **No** | — |
| Writes outside the workspace | **No** | every write is inside `_tools/` |

**The one file with network access is the literature-search harness**, which performs read-only
GETs of public bibliographic metadata and writes only into `_tools/raw/`. That is exactly what
the research requires.

### 0.2 The important distinction

> **The workspace is safe. The *host* is the open question.** These are independent.
>
> A miner on the host may persist **outside** the workspace — as a service, a scheduled task, a
> startup-folder entry, a browser extension, a WMI subscription. **A clean workspace scan does
> not clear the machine**, and running workspace code on a compromised host risks re-associating
> with the malware, re-hydrating it from a dropped payload, or simply failing in ways that waste
> days.

### 0.3 The rule

> **Do not execute the workspace's research code on the development host.**
>
> Execute it in a **clean, isolated environment** — a throwaway VM or a container on a separate
> machine — following §4 below.

This is not excessive caution. It is the standard practice for any artefact that has been on a
host with a known infection, and the marginal cost is a few hours.

### 0.4 What the audit *did* execute, and why it was acceptable

For full transparency, the following were executed on the development host during this audit:

| Item | Why it was safe |
|---|---|
| Short inline Python for **reading and counting** files | read-only, no imports beyond `os`/`re`/`csv`/`json` |
| `_tools/validate_workspace.py` | reads files, writes one report inside `_tools/` |
| `_tools/audit_paper_extraction.py` | reads files, writes one report inside `_tools/` |
| `_tools/static_security_scan.py` | reads files, writes one report inside `_tools/` |
| `_tools/bib_crosscheck.py` | reads files, writes one report inside `_tools/` |

**None of these import or execute any workspace research code** (`verify_theorem.py`,
`proto_target_aware.py`, `fixed_twohop.py`, `search.py`, `round1.py`, `round2.py`, `dedup.py`).
**None makes a network call.** All write only inside `_tools/`.

> **Note for the record:** the workspace's own `verify_theorem.py`, `proto_target_aware.py`,
> `fixed_twohop.py`, `search.py`, `round1.py`, `round2.py` and `dedup.py` **were** executed
> earlier in the project (before the infection was reported). The audit's static review finds no
> malicious content in them, and the results they produced are consistent with the mathematical
> analysis. **But this must be re-verified in the clean environment** before any of those numbers
> enter the manuscript.

---

## 1. Environment specification

### 1.1 Software

| Component | Version | Why |
|---|---|---|
| OS | Ubuntu 22.04 LTS (container) or Debian 12 | the paper's artefact should be Linux-native |
| Python | 3.11 or 3.12 | 3.13 has not been as widely used for pinned artefacts |
| numpy | pinned | the bitset operations |
| networkx | pinned | the graph generators **only** (not the index) |
| z3-solver | pinned | the third oracle (M6) |
| pytest | pinned | the regression suite |

**Pin exactly.** The artefact must include `requirements.txt` with `==` pins and a
`constraints.txt` with the transitive closure.

### 1.2 Hardware for the timing runs

| Tier | Specification | Used for |
|---|---|---|
| **Minimum** | 4 cores, 8 GB RAM, SSD | the correctness runs; the small-scale timings |
| **Recommended** | 8+ cores, 32 GB RAM, NVMe | the scaling runs |
| **Reported** | the exact CPU model, RAM, and whether the OS is bare-metal or a VM | the paper's setup section |

**A personal PC is acceptable for the paper** provided the spec is reported and the claims are
about *relative* performance, not absolute throughput. The paper should say so explicitly.

---

## 2. The clean-room procedure

### 2.1 Option A — a throwaway VM (**recommended**)

1. **Create** a fresh Linux VM (VirtualBox / VMware / QEMU, or a cloud instance you are willing
   to destroy).
2. **Do not** install anything from the development host. Do not copy the host's home directory.
3. **Transfer** the workspace via a **read-only** medium: an encrypted archive written to a
   freshly formatted USB device, or a `git clone` from a private repository created *for this
   purpose*.
4. **Verify the transfer** with the checksum manifest (§5).
5. **Disable outbound networking** except for the specific package installs and the literature
   search, if you still need them:
   ```bash
   # Allow only the package index during setup, then lock it down.
   sudo ufw default deny outgoing
   sudo ufw allow from 192.168.56.0/24 to any port 443 proto tcp
   ```
6. **Run** the verification suite (§3).
7. **Destroy** the VM when the campaign is complete, or snapshot it for reproducibility.

### 2.2 Option B — a container on a separate machine

```bash
# ON THE CLEAN MACHINE
git clone <private-repo-url> apex
cd apex

cat > Dockerfile <<'EOF'
FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends \
        build-essential git ca-certificates \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /work
COPY requirements.txt constraints.txt ./
RUN pip install --no-cache-dir -c constraints.txt -r requirements.txt
COPY . .
ENV PYTHONHASHSEED=0
CMD ["bash"]
EOF

docker build -t apex:audit .
docker run --rm --network=none --memory=8g --cpus=4 \
    -v "$PWD/results:/work/results" apex:audit \
    bash -lc "pytest tests/ -v"
```

> **`--network=none` is the point.** The correctness suite needs no network at all. Run it
> offline; that removes the entire exfiltration surface.

### 2.3 Option C — the development host, if and only if it is cleared

**Only after the host is independently confirmed safe.** The confirmation must come from the
security team, not from this audit. Minimum steps:

1. A full antimalware scan with a current engine, **plus** an offline scan.
2. A review of **persistence locations**: `Run`/`RunOnce` registry keys, scheduled tasks
   (`schtasks /query /fo LIST /v`), startup folders, services, WMI event subscriptions.
3. A review of **Defender exclusions** (`Get-MpPreference | Select ExclusionPath, ExclusionProcess`).
   **The mandate forbids modifying exclusions** — but they must be *read*, because a miner
   commonly adds itself as an exclusion.
4. A review of the browser extensions and the proxy/DNS settings.
5. A network check for connections to known mining pools or to unusual endpoints.

**If the host cannot be cleared, do not use it.** The clean-room procedure costs hours; a
compromised host costs weeks.

---

## 3. The verification run (the blocking gate)

**This must pass before any performance measurement is taken.**

```bash
cd /work

# 1. Unit tests + the regression suite (the audit's CE-1..CE-9)
pytest tests/ -v --junitxml=results/junit-regression.xml

# 2. The oracle agreement test (M6): O1 == O2 == O3
pytest tests/test_oracle_agreement.py -v

# 3. The exhaustive small-case sweep (S1)
python -m apex.exhaustive --max-n 6 --max-k 3 --out results/exhaustive.json

# 4. The interleaved dynamic fuzz campaign (X3)
python -m apex.fuzz --seeds 10000 --steps 200 --out results/fuzz.json

# 5. The ORIGINAL specification on the same instances (X5) -- expect violations
python -m apex.fuzz --seeds 10000 --steps 200 --impl apex_v1 \
       --out results/fuzz-v1.json --expect-violations

# 6. The machine verification of Theorem A.1 (the workspace's existing script)
python tools/verify_theorem.py
```

### 3.1 The pass criteria

| Gate | Criterion | If it fails |
|---|---|---|
| G1 | `pytest` — 0 failures | **STOP.** The implementation does not match the specification. |
| G2 | O1 ≡ O2 ≡ O3 on all small cases | **STOP.** The ground truth is not trustworthy; nothing downstream is meaningful. |
| G3 | The exhaustive sweep — **0** false negatives | **STOP.** The certificate is unsound. |
| G4 | The fuzz campaign — **0** false negatives, **0** invariant violations | **STOP.** |
| G5 | `fuzz-v1` — **≥1** violation | **INVESTIGATE.** If the original specification does *not* fail, the audit's central finding is wrong and the paper's premise collapses. **This is as important as G4.** |
| G6 | `verify_theorem.py` — 0 unsound on the non-degenerate triples | **STOP.** Theorem A.1 is not as proved as believed. |

> **G5 deserves emphasis.** The paper's claim that the naive construction is unsound must be
> *demonstrable*. If the fuzz harness cannot make the original specification fail, then either
> the harness is wrong or the audit's analysis is wrong. **Both must be resolved before writing
> the paper.**

---

## 4. Running the full campaign

```bash
# The experiment matrix.  Each writes JSON to results/ and a summary to results/tables/.
bash scripts/run_all.sh

# Or individually:
python -m apex.experiments.experiment \
    --scenario random_dag --n 240 --edges 3000 --labels 4 \
    --queries 5000 --seed 20261203 --impl apex_v2 \
    --methods brute memo rcache rcache_inc lc apex_v1 apex_v2 tgt_aware \
    --out results/random_dag_n240.json

# The group-size measurement (the decisive one)
python -m apex.experiments.groupsize \
    --dataset traces/episode-001.json --out results/groupsize.json
```

### 4.1 Determinism

| # | Rule |
|---|---|
| D1 | `PYTHONHASHSEED=0` in the container (set above). |
| D2 | A single seeded PRNG per experiment; the seed is recorded in the output. |
| D3 | **No iteration over unordered sets** in any timed or correctness path — use sorted lists. |
| D4 | The correctness runs must be **bit-exact reproducible**; the timing runs need only distributional reproducibility. |

### 4.2 The instance registry

Every instance gets a **deterministic ID** (a hash of its generation parameters). Every result
row carries it. **This is what makes the paired analysis possible**, and it must be in place
*before* the campaign runs — retrofitting it is painful.

---

## 5. The artefact package

| # | Item | Notes |
|---|---|---|
| A1 | `apex/` — the implementation | the index, the baselines, the oracle, the harness |
| A2 | `tests/` | the regression suite (**the most valuable component**) |
| A3 | `oracle/` | O1, O2, O3 and their agreement test |
| A4 | `scripts/run_all.sh` | reproduces every table and figure |
| A5 | `results/` | the **raw** JSON of every run, not just aggregates |
| A6 | `requirements.txt`, `constraints.txt` | exact pins |
| A7 | `Dockerfile` | as in §2.2 |
| A8 | `MANIFEST.sha256` | checksums of every file |
| A9 | `SEEDS.md` | every seed used |
| A10 | `PRE-REGISTRATION.md` | the dated hypothesis/metric/analysis commitment |
| A11 | `ENVIRONMENT.md` | the exact machine spec and the software versions |
| A12 | `LICENSE` + `CITATION.cff` | — |
| A13 | `REPRODUCE.md` | the step-by-step instructions, tested by someone else |

### 5.1 The checksum manifest

```bash
find . -type f -not -path './.git/*' -not -path './results/*' \
  | sort | xargs sha256sum > MANIFEST.sha256
sha256sum -c MANIFEST.sha256
```

### 5.2 The verification command in the paper

```bash
docker build -t apex:audit .
docker run --rm --network=none -v "$PWD/results:/work/results" apex:audit \
    bash -lc "pytest tests/ -v && python -m apex.fuzz --seeds 10000 --impl apex_v2"
```

**A reviewer must be able to run this one command and get zero failures.** The artefact should be
archived on a DOI-bearing repository (Zenodo, or the venue's own artefact system).

---

## 6. Reproducing the workspace's existing numbers

The workspace already contains verified results that the paper will cite. They must be
reproduced in the clean environment before they enter the manuscript.

| # | Result | Script | Expected |
|---|---|---|---|
| V1 | Theorem A.1 machine verification | `tools/verify_theorem.py` | 23 112 non-degenerate triples, **0** unsound; 2 889 degenerate, all \(s=t\) |
| V2 | The node-local CAR | `tools/verify_theorem.py` §2 | 36.4 % / 39.0 % / 26.5 % at \(n=60/120/240\) |
| V3 | The target-aware ceiling | `tools/proto_target_aware.py` | CAR = 100 %, **0** unsound |
| V4 | The joint filter vs. node-local | `tools/fixed_twohop.py` | the joint filter certifies more |

**If any of these does not reproduce, it does not go in the paper.** The audit's `06_COMPLEXITY_ANALYSIS.md`
and `02_MATHEMATICAL_VERIFICATION.md` assume V1 and V3 hold.

---

## 7. Reporting the results honestly

### 7.1 Required disclosures in the paper

| # | Disclosure |
|---|---|
| 1 | **Fuzzing is evidence, not proof.** The proof is Theorem S; the harness checks that the implementation matches it. |
| 2 | **The search space** of the fuzz campaign: the seed range, the graph size range, the label alphabet range, the operation mix. "0 violations" without this is not evidence. |
| 3 | **The exhaustive sweep's scope** (\(n\le6, k\le3\)) — a small finite class, but a real one. |
| 4 | **The machine spec**, and that the timings are relative, not absolute. |
| 5 | **Which datasets are real and which are synthetic.** |
| 6 | **The workloads where the method loses** (repeated queries; single-query groups; dense graphs). |
| 7 | **The bibliography corrections** (§0 of `07_NOVELTY_AND_LITERATURE_AUDIT.md`) — or, better, simply a correct bibliography. |
| 8 | **The defects in the first design**, and that the paper's contribution includes finding and fixing them. |

### 7.2 The wording that must NOT appear

| ✗ Never | ✔ Instead |
|---|---|
| "We exhaustively verified correctness." | "We verified soundness on all DAGs with \(n\le6\) and \(k\le3\), and on \(10^4\) randomised dynamic workloads, with zero false-negative certificates." |
| "APEX never costs more than brute force." | "APEX is beneficial on groups of at least two queries sharing a source and policy; below that threshold it costs at most a factor \(1+1/\kappa\) more." |
| "APEX provides \(O(1)\) queries." | "APEX provides \(O(1)\) certification queries whenever the relevant frontier is current, and amortised \(O(1)\) otherwise." |
| "The first partial index for path-constrained reachability." | "The first *sound* partial index for *dynamic* path-constrained reachability, to the best of our knowledge based on the literature reviewed." |
| "Zero false negatives were observed." | "Zero false negatives were observed across \(N\) randomised dynamic workloads and the exhaustive class \(n\le6,k\le3\). Fuzzing is evidence, not proof; the soundness guarantee is established by Theorem S." |

---

## 8. The complete pre-submission checklist

### 8.1 Correctness

- [ ] G1–G6 all pass in the clean environment
- [ ] The regression suite (CE-1…CE-9) is in `tests/` and passes
- [ ] The oracle agreement test passes
- [ ] The exhaustive sweep reports 0 false negatives
- [ ] The fuzz campaign reports 0 false negatives and 0 invariant violations
- [ ] `fuzz-v1` reports ≥1 violation (the demonstration)

### 8.2 Measurements

- [ ] The group-size distribution is measured on real traces
- [ ] The break-even point is measured
- [ ] All 15 scenarios are run
- [ ] The unfavourable workloads are reported
- [ ] The false-negative column is exactly 0 for `APEX-v2` and >0 for `APEX-v1` and `LANDMARK-LITE`

### 8.3 Writing

- [ ] The bibliography is corrected (no placeholder authors; real titles; real DOIs)
- [ ] The fabricated titles/authors for `actgov2026`, `vepa2026`, `progent2025`, `johnson2025useful` are corrected from the archive (A-1i)
- [ ] The two genuinely unarchived references (`ttp2025`, `budgetsubmod2025`) are verified or removed (A-1ii)
- [ ] The CSUR open challenge is quoted **verbatim** with a locator
- [ ] The landmark index's false-negative property is verified in the full text with a locator (M11)
- [ ] Every complexity claim matches `06_COMPLEXITY_ANALYSIS.md`
- [ ] The limitations section lists what the method does **not** cover

### 8.4 Artefact

- [ ] `MANIFEST.sha256` generated and verified
- [ ] The Docker build succeeds from a clean checkout
- [ ] `REPRODUCE.md` tested by a second person
- [ ] The DOI is minted
- [ ] The pre-registration is dated and archived

---

## 9. The honest summary

> **The workspace's code is safe; the host is not.** The audit's static analysis found no
> malicious content in any of the 19 Python files. The one file with network access
> (`search.py`) performs read-only GETs of public bibliographic metadata.
>
> **The correct posture is nonetheless to re-run everything in a clean, isolated environment**,
> and to re-verify the numbers the manuscript will cite. The procedure is §2, the blocking gate
> is §3, and the artefact is §5.
>
> **The most important line in §3 is G5:** the audit's central claim is that the original
> construction is unsound, and the campaign must be able to *demonstrate* that. If it cannot,
> the paper's premise is wrong, and the right thing to do is find out why — before writing
> anything.

---

*Next: `11_RESEARCH_DECISION.md` — the decision, with the evidence.*
