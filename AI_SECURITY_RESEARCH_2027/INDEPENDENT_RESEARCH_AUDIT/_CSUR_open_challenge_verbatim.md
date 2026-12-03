# Verbatim Open-Challenge Extract — CSUR Survey §5.1

**Source file:** `_tools/papers/CSUR2026_Reachability_Survey_FULL.md`, line 472
**Survey:** Zhang, C.; Bonifati, A.; Özsu, M. T. *Indexing Techniques for Graph Reachability
Queries.* ACM Computing Surveys 58(6), Art. 156, 2025.
**Archived at:** `_tools/papers/CSUR2026_Reachability_Survey_FULL.md` (full text)

---

## The passage that anchors the research

> *"The reachability ratio for path-constrained reachability queries can be even lower because the
> queries will further apply a path constraint to all retrieved paths from source to target. This
> calls for the design of a partial index without false negatives. However, **the only partial
> index for path-constrained reachability in the literature is the landmark index [91], which is
> a partial index without false positives and can only support static graphs**. Although DLCR [23]
> can support dynamic graphs, it is a complete index, and the indexing cost can be high on large
> graphs. **For path-constrained reachability queries, designing partial indexes without false
> negatives for dynamic graphs remains an open challenge.**"*

*(Emphasis added; the quotation marks delimit the archived text, whose own ellipsis markers are
preserved.)*

---

## Why this is the strongest single piece of evidence in the workspace

**1. It states the gap in the survey's own words.** The gap is not inferred; it is quoted from
the field's comprehensive survey (33 techniques catalogued).

**2. It names the exact object the workspace targets.** "Partial index **without false
negatives**" is precisely the workspace's `Definition 2.3` (soundness = no false negatives) and
precisely the CSUR taxonomy the workspace cites.

**3. It names the two constraints the workspace's design adopts.**
* *Dynamic* — the survey says the landmark index "can only support static graphs" and DLCR is
  complete; the workspace targets the **append-only dynamic** case.
* *Path-constrained* — the survey says the reachability ratio is "even lower" for these, so the
  gap is "worse" here, i.e. more valuable to address.

**4. It confirms the novelty claim's scope precisely.** The workspace's contribution statement
is *"the first to study sound certified absence for label-constrained reachability queries on
append-only provenance graphs"* — which is the survey's own gap statement, restricted to the
append-only case (which the survey does not exclude, and which the AI-agent domain motivates).

**5. It gives the citation for the landmark index's characterisation.** The survey states
independently of the workspace that the landmark index is "a partial index **without false
positives**" — i.e. it may say "no path" when a path exists. **This corroborates the workspace's
central positioning claim from a second, independent source.**

---

## What the survey passage does NOT license

Honesty requires stating the limits.

| # | Limit |
|---|---|
| 1 | The survey says the open challenge is for "dynamic graphs" generally. The workspace narrows it to **append-only**. That narrowing is a **restriction**, and it must be presented as such: *"we address the append-only case, which the agent-provenance domain makes the operative one"* — not as if the survey had singled it out. |
| 2 | The survey's phrase "can only support static graphs" is about the **landmark index**; the workspace must not attribute it to DLCR. |
| 3 | The survey is a **2025** snapshot. Work published between the survey's cut-off and the submission could have closed the gap. **This is exactly why the round-3 novelty re-check (gate G6) must cover 2025–2026 work.** |
| 4 | The passage is in the survey's *discussion*, not its formal theorem statements. Citing it as the survey's "open challenge" is correct; citing it as a theorem would not be. |

---

## The §5.1 plain-graph counterpart (context, also verified)

> *"Designing partial indexes without false negatives for dynamic graphs remains an open challenge."*
> *(same section, on plain reachability — the workspace's line 470)*

and the framing sentence:

> *"These were followed by partial indexes without false positives, such as GRIPP [90], and more
> recently by partial indexes without false negatives, such as BFL [84]. Although both types of
> partial indexes may require graph traversal, **the design of partial indexes without false
> negatives is generally preferable** to those without..."*
> *(line 468)*

**Why this matters.** The survey explicitly articulates the design preference — **partial indexes
without false negatives are preferable** — which is the theoretical justification for the
workspace's decision to target the sound direction rather than the false-positive direction. This
is a **better justification than the workspace currently cites** and should replace the more
generic appeal.

---

## Cross-check on the workspace's own use of this anchor

The workspace cites "the CSUR survey's §5.1 open challenge" in at least:
`03_TOPIC_SELECTION/FINAL_TOPIC.md`, `04_MATHEMATICAL_MODEL/DEFINITIONS.md` (Corollary 3.4
context), `02_NOVELTY_ANALYSIS/OPEN_RESEARCH_PROBLEMS.md`, and `07_PUBLICATION/NOVELTY_STATEMENT.md`.

**Audit verdict: the anchor is correctly identified and correctly used.** The workspace's
"based on the literature reviewed" qualifier in the novelty statement is appropriate, and the
survey passage is the strongest support for it.

**One improvement recommended:** the manuscript should quote the passage **verbatim** (as above),
with a page/section locator, rather than paraphrasing the challenge. A paraphrase invites the
reviewer to check it; a quotation with a locator closes the question.

---

*Source verified by direct inspection of the archived full text on 2026-12-03. No external
network access was used.*
