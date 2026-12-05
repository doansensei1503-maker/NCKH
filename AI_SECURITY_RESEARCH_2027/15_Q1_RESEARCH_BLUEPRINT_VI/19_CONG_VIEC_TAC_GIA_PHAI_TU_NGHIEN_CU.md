# CÔNG VIỆC TÁC GIẢ PHẢI TỰ NGHIÊN CỨU — Phase 48

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức giữ nguyên tiếng Anh.
>
> ## ⚠ ĐÂY LÀ TÀI LIỆU QUAN TRỌNG NHẤT TRONG TOÀN BỘ BỘ KHUNG
>
> Nếu tác giả làm theo tất cả những gì tài liệu này liệt kê, thì **tác giả đã làm hết phần
> việc của AI**. Tài liệu này tồn tại để **bảo vệ** ranh giới đó.
>
> Những gì **không** nằm trong tài liệu này đã được AI chuẩn bị. Những gì **có** nằm trong
> tài liệu này thì **chỉ tác giả làm được**.

---

## 0. Nguyên tắc phân định ranh giới

| # | AI **ĐÃ** làm | Tác giả **PHẢI** làm |
|---|---|---|
| 1 | Chuẩn bị khung lý thuyết, định nghĩa, giả thuyết | **Chứng minh** hoặc **bác bỏ** chúng |
| 2 | Thiết kế phương pháp thực nghiệm | **Chạy** thực nghiệm, tạo ra số liệu |
| 3 | Lập ma trận so sánh, khung phản biện | **Đối chiếu** với công trình thực tế mới |
| 4 | Tổng hợp tài liệu tham khảo | **Đọc toàn văn** và **trích dẫn chính xác** |
| 5 | Đề xuất cấu trúc thuật toán | **Thiết kế và hiện thực** thuật toán |
| 6 | Viết bản nháp các tài liệu này | **Viết bài báo** |

> **Nguyên tắc:** mọi nội dung trong bộ khung `15_...` mang nhãn
> `RESEARCH HYPOTHESIS`, `PROPOSED DESIGN`, `OPEN QUESTION`, `UNVERIFIED CLAIM` —
> **đều là việc của tác giả**, không phải của AI.

---

## 1. Nhóm A — Việc bắt buộc trước Tuần 16 (quyết định sống còn)

### A1. Đọc toàn văn bốn bài quyết định (~13–16 giờ)

| # | Bài | DOI | Câu hỏi mục tiêu | Kết quả cần |
|---|---|---|---|---|
| 1 | Chen & Singh, *ACM TODS* 2021 | `10.1145/3451159` | Có đặc trưng chế độ sound-partial không? | Bảng phán đoét 5 hàng × 9 cột |
| 2 | Pang et al., *ICDE* 2023 (IFCA) | `10.1109/icde55515.2023.00013` | Có biến thể partial không? | Bảng phán đoét |
| 3 | TTP (Andre Byrd) | `10.5281/zenodo.20786402` / `10.5281/zenodo.20793383` / `10.5281/zenodo.20838847` | Đã có certified absence cho agent chưa? | Bảng phán đoét |
| 4 | M2HL, *PVLDB* 2025 | `10.14778/3734839.3734840` | Incremental-maintenance correctness đã biết chưa? | Ghi chú 3–5 trang |

> **Không thể bỏ qua.** Đây là tiêu chí giết K1/K2/K6. Không đọc = không có quyết định.
>
> **Lưu ý thân phận:** `GO_NO_GO_DECISION.md` §5 ghi DOI "vùng" `10.1145/3459997` và
> "Zou et al., TTP, VLDB 2025" — cả hai **lệch** so với tài liệu đã xác minh sau. Hãy dùng
> DOI đã xác minh ở trên và **tự tra cứu lại** trước khi ghi vào bài.

### A2. Viết `REVISED_DECISION.md` (~8 giờ)

| # | Mục | Nội dung |
|---|---|---|
| 1 | Kết luận K1 | Có/không có bài nào khớp điều kiện |
| 2 | Kết luận K2 | Framing agent có còn sống? |
| 3 | Kết luận K6 | Lớp hẹp (Mô hình A + U1) có bị lấp không? |
| 4 | Bảng phán đoét 4 bài | Trích dẫn **có số trang** |
| 5 | Lựa chọn hạn tiêu chí giết | Chấp nhận hạn sớm của `GO_NO_GO_DECISION.md` |
| 6 | Quyết định nhánh | D-A / D-B / D-C / D-D |
| 7 | **Định nghĩa \(\mathcal{F}(B)\)** | Bắt buộc — chốt **trước khi** đo |

### A3. Xác định đóng góp cốt lõi (~4 giờ)

| # | Việc | Đầu ra |
|---|---|---|
| 1 | Chọn **một** trong sáu hướng A–F (`09_...` §) | Ghi rõ |
| 2 | Phát biểu đóng góp trong **một câu** | Câu đó vào abstract |
| 3 | Cam kết bằng văn bản trước khi viết mã | `NOTES/CONTRIBUTION_PIVOT.md` |

---

## 2. Nhóm B — Lý thuyết (tuần 17–28 và tiếp)

| # | Việc | Ước lượng | Vì sao **không** thể giao cho AI |
|---|---|---|---|
| B1 | **Chứng minh T1 (Soundness)** | 40–60 giờ | Cần lập luận toán học từ đầu; AI có thể gợi ý hướng nhưng **không** thay thế việc kiểm chứng từng bước |
| B2 | **Chứng minh bổ đề bất biến epoch** | 20–30 giờ | Phụ thuộc thiết kế cụ thể của tác giả |
| B3 | **Định nghĩa hàm \(\mathcal{F}(B)\) + chứng minh tính hợp lệ** | 15–25 giờ | Phải cân bằng giữa "đo được" và "có ý nghĩa" — đánh giá sư phạm |
| B4 | **Định nghĩa có ý nghĩa của "tóm tắt tối thiểu"** | 10–20 giờ | Cần chứng minh rằng tóm tắt tối thiểu là **duy nhất** — đây là bài toán phức tạp |
| B5 | **Tìm và chứng minh phản ví dụ** cho ranh giới | 15–25 giờ | Phản ví dụ phải **đúng**, không phải gần đúng |
| B6 | **Phân tích chi phí amortised** | 20–30 giờ | Cần phân biệt biên chặt / khấu hao / kỳ vọng — và chọn đúng mô hình |
| B7 | **Định nghĩa ngân sách bộ nhớ chính thức** (bit/byte) | 6–10 giờ | Quy ước kế toán phải **công khai** và **không thể tự chọn** sau khi đo |

---

## 3. Nhóm C — Thuật toán và hiện thực (tuần 17–40)

| # | Việc | Ước lượng | Ghi chú |
|---|---|---|---|
| C1 | **Chọn** hướng thiết kế từ Decision Matrix (`09_...`) | 4–8 giờ | `09_...` §5 đã ghi: **không** tự ý chọn thuật toán cuối cùng nếu chưa có bằng chứng |
| C2 | **Thiết kế chi tiết** cấu trúc tóm tắt | 30–50 giờ | AI có thể gợi ý; tác giả phải chứng minh tính đúng đắn |
| C3 | **Hiện thực** `model.py`, `semantics.py` | 20–30 giờ | — |
| C4 | **Hiện thực** oracle **độc lập** (không import mã chỉ mục) | 15–25 giờ | Ràng buộc kiến trúc quan trọng |
| C5 | **Hiện thực** oracle thứ hai + brute-force thứ ba | 15–25 giờ | Đây là **bằng chứng độc lập** |
| C6 | **Hiện thực** chỉ mục + cơ chế `FRESH` | 60–90 giờ | Phần lớn thời gian |
| C7 | **Hiện thực** harness DT-1..DT-8 | 25–40 giờ | — |
| C8 | **Hiện thực** bộ sinh (10 họ đồ thị × 2 chế độ nhãn) | 25–40 giờ | — |
| C9 | **Hiện thực** bộ workload (6 loại × 4 thứ tự chèn) | 15–25 giờ | — |
| C10 | **Hiện thực** 13 baseline + D-1 bắt buộc | 60–90 giờ | Ưu tiên DLCR, SEA 2025 |
| C11 | **Property-based testing** (Hypothesis) | 15–25 giờ | — |
| C12 | **Bài test hồi quy** cho mỗi lỗi F-01/F-02/F-03 | 10–15 giờ | — |
| C13 | **Instrumentation agent** (tùy chọn, K5) | 40–70 giờ | Cap cứng; nếu vượt → dừng, pivot D-B |

---

## 4. Nhóm D — Thực nghiệm (tuần 29–40)

| # | Việc | Ước lượng | Vì sao **không** thể giao cho AI |
|---|---|---|---|
| D1 | **Chạy** toàn bộ workload | 40–60 giờ | AI **không** được tạo dữ liệu giả (Master Prompt §1, Phase 49) |
| D2 | **Đo** \(\mathrm{CR}^+\), \(\mathrm{CR}^-\), \(\mathrm{FNR}\), \(\mathrm{UR}\), \(\mathrm{TPR}\) | 20–30 giờ | — |
| D3 | **Quét** \(\mathcal{F}(B)\): ≥6 điểm × ≥10 seed × ≥3 họ đồ thị | 40–60 giờ | — |
| D4 | **Đo** antichain (K4) | 30–45 giờ | — |
| D5 | **Thống kê**: bootstrap CI, Wilcoxon, Holm–Bonferroni, effect size | 20–30 giờ | — |
| D6 | **Ablation** AB-1..AB-6 | 25–40 giờ | — |
| D7 | **Đo** chi phí đầy đủ \(\operatorname{TC}(I,\mathcal{W})\) | 15–25 giờ | — |
| D8 | **Đánh giá ứng dụng agent** (nếu nhánh D-A) | 30–45 giờ | — |
| D9 | **Kiểm tra độ nhạy**: seed, phần cứng, phiên bản | 15–25 giờ | — |

> **Nguyên tắc tuyệt đối:** AI **không** chạy thực nghiệm khoa học thay tác giả, **không**
> tạo biểu đồ giả, **không** tạo số liệu giả. Mọi con số trong bài báo phải có dòng tương ứng
> trong `results/`.

---

## 5. Nhóm E — Viết và công bố (tuần 41–65)

| # | Việc | Ước lượng |
|---|---|---|
| E1 | Viết `PAPER/intro.md` (kể cả **tuyên bố đóng góp một câu**) | 25–35 giờ |
| E2 | Viết `PAPER/related_work.md` (sau khi đọc 4 bài quyết định) | 25–35 giờ |
| E3 | Viết `PAPER/model.md` + `semantics.md` | 40–55 giờ |
| E4 | Viết `PAPER/theory.md` (chỉ phần **đã chứng minh**) | 40–60 giờ |
| E5 | Viết `PAPER/algorithm.md` | 30–45 giờ |
| E6 | Viết `PAPER/evaluation.md` | 40–60 giờ |
| E7 | Viết `PAPER/limitations.md` | 12–18 giờ |
| E8 | Viết phần AI Security | 25–40 giờ |
| E9 | Đóng gói artefact (README, LICENSE, CITATION.cff, `make reproduce`) | 30–45 giờ |
| E10 | Chọn venue (sau khi có kết quả thực tế) | 4–6 giờ |
| E11 | Rà soát ma trận truy vết; quét 16 tuyên bố cấm | 20–30 giờ |
| E12 | **Đối chiếu mọi DOI** | 10–15 giờ |
| E13 | Cover letter + chuẩn bị phản hồi reviewer | 12–18 giờ |

---

## 6. Nhóm F — Quyết định mà AI **không** được tự quyết

| # | Quyết định | Vì sao phải là của tác giả |
|---|---|---|
| 1 | **Cắt giảm claim** theo từng chỉ phạm | Đây là **ánh mạt đạo đức** — tác giả phải tự chịu trách nhiệm |
| 2 | Chọn hướng thiết kế cuối cùng (A–F) | `09_...` §5 đã ghi rõ: không tự chọn nếu chưa có bằng chứng |
| 3 | Chọn tạp chí đích | Phụ thuộc kết quả thực tế và chiến lược nghề nghiệp |
| 4 | Quyết định pivot nhánh | `GO_NO_GO_DECISION.md` §8: quyết định phải **có chữ ký** |
| 5 | Quyết định công bố dữ liệu agent thật (consent) | Pháp lý + đạo đức nghiên cứu |
| 6 | Quyết định khai báo sử dụng AI theo chính sách venue | Bắt buộc theo chính sách |
| 7 | Quyết định tên cuối cùng của bài và thuật toán | — |
| 8 | Quyết định có nộp bài báo **kỹ thuật** (D-D) hay bài **định lý** (D-C) | — |

---

## 7. Những gì AI **đã** làm — để tác giả không làm lại

| # | Sản phẩm AI | Tài liệu |
|---|---|---|
| 1 | Khung khái niệm + phạm vi + giới hạn | `01_`, `02_` |
| 2 | Phát biểu bài toán toán học + 10 nguyên tắc chống thiết kế tầm thường | `03_` |
| 3 | 3 RQ × 10 mục bắt buộc | `04_` |
| 4 | 11 giả thuyết + điều kiện bác bỏ | `05_` |
| 5 | 3 mức đóng góp (MVSC/TQSC/SC) + 16 tuyên bố cấm | `06_` |
| 6 | T1–T4 + bổ đề P1–P17 + phản ví dụ CE-1..CE-9 | `07_` |
| 7 | Mô hình tối ưu + metric + quy ước kế toán bộ nhớ | `08_` |
| 8 | 6 hướng thiết kế + Decision Matrix + SD-1..SD-6 | `09_` |
| 9 | Kiểm toán tính mới + OP-1..OP-5 | `10_` |
| 10 | Ma trận so sánh 17 công trình × 22 cột | `11_...csv` |
| 11 | Giao thức thực nghiệm + oracle + generator + baseline + báo cáo | `12_` |
| 12 | Mô hình AI Agent + 4 tầng bảo đảm + giới hạn AL-1..AL-8 | `13_` |
| 13 | Thiết kế 8 sản phẩm cộng đồng | `14_` |
| 14 | Chiến lược công bố + phản biện 3 reviewer + 24 điều kiện | `15_`, `16_` |
| 15 | Tiêu chí giết K1–K9 + cổng G1–G8 | `17_` |
| 16 | Đồng bộ roadmap 1.950 giờ | `18_` |
| 17 | Danh mục tài liệu đã xác minh + câu hỏi còn mở | `20_`, `21_` |

> **Nguyên tắc:** nếu tác giả đã viết lại một tài liệu trong bảng trên và nó **vẫn đúng**, hãy
> **dùng lại** nó. Viết lại không phải là tiến bộ.

---

## 8. Bảng kiểm tra 30 ngày (tuần 1–4)

> Bốn tuần đầu quyết định 15 tháng còn lại. Mục tiêu: **chưa viết mã**, chỉ **đọc và quyết định**.

| # | Tuần | Việc | Artefact kiểm chứng | Giờ |
|---|---|---|---|---|
| 1 | 1 | Đọc `00_DOC_TRUOC_KHI_BAT_DAU.md`; dựng môi trường; đọc lớp 1 của 4 bài quyết định | `NOTES/papers/` × 4 file có trích dẫn số trang | 30 |
| 2 | 2 | Đọc lớp 2 + 3 của TODS 2021, ICDE 2023 | Bảng phán đoét 2 bài đầy đủ | 30 |
| 3 | 3 | Đọc lớp 3 của TTP, M2HL; bắt đầu bảng phán đoét | Bảng phán đoét 4 bài đầy đủ | 30 |
| 4 | 4 | Viết `REVISED_DECISION.md`; **chốt định nghĩa \(\mathcal{F}(B)\)**; quyết định đóng góp cốt lõi | `REVISED_DECISION.md` + `NOTES/CONTRIBUTION_PIVOT.md` | 30 |

### 8.1. Bốn câu hỏi bắt buộc cuối tuần 4

| # | Câu hỏi | Mục đích |
|---|---|---|
| 1 | *Bài nào trong bốn bài gần nhất với đề tài nhất? Cụ thể khác ở đâu?* | Kiểm tra R2-1/R2-2 |
| 2 | *Đóng góp của tôi là gì, trong một câu?* | Kiểm tra R1-1 |
| 3 | *\(\mathcal{F}(B)\) của tôi là gì — định nghĩa chính xác?* | Kiểm tra R1-2/K7 |
| 4 | *Nếu tôi bỏ APEX, còn lại gì trong repo mà người khác muốn dùng?* | Kiểm tra nhánh D-D |

> Nếu không trả lời được **cả bốn**, đừng viết mã. Viết mã khi chưa trả lời được câu 2 và 4 là
> cách tiêu 900 giờ mà không có kết quả.

---

## 9. Nguyên tắc liêm chính học

| # | Quy tắc |
|---|---|
| 1 | Mọi trích dẫn phải do **tác giả** mở và đọc — AI có thể gợi ý, không thể là nguồn |
| 2 | Mọi số liệu trong bài phải **do tác giả** đo |
| 3 | Mọi lời chứng minh phải do **tác giả** viết và kiểm chứng |
| 4 | Sử dụng AI phải **khai báo** theo chính sách venue |
| 5 | Tài liệu nội bộ của đề tài **không** được trích như công trình đã công bố |
| 6 | Nếu AI đã viết sẵn một mục bài báo, tác giả phải **hiểu lại từng dòng** trước khi giữ |

---

## 10. Nguồn tham khảo

- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/00_DOC_TRUOC_KHI_BAT_DAU.md` — checklist 30 ngày
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md` — 6 hướng, Decision Matrix, SD-1..SD-6
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/16_PHAN_BIEN_KHOA_HOC_GIA_LAP.md` — 24 điều kiện khắc phục
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/17_RUI_RO_VA_GO_NO_GO.md` — cổng G1–G8
- `AI_SECURITY_RESEARCH_2027/14_RESEARCH_STARTER_KIT_VI/23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md`
- `AI_SECURITY_RESEARCH_2027/14_RESEARCH_STARTER_KIT_VI/10_KE_HOACH_15_THANG.md` — bảng phân bổ tuần
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` §8
