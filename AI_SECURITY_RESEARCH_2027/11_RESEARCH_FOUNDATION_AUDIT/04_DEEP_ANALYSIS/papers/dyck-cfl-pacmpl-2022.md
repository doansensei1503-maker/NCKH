# Dyck-CFL (PACMPL 2022)

**Full title:** Indexing the Extended Dyck-CFL Reachability for Context-Sensitive Program Analyses

**DOI:** `10.1145/3563339`  
**Year:** 2022  
**Venue:** Proceedings of the ACM on Programming Languages  
**Access level at time of analysis:** ABSTRACT_ONLY

> **Trang thai:** **CHUA DOC TOAN VAN.** Chi duoc ho tro cho nhan dinh nam trong abstract. Moi nhan dinh duoc ghi 'theo abstract'.

**Ghi chu kiem toan:** Context-sensitive reachability indexing.

## Abstract (nguon)

Many context-sensitive dataflow analyses can be formulated as an extended Dyck-CFL reachability problem, where function calls and returns are modeled as partially matched parentheses. Unfortunately, despite many works on the standard Dyck-CFL reachability problem, solving the extended version is still of quadratic space complexity and nearly cubic time complexity, significantly limiting the scalability of program analyses. This paper, for the first time to the best of our knowledge, presents a cheap approach to transforming the extended Dyck-CFL reachability problem to conventional graph reachability, a much easier and well-studied problem. This transformation allows us to benefit from recent advances in reachability indexing schemes, making it possible to answer any reachability query in a context-sensitive dataflow analysis within almost constant time plus only a few extra spaces. We have implemented our approach in two common context-sensitive dataflow analyses, one determines pointer alias relations and the other tracks information flows. Experimental results demonstrate that, compared to their original analyses, we can achieve orders of magnitude (10
             2 
            × to 10
             5 
            ×) speedup at the cost of only a moderate space overhead. Our implementation is publicly available.

## Phan tich chi tiet (33 muc theo Master Prompt)

_Muc nay duoc hoan chien o phien phan tich chuyen sau khi xac nhan muc do tiep can toan van._

## Vi tri lien quan voi SARC/APEX

_Xem `05_NOVELTY_AUDIT/MATHEMATICAL_EQUIVALENCE_MATRIX.csv` va `ALGORITHM_OVERLAP_MATRIX.csv`._

