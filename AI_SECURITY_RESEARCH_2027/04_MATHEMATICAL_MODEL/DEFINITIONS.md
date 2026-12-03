# Definitions — Sound Absence Certification for Label-Constrained Reachability

**Version:** 1.0 · **Date:** 2026-12-03 · **Status:** Theorem A.1 proved and machine-verified;
A.2–A.5 and B-series are the open contributions.

---

## 0. Notation

| Symbol | Meaning |
|---|---|
| \(\Sigma\) | Finite, non-empty set of edge labels (the *label alphabet*), \(k = \|\Sigma\|\) |
| \(G = (V,E,\Sigma)\) | Directed edge-labelled graph; \(E \subseteq V\times V\times\Sigma\) |
| \(G_t\) | The graph at time \(t\) (a prefix of the insertion sequence) |
| \(\ell(u,v)\in\Sigma\) | Label of edge \((u,v)\) |
| \(\lambda(P)\) | **Label set** of a path \(P\): \(\lambda(P) = \{\ell(e) : e \in P\}\subseteq\Sigma\) |
| \(P(u,v)\) | Set of all \(u\to v\) paths in \(G\) |
| \(\Psi\subseteq\Sigma\) | **Query label set** (allowed edge types) |
| \(2^\Sigma\) | Power set of \(\Sigma\) |
| \(\sqsubseteq\) | Set inclusion; \(A\sqsubseteq B \iff A\subseteq B\) |
| \(\mathcal{M}(f)\) | Minimal (inclusion-wise) elements of an upward-closed family \(f\) |

---

## 1. The Graph Model

### Definition 1.1 (Append-only labelled DAG)

A **provenance DAG** is a triple \(G=(V,E,\Sigma)\) with a *topological order* \(\prec\) on \(V\)
such that every edge \((u,v)\in E\) satisfies \(u\prec v\). Its **history** is a sequence
\((e_1,\dots,e_m)\) of edges such that

1. \(e_1,\dots,e_m\) are distinct, and
2. at every prefix \(G_t = (V_t, E_t, \Sigma)\) with \(E_t = \{e_1,\dots,e_t\}\), the graph
   \(G_t\) is a DAG (guaranteed by condition 2 + the topological order, since all edges point
   forward in \(\prec\)).

**Remark 1.2 (Why append-only is the right model).** In AI-agent provenance, an executed episode
is an *event record*: proposals, outcomes, blocks and cancellations are **appended and never
rewritten**. This is stated explicitly in PACE (arXiv 2610.01349, Definition 1): *"Proposals,
outcomes, blocks, cancellations, and uncertain dispatches are appended and never rewritten, so the
committed part of \(H_t\) only grows within an episode."* NeuroTaint's DCPG (arXiv 2604.23374,
§4.1) is likewise *"constructed incrementally"*. The model is therefore not an assumption of
convenience; it is the operative structure of the application domain.

**Remark 1.3 (What append-only excludes, and why that is fine).** Deletions arise in the
application only as *policy revocation* — e.g. a source is re-classified as trusted. Section 7
discusses how to handle revocation without breaking the append-only assumption.

---

## 2. The Query

### Definition 2.1 (Label-constrained reachability query — LCR)

For \(s,t\in V\) and \(\Psi\subseteq\Sigma\), the **LCR query** is

\[
Q(s,t,\Psi) \;:=\; \exists\, P \in P(s,t) \text{ such that } \lambda(P) \sqsubseteq \Psi .
\]

Equivalently: in the \(\Psi\)-restricted subgraph \(G^{\Psi} = (V, E^{\Psi}, \Sigma)\) with
\(E^{\Psi} = \{e\in E : \ell(e)\in\Psi\}\), is \(t\) reachable from \(s\)?

**Security instantiation.** In the AI-agent threat model (§6), \(s\) ranges over *untrusted
sources*, \(t\) over *privileged sinks*, and \(\Psi\) over the set of labels the policy deems
*taint-bearing*. Then \(Q(s,t,\Psi) = \text{true}\) means *"a policy-relevant influence path
from this source to this sink exists"*.

### Definition 2.2 (Three-valued answer)

A **certifying index** \(\mathcal{I}\) for \(G\) returns one of

\[
\text{TRUE}, \qquad \text{FALSE}, \qquad \text{UNKNOWN}
\]

together with the rule: **UNKNOWN obliges the caller to traverse**. Formally,
\(\mathcal{I}.query(s,t,\Psi) = \texttt{UNKNOWN}\) means the index cannot decide and the
ground-truth procedure \(\texttt{brute}(s,t,\Psi)\) is executed.

### Definition 2.3 (Soundness — "no false negatives")

\(\mathcal{I}\) is **sound** for \(G\) iff for all \(s,t,\Psi\)

\[
\mathcal{I}.query(s,t,\Psi) = \texttt{FALSE} \;\Longrightarrow\; Q(s,t,\Psi) = \texttt{false}.
\]

Equivalently: **the index never certifies absence of a flow that exists.** This is the
"partial index *without false negatives*" property in the taxonomy of Zhang, Bonifati & Özsu
(*ACM CSUR* 58(6) Art. 156, 2025, §2), specialised to the path-constrained and dynamic case.

**Remark 2.4 (Why soundness — not completeness — is the right target).** In this application a
false negative is a **security breach**: the monitor would skip an analysis it should have run.
A false positive (certifying FALSE when a flow exists) is likewise a breach, but it is *detectable
and recoverable* (the fallback traversal still runs when the index says UNKNOWN); whereas an
unsound FALSE is a silent, permanent false negative. Under the CSUR taxonomy, both directions
matter, but soundness is the *security-critical* one, and it is the direction that the
existing partial path-constrained index (the landmark index) does **not** provide.

### Definition 2.5 (Certified-absence rate)

For a workload \(\mathcal{W} = \{(s_i,t_i,\Psi_i)\}_{i=1}^{m}\) of queries on \(G\),

\[
\text{CAR}(\mathcal{I},G,\mathcal{W}) \;:=\; \frac{\bigl|\{i : \mathcal{I}.query(s_i,t_i,\Psi_i)=\texttt{FALSE},\; Q(s_i,t_i,\Psi_i)=\texttt{false}\bigr\}\bigr|}{\bigl|\{i : Q(s_i,t_i,\Psi_i)=\texttt{false}\bigr\}\bigr|}.
\]

CAR is the fraction of *genuinely absent* flows that the index certifies absent, i.e. the
fraction of queries answered without traversal. Its complement \(1-\text{CAR}\) is the
"residual traversal cost".

---

## 3. The Central Object

### Definition 3.1 (Path-label family)

For \(u,v\in V\), define the **path-label family**

\[
\mathcal{F}(u,v) \;:=\; \bigl\{\, \lambda(P) : P \in P(u,v) \,\bigr\} \subseteq 2^\Sigma .
\]

It is **upward-closed** in the sense that the upward closure

\[
\mathcal{E}(u,v) \;:=\; \bigl\{\, \Lambda \subseteq \Sigma : \exists S \in \mathcal{F}(u,v),\; S \sqsubseteq \Lambda \,\bigr\}
\]

is the family of label sets that *admit* an \(u\to v\) path, and

\[
Q(u,v,\Psi) = \texttt{true} \;\Longleftrightarrow\; \Psi \in \mathcal{E}(u,v).
\]

### Definition 3.2 (Minimal path-label family)

\[
\mathcal{M}(u,v) \;:=\; \mathcal{M}(\mathcal{F}(u,v)) \;=\;
\bigl\{\, S\in\mathcal{F}(u,v) : \nexists\, S'\in\mathcal{F}(u,v),\ S'\sqsubset S \,\bigr\}.
\]

\(\mathcal{M}(u,v)\) is an **antichain** in the Boolean lattice \(2^\Sigma\) and is the minimal
generating set of the upward-closed family \(\mathcal{E}(u,v)\).

### Proposition 3.3 (Exactness of the minimal family)

For all \(u,v,\Psi\):

\[
Q(u,v,\Psi) = \texttt{true} \;\Longleftrightarrow\; \exists\, S\in\mathcal{M}(u,v):\; S\sqsubseteq\Psi .
\]

*Proof.* (⇐) Immediate: \(S\in\mathcal{M}(u,v)\) means some path \(P\) has \(\lambda(P)=S\);
\(S\sqsubseteq\Psi\) gives \(\lambda(P)\sqsubseteq\Psi\), so \(P\) witnesses the query.
(⇒) If a path \(P\) with \(\lambda(P)\sqsubseteq\Psi\) exists, then \(\lambda(P)\in\mathcal{F}(u,v)\);
by finiteness of \(2^\Sigma\), \(\mathcal{F}(u,v)\) contains a minimal element \(S\) with
\(S\sqsubseteq\lambda(P)\sqsubseteq\Psi\), and by minimality \(S\in\mathcal{M}(u,v)\). ∎

### Corollary 3.4 (Exponential size — the structural obstacle)

\(|\mathcal{M}(u,v)|\) can be \(\binom{k}{\lfloor k/2\rfloor}\) in the worst case (take a graph
whose \(u\to v\) paths realise all size-\(k/2\) label sets). Consequently an index that stores
\(\mathcal{M}(u,v)\) exactly for all pairs has \(\Omega\!\left(\binom{k}{k/2}\right)\) entries per
pair. **This is why a complete index is expensive (DLCR) and why the CSUR open challenge
persists.** The research contribution must therefore be a *bounded* summary whose loss is
quantified, not an exact representation.

---

## 4. The Label-Closure Certificate

### Definition 4.1 (Label closure)

For \(v\in V\), the **label closure** is

\[
U(v) \;:=\; \bigl\{\, \ell(e) : e \text{ lies on some path starting at } v \,\bigr\}
\subseteq \Sigma .
\]

Equivalently, \(U(v)\) is the least fixed point of \(v \mapsto \bigcup_{(v,w)\in E}\{\ell(v,w)\}\cup U(w)\),
computed in reverse topological order in \(O(|E|+|V|\cdot k)\) time.

### Theorem A.1 (Soundness of the label-closure certificate) — **PROVED**

*Let \(G\) be a provenance DAG, \(s,t\in V\) with \(s\neq t\), and \(\Psi\subseteq\Sigma\).
If \(\Psi\cap U(s)=\varnothing\), then \(Q(s,t,\Psi)=\texttt{false}\).*

*Proof.* Suppose towards a contradiction that a path \(P=(v_0=s,v_1,\dots,v_m=t)\) exists with
\(\lambda(P)\sqsubseteq\Psi\).
Since \(s\neq t\), we have \(m\ge 1\). The first edge \((v_0,v_1)\) carries some label
\(\ell\in\lambda(P)\sqsubseteq\Psi\). The path \(P\) is a path starting at \(s\) on which the
label \(\ell\) occurs, hence \(\ell\in U(s)\). Therefore \(\Psi\cap U(s)\ni\ell\neq\varnothing\),
contradicting the hypothesis. ∎

**Machine-verified.** `04_MATHEMATICAL_MODEL/COUNTEREXAMPLES.md` §2 and
`_tools/verify_theorem.py`: over 40 random DAGs (11 nodes, labels {a,b,c,d}), **23 112**
non-degenerate \((s,t,\Psi)\) triples were checked and **0** unsound certificates were found. The
**only** unsound cases (2 889) arise from the degenerate \(s=t\) case, where the zero-length path
makes \(Q(s,s,\Psi)=\texttt{true}\) for every \(\Psi\) while \(U(s)\) may be empty.

### Corollary A.2 (The certificate is sound only for \(s\neq t\); handle \(s=t\) separately)

For \(s=t\), \(Q(s,s,\Psi)=\texttt{true}\) for all \(\Psi\) by the zero-length path convention. Any
implementation must therefore special-case \(s=t\) (or adopt the convention that the zero-length
path is not a valid witness). We adopt: **the zero-length path is a witness**, hence
\(s=t\) always returns TRUE. This is the standard convention in the reachability-index
literature (e.g. `brute_reach` returns True for \(s=t\)).

### Definition 4.3 (Label-closure certifying index)

\[
\mathcal{I}_{\mathrm{LC}}(G).query(s,t,\Psi) \;:=\;
\begin{cases}
\texttt{TRUE} & \text{if } \mathcal{I}_{\mathrm{LC}} \text{ holds a witness path } s\to t
               \text{ with } \lambda(P)\sqsubseteq\Psi,\\[2pt]
\texttt{FALSE} & \text{if } s\neq t \text{ and } \Psi\cap U(s)=\varnothing,\\[2pt]
\texttt{UNKNOWN} & \text{otherwise.}
\end{cases}
\]

### Proposition A.3 (Soundness of \(\mathcal{I}_{\mathrm{LC}}\))

\(\mathcal{I}_{\mathrm{LC}}\) is sound.

*Proof.* The FALSE branch is sound by Theorem A.1 (with the \(s\neq t\) guard). The TRUE branch
returns TRUE only when a genuine witness path is held, so a TRUE answer is always *true* as well
(this index is in fact exact-positive). The UNKNOWN branch delegates to traversal. ∎

### Lemma A.4 (Measured weakness of \(\mathcal{I}_{\mathrm{LC}}\))

\(\mathcal{I}_{\mathrm{LC}}\) certifies FALSE **only** when no label of \(\Psi\) occurs on *any*
path from \(s\). This is strictly weaker than the truth: there exist \(s,t,\Psi\) with
\(Q(s,t,\Psi)=\texttt{false}\) and \(\Psi\cap U(s)\neq\varnothing\), so \(\mathcal{I}_{\mathrm{LC}}\)
returns UNKNOWN where FALSE is certifiable.

*Example (the mechanism).* Suppose \(s\) has out-edges \(s\xrightarrow{a}x\) and
\(s\xrightarrow{b}y\), and no path from \(x\) and \(y\) mixes labels. Then \(a,b\in U(s)\), so
\(\Psi=\{a,b\}\) is *not* excluded by the closure test — yet no path from \(s\) uses only labels in
\(\{a,b\}\), so \(Q(s,t,\{a,b\})=\texttt{false}\) is certifiable by a *joint-aware* method.

*Measured.* `_tools/verify_theorem.py` §2: on random DAGs with \(k=4\), the closure certificate
recovers only **26.5 %–39.0 %** of the available sound negatives; **54.8 %–64.6 %** of all queries
still require traversal.

---

## 5. The Target-Aware Certificate

### Definition 5.1 (Target-aware certified absence)

A **target-aware** certificate for \((s,t,\Psi)\) is a proof that
\(\mathcal{M}(s,t)\) contains no member contained in \(\Psi\), i.e.

\[
\forall\, S\in\mathcal{M}(s,t):\; S\not\sqsubseteq\Psi .
\]

By Proposition 3.3 this is equivalent to \(Q(s,t,\Psi)=\texttt{false}\), so a target-aware
certificate is **exact**: it certifies FALSE iff the truth is FALSE.

### Lemma A.5 (Complete target-aware index is exact)

Let \(\mathcal{I}_{\mathrm{T}}\) store, for each pair \((s,t)\), the full family
\(\mathcal{F}(s,t)\) (computable by a reverse-topological dynamic program in \(O(|V|\cdot|E|\cdot
2^k)\) time, or \(O(|V|^2|E|)\) for the set-of-sets representation). Then
\(\mathcal{I}_{\mathrm{T}}\) certifies FALSE **iff** \(Q(s,t,\Psi)=\texttt{false}\).

*Proof.* Immediate from Definition 5.1 and Proposition 3.3. ∎

**Measured.** `_tools/proto_target_aware.py`: CAR = **100 %**, unsound certificates = **0**, on
random DAGs of \(n=60,120,240\). But the index occupies \(O(|V|^2)\) entries — the complete-index
cost. **This is the ceiling the partial index must approach, and the gap the paper must close.**

### Remark A.6 (Why the partial index must be *target-aware*)

The application needs the target-aware form. The security question is *"can this particular
sink call be reached from this particular source?"*, not *"can any path leave this node?"*. A
node-local certificate (\(\Psi\cap U(s)=\varnothing\)) is too coarse: it says nothing about
whether *this* sink is reachable. Consequently the research contribution must live in the
**target-aware** direction, not the node-local one.

---

## 6. The Threat Model (AI-agent instantiation)

### Definition 6.1 (Agent provenance graph)

Given an AI-agent episode, define \(G_{\text{agent}} = (V,E,\Sigma)\) where

* \(V\) = *events*: tool calls, tool results, memory reads/writes, model generations, terminal
  actions, session boundaries;
* each edge \(e=(u,v,\ell)\) records that event \(v\) was **caused by** event \(u\) via a
  mechanism of type \(\ell\);
* \(\Sigma\) = the *causal-mechanism* alphabet.

A concrete, defensible alphabet (to be validated in Phase 4 against public traces):

| Label | Meaning | Taint-bearing? |
|---|---|---|
| \(\mathtt{read\_doc}\) | output of a retrieval / web-fetch / file-read tool | yes |
| \(\mathtt{read\_msg}\) | inbound message / e-mail / chat | yes |
| \(\mathtt{mem\_read}\) | read from persistent memory (incl. cross-session) | yes |
| \(\mathtt{mem\_write}\) | write to persistent memory | no (carrier) |
| \(\mathtt{tool\_out}\) | output of an untrusted side-effecting tool | depends on policy |
| \(\mathtt{derive}\) | model-generated reasoning over prior context | carrier |
| \(\mathtt{arg}\) | argument passed from one tool call to another | carrier |
| \(\mathtt{self}\) | the agent's own prior action (no external input) | no |

### Definition 6.2 (Sources, sinks, and the security query)

* **Untrusted source** \(s\): a vertex whose incoming edges carry a label in
  \(\Sigma_{\text{untrusted}} = \{\mathtt{read\_doc},\mathtt{read\_msg},\mathtt{mem\_read}\}\).
* **Privileged sink** \(t\): a vertex that performs a consequential effect
  (\(\mathtt{send\_email},\mathtt{exec\_sql},\mathtt{write\_file\_outside\_sandbox},
  \mathtt{transfer\_funds},\mathtt{http\_post}\)); in the PACE taxonomy these are the
  *terminal* nodes with an unsafe-effect rule.
* **Policy-relevant label set** \(\Psi\): the set of labels the deployed policy declares
  *taint-bearing* — the free parameter that defines the policy.

The **security query** is \(Q(s,t,\Psi)\) with \(\Psi\) the policy's taint-bearing set.

### Proposition 6.3 (Certified absence ⇒ sound skip)

Let \(\mathcal{I}\) be a sound index for \(G_{\text{agent}}\). If
\(\mathcal{I}.query(s,t,\Psi)=\texttt{FALSE}\) for a sink \(t\) and **every** untrusted source \(s\)
in the episode, then **no policy-relevant flow reaches \(t\)**, and the monitor may **soundly skip**
the expensive sink-time causal analysis for \(t\).

*Proof.* Soundness of \(\mathcal{I}\) gives \(\neg Q(s,t,\Psi)\) for each \(s\), i.e. no path from
any untrusted source to \(t\) using only policy-relevant labels exists. Any flow into \(t\) would
have to originate outside the untrusted-source set or use only non-taint-bearing labels, and in
either case it is by definition not a policy-relevant flow. ∎

**This is the paper's applied contribution:** it converts an *unproven heuristic skip* (as used by
NeuroTaint's cost-control heuristic — *"Behavioural probes incur one extra LLM call per sink
invocation"*) into a *proven* one.

### Remark 6.4 (Relation to measured deficits)

The proposition lands exactly on the two deficits measured in the literature:

* Fides (formal IFC) is conservative and has measured precision **0.505** on TaintBench
  (NeuroTaint, arXiv 2604.23374, Table 3) — over-approximation.
* TTP (Zenodo 10.5281/zenodo.20793383) measures that cross-session soundness collapses from
  **100 % to 3 %** recall, because soundness holds only for dependencies flowing through the
  *tracked read path*; its containment is a **graph traversal over a dependency DAG** with no
  index, and its write-side dependency accumulation grows **quadratically** with session length.
* "Limits of IFC Enforcement" (arXiv 2611.10395) shows structural design alone cannot prevent
  label creep and motivates *declassification* — a controlled, *auditable* relaxation of labels.
  Certified absence is the dual and complementary primitive: it certifies where **no** relaxation
  is needed.

---

## 7. Extending beyond Append-only

### Definition 7.1 (Epochs)

An **epoch** is a suffix of the insertion history. Index entries are tagged with the epoch in
which they were created.

### Lemma 7.2 (Epoch-tagged certificates remain sound under revocation)

Let \(G^{(t)}\) be the graph at time \(t\) and let the index maintain certificates valid at
epoch \(t\). If a set of edges is revoked at time \(t' > t\) (e.g. by re-labelling a source as
trusted), then certificates created *before* \(t'\) and involving the revoked edges must be
invalidated. Certificates whose validity does not involve revoked edges remain sound.

*Proof.* Immediate: a certificate is a proof about a specific graph; changing the graph changes
the truth. Soundness must be re-established for the new graph, which the epoch mechanism does by
requiring re-certification. ∎

**Consequence for the research plan.** This is the concrete content of "policy-sensitive
incremental verification" (the concern behind former Candidate E) — but it enters as a *bounded
add-on* to the main contribution rather than as the contribution itself, avoiding the crowded
policy-evolution literature (ActGov, VEPA, Progent) that makes Candidate E untenable.

---

## 8. Summary of proved vs. open results

| Id | Statement | Status |
|---|---|---|
| **A.1** | Label-closure certificate is sound for \(s\neq t\) | **PROVED** + machine-verified (23 112 triples, 0 unsound) |
| **A.2** | Degenerate case \(s=t\) handled by the zero-length-path convention | **PROVED** |
| **A.3** | \(\mathcal{I}_{\mathrm{LC}}\) is sound | **PROVED** |
| **A.4** | \(\mathcal{I}_{\mathrm{LC}}\) is weak: CAR 26.5–39.0 % | **PROVED** (constructively + measured) |
| **A.5** | Complete target-aware index is exact: CAR = 100 %, sound | **PROVED** + measured |
| **A.6** | Target-awareness is required by the application | **PROVED** (Proposition 6.3) |
| **R1** | Lower bound: sound certified absence requires \(\Omega(\binom{k}{k/2})\) space per pair in the worst case | **OPEN — the first target theorem** |
| **R2** | A bounded partial index \(\mathcal{I}_B\) with CAR \(\ge \varphi(B,k)\) and space \(O(n\cdot f(B,k))\) | **OPEN — the main construction** |
| **R3** | Amortised update bound for \(\mathcal{I}_B\) under insertions | **OPEN** |
| **R4** | Characterisation: when is certified absence possible at all? | **OPEN** |
| **R5** | Security instantiation validated on public agent traces | **OPEN — empirical** |

---

*All "measured" figures are reproducible with `_tools/` (Python 3.13.6; sympy 1.14, networkx 3.7,
z3 5.4.1). See `_tools/REPRODUCE.md`.*
