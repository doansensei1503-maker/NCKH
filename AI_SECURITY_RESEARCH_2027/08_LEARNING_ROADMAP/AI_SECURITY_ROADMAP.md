# AI Security Roadmap — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03
**Starting point:** "kiến thức Cybersecurity đang ở giai đoạn bắt đầu" — the student knows the
basics. The goal is to become competent in the **AI-agent security** subfield specifically, and
to be able to reason about **guarantees** rather than heuristics.

---

## 0. The shape of the learning

The literature for this project is **new** (2025–2026) and **unreviewed**. There is no textbook.
The learning must therefore be:

1. **Primary source** — the papers themselves, read in full and analysed (§2.7 of the paper).
2. **Secondary source** — the surveys and the foundational cybersecurity material, for the
   vocabulary.
3. **Practice** — build the threat model, the instrumentation, and the adversary evaluation
   yourself.

**Rule: for every security claim we make, we must be able to state the adversary.**

---

## 1. Phase A — Foundations (weeks 1–6)

### 1.1 The classical security vocabulary (weeks 1–2)

| Concept | What to learn | Why it matters here |
|---|---|---|
| **The CIA triad** | Confidentiality, integrity, availability — and which one we are protecting | We protect **confidentiality** (untrusted influence reaching a privileged sink) |
| **Trust boundaries and the TCB** | Where untrusted data stops and trusted computation begins | **Mandatory condition M8** — the trusted computing base of the instrumentation |
| **Attack surface** | The set of points where untrusted input enters | The tool inputs, the memory, the retrieved documents |
| **Threat model** | Adversary capability + asset + security property | The whole of §3.5 of the paper |
| **Attack trees / STRIDE** | Structured threat enumeration | Our threat-model section's skeleton |
| **Confidentiality / integrity / availability** | — | — |
| **Side channels** | Timing, cache, power, and the fact that a data-flow model does **not** cover them | **Scope limit L8** |

**Deliverable:** `notes/security_foundations.md` — a 3-page summary in your own words, plus a
diagram of a generic agent's trust boundaries.

### 1.2 Information-flow control — the core (weeks 1–6, then continuously)

This is the intellectual home of the project. Learn it properly.

| # | Topic | Level | Deliverable |
|---|---|---|---|
| IFC1 | **The taint metaphor: sources, sinks, sanitizers, propagators** | L1 | A worked example on a toy agent trace |
| IFC2 | **The confidentiality lattice \(L \sqsubseteq H\)**; the meet and join | L2 | Prove the lattice properties |
| IFC3 | **The taint-mode lattice**; the equivalence of "taint levels" with "a set of labels" | L2 | **This is our \(\Psi\)** — write the correspondence explicitly |
| IFC4 | **Datalog-based taint analysis** (Sagiv–Pistoia–Yorsh) | L2 | The formal ancestor of PCAS |
| IFC5 | **Explicit flows vs implicit flows**; why our model is explicit-only | L2 | **Scope limit L8** |
| IFC6 | **Declassification**; the "what does not kill you makes you stronger" family | L2 | `notes/ifc_relationship.md` |
| IFC7 | **Label creep**; why structural IFC cannot prevent it | L2 | The limits-of-IFC paper |
| IFC8 | **Noninterference and its undecidability** | L2 | **The framing of §3.6 of the paper** |
| IFC9 | **Hybrid and kill-point analysis** | L1 | The static-analysis baseline; the nearest prior idea |
| IFC10 | **Point-to-point vs flow-insensitive vs flow-sensitive** | L2 | Why our model is flow-sensitive and path-sensitive |

**The single most important exercise (week 4):** take a 10-event agent trace, assign labels,
compute the taint propagation by hand, and find the **exact point** where the analysis becomes
expensive (i.e. where a full traversal is needed). **That point is what our index is for.**

### 1.3 The agent-specific security literature (weeks 1–6, then the whole Phase 3)

Read in this order, because each motivates the next:

| Order | Work | Access | Why this order |
|---|---|---|---|
| 1 | **CaMeL** (arXiv 2503.18813) | FULL | Teaches the *problem*: what does it mean to control an agent's data flows? |
| 2 | **Fides** (arXiv 2505.23643) | FULL | Teaches the *sound but imprecise* solution |
| 3 | **NeuroTaint** (arXiv 2604.23374) | FULL | Teaches the *precise but heuristic* solution — **and our motivation** |
| 4 | **PACE** (arXiv 2610.01349) | FULL | Teaches the *provenance graph* and the append-only property |
| 5 | **TTP** (Zenodo 10.5281/zenodo.20793383) | META | Teaches the *cross-session* problem and its failure mode |
| 6 | **PCAS** (arXiv 2602.16708) | FULL | Teaches the *declarative* approach |
| 7 | **Limits of IFC** (arXiv 2611.10395) | FULL | Teaches the *limits* |
| 8 | ActGov / VEPA / Progent / AgentArmor / AgentGuard / VeriGuard | FULL | The surrounding landscape; the reason Candidate E is rejected |

**For each, write a one-page note with the template:**
1. What problem does it solve? 2. What is the mechanism? 3. What is the guarantee — sound,
   heuristic, or none? 4. What is the cost model? 5. What would a reviewer say is missing?
6. **What would our index change in this system?**

**Question 6 is the most valuable.** It is the direct path to the paper's contribution statement.

### 1.4 The prompt-injection landscape (weeks 3–5) — context, not the core

| # | Topic | Note |
|---|---|---|
| PI1 | Direct vs. indirect prompt injection | **Scope limit L7.3**: an injection carried in a tool result is labelled `tool_out` — a *semantically disguised* flow |
| PI2 | Payload classes: instructions, data, encoded data, multi-modal | **Scope limit L7.3** |
| PI3 | Tool-output injection | The main vector; the `read_doc` label |
| PI4 | Memory poisoning | The `mem_write` / `mem_read` labels |
| PI5 | Exfiltration patterns | The sink side |
| PI6 | The relationship between injection and taint | **The conceptual bridge** for §3.6: *injection is a semantic problem; taint is a structural one; our certificate is structural.* |
| PI7 | Why an LLM judge is used (and why it is unreliable) | **Our motivation for a formal certificate** |

**Deliverable:** `notes/agent_threats.md` — a taxonomy with a worked example per class, and an
explicit statement of which classes our method addresses and which it does not.

---

## 2. Phase B — The security engineering we actually build (weeks 6–36)

### 2.1 The instrumentation (weeks 6–10, 28, 33–34)

**The most valuable practical skill in this project.** We need to produce a **trustworthy
provenance graph** from a running agent.

| # | Skill | Detail |
|---|---|---|
| I1 | **Hooking a tool-call layer** | Wrap the tool-execution function; record the arguments, the result, the timing |
| I2 | **Data-dependency tracking at the API boundary** | Which prior result was passed into which call? (The conservative over-approximating rule R-INF) |
| I3 | **Memory instrumentation** | Intercept the read/write of the agent's persistent store |
| I4 | **Context assembly tracing** | Record what went into each LLM prompt — the highest-value causal edge set |
| I5 | **Label assignment** | Map the instrumented events onto our label alphabet (`read_doc`, `read_msg`, `mem_read`, …) |
| I6 | **A tamper-aware design** | Record enough to detect that the instrumentation was bypassed — the residual risk in §3.5 |
| I7 | **The canonical graph format** | The JSON schema in `DATASET_PLAN.md` §4.1 — the tool-agnostic interchange format |

**Deliverable:** an instrumented agent producing the first provenance graphs; the
`extract_provenance.py` script; the label-diversity report.

### 2.2 The monitor (weeks 27–28, 34)

| # | Skill | Detail |
|---|---|---|
| M1 | The **monitor loop**: hook the sink, decide, act | The skip condition's integration point |
| M2 | **The semantic-dominance check** | Verifying that the certificate's absence implies the replaced analysis would also have reported absence |
| M3 | **The confusion-matrix instrumentation** | Missed flows (**must be 0**) and false alarms, with and without APEX |
| M4 | **The adversarial episode design** | Benign vs. adversarial; the poisoned-document episode; the near-miss episode |
| M5 | **Cost accounting** | The LLM-call count, the wall-clock, the token count |

### 2.3 The adversary (weeks 23, 34, 38)

**Our own adversarial evaluation, at the level our threat model permits.** Note: we test **our
own** system in a sandbox we own — this is authorised testing of our own prototype, and no
external system is targeted.

| # | Adversary capability | Test |
|---|---|---|
| A1 | Controls the content of retrieved documents | The poisoned-document episode; does the monitor still fire? |
| A2 | Controls the content of inbound messages | The message-carrying episode |
| A3 | Influences the tool-call ordering | Does the order change the certified-absence rate? (It changes the graph, not the guarantee — the experiment shows it.) |
| A4 | Tries to make the source *look* internal | Does the labelling resist it? (Only if the labelling is in the TCB — the honest answer is "no", which is why the TCB matters.) |
| A5 | Tries to trigger a false certificate | **The fuzzing campaign** — a random/adversarial search for a case where APEX certifies an absence that does not hold. **0 found.** |

---

## 3. Phase C — Learning *how to do* security research (weeks 3, 16, 31, 44)

This is the meta-skill, and it is what turns the project into a research career rather than a
one-off paper.

| # | Skill | How it is practised |
|---|---|---|
| S1 | **Reading a paper critically** | The proof-reading protocol in `MATHEMATICS_ROADMAP.md` §8.2; the 30-field literature matrix |
| S2 | **Writing a threat model** | Our own; then criticised by the Red-Team review |
| S3 | **Red-Team review** | We run it on ourselves **before** submission (`09_PEER_REVIEW/`) |
| S4 | **Reproducibility as a security property** | The artefact; the fuzzing harness; the independent oracle |
| S5 | **Knowing the limits of the guarantee** | The eight scope limits; the non-addressed threats |
| S6 | **Distinguishing a guarantee from an evaluation** | Every claim in the paper is tagged *proved*, *measured*, or *target* |
| S7 | **Ethics and responsible disclosure** | We test only our own sandboxed systems; no external targeting; the licences are recorded |
| S8 | **Academic English in the security register** | The 2 h/week practice block; the abstract rewritten every 2 weeks |

### 3.1 The security-literature-reading template (to be used for every paper)

```markdown
## <Paper> (<Year>)
- **Venue / status / access level:** …
- **Problem:** …
- **Mechanism:** …
- **Guarantee:** sound / sound-but-conservative / heuristic / none / statistical
- **Cost model:** …
- **Measurement:** … (and note if it is second-hand)
- **Assumptions:** …
- **What the authors acknowledge as limitations:** …
- **My inferences (marked as such):** …
- **What it would take to beat it:** …
- **What our index would change in it:** …
- **Would I accept this paper? Which decision would I make?** …
```

**The last question is the one that matters most and the one students skip.** Answering it
honestly is what makes you a reviewer rather than a reader.

---

## 4. The security vocabulary we will use consistently

| Term | Our precise meaning | Do **not** confuse with |
|---|---|---|
| **Certified absence** | A `FALSE` answer that is accompanied by a *proof* (the certificate) that no \(\Psi\)-admissible path exists | "No path found" (which is just an observation) |
| **Sound index** | Every negative answer is a true negative | "No false positives" (a different property) |
| **Complete index** | Every query is answered exactly (both directions) | "Sound" |
| **Partial index** | May answer `UNKNOWN` | "Unsound" |
| **Unsound index** | May answer `FALSE` incorrectly | "Partial" |
| **Provenance graph** | The DAG of causal dependencies among agent events, with edge labels | "The context window" |
| **Policy-relevant flow** | A path from an untrusted source to a privileged sink whose label set is contained in \(\Psi\) | "Taint" (which is usually an over-approximation) |
| **Skip condition** | A condition under which an expensive analysis may be omitted | "Cost heuristic" |
| **Provable skip** | A skip condition with a proof of sufficiency | "Heuristic skip" |
| **The trusted computing base** | The instrumentation that produces the provenance graph and assigns the labels | "The agent" |

**This table is itself a deliverable** — it goes into the paper as a terminology section, because
the whole contribution is a distinction, and the distinction must be unambiguous.

---

## 5. The AI-security knowledge matrix (what we must know by week 52)

| Area | Mastery required | Evidence of mastery |
|---|---|---|
| **Agent architecture** | Can explain the agent loop, tool use, memory, and context assembly; can instrument one | The instrumented agent |
| **Information-flow control** | Can state the taint lattice, declassification, and the undecidability of noninterference | `notes/ifc_relationship.md`; §3.6 of the paper |
| **Data-flow analysis** | Knows the static-analysis lineage (kill points, hybrid analysis) and can position our work against it | The related-work section |
| **Provenance and lineage** | Understands the DCPG, the evidence graph, and the dependency DAG | The contrast table |
| **Adversarial ML** | Knows the certified-robustness lesson (a formal guarantee ≠ a security guarantee) | The scope limits |
| **Runtime monitoring** | Knows the statistical-guarantee approach (RoMA) and can contrast it with a deterministic soundness discipline | The related-work section |
| **Threat modelling** | Can write a TCB, an adversary model, and an end-to-end property | §3.5 of the paper |
| **Prompt injection** | Can classify the main payload classes and state which are structural and which are semantic | `notes/agent_threats.md` |
| **Security evaluation** | Can design benign and adversarial episodes and measure missed flows and false alarms | The evaluation |
| **Responsible practice** | Only tests its own systems; records licences; discloses AI assistance | The artefact |

---

## 6. What NOT to learn in this project (a discipline, not a gap)

| Not now | Why |
|---|---|
| Adversarial training, evasion attacks against our index | We are not defending against index attacks; the threat model is explicit about it |
| Formal verification of LLM agents (Fides, CaMeL-style proofs) | That is Candidate C-3's territory; we are the *index* layer |
| Model extraction, membership inference, poisoning defences | Off-topic for a reachability-indexing paper |
| The full taint-mode lattice theory | Deferred (OP-5) — a future paper |
| Multi-agent protocol security | Deferred (OP-9) — a future paper |
| Cryptographic protocol analysis | Not needed |

**Saying no to these is a research skill.** A 52-week solo project fails by scope expansion, not
by insufficient effort.

---

## 7. The learning milestones with their evidence

| Week | Milestone | The evidence |
|---|---|---|
| 2 | The classical IFC vocabulary | `notes/security_foundations.md` |
| 4 | The taint propagation by hand on a toy trace | The worked example in the notes |
| 6 | The agent-threat taxonomy | `notes/agent_threats.md` |
| 12 | The 11-system landscape and the contrast table | The table in `07_PUBLICATION/` |
| 14 | The IFC-lattice relationship and the declassification limit | `notes/ifc_relationship.md` |
| 23 | The full threat model with the TCB | `notes/security_model.md` |
| 24 | The semantic-dominance assumption, formally stated | The security model |
| 28 | The monitor integrated and the missed-flow counter at zero | The harness output |
| 34 | The instrumented agent producing real provenance graphs | The trace corpus |
| 38 | The adversarial evaluation, benign vs. adversarial | The results |
| 46 | The complete security section of the paper | §3.5, §7.3 |

---

## 8. The five security claims we will make — and their proof obligations

| # | Claim | Proof obligation | Status |
|---|---|---|---|
| 1 | The index's negative answers are **true** | Theorem A.1/A.3 + machine verification | ✔ **Done** |
| 2 | The monitor **never skips** an analysis that would have fired | Theorem 6.3 + the semantic-dominance assumption | ○ **Pending (M9)** |
| 3 | The monitor's **accuracy is unchanged** by the certificate | The construction argument + the confusion matrix | ○ **Pending (M9)** |
| 4 | The index is **robust to adversarial graph structure** | The universality of the soundness proof + the conservative merge criterion | ○ **Pending (M1, M5)** |
| 5 | The method **does not solve** label creep, semantic disguise, or side channels | The scope limits, stated explicitly | ✔ **Done** (§7.3) |

**Claim 5 is the most important one for a security reviewer.** A paper that says what it does
*not* protect against is trusted more than a paper that claims everything.
