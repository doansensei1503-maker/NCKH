# MÔ HÌNH TỐI ƯU HOÁ — Phase 38

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức, mã định danh giữ nguyên tiếng Anh.
>
> **Mục đích:** phát biểu bài toán tối ưu hoá khả năng chứng nhận dưới ngân sách bộ nhớ một cách
> chính xác đủ để **chứng minh** được điều gì, và **chặn** được các thiết kế tầm thường.

---

## 0. Vấn đề cần giải quyết

Một bài về "tối đa hoá tỉ lệ chứng nhận dưới ngân sách bộ nhớ" có ba nguy cơ:

1. **Không rõ cái gì được tính vào bộ nhớ** → kết quả không tái lập được.
2. **Không rõ chi phí nào được tính** → có thể "tối ưu" bằng cách dồn chi phí ra ngoài.
3. **Hàm mục tiêu tầm thường** → chỉ mục luôn trả `UNKNOWN` là một "điểm tối ưu" của bài toán.

Tài liệu này đóng cả ba.

---

## 1. Tách bạch bộ nhớ

### 1.1. Bốn loại bộ nhớ

| Loại | Ký hiệu | Nội dung | Tính vào \(\operatorname{mem}(I)\)? |
|---|---|---|---|
| **Bộ nhớ đồ thị** | \(M_G\) | Lưu \(V_t, E_t, \lambda_t\) | **Tùy chọn** — phải cô bố |
| **Bộ nhớ chỉ mục chính** | \(M_I\) | Cấu trúc tóm tắt | **Có** |
| **Dữ liệu phụ trợ** | \(M_A\) | Bảng ánh xạ, danh sách đuôi epoch, bảng tra cứu | **Có** |
| **Bộ nhớ làm việc** | \(M_W\) | Scratch của một truy vấn, đỉnh của stack, bộ đệm | **Có** |

### 1.2. Quy ước bắt buộc

> **Q-1 (Báo cáo).** Mọi bảng kết quả phải có **hai cột riêng**: \(M_G\) và \(M_I + M_A\), và phải
> ghi rõ \(M_W\). Không được gộp.
>
> **Q-2 (Chuẩn).** Tổng ngân sách so sánh giữa các phương pháp là \(M_{\text{total}} = M_I + M_A + M_W\).
> Nếu một phương pháp cần lưu đồ thị để truy vấn, \(M_G\) được tính vào **tương đương** cho mọi
> phương pháp — đó là điều công bằng, vì mọi phương pháp đều cần đồ thị.
>
> **Q-3 (Khai báo).** Bài báo phải có một đoạn riêng ghi: *"Trong các thí nghiệm, chúng tôi tính /
> không tính \(M_G\) vào ngân sách; lý do là …"*. Đây là loại chi tiết mà reviewer Q1 **sẽ** hỏi.

### 1.3. Đơn vị đo

**Bit**, không phải byte và không phải word — để so sánh công bằng giữa cấu trúc dùng byte (mảng
bool), word (con trỏ 64-bit) và bit.

Với cấu trúc đồng nhất:

\[
\operatorname{mem}(I) \;=\; \sum_{\text{thành phần } c} \text{bit}_{\text{logic}}(c)
\]

**Quy ước kế toán (bắt buộc, phải nêu trong bài báo):**

| Thành phần | Cách tính |
|---|---|
| Mảng `bool` kích thước \(n\) | \(n\) bit |
| Mảng `uint32` kích thước \(n\) | \(32n\) bit |
| Con trỏ kích thước \(n\) | \(64n\) bit (giả định máy 64-bit) |
| Bảng băm kích thước \(m\), tải \(\alpha\) | \(\lceil m\log_2(1/\alpha)\rceil\) bit |
| Chuỗi nhãn | \(\lceil \sigma\log_2|\mathcal{L}|\rceil\) bit |
| Danh sách (linked list) | thêm \(64\) bit con trỏ / phần tử |

> **Vì sao cần quy ước kế toán rõ ràng:** một bảng so sánh "index size" mà không quy ước là **không
> tái lập**. Có những cấu trúc dùng con trỏ 64-bit cho mỗi phần tử và những cấu trúc dùng 1 bit;
> chênh lệch là hàng trăm lần. Reviewer sẽ yêu cầu bảng này nếu bài báo có cột so sánh bộ nhớ.

---

## 2. Chi phí tính toán

### 2.1. Bốn phép đo

| Phép đo | Ký hiệu | Bao gồm |
|---|---|---|
| **Chi phí xây dựng** | \(T_{\text{build}}\) | Toàn bộ preprocessing. **Không được loại bỏ** |
| **Chi phí cập nhật** | \(T_{\text{ins}}\) | Mỗi phép chèn |
| **Chi phí truy vấn** | \(T_{\text{q}}\) | Trả lời một truy vấn, gồm cả kiểm tra `FRESH` |
| **Chi phí fallback** | \(T_{\text{fb}}\) | Quét đồ thị khi trả `UNKNOWN` |

### 2.2. Tổng chi phí — chỉ số sơ cấp

Với workload \(\mathcal{W} = (q_1, \dots, q_m)\) xen kẽ với \(n\) phép chèn:

\[
\boxed{\;\operatorname{TC}(I, \mathcal{W}) \;=\; T_{\text{build}} + \sum_{i=1}^{n} T_{\text{ins}}(v_i) + \sum_{j=1}^{m} T_{\text{q}}(q_j) + \sum_{\{j : I(q_j)=\mathsf{UNKNOWN}\}} T_{\text{fb}}(q_j)\;}
\]

**Ba điều kiện bắt buộc:**

| # | Điều kiện | Vì sao |
|---|---|---|
| **O-1** | \(T_{\text{fb}}\) **phải** được tính | Bỏ nó thì một chỉ mục trả `UNKNOWN` luôn sẽ trông như thắng |
| **O-2** | \(T_{\text{build}}\) **phải** được tính | Đây là lỗi F-05 của khung cũ |
| **O-3** | Chi phí của **tất cả** baseline phải được tính theo cùng công thức | Nếu DLCR được đo bằng \(\sum T_q\) còn APEX bằng TC thì so sánh vô nghĩa |

### 2.3. Mô hình chi phí

| Phép đo | Mô hình | Lý do |
|---|---|---|
| Truy vấn | **worst-case** | Runtime monitor không được có đuôi không kiểm soát — đây là lập luận DoS |
| Cập nhật | **amortised** với hàm tiềm năng \(\Phi\) | Dạng \(O(1)\) mỗi lần chèn gần như chắc chắn sai (sửa M-2 của khung cũ) |
| Xây dựng | worst-case | — |

### 2.4. Workload: biết trước hay trực tuyến

**Giả định:** workload trực tuyến (streaming), nhưng **tập chính sách được biết trước** hoặc thay
đổi ít.

**Vì sao đây là giả định quan trọng:** nó mở đường cho thiết kế **"chỉ mục theo chính sách"** — một
chỉ mục riêng cho mỗi chính sách, tái sử dụng giữa các truy vấn cùng chính sách. Đây là một trong
các hướng ứng viên trong `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md`, và nó chỉ khả thi dưới giả định này.

**Phải cô bố:** workload có bao nhiêu chính sách, và chính sách có đổi giữa chừng không.

---

## 3. Định nghĩa và phân biệt các tỉ lệ

Với tập truy vận \(\mathcal{Q}\) và oracle xác định sự thật:

| Ký hiệu | Tên | Định nghĩa | Ý nghĩa |
|---|---|---|---|
| \(\mathrm{CR}^{+}\) | **Tỉ lệ chứng nhận âm trên truy vấn không thỏa** | \(\dfrac{\bigl|\{Q: I(Q)=\mathsf{FALSE}\}\bigr|}{\bigl|\{Q: \neg\mathsf{True}(Q)\}\bigr|}\) | **Đại lượng tối ưu chính.** Đo thuộc tính của chỉ mục, không phụ thuộc workload |
| \(\mathrm{CR}^{-}\) | Tỉ lệ chứng nhận âm trên toàn bộ truy vấn | \(\dfrac{\bigl|\{Q: I(Q)=\mathsf{FALSE}\}\bigr|}{|\mathcal{Q}|}\) | Phụ thuộc tỉ lệ truy vấn dương của workload |
| \(\mathrm{FNR}\) | Tỉ lệ âm tính giả | \(\dfrac{\bigl|\{Q: I(Q)=\mathsf{FALSE} \wedge \mathsf{True}(Q)\}\bigr|}{|\mathcal{Q}|}\) | **Phải = 0.** Ràng buộc, không phải mục tiêu |
| \(\mathrm{UR}\) | Tỉ lệ `UNKNOWN` | \(\dfrac{\bigl|\{Q: I(Q)=\mathsf{UNKNOWN}\}\bigr|}{|\mathcal{Q}|}\) | **Cái giá** của bảo đảm soundness |
| \(\mathrm{TPR}\) | Tỉ lệ dương tính thật | \(\dfrac{\bigl|\{Q: I(Q)=\mathsf{TRUE} \wedge \mathsf{True}(Q)\}\bigr|}{\bigl|\{Q: \mathsf{True}(Q)\}\bigr|}\) | Mức độ đầy đủ một phần |

### 3.1. Vì sao \(\mathrm{CR}^{+}\) chứ không phải \(\mathrm{CR}^{-}\)

\[
\mathrm{CR}^{-} = \mathrm{CR}^{+} \times \Pr[\text{truy vấn là âm}]
\]

Yếu tố thứ hai là **đặc tính của workload**, không phải của chỉ mục. Nếu tối ưu \(\mathrm{CR}^{-}\),
thì **thay đổi workload sẽ đổi điểm tối ưu của thuật toán** — tức là tối ưu trên dữ liệu kiểm thử.
Đây chính là thiết kế tầm thường D-6.

> **Quy tắc:** \(\mathrm{CR}^{+}\) là mục tiêu. \(\mathrm{CR}^{-}\) được báo cáo như **hệ quả**, cùng
> với tỉ lệ truy vấn âm của workload.

### 3.2. Ba chỉ số phải luôn đi kèm

Bảng kết quả **không được** chỉ có \(\mathrm{CR}^{+}\). Bắt buộc có:

| Cột | Bắt buộc | Vì sao |
|---|---|---|
| \(\mathrm{CR}^{+}\) | Có | Mục tiêu |
| \(\mathrm{UR}\) | **Có** | \(\mathrm{CR}^{+}+\mathrm{UR}+\mathrm{TPR}\approx 1\) (xem chú thích) |
| \(\operatorname{TC}\) | **Có** | Chỉ số sơ cấp |

> **Chú thích về tổng:** với một truy vấn có sự thật TRUE, chỉ mục có thể trả `TRUE` hoặc `UNKNOWN`
> (không thể trả `FALSE` nếu sound). Với truy vấn có sự thật FALSE, chỉ mục trả `FALSE` hoặc
> `UNKNOWN`. Do đó:
> \[
> \mathrm{CR}^{+} + \mathrm{UR} + \mathrm{TPR}\text{(giới hạn trên tập âm)} = 1
> \]
> một cách gần đúng. Nói cách khác: **mỗi truy vấn âm đều là `FALSE` hoặc `UNKNOWN`**, và \(\mathrm{CR}^{+}\)
> đo tỉ lệ phân bố đó. Vì vậy **tối đa hóa \(\mathrm{CR}^{+}\) tương đương tối thiểu hóa \(\mathrm{UR}\)**,
> và báo cáo \(\mathrm{UR}\) là bắt buộc để tránh nhầm lẫn.

### 3.3. End-to-end speedup

\[
\mathrm{Speedup} \;=\; \frac{\operatorname{TC}(I_{\text{baseline}}, \mathcal{W})}{\operatorname{TC}(I, \mathcal{W})}
\]

**Bắt buộc** báo cáo **cùng** một workload cho cả hai. Và phải nêu rõ baseline nào — vì "nhanh hơn
DLCR" và "nhanh hơn DFS" là hai tuyên bố rất khác nhau.

---

## 4. Bài toán tối ưu hoá — phát biểu

> **PROB-OPT.** Cho một lớp đồ thị \(\mathcal{G}_{\sigma,\mathscr{P}}\), một họ chính sách \(\mathscr{P}\),
> một workload \(\mathcal{W}\) đã cô bố, và ngân sách bộ nhớ \(B\) (bit), tìm một chỉ mục \(I\)
> thỏa:
> 1. **Soundness:** \(\operatorname{FNR}(I) = 0\) (ràng buộc cứng);
> 2. **Ngân sách:** \(M_I + M_A + M_W \le B\) (ràng buộc cứng);
> 3. **Mục tiêu:** tối đa hoá \(\mathrm{CR}^{+}(I)\);
> 4. **Báo cáo đồng thời:** \(\operatorname{TC}(I,\mathcal{W})\) nhỏ nhất trong số các chỉ mục thỏa (1)–(3).

Điểm (4) là điều kiện chống tầm thường: **tối đa hoá \(\mathrm{CR}^{+}\) không được phép đánh đổi
chi phí thực tế**.

### 4.1. Ba lớp bài toán tương đương

| Lớp | Đặc trưng | Ghi chú |
|---|---|---|
| **Cố định \(B\)** | Tối đa hoá \(\mathrm{CR}^{+}\) | Bản chính |
| **Cố định \(\mathrm{CR}^{+}\)** | Tối thiểu hoá \(B\) | **Tương đương** — đây là dạng đường biên |
| **Cố định \(\operatorname{TC}\)** | Tối đa hoá \(\mathrm{CR}^{+}\) | Ràng buộc tổng chi phí |

Cả ba cho cùng một đường biên \(\mathcal{F}(B) = \mathrm{CR}^{+}(B)\). Bài báo nên trình bày dạng thứ
hai (đường biên) vì trực quan hơn cho người đọc thiết kế hệ thống.

### 4.2. Hàm đường biên

\[
\mathcal{F}_{\mathcal{G},\mathscr{P},\mathcal{W}}(B) \;=\; \sup\Bigl\{\mathrm{CR}^{+}(I) : I \text{ sound},\; M_I + M_A + M_W \le B\Bigr\}
\]

**Ba tham số phải được nêu trong mọi phát biểu về \(\mathcal{F}\):** \(\sigma\), lớp đồ thị
\(\mathcal{G}\), họ chính sách \(\mathscr{P}\). Ngoài ra phải nêu workload \(\mathcal{W}\) nếu \(\mathcal{F}\)
phụ thuộc workload.

> **Một tuyên bố đặc trưng không nêu bốn tham số này là vô nghĩa.** Đây là lỗi phổ biến nhất trong
> các bài đặc trưng trade-off.

---

## 5. Phòng ngừa các thiết kế tầm thường

Bảng này là **yêu cầu bắt buộc** cho phần thực nghiệm.

| # | Thiết kế tầm thường | Cơ chế | Cách phát hiện | Hành động bắt buộc |
|---|---|---|---|---|
| **D-1** | Chỉ mục luôn trả `UNKNOWN` | Không lưu gì | \(\mathrm{CR}^{+}=0\), \(M\approx 0\), \(\operatorname{TC}\) chỉ bằng DFS | **Đưa vào MỌI bảng kết quả như một dòng cơ sở** |
| **D-2** | Chỉ mục trả `FALSE` sai | Dùng **nhầm biến tóm tắt** — lập luận âm tính sound trên tóm tắt **tối đa** (siêu xấp xỉ) thay vì **tối thiểu** | Vi phạm soundness | **Differential test**; \(\mathrm{FNR}\) phải = 0. Kiểm chứng Phase 51: tóm tắt tối đa vi phạm phép **dương tính** ở **1 809/3 412 (53,02 %)** mẫu; tóm tắt **tối thiểu** sai **0** ở **cả hai** chiều (dương 0/3 412, âm 0/2 224) |
| **D-3** | Ghi nhớ đáp án tập truy vấn đánh giá | Cache | Truy vấn lại trả đúng | Bằng chứng: **thứ tự xây dựng** — chỉ mục phải được xây **trước** khi workload đánh giá biết. Công bố thứ tự |
| **D-4** | Dùng bộ nhớ ngoài ngân sách | Bộ nhớ ẩn | Không công bố \(M_A\) | Công bố **mọi** thành phần §1.1 |
| **D-5** | Chi phí xây dựng/cập nhật quá lớn | Không tính | Báo cáo \(\sum T_q\) | Báo cáo **TC** đầy đủ |
| **D-6** | Tối ưu trên dữ liệu đánh giá | Chọn tham số theo kết quả | Chọn \(\theta\) trên bộ đánh giá | **Bộ tinh chỉnh tách biệt**; cô bố bộ tinh chỉnh; đo trên bộ đánh giá |
| **D-7** | Chỉ trả `TRUE`, không trả `FALSE` | Không có điều kiện chứng nhận | \(\mathrm{CR}^{+}=0\) | Như D-1 |
| **D-8** | Dựa vào "phần lớn truy vấn là âm" để không làm gì | Tương đương D-1 | — | Như D-1 |
| **D-9** | **Đếm `UNKNOWN` là "trả lời"** | Bỏ \(T_{\text{fb}}\) | TC thiếu fallback | Luôn tính \(T_{\text{fb}}\) |
| **D-10** | **Báo cáo \(\mathrm{CR}^{-}\) thay vì \(\mathrm{CR}^{+}\)** | Chọn đại lượng thuận lợi | Phụ thuộc workload | Báo cáo cả hai + tỉ lệ truy vấn âm |

### 5.1. Dòng D-1 trong bảng kết quả

> **Bắt buộc:** mọi bảng kết quả phải chứa dòng **D-1** (chỉ mục trả `UNKNOWN` luôn) làm mốc so
> sánh. Nếu thuật toán không vượt D-1 trên một phép đo, phải nói thẳng trong bài báo.
>
> Lý do: một bảng chỉ so sánh hai thuật toán **của chính tác giả** là không đủ — reviewer cần thấy
> rằng lợi thế đo được **không** đến từ việc cả hai đều dở.

---

## 6. Tham số cấu hình

Chỉ mục cần một tham số điều khiển để điều chỉnh mức dùng bộ nhớ. Ký hiệu \(\theta\).

| Hướng | Ý nghĩa |
|---|---|
| \(\theta \uparrow\) | Dùng nhiều bộ nhớ hơn → thường \(\mathrm{CR}^{+}\) tăng, \(T_q\) tăng |
| \(\theta \downarrow\) | Dùng ít bộ nhớ hơn → \(\mathrm{CR}^{+}\) giảm |

**Đường biên \(\mathcal{F}(B)\) được dựng bằng cách quét \(\theta\)** và đo \((\operatorname{mem}(I_\theta), \mathrm{CR}^{+}(I_\theta))\).

### 6.1. Điều kiện bắt buộc về đơn điệu

| # | Điều kiện | Lý do |
|---|---|---|
| **M-1** | \(\theta\) phải **đơn điệu** theo bộ nhớ: \(\theta_1 < \theta_2 \Rightarrow M(\theta_1) \le M(\theta_2)\) | Nếu không, đường biên sẽ "lùi" và \(\mathcal{F}\) không phải là hàm đơn điệu |
| **M-2** | \(\mathrm{CR}^{+}\) phải **đơn điệu không giảm** theo \(\theta\) | Đây là **giả thuyết H2-a**, và nếu sai thì là một phát hiện quan trọng, phải báo cáo (RB-2.2) |
| **M-3** | Phải báo cáo **mức bão hoà**: tại \(\theta^*\) nào thì \(\mathrm{CR}^{+}\) ngừng tăng | Cho biết có ích tăng bộ nhớ hay không |

### 6.2. Vì sao M-2 có thể sai

Nếu tham số \(\theta\) kiểm soát **mức chuẩn hoá antichain**, thì:
- \(\theta\) lớn → giữ nhiều phần tử hơn → tóm tắt chính xác hơn → \(\mathrm{CR}^{+}\) tăng. ✓

Nhưng nếu \(\theta\) kiểm soát **chiều sâu cây chứng nhận**, quá sâu có thể:
- tăng bộ nhớ mà không tăng khả năng chứng nhận (chi phí chết),
- hoặc làm chậm `FRESH` đến mức \(\operatorname{TC}\) tăng.

Vì vậy M-2 **phải được đo**, không giả định. Nếu đo ra độc lập với \(\theta\), bài báo phải báo cáo
hiện tượng đó — đó là một **phát hiện**, không phải một khiếm khuyết.

---

## 7. Yêu cầu báo cáo

### 7.1. Bảng kết quả chính — cột bắt buộc

| Cột | Đơn vị | Ghi chú |
|---|---|---|
| Phương pháp | — | Tên |
| \(\theta\) | — | Tham số cấu hình |
| \(M_I\) | bit | Chỉ mục chính |
| \(M_A\) | bit | Dữ liệu phụ trợ |
| \(M_G\) | bit | Đồ thị — cột riêng, **không gộp** |
| \(M_W\) | bit | Bộ nhớ làm việc |
| \(T_{\text{build}}\) | ms hoặc s | |
| \(T_{\text{ins}}\) (p50/p95/p99) | µs hoặc ms | |
| \(T_{\text{q}}\) (p50/p95/**p99**) | µs hoặc ms | **p99 bắt buộc** |
| \(T_{\text{fb}}\) | ms | |
| \(\operatorname{TC}\) | s | **Chỉ số sơ cấp** |
| \(\mathrm{CR}^{+}\) | % | Mục tiêu |
| \(\mathrm{CR}^{-}\) | % | |
| \(\mathrm{UR}\) | % | |
| \(\mathrm{FNR}\) | % | **= 0** |
| \(\mathrm{TPR}\) | % | |

### 7.2. Bốn bảng bắt buộc trong bài báo

| # | Bảng | Nội dung |
|---|---|---|
| **T-A** | **Đường biên \(\mathcal{F}(B)\)** | \(\mathrm{CR}^{+}\) theo ngân sách, ≥8 điểm, ≥3 cấu trúc, có CI |
| **T-B** | **So sánh baseline** | Mọi baseline, cùng workload, cùng ngân sách, đủ 16 cột §7.1 |
| **T-C** | **Chi phí cập nhật** | Theo thứ tự chèn (tôpô vs đối nghịch), p50/p95/p99, so sánh với **rebuild from scratch** |
| **T-D** | **Dòng D-1** | Chỉ mục trả `UNKNOWN` luôn — đưa vào T-A và T-B |

### 7.3. Báo cáo theo biến

Mọi kết quả phải báo cáo **theo**, không phải tại một điểm:

| Biến | Vì sao |
|---|---|
| **Tỉ lệ khả đạt** | Biến chi phối nhất (CSUR §5.1) |
| **Độ rộng \(w(G)\)** | Cần cho so sánh công bằng với SEA 2025 |
| **Tính chọn lọc của chính sách** | Quyết định \(\mathrm{CR}^{+}\) |
| **Kích thước bảng chữ cái nhãn \(\sigma\)** | Quyết định chi phí bộ nhớ |
| **Thứ tự chèn** | Toàn bộ vấn đề freshness nằm ở đây |
| **Tỉ lệ truy vấn âm trong workload** | Quyết định ý nghĩa của \(\mathrm{CR}^{-}\) |

---

## 8. Kiểm tra nhất quán với các tài liệu khác

| Nội dung | Nơi khác | Khớp? |
|---|---|---|
| Ngân sách bộ nhớ (bit) | `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` §3 | ✓ |
| \(\mathrm{CR}^{+}, \mathrm{CR}^{-}, \mathrm{FNR}, \mathrm{UR}, \mathrm{TPR}\) | `03_...` §6.1 | ✓ |
| D-1..D-10 | `03_...` §7 | ✓ — tài liệu này **chi tiết hoá** |
| Tổng chi phí | `03_...` §6.2 | ✓ |
| H2-a (đơn điệu theo \(\theta\)) | `04_CAU_HOI_NGHIEN_CUU.md` §2.5 | ✓ — M-2 chính là H2-a |
| RB-2.2 (đường biên không đơn điệu) | `04_...` §2.8 | ✓ |
| T2, T4 | `07_KHUNG_DINH_LY_VA_BO_DE.md` | ✓ — T4 là phát biểu lý thuyết của §4.1 |
| Điều kiện hòa vốn (thay P8) | `18_TIEU_CHI_DANH_GIA_TIEN_DO.md` | ✓ |
| Baseline thích nghi | `01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md` §5 | ✓ |

---

## 9. Những gì tài liệu này **không** làm

- **Không** chứng minh \(\mathcal{F}\) có dạng nào. T4 là **PROPOSED**.
- **Không** đo bất kỳ giá trị nào của \(\mathrm{CR}^{+}\) hay \(\operatorname{TC}\).
- **Không** chọn tham số \(\theta\) cụ thể — xem `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md`.
- **Không** xác định workload cụ thể — xem `12_PHUONG_PHAP_THUC_NGHIEM.md`.

---

## 10. Nguồn tham khảo

**Nguồn nội bộ:**
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` §9.3, §18, §20 (sửa F-05, F-7)
- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` GAP-06
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` §3, §6, §7
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/04_CAU_HOI_NGHIEN_CUU.md` §2
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/07_KHUNG_DINH_LY_VA_BO_DE.md` §4
