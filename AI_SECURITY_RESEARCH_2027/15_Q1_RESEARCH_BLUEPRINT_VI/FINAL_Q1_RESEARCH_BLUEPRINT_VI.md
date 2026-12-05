# FINAL — BỘ KHUNG NGHIÊN CỨU Q1 (SARC / APEX)

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ khoa học, tên bài báo, tên tác giả, DOI, công thức, mã định danh giữ nguyên tiếng Anh.
>
> **Trạng thái tổng thể: CONDITIONAL GO** — xem §12.

---

## 0. Tóm tắt điều hành

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Tên đề tài** | *Memory-Bounded Sound Partial Indexing for Incremental Label-Constrained Reachability on Directed Acyclic Graphs* |
| 2 | **Tên tiếng Việt** | *Nghiên cứu chỉ mục một phần với bộ nhớ giới hạn và bảo đảm tính đúng đắn cho bài toán khả đạt ràng buộc nhãn trên đồ thị có hướng không chu trình được cập nhật tăng dần* |
| 3 | **Ứng dụng** | *Runtime Information Flow Monitoring for AI Agents* — **instantiation**, không phải phần chính của tuyên bố |
| 4 | **Chiến lược** | NARROW SCOPE — DEEP THEORY — STRONG CONTRIBUTION — Q1 TARGET |
| 5 | **Ngân sách** | 1.950 giờ · 65 tuần · 30 giờ/tuần · 195 giờ dự phòng · một tác giả · bắt đầu 07/12/2026 |
| 6 | **Khoảng trống khoa học** | GAP-01 (AUTHOR_CONFIRMED) + GAP-02, GAP-03, GAP-06, GAP-07, GAP-08, GAP-09 (INFERRED) |
| 7 | **Đóng góp cốt lõi** | (C) Điều kiện chứng nhận `FRESH` có nghĩa, kiểm tra được, trên ngữ nghĩa ba giá trị với \(\mathrm{FNR}=0\) |
| 8 | **Đóng góp hỗ trợ** | (F) Đặc trưng biên bộ nhớ–khả năng chứng nhận \(\mathcal{F}(B)\) |
| 9 | **Điều kiện sống còn** | G2 — đọc toàn văn bốn bài quyết định trước 23/01/2027 |
| 10 | **Nhánh dự phòng** | D-B (thuần đồ thị) · D-C (đặc trưng, kết quả âm có giá trị) · D-D (công cụ, **vô điều kiện**) |

---

## 1. Những gì tài liệu này **không** làm

| # | Không làm | Vì sao |
|---|---|---|
| 1 | Không chứng minh T1–T4 | Chứng minh là **việc của tác giả** |
| 2 | Không phát minh thuật toán cuối cùng | `09_...` §5 ghi rõ: chỉ chọn khi có bằng chứng |
| 3 | Không chạy thực nghiệm | Master Prompt §1, Phase 49 |
| 4 | Không tạo số liệu hoặc biểu đồ giả | R-I-04 |
| 5 | Không tuyên bố đề tài chắc chắn có tính mới | R-S-03, K1/K6 chưa kết luận |
| 6 | Không tuyên bố chắc chắn công bố Q1 | Không thể cam kết |
| 7 | Không viết bài báo hoàn chỉnh | Việc của tác giả |

---

## 2. Bài toán toán học trung tâm

### 2.1. Phát biểu tóm tắt

> Cho một đồ thị có hướng không chu trình \(G = (V, E, \lambda)\) với hàm gán nhãn \(\lambda : E \to L\), một tập chính sách nhãn \(\mathcal{P}\) (họ **Conjunctive** là họ chính), một ngân sách bộ nhớ \(B\) (tính bằng **bit**), và một chuỗi thao tác cập nhật theo mô hình **U1** (chèn đỉnh mới kèm cạnh vào, theo thứ tự tôpô) hoặc **U2** (chèn cạnh giữa đỉnh đã tồn tại, vẫn bảo toàn DAG): xây dựng một chỉ mục một phần \(I\) sao cho
>
> 1. **Soundness**: \(I(q) = \text{FALSE} \implies\) **không** tồn tại đường đi thỏa mãn ràng buộc nhãn của truy vấn \(q = (s, t, P)\);
> 2. **Tính đúng đắn tăng dần**: tính đúng đắn được bảo toàn sau mỗi cập nhật;
> 3. **Ngân sách**: \(\operatorname{mem}(I) \le B\) theo quy ước kế toán công khai;
> 4. **Hiệu quả**: truy vấn và cập nhật có chi phí định lượng được.

### 2.2. Ngữ nghĩa ba giá trị

| Giá trị | Ý nghĩa |
|---|---|
| **TRUE** | Tồn tại đường đi thỏa — kèm **đường đi làm chứng cứ** |
| **FALSE** | **Chứng nhận** không tồn tại — kèm **đối tượng chứng nhận** |
| **UNKNOWN** | Chưa biết — **không** phải "có thể có", cũng không phải "không có" |

> **Điểm mấu chốt:** \(\mathrm{FNR} = 0\) là **điều kiện tiên quyết**, không phải một metric trong
> số nhiều. Một âm tính giả làm mất hiệu lực của **mọi** metric khác.

### 2.3. Mô hình nhãn — Mô hình A (chính thức)

| # | Mô hình | Định nghĩa | Trạng thái |
|---|---|---|---|
| 1 | **Model A** | Mọi nhãn trên đường đi phải thuộc tập nhãn được phép: \(\Lambda(\pi) \subseteq S\) | ✅ **CHÍNH THỨC** |
| 2 | **Model B** | Đường đi phải chứa đủ tập nhãn bắt buộc: \(P \subseteq \Lambda(\pi)\) | ❌ **NGOÀI PHẠM VI** |

> **Mâu thuẫn C-1 đã được giải quyết:** hai mô hình **không** tương đương — kiểm chứng trên
> 20 000 bộ ngẫu nhiên cho thấy chúng trả lời **khác nhau** ở 12 397 trường hợp. Model B yêu cầu
> theo dõi *tập* nhãn đã đi qua — khó hơn nhiều. Xem `02_...`, `03_...` và
> `SEMANTIC_CONSISTENCY_AUDIT.md`.

> **⚠ Đính chính Phase 51 — lý do chọn Mô hình A đã được xác lập lại, và kèm theo một điều kiện.**
>
> **(i) Lý do cũ đã bị gỡ.** Bản nháp trước đây nêu: *"Mô hình A là mô hình **duy nhất** mà cơ
> chế antichain hoạt động"*. Điều này **sai**: Mô hình B **cũng** biểu diễn được bằng antichain,
> theo chiều **tối thiểu** (kiểm chứng: 0/5000 sai cho cả dương tính lẫn âm tính). Tuyên bố
> *"Model B không dùng được antichain"* là **REFUTED CLAIM**.
>
> **(ii) Lý do mới — có bằng chứng.** Mô hình A được giữ vì:
>
> | # | Lý do | Loại | Bằng chứng |
> |---|---|---|---|
> | 1 | Mô hình B (không rút gọn) là **NP-complete** trên DAG; bản rút gọn thì **trùng** Mô hình A | Cấu trúc | Giảm từ bài toán "path contains" (NP-complete) |
> | 2 | Mô hình A giữ được **tính độc lập chính sách (P10)**; Mô hình B buộc lưu tập nhãn **đã qua** nên phụ thuộc \(\mathcal{P}\) | Cấu trúc | Phá vỡ P10 → mất câu trả lời "policy drift" |
> | 3 | Có tiền lệ mạnh (DLCR, Chen & Singh, Landmark) | Thực tiễn | `10_KIEM_TOAN_TINH_MOI.md` §3 |
>
> **(iii) Điều kiện kèm theo (quan trọng).** Mô hình A chỉ được giữ **với điều kiện** âm tính sound
> được chứng minh trên **biến tóm tắt tối thiểu** \(S[v] = \operatorname{amin}(\mathcal{F}[v])\) —
> **một biến duy nhất**, dùng cho **cả hai** chiều — chứ **không** phải trên tóm tắt siêu xấp xỉ
> \(S^{+}[v] = \operatorname{amax}(\mathcal{F}[v])\).
>
> Lý do: tóm tắt tối đa **không** suy ra được phép dương tính — kiểm chứng trên DAG ngẫu nhiên
> (6 000 mẫu, đường đi không rỗng) cho thấy nó vi phạm phép **dương tính** ở **1 809/3 412 (53,02 %)** mẫu.
> Tóm tắt **tối thiểu** \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) — **một biến duy nhất** — vi phạm
> **0** ở **cả hai** chiều. Toàn bộ T1–T4, P1–P17, E-1..E-12 đã được đồng bộ;
> bổ đề và phản ví dụ trong `07_...` đã được viết lại theo biến tối thiểu này.
>
> **Trạng thái quyết định:** **CONDITIONAL GO** — lý do chọn Mô hình A đã vững, nhưng tính khả thi
> của T1 **phụ thuộc** vào việc chứng minh được chuỗi P2/P4 trên \(S[v]=\operatorname{amin}(\mathcal{F}[v])\).
> Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §6–§7.

### 2.4. Mô hình cập nhật

| # | Mô hình | Định nghĩa | Trạng thái |
|---|---|---|---|
| 1 | **U1** | Chèn đỉnh mới kèm cạnh vào, theo thứ tự tôpô | ✅ **CHÍNH THỨC** |
| 2 | **U2** | Chèn cạnh giữa hai đỉnh đã tồn tại, vẫn bảo toàn DAG | ⭕ **MỞ RỘNG TÙY CHỌN** |
| 3 | U3 | Fully dynamic | ❌ **NGOÀI PHẠM VI** |

> **Mâu thuẫn C-2 đã được giải quyết:** U1 và U2 **không** tương đương. U1 giữ tính bất biến của
> tóm tắt; U2 phá vỡ nó.

### 2.5. Ngân sách bộ nhớ

| # | Thành phần | Tính vào? | Ghi chú |
|---|---|---|---|
| 1 | \(M_G\) — bộ nhớ lưu đồ thị | ❌ **Không** | Nói rõ để tránh hiểu nhầm |
| 2 | \(M_I\) — bộ nhớ cấu trúc chỉ mục | ✅ **Có** | Chế độ báo cáo 1 |
| 3 | \(M_A\) — bộ nhớ dữ liệu phụ trợ | ✅ **Có** | Chế độ báo cáo 2 |
| 4 | \(M_W\) — working memory | ✅ **Có** | Chế độ báo cáo 2 |
| 5 | \(\operatorname{mem}(I) = M_I + M_A + M_W\) | | Định nghĩa chính thức |

> Bài báo phải báo cáo **cả hai** chế độ. Chi tiết: `08_MO_HINH_TOI_UU_HOA.md`.

---

## 3. Ba câu hỏi nghiên cứu

| # | RQ | Câu hỏi | Ngưỡng PASS |
|---|---|---|---|
| **1** | **Sound Partial Certification** | Làm thế nào xây dựng chỉ mục một phần **chứng nhận chính xác** sự không tồn tại của đường đi có ràng buộc nhãn? | \(\mathrm{FNR}=0\) toàn bộ workload; oracle ba chiều khớp; \(\mathrm{CR}^+\ge15\%\) ở ≥1 cấu hình; \(\mathrm{CR}^+\ge5\%\) trung bình trên ≥3 họ đồ thị |
| **2** | **Memory–Certification Trade-off** | Làm thế nào **tối ưu** khả năng chứng nhận không khả đạt dưới ngân sách bộ nhớ giới hạn? | \(\mathcal{F}(B)\) đo được trên ≥3 họ đồ thị × ≥2 cấu trúc; ≥6 điểm \(B\) thang log; ≥10 seed/điểm; CV < 50%; đơn điệu; CI 95% |
| **3** | **Incremental Maintenance** | Làm thế nào duy trì tính đúng đắn và hiệu quả khi đồ thị liên tục được bổ sung, **không** xây lại toàn bộ? | Soundness giữ được; chi phí update **amortised** theo số cạnh chèn; \(\operatorname{TC} <\) DFS ở ≥1 vùng cấu hình; đo cả U1 và U2 |

> Ngưỡng chi tiết: `17_RUI_RO_VA_GO_NO_GO.md` §6.

---

## 4. Đóng góp khoa học

### 4.1. Ba mức đóng góp

| # | Mức | Nội dung | Bắt buộc? |
|---|---|---|---|
| **1** | **MVSC** — Minimum Viable | Đặc tả ba giá trị thực thi được + oracle độc lập + harness + generator + metric chuẩn hoá | **Có** |
| **2** | **TQSC** — Target Q1 | (C) điều kiện chứng nhận `FRESH` **có nghĩa** + (F) đặc trưng \(\mathcal{F}(B)\) **định nghĩa toán học, đo được** + instancing agent định lượng | **Có** |
| **3** | **SC** — Stretch | Thư viện APEX công khai + ví dụ tích hợp agent + \(\mathcal{F}\) trên ≥5 lớp đồ thị | **Không** |

> **Quy tắc:** SC **không** được trở thành điều kiện hoàn thành đề tài.

### 4.2. Đóng góp cốt lõi — phát biểu một câu

> *"APEX is a memory-bounded partial index for incremental label-constrained reachability on DAGs that certifies absence without false negatives, characterised by a frontier \(\mathcal{F}(B)\) relating memory budget to certification power."*

**Phân rã:**

| # | Thành phần | Loại | Trạng thái |
|---|---|---|---|
| 1 | Điều kiện chứng nhận `FRESH(s, P, t, log)` | **PROPOSED DESIGN** | Chưa chứng minh |
| 2 | Đặc trưng \(\mathcal{F}(B)\) | **PROPOSED DESIGN** | Chưa định nghĩa chính thức — **phải chốt trước khi đo** |
| 3 | Ngữ nghĩa ba giá trị + \(\mathrm{FNR}=0\) | **PROPOSED DESIGN** | Đặc tả đã có; đo chưa có |
| 4 | Oracle + harness + generator + metric | **PROPOSED DESIGN** | Chưa hiện thực |

### 4.3. Mười sáu tuyên bố cấm

> Đầy đủ ở `06_DONG_GOP_KHOA_HOC_COT_LOI.md` §4. Tóm tắt nhóm quan trọng nhất:

| # | Tuyên bố cấm | Vì sao |
|---|---|---|
| 1 | "Lần đầu tiên" / "chưa ai làm" | Cần bằng chứng tuyệt đối |
| 2 | "Chứng minh rằng…" cho T1–T4 khi chưa chứng minh | Vi phạm liêm chính học |
| 3 | "Chứng minh an toàn cho AI Agent" | Chỉ chứng minh **graph-level soundness** |
| 4 | "Nhanh hơn DLCR" khi chưa đo | R-I-04 |
| 5 | "Hiệu quả vượt trội" không kèm CI | R-V-04 |
| 6 | "Không phụ thuộc kích thước đồ thị" | Sai — phụ thuộc |
| 7 | "Trong thực tế" khi chỉ đo trên đồ thị tổng hợp | R-V-06 |
| 8 | "Metric mới" cho certification rate | Là **tổng quát hoá** của traversal-avoidance ratio |

---

## 5. Bốn định lý ứng viên

> **Tất cả đều ở trạng thái `PROPOSED — UNPROVEN`.** Tài liệu này không viết lời chứng minh.

| # | Mã | Tên | Phát biểu cốt lõi | Trạng thái |
|---|---|---|---|---|
| 1 | **T1** | Soundness | \(I(q)=\text{FALSE} \implies\) không tồn tại đường đi thỏa | **PROPOSED — UNPROVEN** |
| 2 | **T2** | Memory Bound | \(\operatorname{mem}(I) \le B\) theo quy ước kế toán | **PROPOSED — UNPROVEN** — *đề xuất hạ xuống cấp định nghĩa* |
| 3 | **T3** | Incremental Soundness & Complexity | Bảo toàn tính đúng đắn sau cập nhật + chi phí khấu hao | **PROPOSED — UNPROVEN** — *đề xuất hạ xuống cấp bổ đề* |
| 4 | **T4** | Memory–Certification Trade-off | \(\mathcal{F}_{\mathcal{C},\mathcal{P}}(B) = \sup\{\mathrm{CR}^+(I) : I \text{ sound}, \operatorname{mem}(I)\le B\}\) | **PROPOSED — UNPROVEN** — *mục tiêu đóng góp lý thuyết* |

### 5.1. Khuyến nghị cấu trúc định lý (theo R1-8)

| # | Mức | Nội dung |
|---|---|---|
| 1 | **Định lý** | T1 (kèm bổ đề bất biến epoch) và T4 |
| 2 | **Bổ đề** | T2, T3, và P1–P17 |
| 3 | **Phản ví dụ** | CE-1..CE-9 — cho thấy ranh giới là thật |

---

## 6. Hướng thiết kế thuật toán

### 6.1. Sáu hướng trong không gian nghiên cứu

| # | Hướng | Nguyên lý | Tiền lệ | Điểm có thể tạo tính mới | Khả thi |
|---|---|---|---|---|---|
| **A** | Exact partial summaries | Tập antichain của tóm tắt | BFL, DLCR | Cấu trúc chuẩn hoá + tham số \(\theta\) | Cao |
| **B** | Conservative over-approximation | Over-approx có thể kiểm tra | DLCR (alternation) | Biểu diễn nén có tỉ lệ đo được | Trung bình |
| **C** | Label-aware compressed summaries | Nén theo phân bố nhãn | — | **Cấu trúc phụ thuộc nhãn** | Trung bình |
| **D** | Dominance-based representations | Loại bỏ tóm tắt bị chi phối | Antichain | Điều kiện chi phối kiểm tra được | Cao |
| **E** | Budget-aware index selection | Chọn cấu trúc theo \(B\) | — | Chính sách chọn có căn cứ | Cao |
| **F** | Incremental certificate invalidation | Vô hiệu hoá chứng nhận theo "đuôi chèn" | — | **Cơ chế cập nhật không cần tính lại closure** | Trung bình–Cao |

> **Quy tắc:** `09_...` §5 ghi rõ — **không** tự ý chọn thuật toán cuối cùng nếu chưa có bằng
> chứng. Quyết định là của tác giả sau khi đọc xong tài liệu nền tảng.

### 6.2. Sáu câu hỏi thiết kế còn mở

| # | Mã | Câu hỏi |
|---|---|---|
| 1 | SD-1 | Tóm tắt có **duy nhất** không (điều kiện để \(\mathcal{F}\) định nghĩa được)? |
| 2 | SD-2 | \(\theta\) có ý nghĩa toán học hay chỉ là tham số thực nghiệm? |
| 3 | SD-3 | Điều kiện `FRESH` có **tương đương** với "không có đường đi" không, hay chỉ là **hệ quả**? |
| 4 | SD-4 | Chi phí vô hiệu hoá chứng nhận khi chèn cạnh (U2) là bao nhiêu? |
| 5 | SD-5 | Có thể dùng **chính sách như tham số** để điều chỉnh ngân sách không? |
| 6 | SD-6 | \(\mathcal{F}(B)\) có **đơn điệu** trên mọi lớp không, hay chỉ trên lớp cụ thể? |

---

## 7. Phương pháp thực nghiệm

### 7.1. Thành phần bắt buộc

| # | Thành phần | Mô tả |
|---|---|---|
| 1 | **Oracle ba chiều** | (a) DFS có lọc nhãn; (b) DFS ngược tích luỹ nhãn; (c) brute-force liệt kê mọi đường đi (đồ thị nhỏ) |
| 2 | **Harness** | 8 kiểm tra bất biến DT-1..DT-8; thư viện lỗi cố ý để chứng minh harness bắt lỗi |
| 3 | **Generator** | 10 họ đồ thị × 2 chế độ gán nhãn; 5 phân bố nhãn; có thống kê đặc trưng; tái lập bằng seed |
| 4 | **Workload** | 6 loại (âm-dominant, dương-dominant, đối nghịch, thực tế, tuần tự thời gian, mixed) × 4 thứ tự chèn |
| 5 | **13 baseline** | Gồm **D-1 bắt buộc** (luôn UNKNOWN) |
| 6 | **Báo cáo 16 cột** | Bao gồm \(\operatorname{TC}(I,\mathcal{W})\) **đầy đủ** — build + update + query + fallback |
| 7 | **Ablation** | AB-1..AB-6 |
| 8 | **Thống kê** | Bootstrap CI 95%, Wilcoxon signed-rank, Holm–Bonferroni, effect size |
| 9 | **Tái lập** | Artifact + một lệnh + checksum dataset + kiểm tra môi trường |

### 7.2. Mười nguyên tắc thực nghiệm

| # | Nguyên tắc |
|---|---|
| 1 | Cùng ngân sách bộ nhớ |
| 2 | Cùng workload |
| 3 | Cùng phần cứng |
| 4 | Cùng ngữ nghĩa truy vấn |
| 5 | Cùng mô hình cập nhật |
| 6 | Tính **đầy đủ** preprocessing và update cost |
| 7 | **Không** dùng dữ liệu kiểm thử để lựa chọn cấu hình |
| 8 | Báo cáo **mọi** cấu hình, kể cả thua |
| 9 | Có khoảng tin cậy cho mọi trung bình |
| 10 | **Không** tối ưu CAR mà bỏ qua tổng chi phí |

---

## 8. Ứng dụng AI Agent Security

### 8.1. Bốn tầng bảo đảm (không được lẫn lộn)

| # | Tầng | Nội dung | Đề tài chứng minh được? |
|---|---|---|---|
| 1 | **T1-ĐG** | Graph-level soundness — chỉ mục không chứng nhận sai | ✅ **Có** |
| 2 | **T2-ĐG** | Provenance completeness — đồ thị phản ánh đúng luồng dữ liệu | ⚠️ **Chỉ với điều kiện quan sát** |
| 3 | **T3-CS** | Policy correctness — chính sách được thực thi đúng | ⚠️ **Phụ thuộc mô hình chính sách** |
| 4 | **T4-HS** | System-level security — hệ thống an toàn | ❌ **Không** |

> **Tuyên bố bắt buộc trong bài:** *"Chứng nhận không tồn tại đường đi trong đồ thị **không** tự động
> chứng minh rằng AI Agent hoàn toàn an toàn."*

### 8.2. Cơ chế `FRESH`

\[
\text{FRESH}(s, P, t, \log) \iff \text{đường đi chèn mới vào } G_t \setminus G_{\tau(s)} \text{ không tạo đường đi thỏa } P \text{ từ } s \text{ đến } t
\]

Đây là **điều kiện chứng nhận** trung tâm — và là **ứng viên đóng góp cốt lõi (C)**.

### 8.3. Giới hạn đã biết

| # | Mã | Giới hạn |
|---|---|---|
| 1 | AL-1 | Không bao gồm decision hijacking / prompt injection |
| 2 | AL-2 | Chỉ theo dõi luồng dữ liệu **tường minh** |
| 3 | AL-3 | Đồ thị phản ánh điều **quan sát được** |
| 4 | AL-4 | Không phải IFC đầy đủ của Fides |
| 5 | AL-5 | Đánh giá trên đồ thị tổng hợp là **đe dọa độ ngoại tại** |
| 6 | AL-6 | `UNKNOWN` kích hoạt fallback — **không** phải lỗi |
| 7 | AL-7 | Không phát hiện mọi loại rò rỉ |
| 8 | AL-8 | Một tác giả — không có kiểm chứng độc lập |

---

## 9. Chiến lược công bố Q1

### 9.1. Điểm tự đánh giá

| # | Tiêu chí | Hiện tại | Mục tiêu |
|---|---|---|---|
| 1 | Originality | 3,0 / 5 | 4,0 |
| 2 | Significance | 3,5 / 5 | 4,5 |
| 3 | Technical depth | 2,5 / 5 | 4,0 |
| 4 | Mathematical rigor | 2,5 / 5 | 4,0 |
| 5 | Practical relevance | 3,5 / 5 | 4,0 |
| 6 | Experimental rigor | 2,0 / 5 | 4,0 |
| 7 | Reproducibility | 3,0 / 5 | 4,5 |
| 8 | Generalizability | 2,5 / 5 | 4,0 |
| 9 | Clarity of contribution | 3,5 / 5 | 4,5 |
| | **Tổng** | **25,5 / 45 (56,7 %)** | **37,5 / 45 (83 %)** |

> **Ngưỡng:** < 30 = NO-GO · 30–34 = REVISE · 35–39 = CONDITIONAL GO · ≥ 40 = GO.

### 9.2. Đích nộp theo nhánh (quartile theo SCImago 2025)

| # | Nhánh | Tạp chí đích (Q1 theo SJR) |
|---|---|---|
| 1 | D-B (thuật toán) | **IEEE TKDE** (SJR 3,025) · **PVLDB** (1,767) |
| 2 | D-A (thuật toán + agent) | **TKDE** · **Information Systems** (0,981) · **Information Fusion** (4,197) |
| 3 | D-C (đặc trưng) | **Discrete Applied Mathematics** (Q2) · **TCS** (Q2) · **IPL** (Q3) — *chấp nhận Q2* |
| 4 | D-D (công cụ) | **Information Systems** · **TKDE** · **FGCS** (1,484) |
| 5 | AI-Sec | **IEEE TIFS** (2,193) · **IEEE TDSC** (1,758) · **Computers and Security** (1,598) |

> **SJR ≠ JCR ≠ CiteScore.** Trước khi nộp, tác giả **phải** kiểm tra JCR theo năm xuất bản dự kiến.

### 9.3. Sáu điều kiện khắc phục bắt buộc

| # | Mã | Điều kiện | Hạn |
|---|---|---|---|
| 1 | R1-1 | Chọn **một** đóng góp cốt lõi; viết lại phần đóng góp theo hai dòng | Tuần 6 |
| 2 | R1-2 | Định nghĩa \(\mathcal{F}(B)\) **trước khi đo** | Tuần 8 |
| 3 | R2-1 | Đọc toàn văn TODS 2021 (`10.1145/3451159`); viết mục "Relationship to" | Tuần 6 |
| 4 | R2-2 | Đọc toàn văn ICDE 2023 (`10.1109/icde55515.2023.00013`); đối chiếu ngữ nghĩa nhãn | Tuần 6 |
| 5 | R3-1 | Brute-force trên ≥1.000 đồ thị nhỏ; báo cáo tỉ lệ khớp oracle | Tuần 22 |
| 6 | R3-2 | Chạy ≥1 baseline bản gốc; nếu không → nói rõ trong bài | Tuần 30 |

---

## 10. Rủi ro và phương án dự phòng

### 10.1. Tiêu chí giết

| # | Mã | Điều kiện kích hoạt | Hạn | Pivot |
|---|---|---|---|---|
| 1 | **K1** | Một trong ba bài quyết định cung cấp sound-negative + partial + dynamic + label-constrained | Tuần 6 | D-B / D-C |
| 2 | **K2** | TTP/Fides/PACE đã có certified absence ở mức tương đương | Tuần 6 | D-B / D-C |
| 3 | **K3** | Không làm nghiêm ngặt được lập luận soundness sau 12 tuần | Tuần 17 | D-C / D-D |
| 4 | **K4** | Kích thước antichain siêu bậc hai nhất quán | Tuần 17 | D-C |
| 5 | **K5** | Không có pipeline tổng hợp **lẫn** prototype instrumentation | Tuần 15 | D-A → D-B |
| 6 | **K6** | Bài quyết định khớp sound-negative + partial + **Mô hình A** (bỏ điều kiện dynamic) | Tuần 6 | D-C |
| 7 | **K7** | \(\mathcal{F}(B)\) không ổn định (CV > 50 %, hoặc không đơn điệu) | Tuần 40 | D-C / D-D |
| 8 | **K8** | Âm tính giả không sửa được trong ≤2 vòng (lỗi ở tầng **đặc tả**) | Tuần 26 | D-C / D-D |
| 9 | **K9** | \(\operatorname{TC}(I,\mathcal{W}) > \operatorname{TC}(\text{DFS})\) ở mọi cấu hình | Tuần 34 | D-D |

### 10.2. Bốn nhánh dự phòng

| # | Nhánh | Nội dung khoa học | Chiều sâu |
|---|---|---|---|
| **D-A** | Thuật toán + agent | Chỉ mục + \(\mathcal{F}\) + instancing agent | Cao |
| **D-B** | Thuật toán thuần đồ thị | Như D-A, bỏ framing agent | Cao |
| **D-C** | Đặc trưng toán học | \(\mathcal{F}\) + **kết quả âm có giá trị** | Cao — nhưng không Q1 theo SJR |
| **D-D** | Công cụ + đặc tả | Đặc tả + oracle + harness + generator + metric | Trung bình — **vô điều kiện** |

> **Nguyên tắc:** phương án dự phòng **phải giữ chiều sâu khoa học**. Không chuyển sang đề tài
> chung chung chỉ để dễ hoàn thành.

### 10.3. Điều kiện để một kết quả âm có ý nghĩa

1. **Phát biểu định tính đúng** (không phải quan sát)
2. **Có bằng chứng** (chứng minh, không phải "thử và không được")
3. **Có điều kiện giới hạn** (phụ thuộc lớp, mô hình, họ chính sách)
4. **Có ý nghĩa thực tiễn**

---

## 11. Giá trị cộng đồng và sản phẩm

### 11.1. Tám sản phẩm

| # | Sản phẩm | Giá trị độc lập | Ưu tiên |
|---|---|---|---|
| **P2** | Oracle + differential harness | ✅ **Cao nhất** | **Rất cao** |
| **P3** | Workload + graph generator | ✅ | Cao |
| **P6** | Hướng dẫn tái lập | ✅ | Cao |
| **P7** | Tài liệu mô hình toán học | ✅ | Trung bình |
| **P4** | Bộ cấu hình baseline | ⚠️ | Trung bình |
| **P5** | Quy trình benchmark | ⚠️ | Trung bình |
| **P1** | Thư viện APEX | ⚠️ | Cao |
| **P8** | Ví dụ tích hợp AI Agent | ⚠️ | Thấp (stretch) |

> **Quan sát chiến lược:** giá trị cộng đồng lớn nhất nằm ở **P2 + P3 + P6 + P7** — những thứ
> **không phụ thuộc** vào việc thuật toán có thành công hay không. Nếu thời gian bị ép, **giữ**
> bốn sản phẩm này và **bỏ** P1/P8 trước.

### 11.2. Khoảng trống được lấp

| # | GAP | Loại | Sản phẩm lấp |
|---|---|---|---|
| 1 | GAP-01 | AUTHOR_CONFIRMED | P1/P2 — chỉ mục + harness |
| 2 | GAP-03 | INFERRED | P1 — cơ chế bảo trì |
| 3 | GAP-06 | INFERRED | P2/P4 — metric chuẩn hoá |
| 4 | GAP-07 | INFERRED | P2 — harness |
| 5 | GAP-08 | INFERRED | \(\mathcal{F}\) theo độ phức tạp nhãn |

---

## 12. Kết luận GO / NO-GO

### 12.1. Quyết định hiện tại (05/12/2026)

# **CONDITIONAL GO**

| # | Lý do | Điều kiện để chuyển sang GO |
|---|---|---|
| 1 | Khoảng trống **đã xác minh** (GAP-01, AUTHOR_CONFIRMED từ survey của chính lĩnh vực) | — |
| 2 | Phạm vi đã thu hẹp đủ để **một tác giả** xử lý trong 1.950 giờ | — |
| 3 | Có **bốn nhánh dự phòng**, trong đó D-D **vô điều kiện** | — |
| 4 | **Nhưng**: mọi thứ phụ thuộc G2 | Đọc 4 bài quyết định trước **23/01/2027** → kết luận: *không bài nào khớp K1/K6* |
| 5 | | T1 có bản nháp đầy đủ trước **02/04/2027** |
| 6 | | \(\mathcal{F}(B)\) định nghĩa **trước** khi đo |

### 12.2. Điều kiện chuyển sang REVISE / NO-GO

| # | Tình huống | Kết luận |
|---|---|---|
| 1 | K1/K6 kích hoạt | **Pivot vĩnh viễn** sang D-C — **không phải** NO-GO |
| 2 | K3 + K8 + K9 cùng kích hoạt | **D-D** — vẫn là một bài báo Q1 hợp lệ |
| 3 | G7 qua mà không có RQ nào ở mức PASS | **D-D** |
| 4 | Không có nhánh nào còn khả thi | **NO-GO** — nhưng phải ghi quyết định bằng văn bản |

### 12.3. Không có kịch bản nào trong đó là "thất bại"

> **D-D (công cụ + đặc tả) là giá trị thực, có người dùng thật.** Một harness chứng nhận vi sai
> cho monitor runtime là thứ người nghiên cứu viên hệ thống và kỹ sư an toàn **dùng được
> ngay** — và nhiều bài báo hệ thống được trích dẫn nhiều nhất **không phải** vì thuật toán
> mới, mà vì **công cụ đo** mới.

---

## 13. Công việc tác giả phải tự thực hiện

| # | Nhóm | Nội dung | Giờ |
|---|---|---|---|
| 1 | **A** | Đọc 4 bài quyết định + `REVISED_DECISION.md` + chốt đóng góp cốt lõi | ≈25 |
| 2 | **B** | Chứng minh T1, bổ đề bất biến, định nghĩa \(\mathcal{F}(B)\), định nghĩa tóm tắt tối thiểu, phản ví dụ, phân tích khấu hao, quy ước kế toán | ≈126–200 |
| 3 | **C** | Thiết kế + hiện thực thuật toán, oracle, harness, generator, workload, 13 baseline | ≈320–450 |
| 4 | **D** | Chạy thực nghiệm, đo metric, quét \(\mathcal{F}\), đo antichain, thống kê, ablation, đo TC | ≈240–360 |
| 5 | **E** | Viết bài báo, đóng gói artefact, rà soát, đối chiếu DOI, nộp | ≈283–401 |
| 6 | **F** | Các quyết định mà AI **không** được tự quyết | — |

> **Chi tiết đầy đủ:** `19_CONG_VIEC_TAC_GIA_PHAI_TU_NGHIEN_CU.md`.

---

## 14. Danh sách 25 tài liệu trong bộ khung

| # | Tài liệu | Phase | Nội dung |
|---|---|---|---|
| 1 | `00_DOC_TRUOC_KHI_BAT_DAU.md` | 48 | Tóm tắt điều hành; 3 sự thật nền; 9 kỹ năng; checklist 30 ngày |
| 2 | `01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md` | 33 | Phân loại KEEP/REVISE/REMOVE/UNVERIFIED/CONTRADICTION; C-1, C-2; F-01..F-03 |
| 3 | `02_PHAM_VI_VA_GIOI_HAN.md` | 34 | IN/OUT OF SCOPE; ranh giới Model A; giới hạn 4 lớp bảo đảm |
| 4 | `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` | 34 | B-APEX; 10 thành phần; 3 giá trị; ngân sách; chống thiết kế tầm thường D-1..D-10 |
| 5 | `04_CAU_HOI_NGHIEN_CUU.md` | 35 | RQ1–RQ3 × 10 mục bắt buộc |
| 6 | `05_GIA_THUYET_KHOA_HOC.md` | 35 | H1-a..d, H2-a..d, H3-a..c; điều kiện bác bỏ; cây phụ thuộc |
| 7 | `06_DONG_GOP_KHOA_HOC_COT_LOI.md` | 36 | MVSC/TQSC/SC; P-1..P-3; 16 tuyên bố cấm |
| 8 | `07_KHUNG_DINH_LY_VA_BO_DE.md` | 37 | T1–T4; P1–P17; CE-1..CE-9; trạng thái PROPOSED |
| 9 | `08_MO_HINH_TOI_UU_HOA.md` | 38 | Kế toán bộ nhớ; metric; \(\mathcal{F}(B)\); \(\theta\); D-1 |
| 10 | `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md` | 40 | 6 hướng A–F; Decision Matrix; SD-1..SD-6 |
| 11 | `10_KIEM_TOAN_TINH_MOI.md` | 39 | Kiểm toán; 8 tiêu chí khoảng trống; OP-1..OP-5 |
| 12 | `11_MA_TRAN_SO_SANH_CONG_TRINH_TRUOC.csv` | 39 | 17 công trình × 22 cột |
| 13 | `12_PHUONG_PHAP_THUC_NGHIEM.md` | 42 | Oracle; harness; generator; workload; baseline; báo cáo; ablation; thống kê |
| 14 | `13_UNG_DUNG_AI_AGENT_SECURITY.md` | 43 | Threat model; provenance; chính sách; MC-1..MC-4; AL-1..AL-8 |
| 15 | `14_SAN_PHAM_DONG_GOP_CONG_DONG.md` | 44 | 8 sản phẩm P1–P8; ưu tiên; giờ; phát hành |
| 16 | `15_CHIEN_LUOC_CONG_BO_Q1.md` | 45 | 9 tiêu chí; ma trận tạp chí (SJR 2025); 3 reviewer |
| 17 | `16_PHAN_BIEN_KHOA_HOC_GIA_LAP.md` | 45 | 24 điều kiện khắc phục; phản hồi dự kiến |
| 18 | `17_RUI_RO_VA_GO_NO_GO.md` | 46 | K1–K9; 4 nhánh; ngưỡng RQ; cổng G1–G8 |
| 19 | `18_LIEN_KET_VOI_ROADMAP_1950_GIO.md` | 47 | Đồng bộ P0–P5; phân bổ theo RQ; đồng bộ timeline |
| 20 | `19_CONG_VIEC_TAC_GIA_PHAI_TU_NGHIEN_CU.md` | 48 | 6 nhóm việc; ranh giới AI ↔ tác giả; checklist 30 ngày |
| 21 | `20_CAU_HOI_KHOA_HOC_CHUA_CO_LOI_GIAI.md` | 48 | 15 OPEN QUESTION; 4 REFUTED; 11 UNVERIFIED; 3 PROPOSED |
| 22 | `21_DANH_MUC_TAI_LIEU_DA_XAC_MINH.md` | 48 | 22 mục đã xác minh; 5 DOI sai; BibTeX skeleton |
| 23 | `FINAL_Q1_RESEARCH_BLUEPRINT_VI.md` | 48 | Tài liệu này |
| 24 | `EXECUTION_STATUS_VI.md` | 51 | Tracker checkpoint |
| 25 | `README.md` | 51 | Hướng dẫn đọc |
| 26 | `SEMANTIC_CONSISTENCY_AUDIT.md` | **51** | **Kiểm toán mâu thuẫn Model A/B; bảng so sánh 12 tiêu chí; phân tích antichain; quyết định + điều kiện** |

---

## 15. Nguồn tham khảo

**Quartile:** SCImago Journal Rank 2025 — `scimagojr 2025.csv`, `https://www.scimagojr.com/journalrank.php` (truy cập 05/12/2026)

**Tài liệu nội bộ chính:**
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/` — 25 tài liệu (§14)
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` — GAP-01..GAP-09
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — K1–K5
- `AI_SECURITY_RESEARCH_2027/14_RESEARCH_STARTER_KIT_VI/10_KE_HOACH_15_THANG.md` — lịch 1.950 giờ
- `AI_SECURITY_RESEARCH_2027/14_RESEARCH_STARTER_KIT_VI/22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` — danh mục DOI

**Công trình khoa học:** xem `21_DANH_MUC_TAI_LIEU_DA_XAC_MINH.md`
