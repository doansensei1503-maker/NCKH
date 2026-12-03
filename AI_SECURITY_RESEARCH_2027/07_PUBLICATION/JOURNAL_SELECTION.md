# Journal Selection — SARC / APEX

**Version:** 1.0 · **Date:** 2026-12-03

---

## 0. VERIFICATION DISCLAIMER — read this first

> **Scopus and Web of Science were NOT accessible from this environment.** There is no
> institutional subscription available here, and the APIs for Semantic Scholar (HTTP 429), DBLP
> (Anubis challenge) and OpenAlex (HTTP 403) were blocked.
>
> **Therefore every quartile, CiteScore and JCR figure in this document is marked with an
> explicit verification status.** Where a figure comes from a **secondary source** (e.g. a
> journal's own "Q2" marketing claim, or a well-known but unverified ranking), it is marked
> **[UNVERIFIED]**. Where a figure was verified through a **retrieved primary document** (e.g. a
> publisher page archived in `_tools/papers/`), it is marked **[VERIFIED-FULLTEXT]**.
>
> **No claim in this document asserts a quartile that has not been checked against a named
> source and year.** §7 lists the exact steps the author must execute to finalise the choice
> before submission.

---

## 1. What kind of paper this is — and what that implies

Our contribution is **simultaneously**:
* an **algorithmic** contribution (a new index construction with proved soundness and a proved
  amortised bound),
* a **security** contribution (a provable skip condition for an AI-agent runtime monitor),
* and an **empirical** contribution (a benchmark, a fuzzing protocol, a measured CAR).

**This means the venue choice is a genuine trade-off, not a formality:**

| If the theory lands (M2 satisfied with the restricted theorem) | If the theory does not land (Pivot 2) |
|---|---|
| → **database / indexing / algorithms** venues are attractive | → **security systems / applied** venues are the right home |
| → reviewers want query-time and space claims | → reviewers want the security model and the end-to-end evaluation |

**Recommendation: aim for a venue that accepts both an algorithm and a security evaluation.**
The list below is ordered accordingly.

---

## 2. The shortlist

### Tier 1 — Primary target

#### ★ PRIMARY: *Journal of Information Security and Applications* (JISA)

| Field | Value | Status |
|---|---|---|
| Publisher | Elsevier | — |
| ISSN | 0956-4776 (print) / 1873-4818 (electronic) | **[VERIFIED-FULLTEXT]** (publisher scope page archived) |
| Aims and scope | Information security *applications*: design, implementation and evaluation of security mechanisms and systems | **[VERIFIED-FULLTEXT]** |
| Scopus indexed | Yes | **[UNVERIFIED]** — requires Scopus access |
| Web of Science | Yes (SCIE) | **[UNVERIFIED]** — requires WoS access |
| CiteScore / SJR / JCR quartile | — | **[UNVERIFIED]** — see §7 |
| Open access | Hybrid (subscription + optional OA) | **[UNVERIFIED]** |
| APC | Not quoted here — **must be checked on the publisher's "open access" page before submission** | — |
| Recent similar articles | Agent-security and LLM-security evaluations appear regularly | **[UNVERIFIED]** — not searched in this environment |
| **Fit for us** | **High.** Publishes applied security *mechanisms with evaluation*. Our paper is exactly that: a mechanism (a certified-absence index), a security model, an evaluation. Does not demand a Q1-level theory contribution. | — |
| **Risk** | A reviewer may ask "where is the security *evaluation* against a realistic attack?" → mitigate with the adversarial episodes (E9/E10) and the missed-flow-count metric | — |

#### ★ BACKUP 1: *International Journal of Information Security* (IJIS)

| Field | Value | Status |
|---|---|---|
| Publisher | Springer | — |
| ISSN | 1612-8856 / 1433-4758 | **[UNVERIFIED]** |
| Aims and scope | Information security — a blend of theory and application | **[UNVERIFIED]** |
| **Fit for us** | **High.** Its scope explicitly welcomes work at the intersection of theory and application, which is our exact profile. | — |
| **Why backup 1** | It is the natural fallback if JISA's reviewers push for a stronger formal component and our restricted theorem lands. | — |

#### ★ BACKUP 2: *Peer-to-Peer Networking and Applications*

| Field | Value | Status |
|---|---|---|
| Publisher | Springer | — |
| ISSN | 1933-1582 / 1933-1612 | **[UNVERIFIED]** |
| Aims and scope | Distributed systems, P2P networking, and their security; includes graph/indexing techniques applied to distributed and P2P security | **[UNVERIFIED]** |
| **Fit for us** | **Medium–high**, because our provenance graph in a multi-agent system is a distributed-systems object and the append-only model is a distributed-systems assumption. | — |
| **Risk** | A reviewer may find the single-agent focus narrow for a P2P venue → the multi-agent extension (OP-9) would help, but it is future work. | — |

---

### Tier 2 — Strong alternatives (different emphases)

#### A-1: *Computers & Security* (Elsevier)

| Field | Value | Status |
|---|---|---|
| Publisher | Elsevier | — |
| ISSN | 0167-4048 | **[VERIFIED-FULLTEXT]** — the journal appears **5 times in our verified literature pool** as a `venue` for security papers, confirming it is an active security venue |
| **Fit for us** | **High** for the applied/empirical version (Pivot 2). | — |
| **Why it appears in the pool** | 5 retrieved security papers were published there — evidence that AI-agent security work reaches this venue | — |
| **Risk** | Higher bar; a purely empirical contribution without the theorem is unlikely to suffice. | — |

#### A-2: *Theoretical Computer Science* (Elsevier)

| Field | Value | Status |
|---|---|---|
| Publisher | Elsevier | — |
| ISSN | 0304-0208 | **[UNVERIFIED]** |
| **Fit for us** | **Only if** the restricted trade-off theorem (M2/Fallback F2) lands **and** the paper is reframed as a pure theory paper on partial reachability indexing. | — |
| **Reality check** | Our contribution is **not** a pure-TCS paper: the security instantiation is central to the story, and a TCS venue would discard it. **Not recommended as the primary target.** | — |
| **When to use it** | If M2 fails *and* the algorithmic core is judged strong enough, a short companion theory paper on the restricted trade-off theorem would fit here. | — |

#### A-3: *Information Processing Letters* (Elsevier)

| Field | Value | Status |
|---|---|---|
| ISSN | 0020-0190 | **[UNVERIFIED]** |
| **Fit for us** | **Low for the full paper; good for a short note.** Our soundness theorem + the \(s=t\) degeneracy + the amortised bound would fit a 5-page IPL note. | — |
| **Use** | As a *companion* publication to raise visibility, or as a fallback if the full paper is rejected. | — |

#### A-4: *Information and Computation* (Elsevier)

| Field | Value | Status |
|---|---|---|
| ISSN | 0890-0607 | **[UNVERIFIED]** |
| **Fit for us** | Medium — publishes formal-methods contributions on information systems. Our paper's formal core would fit. | — |
| **Appears in the pool** | 3 records — an active venue in our field's neighbourhood. | — |

#### A-5: *Frontiers of Computer Science*

| Field | Value | Status |
|---|---|---|
| ISSN | 2095-2224 / 2095-2232 | **[UNVERIFIED]** |
| **Fit for us** | Medium–high. Broad CS scope with an algorithms section; the security instantiation would be an application section. | — |
| **Appears in the pool** | 2 records. | — |
| **Advantage** | Fast turnaround relative to the Elsevier/Springer security titles — relevant for the 52-week timeline. | — |

#### A-6: *Cluster Computing* (Springer)

| Field | Value | Status |
|---|---|---|
| ISSN | 1386-7857 | **[UNVERIFIED]** |
| **Fit for us** | Medium. Publishes distributed-systems and security work; our system-level evaluation fits if the multi-agent angle is emphasised. | — |

#### A-7: *Connection Science* / *Network Science* — **Not recommended**

They are network-science venues with a modelling orientation, and our work is an
algorithms-and-security contribution. **Listed only to record that they were considered and
rejected on scope.**

---

### Tier 3 — Conference option (recommended in parallel)

> **A conference paper is not a fallback — it is part of the plan.** §XX of the mandate asks for
> a career portfolio; a published conference paper is visible earlier than a journal article and
> it is the standard way to test the contribution against a live audience.

**Recommended candidates (in order):**

| # | Venue | Why | Fit |
|---|---|---|---|
| 1 | **ACM CCS** (Conference on Computer and Communications Security) | The flagship AI-agent-security venue; a *workshop* paper is a realistic target | **High** |
| 2 | **NDSS** | Strong security venue; a workshop (e.g. *SoK*, *AIsec*) is a realistic first target | **High** |
| 3 | **IEEE S&P** | Same as above | High but very selective |
| 4 | **USENIX Security** | Same | High but very selective |
| 5 | **AAAI / IJCAI** (workshops, e.g. *AI for Good*, *Agent Security*) | Accepts the applied framing; a workshop paper is realistic | **High** |
| 6 | **WSDM / SIGIR** | The provenance graph is a graph; the indexing angle fits the graph-community audience | Medium |
| 7 | **ICDE / VLDB / SIGMOD** (short papers, demos, or the *GraphSys*/industry tracks) | The indexing contribution fits | Medium–high |
| 8 | **SEACS / ITCC / IEEE CCIS** | The *International Conference on Cyber Security and Intelligent Systems* family — a realistic venue for a solo author | **High (realism)** |

**Recommendation:** submit a **workshop paper** (CCSW/NDSS-workshop/IEEE-CCIS family) around
**week 40**, collect the feedback, then submit the extended journal version. **This de-risks the
52-week schedule** by getting an earlier, smaller acceptance on the board.

---

## 3. Fit analysis of the shortlist

| Criterion | JISA | IJIS | P2PN&A | Comput.&Sec. | FCS | TCS | IPL |
|---|---|---|---|---|---|---|---|
| Accepts an **algorithm + proof** | ✔ | ✔ | ✔ | ✔ | ✔ | ✔✔ | ✔✔ |
| Accepts an **applied security evaluation** | ✔✔ | ✔ | ✔ | ✔✔ | ✔ | ✘ | ✘ |
| Accepts **AI-agent security** specifically | ✔ | ✔ | ~ | ✔ | ~ | ✘ | ✘ |
| Tolerates a **partial** theory contribution | ✔ | ✔ | ✔ | ~ | ✔ | ✘ | ✔ |
| Realistic for a **single author** | ✔ | ✔ | ✔ | ~ | ✔ | ✘ | ✔✔ |
| **Fits our actual paper** (Pivot 1 or 2) | ✔✔ | ✔✔ | ✔ | ✔ | ✔ | ~ | ~ |

**Winner on fit: JISA**, with **IJIS** as the immediate backup. Both accept the paper we will
actually write — with or without the restricted trade-off theorem — which is exactly the
robustness the editor's decision demands.

---

## 4. Costs — what the author must budget

| Item | Estimate | Note |
|---|---|---|
| **APC (hybrid OA)** | Typically **USD 1 000–2 500** for Elsevier/Springer security titles | **[UNVERIFIED]** — must be checked per-journal. **Do not assume**; the "open access" page of each journal gives the exact figure. |
| **APC (fully OA alternatives)** | Varies widely | Not recommended given the budget |
| **Subscription** | 0 (hybrid) | — |
| **Colour figures** | Usually free in hybrid | — |
| **Page charges** | Usually none beyond the APC in hybrid | — |
| **Language editing** | 0–500 USD if requested | Not required |
| **Pre-submission check** | 0–200 USD | Optional |
| **Conference workshop** | Often 0–300 USD | Many CCS/NDSS workshops are free or low-cost |
| **Total realistic budget** | **0–2 500 USD** | Plus compute: 0 (personal PC suffices) |
| **Compute budget** | **0 USD** | The whole project runs on one Windows PC with Python 3.13; the largest experiments are graph algorithms at \(n\le10^6\), well within RAM |

**Honest note on the APC.** The mandate says not to use paid APIs or send data to external
services without permission; the APC is a *publication* cost, not a tool cost, and is a decision
for the author. **The hybrid route typically has a fee-free "subscription route"** (the article
is published but not OA), which is the recommended option given the budget.

---

## 5. Author-guideline checks (the ones that actually cause desk rejections)

| Requirement | Status for us |
|---|---|
| **Anonymised submission** (double-blind) | JISA/IJIS: typically **single-blind** (author names present) — but check. A double-blind submission is fine for us since our artefacts are anonymous or can be withheld until acceptance. |
| **Length limits** | Typical: 8 000–12 000 words for a research article. Our planned 9 sections with 8–10 figures fit. |
| **Structured abstract + keywords** | We need: *Abstract, Keywords, 1 Introduction, 2 Related Work, 3 Problem Formulation, 4 Method, 5 Theoretical Analysis, 6 Evaluation, 7 Discussion & Limitations, 8 Conclusion + References + Appendices*. |
| **Data-availability / code-availability statement** | **Required by several Elsevier/Springer venues** in the form *"Data will be made available on request"*. **We should state the public-artefact DOI instead** — stronger and free. |
| **Declaration of competing interest** | Required. We have none — state it. |
| **Funding statement** | If none: state "This research received no external funding." |
| **Author contributions (CRediT)** | Required by Elsevier. Single author → "Conceptualization, Methodology, Software, Validation, Formal analysis, Investigation, Writing – original draft, Writing – review & editing." |
| **Generative-AI policy** | **Increasingly mandatory.** Elsevier and Springer both require disclosure of generative-AI use. **Our situation is unusual and we must handle it honestly:** the AI tools assisted with *literature search automation, code prototyping, and drafting*. The **scientific content — the problem formulation, the theorems, the proofs, the experiments, the analysis — is the author's own, verified by machine checking.** We will disclose usage transparently and ensure the author has independently verified every claim. **[UNVERIFIED]** — read each journal's current policy before submission; it changes frequently. |
| **Ethics statement** | Our data is agent traces we generate ourselves + public datasets with recorded licences. No human-subjects data → a short statement suffices. |
| **Reference style** | Elsevier numeric-bracket; Springer author-year. Our `REFERENCES.bib` supports both via a `.bst` conversion (needs a pass with `bibtex`/`biblatex` in Phase 9). |

---

## 6. Recent similar articles — what to check before submitting

This is a task the author must execute in an environment with journal access. **Procedure:**

1. For each shortlisted journal, run the search string
   `"reachability index" OR "provenance graph" OR "taint tracking" OR "AI agent security"` on the
   publisher's own site, filtered to the last 3 years.
2. Record 3–5 papers per journal in a table with: year, title, and **what they did that is
   adjacent to us**.
3. **If a paper in a journal already does our contribution** (a sound-negative partial index for
   label-constrained reachability), that journal is a bad target — because the editor will ask
   "why didn't you extend that?" Instead we would position our work as an *extension* and
   contact the authors.
4. **Evidence we already have:** `Computers & Security` appears **5 times** as the `venue` of
   security papers in our 1 668-record verified pool, and `Frontiers of Computer Science` (2),
   `Information and Computation` (3), `Information Processing Letters` (4), `Theoretical Computer
   Science` (2) also appear. This is a **rough indicator of topical activity**, obtained from our
   own verified search data, and it is a legitimate — if coarse — signal for the shortlist.

---

## 7. The mandatory verification checklist (author, before submission)

**Nothing in §2 may be submitted until this checklist is complete.**

- [ ] **Scopus**: open the journal's page; record the **CiteScore, the CiteScore quartile, and
      the SJR quartile**, together with the **year of the metric** and the **Scopus subject area**
      the quartile refers to. Screenshot/PDF the page.
- [ ] **Web of Science (JCR)**: record the **JCR quartile, the impact factor, and the JCR year**.
      Screenshot.
- [ ] **APC**: open the journal's "open access" page; record the exact figure and the **currency
      and year**. Also record the **subscription route** as a zero-cost alternative.
- [ ] **Open-access status**: hybrid / fully OA / subscription.
- [ ] **Aims & Scope**: quote the sentence(s) that justify the fit. This goes verbatim into the
      cover letter.
- [ ] **Author guidelines**: confirm the length limit, the anonymisation model, the reference
      style, the mandatory statements, and the **generative-AI disclosure policy**.
- [ ] **Recent similar articles**: complete §6's procedure for the primary and both backups.
- [ ] **Submission fee**: confirm it is zero.
- [ ] **Turnaround**: record the publisher's stated "time to first decision" **and label it as
      the publisher's own estimate**, not a measured value.
- [ ] Replace every **[UNVERIFIED]** marker in this document with the verified value, and record
      the verification date and the source URL for each.

**A one-page `JOURNAL_VERIFICATION.md` recording the completed checklist must be produced
before submission.** It is also a good artefact to have when a reviewer asks "why this journal?".

---

## 8. The final recommendation

> **Primary target:** *Journal of Information Security and Applications* (Elsevier) — it accepts
> exactly the paper we will write, in both the Pivot-1 and Pivot-2 shapes.
>
> **Backup 1:** *International Journal of Information Security* (Springer) — same profile,
> explicitly theory-and-application.
>
> **Backup 2:** *Peer-to-Peer Networking and Applications* (Springer) — if the multi-agent
> framing is emphasised.
>
> **Conference (parallel, week ~40):** a workshop paper at the ACM CCS / NDSS / IEEE CCIS
> family — an early, cheaper acceptance that de-risks the schedule and provides feedback before
> the journal submission.
>
> **Stretch target (only if the restricted theorem lands and the paper is reframed):**
> *Theoretical Computer Science*, or a short companion note in *Information Processing Letters*.

**Decision rule at week 44 (gate G6):** the primary target is chosen by the checklist in §7, not
by this document. This document supplies the *shortlist and the reasoning*; the author supplies
the *verified figures*.
