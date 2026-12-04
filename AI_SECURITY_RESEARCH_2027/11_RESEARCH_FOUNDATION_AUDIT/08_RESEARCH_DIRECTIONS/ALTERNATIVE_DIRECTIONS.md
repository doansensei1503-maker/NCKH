# ALTERNATIVE DIRECTIONS — Phase 13

**Purpose.** If the primary direction (D-A → D-B/D-C, per
`RECOMMENDED_DIRECTION.md`) fails one of its kill criteria, this document says
what to do instead — with the same honesty about strengths and weaknesses.

The alternatives are grouped by **why** the primary failed, because the reason
determines the correct substitute.

---

## Group 1 — The indexing gap turned out to be closed
*Trigger: kill criterion **K1** (TODS 2021 or ICDE 2023 already provides a
partial, dynamic, label-constrained index with sound negatives).*

### Alt-1a — D-C: Impossibility-boundary characterisation (recommended)

**Title.** *Impossibility Boundary for Sound-Negative Partial
Label-Constrained Reachability Indexes*

**Why this and not something else.** If a positive result already exists, then
the remaining question is exactly *how far the positive result can be pushed*
and *what it costs*. The K1 reading will have told you what the known result
assumes; the natural paper is its boundary. The CSUR 2025 survey's own §5.1
wording ("remains an open challenge") supports the view that the *boundary* is
under-characterised even if the existence is not.

**Strengths.**
- Turns a negative reading into a positive contribution.
- Lower-bound / characterisation papers are well suited to a single author:
  the work is analysis, not engineering, and the artefact requirement is small.
- The D-D harness (differential certification) is a natural experimental
  component: it can *empirically* locate the boundary where partial sound
  indexes fail to be sound at scale.
- Publishable at ACM TODS, ICALP, ESA; a tight result could reach STOC/ICALP.

**Weaknesses.**
- Tight lower bounds are hard. A weak bound is not publishable at a top venue.
- Requires comfort with adversary/workload modelling — a genuine learning
  investment that is *not* on the current prerequisite list.

**Estimated feasibility.** Moderate. Riskiest in the proof technique, safest in
the schedule.

### Alt-1b — D-B narrowed: general path constraints (D-G)

**Title.** *Reachability Indexes for General Regular Path Constraints*

**Why.** CSUR §5.2 states this is open, and no existing index supports general
constraints. If the specific dynamic+sound+labels gap is closed, the broader
constraint-language gap is wider still.

**Weaknesses.** Automata-heavy; long-standing open problem that many capable
researchers have failed at; zero security content; high risk of
non-completion. **Not recommended for a 52-week solo project.** Retain as a
"future work" citation.

### Alt-1c — D-B shifted: concurrency / parallelism (D-I)

**Weaknesses.** Engineering-heavy, low novelty, needs GPU hardware.
**Not recommended.** CSUR §5.4 is a legitimate open direction for a *team* with
systems expertise.

---

## Group 2 — The security premise turned out to be false
*Trigger: kill criterion **K2** (TTP establishes that certified absence is
unattainable for agents across sessions).*

### Alt-2a — D-B: pure graph-algorithms framing (recommended)

**Title.** *Partial Label-Constrained Reachability Indexing with Certified
Negatives on Dynamic Graphs*

**Why this works.** The negative result from TTP becomes a *motivating*
observation in the introduction rather than a defeat: *"certified absence is
unattainable at the semantic level for cross-session agent flows; here is the
indexing layer that makes it attainable at the graph level, and here is the
boundary."* The contribution survives intact, and the paper gains an honest,
well-cited motivating negative result.

**Strengths.**
- Removes the dataset requirement entirely (synthetic labelled DAGs suffice,
  and the baselines all use standard graph benchmarks).
- Removes the security-reviewer dependency; the venue becomes PVLDB/TODS,
  where the evaluation bar is the baselines' own benchmarks.
- Keeps the entire technical core.

**Weaknesses.**
- Loses the applied motivation; a reviewer will ask "so what?" — the answer
  must be that the index is the missing building block for any sound-negative
  monitor, whoever builds it.
- The paper must be honest that the agent instantiation is future work.

**Estimated feasibility.** **Good.** This is the lowest-risk full-version.

### Alt-2b — D-D alone: the certification harness as the paper

**Title.** *Differential Certification of Agent Runtime Monitors: A Reference
Semantics and an Open Harness*

**Why.** TTP's negative result motivates precisely this: the community cannot
trust runtime monitors, and the reason is that there is no oracle. A harness
that *certifies or refutes* monitor soundness is directly useful, and TTP
becomes the motivating citation rather than a threat.

**Strengths.**
- Highest feasibility of everything on this list.
- Directly addresses a gap the audit confirmed is real (GAP-06, GAP-07).
- The artefact is reusable and citable — a form of lasting contribution.

**Weaknesses.**
- Low novelty in isolation (scored 2/5). Best as a workshop paper, an artefact
  paper, or a tool section within Alt-2a.

**Estimated feasibility.** **High.**

### Alt-2c — D-E: security-only, pivoted to the negative result

**Title.** *Certified Absence Is Not Achievable for Cross-Session Agent Flows:
A Negative Result and Its Implications*

**Why.** If TTP's result is strong and generalisable, a careful, rigorous
reproduction and generalisation of it is itself a contribution — negative
results in security are valuable, because the field currently lacks them.

**Weaknesses.**
- Requires TTP's result to be *correct and general*, not just a
  single-system observation. The audit has not verified this.
- A replication paper is hard to place.

**Estimated feasibility.** Low-to-moderate. **Only if** TTP's result is
surprisingly strong and general.

---

## Group 3 — The soundness property turned out to be unachievable in practice
*Trigger: kill criterion **K3** (the fuzz harness finds violations that cannot
be fixed).*

### Alt-3a — D-C via empirical characterisation (recommended)

**Title.** *When Does a Partial Reachability Index Certify Negatives? An
Empirical Characterisation on Dynamic Labelled Graphs*

**Why.** The harness is already built (it is unconditional work). Extend it into
a characterisation: measure, over a parameterised family of dynamic labelled
DAGs and policies, *where* the sound-partial property breaks. The finding
"the sound-partial regime is non-empty but narrow, and here is its boundary" is
a genuine contribution, and it directly explains why the prior art chose
different trade-offs (GRAIL chose false negatives; DLCR chose completeness;
Landmark chose false positives).

**Strengths.**
- The harness — the expensive part — is already built.
- Explains prior art rather than competing with it. This is a *very* good
  position for a single author: reviewers trust explanatory papers.
- Uses synthetic labelled DAGs only → no dataset dependency.

**Weaknesses.**
- Empirical characterisation papers need careful experimental design to be
  trusted (parameter sweeps, statistical treatment, reproducibility artefacts).
- Needs the strongest experimental-effort commitment of any option.

**Estimated feasibility.** Moderate-to-good.

---

## Group 4 — The dataset gap proved insurmountable
*Trigger: kill criterion **K5** (no labelled dataset, and synthetic evaluation
judged insufficient).*

### Alt-4a — D-F + D-D: benchmark and measurement paper

**Title.** *A Reference Semantics and Benchmark for Agent Provenance Reasoning*

**Strengths.** Directly fills a confirmed gap; the dataset is the contribution;
feasible without the risky indexing work.

**Weaknesses.** A single-author benchmark faces adoption problems; it is
unlikely to be the paper the author is remembered for; NeurIPS D&B has a low
acceptance rate.

**Estimated feasibility.** Moderate.

### Alt-4b — D-B on standard graph benchmarks only

**Title.** As Alt-2a, but with the evaluation confined to the standard graph
benchmark family that DLCR / SEA 2025 / Landmark all use.

**Weaknesses.** None beyond Alt-2a's; in fact this is the *normal* situation for
an indexing paper, not a compromise.

**Estimated feasibility.** **Good.** Recommended.

---

## Group 5 — Nothing worked
*Trigger: K1–K5 all fail, or the author concludes the topic is unsuitable.*

### Alt-5a — D-D + D-F as a standalone tooling contribution

Ship the reference semantics, the differential harness, the synthetic labelled
DAG generator (published), and the benchmark. This is a modest but honest
artefact contribution. It also has long-tail value: a published generator and
harness are cited for years.

### Alt-5b — NO-GO, and what to do instead

A NO-GO is a legitimate and often correct outcome of a 52-week commitment
before the work starts. If the author reaches this point, the honest options
are:

1. **Pivot the topic entirely** to one of the excluded directions that suits
   their strengths (D-I parallel construction, if they have systems expertise;
   D-J GDBMS integration, if they prefer engineering).
2. **Switch to a different project** entirely. The 52-week horizon is long
   enough that a wrong commitment is very costly.
3. **Do the work anyway** as an engineering deliverable, understanding it will
   not be a top-tier paper.

**The audit's position.** NO-GO should be a *real* option, not a formality. The
evidence gathered here is sufficient to make an informed choice in Weeks 1–4,
which is precisely why the recommendation is CONDITIONAL GO rather than an
unconditional endorsement.

---

## Cross-cutting: what survives *every* failure

Three assets survive regardless of which branch is taken:

| Asset | Value | Effort |
|---|---|---|
| **D-D: differential certification harness + reference semantics** | Closes GAP-07, publishes as an artefact, is the empirical backbone of Alt-3a and Alt-2b | 8 weeks |
| **The 900-paper screened corpus + PRISMA trail** | A citable systematic mapping of the reachability-indexing landscape; useful for a survey paper or a positioned related-work section | already done |
| **The published synthetic labelled-DAG generator** | Required by every branch; reusable, citable | 2 weeks |

None of the three depends on the indexing gap being open. **These are the
project's floor, and they should be scheduled first.**

---

## Decision table

| Which kill criterion failed? | Go to | Feasibility | Primary venue |
|---|---|---|---|
| K1 (gap closed) | Alt-1a (D-C characterisation) | Moderate | TODS, ICALP, ESA |
| K2 (security premise false) | Alt-2a (D-B pure graph) + D-D | **Good** | PVLDB, TODS, ICDE |
| K3 (soundness unachievable) | Alt-3a (D-C empirical) | Moderate-to-good | ICSE, TOSEM, TODS |
| K4 (degenerates to complete) | Alt-1a (D-C characterisation) | Moderate | TODS, ICALP |
| K5 (no dataset) | Alt-4b (D-B on standard benchmarks) | **Good** | PVLDB, TODS, ICDE |
| Several / all | Alt-5a (tooling) or honest NO-GO | High / — | Workshop, artefact |
| None | **D-A: full SARC/APEX** | Moderate | IEEE S&P / USENIX Security |

---

## The honest summary

The primary direction is the best of the twelve on every weighting tested — but
by a margin of 0.4%, which is noise. **The real finding of this audit is not
"direction X is best"; it is that the project has four genuinely different
outcomes available, and the decision between them costs about eight hours of
reading.**

That is a good position to be in at Week 0. It would have been a bad position to
be in at Week 26.
