# RỦI RO VÀ GO/NO-GO — Phase 46

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức giữ nguyên tiếng Anh.
>
> ## ⚠ NGUYÊN TẮC NỀN
>
> 1. **Đề tài KHÔNG được duy trì vô hạn** chỉ vì tác giả đã đầu tư nhiều thời gian.
> 2. Mỗi tiêu chí giết có **phép đo**, **hạn**, và **phương án dự phòng** cụ thể.
> 3. Tiêu chí giết **đã kích hoạt** thì phải **ghi quyết định bằng văn bản** — không "tiếp tục cho đến khi nào".
> 4. **Phương án dự phòng phải giữ chiều sâu khoa học.** Không chuyển sang đề tài chung chung.

---

## 0. Quan hệ với tiêu chí giết K1–K5 hiện có

`14_RESEARCH_STARTER_KIT_VI/16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` §3 đã trích **nguyên văn**
K1–K5 từ `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` §5.

**Bộ K1–K5 vẫn có hiệu lực.** Tài liệu này **không** viết lại chúng — nó:

1. Làm rõ K1–K5 dưới **phạm vi đã thu hẹp** (Mô hình A, U1/U2, ngân sách \(B\)).
2. Bổ sung **K6–K9** cho các rủi ro **mới** phát sinh từ việc thu hẹp.
3. Bổ sung **cổng G1–G8** (gate) theo mốc thời gian 15 tháng.
4. Bổ sung **ngưỡng PASS/FAIL** cho từng RQ.

### 0.1. Bản chất K1–K5 dưới phạm vi mới

| # | K | Nội dung gốc | Thay đổi do thu hẹp phạm vi | Hạn |
|---|---|---|---|---|
| **K1** | Prior-art collision | 3 bài quyết định | **Không đổi** — vẫn là tiêu chí số 1 | Tuần 6 (23/01/2027) |
| **K2** | Security-framing redundancy | TTP/Fides/PACE đã có certified absence | **Không đổi** — framing agent vẫn là nhánh chính | Tuần 6 (23/01/2027) |
| **K3** | Theoretical infeasibility | Không chứng minh được soundness | **Rút gọn**: nay chỉ cần T1 cho **Mô hình A + U1**; không cần họ nhãn mạnh nhất | Tuần 17 (02/04/2027) |
| **K4** | Label-product emptiness | Antichain siêu bậc hai | **Rút gọn**: nay chỉ cần đo trên **Mô hình A**, họ chính sách Conjunctive | Tuần 17 (02/04/2027) |
| **K3b** | *(mới, Phase 51)* | **Không chứng minh được âm tính sound trên biến tóm tắt TỐI THIỂU** trong 12 tuần | Nhánh **D-C** (chỉ giữ đóng góp về đặc tả `FRESH` + đặc trưng \(\mathcal{F}(B)\)) | Tuần 17 (02/04/2027) |
| **K4b** | *(mới, Phase 51)* | Kích thước biến tóm tắt **tối thiểu** \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) siêu bậc hai nhất quán — **hoặc** biến upward-closed vượt ngân sách | Nhánh **D-C**; hoặc chuyển sang thiết kế **một biến upward-closed** | Tuần 17 (02/04/2027) |
| **K5** | Dataset blocker | Không có pipeline tổng hợp lẫn instrumentation | **Không đổi** | Tuần 15 (26/03/2027) |

> **Điểm mạnh của việc thu hẹp:** K3 và K4 **dễ kích hoạt hơn** vì đòi hỏi ít hơn. Đây là
> điều **có lợi** — tiêu chí giết dễ kích hoạt thì tác giả sớm biết và pivot sớm.

---

## 1. Tiêu chí giết K6–K9 (mới, do thu hẹp phạm vi)

| # | Mã | Tên | Điều kiện kích hoạt (Fire if) | Phép đo | Hạn | Pivot |
|---|---|---|---|---|---|---|
| **K6** | **Trùng lặp trong lớp hẹp** | Bài quyết định cung cấp sound-negative + partial + **Mô hình A** (kể cả nếu dynamic là U1) | Như K1, nhưng **bỏ điều kiện "dynamic"** — vì U1 rất dễ đạt | Bảng 5 hàng × 9 cột cho từng bài; đọc toàn văn | Tuần 6 | **D-C** |
| **K7** | **Đường biên không ổn định** | **Không đo được \(\mathcal{F}(B)\)** | Tồn tại đường biên nhưng **không ổn định**: độ lệch chuẩn giữa các seed lớn hơn 50% giá trị trung bình, **hoặc** đường cong không đơn điệu theo \(B\) | Quét ≥6 điểm \(B\) × ≥10 seed × ≥3 họ đồ thị; tính CV và kiểm tra đơn điệu | Tuần 40 | **D-C** (đặc trưng) hoặc **D-D** |
| **K8** | **Âm tính giả không loại trừ được** | **Âm tính giả không loại trừ được** | Harness phát hiện âm tính giả **mà không sửa được** trong ≤ 2 vòng sửa (tức lỗi là **đặc tả**, không phải mã) | Chạy oracle ba chiều; phân loại lỗi; nếu lỗi ở tầng đặc tả → điều kiện soundness cần sửa | Tuần 26 | **D-C** hoặc **D-D** |
| **K9** | **Chi phí tổng vượt chi phí thuần** | **Chi phí tổng vượt chi phí thuần** | \(\operatorname{TC}(I,\mathcal{W}) > \operatorname{TC}(\text{DFS})\) trên **mọi** cấu hình đã khảo sát | Đo TC đầy đủ (build + update + query + fallback) trên ≥10 cấu hình | Tuần 34 | **D-D** |

### 1.1. Vì sao K7 và K9 quan trọng

| # | Lý do |
|---|---|
| 1 | **K7** bảo vệ chống lỗi phổ biến nhất của bài "trade-off": đường cong **không đơn điệu** và **phụ thuộc seed** → không định nghĩa được \(\mathcal{F}\) |
| 2 | **K9** bảo vệ chống lỗi "tối ưu CAR nhưng tổng chi phí tệ" — đây là lý do `08_MO_HINH_TOI_UU_HOA.md` nhấn mạnh |
| 3 | **K8** phân biệt **lỗi triển khai** với **lỗi đặc tả** — đây là ranh giới giữa "sửa mã" và "đổi thiết kế" |

---

## 2. Rủi ro mới do việc thu hẹp phạm vi

| Mã | Rủi ro | XS | Tác động | Giảm thiểu | Tín hiệu cảnh báo sớm | Chủ sở hữu |
|---|---|---|---|---|---|---|
| **R-N-01** | **Mô hình A quá dễ** → bài toán suy biến thành reachability lọc cạnh | Cao | Cao — reviewer 1 nói "trivial" | (a) Họ chính sách chính = **Conjunctive** (đòi đủ tập nhãn), không phải Singleton; (b) phân tích độ khó theo \(|L|\); (c) ví dụ cụ thể cho thấy cấu trúc phải theo dõi *tập* nhãn đã đi qua | Ở giữa giai đoạn "thiết kế thuật toán", tác giả vẫn đang nghĩ "Mô hình A = chỉ lọc cạnh" | Tác giả |
| **R-N-02** | **Mô hình U1 quá dễ** → thuật toán chỉ là tính lại closure từ đầu | Trung bình | Cao | (a) Bắt buộc đo **amortised** theo số cạnh chèn, không phải theo số đỉnh; (b) báo cáo tổng chi phí update, không chỉ truy vấn; (c) so sánh với cơ chế **recompute từ đầu** như baseline bắt buộc | Baseline "recompute from scratch" **thắng** APEX trên ≥50% cấu hình cập nhật | Tác giả |
| **R-N-03** | **Sai lầm phạm vi Mô hình A vs B** — người đọc tưởng đề tài giải quyết cả Model B | Trung bình | Cao — bị hiểu nhầm nghiêm trọng | (a) Abstract nêu rõ **Mô hình A**; (b) mục "Giới hạn đã biết" nêu rõ Model B **không** được giải quyết; (c) thuật ngữ "ràng buộc nhãn theo tập" chỉ dùng cho Model B | Reviewer hỏi "Model B đâu?" trong vòng phản hồi đầu tiên | Tác giả |
| **R-N-08** | *(mới, Phase 51)* **Dùng nhầm biến tóm tắt** — lập luận âm tính sound trên tóm tắt siêu xấp xỉ (tối đa) thay vì tóm tắt tối thiểu | **Cao** | Chứng minh T1 viết trên tóm tắt tối đa **sẽ không thành lập** — lỗi âm thầm, chỉ lộ ra khi reviewer kiểm tra chứng minh | (a) Mọi định nghĩa trong `07_` ghi rõ **chiều tối thiểu** cho Model A; (b) Bổ đề P2/P4 phát biểu trên \(S[v]=\operatorname{amin}(\mathcal{F}[v])\); (c) **Differential test bắt buộc** kiểm tra **cả hai** chiều trên \(S[v]\) | Harness báo FNR > 0 trên ≥1% truy vấn âm, **hoặc** báo sai dương tính trên ≥1% truy vấn dương | Tác giả |
| **R-N-09** | *(mới, Phase 51)* **Tuyên bố sai** rằng Mô hình B không dùng được antichain | Trung bình | Cao — reviewer đối thủ có thể bác bỏ | (a) **Không** được viết tuyên bố đó trong bài báo; (b) nếu có, phải kèm bằng chứng kiểm chứng (0/5000 sai) | Bản thảo chứa "Model B cannot use antichain" | Tác giả |
| **R-N-10** | *(mới, Phase 51, vòng 3)* **Quên quy ước đường đi không rỗng** — nếu \(\mathcal{F}[v]\) chứa \(\emptyset\) (từ đường đi rỗng), thì \(\emptyset\subseteq S\) cho mọi \(S\), nên **không tồn tại** truy vấn âm nào → âm tính sound trở nên **vô nghĩa** | **Trung bình** | Âm tính sound **không còn nghĩa lý** — mọi truy vấn âm trả TRUE, \(\mathrm{CR}^{-}\) trở nên vô nghĩa mà **không** biểu hiện bằng FNR | (a) Chốt quy ước \(\mathcal{F}[v]\) chỉ gồm đường đi **có ít nhất một cạnh** trong định nghĩa D-4; (b) Oracle và chỉ mục dùng **cùng** quy ước; (c) Kiểm tra oracle bằng cách đếm số truy vấn âm — phải **> 0** | Oracle báo 0 truy vấn âm trên mọi workload | Tác giả |
| **R-N-04** | **Sai lầm phạm vi U1 vs U2** — coi U2 là "mở rộng tự nhiên" | Trung bình | Trung bình | (a) U2 là **phạm vi mở rộng tùy chọn**, nêu rõ điều kiện cần thêm; (b) **không** hứa hỗ trợ U2 trong abstract | Abstract hoặc §đóng góp nhắc "edge insertion" | Tác giả |
| **R-N-05** | **Đóng góp bị thu nhỏ quá** → đóng góp cốt lõi biến thành một chi tiết kỹ thuật nhỏ | Trung bình | Cao — bài trở thành "engineering report" | (a) Chọn **một** đóng góp cốt lõi theo `06` §2 và **cam kết bằng văn bản**; (b) định nghĩa \(\mathcal{F}(B)\) **như một đối tượng toán học** | Tác giả không thể trả lời "đóng góp của bạn là gì?" trong một câu | Tác giả |
| **R-N-06** | **Tài liệu cũ mâu thuẫn với khung mới** — người đọc tài liệu 14_ hoặc 11_ thấy phạm vi cũ | Cao | Trung bình | (a) `00_DOC_TRUOC_KHI_BAT_DAU.md` ghi rõ **tài liệu nào bị thay thế**; (b) đánh dấu tài liệu cũ là **lịch sử**, không phải đặc tả; (c) `README.md` ở 15_ ghi rõ thứ tự ưu tiên đọc | Tác giả phải trả lời "tài liệu nào là chuẩn?" mà không chỉ ra được | Tác giả |
| **R-N-07** | **Số liệu quartile SJR bị hiểu là JCR** trong bài báo | Trung bình | Trung bình | (a) Trong bài báo, **không** dùng số liệu quartile từ tài liệu nội bộ; (b) nếu cần, ghi rõ hệ thống và năm | Bản thảo chứa "Q1" mà không ghi hệ thống xếp hạng | Tác giả |

---

## 3. Phương án dự phòng — bốn nhánh

### 3.1. Bốn nhánh và nội dung khoa học của mỗi nhánh

> **Nguyên tắc:** mỗi nhánh phải **giữ** một câu hỏi nghiên cứu lớn, **không** rơi về "làm thêm
> một cái gì đó để có bài".

| # | Nhánh | Tên | Câu hỏi nghiên cứu | Đóng góp chính | Tạp chí hướng tới | Chiều sâu |
|---|---|---|---|---|---|---|
| **D-A** | **Thuật toán + agent** | APEX chính | RQ1 + RQ2 + RQ3 | Một chỉ mục partial, sound-negative, budget-aware, incremental + \(\mathcal{F}(B)\) + instancing agent | TKDE, PVLDB, Information Systems | Cao |
| **D-B** | **Thuật toán thuần đồ thị** | APEX không agent | RQ1 + RQ3 | Như D-A nhưng **không** framing agent | TKDE, PVLDB, FGCS, DAM | Cao |
| **D-C** | **Đặc trưng toán học** | Đặc trưng chế độ sound-partial | RQ2 | Phát biểu \(\mathcal{F}(B)\) + **kết quả âm có giá trị** (chế độ rỗng / tương đương hoàn chỉnh) | DAM, TCS, IPL, Journal of Combinatorial Optimization | Cao — nhưng **không Q1 theo SJR** |
| **D-D** | **Công cụ + đặc tả** | Harness + đặc tả + generator | RQ1 (về mặt kiểm chứng) | Đặc tả ba giá trị thực thi được + oracle + harness + generator + metric chuẩn hoá | Information Systems, TKDE, FGCS, Data Science | Trung bình — nhưng **vô điều kiện** |

### 3.2. Bảng điều kiện chuyển nhánh

| # | Từ | Sang | Trigger | Việc phải làm trước | Tuyên bố phải bỏ |
|---|---|---|---|---|---|
| 1 | **D-A** | **D-B** | K2 kích hoạt **hoặc** K5 một phần (có generator tổng hợp, không có instrumentation thật) | Viết lại tiêu đề + abstract; gỡ framing agent khỏi tiêu đề; giữ nguyên O1–O6 | O7 (agent); mọi tuyên bố "trong thực tế" |
| 2 | **D-A/D-B** | **D-C** | K1 **hoặc** K3 **hoặc** K4 **hoặc** K6 **hoặc** K7 | Phát biểu \(\mathcal{F}(B)\) **như đối tượng toán học**; đủ điều kiện N-1…N-7 | Tuyên bố "tồn tại chỉ mục sound-partial" (phần kiến tạo) |
| 3 | **D-A/D-B/D-C** | **D-D** | K8 **hoặc** K9 kích hoạt; hoặc K3 kích hoạt **và** H2 không đo được | Đóng gói artefact thành sản phẩm chính; viết mục "Giới hạn đã biết" | Mọi tuyên bố về sự tồn tại và hiệu quả của APEX |

### 3.3. Quy trình chuyển nhánh — 5 bước, 1 tuần (~12–30 giờ)

| Bước | Việc | Giờ | Artefact |
|---|---|---|---|
| 1 | Viết **một trang** "Vì sao chuyển": trích nguyên văn điều kiện kích hoạt | 1 | `NOTES/PIVOT_YYYY-MM-DD.md` |
| 2 | Lập bảng 2 cột "tuyên bố phải bỏ" / "tuyên bố phải giữ" | 2 | Bảng |
| 3 | Viết lại **tiêu đề + abstract** (≤200 từ) | 3 | Bản nháp mới |
| 4 | Điều chỉnh cấu trúc bài theo nhánh | 4 | Bản nháp |
| 5 | Cập nhật ma trận truy vết (`12` §6) | 2 | Ma trận |

> **Quy tắc:** không chuyển nhánh dở dang. Nhánh chuyển dở dang giữ **cả hai** loại tuyên bố —
> và reviewer sẽ chỉ ra điều đó.

### 3.4. Ngân sách chuyển nhánh

| # | Chuyển điểm | Giờ | Nguồn |
|---|---|---|---|
| 1 | D-A → D-B | 12 | Dự trữ 195 giờ |
| 2 | D-A/B → D-C | 20 | Dự trữ + giờ giai đoạn đánh giá bị giảm |
| 3 | * → D-D | 30 | Dự trữ + giai đoạn đánh giá |

---

## 4. Nếu đóng góp chính bị trùng lặp (K1 / K6)

### 4.1. Bốn hướng thay thế — theo thứ tự ưu tiên

| # | Hướng | Nội dung | Giữ được chiều sâu? | Khả thi 1 tác giả |
|---|---|---|---|---|
| **1** | **Thu hẹp lớp bài toán** | Tập trung vào một lớp cụ thể mà công trình trước **chưa xử lý** (VD: DAG có nhãn + chính sách Conjunctive + cập nhật U1 + ngân sách nhỏ) | Có | Cao |
| **2** | **Đặc trưng toán học mới** | Chứng minh một ranh giới: chẳng hạn, *trong lớp X, mọi chỉ mục sound-negative đều cần \(\Omega(f(n))\) bit* | **Có — cao** | Trung bình |
| **3** | **Cơ chế cập nhật khác biệt** | Một cơ chế **incremental** mà công trình trước không có (ví dụ: cập nhật U2 với bảo toàn soundness — điều mà bản gốc không làm) | Có | Trung bình |
| **4** | **Kết quả trade-off độc lập** | \(\mathcal{F}(B)\) như một **đối tượng toán học** có giá trị dù không có thuật toán mới | Có | Trung bình–Cao |

> **Thứ tự này quan trọng.** Hướng 2 và 4 **giữ được** đóng góp dù thuật toán thất bại. Hướng 1
> giữ được nhưng phụ thuộc vào việc tìm được lớp bài toán chưa ai xử lý — không đảm bảo.

### 4.2. Điều kiện để một kết quả âm có ý nghĩa khoa học

Một kết quả âm **chỉ** có giá trị nếu đáp ứng **tất cả** bốn điều kiện:

| # | Điều kiện | Vì sao |
|---|---|---|
| 1 | **Phát biểu định tính đúng** — "không tồn tại chỉ mục sound-partial với không gian dưới \(g(n)\) trong lớp X" | Kết quả âm không có phát biểu là **quan sát**, không phải kết quả |
| 2 | **Có bằng chứng** — chứng minh, không phải "chúng tôi thử và thấy không được" | Khác biệt giữa khoa học và kỹ thuật |
| 3 | **Có điều kiện giới hạn** — kết luận phụ thuộc lớp X, mô hình cập nhật, họ chính sách | Kết luận không có điều kiện là **mâu thuẫn nội tại** |
| 4 | **Có ý nghĩa thực tiễn** — nói được điều này có nghĩa gì cho người thiết kế hệ thống | Nếu không, kết quả âm là **vô dụng** |

> **Mẫu kết luận âm hợp lệ** (theo `14_.../10_...` §8.5.1, mẫu thứ ba):
> *"Trong lớp \(\mathcal{C}\) (DAG có nhãn, họ chính sách Conjunctive, cập nhật U1), đo được
> kích thước tóm tắt tối thiểu của mọi chỉ mục sound-negative trên 5 họ đồ thị và 2 chế độ
> gán nhãn là \(\Omega(n^{1,5})\) bits. Chúng tôi **không** tuyên bố kết luận này cho lớp rộng hơn."*

---

## 5. Nếu thuật toán xây dựng không khả thi (K3 / K8 / K9)

### 5.1. Đánh giá khả năng nghiên cứu giới hạn hoặc đặc trưng

| # | Hướng | Câu hỏi nghiên cứu cụ thể | Có còn giá trị? |
|---|---|---|---|
| 1 | **Đặc trưng chế độ rỗng** | *Chế độ sound-partial dưới ràng buộc nhãn có rỗng không?* | **Có** — đây là GAP-02/GAP-08 |
| 2 | **Đặc trưng theo độ phức tạp nhãn** | *Cần bao nhiêu độ phức tạp ngôn ngữ nhãn để chỉ mục sound-partial tồn tại?* | **Có** — GAP-08 |
| 3 | **Đặc trưng theo mô hình cập nhật** | *Mô hình cập nhật nào giữ được chế độ non-empty?* | **Có** |
| 4 | **Đặc trưng theo cấu trúc đồ thị** | *Trên DAG nào (chuỗi, cây, lưới, pipeline) chế độ non-empty?* | Có |
| 5 | **Kết quả âm về độ khó** | *Bài toán đã chứng minh \(\exists\) — thì có phải NP-hard?* | Có |

### 5.2. Điều kiện cho một kết quả âm **có** ý nghĩa khoa học

Xem §4.2 — bốn điều kiện. Ngoài ra:

| # | Điều kiện bổ sung |
|---|---|
| 1 | Kết quả phải **phụ thuộc** vào một tham số có ý nghĩa (ví dụ: số nhãn, họ chính sách, mô hình cập nhật) — không phải hằng số |
| 2 | Phải cho **ranh giới**: ở đâu thì khả thi, ở đâu thì không |
| 3 | Phải **kiểm chứng bằng tính toán** chứ không chỉ lập luận |

---

## 6. Ngưỡng PASS / FAIL theo từng RQ

> Bảng này **thay thế** logic "đạt/không đạt" mơ hồ. Mỗi RQ có ngưỡng **định lượng**.

### RQ1 — Sound Partial Certification

| # | Mức | Ngưỡng |
|---|---|---|
| **FAIL** | Bất kỳ** | \(\mathrm{FNR} > 0\) trên bất kỳ workload nào đã báo cáo |
| **FAIL** | Bất kỳ** | Không có oracle độc lập |
| **PARTIAL** | Trung bình | \(\mathrm{FNR} = 0\); \(\mathrm{CR}^+ > 0\) trên ≥1 họ đồ thị; chưa đạt ngưỡng đầy đủ |
| **PASS** | Đầy đủ | \(\mathrm{FNR} = 0\) trên **toàn bộ** workload; oracle ba chiều khớp; \(\mathrm{CR}^+ \ge 15\%\) ở ≥1 cấu hình; \(\mathrm{CR}^+ \ge 5\%\) trung bình trên ≥3 họ đồ thị |

### RQ2 — Memory–Certification Trade-off

| # | Mức | Ngưỡng |
|---|---|---|
| **FAIL** | Bất kỳ | \(\mathcal{F}(B)\) **không đo được** (K7) |
| **PARTIAL** | Trung bình | \(\mathcal{F}\) đo được nhưng chỉ trên 1 họ đồ thị hoặc 1 cấu trúc chỉ mục |
| **PASS** | Đầy đủ | \(\mathcal{F}\) đo được trên ≥3 họ đồ thị × ≥2 cấu trúc; ≥6 điểm \(B\) trên thang log; ≥10 seed/điểm; CV < 50%; đơn điệu; CI 95% báo cáo |

### RQ3 — Incremental Maintenance

| # | Mức | Ngưỡng |
|---|---|---|
| **FAIL** | Bất kỳ | Âm tính giả sau cập nhật (vi phạm T1) |
| **FAIL** | Bất kỳ | \(\operatorname{TC} >\) DFS ở mọi cấu hình (K9) |
| **PARTIAL** | Trung bình | Soundness giữ được; chi phí update **không** amortised (tuyến tính theo số đỉnh) |
| **PASS** | Đầy đủ | Soundness giữ được; chi phí update **amortised** theo số cạnh chèn; tổng TC thấp hơn DFS ở ≥1 vùng cấu hình; đo cả U1 và U2 |

---

## 7. Cổng chặn G1–G8 theo mốc 15 tháng

| # | Cổng | Mốc (Tuần) | Ngày | Điều kiện đạt | Nếu không đạt |
|---|---|---|---|---|---|
| **G1** | Đặc tả & ngữ nghĩa chốt | 8 | 01/02/2027 | `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` ổn định; Mô hình A chính thức; U1/U2 phân biệt rõ; ngân sách \(B\) có quy ước kế toán | Sửa đặc tả |
| **G2** | Kết luận novelty | 6 | 23/01/2027 | 4 bài quyết định đã đọc toàn văn; `REVISED_DECISION.md` đã viết | **Pivot bắt buộc** |
| **G3** | Oracle + harness chạy được | 15 | 26/03/2027 | Oracle ba chiều; DT-1..DT-8 chạy; **không** phát hiện âm tính giả trên bộ nhỏ | Ưu tiên sửa trước mọi việc khác |
| **G4** | Kết luận K5 | 15 | 26/03/2027 | Generator tổng hợp chạy + **hoặc** prototype instrumentation | D-A → D-B |
| **G5** | T1 có bản nháp đầy đủ | 17 | 02/04/2027 | Bản nháp lời chứng minh hoàn chỉnh (dù chưa hoàn hảo) | **K3 kích hoạt** |
| **G6** | Kết quả đo antichain | 17 | 02/04/2027 | Đủ N-1…N-4 (5 họ, 2 chế độ nhãn, 2 chế độ chèn, dải \(\sigma\)) | **K4 kích hoạt** |
| **G7** | Thuật toán v1 + \(\mathcal{F}\) đo được | 40 | 08/10/2027 | RQ1 PASS hoặc PARTIAL; \(\mathcal{F}\) đo được; RQ3 PARTIAL | Chuyển D-C hoặc D-D |
| **G8** | Bản thảo + artifact | 52 | 03/12/2027 | Bản thảo đầy đủ; artifact chạy bằng một lệnh; ≥1 bảng kết quả có CI | D-D trước hạn |

### 7.1. Nguyên tắc cổng chặn

> **Một cổng đã qua nhưng sau đó thất bại = phải quay lại cổng đó.**
>
> Quy tắc cụ thể:
>
| # | Quy tắc |
|---|---|
| 1 | Cổng G2 (novelty) là **một lần** — không có "cổng G2 lần 2". Nếu K1 kích hoạt, phải pivot **vĩnh viễn** sang D-C hoặc D-B |
| 2 | Cổng G3 (oracle) là **tuyệt đối** — không đạt thì mọi metric khác vô nghĩa; ưu tiên tuyệt đối |
| 3 | Cổng G5 và G6 có thể **dời** tối đa 4 tuần, nhưng phải **ghi lại** trong `REVISED_DECISION.md` |
| 4 | Cổng G7 là **quyết định cuối** về nhánh. Qua G7 mà không có RQ nào ở mức PASS → **D-D** |

---

## 8. Sổ rủi ro ưu tiên cao — bảng tổng hợp

> Đây là **bảng rút gọn** của sổ đầy đủ trong `14_.../16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` §2.
> Giữ nguyên bảng gốc; bảng này chỉ **ưu tiên** và **bổ sung** những rủi ro mới.

| # | Mã | Rủi ro | XS | Tác động | Nguồn xử lý |
|---|---|---|---|---|---|
| 1 | **R-T-01** | T1 không chứng minh được | Trung bình | Rất cao | `14_...` §2.1 |
| 2 | **R-T-02** | Âm tính giả | Thấp | Rất cao | `14_...` §2.1 |
| 3 | **R-D-01** | Không có dataset phù hợp | Cao | Rất cao | `14_...` §2.2 |
| 4 | **R-N-01** | Mô hình A quá dễ | Cao | Cao | §2 |
| 5 | **R-N-02** | Mô hình U1 quá dễ | Trung bình | Cao | §2 |
| 6 | **R-N-05** | Đóng góp bị thu nhỏ quá | Trung bình | Cao | §2 |
| 7 | **R-N-06** | Tài liệu cũ mâu thuẫn | Cao | Trung bình | §2 |
| 8 | **R-TM-05** | Hết giờ trước khi đạt ngưỡng | Trung bình | Rất cao | `14_...` §2.4 |
| 9 | **R-S-03** | Tuyên bố novelty quá mạnh | Thấp | Rất cao | `14_...` §2.3 |
| 10 | **R-I-04** | Số liệu chưa đo | Trung bình | Rất cao | `14_...` §2.6 |

---

## 9. Những điều KHÔNG được làm

| # | Không được | Vì sao |
|---|---|---|
| 1 | **Không** kéo dài dự án vì đã đầu tư nhiều giờ | Sunk cost |
| 2 | **Không** vượt qua tiêu chí giết mà không ghi quyết định bằng văn bản | `RESEARCH_ROADMAP.md` §11 |
| 3 | **Không** sửa lịch sử quyết định (`GO_NO_GO_DECISION.md`) để làm nó trông đúng | R-I-03 |
| 4 | **Không** pivot sang đề tài chung chung "để dễ hoàn thành" | Mất chiều sâu |
| 5 | **Không** báo cáo kết quả âm mà không kèm điều kiện giới hạn | R-V-01 |
| 6 | **Không** dùng số liệu chưa đo trong bản thảo | R-I-04 |
| 7 | **Không** tuyên bố "chắc chắn Q1" | — |
| 8 | **Không** dùng "lần đầu tiên" / "chưa ai làm" | R-S-03 |

---

## 10. Kết luận Phase 46 — trạng thái GO/NO-GO hiện tại

| # | Mục | Trạng thái |
|---|---|---|
| 1 | **GO/NO-GO hiện tại (05/12/2026)** | **CONDITIONAL GO** |
| 2 | Lý do | Hướng có khoảng trống đã xác minh (GAP-01, AUTHOR_CONFIRMED), phạm vi đã thu hẹp đủ để 1 tác giả xử lý trong 1.950 giờ, và có bốn nhánh dự phòng — **nhưng** mọi thứ phụ thuộc G2 (đọc 4 bài quyết định) |
| 3 | Điều kiện | G2 đạt trước 23/01/2027 với kết luận: *không bài nào trong bốn bài khớp điều kiện K1/K6* |
| 4 | Nếu G2 không đạt | Pivot **vĩnh viễn** sang D-C (đặc trưng) — không phải D-A |
| 5 | Việc không thể tránh | Đọc TODS 2021 (`10.1145/3451159`) và ICDE 2023 (`10.1109/icde55515.2023.00013`) toàn văn — **13 giờ** |

---

## 11. Nguồn tham khảo

- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` §5 (K1–K5 nguyên văn), §7
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` §3, §4
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md`
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md`
- `AI_SECURITY_RESEARCH_2027/14_RESEARCH_STARTER_KIT_VI/16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` §2, §3, §4, §5
- `AI_SECURITY_RESEARCH_2027/14_RESEARCH_STARTER_KIT_VI/_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` §2, §3, §4.2
- `AI_SECURITY_RESEARCH_2027/14_RESEARCH_STARTER_KIT_VI/10_KE_HOACH_15_THANG.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/06_DONG_GOP_KHOA_HOC_COT_LOI.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/08_MO_HINH_TOI_UU_HOA.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/12_PHUONG_PHAP_THUC_NGHIEM.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/15_CHIEN_LUOC_CONG_BO_Q1.md` §4
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/16_PHAN_BIEN_KHOA_HOC_GIA_LAP.md` §D
