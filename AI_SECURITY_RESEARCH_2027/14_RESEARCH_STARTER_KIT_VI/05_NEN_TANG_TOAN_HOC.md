# 05 — NỀN TẢNG TOÁN HỌC CHO SARC / APEX

> **Tài liệu tự học (teaching document)** cho tác giả của đề tài
> **SARC**: *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs*
> và thuật toán **APEX** (*Absence Proof EXactness* — tên làm việc tạm thời của chỉ mục đề xuất).
>
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật được ghi song ngữ ở lần xuất hiện đầu tiên.
> Tên biến, công thức, DOI, tên bài báo, tên tác giả và mã định danh giữ nguyên tiếng Anh.

---

## 0. Ghi chú quan trọng về tình trạng khoa học của đề tài

Trước khi học bất kỳ môn toán nào, bạn cần hiểu điều này. Tài liệu này dạy **nền tảng** — những
kết quả đã có sẵn trong sách giáo trình và bài báo, được trích dẫn đầy đủ. Nhưng đề tài SARC/APEX
**chưa có định lý nào được chứng minh**.

### 0.1. Bảng trạng thái các kết quả được nhắc đến trong tài liệu này

| Mã | Nội dung | Trạng thái |
|---|---|---|
| **T1** | Định lý tính đúng đắn (soundness): chỉ mục trả `FALSE` khi truy vấn thực sự không thỏa mãn | **PROPOSED — chưa được chứng minh** |
| **T2** | Đặc trưng không gian: \(\lvert S\rvert = O(\lvert V\rvert \cdot f(\lvert\mathcal{P}\rvert))\) | **PROPOSED — chưa được chứng minh** |
| **T3** | Cận dưới (lower bound): không tồn tại chỉ mục sound-partial có không gian dưới bậc hai cho ngôn ngữ nhãn mã hóa nhóm tự do | **PROPOSED — chưa được chứng minh** |
| **T4** | Cận khấu hao (amortised bound): tổng chi phí chèn \(O(\lvert V\rvert \cdot a)\) | **PROPOSED — chưa được chứng minh** |
| **T5** | Tính cực đại (maximality) của ngữ nghĩa ba giá trị TRUE/FALSE/UNKNOWN | **PROPOSED — chưa được chứng minh** |
| **A.1** | Chứng nhận bao đóng nhãn (label-closure certificate) là sound cho \(s \neq t\) | **ĐÃ CHỨNG MINH** + kiểm chứng máy (23 112 bộ ba, 0 chứng nhận sai) |
| **A.3** | Chỉ mục bao đóng nhãn \(\mathcal{I}_{\mathrm{LC}}\) là sound | **ĐÃ CHỨNG MINH** |
| **A.4** | \(\mathcal{I}_{\mathrm{LC}}\) yếu: CAR chỉ 26.5 %–39.0 % | **ĐÃ CHỨNG MINH** (lập luận + đo đạc) |
| **A.5** | Chỉ mục đầy đủ (complete) target-aware là chính xác: CAR = 100 % | **ĐÃ CHỨNG MINH** + đo đạc |
| **R1–R5** | Bậc thang nghiên cứu còn mở (bậc thang hạn chế, bản dựng partial, phân tích khấu hao, đặc trưng, kiểm chứng thực nghiệm) | **MỞ** |

> **Nguyên tắc bất di bất dịch của tài liệu này:** mỗi khi tài liệu trình bày một kết quả của đề tài,
> nó ghi rõ **“chưa được chứng minh”**. Tài liệu này **không** chứng minh T1–T5 và cũng không giả
> vờ rằng chúng đã được chứng minh. Những gì tài liệu này *chứng minh* chỉ là các kết quả nền
> tảng đã xuất bản — và mỗi kết quả như vậy đều kèm trích dẫn cụ thể.

### 0.2. Tại sao tài liệu này tồn tại

Bạn (tác giả) là một lập trình viên Python giỏi nhưng yếu toán học. Đề tài SARC/APEX đòi hỏi:

1. **Viết định lý và chứng minh** — không có cách nào khác.
2. **Đọc phần "Proof" của bài báo** mà không bị lạc — đây là kỹ năng bắt buộc.
3. **Phân biệt** "cái gì đã biết" với "cái gì tôi đang cố chứng minh" — đây là điều phân biệt tác giả
   nghiên cứu với người đọc lướt web.
4. **Phát hiện lỗ hổng** trong lập luận của chính mình — reviewer sẽ tìm ra nếu bạn không tìm trước.

Mục tiêu của tài liệu này không phải là biến bạn thành nhà toán học. Mục tiêu là đưa bạn đến
**trình độ L2** (suy luận) trên các mục liên quan, và **L3** (phê phán) ở đúng những chỗ bạn sẽ
phải dùng khi đọc DLCR, CSUR 2025 và bài của mình.

### 0.3. Quy ước ký hiệu (notation) — dùng xuyên suốt

Dựa trên `04_MATHEMATICAL_MODEL/DEFINITIONS.md` và
`11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md`:

| Ký hiệu | Ý nghĩa |
|---|---|
| \(\mathcal{L}\) | Bảng chữ cái nhãn (label alphabet) hữu hạn, khác rỗng; \(\sigma = \lvert\mathcal{L}\rvert\) |
| \(G_t = (V_t, E_t, \lambda_t)\) | Đồ thị có hướng có nhãn tại thời điểm \(t\) |
| \(V_t\) | Tập đỉnh (node) — mỗi đỉnh là một bước thực thi của agent |
| \(E_t \subseteq V_t \times V_t\) | Quan hệ phụ thuộc nhân quả; \(u \to v\) nghĩa là "sự thực thi của \(v\) phụ thuộc nhân quả vào \(u\)" |
| \(\lambda_t : E_t \to \mathcal{L}\) | Hàm gán nhãn cho cạnh |
| \(\ell(u,v)\) | Nhãn của cạnh \((u,v)\) |
| \(2^{\mathcal{L}}\) | Lũy thừa tập (power set) của \(\mathcal{L}\) |
| \(\mathcal{P} \subseteq 2^{\mathcal{L}}\) | Chính sách (policy): tập các tập nhãn *bắt buộc* |
| \(P \subseteq L\) | Đường đi có tập nhãn \(L\) **thỏa mãn** chính sách \(\mathcal{P}\) nếu \(\exists P \in \mathcal{P}\) với \(P \subseteq L\) |
| \(\sqsubseteq\) | Quan hệ bao hàm tập hợp: \(A \sqsubseteq B \iff A \subseteq B\) |
| \(\Lambda(P)\) | **Tập nhãn** của đường đi \(P\): \(\Lambda(P) = \{\ell(e) : e \in P\} \subseteq \mathcal{L}\) |
| \(s \mathrel{\substack{\xrightarrow{\ \lambda\ }\\ \mathcal{P}}} t\) | Tồn tại đường đi từ \(s\) đến \(t\) thỏa mãn chính sách \(\mathcal{P}\) |
| \(\mathcal{M}(s,t)\) | Họ nhãn tối thiểu (antichain) — xem Mục 14 |
| \(I(q)\) | Câu trả lời của chỉ mục \(I\) cho truy vấn \(q\): một trong `TRUE`, `FALSE`, `UNKNOWN` |

**Điều kiện soundness** (điều kiện trung tâm của đề tài, cũng là nội dung của T1 — *chưa chứng minh*):

\[
\text{Sound}(I) \;\iff\; \forall q,\; I(q) = \mathsf{false} \;\Longrightarrow\; \neg\exists \text{ path } s \mathrel{\substack{\xrightarrow{\ \lambda\ }\\ \mathcal{P}}} t
\]

Nói cách khác: **chỉ mục không bao giờ chứng nhận "vắng mặt" một cái thực sự tồn tại.**
Đây chính là điều kiện *"không có âm tính giả (no false negative)"*.

### 0.4. Danh mục tài liệu tham khảo dùng trong tài liệu này

Mỗi mục dưới đây đều được trích dẫn trong văn bản. Toàn bộ DOI đã được kiểm chứng qua
Crossref/Dagstuhl API vào 2026-12-04.

| Mã | Tài liệu | Kiểm chứng |
|---|---|---|
| **[CLRS]** | Cormen, Lehtonen, Rivest, Stein. *Introduction to Algorithms*, 3rd ed., MIT Press, 2009. | Sách giáo trình — không DOI |
| **[KT]** | Kleinberg, Tardos. *Algorithm Design*, Addison-Wesley, 2005. | Sách giáo trình — không DOI |
| **[Rosen]** | Rosen. *Discrete Mathematics and Its Applications*, 7th ed., McGraw-Hill, 2012. | Sách giáo trình — không DOI |
| **[KGP]** | Knuth, Graham, Patashnik. *Concrete Mathematics*, 2nd ed., Addison-Wesley, 1994. | Sách giáo trình — không DOI |
| **[LCS]** | Lehman, Leighton, Torsion. *Mathematics for Computer Science*, 2010 (bản cập nhật, miễn phí). | https://web.mit.edu/6.042/spring18/mcs.pdf |
| **[CSUR25]** | Zhang, C.; Bonifati, A.; Özsu, M. T. *Indexing Techniques for Graph Reachability Queries.* ACM Computing Surveys 58(6), Art. 156, 2025. | DOI `10.1145/3776737` ✅ |
| **[DLCR22]** | Chen, X.; Peng, Y.; Wang, S.; Yu, J. X. *DLCR: Efficient Indexing for Label-Constrained Reachability Queries on Large Dynamic Graphs.* PVLDB 15(8):1645–1657, 2022. | DOI `10.14778/3529337.3529348` ✅ |
| **[TODS21]** | Chen, Y.; Singh, G. *Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries.* ACM TODS 46(2):1–50, 2021. | DOI `10.1145/3451159` ✅ (bản toàn văn **CHƯA** đọc — phân tích ở mức abstract) |
| **[RLC23]** | Zhang, C.; Bonifati, A.; Kapp, H.; Haprian, V. I.; Lozi, J.-P. *A Reachability Index for Recursive Label-Concatenated Graph Queries.* ICDE 2023:67–81. | DOI `10.1109/icde55515.2023.00013`, arXiv `2203.08606` ✅ (đã đọc toàn văn) |
| **[SEA25]** | Bulteau, L.; David, P.-Y.; Horn, F.; Tran-Girard, E. *Incremental Reachability Index.* SEA 2025, LIPIcs vol. 338, pp. 9:1–9:16. | DOI `10.4230/LIPIcs.SEA.2025.9` ✅ (đã đọc toàn văn, CC-BY-4.0) |
| **[LM17]** | Valstar, L. D. J.; Fletcher, G. H. L.; Yoshida, Y. *Landmark Indexing for Evaluation of Label-Constrained Reachability Queries.* SIGMOD 2017:345–358. | DOI `10.1145/3035918.3035955` ✅ |
| **[GRAIL10]** | Yildirim, H.; Chaoji, V.; Zaki, M. J. *GRAIL: Scalable Reachability Index for Large Graphs.* PVLDB 3(1–2):276–284, 2010. | DOI `10.14778/1920841.1920879` ✅ |
| **[IFCA23]** | Pang, Y.; Zou, L.; Liu, Y. *IFCA: Index-Free Community-Aware Reachability Processing Over Large Dynamic Graphs.* ICDE 2023:2220–2234. | DOI `10.1109/icde55515.2023.00172` ✅ |
| **[TTP26]** | Byrd, A. (tác giả đơn). *Transitive Taint Propagation for Shared Agent State* (3 bản Zenodo, 2026). | DOI `10.5281/zenodo.20786402` / `20793383` / `20838847` ✅ (đã đọc toàn văn) |

---

## Mục lục (Table of Contents)

- [0. Ghi chú quan trọng về tình trạng khoa học của đề tài](#0-ghi-chú-quan-trọng-về-tình-trạng-khoa-học-của-đề-tài)
- [1. Logic mệnh đề (propositional logic)](#1-logic-mệnh-đề-propositional-logic)
- [2. Logic vị từ (predicate logic)](#2-logic-vị-từ-predicate-logic)
- [3. Lý thuyết tập hợp (set theory)](#3-lý-thuyết-tập-hợp-set-theory)
- [4. Quan hệ và ánh xạ (relations and functions)](#4-quan-hệ-và-ánh-xạ-relations-and-functions)
- [5. Phương pháp chứng minh toán học (proof methods)](#5-phương-pháp-chứng-minh-toán-học-proof-methods)
- [6. Quy nạp toán học (mathematical induction)](#6-quy-nạp-toán-học-mathematical-induction)
- [7. Phản chứng (contradiction)](#7-phản-chứng-contradiction)
- [8. Phản ví dụ (counterexample)](#8-phản-ví-dụ-counterexample)
- [9. Lý thuyết đồ thị (graph theory)](#9-lý-thuyết-đồ-thị-graph-theory)
- [10. Đồ thị có hướng (directed graph)](#10-đồ-thị-có-hướng-directed-graph)
- [11. DAG (directed acyclic graph)](#11-dag-directed-acyclic-graph)
- [12. Đường đi và tính khả đạt (paths and reachability)](#12-đường-đi-và-tính-khả-đạt-paths-and-reachability)
- [13. Bao đóng bắc cầu (transitive closure)](#13-bao-đóng-bắc-cầu-transitive-closure)
- [14. Tính khả đạt có ràng buộc nhãn (label-constrained reachability)](#14-tính-khả-đạt-có-ràng-buộc-nhãn-label-constrained-reachability)
- [15. Đồ thị động (dynamic graph)](#15-đồ-thị-động-dynamic-graph)
- [16. Đơn điệu (monotonicity)](#16-đơn-điệu-monotonicity)
- [17. Lý thuyết điểm cố định (fixed-point theory)](#17-lý-thuyết-điểm-cố-định-fixed-point-theory)
- [18. Tính đúng đắn (soundness)](#18-tính-đúng-đắn-soundness)
- [19. Tính đầy đủ (completeness)](#19-tính-đầy-đủ-completeness)
- [20. Lỗi một chiều (one-sided error)](#20-lỗi-một-chiều-one-sided-error)
- [21. Độ phức tạp thuật toán (algorithmic complexity)](#21-độ-phức-tạp-thuật-toán-algorithmic-complexity)
- [22. Phân tích khấu hao (amortised analysis)](#22-phân-tích-khấu-hao-amortised-analysis)
- [23. Đánh đổi không gian-thời gian (space-time trade-off)](#23-đánh-đổi-không-gian-thời-gian-space-time-trade-off)
- [24. Diễn giải trừu tượng (abstract interpretation)](#24-diễn-giải-trừu-tượng-abstract-interpretation)
- [25. Các kiến thức bổ sung thực sự cần thiết](#25-các-kiến-thức-bổ sung-thực-sự-cần-thiết)
- [Phụ lục A. Lịch tự học 12 tuần](#phụ-lục-a-lịch-tự-học-12-tuần)
- [Phụ lục B. Checklist bài tập](#phụ-lục-b-checklist-bài-tập)
- [Phụ lục C. Bảng tra nhanh ký hiệu](#phụ-lục-c-bảng-tra-nhanh-ký-hiệu)

---

# 1. Logic mệnh đề (propositional logic)

## 1.1. Định nghĩa

**Định nghĩa 1.1 (Câu lệnh mệnh đề — proposition).** Một **mệnh đề** (proposition) là một câu
khai báo có giá trị đúng hoặc sai *không phụ thuộc vào thời điểm hay bối cảnh*. Ký hiệu một
mệnh đề bằng chữ cái \(p, q, r, s, \ldots\). Trong logic mệnh đề, chúng ta **không** phân tích
nội dung bên trong của mệnh đề — chúng ta chỉ quan tâm đến quan hệ logic giữa chúng.

**Định nghĩa 1.2 (Cú pháp).** Ngôn ngữ mệnh đề được sinh bởi:

- Tập **nguyên tử** (atoms): \(p, q, r, \ldots\)
- **Hàm nối logic** (connectives): \(\neg\) (phủ định — NOT), \(\wedge\) (hội — AND),
  \(\lor\) (tuyển — OR), \(\to\) (hàm ý — IMPLIES), \(\leftrightarrow\) (tương đương — IFF)
- Dấu ngoặc `( )`

Công thức (formula) được định nghĩa đệ quy:

\[
\begin{aligned}
\varphi ::= &\; p \quad\text{(nguyên tử)} \\
             |\; \neg\varphi \quad\text{(phủ định)} \\
             |\; (\varphi \wedge \psi) \quad\text{(hội)} \\
             |\; (\varphi \lor \psi) \quad\text{(tuyển)} \\
             |\; (\varphi \to \psi) \quad\text{(hàm ý)} \\
             |\; (\varphi \leftrightarrow \psi) \quad\text{(tương đương)}
\end{aligned}
\]

**Định nghĩa 1.3 (Ký hiệu → và ↔).** Chúng ta dùng hai quy ước viết tắt rất quan trọng:

\[
\varphi \to \psi \quad\equiv\quad \neg\varphi \lor \psi
\]
\[
\varphi \leftrightarrow \psi \quad\equiv\quad (\varphi \to \psi) \wedge (\psi \to \varphi)
\]

Ký hiệu \(\equiv\) nghĩa là "định nghĩa bằng" — hai vế có **cùng tập các mô hình thỏa mãn**.

**Định nghĩa 1.4 (Mô hình / gán — valuation).** Một **gán** (valuation) là một hàm
\(v : \{\text{nguyên tử}\} \to \{\mathsf{T}, \mathsf{F}\}\). Một công thức \(\varphi\) **thỏa mãn**
(satisfies) \(v\), ký hiệu \(v \models \varphi\), nếu giá trị của \(\varphi\) dưới \(v\) là \(\mathsf{T}\).

**Định nghĩa 1.5 (Hệ thống bốn nguyên tử — bảng chân trị).** Với hai nguyên tử \(p, q\):

| \(p\) | \(q\) | \(\neg p\) | \(p \wedge q\) | \(p \lor q\) | \(p \to q\) | \(p \leftrightarrow q\) |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| T | T | F | T | T | T | T |
| T | F | F | F | T | F | F |
| F | T | T | F | T | T | F |
| F | F | T | F | F | T | T |

Đọc cột \(\to\): chỉ khi \(p = \mathsf{T}\) và \(q = \mathsf{F}\) thì \(p \to q\) mới sai.
Đọc cột \(\leftrightarrow\): chỉ khi \(p \neq q\) thì sai.

**Định nghĩa 1.6 (Tương đương — tautology, contradiction, contingency).** Một công thức \(\varphi\) là:

- **Hằng đúng (tautology)** nếu \(v \models \varphi\) với **mọi** gán \(v\).
- **Hằng sai (contradiction)** nếu \(v \not\models \varphi\) với **mọi** gán \(v\).
- **Tùy thuộc (contingency)** nếu không rơi vào hai trường hợp trên.

**Định nghĩa 1.7 (Tương đương hợp lệ — logical equivalence).** \(\varphi \equiv \psi\) nếu chúng
cùng đúng/sai dưới mọi gán, tức \(\mathrm{Sat}(\varphi) = \mathrm{Sat}(\psi)\) với
\(\mathrm{Sat}(\varphi) = \{v : v \models \varphi\}\).

**Định nghĩa 1.8 (Dạng chuẩn — CNF/DNF).**

- Công thức ở **dạng tổng hợp chuẩn** (disjunctive normal form, DNF) là hội của các
  **câu (clause)** mà mỗi câu là một tuyển của các **lit** (literal — nguyên tử hoặc phủ định
  của nguyên tử).
- Công thức ở **dạng tích hợp chuẩn** (conjunctive normal form, CNF) là tuyển của các câu,
  mỗi câu là một hội của các lit.

**Định nghĩa 1.9 (Thỏa mãn — SAT).** Một công thức \(\varphi\) **thỏa mãn** (satisfiable) nếu
tồn tại một gán \(v\) với \(v \models \varphi\). Bài toán **SAT**: cho \(\varphi\), tìm một gán
thỏa mãn, hoặc kết luận không tồn tại.

## 1.2. Giải thích trực quan

Hãy hình dung mệnh đề như một **công tắc bật/tắt** (on/off switch). Mỗi mệnh đề là một công tắc
chỉ có hai trạng thái. Câu hỏi mà logic mệnh đề trả lời là: *"với mọi cách gán trạng thái cho các
công tắc, liệu biểu thức tổng hợp có luôn bật không?"*

Ví dụ trực quan với đề tài SARC — hãy nghĩ về một truy vấn khả đạt:

- \(p\): *"Tồn tại một đường đi thỏa chính sách \(\mathcal{P}\) từ \(s\) đến \(t\)"*
- \(q\): *"Chỉ mục \(I\) trả về `FALSE`"*

Câu hỏi soundness là: *"có phải \(q \to \neg p\) luôn đúng không?"*. Đó là một **hằng đúng**
trong logic mệnh đề — nhưng **chỉ** khi \(p\) và \(q\) là hai mệnh đề cố định. Với đồ thị thay
đổi, chúng ta cần một ngôn ngữ mạnh hơn (logic vị từ, Mục 2) để nói về *mọi* truy vấn \(q\).

Một hình ảnh khác: logic mệnh đề là **bảng chân trị** — kiểu kiểm tra mã mà máy tính thực sự làm.
Đây là nền tảng của các bộ giải quyết (SAT solver) mà sau này sẽ xuất hiện trong bài báo của bạn
để so sánh với "policy là hội các điều kiện nhãn".

## 1.3. Ví dụ nhỏ giải bằng tay

**Ví dụ 1.1.** Xét hai mệnh đề:

- \(p\): "Đường đi \(s \leadsto t\) tồn tại" (có thể không thỏa nhãn)
- \(q\): "Tồn tại đường đi thỏa chính sách từ \(s\) đến \(t\)"

Hãy xây dựng bảng chân trị cho \(p \to q\), và xác định công thức này là hằng đúng, hằng sai hay
tùy thuộc.

**Lời giải.** Bước 1: liệt kê 4 gán.

| \(p\) | \(q\) | \(p \to q \equiv \neg p \lor q\) |
|:---:|:---:|:---:|
| T | T | \(\neg T \lor T = F \lor T = \mathsf{T}\) |
| T | F | \(\neg T \lor F = F \lor F = \mathsf{F}\) |
| F | T | \(\neg F \lor T = T \lor T = \mathsf{T}\) |
| F | F | \(\neg F \lor F = T \lor F = \mathsf{T}\) |

Bước 2: cột cuối là \(\mathsf{T}, \mathsf{F}, \mathsf{T}, \mathsf{T}\) — có cả T lẫn F ⇒ đây là
**tùy thuộc** (contingency), không phải hằng đúng.

Bước 3: **diễn giải trong ngữ cảnh SARC**. Gán \((p,q) = (\mathsf{T}, \mathsf{F})\) nghĩa là:
*"Có một đường đi từ \(s\) đến \(t\), nhưng không có đường đi nào thỏa chính sách."* Đây chính là
kịch bản mà `FALSE` phải xử lý đúng: trả `FALSE` ở đây là **đúng** (không có luồng vi phạm
chính sách), dù có đường đi nói chung. Ngược lại, nếu đảo bảng — coi \(p\) là "đường đi thỏa
chính sách" — thì \(p \to q\) trở thành hằng đúng, và đó chính là **soundness**.

**Ví dụ 1.2 (tính bằng tay, dạng CNF).** Viết \(p \to (q \wedge \neg r)\) ở dạng CNF.

**Lời giải.** Bước 1: thay \(\to\): \(p \to (q \wedge \neg r) \equiv \neg p \lor (q \wedge \neg r)\).

Bước 2: dùng phân phối \(\lor\) trên \(\wedge\): \((A \lor B) \wedge (A \lor C) \equiv A \lor (B \wedge C)\),
với \(A = \neg p\), \(B = q\), \(C = \neg r\):
\[
(\neg p \lor q) \wedge (\neg p \lor \neg r)
\]

Bước 3: đây là CNF: hai câu \((\neg p \lor q)\) và \((\neg p \lor \neg r)\), mỗi câu là hội của lit.

Bước 4: **kiểm tra bằng bảng chân trị** (chỉ 3 dòng, bỏ dòng \(p=F\) vì khi đó cả hai câu đều T):
- \(p=T, q=T, r=T\): \((\neg T \lor T) \wedge (\neg T \lor \neg T) = (F \lor T) \wedge (F \lor F) = T \wedge F = F\)
- \(p=T, q=F, r=T\): \((F \lor F) \wedge (F \lor F) = F \wedge F = F\)
- \(p=T, q=F, r=F\): \((F \lor F) \wedge (F \lor T) = F \wedge T = F\)
- \(p=T, q=T, r=F\): \((F \lor T) \wedge (F \lor T) = T \wedge T = T\)

Vậy công thức đúng khi và chỉ khi \(p=\mathsf{T}, q=\mathsf{T}, r=\mathsf{F}\). Khớp với
\(p \to (q \wedge \neg r)\). ✅

**Ví dụ 1.3.** Trong SARC, chính sách conjunctive được biểu diễn như một hội:
\(\mathcal{P} = \{\{l_1, l_2, l_3\}\}\) nghĩa là "đường đi phải chứa cả ba nhãn".
Hãy viết điều kiện "đường đi \(P\) thỏa chính sách" bằng logic mệnh đề, với các nguyên tử:

- \(a_1\): "\(l_1 \in \Lambda(P)\)"
- \(a_2\): "\(l_2 \in \Lambda(P)\)"
- \(a_3\): "\(l_3 \in \Lambda(P)\)"

**Lời giải.** \(\text{Satisfies}(P,\mathcal{P}) \;\equiv\; a_1 \wedge a_2 \wedge a_3.\)

Bước 2 — **diễn giải ngữ nghĩa mệnh đề vào mệnh đề vị từ**: vì \(\Lambda(P)\) thay đổi theo
đường đi \(P\), và chúng ta muốn nói *"tồn tại đường đi nào đó..."*, mệnh đề đúng phải là:

\[
\exists P \in \mathcal{P}(s,t):\; a_1 \wedge a_2 \wedge a_3
\]

Đây chính là lý do logic mệnh đề **không đủ** và ta cần logic vị từ (Mục 2).

Bước 3 — **nhận xét về tính đơn điệu (monotonicity)**: chú ý rằng nếu ta thêm một nhãn nữa vào
tập nhãn của đường đi, công thức \(a_1 \wedge a_2 \wedge a_3\) **vẫn giữ nguyên giá trị** (nếu
đã T). Đây chính là tính đơn điệu trong tập nhãn mà Mục 16 sẽ phát triển — và là nền tảng để
dùng *antichain* (Mục 14).

## 1.4. Vai trò trong đề tài SARC/APEX

1. **Ngôn ngữ định nghĩa.** Ba giá trị `TRUE` / `FALSE` / `UNKNOWN` không phải là ba mệnh đề
   mệnh đề — chúng là ba **kết quả của một hàm** \(I : Q \to \{\mathsf{T},\mathsf{F},\mathsf{U}\}\),
   nơi \(Q\) là tập các truy vấn. Logic mệnh đề cung cấp ngôn ngữ để viết điều kiện soundness
   *cho một truy vấn cụ thể*.
2. **Chuẩn hóa chính sách.** Họ chính sách được phân loại trong `FINAL_RESEARCH_FRAMEWORK.md`
   §9.2 có thể được đặc tả bằng logic mệnh đề:
   - *Conjunctive*: \(\bigwedge_{l \in P} a_l\)
   - *Monotone*: \(\bigvee_{P \in \mathcal{P}} \bigwedge_{l \in P} a_l\)
   - *Regular*: **không** diễn tả được bằng logic mệnh đề vì nó ràng buộc *thứ tự* nhãn —
     cần logic vị từ với quan hệ thứ tự, hoặc automaton.
3. **So sánh với SAT.** Bài báo của bạn sẽ được hỏi: *"khác gì với bài toán SAT?"*. Câu trả lời:
   SARC không quyết định một công thức mệnh đề thỏa mãn hay không; nó quyết định *sự tồn tại của
   một đường đi thỏa một ràng buộc tập nhãn* — đó là bài toán của **logic vị từ + lý thuyết đồ thị**.
4. **Nền cho Mục 7–8.** Phản chứng và phản ví dụ là các thao tác ở mức logic mệnh đề: để chứng
   minh một mệnh đề là hằng đúng, ta phủ định nó và tìm một gán phản mẫu.

## 1.5. Kiến thức tiên quyết

- **Không cần** toán học nào trước đó. Đây là điểm khởi đầu.
- Cần biết: `bool` trong Python, toán tử `and`/`or`/`not`, khái niệm hàm.
- Thuật ngữ tiếng Anh cần nhớ: proposition, atom, connective, valuation, model, tautology,
  contradiction, contingency, satisfiable, clause, literal, CNF, DNF, implication, biconditional.

## 1.6. Tài liệu học

| Nguồn | Cụ thể | Ghi chú |
|---|---|---|
| **[Rosen]** Chương 1 (Logic và Suy luận) | §1.7–1.9: bảng chân trị, định nghĩa tương đương, DNF/CNF | Miễn phí qua thư viện đại học |
| **[LCS]** Chương 10 (Logic) | https://web.mit.edu/6.042/spring18/mcs.pdf — §10.1–10.3 | PDF miễn phí, MIT |
| **[KGP]** Chương 1 (Tính đúng/sai) | Chỉ đọc nếu muốn luyện phép tính trên tập | Không bắt buộc |
| Stanford CS157 — Logic | https://web.stanford.edu/class/ee157/ | Bài giảng và ghi chú miễn phí |
| Open Logic Project | https://build.openlogicproject.org/ | Giáo trình logic mở, miễn phí, CC BY |

## 1.7. Bài tập

1. Lập bảng chân trị cho \(p \to (q \lor r)\) và xác định đây là hằng đúng, hằng sai hay tùy thuộc.
2. Chứng minh \(\neg(p \to q) \equiv p \wedge \neg q\) bằng bảng chân trị (lập đủ bảng, không dùng mẹo).
3. Viết \((p \to q) \to r\) ở dạng CNF, rồi kiểm tra kết quả bằng bảng chân trị.
4. **Bài về SARC.** Với ba nguyên tử \(a, b, c\) lần lượt là "\(l_1\) xuất hiện", "\(l_2\) xuất hiện",
   "\(l_3\) xuất hiện" trên đường đi: hãy viết công thức cho chính sách *conjunctive* \(\{\{l_1,l_2,l_3\}\}\),
   chính sách *monotone* \(\{\{l_1\},\{l_2\},\{l_3\}\}\), và một chính sách *regular* đơn giản yêu cầu
   "\(l_1\) đứng trước \(l_2\)". Với cái nào, logic mệnh đề **không** đủ? Giải thích.
5. Hãy chứng minh bằng bảng chân trị rằng \(\varphi \to \psi\) **tương đương** với
   \(\neg\psi \to \neg\varphi\) (phản đề của hàm ý). Đây là mảnh ghép then chốt cho Mục 7.
6. **Bài tư duy (challenge).** Trong SARC, `UNKNOWN` không phải là một mệnh đề sai. Hãy đề xuất
   một cách mã hóa ba giá trị `TRUE`/`FALSE`/`UNKNOWN` bằng logic mệnh đề (ví dụ: dùng hai
   nguyên tử), và cho biết vì sao cách mã hóa đó **không** đơn giản.

---

## 2. Logic vị từ (predicate logic)

## 2.1. Định nghĩa

**Định nghĩa 2.1 (Ngôn ngữ hạn nhất — first-order language).** Một ngôn ngữ hạn nhất \(\mathcal{L}\)
gồm:

1. **Ký hiệu** (symbols):
   - *Hằng số* (constants): \(a, b, c, \ldots\)
   - *Biến* (variables): \(x, y, z, \ldots\)
   - *Hàm* (functions) \(f: \mathcal{D}^k \to \mathcal{D}\), với \(k \geq 1\)
   - *Vị từ* (predicates) \(P: \mathcal{D}^k \to \{\mathsf{T}, \mathsf{F}\}\), với \(k \geq 1\)
   - *Hằng logic* (logical constants): \(\mathsf{T}, \mathsf{F}\)
   - *Hàm nối*: \(\neg, \wedge, \lor, \to, \leftrightarrow\)
   - *Lượng từ* (quantifiers): \(\forall\) (với mọi), \(\exists\) (tồn tại)
2. Một tập các **tương đương** (sentences) được định nghĩa đệ quy.

**Định nghĩa 2.2 (Lượng từ và miền — quantified formulas).**

\[
\forall x\, \varphi(x) \quad\text{đọc: ``với mọi } x,\ \varphi(x)\text{ đúng''}
\]
\[
\exists x\, \varphi(x) \quad\text{đọc: ``có tồn tại } x\text{ sao cho } \varphi(x)\text{ đúng''}
\]

Biến bị lượng từ chiếm (bound) trong phạm vi lượng từ. Biến tự do (free) là biến xuất hiện mà không
bị lượng từ chiếm.

**Định nghĩa 2.3 (Cấu trúc — structure).** Một **cấu trúc** (structure) \(\mathcal{M} = (D, \mathcal{I})\)
gồm:

- \(D\): một miền (domain) — tập các đối tượng, khác rỗng;
- \(\mathcal{I}\): một diễn giải (interpretation) gán cho mỗi hằng số một phần tử của \(D\), cho mỗi
  hàm một hàm thật trên \(D\), cho mỗi vị từ một quan hệ trên \(D\).

**Định nghĩa 2.4 (Thỏa mãn trong cấu trúc).** Với gán \(s\) (ánh xạ biến → \(D\)), ta viết
\(\mathcal{M}, s \models \varphi\) nếu \(\varphi\) đúng trong \(\mathcal{M}\) dưới \(s\).

**Định nghĩa 2.5 (Tính đúng đắn — validity).** Công thức \(\varphi\) **đúng đắn** (valid) nếu
\(\mathcal{M}, s \models \varphi\) với **mọi** cấu trúc \(\mathcal{M}\) và **mọi** gán \(s\).
Ký hiệu: \(\models \varphi\). Đây là khái niệm quan trọng nhất của Mục này — và là nền tảng của
**tính đúng đắn (soundness)** ở Mục 18.

**Định nghĩa 2.6 (Các quy tắc lượng từ).**

- \(\neg\forall x\,\varphi \equiv \exists x\,\neg\varphi\)
- \(\neg\exists x\,\varphi \equiv \forall x\,\neg\varphi\)
- \(\forall x\,(\varphi \wedge \psi) \equiv (\forall x\,\varphi) \wedge (\forall x\,\psi)\)
- \(\exists x\,(\varphi \lor \psi) \equiv (\exists x\,\varphi) \lor (\exists x\,\psi)\)

**Lưu ý quan trọng:** hai quy tắc cuối **không** áp dụng theo chiều ngược lại:
\[
\forall x\,(\varphi \vee \psi) \not\equiv (\forall x\,\varphi) \vee (\forall x\,\psi)
\]
\[
\exists x\,(\varphi \wedge \psi) \not\equiv (\exists x\,\varphi) \wedge (\exists x\,\psi)
\]

**Định nghĩa 2.7 (Tính đúng đắn của các mẫu — Łukasiewicz / Gödel).**

- Mẫu **Łukasiewicz**: từ một tập hằng đúng và dùng các quy tắc hợp lệ, mọi công thức suy ra
  cũng đúng đắn.
- Mẫu **Gödel**: tương tự, nhưng cho phép suy ra mạnh hơn.

**Định nghĩa 2.8 (Tính quyết định — decidability).** Một lớp công thức là **quyết định được**
(decidable) nếu có thuật toán quyết định, với mọi công thức trong lớp, nó thỏa mãn hay không.
Logic mệnh đề là quyết định được (bảng chân trị). Logic vị từ **không** quyết định được
(định lý Church, 1936 — kết quả nền tảng đã xuất bản).

## 2.2. Giải thích trực quan

Logic mệnh đề giống như bảng chân trị với một công tắc duy nhất. Logic vị từ giống như bảng chân trị
với **một bảng chân trị cho mỗi đối tượng trong miền** — và miền có thể vô hạn.

Với SARC, hãy nghĩ:

- **Miền** \(D\) = tập các đường đi trong đồ thị, hoặc tập các tập nhãn.
- **Vị từ** \(P(u,v)\) = "có đường đi từ \(u\) đến \(v\)".
- **Vị từ** \(Q(u,v)\) = "tồn tại đường đi từ \(u\) đến \(v\) thỏa chính sách".

Khi đó điều kiện soundness của **một** truy vấn là:
\[
Q(s,t) \to I(s,t) \neq \mathsf{FALSE}
\]
và điều kiện soundness của **chỉ mục** là:
\[
\forall s \forall t \forall \mathcal{P}:\; I(s,t,\mathcal{P}) = \mathsf{FALSE} \;\to\; \neg Q(s,t,\mathcal{P})
\]

Đó là một **công thức đúng đắn** (valid formula) — và đó chính là nội dung của định lý T1.
T1 là một bổ đề về logic vị từ, áp dụng cho một cấu trúc cụ thể (đồ thị có nhãn của SARC).
**T1 chưa được chứng minh** — nhưng *khung* của nó là logic vị từ, và đó là điều bạn học được ở
đây.

**Hình ảnh đời thường:** logic mệnh đề là *"cửa sổ có 2 trạng thái"*; logic vị từ là *"cả một tòa nhà
mà mỗi phòng có 2 trạng thái"*. SARC cần tòa nhà: đối tượng là các đường đi, không phải các công
tắc đơn lẻ.

## 2.3. Ví dụ nhỏ giải bằng tay

**Ví dụ 2.1 (Phủ định một truy vấn LCR).** Viết phủ định của:

*"Tồn tại đường đi từ \(s\) đến \(t\) mà mọi nhãn trên đường đi đều nằm trong \(\Psi\)."*

**Lời giải.** Bước 1 — viết bằng logic vị từ. Gọi \(\operatorname{Path}(s,t)\) là tập các đường đi
từ \(s\) đến \(t\). Khi đó:
\[
\varphi \equiv \exists P \in \operatorname{Path}(s,t):\; \forall e \in P,\; \ell(e) \in \Psi
\]

Bước 2 — phủ định:
\[
\neg\varphi \equiv \neg\Bigl[\exists P \in \operatorname{Path}(s,t):\; \forall e \in P,\; \ell(e) \in \Psi\Bigr]
\]

Bước 3 — đẩy phủ định vào trong (quy tắc 2.6): phủ định \(\exists\) thành \(\forall\) với phủ định bên
trong; phủ định \(\forall\) thành \(\exists\):
\[
\neg\varphi \equiv \forall P \in \operatorname{Path}(s,t):\; \exists e \in P,\; \ell(e) \notin \Psi
\]

Bước 4 — **diễn giải**: *"với mọi đường đi từ \(s\) đến \(t\), có ít nhất một cạnh mang nhãn nằm
ngoài \(\Psi\)"*. Đây là hình thức đúng đắn của phát biểu "không có luồng vi phạm chính sách".

Bước 5 — **kiểm tra bằng ví dụ cụ thể**. Cho đồ thị: \(s \xrightarrow{a} u \xrightarrow{b} t\), và
\(\Psi = \{a\}\). Đường đi duy nhất \(P\) có cạnh \(a\) (nhãn \(a \in \Psi\)) và cạnh \(b\)
(nhãn \(b \notin \Psi\)).

- \(\varphi\): tồn tại \(P\) với mọi cạnh trong \(\Psi\)? Cạnh \(b \notin \Psi\) ⇒ **SAI**.
- \(\neg\varphi\): với mọi \(P\), tồn tại cạnh ngoài \(\Psi\)? Với đường đi duy nhất, cạnh \(b\) ngoài
  \(\Psi\) ⇒ **ĐÚNG**. ✅ Khớp.

**Ví dụ 2.2 (Vì sao \(\forall\) và \(\exists\) không thể hoán đổi — minh họa SARC).**

Xét phát biểu: *"với mọi đường đi từ \(s\) đến \(t\), đường đi đó thỏa chính sách"* (∀P: thỏa)
so với *"tồn tại đường đi từ \(s\) đến \(t\) thỏa chính sách"* (∃P: thỏa).

Đồ thị: \(s \xrightarrow{a} x \xrightarrow{b} t\) và \(s \xrightarrow{c} t\), với \(\Psi = \{a,b\}\).
Đường đi: \(P_1 = (s,x,t)\) có nhãn \(\{a,b\}\); \(P_2 = (s,t)\) có nhãn \(\{c\}\).

- \(\exists P\): thỏa — \(P_1\) thỏa (\(\{a,b\} \subseteq \Psi\)) ⇒ **ĐÚNG**.
- \(\forall P\): thỏa — \(P_2\) không thỏa (\(c \notin \Psi\)) ⇒ **SAI**.

**Bài học cho SARC:** một truy vấn LCR là **tồn tại** (tồn tại một đường đi thỏa), không phải
**với mọi**. Đây là lý do định nghĩa \(\mathcal{F}(s,t) = \{\Lambda(P) : P \in P(s,t)\}\) và
việc tìm *một* phần tử thỏa là đúng. Nhưng khi **chứng minh tính đúng đắn**, ta phải phủ định
điều đó, và đó là lý do phát biểu phủ định mang tính **phổ quát** — đó là hướng của lập luận
chứng minh (Mục 5, 7).

**Ví dụ 2.3 (Chứng minh một công thức đúng đắn bằng lý thuyết mô hình).** Chứng minh:
\[
\models\; \forall x\,(\varphi(x) \to \varphi(x))
\]

**Lời giải.** Lấy bất kỳ cấu trúc \(\mathcal{M}\) và bất kỳ gán \(s\). Ta có \(\mathcal{M}, s \models \varphi(x)\)
hoặc \(\mathcal{M}, s \not\models \varphi(x)\).

- Nếu \(\mathcal{M}, s \models \varphi(x)\): vế phải của hàm ý đúng, nên cả hàm ý đúng.
- Nếu \(\mathcal{M}, s \not\models \varphi(x)\): vế trái sai, nên hàm ý đúng.

Vậy trong mọi trường hợp, \(\mathcal{M}, s \models \forall x(\varphi(x) \to \varphi(x))\).
Vì \(\mathcal{M}\) và \(s\) tùy ý ⇒ công thức đúng đắn. ∎

**Ghi chú phương pháp:** đây là một ví dụ về **lập luận theo cấu trúc** (structural argument) — ta
phân tích trường hợp theo cấu trúc của công thức. Đây là kỹ năt bạn cần cho Mục 5.

## 2.4. Vai trò trong đề tài SARC/APEX

1. **Định nghĩa ba giá trị.** `TRUE` = \(\exists\) đường đi thỏa; `FALSE` = \(\forall\) đường đi,
   không đường nào thỏa (tương đương với phủ định của `TRUE`); `UNKNOWN` = chỉ mục không đủ thông
   tin để quyết.
2. **Khung hình thức của T1.** Điều kiện soundness là một **công thức đúng đắn** trên lớp cấu trúc
   "đồ thị có nhãn append-only". Việc chứng minh T1 = chứng minh tính đúng đắn đó. **T1 chưa được
   chứng minh.**
3. **Giới hạn của mô hình vị từ đơn giản.** Mô hình "đường đi là hạng mức nhất" đủ cho nhãn *tập hợp*.
   Nhưng chính sách *regular* (ràng buộc thứ tự nhãn) cần **quan hệ thứ tự trên nhãn** —
   về mặt kỹ thuật, cần bậc hai (biến nhãn + hàm vị từ thứ tự), tức là mô hình hai vị từ.
   Đây là lý do `FINAL_RESEARCH_FRAMEWORK.md` §9.2 nói `Regular` **không** chứa trong các họ khác.
4. **Đối chiếu với Datalog.** `FINAL_RESEARCH_FRAMEWORK.md` §9.5 và K-9 trong
   `KNOWLEDGE_PREREQUISITES.md` nói về *monotone framework* và *least fixed point*. Đó là logic vị từ
   với vị từ hai vị từ và ngữ nghĩa điểm cố định nhỏ nhất — sẽ học ở Mục 17.

## 2.5. Kiến thức tiên quyết

- **[Rosen]** Chương 1 (logic mệnh đề) và Chương 9 (logic vị từ).
- Không cần kiến thức logic mệnh đề nâng cao — chỉ cần bảng chân trị và các quy tắc quy đổi.
- Cần biết khái niệm "hàm" và "tập" ở mức sơ cấp (sẽ học kỹ ở Mục 3–4).

## 2.6. Tài liệu học

| Nguồn | Cụ thể | Ghi chú |
|---|---|---|
| **[Rosen]** Chương 9 | §9.1–9.4: cú pháp, ngữ nghĩa, quy tắc lượng từ, dạng chuẩn | Giáo trình chuẩn |
| **[LCS]** Chương 10 | https://web.mit.edu/6.042/spring18/mcs.pdf | Miễn phí; §10.4 về tính quyết định |
| Open Logic Project | https://build.openlogicproject.org/ | Mục "Predicate Logic" — miễn phí |
| Barwise & Etchemendy, *Language, Proof and Logic* | Chương 2–5 | Sách bài tập, rất nhiều tài liệu miễn phí đi kèm |
| Frank Pfenning — *Logic* (course notes) | https://www.cis.upenn.edu/~cis521/readings/pfenning logic.pdf | Bài giảng ngắn gọn, rõ ràng |

## 2.7. Bài tập

1. Viết phủ định của mỗi phát biểu sau bằng logic vị từ, dùng đúng các quy tắc lượng từ:
   (a) "Tồn tại \(x\) sao cho \(P(x)\) và \(Q(x)\)".
   (b) "Với mọi \(x\), nếu \(P(x)\) thì \(Q(x)\)".
   (c) "Tồn tại \(x\) mà với mọi \(y\), \(R(x,y)\)".
2. Chứng minh \(\models \neg(\forall x\, P(x) \to \exists x\, P(x))\) bằng lý thuyết mô hình.
3. Cho một ví dụ cụ thể (miền hữu hạn) chứng minh rằng
   \(\exists x(\varphi \wedge \psi) \not\equiv (\exists x\,\varphi) \wedge (\exists x\,\psi)\).
4. **Bài về SARC.** Viết bằng logic vị từ, có lượng từ, phát biểu:
   *"Điều kiện soundness của chỉ mục \(I\) là: với mọi nguồn \(s\), mọi đích \(t\), và mọi chính sách
   \(\mathcal{P}\), nếu \(I\) trả `FALSE` thì không tồn tại đường đi từ \(s\) đến \(t\) thỏa \(\mathcal{P}\)"*.
   Đây chính là nội dung T1. **Chưa có lời chứng minh nào tồn tại** — viết ra đây là để bạn thấy
   rõ hình dạng của việc chứng minh sắp tới.
5. **Bài về SARC.** Chính sách *regular* ràng buộc **thứ tự** nhãn. Hãy chỉ ra vì sao mô hình vị từ
   với một vị từ nhị phân \(P(u,v)\) trên các đỉnh là **không đủ** để biểu diễn nó, và vì sao cần
   thêm biến nhãn.
6. Cho ví dụ một cấu trúc \(\mathcal{M}\) và hai gán \(s_1, s_2\) sao cho
   \(\mathcal{M}, s_1 \models \varphi\) nhưng \(\mathcal{M}, s_2 \not\models \varphi\).

---

## 3. Lý thuyết tập hợp (set theory)

## 3.1. Định nghĩa

**Định nghĩa 3.1 (Tập hợp — set).** Một tập hợp \(A\) là một tập hợp các đối tượng khác nhau, gọi là
*các phần tử* của \(A\). Ta viết \(x \in A\) nếu \(x\) là phần tử của \(A\), và \(x \notin A\) nếu không.

**Định nghĩa 3.2 (Tập con).**

\[
A \subseteq B \;\iff\; \forall x\,(x \in A \Rightarrow x \in B)
\]
\[
A \subsetneq B \;\iff\; A \subseteq B \wedge A \neq B
\]

**Định nghĩa 3.3 (Tập hợp con bằng, đẳng nhất).**

\[
A = B \;\iff\; \forall x\,(x \in A \Leftrightarrow x \in B)
\]
\[
A \subseteq B \wedge B \subseteq A \;\Longrightarrow\; A = B
\]

**Định nghĩa 3.4 (Các phép toán tập hợp).**

| Phép toán | Ký hiệu | Định nghĩa |
|---|---|---|
| Hợp | \(A \cup B\) | \(\{x : x \in A \vee x \in B\}\) |
| Giao | \(A \cap B\) | \(\{x : x \in A \wedge x \in B\}\) |
| Hiệu | \(A \setminus B\) | \(\{x : x \in A \wedge x \notin B\}\) |
| Bổ sung | \(\overline{A}\) | \(\{x : x \notin A\}\) (trong một vũ trụ \(U\) cố định) |
| Lũy thừa | \(2^A\) | \(\{B : B \subseteq A\}\) — *tập hợp tất cả các tập con của \(A\)* |

**Định nghĩa 3.5 (Tập rỗng và tập toàn).** \(\varnothing\) là tập không có phần tử nào; \(\varnothing \subseteq A\)
với mọi \(A\). \(U\) là tập toàn: \(A \subseteq U\) với mọi \(A\).

**Định nghĩa 3.6 (Cặp và bộ có thứ tự — ordered pair).**
\[
(a,b) := \{\{a\},\{a,b\}\}
\]
Một điểm cần nhớ: **thứ tự có ý nghĩa**. \((a,b) \neq (b,a)\) nếu \(a \neq b\).

**Định nghĩa 3.7 (Quan hệ — relation).** Một **quan hệ** \(R\) trên tập \(A\) là một tập con của
\(A \times A\), tức \(R \subseteq A \times A\). Ta viết \((a,b) \in R\) hoặc \(aRb\).

**Định nghĩa 3.8 (Lũy thừa tập — power set).** Với \(A\) có \(n\) phần tử, thì \(\lvert 2^A\rvert = 2^n\).

**Định nghĩa 3.9 (Tập lớn — cardinality).** \(\lvert A\rvert\) là số phần tử của \(A\).
Với \(\lvert A\rvert = n\), có \(2^n\) tập con.

**Định nghĩa 3.10 (Cặp không thứ tự — Cartesian product).**
\[
A \times B := \{(a,b) : a \in A \wedge b \in B\}
\]
Với \(\lvert A\rvert = m\), \(\lvert B\rvert = n\): \(\lvert A \times B\rvert = mn\).

**Định nghĩa 3.11 (Lũy thừa tập của một tập nhãn — bối cảnh SARC).** Với alphabet nhãn
\(\mathcal{L}\) có \(\sigma\) nhãn:
\[
2^{\mathcal{L}} = \{L : L \subseteq \mathcal{L}\}, \qquad \lvert 2^{\mathcal{L}}\rvert = 2^{\sigma}
\]
Đây là **không gian quan tâm** của toàn bộ đề tài: mọi tập nhãn của mọi đường đi nằm trong đây.

**Định nghĩa 3.12 (Quan hệ bao hàm trên \(2^{\mathcal{L}}\) là một cây thứ tự từng phần — poset).**
\[
(L_1, L_2) \in \preceq \;\iff\; L_1 \subseteq L_2
\]
Đây là **lattice (thuận ngưỡng / lattice)** — Boolean lattice. Họp: \(L_1 \cap L_2\); tuyển: \(L_1 \cup L_2\).

**Định nghĩa 3.13 (Chuỗi và tập phản chuỗi — chain and antichain).** Trong một poset \((A, \preceq)\):

- Một tập \(C\) là **chuỗi** (chain) nếu mọi hai phần tử của nó đều so sánh được.
- Một tập \(C\) là **tập phản chuỗi** (antichain) nếu không có hai phần tử nào so sánh được.

**Định nghĩa 3.14 (Bề rộng — width).** Bề rộng của một poset là số phần tử lớn nhất của một antichain.

**Định nghĩa 3.15 (Định lý Sperner).** Bề rộng của Boolean lattice \(2^{[n]}\) bằng
\[
\binom{n}{\lfloor n/2 \rfloor}
\]
tức là số tập con có kích thước \(\lfloor n/2 \rfloor\) (hoặc \(\lceil n/2 \rceil\)).

**Định nghĩa 3.16 (Phép ánh xạ tập — image).** Với hàm \(f : A \to B\) và tập \(X \subseteq A\):
\[
f(X) := \{f(x) : x \in X\}
\]

**Định nghĩa 3.17 (Phép nâng — lift).** Với quan hệ \(R \subseteq A \times B\) và tập \(X \subseteq A\):
\[
R[X] := \{b \in B : \exists a \in X,\ (a,b) \in R\}
\]
Đây là thao tác cơ bản của truyền tải tiến (forward propagation) trong SARC.

## 3.2. Giải thích trực quan

Hãy nghĩ về **tập hợp như một cái hộp chứa thẻ**. Mỗi phần tử là một thẻ. Các phép toán là
cách thao tác trên hộp:

- **Hợp**: gộp hai hộp.
- **Giao**: lấy những thẻ có **ở cả hai** hộp.
- **Hiệu**: lấy những thẻ có ở hộp thứ nhất mà **không** ở hộp thứ hai.
- **Lũy thừa \(2^A\)**: hộp chứa *mọi cách chọn một tập con* của \(A\) — mỗi phần tử của \(2^A\)
  lại là một cái hộp nhỏ chứa các thẻ của \(A\).

**Vì sao \(2^{\mathcal{L}}\) là trung tâm của SARC:** mỗi đường đi trong đồ thị có một tập nhãn.
Tập nhãn là một tập con của \(\mathcal{L}\). Nhưng để trả lời truy vấn "có đường đi nào thỏa
chính sách không?", ta cần biết *tất cả* các tập nhãn khả dĩ — và chúng nằm trong \(2^{\mathcal{L}}\),
một không gian có \(2^{\sigma}\) phần tử. Khi \(\sigma = 10\), đó là 1024; khi \(\sigma = 20\), đó là
hơn một triệu. **Đây là gốc rễ của bài toán không gian** mà T2/T3 phải giải quyết.

**Hình ảnh về antichain:** tưởng tượng \(2^{\mathcal{L}}\) như một hình tháp. Ở đáy là \(\varnothing\),
ở đỉnh là \(\mathcal{L}\), và mỗi tầng là các tập con cùng kích thước. Một **chuỗi** là một đường
đi lên từ đáy lên đỉnh (mọi bước đều "lớn hơn" theo bao hàm). Một **antichain** là một tầng —
một lát cắt ngang. Tầng giữa (kích thước \(\sigma/2\)) là antichain lớn nhất, theo Sperner.

**Vì sao antichain là cấu trúc đúng cho SARC:** nếu ta biết một tập nhãn \(L\) xuất hiện trên một
đường đi, thì mọi tập nhãn \(L' \supseteq L\) cũng "có thể" xuất hiện (theo nghĩa: đường đi đó cũng
thỏa mọi chính sách mà \(L\) thỏa). Vì vậy, ta chỉ cần giữ các tập nhãn **tối thiểu** — và chúng
tạo thành một antichain. Đây chính là ý tưởng `antichain_normalise` trong thiết kế APEX.

## 3.3. Ví dụ nhỏ giải bằng tay

**Ví dụ 3.1.** Cho \(\mathcal{L} = \{a, b, c\}\) (\(\sigma = 3\)). Hãy liệt kê \(2^{\mathcal{L}}\)
và tính \(\lvert 2^{\mathcal{L}}\rvert\).

**Lời giải.** Bước 1: các tập con, theo kích thước:

- Kích thước 0: \(\varnothing\) → 1 tập
- Kích thước 1: \(\{a\}, \{b\}, \{c\}\) → 3 tập
- Kích thước 2: \(\{a,b\}, \{a,c\}, \{b,c\}\) → 3 tập
- Kích thước 3: \(\{a,b,c\}\) → 1 tập

Tổng: \(1 + 3 + 3 + 1 = 8 = 2^3\). ✅

Bước 2 — **dựng cây thứ tự từng phần**. Gốc \(\varnothing\). Tầng 1: \(\{a\},\{b\},\{c\}\).
Tầng 2: \(\{a,b\},\{a,c\},\{b,c\}\). Đỉnh: \(\{a,b,c\}\).

Bước 3 — **tính bề rộng theo Sperner**: \(\binom{3}{\lfloor 3/2\rfloor} = \binom{3}{1} = 3\).
Kiểm chứng: tầng 1 có 3 phần tử, tầng 2 có 3 phần tử — cả hai đều là antichain lớn nhất. ✅

**Ví dụ 3.2 (Ánh xạ tập hợp — ví dụ SARC cụ thể).** Cho đồ thị:

```
s --a--> u --b--> v
s --c--> w --d--> v
```

với \(\mathcal{L} = \{a,b,c,d\}\). Tập nhãn của các đường đi từ \(s\) đến \(v\):

- \(P_1 = (s,u,v)\): nhãn \(\{a,b\}\)
- \(P_2 = (s,w,v)\): nhãn \(\{c,d\}\)

Hãy tính \(f(X)\) cho hàm \(\Lambda : \mathcal{P}(s,v) \to 2^{\mathcal{L}}\), với
\(\mathcal{P}(s,v) = \{P_1, P_2\}\).

**Lời giải.** Bước 1: \(\Lambda(P_1) = \{a,b\}\), \(\Lambda(P_2) = \{c,d\}\).

Bước 2: \(f(\mathcal{P}(s,v)) = \Lambda(\mathcal{P}(s,v)) = \{\Lambda(P) : P \in \mathcal{P}(s,v)\} = \{\{a,b\}, \{c,d\}\}\).

Bước 3: **đường đi thỏa chính sách?** Cho chính sách conjunctive \(\mathcal{P} = \{\{a,b\}\}\).
- \(P_1\) thỏa: \(\{a,b\} \subseteq \{a,b\}\) ✅
- \(P_2\) thỏa: cần \(\{a,b\} \subseteq \{c,d\}\)? Không. ❌

→ Truy vấn trả `TRUE`.

Bước 4 — **thử chính sách \(\mathcal{P} = \{\{a,b\},\{c,d\}\}\)** (chính sách monotone, đóng
dưới hợp): cả hai đường đi thỏa → `TRUE`.

Bước 5 — **thử chính sách \(\mathcal{P} = \{\{a,c\}\}\)**:
- \(P_1\): cần \(\{a,c\} \subseteq \{a,b\}\)? Không. ❌
- \(P_2\): cần \(\{a,c\} \subseteq \{c,d\}\)? Không. ❌

→ Truy vấn trả `FALSE` — **có thể chứng nhận vắng mặt**! Đây chính là cái SARC muốn làm.

**Ví dụ 3.3 (Chuỗi và antichain — ví dụ SARC).** Với \(\mathcal{L} = \{a,b,c\}\), cho các tập:
\(\{a\}, \{a,b\}, \{a,b,c\}, \{b,c\}, \{c\}\).

Bước 1: kiểm tra từng cặp xem có so sánh được không (\(X \subseteq Y\) hoặc \(Y \subseteq X\)):

| Cặp | So sánh? |
|---|---|
| \(\{a\}\) vs \(\{a,b\}\) | \(\{a\} \subseteq \{a,b\}\) ✅ |
| \(\{a\}\) vs \(\{a,b,c\}\) | ✅ |
| \(\{a\}\) vs \(\{b,c\}\) | ❌ (không chứa nhau) |
| \(\{a\}\) vs \(\{c\}\) | ❌ |
| \(\{a,b\}\) vs \(\{a,b,c\}\) | ✅ |
| \(\{a,b\}\) vs \(\{b,c\}\) | ❌ |
| \(\{a,b\}\) vs \(\{c\}\) | ❌ |
| \(\{a,b,c\}\) vs \(\{b,c\}\) | ✅ |
| \(\{a,b,c\}\) vs \(\{c\}\) | ✅ |
| \(\{b,c\}\) vs \(\{c\}\) | ✅ |

Bước 2: \(\{a,b\}, \{b,c\}\) không so sánh được; \(\{a,b\}, \{c\}\) không so sánh được; v.v.

Bước 3: **kết luận.** Tập \(\{a\}, \{a,b\}, \{a,b,c\}, \{b,c\}, \{c\}\) **không** là antichain
(vì có các cặp so sánh được, ví dụ \(\{a\} \subseteq \{a,b\}\)) và cũng **không** phải chuỗi
(vì có các cặp không so sánh được).

Bước 4 — **bài học cho SARC.** Khi ta gộp nhiều đường đi, ta phải **loại bỏ** các tập nhãn bị
"chiếm" bởi tập nhãn nhỏ hơn. Ví dụ, nếu \(\mathcal{F}(s,t) = \{\{a\}, \{a,b\}, \{b,c\}\}\), thì
antichain tối thiểu là \(\{\{a\}, \{b,c\}\}\) — vì \(\{a,b\} \supseteq \{a\}\) nên không cần giữ.

**Đây chính xác là thao tác `antichain_normalise` trong `FINAL_RESEARCH_FRAMEWORK.md` §11.**
Và **đây là nơi chi phí không gian cư trú** — đề tài ghi rõ: *"Antichain normalisation — this is what
keeps the summary a superset, hence what makes `FALSE` certifiable. It is also where the space cost
lives."*

**Ví dụ 3.4 (Phép nâng — toán tử then chốt của truyền tải).** Cho đồ thị trên với quan hệ
\(R\) = tập các cặp cạnh. Tính \(R[\{s\}]\).

**Lời giải.** \(R[\{s\}] = \{b \in V : \exists a \in \{s\}, (a,b) \in R\} = \{b : (s,b) \in R\} = \{u, w\}\).
(Từ s có hai cạnh: \(s \to u\) và \(s \to w\).)

Bước 2 — **áp dụng lặp lại** (đây là "truyền tải tiến" — forward propagation):
- \(R[\{s\}] = \{u,w\}\)
- \(R[\{u,w\}] = \{v, v\} = \{v\}\)
- \(R[\{v\}] = \varnothing\)

Bước 3 — **tập các đỉnh đạt được** từ \(s\) = hợp của tất cả: \(\{s\} \cup \{u,w\} \cup \{v\} = \{s,u,v,w\}\).
Đây chính là **tính khả đạt (reachability)** — Mục 12.

## 3.4. Vai trò trong đề tài SARC/APEX

1. **Không gian nhãn \(2^{\mathcal{L}}\)** là nơi mọi thứ xảy ra. \(\sigma = \lvert\mathcal{L}\rvert\)
   là tham số độc lập trong mọi ràng buộc không gian của H1/T2/T3.
2. **Antichain** là cách biểu diễn tối thiểu của một họ nhãn đường đi — cấu trúc dữ liệu cốt lõi
   của APEX (`FINAL_RESEARCH_FRAMEWORK.md` §11: `antichain_normalise`).
3. **Định lý Sperner** cho ta con số \(\binom{\sigma}{\lfloor \sigma/2 \rfloor}\) — trần lý thuyết
   cho kích thước một antichain. `DEFINITIONS.md` Corollary 3.4 nói rõ: \(|\mathcal{M}(u,v)|\) có thể
   bằng \(\binom{k}{\lfloor k/2 \rfloor}\) trong trường hợp xấu nhất. **Đây là lý do chỉ mục đầy đủ
   (complete) đắt.**
4. **Phép nâng \(R[X]\)** là thao tác cơ bản của mọi thuật toán truyền tải, và là nền cho việc
   hiểu **đơn điệu (monotonicity)** ở Mục 16.

## 3.5. Kiến thức tiên quyết

- **[Rosen]** Chương 6 (Tập hợp), §6.5–6.7 (tập hợp con, lũy thừa, phép toán).
- **[LCS]** Chương 6 (Set Theory) — https://web.mit.edu/6.042/spring18/mcs.pdf
- **[KGP]** Chương 2 (Số tổ hợp) — dùng cho phép tính \(\binom{n}{k}\) và chuỗi đếm.
- Cần biết số mũ và số nhân hai ở mức sơ cấp.

## 3.6. Tài liệu học

| Nguồn | Cụ thể | Ghi chú |
|---|---|---|
| **[Rosen]** Chương 6 | §6.1–6.7 | Giáo trình chuẩn cho lý thuyết tập hợp |
| **[LCS]** Chương 6 | MIT, miễn phí | Bài tập có đáp án |
| **[KGP]** Chương 2 | "Sums" — binh phương, hệ số nhị thức | Miễn phí qua archive.org |
| Chvátal, *How to Solve It* | Chương 1–2 | Bản PDF miễn phí, rất sắc bén về "đọc một bài toán" |
| Stanford CS103 — Combinatorics | https://web.stanford.edu/class/cs103/ | Bài giảng miễn phí |
| D.M. Kim, *Discrete Mathematics with Applications* | Chương 5 | Thay thế cho Rosen |

## 3.7. Bài tập

1. Với \(\mathcal{L} = \{a,b\}\), liệt kê đầy đủ \(2^{\mathcal{L}}\), vẽ cây bao hàm, và chỉ ra tất cả
   các antichain cực đại.
2. Chứng minh bằng quy nạp (Mục 6) rằng nếu \(\lvert\mathcal{L}\rvert = \sigma\) thì
   \(\lvert 2^{\mathcal{L}}\rvert = 2^{\sigma}\).
3. **Bài về SARC.** Với đồ thị ở Ví dụ 3.2, hãy tính \(\mathcal{M}(s,v)\) (họ nhãn tối thiểu) và
   xác minh rằng với mọi chính sách \(\mathcal{P}\), truy vấn trả `TRUE` khi và chỉ khi
   \(\exists L \in \mathcal{M}(s,v): L \subseteq L'\) cho một \(L'\) thích hợp. (Đây chính là
   Proposition 3.3 trong `DEFINITIONS.md`, dạng đã chứng minh.)
4. **Bài về SARC.** Với \(\sigma = 8\), hãy tính \(\binom{8}{4}\) và giải thích tại sao đây là trần
   trên kích thước của một antichain trong \(2^{\mathcal{L}}\). Sau đó giải thích: nếu mỗi đỉnh của
   đồ thị lưu một antichain tối đa, và đồ thị có \(10^6\) đỉnh, thì bộ nhớ lý thuyết là bao nhiêu
   *phần tử tập nhãn*? (Con số này sẽ dẫn tới T2/T3.)
5. Chứng minh: nếu \(A\) và \(B\) đều đóng dưới hợp (upward-closed) trong \(2^{\mathcal{L}}\) thì
   \(A \cap B\) cũng đóng dưới hợp. (Vì sao điều này quan trọng cho bước `project(S[s], P)`?)
6. Với \(\mathcal{L} = \{a,b,c\}\), hãy tìm một antichain có kích thước 3 và một họ đóng dưới hợp
   (upward-closed) được sinh bởi nó (tức *upward closure* của antichain đó).

---

## 4. Quan hệ và ánh xạ (relations and functions)

## 4.1. Định nghĩa

**Định nghĩa 4.1 (Quan hệ nhị phân).** Một quan hệ nhị phân (binary relation) \(R\) trên \(A\) là một
tập con của \(A \times A\): \(R \subseteq A \times A\). Ta viết \(xRy\) nếu \((x,y) \in R\).

**Định nghĩa 4.2 (Bản chất — reflexivity, symmetry, transitivity).**

- \(R\) **phản xạ** (reflexive) nếu \(\forall x \in A:\; xRx\).
- \(R\) **đối xứng** (symmetric) nếu \(\forall x,y:\; xRy \Rightarrow yRx\).
- \(R\) **bắc cầu** (transitive) nếu \(\forall x,y,z:\; (xRy \wedge yRz) \Rightarrow xRz\).
- \(R\) **toàn phần** (total) nếu \(\forall x,y \in A:\; xRy \vee yRx\).
- \(R\) **bất đối xứng** (antisymmetric) nếu \(\forall x,y:\; (xRy \wedge yRx) \Rightarrow x = y\).

**Định nghĩa 4.3 (Quan hệ đẳng nhất — equivalence relation).** \(R\) là quan hệ đẳng nhất nếu nó
**phản xạ, đối xứng, và bắc cầu**. Lớp tương đương của \(x\): \([x] = \{y : xRy\}\).

**Định nghĩa 4.4 (Quan hệ đơn điệu — partial order).** \(R\) là quan hệ đơn điệu từng phần (partial
order) trên \(A\) nếu nó **phản xạ, bất đối xứng, và bắc cầu**. Ký hiệu \(x \preceq y\).

**Định nghĩa 4.5 (Hạn cầu — Hasse diagram).** Thứ tự từng phần được biểu diễn bằng cách vẽ cạnh
\(x \prec y\) khi \(x \preceq y\), \(x \neq y\), và **không** tồn tại \(z\) với \(x \prec z \prec y\).

**Định nghĩa 4.6 (Lattice — thuận ngưỡng).** Một poset \((A, \preceq)\) là **lattice** nếu với mọi
\(x, y \in A\), tồn tại duy nhất:
- **meet** (hạn gặp): \(x \sqcap y\) — phần tử lớn nhất \(\preceq\) cả \(x\) và \(y\);
- **join** (hạn gị): \(x \sqcup y\) — phần tử nhỏ nhất \(\succeq\) cả \(x\) và \(y\).

**Định nghĩa 4.7 (Hàm — function).** Một hàm \(f : A \to B\) là một quan hệ \(f \subseteq A \times B\)
sao cho **mỗi** phần tử của \(A\) có **đúng một** ảnh. Tức:
\[
\forall x \in A,\; \exists! y \in B:\; (x,y) \in f
\]
Dùng ký hiệu \(f(x) = y\).

**Định nghĩa 4.8 (Hàm một-một, onto, song ánh).**

- \(f\) **một-một** (injective) nếu \(\forall x_1 \neq x_2:\; f(x_1) \neq f(x_2)\).
- \(f\) **lên** (surjective) nếu \(\forall y \in B,\; \exists x \in A:\; f(x) = y\).
- \(f\) **song ánh** (bijective) nếu cả hai.

**Định nghĩa 4.9 (Hàm đơn điệu — monotone).** \(f : (A, \preceq_A) \to (B, \preceq_B)\) là **đơn điệu**
(monotone) nếu
\[
x \preceq_A y \;\Longrightarrow\; f(x) \preceq_B f(y)
\]
Đây là định nghĩa mà Mục 16 sẽ nghiên cứu sâu.

**Định nghĩa 4.10 (Hàm toàn phần — total function và tổng).** Một hàm \(\mathbb{N} \to \mathbb{N}\)
là **tổng** (total/surjective) nếu ứng với mỗi \(n\) tồn tại \(m\) với \(f(m) = n\).

**Định nghĩa 4.11 (Hàm bậc — order).** Với poset \((A,\preceq)\): \(\sup A\) là phần tử lớn nhất,
\(\inf A\) là phần tử nhỏ nhất.

**Định nghĩa 4.12 (Ánh xạ đóng — closure operator).** Một hàm \(c : A \to A\) là một **toán tử đóng**
(closure operator) nếu:
1. \(x \preceq c(x)\) — *tính mở rộng* (extensive);
2. \(c(c(x)) = c(x)\) — *tính lũy ý* (idempotent);
3. \(x \preceq y \Rightarrow c(x) \preceq c(y)\) — *tính đơn điệu* (monotone).

**Định nghĩa 4.13 (Hàm giảm — reductio / Galois connection).** Với hàm đơn điệu \(f : A \to B\) và
\(g : B \to A\), cặp \((f,g)\) là một **kết nối Galois** nếu
\[
a \preceq g(b) \;\Longleftrightarrow\; f(a) \preceq b
\]
Đây là khung hình thức của việc "chứng minh về cái trừu tượng suy ra điều gì về cái cụ thể" —
nền tảng của diễn giải trừu tượng (Mục 24).

**Định nghĩa 4.14 (Bốn hàm tổ hợp).** Với \(f, g : A \to A\):
\[
f \circ g = f \circ g, \quad \text{định nghĩa: } (f \circ g)(x) = f(g(x))
\]
Và với \(f, g : A \to B\), \(h : B \to C\): \((h \circ f \circ g)(x) = h(f(g(x)))\).

**Định nghĩa 4.15 (Lực chọn — selection).** Cho poset \((A,\preceq)\) và tập \(B \subseteq A\),
một **hàm chọn** (choice function) là \(c : B \to A\) với \(c(b) \in B\) cho mọi \(b \in B\).
Một lựa chọn là *tối thiểu* nếu \(c(b) \preceq b'\) cho mọi \(b' \in B\).

## 4.2. Giải thích trực quan

- **Quan hệ** = "cặp nào được coi là đúng". Hình dung nó như một bảng hai cột: cột trái là
  "chủ thể", cột phải là "khách thể". Quan hệ trên tập \(A\) là một bảng trong đó cả hai cột
  đều lấy giá trị từ \(A\).
- **Hàm** = quan hệ đặc biệt: mỗi dòng bên trái xuất hiện **đúng một lần**. Hình dung nó như
  một máy: bỏ vào một phần tử, nhận ra đúng một phần tử.
- **Đơn điệu (monotone)** = "tăng đầu vào không làm giảm đầu ra". Hình dung như thang đo: đi lên
  bậc cao hơn thì không bao giờ xuống.
- **Toán tử đóng (closure operator)** = "làm giàu thông tin nhưng không bao giờ mất hay phá hủy nó".
  Ví dụ kinh điển: bao đóng bắc cầu (transitive closure) — thêm mọi cặp có thể suy ra được.

**Vì sao quan hệ quan trọng với SARC:** đồ thị có hướng *chính là* một quan hệ trên \(V\).
Bao đóng bắc cầu là quan hệ nhỏ nhất chứa quan hệ ban đầu và bắc cầu. Quan hệ "khả đạt có ràng
buộc nhãn" là quan hệ trên \(V \times V\) mà ta muốn đánh giá. **Bạn sẽ nhận ra ngay khi đọc
định nghĩa 4.2 rằng bao đóng bắc cầu = quan hệ bắc cầu nhỏ nhất chứa quan hệ gốc.**

**Hình ảnh "bảng hai cột":** hãy viết quan hệ \(E\) của đồ thị SARC lên giấy:

| từ | đến | nhãn |
|---|---|---|
| s | u | a |
| s | w | c |
| u | v | b |
| w | v | d |

Cột "nhãn" là thứ phân biệt SARC với đồ thị thường. Giờ hình dung bảng "khả đạt":

| từ | đến |
|---|---|
| s | u |
| s | w |
| s | v |
| u | v |
| w | v |

Đó là bảng bao đóng bắc cầu. Nếu đồ thị có 1000 đỉnh, bảng này có tới \(10^6\) dòng. **Đó là
lý do DLCR đắt và lý do ta cần chỉ mục partial.**

## 4.3. Ví dụ nhỏ giải bằng tay

**Ví dụ 4.1 (Kiểm tra tính chất của quan hệ).** Cho quan hệ \(R\) trên \(A = \{1,2,3\}\):
\[
R = \{(1,1), (1,2), (2,1), (2,2), (2,3), (3,2), (3,3)\}
\]
Kiểm tra: phản xạ? đối xứng? bắc cầu? đẳng nhất? đơn điệu từng phần?

**Lời giải.**

- **Phản xạ?** \((1,1) \in R\) ✅, \((2,2) \in R\) ✅, \((3,3) \in R\) ✅ → **có**.
- **Đối xứng?** \((1,2) \in R\) và \((2,1) \in R\) ✅; \((2,3) \in R\) và \((3,2) \in R\) ✅ →
  **có**.
- **Bắc cầu?** Kiểm mọi bộ ba. \((1,2) \wedge (2,3) \Rightarrow (1,3)\)? \((1,3) \in R\)? **KHÔNG** →
  **không bắc cầu**.
- **Đẳng nhất?** Có phản xạ + đối xứng, nhưng không bắc cầu → **không**.
- **Đơn điệu từng phần?** Cần bất đối xứng: \((1,2) \wedge (2,1) \Rightarrow 1 = 2\)? Sai → **không**.

Bài học: đồ thị có hướng chung **không** có tính chất nào trong ba tính chất đầu.

**Ví dụ 4.2 (Bao đóng bắc cầu — tính bằng tay).** Với đồ thị SARC:

```
s --a--> u --b--> v
s --c--> w --d--> v
```

Quan hệ cạnh: \(E = \{(s,u),(s,w),(u,v),(w,v)\}\).

Tìm quan hệ nhỏ nhất \(R \supseteq E\) thỏa tính bắc cầu.

**Lời giải.** Bước 1: khởi đầu \(R_0 = E\).

Bước 2: tìm cặp bắc cầu. Với \((s,u) \in R_0\) và \((u,v) \in R_0\) ⇒ thêm \((s,v)\).
Với \((s,w) \in R_0\) và \((w,v) \in R_0\) ⇒ thêm \((s,v)\) (đã có).
\(R_1 = R_0 \cup \{(s,v)\} = \{(s,u),(s,w),(u,v),(w,v),(s,v)\}\).

Bước 3: kiểm tra lại: \((s,v) \in R_1\), có cặp \((v, \cdot) \in R_1\)? Không → không thêm gì.
\(R_2 = R_1\). Đã đóng.

**Đáp án:** \(R^* = \{(s,u),(s,w),(u,v),(w,v),(s,v)\}\), \(\lvert R^* \rvert = 5\).

Bước 4 — **kiểm tra tính nhỏ nhất**: thử \(R_0 \cup \{(s,v)\}\) mà không thêm gì khác — nó đã
bắc cầu. Thử bỏ \((s,v)\): \(R_0\) không bắc cầu. Vậy \(R^*\) là nhỏ nhất. ✅

**Ví dụ 4.3 (Hàm và tính đơn điệu — hàm gán nhãn của SARC).** Xét hàm
\(\lambda : E \to \mathcal{L}\) với \(\lambda(s,u) = a\), \(\lambda(s,w) = c\), \(\lambda(u,v) = b\),
\(\lambda(w,v) = d\).

Bước 1: \(\lambda\) là hàm không? Mỗi cạnh có đúng một nhãn → có. ✅

Bước 2: **ảo tưởng thường gặp cần sửa** — người mới thường nghĩ "nếu có cạnh nào đó mang nhãn
thì mọi cạnh khác cũng phải..." — không đúng. Hàm \(\lambda\) **không** cần đơn điệu theo bất kỳ
thứ tự nào trên \(E\), vì \(E\) không có thứ tự tự nhiên.

Bước 3 — **nơi đơn điệu thực sự xuất hiện** là ở hàm tổng hợp nhãn của đường đi:
\[
\Lambda : \mathcal{P}(s,v) \to 2^{\mathcal{L}}, \quad \Lambda(P) = \{\ell(e) : e \in P\}
\]
Hàm này đơn điệu theo thứ tự bao hàm của tập nhãn: nếu \(P \subseteq P'\) (tức \(P'\) có nhiều
cạnh hơn P), thì \(\Lambda(P) \subseteq \Lambda(P')\). Thật vậy: mọi cạnh của \(P\) đều là cạnh của
\(P'\), nên mọi nhãn trong \(\Lambda(P)\) đều nằm trong \(\Lambda(P')\). ✅

**Điểm mấu chốt cho SARC:** đây chính là cơ sở của **tính đơn điệu** mà Mục 16 sẽ nghiên cứu, và
là lý do phép join trong thiết kế APEX là hợp bậc cao nhất (mọi đường đi đều góp nhãn của mình).

**Ví dụ 4.4 (Toán tử đóng — bao đóng nhãn, kết nối trực tiếp với A.1).** Định nghĩa
\(U(v) = \{\ell(e) : e \text{ nằm trên một đường đi bắt đầu từ } v\}\).

Bước 1 — kiểm tra tính lũy ý: \(U(U(v))\)? Chữa, \(U\) nhận đầu vào là một đỉnh, không phải một
tập nhãn. Hãy xét toán tử đóng **trên tập nhãn** thay thế: định nghĩa
\[
c(X) = X \cup \{\ell(e) : e \text{ nằm trên đường đi bắt đầu tại một đỉnh mà đường đi đó đi qua
một đỉnh có nhãn } X\}
\]
Phức tạp quá. Hãy làm phiên bản đơn giản hơn: \(c\) là toán tử đóng của bao đóng bắc cầu trên
quan hệ \(E\): \(c(X) = X \cup R^*[X]\) — đây là toán tử đóng (nổi tiếng trong lý thuyết đồ thị).

Bước 2 — kiểm tra: (i) mở rộng: \(X \subseteq c(X)\) ✅. (ii) lũy ý:
\(c(c(X)) = c(X) \cup R^*[c(X)] = c(X) \cup R^*[X] \cup R^*[R^*[X]]\). Vì \(R^*\) đã bắc cầu,
\(R^*[R^*[X]] \subseteq R^*[X]\) ⇒ \(c(c(X)) = c(X)\) ✅. (iii) đơn điệu: \(X \subseteq Y \Rightarrow
R^*[X] \subseteq R^*[Y] \Rightarrow c(X) \subseteq c(Y)\) ✅.

**Vậy bao đóng bắc cầu là một toán tử đóng.** Và *bảo đóng nhãn* \(U(v)\) — thứ mà Theorem A.1
trong `DEFINITIONS.md` dùng để chứng minh soundness — là một ứng dụng của cùng ý tưởng: **tính
"thêm nhãn" cũng là một phép đóng**, và việc chứng minh soundness chính là việc chứng minh
phép đóng này bảo toàn tính đúng.

## 4.4. Vai trò trong đề tài SARC/APEX

1. **Quan hệ bắc cầu** là nền của bao đóng bắc cầu (Mục 13) và của mọi thuật toán khả đạt.
2. **Hàm đơn điệu** là điều kiện tiên quyết cho mọi lập luận về điểm cố định (Mục 17) và cho
   phép join trong `FINAL_RESEARCH_FRAMEWORK.md` §11.
3. **Toán tử đóng** là cách chính thức hóa ý tưởng "bản bao hồm (over-approximation)" — Mục 24.
4. **Kết nối Galois** là công cụ tiêu chuẩn để chứng minh: *"mọi hành vi quan sát được của hệ thống
   cụ thể đều được bảo toàn bởi hệ thống trừu tượng"* — đây chính là hình thức của định lý T1.
5. **Hàm chọn (choice function)** xuất hiện khi ta phải chọn một phần tử đại diện từ một tập các
   đường đi cùng nhãn — cần thiết cho các thiết kế 2-hop labeling.

## 4.5. Kiến thức tiên quyết

- **[Rosen]** Chương 8 (Các quan hệ và cách chứng minh chúng).
- **[LCS]** Chương 12 (Các quan hệ) — https://web.mit.edu/6.042/spring18/mcs.pdf
- **[Rosen]** Chương 11 (Các hàm) — cho phép ánh xạ và hàm nghịch đảo.

## 4.6. Tài liệu học

| Nguồn | Cụ thể | Ghi chú |
|---|---|---|
| **[Rosen]** Chương 8, 11 | Quan hệ, đơn điệu từng phần, hàm | Giáo trình chuẩn |
| **[LCS]** Chương 12, 13 | Quan hệ, thứ tự từng phần, hàm | Miễn phí |
| Davey & Priestley, *Introduction to Lattices and Order* (bản rút gọn miễn phí) | https://www.maths.ed.ac.uk/~v1ranick/papers/lattices.pdf | **Tài liệu chuẩn về lattice** — rất hữu ích cho Mục 25 |
| Jan Kovář, *Order Theory* (các ghi chú) | https://www.maths.ed.ac.uk/~v1ranick/papers/ | Tập hợp ghi chú order theory miễn phí |
| Benjamin & Bernstein, *Cooperating with Compilers* | Chương 10 | Bối cảnh ứng dụng lattice trong compiler |

## 4.7. Bài tập

1. Cho quan hệ \(R = \{(1,2),(2,3),(3,1),(1,1)\}\) trên \(\{1,2,3\}\). Kiểm tra tính phản xạ, đối xứng,
   bắc cầu. Nếu không bắc cầu, hãy đóng nó (tìm quan hệ nhỏ nhất chứa \(R\) và bắc cầu) và kiểm tra
   tính tối thiểu.
2. Cho poset \((A, \subseteq)\) với \(A = \{\varnothing, \{a\}, \{b\}, \{a,b\}\}\). Tính meet và join của
   mọi cặp. Xác minh đây là một lattice.
3. **Bài về SARC.** Chứng minh rằng quan hệ "khả đạt có ràng buộc nhãn"
   \(R_\mathcal{P} = \{(s,t) : \exists \text{ đường đi } s \leadsto t \text{ thỏa } \mathcal{P}\}\)
   là một quan hệ bắc cầu trên \(V\). (Gợi ý: nối hai đường đi.)
4. **Bài về SARC.** Cho thấy hàm \(c(X) = X \cup R^*[X]\) là toán tử đóng (Định nghĩa 4.12) —
   đã làm ở Ví dụ 4.4; hãy làm lại từ đầu với một đồ thị khác và giải thích vì sao tính lũy ý
   đòi hỏi \(R^*\) bắc cầu.
5. **Bài về SARC.** Chứng minh rằng hàm `contribute` trong thiết kế APEX phải đơn điệu để thuật
   toán làm việc: nếu \(S \sqsubseteq S'\) thì `contribute(S, λ) \sqsubseteq contribute(S', λ)`.
   Hãy nêu một phỏng ví dụ minh họa cho thấy nếu không đơn điệu thì kết quả phụ thuộc thứ tự
   xử lý cha (parent processing order).
6. Chứng minh: nếu \(f, g\) là hàm đơn điệu thì \(f \circ g\) cũng đơn điệu. Hãy giải thích vì sao
   điều này cần thiết cho việc lặp lại phép join trong thuật toán worklist (Mục 17).

---

## 5. Phương pháp chứng minh toán học (proof methods)

## 5.1. Định nghĩa

**Định nghĩa 5.1 (Định lý — theorem).** Một **định lý** là một mệnh đề được chứng minh từ một tập
tiên đề (axioms) đã biết. Một **bổ đề** (lemma) là định lý phụ, thường dùng làm viên gạch dẻ.
Một **định đề** (proposition) là một mệnh đề được chứng minh nhưng ít "quan trọng" hơn định lý.

**Định nghĩa 5.2 (Chứng minh — proof).** Một chứng minh của mệnh đề \(\varphi\) là một chuỗi hữu hạn
các bước, mỗi bước là một **tiên đề**, một **giả định**, hoặc **quy tắc suy luận** hợp lệ, và
bước cuối cùng là \(\varphi\).

**Định nghĩa 5.3 (Các hình thức chứng minh — bảng tổng hợp).**

| Hình thức | Mô tả |
|---|---|
| **Trực tiếp** (direct) | Suy ra trực tiếp từ giả định |
| **Phản chứng** (contradiction) | Giả sử phủ định, dẫn tới mâu thuẫn — Mục 7 |
| **Phản đề** (contrapositive) | Chứng minh \(Q \Rightarrow P\) thay vì \(P \Rightarrow Q\) |
| **Quy nạp** (induction) | Chứng minh cho \(n\), rồi suy ra cho \(n+1\) — Mục 6 |
| **Tương đương** (equivalence) | Chứng minh \(P \Leftrightarrow Q\) bằng hai hướng |
| **Sự tồn tại** (existence) | Chỉ ra một ví dụ cụ thể |
| **Tính duy nhất** (uniqueness) | Chứng minh tồn tại và không thể có hai cái khác nhau |
| **Phản ví dụ** (counterexample) | Bác bỏ một mệnh đề — Mục 8 |
| **Đối lập** (contraposition) | \(\neg Q \Rightarrow \neg P\) |

**Định nghĩa 5.4 (Phản đề — contrapositive).** Phản đề của \(P \Rightarrow Q\) là \(\neg Q \Rightarrow \neg P\).
**Định nghĩa 5.5 (Mệnh đề tương đương — logically equivalent).** \(P\) và \(Q\) tương đương nếu
\(P \Rightarrow Q\) và \(Q \Rightarrow P\).

**Định nghĩa 5.6 (Quy tắc suy luận).**

- **Modus ponens (MP)**: từ \(P\) và \(P \Rightarrow Q\), suy ra \(Q\).
- **Modus tollens (MT)**: từ \(\neg Q\) và \(P \Rightarrow Q\), suy ra \(\neg P\).
- **Syllogism phản chứng**: từ \(P \Rightarrow Q\) và \(Q \Rightarrow R\), suy ra \(P \Rightarrow R\).
- **Lập luận phản chứng (reductio ad absurdum)**: từ \(P\) suy ra mâu thuẫn \(\bot\), suy ra \(\neg P\).

**Định nghĩa 5.7 (Mâu thuẫn — contradiction).** Mâu thuẫn là một mệnh đề \(A\) sao cho
\(A \Rightarrow \neg A\), hoặc một cặp \(A, \neg A\) suy ra được từ giả định.

**Định nghĩa 5.8 (Cấu trúc của một chứng minh — "tam giác").** Một chứng minh thường có dạng:

```
    Giả thiết (assumptions)
        ↓
    Bước trung gian 1
        ↓
    Bước trung gien 2
        ↓
    Kết luận (conclusion)
```

với mỗi mũi tên được ghi rõ **quy tắc** được dùng và **tiên đề nào** được áp dụng.

**Định nghĩa 5.9 (Tính đầy đủ của chứng minh — completeness of a proof).** Một chứng minh là *đầy đủ*
nếu mỗi bước đều được biện minh bằng một quy tắc đã biết hoặc một bổ đề đã chứng minh, và **không
có bước nào là "rõ ràng" (obvious) không kèm lý do**.

**Định nghĩa 5.10 (Mệnh đề cần chứng minh — statement of a theorem).** Một định lý được viết tốt
phải có: (i) giả thiết (hypotheses) rõ ràng; (ii) kết luận rõ ràng; (iii) định nghĩa các ký hiệu
dùng; (iv) điều kiện áp dụng.

**Định nghĩa 5.11 (Mệnh đề hỗn hợp — mixed statement).** Một mệnh đề có dạng
\[
\text{"Nếu } A \text{ thì } B" \text{ và ngược lại}
\]
được gọi là mệnh đề hỗn hợp và tách thành hai mệnh đề con.

## 5.2. Giải thích trực quan

**Hình ảnh "đi ngược cầu thang".** Khi bạn chứng minh \(P \Rightarrow Q\), có ba cách đi:

1. **Xuống thang** (trực tiếp): bắt đầu từ \(P\), từng bước dùng định lý để đi xuống, đến \(Q\).
2. **Lên thang từ dưới** (phản chứng): giả sử bạn ở \(Q\) và cố chứng minh \(P\); bạn đi ngược lên
   và hy vọng tới đỉnh là gặp mâu thuẫn với \(P\).
3. **Đi vòng bên** (phản đề): chứng minh \(Q \Rightarrow P\), tức \(\neg Q \Rightarrow \neg P\).

**Khi nào dùng cách nào?**

| Tình huống | Nên dùng |
|---|---|
| Kết luận là một khẳng định tồn tại ("có một đường đi...") | Phản chứng hoặc xây dựng tường minh |
| Kết luận là phủ định ("không tồn tại...") | Phản chứng |
| Mệnh đề dạng "nếu A thì B" và B cũng khó | Phản đề (đặc biệt khi A và B là song đẳng cấu) |
| Cấu trúc tuần tự rõ ràng (theo độ dài đường đi) | Quy nạp — Mục 6 |
| Mệnh đề sai và ta cần bác bỏ | Phản ví dụ — Mục 8 |

**Về "bằng chứng máy" (machine-checked proof).** Dự án SARC dùng `z3` (SMT solver) và script
`_tools/verify_theorem.py` để kiểm chứng Theorem A.1 trên hàng nghìn bộ ba ngẫu nhiên. Đây là một
dạng kiểm chứng thực nghiệm — **không thay thế** cho chứng minh toán học, nhưng nó bắt được lỗi
trong các bước "quen thuộc". Bài học: hãy dùng **cả hai**.

## 5.3. Ví dụ nhỏ giải bằng tay

**Ví dụ 5.1 (Chứng minh trực tiếp).** Chứng minh: với mọi tập \(A, B, C\), nếu \(A \subseteq B\)
thì \(A \cap C \subseteq B \cap C\).

**Lời giải (trực tiếp).**

*Giả thiết:* \(A \subseteq B\). *Cần chứng minh:* \(A \cap C \subseteq B \cap C\).

*Bước 1.* Lấy bất kỳ \(x \in A \cap C\). Theo định nghĩa giao, \(x \in A\) và \(x \in C\).

*Bước 2.* Vì \(A \subseteq B\) và \(x \in A\), suy ra \(x \in B\).

*Bước 3.* Vậy \(x \in B\) và \(x \in C\), tức \(x \in B \cap C\).

*Bước 4.* Vì \(x\) bất kỳ, \(A \cap C \subseteq B \cap C\). ∎

**Ví dụ 5.2 (Chứng minh bằng phản đề).** Chứng minh: nếu \(A \subseteq B\) thì \(A \cap C \subseteq B \cap C\)
mà **không** được giả thiết gì về \(C\).

Bước 1 — viết phản đề: thay vì chứng minh \(A \subseteq B \Rightarrow A \cap C \subseteq B \cap C\),
ta chứng minh \(\neg(A \cap C \subseteq B \cap C) \Rightarrow \neg(A \subseteq B)\).

Bước 2 — phủ định: \(\neg(A \cap C \subseteq B \cap C)\) nghĩa là \(\exists x:\; x \in A \cap C\)
và \(x \notin B \cap C\).

Bước 3 — từ đó: \(x \in A\) (vì \(x \in A \cap C\)) và \(x \notin B\) (vì \(x \notin B \cap C\)).
⇒ \(A \nsubseteq B\). ∎

**Ghi chú:** ở đây phản đề không cho lợi ích gì — phản chứng (Ví dụ 5.3) mới rõ ràng hơn. Bài
học: **phản đề không phải lúc nào cũng tốt**; hãy chọn theo hình dạng của kết luận.

**Ví dụ 5.3 (Phản chứng — chứng minh tính đơn điệu của hợp tập hợp).** Chứng minh: nếu
\(A \subseteq B\) thì \(A \cup C \subseteq B \cup C\).

**Lời giải (phản chứng).**

*Giả thiết:* \(A \subseteq B\).
*Giả sử phản định:* \(A \cup C \nsubseteq B \cup C\).
*Tương đương:* \(\exists x \in A \cup C\) sao cho \(x \notin B \cup C\).
*Suy ra:* \(x \in A\) hoặc \(x \in C\); và \(x \notin B\) và \(x \notin C\).
*Nếu* \(x \in A\): từ \(A \subseteq B\) suy ra \(x \in B\) — mâu thuẫn với \(x \notin B\).
*Nếu* \(x \in C\): mâu thuẫn trực tiếp với \(x \notin C\).
*Cả hai trường hợp đều mâu thuẫn* ⇒ giả sử phản định sai ⇒ \(A \cup C \subseteq B \cup C\). ∎

**Ví dụ 5.4 (Tồn tại — chứng minh có antichain kích thước tối đa).** Chứng minh: trong \(2^{[n]}\),
tồn tại một antichain có \(\binom{n}{\lfloor n/2 \rfloor}\) phần tử.

*Xây dựng:* \(\mathcal{A} = \{A \subseteq [n] : |A| = \lfloor n/2 \rfloor\}\).

Bước 1 — kiểm tra là antichain: với \(A, B \in \mathcal{A}\), \(A \neq B\). Nếu \(A \subseteq B\) thì
\(|A| \le |B|\), mà \(|A| = |B| = \lfloor n/2 \rfloor\) nên \(A = B\) — mâu thuẫn. Vậy không có
quan hệ bao hàm nào giữa hai phần tử phân biệt ⇒ antichain. ✅

Bước 2 — đếm: \(|\mathcal{A}| = \binom{n}{\lfloor n/2 \rfloor}\). ✅

Bước 3 — **nhưng đây chỉ là cận dưới, không phải cận trên.** Phản chứng Sperner (để chứng minh
đây là *lớn nhất*) là khó hơn nhiều; **Sperner 1945** đã chứng minh nó. Ta **không** phải chứng minh
lại ở đây — chỉ cần **biết** nó và **trích dẫn** nó. Đó là khác biệt giữa "học toán" và "làm
toán".

**Ví dụ 5.5 (Tính duy nhất — ví dụ SARC).** Chứng minh: tồn tại **duy nhất** tập nhãn tối thiểu
\(\mathcal{M}(s,t)\) — tức tập các phần tử tối thiểu của \(\mathcal{F}(s,t)\) là duy nhất.

*Bước 1:* Định nghĩa tập tối thiểu theo một cách xác định: \(\mathcal{M} := \{S \in \mathcal{F} :
\nexists S' \in \mathcal{F},\ S' \sqsubset S\}\).

Bước 2 — tính duy nhất: giả sử \(\mathcal{M}_1 \neq \mathcal{M}_2\) đều là các tập tối thiểu.
Lấy \(S \in \mathcal{M}_1 \setminus \mathcal{M}_2\). Vì \(S \in \mathcal{M}_1\), \(S\) là tối thiểu
trong \(\mathcal{F}\). Vì \(S \notin \mathcal{M}_2\), tồn tại \(S' \in \mathcal{M}_2\) với \(S' \subsetneq S\)
(đây là đặc tính duy nhất của tập tối thiểu: mọi phần tử không tối thiểu đều chứa một phần tử tối
thiểu nhỏ hơn — cần chứng minh bằng **trường hợp tối thiểu** trên \(\lvert S \rvert\)). Nhưng
\(S' \in \mathcal{M}_2\) tối thiểu trong \(\mathcal{F}\), nên không có \(S'' \in \mathcal{F}\) với
\(S'' \subsetneq S'\). Từ \(S' \subsetneq S\) suy ra \(S'' = S'\) thỏa mãn... mâu thuẫn vì \(S\)
tối thiểu. ∎

**Ghi chú quan trọng:** bước 2 dùng "mọi phần tử không tối thiểu đều chứa một phần tử tối thiểu
nhỏ hơn" — đây là một bổ đề phụ cần chứng minh riêng (bằng **trường hợp tối thiểu** trên kích
thước tập, vì \(2^{\mathcal{L}}\) hữu hạn). **Chính vì vậy, `DEFINITIONS.md` Proposition 3.3 dùng
"do finiteness of \(2^{\Sigma}\), \(\mathcal{F}(u,v)\) contains a minimal element \(S\)"** — một lập
luận trường hợp tối thiểu, không phải trường hợp tối thiểu trên độ dài đường đi.

**Bài học về phong cách chứng minh trong bài báo:** mỗi bổ đề phụ phải được gọi tên và chứng minh
riêng, không được "nhúng" vào chứng minh chính. Đây là điều reviewer thường yêu cầu.

## 5.4. Vai trò trong đề tài SARC/APEX

1. **T1 (soundness)** nhiều khả năng sẽ được chứng minh bằng **phản chứng**: giả sử có một truy vấn
   mà chỉ mục trả `FALSE` nhưng thực tế có đường đi thỏa → dẫn tới mâu thuẫn với tính chất
   superset của tóm tắt. **T1 chưa được chứng minh.**
2. **T4 (khấu hao)** sẽ cần một **hàm tiềm năng (potential function)** và một lập luận
   "tổng biến động tiềm năng có hạn" — đó là một chứng minh kiểu quy nạp trên số phép chèn.
   **T4 chưa được chứng minh.**
3. **T3 (cận dưới)** sẽ cần **phản ví dụ** — một họ đồ thị mà trên đó mọi chỉ mục sound-partial
   đều phải dùng nhiều bộ nhớ. **T3 chưa được chứng minh.**
4. **Bổ đề "join kết hợp và giao hoán" (P3)** trong `FINAL_RESEARCH_FRAMEWORK.md` §11 là một ví dụ
   chứng minh trực tiếp + bằng lập luận phản đối xứng.

## 5.5. Kiến thức tiên quyết

- **[Rosen]** Chương 1 (Logic) — các phương pháp chứng minh trực tiếp, phản chứng, quy nạp.
- **[LCS]** Chương 2 và Chương 5 (Proofs) — https://web.mit.edu/6.042/spring18/mcs.pdf
  Chương 5 có hệ thống hóa rất rõ các dạng chứng minh.
- **[KGP]** Chương 1 — "Integer functions", "Floor/Ceiling"; Chương 5 — "Integer functions" cho hàm
  tiềm năng.

## 5.6. Tài liệu học

| Nguồn | Cụ thể | Ghi chú |
|---|---|---|
| **[LCS]** Chương 5 | "Proofs" — MIT, miễn phí | **Tài liệu tốt nhất** cho người mới về phương pháp chứng minh |
| **[Rosen]** Chương 1 | §1.6–1.8: các dạng chứng minh | |
| Velleman, *How to Prove It* (Daniel J. Velleman) | Chương 1–3 | Sách chuẩn về kỹ năng chứng minh; bản PDF lưu hành rộng rãi |
| Chartrand, Polimeni, Zhang, *Mathematical Proofs* | Chương 1–2 | Có nhiều ví dụ CS |
| Pólya, *How to Solve It* | Chương 1 | Về **tìm ra** lời giải, không chỉ kiểm tra nó |

**Gợi ý thực hành:** sau khi đọc, hãy lấy **một** bài toán nhỏ trong `04_MATHEMATICAL_MODEL/`
và viết lại lập luận của nó theo đúng 5 dạng: trực tiếp, phản chứng, phản đề, quy nạp, tương đương.
Bạn sẽ thấy dạng nào tự nhiên nhất.

## 5.7. Bài tập

1. Chứng minh bằng **hai** phương pháp khác nhau: \(A \subseteq B\) và \(C \subseteq D\) ⇒
   \(A \cap C \subseteq B \cap D\).
2. Viết phủ định của: "Với mọi tập \(A\), tồn tại tập \(B\) sao cho \(A \cap B = \varnothing\)".
   Mệnh đề này đúng hay sai? Giải thích.
3. Chứng minh bằng phản chứng: không tồn tại tập hữu hạn \(A\) sao cho \(A \cup \{x\} = A\) với
   \(x \notin A\).
4. **Bài về SARC.** Viết lại **Theorem A.1** trong `04_MATHEMATICAL_MODEL/DEFINITIONS.md` theo
   ba phương pháp khác nhau: (i) trực tiếp, (ii) phản chứng, (iii) phản đề. Hãy chỉ ra phương pháp
   nào viết ngắn nhất và tại sao. *(Đây là bài tập để luyện kỹ năng, không phải để phát minh.)*
5. **Bài về SARC.** Viết lại **Proposition 3.3** (độ chính xác của họ tối thiểu) dưới dạng một
   mệnh đề hỗn hợp, tách thành hai mệnh đề con, rồi chứng minh mỗi mệnh đề con bằng một phương
   pháp khác nhau.
6. **Bài về phong cách (quan trọng).** Tìm trong `FINAL_RESEARCH_FRAMEWORK.md` §9–§11 **một**
   lập luận nào được tuyên bố nhưng chưa có bước chứng minh cụ thể nào, và viết lại nó thành
   một "lập luận có cấu trúc" (giả thiết → bước → kết luận) để thấy rõ chỗ nào còn thiếu. Đây là
   bài tập rèn **kỹ năng phê phán** — kỹ năng quan trọng nhất trong nghiên cứu.

---
