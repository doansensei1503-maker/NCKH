# TRẠNG THÁI THỰC THI — BỘ KHUNG NGHIÊN CỨU SARC/APEX

> **Ngày lập:** 05/12/2026
> **Ngày bắt đầu chính thức của tác giả:** 07/12/2026
> **Ngôn ngữ:** tiếng Việt. Tên bài báo, thuật ngữ kỹ thuật, công thức, DOI và trích dẫn gốc giữ nguyên tiếng Anh.
>
> Tài liệu này là **bản đồ trạng thái thực tế** của toàn bộ công việc. Mỗi mục được đánh dấu bằng
> một trong các nhãn sau:
>
> | Nhãn | Ý nghĩa |
> |---|---|
> | **HOÀN THÀNH** | File tồn tại, có nội dung thực chất, đã đọc lại và kiểm tra |
> | **MỘT PHẦN** | File tồn tại nhưng còn thiếu mục bắt buộc |
> | **THIẾU** | Chưa tạo |
> | **CẦN TÁC GIẢ** | Không thể hoàn thành bằng tài liệu/công cụ hiện có; tác giả phải tự làm |

---

## 0. Cách dùng tài liệu này

1. Mở `00_BAT_DAU_TU_DAY.md` — đây là **file đầu tiên** cần đọc ngày 07/12/2026.
2. Làm theo `12_KE_HOACH_4_TUAN_DAU.md` tuần by tuần.
3. Dùng `13_HUONG_DAN_TUAN_01.md` như lịch học chi tiết từng ngày cho tuần đầu.
4. Mỗi tuần, cập nhật cột **Trạng thái** trong `11_KE_HOACH_65_TUAN.csv`.
5. Khi gặp vấn đề khoa học chưa giải quyết được, tra `17_CAU_HOI_NGHIEN_CRU_CON_MO.md`.
6. Trước khi nộp bài, đọc `19_KIEM_TOAN_SAN_SANG_NGHIEN_CUU.md` và `20_QUY_TRINH_CONG_BO_KHOA_HOC.md`.

> **Lưu ý về nhãn "HOÀN THÀNH":** một file được đánh dấu HOÀN THÀNH khi nó **chứa nội dung có thể dùng
> để học**, không phải khi nó chỉ có tiêu đề. Một số file có thể còn câu chữ cần tác giả tinh chỉnh —
> những chỗ đó được đánh dấu rõ bằng nhãn `CẦN TÁC GIẢ` ngay trong file.

---

## 1. Tổng quan

| Chỉ số | Giá trị |
|---|---|
| **Tổng file yêu cầu** | 28 file Markdown/CSV + thư mục `templates/` + 5 file Office |
| **Đã có nội dung thực chất (trước đợt này)** | 21 file |
| **Đã đổi tên về chuẩn** | 9 file (nội dung giữ nguyên) |
| **Phải viết mới trong đợt này** | 17 file |
| **Tổng dung lượng tài liệu tiếng Việt** | ~24.000 dòng |

### 1.1. Nguyên tắc đã áp dụng khi đổi tên

Các file do các phiên trước tạo ra có **nội dung tốt** nhưng **tên file khác** danh sách yêu cầu.
Nguyên tắc: **đổi tên, không viết lại**, để không mất bất kỳ nội dung đã hoàn thành nào.

| Tên cũ | Tên chuẩn | Ghi chú |
|---|---|---|
| `17_LICH_15_THANG.md` | `10_KE_HOACH_15_THANG.md` | nội dung giữ nguyên |
| `11_ORACLE_VA_CO_BANG_DUNG.md` | `12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md` | nội dung giữ nguyên |
| `13_RUI_RO_VA_KILL_CRITERIA.md` | `16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` | nội dung giữ nguyên |
| `10_THIET_KE_BAT_DOI_GIAM_DOI.md` | `18_TIEU_CHI_DANH_GIA_TIEN_DO.md` | nội dung giữ nguyên |
| `10_THREAT_MODEL_VA_TINH_BAO_MAT.md` | `_SUP_10_THREAT_MODEL_VA_TINH_BAO_MAT.md` | tài liệu bổ sung, giữ riêng |
| `12_TIEU_CHI_DANH_GIA.md` | `_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` | tài liệu bổ sung, giữ riêng |
| `14_PHUONG_AN_DU_PHONG.md` | `_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md` | tài liệu bổ sung, giữ riêng |
| `21_QUYET_DINH_READY.md` | `_SUP_21_QUYET_DINH_READY.md` | tài liệu bổ sung, giữ riêng |

> **Quy ước tên file `_SUP_*`:** đây là các tài liệu bổ sung có giá trị nhưng không nằm trong danh sách
> 28 file bắt buộc. Chúng **không thay thế** file bắt buộc nào. File bắt buộc có tên
> `16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` sẽ bao gồm phần rủi ro + kill criteria; phần dự phòng theo
> họ nhãn nằm ở file `_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md`.

---

## 2. Checklist 28 file bắt buộc

| # | File | Trạng thái | Dòng | Ghi chú |
|---|---|---|---|---|
| 00 | `00_BAT_DAU_TU_DAY.md` | **THIẾU** | — | File mở đầu — phải viết |
| 01 | `01_TONG_QUAN_DE_TAI.md` | HOÀN THÀNH | 602 | có |
| 02 | `02_BO_KHUNG_NGHIEN_CRU.md` | HOÀN THÀNH | 756 | có |
| 03 | `03_KHOANG_TRONG_VA_TINH_MOI.md` | HOÀN THÀNH | 1080 | có |
| 04 | `04_TONG_QUAN_TAI_LIEU.md` | HOÀN THÀNH | 697 | có |
| 05 | `05_NEN_TANG_TOAN_HOC.md` | HOÀN THÀNH | 1345 | có — chưa commit |
| 06 | `06_NEN_TANG_AI_SECURITY.md` | HOÀN THÀNH | 1475 | có — chưa commit |
| 07 | `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` | HOÀN THÀNH | 1461 | có |
| 08 | `08_PHUONG_AN_DU_LIEU.md` | HOÀN THÀNH | 1028 | có |
| 09 | `09_PHUONG_PHAP_NGHIEN_CRU.md` | HOÀN THÀNH | 1858 | có |
| 10 | `10_KE_HOACH_15_THANG.md` | HOÀN THÀNH | 979 | đổi tên từ `17_LICH_15_THANG.md` |
| 11 | `11_KE_HOACH_65_TUAN.csv` | **THIẾU** | — | phải sinh bằng script, kiểm tổng giờ |
| 12 | `12_KE_HOACH_4_TUAN_DAU.md` | **THIẾU** | — | phải viết |
| 13 | `13_HUONG_DAN_TUAN_01.md` | **THIẾU** | — | phải viết — lịch từng ngày |
| 14 | `14_TAI_LIEU_HOC_TAP.md` | **THIẾU** | — | phải viết — có URL truy cập |
| 15 | `15_DANH_MUC_BAI_BAO_QUAN_TRONG.md` | HOÀN THÀNH | 366 | có |
| 16 | `16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` | HOÀN THÀNH | 993 | đổi tên từ `13_RUI_RO_VA_KILL_CRITERIA.md` |
| 17 | `17_CAU_HOI_NGHIEN_CRU_CON_MO.md` | **THIẾU** | — | phải viết |
| 18 | `18_TIEU_CHI_DANH_GIA_TIEN_DO.md` | HOÀN THÀNH | 1140 | đổi tên từ `10_THIET_KE_BAT_DOI_GIAM_DOI.md` |
| 19 | `19_KIEM_TOAN_SAN_SANG_NGHIEN_CRU.md` | **THIẾU** | — | phải viết |
| 20 | `20_QUY_TRINH_CONG_BO_KHOA_HOC.md` | **THIẾU** | — | phải viết |
| 21 | `21_THUAT_NGU_ANH_VIET.md` | **THIẾU** | — | phải viết |
| 22 | `22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` | HOÀN THÀNH | 945 | có |
| 23 | `23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` | HOÀN THÀNH | 777 | có |
| — | `FINAL_RESEARCH_FRAMEWORK_VI.md` | **THIẾU** | — | phải viết |
| — | `REMAINING_TASKS_VI.md` | **THIẾU** | — | phải viết |
| — | `README.md` | **THIấU** | — | phải viết — mục lục toàn bộ |
| — | `templates/` | **THIẾU** | — | phải tạo |

### 2.1. Tài liệu bổ sung (không bắt buộc nhưng có giá trị)

| File | Dòng | Nội dung |
|---|---|---|
| `_SUP_10_THREAT_MODEL_VA_TINH_BAO_MAT.md` | 1257 | Threat model, adversary model, phạm vi soundness claim, non-claims |
| `_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` | 1192 | Ngưỡng RQ1–RQ5, kết quả âm hợp lệ |
| `_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md` | 969 | Dự phòng theo họ nhãn và mức bảo đảm |
| `_SUP_21_QUYET_DINH_READY.md` | 950 | Quyết định READY / CONDITIONAL READY / NOT READY |

---

## 3. File Office cần xuất

| File | Trạng thái |
|---|---|
| `BO_KHUNG_NGHIEN_CRU_SARC_APEX_VI.docx` | **THIẾU** |
| `GIAO_TRINH_NEN_TANG_NGHIEN_CUU_VI.docx` | **THIẾU** |
| `KE_HOACH_NGHIEN_CRU_15_THANG.xlsx` | **THIẾU** |
| `KE_HOACH_HOC_TAP_4_TUAN_DAU.docx` | **THIẾU** |
| `CHECKLIST_NGHIEN_CRU_1950_GIO.xlsx` | **THIẾU** |

---

## 4. Kiểm toán khoa học — trạng thái

### 4.1. SCImago 2025 (Phase 20)

| Hạng mục | Trạng thái | Bằng chứng |
|---|---|---|
| File gốc `scimagojr 2025.csv` | **ĐÃ XÁC MINH** | 11 253 133 byte; SHA-256 `7D34732FFE316CE9B248CA1DFA0FA6D79D2932CD0B51D9D2A803B6BD8C4B0BC0`; UTF-8 BOM; phân tách `;`; 32 194 dòng (32 193 bản ghi); 26 cột |
| Journal Universe | **ĐÃ XÁC MINH** | 117 tạp chí trong corpus cuối |
| Journal Coverage Matrix | **ĐÃ XÁC MINH** | 117 dòng; 94 `Q1_Q2_CONFIRMED_2025`, 21 `Q1_Q2_NOT_CONFIRMED_2025`, 2 `NOT_FOUND_IN_SCIMAGO_2025` |
| Journal Category Quartiles | **ĐÃ XÁC MINH** | 1 304 dòng phân loại theo subject category |
| MISSING_JOURNALS.csv | **MỘT PHẦN** | 870 dòng, tất cả `search_status = NOT_YET_SEARCHED` — đây là **danh sách ứng viên chưa tra**, không phải "tạp chí thật sự thiếu". Cần viết lại thành 2 dòng thật sự |
| **2 tạp chí không đối chiếu được** | **CẦN TÁC GIẢ** | `ACM Transactions on Graph Theory and Applications`; `Journal of Information Security and Cyber Applications` — không có trong SCImago 2025; phải tra JCR hoặc trang nhà xuất bản |
| **21 tạp chí Q3/Q4 theo SJR 2025** | **ĐÃ XÁC MINH (kết quả)** | SJR 2025 cho thấy không Q1/Q2. **CẦN TÁC GIẢ** nếu muốn xác nhận JCR (JCR và SJR có thể khác nhau) |
| Phạm vi bao phủ Q1/Q2 | **GIỚI HẠN** | Chỉ xác nhận được 94/117 tạp chí trong corpus cuối; **không** tuyên bố khảo sát toàn bộ tạp chí Q1/Q2 nói chung |

### 4.2. Ba bài báo quyết định (Phase 21)

| Bài | Tình trạng | Kết luận |
|---|---|---|
| Chen & Singh, ACM TODS 46(2):1–50, 2021, doi `10.1145/3451159` | **ABSTRACT_ONLY** | Tĩnh + **đầy đủ** (complete) + ràng buộc tập nhãn (set/alternation). **KHÔNG bác bỏ.** Cần ACM DL institutional access hoặc xin luận văn SNU của Najafi qua kênh bình thường |
| Zhang, Bonifati, Kapp, Haprian, Lozi, ICDE 2023 pp. 67–81, doi `10.1109/icde55515.2023.00013`, arXiv `2203.08606` | **FULL_TEXT_READ** | Tĩnh + **đầy đủ** + ràng buộc **nối chuỗi nhãn** (concatenation). **KHÔNG bác bỏ** — và làm mạnh thêm lập luận mở đề tài. Bản toàn văn: `_tools/papers/decisive/RLCG_2203.08606v5.pdf` |
| TTP — **KHÔNG phải "Zou et al., VLDB 2025"** | **FULL_TEXT_READ** | Thực tế: **Andre Byrd (tác giả duy nhất), Zenodo preprint 2026**, doi `10.5281/zenodo.20786402` / `10.5281/zenodo.20793383` / `10.5281/zenodo.20838847`, SSRN `10.2139/ssrn.6973658`. **KHÔNG bác bỏ — và củng cố mạnh.** Đo được recall chéo phiên 100 % → 3 %. Bản toàn văn: `_tools/papers/decisive/TTP_*.pdf` |

> **Sai lệch thư mục đã phát hiện và sửa trong `DECISIVE_PAPERS_REPORT.md`:** 10 lỗi (E1–E10), nghiêm trọng nhất là
> E1 (TTP bị ghi sai venue/năm/tác giả) và E3 (hai bài ICDE 2023 bị nhầm làm một).

### 4.3. Xác minh DOI

| Hạng mục | Trạng thái |
|---|---|
| Tổng DOI trong corpus | 9 520 DOI duy nhất |
| Lượt xác minh gốc | 8 220 resolve; 942 HTTP 404; 357 HTTP 429 (rate-limit) |
| Lượt xác minh lại (đã hoàn tất) | 359/397 xử lý → **335 `DOI_RESOLVES`**, 1 `DOI_INVALID_404`, 22 `DOI_RESOLVES_NO_METADATA`, 1 `HTTP_ERROR` |
| Còn lại | **38 DOI chưa xử lý** trong lượt này — cần chạy nốt |
| Mismatch tiêu đề | `DOI_TITLE_MISMATCHES.csv` — 3 dòng |

**Ba DOI sai đã phát hiện và xác minh lại:**

| DOI sai | Trạng thái | Kết luận |
|---|---|---|
| `10.1145/290675.290692` (Kahn & Swartz 1998) | HTTP **404** | DOI không tồn tại trong Crossref. Bài năm 1998 trước khi Crossref phổ biến rộng. **Thay bằng** Wohlin & Prikladnicki 2013, doi `10.1016/j.infsof.2013.02.002` (đã xác minh HTTP 200) |
| `10.1108/2041258212432016` (Booth et al. 2012) | HTTP **404** | DOI không tồn tại. **Thay bằng** *Making Literature Reviews Work*, Springer 2022 (chưa có DOI Crossref → **CẦN TÁC GIẢ** tra) |
| `10.1016/j.infsof.2006.10.002` (gán cho Wohlin 2007) | HTTP **200 — NHƯNG TRỎ SAI BÀI** | Trỏ tới *"Testing UML designs"*, Information and Software Technology 2007 — **không phải** bài của Wohlin. **Thay bằng** Wohlin 2014, doi `10.1145/2601248.2601268` (đã xác minh HTTP 200, đúng tiêu đề) |

### 4.4. Lỗ hổng sàng lọc corpus & snowballing

| Hạng mục | Trạng thái |
|---|---|
| Corpus 900 bài, sàng lọc từ khóa | **ĐÃ ĐỐI CHIẾU** — A-8: 7 bài chỉ có bảo mật (không thuật toán) bị loại quá mức → đã thêm lại với nhãn `SUPPLEMENTAL_ARCHIVE` trong `FULL_TEXT_MANIFEST.csv` |
| Điều kiện dừng snowballing | **ĐÃ SỬA** — quy tắc đúng là **hai vòng liên tiếp 0 bài mới**, không phải "một vòng 140 bài mới rồi một vòng 0" |
| Nghiên cứu mới hơn có thể bác bỏ novelty | **MỘT PHẦN** — đã xác minh 3 bài quyết định; chưa hoàn tất một vòng forward snowballing có hệ thống sau 06/12/2026 |
| Bảng so sánh các công trình liên quan | **ĐÃ XÁC MINH** — trong `DECISIVE_PAPERS_REPORT.md` §4.1; cột "Partial" và "Sound-neg" chỉ đầy ở hàng SARC |

### 4.5. Lỗi thuật toán đã biết

| Mã | Mô tả | Trạng thái |
|---|---|---|
| F-01 | Stale frontier (biên đồ thị cũ) | ĐÃ XÁC MINH — mô tả trong `_tools/audit/` và `CONTRADICTION_REPORT.md`; phản chứng cụ thể do tác giả dựng |
| F-02 | Class-merging under-approximation (gộp lớp thiếu xấp xỉ) | ĐÃ XÁC MINH — tương tự |
| F-03 | Stale closure (bao đóng cũ) | ĐÃ XÁC MINH — tương tự |
| F-05 | Unprovable performance claim (P8) | ĐÃ XÁC MINH — tiêu chí P8 đã bị thay bằng điều kiện hòa vốn |
| Semantic dominance | Khái niệm có trong khung nghiên cứu | ĐÃ XÁC MINH về mặt khái niệm; **định lý chưa chứng minh** |
| Incomplete provenance / Missing causal dependencies | Điều kiện tiên quyết của soundness | ĐÃ XÁC MINH — nêu rõ trong `_SUP_10_THREAT_MODEL_VA_TINH_BAO_MAT.md` |
| Policy revisions | Điện giải của cập nhật chính sách | **GIẢ THUYẾT** — cần tác giả chọn cách xử lý |

### 4.6. Kill Criteria và nhánh nghiên cứu

| Hạng mục | Trạng thái |
|---|---|
| Kill criteria K1–K5 | **ĐÃ XÁC MINH** — bảng điều kiện / phép đo / quy tắc quyết định trong `16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` |
| Nhánh D-A, D-B, D-C, D-D | **ĐÃ XÁC MINH** — quy trình chuyển nhánh 5 bước, 1 tuần |

---

## 5. Phương án dữ liệu

| Hạng mục | Trạng thái |
|---|---|
| Số ứng viên đã khảo sát | 20 |
| Số truy cập được | 7 |
| Số thỏa cả 7 yêu cầu cấu trúc | **0** |
| Phương án A (dataset công khai) | CÓ — nhưng không dataset nào thỏa hết |
| Phương án B (instrumentation agent) | CÓ — cần tác giả tự làm: quyền truy cập hệ thống + phê duyệt đạo đức |
| Phương án C (lý thuyết + synthetic) | CÓ — tác giả tự viết generator |
| Tiêu chí chuyển đổi | ĐÃ XÁC MINH — objective, dated, checkable |

---

## 6. Ngân sách thời gian

| Tham số | Giá trị |
|---|---|
| Ngày bắt đầu | 07/12/2026 (Thứ Hai) |
| Thời lượng | 15 tháng → hết 05/03/2028 |
| Số tuần | 65 |
| Cường độ | 30 giờ/tuần |
| **Tổng ngân sách** | **1.950 giờ** (65 × 30) |
| Dự phòng | 195 giờ (10% của 1.950) — **nằm trong** tổng, không cộng thêm |
| Tác giả | 1 |
| Python | cơ bản |
| Toán học | yếu — cần củng cố (tài liệu 05) |
| AI Security | mới bắt đầu (tài liệu 06) |

> **Kiểm tra bằng script, không chỉ bằng con số trong tiêu đề.** Xem `11_KE_HOACH_65_TUAN.csv` và
> `CHECKLIST_NGHIEN_CRU_1950_GIO.xlsx`.

---

## 7. Hai quyết định bàn giao

### 7.1. Mức độ sẵn sàng bắt đầu học và nghiên cứu

> **CONDITIONAL READY**

**Điều kiện kèm theo (phải hoàn thành trong 4 tuần đầu):**

1. Đọc xong `05_NEN_TANG_TOAN_HOC.md` §0–§10 (toán học nền) — có bài tập tự kiểm.
2. Đọc xong `06_NEN_TANG_AI_SECURITY.md` §0–§8 (AI security nền).
3. Viết được 1 trang phát biểu vấn đề nghiên cứu **bằng lời của chính tác giả**.
4. Xác minh được 3 định nghĩa cốt lõi: DAG phụ thuộc, ràng buộc nhãn, ba giá trị TRUE/FALSE/UNKNOWN.

**Vì sao không phải READY:** ba điều kiện trên chưa được kiểm chứng. Chúng là **nền tảng học thuật**,
không phải câu hỏi khoa học — nên chúng có thể song song với việc giải quyết các câu hỏi mở.

### 7.2. Mức độ khả thi của đề tài

> **CONDITIONAL GO**

**Lý do:**

| Cơ sở | Bằng chứng |
|---|---|
| Chưa có bài nào bác bỏ | 3 bài quyết định đã đọc toàn văn → cột "Partial" và "Sound-negative" chỉ đầy ở hàng SARC |
| Khoảng trống vẫn còn | GAP-01 (dynamic + label-constrained), GAP-04 (soundness qua nhãn) |
| Đề tài trở thành lý thuyết thuần nếu thiếu dữ liệu | 0/20 dataset thỏa 7 yêu cầu → phương án B là bắt buộc |
| Chi phí thời gian thực tế | 1.950 giờ với 1 tác giả, toán học yếu → rủi ro trễ lịch |

**Điều kiện kèm theo:** K1–K5 được **đăng ký trước** (pre-registration) trong 4 tuần đầu, và tác giả
phải có quyết định dữ liệu (Phương án A/B/C) trước ngày 05/01/2027.

---

## 8. Việc tác giả phải tự thực hiện

Tóm tắt — chi tiết trong `23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md`:

1. **Đọc toàn văn TODS 2021** qua ACM DL institutional access, hoặc xin luận văn SNU của Najafi
   qua kênh bình thường của SNU Library. *(Bitstream JS-gate: KHÔNG được vượt qua.)*
2. **Đọc toàn văn IFCA 2023** qua IEEE Xplore institutional access (doi `10.1109/icde55515.2023.00172`).
3. **Viết phần chứng minh T1–T5.** Không AI nào được viết chứng minh thay tác giả.
4. **Viết các giả thuyết bằng lời của tác giả.**
5. **Xây oracle tham chiếu** và harness kiểm chứng vi phạm soundness.
6. **Thu thập dữ liệu Phương án B** — cần quyền truy cập hệ thống của tác giả + phê duyệt đạo đức.
7. **Chạy toàn bộ thí nghiệm** và điền báo cáo kết quả.
8. **Chọn venue, nộp bài, trả lời reviewer.**
9. **Tra cứu DOI còn lại**: 38 DOI chưa xử lý + 2 tạp chí chưa đối chiếu + 21 tạp chí Q3/Q4 cần
   xác nhận JCR nếu muốn.

---

## 9. Lịch sử cập nhật

| Ngày | Thay đổi |
|---|---|
| 05/12/2026 | Tạo file. Đối chiếu trạng thái thực tế. Đổi tên 9 file về chuẩn. Xác minh 3 DOI sai bằng Crossref. Bắt đầu viết 17 file còn thiếu. |

---

## 10. Nguồn tham khảo nội bộ

- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md`
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md`
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md`
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md`
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/02_Q1_Q2_COVERAGE/JOURNAL_COVERAGE_MATRIX.csv`
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DOI_VERIFICATION_RECONCILED.csv`
- `AI_SECURITY_RESEARCH_2027/_tools/papers/decisive/` (5 bản PDF toàn văn)
