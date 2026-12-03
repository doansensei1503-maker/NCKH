Indexing Techniques for Graph Reachability Queries | ACM Computing Surveys

# Indexing Techniques for Graph Reachability Queries

Authors: Chao Zhang, Angela Bonifati, M. Tamer Özsu Authors Info & Claims

ACM Computing Surveys, Volume 58, Issue 6 Article No.: 156, Pages 1 - 35 https://doi.org/10.1145/3776737

Published: 08 December 2025 Publication History

Contents

### Abstract

We survey graph reachability indexing techniques for efficiently processing reachability queries in two popular graph models: plain graphs and edge-labeled graphs. Reachability queries determine whether a directed path exists between a source and a target vertex, forming a core class of navigational queries in graph analytics. Reachability indexes are specialized data structures that accelerate such query processing. Work on this topic goes back four decades—we include 33 of the proposed techniques. Plain graphs consist of only vertices and edges, with reachability queries checking for the existence of a path. Edge-labeled graphs extend plain graphs by adding labels to edges, and their queries further impose constraints on the labels along the path.

We categorize indexing techniques for both plain and edge-labeled graphs and discuss them based on this classification, using representative methods to illustrate key ideas. We discuss the main challenges within each category and how these might be addressed in other approaches. We conclude with a discussion of the open challenges and future research directions, along the lines of integrating reachability indexes into modern graph database management systems. This survey serves as a comprehensive resource for researchers and practitioners interested in the advancements, techniques, and challenges of reachability indexing in graph analytics.

### AI-Generated Summary (Experimental)

This summary was generated using automated tools and was not authored or reviewed by the article's author(s). It is provided to support discovery, help readers assess relevance, and assist readers from adjacent research areas in understanding the work. It is intended to complement the author-supplied abstract, which remains the primary summary of the paper. The full article remains the authoritative version of record. Click here to learn more.

Click here to comment on the accuracy, clarity, and usefulness of this summary. Doing so will help inform refinements and future regenerated versions.

To view this AI-generated plain language summary, you must have Premium access.

## 1 Introduction

Graphs play a pervasive role in modeling real-world data [67, 77], as they provide a unified paradigm to represent entities and relationships as first-class citizens. Vertices represent individual entities, while edges denote the relationships among them. Instances of graphs can be found in a variety of application domains such as financial networks [63], biological networks [57], social networks [32], knowledge graphs [43], property graphs [14], and transportation networks [9]. When dealing with data structured as graphs, one of the most intriguing queries involves determining whether a directed path exists between two vertices. This query examines the transitive relationship between entities within the network and is commonly referred to as a reachability query (\(Q_r\)). Reachability queries serve as fundamental operators in graph data processing and have found extensive practical applications [75, 76]. They are often considered the most interesting queries pertaining to graph-oriented analytics [77] due to the functionality of identification of transitive relationships and the assessment of how entities are connected in the network.

Scope. This survey provides a comprehensive technical review and analysis of the primary indexing techniques developed for reachability queries. These queries return a binary answer indicating whether a path exists between a given source and target vertex in a graph. The purpose of reachability indexes is to process such queries with minimal or no graph traversals. We focus on two distinct types of indexes according to graph types: indexes for plain graphs (focusing only on the structure of the graph) and indexes for edge-labeled graphs (additionally including labels on edges). In plain graphs, reachability queries assess the existence of a path from a source to a target, while in edge-labeled graphs, they also consider the satisfaction of specified path constraints based on edge labels. This survey is structured following this categorization.

We identify the general indexing frameworks, such as tree cover, 2-hop labeling, and approximate Transitive Closure (TC), and discuss individual techniques within these classes. This allows us to focus on specific problems and present corresponding techniques for index construction, query processing, and dynamic graph updates.

Survey structure. We begin by providing the necessary background on reachability queries in graphs (Section 2). Next, we delve into the examination of indexes for plain reachability queries (Section 3) and path-constrained reachability queries (Section 4). It is in the latter section that we consider edge labels and the evaluation of specified path constraints within the index structures. Concluding the survey, we discuss the open challenges that remain in this field (Section 5). We provide research perspectives and insights toward the development of full-fledged indexes for graph database management systems (GDBMSs).

Intended audience. The primary intention of the survey is to demystify the extensively studied indexing techniques for the communities working with graph data. Reachability indexes have been studied for four decades, and abundant optimization techniques have been proposed. However, the existing approaches have not been well characterized, and many studies are from a purely theoretical research perspective. Our categorization of index classes and identification of the main challenges in each index class can help researchers understand the current state of the research in the field and distinguish between techniques. Besides the research community, engineers involved in developing GDBMSs or working with graph data analytics can also benefit from the survey, especially for those who are seeking advanced techniques related to traversing paths in graphs. To this end, we restrict formalization to the core notations and provide a consistent running example over the analyzed indexing techniques.

Previous surveys. There exist numerous surveys related to graph data management, which focus on different aspects of graph databases, including graph data models [3, 5], graph query languages from both a theoretical perspective [8, 98] and a practical one [4], particular problems on graph pattern matching [17, 39, 61, 72, 100], RDF systems [118], the landscape of graph databases [6], system aspects of graph databases [12], and a vision on graph processing systems [77]. Although reachability queries are discussed in some of these, especially in the ones related to graph query languages, the focus is not on indexing techniques. Fletcher et al. [36] describe the indexes for graph query evaluation and briefly mention reachability indexes for plain graphs. Yu et al. [105] investigate the early indexing solutions for plain graphs, while Bonifati et al. [14] discuss in detail a few representative indexing techniques for plain graphs.

The current survey is different in that it provides a characterization of the various indexing techniques and discusses the approaches according to this characterization (Tables 1 and 2). We note that this is the first survey dedicated to indexing techniques for reachability queries with path constraints. These queries are becoming increasingly important due to their growing support in modern graph query language standards and the systems that implement them. We focus on both the basic techniques and the scalability of the approaches as graph sizes grow. Our survey targets a broader audience than previous ones, as our discussion and presentation are aided by a consistent running example with judicious use of formal notation. We identify the main characteristics across a great variety and number of indexing techniques (we cover 33 techniques developed over the last four decades). We also single out the fine-grained components and discuss in detail the problems and solutions within each.

Table 1.

| Indexing Technique | Index Class | Index Type | Input | Dynamic | Construction Time | Index size | Query Time |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Tree Cover [2] | Tree Cover | Complete | DAG | No | \(O(|V||E|)\) | \(O(|V|^2)\) | \(O(\log |V|)\) |
| Tree+SSPI [22] | Tree Cover | Partial (no FP) | DAG | No | \(O(|E|+|V|)\) | \(O(|E|+|V|)\) | \(O(|E|-|V|)\) |
| Dual labeling [44] | Tree Cover | Complete | DAG | No | \(O(|V|+|E|+|NTE|^3)\) | \(O(|V|+|E|+|NTE|^2)\) | \(O(1)\)/\(O(\log |NTE|)\) |
| GRIPP [90] | Tree Cover | Partial (no FP) | General | No | \(O(|E|+|V|)\) | \(O(|E|+|V|)\) | \(O(|E|-|V|)\) |
| Path-tree [53, 56] | Tree Cover | Complete | DAG | Yes (I& D) | \(O(|DP||E|)\)/\(O(|V||E|)\) | \(O(|DP||V|)\) | \(O((\log |DP|)^2)\) |
| GRAIL [103] | Tree Cover | Partial (no FN) | DAG | No | \(O(k(|V|+|E|))\) | \(O(k|V|)\) | \(O(k)\)/\(O(|V|+|E|)\) |
| Ferrari [80] | Tree Cover | Partial (no FN) | DAG | No | \(O(k^2|E|)\) | \(O((k+|S|)|V|)\) | \(O(k)\)/\(O(|V|+|E|)\) |
| DAGGER [104] | Tree Cover | Partial (no FN) | DAG | Yes (I& D) | \(O(k(|V|+|E|))\) | \(O(k|V|)\) | \(O(k)\)/\(O(|V|+|E|)\) |
| 2-Hop [29] | 2-Hop | Complete | General | No | \(O(|V|^4)\) | \(O(|V||E|^{1/2})\) | \(O(|E|^{1/2})\) |
| Ralf et al. [78] | 2-Hop | Complete | General | Yes (I& D) | - | - | - |
| 3-Hop [55] | 2-Hop | Complete | DAG | No | \(O(|C||V|^2|Con(\mathcal {G})|)\) | \(O(|C||V|)\) | \(O(\log |V|+|C|)\) |
| U2-hop [16] | 2-Hop | Complete | DAG | Yes (I& D) | - | - | - |
| Path-hop [18] | 2-Hop | Complete | DAG | No | - | - | - |
| TFL [26] | 2-Hop | Complete | DAG | No | \(O(T)\) | - | \(O(|L_{out}(s)| + |L_{in}(t)|)\) |
| DL [54] | 2-Hop | Complete | General | No | \(O(|V|(|V|+|E|)|L|)\) | - | \(O(|L_{out}(s)| + |L_{in}(t)|)\) |
| HL [54] | 2-Hop | Complete | DAG | No | \(O(H)\) | - | \(O(|L_{out}(s)| + |L_{in}(t)|)\) |
| PLL [102] | 2-Hop | Complete | General | No | \(O(|V||E|)\) | \(O(|V|\log |V|)\) | \(O(\log |V|)\) |
| TOL [116] | 2-Hop | Complete | DAG | Yes (I& D) | \(O(\sum _{i}(|E_i|+i|V_i|))\) | \(O(\sum _{i}|V_i|)\) | \(O(|L_{out}(s)| + |L_{in}(t)|)\) |
| DBL [62] | 2-Hop | Partial (mixed) | General | Yes (I) | \(O((|HS| + |LV|)(|V|+|E|))\) | \(O((|HS| + |LV|)|V|)\) | \(O(|HS| + |LV|)\)/\(O((|HS| + |LV|)(|V|+|E|))\) |
| O’Reach [46] | 2-Hop | Partial (mixed) | DAG | No | \(O((|TO|+|SV||CSV|)(|V|+|E|))\) | \(O(|V|)\) | \(O(|SV| + |TO|)\)/\(O(|V|+|E|)\) |
| IP [95, 96] | Approximate TC | Partial (no FN) | DAG | Yes (I& D) | \(O((|ME|+|HVL|)(|V|+|E|))\) | \(O((|ME|+|HVL|)|V|)\) | \(O(|ME|)\)/\(O(|ME||V|r^2)\) |
| BFL [84] | Approximate TC | Partial (no FN) | DAG | No | \(O(|BF|(|V|+|E|))\) | \(O(|BF||V|)\) | \(O(|BF|)\)/\(O(|BF||V|+|E|)\) |
| Chain Cover [48] | Chain Cover | Complete | DAG | Yes (I& D) | \(O(|V|^3)\) | \(O(|MC||V|)\) | \(O(\log |MC|)\) |
| Optimal Chain Cover [24] | Chain Cover | Complete | DAG | Yes (I& D) | \(O(|V|^2+D^{3/2}|V|)\) | \(O(D|V|)\) | \(O(\log D)\) |
| Feline [92] | - | Partial (no FN) | DAG | No | \(O(|V|\log |V|+|E|)\) | \(O(|V|)\) | \(O(1)\)/\(O(|V|+|E|)\) |
| Preach [64] | - | Partial (no FP) | DAG | No | \(O(|V|\log |V|+|E|)\) | \(O(|V|)\) | \(O(1)\)/\(O(|V|+|E|)\) |

Overview of Plain Reachability Indexes Notations: \(|NTE|\): #non-tree edges; k: #spanning trees; \(|DP|\): #disjoint paths; \(|HDV|\): #high-degree vertices; \(|MC|\): min#chains; \(|C|\): #chains; T: characteristic of the DAG (see TFL [26]); \(|L|\): size of labeling; \(|H|\): factor related to #backbones (see HL [54]); \(|BF|\): size of Bloom filter (bit); \(|ME|\): #minimum elements in MinHash; \(|HVL|\): size of a huge-vertex label (see IP [95]) r: reachability ratio; \(Con(\mathcal {G})\): transitive closure contour [55]; \(|HS|\): size of hash set; \(|LV|\): #landmark vertices; \(|TO|\): #topological orderings; \(|SV|\): #supportive vertices; \(|CSV|\): #candidates per supportive vertex; \(|V_i|\)/\(|E_i|\): #vertices or #edges visited in the i th iteration (see TOL [116]); D: width of the DAG (see Optimal Chain Cover [24]).

Table 2.

| Indexing Technique | Index Class | Path Constraint | Index Type | Input | Dynamic | Construction Time | Index size | Query Time |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Jin et al. [50] | Tree cover | Alternation | Complete | General | No | \(O(|V|^2|E|\binom{|\mathcal {L}|}{|\mathcal {L}|/2})\) | \(O(|V|^2\binom{|\mathcal {L}|}{|\mathcal {L}|/2})\) | \(O(\log |NET| + \sum _{i=1}^{|NEP|}|NT(s_i,t_i)|)\) |
| Chen et al. [25] | Tree cover | Alternation | Complete | General | No | \(O(\sum _{i}(|m_i|+b_i+\chi _i|\mathcal {L}|+\chi _ih_i))\) | \(O(\sum _{i=1}^{d}(T_i + b_i +\chi _i|\mathcal {L}| + \chi _ih_i))\) | \(O(\sum _{i=1}^{k}b_i(h^2_i + h_i|\mathcal {L}|)\) |
| Zou et al. [99, 117] | GTC | Alternation | Complete | General | Yes (I& D) | \(O(max(|V|^3,|V|^2D^d))\) | \(O(|V|^2\binom{|\mathcal {L}|}{|\mathcal {L}|/2})\) | \(O(\binom{|\mathcal {L}|}{|\mathcal {L}|/2})\) |
| Landmark index [91] | GTC | Alternation | Partial (no FP) | General | No | \(O((|V|\log |V|+|E|+2^{|\mathcal {L}|}|LV|+|NL|(|V|-k))|V|2^{|\mathcal {L}|})\) | \(O(|V|(|LV|2^{|\mathcal {L}|}+|NL|))\) | \(O(|E|+|LV|(2^{|\mathcal {L}|}+|V|))\) |
| P2H+ [70] | 2-Hop | Alternation | Complete | General | No | \(O(|E||V|^22^{2|\mathcal {L}|})\) | \(O(|V|^22^{|\mathcal {L}|})\) | \(O((|L_{out}(s)| + |L_{in}(t)|)|\mathcal {L}_0|)\) |
| DLCR [23] | 2-Hop | Alternation | Complete | General | Yes (I& D) | \(O(|E||V|^22^{2|\mathcal {L}|})\) | \(O(|V|^22^{|\mathcal {L}|})\) | \(O((|L_{out}(s)| + |L_{in}(t)|)|\mathcal {L}_0|)\) |
| RLC index [108] | 2-Hop | Concatenation | Complete | General | No | \(O(|V|^{M+1}|\mathcal {L}|+|\mathcal {L}|^M|V||E|M)\) | \(O(|V|^2|\mathcal {L}|^M)\) | \(O(|L_{out}(s)| + |L_{in}(t)|)\) |

Overview of Path-Constrained Reachability Indexes Notations: NT: partial transitive closure [50]; \(|NET|\): #non-empty entries in NT; \(|NEP|\): #non-empty pairs in NT; \(T_i\): extended spanning trees; \(b_i\): #back edges attached to \(T_i\); \(\chi _i\):#forward edges in \(T_i\); \(|m_i|\): #edges in \(T_i\) plus cross edges attached to \(T_i\); \(h_i\): max#forward edges in a path in \(T_i\); \(|LV|\):#landmark vertices; \(|NL|\):#non-landmark index entries; d: diameter of the graph; MOD: maximum outgoing degree; \(|\mathcal {L}_0|\): #edge labels in a query; M: maximum length of minimum repeats.

A preliminary and short version of the survey was presented as a conference tutorial [109], and the slides of our tutorial are available online. 1 Due to space limitations, additional materials and examples are provided in our online appendix [111].

## 2 Background

Plain graphs are graphs with only vertices and edges, denoted as \(\mathcal {G}=(V,E)\), where V is a set of vertices and E is a set of edges, e.g., Figure 1(a). Queries in plain graphs include only topological predicates. Edge-labeled graphs [4, 14] augment plain graphs by assigning labels to edges, i.e., \(\mathcal {G}=(V,E,\mathcal {L})\), where \(\mathcal {L}\) is a set of labels and each \(e \in E\) is assigned a label from \(\mathcal {L}\), e.g., Figure 1(b). Queries in edge-labeled graphs include predicates on edge labels in addition to topological predicates. Property graphs [4, 14] extend edge-labeled graphs by adding attributes as key/value pairs to vertices and edges. An example of a property graph is presented in our online appendix [111].

Fig. 1.

A plain graph (a), and an edge-labeled graph (b).

### 2.1 The Landscape of Graph Queries

Graph queries can be broadly categorized into two classes: pattern matching queries and navigational queries. Pattern matching queries define a query graph that is matched against an input data graph. Matching triangles is a notable instance of pattern matching. An example query is to find vertices \(\lbrace x,y,z\rbrace\) in the edge-labeled graph in Figure 1 such that the following patterns can be satisfied: \((x,\texttt {follows}, y)\), \((x,\texttt {follows}, z)\), and \((y,\texttt {worksFor}, z)\). \(\lbrace A,L,D\rbrace\) is a triple of such vertices in Figure 1. Navigational queries define a mechanism (usually a regular expression) that will be used to guide the navigation in the input graph. An example of a navigational query is to find all the direct and indirect friends of person A in Figure 1(b), where the query searches for friends of A and also the friends of the friends of A, and so on. Navigational queries are clearly more expressive than pattern matching queries as they include recursion. We note that both pattern matching and navigational queries can be defined on plain graphs, edge-labeled graphs, and property graphs. Reachability queries are subclasses of navigational queries that will be elaborated on. We refer readers to the recent survey [14] on graph query languages.

Since this survey is on reachability indexes, we focus on navigational queries. The most notable navigational queries are regular path queries [1, 4] on edge-labeled graphs. Such queries inspect the input graph to retrieve paths of arbitrary length between two vertices, and the visited paths should satisfy the constraints specified by regular expressions based on edge labels. Regular path queries are a subclass of path queries, and path queries can have more complex path constraints, e.g., checking the relationships between the sequences of edge labels in paths [7]. We note that there are a few additional types of navigational queries, e.g., where the navigation is through repeated trees or graph patterns [14]. In addition, it is also possible to combine regular path queries with graph patterns to define a query graph including paths with regular expressions as path constraints, which is known as navigational graph pattern [4].

Regular path queries can be classified according to query types and edge directions on paths [4].

Boolean: These queries take a pair of source and target vertices and a regular expression as input and return only True or False, indicating the existence of the path between the source and the target, which can satisfy the constraint imposed by the regular expression. Boolean queries are also known as path-existence queries [4] or path-finding queries [89].

Nodes: These queries take a regular expression as input and return pairs of source and target vertices such that the path between them satisfies the query constraint. If the source (or the target) vertex is fixed in the queries, only a list of target (source) vertices is returned.

Path: These queries are similar to the node queries, but also return the full paths.

Regular path queries are usually defined on edge-labeled graphs that are directed graphs (each edge has a specific direction). Practical graph query languages such as SQL/PGQ [31], GQL [31], and openCypher [88] allow specifying the directions of edges in paths that the queries need to retrieve. Connectivity queries [38] ignore the direction of the edges in a path. Reachability queries [4, 105] require each edge in the path to have the same direction. Finally, in two-way queries [4, 13, 19, 20] every two contiguous edges in the path have opposite directions. In this survey, we focus on reachability queries that return Boolean results, which are recognized as the most fundamental type of regular path queries [4].

### 2.2 Plain Reachability

Reachability queries in plain graphs are known as plain reachability queries. Plain reachability query \(Q_r(s,t)\) has source vertex \(s\in V\) and target vertex \(t\in V\) as input arguments and checks whether there exists a path from s to t in \(\mathcal {G}\). For instance, in Figure 1(a), \(Q_r(A,G)=True\) because of the path \((A,D,H,G)\).

A naive way to process plain reachability queries is to use a graph traversal method, e.g., breadth-first traversal (BFS), depth-first traversal (DFS), or bidirectional breadth-first traversal (BiBFS). Such traversal methods do not require any offline computation cost. However, their online query processing cost might be high as the traversal can visit a large portion of the input graph. A naive form of indexing for plain reachability queries is the TC [2], which is costly to compute and materialize. Even though the online query processing cost with a TC is negligible, it is unfeasible in practice due to high time complexity.

### 2.3 Path-Constrained Reachability

Reachability queries with path constraints in edge-labeled graphs are referred to as path-constrained reachability queries. Compared to plain reachability queries, a path-constrained reachability query \(Q_r(s,t,\alpha)\) has an additional argument \(\alpha\), which is a regular expression based on edge labels. We consider the basic regular expression in this survey. More precisely, \(\alpha\) has edge labels as literal characters, and concatenation ‘\(\cdot\)’, alternation ‘\(\cup\)’, and the Kleene operators (star ‘\(*\)’ or plus ‘\(+\)’) as meta-characters. The grammar of \(\alpha\) is \(\alpha :: = l| \alpha \cdot \alpha | \alpha \cup \alpha | \alpha ^+ | \alpha ^*\). \(Q_r(s,t,\alpha)\) checks not only whether there exists a path from s to t, but also whether the path can satisfy the path constraint specified by \(\alpha\), i.e., whether the sequence of edge labels in the path from s to t forms a word in the language of the regular expression \(\alpha\). For instance, path constraint \(\alpha =(\texttt {friendOf}\cup \texttt {follows})^*\) enforces that the path from s to t can only contain edges of labels friendOf or follows, and \(Q_r(A,G,\alpha)=False\) in Figure 1(b) because every path from A to G must include worksFor. Path-constrained reachability queries are a subclass of regular path queries [33], as they only determine the existence of a path that satisfies a given constraint, whereas regular path queries can additionally return the source and target nodes of such paths.

The approaches for processing regular path queries can be used to process path-constrained reachability queries, e.g., building a finite automaton according to \(\alpha\) and using the finite automaton to guide an online traversal. We note that the path semantics need to be specified for processing such queries. In practice, arbitrary path semantics have been widely adopted, e.g., SPARQL 1.1 [83]. Due to the presence of Kleene operators in \(\alpha\), path-constrained reachability queries are inherently recursive, which are known to be computationally expensive. Another naive approach for processing path-constrained reachability queries is precomputing a generalized transitive closure (GTC) [50, 108]. It records for any pair of vertices \((s,t)\), not only whether t is reachable from s, but also the information related to edge labels on the paths from s to t, which is necessary for evaluating the path constraint \(\alpha\). However, GTCs are even more expensive to compute than TCs, which are already known to be computationally expensive. Thus, precomputing GTCs is not feasible in practice.

### 2.4 Reachability Indexes

Reachability indexes are non-trivial data structures that can effectively compress naive indexes, i.e., TCs or GTCs, and can also be efficiently computed. In addition, query processing using reachability indexes can be more efficient than the approaches based on graph traversals. The core intuition behind designing reachability indexes is to strike a balance between offline index construction and online query processing, aiming to optimize the overall cost in answering reachability queries. According to the types of reachability queries, there exist plain reachability indexes [2, 16, 18, 22, 24, 26, 29, 44, 46, 47, 48, 54, 55, 56, 62, 64, 73, 74, 78, 80, 84, 90, 92, 95, 102, 103, 104, 116] and path-constrained reachability indexes [23, 25, 50, 70, 91, 108, 117]. A taxonomy of reachability problems and the corresponding index classes is presented in Figure 2. We further categorize plain reachability indexes and path-constrained reachability indexes in Tables 1 and 2, respectively.

Fig. 2.

Taxonomy of reachability problems and their corresponding indexing classes. The details of each reachability index are presented in Tables 1 and 2, respectively.

## 3 Plain Reachability Indexes

Most of the indexes can be grouped into index classes according to the underlying classes with a few additional techniques. The three main classes are: Tree cover [2]; 2-Hop labeling [29]; Approximate Transitive Closure [95]. These indexes can be further characterized according to 4 metrics (Table 1). We provide a detailed explanation of each column in the table.

The index class column indicates the main class of the indexing approach: tree cover, 2-hop, approximate TC, and chain cover. A few other approaches also exist, which have specific designs that are different from these main classes.

The index type column indicates whether an indexing approach is a complete index or a partial index. A complete index records all the reachability information in the graph such that queries can be processed by using only index lookups. In contrast, a partial index records only partial information such that query processing might need to traverse the input graph. Partial indexes can be further classified into partial indexes without false positives and partial indexes without false negatives, indicated by no FP and no FN, respectively. In the first subclass, if index lookups return True, the query result True can be immediately returned as the index does not contain false positives. Otherwise, graph traversals are needed for query processing. Techniques in the second subclass work in the opposite way, i.e., graph traversals can be avoided if the index lookups return False.

The input column indicates whether an indexing approach assumes a directed acyclic graph (DAG) or a general graph as input. Assuming a DAG as input is not a major issue in terms of query processing in static graphs, as an efficient reduction can be used (see details in Section 3.1.1).

The dynamic column indicates whether an indexing approach can handle dynamic graphs with updates. There exist two types of dynamic graphs: fully dynamic graphs with both edge insertions and deletions indicated by I&D, and insertion-only graphs with only edge insertions indicated by I. We note that although assuming DAG as input is not a major issue for query processing on static graphs, that assumption becomes a major bottleneck in maintaining indexes on dynamic graphs. This is because indexing techniques designed with the DAG assumption have to deal with the problem of maintaining strongly connected components (SCCs), which can be computationally expensive.

The construction time, index size, and query time columns reflect the complexity of each approach. Due to space constraints, a detailed discussion is provided in the online appendix [111].

### 3.1 Tree-Cover-Based Indexes

In the tree cover index (original paper: [2]), each vertex is assigned one or more intervals, and queries are processed by using intervals of the source and target vertices. The intervals are obtained based on spanning trees of the input graph, followed by specifically addressing non-tree edges. There have been a number of proposals that fall under this class [22, 44, 53, 56, 80, 90, 103, 104]. These sometimes differ in the computation of the vertex intervals.

#### 3.1.1 The Approach.

The tree cover index is computed in three steps: (i) Transforming a general graph (potentially) with cycles to a DAG; (ii) Computing spanning trees and the interval labeling over this DAG; (iii) Hooking up roots of spanning trees and indexing non-tree edges.

Transformation. A general graph is transformed into a DAG by identifying all the SCCs and selecting a representative vertex in each SCC. We use \(Rep(v)\) to denote the representative of v in the SCC containing v. After the transformation, every edge \((u,v)\) in the general graph is transformed into an edge \((Rep(u),Rep(v))\) in the resulting DAG. For instance, the general graph in Figure 1(a) is transformed into the DAG in Figure 3, where \(Rep(G)=Rep(I)=Rep(B)=B\). Then, the edge \((H, G)\) in Figure 1(a) is kept as the edge \((H, B)\) in Figure 3. The transformation can be done in \(O(|V|+|E|)\) time using Tarjan’s SCCs algorithm [87]. Thus, most plain reachability indexes in the literature assume DAGs as input since generalization is trivial.

Fig. 3.

The DAG obtained by transforming the plain graph in Figure 1(a).

Query reduction with the transformation. A reachability query on the general graph can be reduced to a corresponding query on the DAG, i.e., a query \(Q_r(s,t)\) in the general graph is reduced to a query \(Q_r(Rep(s),Rep(t))\) The case of \(Rep(s)=Rep(t)\) indicates that s and t belong to the same SCC. Thus, t is reachable from s. Otherwise, the query needs to be processed on the DAG.

Spanning trees and the interval labeling. The tree cover approach first computes the spanning trees in the DAG and then computes the interval labeling according to the spanning trees. For the DAG in Figure 3, a corresponding spanning tree is presented in Figure 4. The interval labeling can be efficiently computed and is able to include all the reachability information in the spanning tree. Specifically, the interval labeling assigns an interval to each vertex v in the tree, which is computed based on a postorder traversal from the root in the tree. Let \(\mathcal {L}_v=[a_v,b_v]\) be the interval assigned to vertex v. Then, the second endpoint \(b_v\) is the postorder number of v, and the first endpoint \(a_v\) is the lowest postorder number of all the descendants of v in the tree. In Figure 4, we present the intervals that are computed based on the postorder traversal from root A.

Fig. 4.

The spanning tree of the DAG in Figure 3 and the interval labeling of the spanning tree.

Query processing with the interval labeling. Reachability query \(Q_r(s,t)\) can be processed by checking whether \(b_t\in [a_s,b_s]\). The intuition is processing \(Q_r(s,t)\) by checking whether the subtree rooted at s in the spanning tree contains t, and the intervals assigned to s and t encode sufficient information for such a checking. Consider the query \(Q_r(A, B)\). The postorder number of B is contained in the interval of A as \(8\in [0,10]\). Thus, \(Q_r(A, B)=True\). We note \(Q_r(s,t)\) can also be processed by checking whether the interval of s subsumes the interval of t, e.g., \(\mathcal {L}_B\subseteq \mathcal {L}_A\) as \([5,8] \subseteq [0,10]\). These two approaches are essentially equivalent.

Limitations of interval labeling. Two major problems arise with the interval labeling approach: (i) To assign an interval to every vertex in the graph, it may be necessary to construct a spanning forest, i.e., a set of spanning trees that together cover all the vertices; (ii) Interval labeling can only cover the reachability information through paths in a spanning tree.

Hooking up roots of spanning trees. The implication of the first problem is the following. If interval labeling is computed independently for each spanning tree, then the intervals cannot be used to compute reachability queries between two vertices from different spanning trees. To deal with this problem, a virtual root (VR) can be created, which is linked to the root of each spanning tree. This results in a unified spanning tree, and the technique discussed above would then apply. Consider the DAG in Figure 5(a). A VR is created to link A and E which are the roots of spanning trees.

Fig. 5.

Illustration of the tree cover index, where solid edges represent tree edges and dashed edges denote non-tree edges. (a) shows the initial interval labeling based on a spanning tree; (b) displays the vertex intervals after interval inheritance; (c) depicts the optimal tree cover (spanning tree); (d) presents the corresponding interval labeling based on the optimal tree cover; and (e) shows interval optimization on (b) by merging adjacent intervals to reduce index size.

Indexing non-tree edges. The second problem implies that if a target vertex is only reachable from a source vertex via paths including non-tree edges, that reachability information is not handled in the interval labeling approach. Consider the example in Figure 5(a), vertex Q is reachable from vertex L, but the interval \(\mathcal {L}_L\) does not contain the postorder number 4 of Q. This issue is addressed by first computing intervals according to a spanning tree and then inheriting intervals. Specifically, vertices are examined in a reverse topological order (from bottom to top). For each edge \((u,v)\) in the DAG, u inherits all the intervals of v. There might be cases where, after performing the interval inheritance for all the outgoing edges of u, some intervals (of u) are subsumed by the other intervals. In this case, the subsumed intervals can simply be deleted. Figure 5(b) shows the intervals of all the vertices after performing the interval inheritance and removing subsumed intervals in Figure 5(a).

The optimum tree cover. The spanning tree based on which the interval labeling is computed, has an important impact on the total number of intervals of vertices in the DAG. To understand this, consider the two sets of intervals computed for the same DAG but using different spanning trees in Figure 5(b) and (d). Both sets of intervals are able to cover the reachability information in the DAG, but Figure 5(d) has fewer intervals than Figure 5(b). So, an important question is how to compute a spanning tree that can lead to the minimum number of intervals. The optimum tree cover [2] is the spanning tree such that all the reachability information in the DAG can be recorded by using the minimum number of intervals. The spanning tree in Figure 5(c) is the optimum tree cover of the DAG. Figure 5(d) shows the set of intervals computed based on the optimum tree cover, which has fewer intervals than the one in Figure 5(b). The complexity of computing the minimum index based on the optimum tree cover is the same as the complexity of computing the TC [2].

Merging adjacent intervals. An optimization technique to reduce the number of intervals is to merge adjacent intervals. Specifically, if vertex v has two intervals \([a_v,b_v]\) and \([a^{\prime }_v,b^{\prime }_v]\) with \(a^{\prime }_v = b_v+1\), then the two intervals can be merged into the interval \([a_v,b^{\prime }_v]\). This may result in overlapping intervals, i.e., \(a_v\le b_v\le a^{\prime }_v\le b^{\prime }_v\), and these can also be merged into \([a_v,b^{\prime }_v]\). For vertex A in Figure 5(b), the intervals \([0,2], [3,3],\) and \([4,4]\) can be merged into one interval \([0,4]\), resulting in Figure 5(e). Merging reduces the total number of intervals in Figure 5(b) from 15 to 9 as shown in Figure 5(e). We note that the effect of merging intervals is not considered in the optimum tree cover.

In essence, the tree cover index is an interval labeling approach that incorporates interval inheritance and merging. The primary limitation of the tree cover approach lies in the possibility of a substantial number of intervals.

#### 3.1.2 Reducing the Number of Intervals.

Several follow-up works [22, 80, 103] aim at reducing the number of intervals for each vertex. The latest works adopt two different kinds of designs for reducing the number of intervals: Recording exactly k intervals for each vertex, e.g., GRAIL [103]; Recording at most k intervals for each vertex, e.g., Ferrari [80]. In both approaches, k is an input parameter. Neither approach computes a complete index, and the query results using index lookups may contain false positives but no false negatives. These partial indexes can be used to guide online traversal to compute correct query results.

Interval labeling in GRAIL. Each vertex has k intervals that are computed by using k random spanning trees, referred to as \(\mathcal {L}_{v}=(\mathcal {L}^1_{v},.,\mathcal {L}^k_{v})\), where \(\mathcal {L}^i_{v}=[a^i_v, b^i_v]\) is the interval of v computed based on the i-th spanning tree. Similar to the interval labeling in the tree cover approach, \(\mathcal {L}^i_{v}\) is computed based on a postorder traversal of the spanning tree, and \(b^i_v\) records the postorder number of v in the tree. However, the computation of \(a^i_v\) is different. For each vertex v, GRAIL gets the minimum first endpoint of all the outgoing neighbors of v in the DAG, denoted as c, and then records the minimum of c and \(b^i_v\) as \(a^i_v\), i.e., \(a^i_v = min (c,b^i_v), c = min\lbrace a^i_u: u\in outNei(v)\rbrace\), where \(outNei(v)\) is the set of outgoing neighbors of v in the DAG. Figure 6(a) shows an example of the interval labeling in GRAIL. We note that GRAIL does not require interval inheritance.

Fig. 6.

Running examples of GRAIL. (a) and (b) show two intervals for each vertex in the DAG, which are computed based on two different spanning trees.

Query processing in GRAIL. Query processing with the intervals in GRAIL does not have false negatives but may have false positives. Consider the query \(Q_r(K,C)\) on the intervals computed in Figure 6(a). The interval of C is not subsumed by the interval of K. Therefore, the answer provided by the intervals is False. Indeed, C is not reachable from K in the DAG. However, for query \(Q_r(D,M)\), the interval of M is subsumed by the interval of D. Thus, the answer provided by the intervals is True. This does not correspond to the reachability information in the DAG, as M is not reachable from D. This is an example of a false positive answer.

Guided DFS in GRAIL. To have exact query results, a graph traversal is needed when the interval of s subsumes the interval of t. The graph traversal, which is usually a DFS from s, can be guided by leveraging the partial index. Specifically, when the DFS visits vertex v, the intervals of v and t can be used to check whether t is not reachable from v, which can be correctly processed by using the intervals. If so, v can be pruned in the DFS. Consider the query \(Q_r(D,M)\) in the intervals computed in Figure 6(a). The DFS is performed from vertex D, and then for each outgoing neighbor v of D, we check whether M is reachable from v using the intervals. The outgoing neighbor B cannot reach the target M as the interval of B does not subsume the interval of M. Then, B is pruned in this DFS. For outgoing neighbor H, there might be false positives with the intervals. Then, H is further explored by the DFS. Since B, the outgoing neighbor of H, cannot reach M. Therefore, the DFS terminates and returns False as the query result.

Reducing the possibility of having false positives in GRAIL. To reduce the possibility of false positives, GRAIL computes k intervals using k random spanning trees. Consequently, each vertex has k intervals, i.e., \(\mathcal {L}_{v}=(\mathcal {L}^1_{v},.,\mathcal {L}^k_{v})\). With the k intervals, the interval of s subsumes the interval of t if and only if \(\mathcal {L}^i_{s}\) subsumes \(\mathcal {L}^i_{t}\) for each \(i\in (1,\ldots,k)\). Note that the interval subsumption is checked on the intervals of s and t that are computed on the same spanning tree. False positives may still exist in the query processing with k intervals. Thus, the guided DFS is still necessary. Consider the running example in Figure 6(a) and (b), where two spanning trees are computed on the same DAG, which give two intervals for each vertex. For query \(Q_r(D,M)\), with intervals of D and M computed based on the second spanning tree shown in Figure 6(b), the interval of D does not subsume the interval of M. Therefore, the query result is False. We note that a separately computed topological ordering of the DAG can be leveraged to further reduce the possibility of false positives. This ordering must be distinct from the postorder values used for interval labeling, even though the reverse of a postorder can also serve as a valid topological order.

Interval labeling in Ferrari. Ferrari adopts a different design to reduce the number of intervals. The overall computations in Ferrari follow the steps in the tree cover approach, i.e., computing intervals based on spanning trees, followed by inheriting and merging intervals. The adjacent intervals, e.g., the intervals \([0,0]\) and \([1,2]\), can be merged into \([0,2]\). This is termed merging without gaps. Ferrari also merges non-adjacent intervals to get approximate intervals. This is termed merging with gaps, and does not exist in the original tree cover proposal. Merging with gaps can be applied recursively such that each vertex has k intervals. Consider the example in Figure 7, where intervals of each vertex in Figure 7(a) are merged so that each vertex has at most 2 intervals (Figure 7(b)). Vertex D in Figure 7(a) has 3 intervals, which is merged into 2. Two options are available: (i) merging the first two intervals \([0,3]\) and \([6,6]\) into \([0,6]^*\) (starred intervals denote approximate ones); (ii) merging the last two intervals \([6,6]\) and \([9,9]\) into \([6,9]^*\). In this example, option (ii) is adopted as the size of the corresponding approximated interval is smaller. The intuition is to add less error when merging non-adjacent intervals. When non-adjacent intervals are merged, reachability information that does not exist in the graphs is added to the intervals. Since the primary goal of Ferrari is to reduce the number of intervals, the merging options that introduce less error are preferred.

Fig. 7.

Running examples of Ferrari. (a) shows the Ferrari index before merging intervals and (b) shows the index after merging intervals, where each vertex has at most 2 intervals, e.g., vertices D and L.

Query processing in Ferrari. Query processing in Ferrari first uses exact intervals to find reachability. If that is not possible, approximate intervals are used. As in GRAIL, using exact intervals may result in false negatives (but no false positives). Using approximate intervals may result in false positives but no false negatives because approximated intervals are obtained only by merging non-adjacent intervals. For the query \(Q_r(D, N)\) in Figure 7(b), the postorder number of N is contained in the exact interval of D, thus the answer is True. For the query \(Q_r(D, K)\) in Figure 7(b), we can not determine the query result with the exact interval of D as it does not contain the postorder number of K. In this case, the approximate interval \([6,9]^*\) of D is used, resulting in the answer False, since the postorder number is not contained in \([6,9]^*\). As false positives are still a possibility, graph traversal is still needed as in Ferrari.

Although partial indexes require additional graph traversals for query processing, their index building time and index size scale linearly with the input graph size, making them one of the first methods feasible for large graphs with millions of vertices. In addition, reachability processing using these indexes can be an order of magnitude faster than graph traversals [103].

Other approaches for non-tree edges. There also exist a few early approaches that are designed to deal with the problem of non-tree edges in the interval labeling technique. These include Tree-SSPI [22], Dual-labeling [44], and GRIPP [90]. These early indexes have specific designs that are different from the ones in GRAIL and Ferrari. We briefly discuss them below.

Tree-SSPI [22] distinguishes two kinds of paths in a DAG: tree paths of only tree edges, and remaining paths of non-tree edges. A target vertex t is reachable from a source vertex s via one of these. Tree paths can be simply addressed by interval labeling. For the remaining paths, additional information is kept about the predecessors of the target vertex.

Dual-labeling [44] also leverages the interval labeling technique to deal with reachability caused by tree paths. The interval \([v_a,v_b)\) is kept for each vertex v, where \(v_a\) and \(v_b-1\) are the preorder and postorder numbers of v respectively (this is equivalent to the original one as \(Q_r(s,t)\) can be simply processed by checking whether \(t_a\) is in the range of \([s_a,s_b)\)). Dual-labeling records a link table to process reachability caused by paths of non-tree edges. Specifically, if there is a non-tree edge \((u,v)\) such that v is not reachable from u via tree paths, the link \(u_a\rightarrow [v_a,v_b)\) is recorded in the link table. Then, in the link table, if two links \(u_a\rightarrow [v_a,v_b)\) and \(x_a\rightarrow [y_a,y_b)\) satisfy the condition that \(x_a\) is in the range of \([v_a,v_b)\), an additional link \(u_a\rightarrow [y_a,y_b)\) is recorded in the link table as well. This essentially computes and stores the TC of the link table. Given a query \(Q_r(s,t)\) that cannot be processed by the intervals of s and t, dual-labeling looks for a link \(u_a\rightarrow [v_a,v_b)\) such that \(u_a\) is in the range of \([s_a,s_b)\) and \(t_a\) is in the range of \([v_a,v_b)\).

GRIPP [90] performs a DFS and directly computes intervals of vertices on a general graph that can have cycles. As the incoming degree of a vertex v in the graph can be larger than 1, v will be considered having an instance for each incoming edge. One of these instances is treated as the tree instance of v, denoted as \(v^{\prime }\). During the DFS, the outgoing neighbors of tree instances will be visited, while the search will not be expanded for the case of non-tree instances. For processing \(Q_r(s,t)\), GRIPP uses the interval of the tree instance \(s^{\prime }\) to retrieve a set of vertex instances that are reachable from \(s^{\prime }\), denoted as the reachable instance set (RIS) of s or \(RIS(s)\). If any instance of t is in \(RIS(s)\), the query result True is immediately returned. Otherwise, the non-tree instances in \(RIS(s)\) are retrieved to check reachability. This procedure is performed recursively until no instance of t can be reached, in which case the query result is False.

#### 3.1.3 Advanced Covers.

The tree-cover-based approaches use spanning trees to cover an input DAG and compute the interval labeling on the spanning trees. Path-tree labeling [53, 56] uses a structure that is more advanced than a tree in the input DAG. The approach first computes a disjoint set of paths in the graph such that each vertex belongs to a specific path. Each of these sets of paths is known as a path partition [56]. Then, the advanced structure is computed by partitioning the DAG by a path partition to obtain a path-tree graph [56], where each vertex represents a path in the DAG. The interval labeling with additional information is computed on the spanning trees of the path-tree graph. The main reason for adopting the advanced cover is that it results in fewer non-covered edges compared to a tree cover. The number of non-covered edges has an impact on the index size. Thus, the advanced cover can lead to an index of a smaller size. The advanced structure provides more comprehensive coverage of the DAG compared to the spanning tree because: (i) an edge in a path of the path partition is considered covered; (ii) a pair of crossed edges from one path to another path in the path partition contains redundancy, and keeping one of two edges is sufficient. The reachability in the path-tree graph can be processed by computing the interval labeling augmented with additional information of the vertices in paths. Reachability caused by non-covered edges is handled by computing the corresponding TC, which is essentially the approach used in dual-labeling [44].

#### 3.1.4 Techniques for Maintaining Intervals on Dynamic Graphs.

A few tree-cover-based approaches [2, 104] also address index maintenance as the graph is updated. Due to their reliance on a DAG, tree-cover-based approaches need to maintain two kinds of reachability information: reachability within SCCs and reachability within DAGs. Maintaining SCCs over dynamic graphs is expensive, as edge insertions or deletions might lead to merging or splitting SCCs. For maintaining the second kind of reachability information, a few optimization techniques have been proposed.

Non-contiguous postorder numbers. In the original tree cover index, the postorder numbers computed for each vertex do not need to be contiguous. The intervals in Figure 4 are computed based on the contiguous postorder numbers \((0,1,2,3,4,5,6,7,8,9,10)\). If the contiguous sequence is replaced with the following non-contiguous sequence \((0,5,10,15,20,25,30,35,40,45,50)\), the corresponding intervals are still correct (Figure 8(a)). The benefit of using a non-contiguous sequence is that the gaps between the non-contiguous postorder numbers can be used to deal with tree-edge insertions. In Figure 8, where tree-edge \((L, E)\) is inserted into the tree in Figure 8(a), the gap between the postorder numbers of K and C can be leveraged to get the postorder number of E (6 in this example), based on which the interval \([6,6]\) of E can be computed. The intervals for the other vertices remain unchanged. If there is no gap between non-contiguous postorder numbers, then recomputing the postorder numbers is necessary. Determining a reasonable gap between non-contiguous postorder numbers for real-world applications has not been studied.

Fig. 8.

Interval labeling based on non-contiguous postorder numbers. (a) shows the labeling before inserting edge (L,E); (b) shows the updated labeling after edge (L,E) is inserted, utilizing gaps between postorder numbers to avoid recomputation.

Edge deletions in partial indexes allowing false positives. Dagger [104] is an extension of GRAIL to dynamic graphs. Thus, it is a partial index without false negatives in the query result but may have false positives. It also leverages the non-contiguous postorder numbers to deal with tree edge insertions. The main issue addressed in Dagger is that when an edge in the DAG is deleted, the index does not require any updates. The reason is that deleting edges only introduces false positives in the index that are allowed in Dagger.

#### 3.1.5 Chain-Cover Indexes.

Chain cover [48] index class is similar to the tree cover index class as both of them use specialized structures to cover the input graph, i.e., chains 2 in the former and trees in the latter. Tree cover can be thought of as a variant of chain cover [48]. Tree cover can offer a better compression rate than chain cover [53]. This is because, unlike chains, where each vertex has at most one immediate successor, trees allow multiple immediate successors per vertex, resulting in more efficient coverage and compression.

### 3.2 2-Hop-Based Indexes

Given two paths \((s,u)\) and \((u,t)\), the existence of the path \((s,t)\) is obvious. Obtaining new paths by concatenating those with common vertices can save storage space in the TC. The intuition behind the 2-hop index is to maintain paths that can be achieved via two hops, 3 and to use path concatenation to compress TC.

#### 3.2.1 The Approach.

In the 2-hop index (or the 2-hop labeling), each vertex \(v\in V\) is labeled with two sets of vertices \(L_{in}(v)\) and \(L_{out}(v)\), such that the following two conditions are satisfied: (i) \(L_{in}(v),L_{out}(v)\subseteq V\), and there is a path in G from every \(x\in L_{in}(v)\) to v and there is a path in G from v to every \(x\in L_{out}(v)\); (ii) for any two vertices \(s,t\in V\), t is reachable from s if and only if \(L_{out}(s)\cap L_{in}(t)\ne \emptyset\). Notice that the 2-hop index assumes 4 that v is included in \(L_{in}(v)\) and \(L_{out}(v)\) for each v. Consider the index in Figure 9(a) and the query \(Q(A,N)\). Since \(L_{out}(A)\cap L_{in}(N)\ne \emptyset\), \(Q(A,N)=True\).

Fig. 9.

The 2-hop indexes (a) and (b) built for the graph (c). Although both indexes can fully record the reachability information, the index in (a) has a smaller size than the index in (b).

In constructing the 2-hop index, the transformation from a general graph to a DAG is optional.

#### 3.2.2 The Minimum 2-Hop Index.

The size of the 2-hop index is \(\sum _{i=1}^n |L_{out}(v_i)| + |L_{in}(v_i)|\) for a graph with n vertices. Given an input graph, many 2-hop indexes can be built, such that each of them can satisfy the two conditions discussed above. The minimum 2-hop index is the one that has the smallest index size. Obviously, the minimum 2-hop index can maximumly compress the TC of the input graph. We use the following toy example to explain the intuition. Consider a graph with two edges \((s,u)\) and \((u,t)\). One possible 2-hop index is to have u in both \(L_{out}(s)\) and \(L_{in}(t)\). Another option is to record s in \(L_{in}(u)\) and \(L_{in}(t)\) and to record t in \(L_{out}(u)\). The first option is preferable since it has fewer index entries. The general goal of building the minimum 2-hop index is to maximumly compress the TC. However, the problem of computing the minimum 2-hop index is NP-hard [29]. Efficient heuristics have been proposed to reduce the index size, e.g., TFL [26], DL [54], PLL [102], and TOL [116]. We take PLL as a representative for discussion. Then, we will mention the differences between the different approaches.

The PLL indexing algorithm. The indexing algorithm of PLL [102] consists of three major steps: (i) computing a vertex accessing order; (ii) processing vertices iteratively according to the vertex accessing order; (iii) applying pruning rules during the processing of each vertex. For computing a vertex accessing order, a simple strategy is to sort vertices according to vertex degree, i.e., \((d_{in}(v)+1)\times (d_{out}(v)+1)\), where \(d_{in}(v)\) and \(d_{out}(v)\) are in-degree and out-degree of each vertex v. Vertices are then iteratively processed according to the vertex accessing order, and processing each vertex v consists of performing backward and forward BFSs from v to compute \(L_{out}\)-entries and \(L_{in}\)-entries. During each BFS, PLL prunes the search space guided by a set of rules. Consider the case of forward BFS (backward BFS works similarly). When the forward BFS from v visits u and u has been processed, i.e., u ranks in front of v in the vertex accessing order, u is pruned in the BFS. The reason is that the reachability information due to the paths from v to any vertex via u has been recorded in the backward and forward BFSs performed from u.

Consider the 2-hop indexes shown in Figure 9(a) and (b), both constructed for the graph in Figure 9(c). These two indexes are built using different vertex accessing orders but are functionally equivalent, as both fully encode the reachability information. The index in Figure 9(a) contains 39 entries, which is fewer than the 47 entries in Figure 9(b). In general, determining an optimal vertex access order that minimizes index size is NP-hard [97]. The order based on vertex degree, as used in Figure 9(a), serves as an example of an efficient heuristic [102].

Query optimization based on vertex accessing order. Query processing using the 2-hop index needs to check whether one of the following conditions can be satisfied: \(t\in L_{out}(s)\), \(s\in L_{in}(t)\), or \(L_{out}(s)\cap L_{in}(t)\ne \emptyset\). In order to efficiently perform the search in \(L_{out}(s)\) and \(L_{in}(t)\), the access order of vertices in \(L_{out}(s)\) and \(L_{in}(t)\) can be leveraged. This is feasible because vertices are added into \(L_{out}\)-entries and \(L_{in}\)-entries according to the vertex accessing order. Let \(rank(v)\) be the vertex accessing order of v, and \(rank(L_{out}(v)) = \lbrace rank(u)|u\in L_{out}(v)\rbrace\) and \(rank(L_{in}(v)) = \lbrace rank(w)|w\in L_{in}(v)\rbrace\). Then, we can store \(rank(L_{out}(v))\) and \(rank(L_{in}(v))\) instead of \(L_{out}(v)\) and \(L_{in}(v)\), and the elements in \(rank(L_{out}(v))\) and \(rank(L_{in}(v))\) are already sorted. Given a query \(Q_r(s,t)\), the search in \(rank(L_{out}(s))\) and \(rank(L_{in}(t))\) is performed. Checking whether \(t\in L_{out}(s)\) or \(s\in L_{in}(t)\) can be processed by the binary search of \(rank(t)\in rank(L_{out}(s))\) or \(rank(s)\in rank(L_{in}(t))\). In order to check whether \(L_{out}(s)\cap L_{in}(t)\ne \emptyset\), merge-join can be performed without the need for sorting.

The TOL indexing framework. TOL [116] is a general index class that generalizes the indexing algorithm of PLL. TOL computes a total order of vertices and then iteratively processes vertices to compute \(L_{out}\)-entries and \(L_{in}\)-entries according to the total order, performing pruning during processing. The vertex accessing order computed based on vertex degree is an instantiation of the total order, which is the strategy used in DL and PLL. 5 An alternative instantiation is the use of topological folding numbers, which are derived from a topological ordering of the transformed DAG and used in the TFL index [26]. An advanced instantiation of the total order introduced in TOL is based on the contribution score of vertices, which is defined according to the number of the vertices that can reach v and the number of the vertices that are reachable from v. The contribution score can be approximated by a linear scan of the DAG. The TOL index built according to approximate contribution scores exhibits superior performance in terms of index construction time over those built based on previous heuristics [116]. In addition, it can support graph updates. We note that among existing heuristics, only the simple strategy based on vertex degree can be applied to the case of general graphs, while other strategies require a DAG as input.

#### 3.2.3 Partial 2-Hop Indexes.

The 2-hop indexes presented previously are complete indexes in that they record complete reachability information. Partial 2-hop indexes are also possible (e.g., DBL [62] and O’Reach [46]) where the index is built only for a selected subset of vertices in the graph. In DBL, the subset of vertices is selected as those in the top- k degree ranking, aka landmark vertices. In O’Reach, the subset of vertices is those residing in the middle of a topological ordering, referred to as supportive vertices. Query processing in DBL and O’Reach might require graph traversals. DBL also adds BFL, which is a partial index without false negatives (presented later in Section 3.3), to prune the search space when traversing the graph.

#### 3.2.4 Extended Hop-Based Indexes.

A few indexes in the literature extend the 2-hop index. With the 2-hop index, a query \(Q_r(s,t)\) is processed by checking whether there are common vertices in \(L_{out}(s)\) and \(L_{in}(t)\). Some algorithms extend the definition of “common vertices” by replacing them with common chains (the 3-hop index [55]) or common trees (the path-hop index [18]). Although these indexes are able to further compress TC, the corresponding indexing cost is higher than that of the 2-hop index, which makes them less applicable.

#### 3.2.5 2-Hop Indexes on Dynamic Graphs.

A few 2-hop indexes can support dynamic graphs, including TOL and DBL. TOL assumes a DAG as input, such that the input general graph is first transformed into a DAG. Thus, maintaining SCCs is necessary for the index updates. TOL relies on existing approaches [45, 101, 104] to deal with the problem of maintaining SCCs and designs an incremental algorithm to perform index updates on the DAG. The algorithm can support both edge insertions and deletions. We use the case of edge insertion to discuss the underlying intuition. Consider inserting an edge \((u,v)\) into a graph. Let \(in(u)\) be the set of vertices that can reach u and \(out(v)\) be the set of vertices that are reachable from v. After inserting \((u,v)\), every vertex in \(out(v)\) is reachable from every vertex in \(in(u)\), and this reachability information needs to be recorded in the index. TOL computes \(in(u)\) and \(out(v)\) by using the snapshot of the index that exists before inserting \((u,v)\). In general, \(out(v)\) is computed by using \(L_{out}(v)\) and \(W=\lbrace w| \exists x\in L_{out}(v), w \text{ is reachable from }x\rbrace\). W can be efficiently computed by recording inverted index entries for each vertex, i.e., if \(x\in L_{in}(w)\), then TOL records \(w\in L^{-1}_{in}(x)\). The inserted index entries can make some of the index entries that exist prior to the edge insertion redundant. Such redundancy can be addressed by the TOL indexing algorithm efficiently. The edge deletion case works in a similar way in TOL. DBL can only support edge insertions, but does not assume a DAG as input, so there is no need to maintain SCCs. In DBL, \(in(u)\) and \(out(v)\) are computed by performing backward and forward BFSs, respectively. Early works also discussed how to maintain the 2-hop index on dynamic graphs, including the U2-hop index [16] and the index proposed by Ralf et al. [78]. However, it has been shown that they cannot scale to large graphs [116].

#### 3.3.1 The Approach.

Note the following: If vertex u can reach vertex v, then \(out(v)\subseteq out(u)\) because there might exist a vertex w such that w is reachable from u but w is not reachable from v. For example, in Figure 3, C can reach B, such that \(out(B)\subseteq out(C)\). Based on the observation, we can have the following condition: if \(out(v)\nsubseteq out(u)\), then u cannot reach v. Similarly, if \(in(u)\nsubseteq in(v)\), then u cannot reach v. The two conditions are not usable for designing a reachability index as computing \(out(v)\) or \(in(v)\) for each vertex v is equivalent to computing the TC, which is unrealistic in practice. This is the basis of approximate TC algorithms. The primary goal is to compute an approximate version of \(out(v)\) and \(in(v)\), such that they can be efficiently computed and also have a much smaller size. We use \(AP\) to denote the approximating function. The main problem is how to design \(AP\). It should satisfy the following condition: if \(AP(out(v))\nsubseteq AP(out(u))\) then \(out(v)\nsubseteq out(u)\). Therefore, we can derive that u cannot reach v. Consequently, the approximate TC will not have false negatives in the query results.

#### 3.3.2 The Design of the AP() Function.

Two approximate functions have been proposed. The first one is based on the min-wise independent permutation (IP index [95, 96]). The approximate function computes and records in \(out(v)\) and \(in(v)\) a fixed number of the smallest integers obtained by a permutation of vertices. The second is based on Bloom filter (BFL index [84]). The approximate function computes and records in \(out(v)\) and \(in(v)\) the hash codes of vertices. Consequently, both indexes are partial indexes, and the query processing will not have false negatives but may have false positives. This is because the indexes are designed based on the condition discussed previously. Thus, if the index lookup returns True, graph traversal is necessary. In this case, the guided DFS designed for GRAIL can also be applied, i.e., pruning the search space by leveraging the fact that index lookups do not provide false negatives.

We use a toy example to illustrate BFL. We compute a hash code for each vertex in the DAG in Figure 3, and the resulting DAG and the corresponding BFL index are shown in Figure 10. \(AP(out(v))\) and \(AP(in(v))\) record the hash codes of vertices, instead of vertex identifiers. Consider the query \(Q_r(B,C)\). Since \(out(C)\nsubseteq out(B)\), we can determine that C is not reachable from B. For the query \(Q_r(D,M)\), index scan shows \(out(M)\subseteq out(D)\) and \(in(D)\subseteq in(M)\). Therefore, the query result cannot be determined by using only index lookups, as there might be false positives. In this case, the guided DFS from D needs to be performed. The DFS can be accelerated by leveraging the partial index to prune the search space, i.e., none of the outgoing neighbors of D can reach M, thus the query result False can be immediately returned.

Fig. 10.

Running example of the BFL index.

### 3.4 Other Techniques

A few other indexing techniques have also been proposed that do not fall into the three main classes discussed above. We briefly discuss these techniques below.

#### 3.4.1 Dominance Drawing.

Feline [92] is designed based on dominance drawing, i.e., assigning coordinates \((v_x,v_y)\) to every vertex v in the graph. In Feline, the assigned coordinates satisfy the following attributes: if v is reachable from u, then \(u_x\le v_x\) and \(u_y\le v_y\). Consequently, Feline is a partial index. The query results with index lookups computed based on the coordinates do not have false negatives but may have false positives, requiring graph traversal.

#### 3.4.2 Reachability Contraction Hierarchies.

Preach [64] is designed based on reachability contraction hierarchies. Vertices with out-degree of 0 (sink vertices) and those with in-degree of 0 (source vertices) are recursively removed from the graph. This produces a vertex ordering that will be used in answering query \(Q_r(s,t)\). The idea is to use the vertex ordering to prune the search space during the graph traversal for answering \(Q_r(s,t)\). Specifically, queries are processed by bidirectional search from s and t, where only paths of increasing vertex orderings are visited. Preach is essentially a partial index without false positives, and the bidirectional search needs to be exhausted to return False. Pruning rules are designed to accelerate the search.

#### 3.4.3 Reachability-Specific Graph Reduction.

A few graph reduction techniques are proposed to accelerate reachability indexing, including SCARAB [52], ER [115], and RCN [114]. The main idea is to reduce the size of the input graph by removing vertices/edges while preserving reachability information. The reduced graph will be taken as input for building reachability indexes. These reduction techniques are orthogonal to the indexing techniques.

#### 3.4.4 Index-Free Approaches.

Recent works propose advanced traversal approaches for plain reachability query processing without using indexes (arrow [79], IFCA [106]). These approaches provide optimized traversal algorithms that are slightly faster than the naive traversal. However, the query performance of these approaches is still not comparable with indexing methods, as index-free methods do not leverage any offline computation.

### 3.5 Hop-Constrained Reachability

In addition to plain Boolean reachability, many real-world scenarios require path existence checks under length constraints. These hop-constrained reachability queries [27] ask (i) whether a path exists from a source vertex s to a target vertex t, and (ii) the path contains at most k edges. Such constraints arise in a variety of application domains, including social networks (e.g., friends-of-friends recommendations) [27], and financial systems for fraud detection and tracing [107].

Traditional reachability indexes are designed to answer unbounded paths and therefore cannot directly support hop-constrained semantics. To address this gap, K-Reach [27, 28] introduces an efficient indexing scheme based on vertex covers. It constructs a reduced subgraph by selecting high-impact vertices and precomputing k-hop reachability among them. During query evaluation, it classifies the source and target vertices relative to the vertex cover and applies either local search or index-based lookup accordingly. This hybrid approach achieves a favorable balance between indexing cost and query performance. SQLG+ [107] takes a system-oriented perspective by enabling k-hop query processing directly within relational database systems. It translates queries into recursive SQL with pruning optimizations, leveraging standard indexing and execution engines.

While Table 1 summarizes various indexing techniques, practitioners often need additional guidance when choosing an appropriate index for a specific application. We discuss practical tradeoffs by distinguishing between static and dynamic graph settings and considering structural characteristics, performance needs, and query types.

For static graphs, one key factor is graph sparsity. If the graph is sparse or structurally close to a tree, tree-cover–based methods are generally more suitable. Interval labeling schemes can compactly encode reachability information with low space overhead and fast query performance. For graphs that are moderately sparse, and when indexing time is a major concern, approximate TC methods such as BFL are preferable, as they offer a good balance between construction cost and query performance. In contrast, for denser graphs, 2-hop labeling approaches tend to perform better. Although their construction time can be higher, they provide excellent query efficiency.

In dynamic settings, maintaining certain index structures becomes more challenging. Indexes that depend heavily on precomputing SCCs become less suitable, as SCC maintenance under frequent updates is computationally expensive. In these cases, 2-hop indexes are often more effective as most of them do not require such a DAG transformation. If the graph is guaranteed to remain a DAG even after updates, and the update frequency is low, tree-cover–based methods, especially those using non-contiguous postorder optimizations, remain a promising option.

If the indexing method is expected to support multiple types of queries (e.g., reachability and shortest-path queries), 2-hop labeling methods offer the most versatility. They can be extended to encode distance or path information without requiring major structural changes to the index.

## 4 Path-Constrained Reachability Indexes

Compared to plain reachability queries, the main difference in path-constrained reachability queries is that these have a path constraint that is defined by a regular expression \(\alpha\). In this survey, we consider the basic regular expressions, where we have edge labels as literal characters and concatenation, alternation, and the Kleene operators (star and plus) as the meta characters (see Section 2.3 for the grammar of \(\alpha\)). As discussed in Section 2.3, a path-constrained reachability query \(Q_r(s,t,\alpha)\) checks two conditions: (i) whether t is reachable from s; (ii) whether edge labels in the path from s to t can satisfy the constraint specified by \(\alpha\).

The existing path-constrained reachability indexes are categorized in Table 2 according to 5 metrics, four of which are those used for plain reachability indexes (see the beginning of Section 3). The additional one is the path constraint column that indicates whether the indexing approach is designed for alternation-based or concatenation-based reachability queries. In general, existing approaches are specifically designed for a subclass of path-constrained reachability queries, and there is currently no reachability index that supports general path constraints.

In Table 2, the construction time, index size, and query time columns reflect the complexity of each approach. Due to space constraints, a detailed discussion is provided in the online appendix [111].

A naive index for path-constrained reachability queries is a GTC, which extends the TC by adding edge labels. GTCs are more expensive to compute than TCs. The main reason is that paths from s to t have to be distinguished in GTCs as they can satisfy different path constraints. Existing indexes are specifically designed for different types of queries according to the path constraints:

Alternation-based queries [25, 50, 70, 91, 117]: The path constraint is alternation of the edge labels under Kleene star, i.e., \(\alpha =(l_1 \cup l_2\cup.)^*\), \(\forall l_i\in \mathcal {L}\). For example, \(Q_r(A,N,(\texttt {worksFor}\cup \texttt {friendOf})^*)=True\) in Figure 1(b) as the following path only contains labels friendOf and worksFor: \((A,\texttt {friendOf},D,\texttt {worksFor},B,\texttt {friendOf},F,\texttt {friendOf},J,\texttt {worksFor},N)\).

Concatenation-based queries [108]: The path constraint is concatenation of edge labels under Kleene star, i.e., \(\alpha =(l_1 \cdot l_2\cdot.)^*\), \(\forall l_i\in \mathcal {L}\). For instance, \(Q_r(L,B,(\texttt {worksFor}\cdot \texttt {friendOf})^*)=True\) in Figure 1(b) as the label sequence in the path \((L,\texttt {worksFor},D,\texttt {friendOf},\) \(H,\texttt {worksFor},G,\texttt {friendOf},B)\) are repeats of \((\texttt {worksFor},\texttt {friendOf})\).

The different path constraints will lead to different edge label information recorded in the indexes. In the remainder of this section, we discuss each of these index classes.

### 4.1 Indexes for Alternation-Based Queries

Alternation-based queries (also known as label-constrained reachability (LCR) queries) are widely supported by practical query languages, including SPARQL [83], SQL/PGQ [31], GQL [31], and openCypher [88]. For instance, \(Q_r(A,N,(\texttt {worksFor}\cup \texttt {friendOf})^*)\) can be expressed in SPARQL by the following statement: ASK WHERE :A (:friendOf | :worksFor)* :N.

Foundations for indexing alternation-based path constraints. To index alternation-based reachability queries, path-label sets have to be recorded in the index. They are basically the set of edge labels in a path. The first alternation-based reachability index designed by Jin et al. [50] lays two foundations on storing and computing path-label sets: (i) sufficient path-label sets (SPLSs) for removing redundancy, and (ii) transitivity of SPLSs for efficient computation.

SPLSs. Only recording the minimal sets of all the path-label sets from a source to a target is sufficient. For example, in Figure 1(b), there exist two path-label sets from L to M: \(\lbrace \texttt {worksFor}, \texttt {follows}\rbrace\) and \(\lbrace \texttt {worksFor}\rbrace\), and recording \(\lbrace \texttt {worksFor}\rbrace\) in the index is sufficient as given any \(\mathcal {L}^{\prime }\) defined by \(\alpha\), \(\lbrace \texttt {worksFor}\rbrace \subset \lbrace \texttt {worksFor}, \texttt {friendOf}\rbrace \subseteq \mathcal {L}^{\prime }\), i.e., \(\lbrace \texttt {worksFor}\rbrace\) can always satisfy the constraint that \(\lbrace \texttt {worksFor}, \texttt {friendOf}\rbrace\) satisfies. Thus, \(\lbrace \texttt {worksFor}\rbrace\) belongs to the SPLS from L to M, referred to as \(S_{L,M}\). Note that \(S_{u,v}\) is a set of path-label sets, as there can be multiple minimal sets of path-label sets from u to v.

The transitivity of SPLSs. Given \(S_{u,v}\) from u to v and \(S_{v,w}\) from v to w, the SPLS \(S_{u,w}\) of paths via v can be derived by first computing the cross product of \(S_{u,v}\) and \(S_{v,w}\), followed by computing the minimal sets of \(S_{u,v}\times S_{v,w}\). For example, in the graph in Figure 1(b), with \(S_{A,L}=\lbrace \lbrace \texttt {follows}\rbrace \rbrace\) and \(S_{L,M}=\lbrace \lbrace \texttt {worksFor}\rbrace \rbrace\), \(S_{A,M}=\lbrace \lbrace \texttt {follows},\texttt {worksFor}\rbrace \rbrace\). This property is referred to as the transitivity of SPLSs. It can be leveraged to efficiently compute \(S_{s,t}\) without traversing the input graph [50].

With the SPLSs, the GTC can be designed with the following schema (Source, Target, SPLSs), where for each pair of reachable vertices (Source, Target), the corresponding SPLSs are recorded. Due to the computation of SPLSs, GTCs are more expensive to compute than TCs, which is already impractical to compute. The primary goal of designing alternation-based reachability indexes is to efficiently compute and effectively compress GTC. The existing indexes presented in Table 2 can be categorized into three classes according to the underlying index framework: the tree cover, GTC, and the 2-hop index. Each class uses a plain reachability index as the underlying class and then adds additional information to handle the evaluation of path constraints. There are problems in designing the indexes based on each specific index class. For the tree cover indexes, how to combine interval labeling with SPLSs and how to deal with the reachability caused by non-tree edges need to be resolved. When using a GTC as the framework, efficient computation of the GTC is the major challenge. For the 2-hop indexes, the problems are the combination with SPLSs and index updates for dynamic graphs. These questions will be discussed in the remainder of this section.

#### 4.1.1 Tree-Based Indexes: Jin et al. [50].

The first index for alternation-based queries compresses GTC using spanning trees. The general idea is to distinguish two different classes of paths and compute a partial GTC for only one of them, potentially reducing the index size. The path categorization is based on spanning trees. After computing a spanning tree of the input graph, each edge is either a tree edge or a non-tree edge. A path is classified as belonging to the first class if either its first or last edge is a tree edge; otherwise, it is categorized as belonging to the second class. Consider the example in Figure 11, where tree edges and non-tree edges are highlighted in solid and dashed edges, respectively. From L to G, there are four possible paths, and only the path \((L,\texttt {worksFor},D,\texttt {friendOf},H,\texttt {worksFor},G)\) belongs to the second case. Thus, the partial GTC only needs to record the SPLS of the path, as shown in Figure 11. The partial GTC shown in Figure 11 has an additional column Coordinates, which is needed for query optimization discussed below.

Fig. 11.

Running example of the index proposed by Jin et al. [50].

Query processing. Query processing starts by checking whether the reachability is recorded in the partial GTC. If it is not, then online traversal is performed, where the partial TC is leveraged to answer the reachability query. Online traversal only needs to visit tree edges, as the reachability information caused by non-tree edges is already recorded in the partial GTC. In general, a query \(Q_r(s,t,\alpha)\) is processed by looking for a path from s to t by three steps: online traversal on the spanning tree from s to u, partial GTC lookups for the path from u to v, and online traversal on the spanning tree from u to t.

Query optimization. Given a query \(Q_r(s, t, \alpha)\), the query processing approach outlined above necessitates the execution of online traversals within the spanning tree. These traversals are aimed at identifying a pair of vertices \((u, v)\), where u and t are reachable from s and v, respectively, as per \(\alpha\), while also confirming the presence of the entry \((u, v)\) within the partial GTC. For example, an instance of \((u,v)\) are \((C,M)\) in the query \(Q_r(L,G,(\texttt {worksFor},\texttt {follows})^*)\). To avoid online graph traversals, two optimization techniques are proposed [50], based on the interval labeling and the histograms of path-label sets, respectively. These optimization techniques are designed to address two key problems: (1) searching \((u,v)\) in the partial GTC such that u and t are reachable from s and v, respectively, in the spanning tree; (2) ensuring that the path-label sets from s to u and the ones from v to t satisfy the given constraint. As a result, queries can be processed with only index lookups without any online traversal. We discuss these optimizations in detail below.

Query optimization: the interval labeling. This addresses the issue of checking whether there exists \((u,v)\) in the partial GTC such that u and t are reachable from s and v in the spanning tree. The idea is to achieve this by a multi-dimensional search based on interval labeling. Specifically, after computing the interval labeling on the spanning tree, each vertex obtains an interval (see Section 3.1). Then, given s and t, the search looks for \((u,v)\) such that the corresponding intervals can satisfy the following constraint: \([u_a,u_b]\) is subsumed by \([s_a,s_b]\), and \([t_a,t_b]\) is subsumed by \([v_a,v_b]\), which represents that u and t are reachable from s and v, respectively, on the spanning tree. Therefore, \((u_a,u_b,v_a,v_b)\) should satisfy the following four ranges: \(s_a\le u_a\le s_b\); \(s_a\le u_b\le s_b\); \(v_a\le t_a\); \(t_b\le v_b\). With these four ranges, the search can be reduced to a four-dimensional search problem. Figure 11 presents a running example of the partial GTC, where the Coordinates column contains four-dimensional coordinate vectors. To accelerate search operations, a k-d tree [10] can be constructed over this column.

Query optimization: histograms of path-label sets. Interval labeling can deal with the plain reachability information from s to u and from v to t. However, the path-label sets from s to u and from v to t on the spanning tree need to be checked for the evaluation of the path constraint. To avoid online traversal for computing such path-label sets, a histogram-based optimization can be adopted. The idea is to record for each vertex x in the tree the occurrence of each edge label in the path from the root r of the tree to x, e.g., if the sequence of the edge labels in the path from r to x is \((\texttt {friendOf}, \texttt {worksFor}, \texttt {friendOf})\), the histogram of x, referred to as \(H(x)\), is \(\lbrace \texttt {friendOf}:2, \texttt {worksFor}:1\rbrace\). With the histograms, the path-label set of the path from s to u (or from v to t) in the spanning tree can be computed by \(H(u)-H(s)\) (or \(H(t)-H(v)\)).

The index construction process begins by computing a spanning tree, followed by the iterative computation of the partial GTC starting from each vertex. The impact of the spanning trees on the index size of partial GTC is extensively studied [50].

#### 4.1.2 Tree-Based Indexes: Chen et al. [25].

Another tree-based index for alternation-based queries uses graph decomposition to deal with the problem of reachability caused by non-tree edges. An input graph G is decomposed into \(\mathcal {T}\) and \(G_c\). \(\mathcal {T}\) is an extended spanning tree, and interval labeling can be used to process reachability within \(\mathcal {T}\). \(G_c\) is a graph summary, including reachability that cannot be covered by interval labeling. The decomposition is done recursively, generating \((\mathcal {T}^i,G^i_c)\) where i denotes the iteration, and continues until the decomposition result of a graph summary only contains an extended tree. The objective is to maximally leverage interval labeling to compress the TC. Specifically, for each decomposition result \((\mathcal {T}^i,G^i_c)\), the interval labeling with histograms (see Section 4.1.1) is computed on \(\mathcal {T}^i\), which is used as the index for \(\mathcal {T}^i\). The series of the indexes on \((\mathcal {T}^1,\ldots, \mathcal {T}^i,\ldots,\mathcal {T}^n)\) collectively constitute the total index. Then, a query \(Q_r(s,t,\alpha)\) is decomposed into subqueries that are processed using the series of the indexes.

Edge classification and extended trees. The definition of extended trees is based on classifying each edge as either a tree edge (part of the spanning tree) or a non-tree edge. In Figure 12, tree edges are shown as solid black lines. Each non-tree edge \((u, v)\), illustrated with dashed lines, falls into one of the following categories: a forward edge, if there is a path from u to v in the tree (e.g., \((A, D)\) in dashed orange); a cross edge, if u and v are not on the same path in the tree (e.g., \((C, H)\) in dashed blue); and a back edge, if there is a path from v to u in the tree (e.g., \((I, G)\) in dashed green). Under the edge classification, an extended tree is a spanning tree with the corresponding forward edges.

Fig. 12.

Running example of the index proposed by Chen et al. [25].

Query processing in extended trees. Interval labeling using histograms is sufficient to capture all reachability information in an extended tree. For each forward edge \((u, v)\), a path from u to v already exists in the tree. The forward edge only introduces additional path-label sets from u to v. These additional sets can be fully recorded using the histograms \(H(u)\) and \(H(v)\). Since there can be multiple paths from the root to each vertex in the tree, \(H(u)\) (or \(H(v)\)) in this approach are sets of path-label sets augmented with occurrences of edge labels.

Query decomposition and processing. A query is decomposed into several subqueries, and each of them is evaluated using either an extended tree or a graph summary. As the graph summary can be further decomposed, the subquery on the graph summary will be decomposed correspondingly. Consider Figure 12 and the query \(Q_r(L,F,\alpha)\) where \(\alpha = \lbrace \texttt {worksFor}\cup \texttt {friendOf}\rbrace ^*\) is decomposed into \(Q_1:Q_r(L,C,\alpha)\), \(Q_2:Q_r(C,G,\alpha)\), and \(Q_3:Q_r(G,F,\alpha)\). \(Q_1\) and \(Q_3\) are processed on the extended tree while \(Q_2\) on the graph summary. The decomposition is performed by computing two specific sets of vertices for each vertex in the extended tree, denoted as dominant and transferring vertices (see [25] for formal definitions). C is a dominant vertex for vertex L, which means that outgoing reachability with cross edges can be found via C. G is a transferring vertex for vertex F, which means incoming reachability with cross edges can be found via G. The dominant and transferring vertices are computed for the vertices in each extended tree.

#### 4.1.3 GTC-Based Indexes: Zou et al. [99, 117].

The first index in this class is designed based on a transformation from a general graph into an augmented DAG (ADAG) with path-label set information. The transformation also identifies SCCs. However, this transformation is more complicated than the one for plain graphs, as paths with different sets of labels need to be distinguished. The benefit of performing this transformation is that the GTC on the augmented DAG can be computed incrementally in a bottom-up manner. In general, the GTC of the general graph can be computed by combining three kinds of reachability information: reachability inside each SCC, reachability in the ADAG, and reachability between vertices in the ADAG and vertices in the SCCs.

Transformation into the ADAG. The transformation first identifies SCCs in the input graph and then computes two kinds of vertices in each SCC: in-portal vertices and out-portal vertices. In-portal vertices of an SCC have incoming edges from vertices out of the SCC, while out-portal vertices of an SCC have outgoing edges to vertices out of the SCC. Then, each SCC is replaced with a bipartite graph with in-portal and out-portal vertices, where edges are labeled with SPLSs from in-portal to out-portal vertices. Consider the example in Figure 13. The only SCC in the example is highlighted, where in-portal vertices are \(\lbrace L,D\rbrace\) and out-portal vertices are \(\lbrace B,I\rbrace\). The ADAG is shown in Figure 13(b) consisting of a bipartite subgraph with \(\lbrace L,D\rbrace\) and \(\lbrace B,I\rbrace\). The edge \((L,I)\) in the bipartite subgraph is labeled \(\lbrace \texttt {worksFor,follows}\rbrace\) because it is the only SPLS from L to I in the SCC.

Fig. 13.

A running example of the index proposed by Zou et al. [99, 117]. (a) highlights the strongly connected component on the graph. (b) presents the augmented DAG.

Incremental computation of reachability in the ADAG. Reachability in the ADAG can be computed in a bottom-up manner according to a topological ordering. Specifically, vertices are examined in the reverse topological order, and the single-source GTCs are shared in a bottom-up manner. Note that a single-source GTC is a GTC with a fixed source vertex, i.e., a single-source GTC contains all the vertices that are reachable from a source vertex and the corresponding SPLSs.

Computing the reachability within each SCC: a Dijkstra-like algorithm. An interesting algorithm for computing reachability within each SCC is proposed in this approach. The key idea is to use the number of distinct edge labels along a path as a measure of distance between vertices. Consider the SCC in Figure 13(a), two paths exist from L to H: \(P1=\lbrace L,\texttt {worksFor},D,\texttt {friendOf},H\rbrace\) and \(P2=\lbrace L,\texttt {worksFor}, C,\texttt {worksFor}, H\rbrace\). In this case, \(P2\) is considered as the shorter one as it only has one distinct label. By doing this, Dijkstra’s algorithm can be extended to compute the single-source GTC for vertices in SCCs. In general, ‘shorter’ paths represent paths with SPLSs, which only need to be traversed and recorded in the index.

The reachability from vertices in an SCC to vertices in the ADAG. To compute reachability information, the single-source GTC of in-portal or out-portal vertices is leveraged. Consider the example in Figure 13. To compute the single-source GTC of G over the entire graph, the SPLSs from G to the out-portal vertices B and I are first computed using the Dijkstra-like algorithm. These sets are then combined with the single-source GTCs of B and I, which are computed incrementally in the ADAG.

The approach enhances scalability by partitioning the graph, building local GTCs, and using a skeleton graph for inter-partition query processing. It also supports dynamic updates, including both edge insertions and deletions.

#### 4.1.4 GTC-Based Indexes: Landmark Index [91].

Landmark index is a partial index that computes single-source GTCs for a subset of vertices in the graph. The subset of vertices is selected as the top-k vertices in degree ranking, denoted as landmarks. Query \(Q_r(s,t,\alpha)\) is processed by performing BFS from s, which can be accelerated if a landmark vertex is visited by the BFS because the single-source GTC of the landmark records all reachability information from the landmark. Figure 14(a) shows the single-source GTC for the graph of Figure 1(b), where B is the landmark vertex.

Fig. 14.

Illustration of the landmark index. (a) shows the index constructed for landmark B using the edge-labeled graph from Figure 1(b). (b) demonstrates the pruning technique.

Indexing non-landmark vertices. For each non-landmark vertex, the approach precomputes a fixed number of SPLSs of paths from the non-landmark vertex to each landmark. Consider the example in Figure 14(a), A is a non-landmark vertex, and the approach precomputes two SPLSs from A to B, i.e., \(\lbrace \texttt {follows,worksFor}\rbrace\) and \(\lbrace \texttt {friendOf, worksFor}\rbrace\). These SPLSs can be leveraged to speed up graph traversal. In case the index entries of a non-landmark vertex cannot satisfy the path constraint in a query, a BFS traversal is still necessary.

Query optimization: pruning techniques for false queries. The major issue in query processing is that the index is not fully leveraged if the query result is actually False. To deal with this issue, a pruning technique is proposed in the approach. Consider a toy example in Figure 14(b) and the query \(Q_r(s,t,\alpha)\). Assume that s can reach the landmark v according to the path constraint specified by \(\alpha\). Then, the single-source GTC of v can be used to check whether t is reachable from v according to the path constraint. In case this is False, every vertex u that is reachable from v according to the path constraint can be pruned in the subsequent search of the BFS.

#### 4.1.5 2-Hop-Based Indexes: P2H+ [70].

P2H+ is a 2-hop index for alternation-based queries, designed based on the transitivity of plain reachability and SPLSs. Given the reachability from s to u and from u to t, it follows that t is reachable from s. In addition, if both paths from s to u and from u to t satisfy the path constraint specified by \(\alpha\), the path from s to t can also satisfy the constraint, due to the transitivity of SPLSs (see Section 4.1). Therefore, SPLSs can be added to the index entries of the 2-hop index for processing alternation-based queries.

P2H+ indexing extends the PLL indexing algorithm [102] to deal with alternation-based reachability. The P2H+ indexing algorithm intervenes in the second step of the PLL indexing algorithm by computing the SPLSs while performing backward and forward BFS.

P2H+ applies pruning rules to accelerate index building and remove redundancy in the index. The first rule states that if a vertex v encountered during the current BFS has already been processed (i.e., a BFS from v was performed before the current BFS), v can be safely pruned from further processing in the current BFS. This is because its reachability information has already been recorded. The second pruning rule is that an index entry can be skipped if it can be derived from the current snapshot of the index. The third pruning rule is to remove redundant index entries while computing SPLSs and inserting index entries. To avoid the overhead of insertion followed by deletion, an optimization technique based on edge visiting priority is developed. The idea is to prioritize the visiting of the edges with labels that have been visited in the BFS. Consequently, the index entries with minimal label sets will be inserted first, which can avoid deleting redundant index entries.

#### 4.1.6 2-Hop-Based Indexes: DLCR [23].

DLCR is the latest and most advanced indexing technique for alternation-based queries. It is an extension of P2H+ to dynamic graphs, in that DLCR is also designed based on the 2-hop index, but allows index updates. DLCR ensures that the index is free of any redundancy following index updates. Consider the toy example in Figure 15. After inserting edge \((u,v)\) with label l in the graph, w is reachable from u with SPLS \(\lbrace l\rbrace\), which needs to be recorded in the index. In addition, x can reach w with \(\lbrace l\rbrace\) after the insertion, such that the path from x to w with the label set \(\lbrace l,l^{\prime }\rbrace\) becomes redundant, which needs to be deleted from the index. For the case of deleting edge \((u,v)\) with label l in the graph, the reachability information from x to w with \(\lbrace l\rbrace\) and from u to w with \(\lbrace l\rbrace\) needs to be deleted accordingly. In addition, the path from x to w with \(\lbrace l,l^{\prime }\rbrace\), which was redundant because of the reachability from x to w with \(\lbrace l\rbrace\) before the deletion, needs to be inserted into the index after the edge deletion.

Fig. 15.

A toy example for illustrating index updates in DLCR [23].

DLCR efficiently updates the index by leveraging the current snapshot of the index to reflect the changes. When inserting an edge \((u,v)\) with label \({l}\), DLCR performs forward BFS from vertex u and backward BFS from vertex v to record additional reachability information. It is important to note that these BFS operations do not start from scratch; instead, they leverage the index entries in \(L_{in}(u)\) and \(L_{out}(v)\). During the BFS operations, if the corresponding index entries change for any visited vertex, that vertex is marked as an affected vertex, which is used to identify and remove redundant index entries. The process for edge deletion is similar to that of edge insertion. It is worth emphasizing that to completely remove redundancies after edge insertion or to add all necessary index entries after edge deletion, the maintenance of inverted index entries (see Section 3.2.5) is crucial. For more in-depth information, we direct the readers to the paper [23].

### 4.2 Indexes for Concatenation-Based Queries

In concatenation-based reachability queries, the path constraint defines a label sequence, and the edge labels in the path from the source to the target are repeats of the defined label sequence. In Figure 1(b), \(Q_r(L,B,(\texttt {worksFor}\cdot \texttt {friendOf})^*)=True\) because the sequence of edge labels in the path from L to B via D, H, and G are repeats of \((\texttt {worksFor},\texttt {friendOf})\). Concatenation-based reachability is supported by SPARQL [83], SQL/PGQ [31], and GQL [31].

Minimum repeats. To index concatenation-based reachability, path-label sequences from a source to a target are necessary to record [108]. Recording only the minimum repeats rather than the raw label sequences is sufficient for concatenation-based reachability query processing [108], For instance, given the path-label sequence \((\texttt {worksFor},\texttt {friendOf},\texttt {worksFor},\texttt {friendOf})\), the minimum repeat is \((\texttt {worksFor},\texttt {friendOf})\).

Kernel-based search. With minimum repeats, the GTC that extends the TC with the minimum repeats can be used to process concatenation-based queries. The problem is how to compute the minimum repeats from a source to a target, as there can be an infinite number of minimum repeats due to the existence of cycles in the path. Consider the graph in Figure 1(b) and the problem of computing the minimum repeats from D to J. Due to the existence of the cycle including vertices B, I, and G, the potential number of minimum repeats from D to J is infinite (assuming arbitrary path semantics – see Section 2). The solution to the problem is based on a practical observation that the number of concatenated labels under a Kleene star is usually bounded. Based on the observation, the first reachability index for concatenation-based queries [108] designs a kernel-based search to compute minimum repeats. The idea is to first compute kernels that are essentially label sequences on the fly and then use the kernels to guide the subsequent search. Consider the above example with minimum repeats of length up to 2. The kernel-based search starts the BFS from D. When the BFS visits I with the label sequence \((\texttt {worksFor}, \texttt {friendOf})\), the label sequence is treated as the kernel of this search. Subsequent search will be guided by the kernel and can visit J, which means \((\texttt {worksFor}, \texttt {friendOf})\) is a minimum repeat from D to J.

Transitive minimum repeats. To utilize an efficient index framework, such as 2-hop labeling, minimum repeats are required to be transitive, since advanced indexes rely on local path information to infer reachability along global paths. However, this transitivity property does not generally hold. For example, in Figure 1(b), it is not possible to derive the minimum repeat from L to I along paths passing through G, even though the minimum repeat from L to G is { worksFor} and the minimum repeat from G to I is { friendOf}. To address this issue, the key idea is to use only equivalent minimum repeats when attempting derivation [108]. Given that the minimum repeat from s to v is \(MR1\) and from v to t is \(MR2\), we can derive the minimum repeat from s to t only when \(MR1 = MR2\).

#### 4.2.1 2-Hop-Based Indexes: RLC Index [108].

The RLC index is designed based on the 2-hop index for evaluating plain reachability, and the kernel-based search and transitive minimum repeats for computing minimum repeats so as to evaluate concatenation-based path constraint. For instance, in the graph in Figure 1(a), B is reachable from L with minimum repeat \((\texttt {worksFor},\texttt {friendOf})\), which can be recorded as \((B, (\texttt {worksFor},\texttt {friendOf}))\in L_{out}(L)\). Similarly, B can reach J with the same minimum repeat, which can be recorded as \((B, (\texttt {worksFor},\texttt {friendOf}))\in L_{in}(J)\). The RLC indexing algorithm extends the PLL indexing algorithm by using kernel-based search to compute minimum repeats. Each kernel-based search consists of two phases: kernel search and kernel BFS, which are used to compute kernels and guide the subsequent search using kernels, respectively. The RLC indexing algorithm is equipped with pruning rules to accelerate the index building process, e.g., skipping index entries and vertices during the search. In general, the pruning rules are similar in spirit to the pruning rules in the PLL indexing class for plain reachability, but adapted to the computation of minimum repeats, e.g., pruning rules for skipping vertices can only be applied in the phase of kernel BFS in the RLC indexing algorithm. For processing \(Q_r(s,t,\alpha)\) with the RLC index, the index entries of \(L_(out)(s)\) and \(L_{in}(t)\) are examined to see whether \((t,MR)\in L_{out}(s)\), \((s,MR)\in L_{in}(t)\), or there exist index entries \((v,MR)\) in both \(L_{out}(s)\) and \(L_{in}(t)\).

We present a running example of the RLC index in Figure 16, designed to encompass all minimum repeats involving at most 2 edge labels. This illustrative example exclusively includes index entries relevant to vertices B and L. For \(Q_r(L,J,(\texttt {worksFor}\cdot \texttt {friendOf})^*)\), as there exists \((B,(\texttt {worksFor},\texttt {friendOf}))\) in both \(L_{out}(L)\) and \(L_{in}(J)\), such that the query result is True.

Fig. 16.

A running example of the RLC index built for the graph in Figure 1(b).

### 4.3 Practical Tradeoffs and Guidance

Following the discussion of practical tradeoffs in the context of plain reachability indexes (see Section 3.6), tree-cover–based approaches are generally suitable for sparse and static graphs, where interval labeling can be highly effective. In contrast, 2-hop approaches tend to perform well across a broader range of scenarios, including relatively dense graphs and dynamic updates. In particular, the DLCR index has demonstrated competitive performance in alternation-based reachability. 2-hop indexes are practically appealing due to their broad support for path constraints. They can be extended to handle both alternation and concatenation, making them a solid foundation for path-constrained reachability.

## 5 Open Challenges

Despite many proposed methods, significant challenges remain in integrating full-fledged indexes into modern GDBMSs. These include handling dynamic updates, supporting path constraints, and achieving scalability and parallelism. This section discusses these challenges and future research opportunities.

### 5.1 Large Dynamic Graphs

Design tradeoffs in practical reachability indexes. State-of-the-art plain reachability indexes can be built efficiently even on large graphs. For example, given a graph with 3 million vertices and 16 million edges, BFL [84] can be constructed in just 1.3 seconds, with an index size of 132 megabytes. Query processing using BFL takes only 0.26 microseconds per query on average. This level of efficiency is achieved by using partial indexes instead of complete indexes. We analyzed existing techniques and observed a clear evolution in the design of plain reachability indexes. Early plain reachability indexes were complete, such as tree cover [2] and 2-hop labeling [29]. These were followed by partial indexes without false positives, such as GRIPP [90], and more recently by partial indexes without false negatives, such as BFL [84]. Although both types of partial indexes may require graph traversal, the design of partial indexes without false negatives is generally preferable to those without false positives. This is because the reachability ratio in real-world graphs, which is defined as the number of reachable vertex pairs divided by the total number of vertex pairs, is typically very low [84]. As a result, most queries are likely to return False. Thus, partial indexes without false negatives can return the correct result without traversal in most cases.

Challenges for plain reachability indexes. The main challenge for plain reachability indexes is that partial indexes without false negatives are mainly designed for static graphs, and a recent work, i.e., DBL [62], can only support insertion-only graphs. Designing partial indexes without false negatives for dynamic graphs remains an open challenge.

Challenges for path-constrained reachability indexes. The reachability ratio for path-constrained reachability queries can be even lower because the queries will further apply a path constraint to all retrieved paths from source to target. This calls for the design of a partial index without false negatives. However, the only partial index for path-constrained reachability in the literature is the landmark index [91], which is a partial index without false positives and can only support static graphs. Although DLCR [23] can support dynamic graphs, it is a complete index, and the indexing cost can be high on large graphs. For path-constrained reachability queries, designing partial indexes without false negatives for dynamic graphs remains an open challenge.

Streaming graph processing. Streaming graphs [68], characterized by a continuous stream of vertices and edges, are crucial for real-time analytical applications such as e-commerce [68], social networks [69], and fraud detection [110]. Due to their unbounded nature, computations over streaming graphs are typically performed using a sliding window model, where only the most recent changes within a defined time window are considered. This requires continuously adding and removing edges and vertices, placing considerable pressure on the efficiency of index maintenance for query processing. Most indexing methods designed for static graphs or graphs with rare updates cannot meet the performance demands of real-time streaming scenarios due to the frequent updates. To address this challenge, incremental computation has emerged as an effective strategy for sliding window graph analytics. It enables computation reuse across overlapping windows, proving efficiency for various queries, including regular path queries [40, 68, 113] and connectivity queries [110, 112]. In particular, the Bidirectional Incremental Computation (BIC) model [110] presents a general framework that avoids the physical deletion of edges. By focusing solely on incremental edge insertions, it simplifies index maintenance and enhances computational efficiency. Investigating the use of the BIC model in maintaining reachability indexes and supporting general graph queries in sliding window contexts is a promising research direction.

### 5.2 Various Formalizations of Path-Constrained Reachability Queries

General path constraints. Existing path-constrained reachability indexes can only support a specific type of path constraints: either alternation-based or concatenation-based. However, path constraints occurring in real-world query logs belong to several classes [15], e.g., \(a^*\cdot b^*\), \((a_1 \cup \cdots \cup a_k)\cdot b^*\), and so on, where a and b represent edge labels. Designing reachability indexes for queries with more general path constraints is an open research direction.

Different path semantics. Evaluation of path-constrained queries can be based on various path semantics. However, current indexes can only support specific path semantics. Concatenation-based indexes [108] are designed for arbitrary path semantics, where vertices can be traversed an arbitrary number of times. Alternation-based indexes [25, 50, 70, 91, 117] can be used to evaluate queries based on both simple (non-repeated edges) and arbitrary path semantics. This is because the foundation for building these indexes, i.e., SPLSs, can naturally remove the repeated visiting of edges. In the new standard graph query languages, such as GQL and SQL/PGQ [31], queries can combine restrictors and selectors, which leads to query processing using different path semantics. Restrictors are path predicates so that the number of matches is not infinite. For instance, ACYCLIC imposes non-repeated vertices including the origin and the destination. Selectors are the algorithms that compute the partitions of paths. For instance, ALL SHORTEST will partition the solution space into groups of equal-length paths and eventually select the shortest ones. Therefore, choosing any combination of restrictors and selectors controls the finite sets of matches and also the results. A plethora of indexes can be designed to cover various combinations of selectors and restrictors, out of which are those studied in the current standard graph query languages.

### 5.3 Reachability Indexes on Property Graphs

Reachability queries on property graphs include predicates on edge and vertex properties, referred to as property predicates. Property predicates impose additional constraints on the selection of paths from the source to the target. Existing indexes are not sufficient to process reachability queries on property graphs since they only index graph topology. A theoretical study [60] characterizes property predicates that are tractable based on register automata. However, indexing property graphs for reachability has not been studied and remains an important challenge.

### 5.4 Parallel Computing

Graph processing has significantly advanced with parallel frameworks tailored for both CPU- and GPU-based architectures. CPU-based frameworks such as GRAPE [34] facilitate parallelization by allowing sequential graph algorithms to be integrated through incremental computation and localized evaluation. Ligra [82] provides a lightweight shared-memory solution optimized for graph traversal. GraphMat [86] integrates vertex-centric programming convenience with the efficiency of sparse matrix operations. On the GPU side, inherent advantages like massive parallelism and high memory bandwidth have driven adoption despite persistent challenges, particularly GPU memory constraints and CPU-GPU data transfer bottlenecks. Recent solutions like HyTGraph [94] and CGgraph [30] employ hybrid strategies, dynamically optimizing data transfers based on workload demands to maximize performance. For a deeper insight into GPU graph processing techniques, readers are referred to the comprehensive survey [81].

In the context of reachability indexing, parallelism remains relatively underexplored but shows growing potential. Traditional tree-cover methods, such as GRAIL, rely on DFS-based interval labeling, which poses challenges for parallel execution. A recent GPU-friendly approach [71] addresses this limitation by replacing DFS with multiple rounds of BFS, enabling concurrent labeling across the graph. Recent advancements in the parallel construction of 2-hop indexes [51, 59] adopt the vertex-centric paradigm to compute the label sets \(L_{out}(v)\) and \(L_{in}(v)\) efficiently. These developments in parallel graph processing provide a foundation for designing scalable indexing schemes for path-constrained reachability queries, particularly as modern indexes increasingly build upon tree-cover and 2-hop index frameworks. Furthermore, it would be valuable to explore recent system-level advances in parallel graph processing to design scalable reachability indexes and investigate how such indexes can accelerate broader graph analytics workloads. For example, recent work has leveraged parallel reachability techniques to speed up the computation of SCCs [93].

### 5.5 Integrating Reachability Indexes in Modern GDBMS Architectures

GDBMS research has advanced significantly across both centralized and distributed systems. Centralized GDBMSs have introduced techniques such as predefined joins [49] to accelerate traversals by treating edges as built-in relational joins, columnar and list-based storage layouts [42] for efficient memory access, and worst-case optimal join algorithms [65] for complex subgraph queries. Systems like Kùzu [35] integrate many of these ideas into a graph-native engine. Concurrently, distributed graph data systems have evolved to handle scale and concurrency with innovations like G-TRAN [21], which uses RDMA and decentralized coordination to support high-throughput graph transactions, and GDI [11], a portable RDMA-based interface for building scalable graph engines. These system-level innovations present new opportunities to design scalable reachability indexes that align with modern GDBMS execution and storage models. Integrating such indexes into these architectures can further enhance their analytical capabilities, providing a foundation for complex graph queries with minimal overhead.

Despite these advances in system design, the integration of reachability indexes into general query processing within modern GDBMSs remains underexplored. Most existing work considers reachability indexes in isolation, without considering their role in the overall query execution. A few approaches [37, 58, 85] focus on materializing paths of fixed length and indexing them using B+-trees. However, incorporating reachability indexes into modern GDBMSs and exploiting them to accelerate the evaluation of recursive graph queries remains largely unexplored. An early effort [41] integrates the Ferrari index [80] into RDF-3X [66], showing promising results for processing SPARQL queries with Kleene star semantics. A promising research direction is to investigate how recent indexing techniques for path-constrained reachability can be integrated into GDBMS architectures to support complex recursive graph query processing.

## Footnotes

Slides: https://github.com/dsg-uwaterloo/ozsu-grp/blob/main/An_Overview_of_Reachability_Indexes_on_Graphs.pdf

A chain [48] is a sequence of vertices and for any adjacent pair of vertices \((u,v)\) in the sequence there exists a path or an edge from u to v in the graph.

 3 

In the 2-hop index, a hop can be an edge or a path of an arbitrary length.

 4 

Without the assumption, condition (ii) is equivalent to: t is reachable from s if and only if \(t\in L_{out}(s)\), \(s\in L_{in}(t)\) or \(L_{out}(s)\cap L_{in}(t)\ne \emptyset\).

 5 It has been proven that DL and PLL are equivalent [54].

## References

[1]

Serge Abiteboul and Victor Vianu. 1997. Regular path queries with constraints. In Proceedings of the 16th ACM SIGACT-SIGMOD-SIGART Symposium on Principles of Database Systems. 122–133. DOI:

R. Agrawal, A. Borgida, and H. V. Jagadish. 1989. Efficient management of transitive relationships in large data and knowledge bases. In Proceedings of the ACM SIGMOD International Conference on Management of Data. 253–262. DOI:

Renzo Angles. 2012. A comparison of current graph database models. In Proceedings of the Workshops of 28th International Conference on Data Engineering. 171–177. DOI:

Renzo Angles, Marcelo Arenas, Pablo Barceló, Aidan Hogan, Juan Reutter, and Domagoj Vrgoč. 2017. Foundations of modern query languages for graph databases. ACM Comput. Surv. 50, 5, Article 68 (2017), 40 pages. DOI:

Renzo Angles and Claudio Gutierrez. 2008. Survey of graph database models. ACM Comput. Surv. 40, 1, Article 1 (Feb.2008), 39 pages. DOI:

Renzo Angles and Claudio Gutierrez. 2018. An introduction to graph data management. In Graph Data Management, Fundamental Issues and Recent Developments, George Fletcher, Jan Hidders, and Josep Lluís Larriba-Pey (Eds.). Springer International Publishing, 1–32. DOI:

[7]

Pablo Barceló, Leonid Libkin, Anthony W. Lin, and Peter T. Wood. 2012. Expressive languages for path queries over graph-structured data. ACM Trans. Database Syst. 37, 4, Article 31 (2012), 46 pages. DOI:

[8]

Pablo Barceló Baeza. 2013. Querying graph databases. In Proceedings of the 32nd ACM SIGACT-SIGMOD-SIGART Symposium on Principles of Database Systems. 175–188. DOI:

[9]

Marc Barthélemy. 2011. Spatial networks. Phys. Rep. 499, 1 (2011), 1–101. DOI:

Crossref Google Scholar

[10]

Jon Louis Bentley. 1975. Multidimensional binary search trees used for associative searching. Commun. ACM 18, 9 (1975), 509–517. DOI:

Digital Library Google Scholar

[11]

Maciej Besta, Robert Gerstenberger, Marc Fischer, Michal Podstawski, Nils Blach, Berke Egeli, Georgy Mitenkov, Wojciech Chlapek, Marek Michalewicz, Hubert Niewiadomski, et al. 2023. The graph database interface: Scaling online transactional and analytical graph workloads to hundreds of thousands of cores. In Proceedings of the ACM/IEEE Conference on High Performance Computing, Networking, Storage and Analysis. Article 22, 18 pages.

[12]

Maciej Besta, Robert Gerstenberger, Emanuel Peter, Marc Fischer, Michał Podstawski, Claude Barthels, Gustavo Alonso, and Torsten Hoefler. 2023. Demystifying graph databases: Analysis and taxonomy of data organization, system designs, and graph queries. ACM Comput. Surv. 56, 2, Article 31 (2023), 40 pages. DOI:

Digital Library Google Scholar

[13]

Angela Bonifati and Stefania Dumbrava. 2019. Graph queries: From theory to practice. ACM SIGMOD Rec. 47, 4 (May2019), 5–16. DOI:

Digital Library Google Scholar

[14]

Angela Bonifati, George Fletcher, Hannes Voigt, and Nikolay Yakovets. 2018. Querying Graphs. Morgan & Claypool Publishers.

Crossref Google Scholar

[15]

Angela Bonifati, Wim Martens, and Thomas Timm. 2019. Navigating the maze of Wikidata query logs. In Proceedings of the 28th International World Wide Web Conference 127–138. DOI:

Digital Library Google Scholar

[16]

Ramadhana Bramandia, Byron Choi, and Wee Keong Ng. 2010. Incremental maintenance of 2-hop labeling of large graphs. IEEE Trans. Knowl. and Data Eng. 22, 5 (2010), 682–698. DOI:

Digital Library Google Scholar

[17]

Horst Bunke. 2000. Graph matching: Theoritical foundations, algorithms, and applications. Proceedings of International Conference on Vision Interface Vision Interface. Montreal, 82–88.

[18]

Jing Cai and Chung Keung Poon. 2010. Path-Hop: Efficiently indexing large graphs for reachability queries. In Proceedings of the 19th ACM International Conference on Information and Knowledge Management. 119–128. DOI:

Digital Library Google Scholar

[19]

Diego Calvanese, Giuseppe De Giacomo, Maurizio Lenzerini, and Moshe Y. Vardi. 2002. Rewriting of regular expressions and regular path queries. J. Comput. Syst. Sci 64, 3 (2002), 443–465. DOI:

[20]

D. Calvanese, G. De Giacomo, M. Lenzerini, and M. Y. Vardi. 2003. Reasoning on regular path queries. ACM SIGMOD Rec. 32, 4 (Dec.2003), 83–92. DOI:

Hongzhi Chen, Changji Li, Chenguang Zheng, Chenghuan Huang, Juncheng Fang, James Cheng, and Jian Zhang. 2022. G-tran: A high performance distributed graph database with a decentralized architecture. Proc. VLDB Endowment 15, 11 (July2022), 2545–2558.

[22]

Li Chen, Amarnath Gupta, and M. Erdem Kurul. 2005. Stack-based algorithms for pattern matching on DAGs. In Proceedings of the 31st International Conference on Very Large Data Bases. 493–504. Retrieved from

Xin Chen, You Peng, Sibo Wang, and Jeffrey Xu Yu. 2022. DLCR: Efficient indexing for label-constrained reachability queries on large dynamic graphs. Proc. VLDB Endowment 15, 8 (2022), 1645–1657. DOI:

[24]

Y. Chen and Y. Chen. 2008. An efficient algorithm for answering graph reachability queries. In Proceedings of the 24th International Conference on Data Engineering. 893–902. DOI:

Yangjun Chen and Gagandeep Singh. 2021. Graph indexing for efficient evaluation of label-constrained reachability queries. ACM Trans. Database Syst. 46, 2, Article 8 (2021), 50 pages. DOI:

[26]

James Cheng, Silu Huang, Huanhuan Wu, and Ada Wai-Chee Fu. 2013. TF-Label: A topological-folding labeling scheme for reachability querying in a large graph. In Proceedings of the ACM SIGMOD International Conference on Management of Data. 193–204. DOI:

James Cheng, Zechao Shang, Hong Cheng, Haixun Wang, and Jeffrey Xu Yu. 2012. K-reach: Who is in your small world. Proc. VLDB Endowment 5, 11 (July2012), 1292–1303. DOI:

James Cheng, Zechao Shang, Hong Cheng, Haixun Wang, and Jeffrey Xu Yu. 2014. Efficient processing of k-hop reachability queries. VLDB J. 23, 2 (2014), 227–252.

Edith Cohen, Eran Halperin, Haim Kaplan, and Uri Zwick. 2003. Reachability and distance queries via 2-hop labels. SIAM J. on Comput. 32, 5 (2003), 1338–1355. DOI:

Pengjie Cui, Haotian Liu, Bo Tang, and Ye Yuan. 2024. CGgraph: An ultra-fast graph processing system on modern commodity CPU-GPU co-processor. Proc. VLDB Endowment 17, 6 (Feb.2024), 1405–1417.

Alin Deutsch, Nadime Francis, Alastair Green, Keith Hare, Bei Li, Leonid Libkin, Tobias Lindaaker, Victor Marsault, Wim Martens, Jan Michels, et al. 2022. Graph pattern matching in GQL and SQL/PGQ. In Proceedings of the ACM SIGMOD International Conference on Management of Data. 2246–2258. DOI:

Orri Erling, Alex Averbuch, Josep Larriba-Pey, Hassan Chafi, Andrey Gubichev, Arnau Prat, Minh-Duc Pham, and Peter Boncz. 2015. The LDBC social network benchmark: Interactive workload. In Proceedings of the ACM SIGMOD International Conference on Management of Data. 619–630. DOI:

Wenfei Fan, Jianzhong Li, Shuai Ma, Nan Tang, and Yinghui Wu. 2011. Adding regular expressions to graph reachability and pattern queries. In Proceedings of the 27th International Conference on Data Engineering. 39–50. DOI:

Wenfei Fan, Wenyuan Yu, Jingbo Xu, Jingren Zhou, Xiaojian Luo, Qiang Yin, Ping Lu, Yang Cao, and Ruiqi Xu. 2018. Parallelizing sequential graph computations. ACM Trans. Database Syst. 43, 4, Article 18 (Dec.2018), 39 pages.

[35]

Xiyang Feng, Guodong Jin, Ziyi Chen, Chang Liu, and Semih Salihoğlu. 2023. Kùzu graph database management system. In Proceedings of the Conference on Innovative Data Systems Research, Vol. 7. 25–35.

[36]

George Fletcher and Martin Theobald. 2018. Indexing for graph query evaluation. In Encyclopedia of Big Data Technologies, Sherif Sakr and Albert Y. Zomaya (Eds.). Springer International Publishing, 1–9. DOI:

[37]

George H. L. Fletcher, Jeroen Peters, and Alexandra Poulovassilis. 2016. Efficient regular path query evaluation using path indexes. In Proceedings of the 19th International Conference on Extending Database Technology. 636–639.

[38]

L. R. Foulds. 1992. Digraphs. In Graph Theory Applications. Springer New York, New York, NY, 93–122. DOI:

[39]

Brian Gallagher. 2006. Matching structure and semantics: A survey on graph-based pattern matching. In Proceedings of the AAAI Fall Symposium. 43–53.

[40]

Xiangyang Gou, Xinyi Ye, Lei Zou, and Jeffrey Xu Yu. 2024. LM-SRPQ: Efficiently answering regular path query in streaming graphs. Proc. VLDB Endowment 17, 5 (Jan.2024), 1047–1059.

Andrey Gubichev, Srikanta J. Bedathur, and Stephan Seufert. 2013. Sparqling Kleene: Fast property paths in RDF-3X. In Proceedings of the 1st International Workshop on Graph Data Management Experiences & Systems. 7 pages. DOI:

Pranjal Gupta, Amine Mhedhbi, and Semih Salihoglu. 2021. Columnar storage and list-based processing for graph database management systems. Proc. VLDB Endowment 14, 11 (July2021), 2491–2504. DOI:

Claudio Gutierrez and Juan F. Sequeda. 2021. Knowledge graphs. Commun. ACM 64, 3 (2021), 96–104. DOI:

Haixun Wang, Hao He, Jun Yang, P. S. Yu, and J. X. Yu. 2006. Dual labeling: Answering graph reachability queries in constant time. In Proceedings of the 22nd International Conference on Data Engineering. 75–75. DOI:

Kathrin Hanauer, Monika Henzinger, and Christian Schulz. 2020. Fully dynamic single-source reachability in practice: An experimental study. In Proceedings of the 22nd Symposium on Algorithm Engineering and Experiments. 106–119. DOI:

[46]

Kathrin Hanauer, Christian Schulz, and Jonathan Trummer. 2022. O’Reach: Even faster reachability in large graphs. ACM J. Exp. Algorithmics 27, Article 4.2 (2022), 27 pages. DOI:

[47]

M. R. Henzinger and V. King. 1995. Fully dynamic biconnectivity and transitive closure. In Proceedings of the 36th Annual Symposium on Foundations of Computer Science. 664–672. DOI:

[48]

H. V. Jagadish. 1990. A compression technique to materialize transitive closure. ACM Trans. Database Syst. 15, 4 (1990), 558–598. DOI:

Guodong Jin and Semih Salihoglu. 2022. Making RDBMSs efficient on graph workloads through predefined joins. Proc. VLDB Endowment 15, 5 (Jan.2022), 1011–1023. DOI:

[50]

Ruoming Jin, Hui Hong, Haixun Wang, Ning Ruan, and Yang Xiang. 2010. Computing label-constraint reachability in graph databases. In Proceedings of the ACM SIGMOD International Conference on Management of Data. 123–134. DOI:

[51]

Ruoming Jin, Zhen Peng, Wendell Wu, Feodor Dragan, Gagan Agrawal, and Bin Ren. 2020. Parallelizing pruned landmark labeling: Dealing with dependencies in graph algorithms. In Proceedings of the 34th Annual International Conference on Supercomputing. Article 11, 13 pages. DOI:

[52]

Ruoming Jin, Ning Ruan, Saikat Dey, and Jeffrey Yu Xu. 2012. SCARAB: Scaling reachability computation on large graphs. In Proceedings of the ACM SIGMOD International Conference on Management of Data. 169–180. DOI:

[53]

Ruoming Jin, Ning Ruan, Yang Xiang, and Haixun Wang. 2011. Path-tree: An efficient reachability indexing scheme for large directed graphs. ACM Trans. Database Syst. 36, 1, Article 7 (2011), 44 pages. DOI:

[54]

Ruoming Jin and Guan Wang. 2013. Simple, fast, and scalable reachability oracle. Proc. VLDB Endowment 6, 14 (2013), 1978–1989. DOI:

[55]

Ruoming Jin, Yang Xiang, Ning Ruan, and David Fuhry. 2009. 3-HOP: A high-compression indexing scheme for reachability query. In Proceedings of the ACM SIGMOD International Conference on Management of Data. 813–826. DOI:

[56]

Ruoming Jin, Yang Xiang, Ning Ruan, and Haixun Wang. 2008. Efficiently answering reachability queries on very large directed graphs. In Proceedings of the ACM SIGMOD International Conference on Management of Data. 595–608. DOI:

[57]

Mikaela Koutrouli, Evangelos Karatzas, David Paez-Espino, and Georgios A. Pavlopoulos. 2020. A guide to conquer the biological network era using graph theory. Front. Bioeng. Biotechnol. 8 (2020), 34. DOI:

[58]

Jochem Kuijpers, George Fletcher, Tobias Lindaaker, and Nikolay Yakovets. 2021. Path indexing in the cypher query pipeline. In Proceedings of the 24th International Conference on Extending Database Technology. 582–587. Retrieved from https://openproceedings.org/2021/conf/edbt/p156.pdf

[59]

Wentao Li, Miao Qiao, Lu Qin, Ying Zhang, Lijun Chang, and Xuemin Lin. 2019. Scaling distance labeling on small-world networks. In Proceedings of the ACM SIGMOD International Conference on Management of Data. 1060–1077. DOI:

[60]

Leonid Libkin and Domagoj Vrgoč. 2012. Regular path queries on graphs with data. In Proceedings of the 15th International Conference on Database Theory. 74–85. DOI:

[61]

Lorenzo Livi and Antonello Rizzi. 2013. The graph matching problem. Pattern Anal. Appl. 16, 3 (Aug.2013), 253–283. DOI:

[62]

Qiuyi Lyu, Yuchen Li, Bingsheng He, and Bin Gong. 2021. DBL: Efficient reachability queries on dynamic graphs. In Proceedings of the 26th International Conference on Database Systems for Advanced Applications. 761–777. DOI:

[63]

Nav Mathur. 2021. White Paper: Neo4j for Financial Services. Retrieved June 20, 2025 from https://neo4j.com/whitepapers/financial-services-neo4j

[64]

Florian Merz and Peter Sanders. 2014. PReaCH: A fast lightweight reachability index using pruning and contraction hierarchies. In Proceedings of the 22nd European Symposium on Algorithms. 701–712. DOI:

[65]

Amine Mhedhbi and Semih Salihoglu. 2019. Optimizing subgraph queries by combining binary and worst-case optimal joins. Proc. VLDB Endowment 12, 11 (July2019), 1692–1704.

[66]

Thomas Neumann and Gerhard Weikum. 2008. RDF-3X: A RISC-Style Engine for RDF. Proc. VLDB Endowment 1, 1 (2008), 647–659. DOI:

[67]

Mark Newman. 2010. Networks: An Introduction. Oxford University Press. DOI:

[68]

Anil Pacaci, Angela Bonifati, and M. Tamer Özsu. 2020. Regular path query evaluation on streaming graphs. In Proceedings of the ACM SIGMOD International Conference on Management of Data. 1415–1430. DOI:

[69]

Anil Pacaci, Angela Bonifati, and M. Tamer Özsu. 2022. Evaluating complex queries on streaming graphs. In Proceedings of the 38th International Conference on Data Engineering. 272–285. DOI:

[70]

You Peng, Ying Zhang, Xuemin Lin, Lu Qin, and Wenjie Zhang. 2020. Answering billion-scale label-constrained reachability queries within microsecond. Proc. VLDB Endowment 13, 6 (2020), 812–825. DOI:

[71]

Stefano Quer and Andrea Calabrese. 2020. Graph reachability on parallel many-core architectures. Computation 8, 4 (2020).

[72]

Kaspar Riesen, Xiaoyi Jiang, and Horst Bunke. 2010. Exact and inexact graph matching: Methodology and applications. In Managing and Mining Graph Data, Charu C. Aggarwal and Haixun Wang (Eds.). Vol. 40. 217–247. DOI:

[73]

Liam Roditty. 2013. Decremental maintenance of strongly connected components. In Proceedings of the 24th Annual ACM-SIAM Symposium on Discrete Algorithms. 1143–1150. DOI:

[74]

Liam Roditty and Uri Zwick. 2004. A fully dynamic reachability algorithm for directed graphs with an almost linear update time. In Proceedings of the 36th Annual ACM Symposium on Theory of Computing. 184–191. DOI:

[75]

Siddhartha Sahu, Amine Mhedhbi, Semih Salihoglu, Jimmy Lin, and M. Tamer Özsu. 2017. The ubiquity of large graphs and surprising challenges of graph processing. Proc. VLDB Endowment 11, 4 (2017), 420–431. DOI:

[76]

Siddhartha Sahu, Amine Mhedhbi, Semih Salihoglu, Jimmy Lin, and M. Tamer Özsu. 2020. The ubiquity of large graphs and surprising challenges of graph processing: Extended survey. VLDB J. 29, 2 (2020), 595–618. DOI:

[77]

Sherif Sakr, Angela Bonifati, Hannes Voigt, Alexandru Iosup, Khaled Ammar, Renzo Angles, Walid G. Aref, Marcelo Arenas, Maciej Besta, Peter A. Boncz, et al. 2021. The future is big graphs: A community view on graph processing systems. Commun. ACM 64, 9 (2021), 62–71. DOI:

[78]

R. Schenkel, A. Theobald, and G. Weikum. 2005. Efficient creation and incremental maintenance of the HOPI index for complex XML document collections. In Proceedings of the 21st International Conference on Data Engineering. 360–371. DOI:

[79]

Neha Sengupta, Amitabha Bagchi, Maya Ramanath, and Srikanta Bedathur. 2019. ARROW: Approximating reachability using random walks over web-scale graphs. In Proceedings of the 35th International Conference on Data Engineering. 470–481. DOI:

[80]

S. Seufert, A. Anand, S. Bedathur, and G. Weikum. 2013. FERRARI: Flexible and efficient reachability range assignment for graph indexing. In Proceedings of the 29th International Conference on Data Engineering. 1009–1020. DOI:

Xuanhua Shi, Zhigao Zheng, Yongluan Zhou, Hai Jin, Ligang He, Bo Liu, and Qiang-Sheng Hua. 2018. Graph processing on GPUs: A survey. ACM Comput. Surv. 50, 6, Article 81 (Jan.2018), 35 pages.

Julian Shun and Guy E. Blelloch. 2013. Ligra: A lightweight graph processing framework for shared memory. In Proceedings of the 18th ACM SIGPLAN Symposium on Principles and Practice of Parallel Programming (PPoPP ’13). 135–146.

Harris Steve and Seaborne Andy. 2013. SPARQL 1.1 Query Language. Retrieved June 20, 2025 from https://www.w3.org/TR/2013/REC-sparql11-overview-20130321/

[84]

J. Su, Q. Zhu, H. Wei, and J. X. Yu. 2017. Reachability querying: Can it be even faster? IEEE Trans. Knowl. and Data Eng. 29, 3 (2017), 683–697. DOI:

Jonathan M. Sumrall, George H. L. Fletcher, Alexandra Poulovassilis, Johan Svensson, Magnus Vejlstrup, Chris Vest, and Jim Webber. 2017. Investigations on path indexing for graph databases. In Euro-Par 2016: Parallel Processing Workshops. 532–544.

[86]

Narayanan Sundaram, Nadathur Satish, Md Mostofa Ali Patwary, Subramanya R. Dulloor, Michael J. Anderson, Satya Gautam Vadlamudi, Dipankar Das, and Pradeep Dubey. 2015. GraphMat: High performance graph analytics made productive. Proc. VLDB Endowment 8, 11 (July2015), 1214–1225.

[87]

Robert Tarjan. 1972. Depth-first search and linear graph algorithms. SIAM J. on Comput. 1, 2 (1972), 146–160. DOI:

[88]

The Neo4j Team. 2016. openCypher. Retrieved June 20, 2025 from http://www.opencypher.org

Daniel ten Wolde, Tavneet Singh, Gábor Szárnyas, and Peter A. Boncz. 2023. DuckPGQ: Efficient property graph queries in an analytical RDBMS. In Proceedings of the 13th Biennial Conference on Innovative Data Systems Research. Retrieved from https://www.cidrdb.org/cidr2023/papers/p66-wolde.pdf

[90]

Silke Trißl and Ulf Leser. 2007. Fast and practical indexing and querying of very large graphs. In Proceedings of the ACM SIGMOD International Conference on Management of Data. 845–856. DOI:

Lucien D. J. Valstar, George H. L. Fletcher, and Yuichi Yoshida. 2017. Landmark indexing for evaluation of label-constrained reachability queries. In Proceedings of the ACM SIGMOD International Conference on Management of Data. 345–358. DOI:

[92]

Renê Rodrigues Veloso, Loïc Cerf, Wagner Meira Jr., and Mohammed J. Zaki. 2014. Reachability queries in very large graphs: A fast refined online search approach. In Proceedings of the 17th International Conference on Extending Database Technology. 511–522. Retrieved from https://openproceedings.org/EDBT/2014/paper_166.pdf

[93]

Letong Wang, Xiaojun Dong, Yan Gu, and Yihan Sun. 2023. Parallel strong connectivity based on faster reachability. Proc. ACM Manag. Data 1, 2, Article 114 (June2023), 29 pages. DOI:

[94]

Qiange Wang, Xin Ai, Yanfeng Zhang, Jing Chen, and Ge Yu. 2023. HyTGraph: GPU-accelerated graph processing with hybrid transfer management. In Proceedings of the 39th International Conference on Data Engineering. 558–571.

[95]

Hao Wei, Jeffrey Xu Yu, Can Lu, and Ruoming Jin. 2014. Reachability querying: An independent permutation labeling approach. Proc. VLDB Endowment 7, 12 (2014), 1191–1202. DOI:

[96]

Hao Wei, Jeffrey Xu Yu, Can Lu, and Ruoming Jin. 2018. Reachability querying: An independent permutation labeling approach. VLDB J. 27, 1 (2018), 1–26. DOI:

[97]

Mathias Weller. 2014. Optimal hub labeling is NP-complete. arxiv:1407.8373 [cs.CC]. Retrieved from https://arxiv.org/abs/1407.8373

[98]

Peter T. Wood. 2012. Query languages for graph databases. ACM SIGMOD Rec. 41, 1 (2012), 50–60. DOI:

[99]

Kun Xu, Lei Zou, Jeffery Xu Yu, Lei Chen, Yanghua Xiao, and Dongyan Zhao. 2011. Answering label-constraint reachability in large graphs. In Proceedings of the 20th ACM International Conference on Information and Knowledge Management. 1595–1600. DOI:

[100]

Junchi Yan, Xu-Cheng Yin, Weiyao Lin, Cheng Deng, Hongyuan Zha, and Xiaokang Yang. 2016. A short survey of recent advances in graph matching. In Proceedings of the of the 2016 ACM on International Conference on Multimedia Retrieval. 167–174. DOI:

[101]

Bohua Yang, Dong Wen, Lu Qin, Ying Zhang, Xubo Wang, and Xuemin Lin. 2019. Fully dynamic depth-first search in directed graphs. Proc. VLDB Endowment 13, 2 (Oct.2019), 142–154. DOI:

[102]

Yosuke Yano, Takuya Akiba, Yoichi Iwata, and Yuichi Yoshida. 2013. Fast and scalable reachability queries on graphs by pruned labeling with landmarks and paths. In Proceedings of the 22nd ACM International Conference on Information and Knowledge Management. 1601–1606. DOI:

[103]

Hilmi Yildirim, Vineet Chaoji, and Mohammed J. Zaki. 2010. GRAIL: Scalable reachability index for large graphs. Proc. VLDB Endowment 3, 1–2 (2010), 276–284. DOI:

[104]

Hilmi Yildirim, Vineet Chaoji, and Mohammed J. Zaki. 2013. DAGGER: A scalable index for reachability queries in large dynamic graphs. arxiv:1301.0977. Retrieved from https://arxiv.org/abs/1301.0977

[105]

Jeffrey Xu Yu and Jiefeng Cheng. 2010. Graph reachability queries: A survey. In Managing and Mining Graph Data, Charu C. Aggarwal and Haixun Wang (Eds.). Vol. 40. Springer US, 181–215. DOI:

[106]

Pang Yue, Zou Lei, and Liu Yu. 2023. IFCA: Index-free community-aware reachability processing over large dynamic graphs. In Proceedings of the 39th International Conference on Data Engineering. 2211–2225. DOI:

[107]

Li Zeng, Jinhua Zhou, Shijun Qin, Haoran Cai, Rongqian Zhao, and Xin Chen. 2022. SQLG+: Efficient k-hop query processing on RDBMS. In Proceedings of the 27th International Conference on Database Systems for Advanced Applications. 430–442.

[108]

Chao Zhang, Angela Bonifati, Hugo Kapp, Vlad Ioan Haprian, and Jean-Pierre Lozi. 2023. A reachability index for recursive label-concatenated graph queries. In Proceedings of the 39th International Conference on Data Engineering. 66–80. DOI:

[109]

Chao Zhang, Angela Bonifati, and M. Tamer Özsu. 2023. An overview of reachability indexes on graphs. In Companion of ACM SIGMOD International Conference on Management of Data. 61–68. DOI:

[110]

Chao Zhang, Angela Bonifati, and M. Tamer Özsu. 2024. Incremental sliding window connectivity over streaming graphs. Proc. VLDB Endowment 17, 10 (June2024), 2473–2486.

Chao Zhang, Angela Bonifati, and M. Tamer Özsu. 2023. Indexing techniques for graph reachability queries. arxiv:2311.03542 [cs.DB]. Retrieved from https://arxiv.org/abs/2311.03542

Chao Zhang, Angela Bonifati, and Tamer Özsu. 2025. Low-Latency sliding window connectivity. arxiv:2410.00884 [cs.DB]. Retrieved from https://arxiv.org/abs/2410.00884

Siyuan Zhang, Zhenying He, Yinan Jing, Kai Zhang, and X. Sean Wang. 2024. MWP: Multi-window parallel evaluation of regular path queries on streaming graphs. Proc. ACM Manag. Data 2, 1, Article 5 (Mar.2024), 26 pages.

Junfeng Zhou, Jeffrey Xu Yu, Yaxian Qiu, Xian Tang, Ziyang Chen, and Ming Du. 2023. Fast reachability queries answering based on RCN reduction. IEEE Trans. Knowl. and Data Eng. 35, 3 (2023), 2590–2609. DOI:

[115]

Junfeng Zhou, Shijie Zhou, Jeffrey Xu Yu, Hao Wei, Ziyang Chen, and Xian Tang. 2017. DAG reduction: Fast answering reachability queries. In Proceedings of the ACM SIGMOD International Conference on Management of Data. 375–390. DOI:

[116]

Andy Diwen Zhu, Wenqing Lin, Sibo Wang, and Xiaokui Xiao. 2014. Reachability queries on large dynamic graphs: A total order approach. In Proceedings of the ACM SIGMOD International Conference on Management of Data. 1323–1334. DOI:

[117]

Lei Zou, Kun Xu, Jeffrey Xu Yu, Lei Chen, Yanghua Xiao, and Dongyan Zhao. 2014. Efficient processing of label-constraint reachability queries in large graphs. Inf. Syst. 40 (Mar.2014), 47–66. DOI:

M. Tamer Özsu. 2016. A survey of RDF data management systems. Front. Comput. Sci. 10 (Apr.2016), 418–432. DOI:

Issue’s Table of Contents

#### Publication History

Published: 08 December 2025

Angela Bonifati

Department of Computer Science, Lyon 1 University, Lyon, France

https://orcid.org/0000-0002-9582-869X

M. Tamer Özsu

Cheriton School of Computer Science, University of Waterloo, Waterloo, Canada