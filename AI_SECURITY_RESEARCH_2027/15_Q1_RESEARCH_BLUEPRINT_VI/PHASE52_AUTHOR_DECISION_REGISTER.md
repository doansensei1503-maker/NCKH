# SỔ QUYẾT ĐỊNH TÁC GIẢ — Phase 52

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức, mã định danh giữ nguyên tiếng Anh.
>
> **Phạm vi:** `15_Q1_RESEARCH_BLUEPRINT_VI/` — bộ khung SARC/APEX.
> **Cơ sở:** `SEMANTIC_CONSISTENCY_AUDIT.md` (Phase 51, vòng 3), commit nền tảng `2a58c00`.
>
> **Trạng thái tài liệu này:** **CHỜ TÁC GIẢ XÁC NHẬN — MỌI QUYẾT ĐỊNH PHỤ THUỘC TÁC GIẢ VẪN Ở `PENDING`.**
>
> **Trạng thái đề tài:** **không đổi** — vẫn là `CONDITIONAL GO` (`FINAL_` §12).

---

## 0. Nguyên tắc của Phase 52

Phase 52 là phase **đóng băng lý thuyết**, không phải phase nghiên cứu mới. Nó làm ba việc:

1. **Chuyển** các quyết định còn bỏ ngỏ của Phase 51 (Q1–Q8) thành một **sổ quyết định có cấu trúc**, để tác giả ký hoặc bác bỏ từng dòng.
2. **Khóa** định nghĩa toán học (10 định nghĩa) và **phân rã** proof obligations, để việc chứng minh không bắt đầu từ một định nghĩa mơ hồ.
3. **Lưu** các phản ví dụ và kiểm tra nhất quán, để các tài liệu không trôi khỏi nhau.

### 0.1. Quy tắc bất di bất dịch của Phase 52

| # | Quy tắc | Lý do |
|---|---|---|
| **R-52.1** | **Không** ghi quyết định của tác giả là `ACCEPTED` nếu tác giả chưa ký | Quyết định khoa học là việc của tác giả, không phải của agent |
| **R-52.2** | **Không** viết chứng minh thay tác giả | Phase 51 đã chỉ ra rằng chứng minh sai chiều còn tệ hơn không chứng minh |
| **R-52.3** | **Không** tạo số liệu thực nghiệm giả | Mọi số trong tài liệu này đều truy ngược được tới script cụ thể |
| **R-52.4** | **Không** đánh dấu định lý nào là `PROVEN` | T1–T4 và P1–P17 vẫn là `PROPOSED` sau Phase 52 |
| **R-52.5** | **Không** xóa hoặc ghi đè tài liệu Phase 51 | Lịch sử được giữ nguyên; Phase 52 chỉ **bổ sung** |
| **R-52.6** | Mọi thay đổi phải **có căn cứ truy vết được** | Mỗi sửa đổi trong `PHASE52_CONSISTENCY_REPORT.md` có mã lỗi + vị trí + lý do |
| **R-52.7** | Phân biệt rõ 5 mức bằng chứng (xem §0.2) | Xem §5 của tài liệu này |

### 0.2. Mức bằng chứng — định nghĩa chuẩn của Phase 52

> Bảng này là **chuẩn xuyên suốt** cho cả 6 tài liệu Phase 52.

| Mức | Định nghĩa | Ai quyết định | Ví dụ ở Phase 52 |
|---|---|---|---|
| **`PROVEN`** | Có lập luận toán học đầy đủ, hợp lệ, được kiểm tra từng bước | Chỉ tác giả | **Hiện chưa có mục nào** ở Phase 52. T1–T4, P1–P17 vẫn `PROPOSED` |
| **`TESTED`** | Đã kiểm chứng bằng máy trên tập mẫu hữu hạn; **không** suy ra tính đúng đắn nói chung | Script kiểm chứng | EQ52-1 (0/40 856), PO52-P2a (0/160 000), PO52-P3 (0/20 000) |
| **`SUPPORTED`** | Được bổ trợ bởi tài liệu trước đã công bố, hoặc bằng chứng cấu trúc | Tài liệu tham khảo | NP-completeness của Model B (Zhang et al. 2023 §III — `ESTABLISHED PRIOR ART`); giới hạn Sperner (P9) |
| **`UNVERIFIED`** | Có phát biểu nhưng **chưa** có bằng chứng nào — chờ kiểm chứng | — | P5 (checkability của `FRESH`), P6, P7, P8, T1–T4 |
| **`PENDING`** | Cần **quyết định khoa học** của tác giả — máy **không** quyết được | Tác giả | **Q1–Q8** trong tài liệu này |

> **Lưu ý quan trọng:** `TESTED` với tỉ lệ sai \(0/N\) **không** nâng lên `PROVEN`.
> Đây là đúng lỗi mà audit Phase 51 đã chỉ ra ở §5 ("Sai số của kiểm chứng ngẫu nhiên").

---

## 1. Bảng tổng quan Q1–Q8

| # | Quyết định | Lựa chọn | Khuyến nghị | Ưu tiên | Trạng thái | Người ký |
|---|---|---|---|---|---|---|
| **Q1** | Biến tóm tắt nào làm cơ sở | (a) một antichain **tối thiểu**; (b) một biến **upward-closed** | **(a)** | Rất cao | **`PENDING`** | ☐ |
| **Q2** | Phạm vi âm tính sound trong T1 | (a) chỉ âm tính; (b) cả hai chiều | **(b)** | Cao | **`PENDING`** | ☐ |
| **Q3** | Có nêu Model B là hướng tương lai không | (a) Có; (b) Không | **(a)** | Cao | **`PENDING`** | ☐ |
| **Q4** | Phạm vi tuyên bố tính mới | (a) Thu hẹp; (b) Giữ rộng | **(a)** | Rất cao | **`PENDING`** | ☐ |
| **Q5** | Có dùng `FRESH` theo chiều âm không | (a) Có; (b) Chỉ chiều dương | **(a)** | Cao | **`PENDING`** | ☐ |
| **Q6** | Ngân sách giờ cho giai đoạn sửa lại khung | (a) Không tính; (b) Phân bổ lại | **(a)** | Trung bình | **`PENDING`** | ☐ |
| **Q7** | Có thực hiện KC-1 (đối chiếu BFL) sớm không | (a) Có, tháng 1; (b) Trì hoãn | **(a)** | Cao | **`PENDING`** | ☐ |
| **Q8** | Quy ước đường đi không rỗng trong bài báo | (a) ≥ 1 cạnh; (b) xử lý riêng \(s=t\) | **(a)** | Rất cao | **`PENDING`** | ☐ |

> **Không quyết định nào ở Phase 51 đã được ghi `ACCEPTED`?** Đúng — audit Phase 51 §9 nêu rõ đây là
> những điểm *"không thể quyết được bằng kiểm chứng máy — chúng là lựa chọn khoa học, và tác giả
> phải xác nhận"*. Phase 52 **giữ nguyên** nguyên tắc đó. Một quyết định chỉ chuyển từ `PENDING`
> sang `ACCEPTED` khi có **ký hiệu của tác giả** ở cột "Người ký".
>
> **Khuyến nghị của agent KHÔNG phải quyết định của tác giả.** Cột "Khuyến nghị" ghi lại đánh giá
> kỹ thuật kèm căn cứ; nó **không** tự động chuyển trạng thái.

---

## 2. Q1 — Chọn biến tóm tắt nào làm cơ sở

### 2.1. Nội dung quyết định

Chọn biểu diễn tóm tắt nào được lưu trong chỉ mục, phục vụ **cả hai** chiều dương tính và âm tính sound.

### 2.2. Các lựa chọn

| | **(a) Antichain tối thiểu** | **(b) Tập upward-closed** |
|---|---|---|
| **Định nghĩa** | \(S[v] = \operatorname{amin}\bigl(\mathcal{F}[v]\bigr)\) | \(S^{\uparrow}[v] = \{C \subseteq \mathcal{L} : \exists A \in \mathcal{F}[v],\ A \subseteq C\}\) |
| **Phép kiểm tra** | **bao hàm ngược**: \(\exists\,x \in S[v],\ x \subseteq S\) | **thành viên**: \(S \in S^{\uparrow}[v]\) |
| **Chi phí truy vấn** | \(O(\lvert S[v]\rvert)\) | \(O(1)\) |
| **Kích thước** | \(\lvert S[v]\rvert \le \binom{\sigma}{\lfloor \sigma/2 \rfloor}\) (Sperner) | \(\lvert S^{\uparrow}[v]\rvert \le 2^{\sigma}\) — **không rút gọn** |
| **Rút gọn?** | **Có** | **Không** |

### 2.3. Bằng chứng ủng hộ

| # | Bằng chứng | Nguồn | Mức |
|---|---|---|---|
| **+1** | Cả hai chiều **đều đúng tuyệt đối** trên mẫu: (a) dương **0/30 861** sai, âm **0/14 251** sai; (b) dương **0/31 074** sai, âm **0/14 158** sai | `phase52_verify.py` — EQ52-3a/3b, EQ52-5a/5b | `TESTED` |
| **+2** | (a) rút gọn: kích thước bị chặn bởi Sperner → hệ số \(\kappa\) trong T2 nhỏ hơn hẳn theo asymptotic so với \(2^\sigma\) | `07_` §4.4 (P9, P9′) | `SUPPORTED` |
| **+3** | (b) cho tra cứu \(O(1)\) — thuận lợi cho runtime monitor | `07_` §4.1 | `SUPPORTED` |
| **+4** | Chỉ cần **một** biến → \(\kappa\) trong T2 chỉ bao hàm một biến (đánh đổi có lợi so với thiết kế hai biến của vòng 1) | `SEMANTIC_CONSISTENCY_AUDIT.md` §4.4 | `TESTED` |

### 2.4. Bằng chứng phản đối

| # | Bằng chứng | Nguồn | Mức |
|---|---|---|---|
| **−1** | **(a)** tốn \(O(\lvert S[v]\rvert)\) mỗi truy vấn — không phải \(O(1)\) | `07_` §4.1 | `SUPPORTED` |
| **−2** | **(b)** \(\lvert S^{\uparrow}[v]\rvert\) có thể bằng \(2^\sigma\) → hệ số bộ nhớ **tệ hơn hẳn** theo asymptotic; đây là lý do RB-1.x nhánh pivot | `SEMANTIC_CONSISTENCY_AUDIT.md` §6.4 | `SUPPORTED` |
| **−3** | **(b)** đòi hỏi biểu diễn đầy đủ \(2^\mathcal{L}\) → không thực tế khi \(\sigma\) lớn | Suy luận từ (−2) | `SUPPORTED` |
| **−4** | **Cả hai** lựa chọn đều **chưa** có chứng minh toán học cho tính đúng đắn nói chung | `PHASE52_PROOF_OBLIGATIONS.md` PO52-EQ1 | `UNVERIFIED` |

### 2.5. Hệ quả toán học

| Hệ quả | Mô tả |
|---|---|
| **Toán-1** | Chọn (a) → mọi phép kiểm tra phải dùng **bao hàm ngược**. Dùng phép **thành viên** trên \(S[v]\) là **sai** ở chiều dương: **20 776 / 31 310** mẫu (`phase52_verify.py` EQ52-4) |
| **Toán-2** | Chọn (a) → phải bỏ mọi phát biểu theo chiều **bao hàm** của P2/P4 (đó là chiều ngược với âm tính sound) |
| **Toán-3** | Chọn (b) → Sperner **không** áp dụng; \(\kappa\) phải chứa \(2^\sigma\) |
| **Toán-4** | Cả hai → đẳng ẫu (EQ52-1) là **mệnh đề định nghĩa**, không phải kết quả nghiên cứu. Vì vậy **không được** tuyên bố là đóng góp mới (`06_` N-17) |

### 2.6. Hệ quả đối với thuật toán

| Hệ quả | Mô tả |
|---|---|
| **TT-1** | Chọn (a) → phép cập nhật dùng **một** phép join trên antichain tối thiểu; join này **không** giữ bảo hàm theo \(\subseteq\) (vi phạm **14 644** lần trên 20 000 mẫu) → **không** dùng join đó để suy ra bảo hàm |
| **TT-2** | Chọn (b) → phép cập nhật phải duy trì tập upward-closed → chi phí cập nhật cao hơn, và phụ thuộc \(\sigma\) theo cấp số mũ |
| **TT-3** | Chọn (a) → `project` (chiếu xuống tập nhãn được phép) có chi phí \(O(\lvert S[v]\rvert)\), cần **định nghĩa rõ** (P11) |

### 2.7. Hệ quả đối với thực nghiệm

| Hệ quả | Mô tả |
|---|---|
| **TN-1** | Chọn (a) → phải đo \(\mathrm{CR}^{+}\) thực nghiệm để xác nhận việc dùng một biến tối thiểu **không** làm giảm \(\mathrm{CR}^{+}\) so với thiết kế tối đa. Đây là khoảng trống đã biết (`SEMANTIC_CONSISTENCY_AUDIT.md` §8 mục 8) |
| **TN-2** | Chọn (b) → phải đo bộ nhớ \(S^{\uparrow}[v]\) trên thực tế để chứng minh rằng nó **vượt** ngân sách \(B\) → K4b |
| **TN-3** | Cả hai → phải báo cáo **riêng** cột "kích thước biến tóm tắt" theo quy ước kế toán của `08_` §1.3 |

### 2.8. Khuyến nghị

> **Chọn (a) — một antichain tối thiểu.**

Lý do: (i) đáp ứng **cùng** yêu cầu về tính đúng đắn hai chiều như (b), với chi phí truy vấn chỉ chậm hơn \(O(1)\); (ii) là lựa chọn **duy nhất** cho phép hệ số \(\kappa\) trong T2 dựa trên Sperner; (iii) giữ đúng định hướng "ngân sách bộ nhớ là trục tối ưu" của đề tài. Chi phí của (a) là **đã đo được** — \(O(\lvert S[v]\rvert)\) — trong khi chi phí của (b) là **\(2^\sigma\)**, tức không khả thi khi \(\sigma\) lớn.

**Rủi ro nếu chọn (b):** K4b kích hoạt (biến upward-closed vượt ngân sách) → nhánh pivot theo `17_` §1.

### 2.9. Trạng thái

**`PENDING`** — chờ tác giả ký.

> **Ghi chú Phase 52:** Phase 51 đã chốt *khung* của Q1 (tức "biểu diễn amin là lựa chọn được khuyến nghị"),
> nhưng **chưa** có ký hiệu phê duyệt. Phase 52 giữ `PENDING` cho tới khi tác giả xác nhận — vì hệ số
> \(\kappa\) trong T2 phụ thuộc trực tiếp vào lựa chọn này, và T2 là một định lý.

---

## 3. Q2 — Phạm vi âm tính sound trong T1

### 3.1. Nội dung quyết định

T1 (Soundness) phát biểu kết luận gì: chỉ chiều âm tính, hay cả hai chiều?

### 3.2. Các lựa chọn

| | **(a) Chỉ âm tính** | **(b) Cả hai chiều** |
|---|---|---|
| **Phát biểu** | \(I(Q)=\mathsf{FALSE} \Rightarrow \neg\operatorname{Reach}_A(s,t,S)\) | Thêm: \(I(Q)=\mathsf{TRUE} \Rightarrow \operatorname{Reach}_A(s,t,S)\) |
| **Đòi hỏi** | Chỉ cần âm tính sound | Cần cả hai chiều |

### 3.3. Bằng chứng ủng hộ

| # | Bằng chứng | Nguồn | Mức |
|---|---|---|---|
| **+1** | Biến tối thiểu **đã đúng cả hai chiều** → lựa chọn (b) **không tốn thêm gì** về mặt cấu trúc | `phase52_verify.py` EQ52-3a/3b | `TESTED` |
| **+2** | Đẳng ẫu EQ52-1 là **một** mệnh đề duy nhất phục vụ **cả hai** chiều → giảm số mệnh đề phải chứng minh | `PHASE52_FORMAL_DEFINITIONS_VI.md` §4 | `TESTED` |
| **+3** | Chọn (b) → phát biểu T1 **mạnh hơn**, và mạnh hơn là tốt cho reviewer | `07_` §3.1 | `SUPPORTED` |

### 3.4. Bằng chứng phản đối

| # | Bằng chứng | Nguồn | Mức |
|---|---|---|---|
| **−1** | Chọn (b) → phải chứng minh thêm chiều dương → tăng khối lượng chứng minh, và **chiều dương phụ thuộc `FRESH` mạnh hơn** (một đường đi thỏa có thể xuất hiện *sau* \(\tau(s)\)) | `07_` §3.3 (P6, P7) | `SUPPORTED` |
| **−2** | Cả hai chiều đều **chưa** có chứng minh; phạm vi rộng hơn → rủi ro RB-1.4 lớn hơn | `PHASE52_PROOF_OBLIGATIONS.md` PO52-T1 | `UNVERIFIED` |
| **−3** | Chọn (b) → nếu chiều dương **thất bại**, kết quả âm vẫn dùng được cho chứng nhận âm; chọn (a) cho phạm vi an toàn hơn nếu không chứng minh được | Suy luận chiến lược | `SUPPORTED` |

### 3.5. Hệ quả toán học

| Hệ quả | Mô tả |
|---|---|
| **Toán-1** | Chọn (b) → EQ52-1 phải được chứng minh **cho cả hai chiều** (tức đẳng ẫu đầy đủ, không chỉ một chiều) |
| **Toán-2** | Chọn (b) → chiều dương của T1 phụ thuộc chuỗi `FRESH` → **P6** và **P7** trở thành bắt buộc, không phải tùy chọn |
| **Toán-3** | Chọn (a) → vẫn phải chứng minh EQ52-1 theo chiều âm, tức **một chiều** của đẳng ẫu |

### 3.6. Hệ quả đối với thuật toán

| Hệ quả | Mô tả |
|---|---|
| **TT-1** | Chọn (b) → thuật toán phải trả `TRUE` **chỉ** khi chắc chắn; nếu không chắc chắn phải trả `UNKNOWN`, không được trả `TRUE` (vi phạm = dương tính giả) |
| **TT-2** | Chọn (a) → thuật toán được phép trả `TRUE` khi nghi ngờ (chỉ cần đảm bảo không có âm tính giả) → `CR^{+}` có thể cao hơn |
| **TT-3** | Chọn (b) → cần cơ chế `FRESH` **đầy đủ** để phân biệt "chắc chắn có" với "có thể có" |

### 3.7. Hệ quả đối với thực nghiệm

| Hệ quả | Mô tả |
|---|---|
| **TN-1** | Chọn (b) → phải đo **cả hai** tỉ lệ: FNR (âm tính giả) và FPR (dương tính giả). Bảng kết quả phải có **hai** cột lỗi, không chỉ một |
| **TN-2** | Chọn (a) → chỉ cần cột FNR; nhưng **phải nêu rõ** trong bài báo rằng dương tính giả là **được phép** |
| **TN-3** | Chọn (b) → ngưỡng PASS của RQ1 (`17_` §6) phải được bổ sung điều kiện FPR = 0 |

### 3.8. Khuyến nghị

> **Chọn (b) — cả hai chiều.**

Lý do: biến tối thiểu đã cho cả hai chiều **với cùng một phép kiểm tra** (bao hàm ngược), nên lựa chọn (b) **không tốn thêm cấu trúc nào**. Hơn nữa, đẳng ẫu EQ52-1 là **một** mệnh đề duy nhất: chứng minh đầy đủ nó tự động cho cả hai chiều — nên chi phí chứng minh của (b) **bằng** (a), không lớn hơn.

**Điều kiện:** nếu tác giả ký (b) nhưng không chứng minh được P6/P7 (bổ đề về đường đi mới), thì phải **ghi rõ** trong bài báo rằng chỉ chiều âm được chứng minh. Đây là một quyết định **phụ thuộc** Q5.

### 3.9. Trạng thái

**`PENDING`** — chờ tác giả ký. **Phụ thuộc Q5.**

---

## 4. Q3 — Có nêu Model B là "hướng tương lai" trong bài báo không

### 4.1. Nội dung quyết định

Bài báo có nêu rõ Model B (đường đi phải **chứa đủ** tập nhãn bắt buộc) và giới hạn của nó không?

### 4.2. Các lựa chọn

| | **(a) Có, nêu tường minh** | **(b) Không** |
|---|---|---|
| **Nội dung** | Mục "Giới hạn đã biết" nêu: Model B là NP-complete trên DAG; bản rút gọn của Model B trùng Model A; đề tài **không** giải quyết Model B | Im lặng |

### 4.3. Bằng chứng ủng hộ

| # | Bằng chứng | Nguồn | Mức |
|---|---|---|---|
| **+1** | `02_` §2.4 và `03_` §8.4 **đã yêu cầu** nêu tường minh — bỏ qua sẽ là mâu thuẫn nội bộ bộ khung | `02_`, `03_` | `SUPPORTED` |
| **+2** | Model B (không rút gọn) là **NP-complete** trên DAG → giải thích *cấu trúc* tại sao chọn Model A | `03_` §1.1 (Zhang et al. 2023 §III) | `SUPPORTED` — `ESTABLISHED PRIOR ART` |
| **+3** | Model B **đã** có antichain theo chiều tối thiểu (kiểm chứng 0/5000 sai) → nếu im lặng, reviewer có thể nghi ngờ đề tài cố ý che giấu | `SEMANTIC_CONSISTENCY_AUDIT.md` §4.3 | `TESTED` |
| **+4** | Rủi ro R-N-03: reviewer hỏi "Model B đâu?" trong vòng phản hồi đầu tiên | `17_` §2 | `SUPPORTED` |

### 4.4. Bằng chứng phản đối

| # | Bằng chứng | Nguồn | Mức |
|---|---|---|---|
| **−1** | Nêu Model B làm **tăng** không gian mà reviewer phải đọc → có thể làm loãng thông điệp chính | Suy luận chiến lược | `SUPPORTED` |
| **−2** | Rủi ro ngược lại: nêu **quá nhiều** về Model B có thể bị hiểu là đề tài *"giải quyết nửa vời"* bài toán | R-N-03 | `SUPPORTED` |
| **−3** | Bản rút gọn của Model B **trùng** Model A → tuyên bố "chúng tôi không giải quyết Model B" phải được diễn đạt chính xác (không phải "Model B khác hẳn") | `SEMANTIC_CONSISTENCY_AUDIT.md` §3.1 | `SUPPORTED` |

### 4.5. Hệ quả toán học

| Hệ quả | Mô tả |
|---|---|
| **Toán-1** | Chọn (a) → bài báo phải phân biệt rõ **bản rút gọn** (≡ Model A) và **bản đầy đủ** (NP-complete) của Model B. Nói "Model B là NP-complete" mà không có tiêu chí rút gọn là **mâu thuẫn nội bộ** |
| **Toán-2** | Chọn (a) → phải **không** lặp lại tuyên bố đã bị bác bỏ "Model B không dùng được antichain" (R-N-09) |

### 4.6. Hệ quả đối với thuật toán

| Hệ quả | Mô tả |
|---|---|
| **TT-1** | Chọn (a) → thuật toán **giữ nguyên** thiết kế Model A; chỉ thêm một đoạn giới hạn trong phần thảo luận |
| **TT-2** | Chọn (a) → **không** được mở rộng prototype sang Model B (nằm ngoài phạm vi, và sẽ tốn thời gian của 1.950 giờ) |

### 4.7. Hệ quả đối với thực nghiệm

| Hệ quả | Mô tả |
|---|---|
| **TN-1** | Chọn (a) → **không** cần oracle riêng cho Model B; hai oracle hiện có (`12_` §1.2) là **hai hiện thực của Model A** — phải nói rõ để không gây hiểu nhầm |
| **TN-2** | Chọn (a) → không cần thêm workload cho Model B → giữ nguyên 1.950 giờ |

### 4.8. Khuyến nghị

> **Chọn (a) — có, nêu tường minh.**

Lý do: `02_` §2.4 và `03_` §8.4 **đã yêu cầu**; bỏ qua tạo mâu thuẫn nội bộ trong chính bộ khung; và R-N-03 cho thấy đây là câu hỏi reviewer gần như chắc chắn. Chi phí: **một đoạn văn**, không tốn thời gian nghiên cứu.

**Lưu ý diễn đạt bắt buộc:** phải nói *"Model B (bản đầy đủ) là NP-complete trên DAG; bản rút gọn tương đương Model A; đề tài giải quyết Model A"*.

### 4.9. Trạng thái

**`PENDING`** — chờ tác giả ký.

---

## 5. Q4 — Phạm vi tuyên bố tính mới

### 5.1. Nội dung quyết định

Tuyên bố tính mới của đề tài giới hạn ở tầng nào?

### 5.2. Các lựa chọn

| | **(a) Thu hẹp theo `SEMANTIC_CONSISTENCY_AUDIT.md` §6.3** | **(b) Giữ rộng như cũ** |
|---|---|---|
| **Ngữ nghĩa** | **Không** có tính mới (có tiền lệ: DLCR, Chen & Singh, Landmark, P2H+) | Tuyên bố ngữ nghĩa là mới |
| **Âm tính sound + một phần** | Tính mới nằm ở **tổ hợp** này | Tuyên bố riêng lẻ |
| **Bất biến U1 + âm tính sound** | **Khoảng trống thật** — U1 chưa được khai thác cho âm tính sound | (không tách) |
| **Bộ nhớ là tham số tối ưu** | **Khoảng trống thật** | (không tách) |

### 5.3. Bằng chứng ủng hộ

| # | Bằng chứng | Nguồn | Mức |
|---|---|---|---|
| **+1** | Ngữ nghĩa Model A **đã** có tiền lệ dày → tuyên bố mới ở tầng ngữ nghĩa là sai | `SEMANTIC_CONSISTENCY_AUDIT.md` §6.3 | `SUPPORTED` |
| **+2** | Biến tóm tắt tối thiểu là **kỹ thuật chuẩn hoá**, không phải phát minh → phải nêu rõ | `SEMANTIC_CONSISTENCY_AUDIT.md` §6.3 | `SUPPORTED` |
| **+3** | Tuyên bố rộng sẽ bị bác bỏ ở KC (kill criteria) → rủi ro mất toàn bộ 1.950 giờ | `17_` §1 (K6) | `SUPPORTED` |
| **+4** | R-S-03 ("Tuyên bố novelty quá mạnh") được xếp **Tác động: Rất cao** | `17_` §8 | `SUPPORTED` |

### 5.4. Bằng chứng phản đối

| # | Bằng chứng | Nguồn | Mức |
|---|---|---|---|
| **−1** | Chọn (a) → phạm vi tuyên bố **hẹp hơn** → đóng góp trông **nhỏ hơn** → giảm xác suất nhận bài | Suy luận chiến lược | `SUPPORTED` |
| **−2** | Chọn (a) → nếu thực sự không có gì mới ở tầng ngữ nghĩa, thì **toàn bộ** đề tài có thể thuộc về "engineering report" | R-N-05 | `SUPPORTED` |
| **−3** | Tuyên bố rộng có thể **thu hút** reviewer đúng chuyên môn → tăng cơ hội nhận bài | Suy luận chiến lược | `SUPPORTED` |

### 5.5. Hệ quả toán học

| Hệ quả | Mô tả |
|---|---|
| **Toán-1** | Chọn (a) → **không được** đánh dấu bất kỳ mệnh đề nào là `PROVEN` chỉ vì nó "hiển nhiên" — mệnh đề hiển nhiên vẫn là `PROVEN` chỉ khi đã viết lập luận đầy đủ |
| **Toán-2** | Chọn (a) → tuyên bố "biến tóm tắt tối thiểu" phải kèm nhãn **chuẩn hoá** (normalisation), không phải **đóng góp** (`06_` N-17) |

### 5.6. Hệ quả đối với thuật toán

| Hệ quả | Mô tả |
|---|---|
| **TT-1** | Chọn (a) → thuật toán vẫn giữ nguyên; chỉ thay đổi **cách mô tả** trong phần đóng góp |
| **TT-2** | Chọn (a) → phần "đóng góp chính" phải là **một** trong: (i) đặc tả `FRESH` + âm tính sound; (ii) đặc trưng \(\mathcal{F}(B)\); (iii) cơ chế tăng dần âm tính sound. Phải cam kết bằng văn bản (`17_` R-N-05) |

### 5.7. Hệ quả đối với thực nghiệm

| Hệ quả | Mô tả |
|---|---|
| **TN-1** | Chọn (a) → mọi bảng kết quả phải kèm **cột "giới hạn"** nêu lớp đồ thị, \(\sigma\), họ chính sách đo được |
| **TN-2** | Chọn (a) → **không** được dùng các từ "lần đầu tiên", "chưa ai làm" (`17_` §9 mục 8) |

### 5.8. Khuyến nghị

> **Chọn (a) — thu hẹp theo §6.3.**

Lý do: đây là quyết định **không có giá trị đánh đổi nào** theo hướng khác. Chọn (b) không làm tăng
tính đúng đắn — nó chỉ làm tăng rủi ro bị bác bỏ ở KC (K6), mà KC kích hoạt thì mất toàn bộ đề tài.
Ngược lại, chọn (a) **giữ** được đóng góp ở đúng chỗ nó còn thật (tổ hợp âm tính sound + một phần
+ U1 + ngân sách bộ nhớ).

**Khuyến nghị kèm theo (đề xuất, tác giả cân nhắc):** chọn (a) **và** đồng thời nêu rõ trong abstract
rằng phần ngữ nghĩa là *chuan hoá*, còn phần đóng góp là *tổ hợp*. Cách này trung thực hơn và
thường được reviewer đánh giá cao hơn tuyên bố rộng.

### 5.9. Trạng thái

**`PENDING`** — chờ tác giả ký.

---

## 6. Q5 — Có dùng `FRESH` theo chiều âm không

### 6.1. Nội dung quyết định

Vị từ `FRESH` phải phát biểu theo chiều nào?

### 6.2. Các lựa chọn

| | **(a) Theo chiều âm** | **(b) Chỉ chiều dương** |
|---|---|---|
| **Phát biểu** | \(\mathrm{FRESH} \Rightarrow\) **không có** đường đi \(s\leadsto t\) **mới** nào thỏa \(\Lambda(\pi)\subseteq P\), \(P\in\mathcal{P}\) | \(\mathrm{FRESH} \Rightarrow\) có đường đi thỏa mới |
| **Dùng cho** | Chứng nhận `FALSE` | Chứng nhận `TRUE` |

### 6.3. Bằng chứng ủng hộ

| # | Bằng chứng | Nguồn | Mức |
|---|---|---|---|
| **+1** | **Bắt buộc** cho F-01/F-03: nếu `FRESH` không theo chiều âm thì chỉ mục **không** chứng nhận được âm tính → mất toàn bộ RQ1 | `07_` §2 (P5) | `SUPPORTED` |
| **+2** | `FRESH` phải khớp **đúng chiều toán học** của Mô hình A: \(\Lambda(\pi)\subseteq P\) — cùng chiều với biến tóm tắt tối thiểu | `07_` §2 (đính chính Phase 51) | `SUPPORTED` |
| **+3** | Chọn (b) → nghĩa là **mất** âm tính sound, tức mất đúng cái mà cả đề tài hướng tới | `05_` H1-b | `SUPPORTED` |
| **+4** | `FRESH` theo chiều âm là hướng được ưu tiên (cơ chế (a): đuôi epoch + kiểm tra đuôi) | `04_` §1.4 | `SUPPORTED` |

### 6.4. Bằng chứng phản đối

| # | Bằng chứng | Nguồn | Mức |
|---|---|---|---|
| **−1** | Chiều âm là **chiều khó hơn**: phải chứng minh *không có* đường đi thỏa mới, tức cần P6/P7 — hai bổ đề **chưa tồn tại** | `07_` §3.3 | `SUPPORTED` |
| **−2** | Chi phí kiểm tra chiều âm cao hơn (phải quét đuôi) → có thể ≥ chi phí fallback → `CR^{+}` mất ý nghĩa | `04_` §1.4 | `SUPPORTED` |
| **−3** | Chưa có **bất kỳ** chứng minh nào cho P5 → đây là bổ đề **rủi ro cao nhất** trong toàn bộ khung | `07_` §2 | `UNVERIFIED` |

### 6.5. Hệ quả toán học

| Hệ quả | Mô tả |
|---|---|
| **Toán-1** | Chọn (a) → P5 phải phát biểu: với mọi \(\pi\) thỏa trong \(G_t\setminus G_{\tau(s)}\) thì \(\Lambda(\pi)\nsubseteq P\) cho **mọi** \(P\in\mathcal{P}\) |
| **Toán-2** | Chọn (a) → T1 phụ thuộc P5, P6, P7 — ba mệnh đề **chưa có** |
| **Toán-3** | Chọn (a) → bổ đề P6 ("đường đi mới chỉ qua đuôi") là **bắt buộc**, không phải tùy chọn |

### 6.6. Hệ quả đối với thuật toán

| Hệ quả | Mô tả |
|---|---|
| **TT-1** | Chọn (a) → phải triển khai cơ chế (a) "tóm tắt có phiên bản": giữ \(S[s]\) cùng đuôi chèn từ \(\tau(s)\) |
| **TT-2** | Chọn (a) → cơ chế (b) "kiểm chứng lười" và (c) "làm yếu bảo đảm" **bị loại** — cơ chế (c) đã bị loại vì phá vỡ bảo đảm an ninh, cơ chế (b) vì làm \(\mathrm{CR}^{+}\) phụ thuộc workload (dạng D-6) |
| **TT-3** | Chọn (a) → `FRESH` phải là hàm của \((s,\mathcal{P},\log)\), **không** chỉ của đồ thị → điều kiện 3 của P5 |

### 6.7. Hệ quả đối với thực nghiệm

| Hệ quả | Mô tả |
|---|---|
| **TN-1** | Chọn (a) → phải đo **chi phí `FRESH`** (bảng T-F) trên ≥3 kích thước đồ thị, và so sánh với chi phí fallback |
| **TN-2** | Chọn (a) → phải có **phép thử policy-relativity**: cùng đồ thị, hai chính sách khác nhau → `FRESH` phải cho kết quả **khác nhau** |
| **TN-3** | Chọn (a) → phải đếm số lần `FRESH` trả TRUE **sai** (có đường đi thỏa mới) — đây là điều kiện bác bỏ RB-1.3 |

### 6.8. Khuyến nghị

> **Chọn (a) — theo chiều âm.**

Lý do: lựa chọn (b) **loại bỏ** chính cái mà đề tài hướng tới — RQ1 là "chứng nhận âm tính sound".
Với (b), RQ1 không còn tồn tại. Đây không phải đánh đổi, mà là **tương đương với việc dừng đề tài**.

**Cảnh báo phải nói kèm:** đây là quyết định **rủi ro cao nhất** trong toàn bộ đề tài. Nó kéo theo
P5, P6, P7 — ba mệnh đề **chưa có**. Nếu không chứng minh được, nhánh RB-1.3 kích hoạt: phải **từ bỏ
chứng nhận âm tính** và hạ bài báo xuống "bảo đảm giảm chặn" — phải nêu rõ trong bài báo.

### 6.9. Trạng thái

**`PENDING`** — chờ tác giả ký. **Phụ thuộc Q2.**

---

## 7. Q6 — Ngân sách giờ cho giai đoạn sửa lại khung

### 7.1. Nội dung quyết định

Thời gian dùng để sửa lại bộ khung (Phase 51 và Phase 52) có tính vào 1.950 giờ không?

### 7.2. Các lựa chọn

| | **(a) Không tính** | **(b) Phân bổ lại** |
|---|---|---|
| **Cơ chế** | Xem là công việc chuẩn bị, không phải nghiên cứu | Trích một phần từ ngân sách nghiên cứu |

### 7.3. Bằng chứng ủng hộ

| # | Bằng chứng | Nguồn | Mức |
|---|---|---|---|
| **+1** | Sửa khung **không phải nghiên cứu** — không tạo ra kết quả khoa học mới | Nguyên tắc chung | `SUPPORTED` |
| **+2** | Nếu tính vào, ngân sách nghiên cứu thực sự co lại → tăng rủi ro R-TM-05 ("Hết giờ trước khi đạt ngưỡng", tác động **Rất cao**) | `17_` §8 | `SUPPORTED` |
| **+3** | Phase 51 phát hiện lỗ hổng nghiêm trọng trong **cơ sở lý thuyết** của T1 → sửa là **bắt buộc**, không phải tùy chọn | `SEMANTIC_CONSISTENCY_AUDIT.md` §0 | `SUPPORTED` |

### 7.4. Bằng chứng phản đối

| # | Bằng chứng | Nguồn | Mức |
|---|---|---|---|
| **−1** | Không tính → có thể bị xem là **lập hục** thời gian; người đọc bản thảo cuối cùng sẽ không thấy Phase 51–52 | Suy luận | `SUPPORTED` |
| **−2** | Phải **nêu rõ** trong bài báo rằng đã dành thời gian cho việc này — nếu im lặng, có thể bị hiểu là số liệu bị chọn lọc | `SEMANTIC_CONSISTENCY_AUDIT.md` §9 Q6 | `SUPPORTED` |

### 7.5. Hệ quả toán học

Không có hệ quả trực tiếp. Đây là quyết định **quản trị dự án**, không ảnh hưởng nội dung toán học.

### 7.6. Hệ quả đối với thuật toán

Không có.

### 7.7. Hệ quả đối với thực nghiệm

| Hệ quả | Mô tả |
|---|---|
| **TN-1** | Chọn (a) → phải ghi trong bài báo một câu giải thích (không cần đưa vào abstract) |

### 7.8. Khuyến nghị

> **Chọn (a) — không tính vào 1.950 giờ.**

Lý do: sửa lại một lỗ hổng trong đặc tả là **chi phí để bắt đầu nghiên cứu đúng**, không phải chi phí
nghiên cứu. Tính vào sẽ làm giảm ngân sách cho phần khó nhất (chứng minh T1) — phần đang bị rủi ro
RB-1.4 và RB-3.2.

**Điều kiện bắt buộc:** phải **ghi rõ** trong bài báo rằng một phần thời gian đã dùng để kiểm toán
và chuẩn hoá đặc tả. Đây là điều kiện của chính khuyến nghị (a) — không thể vừa không tính vừa
không nói.

### 7.9. Trạng thái

**`PENDING`** — chờ tác giả ký.

---

## 8. Q7 — Có thực hiện KC-1 (đối chiếu BFL) sớm không

### 8.1. Nội dung quyết định

Đọc và đối chiếu điều kiện soundness của **họ BFL** (để xem T1 có chỉ là kết quả đã biết) — thực hiện
trong tháng 1 hay trì hoãn?

### 8.2. Các lựa chọn

| | **(a) Có, tháng 1** | **(b) Trì hoãn** |
|---|---|---|
| **Thời điểm** | Trước khi viết oracle | Sau khi viết oracle |
| **Chi phí** | 4–6 giờ đọc | — |

### 8.3. Bằng chứng ủng hộ

| # | Bằng chứng | Nguồn | Mức |
|---|---|---|---|
| **+1** | KC-1 là **điểm rủi ro lớn nhất** về đóng góp: nếu điều kiện soundness của BFL **tương đương** `FRESH` → T1 là kết quả đã biết | `07_` §3.7 | `SUPPORTED` |
| **+2** | Nếu KC-1 cho thấy T1 là kết quả đã biết, **toàn bộ kế hoạch chứng minh phải đổi** → viết oracle trước là lãng phí thời gian | `07_` §9 | `SUPPORTED` |
| **+3** | `07_` §9 xếp họ BFL là **mục 1** trong ưu tiên đọc, **trước cả** viết oracle | `07_` §9 | `SUPPORTED` |
| **+4** | Chỉ mất 4–6 giờ trong tổng 1.950 giờ (~0,3 %) | `07_` §9 | `SUPPORTED` |

### 8.4. Bằng chứng phản đối

| # | Bằng chứng | Nguồn | Mức |
|---|---|---|---|
| **−1** | Trì hoãn → có thể viết oracle/harness trước, tạo cảm giác "đã tiến xa" → nhưng nếu KC-1 fail thì công sức đó **không còn dùng được** cho bài báo chính | `07_` §9 | `SUPPORTED` |
| **−2** | KC-1 có thể **không** kết luận được dứt khoát (điều kiện BFL mơ hồ) → 6 giờ có thể không đủ | `07_` §9 (ước lượng 4–6 giờ) | `SUPPORTED` |

### 8.5. Hệ quả toán học

| Hệ quả | Mô tả |
|---|---|
| **Toán-1** | Chọn (a) → T1 chỉ có giá trị khoa học nếu **không** phải hệ quả tức thì của định lý đã biết. KC-1 là phép kiểm tra điều đó |
| **Toán-2** | Chọn (b) → có nguy cơ viết cả một bài chứng minh T1 rồi mới phát hiện nó là mệnh đề định nghĩa (KC-2) |

### 8.6. Hệ quả đối với thuật toán

| Hệ quả | Mô tả |
|---|---|
| **TT-1** | Chọn (a) → **thứ tự** công việc tháng 1: KC-1 → oracle → harness. Đảo thứ tự này là rủi ro R-I-03 |
| **TT-2** | Chọn (a) → không viết mã prototype nào cho tới khi KC-1 có kết luận |

### 8.7. Hệ quả đối với thực nghiệm

| Hệ quả | Mô tả |
|---|---|
| **TN-1** | Chọn (a) → chi phí 4–6 giờ phải được ghi vào bảng ngân sách tháng 1 |

### 8.8. Khuyến nghị

> **Chọn (a) — thực hiện trong tháng 1, trước khi viết oracle.**

Lý do: đây là quyết định với **tỷ lệ lợi ích/chi phí cao nhất** trong toàn bộ đề tài — 4–6 giờ
(0,3 % ngân sách) để loại trừ rủi ro làm mất toàn bộ đóng góp. Mọi quyết định khác trong Phase 52
đều có thể đảo ngược với chi phí nhỏ hơn; quyết định này thì không.

**Lưu ý:** KC-1 **không** phải "kiểm tra trùng lặp" theo nghĩa sao chép văn bản — nó là kiểm tra
**điều kiện soundness có tương đương `FRESH` hay không**. Đây là bài tập toán học, không phải tra cứu.

### 8.9. Trạng thái

**`PENDING`** — chờ tác giả ký.

---

## 9. Q8 — Quy ước đường đi không rỗng trong bài báo

### 9.1. Nội dung quyết định

Trong bài báo, quy ước về đường đi rỗng được phát biểu thế nào?

### 9.2. Các lựa chọn

| | **(a) Chốt ≥ 1 cạnh** | **(b) Xử lý riêng trường hợp \(s=t\)** |
|---|---|---|
| **Cách phát biểu** | Mọi đường đi trong định nghĩa có ít nhất một cạnh; nói rõ trong §Định nghĩa | Định nghĩa chung cho phép đường đi rỗng; thêm điều kiện riêng cho \(s=t\) |
| **Hệ quả** | \(s=t\) → không có đường đi hợp lệ → trả `FALSE` | Phải định nghĩa "chu trình" và ngữ nghĩa đường đi rỗng |

### 9.3. Bằng chứng ủng hộ

| # | Bằng chứng | Nguồn | Mức |
|---|---|---|---|
| **+1** | Đường đi rỗng có \(\Lambda=\emptyset\subseteq S\) cho **mọi** \(S\) → **không tồn tại** truy vấn âm nào → âm tính sound **vô nghĩa** | `SEMANTIC_CONSISTENCY_AUDIT.md` §2.4 | `SUPPORTED` |
| **+2** | Kiểm chứng máy: ở chế độ bao gồm đường đi rỗng, số trường hợp âm là **0/6 000** | `phase51_verify_v2.py` | `TESTED` |
| **+3** | Kiểm chứng Phase 52 độc lập: `amin(F[v])` chứa `{}` ở **3 000 / 3 000** họ giả thiết khi bật đường đi rỗng → E-11 bị vô hiệu | `phase52_verify.py` EQ52-2b | `TESTED` |
| **+4** | Trong DAG, đường đi rỗng là **duy nhất** cách có \(s=t\) → với quy ước ≥ 1 cạnh, E-1 xử lý dứt điểm: **0/3 000** vi phạm | `phase52_verify.py` E-1 | `TESTED` |
| **+5** | Đã được ghi thành E-9, E-10, E-11, E-12 trong `07_` và là quy ước **dùng chung** cho oracle lẫn chỉ mục | `07_` §3.5 | `SUPPORTED` |
| **+6** | Phase 51 đã sửa mã giả oracle (M-5) theo đúng quy ước này → chọn (a) là **nhất quán** với mã đã có | `SEMANTIC_CONSISTENCY_AUDIT.md` §2.5 | `SUPPORTED` |

### 9.4. Bằng chứng phản đối

| # | Bằng chứng | Nguồn | Mức |
|---|---|---|---|
| **−1** | Chọn (a) → trường hợp \(s=t\) trả `FALSE` **dù** người dùng có thể coi là "luồng tự thân là an toàn" → có thể gây nhầm lẫn khi đọc ứng dụng | `07_` E-1 | `SUPPORTED` |
| **−2** | Chọn (b) → định nghĩa phức tạp hơn, phải định nghĩa thêm "chu trình" trong ngữ cảnh DAG (vốn không có) → tăng tải cho người đọc | Suy luận | `SUPPORTED` |
| **−3** | Chọn (b) → nguy cơ **quay lại** vấn đề "không tồn tại truy vấn âm" nếu định nghĩa chu trình không chặt | Suy luận | `SUPPORTED` |
| **−4** | **Quan trọng:** trong DAG, \(s=t\) **không** có đường đi hợp lệ theo quy ước ≥ 1 cạnh, nhưng `oracle_A` đã được sửa để đếm cạnh \(k\ge1\). Chọn (b) sẽ **đòi lại** thay đổi mã oracle | `SEMANTIC_CONSISTENCY_AUDIT.md` §2.5 | `SUPPORTED` |

### 9.5. Hệ quả toán học

| Hệ quả | Mô tả |
|---|---|
| **Toán-1** | Chọn (a) → \(\Lambda(\pi)\neq\emptyset\) cho mọi đường đi hợp lệ → mọi phần tử của \(S[v]\) **không rỗng** → E-9 cho kết quả `FALSE` **đúng** |
| **Toán-2** | Chọn (a) → \(\mathcal{F}[v]\) không chứa \(\emptyset\) → đẳng ẫu EQ52-1 **giữ nguyên** |
| **Toán-3** | Chọn (a) → trường hợp \(s=t\) không cần định nghĩa "chu trình" — **đơn giản hóa** ngữ nghĩa |
| **Toán-4** | Chọn (b) → phải định nghĩa lại ngữ nghĩa đường đi (cho phép rỗng) → mọi mệnh đề phải viết lại với điều kiện bổ sung |

### 9.6. Hệ quả đối với thuật toán

| Hệ quả | Mô tả |
|---|---|
| **TT-1** | Chọn (a) → oracle và chỉ mục dùng **cùng** quy ước → mọi kết luận thực nghiệm đáng tin |
| **TT-2** | Chọn (a) → tiêu chí kiểm tra OC-3 (\(s=t\Rightarrow\) `FALSE`) và **OC-3b** (\(s=t\) và có chu trình qua \(s\) → `TRUE`) là **bất khả thi trong DAG** → OC-3b phải được ghi là "trường hợp không xảy ra trong DAG" |
| **TT-3** | Chọn (b) → mã oracle phải viết lại từ đầu → rủi ro R-N-10 tái kích hoạt |

### 9.7. Hệ quả đối với thực nghiệm

| Hệ quả | Mô tả |
|---|---|
| **TN-1** | Chọn (a) → **phải** có phép kiểm tra "số truy vấn âm > 0" trên mọi workload — đây là phát hiện sớm (R-N-10) |
| **TN-2** | Chọn (a) → OC-3 trong ma trận kiểm thử trả `FALSE` — phải kiểm tra oracle đã được sửa đúng |
| **TN-3** | Chọn (b) → ma trận kiểm thử phải thêm các trường hợp \(s=t\) với chu trình → tăng khối lượng oracle |

### 9.8. Khuyến nghị

> **Chọn (a) — chốt quy ước ≥ 1 cạnh, và nói rõ trong §Định nghĩa.**

Lý do: đây là quy ước mà **toàn bộ** kết quả kiểm chứng của Phase 51 và Phase 52 đã dùng. Chọn (b)
sẽ làm **vô hiệu** các con số đó và buộc viết lại oracle. Về mặt toán học, (a) là lựa chọn
**duy nhất không làm hỏng gì**: nó biến một vấn đề về nghĩa (đường đi rỗng thỏa mọi chính sách) thành
một quy ước rõ ràng.

**Bổ sung đề xuất (theo khuyến nghị của audit Phase 51):** trường hợp \(s=t\) nên được xử lý như
**một truy vấn riêng** trong phần ứng dụng — không phải bằng đường đi rỗng. Về mặt toán học vẫn
chọn (a), nhưng bài báo nên giải thích rõ hành vi này cho người đọc ứng dụng.

### 9.9. Trạng thái

**`PENDING`** — chờ tác giả ký.

---

## 10. Những quyết định **không** nằm trong Q1–Q8

Các mục dưới đây đã được **chốt** ở Phase 51 và **không** cần tác giả ký lại, nhưng Phase 52 ghi lại
để sổ quyết định là đầy đủ:

| # | Quyết định | Nội dung | Trạng thái | Nguồn |
|---|---|---|---|---|
| **AD-1** | **Giữ Mô hình A** | \(\Lambda(\pi)\subseteq S\) | **CHỐT** — không phải `DECISION_PENDING` | `SEMANTIC_CONSISTENCY_AUDIT.md` §6.1 |
| **AD-2** | **Không khôi phục Model B** thành mô hình chính | Model B (bản đầy đủ) NP-complete trên DAG | **CHỐT** | `SEMANTIC_CONSISTENCY_AUDIT.md` §6.2 |
| **AD-3** | **Không** lặp lại tuyên bố "Model B không dùng được antichain" | Đã bị bác bỏ (0/5000 sai) | **CHỐT** | `SEMANTIC_CONSISTENCY_AUDIT.md` §4.3, R-N-09 |
| **AD-4** | **Không** tuyên bố ngữ nghĩa Model A là tính mới | Có tiền lệ dày | **CHỐT** | `SEMANTIC_CONSISTENCY_AUDIT.md` §6.3 |
| **AD-5** | **Không** đánh dấu định lý nào là `PROVEN` | T1–T4, P1–P17 vẫn `PROPOSED` | **CHỐT** | `07_` §0, R-52.4 |
| **AD-6** | **Không** tạo số liệu thực nghiệm giả | Mọi số đều truy ngược được tới script | **CHỐT** | R-52.3 |
| **AD-7** | **Không** ghi đè tài liệu Phase 51 | Lịch sử được giữ | **CHỐT** | R-52.5 |

---

## 11. Hệ quả của việc Q1–Q8 còn `PENDING`

Trong khi chờ tác giả ký, các tài liệu Phase 52 **phải** được viết theo các giả định sau, và **mọi
giả định đó phải được ghi rõ**:

| # | Giả định tạm | Trạng thái | Nếu tác giả chọn khác |
|---|---|---|---|
| **A-1** | Biến tóm tắt là **antichain tối thiểu** \(S[v]=\operatorname{amin}(\mathcal{F}[v])\), phép kiểm tra là **bao hàm ngược** | Theo khuyến nghị Q1(a) | Nếu Q1(b) → `PHASE52_FORMAL_DEFINITIONS_VI.md` phải viết lại §5, và P9′ thành ràng buộc chính |
| **A-2** | T1 phát biểu **cả hai chiều** | Theo khuyến nghị Q2(b) | Nếu Q2(a) → phạm vi PO52-T1 thu hẹp; kết luận không đổi |
| **A-3** | `FRESH` theo **chiều âm** | Theo khuyến nghị Q5(a) | Nếu Q5(b) → **mất RQ1** → nhánh RB-1.3 |
| **A-4** | Quy ước đường đi **≥ 1 cạnh** | Theo khuyến nghị Q8(a) | Nếu Q8(b) → phải viết lại oracle và chạy lại kiểm chứng |
| **A-5** | Tóm tắt tính **một lần tại \(\tau(v)\)**, bất biến theo U1 | Theo `07_` P4 | Chưa mở — phụ thuộc Q1 |

> **Nguyên tắc:** nếu tác giả chọn khác khuyến nghị, **phải viết lại** tài liệu Phase 52 tương ứng
> và **chạy lại** `phase52_verify.py` với quy ước mới — vì các số liệu hiện tại gắn với quy ước
> ≥ 1 cạnh.

---

## 12. Bảng ký

> Tác giả điền cột cuối. Khi một mục được ký với `ACCEPTED`, trạng thái trong §1 cập nhật tương ứng
> và `PHASE52_NEXT_ACTIONS.md` được cập nhật theo.

| # | Quyết định | Lựa chọn | Ngày ký | Chữ ký | Ghi chú |
|---|---|---|---|---|---|
| Q1 | | | | | |
| Q2 | | | | | |
| Q3 | | | | | |
| Q4 | | | | | |
| Q5 | | | | | |
| Q6 | | | | | |
| Q7 | | | | | |
| Q8 | | | | | |

---

**Tài liệu kết thúc.**
