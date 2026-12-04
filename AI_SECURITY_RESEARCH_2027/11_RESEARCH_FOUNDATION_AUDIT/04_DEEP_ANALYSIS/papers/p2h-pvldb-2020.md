# P2H+ (PVLDB 2020)

**Full title:** Answering Billion-scale Label-constrained Reachability Queries within Microseconds

**DOI:** `10.14778/3380750.3380753`  
**Year:** 2020  
**Venue:** Proceedings of the VLDB Endowment  
**Access level at time of analysis:** FULL_TEXT

> **Trang thai:** Da doc toan van. Cac nhan dinh duoc trich dan theo section/theorem/equation cu the.

**Ghi chu kiem toan:** Day la cong trinh goc cua P2H+; DOI da xac minh tu Crossref.

## Abstract (nguon)

In this paper, we study the problem of label-constrained reachability (LCR) query which is fundamental in many applications with directed edge-label graphs. Although the classical reachability query (i.e., reachability query without label constraint) has been extensively studied, LCR query is much more challenging because the number of possible label constraint set is exponential to the size of the labels. We observe that the existing techniques for LCR queries only construct partial index for better scalability, and their worst query time is not guaranteed and could be the same as an online breadth-first search (BFS). 
                   In this paper, we propose novel label-constrained 2-hop indexing techniques with novel pruning rules and order strategies. It is shown that our worst query time could be bounded by the in-out index entry size. With all these techniques, comprehensive experiments show that our proposed methods significantly outperform the state-of-the-art technique in terms of query response time (up to 5 orders of magnitude speedup), index size and index construction time. In particular, our proposed method can answer LCR queries within microsecond over billion-scale graphs in a single machine.

## Phan tich chi tiet (33 muc theo Master Prompt)

_Muc nay duoc hoan chien o phien phan tich chuyen sau khi xac nhan muc do tiep can toan van._

## Vi tri lien quan voi SARC/APEX

_Xem `05_NOVELTY_AUDIT/MATHEMATICAL_EQUIVALENCE_MATRIX.csv` va `ALGORITHM_OVERLAP_MATRIX.csv`._

