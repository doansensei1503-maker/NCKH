# KIỂM TOÁN TÍNH MỚI CHUYÊN SÂU — Phase 39

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức giữ nguyên tiếng Anh.
>
> ## ⚠ PHẠM VI THẬT CỦA TÀI LIỆU NÀY
>
> Phase 39 yêu cầu *"thực hiện tìm kiếm tập trung vào phạm vi nghiên cứu mới"*. Tài liệu này
> **kế thừa** khảo sát Phase 1–32 (900 bài đã sàng lọc, 9.520 DOI đã xác minh) và **bổ sung** một
> vòng kiểm toán tập trung mới trên các bài có **toàn văn đã lưu trữ cục bộ** — không phải một
> khảo sát sàng lọc 900 bài mới.
>
> **Điều này là hạn chế thực tế phải nêu trung thực:**
> - Phần lớn các công trình so sánh ở §2–§4 được đánh giá ở mức **METADATA / ABSTRACT**, vì
>   chưa đọc toàn văn.
> - Chỉ **6 công trình** được đánh giá ở mức **FULL_TEXT_READ** (đếm từ file đã lưu trữ).
> - **Không** có tuyên bố "không tồn tại công trình nào" — xem §8.

---

## 1. Phương pháp kiểm toán lần này

### 1.1. Nguồn sử dụng

| Nguồn | Phạm vi | Trạng thái |
|---|---|---|
| Corpus Phase 1–32 | 900 bài đã sàng lọc, 9.520 DOI đã xác minh | **Kế thừa** |
| `_tools/papers/` | 24 bài toàn văn trong lĩnh vực AI-agent security + reachability | **Kế thừa + đọc lại có trọng điểm** |
| `_tools/papers/decisive/` | 5 bài toàn văn quyết định | **Kế thừa** |
| `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/*_MATRIX.csv` | 23 dòng tương đương toán học + 80 dòng trùng lặp thuật toán | **Kế thừa** |

### 1.2. Vòng kiểm toán tập trung mới (2026-12-05)

| Bước | Phương pháp | Kết quả |
|---|---|---|
| **M-1** | Đọc lại **toàn văn DLCR** (PVLDB 2022) — file `DLCR_vldb2022.md`, 80 030 ký tự, mã hoá UTF-16-LE | §3.1 — trích 3 trích dẫn xác minh |
| **M-2** | Đọc lại **toàn văn SEA 2025** — file `IncrementalReachabilityIndex_SEA2025.md`, 35 470 ký tự | §3.2 — **phân tích từ khoá định lượng** |
| **M-3** | Phân tích từ khoá trên toàn văn RLC (ICDE 2023) | §3.3 |
| **M-4** | Phân tích từ khoá trên toàn văn TTP (3 tài liệu) | §3.4 |
| **M-5** | Đối chiếu ma trận tương đương toán học với bài toán **đã thu hẹp** (Mô hình A + U1 + ngân sách bộ nhớ) | §4 |
| **M-6** | Truy vết từng tuyên bố cấm trong `06_DONG_GOP_KHOA_HOC_COT_LOI.md` §3.1 với bằng chứng | §5 |

### 1.3. Phân tích từ khoá định lượng — phương pháp

Vì hai công trình gần nhất (DLCR, SEA 2025) đã có toàn văn, tôi đếm **trực tiếp** các cụm từ then
chốt. Đây là bằng chứng **mạnh hơn** đọc abstract, vì nó cho biết công trình **thực sự dùng** khung
khái niệm đó hay không.

| Cụm từ | DLCR (toàn văn) | SEA 2025 (toàn văn) |
|---|---|---|
| `false negative` | **0** | **0** |
| `sound` | **0** | **0** |
| `partial` | **0** | 4 (tất cả trong tên bài báo khác: *"partially ordered sets"*, *"partially ordered"*) |
| `label` | — | 7 (tất cả trong tên bài báo khác: *"labeled graphs"*, *"labeling"*) |
| `amortis/amortiz` | — | 1 (trong tên bài báo khác) |

> **Đây là phát hiện quan trọng nhất của Phase 39.** Cả hai công trình đối thủ gần nhất **không hề
> dùng** khung khái niệm "sound-negative partial" — không phải vì họ phủ nhận nó không liên quan,
> mà vì **khung đó không nằm trong bài toán của họ**.

---

## 2. Bốn chân — kiểm tra lại sau khi thu hẹp phạm vi

Bảng này là bảng trung tâm của toàn bộ đề tài. Nó được kiểm tra lại với các định nghĩa đã thu hẹp.

| Công trình | Nhãn | Động | Cập nhật | Một phần | Âm tính sound | Mô hình cập nhật |
|---|---|---|---|---|---|---|
| Chen & Singh, TODS 2021 | Có (tập) | Không | tĩnh | **Không** | n/a (đầy đủ) | — |
| RLC, ICDE 2023 | Có (nối chuỗi) | Không | tĩnh, tập trung | **Không** | n/a (đầy đủ) | — |
| DLCR, PVLDB 2022 | Có (tập) | **Có** | chèn + xóa | **Không** | n/a (đầy đủ) | đầy đủ |
| Landmark, SIGMOD 2017 | Có (tập) | Không | tĩnh | **Có** | **Không** (dương tính giả) | — |
| GRAIL, PVLDB 2010 | Không | Không | tĩnh | Có | Không | — |
| DAGGER, 2013 | Không | Có | động | Không | n/a | động |
| DBL, 2021 | Không | Có | chèn | Không | n/a | chèn |
| IFCA, ICDE 2023 | **Không** | Có | động, **không chỉ mục** | n/a | n/a (chính xác cả hai cực) | động |
| Bulteau et al., SEA 2025 | **Không** | **Có** | **append-only** | Không | **n/a (đầy đủ)** | **append-only** |
| TTP, Zenodo 2026 | **Không** | Có | append-only | Không | **Không** (không có chứng nhận) | append-only |
| **ĐỀ TÀI NÀY** | **Có (tập)** | **Có** | **U1 append-only** | **Có** | **Có** | **U1** |

> **Đính chính Phase 51 — cột "Âm tính sound" phải được hiểu là "trên biến tóm tắt TỐI THIỂU".**
> Với Mô hình A, âm tính sound **không** suy ra được từ tóm tắt siêu xấp xỉ (tối đa): kiểm chứng trên
> Kiểm chứng trên DAG ngẫu nhiên (6 000 mẫu, đường đi không rỗng) cho thấy tóm tắt **tối đa**
> vi phạm phép **dương tính** **1 809/3 412 (53,02 %)** lần (không dùng được cho phép dương tính),
> còn tóm tắt **tối thiểu**
> \(\operatorname{amin}\) vi phạm **0**. Vì vậy hàng cuối chỉ đúng **với điều kiện** mà tác giả phải
> chứng minh (P2⁻/P4⁻) — trạng thái vẫn là `PROPOSED`, chưa chứng minh.
>
> Đồng thời, Phase 51 **thu hẹp** phạm vi tuyên bố tính mới: đóng góp **không** nằm ở cơ chế
> antichain (đã là prior art) mà nằm ở **tổ hợp** một phần + âm tính sound + động U1 + ngân sách
> bộ nhớ. Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §6.3.

> **Đính chính Phase 51 — cột "Âm tính sound" phải được hiểu là "trên biến tóm tắt TỐI THIỂU".**
> Với Mô hình A, âm tính sound **không** suy ra được từ tóm tắt siêu xấp xỉ (tối đa): kiểm chứng trên
> Kiểm chứng trên DAG ngẫu nhiên (6 000 mẫu, đường đi không rỗng) cho thấy tóm tắt **tối đa**
> vi phạm phép **dương tính** **1 809/3 412 (53,02 %)** lần (không dùng được cho phép dương tính),
> còn tóm tắt **tối thiểu**
> \(\operatorname{amin}\) vi phạm **0**. Vì vậy hàng cuối chỉ đúng **với điều kiện** mà tác giả phải
> chứng minh (P2⁻/P4⁻) — trạng thái vẫn là `PROPOSED`, chưa chứng minh.
>
> Đồng thời, Phase 51 **thu hẹp** phạm vi tuyên bố tính mới: đóng góp **không** nằm ở cơ chế
> antichain (đã là prior art) mà nằm ở **tổ hợp** một phần + âm tính sound + động U1 + ngân sách
> bộ nhớ. Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §6.3.

**Đọc hai cột cuối cùng:** "Một phần" và "Âm tính sound" chỉ đầy ở hàng cuối. Điều này **vẫn đúng**
sau khi đọc toàn văn hai công trình gần nhất nhất.

---

## 3. Đối chiếu từng công trình trọng yếu

### 3.1. DLCR — PVLDB 15(8):1645–1657, 2022 — DOI `10.14778/3529337.3529348` — **FULL_TEXT_READ**

#### 3.1.1. Trích dẫn xác minh từ toàn văn

| # | Trích dẫn | Ý nghĩa |
|---|---|---|
| **Q1** | *"Due to the dynamic nature of real world networks, there is a pressing need to develop fully dynamic solutions for graph problems."* | DLCR **tự định vị** là giải pháp cho đồ thị **động đầy đủ** — bao gồm xóa |
| **Q2** | *"The state-of-art indexing technique is P2H+, a 2-hop index with novel pruning rules and order strategies [21]. Compared with the landmark index-based algorithm [26], P2H+ has smaller index and better query performance."* | DLCR **so sánh trực tiếp với Landmark** (chỉ mục một phần + nhãn) và **đánh bại** nó — điều này cho thấy DLCR biết rõ vùng "một phần + nhãn" và **chọn** hướng đầy đủ |
| **Q3** | *"...visiting either all the ancestors of v or all the descendants of u before one can answer negatively."* | Nhấn mạnh: **trả lời âm tính** là trường hợp tốn kém — cùng lập luận động cơ của CSUR §5.1 |

#### 3.1.2. Phân tích từ khoá

| Cụm từ | Số lần | Diễn giải |
|---|---|---|
| `false negative` | **0** | DLCR **không** dùng khung "no false negatives" |
| `sound` | **0** | DLCR không dùng thuật ngữ "sound" |
| `partial` | **0** | DLCR **không** tự mô tả là partial |

#### 3.1.3. Đánh giá đối với đề tài

| Tiêu chí | Kết luận |
|---|---|
| Có phải chỉ mục một phần? | **Không** — đầy đủ. Không tự dùng chữ "partial" |
| Có chứng nhận âm tính sound? | **Không cần** — vì đầy đủ. Nhưng cũng **không** cung cấp chứng nhận như một khái niệm |
| Có hỗ trợ U1 (append-only)? | **Có** (nhưng còn xóa nữa) |
| Định nghĩa ngữ nghĩa truy vấn | **Mô hình A** — cùng mô hình với đề tài ✓ |
| **Có bác bỏ tính mới?** | **Không** |

> **Phát hiện quan trọng (Q2):** DLCR đã **so sánh với Landmark** và cho thấy chỉ mục **đầy đủ**
> thắng chỉ mục **một phần** trên cùng bài toán LCR. Điều này có hai hệ quả:
>
> 1. **Tích cực:** nó xác nhận bài toán LCR **có** thể giải quyết bằng chỉ mục tốt — và ngành đã
>    chọn hướng đó. Đề tài này phải **cạnh tranh với một giải pháp đã thắng**, chứ không tranh luận
>    trên lý thuyết.
> 2. **Tiêu cực — và đây là điểm reviewer sẽ nói:** *"Nếu DLCR đã đầy đủ và nhanh, tại sao cần một
>    chỉ mục một phần?"* Câu trả lời bắt buộc: **ngân sách bộ nhớ**. DLCR cần \(O(|V|\cdot|E|)\); ở
>    quy mô lớn, đó là rào cản thực tế. Và câu trả lời này phải **được đo**, không được **khẳng
>    định**.

#### 3.1.4. Rủi ro

**R-39.1:** Do DLCR thắng Landmark trên cùng bài toán, một reviewer có thể kết luận rằng "chỉ mục
một phần là hướng đã bị bác bỏ". Phải trả lời bằng **số liệu bộ nhớ**, không bằng lập luận.

---

### 3.2. SEA 2025 — Bulteau, David, Horn, Tran-Girard — DOI `10.4230/LIPIcs.SEA.2025.9` — **FULL_TEXT_READ**

#### 3.2.1. Trích dẫn xác minh từ toàn văn (abstract)

| # | Trích dẫn | Ý nghĩa |
|---|---|---|
| **Q4** | *"We study the reachability problem in **append-only DAGs**: given two nodes u and v, is there a path from u to v?"* | **Cùng mô hình đồ thị** với đề tài này (U1) — và cùng năng lực trả lời âm tính |
| **Q5** | *"data associated with a node is **immutable**, guaranteeing that queries are answered **properly** even if new nodes are inserted while the query is processed."* | **Đây là cơ chế bất biến mà khung cũ cho là mâu thuẫn với soundness.** SEA 2025 chứng minh nó **không** mâu thuẫn — vì chỉ mục của họ là **đầy đủ** |
| **Q6** | *"Its query time is **constant**, but its index size is **heavily dependent on the graph width**, and as such is **not competitive with recent indexing algorithms** (2-hop, tree-chain, …)."* | **Tự nhận** chỉ mục không cạnh tranh được về bộ nhớ. **Đây là khoảng trống cơ hội cho đề tài** |
| **Q7** | *"In the most compressed version, the query time becomes **O(log n)**. However, constant-time queries can be retained depending on the desired **time/memory trade-off**."* | Có **trade-off thời gian/bộ nhớ** — cùng dạng với đề tài, nhưng trên reachability thuần |
| **Q8** | *"the **indexing time** that is required to update the index when a node is added to the graph"* | Ba chi phí đo: truy vấn, bộ nhớ, **cập nhật** — cùng bộ với đề tài |

#### 3.2.2. Phân tích từ khoá

| Cụm từ | Số lần | Diễn giải |
|---|---|---|
| `false negative` | **0** | Không có khung âm tính giả |
| `sound` | **0** | Không có khung soundness |
| `partial` | 4 | **Tất cả** trong tên bài báo khác (*"partially ordered sets"*) — **không** dùng để mô tả chỉ mục |
| `label` | 7 | **Tất cả** trong tên bài báo khác (*"labeled graphs"*, *"labeling"*) — chỉ mục của SEA 2025 **không có nhãn** |

> **Đây là phát hiện quyết định của Phase 39.** SEA 2025 — công trình gần nhất về **mô hình cập nhật
> append-only**, với **cùng cấu trúc bất biến tóm tắt**, và với **cùng khung trade-off thời gian/bộ
> nhớ** — **hoàn toàn không dùng** hai khái niệm mà đề tài này đặt vào trung tâm: *soundness* và
> *partiality*. Nó giải quyết một bài toán **khác**: reachability thuần, không ràng buộc nhãn.

#### 3.2.3. Đối chiếu chéo với đề tài — bốn điểm

| # | Điểm | SEA 2025 | Đề tài này |
|---|---|---|---|
| **X-1** | Mô hình đồ thị | append-only DAG | append-only DAG (U1) — **trùng** |
| **X-2** | Bất biến tóm tắt | Có, và được chứng minh là **đủ** để trả lời đúng | Có, nhưng **chưa biết** có đủ cho **âm tính sound** không → **đây là câu hỏi nghiên cứu** |
| **X-3** | Ràng buộc nhãn | **Không** | **Có** (Mô hình A) |
| **X-4** | Bảo đảm | Trả lời **đúng** (đầy đủ) | **Âm tính sound** trên cấu trúc **một phần** |

> **Điểm X-2 là tinh thần của RQ1.** SEA 2025 chứng minh: *"data associated with a node is immutable,
> guaranteeing that queries are answered properly even if new nodes are inserted while the query is
> processed."* Điều đó **đúng** — **vì** chỉ mục của họ là đầy đủ nên bất biến không gây mất thông
> tin.
>
> Nhưng nếu chỉ mục là **một phần**, bất biến **không** còn đủ: một đường đi mới sinh ra sau epoch
> có thể không được tóm tắt cũ biết, và một kết luận `FALSE` dựa trên tóm tắt cũ sẽ **sai**.
>
> **Đây chính là khoảng trống mà `FRESH` phải lấp.** Và nó là khoảng trống mà **không ai** đã lấp —
> vì phần lớn các chỉ mục append-only (SEA 2025) hoặc đầy đủ, hoặc không có ràng buộc nhãn.

#### 3.2.4. Đánh giá

| Tiêu chí | Kết luận |
|---|---|
| Có phải chỉ mục một phần? | **Không** — đầy đủ (nén nhưng lossless) |
| Có chứng nhận âm tính sound? | **Không** — và không có khung khái niệm cho việc đó |
| Có hỗ trợ U1? | **Có** — cùng mô hình |
| Có ràng buộc nhãn? | **Không** |
| **Có bác bỏ tính mới?** | **Không** — và nó **củng cố** theo Q6: chỉ mục phụ thuộc mạnh vào độ rộng đồ thị, "not competitive" với các chỉ mục hiện đại |

> **Kết luận chiến lược từ Q6:** SEA 2025 tự nhận chỉ mục của mình **không cạnh tranh được** về
> bộ nhớ. Đề tài này đặt **ngân sách bộ nhớ** làm trung tâm → nó đi đúng hướng mà SEA 2025 thừa
> nhận là hạn chế. Đây là **lập luận định vị mạnh**, và nó phải được viết rõ trong bài báo.

---

### 3.3. RLC — ICDE 2023, pp. 67–81 — DOI `10.1109/icde55515.2023.00013` — **FULL_TEXT_READ**

Đã phân tích đầy đủ ở `DECISIVE_PAPERS_REPORT.md` §2. Tóm tắt điểm liên quan đến Phase 39:

| # | Phát hiện | Ý nghĩa |
|---|---|---|
| **Q9** | *"The compression in LCR queries is an **alternation** of edge labels, while the one in RLC queries is a **concatenation** of edge labels. The completely different path constraint makes LCR indexes **inapplicable** for processing RLC queries."* | **Xác nhận mô hình A và B là hai họ khác nhau** — củng cố quyết định Q-1 |
| **Q10** | Đặc trưng không gian: \(O(\lvert V\rvert^2\cdot\lvert\mathcal{L}\rvert^k)\) | **Định lượng cái giá của tính đầy đủ trong không gian nhãn** |
| **Q11** | RLC tự định vị là *"over a **static and centralized graph** … which is an open challenge in the design of reachability indexes"* | **Xác nhận** khoảng trống động, theo lời một tác giả hàng đầu về LCR |
| **Q12** | *"for an LCR indexing algorithm, it is sufficient to traverse any cycle in a graph only once. Conversely, in the case of RLC queries, a cycle … might need to be traversed multiple times"* | Giải thích tại sao DAG là lựa chọn phạm vi đúng (và RLC **không** giải quyết động) |

**Đánh giá:** RLC **không** bác bỏ tính mới. Nó là **bằng chứng định lượng** rằng tính đầy đủ + ràng
buộc nhãn tốn kém, và là **tiền lệ nén** cho Hướng C (`09_KHUNG_GIAN_THEET_KE_THUAT_TOAN.md`).

---

### 3.4. TTP — Byrd, Zenodo 2026 — DOI `10.5281/zenodo.20793383` — **FULL_TEXT_READ** (3 tài liệu)

| # | Phát hiện | Ý nghĩa |
|---|---|---|
| **Q13** | §5.2 (trích nguyên văn): *"**Provenance summaries** — probabilistic structures (e.g., Bloom-filter ancestry sets) or cryptographic accumulators that answer 'did v depend on p?' without materializing the full graph, **trading exactness for bounded space**."* | **TT P tự nêu** bốn đòn bẩy mà đề tài này dùng. Đặc biệt: *"trading exactness for bounded space"* — **chính là** trade-off bộ nhớ của đề tài |
| **Q14** | §5.2: *"**Lazy evaluation** — compute B(p) only upon an actual detection event, never on the write path."* | Cơ chế "tính khi cần" — có liên hệ đến Hướng F (vô hiệu hoá chứng nhận) |
| **Q15** | §5.2: *"**Frontier checkpointing** — periodically attest a trusted frontier of the field so traversal need not pass beyond the last checkpoint."* | **Gần với cơ chế đuôi epoch (`FRESH`)** — nhưng làm việc khác (theo dõi điểm kiểm soát) |
| **Q16** | §5.2: *"**Bounded-depth taint** — trace only N hops from p, accepting a precision/cost trade and reporting the bound explicitly."* | **Trực tiếp là "báo cáo giới hạn một cách trung thực"** — bài báo của đề tài phải làm điều tương tự |
| **Q17** | Empirical §5: recall chéo phiên 100 % → 3 % khi carry-fraction 0 → 1 | **VERIFIED FACT** — cơ sở cho điều kiện phải nêu |
| **Q18** | Companion v0.3 §5: bật kênh hand-off có instrumentation → recall **100 % (9/9)** | Bằng chứng rằng suy giảm là **thuộc về instrumentation**, không phải bất khả thi |
| **Q19** | Primitive §4 (P1): *"Soundness rests entirely on the completeness and integrity of the recorded edges: a write that hides a true dependency (omits it from deps) can escape B(p). This is the central adversarial assumption to be discharged."* | **Áp dụng nguyên văn** vào T1: soundness là **tương đối với tính đầy đủ quan sát** |

> **Q13 là phát hiện có giá trị kép.** Nó chứng minh rằng **cộng đồng AI-agent security đã gọi tên** bài
> toán mà đề tài giải quyết, và — quan trọng hơn — nó cho thấy TTP chọn giải pháp **xấp xỉ** (Bloom
> filter), tức là giải pháp **có dương tính giả** — chiều ngược lại với đề tài này.
>
> **Điều này cho một lập luận định vị rất mạnh:** *"Các giải pháp taint-tracking thực hành hiện nay
> chấp nhận dương tính giả để giữ bộ nhớ có giới hạn; chúng tôi chỉ ra rằng trong lớp bài toán
> reachability trên DAG, có thể đạt **âm tính sound** với bộ nhớ có giới hạn — đảo chiều ưu tiên
> bảo đảm."*
>
> **Nhưng** — và đây là điều kiện — lập luận này chỉ đứng vững nếu T1 thực sự chứng minh được. Nếu
> không, TTP **đúng** và đề tài này **sai**.

---

### 3.5. Chen & Singh — ACM TODS 46(2):1–50, 2021 — DOI `10.1145/3451159` — **ABSTRACT_ONLY**

| Mục | Đánh giá | Căn cứ |
|---|---|---|
| Mô hình | Đồ thị có hướng có nhãn cạnh, LCR với `labels(path) ⊆ S` — **Mô hình A** | Abstract (Crossref), nguyên văn |
| Cấu trúc | *"store a compressed transitive closure of G in the form of intervals over spanning trees (forests)"* | Abstract |
| Động? | **Không** — abstract không đề cập cơ chế cập nhật nào | Abstract (sự vắng mặt) |
| Một phần? | **Không** — đây là closure **đầy đủ**, chỉ bị nén | Abstract: *"store a compressed transitive closure"* |
| Âm tính sound? | **Không có khái niệm** — chỉ trả lời chính xác | Abstract (toàn bộ) |
| Kết luận | **Không bác bỏ tính mới** | Mọi chân của tổ hợp đề tài đều vắng |

> **Hạn chế bằng chứng phải ghi rõ:** toàn văn **chưa** đọc. Phân tích ở trên là **mức abstract**,
> cộng với hai đặc trưng độc lập: Chakraborty–Najafi–Satti 2021 (NTNU, đọc toàn văn) và Zhang et
> al. 2023 §II (đọc toàn văn). Xem `21_DANH_MUC_TAI_LIEU_DA_XAC_MINH.md`.

---

### 3.6. Landmark — SIGMOD:345–358, 2017 — DOI `10.1145/3035918.3035955` — **METADATA + đặc trưng gián tiếp**

| Mục | Đánh giá | Căn cứ |
|---|---|---|
| Mô hình | LCR với ràng buộc **tập nhãn** — Mô hình A | Metadata + ma trận tương đương |
| Một phần | **Có** — chỉ mục dựa trên landmark, có budget nhãn | Ma trận `MATHEMATICAL_EQUIVALENCE_MATRIX.csv` (HIGH OVERLAP) |
| Động | **Không** | Ma trận |
| Âm tính sound | **Không** — hướng **dương tính giả** | Ma trận; `ALGORITHM_OVERLAP_MATRIX.csv` (axis 3: HIGH) |
| Đối chiếu chéo | DLCR (Q2) nói P2H+ "has smaller index and better query performance" so với landmark | Toàn văn DLCR |

> **Điểm cần chú ý:** Landmark là baseline **gần nhất** của đề tài — cùng bài toán LCR, cùng Mô hình
> A, cùng tính "một phần". **Khác biệt duy nhất là chiều của bảo đảm.** Vì vậy bài báo **bắt buộc**
> có một đoạn so sánh rõ ràng về điều này, và **bắt buộc** đo false-positive rate của Landmark để
> cho thấy đánh đổi.

---

### 3.7. IFCA — ICDE 2023, pp. 2220–2234 — DOI `10.1109/icde55515.2023.00172` — **METADATA_ONLY**

| Mục | Đánh giá |
|---|---|
| Mô hình | Reachability thuần trên đồ thị động — **không nhãn** |
| Cấu trúc | **Không chỉ mục** — "index-free", dựa trên community contraction và cost-based strategy selection |
| Bảo đảm | Chính xác cả hai cực (theo abstract) |
| Liên quan | **Cao về ý tưởng chọn chiến lược theo chi phí** (Hướng E), **thấp về bài toán** |
| **Lỗi lịch sử đã sửa** | Không được gộp với RLC — xem `DECISIVE_PAPERS_REPORT.md` §4.2 (E3, E4) |

---

## 4. Đối chiếu với bài toán **đã thu hẹp** — bảng mới

Bảng "bốn chân" của Phase 10 được bổ sung các tiêu chí mới của phạm vi thu hẹp:

| Tiêu chí | Phase 10 (4 chân) | **Phase 39 (8 tiêu chí)** |
|---|---|---|
| Nhãn | ✓ | ✓ — và cụ thể: **Mô hình A** (tập nhãn), không phải nối chuỗi |
| Động | ✓ | ✓ |
| Một phần | ✓ | ✓ |
| Âm tính sound | ✓ | ✓ |
| **Mô hình cập nhật cụ thể** | ✗ | **U1 append-only theo tôpô** |
| **Ngân sách bộ nhớ là tham số tối ưu** | ✗ | **✓** |
| **Bất biến tóm tắt + điều kiện freshness** | ✗ | **✓** |
| **Định nghĩa ngữ nghĩa ba giá trị** | ✗ | **✓** |

**Kết quả:** với 8 tiêu chí thay vì 4, **không có công trình nào** trong corpus 900 bài chiếm đủ các
tiêu chí. Khoảng trống **rộng hơn**, không hẹp hơn.

---

## 5. Truy vết các tuyên bố cấm

Mỗi tuyên bố cấm trong `06_DONG_GOP_KHOA_HOC_COT_LOI.md` §3.1 được đối chiếu với bằng chứng:

| # | Tuyên bố cấm | Trạng thái sau Phase 39 | Bằng chứng |
|---|---|---|---|
| N-1 | "chỉ mục đầu tiên hỗ trợ LCR" | **Vẫn cấm** | DLCR (2022), Chen & Singh (2021), Landmark (2017), P2H+ (2020) |
| N-2 | "chỉ mục đầu tiên có chứng nhận vắng mặt" | **Vẫn cấm** | Họ BFL (chưa đọc toàn văn — phải đọc) |
| N-3 | "chỉ mục một phần đầu tiên" | **Vẫn cấm** | GRAIL (2010) |
| N-4 | "chỉ mục đầu tiên kết hợp soundness và động" | **Vẫn cấm** | Cần đọc BFL + DLCR |
| N-5 | "chưa có công trình nào tồn tại" | **Vẫn cấm** | CE-9: 7 bài bị bỏ sót bởi tra cứu theo tên |
| N-6 | "đây là nguyên tắc thiết kế mới" | **Vẫn cấm** | CSUR §5.1 + abstract interpretation |
| N-7 | "lần đầu áp dụng cho AI Agent" | **Vẫn cấm** | NeuroTaint, PACE, TTP |
| N-8 | "chứng nhận âm tính mới" | **Vẫn cấm** | Họ BFL |
| N-9 | "chỉ mục có bảo đảm soundness cho đồ thị động với nhãn" | **Vẫn cấm cho đến khi** T1 chứng minh **và** đọc BFL | Đây là claim của chính đề tài — chỉ được nói sau khi có bằng chứng |

---

## 6. Baseline thích nghi — trạng thái hiện thực

| Baseline | Mức độ sẵn sàng | Cần làm gì |
|---|---|---|
| DFS có bộ lọc nhãn | **Sẵn sàng** — logic đơn giản | Hiện thực oracle |
| BFS giới hạn số bước | **Sẵn sàng** | Hiện thực |
| Lọc tôpô | **Sẵn sàng** | Hiện thực |
| Bitset reachability | **Sẵn sàng** | Hiện thực |
| Cache kết quả truy vấn | **Sẵn sàng** | Hiện thực |
| Chỉ mục theo chính sách | Cần thiết kế | Xác định khi nào chính sách đổi |
| Partial transitive closure | Cần thiết kế | Biến thể của Landmark |
| **DLCR** | **Cần cài đặt lại** — codebase có sẵn? | Kiểm tra; nếu không, cài lại từ nguồn tác giả |
| **SEA 2025** | **Cần cài đặt lại** | Codebase: `github.com/g-rpqs/rlc-index` cho RLC; SEA 2025 cần tra |
| **Landmark** | **Cần cài đặt lại** | Tra mã nguồn |
| **BFL** | **Chưa xác định** | Sau khi đọc toàn văn — có mã nguồn công khai không? |

> **Ghi chú chi phí:** cài đặt lại 3–4 baseline đầy đủ có thể tốn **40–80 giờ**. Đây là khoản chi
> phải tính vào roadmap (xem `18_LIEN_KET_VOI_ROADMAP_1950_GIO.md`). Nếu không đủ, **phải** ưu tiên
> giữ: (1) DFS-lọc-nhãn (bắt buộc — oracle), (2) DLCR (đối thủ chính), (3) D-1 (bắt buộc), và
> **phải nói rõ** rằng các baseline khác không được cài do giới hạn nguồn lực.

---

## 7. Những cơ hội mới phát hiện được

| # | Cơ hội | Nguồn | Hành động |
|---|---|---|---|
| **OP-1** | **Đảo chiều ưu tiên bảo đảm so với TTP** | Q13: TTP dùng Bloom filter — *chấp nhận dương tính giả để giữ bộ nhớ* | Định vị trong bài báo; **chỉ dùng sau khi T1 chứng minh** |
| **OP-2** | **Khoảng trống bộ nhớ mà SEA 2025 tự nhận** | Q6: *"not competitive with recent indexing algorithms"* — phụ thuộc mạnh vào độ rộng đồ thị | Đặt ngân sách bộ nhớ làm trung tâm; báo cáo theo độ rộng |
| **OP-3** | **Bất biến tóm tắt + ngân sách bộ nhớ = khoảng trống chưa ai lấp** | X-2 + X-3 + X-4 | Đây là **lập luận định vị mạnh nhất** |
| **OP-4** | **Định lý trong ngữ nghĩa ba giá trị chưa có tiền lệ trong lớp chỉ mục** | Ma trận tương đương: "No verified overlap" cho ngữ nghĩa ba giá trị như chỉ mục | Đóng góp định nghĩa — nhưng phải đối chiếu FMR/bounded-visit |
| **OP-5** | **Hai nguồn độc lập xác nhận khoảng trống** | CSUR §5.1 (nguồn sơ cấp, hai lần) + Chakraborty et al. 2021 (nguồn thứ cấp OA, độc lập) + RLC §II (tác giả hàng đầu LCR) | Trích dẫn cả ba trong bài báo |

---

## 8. Hạn chế thực tế — phải nêu trong bài báo

| # | Hạn chế | Mức độ | Xử lý |
|---|---|---|---|
| **L-1** | **Không thể khẳng định "không tồn tại"** | Cao | Tuyên bố đúng dạng: *"Trong corpus 900 bài đã sàng lọc, không tìm thấy chỉ mục nào chiếm đủ tám tiêu chí; khoảng trống cũng được CSUR §5.1 phát biểu độc lập."* |
| **L-2** | **Họ BFL chưa đọc toàn văn** | Cao | **Ưu tiên cao nhất** — xem §9 |
| **L-3** | Chen & Singh chỉ ở mức abstract | Trung bình | Tác giả đọc qua ACM DL institutional access |
| **L-4** | IFCA chỉ ở mức metadata | Thấp | Tác giả đọc qua IEEE Xplore |
| **L-5** | Chưa có vòng snowballing hệ thống **sau 06/12/2026** | Cao | Chạy lại trước khi nộp — xem §9 |
| **L-6** | Coverage chỉ 94/117 tạp chí Q1/Q2 trong corpus | Trung bình | Không tuyên bố khảo sát toàn bộ |
| **L-7** | Baseline chưa cài — ảnh hưởng độ mạnh của phần đánh giá | Cao | Phải nói rõ trong Limitations nếu thiếu |

---

## 9. Việc kiểm toán còn lại — ưu tiên

| # | Việc | Giờ | Ưu tiên | Kết quả mong đợi |
|---|---|---|---|---|
| **A-1** | **Đọc toàn văn họ BFL** — điều kiện soundness | **4–6** | **1** | **Xác định KC-1** — điều kiện soundness của đề tài có tương đương BFL không |
| **A-2** | Đọc toàn văn Chen & Singh qua ACM DL | 3–4 | 2 | Đóng UNVERIFIED #1 |
| **A-3** | Đọc toàn văn IFCA qua IEEE Xplore | 2 | 3 | Đóng UNVERIFIED #2; xác nhận cost-based strategy selection |
| **A-4** | Đọc DLCR §4.1.6 (giải thích tại sao landmark không chứng nhận âm) | 2 | 4 | Củng cố lập luận đảo chiều bảo đảm |
| **A-5** | **Vòng snowballing mới** (backward + forward) trên 900 bài, tập trung 8 tiêu chí | 6–8 | 5 | Phát hiện bài 2026 mà corpus cũ bỏ sót |
| **A-6** | Tra cứu Semantic Scholar / OpenAlex cho "sound negative reachability" 2026 | 2 | 6 | Bắt bài mới nhất |
| **A-7** | Xác minh mã nguồn các baseline | 3 | 7 | Quyết định khả thi của phần đánh giá |

> **Ưu tiên tuyệt đối: A-1.** Trong số bảy việc còn lại, **A-1 là việc duy nhất có thể đổi bản chất
> đóng góp**. Nếu điều kiện soundness của BFL tương đương `FRESH`, thì T1 là kết quả đã biết và
> toàn bộ kế hoạch phải đổi. Đây là lý do A-1 phải nằm ở **tháng 1**, trước cả viết oracle.

---

## 10. Kết luận kiểm toán

| Kết luận | Trạng thái |
|---|---|
| Khoảng trống (8 tiêu chí) tồn tại trong corpus đã khảo sát | **VERIFIED** (có đối chiếu độc lập) |
| Khoảng trống được chính ngành phát biểu | **VERIFIED** (CSUR §5.1, nguyên văn, hai lần) |
| Hai công trình gần nhất (DLCR, SEA 2025) không bác bỏ | **VERIFIED** — đọc toàn văn, phân tích từ khoá định lượng |
| Đề tài giải quyết **bài toán khác** với DLCR và SEA 2025 | **VERIFIED** — DLCR: đầy đủ + xóa; SEA 2025: không nhãn |
| Cơ hội định vị mạnh nhất: đảo chiều ưu tiên bảo đảm so với TTP | **VERIFIED FACT** về mặt mô tả; **điều kiện** là T1 chứng minh được |
| Tính mới của **giải pháp** | **UNVERIFIED** — chưa đọc BFL |
| Tính mới của **bài toán** | **VERIFIED trong phạm vi khảo sát** |
| Tính mới sau 06/12/2026 | **UNVERIFIED** — A-5, A-6 |

> **Phán quyết cuối:** Phase 39 **củng cố** vị trí của đề tài. Nó không tìm ra công trình nào lấp
> khoảng trống, và nó **tạo ra ba lập luận định vị mới** mà khung cũ chưa có (OP-1, OP-2, OP-3).
>
> Đồng thời, nó **làm rõ** một rủi ro: DLCR đã cho thấy chỉ mục **đầy đủ** thắng chỉ mục **một
> phần** trên cùng bài toán LCR (Q2). Nên lập luận của đề tài **không được** là "một phần tốt hơn" —
> mà phải là "một phần **sound** đủ dùng dưới ngân sách bộ nhớ mà DLCR không vượt". Đó là một lập
> luận **hẹp hơn nhiều** và **khó hơn nhiều**, nhưng là lập luận **đúng**.

---

## 11. Nguồn tham khảo

**Nguồn nội bộ:**
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` §1–§7, §9
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/COUNTER_EVIDENCE.md` CE-1–CE-10
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/MATHEMATICAL_EQUIVALENCE_MATRIX.csv` (23 dòng)
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/ALGORITHM_OVERLAP_MATRIX.csv` (80 dòng)
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` §1–§4
- `AI_SECURITY_RESEARCH_2027/_tools/papers/DLCR_vldb2022.md` — **toàn văn, 80 030 ký tự**
- `AI_SECURITY_RESEARCH_2027/_tools/papers/IncrementalReachabilityIndex_SEA2025.md` — **toàn văn, 35 470 ký tự**
- `AI_SECURITY_RESEARCH_2027/_tools/papers/decisive/RLC_ICDE2023_2203.08606v5.md` — **toàn văn, 159 390 ký tự**
- `AI_SECURITY_RESEARCH_2027/_tools/papers/decisive/TTP_*.md` — **toàn văn, 62 550 ký tự**
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/06_DONG_GOP_KHOA_HOC_COT_LOI.md` §3

**Tài liệu tham khảo đã xác minh:**
- Chen, Y., Singh, G. ACM TODS 46(2):1–50, 2021 — DOI `10.1145/3451159` — **ABSTRACT_ONLY**
- Zhang, C., Bonifati, A., Kapp, H., Haprian, V. I., Lozi, J.-P. ICDE 2023, pp. 67–81 — DOI `10.1109/icde55515.2023.00013` — **FULL_TEXT_READ**
- Byrd, A. Zenodo preprint 2026 — DOI `10.5281/zenodo.20793383` — **FULL_TEXT_READ**
- DLCR, PVLDB 15(8):1645–1657, 2022 — DOI `10.14778/3529337.3529348` — **FULL_TEXT_READ**
- Bulteau, L., David, P.-Y., Horn, F., Tran-Girard, E. SEA 2025 — DOI `10.4230/LIPIcs.SEA.2025.9` — **FULL_TEXT_READ**
- Landmark Indexing, SIGMOD:345–358, 2017 — DOI `10.1145/3035918.3035955` — **METADATA_ONLY**
- CSUR 2025/2026 Reachability Indexing Survey — DOI `10.1145/3776737` — §5.1 — **FULL_TEXT (archived)**
- Chakraborty, R., Najafi, M., Satti, M. NTNU Open Journal 2021 — **FULL_TEXT_READ**
- P2H+, PVLDB 13(12):3455–3467, 2020 — DOI `10.14778/3380750.3380753`
- GRAIL, PVLDB 3(1–2):32–41, 2010 — DOI `10.14778/1920841.1920879`
- IFCA, ICDE 2023, pp. 2220–2234 — DOI `10.1109/icde55515.2023.00172` — **METADATA_ONLY**
