# BỘ KHUNG NGHIÊN CỨU Q1 — SARC / APEX

> **Ngày:** 05/12/2026 · **Ngôn ngữ:** tiếng Việt
> **Trạng thái:** **CONDITIONAL GO** — xem `FINAL_Q1_RESEARCH_BLUEPRINT_VI.md` §12.
>
> **⚠ Đã qua kiểm toán ngữ nghĩa (Phase 51).** Trước khi đọc bất kỳ tài liệu nào, hãy đọc
> [`SEMANTIC_CONSISTENCY_AUDIT.md`](SEMANTIC_CONSISTENCY_AUDIT.md). Kiểm toán này phát hiện và sửa
> một mâu thuẫn toán học **mức định nghĩa**: bản nháp trước đây dùng công thức của **Mô hình B**
> (\(P\subseteq\Lambda(\pi)\)) trong khi tuyên bố **Mô hình A** (\(\Lambda(\pi)\subseteq P\)), và lấy
> tóm tắt **siêu xấp xỉ** (phần tử tối đa) làm cơ sở của âm tính sound — điều **sai chiều**.
> Mọi tài liệu trong thư mục này đã được đồng bộ theo kết quả kiểm toán.
>
> **Kiểm tra tự động:** `_tools/audit/phase51_final_scan.py` quét các file Markdown trong thư mục này —
> kết quả cuối **0 lỗi, 0 cảnh báo**. Script kiểm chứng toán học: `_tools/audit/phase51_verify_v2.py`.
>
> **⚠ Đã qua kiểm toán tính nhất quán + khóa lý thuyết (Phase 52).** Sau Phase 51, khung đã qua
> **hai vòng kiểm tra bổ sung** — xem [`PHASE52_CONSISTENCY_REPORT.md`](PHASE52_CONSISTENCY_REPORT.md):
>
> | Tài liệu | Nội dung |
> |---|---|
> | [`PHASE52_AUTHOR_DECISION_REGISTER.md`](PHASE52_AUTHOR_DECISION_REGISTER.md) | Sổ đăng ký **Q1–Q8** — 8 quyết định phụ thuộc tác giả, **tất cả đang `PENDING`** (Phase 52 không tự ý chốt) |
> | [`PHASE52_FORMAL_DEFINITIONS_VI.md`](PHASE52_FORMAL_DEFINITIONS_VI.md) | **16 định nghĩa đã khóa** (D52-0..D52-16): Model A, \(\mathcal{F}[v]\), `amin`, policy-independent, U1, positive/negative query, non-empty path, negative certificate, soundness |
> | [`PHASE52_PROOF_OBLIGATIONS.md`](PHASE52_PROOF_OBLIGATIONS.md) | Phân rã **T1–T4** + **P1–P17** thành nghĩa vụ chứng minh (giả thiết, kết luận, bổ đề, trường hợp biên, phản ví dụ, phần đã/chưa chứng minh) |
> | [`PHASE52_COUNTEREXAMPLES.md`](PHASE52_COUNTEREXAMPLES.md) | **CE-1..CE-9** (4 đã dựng bằng máy, 5 còn phải dựng) + **CEA-1..CEA-6** + **CT-1..CT-6** (bẫy kiểm chứng) |
> | [`PHASE52_CONSISTENCY_REPORT.md`](PHASE52_CONSISTENCY_REPORT.md) | Kiểm tra **6 lớp nhất quán** + bảng **7 lỗi** đã sửa |
> | [`PHASE52_NEXT_ACTIONS.md`](PHASE52_NEXT_ACTIONS.md) | Lộ trình hành động ≈ 193 giờ cho Giai đoạn 1–4 |
>
> **Kết quả kiểm tra tự động (Phase 52):** `phase52_consistency_scan.py` quét **31 file**,
> 13 820 dòng, 686 bảng — **6 lớp nhất quán** (mô hình A/B · biểu diễn tối thiểu/tối đa ·
> soundness/completeness · quy ước đường đi không rỗng · hữu hạn→tổng quát · novelty) — kết quả
> **0 lỗi, 0 cảnh báo**.
> Script kiểm chứng toán học `phase52_verify.py`: **23/23 PASS**.
>
> **Trạng thái lý thuyết sau Phase 52:** **`PROVED = 0`** — **chưa** định lý nào được chứng minh.
> Khung đã **sẵn sàng để chứng minh** và **sẵn sàng để quyết định**, nhưng **chưa** được chứng minh
> và **chưa** có quyết định nào được tác giả duyệt. Xem `PHASE52_PROOF_OBLIGATIONS.md` §11.

---

## 1. Đề tài

| | |
|---|---|
| **English** | *Memory-Bounded Sound Partial Indexing for Incremental Label-Constrained Reachability on Directed Acyclic Graphs* |
| **Tiếng Việt** | *Nghiên cứu chỉ mục một phần với bộ nhớ giới hạn và bảo đảm tính đúng đắn cho bài toán khả đạt ràng buộc nhãn trên đồ thị có hướng không chu trình được cập nhật tăng dần* |
| **Ứng dụng** | *Runtime Information Flow Monitoring for AI Agents* — instantiation, không phải phần chính của tuyên bố |
| **Chiến lược** | NARROW SCOPE — DEEP THEORY — STRONG CONTRIBUTION — Q1 TARGET |

---

## 2. Đọc theo thứ tự nào

> **Không** đọc tuần tự 25 tài liệu. Đây là ba lộ trình theo vai trò.

### 2.1. Nếu bạn là tác giả — bắt đầu tuần 1

| # | Tài liệu | Mục đích | Giờ |
|---|---|---|---|
| 1 | `00_DOC_TRUOC_KHI_BAT_DAU.md` | Bứng tranh toàn cảnh + checklist 30 ngày | 45 |
| 2 | `FINAL_Q1_RESEARCH_BLUEPRINT_VI.md` | Bản tóm tắt một tài liệu duy nhất | 60 |
| 3 | `02_PHAM_VI_VA_GIOI_HAN.md` | Biết rõ **không** làm gì | 40 |
| 4 | `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` | Bài toán chính xác | 90 |
| 5 | `04_CAU_HOI_NGHIEN_CUU.md` | Ba RQ | 70 |
| 6 | `06_DONG_GOP_KHOA_HOC_COT_LOI.md` | Đóng góp cốt lõi + 16 tuyên bố cấm | 60 |
| 7 | `17_RUI_RO_VA_GO_NO_GO.md` | Tiêu chí giết + cổng chặn | 60 |
| 8 | `19_CONG_VIEC_TAC_GIA_PHAI_TU_NGHIEN_CU.md` | Biết việc nào **của bạn** | 45 |
| | | | **≈470 phút ≈ 8 giờ** |

> **Sau đó:** `20_` (câu hỏi mở) → `07_` (định lý) → `08_` (mô hình tối ưu) → `09_` (hướng thuật toán) →
> `12_` (thực nghiệm) → `13_` (AI Agent) → `10_` (kiểm toán tính mới) → `15_`/`16_` (công bố) →
> `14_` (sản phẩm) → `18_` (roadmap) → `21_` (tài liệu tham khảo).

### 2.2. Nếu bạn là người đọc bên ngoài — muốn nắm nhanh

| # | Tài liệu | Nội dung |
|---|---|---|
| 1 | `FINAL_Q1_RESEARCH_BLUEPRINT_VI.md` | Toàn bộ khung trong 1 file |
| 2 | `16_PHAN_BIEN_KHOA_HOC_GIA_LAP.md` | Ba reviewer giả lập — **đọc phần này để biết đề tài yếu ở đâu** |
| 3 | `20_CAU_HOI_KHOA_HOC_CHUA_CO_LOI_GIAI.md` | Trạng thái từng tuyên bố |

### 2.3. Nếu bạn là người đọc kỹ thuật — muốn kiểm tra tính nghiêm ngặt

| # | Tài liệu | Nội dung |
|---|---|---|
| 0 | [`SEMANTIC_CONSISTENCY_AUDIT.md`](SEMANTIC_CONSISTENCY_AUDIT.md) | **Bắt đầu ở đây** — kiểm toán mâu thuẫn Model A/B, bằng chứng máy, quyết định và điều kiện kèm theo |
| 1 | `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` | Định nghĩa chuẩn xác |
| 2 | `07_KHUNG_DINH_LY_VA_BO_DE.md` | T1–T4, bổ đề, phản ví dụ — và trạng thái `PROPOSED` |
| 3 | `08_MO_HINH_TOI_UU_HOA.md` | Quy ước kế toán bộ nhớ — nơi nhiều bài hay gian lận |
| 4 | `12_PHUONG_PHAP_THUC_NGHIEM.md` | Giao thức kiểm chứng |
| 5 | `21_DANH_MUC_TAI_LIEU_DA_XAC_MINH.md` | DOI nào đã xác minh, DOI nào **sai** |

---

## 3. Danh mục 25 tài liệu

| # | Tài liệu | Phase | Nội dung |
|---|---|---|---|
| 00 | [`00_DOC_TRUOC_KHI_BAT_DAU.md`](00_DOC_TRUOC_KHI_BAT_DAU.md) | 48 | Tóm tắt điều hành; 3 sự thật nền; 9 kỹ năng; checklist 30 ngày |
| 01 | [`01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md`](01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md) | 33 | Kiểm toán Phase 33; KEEP/REVISE/REMOVE/UNVERIFIED/CONTRADICTION; C-1, C-2; F-01..F-03 |
| 02 | [`02_PHAM_VI_VA_GIOI_HAN.md`](02_PHAM_VI_VA_GIOI_HAN.md) | 34 | IN/OUT OF SCOPE; ranh giới Model A; 4 lớp bảo đảm |
| 03 | [`03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md`](03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md) | 34 | B-APEX; 3 giá trị; ngân sách; chống thiết kế tầm thường D-1..D-10 |
| 04 | [`04_CAU_HOI_NGHIEN_CUU.md`](04_CAU_HOI_NGHIEN_CUU.md) | 35 | RQ1–RQ3 × 10 mục bắt buộc |
| 05 | [`05_GIA_THUYET_KHOA_HOC.md`](05_GIA_THUYET_KHOA_HOC.md) | 35 | 11 giả thuyết; điều kiện bác bỏ; cây phụ thuộc |
| 06 | [`06_DONG_GOP_KHOA_HOC_COT_LOI.md`](06_DONG_GOP_KHOA_HOC_COT_LOI.md) | 36 | MVSC/TQSC/SC; 16 tuyên bố cấm N-1..N-16 |
| 07 | [`07_KHUNG_DINH_LY_VA_BO_DE.md`](07_KHUNG_DINH_LY_VA_BO_DE.md) | 37 | T1–T4; P1–P17; CE-1..CE-9 — **tất cả `PROPOSED`** |
| 08 | [`08_MO_HINH_TOI_UU_HOA.md`](08_MO_HINH_TOI_UU_HOA.md) | 38 | Kế toán bộ nhớ; metric; \(\mathcal{F}(B)\); \(\theta\); D-1 |
| 09 | [`09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md`](09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md) | 40 | 6 hướng A–F; Decision Matrix; SD-1..SD-6 |
| 10 | [`10_KIEM_TOAN_TINH_MOI.md`](10_KIEM_TOAN_TINH_MOI.md) | 39 | Kiểm toán; 8 tiêu chí khoảng trống; OP-1..OP-5 |
| 11 | [`11_MA_TRAN_SO_SANH_CONG_TRINH_TRUOC.csv`](11_MA_TRAN_SO_SANH_CONG_TRINH_TRUOC.csv) | 39 | 17 công trình × 22 cột |
| 12 | [`12_PHUONG_PHAP_THUC_NGHIEM.md`](12_PHUONG_PHAP_THUC_NGHIEM.md) | 42 | Oracle; harness; generator; workload; 13 baseline; báo cáo; ablation; thống kê |
| 13 | [`13_UNG_DUNG_AI_AGENT_SECURITY.md`](13_UNG_DUNG_AI_AGENT_SECURITY.md) | 43 | Threat model; provenance; chính sách; MC-1..MC-4; AL-1..AL-8 |
| 14 | [`14_SAN_PHAM_DONG_GOP_CONG_DONG.md`](14_SAN_PHAM_DONG_GOP_CONG_DONG.md) | 44 | 8 sản phẩm P1–P8; ưu tiên; phát hành |
| 15 | [`15_CHIEN_LUOC_CONG_BO_Q1.md`](15_CHIEN_LUOC_CONG_BO_Q1.md) | 45 | 9 tiêu chí; ma trận tạp chí (SCImago 2025); phản biện 3 reviewer |
| 16 | [`16_PHAN_BIEN_KHOA_HOC_GIA_LAP.md`](16_PHAN_BIEN_KHOA_HOC_GIA_LAP.md) | 45 | 24 điều kiện khắc phục; phản hồi dự kiến của tác giả |
| 17 | [`17_RUI_RO_VA_GO_NO_GO.md`](17_RUI_RO_VA_GO_NO_GO.md) | 46 | K1–K9; 4 nhánh; ngưỡng RQ; cổng G1–G8 |
| 18 | [`18_LIEN_KET_VOI_ROADMAP_1950_GIO.md`](18_LIEN_KET_VOI_ROADMAP_1950_GIO.md) | 47 | Đồng bộ P0–P5; phân bổ theo RQ; timeline |
| 19 | [`19_CONG_VIEC_TAC_GIA_PHAI_TU_NGHIEN_CU.md`](19_CONG_VIEC_TAC_GIA_PHAI_TU_NGHIEN_CU.md) | 48 | 6 nhóm việc; ranh giới AI ↔ tác giả; checklist 30 ngày |
| 20 | [`20_CAU_HOI_KHOA_HOC_CHUA_CO_LOI_GIAI.md`](20_CAU_HOI_KHOA_HOC_CHUA_CO_LOI_GIAI.md) | 48 | 15 OPEN QUESTION; 4 REFUTED; 11 UNVERIFIED; 3 PROPOSED |
| 21 | [`21_DANH_MUC_TAI_LIEU_DA_XAC_MINH.md`](21_DANH_MUC_TAI_LIEU_DA_XAC_MINH.md) | 48 | 22 mục đã xác minh; 5 DOI sai; BibTeX skeleton |
| — | [`FINAL_Q1_RESEARCH_BLUEPRINT_VI.md`](FINAL_Q1_RESEARCH_BLUEPRINT_VI.md) | 48 | Tài liệu tổng hợp chính |
| — | [`EXECUTION_STATUS_VI.md`](EXECUTION_STATUS_VI.md) | 51 | Tracker checkpoint |
| — | [`SEMANTIC_CONSISTENCY_AUDIT.md`](SEMANTIC_CONSISTENCY_AUDIT.md) | **51** | **Kiểm toán mâu thuẫn Model A/B; bảng so sánh; phân tích antichain; quyết định** |
| — | [`PHASE52_AUTHOR_DECISION_REGISTER.md`](PHASE52_AUTHOR_DECISION_REGISTER.md) | **52** | **Sổ đăng ký Q1–Q8 — tất cả `PENDING`** |
| — | [`PHASE52_FORMAL_DEFINITIONS_VI.md`](PHASE52_FORMAL_DEFINITIONS_VI.md) | **52** | **16 định nghĩa đã khóa (D52-0..D52-16)** |
| — | [`PHASE52_PROOF_OBLIGATIONS.md`](PHASE52_PROOF_OBLIGATIONS.md) | **52** | **P1–P17, T1–T4; `PROVED = 0`** |
| — | [`PHASE52_COUNTEREXAMPLES.md`](PHASE52_COUNTEREXAMPLES.md) | **52** | **CE-1..CE-9, CEA-1..CEA-6, CT-1..CT-6** |
| — | [`PHASE52_CONSISTENCY_REPORT.md`](PHASE52_CONSISTENCY_REPORT.md) | **52** | **6 lớp nhất quán; 7 lỗi đã sửa** |
| — | [`PHASE52_NEXT_ACTIONS.md`](PHASE52_NEXT_ACTIONS.md) | **52** | **Lộ trình hành động ≈ 193 giờ** |
| — | `README.md` | 52 | Tài liệu này |

---

## 4. Năm điều cần biết trước khi bắt đầu

| # | Điều | Vì sao quan trọng |
|---|---|---|
| 1 | **Bốn định lý đều `PROPOSED — UNPROVEN`** | Tài liệu này **không** viết lời chứng minh thay tác giả |
| 2 | **Mô hình A chính thức; Model B ngoài phạm vi** | Hai mô hình **không** tương đương (mâu thuẫn C-1) — đã kiểm chứng bằng máy, 12 397/20 000 mẫu trả lời khác nhau |
| 2b | **MỘT biến tóm tắt TỐI THIỂU đủ cho cả hai chiều** | Tóm tắt tối đa (siêu xấp xỉ) **không** suy ra được phép dương tính — sai 1 809/3 412 (53,02 %) mẫu. Tóm tắt tối thiểu \(S[v]=\operatorname{amin}(\mathcal{F}[v])\): **0 sai ở cả hai chiều** (dương 0/3 412, âm 0/2 224). Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3, §4 |
| 3 | **U1 chính thức; U2 là mở rộng tùy chọn** | Hai mô hình cập nhật **không** tương đương (mâu thuẫn C-2) |
| 4 | **\(\mathrm{FNR}=0\) là điều kiện tiên quyết**, không phải một metric | Một âm tính giả làm mất hiệu lực mọi metric khác |
| 5 | **Khoảng trống chưa kết luận** | Bốn bài quyết định **chưa đọc toàn văn** — K1/K6 chưa có kết luận |

---

## 5. Phân biệt trạng thái nội dung

Mọi nội dung trong bộ khung này mang một trong bảy nhãn:

| Nhãn | Ý nghĩa | Hệ quả |
|---|---|---|
| **VERIFIED FACT** | Đã xác minh từ tài liệu gốc | Có thể trích dẫn |
| **ESTABLISHED PRIOR ART** | Đã có công trình công bố | Có thể trích dẫn |
| **RESEARCH HYPOTHESIS** | Giả thuyết của đề tài — **chưa** kiểm chứng | **Việc của tác giả** |
| **PROPOSED DESIGN** | Thiết kế đề xuất — **chưa** hiện thực | **Việc của tác giả** |
| **OPEN QUESTION** | Câu hỏi còn bỏ ngỏ trong lĩnh vực | Nêu trong bài |
| **UNVERIFIED CLAIM** | Được tuyên bố nhưng **chưa** xác minh | Phải xác minh hoặc xoá |
| **REFUTED CLAIM** | Đã bị bác bỏ | Chống lặp lại sai lầm |

> **Lưu ý:** **không** có tuyên bố nào về kết quả thực nghiệm của đề tài ở trạng thái "VERIFIED" —
> vì đề tài **chưa** chạy thực nghiệm nào. Đó là **đúng** và **phải giữ nguyên**.

---

## 6. Ranh giới vai trò AI ↔ tác giả

| AI **đã** làm | Tác giả **phải** làm |
|---|---|
| Khung lý thuyết, định nghĩa, giả thuyết | **Chứng minh** hoặc **bác bỏ** |
| Thiết kế phương pháp thực nghiệm | **Chạy** và tạo ra số liệu |
| Ma trận so sánh, khung phản biện | **Đối chiếu** với công trình mới |
| Tổng hợp tài liệu tham khảo | **Đọc toàn văn**, trích dẫn chính xác |
| Đề xuất cấu trúc thuật toán | **Thiết kế và hiện thực** |
| Viết bản nháp các tài liệu này | **Viết bài báo** |

> Chi tiết: `19_CONG_VIEC_TAC_GIA_PHAI_TU_NGHIEN_CU.md`.

---

## 7. Nguồn ngoài

| # | Nguồn | Dùng cho |
|---|---|---|
| 1 | `../11_RESEARCH_FOUNDATION_AUDIT/` | Kiểm toán nền tảng, GAP-01..GAP-09, quyết định GO/NO-GO gốc |
| 2 | `../14_RESEARCH_STARTER_KIT_VI/` | Lộ trình học tập 30 tuần đầu, lịch 1.950 giờ, sổ rủi ro |
| 3 | `../_tools/audit/` | Script kiểm toán và sinh ma trận so sánh |
| 4 | `scimagojr 2025.csv` (repo root) | Quartile tạp chí — **SCImago 2025**, không phải JCR |
| 5 | `../_tools/secret_scan.py` | Quét secret bắt buộc trước mỗi lần push |

---

## 8. Quy tắc bản quyền

| # | Quy tắc |
|---|---|
| 1 | **Không** đưa toàn văn bài báo có bản quyền lên repo công khai |
| 2 | **Không** đưa log provenance thật có dữ liệu nhạy cảm |
| 3 | Chỉ trích dẫn + DOI cho công trình của người khác |
| 4 | Dữ liệu tổng hợp: CC0 / CC-BY-4.0 |
| 5 | Mã của đề tài: Apache-2.0 hoặc MIT |
| 6 | **Không** force-push; quét secret trước mỗi lần push |

---

## 9. Ngày mốc quan trọng

| # | Mốc | Ngày | Nội dung |
|---|---|---|---|
| 1 | Bắt đầu | **07/12/2026** | Tuần 1 |
| 2 | **G2** | **23/01/2027** | Đọc xong 4 bài quyết định → kết luận K1/K2/K6 |
| 3 | G4 (K5) | 26/03/2027 | Generator tổng hợp hoặc prototype instrumentation |
| 4 | **G5/G6** | **02/04/2027** | Bản nháp T1 + kết quả đo antichain |
| 5 | G7 | 08/10/2027 | \(\mathcal{F}(B)\) đo được; ít nhất một RQ PASS |
| 6 | G8 | 03/12/2027 | Bản thảo + artifact |
| 7 | **Nộp** | **06/02/2028** | Hạn cứng tuần 61 |
| 8 | Kết thúc | 05/03/2028 | Tuần 65 |

---

## 10. Liên kết nhanh

| Cần | Mở |
|---|---|
| Tóm tắt một file | `FINAL_Q1_RESEARCH_BLUEPRINT_VI.md` |
| Biết đề tài yếu ở đâu | `16_PHAN_BIEN_KHOA_HOC_GIA_LAP.md` |
| Biết việc nào của mình | `19_CONG_VIEC_TAC_GIA_PHAI_TU_NGHIEN_CU.md` |
| Biết khi nào dừng | `17_RUI_RO_VA_GO_NO_GO.md` |
| Kiểm tra DOI | `21_DANH_MUC_TAI_LIEU_DA_XAC_MINH.md` |
| Lịch 1.950 giờ | `18_LIEN_KET_VOI_ROADMAP_1950_GIO.md` |

---

*Đây là **bộ khung nghiên cứu**, không phải bộ giáo trình. Nó không chứa lời chứng minh, kết quả thực nghiệm, hay tuyên bố novelty đã xác minh.*
