# Scratch — Trace Analysis of the Soundness Defect

**Read-only analysis. No workspace code executed.**

## The defect: `GET_CLASS` seeds a new class from an existing class, but `GROW_FRONTIER`
## only ever expands the frontier from the *representative*.

### The code

`GET_CLASS(s, Ψ)`:
```
c = NewClass(representative = s)
class_of[s] = c
dirty[c].push(c)
RETURN c
```
The comment says "seeded from an existing class whose frontier already contains s's behaviour,
or create a fresh class". **Only the fresh-class branch is specified.** No code performs the
seeding.

`GROW_FRONTIER(c, Ψ)`:
```
s = reps[c]                     // the REPRESENTATIVE, not the querying source
F = Frontier[(Ψ, c)]
FOR (w, ℓ) IN adj[s]:          // expand from the representative only
    IF ℓ ∈ Ψ AND w ∉ F: F[w]=1; work.push(w)
WHILE work ≠ []: ...           // saturation closure
```

`CERTIFY(s, t, Ψ)`:
```
c = GetClass(s, Ψ)
F = Frontier[(Ψ, c)]
IF F IS EMPTY: GrowFrontier(c, Ψ); F = Frontier[(Ψ, c)]
IF t ∈ F: ... RETURN UNKNOWN
RETURN FALSE                    // t ∉ F ⇒ certified absent
```

### The problem

`GrowFrontier` computes the frontier of the **representative** \(s_c\), NOT the frontier of
the querying source \(s\). The saturation argument in `COMPLEXITY_ANALYSIS.md` §2.7 requires:

> \(C\) is \(\Psi\)-saturated at \(s\) and \(t\notin C\) ⟹ \(Q(s,t,\Psi)=\text{false}\)

where \(s\) is the **querying source**. The proof uses \(v_1 \in F_\Psi(s) \subseteq C\).

For this to apply to a member \(s\) of class \(c\), we need \(F_\Psi(s) \subseteq F_\Psi(s_c)\),
i.e. the representative's frontier must be a **superset** of the member's frontier.

**But `GrowFrontier` computes \(F_\Psi(s_c)\) exactly.** It is not necessarily a superset of
\(F_\Psi(s)\). If \(s\) can reach a vertex that \(s_c\) cannot reach, then that vertex is absent
from \(F\), and `Certify` will certify FALSE for it — **unsound**.

### Wait — is that reachable? Check I4's claim.

`PROPOSED_ALGORITHM.md` I4 asserts:
> "Every vertex in class \(c\) has the same \(\Psi\)-reachability behaviour as the representative
> \(s_c\)." and "if two sources are wrongly merged into a class, the frontier for that class is
> *larger* than the true frontier of some member → we might **fail to certify** ... but we can
> never **wrongly certify** — because a larger frontier only ever excludes fewer targets."

**This is the flaw.** The argument assumes the *shared* frontier is an over-approximation of
each member's true frontier. But when `GrowFrontier` computes the frontier **from the
representative**, the shared frontier is exactly \(F_\Psi(s_c)\) — the representative's *exact*
frontier, not an over-approximation. If a member \(s\) has a strictly larger frontier than the
representative, the shared frontier **under-approximates** \(F_\Psi(s)\), and the "one-sided"
argument inverts: the index can **wrongly certify**.

The I4 text claims the merge "makes the shared frontier potentially **larger** than any
individual member's true frontier". That is true only if the frontier is computed as the
**union** over all class members. The pseudocode does not do that — it computes from the
representative alone.

### Minimal counterexample

Graph (single policy \(\Psi = \{a\}\)):

```
s  --a--> t        (source s reaches sink t via an a-edge)
r  --b--> z        (representative r's a-edge does not exist; r has only a b-edge)
```

Class \(c\) has representative \(r\); source \(s\) is merged into \(c\).

1. `GrowFrontier(c, Ψ)`: \(s_{\text{rep}} = r\). The only out-edge of \(r\) has label \(b \notin
   \Psi\). So \(F = \varnothing\).
2. `Certify(s, t, Ψ)`:
   - \(s \neq t\) ✔
   - fast path: \(U(s) = \{a\}\); \(\Psi \cap U(s) = \{a\} \neq \varnothing\) → fast path does not fire.
   - joint path: \(c = \text{GetClass}(s,\Psi) = c\); \(F = \varnothing\).
     **Subtlety:** `IF F IS EMPTY: GrowFrontier(c, Ψ)`. So GrowFrontier runs and yields \(F=\varnothing\).
     Then `IF F IS EMPTY (abandoned): RETURN UNKNOWN`.
     — this path returns UNKNOWN because the frontier is empty!

So the *empty* frontier is caught. **The unsoundness needs a NON-EMPTY representative frontier
that omits a vertex reachable from \(s\).**

Refined minimal counterexample:

```
        a
   s ----------> t          (s reaches t by an a-edge; Ψ = {a})
        b
   r ----------> z          (r reaches z by a b-edge only)
   r --a--> z2              (r has an a-edge, so F_Ψ(r) = {z2}, non-empty)
```

Let \(r\) have BOTH a \(b\)-edge to \(z\) and an \(a\)-edge to \(z_2\).
Then \(F_\Psi(r) = \{z_2\}\), which is **non-empty**, and \(t \notin F_\Psi(r)\).

1. `GrowFrontier(c, Ψ)`: expand from \(r\): the \(a\)-edge gives \(z_2 \in F\). The \(b\)-edge to
   \(z\) is excluded (label \(b\notin\Psi\)). Saturation: \(\mathrm{out}_\Psi(z_2) = \varnothing\).
   So \(F = \{z_2\}\). **Non-empty.**
2. `Certify(s, t, Ψ)`:
   - \(s\ne t\).
   - fast path: \(U(s) = \{a\}\), \(\Psi\cap U(s)\neq\varnothing\) → does not fire.
   - joint path: \(F = \{z_2\}\), non-empty, so no `GrowFrontier` call and no "abandoned" branch.
   - \(t \notin F\) → **RETURN FALSE**.
3. **Truth:** \(Q(s,t,\Psi) = \text{true}\). The path \(s \xrightarrow{a} t\) exists and
   \(\lambda = \{a\} \subseteq \Psi = \{a\}\).

**The index certifies absence of a flow that exists. This is a false-negative absence
certificate — a security breach.**

### Why the fast path does not save us

The fast path fires when \(\Psi\cap U(s)=\varnothing\), which certifies absence **correctly**.
It never fires when \(\Psi\cap U(s)\neq\varnothing\). So the joint path is exactly the case
where a \(\Psi\)-label DOES occur near \(s\) — and there the class merge can wrongly certify.

### Is the merge reachable in the specified pseudocode?

`GET_CLASS` says "seeded from an existing class whose frontier already contains s's behaviour".
This is exactly the operation that would put \(s\) into \(r\)'s class. The pseudocode does not
specify the test, but the *intent* is stated. Two readings:

- **(A) The seed test is "the representative's frontier contains s"** (i.e. \(s \in F_\Psi(r)\)).
  Then \(s \in F_\Psi(r)\). Does that give \(F_\Psi(s) \subseteq F_\Psi(r)\)?
  **No.** \(s \in F_\Psi(r)\) means \(r \xrightarrow{\Psi} s\), i.e. the *reverse* direction. It
  says nothing about what \(s\) reaches. The counterexample above still applies (make
  \(r \xrightarrow{a} s\) exist as well, and keep \(s \xrightarrow{a} t\)).
- **(B) The seed test is "s and r have identical frontiers"** — then the merge is sound, but
  computing identical frontiers requires computing each source's frontier, which is \(O(\kappa)\)
  per source and **defeats the entire purpose** (the amortisation gain comes from NOT computing
  per-source frontiers).

So under reading (A) the index is **unsound**; under reading (B) the index is **pointless**.

### Additional defect: `GrowFrontier` is never called on the query path when F is non-empty

`CERTIFY` does:
```
IF F IS EMPTY: GrowFrontier(c, Ψ); F = Frontier[(Ψ, c)]
```
So growth happens **only when the frontier is empty**. After an edge insertion, the frontier
of a class whose representative can reach the new vertex is **stale** — but `CERTIFY` will
consult the stale non-empty frontier and may certify FALSE against it.

**Wait** — is that unsound? Stale frontier \(F_{\text{old}}\) ⊆ \(F_{\text{new}}\) (append-only,
frontiers only grow). A *smaller* frontier excludes MORE targets from the certified-absent set.
So a stale frontier certifies absence for vertices that are now reachable → **unsound**.

Concretely:
```
Initially:  r --a--> z          Ψ={a};  F_Ψ(r) = {z}   (non-empty)
Query (r, t, Ψ) with t ≠ z:  t ∉ F → certify FALSE. Correct so far.
INSERT r --a--> t.              Now t IS Ψ-reachable from r.
Query (r, t, Ψ) again: F is non-empty and STALE ({z}); t ∉ F → certify FALSE.
Truth: Q(r,t,Ψ) = true.       UNSOUND.
```

`InsertEdge` does mark classes dirty (`dirty[c].push(c)`), but `Certify` **never consults
`dirty`** — it only calls `GrowFrontier` when `F IS EMPTY`. The dirty flag is written and
never read on the query path. This is a **second, independent soundness defect**, and it
requires **no class merging at all**.

### Summary of defects found in the pseudocode

| ID | Defect | Severity | Independent of class merging? |
|---|---|---|---|
| D1 | `CERTIFY` consults a **stale** frontier; the `dirty` worklist is never drained on the query path | **CRITICAL** | **Yes** |
| D2 | Class merging computes the frontier from the **representative**, so the shared frontier can **under-approximate** a member's true frontier; the "one-sided approximation" argument in I4 is invalid | **CRITICAL** | No (needs merging) |
| D3 | `GetClass`'s "seeded from an existing class" branch is **unspecified** — no seeding code, no test | **HIGH** | — |
| D4 | `GrowFrontier` re-seeds from `adj[s]` each call but never *adds* to the existing frontier in the incremental case — it starts `F = Frontier[(Ψ,c)]` then re-expands from `adj[s]`, so it does re-derive, but only from the representative | MEDIUM | — |
| D5 | `QueryBatch` uses `t = t_s` (undefined variable) instead of `t = s` | MEDIUM (typo) | — |
| D6 | `Certify`'s fast path uses `U[s]`, which is **possibly stale** — `RebuildClosure` is only called from `AdvancePolicy`, never after an insertion | **HIGH** | **Yes** |
| D7 | `InsertEdge` schedules `classes_whose_representative_reaches(u, Ψ)` — this is itself a reachability query, so the "cheap" update performs a traversal | MEDIUM | — |
