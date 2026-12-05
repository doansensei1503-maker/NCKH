# KHÔNG GIAN THIẾT KẾ THUẬT TOÁN — Phase 40

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức, mã định danh giữ nguyên tiếng Anh.
>
> ## ⚠ KHÔNG THUẬT TOÁN CUỐI CÙNG
>
> Tài liệu này **không** chọn thuật toán cuối cùng. Nó dựng **không gian nghiên cứu**: các hướng
> ứng viên, điều kiện soundness mỗi hướng phải đạt, và một **Decision Matrix** để tác giả tự quyết
> định **sau khi** hoàn thành kiến thức nền tảng.
>
> **Không có bằng chứng nào ở thời điểm hiện tại** để bất kỳ hướng nào thắng. Bất kỳ tuyên bố
> "hướng X là tốt nhất" ở đây sẽ là **UNVERIFIED CLAIM**.

---

## 0. Nguyên tắc thiết kế chung

Năm ràng buộc áp dụng cho **mọi** hướng ứng viên:

| # | Ràng buộc | Nguồn |
|---|---|---|
| **R-1** | Tóm tắt phải là **siêu xấp xỉ** (bổ đề P2/P4) — nếu không, `FALSE` không chứng nhận được gì | `07_KHUNG_DINH_LY_VA_BO_DE.md` P2, P4 |
| **R-2** | Phải hỗ trợ **cập nhật U1** (vertex-append tôpô) với tính bất biến tóm tắt, hoặc nêu rõ cách phá vỡ tính bất biến | `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` §1.2 |
| **R-3** | Phải tích hợp được với một vị từ **`FRESH`** có chi phí nêu rõ | `04_CAU_HOI_NGHIEN_CUU.md` §1.4 |
| **R-4** | Kích thước bộ nhớ phải **đo được theo quy ước kế toán** ở `08_MO_HINH_TOI_UU_HOA.md` §1.3 | `08_...` §1.3 |
| **R-5** | Phải có **một tham số cấu hình \(\theta\) đơn điệu** để dựng đường biên | `08_...` §6 |

---

## 1. Hướng ứng viên — sáu hướng

### 1.1. HƯỚNG A — Exact partial summaries (tóm tắt một phần chính xác)

#### Nguyên lý

Lưu tóm tắt **chính xác** (không phải siêu xấp xỉ) cho một **tập con** các đỉnh được chọn — ví dụ
các đỉnh nguồn có tần suất truy vấn cao, hoặc các đỉnh ở vị trí đặc biệt trong thứ tự tôpô. Với
các đỉnh còn lại, không lưu gì; khi truy vấn chạm vào chúng, dùng cơ chế dự phòng.

**Cấu trúc cụ thể (minh hoạ):** với mỗi đỉnh nguồn \(s \in S_{\text{src}}\), lưu một tập các cặp
\((t, \Lambda(\pi))\) với \(\Lambda(\pi)\) là tập nhãn của một đường đi thỏa từ \(s\) tới \(t\), đã chuẩn
hoá thành antichain.

> **Đính chính Phase 51 (vòng 3).** Hướng A vốn chỉ nêu **một** antichain cho mỗi nguồn. Theo
> `07_...` D-4 và `03_...` §1.5, chỉ cần lưu **một** antichain **tối thiểu**
> \(S[v]=\operatorname{amin}(\mathcal{F}[v])\), dùng cho **cả hai** chiều: trả `TRUE` khi
> \(\exists\,x\in S[s]\) với \(x\subseteq S\), chứng nhận `FALSE` khi không có phần tử nào
> \(\subseteq S\). Vì vậy chi phí bộ nhớ **không** phải nhân đôi cho phần antichain.
> (Tóm tắt **tối đa** thì **không** dùng được cho phép dương tính — xem `SEMANTIC_CONSISTENCY_AUDIT.md` §4.)

#### Tiền lệ khoa học

| Công trình | Quan hệ |
|---|---|
| **Landmark** (SIGMOD 2017) | Chọn một tập đỉnh làm "landmark" và lưu tóm tắt đường đi từ chúng. **Cùng hình dạng, khác bảo đảm** (Landmark hướng dương tính giả) |
| **BFL family** | Âm tính sound cho tĩnh — nếu dùng cơ chế BFL thì có thể đạt soundness |
| **DAG Reduction** (SIGMOD 2017) | Giảm đồ thị theo quy tắc bảo toàn khả đạt |

#### Điểm có thể tạo tính mới

- Kết hợp **chọn nguồn theo ngân sách** với **bảo đảm âm tính sound** (đảo chiều bảo đảm của
  Landmark).
- Bảo đảm phụ thuộc **tập nhãn** chứ không phụ thuộc đường đi cụ thể → antichain.

#### Điều kiện soundness cần đạt

| # | Điều kiện | Ghi chú |
|---|---|---|
| A-1 | Tóm tắt phải là **siêu xấp xỉ** của tập nhãn đường đi **từ đỉnh nguồn** | Đủ cho truy vấn mà đỉnh nguồn là \(s\) |
| A-2 | Với truy vấn mà \(s \notin S_{\text{src}}\), phải **không** trả `FALSE` — hoặc phải có cơ chế chứng nhận khác | **Đây là điểm yếu cố hữu**: `FRESH` phải biết "tôi không biết gì về \(s\)" → trả `UNKNOWN` |
| A-3 | Phải trả lời `FALSE` **chỉ** khi đã thấy tất cả các đường đi thỏa qua tóm tắt chính xác | Với tóm tắt chính xác, điều này tự nhiên hơn |

#### Phản ví dụ tiềm ẩn

| # | Dạng |
|---|---|
| **CEA-1** | Truy vấn với \(s \notin S_{\text{src}}\) nhưng chỉ mục trả `FALSE` → âm tính giả |
| **CEA-2** | Tóm tắt được cập nhật **sau** khi truy vấn đã trả `FALSE` → nếu không có `FRESH`, âm tính giả |
| **CEA-3** | Tập nguồn được chọn theo tần suất truy vấn → nếu workload đánh giá khác workload thực, hiệu quả sụp → **dạng D-6** |

#### Chi phí

| Thành phần | Ước lượng | Ghi chú |
|---|---|---|
| Bộ nhớ | \(O\bigl(|S_{\text{src}}| \cdot n \cdot \sigma\bigr)\) bit | Trực tiếp từ kích thước antichain |
| Xây dựng | \(O(|S_{\text{src}}| \cdot |E|)\) | Mỗi nguồn một lần duyệt |
| Cập nhật | **Vấn đề lớn** | Chèn đỉnh mới có thể tạo đường đi mới **từ mọi nguồn** → cập nhật \(O(|S_{\text{src}}|)\) mỗi lần chèn |
| Truy vấn | \(O(\lvert S[s]\rvert)\) + chi phí `project` | Nhanh nếu tóm tắt nhỏ |
| `FRESH` | Khó: phải theo dõi đường đi mới **từ các nguồn** | **Đây là rủi ro chính của Hướng A** |

#### Khả năng triển khai

**Cao.** Đơn giản về mặt khái niệm; tương tự Landmark nhưng với nhãn.

#### Mức độ phù hợp với mô hình đã chọn

| Tiêu chí | Đánh giá |
|---|---|
| Mô hình đồ thị U1 | **Khó** — cập nhật đắt, và `FRESH` khó |
| Ràng buộc tập nhãn (Mô hình A) | **Tốt** — antichain tự nhiên |
| Ngân sách bộ nhớ | **Khó** — \(|S_{\text{src}}| \cdot n\) nhân lên nhanh (hệ số 1 — thiết kế **một** biến tối thiểu) |
| Có thể đạt âm tính sound | **Có** — với biến tóm tắt **tối thiểu** \(S[v]=\operatorname{amin}(\mathcal{F}[v])\), **và** biến này cũng cho phép dương tính. Tóm tắt **tối đa** không cho cả hai |
| Có thể đạt `FRESH` rẻ | **Khó** |

---

### 1.2. HƯỚNG B — Conservative over-approximation (siêu xấp xỉ bảo toàn)

#### Nguyên lý

Lưu tóm tắt là **siêu xấp xỉ** của tập nhãn: \(S[v] \supseteq \Lambda(\pi)\) cho mọi đường đi \(\pi\) từ
\(v\). Khi truy vấn, nếu tập nhãn mà truy vấn cần **không** nằm trong \(S[v]\), thì **chắc chắn**
không có đường đi thỏa → có thể trả `FALSE`.

Đây là **nguyên tắc thiết kế cốt lõi** mà khung cũ đã xác định, và nó là **ESTABLISHED PRIOR ART**
(abstract interpretation / conservative data-flow analysis) — không phải phát minh của đề tài.

#### Cấu trúc cụ thể (minh hoạ)

Mỗi đỉnh \(v\) mang **một** antichain **tối thiểu** \(S[v]=\operatorname{amin}(\mathcal{F}[v]) \subseteq 2^{\mathcal{L}}\).
Phép kiểm tra là **bao hàm ngược** \(\exists\,x\in S[s]\) với \(x\subseteq S\):
đúng → trả `TRUE`; không có phần tử nào \(\subseteq S\) → trả `FALSE` (âm tính sound).
Phép join là \(\sqcup\) trên antichain tối thiểu.

```
S[v] ← amin_normalise( ⨆_{u ∈ parents(v)} contribute(S[u], λ(u,v)) )
```

Trong đó `contribute(S[u], λ)` = \(\operatorname{amin}\{x\cup\{\lambda\}: x\in S[u]\}\) và
`⨆` là phép join trên antichain **tối thiểu**: \(\operatorname{amin}\{a\cup b : a\in A, b\in B\}\).
Toàn bộ biểu diễn dùng **một** biến duy nhất \(S[v]\) cho **cả hai** chiều.

> **Đính chính Phase 51.** Bản nháp trước đây dùng **một** antichain \(S[v]\) cho cả hai chiều. Điều đó
> **sai** về mặt toán học: \(\operatorname{amax}\) bảo toàn tính siêu xấp xỉ (dương tính) nhưng
> **không** bảo toàn âm tính sound. Phép join trên antichain tối thiểu \(\sqcup\) là một phép
> **khác** và cần được chứng minh riêng (PO52-P2).
>
> **Đính chính Phase 52 (vòng 1).** Bản nháp vòng trước của mục này vẫn còn **mã hai biến**
> (một biến "tối đa" cho dương tính, một biến "tối thiểu" cho âm tính),
> kèm hai hàm `amax_normalise` / `amin_normalise` và hai ký hiệu join \(\sqcup^{+}\) / \(\sqcup^{-}\).
> Mã đó **mâu thuẫn** với chính đoạn "Cấu trúc cụ thể" ngay phía trên
> (một biến tối thiểu) và với `07_...` D-4. Phase 52 **xoá** mã hai biến, thay bằng mã một biến
> ở trên, và **chuẩn hoá** ký hiệu join thành \(\sqcup\) (không phân biệt chiều).
>
> Lý do xoá: (i) `SEMANTIC_CONSISTENCY_AUDIT.md` §2.4 đã chứng minh **một** antichain tối thiểu
> là đủ cho **cả hai** chiều, nhờ đẳng ẫu
> \(\exists\,p\in\mathcal{F}[v],\ p\subseteq S \iff \exists\,x\in\operatorname{amin}(\mathcal{F}[v]),\ x\subseteq S\);
> (ii) giữ hai biến sẽ **nhân đôi** chi phí bộ nhớ — trái với `07_` D-4 và `03_...` §1.5;
> (iii) mã `amax_normalise` gợi ý dùng tóm tắt **tối đa**, mà tóm tắt tối đa **không** dùng được
> cho phép dương tính — xem `PHASE52_COUNTEREXAMPLES.md` CE-4.
>
> Kiểm chứng: join trên tóm tắt tối thiểu vi phạm quan hệ bao hàm ở **522/20 000** mẫu
> (vi phạm **bao hàm**, **không** phải vi phạm soundness), nhưng
> **âm tính sound vẫn được bảo toàn tuyệt đối** (**0/20 000** sai). Số liệu này được
> **xác nhận lại** ở Phase 52 với tập mẫu lớn hơn: **0/160 000** sai
> (`phase52_verify.py` PO52-P2a/b). Nói cách khác: join \(\sqcup\)
> **không** bảo toàn bao hàm, nhưng **có** bảo toàn đúng thứ mà T1 cần. Xem
> `SEMANTIC_CONSISTENCY_AUDIT.md` §2.4 và `PHASE52_PROOF_OBLIGATIONS.md` PO52-P2.

#### Tiền lệ khoa học

| Công trình | Quan hệ |
|---|---|
| **Abstract interpretation** | Nguyên tắc tổng quát — **phải trích dẫn** |
| **Conservative data-flow analysis** | Cùng |
| **BFL family** | Cơ chế âm tính sound cụ thể cho tĩnh |
| **Landmark** | Dùng over-approximation nhưng hướng dương tính giả |
| **DLCR** §4.1.6 | Giải thích tại sao âm tính sound khó |

#### Điểm có thể tạo tính mới

- **Bổ đề P2** (join bảo toàn siêu xấp xỉ) dưới ràng buộc nhãn + cập nhật tăng dần — đây là điểm
  mới, và nó là **điều kiện cần** để âm tính sound trong mô hình động.
- Sự kết hợp với `FRESH` để xử lý đường đi mới sinh ra sau epoch.

#### Điều kiện soundness cần đạt

| # | Điều kiện | Ghi chú |
|---|---|---|
| B-1 | **P2**: join bảo toàn siêu xấp xỉ | **Điều kiện quyết định** |
| B-2 | **P4**: tính bất biến theo U1, đúng tại epoch | |
| B-3 | **`FRESH`**: đường đi mới sinh ra sau \(\tau(v)\) phải được kiểm tra | **Rủi ro cao nhất** |
| B-4 | `project` phải giữ siêu xấp xỉ (P8) | |

#### Phản ví dụ tiềm ẩn

| # | Dạng |
|---|---|
| **CEB-1** | Gộp lớp nhãn làm tóm tắt **không còn siêu xấp xỉ** → "không trong tóm tắt" mất nghĩa là "không có đường đi" → đây chính là **F-02** |
| **CEB-2** | Chuẩn hoá antichain bỏ sót phần tử cần thiết |
| **CEB-3** | Đường đi mới sinh ra sau epoch, không bị `FRESH` bắt → đây là **F-01/F-03** |

#### Chi phí

| Thành phần | Ước lượng | Ghi chú |
|---|---|---|
| Bộ nhớ | \(O\bigl(\sum_v |S[v]|\bigr)\) bit; \(|S[v]| \le \binom{\sigma}{\lfloor\sigma/2\rfloor}\) (Sperner) | **Chi phí theo cấp số mũ của \(\sigma\)** — hạn chế lớn nhất |
| Xây dựng | \(O(\sum_v \deg^-(v) \cdot |S[v]|)\) | |
| Cập nhật | \(O(\deg^-(v) \cdot |S[v]|)\) mỗi lần chèn | Tuyến tính theo số cha — **đây là điểm mạnh** |
| Truy vấn | \(O(|S[s]|)\) + `project` | |
| `FRESH` | **Chi phí chính chưa biết** | Phải thiết kế |

#### Khả năng triển khai

**Trung bình–cao.** Khung cũ §11 đã có một sketch (`INDEX_INSERT`/`QUERY`). Nhưng nhánh `FALSE` đã
biết là **chưa định nghĩa** (sửa B-1/B-2) → cần hoàn thiện.

#### Mức độ phù hợp với mô hình đã chọn

| Tiêu chí | Đánh giá |
|---|---|
| Mô hình đồ thị U1 | **Tốt** — chuẩn hoá theo tôpô, tóm tắt bất biến tự nhiên |
| Ràng buộc tập nhãn | **Tốt** — antichain là cách biểu diễn tự nhiên nhất |
| Ngân sách bộ nhớ | **Trung bình** — cấp số mũ theo \(\sigma\) là vấn đề |
| Âm tính sound | **Có** — nếu P2 đúng |
| `FRESH` rẻ | **Khó** — đây là toàn bộ khó của RQ1 |

---

### 1.3. HƯỚNG C — Label-aware compressed summaries (nén nhận biết nhãn)

#### Nguyên lý

Nén tóm tắt antichain bằng một biểu diễn **nhỏ hơn** mà vẫn giữ được khả năng trả lời. Ví dụ:
- Mã hoá tập nhãn thành bitmask trên \(\sigma\) bit thay vì danh sách phần tử.
- Dùng **cấu trúc cây** (trie / segment tree trên bitmask) để tìm tập nhãn bao hàm một tập cho trước.
- Chia tầng theo **cardinality** của tập nhãn.

#### Tiền lệ khoa học

| Công trình | Quan hề |
|---|---|
| **RLC** (ICDE 2023) | Nén thông tin nhãn bằng **minimum repeat / kernel** — công trình mạnh nhất về nén sản phẩm nhãn. **Bắt buộc đọc và trích dẫn** |
| **Chen & Singh** (TODS 2021) | Nén transitive closure thành **interval trên cây kéo dài** — kỹ thuật nén khác |
| **Landmark** | Nén tóm tắt bằng budget nhãn |
| **P2H+** (PVLDB 2020) | 2-hop labeling hoàn chỉnh |

#### Điểm có thể tạo tính mới

- Nén **mà vẫn giữ tính siêu xấp xỉ** — nén bao giờ được phép làm mất phần tử (thành siêu xấp xỉ
  vẫn hợp lệ, nhưng nén thành **dưới xấp xỉ** thì mất soundness).
- Đây là điểm khác biệt rõ với RLC: RLC nén để **giữ tính đầy đủ** (không mất thông tin); ở đây
  nén để **giữ soundness với bộ nhớ nhỏ** (được mất thông tin, nhưng chỉ theo hướng an toàn).

#### Điều kiện soundness cần đạt

| # | Điều kiện | Ghi chú |
|---|---|---|
| C-1 | Phép nén phải bảo toàn **tính bao hàm**: mọi tập nhãn đường đi phải còn nằm trong tóm tắt nén | Tức nén được phép **chỉ** làm tóm tắt **lớn lên**, không được làm nhỏ đi theo nghĩa bao hàm |
| C-2 | Phải hỗ trợ truy vấn "có tập nhãn bao hàm \(P\) không" trong thời gian con | |

> **Điểm then chốt:** nén của RLC nén theo hướng **tương đương** (giữ đúng quan hệ). Nén ở đây
> nén theo hướng **siêu xấp xỉ** (chỉ giữ bao hàm). Đây là sự khác biệt cần nêu rõ — và nó là
> một phần của tính mới nếu thành công.

#### Phản ví dụ tiềm ẩn

| # | Dạng |
|---|---|
| **CEC-1** | Nén làm mất một tập nhãn cần thiết → tóm tắt không còn siêu xấp xỉ → âm tính giả |
| **CEC-2** | Nén đủ nhưng truy vấn trả `UNKNOWN` cho quá nhiều → \(\mathrm{CR}^{+}\) sụp, vô dụng |
| **CEC-3** | Cấu trúc nén làm tăng chi phí `FRESH` |

#### Chi phí

| Thành phần | Ước lượng | Ghi chú |
|---|---|---|
| Bộ nhớ | \(O\bigl(\sum_v |S[v]|\cdot \sigma\bigr)\) bit nếu dùng bitmask | So với \(O(\sum_v |S[v]| \cdot \log_2 2^\sigma)\) nếu lưu tập tường minh — **tiết kiệm lớn** |
| Xây dựng | Thêm hệ số nén | |
| Cập nhật | Thêm chi phí nén mỗi lần chèn | |
| Truy vấn | Phải giải mã / tra cứu cấu trúc cây | |
| `FRESH` | Có thể **rẻ hơn** nếu biểu diễn cho phép truy vấn theo tập nhãn | **Đây là điểm hấp dẫn nhất của Hướng C** |

#### Khả năng triển khai

**Cao.** Bitmask rất dễ hiện thực.

#### Mức độ phù hợp

| Tiêu chí | Đánh giá |
|---|---|
| Mô hình U1 | **Tốt** |
| Ràng buộc tập nhãn | **Rất tốt** — nén theo nhãn là tự nhiên |
| Ngân sách bộ nhớ | **Tốt** — đây là hướng giải quyết trực tiếp vấn đề cấp số mũ của \(\sigma\) |
| Âm tính sound | **Có** — nếu C-1 đúng |
| `FRESH` rẻ | **Có thể** — điểm mạnh tiềm năng |

---

### 1.4. HƯỚNG D — Dominance-based representations (biểu diễn theo quan hệ chi phối)

#### Nguyên lý

Dùng quan hệ **chi phối** giữa các tóm tắt: một tóm tắt \(S[v]\) **chi phối** \(S[w]\) nếu mọi tập nhãn
trong \(S[w]\) đều bị bao hàm bởi một phần tử nào đó của \(S[v]\). Khi đó, các truy vấn đến \(w\)
có thể **trả lời bằng** tóm tắt của \(v\), nên không cần lưu riêng.

Đây là **kỹ thuật cây bao phủ** (tree-cover) của GRAIL, chuyển sang ngữ nghĩa tập nhãn.

#### Tiền lệ khoa học

| Công trình | Quan hệ |
|---|---|
| **GRAIL** (PVLDB 2010) | Cây bao phủ + antichain — **tiền lệ trực tiếp và mạnh** |
| **Landmark** | Chọn landmark tương tự |
| **DAGGER** (2013) | Cập nhật cây bao phủ |

#### Điểm có thể tạo tính mới

- Chuyển quan hệ chi phối từ **cặp đỉnh** (GRAIL) sang **tập nhãn** — tức dominance trên **tập nhãn**
  chứ không chỉ trên đỉnh.
- Đây là mở rộng tự nhiên của `S[v]` (bổ đề P15: chuẩn hoá giữ \(\mathrm{CR}^{+}\)).

#### Điều kiện soundness cần đạt

| # | Điều kiện | Ghi chú |
|---|---|---|
| D-1 | Quan hệ chi phối phải **bảo toàn** trong nghĩa: nếu \(S[v]\) chi phối \(S[w]\), thì mọi truy vấn trả `FALSE` ở \(w\) cũng hợp lệ ở \(v\) | **Quan hệ phải đi theo hướng đúng** |
| D-2 | Việc loại bỏ tóm tắt bị chi phối phải không làm mất tính **siêu xấp xỉ** tại \(w\) | **Đây là điểm khó** — nếu tóm tắt bị loại bỏ thì tại \(w\) còn tóm tắt gì? |

> **D-2 là nút thắt của Hướng D.** Với GRAIL, việc bỏ nút lá khỏi cây bao phủ vẫn để lại một tóm tắt
> "xấp xỉ" tại nút đó. Ở đây, nếu tóm tắt tại \(w\) bị loại bỏ, ta cần một tóm tắt thay thế tại \(w\)
> — và nó phải vẫn là **siêu xấp xỉ**, tức phải bao hàm tất cả tập nhãn đường đi từ \(w\). Nếu tóm
> tắt của \(v\) chi phối nó, điều đó có đủ không? **Đây là một câu hỏi toán học thú vị và chưa có
> lời giải** — có thể là nội dung của một bổ đề mới.

#### Phản ví dụ tiềm ẩn

| # | Dạng |
|---|---|
| **CED-1** | Chi phối theo **sai chiều** → dùng tóm tắt bao hàm ít hơn → âm tính giả |
| **CED-2** | Loại bỏ tóm tắt \(w\) nhưng đường đi từ \(w\) có tập nhãn không được bao hàm bởi bất kỳ tóm tắt nào còn lại |
| **CED-3** | Cây bao phủ phải cập nhật khi chèn đỉnh → chi phí cập nhật cao |

#### Chi phí

| Thành phần | Ước lượng | Ghi chú |
|---|---|---|
| Bộ nhớ | \(O(n \cdot k \cdot |S[v]|)\) bit với \(k\) = số nút lá | Nhỏ hơn Hướng B nếu \(k \ll n\) |
| Xây dựng | Tương đối đắt — cần tính cây bao phủ | |
| Cập nhật | **Đắt** — cây bao phủ phải được duy trì khi chèn | **Điểm yếu với U1** |
| Truy vấn | \(O(k \cdot |S[v]|)\) | Chậm hơn Hướng B |
| `FRESH` | Rất khó — phải theo dõi cả cây bao phủ | |

#### Khả năng triển khai

**Trung bình.** Cần hiện thực cây bao phủ — đã có tham chiếu từ GRAIL/DAGGER.

#### Mức độ phù hợp

| Tiêu chí | Đánh giá |
|---|---|
| Mô hình U1 | **Khó** — cập nhật cây bao phủ |
| Ràng buộc tập nhãn | **Trung bình** |
| Ngân sách bộ nhớ | **Tốt** — giảm số tóm tắt được lưu |
| Âm tính sound | **Có** — nếu D-2 giải được |
| `FRESH` rẻ | **Khó** |

---

### 1.5. HƯỚNG E — Budget-aware index selection (chọn chỉ mục theo ngân sách)

#### Nguyên lý

Thay vì một cấu trúc duy nhất, **chọn** cấu trúc và tham số theo ngân sách bộ nhớ \(B\) hiện có. Với
\(B\) nhỏ → cấu trúc nhẹ (bitset, lọc tôpô, DFS có bộ nhớ). Với \(B\) lớn → cấu trúc đầy đủ hơn.

Đây là hướng **thực dụng**, và nó cũng là cách để dựng **đường biên** \(\mathcal{F}(B)\) trong thực
nghiệm: quét các cấu trúc và lấy đường bao trên.

#### Tiền lệ khoa học

| Công trình | Quan hệ |
|---|---|
| **IFCA** (ICDE 2023) | **Community contraction** + **cost-based strategy selection** — rất gần về ý tưởng chọn chiến lược theo chi phí. **Bắt buộc đọc** |
| **Bulteau et al. (SEA 2025)** | Chiến lược tương tự trong bối cảnh append-only |
| **M2HL** (PVLDB 2025) | Bảo trì 2-hop labeling song song |
| **Landmark** | Tham số ngân sách nhãn |

#### Điểm có thể tạo tính mới

- **Áp dụng lựa chọn theo ngân sách trong lớp chỉ mục sound-negative** — chưa thấy trong corpus.
- Kết hợp với việc **tách bộ nhớ theo thành phần**: dùng một cấu trúc cho phần "chắc chắn thỏa" và
  một cấu trúc khác cho phần "chưa chắc".

#### Điều kiện soundness cần đạt

| # | Điều kiện | Ghi chú |
|---|---|---|
| E-1 | **Bất kỳ cấu trúc nào được chọn** đều phải sound | Nghĩa là không được chọn cấu trúc dương tính giả (Landmark) vào nhánh trả `FALSE` |
| E-2 | Việc chuyển đổi cấu trúc (khi ngân sách đổi) không được phá soundness | Nếu ngân sách là **cố định** thì không cần chuyển đổi → **giả định giúp đơn giản hoá nhiều** |

#### Phản ví dụ tiềm ẩn

| # | Dạng |
|---|---|
| **CEE-1** | Chọn cấu trúc theo workload đánh giá → dạng D-6 |
| **CEE-2** | Chuyển đổi giữa chừng → tóm tắt dang dở → âm tính giả |
| **CEE-3** | Chọn cấu trúc dương tính giả cho phần "dương" → không phải lỗi soundness, nhưng phải phân biệt rõ khi báo cáo |

#### Chi phí

| Thành phần | Ước lượng | Ghi chú |
|---|---|---|
| Bộ nhớ | Theo cấu trúc được chọn | |
| Xây dựng | Theo cấu trúc được chọn | |
| Cập nhật | Theo cấu trúc được chọn | |
| Truy vấn | Theo cấu trúc được chọn | |
| `FRESH` | Theo cấu trúc được chọn | **Mỗi cấu trúc có cách `FRESH` khác nhau** → đây là chi phí triển khai lớn |

#### Khả năng triển khai

**Cao** về mặt kỹ thuật, **cao** về mặt phạm vi — nhiều cấu trúc phải hiện thực.

#### Mức độ phù hợp

| Tiêu chí | Đánh giá |
|---|---|
| Mô hình U1 | **Tốt** (nếu ngân sách cố định) |
| Ràng buộc nhãn | Tùy cấu trúc |
| Ngân sách bộ nhớ | **Rất tốt** — đây là mục tiêu của hướng |
| Âm tính sound | **Có** — với E-1 |
| `FRESH` rẻ | Tùy cấu trúc |

> **Nhận xét quan trọng:** Hướng E **không phải** một thuật toán, mà là một **chiến lược thực
> nghiệm**. Nó là cách tự nhiên để dựng \(\mathcal{F}(B)\) và là **baseline mạnh** mà phương pháp
> chính phải vượt qua. Vì vậy nó nên được hiện thực **sớm**, dù không phải đóng góp chính.

---

### 1.6. HƯỚNG F — Incremental certificate invalidation (vô hiệu hoá chứng nhận tăng dần)

#### Nguyên lý

Thay vì **giữ** tất cả tóm tắt bất biến và kiểm tra `FRESH` mỗi lần truy vấn, theo dõi **tập các
chứng nhận đã ban** và **vô hiệu hoá** chúng khi một phép chèn có thể ảnh hưởng. Chứng nhận còn
"sống" thì dùng được; chứng nhận chết thì phải tính lại.

#### Tiền lệ khoa học

| Công trình | Quan hệ |
|---|---|
| **Incremental view maintenance** | Dòng nghiên cứu rộng hơn |
| **DLCR** (PVLDB 2022) | Cập nhật động của chỉ mục đầy đủ |
| **TTP §5.2** (Byrd 2026) | **"Lazy evaluation"**, **"provenance summaries"**, **"frontier checkpointing"** — bốn đòn bẩy được TTP **gọi tên nhưng chưa xây**. Hướng F là một trong số đó |

#### Điểm có thể tạo tính mới

- **Bổ đề P14**: cập nhật không phá tính đúng đắn của `FRESH` — vì đuôi epoch được cập nhật theo.
- Đây là **ứng viên mạnh nhất cho RQ3** vì nó trả lời trực tiếp câu hỏi "làm thế nào duy trì soundness
  khi đồ thị lớn lên".

#### Điều kiện soundness cần đạt

| # | Điều kiện | Ghi chú |
|---|---|---|
| F-1 | Mọi chứng nhận bị ảnh hưởng bởi một phép chèn phải **bị phát hiện** | Nếu bỏ sót → âm tính giả |
| F-2 | Phải phát hiện **mọi** đường đi mới thỏa, kể cả đường đi đi qua nhiều đỉnh mới | |
| F-3 | Cơ chế vô hiệu hoá phải **rẻ hơn** tính lại toàn bộ | Nếu không, Hướng F vô nghĩa |

#### Phản ví dụ tiềm ẩn

| # | Dạng |
|---|---|
| **CEF-1** | Chèn một đỉnh tạo đường đi thỏa mới từ một nguồn có chứng nhận còn sống → âm tính giả |
| **CEF-2** | Chèn nhiều đỉnh liên tiếp → chứng nhận chết theo chuỗi → chi phí vượt tính lại |
| **CEF-3** | Vô hiệu hoá quá tham → mất hết \(\mathrm{CR}^{+}\) → vô dụng |

#### Chi phí

| Thành phần | Ước lượng | Ghi chú |
|---|---|---|
| Bộ nhớ | Thêm: tập chứng nhận đang sống + log chèn | **Bộ nhớ phụ trợ \(M_A\)** — phải tính vào ngân sách |
| Xây dựng | Như cấu trúc gốc | |
| Cập nhật | **Phụ thuộc số chứng nhận** → có thể \(O(|\text{chứng nhận}|)\) mỗi lần chèn | **Đây là rủi ro lớn** |
| Truy vấn | Như cấu trúc gốc + kiểm tra sống/chết | |
| `FRESH` | **Được thay thế** bằng cơ chế vô hiệu hoá | |

#### Khả năng triển khai

**Trung bình.** Cần thiết kế điều kiện phát hiện ảnh hưởng.

#### Mức độ phù hợp

| Tiêu chí | Đánh giá |
|---|---|
| Mô hình U1 | **Tốt** — log chèn tự nhiên theo thứ tự |
| Ràng buộc nhãn | **Trung bình** |
| Ngân sách bộ nhớ | **Trung bình** — thêm bộ nhớ chứng nhận |
| Âm tính sound | **Có** — nếu F-1 đúng |
| `FRESH` | **Đây là lời giải** cho bài toán `FRESH` |

---

## 2. Decision Matrix

### 2.1. Ma trận đánh giá định tính

Thang: **++** rất tốt · **+** tốt · **0** trung bình/không rõ · **−** kém · **−−** rất kém.
Cột "Rủi ro soundness" đánh giá **mức độ khó chứng minh được tính soundness**.

| Hướng | Ràng buộc U1 | Nhãn Mô hình A | Ngân sách bộ nhớ | Âm tính sound | `FRESH` rẻ | Cập nhật U1 | Triển khai | Rủi ro soundness | **Tổng** |
|---|---|---|---|---|---|---|---|---|---|
| **A — Exact partial** | − | + | −− | ++ | −− | − | ++ | 0 | **+** |
| **B — Conservative** | ++ | ++ | 0 | + | −− | ++ | + | **−−** | **+** |
| **C — Label-aware nén** | ++ | ++ | ++ | + | + | ++ | ++ | − | **+++** |
| **D — Dominance** | −− | 0 | ++ | 0 | −− | − | 0 | − | **−** |
| **E — Budget-aware** | + | + | ++ | + | 0 | 0 | ++ | 0 | **++** |
| **F — Cert. invalidation** | ++ | 0 | 0 | + | ++ | 0 | 0 | − | **++** |

> **Đọc bảng này:** đây là đánh giá **định tính dựa trên phân tích**, **không phải kết quả thực
> nghiệm**. Cột "Tổng" là đánh giá của bộ khung, và **có thể sai**. Mục đích của bảng là **định
> hướng** tác giả, không phải chọn hộ.
>
> **Nhận xét quan trọng:** Hướng C (nén nhận biết nhãn) đứng đầu theo đánh giá này, nhưng đó là
> **UNVERIFIED CLAIM** — chưa có thí nghiệm nào xác nhận. Hướng B có điểm yếu nghiêm trọng ở `FRESH`
> (cột "−−"), và đó là **đúng vấn đề thật** mà RQ1 đang giải quyết.

### 2.2. Ma trận chiến lược — dùng khi nào

| Tình huống | Hướng nên dùng | Vì sao |
|---|---|---|
| Muốn **T1 chứng minh được sớm nhất** | **B** hoặc **C** | Bổ đề P2 đủ để chứng minh T1; C thêm lớp nén nhưng giữ được P2 |
| Muốn **T2 (ràng buộc bộ nhớ)** chứng minh được | **C** | Bitmask cho công thức kích thước rõ ràng |
| Muốn **T3 (bảo trì)** chứng minh được | **B** + **F** | B cho bất biến tóm tắt; F cho cơ chế vô hiệu hoá |
| Muốn **T4 (trade-off)** đo được | **E** + (B hoặc C) | E cung cấp đường biên qua nhiều cấu trúc |
| Muốn **\(\mathrm{CR}^{+}\) cao** | **B** hoặc **C** | A và D hy sinh \(\mathrm{CR}^{+}\) để đổi lấy bộ nhớ |
| Muốn **`FRESH` rẻ** | **C** + **F** | C cho phép truy vấn tập nhãn nhanh; F thay thế `FRESH` |
| Đang trong giai đoạn **học nền tảng** | **B** | Đơn giản nhất để hiểu |

### 2.3. Kết hợp đề xuất (không phải quyết định)

> **Đây là một gợi ý cấu trúc, không phải thuật toán được chọn.**
>
> Một cấu trúc hợp lý để **điều tra** (để tác giả tự kiểm chứng):
>
> ```
> Tóm tắt:  antichain chuẩn hoá trên 2^σ, lưu dạng bitmask     [Hướng B + C]
> Cập nhật:  join theo tôpô, tóm tắt bất biến                     [Hướng B]
> Chứng nhận: đuôi epoch + điều kiện phát hiện ảnh hưởng           [Hướng F]
> Ngân sách:  tham số θ = số phần tử tối đa mỗi tóm tắt             [Hướng E]
> ```
>
> Tuy nhiên: **đây chưa là một thuật toán**. Nó là một giả thuyết cấu trúc để bắt đầu.

---

## 3. Những câu hỏi mở của không gian thiết kế

| # | Câu hỏi | Liên quan | Trạng thái |
|---|---|---|---|
| **SD-1** | Tồn tại `FRESH` với chi phí \(O(1)\) hay \(O(\mathrm{polylog}\,n)\) không? | RQ1, tất cả hướng | **OPEN QUESTION — rủi ro lớn nhất** |
| **SD-2** | Nén theo hướng siêu xấp xỉ có cho phép truy vấn "tập nhãn bao hàm \(P\)" trong \(O(\sigma)\) không? | Hướng C | OPEN QUESTION |
| **SD-2′** | *(mới, Phase 51)* Có thể nén **đồng thời** hai biến \(S^{+}\) và \(S^{-}\) xuống một biểu diễn duy nhất mà vẫn giữ âm tính sound, mà không tăng bộ nhớ so với việc lưu hai biến riêng? | Hướng C | **ĐÃ TRẢ LỜI (Phase 51, vòng 3)** — **Có**, và còn mạnh hơn: **một** antichain tối thiểu là đủ cho **cả hai** chiều. Bổ đề tương đương: \(\exists\,p\in\mathcal{F}[v],\ p\subseteq S \iff \exists\,x\in\operatorname{amin}(\mathcal{F}[v]),\ x\subseteq S\). Xem `07_` D-4 |
| **SD-3** | Quan hệ chi phối trên tập nhãn có bảo đảm D-2 (thay thế tóm tắt bị loại bỏ) không? | Hướng D | OPEN QUESTION — có thể là một bổ đề thú vị |
| **SD-4** | Điều kiện phát hiện ảnh hưởng F-1 có rẻ hơn tính lại không? | Hướng F | OPEN QUESTION |
| **SD-5** | Có thể dùng **chính sách** làm tham số cấu hình thay vì kích thước antichain? | Hướng E | OPEN QUESTION — thú vị vì chính sách thay đổi ít |
| **SD-6** | Đối tượng chứng nhận tự kiểm tra có thể được dựng mà vẫn nằm trong ngân sách không? | `03_...` §5 | OPEN QUESTION (SC-4) |

---

## 4. Thứ tự triển khai đề xuất

> **Đây là thứ tự thực hiện, không phải lộ trình 15 tháng.** Lộ trình ở
> `18_LIEN_KET_VOI_ROADMAP_1950_GIO.md`.

| Bước | Việc | Mục đích | Điều kiện dừng |
|---|---|---|---|
| **1** | Đọc BFL + SEA 2025 | Kiểm tra KC-1, đối chiếu T3 | — |
| **2** | Viết **oracle** (DFS lọc nhãn) + **harness** vi phạm | Đo đúng, không đo sai | Oracle 2 hiện thực cho cùng kết quả |
| **3** | Hiện thực **Hướng B tối thiểu** (antichain, join, tôpô) | Có thứ gì đó để kiểm chứng | Harness phát hiện F-02 nếu có |
| **4** | Chứng minh **P2** — hoặc tìm phản ví dụ | **Quyết định T1** | P2 đúng hoặc có phản ví dụ |
| **5** | Chứng minh **P5** (`FRESH`) — hoặc tìm phản ví dụ | **Quyết định RQ1** | |
| **6** | Bổ sung **Hướng C** (bitmask/nén) | Giảm chi phí bộ nhớ | |
| **7** | Thêm **Hướng F** (vô hiệu hoá chứng nhận) | Giải quyết `FRESH` + RQ3 | |
| **8** | Hiện thực **Hướng E** (nhiều cấu trúc) | Dựng đường biên \(\mathcal{F}(B)\) | |
| **9** | Chứng minh T2, T3, T4 (nếu còn thời gian) | Lý thuyết | |

> **Bước 4 là điểm quyết định.** Nếu P2 sai, toàn bộ phần còn lại phải đổi hướng — và đó là lý do
> nó phải đến sớm.

---

## 5. Những gì tài liệu này **không** làm

- **Không** chọn thuật toán cuối cùng.
- **Không** xác nhận bất kỳ hàng nào của Decision Matrix bằng thực nghiệm.
- **Không** viết mã.
- **Không** khẳng định Hướng C là tốt nhất — đó là **UNVERIFIED CLAIM**.
- **Không** viết chứng minh cho bổ đề nào.

---

## 6. Nguồn tham khảo

**Nguồn nội bộ:**
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` §9.4, §11 (sửa B-1, B-2)
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/COUNTER_EVIDENCE.md` CE-4
- `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/ALGORITHM_REVIEW.md` §2.1, §2.3, §3
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/04_CAU_HOI_NGHIEN_CUU.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/07_KHUNG_DINH_LY_VA_BO_DE.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/08_MO_HINH_TOI_UU_HOA.md`

**Tài liệu tham khảo đã xác minh:**
- GRAIL, PVLDB 3(1–2):32–41, 2010 — DOI `10.14778/1920841.1920879`
- Landmark Indexing, SIGMOD:345–358, 2017 — DOI `10.1145/3035918.3035955`
- DLCR, PVLDB 15(8):1645–1657, 2022 — DOI `10.14778/3529337.3529348`
- Zhang et al., ICDE 2023, pp. 67–81 — DOI `10.1109/icde55515.2023.00013` — **FULL_TEXT_READ** (minimum repeat / kernel compression — tiền lệ trực tiếp cho Hướng C)
- Chen & Singh, ACM TODS 46(2):1–50, 2021 — DOI `10.1145/3451159` — **ABSTRACT_ONLY** (interval compression — tiền lệ cho Hướng C)
- IFCA, ICDE 2023, pp. 2220–2234 — DOI `10.1109/icde55515.2023.00172` — **METADATA_ONLY** (cost-based strategy selection — tiền lệ cho Hướng E)
- Bulteau et al., *Incremental Reachability Index*, SEA 2025 — DOI `10.4230/LIPIcs.SEA.2025.9`
- P2H+, PVLDB 13(12):3455–3467, 2020 — DOI `10.14778/3380750.3380753`
- M2HL, PVLDB 18(7):2005–2017, 2025 — DOI `10.14778/3734839.3734840`
- Byrd, A., Zenodo preprint 2026 — DOI `10.5281/zenodo.20793383` — **FULL_TEXT_READ** (§5.2: lazy evaluation, provenance summaries, frontier checkpointing — tiền lệ cho Hướng F)
