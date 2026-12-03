# Incremental Reachability Index

HAL (Le Centre pour la Communication Scientifique Directe). Published: 2025-01-01. 0 citations.

## Authors

- Laurent Bulteau (Centre National de la Recherche Scientifique): h-index 17; 853 citations
- Pierre-Yves David (Octobus , France): h-index 1; 2 citations
- Florian Horn (Centre National de la Recherche Scientifique): h-index 10; 422 citations
- Euxane Tran-Girard (Centre National de la Recherche Scientifique): h-index 1; 1 citation

## Topics

- Complex Network Analysis Techniques
- Formal Methods in Verification
- Complexity and Algorithms in Graphs

---

# Incremental Reachability Index

## Abstract

We study the reachability problem in append-only DAGs: given two nodes u and v, is there a path from u to v? While the problem is linear in general, it can be answered faster by using a precomputed index, which gives a compressed representation of the transitive closure of the graph. Index algorithms are evaluated on three dimensions: the query time that the algorithm needs to answer whether there is a path from one node to another, the memory that the index uses per node, and the indexing time that is required to update the index when a node is added to the graph. In this paper, we combine Jagadish's static index [9] with Felsner's online chain-decomposition algorithm [7] to create an incremental index: data associated with a node is immutable, guaranteeing that queries are answered properly even if new nodes are inserted while the query is processed. Its query time is constant, but its index size is heavily dependent on the graph width, and as such is not competitive with recent indexing algorithms (2-hop, tree-chain, . . . ). We also propose a version of that incremental algorithm with a much lighter index. In the most compressed version, the query time becomes O(log n). However, constant-time queries can be retained depending on the desired time/memory trade-off.

## Introduction

The reachability problem in Directed Acyclic Graphs consists in deciding, given two nodes u and v, whether there exists a path from u to v. It can be solved in linear time with a depth-first search, visiting either all the ancestors of v or all the descendants of u before one can answer negatively. A common way to lower that complexity is to use a precomputed index that allows future queries to be answered much faster. Several solutions have been proposed for this problem relying on tree cover with interval labeling [1, 15] , approximate transitive closure [14, 12] , and 2-hop [5, 16, 11] . The relative quality of such algorithms is usually evaluated on three dimensions: the query time is the amount of time it takes to process a single reachability query; the memory is the amount of information stored in the index; the indexing time is the amount of time it takes to compute the index of a new node.

In this paper, we consider append-only DAGs, which can only grow by adding children, i.e. in topological order. This constraint on graph updates is implied for Merkle Graphs, in which each node holds immutable content; it is identified by a hash of its contents, including its parent identifiers. We propagate this constraint to the index by considering incremental algorithms, where the local index of the nodes do not change when new nodes are added.

## Formalism for DAGs and Chains

▶ Definition 1 (Directed acyclic graphs). A directed acyclic graph (DAG) is a directed graph G = (V, E) without cycles. If there is an arc u → v in E, we say that u is a parent of v and v is a child of u. If there is a path u → * v (possibly with u = v), we say that u is an ancestor of v, v is a descendant of u, and that u, v are comparable. A node without parents is a source and a node without children is a sink.

In the scope of this paper, we assume that the nodes of G are inserted one by one, in a topological order, that is, all nodes are sinks when they are inserted. Thus, each node is identified with its insertion rank (i.e. V = {1, . . . |V |}). The topological order further implies that u < v for any arc u → v and that u ≤ v for any pair of ancestor/descendant u → * v.

▶ Theorem 3 (Dilworth [6] ). The minimum number of chains in a chain decomposition of G is w(G).

The optimal chain decomposition of a graph can be computed in polynomial time [8] . However, in the incremental setting we consider here, a chain decomposition must be extended with each new node without editing previous chain assignments. This corresponds to the on-line chain decomposition problem described by Felsner et al. [7, 3] : in this setting, any algorithm yields a chain decomposition of size Ω(w(G) 2 ) in the worst case. Felsner also gives an algorithm producing a chain decomposition of size

W ≤ 1 2 w(G)(w(G) + 1) = O(w(G) 2 );

see [3, Theorem 3.5] for a very concise description of this algorithm. The insertion time is dominated by the cost of W reachability queries performed in G (all using the inserted node). Beside the chain decomposition itself, this algorithm maintains a size-O(W ) manifest containing the last inserted vertices in each chain (and is only required for node insertions). Note that in our experiments (for graphs generated with our algorithm), we observe a linear dependency between W and w(G), see Figure 6 in appendix.

Our contribution Used with the incremental chain decomposition by Felsner [7] , the chainbased reachability index by Jagadish [9] We run experimental evaluations of our algorithm both on generated and real-life graphs. Compared to Jagadish [9] , we obtain similar query times and reduce the index size by a factor close to 10. With these encouraging results, we compare our algorithm against a selection of non-incremental reachability index. We obtain in particular similar query time as our implementation of 2-hop, with competitive index size in real-life graphs and generated graphs of width up to 1.5 √ n.

Outline of the paper Section 2 presents the chain index obtained by combining Jagadish's index [9] with Felsner's online chain decomposition [7] ; we then build upon this algorithm in Section 3 to present our anchor-based index. We then describe the set-up for the experimental evaluation in Section 4, and the conclusions in Section 5. Additional detailed results are given in appendix.

## Simple Chain Algorithm [9, 7]

Throughout this algorithm, we maintain a chain decomposition with a list of chain identifiers, and we use the term chain both for the chain identifier and the actual set of vertices. We store, for each node u, [the identifier of] the chain containing u. We write Chains for the set of chain identifiers.

▶ Definition 4. Given a vertex v and a chain C, the top vertex of a chain C under

v is t v [C] = max{u | u ∈ C and u → * v}. We write t v [C] = -1 if no such u exists. Given a chain decomposition {C 1 , . . . , C w } of G, the top set of vertex v is the set of pairs {(C i , t v [C i ]) | 1 ≤ i ≤ w}.

The core observation for the algorithm is the following: for any u ∈ C, u is an ancestor of v if and only if u ≤ t v [C] (recall that node identifiers form a topological order on G). Indeed, the forward direction is clear since we took the maximal ancestor of v within chain C. The converse direction is obtained by transitivity: t v [C] is an ancestor of v and, since u and t v [C] are in the same chain C, u and t v [C] are comparable and u is an ancestor of

t v [C] since u ≤ t v [C]. The top vertex t v [C]

is thus sufficient to answer reachability queries (u, v) in constant time for any vertex in u ∈ C.

## Description of the index

Since we rely on the chain decomposition by Felsner [7] , we need to store the Chains list in the manifest. Furthermore, for each node v, we store:

C 0 C 1 C 2 C 3 a b c d e f g h i j u t d [C 0 ]=b t d [C 1 ]=d t d [C 2 ]=c t d [C 3 ]=a t g [C 0 ]=e t g [C 1 ]=g t g [C 2 ]=f t g [C 3 ]=a t i [C 0 ]=e t i [C 1 ]=g t i [C 2 ]=i t i [C 3 ]=a t j [C 0 ]=j t j [C 1 ]=h t j [C 2 ]=f t j [C 3 ]=a

## Figure 1

Left: A graph with a decomposition into 4 chains (C0, C1, C2, C3). Arcs are oriented left-to-right and are not drawn, only ancestor sets of a selection of nodes are depicted: the shaded area containing d represents all ancestors of d, the area containing g represents ancestors of g that are not ancestors of d, etc. Right: the top vertices for each chain and each v ∈ {d,g,i,j}. For instance, we have u→ * j since u ∈ C2 and u < f = tj [C2] the identifier of the chain containing v in G;

the set {(C, t v [C]) | C ∈ Chains and t v [C] ̸ = -1}.

The manifest size is thus W , and each index entry has size 1 + 2|t v | = O(W ). The sets t v can be stored either as sorted lists (for optimal storage) or as hashmaps (for optimal look-up). We pick the latter for the theoretical analysis, since the asymptotic memory requirement is identical. In practice, one can store the sorted lists on disk, use them directly for isolated reachability queries, or build a hashmap when queries are expected to be repeated for the same vertex.

## Answering queries

In order to test whether u is an ancestor of v, we look up the index C of the chain containing u, and return true if u ≤ t v [C]. Using a hashmap for t v , we get constant-time reachability queries.

## Node insertion

v if u = v or if u ≤ ct v [C] since any ancestor of v (beside v itself

) is an ancestor of some parent p of v. We can then assign a chain C * to v in O(W ) with Felsner's algorithm [7] , and compute t v as follows:

t v [C * ] = v, and t v [C] = ct v [C] for C ̸ = C * .

The complexity for inserting v is thus dominated by the computation of ct v in O(W δ(v)). Note that for high-degree graphs (δ(v) > W ), this complexity can be reduced to O(W 2 +δ(v)) by considering only the top-most parent p in each chain.

## Our Anchor-based Algorithms

We can now present our anchor-based approach, aiming at reducing the index size to a minimum while keeping logarithmic queries. We present first the index itself, followed by two strategies for picking anchors, and finally some possible extensions for specific use-cases.

## Index construction

We introduce the notion of anchor of a node v, denoted anc(v). It can either be an ancestor of v other than v itself, or anc(v) = ⊥ when there is no suitable ancestor. As required by the incremental setting, the anchor is picked upon node insertion and cannot be changed

⊥ C 0 C 1 C 2 C 3 a b c d e f g h i j u t ⊥ d [C 0 ]=b t ⊥ d [C 1 ]=d t ⊥ d [C 2 ]=c t ⊥ d [C 3 ]=a t d g [C 0 ]=e t d g [C 1 ]=g t d g [C 2 ]=f t g i [C 2 ]=i t g j [C 0 ]=j t g j [C 1 ]=h

Figure 2 Left: The graph from Figure 1 , with additional anchor information drawn as bended arcs (e.g. anc(g) = d). The shaded areas are thus exactly the restricted ancestor sets of d, g, i and j. For instance, AL(j) = [j, g, d] and ad(j) = 3. Right: the restricted top sets of the same vertices, which are subsets of the ones depicted in Figure 1 , with much less redundancies. Here we have u→ * j since u ∈ C2 and u < f = t d g [C2] with g = anc(j).

afterwards. We discuss in the next section several anchor-picking strategies. We define the Anchor-List as follows:

AL(⊥) = [] and AL(v) = [v] + AL(anc(v)) for any node v. The anchor-depth of v, denoted ad(v) is the length of AL(v), and ad(G) = max(ad(v) | v ∈ V ).

Then, the anchor is used to shrink the index, as we define the following restricted top set (see also Figure 2 ).

▶ Definition 5. Given a vertex v, a chain C and an anchor a, the restricted ancestor set of v with anchor

a is R a v = {u | u → * v and u ̸ → * a} if a ̸ = ⊥, R a v = {u | u → * v} otherwise. The restricted top vertex of chain C under v with anchor a is t a v [C] = max{u | u ∈ C, u ∈ R a v } (-1 if no such u exists) Given a chain decomposition {C 1 , . . . , C w } of G, the restricted top set of vertex v with respect to anchor a = anc(v) is the set of pairs t a v = {(C i , t a v [C i ]) | 1 ≤ i ≤ w, t a v [C i ] ̸ = -1}.

## Description of the index

For each node v, we store the identifier of the chain containing v in G, the anchor anc(v), and the restricted top set t anc(v) v . Note that the worst-case index size per node remains O(W ). However, if the restricted ancestor set is small, then we also have a useful bound:

|t anc(v) v | ≤ |R anc(v) v |.

Answering queries In order to test whether u is an ancestor of v, we look-up the index C of the chain containing u and compute t v [C] using the following recurrence (as before, u is an ancestor of v if and only if u < t v [C]):

t v [C] =        t anc(v) v [C] if t anc(v) v [C] ̸ = -1 -1 if t anc(v) v [C] = -1 and anc(v) = ⊥ t anc(v) [C] otherwise

The recurrence takes up to ad(v) iterations since in the worst case the whole anchor list of v needs to be visited, so the running time becomes O(ad(v)).

In case of successive queries with the same vertex v, values t v [C] can be cached using O(W ) temporary memory. Over N tests, only min(N, W ) different values of t v [C] need to be computed, yielding an amortized time of O(1 + min(1, W N )ad(v)) per test, thus converging to O (1) . Such a cache can also speed up consecutive tests with different vertices, since it is common for different vertices to share the same anchor.

## Node insertion

As in the simple chain algorithm, upon inserting v, we assign a chain to v, compute the top sets t p of the parents of v and combine them into the top set t v . The bottleneck here is the computation of the sets t p , since each has size W and each top vertex takes time O(ad(p)), so we need O(W δ(v)ad(G)) in total.

We then compute the anchor of v (using t v for constant-time ancestor tests with respect to v if necessary). Finally, we have t

anc(v) v [C] = -1 if t v [C] → * anc(v) and t anc(v) v [C] = t v [C]

otherwise. This step requires N = W ancestor tests with anc(v), which are thus performed in time O(W ad(G)).

## Picking Anchors

An ideal anchor-picking strategy would satisfy the following criteria: memory optimization: minimize the number of different chains in the restricted ancestor set of v (so this set should be as small as possible) query time optimization: minimize the length of the anchor chain (so the restricted ancestor sets should be large enough) 0 Figure 3 Example of Anchor Strategy 2 on a simple left-to-right path of length 2302. Anchors are depicted with bended blue arcs, and the base-10 power of each node is given below (e.g. node 2000 has power 3 since 2000 ≥ 2.10 3 > 1999).

We introduce two strategies, both of them aiming at logarithmic-size anchor chains with near-constant average canonical set size. We further introduce parameterizations of both strategies that help improve the query time for the first and index size for the second.

## Record-based anchors

In this strategy, we assign a fixed random score to each node (chosen independently and uniformly at random in, say, [0, 1]). The overall invariant is that the score of the anchor should be higher than the score of the node. In simplified settings (see Lemma 7) below, this guarantees a log(n) bound on the anchor chain length with high probability. Within this constraint, we aim at minimizing the number of chains in R a v .

▶ This strategy is intended as a sub-linear approximation of the ideal strategy picking an anchor with higher score than v and minimal size of |t a v |. Intuitively, for most nodes, the anchor is selected among the parents and the restricted ancestor set is thus minimized (and the restricted top set has often size 1 or 2). For nodes with high scores, the restricted ancestor set is larger, but anc(u) is much closer to the sources of the DAG, and has itself a higher score, so the anchor list should have a bounded length.

## ▶ Proposition 6. For any constant D, the query time with Strategy 1 is O(1)

Proof. By construction, ad(v) ≤ D for all v, so the query time under this strategy is at most

O(D) = O(1

## Power-based anchors

In this strategy, we do not use random scores, but instead keep track of the number of ancestors (hereafter called rank) of nodes as they are inserted. Whenever the rank passes a larger power of some integer B, the node is more likely to have a large restricted ancestor set and to be an anchor for future nodes; however in most cases the nodes have a restricted ancestor set of size ≤ B.

▶ Definition 8. Let v be a node. Write rank(v) for the number of ancestors of v, and lp(v) for the parent p of v maximizing rank(p) (ties are broken arbitrarily, we write lp(v) = ⊥ for source nodes; we further write rank(⊥) = 0). Given an integer B, the base-B power of v, denoted π B (v) is the largest integer π such that there exists an integer x with rank(v) ≥ xB π > rank(lp(v)).

## ▶ Anchor Strategy 2 (With base B). For any v, define anc(v) as the first node

a of AL(lp(v)) such that π B (v) ≤ π B (a).

Consider for example the path graph sketched in Figure 3 . The rank of each node is depicted above each drawn node, so there are 2302 nodes (we use rank(v) as a vertex identifier as well, corresponding to an insertion order starting at 1). The anchor list of node 2302 is depicted: 2300, 2200, 2100, 2000, 1000) . In this graph, the maximum ad(v) is reached for v = 1999 (ad(v) = 19). Note that most nodes (those that are not multiple of 10) have a trivial restricted ancestor set (containing the single node v), so the restricted set of chain tops is a singleton for them, even if the graph is somehow decomposed into multiple chains.

AL[2302] = (2301,

Under this strategy, we can prove a logarithmic (deterministic) upper bound on the anchor depth of each node, as well as an upper bound on the restricted ancestor set of all nodes with small power. ▶ Lemma 9. For any v we have |R

anc(v) v | ≤ B π B (v)+1 and ad(v) ≤ B⌊log(rank(v))⌋. Proof. Let (v 0 = v, v 1 , v 2 , . . . , v ℓ = ⊥) be the list of nodes defined with v i+1 = lp(v i ) until a source is reached.

Let p, q be the smallest indices > 0 such that π B (v p ) ≥ π B (v) and π B (v q ) > π B (v) (p = ℓ and/or q = ℓ if no such index exists). Clearly p ≤ q. Also, note that anc(v) = v p : indeed, v p is necessarily the anchor of v p-1 , then it is in the anchor list of each v i for i from p -1 to 1, so it is picked as the anchor of v.

Let x = ⌊rank(v)/B π B (v)+1 ⌋, we show by induction that xB π B (v)+1 ≤ rank(v i ) < (x + 1)B π B (v)+1 for all 0 ≤ i ≤ q. This is by definition of x for i = 0. For any 0 < i < q, note that we have π

B (v i ) ≤ π B (v). Thus, xB π B (v)+1 ≤ rank(v i+1 ) < (x + 1)B π B (v)+1 by definition of π B (v i ).

v i = anc(v) = v p , xB π B (v)+1 ≤ rank(anc(v)) ≤ rank(v) < (x + 1)B π B (v)+1 , so |R anc(v) v | = rank(v) -rank(anc(v)) ≤ B π B (v)+1 .

Consider now v p , and assume that π B (v p ) = π B (v), then v p ̸ = v q , and the anchor of v p is necessarily some vertex in (v p+1 , . . . v q ). Repeating this process, we have AL(v) = (v, v p0 = v p , v p1 , . . .) + AL(v q ), where each v pi satisfies π B (v pi ) = π B (v). Thus, for each i there is an integer x -B ≤ y i < x such that rank(v pi+1 ) < y i B π B (v) ≤ rank(v pi ). Thus, there are at most B such vertices v pi , and ad(v) ≤ B + ad(v q ).

We can now show ad(v) ≤ B⌊log B (rank(v))⌋. More precisely, we show by induction that ad(v) ≤ B(⌊log v) , and necessarily anc(v) = ⊥, so ad(v) = 0. Now for any other v, define v q as above (with rank(v q ) < rank(v) and π B (v q ) > π B (v); by induction

B (rank(v))⌋ -π B (v)). Indeed, π B (v) ≤ log B (rank(v)) for any v by definition. For a vertex v with π B (v) = ⌊log B (rank(v))⌋, rank(lp(v)) < B π B (

ad(v q ) ≤ B(⌊log B (rank(v q ))⌋ -π B (v q )) ≤ B(⌊log B (rank(v))⌋ -(π B (v) + 1)) = B(⌊log B (rank(v))⌋ -π B (v)) -B so ad(v) ≤ ad(v q ) + B ≤ B(⌊log B (rank(v))⌋ -π B (v)). ◀

## Possible extensions

We present two possible extensions to this algorithm for specific use cases, not covered by the experimental evaluation.

## Distributed node creations

If multiple agents may insert nodes in parallel, the main difficulty is to maintain a correct chain decomposition. Once this difficulty is overcome, each agent may compute the anchor and restricted top vertices for each node they insert, then publish the index entries along with the rest of the node data. This can in particular be useful in VCS settings where commits are decentralized.

A simple solution to maintain a chain decomposition is to ensure that any chain is extended by at most one agent. For instance, if Alice needs to insert a node u and has no available chain for u, then a new chain is spawned for u, and only Alice is "allowed" to insert new nodes in this chain. Felsner's algorithm [7] can be run by each agent independently, each with their own disjoint set of chain heads.

## 2-way insertions

In some settings, it can be desirable to insert nodes either as sources or sinks. For instance, if a server holds a long list of events, and a client needs to retrieve in priority the most recent events. Then the client will progressively download events starting from the most recent, but new events may also occur during this process, and need to be inserted on the other side of the graph.

A possible approach for this scenario would be to maintain 2 disjoint graphs, each with its own chain decomposition to perform reachability queries within each side. For queries spanning both sides of the graph, we further store, for each node, the lowest vertex in each chain of the other side at the time this vertex is created (or, at least, those lowest vertices that are not already stored in the anchor list). Given a reachability query between u and v, we look for the chain of v within the anchor list of u, and for the chain of u within the anchor list of v. Overall, the index size remains linear in the graph width, and query time should be multiplied by 2 for such wide queries. up to 1024 semaphores. Considering 2-hop, the degree heuristic indeed reduces significantly the worst-case time and memory.

## Detailed comparisons

We choose the following four algorithms for more extensive performance analysis. Our Anchor algorithms with strategy 1 (D = 64) and strategy 2 (B = 256) are the two "extreme" algorithms in the memory/time trade-off. We also include the original chain algorithm [9] , as well as the 2-hop algorithm with degree heuristic, giving the best performances among literature algorithms on our benchmark. Figure 5 helps compare these algorithms for each criteria as a function of each graph parameter. As mentioned already, the memory requirements for the original chain algorithm are prohibitive, even for the smallest graph width, however its query and indexing times remain optimal for all dimensions. The memory requirements for our anchor-based heuristics are comparable with those of 2-hop in this favorable setting with bounded graph width, and queries remain an order of magnitude faster. Considering the degree of the graph, it can be seen that it mainly affects the indexing time (since all algorithms need to visit each arc at least once); however, it does not have a significant impact on the index performances.

On CARDS dataset Figure 7 shows the performances of our Anchor algorithm (with the lowest memory needs, i.e. Strategy 2 with B = 256) compared with 2-Hop. Unsurprisingly, the worst-case query times appear for 2-hop. Considering memory, there appear to be many very simple graphs (e.g. with isolated nodes or small paths): on such graphs, the anchor algorithm's memory is dominated by constant-size overheads (chain assignments, anchors, powers, etc.) rather than chain tops themselves, while 2-hop has no such overhead and also maintains very short hub lists. Detailed results are given in 2 × 10 3 3 × 10 3 4 × 10 3 Query time (ms)

## Conclusions

We can see that strategy 2 (with a large enough value of B) has comparable or lower memory needs than 2-hop for all values of k up to 1.5 √ N . Compared to the original chain algorithm, we maintain bounded query and indexing times (within a factor 2 of the original), but improve by a factor 10 the memory requirements.

Performance with a real-life dataset indicates that our proof-of-concept algorithm performs similarly to our implementation of 2-hop, within the same order of magnitude.

Clearly, our benchmark does not cover all existing algorithms for the reachability problem, nor does it include the most efficient ones. The generated graphs are also very constrained, in order to precisely see the limits of each algorithm. The overarching goal is to ensure that performances are within the same order of magnitude as standard algorithms, while introducing the incremental feature required in many applications. A more precise benchmark would need to simulate real-life operations such as rollbacks, cache management, concurrent access, etc. where the incremental feature alone can save orders of magnitude in index maintenance. We hope our work can help introduce efficient reachability indexes in real-world applications, instead of a slow DFS, to help them scale up to larger graphs. 2 Details of the CARDS dataset [13] . There are 18 families split into 4 main types: VCS graphs, package dependencies, library dependencies, and miscellaneous. We limited to 20 graphs per family and 100 000 nodes per graph. Each result is an average over all graphs of the family. The reachability ratio is the proportion of pairs of nodes {u, v} such that u → * v. The width is the one computed by Felsner's algorithm [7] .

Upon insertion of node v, we first compute the combined top vertices of the parents of v, defined as ct v [C] = max{t p [C] | p → v}. With this array we can answer reachability queries for v in constant time. Indeed, for a node u in chain C, u is an ancestor of

With maximum depth D ∈ N ∪ {+∞}). For any v, let S = p→v {a | a ∈ AL(p) and score(a) > score(v)}. If S is not empty, let a ∈ S minimizing |t a v |. Choose anc(v) = a if ad(a) < D. In any other case, choose anc(v) = ⊥.

Figure 3 Example of Anchor Strategy 2 on a simple left-to-right path of length 2302. Anchors are depicted with bended blue arcs, and the base-10 power of each node is given below (e.g. node 2000 has power 3 since 2000 ≥ 2.10 3 > 1999).

Figure 4 Memory and query time for each algorithm as the graph dimension grows.

Figure 6Number of chains produced by Felsner's algorithm (W ) [7] compared to the actual width of the graph (k) for generated random graphs. Although W = O(k 2 ) in the worst case, in our setting we have W = 1.85k on average, and W ≤ 2.53k for all graphs.

al.] 2-hop (degree)

Figure 7Performances of Anchor and 2-hop on 97 truncated graphs from the CARDS dataset [13] . Each dot represents one algorithm execution on one graph of the dataset. Unsurprisingly, the worstcase query time appear for 2-hop

offers an incremental index with O(1) query time and O(W ) memory per node. We propose an improved version of this algorithm based on two anchor strategies, yielding a much lighter index while retaining incrementality. The query time becomes O(log n) in the most-compressed version and can be reduced to O(1) depending on the desired time/memory trade-off. The theoretical memory upper bound remains O(W ) in the worst case.

Table 2 in appendix. Average performances of all compared algorithms over the 30 largest graphs in the benchmark (N ≥ 90 000, k ≥ 900) Algorithm | Query (ms) Memory (ints/ node) Indexing (ms per node) [Jagadish] Chains only | 0.002 | 2770.697 | 1.614 Anchor 1 (D=+∞) | 0.004 | 498.900 | 8.085 Anchor 1 (D=64) | 0.003 | 498.602 | 7.778 Anchor 2 (B=2) | 0.004 | 363.158 | 2.737 Anchor 2 (B=32) | 0.004 | 236.599 | 4.035 Anchor 2 (B=256) | 0.005 | 193.859 | 5.568 [Cohen et al.] 2-hop (degree) | 0.070 | 283.423 | 36.269 [Cohen et al.] 2-hop (rand) | 0.099 | 428.571 | 82.426 [Su et al.] BFL (A=1024) | 0.261 | 32.000 | 0.008 [Su et al.] BFL (A=256) | 0.744 | 8.000 | 0.007

## References

Efficient management of transitive relationships in large data and knowledge bases Rakesh Agrawal Alexander Borgida Hosagrahar Visvesvaraya Jagadish ACM SIGMOD Record 18 2 1989 Rakesh Agrawal, Alexander Borgida, and Hosagrahar Visvesvaraya Jagadish. Efficient man- agement of transitive relationships in large data and knowledge bases. ACM SIGMOD Record, 18(2):253-262, 1989.

Fast exact shortest-path distance queries on large networks by pruned landmark labeling Takuya Akiba Yoichi Iwata Yuichi Yoshida 10.1145/2463676.2465315 Proceedings of the 2013 ACM SIGMOD International Conference on Management of Data, SIGMOD '13 the 2013 ACM SIGMOD International Conference on Management of Data, SIGMOD '13 New York, NY, USA Association for Computing Machinery 2013 Takuya Akiba, Yoichi Iwata, and Yuichi Yoshida. Fast exact shortest-path distance queries on large networks by pruned landmark labeling. In Proceedings of the 2013 ACM SIGMOD International Conference on Management of Data, SIGMOD '13, page 349-360, New York, NY, USA, 2013. Association for Computing Machinery. doi:10.1145/2463676.2465315.

On-line chain partitions of orders: A survey Bartlomiej Bosek Stefan Felsner Kamil Kloch Tomasz Krawczyk Grzegorz Matecki Piotr Micek 10.1007/S11083-011-9197-1 Order 29 1 2012 Bartlomiej Bosek, Stefan Felsner, Kamil Kloch, Tomasz Krawczyk, Grzegorz Matecki, and Piotr Micek. On-line chain partitions of orders: A survey. Order, 29(1):49-73, 2012. URL: https://doi.org/10.1007/s11083-011-9197-1, doi:10.1007/S11083-011-9197-1.

An efficient algorithm for answering graph reachability queries Yangjun Chen Yibin Chen IEEE 24th International Conference on Data Engineering IEEE 2008. 2008 Yangjun Chen and Yibin Chen. An efficient algorithm for answering graph reachability queries. In 2008 IEEE 24th International Conference on Data Engineering, pages 893-902. IEEE, 2008.

Reachability and distance queries via 2-hop labels Edith Cohen Eran Halperin Haim Kaplan Uri Zwick SIAM Journal on Computing 32 5 2003 Edith Cohen, Eran Halperin, Haim Kaplan, and Uri Zwick. Reachability and distance queries via 2-hop labels. SIAM Journal on Computing, 32(5):1338-1355, 2003.

A decomposition theorem for partially ordered sets R P Dilworth Annals of Mathematics 51 1 1950 R. P. Dilworth. A decomposition theorem for partially ordered sets. Annals of Mathematics, 51(1):161-166, 1950. URL: http://www.jstor.org/stable/1969503.

On-line chain partitions of orders Stefan Felsner 10.1016/S0304-3975(96)00204-6 Theor. Comput. Sci 175 2 1997 Stefan Felsner. On-line chain partitions of orders. Theor. Comput. Sci., 175(2):283-292, 1997. doi:10.1016/S0304-3975(96)00204-6.

Note on dilworth's decomposition theorem for partially ordered sets Delbert Ray Fulkerson Proceedings of the American Mathematical Society 7 the American Mathematical Society 7 AMS 1956 Delbert Ray Fulkerson. Note on dilworth's decomposition theorem for partially ordered sets. In Proceedings of the American Mathematical Society 7.4, pages 701-702. AMS, 1956. URL: https://api.semanticscholar.org/CorpusID:119499686.

A compression technique to materialize transitive closure H V Jagadish 10.1145/99935.99944 ACM Trans. Database Syst 15 4 December 1990 H. V. Jagadish. A compression technique to materialize transitive closure. ACM Trans. Database Syst., 15(4):558-598, December 1990. doi:10.1145/99935.99944.

Fast reachability using DAG decomposition Giorgos Kritikakis Ioannis G Tollis 10.4230/LIPICS.SEA.2023.2 doi: 21st International Symposium on Experimental Algorithms Loukas Georgiadis SEA; Barcelona, Spain LIPIcs 2023. July 24-26, 2023. 2023 265 Schloss Dagstuhl -Leibniz-Zentrum für Informatik Giorgos Kritikakis and Ioannis G. Tollis. Fast reachability using DAG decomposition. In Loukas Georgiadis, editor, 21st International Symposium on Experimental Algorithms, SEA 2023, July 24-26, 2023, Barcelona, Spain, volume 265 of LIPIcs, pages 2:1-2:17. Schloss Dagstuhl - Leibniz-Zentrum für Informatik, 2023. URL: https://doi.org/10.4230/LIPIcs.SEA.2023.2, doi:10.4230/LIPICS.SEA.2023.2.

Dbl: Efficient reachability queries on dynamic graphs Qiuyi Lyu Yuchen Li Bingsheng He Bin Gong Database Systems for Advanced Applications: 26th International Conference, DASFAA 2021 Taipei, Taiwan Springer April 11-14, 2021. 2021 26 Qiuyi Lyu, Yuchen Li, Bingsheng He, and Bin Gong. Dbl: Efficient reachability queries on dynamic graphs. In Database Systems for Advanced Applications: 26th International Conference, DASFAA 2021, Taipei, Taiwan, April 11-14, 2021, Proceedings, Part II 26, pages 761-777. Springer, 2021.

Reachability querying: Can it be even faster Jiao Su Qing Zhu Hao Wei Jeffrey Xu Yu IEEE Transactions on Knowledge and Data Engineering 29 3 2016 Jiao Su, Qing Zhu, Hao Wei, and Jeffrey Xu Yu. Reachability querying: Can it be even faster? IEEE Transactions on Knowledge and Data Engineering, 29(3):683-697, 2016.

CARDS: A collection of package, revision, and miscellaneous dependency graphs Euxane Tran-Girard Laurent Bulteau Pierre-Yves David 10.5281/zenodo.14245890 22nd International Conference on Mining Software Repositories (MSR) Ottawa, Canada 2025 To appear Euxane Tran-Girard, Laurent Bulteau, and Pierre-Yves David. CARDS: A collection of package, revision, and miscellaneous dependency graphs. In 22nd International Conference on Mining Software Repositories (MSR), Ottawa, Canada, 2025. To appear. Download at https://doi.org/10.5281/zenodo.14245890.

Reachability querying: An independent permutation labeling approach Hao Wei Jeffrey Xu Yu Can Lu Ruoming Jin Proceedings of the VLDB Endowment the VLDB Endowment 2014 7 Hao Wei, Jeffrey Xu Yu, Can Lu, and Ruoming Jin. Reachability querying: An independent permutation labeling approach. Proceedings of the VLDB Endowment, 7(12):1191-1202, 2014.

Dagger: A scalable index for reachability queries in large dynamic graphs Vineet Hilmi Yildirim Mohammed J Chaoji Zaki arXiv:1301.0977 2013 arXiv preprint Hilmi Yildirim, Vineet Chaoji, and Mohammed J Zaki. Dagger: A scalable index for reachability queries in large dynamic graphs. arXiv preprint arXiv:1301.0977, 2013.

Reachability queries on large dynamic graphs: a total order approach Andy Diwen Zhu Wenqing Lin Sibo Wang Xiaokui Xiao Proceedings of the 2014 ACM SIGMOD international conference on Management of data the 2014 ACM SIGMOD international conference on Management of data 2014 Andy Diwen Zhu, Wenqing Lin, Sibo Wang, and Xiaokui Xiao. Reachability queries on large dynamic graphs: a total order approach. In Proceedings of the 2014 ACM SIGMOD international conference on Management of data, pages 1323-1334, 2014.

Reachability queries on large dynamic graphs: a total order approach Andy Diwen Zhu Wenqing Lin Sibo Wang Xiaokui Xiao 10.1145/2588555.2612181 Proceedings of the 2014 ACM SIGMOD International Conference on Management of Data, SIGMOD '14 the 2014 ACM SIGMOD International Conference on Management of Data, SIGMOD '14 New York, NY, USA Association for Computing Machinery 2014 Andy Diwen Zhu, Wenqing Lin, Sibo Wang, and Xiaokui Xiao. Reachability queries on large dynamic graphs: a total order approach. In Proceedings of the 2014 ACM SIGMOD International Conference on Management of Data, SIGMOD '14, page 1323-1334, New York, NY, USA, 2014. Association for Computing Machinery. doi:10.1145/2588555.2612181.