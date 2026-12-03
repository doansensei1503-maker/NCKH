# Scratch — Direction-of-error analysis for the stale closure

**Read-only analysis.**

## D6: `U[s]` is stale after every insertion

`InsertEdge` → `mark_dirty_closure(u)` (never drained).
`RebuildClosure` is called **only** from `AdvancePolicy`.

So `U[s]` holds the closure as of the last policy revision.

## Which direction is the error?

Under append-only insertion, the true closure \(U_{\text{true}}(s)\) satisfies:

\[
U_{\text{stale}}(s) \;\subseteq\; U_{\text{true}}(s)
\]

because inserting an edge can only ADD labels to the closure, never remove them. The stale
value is an **under-approximation**.

## Does an under-approximated U break the fast path?

The fast path is:
```
IF (policy_of[Ψ] AND U[s]) = 0: RETURN FALSE
```
It certifies absence when \(\Psi \cap U_{\text{stale}}(s) = \varnothing\).

**Claim:** if \(\Psi \cap U_{\text{stale}}(s) = \varnothing\) then \(\Psi \cap U_{\text{true}}(s) =
\varnothing\) **is NOT guaranteed** — the true closure may have gained a \(\Psi\)-label.

Concretely:
```
Initially:  s --b--> x        Ψ = {a}
  U[s] = {b}.   Ψ ∩ U[s] = ∅  →  certify FALSE for any t.
INSERT:      s --a--> t        (a ∈ Ψ)
  True closure U_true[s] = {b, a}.   Ψ ∩ U_true[s] = {a} ≠ ∅.
  But U[s] is still {b} (stale)  →  fast path STILL certifies FALSE.
Truth: Q(s,t,Ψ) = true.   UNSOUND.
```

**So D6 is a genuine, independent CRITICAL soundness defect**, requiring no class merging
and no frontier at all.

## Direction summary

| Summary | Direction | Soundness impact |
|---|---|---|
| Stale `U[s]` (under-approx) | fast path certifies **too much** | **UNSOUND** |
| Stale frontier `F` (under-approx) | joint path certifies **too much** | **UNSOUND** |
| Merged class frontier (exact rep frontier, possibly under-approx of member) | joint path certifies **too much** | **UNSOUND** |

**All three defects point the same way: every caching mechanism in the design under-approximates,
and under-approximation is precisely the unsafe direction for an absence certificate.**

## The general principle the redesign must respect

> **For an absence certificate, every cached summary must be an OVER-approximation of the
> relevant true set. Staleness under an append-only model produces UNDER-approximation, which
> is the wrong direction.**

This is the single most important structural insight of the audit, and it explains why the
original design's "monotone growth ⇒ sound" reasoning fails: **monotone growth is sound only
for the TRUE answer (reachability), not for the ABSENCE answer.**

Concretely:
- For reachability (positive answers), a stale under-approximation is safe: you might say
  "not reachable" when it is, and the traversal fixes it. This is standard.
- For **certified absence**, a stale under-approximation is **fatal**: you say "definitely not
  reachable" and the traversal is *skipped*.

**The design must therefore either:**
1. keep every summary a valid over-approximation at all times (e.g. never cache an absence
   across a mutation without re-deriving it), **or**
2. treat the cache as an *optimistic* structure whose entries carry a **validity epoch**, and
   refuse to certify from an entry whose epoch is stale.

Option 2 is the standard and correct engineering pattern, and it is cheap: an epoch counter
per (policy, class) plus a global graph-version counter.
