# PHẠM VI VÀ GIỚI HẠN — Phase 33/34

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức, mã định danh giữ nguyên tiếng Anh.
>
> **Nguyên tắc:** phạm vi phải đủ **hẹp** để một tác giả chứng minh được sâu trong 1.950 giờ, và đủ
> **rõ** để reviewer không phải đoán xem kết quả có áp dụng được hay không.

---

## 0. Vì sao tài liệu này tồn tại

Một bài Q1 bị từ chối vì lý do "phạm vi rõ ràng" xảy ra nhiều hơn một bài bị từ chối vì thiếu
kết quả. Cụ thể:

| Kiểu từ chối | Tần suất | Nguyên nhân gốc |
|---|---|---|
| "The contribution is incremental" | Rất cao | Đóng góp là sự kết hợp, không phải thứ mới |
| "The setting is too broad to be conclusive" | Cao | Bài toán không đủ hẹp để chứng minh |
| "The evaluation is not convincing" | Cao | Baseline bị chọn thiên lệch, hoặc thiếu D-1 |
| "The soundness claim is trivially true" | Trung bình | Điều kiện soundness chưa được phát biểu chặt |

Tài liệu này đóng vai trò phòng ngừa ba kiểu từ chối đầu.

---

## 1. Phạm vi nghiên cứu chính — IN SCOPE

### 1.1. Đối tượng toán học

| Thành phần | Cụ thể | Ghi chú |
|---|---|---|
| **Cấu trúc đồ thị** | Đồ thị có hướng **không chu trình** (DAG) | Bắt buộc. Giả định AS-1 |
| **Nhãn** | Nhãn **trên cạnh**, tập hữu hạn \(\mathcal{L}\), \(\sigma = |\mathcal{L}|\) | Không phải nhãn đỉnh |
| **Cập nhật** | **U1**: chèn đỉnh mới \(v\) theo thứ tự tôpô, kèm các cạnh đi vào \(v\) từ đỉnh đã tồn tại | Không xóa; **nhãn không bao giờ đổi** |
| **Truy vấn** | \(Q = (s, t, \mathcal{P})\) — khả đạt từ \(s\) tới \(t\) với ràng buộc nhãn | |
| **Ngữ nghĩa ràng buộc** | **Mô hình A**: \(\Lambda(\pi) \subseteq S\) — mọi nhãn trên đường đi phải thuộc tập nhãn **được phép** | Xem §2 |
| **Loại chỉ mục** | **Một phần** (partial) — có thể trả `UNKNOWN` | |
| **Bảo đảm** | **Âm tính sound**: \(I(Q)=\mathsf{FALSE} \Rightarrow\) không có đường đi thỏa | \(\mathrm{FNR}=0\) |
| **Ràng buộc tài nguyên** | Ngân sách bộ nhớ \(B\) (bit) là **tham số tối ưu cứng** | |
| **Mô hình chi phí** | Truy vấn worst-case; cập nhật amortised; xây dựng worst-case | |

### 1.2. Họ chính sách nhãn trong phạm vi

| Họ | Định nghĩa | Đơn điệu? | Trạng thái |
|---|---|---|---|
| **Singleton** | \(\mathcal{P} = \{\{l_1\},\dots,\{l_k\}\}\) — mỗi tập nhãn được phép là một nhãn đơn lẻ | ✓ | **Chính** |
| **Conjunctive** | \(\mathcal{P} = \{\{l_1,\dots,l_k\}\}\) — một tập nhãn **được phép** duy nhất | ✓ | **Chính** |
| **Monotone** | \(\mathcal{P}\) đóng dưới phép hợp | ✓ | **Chính** |
| **Regular** | Thỏa bằng automaton trên **chuỗi** nhãn | ✗ (khác họ) | **Ngoài phạm vi** |

> **Vì sao Regular nằm ngoài phạm vi:** nó ràng buộc **thứ tự** nhãn, trong khi Mô hình A dùng
> **tập** nhãn \(\Lambda(\pi)\). Đây là hai họ khác nhau về ngữ nghĩa — RLC (ICDE 2023) nói rõ
> *"The completely different path constraint makes LCR indexes **inapplicable** for processing RLC
> queries"* (trích nguyên văn, `FULL_TEXT_READ`).

### 1.3. Ứng dụng

**Một** ứng dụng: **Runtime Information Flow Monitoring for AI Agents**.

Vị trí chính xác: **instantiation** — chứng minh rằng bài toán lý thuyết **có** một ứng dụng
thực, không phải trụ cột đóng góp. Chi tiết ở `13_UNG_DUNG_AI_AGENT_SECURITY.md`.

### 1.4. Sản phẩm cộng đồng trong phạm vi

Tám sản phẩm được thiết kế ở `14_SAN_PHAM_DONG_GOP_CONG_DONG.md`. Trong phạm vi chính:

| # | Sản phẩm | Bắt buộc? |
|---|---|---|
| 1 | Thư viện thuật toán APEX | Có (nếu có thuật toán) |
| 2 | Exact oracle + differential testing harness | **Có** — giá trị độc lập |
| 3 | Bộ workload + graph generator có tài liệu | **Có** |
| 4 | Bộ cấu hình baseline | Có |
| 5 | Quy trình benchmark | Có |
| 6 | Hướng dẫn tái lập thực nghiệm | **Có** |
| 7 | Tài liệu mô hình toán học | Có |
| 8 | Ví dụ tích hợp giám sát AI Agent | Không (stretch) |

---

## 2. Ngữ nghĩa truy vấn — hai mô hình, một lựa chọn

### 2.1. So sánh

| | **Mô hình A** (`Λ(π) ⊆ S`) | **Mô hình B** (`P ⊆ Λ(π)`, có nhãn cấm) |
|---|---|---|
| Phát biểu | Mọi nhãn trên đường đi phải **thuộc** tập được phép | Đường đi phải **chứa đủ** tập nhãn bắt buộc |
| Tính đơn điệu theo tập nhãn **được phép** | **Có** (0/2000 vi phạm) | **Không** (279/2000 vi phạm) |
| Biểu diễn bằng antichain | **Được** — **một** antichain **tối thiểu** \(S[v]=\operatorname{amin}(\mathcal{F}[v])\), dùng cho **cả hai** chiều (phép kiểm tra bao hàm ngược \(\exists\,x\subseteq S\)) | **Được** — theo chiều **đảo** (0/5000 sai). Tuyên bố "không trực tiếp" của bản nháp cũ là **sai** |
| Cơ sở tương đương | DLCR, Chen & Singh, Landmark | Họ "path contains" / path-constrained reachability |
| Gắn với | "chỉ được dùng nhãn đã phép" | "luồng này có mang nhãn `pii` không" |

### 2.2. Lựa chọn và lý do

> **Mô hình A được chọn chính thức.**

| # | Lý do | Loại lý do |
|---|---|---|
| 1 | **Mô hình B (không rút gọn) là NP-complete trên DAG** — bản rút gọn thì **trùng** Mô hình A, nên không tồn tại phiên bản nào vừa khác vừa dễ hơn | **Cấu trúc** (không phải tiện lợi) |
| 2 | **Mô hình A giữ được tính độc lập chính sách (P10)** — tóm tắt Mô hình B phải lưu tập nhãn **đã qua** nên phụ thuộc \(P\), phá vỡ P10 và mất câu trả lời cho "policy drift" | **Cấu trúc** |
| 3 | Có tiền lệ mạnh → reviewer hiểu ngay, so sánh trực tiếp được | Thực tiễn |
| 4 | Khả thi trong 1.950 giờ với một tác giả, toán học yếu | Thực tiễn |

> **Đính chính Phase 51.** Bản nháp trước đây nêu lý do (1) là *"là mô hình duy nhất mà cơ chế
> antichain hoạt động"*. Kiểm chứng trực tiếp bằng máy cho thấy Mô hình B **cũng** dùng được
> antichain theo chiều tối thiểu (0/5000 sai). Lý do đúng là **NP-completeness** (mục 1) và
> **tính độc lập chính sách** (mục 2). Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §4.3 và §6.2.

### 2.3. Điều kiện ràng buộc lựa chọn

> Lựa chọn này **bị ràng buộc bởi kết quả Phase 39**. Nếu Phase 39 phát hiện một chỉ mục partial
> sound-negative cho LCR động trong Mô hình A — tức khoảng trống đã bị lấp — thì phải **chuyển
> sang Mô hình B**, ghi lại lý do khoa học, và xây lại cơ chế tóm tắt.
>
> **Không** được chọn B chỉ vì "thú vị hơn" hoặc "gần ứng dụng hơn"; **không** được ở lại A chỉ vì
> đã bắt đầu. Tiêu chí duy nhất: **mô hình nào còn chứa khoảng trống sau Phase 39?**

**Kết quả Phase 39 (05/12/2026):** Mô hình A **vẫn còn** khoảng trống — xem
`10_KIEM_TOAN_TINH_MOI.md` §2 (bảng tám tiêu chí). Lựa chọn được giữ. **Cần xác nhận lại** trước
khi nộp bài.

### 2.4. Điều bài báo bắt buộc nói rõ

Bài báo **phải** có một đoạn tường minh phân biệt:

- Mô hình A (ràng buộc **tập** nhãn) ≠ Mô hình B (đường đi **chứa** nhãn bắt buộc) ≠ ràng buộc
  **nối chuỗi** nhãn của RLC;
- Vì sao Mô hình B và ngữ nghĩa taint kiểu TTP **không** nằm trong phạm vi;
- Tại sao đây **không phải** sự né tránh — Mô hình B là hướng nghiên cứu tương lai được ghi rõ.

---

## 3. Mô hình cập nhật — ba mô hình, một lựa chọn

### 3.1. Phân biệt

| | **U1 — Vertex-append** | **U2 — Edge-insert** | **U3 — Đầy đủ (chèn/xóa)** |
|---|---|---|---|
| Phép toán | Thêm đỉnh mới \(v\) + cạnh vào \(v\) | Thêm cạnh \((u,v)\), \(u,v\) đã tồn tại | Chèn **và** xóa |
| Bảo toàn DAG | **Tự động** nếu chèn theo tôpô | **Không tự động** — phải ràng buộc \(u,v\) | Cần duy trì |
| Tóm tắt bất biến | **Được giữ** (chuẩn hoá tôpô) | **Không giữ được về nguyên tắc** | Không |
| "Append-only" | Đúng nghĩa | Chỉ đúng một phần | Sai |
| Trạng thái | **MÔ HÌNH CHÍNH** | **OPEN QUESTION** | **Ngoài phạm vi** |

### 3.2. Vì sao không được đánh đồng U1 và U2

Với **U1**, tóm tắt của một đỉnh chỉ phụ thuộc vào tóm tắt của các đỉnh cha → hệ thống chuẩn
hoá theo thứ tự tôpô → tính bất biến tự nhiên → **P4 có thể chứng minh bằng quy nạp**.

Với **U2**, cạnh mới giữa hai đỉnh đã đóng băng có thể tạo đường đi mà **cả hai** tóm tắt đều không
biết → tóm tắt bất biến **không còn đúng về nguyên tắc** → đây chính là lớp lỗi F-01/F-03 ở dạng
tổng quát hơn.

### 3.3. Lựa chọn và lý do

> **U1 (vertex-append theo thứ tự tôpô) được chọn làm mô hình chính.**
>
> 1. Khớp với mô hình provenance của AI Agent — mỗi bước thực thi là một đỉnh mới.
> 2. Khớp với **SEA 2025** (Bulteau et al.) — công trình gần nhất trong mô hình append-only — nên
>    so sánh được trực tiếp và có thể đặt mức chuẩn chi phí cập nhật.
> 3. Giữ được tính bất biến của tóm tắt — **điều kiện cần cho T1**.

### 3.4. U2 được giữ như gì

U2 được phát biểu tường minh như một **OPEN QUESTION** cụ thể:

> *Liệu có thể mở rộng chỉ mục sound-partial sang U2 mà vẫn giữ được T1 không?*

Không phát biểu là có thể. Nếu tác giả giải được → đó là **SC-1** (stretch contribution).

### 3.5. U3 (fully dynamic)

**Ngoài phạm vi hoàn toàn.** Lý do: chèn/xóa phá vỡ tính bất biến một cách không kiểm soát được,
và DLCR (PVLDB 2022) đã giải quyết bài toán LCR đầy đủ ở mức tốt. Cạnh tranh với DLCR trên
bài toán của họ, với một tác giả và 1.950 giờ, là không khả thi.

---

## 4. Ngoài phạm vi — REMOVE_FROM_SCOPE

| # | Chủ đề | Lý do loại | Có thể mở lại? |
|---|---|---|---|
| **X-1** | Fully dynamic graph (chèn/xóa) | Phá vỡ bất biến; DLCR đã làm tốt | Chỉ khi có bằng chứng cần cho đóng góp trung tâm |
| **X-2** | Đồ thị có chu trình tổng quát | Mất tính đơn giản của đường đi → NP-completeness quay lại (RLC §III) | Không |
| **X-3** | Mọi ngôn ngữ chính sách nhãn (regular, temporal, context-sensitive) | Mất tính đơn điệu → mất cơ chế antichain | Chỉ nếu có cách biểu diễn mới |
| **X-4** | Multi-agent security | Không liên quan bài toán toán học | Không |
| **X-5** | Huấn luyện LLM | Không liên quan | Không |
| **X-6** | Phát hiện mọi loại prompt injection | Không liên quan | Không |
| **X-7** | Hệ thống bảo mật thương mại | Ngoài khả năng một tác giả | Không |
| **X-8** | Adaptive indexing tổng quát | Chỉ chọn cấu trúc theo ngân sách **cố định** | Nếu RQ2 thất bại |
| **X-9** | Cận dưới cho **toàn bộ** lớp thuật toán đồ thị | Ngoài tầm 1.950 giờ | Chỉ cho một lớp cụ thể |
| **X-10** | Nghiên cứu dataset độc lập | Phương án C (lý thuyết + synthetic) là mặc định | Nếu instantiation cần dữ liệu thật |
| **X-11** | Đồng thời giải quyết chứng minh **và** triển khai hệ thống đầy đủ | Chia nhỏ quá | Không |
| **X-12** | Đoán phát hiện prompt injection dựa trên reachability | Là ứng dụng khác, không phải instantiation của bài toán | Nếu có thêm thời gian |

> **Nguyên tắc mở rộng phạm vi:** chỉ mở rộng nếu có **bằng chứng khoa học** rằng việc đó **cần
> thiết cho đóng góp trung tâm** — không phải vì "thú vị".

---

## 5. Ranh giới giữa đóng góp lý thuyết và ứng dụng

| | **Bài lý thuyết (đề tài chính)** | **Instantiation** |
|---|---|---|
| Câu hỏi | Liệu tồn tại chỉ mục sound dưới ngân sách B? | Chỉ mục đó có dùng được cho giám sát AI Agent không? |
| Tiêu chí thành công | T1–T4, \(\mathrm{FNR}=0\), đường biên \(\mathcal{F}(B)\) | Provenance completeness, tính đúng đắn cấp đồ thị |
| Đối tượng review | Reviewer 1, 2 (lý thuyết) | Reviewer 3 (AI Security) |
| Nếu thất bại | Kết quả âm có giá trị hoặc đóng góp công cụ | Ứng dụng vẫn minh hoạ được |
| Giờ ước tính | **≈1.400–1.600** | **≈150–250** |

> **Đây là ranh giới quan trọng nhất của cả bộ khung.** `AI_SECURITY_REVIEW.md` (Phase 10) đã
> khuyến nghị tách bài đồ thị và bài bảo mật — và đó là **lý do chính** cho việc thu hẹp.

---

## 6. Ràng buộc tài nguyên — cứng

| # | Ràng buộc | Giá trị | Ghi chú |
|---|---|---|---|
| R-1 | Thời gian | **65 tuần × 30 giờ = 1.950 giờ** | Gồm 195 giờ dự phòng |
| R-2 | Ngày bắt đầu | **07/12/2026** | |
| R-3 | Nhân lực | **Một tác giả** | Không có cộng tác viên |
| R-4 | Mục tiêu | **Tạp chí Q1** | Nhưng **không** phải cam kết |
| R-5 | Ngôn ngữ tài liệu | Tiếng Việt; thuật ngữ, tên bài, DOI, công thức giữ nguyên | |
| R-6 | Đề tài | **Một đề tài, một bài** | Không phải bộ ba bài |

> **Ràng buộc R-1 và R-3 là lý do thu hẹp.** Bài toán rộng hơn sẽ cần nhiều hơn 1.950 giờ **và**
> nhiều hơn một tác giả.

---

## 7. Điều kiện để mở rộng phạm vi

| # | Điều kiện | Thứ tự |
|---|---|---|
| 1 | Có **bằng chứng toán học** rằng phạm vi hẹp không đủ cho một phát biểu định lý có ý nghĩa | Sau T1 |
| 2 | Có **bằng chứng thực nghiệm** rằng phạm vi hẹp giới hạn khả năng chứng nhận ở mức không dùng được | Sau \(\mathcal{F}(B)\) |
| 3 | Có **thời gian dự phòng** còn lại ≥ 150 giờ | Xem `18_...` |
| 4 | Tác giả **ghi lại lý do** mở rộng trong bài báo | Bắt buộc |

> **Tiêu chí 4 quan trọng.** Bài báo Q1 đánh giá cao sự trung thực về phạm vi. Việc nói rõ *"chúng tôi
> giới hạn ở U1 vì lý do X, và U2 là hướng tương lai"* **tăng** điểm đánh giá, không giảm.

---

## 8. Điều kiện thành công — ba mức

| Mức | Nội dung | Mức độ khó |
|---|---|---|
| **Tối thiểu (MVSC)** | Phát biểu bài toán + điều kiện `FRESH` + oracle + harness + kết quả âm đo được | Trung bình |
| **Mục tiêu Q1 (TQSC)** | MVSC + T1 chứng minh được + T4 đặc trưng + so sánh ≥3 cấu trúc + ≥5 baseline | Cao |
| **Kéo dài (SC)** | TQSC + U2 (SC-1) + hai họ chính sách (SC-2) + chứng nhận tự kiểm tra (SC-4) | Rất cao |

Chi tiết ở `06_DONG_GOP_KHOA_HOC_COT_LOI.md` §2.

---

## 9. Ma trận nhất quán phạm vi

Kiểm tra chéo với các tài liệu khác trong bộ khung.

| Nội dung | `03_...` | `04_...` | `07_...` | `08_...` | `09_...` | `10_...` | Khớp? |
|---|---|---|---|---|---|---|---|
| Mô hình A (\(\Lambda \subseteq S\)) | §1.4, §8 | §0 Q-1 | D-3 | — | R-1 | §2 | ✓ |
| U1 (vertex-append tôpô) | §1.2, §1.3 | §0 Q-2 | AS-2, P4 | — | R-2 | §2 | ✓ |
| Ngân sách bộ nhớ (bit) | §3 | §2 | AS-7 | §1 | R-4 | §3 | ✓ |
| \(\mathrm{CR}^{+}, \mathrm{FNR}, \mathrm{UR}, \mathrm{TPR}\) | §6.1 | §1.7 | — | §3 | §3.2 | — | ✓ |
| D-1..D-10 | §7 | §1.7 | — | §5 | — | — | ✓ |
| Bốn định lý T1–T4 | §9 | §2.1 | §3–§6 | §4 | — | — | ✓ |
| Ba RQ | — | toàn bộ | §8 | — | — | — | ✓ |
| Họ chính sách: Singleton/Conjunctive/Monotone | §1.4 | — | — | — | — | — | ✓ |
| Regular ngoài phạm vi | §1.4 | — | — | — | — | — | ✓ |
| D-1 trong mọi bảng kết quả | §7 | §1.7 | — | §7.2 | — | — | ✓ |
| Ứng dụng = instantiation | §9 | — | — | — | — | §3.4 | ✓ |

---

## 10. Những gì tài liệu này **không** làm

- **Không** xác nhận tính mới của phạm vi — xem `10_KIEM_TOAN_TINH_MOI.md`.
- **Không** phát biểu kết luận nào về T1–T4.
- **Không** thiết kế workload cụ thể — xem `12_PHUONG_PHAP_THUC_NGHIEM.md`.
- **Không** chọn thuật toán — xem `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md`.
- **Không** xây lại lộ trình 15 tháng — xem `18_LIEN_KET_VOI_ROADMAP_1950_GIO.md`.

---

## 11. Nguồn tham khảo

**Nguồn nội bộ:**
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` §9.1, §9.2, §9.5, §14
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` §2.3
- `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/AI_SECURITY_REVIEW.md` — khuyến nghị tách bài đồ thị / bài bảo mật
- `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md` — kết luận phương án C
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md` §3, §4, §5
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` §1, §8
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/06_DONG_GOP_KHOA_HOC_COT_LOI.md` §2

**Tài liệu tham khảo đã xác minh:**
- Zhang, C., Bonifati, A., Kapp, H., Haprian, V. I., Lozi, J.-P. ICDE 2023, pp. 67–81 — DOI `10.1109/icde55515.2023.00013` — **FULL_TEXT_READ**
- DLCR, PVLDB 15(8):1645–1657, 2022 — DOI `10.14778/3529337.3529348` — **FULL_TEXT_READ**
- Bulteau, L., David, P.-Y., Horn, F., Tran-Girard, E. SEA 2025 — DOI `10.4230/LIPIcs.SEA.2025.9` — **FULL_TEXT_READ**
- Chen, Y., Singh, G. ACM TODS 46(2):1–50, 2021 — DOI `10.1145/3451159` — **ABSTRACT_ONLY**
- Landmark Indexing, SIGMOD:345–358, 2017 — DOI `10.1145/3035918.3035955` — **METADATA_ONLY**
