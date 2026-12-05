# 21 — QUYẾT ĐỊNH READY

> **Tài liệu tự học (teaching document)** cho tác giả của đề tài SARC / APEX.
>
> **SARC**: *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent
> Provenance Graphs*; thuật toán **APEX** (*Absence Proof EXactness* — tên làm việc tạm thời).
>
> **Ngôn ngữ:** tiếng Việt; thuật ngứ kỹ thuật song ngữ ở lần xuất hiện đầu. Tên bài báo, tên
> tác giả, DOI, công thức, tên biến, mã định danh giữ nguyên tiếng Anh.
>
> **Đối tượng:** biết Python cơ bản, yếu toán học, chưa có kinh nghiệm nghiên cứu.
>
> **Ngày lập:** 05/12/2026 (ngày bắt đầu chính thức của lịch 15 tháng).

---

## 0. Tài liệu này trả lời câu hỏi gì

Một câu: **"Tôi đã sẵn sàng để bắt đầu triển khai chưa?"**

Câu trả lời có **ba vế**, và chúng là **ba tài liệu khác nhau**:

| Vế | Câu hỏi | Trả lời bằng | Mục |
|---|---|---|---|
| **Vế 1 — Sẵn sàng** | Các điều kiện tiên quyết (tài liệu, toán, thuật toán, dữ liệu, công cụ, viết, đạo đức, venue) có đủ không? | Checklist 8 chiều | [§2](#2-checklist-sẵn-sàng-theo-tám-chiều) |
| **Vế 2 — Hướng nghiên cứu** | Đề tài còn đáng làm không? | GO / CONDITIONAL GO / REVISE / NO-GO | ](#24-chiều-d-dữ-liệu) |
| **Vế 3 — Ghi nhận** | Điều gì đã quyết định, khi nào, dựa trên bằng chứng nào, và cái gì sẽ đảo ngược nó? | Decision record | ](#27-chiều-e-đạo-đức-và-liêm-chính-học-học) |

**Ba vế này độc lập.** Bạn có thể **READY** về mặt sẵn sàng mà vẫn **REVISE** về hướng — và
đó là một tình huống **bình thường**, không phải mâu thuẫn.

> **Trạng thái các định lý:** **T1** (soundness), **T2** (đặc trưng không gian), **T3** (cận
> dưới), **T4** (chi phí khấu hao), **T5** (tính cực đại của ngữ nghĩa ba giá trị) đều là
> **PROPOSED — CHƯA CÓ LỜI CHỨNG MINH NÀO TỒN TẠI**. Tài liệu này **không** viết lời chứng
> minh, và **không** coi bất kỳ mục nào trong checklist là "đã đạt" chỉ vì một định lý đã được
> **phát biểu**.

---

## Mục lục (Table of Contents)

- [0. Tài liệu này trả lời câu hỏi gì](#0-tài-liệu-này-trả-lời-câu-hỏi-gì)
- [1. Cách đọc trạng thái](#1-cách-đọc-trạng-thái)
- [2. Checklist sẵn sàng theo tám chiều](#2-checklist-sẵn-sàng-theo-tám-chiều)
  - ](#21-chiều-l-tài-liệu)
  - ](#22-chiều-m-toán-học)
  - ](#23-chiều-a-thiết-kế-thuật-toán)
  - ](#24-chiều-d-dữ-liệu)
  - ](#25-chiều-t-công-cụ)
  - ](#26-chiều-w-viết)
  - ](#27-chiều-e-đạo-đức-và-liêm-chính-học-học)
  - ](#28-chiều-v-venue)
- [3. Tổng hợp trạng thái](#3-tổng-hợp-trạng-thái)
- ](#4-phán-đoán-hướng-nghiên-cứu-go-conditional-go-revise-no-go)
  - [4.1. Bốn mức và tiêu chí](#41-bốn-mức-và-tiêu-chí)
  - [4.2. Tiêu chí đảo ngược từng mức](#42-tiêu-chí-đảo-ngược-từng-mức)
  - [4.3. Phán đoán hiện tại](#43-phán-đoán-hiện-tại)
  - ](#44-bảng-tra-nhanh-k1k5-điều-kiện-kích-hoạt-nguyên-văn-từ-nguồn)
- ](#5-phán-đoán-ready-ready-conditional-ready-not-ready)
  - [5.1. Tiêu chí và phán đoán hiện tại](#51-tiêu-chí-và-phán-đoán-hiện-tại)
  - [5.2. Điều kiện đi kèm của CONDITIONAL READY](#52-điều-kiện-đi-kèm-của-conditional-ready)
- ](#6-kế-hoạch-hành-động-30-60-90-ngày)
- ](#7-decision-record-bản-ghi-quyết-định)
- [8. Bài tập (6 bài, kèm đáp án)](#8-bài-tập-6-bài-kèm-đáp-án)
- [9. Vấn đề cần tác giả quyết định](#9-vấn-đề-cần-tác-giả-quyết-định)
- [Nguồn tham khảo](#nguồn-tham-khảo)

---

# 1. Cách đọc trạng thái

## 1.1. Bốn trạng thái

| Trạng thái | Nghĩa là gì | Hành động |
|---|---|---|
| **ĐÃ ĐẠT** (MET) | Điều kiện **đã** thỏa mãn, có bằng chứng trong repo | Không cần làm gì |
| **CHỜ** (PENDING) | Điều kiện **chưa** thỏa mãn nhưng **không bị chặn** bởi gì cả — bạn tự làm được | Đưa vào lịch 30/60/90 ngày |
| **BỊ CHẶN** (BLOCKED) | Điều kiện **không** thỏa mãn và **không thể** tự thỏa mãn — cần quyền truy cập, dữ liệu, hoặc quyết định từ bên ngoài | Nêu **đúng hành động cụ thể** tác giả phải làm, và ngày hạn |
| **CHƯA XÁC MINH** | Không biết — chưa đủ thông tin để nói đạt hay không | Cần một phép đo hoặc một tra cứu |

## 1.2. Quy tắc về trạng thái BỊ CHẶN

**Mỗi mục BỊ CHẶN phải có ba trường:**

| Trường | Ví dụ |
|---|---|
| **Điều kiện bị chặn** | "Đọc toàn văn Chen & Singh, ACM TODS 46(2):1–50, 2021, doi `10.1145/3451159`" |
| **Hành động cụ thể** | "Gửi email xin quyền truy cập ACM DL qua thư viện trường; nếu không có, ghi đơn xin gia hạn; nếu vẫn không, dùng `DECISIVE_PAPERS_REPORT.md` §4.5 để xác minh gián tiếp qua nguồn độc lập" |
| **Hạn** | "Trước 12/01/2027" |

**Điều KHÔNG được làm:** ghi "BỊ CHẶN — cần quyền truy cập" mà không nêu hành động và hạn. Đó là
một **lời than phiền**, không phải một mục checklist. Và mục đó sẽ **không bao giờ** được giải
quyết.

## 1.3. Quy tắc về cột "Bằng chứng"

**Mỗi mục ĐÃ ĐẠT phải trỏ tới một đường dẫn thật** trong repo. Không phải "xem tài liệu nội
bộ" — mà là **đường dẫn cụ thể có số phần**. Đây là nguyên tắc của `_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` §6
(ma trận truy vết), áp dụng cho checklist sẵn sàng.

---

# 2. Checklist sẵn sàng theo tám chiều

## 2.1. Chiều L — Tài liệu

**Câu hỏi:** Bạn đã đọc đủ để biết đề tài còn sống không, và có thể trích dẫn chính xác không?

| # | Mục | Trạng thái | Bằng chứng / Hành động | Hạn |
|---|---|---|---|---|
| **L-1** | Bộ khởi động 12 tài liệu tiếng Việt đã đọc | **ĐÃ ĐẠT** | `14_RESEARCH_STARTER_KIT_VI/` — 12 file, tự soạn cho dự án này | — |
| **L-2** | **Bốn** bài quyết định đã đọc **toàn văn** | **CHỜ** | Đọc `Chen & Singh` (TODS 2021), `IFCA` (ICDE 2023), `TTP` (Zenodo 2026), `CSUR` survey. Ghi chú ở `NOTES/papers/` theo mẫu `16` §2.2 | Tuần 6 |
| **L-3** | Bảng phán đoét 5 hàng × 9 cột cho 4 bài | **CHỜ** | `DECISIVE_PAPERS_REPORT.md` §4.1 — điền cho cả 4 bài, có trích dẫn số trang | Tuần 6 |
| **L-4** | Rà kho 900 bài theo bộ lọc K2 | **CHỜ** | Bộ lọc: *certified absence*, *sound non-leakage*, *non-interference across sessions*, *agent flow*. Lưu kết quả vào `NOTES/` | Tuần 8 |
| **L-5** | **TODS 2021 toàn văn** | **BỊ CHẶN** | **Điều kiện:** đọc toàn văn `Chen & Singh`, *ACM TODS* 46(2):1–50, 2021, doi `10.1145/3451159` (paywall). **Hành động:** xin quyền truy cập ACM DL qua thư viện trường; nếu không có, dùng `DECISIVE_PAPERS_REPORT.md` §4.5 (đường hợp pháp khác) để xác minh gián tiếp. **Hạn: 12/01/2027** | 12/01/2027 |
| **L-6** | **IFCA 2023 toàn văn** | **BỊ CHẶN** | **Điều kiện:** đọc toàn văn `IFCA` (Pang, Zou, Liu), *ICDE* 2023, pp. 2220–2234, doi `10.1109/icde55515.2023.00172`; bản mở: arXiv `2203.08606`. **Hành động:** dùng **bản arXiv** `2203.08606` — đây là bản **mở**, không cần quyền truy cập. **Hạn: 12/01/2027** | 12/01/2027 |
| **L-7** | TTP toàn văn | **CHỜ** | `TTP` = **Andre Byrd** (tác giả duy nhất), Zenodo preprint 2026, doi `10.5281/zenodo.20786402` / `10.5281/zenodo.20793383` / `10.5281/zenodo.20838847` — **mở**, không bị chặn | Tuần 6 |
| **L-8** | Mọi DOI trong bản thảo đã **tra cứu lại** | **CHỜ** | Tra cứu trực tiếp tại doi.org, lưu URL cạnh mỗi DOI | Tuần 54 |
| **L-9** | Tuyên bố novelty có **phạm vi** rõ | **ĐÃ ĐẠT** | `NOVELTY_VERIFICATION_REPORT.md` §7 — công thức tuyên bố được khuyến nghị | — |
| **L-10** | Bảng đối chiếu baseline đã lập | **CHỜ** | `18_TIEU_CHI_DANH_GIA_TIEN_DO.md` §5.1 — 9 baseline: DLCR, SEA 2025, Landmark, GRAIL, DAGGER, DBL, bounded-hop DFS, brute-force DFS, APEX | Tuần 33 |

**Tóm tắt chiều L:** 3 ĐÃ ĐẠT · 5 CHỜ · 2 BỊ CHẶN (một trong hai có bản mở nên tự giải được).

## 2.2. Chiều M — Toán học

**Câu hỏi:** Bạn có đủ nền tảng toán để **đọc và viết** phần lý thuyết, và bạn đã ghi rõ điều
gì là chưa chứng minh?

| # | Mục | Trạng thái | Bằng chứng / Hành động | Hạn |
|---|---|---|---|---|
| **M-1** | Nền tảng toán đọc được (lattice, đơn điệu, antichain, đặc trưng) | **ĐÃ ĐẠT** | `05_NEN_TANG_TOAN_HOC.md` — tài liệu tự học đã soạn | — |
| **M-2** | Định nghĩa `project`, `satisfies`, `FRESH` **đã viết** | **CHỜ** | `PAPER/semantics.md` §FRESH — định nghĩa thô, **không** lời chứng minh | Tuần 18 |
| **M-3** | Ví dụ tay cho mỗi định nghĩa | **CHỜ** | `NOTES/math/lattice_notes.md` — ≥ 3 ví dụ/định nghĩa, đồ thị 6 đỉnh | Tuần 8 |
| **M-4** | T1–T5 **đã phát biểu** | **ĐÃ ĐẠT** | `FINAL_RESEARCH_FRAMEWORK.md` §10 — trạng thái **PROPOSED** | — |
| **M-5** | T1–T5 **đã chứng minh** | **CHƯA XÁC MINH** | **Không có lời chứng minh nào tồn tại.** Trạng thái chính thức: **PROPOSED**. Không có hành động nào trong checklist này làm thay đổi điều này | — |
| **M-6** | Bản nháp T1 (đầy đủ hoặc một phần) | **CHỜ** | Ngân sách **60 h** (`13` VĐ-3). Ghi trong `NOTES/proofs/`, **không** vào `PAPER/` | Tuần 16 |
| **M-7** | Bản nháp T2 (đặc trưng không gian) | **CHỜ** | Tương tự; đây là điều kiện của RQ2-lý thuyết | Tuần 16 |
| **M-8** | Nỗ lực nghiêm túc cho T3 (cận dưới) | **CHỜ** | `NOTES/proofs/T3_attempt.md` — ghi rõ đã thử gì, kết luận gì | Tuần 16 |
| **M-9** | Biết **khi nào dừng** T1 | **ĐÃ ĐẠT** | `16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` §3 (K3) + §4.3 (ngân sách chuyển nhánh 12/20/30 h) | — |
| **M-10** | Phân biệt được "chứng minh" / "kiểm chứng thực nghiệm" / "đề xuất" | **ĐÃ ĐẠT** | `_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` §5 (bốn mức độ tuyên bố) + `16` bài 16.6 (quy trình quét từ khóa) | — |

**Tóm tắt chiều M:** 5 ĐÃ ĐẠT · 5 CHỜ · 0 BỊ CHẶN · 1 CHƯA XÁC MINH (M-5 — **và đây là
điểm quan trọng nhất của chiều M**).

**Ghi chú về M-5:** M-5 được ghi là **CHƯA XÁC MINH** chứ không phải **BỊ CHẶN**, vì nó
**không phải** thứ bị chặn bởi ai cả — nó là thứ **chưa tồn tại**. Khác biệt này quan trọng: một
mục BỊ CHẶN có một hành động và một người chịu trách nhiệm; M-5 không có hành động nào đảm bảo
được.

## 2.3. Chiều A — Thiết kế thuật toán

| # | Mục | Trạng thái | Bằng chứng / Hành động | Hạn |
|---|---|---|---|---|
| **A-1** | Mô hình vấn đề đã định nghĩa (đồ thị có nhãn, chỉ-chèn, truy vấn) | **ĐÃ ĐẠT** | `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §1–§2 | — |
| **A-2** | Bốn họ nhãn đã đặc tả | **ĐÃ ĐẠT** | `07` §3 — `Singletons`, `Conjunctive`, `Monotone`, `Regular` | — |
| **A-3** | Điều kiện soundness đã đặc tả | **ĐÃ ĐẠT** | `07` §3 — điều kiện thiết kế, ghi rõ **chưa chứng minh** | — |
| **A-4** | Giả thuật APEX đã mô tả | **ĐÃ ĐẠT** | `07` §6 (giả thuật) + §7 (`FRESH`) | — |
| **A-5** | Ma trận 4 họ × 4 trục đã lập | **CHỜ** | `PAPER/semantics.md` — mỗi ô có nguồn: định lý / phép đo / "chưa biết" | Tuần 18 |
| **A-6** | Oracle độc lập — **2** cài đặt | **CHỜ** | `src/apex/oracle.py` + `src/apex/oracle_alt.py`; kiểm tra: `oracle.py` **không** import `index` | Tuần 21 |
| **A-7** | Harness kiểm thử vi sai chạy | **CHỜ** | `src/harness/differential.py`; `Soundness rate` = 1,0 | Tuần 28 |
| **A-8** | Log lỗi có cấu trúc | **CHỜ** | `NOTES/failures/` theo mẫu `12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md` §7 | Tuần 23 |
| **A-9** | Bài test hồi quy cho F-01/F-02/F-03 | **CHỜ** | `tests/test_regression_F01.py` (và F02, F03) — **không** được xoá | Tuần 23 |
| **A-10** | Cập nhật tăng dần giữ được tính tươi | **CHỜ** | `NOTES/dynamics/freshness_report.md` — cả hai chế độ chèn | Tuần 28 |
| **A-11** | Chi phí xây dựng / bảo trì đã đo | **CHỜ** | `results/` — theo `10` §2 (chỉ số chính) | Tuần 35 |
| **A-12** | Ba lỗi đã biết đã được **sửa** | **CHỜ** | `CHANGELOG.md` — F-01, F-02, F-03 + nguyên nhân + bài test | Tuần 28 |

**Tóm tắt chiều A:** 5 ĐÃ ĐẠT · 7 CHỜ · 0 BỊ CHẶN.

**Về A-12 — một lưu ý:** F-01/F-02/F-03 là **lỗi đã phát hiện trong quá trình phát triển**, và
`GO_NO_GO_DECISION.md` §7 nói rõ chúng đã được phát hiện ("And it has detected them
already"). Đây là **tài sản** của dự án, không phải gánh nặng — xem `14` §5.2 (nhánh D-2).

## 2.4. Chiều D — Dữ liệu

| # | Mục | Trạng thái | Bằng chứng / Hành động | Hạn |
|---|---|---|---|---|
| **D-1** | Đã khảo sát tập dữ liệu công khai | **ĐÃ ĐẠT** | `DATASET_FEASIBILITY.md` §6 — kết luận: không có tập nào có đồ thị nhân quả tác tử **có nhãn cạnh** | — |
| **D-2** | Ba nút điều khiển đã xác định | **ĐÃ ĐẠT** | `08_PHUONG_AN_DU_LIEU.md` §6 — synthetic (2–3 tuần), instrumentation (6–10 tuần), pivot D-B | — |
| **D-3** | Năm họ đồ thị đã định nghĩa | **ĐÃ ĐẠT** | `DATASET_FEASIBILITY.md` §6 — Erdős–Rényi, scale-free, R-MAT, preferential attachment, layered agent-shaped | — |
| **D-4** | Hai chế độ gán nhãn (i.i.d. + tương quan) | **ĐÃ ĐẠT** | `08` §7.3 — bắt buộc để kết luận âm **có thông tin** | — |
| **D-5** | Bộ sinh DAG có nhãn chạy được, có ground truth công bố | **CHỜ** | `src/generators/` — ground truth **độc lập** với oracle | Tuần 14 |
| **D-6** | Hai chế độ chèn (tôpông + đối địch) | **CHỜ** | `src/generators/` + `src/apex/index.py` | Tuần 27 |
| **D-7** | Chỉ số fidelity đã đo | **CHỜ** | `08` §8 — nếu không có đồ thị tác tử thật, phải nêu **đe dọa độ tin cậy** | Tuần 38 |
| **D-8** | Instrumentation trên hệ thống thật | **BỊ CHẶN** | **Điều kiện:** thu được DAG nhân quả có nhãn từ ≥ 1 phiên tác tử thật. **Hành động (tác giả):** xác định một hệ thống tác tử nội bộ có thể tiếp cận được, rồi đánh giá khả thi trong 2 tuần. **Lưu ý:** lịch 15 tháng **không** dành 6–10 tuần cho việc này (xem `17` VĐ-5) — nếu bạn muốn làm, đó là **quyết định phạm vi** cần ghi. **Hạn quyết định: 31/01/2027** | 31/01/2027 |
| **D-9** | Ground truth công bố kèm bộ sinh | **CHỜ** | `results/ground_truth/` + `README.md` mô tả định dạng | Tuần 28 |

**Tóm tắt chiều D:** 4 ĐÃ ĐẠT · 4 CHỜ · 1 BỊ CHẶN.

**Về D-8:** đây là mục BỊ CHẶN duy nhất mà **lịch 15 tháng không đủ giờ cho** (6–10 tuần =
180–300 h, gần hết dự trữ). Vì vậy hành động ở đây là **quyết định phạm vi**, không phải "làm
nó". Xem `17` VĐ-5.

## 2.5. Chiều T — Công cụ

| # | Mục | Trạng thái | Bằng chứng / Hành động | Hạn |
|---|---|---|---|---|
| **T-1** | Môi trường Python tái lập được | **CHỜ** | `16_HUONG_DAN_TU_NGHIEN_CUU.md` §3: venv, `pip-compile`, `requirements.txt` đã commit | Tuần 1 |
| **T-2** | Phiên bản Python đã ghim | **CHỜ** | `pyproject.toml`: `requires-python = ">=3.11,<3.13"` | Tuần 1 |
| **T-3** | Hạt giống cố định và **ghi log** | **CHỜ** | `src/apex/seeding.py` + log có `config_id`, `seed`, `timestamp`, `git_commit` | Tuần 1 |
| **T-4** | `make reproduce` chạy từ checkout sạch | **CHỜ** | `Makefile` — mục tiêu `reproduce` | Tuần 49 |
| **T-5** | Kiểm thử: unit + property + regression | **CHỜ** | `pytest` + `hypothesis`; mỗi lỗi F-0x có một file regression | Tuần 24 |
| **T-6** | Máy đo, phiên bản, cấu hình đã ghi | **CHỜ** | `results/environment.json` | Tuần 33 |
| **T-7** | Dữ liệu thô theo từng bản thể hiện được commit | **CHỜ** | `results/` — **không** gitignore | Tuần 39 |
| **T-8** | Script sinh bảng từ dữ liệu thô | **CHỜ** | `scripts/make_tables.py` — **không** gõ tay số vào bảng | Tuần 40 |
| **T-9** | `LICENSE` + `CITATION.cff` | **CHỜ** | Artefact | Tuần 48 |
| **T-10** | Tài liệu sử dụng artefact | **CHỜ** | `README.md` — cài đặt, chạy, hiểu đầu ra | Tuần 48 |

**Tóm tắt chiều T:** 0 ĐÃ ĐẠT · 10 CHỜ · 0 BỊ CHẶN.

**Ghi chú:** chiều T là chiều **duy nhất** chưa có mục nào đạt — vì nó phụ thuộc vào việc bạn
**bắt đầu code**. Đó là điểm bạn cần đạt tới trong 2 tuần đầu.

## 2.6. Chiều W — Viết

| # | Mục | Trạng thái | Bằng chứng / Hành động | Hạn |
|---|---|---|---|---|
| **W-1** | Cấu trúc bài báo đã chốt | **ĐÃ ĐẠT** | `_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md` §5 (cấu trúc theo từng nhánh) + `PAPER/` mapping trong `16` §4.2 | — |
| **W-2** | Thư mục `PAPER/` với 8 file | **CHỜ** | `intro`, `related_work`, `model`, `semantics`, `theory`, `algorithm`, `evaluation`, `limitations` | Tuần 41–46 |
| **W-3** | `PAPER/limitations.md` **tồn tại từ đầu** | **CHỜ** | Ghi mỗi giới hạn ngay khi phát hiện — **không** để dành cuối | Tuần 1 |
| **W-4** | Ma trận truy vết tuyên bố → bằng chứng | **CHỜ** | `_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` §6 — mẫu 7 cột, 11 dòng | Tuần 40 |
| **W-5** | Nhật ký nghiên cứu | **CHỜ** | `NOTES/LOG.md` theo mẫu `16` §5.2 — ghi **mỗi ngày** | Liên tục |
| **W-6** | Mẫu checkpoint tuần | **CHỜ** | `NOTES/CHECKPOINT_YYYY-Www.md` theo mẫu `16` §5.4 | Hằng tuần |
| **W-7** | Quy trình chống lời chứng minh giả | **ĐÃ ĐẠT** | `16` bài 16.6 — 5 bước quét từ khóa | — |
| **W-8** | Mỗi RQ có **ngưỡng pass khách quan** | **ĐÃ ĐẠT** | `_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` §2 — RQ1.1…RQ5.6 | — |
| **W-9** | Bản thảo đầy đủ | **CHỜ** | Cổng G5 | Tuần 52 |
| **W-10** | Abstract ≤ 200 từ | **CHỜ** | `PAPER/intro.md` | Tuần 47 |

**Tóm tắt chiều W:** 4 ĐÃ ĐẠT · 6 CHỜ.

## 2.7. Chiều E — Đạo đức và liêm chính học học

| # | Mục | Trạng thái | Bằng chứng / Hành động | Hạn |
|---|---|---|---|---|
| **E-1** | Không có tuyên bố novelty vượt quá bằng chứng | **ĐÃ ĐẠT** | `NOVELTY_VERIFICATION_REPORT.md` §7 — công thức tuyên bố được khuyến nghị | — |
| **E-2** | Phân biệt S-1 (soundness chỉ mục) / S-2 (độ trung thành mô hình) | **ĐÃ ĐẠT** | `01_TONG_QUAN_DE_TAI.md` §4.3 + tiền đề A6 | — |
| **E-3** | Phạm vi bảo đảm nêu rõ (chỉ luồng dữ liệu tường minh) | **CHỜ** | `PAPER/limitations.md` — không phải decision hijacking | Tuần 46 |
| **E-4** | Mọi tuyên bố định lượng có nhãn mức độ bằng chứng | **CHỜ** | `12` §5 — bốn nhãn: ĐÃ XÁC MINH / CÓ BẰNG CHỨNG MỘT PHẦN / KHÔNG ĐƯỢC HỖ TRỢ / BỊ BÁC BỎ | Tuần 40 |
| **E-5** | Chính sách công bố việc sử dụng AI đã biết | **BỊ CHẶN** | **Điều kiện:** biết chính sách của venue đích về công bố AI. **Hành động:** đọc "Policy on the use of AI" của venue sau khi chọn venue (Tuần 47) — và **tuyên bố** trong bài báo. **Hạn: 03/12/2027** | 03/12/2027 |
| **E-6** | Không trích dẫn thứ chưa đọc; không trích nội dung do AI sinh | **CHỜ** | Mỗi trích dẫn phải có **số trang**; kiểm tra bằng `16` bài 16.6 bước 3–4 | Tuần 54 |
| **E-7** | Không số liệu nào chưa đo mà bị viết như đã đo | **CHỜ** | Mọi con số phải sinh từ `scripts/make_tables.py` | Tuần 40 |
| **E-8** | Bảo mật dữ liệu thật (nếu có D-8) | **CHỜ** | Chỉ công bố đặc trưng tổng hợp hoặc truy cập có kiểm soát | Khi có D-8 |
| **E-9** | Quyền tác giả phân bổ rõ | **ĐÃ ĐẠT** | `23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` — tác giả duy nhất | — |

**Tóm tắt chiều E:** 4 ĐÃ ĐẠT · 4 CHỜ · 1 BỊ CHẶN (E-5 — **tự giải được** sau khi chọn venue).

## 2.8. Chiều V — Venue

| # | Mục | Trạng thái | Bằng chứng / Hành động | Hạn |
|---|---|---|---|---|
| **V-1** | Đã khảo sát venue và ràng buộc của chúng | **ĐÃ ĐẠT** | `JOURNAL_SELECTION.md` — PVLDB, TODS, ICDE, VLDBJ, NDSS, IEEE S&P, USENIX Security, CCS, ICSE, FSE, ASE, TOSEM | — |
| **V-2** | Đã biết checks gây **desk rejection** | **ĐÃ ĐẠT** | `JOURNAL_SELECTION.md` §5 | — |
| **V-3** | Checklist xác minh bắt buộc trước khi nộp | **ĐÃ ĐẠT** | `JOURNAL_SELECTION.md` §7 + `12` §7 (checklist reviewer) | — |
| **V-4** | **Venue cụ thể đã chọn** | **CHỜ** | Chọn ở Tuần 47, **sau** khi biết kết quả RQ nào đạt — vì venue phụ thuộc vào loại đóng góp (D-A/D-B/D-C/D-D) | Tuần 47 |
| **V-5** | Call-for-papers của venue đã đọc | **CHỜ** | Đọc CFP + mẫu bài báo 2–3 bài gần nhất trong năm hiện tại | Tuần 47 |
| **V-6** | Hạn nộp cụ thể | **CHỜ** | **Cần tác giả xác nhận:** có ràng buộc cố định nào không (hội nghị, kỳ hạn)? Xem `17` VĐ-6 | Tuần 1 |
| **V-7** | Artefact submission (nếu venue yêu cầu) | **CHỜ** | ACM Artefact Evaluation / IEEE Artefact Evaluation — tùy venue | Tuần 55 |

**Tóm tắt chiều V:** 3 ĐÃ ĐẠT · 4 CHỜ · 0 BỊ CHẶN.

---

# 3. Tổng hợp trạng thái

| Chiều | ĐÃ ĐẠT | CHỜ | BỊ CHẶN | CHƯA XÁC MINH | Tổng mục |
|---|---|---|---|---|---|
| **L — Tài liệu** | 3 | 5 | 2 | 0 | 10 |
| **M — Toán học** | 5 | 5 | 0 | 1 | 11 |
| **A — Thuật toán** | 5 | 7 | 0 | 0 | 12 |
| **D — Dữ liệu** | 4 | 4 | 1 | 0 | 9 |
| **T — Công cụ** | 0 | 10 | 0 | 0 | 10 |
| **W — Viết** | 4 | 6 | 0 | 0 | 10 |
| **E — Đạo đức** | 4 | 4 | 1 | 0 | 9 |
| **V — Venue** | 3 | 4 | 0 | 0 | 7 |
| **TỔNG** | **28** | **45** | **4** | **1** | **78** |

**Đọc bảng này đúng cách:** 28/78 mục đã đạt là **đúng mức** cho ngày 05/12/2026 — đề tài
đã có **khung đầy đủ** (tài liệu, mô hình, thuật toán, rủi ro, kế hoạch) nhưng **chưa có code**.

**Và mục CHƯA XÁC MINH duy nhất (M-5) là mục quan trọng nhất trong toàn bộ bảng.** Không phải
vì nó khó, mà vì nó **là điều không thể sửa bằng công sức** — nó là kết quả khoa học.

---

# 4. Phán đoán hướng nghiên cứu: GO / CONDITIONAL GO / REVISE / NO-GO

## 4.1. Bốn mức và tiêu chí

| Mức | Nghĩa là gì | Tiêu chí khách quan |
|---|---|---|
| **GO** | Đề tài **đã** tồn tại và **đã** biết đường đi | (a) K1 **không** kích hoạt; (b) K2 **không** kích hoạt; (c) khoảng trống nghiên cứu **có bằng chứng** (`NOVELTY_VERIFICATION_REPORT.md` §7); (d) đủ **một** đóng góp khả thi trong 15 tháng |
| **CONDITIONAL GO** | Đề tài còn sống **với điều kiện** | (a) K1 **không** kích hoạt; (b) **một** điều kiện lớn phải được thỏa (ví dụ: K5 sẽ giết nếu không có bộ sinh); (c) điều kiện **có hạn** và **có hành động** |
| **REVISE** | Đề tài còn sống nhưng **cần đổi hướng** | (a) K1 **hoặc** K2 kích hoạt; (b) cần chuyển sang D-B / D-C / D-D; (c) việc chuyển được **ghi** trong `REVISED_DECISION.md` |
| **NO-GO** | Dừng dự án | (a) **Không** còn đóng góp khả thi; (b) **không** có đường thoát nào; (c) đã xét D-D (`14` §6.2) và vẫn không đủ |

**Quan trọng:** `GO_NO_GO_DECISION.md` §7 nói rõ — **ngay cả khi K1–K5 đều kích hoạt, dự án
không kết thúc**, vì nhánh D-D là **vô điều kiện**. Vì vậy **NO-GO là hiếm** và chỉ xảy ra
khi đã hết cả D-D.

## 4.2. Tiêu chí đảo ngược từng mức

| Mức hiện tại | Bị đảo ngược thành | Khi nào |
|---|---|---|
| **GO** | → CONDITIONAL GO | K1 hoặc K2 kích hoạt **sau** Tuần 6 (tức bài bằng chứng mới xuất hiện); hoặc K3 kích hoạt; hoặc R-T-01 chuyển sang "Cao" |
| **GO** | → REVISE | K1 **hoặc** K2 kích hoạt (bất kỳ lúc nào); hoặc O7 không đạt được sau Tuần 26 → D-B |
| **GO** | → NO-GO | Tất cả đóng góp khả thi đã cạn; đã xét D-D |
| **CONDITIONAL GO** | → GO | Điều kiện được thỏa (ví dụ: bộ sinh chạy được trước Tuần 14) |
| **CONDITIONAL GO** | → REVISE | Điều kiện **không** thỏa và hạn đã qua |
| **CONDITIONAL GO** | → NO-GO | Như trên |
| **REVISE** | → GO (D-A trở lại) | Bằng chứng cho thấy K1 **không** kích hoạt **và** đã hoàn thành điều kiện đã nêu trong `REVISED_DECISION.md` |
| **REVISE** | → CONDITIONAL GO | Đã pivot sang nhánh mới và nhánh mới có đủ điều kiện cơ bản |
| **REVISE** | → NO-GO | Đã xét D-D và vẫn không đủ |
| **NO-GO** | → bất kỳ | Chỉ khi có **bằng chứng mới** (bài mới, dữ liệu mới), không phải vì "thấy tiếc" |

## 4.3. Phán đoán hiện tại

> ## CONDITIONAL GO
>
> **Lý do:**
>
> 1. **K1 không kích hoạt — nhưng CHƯA ĐƯỢC XÁC MINH.** Bốn bài quyết định **chưa** được đọc
>    toàn văn (mục L-2 CHỜ). Đây là lý do phán đoán là **CONDITIONAL**, không phải GO.
> 2. **K2 không kích hoạt — nhưng CHƯA ĐƯỢC XÁC MINH.** Rà kho 900 bài (L-4) chưa làm.
> 3. **Khoảng trống nghiên cứu CÓ bằng chứng** — `NOVELTY_VERIFICATION_REPORT.md` §6–§7, và
>    `03_KHOANG_TRONG_VA_TINH_MOI.md` đã đặt tản công khoảng trống.
> 4. **Có ít nhất hai đóng góp khả thi** trong 15 tháng: O1 + O5 (đã có đặc tả) và O2/O6
>    (có thể đo được, không cần lời chứng minh).
>
> **Điều kiện kèm theo (bắt buộc):**
>
> | # | Điều kiện | Hệ quả cụ thể | Hành động | Hạn |
> |---|---|---|---|---|
> | **CR-1** | Bốn bài quyết định phải được đọc toàn văn và K1/K2 phải được **kết luận bằng văn bản** | Nếu K1 hoặc K2 kích hoạt, toàn bộ kế hoạch phải pivot — trước khi bạn viết mã nhiều | Đọc + điền bảng phán đoét + viết `REVISED_DECISION.md` | Tuần 7 (22/01/2027) |
> | **CR-2** | Môi trường + hạt giống phải chạy được | Mọi phép đo sẽ không tái lập được → không có bằng chứng nào đáng tin | Theo `16` §3 | Tuần 1 |
> | **CR-3** | `Soundness rate` phải bằng 1,0 trên mọi bản thể hiện đã thử | Nếu không, mọi metric khác mất nghĩa; K3 kích hoạt | Theo `11` | Tuần 28 |
> | **CR-4** | Phải có **một** đóng góp không phụ thuộc lời chứng minh T1 | Bảo đảm dự án còn sản phẩm ngay cả khi T1 không bao giờ được chứng minh | O1 + O5 là hai đóng góp như vậy; giữ chúng **không phụ thuộc** vào kết quả T1 | Xuyên suốt |
> | **CR-5** | Instrumentation phải được **quyết định** (làm / không làm) trước Tuần 13 | Lịch 15 tháng không đủ giờ cho 6–10 tuần instrumentation; nếu không quyết định, bạn sẽ lãng phí quý giờ | Ghi vào `REVISED_DECISION.md` | 31/01/2027 |
>
> **Điều kiện tuyệt đối (không thể thương lượng):** nếu `Soundness rate` < 1,0 ở bất kỳ thời
> điểm nào, **không** được báo cáo bất kỳ metric nào khác, và **không** được nộp ở dạng hiện tại.

### 4.4. Bảng tra nhanh K1–K5 — điều kiện kích hoạt (nguyên văn từ nguồn)

Điều kiện kích hoạt dưới đây được trích **nguyên văn** từ
`11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` §5. Bản dịch tiếng
Việt đầy đủ (kèm cách đo và quy tắc quyết định) nằm ở `16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` §3.

| Tiêu chí | Tên | Hạn (lộ trình gốc) | Điều kiện kích hoạt (nguyên văn) |
|---|---|---|---|
| **K1** | Prior-art collision | End of Week 4 | *"any of the three provides a* sound-negative, partial, dynamic, label-constrained *mechanism, or certified agent-level absence"* |
| **K2** | Security-framing redundancy | End of Week 4 | *"TTP, Fides, PACE, or another paper in the 900-paper corpus already provides certified absence / sound non-leakage for AI-agent flows across sessions, at a comparable level of rigour"* |
| **K3** | Theoretical infeasibility | End of Week 12 | *"after 12 weeks, the soundness argument cannot even be made rigorous, or the lower-bound attempt reveals that the sound-partial regime is trivially empty or trivially equivalent to a complete index"* |
| **K4** | Label-product emptiness | End of Week 12 | *"measured antichain sizes are super-quadratic in practice — i.e. the label product destroys A3"* |
| **K5** | Dataset blocker | End of Week 10 | *"by Week 10 neither a working synthetic pipeline nor a credible instrumentation prototype exists"* |

> **Hai lưu ý về bảng này:**
>
> 1. **Hạn ghi ở đây là của lộ trình gốc** (bắt đầu 04/01/2027). Lịch 15 tháng của bạn bắt đầu
>    07/12/2026 — **lệch 4 tuần**. Bảng ánh xạ sang lịch của bạn nằm ở `10_KE_HOACH_15_THANG.md`
>    §8.1. Đây là **quyết định đã ghi** (DR-3) trong ](#27-chiều-e-đạo-đức-và-liêm-chính-học-học).
> 2. **K1 trong nguồn nói "any of the three"** — ba bài quyết định: `Chen & Singh` (TODS 2021),
>    `IFCA` (ICDE 2023), `TTP`. Bộ khởi động này đọc **bốn** bài (thêm bài khảo sát `CSUR`) —
>    xem DR-7.

---

# 5. Phán đoán READY: READY / CONDITIONAL READY / NOT READY

## 5.1. Tiêu chí và phán đoán hiện tại

| Mức | Tiêu chí |
|---|---|
| **READY** | (a) Không có mục nào **BỊ CHẶN** ảnh hưởng đóng góp cốt lõi; (b) Tất cả mục trong 8 chiều đều **ĐÃ ĐẠT** hoặc **CHỜ với hạn**; (c) `Soundness rate` = 1,0; (d) ít nhất **một** RQ đạt PASS; (e) bản thảo đầy đủ; (f) `make reproduce` chạy từ checkout sạch |
| **CONDITIONAL READY** | (a) Các mục cốt lõi đạt; (b) còn mục **CHỜ** hoặc **BỊ CHẶN** không ảnh hưởng đóng góp cốt lõi; (c) **điều kiện đi kèm được viết ra** với 5 trường |
| **NOT READY** | (a) Một tiêu chí giết đã kích hoạt; **hoặc** (b) một mục BỊ CHẶN ảnh hưởng đóng góp cốt lõi mà không có đường thoát; **hoặc** (c) chưa trả lời RQ nào |

> ## Phán đoán hiện tại: **CONDITIONAL READY**
>
> **Lý do:**
>
> | Tiêu chí | Trạng thái |
> |---|---|
> | (a) Không mục BỊ CHẶN nào ảnh hưởng đóng góp cốt lõi | **CHƯA XÁC MINH** — L-5 (TODS toàn văn) **là** ảnh hưởng định khung lý thuyết, nhưng có đường thoát (`DECISIVE_PAPERS_REPORT.md` §4.5) |
> | (b) Các mục cốt lõi đạt | ✅ — mô hình, đặc tả ngữ nghĩa, điều kiện soundness, giả thuật đều có |
> | (c) Điều kiện đi kèm được viết ra | ✅ — xem [§5.2](#52-điều-kiện-đi-kèm-của-conditional-ready) |
> | (d) `Soundness rate` = 1,0 | ❌ **CHƯA** — mã chưa viết |
> | (e) Ít nhất một RQ đạt PASS | ❌ **CHƯA** — chưa có phép đo |
> | (f) Bản thảo đầy đủ | ❌ **CHƯA** — đúng như kế hoạch |
> | (g) `make reproduce` | ❌ **CHƯA** — đúng như kế hoạch |
>
> **Điểm quan trọng:** bốn tiêu chí (d)–(g) **chưa** đạt là **đúng như kế hoạch** — chúng là
> kết quả của giai đoạn P2–P4. Phán đoán **CONDITIONAL READY** ở ngày 05/12/2026 nghĩa là:
> **bạn có thể bắt đầu, với điều kiện.**

## 5.2. Điều kiện đi kèm của CONDITIONAL READY

Mỗi điều kiện có **năm trường** (theo `12` §1.2).

```text
ĐIỀU KIỆN CR-1 — Bốn bài quyết định chưa được đọc toàn văn
  Nội dung:        K1 và K2 chưa thể kết luận; nếu một trong hai kích hoạt, kế hoạch
                    phải pivot trước khi viết mã nhiều.
  Hệ quả cụ thể:   Không được bắt đầu viết `src/apex/index.py` trước khi có
                    `REVISED_DECISION.md`.
  Việc phải làm:   Đọc 4 bài; điền bảng 5×9; viết `REVISED_DECISION.md`.
  Hạn:             Tuần 7 — 22/01/2027.
  Người chịu trách nhiệm: Tác giả.

ĐIỀU KIỆN CR-2 — Môi trường và hạt giống chưa chạy được
  Nội dung:        Chưa có môi trường tái lập được; chưa có kiểm soát hạt giống.
  Hệ quả cụ thể:   Mọi phép đo sẽ không tái lập được; bài báo sẽ không có bằng
                    chứng nào đáng tin; reviewer không thể kiểm tra.
  Việc phải làm:   Theo `16_HUONG_DAN_TU_NGHIEN_CUU.md` §3: venv, `pip-compile`,
                    `requirements.txt`, `Makefile`, `src/apex/seeding.py`.
  Hạn:             Tuần 1 — 13/12/2026.
  Người chịu trách nhiệm: Tác giả.

ĐIỀU KIỆN CR-3 — Soundness chưa kiểm chứng được
  Nội dung:        Chưa có mã, chưa có oracle độc lập, chưa có harness.
  Hệ quả cụ thể:   Không được viết bất kỳ tuyên bố soundness nào trong bài báo
                    ngoài "điều kiện đã được đặc tả".
  Việc phải làm:   Theo `10_KE_HOACH_15_THANG.md` P2 (tuần 17–28).
  Hạn:             Tuần 28 — 20/06/2027.
  Người chịu trách nhiệm: Tác giả.

ĐIỀU KIỆN CR-4 — Lời chứng minh T1 chưa tồn tại
  Nội dung:        T1 (soundness) là PROPOSED — không có lời chứng minh nào.
  Hệ quả cụ thể:   Không được dùng từ "chứng minh" cho T1; `PAPER/theory.md` phải
                    ghi PROPOSED; mọi tuyên bố soundness phải là "đặc tả + kiểm chứng
                    thực nghiệm".
  Việc phải làm:   Rà soát toàn bộ bản thảo theo `16` bài 16.6 (5 bước quét).
  Hạn:             Trước mốc nộp; và rà lại mỗi tuần.
  Người chịu trách nhiệm: Tác giả.

ĐIỀU KIỆN CR-5 — TODS 2021 bị giới hạn truy cập
  Nội dung:        `Chen & Singh`, ACM TODS 46(2):1–50, 2021, doi 10.1145/3451159 —
                    toàn văn cần quyền truy cập ACM.
  Hệ quả cụ thể:   Nếu K1 phải kết luận dựa trên bản đọc **gián tiếp**, phải ghi
                    rõ giới hạn trong `REVISED_DECISION.md` và trong bài báo.
  Việc phải làm:   (1) Xin quyền truy cập qua thư viện trường; (2) nếu không được,
                    dùng `DECISIVE_PAPERS_REPORT.md` §4.5 (đường hợp pháp khác) để
                    xác minh gián tiếp; (3) ghi rõ điều kiện giới hạn.
  Hạn:             12/01/2027.
  Người chịu trách nhiệm: Tác giả.

ĐIỀU KIỆN CR-6 — Chưa quyết định về instrumentation
  Nội dung:        Instrumentation cần 6–10 tuần; lịch 15 tháng không dành chỗ.
  Hệ quả cụ thể:   Nếu quyết định "làm" mà không dành giờ, sẽ phá vỡ P2/P3.
  Việc phải làm:   Quyết định và ghi trong `REVISED_DECISION.md`: làm (và dành R6)
                    hoặc không làm (mức C-2 trong `14` §4.2).
  Hạn:             31/01/2027.
  Người chịu trách nhiệm: Tác giả.

ĐIỀU KIỆN CR-7 — Chưa có venue đích
  Nội dung:        Chưa biết sẽ nộp ở đâu; chưa biết chính sách công bố AI.
  Hệ quả cụ thể:   Không thể viết abstract theo đúng độ dài/định dạng venue; không
                    thể khai báo việc sử dụng AI.
  Việc phải làm:   Chọn venue ở Tuần 47, sau khi biết RQ nào đạt; đọc CFP và
                    mẫu bài báo gần nhất.
  Hạn:             03/12/2027.
  Người chịu trách nhiệm: Tác giả.
```

**Bảy điều kiện.** Đó là **nhiều** — và đó là **đúng**. Một bài báo ở trạng thái CONDITIONAL
READY với 7 điều kiện cụ thể **tốt hơn** nhiều so với một tuyên bố READY mơ hồ.

---

# 6. Kế hoạch hành động 30 / 60 / 90 ngày

**Mốc:** bắt đầu 05/12/2026 → 30 ngày = **05/01/2027**; 60 ngày = **04/02/2027**; 90 ngày =
**05/03/2027**.

## 6.1. 30 ngày (05/12/2026 – 05/01/2027) — Nền tảng và quyết định

| # | Việc | Tiêu chí hoàn thành | Điều kiện | Tuần lịch |
|---|---|---|---|---|
| 1 | **Môi trường + hạt giống** | `make test` xanh; `requirements.txt` đã commit; `src/apex/seeding.py` có | CR-2 | 1 |
| 2 | **Đọc 12 tài liệu bộ khởi động** | Ghi chú cho mỗi tài liệu; 3 câu đóng góp viết được | — | 1–4 |
| 3 | **Đọc bốn bài quyết định (lớp 1 + 2)** | 4 file ghi chú đầy đủ 8 mục, có số trang | CR-1 | 2–3 |
| 4 | **Bảng phán đoét 5 hàng × 9 cột** cho 4 bài | Bảng điền, có nguồn | CR-1 | 5 |
| 5 | **Rà kho 900 bài (K2)** | Báo cáo lọc; trả lời "có bài nào cung cấp certified absence cho tác tử qua phiên không" | CR-1 | 5–6 |
| 6 | **Đọc lớp 3 TODS 2021** (nếu có quyền truy cập) | Ghi chú bổ sung; nếu không, ghi rõ giới hạn | CR-5 | 5–6 |
| 7 | **`PAPER/intro.md`** | 3 câu đóng góp + phát biểu vấn đề | — | 4 |
| 8 | **`PAPER/model.md`** (bản nháp) | Định nghĩa TRUE/FALSE/UNKNOWN + mô hình | — | 4 |
| 9 | **`NOTES/LOG.md`** hằng ngày | ≥ 20 mục | — | Liên tục |
| 10 | **Cổng G1** | Khung + định nghĩa chốt; 4 ghi chú đầy đủ | — | 8 |

**Điều kiện cuối 30 ngày:** nếu CR-1 **không** đạt (chưa đọc xong 4 bài), **đừng viết mã
chỉ mục**. Hãy làm bộ sinh (tuần 13–14 của lịch) vì nó **không phụ thuộc** K1/K2.

## 6.2. 60 ngày (05/12/2026 – 04/02/2027) — Quyết định và xây nền

| # | Việc | Tiêu chí hoàn thành | Điều kiện | Tuần lịch |
|---|---|---|---|---|
| 1 | **`REVISED_DECISION.md`** | Có kết luận K1 **và** K2; quyết định nhánh; lựa chọn hạn tiêu chí giết | CR-1 | 7 |
| 2 | **Ghi nhận trạng thái K3/K4** | Điểm kiểm tra sớm; ghi rõ | — | 12 |
| 3 | **Quyết định instrumentation** | Ghi vào `REVISED_DECISION.md` | CR-6 | 7 (hoặc 15) |
| 4 | **`PAPER/related_work.md`** | Bảng so sánh + mục "nguyên nhân khoảng trống" | — | 12 |
| 5 | **Bộ sinh DAG** (5 họ × 2 chế độ nhãn) | Chạy được; ground truth độc lập; có seed cố định | — | 13–14 |
| 6 | **Cài đặt mô hình + ngữ nghĩa** | `model.py`, `semantics.py` (Singletons, Conjunctive) + unit test | — | 17–18 |
| 7 | **`PAPER/semantics.md`** | §FRESH + 4 họ + ma trận 4×4 | — | 18 |
| 8 | **Ma trận truy vết (bản nháp)** | ≥ 5 dòng, có nguồn | — | 18 |
| 9 | **Oracle độc lập (2 cài đặt)** | `oracle.py` không import `index`; 2 oracle cho cùng kết quả | — | 20–21 |
| 10 | **`Soundness rate` = 1,0** (sơ bộ) | Harness chạy, 0 âm tính giả | CR-3 | 22–28 |

**Điều kiện cuối 60 ngày:** nếu `Soundness rate` < 1,0 → **dừng viết bài báo**, sửa lỗi. Đây là
điểm dừng cứng.

## 6.3. 90 ngày (05/12/2026 – 05/03/2027) — Chỉ mục và bộ sinh hoàn chỉnh

| # | Việc | Tiêu chí hoàn thành | Điều kiện | Tuần lịch |
|---|---|---|---|---|
| 1 | **Bốn họ nhãn** | `semantics.py` đủ 4 họ + test; ma trận 4×4 đầy đủ | — | 18 |
| 2 | **Chỉ mục APEX cơ bản** | `index.py` trả TRUE/FALSE/UNKNOWN; `PAPER/algorithm.md` nháp | — | 19 |
| 3 | **Harness đầy đủ** | Vi sai + witness + log lỗi có cấu trúc | CR-3 | 22–23 |
| 4 | **Property-based + metamorphic** | `properties.py`, `metamorphic.py`; M-1…M-10 | — | 24–25 |
| 5 | **Chỉ-chèn + kiểm tra tươi** | `insert_edge`; freshness report cả hai chế độ | — | 26–27 |
| 6 | **Cổng G3** | `Soundness rate` = 1,0; 2 oracle khớp; bộ sinh chạy | CR-3 | 28 |
| 7 | **Tái lập DLCR** | Chạy được, có log cấu hình | — | 29–30 |
| 8 | **Tái lập SEA 2025** | Chạy được | — | 30–31 |
| 9 | **K3/K4 sớm (điểm kiểm tra)** | Đo antichain sơ bộ; ghi nhận | — | 16 |
| 10 | **Bài test hồi quy** cho mọi lỗi F-0x | Một file test mỗi lỗi | — | 23 |
| 11 | **`NOTES/RISK_REVIEW_*.md`** | 12 mục rà soát; 4 câu bắt buộc trả lời | — | Hằng tuần |

**Điều kiện cuối 90 ngày:** đạt G3 → bước sang P3 (đánh giá). Nếu **không** đạt G3 → dùng
dự trữ R2, **không** chuyển tiếp.

---

# 7. Decision record — bản ghi quyết định

**Mục đích:** ghi lại **cái gì đã quyết định**, **khi nào**, **dựa trên bằng chứng nào**, và
**cái gì sẽ đảo ngược nó** — để một người đọc sau này (kể cả bạn) hiểu tại sao dự án trông
như nó.

| # | Quyết định | Ngày | Bằng chứng | Cái sẽ đảo ngược nó |
|---|---|---|---|---|
| **DR-1** | Bắt đầu dự án với hướng **D-A** (SARC/APEX đầy đủ) | 04/12/2026 | `GO_NO_GO_DECISION.md` §1 (quyết định CONDITIONAL GO, 04/12/2026) | K1 hoặc K2 kích hoạt; hoặc O7 không đạt được → pivot sang D-B/D-C/D-D |
| **DR-2** | Chọn **7/12/2026** là ngày bắt đầu, 65 tuần, 30 h/tuần, 1 950 h | 04/12/2026 | `10_KE_HOACH_15_THANG.md` §0 — ngày là Thứ Hai; tổng giờ đã kiểm tra | Giờ thực tế trong 6 tuần đầu < 28 h/tuần → kéo dài lịch thêm 10 tuần (xem `17` bài 17.2) |
| **DR-3** | Dùng **hạn sớm** của `GO_NO_GO_DECISION.md` cho K1–K5 (Tuần 4/10/12 theo lộ trình 52 tuần) | 05/12/2026 | `GO_NO_GO_DECISION.md` §5 (quyết định đã ký) vs `RECOMMENDED_DIRECTION.md` §4 (bản mềm hơn) | Một quyết định mới được ký, hoặc `REVISED_DECISION.md` ghi rõ lựa chọn khác |
| **DR-4** | **Không** dành khối giờ cố định cho lời chứng minh T1; đặt trần 60 h | 05/12/2026 | Không thể lên lịch cho một kết quả không chắc chắn; `13` §3 K3 | T1 có bản nháp hoàn chỉnh trước Tuần 16 → dành thêm giờ |
| **DR-5** | Phân bổ **1 770 h công việc + 180 h dự trữ** | 05/12/2026 | `17` §9 — kiểm tra tự động: 65 tuần, 1 950 h, TB 30,00 h/tuần | — (đã kiểm chứng bằng số) |
| **DR-6** | Phân định **điều kiện soundness** (thiết kế) khác với **định lý soundness** (T1) | 05/12/2026 | `07` §3; `01` §0 — "Nothing here is a proven result" | T1 được chứng minh → hợp nhất hai thứ |
| **DR-7** | Chọn **bốn** bài quyết định (thay vì ba) | 05/12/2026 | `READING_LIST.md` §7 (bốn) vs `GO_NO_GO_DECISION.md` §5 K1 (ba) | — (đã ghi trong `12` VĐ-2 và `13` §3.2) |
| **DR-8** | Dùng **thân phận đã xác minh** của TTP (Andre Byrd, Zenodo 2026) thay cho "Zou et al., VLDB 2025" trong văn bản đi xuống | 05/12/2026 | `04_TONG_QUAN_TAI_LIEU.md` §6.5; `22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` | Không — đây là **sửa lỗi thân phận**, không phải đổi hướng. Tài liệu quyết định gốc giữ nguyên làm **bản ghi lịch sử** |
| **DR-9** | **Chưa** quyết định về instrumentation | 05/12/2026 | Lịch 15 tháng không đủ 6–10 tuần | `REVISED_DECISION.md` (hạn 31/01/2027) |
| **DR-10** | Phán đoán hiện tại: **CONDITIONAL GO** (hướng) + **CONDITIONAL READY** (sẵn sàng) | 05/12/2026 | Tài liệu này — §4.3, §5.1 | CR-1…CR-7 được thỏa → **GO** / **READY**; hoặc K1/K2 kích hoạt → **REVISE** |

**Nguyên tắc cho decision record này:** mỗi dòng phải trả lời **bốn** câu hỏi — *quyết định
gì, khi nào, dựa trên bằng chứng nào, cái gì đảo ngược*. Một dòng thiếu "cái gì đảo ngược" là
một quyết định **không thể sửa** — và đó là điều bạn không muốn.

---

# 8. Bài tập (6 bài, kèm đáp án)

**Bài 21.1.** Bạn lập checklist sẵn sàng của riêng mình và phát hiện 9 mục CHỜ, 1 mục BỊ CHẶN.
Hãy viết bằng văn bản phán đoán READY/CONDITIONAL READY/NOT READY, kèm lý do — và cho biết
mục BỊ CHẶN có ảnh hưởng đóng góp cốt lõi không.

<details><summary>Đáp án</summary>

**Phán đoán: CONDITIONAL READY**, với điều kiện đi kèm.

**Lập luận:**

| Tiêu chí | Đánh giá |
|---|---|
| Mục BỊ CHẶN có ảnh hưởng đóng góp cốt lõi? | **Cần xét từng mục.** Nếu là "đọc toàn văn TODS 2021" → **có** ảnh hưởng, vì nó quyết định K1, tức quyết định cả hướng đi. Đó là lý do nó **không** khiến NOT READY (vì có đường thoát qua `DECISIVE_PAPERS_REPORT.md` §4.5), nhưng **phải** là một điều kiện đi kèm |
| 9 mục CHỜ | Phần lớn (T-1…T-10) là **việc bạn tự làm được** → không chặn sẵn sàng, chỉ chưa xong. Một mục CHỜ **không** làm NOT READY |
| `Soundness rate` = 1,0 | ❌ Chưa — nhưng đúng như kế hoạch |
| Ít nhất một RQ PASS | ❌ Chưa — đúng như kế hoạch |
| Bản thảo đầy đủ | ❌ Chưa — đúng như kế hoạch |

**Kết luận:** CONDITIONAL READY — **vì** các mục chưa đạt là **giai đoạn tương lai** theo kế
hoạch, không phải **vướng mắc**.

**Điều kiện đi kèm (5 trường mỗi cái):**

```text
ĐIỀU KIỆN CR-1 — Mục BỊ CHẶN (đọc toàn văn TODS 2021)
  Nội dung:        Chen & Singh, ACM TODS 46(2):1–50, 2021, doi 10.1145/3451159 —
                    toàn văn cần quyền truy cập ACM.
  Hệ quả cụ thể:   K1 (tiêu chí giết ưu tiên) chưa thể kết luận chắc chắn. Phải
                    ghi rõ giới hạn phương pháp trong REVISED_DECISION.md.
  Việc phải làm:   (1) Xin quyền truy cập qua thư viện trường. (2) Nếu không được:
                    dùng DECISIVE_PAPERS_REPORT.md §4.5 để xác minh gián tiếp qua
                    nguồn độc lập (IFCA 2023 có bản mở arXiv 2203.08606).
                    (3) Ghi rõ: "K1 kết luận dựa trên bản đọc gián tiếp".
  Hạn:             Trước hạn K1 thực tế.
  Người chịu trách nhiệm: Tác giả.

ĐIỀU KIỆN CR-2 — 9 mục CHỜ (môi trường, oracle, harness, bộ sinh, ...)
  Nội dung:        Các điều kiện tiên quyết kỹ thuật chưa hoàn tất.
  Hệ quả cụ thể:   Không được viết bất kỳ tuyên bố định lượng nào trong bài báo
                    (không có số liệu), và không được nộp.
  Việc phải làm:   Theo lịch 30/60/90 ngày (§6).
  Hạn:             Lần lượt: 30 ngày → môi trường; 60 ngày → oracle + harness;
                    90 ngày → G3.
  Người chịu trách nhiệm: Tác giả.
```

**Và một bài học về logic:** sự khác biệt giữa READY và CONDITIONAL READY **không** nằm ở
"số mục đã đạt". Nó nằm ở **tính chất** của phần chưa đạt:
- Phần chưa đạt là **việc bạn tự làm được** → CONDITIONAL READY.
- Phần chưa đạt là **thứ không thể tự tạo ra** và **không có đường thoát** → NOT READY.

**Điều KHÔNG được làm:** nói "mục BỊ CHẶN ảnh hưởng đóng góp cốt lõi, vậy NOT READY" —
điều này bỏ qua việc **có đường thoát**. Và cũng không nên nói "chưa đạt gì quan trọng, vậy
READY" — vì việc chưa đạt **có** ảnh hưởng.

</details>

**Bài 21.2.** Bạn đã đọc xong bốn bài quyết định và phát hiện **TTP đã** cung cấp chứng nhận
vắng mặt cấp tác tử qua nhiều phiên, ở mức độ tương đương. Hãy viết: (a) tiêu chí giết nào
kích hoạt, (b) phán đoán READY thay đổi thế nào, (c) phán đoán hướng thay đổi thế nào,
(d) 5 bước bạn làm trong tuần tới.

<details><summary>Đáp án</summary>

**(a) Tiêu chí giết kích hoạt: K2.**

`GO_NO_GO_DECISION.md` §5 K2: *"Fire if: TTP, Fides, PACE, or another paper in the 900-paper
corpus already provides certified absence / sound non-leakage for AI-agent flows across
sessions, at a comparable level of rigour."*

TTP **được nêu đích danh** trong K2, và phát hiện của bạn khớp **cả ba** điều kiện:
certified absence ✓ · AI-agent flows ✓ · across sessions ✓ · comparable rigour ✓.

**K1 có kích hoạt không?** Chưa thể nói — K1 đòi hỏi *sound-negative + partial + dynamic +
label-constrained*, tức **cả bốn** thuộc tính. TTP cho certified agent-level absence, nhưng
điều đó **không** khớp "cả bốn". Vậy K1 **không** kích hoạt (trừ khi bảng phán đoét cho thấy
TTP cũng là partial + dynamic + label-constrained — điều này bạn phải kiểm tra trong bảng 5×9).

**(b) Phán đoán READY: chuyển từ CONDITIONAL READY → ...**

K2 kích hoạt **không** trực tiếp làm NOT READY, vì K2 có **pivot** được định nghĩa: *"Pivot:
D-B or D-C, with the agent framing deferred to a second paper."*

Vậy nên phán đoán sẽ là: **CONDITIONAL READY với điều kiện mới** — bạn phải pivot khỏi framing
tác tử, và điều kiện đó là:

```text
ĐIỀU KIỆN CR-8 — Framing tác tử phải được gỡ bỏ
  Nội dung:        K2 kích hoạt: TTP đã cung cấp certified absence cấp tác tử qua
                    nhiều phiên ở mức độ tương đương.
  Hệ quả cụ thể:   Phải gỡ "AI-Agent" khỏi tiêu đề; framing tác tử chuyển sang §7
                    (ứng dụng tiềm năng) hoặc sang bài thứ hai; mọi tuyên bố về
                    "chứng nhận vắng mặt cho tác tử" bị bỏ hoặc hạ xuống mức
                    "áp dụng tiềm năng".
  Việc phải làm:   (1) Viết NOTES/PIVOT_YYYY-MM-DD.md. (2) Lập bảng tuyên bố
                    phải bỏ / phải giữ. (3) Viết lại tiêu đề + abstract. (4) Điều
                    chỉnh cấu trúc bài báo. (5) Cập nhật ma trận truy vết.
  Hạn:             Trong 5 ngày làm việc.
  Người chịu trách nhiệm: Tác giả.
```

**Nếu** sau khi gỡ framing tác tử, đóng góp **vẫn** đủ mạnh (O1 + O2 + O5 + O6) thì có thể
lên **READY** — nhưng **không** phải hôm nay.

**(c) Phán đoán hướng: CONDITIONAL GO → REVISE.**

K2 kích hoạt = framing bảo mật **thừa**. Theo `GO_NO_GO_DECISION.md` §5 K2, pivot là **D-B
hoặc D-C**. Cụ thể:

| Lựa chọn | Khi nào chọn |
|---|---|
| **D-B** (chỉ đồ thị) | K2 kích hoạt nhưng K1/K3/K4 **không**; bạn vẫn có thể làm O1–O6 với baseline đồ thị tiêu chuẩn |
| **D-C** (đặc trưng hóa) | K1 kích hoạt **hoặc** K3 kích hoạt **hoặc** K4 kích hoạt; bạn có thể chứng minh H3 |

**Và bạn phải ghi điều này vào `REVISED_DECISION.md`** — không chỉ trong đầu.

**(d) 5 bước trong tuần tới** (theo `13` §4.2, tổng ~12 giờ):

| # | Việc | Giờ | Sản phẩm |
|---|---|---|---|
| 1 | Viết `NOTES/PIVOT_2027-01-XX.md` (1 trang): trích nguyên văn điều kiện kích hoạt K2, dẫn chiếu nguồn | 1 h | Bản ghi pivot |
| 2 | Lập bảng 2 cột "tuyên bố phải bỏ / phải giữ" | 2 h | Bảng |
| 3 | Viết lại **tiêu đề + abstract** (≤ 200 từ) | 3 h | Bản thảo mới |
| 4 | Điều chỉnh cấu trúc bài báo theo D-B | 4 h | Bản thảo |
| 5 | Cập nhật ma trận truy vết; đánh dấu dòng không còn liên quan | 2 h | Ma trận |
| | **Tổng** | **12 h** | |

**Và một việc quan trọng nhất — làm NGAY trong tuần này:** cập nhật decision record của
chính tài liệu này (DR-1): thêm một dòng ghi "K2 kích hoạt ngày X → pivot sang D-B". Một
decision record mà không cập nhật là **vô nghĩa**.

**Điều KHÔNG được làm:** trì hoãn pivot và tiếp tục code như thể không có gì xảy ra. Đây chính
xác là cái mà `RESEARCH_ROADMAP.md` §11 cảnh báo: *"The cost of pivoting late is the whole
project."*

</details>

**Bài 21.3.** Mục M-5 ("T1–T5 đã chứng minh") được ghi CHƯA XÁC MINH. Hãy giải thích vì sao
đây **không** phải BỊ CHẶN, và vì sao sự phân biệt này quan trọng.

<details><summary>Đáp án</summary>

**Vì sao không phải BỊ CHẶN:**

| | BỊ CHẶN | CHƯA XÁC MINH |
|---|---|---|
| **Nghĩa là** | Có một rào cản **bên ngoài** ngăn bạn đạt được | Chưa biết — chưa đủ thông tin |
| **Có hành động + người chịu trách nhiệm?** | ✅ **Có** | ❌ **Không** |
| **Có thể gỡ bằng công sức không?** | Thường **không** | Có thể — bằng nghiên cứu |
| **Ví dụ** | TODS 2021 cần quyền truy cập ACM | Liệu một chỉ mục sound-partial dưới bậc hai có tồn tại không |

**M-5 không có rào cản bên ngoài.** Không ai ngăn bạn chứng minh T1. Có thể:
- T1 **là** đúng và có lời chứng minh → trạng thái đổi thành ĐÃ ĐẠT.
- T1 **không** đúng → đó là một **phát hiện**, và nó được xử lý theo `14` (fallback ladder) hoặc
  theo `12` (kết quả âm hợp lệ).

**Vì sao phân biệt này quan trọng — ba lý do:**

1. **Nó quyết định checklist có "đường thoát" hay không.** Một mục BỊ CHẶN **không** có
   đường thoát thì kéo phán đoán xuống NOT READY. M-5 có **nhiều** đường thoát — nên nó
   **không** kéo phán đoán xuống.
2. **Nó quyết định hành động.** Với BỊ CHẶN, bạn **phải** làm một việc hành chính (xin quyền
   truy cập). Với CHƯA XÁC MINH, hành động là **nghiên cứu** — và bạn không nên ghi nó vào
   cùng một danh sách với việc hành chính, vì chúng có **mức ưu tiên khác nhau**.
3. **Nó bảo vệ bạn khỏi một lỗi cụ thể:** ghi M-5 là BỊ CHẶN sẽ tạo cảm giác "ổn, mình đã
   xử lý" — trong khi thực ra **chưa có gì được xử lý**. Đó là một dạng tự thuyết phục.

**Và một điểm về cách diễn đạt trong bài báo:** M-5 **không** nên xuất hiện trong bài báo
dưới dạng "chưa xác minh" một cách trơ trọn. Nó nên xuất hiện trong **§Giới hạn** và trong
bảng **đóng góp**, dưới dạng:

> *"**Proposition T1 (soundness).** *Proposed; not proved in this work.* We verify the
> corresponding soundness condition empirically on N randomised interleaved insert/query
> trials across seven graph generators and four label-language families, and we report the
> two classes of violation that this verification detected during development."*

**Bảng tóm tắt:** M-5 là CHƯA XÁC MINH, và **đó là cách trung thực nhất** để ghi nó.

</details>

**Bài 21.4.** Bạn đang ở Tuần 50 (P4) và nhận ra bài báo của bạn **không** đủ mạnh cho venue
đích, nhưng đủ cho một venue nhỏ hơn. Bạn có 15 tuần còn lại. Hãy nêu quyết định.

<details><summary>Đáp án</summary>

**Quyết định: hạ venue, không hạ phạm vi khoa học — và dùng phần còn lại để làm một thứ có
giá trị.**

**Ba lựa chọn và đánh giá:**

| Lựa chọn | Đánh giá |
|---|---|
| (a) Nộp cho venue đích, hy vọng reviewer chấp nhận | Rủi ro cao — bài yếu ở venue cao = **desk reject** hoặc phải sửa nhiều (không kịp) |
| **(b) Hạ venue, giữ phạm vi khoa học** | ✅ **Khuyến nghị.** Đúng như `13` §4.1 (D-B/D-C vẫn là bài báo đồ thị hợp lệ) |
| (c) Cắt phạm vi cho đủ mạnh ở venue đích | **Sai** — cắt phạm vi khoa học để vừa venue là quyết định **chiến lược sai**; nó giảm đóng góp mà không tăng khả năng được nhận |

**Về (b) — cụ thể:**

| Mục | Việc |
|---|---|
| Chọn venue nhỏ hơn | Theo `JOURNAL_SELECTION.md`; nếu framing tác tử đã bị gỡ (bài 21.2), cân nhắc venue đồ thị |
| Viết lại abstract cho **đúng** venue | Độ dài và định dạng khác nhau |
| Đọc 2–3 bài báo gần nhất của venue đó | Để biết "chất" bài báo được chấp nhận ở đó |
| Viết cover letter nói rõ: "chúng tôi biết đề tài này không đạt tiêu chuẩn của [venue lớn]; chúng tôi nghĩ nó đóng góp cho [venue nhỏ]" | Sự trung thực này **thường được đánh giá cao** |
| Dùng 15 tuần còn lại để **làm một việc có giá trị**, không phải để "vá" | — |

**"Một việc có giá trị" nên là gì — ba lựa chọn:**

| Lựa chọn | Giá trị | Ghi chú |
|---|---|---|
| (i) **Hoàn thiện artefact** — tài liệu sử dụng, `make reproduce`, log lỗi | Cao — artefact tốt là **tài sản** độc lập với bài báo. Đây là nền tảng của nhánh D-D (`14` §5.2) | **Khuyến nghị** |
| (ii) Mở rộng đánh giá: thêm cấu hình, thêm baseline | Trung bình — nhưng là **mở rộng phạm vi**, cần cân nhắc (xem `13` §4.3: không lấy từ dự trữ để làm thêm) | Cân nhắc |
| (iii) Viết "phụ lục H3" — phân tích ranh giới | Cao nếu đủ điều kiện N-1…N-7; nếu không đủ thì **không** | Chỉ nếu đủ điều kiện |

**Khuyến nghị: (i)**, rồi (ii) nếu còn thời gian thật.

**Và một điểm về lịch:** 15 tuần còn lại = Tuần 51–65 = 450 h theo lịch (gồm buffer). Nhưng
`17` §4.6 nói rõ: **từ tuần 57 bạn khóa kết quả**. Nghĩa là bạn có **7 tuần** (Tuần 51–57,
khoảng 210 h) để làm việc thêm trước khi khóa. Nếu bạn muốn làm (ii), hãy quyết định
**trước tuần 54** — sau đó là quá muộn.

**Và một việc bắt buộc:** ghi quyết định này vào decision record (DR-11) và vào
`REVISED_DECISION.md`. **Hạ venue là một quyết định chiến lược** và nó phải được **ghi**.

</details>

**Bài 21.5.** Bạn sắp nộp bài báo. Hãy viết quy trình cuối cùng, 60 phút, dùng checklist 8
chiều ở [§2](#2-checklist-sẵn-sàng-theo-tám-chiều) để bắt lỗi trước khi bấm nộp.

<details><summary>Đáp án</summary>

**Quy trình 6 bước, ~60 phút, chạy tuần 61 (trước hạn nộp):**

| Bước | Việc | Thời gian | Chiều checklist | Kiểm tra tự động |
|---|---|---|---|---|
| **1** | **Quét từ khóa cấm** | 8 phút | E-6, E-7, M-5 | `Select-String -Path "PAPER\*.md" -Pattern "we prove\|chúng tôi chứng minh\|first to\|đầu tiên\|(proved)\|QED"` — mỗi kết quả **phải được giải thích**, không xoá |
| **2** | **Đối chiếu số liệu** | 15 phút | E-7, W-4 | Lấy **mọi** con số trong bài báo, tra ma trận truy vết. Số nào không có dòng → **thêm hoặc gỡ** |
| **3** | **Kiểm tra đường dẫn bằng chứng** | 12 phút | L-8, M-10 | Mở từng đường dẫn trong ma trận. File phải **tồn tại**. DOI phải **tra cứu lại** tại doi.org |
| **4** | **Chạy lại artefact từ sạch** | 15 phút | T-4, T-7, A-7 | `git clone` → `make reproduce` → so kết quả với bảng trong bài. `Soundness rate` phải = 1,0 |
| **5** | **Đọc bảng số liệu bằng con mắt reviewer** | 5 phút | A-1…A-12, D-4…D-9 | Câu hỏi: "Có cấu hình nào thua không? Đã báo cáo chưa?" "Mọi họ nhãn có đo không?" |
| **6** | **Quét nhãn trạng thái định lý** | 5 phút | M-5, W-4 | `Select-String -Path "PAPER\theory.md" -Pattern "T1|T2|T3|T4|T5" -Context 0,3` — mỗi định lý phải có nhãn PROPOSED / chưa chứng minh |

**Bước 1 có giá trị cao nhất theo giờ** — 8 phút bắt được loại lỗi nghiêm trọng nhất (tuyên bố
vượt quá bằng chứng).

**Bước 2 là bước có giá trị cao nhất về mặt hệ thống** — nó biến ma trận truy vết từ "tài
liệu trang trí" thành **cơ chế kiểm soát**. Mọi con số trong bài báo đều phải có dòng tương
ứng. Đây là cách phát hiện **"con số mồ côi"**.

**Bước 4 phải làm TRƯỚC khi nộp, không phải sau** — `RESEARCH_ROADMAP.md` P5 Tuần 43–44 nói
đúng: *"check reproducibility from a clean checkout"*. Làm sau khi nộp là phát hiện quá muộn.

**Câu hỏi tự kiểm cuối cùng (5 phút, bước 5 nên dành cho nó):**

> *"Nếu reviewer của tôi chỉ có 30 phút và đọc duy nhất §4 (đánh giá) và ma trận truy vết,
> họ sẽ hiểu đúng những gì bài báo tuyên bố **không**?"*

Nếu câu trả lời là **không** → **đừng nộp**.

**Và một việc bắt buộc trước bước 1:** bản thảo phải đã **đóng băng** từ tuần 57 (khóa kết
quả). Nếu bạn vẫn đang sửa nội dung kết quả trong tuần 61, bạn đang làm việc quá muộn và mọi
phép đo trong bài báo có thể **không còn khớp** với artefact.

</details>

**Bài 21.6.** Viết quy trình **cập nhật** tài liệu này (checklist + decision record) khi có
sự thay đổi. Tại sao điều này quan trọng hơn việc viết nó lần đầu?

<details><summary>Đáp án</summary>

**Quy trình cập nhật — 5 bước, 15 phút, mỗi khi có thay đổi đáng kể:**

| Bước | Việc |
|---|---|
| 1 | Xác định **mục nào** thay đổi trạng thái (ĐÃ ĐẠT / CHỜ / BỊ CHẶN / CHƯA XÁC MINH) |
| 2 | **Cập nhật bảng tổng hợp** [§3](#3-tổng-hợp-trạng-thái) — đếm lại |
| 3 | **Kiểm tra lại phán đoán** [§4.3](#43-phán-đoán-hiện-tại) và [§5.1](#51-tiêu-chí-và-phán-đoán-hiện-tại) — có phải đổi không? |
| 4 | Thêm một dòng vào **decision record** ](#27-chiều-e-đạo-đức-và-liêm-chính-học-học) — 4 trường: quyết định gì, khi nào, bằng chứng nào, cái gì đảo ngược |
| 5 | Cập nhật các **điều kiện** đi kèm — thêm/xoá/sửa, giữ đủ 5 trường |

**Quy trình này chạy khi nào:**

| Mốc | Kiểm tra |
|---|---|
| **Hằng tuần** (Chủ nhật) | Cập nhật trạng thái các mục đang chờ; decision record nếu có quyết định |
| **Tại mỗi cổng chặn** (G1–G6) | Bước 2–5 đầy đủ |
| **Khi có pivot** | Bước 3–5 — **bắt buộc** |
| **Trước mốc nộp** | Bước 1–3 |

**Vì sao cập nhật quan trọng hơn viết lần đầu — ba lý do:**

1. **Checklist tĩnh sẽ nói dối.** Sau ba tuần, checklist viết ngày 05/12/2026 sẽ mô tả một
   thực tế **không còn tồn tại**. Một tài liệu sai còn tệ hơn không có tài liệu, vì nó tạo cảm
   giác an toàn giả.
2. **Decision record là tài sản lịch sử — nó chỉ có giá trị nếu được cập nhật.** Một decision
   record ghi "đã quyết định pivot sang D-B" ở tuần 8 rồi bạn vẫn code như D-A là tài liệu
   **nói dối**. Và người đọc sau này (kể cả reviewer) sẽ **nhận ra**.
3. **Có một hiệu ứng tâm lý đo được.** Nghiên cứu về "implementation intentions" cho thấy
   một kế hoạch được **viết lại** sau khi có thay đổi có xác suất thực hiện cao hơn nhiều so
   với một kế hoạch viết một lần và bỏ quên. Việc cập nhật checklist **là** việc viết lại kế
   hoạch.

**Và một cơ chế cụ thể để làm việc này không bị bỏ quên:** gắn bước cập nhật vào **mẫu
checkpoint tuần** (`16` §5.4) — thêm một mục:

```markdown
## 4b. Cập nhật tài liệu quyết định
- Mục nào trong _SUP_21_QUYET_DINH_READY.md đã đổi trạng thái: ___
- Phán đoán có đổi không: ☐ READY ☐ CONDITIONAL READY ☐ NOT READY (ghi lý do)
- Dòng decision record mới: DR-__
```

**Một dòng. Mỗi tuần.** Đó là toàn bộ cơ chế.

**Và một lưu ý cuối:** khi bạn cập nhật checklist, hãy cập nhật **cả cột "Hạn"** và **"Bằng
chứng"** — không chỉ trạng thái. Một mục CHỜ với hạn đã qua **không** còn là "CHỜ" — nó là
**trễ**, và đó là thông tin khác hoàn toàn.

</details>

---

# 9. Vấn đề cần tác giả quyết định

Tài liệu này **không đổi hướng nghiên cứu**. Các điểm dưới đây được ghi lại để tác giả quyết
định — tôi **không** tự quyết.

| # | Vấn đề | Vì sao cần tác giả quyết định | Các lựa chọn |
|---|---|---|---|
| **VĐ-1** | **Tiêu chí READY yêu cầu "không có mục BỊ CHẶN".** Với TODS 2021 bị paywall, mục L-5 sẽ ở trạng thái đó nếu bạn không có quyền truy cập. | Đây là hệ quả của VĐ-1 trong `03_KHOANG_TRONG_VA_TINH_MOI.md`. | (a) Giữ nghiêm → phải có toàn văn trước khi nộp; (b) coi L-5 là CONDITIONAL (đọc mức abstract + hai nguồn độc lập) → CONDITIONAL READY; (c) hạ tiêu chí READY xuống "không có mục BỊ CHẶN ảnh hưởng đóng góp cốt lõi". **Khuyến nghị:** (b) — khớp với đánh giá của `03` VĐ-1, và cho bạn một hành động **cụ thể ngay hôm nay**: xin quyền truy cập ACM qua kênh bình thường. |
| **VĐ-2** | **Mục M-5 (T1–T5 chưa chứng minh) ghi CHƯA XÁC MINH.** Tôi đặt nó là mục CHƯA XÁC MINH **duy nhất** trong 78 mục. | Tách nó ra làm nổi bật **một** điều không thể sửa bằng công sức hành chính. Nhưng có thể bạn muốn nó nổi bật hơn nữa — hoặc ít hơn. | (a) Giữ một mục CHƯA XÁC MINH (khuyến nghị — đây là điểm trung thực nhất); (b) tách T1 ra khỏi T2–T5 vì T3 (cận dưới) và T5 (cực đại) ít quan trọng hơn; (c) bỏ mục này khỏi checklist và chỉ nói ở §Giới hạn. **Khuyến nghị:** (a) — và **không** chọn (c), vì checklist là nơi bạn kiểm tra bản thân, không phải nơi để tránh nhìn. |
| **VĐ-3** | **Phán đoán hiện tại là CONDITIONAL GO + CONDITIONAL READY.** Nhưng `GO_NO_GO_DECISION.md` (04/12/2026) đã ký **CONDITIONAL GO**. | Có thể bạn muốn phán đoán **mạnh hơn** (GO) nếu bạn tin rằng K1/K2 chắc chắn không kích hoạt — nhưng bạn **chưa** đọc bốn bài. | (a) CONDITIONAL GO (khuyến nghị — trung thực với việc chưa đọc); (b) GO với điều kiện "nếu K1/K2 kích hoạt thì pivot"; (c) chờ đến Tuần 7 mới phán đoán. **Khuyến nghị:** (a). |
| **VĐ-4** | **Chiều T (công cụ) có 0/10 mục ĐÃ ĐẠT.** Đây là chiều duy nhất trống. | Điều này có thể là do (i) tác giả chưa bắt đầu code, hoặc (ii) bảng khởi động viết quá sớm khi chưa có công cụ. | (a) Bắt đầu code ngay Tuần 1 theo `16` §3 (khuyến nghị); (b) coi đây là "bình thường ở ngày 1" và ghi rõ; (c) chuyển một số mục T sang "không cần trước Tuần 17". **Khuyến nghị:** (a) + (b) — ghi rõ trong bảng rằng chiều T được dự kiến đạt trong Tuần 1–2. |
| **VĐ-5** | **Chưa quyết định về instrumentation (D-8).** | Lịch 15 tháng không đủ 6–10 tuần cho nó. Nhưng framing tác tử — và cơ hội vào venue an toàn — phụ thuộc vào nó. | (a) Không làm → mức C-2 (`14` §4.2), framing tác tử → ứng dụng tiềm năng; (b) làm với R6 (30 h) làm prototype nhỏ; (c) kéo dài lịch 10 tuần để làm. **Khuyến nghị:** (a) — nhưng **phải ghi** vào `REVISED_DECISION.md` trước Tuần 13, nếu không bạn sẽ lãng phí những tuần quý giá nhất. |
| **VĐ-6** | **Venue chưa chọn (V-4).** Chọn sớm có lợi (bạn biết định dạng) nhưng chọn sớm khi chưa biết kết quả là **chọn mù**. | | (a) Chọn ở Tuần 47, sau khi biết RQ nào đạt (khuyến nghị); (b) chọn **hai** venue ứng viên ở Tuần 25, chốt một ở Tuần 47; (c) chọn ngay bây giờ. **Khuyến nghị:** (b) — giữ hai hướng mở nhưng không khóa. |

</details>

---

# Nguồn tham khảo

Tất cả đường dẫn tương đối so với thư mục gốc `AI_SECURITY_RESEARCH_2027/`.

## Tài liệu trong bộ khởi động (tiếng Việt)

- `14_RESEARCH_STARTER_KIT_VI/01_TONG_QUAN_DE_TAI.md` — §0 (trạng thái khoa học — "Nothing here is a proven result"), §4.3 (S-1/S-2, tiền đề A6), §5 (O1–O7; O5 vô điều kiện)
- `14_RESEARCH_STARTER_KIT_VI/02_BO_KHUNG_NGHIEN_CRU.md` — §4 (O1–O7), §5 (phát biểu RQ1–RQ5 nguyên văn), §5.1 (RQ5 có thể giết chết đề tài), §6 (H1–H5), §11 (VĐ-1…VĐ-5)
- `14_RESEARCH_STARTER_KIT_VI/03_KHOANG_TRONG_VA_TINH_MOI.md` — §11 (VĐ-1…VĐ-6 — gồm VĐ-1 về TODS 2021 paywall)
- `14_RESEARCH_STARTER_KIT_VI/04_TONG_QUAN_TAI_LIEU.md` — §6.5 dòng 10 (DOI đúng của Chen & Singh: `10.1145/3451159`)
- `14_RESEARCH_STARTER_KIT_VI/05_NEN_TANG_TOAN_HOC.md` — nền tảng toán học (chiều M)
- `14_RESEARCH_STARTER_KIT_VI/06_NEN_TANG_AI_SECURITY.md` — nền tảng an toàn
- `14_RESEARCH_STARTER_KIT_VI/07_MO_HINH_VA_HUONG_THUAT_TOAN.md` — §1–§3 (mô hình, bốn họ nhãn, điều kiện soundness), §6 (giả thuật), §7 (`FRESH`), §9 (F-01/F-02/F-03)
- `14_RESEARCH_STARTER_KIT_VI/08_PHUONG_AN_DU_LIEU.md` — §6 (ba nút điều khiển), §7.3, §8 (chỉ số fidelity)
- `14_RESEARCH_STARTER_KIT_VI/09_PHUONG_PHAP_NGHIEN_CRU.md` — §6, §9–§11
- `14_RESEARCH_STARTER_KIT_VI/18_TIEU_CHI_DANH_GIA_TIEN_DO.md` — §2 (chỉ số chính), §5.1 (9 baseline), §8, §9
- `14_RESEARCH_STARTER_KIT_VI/12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md` — §1 (oracle độc lập), §2 (giao thức vi sai), §7 (log lỗi có cấu trúc)
- `14_RESEARCH_STARTER_KIT_VI/_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` — §1.2 (điều kiện 5 trường), §2 (ngưỡng pass), §3 (K1–K5), §4.2 (N-1…N-7), §5 (bốn mức độ tuyên bố), §6 (ma trận truy vết), §7 (checklist reviewer), §8 (cây quyết định), VĐ-3, VĐ-4
- `14_RESEARCH_STARTER_KIT_VI/16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` — §2 (sổ rủi ro), §3 (K1–K5 — nguồn cho điều kiện kích hoạt), §4 (chuyển nhánh + ngân sách 12/20/30 h), §5 (kịch bản bỏ APEX), §6 (mẫu rà soát tuần), VĐ-3 (ngân sách 60 h cho T1)
- `14_RESEARCH_STARTER_KIT_VI/_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md` — §4 (mức C-1/C-2/C-3), §5.2 (nhánh D-2 vô điều kiện), §6.2 (khi nào dừng dự án)
- `14_RESEARCH_STARTER_KIT_VI/15_DANH_MUC_BAI_BAO_QUAN_TRONG.md` — danh mục bài báo quan trọng
- `14_RESEARCH_STARTER_KIT_VI/16_HUONG_DAN_TU_NGHIEN_CUU.md` — §3 (môi trường), §4 (ghi chú → bài báo), §5 (nhật ký + checkpoint), §7 (checklist sẵn sàng 14 mục), bài 16.6 (quy trình chống lời chứng minh giả)
- `14_RESEARCH_STARTER_KIT_VI/10_KE_HOACH_15_THANG.md` — §0 (tham số cố định + kiểm tra số học), §2 (P0–P5), §6 (đường tắc then chốt), §8 (cổng chặn), §9 (kiểm tra số học), VĐ-5 (instrumentation), VĐ-6 (venue constraint)
- `14_RESEARCH_STARTER_KIT_VI/22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` — danh mục tài liệu tham khảo, DOI đã tra cứu
- `14_RESEARCH_STARTER_KIT_VI/23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` — §2 (lịch trình và mốc chặn), §10 (trích dẫn và liêm chính học học)

## Tài liệu nền của cơ sở nghiên cứu (tiếng Anh) — nguồn thẩm quyền

- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — §1 (quyết định CONDITIONAL GO, 04/12/2026), §2 (bằng chứng E1–E5), §3 (phản chứng C1–C7), §5 (**tiêu chí giết K1–K5**), §6 (7 cổng G1–G7), **§7 (nếu mọi tiêu chí kích hoạt → D-D; nhánh vô điều kiện)**, §8 (tài liệu quyết định tiếp theo), §9 (khối chữ ký)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` — §3 (cấu trúc D-A → D-B/C, D-D là sàn), §4 (bảng tiêu chí giết — bản thứ hai), §7 (chọn venue)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` — §7 (RQ), §8 (H), §10 (T1–T5 PROPOSED), §12.1 (S-1/S-2), §13 (A1–A7), §29 (tiêu chí giết)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/RESEARCH_ROADMAP.md` — §2–§7 (P0–P5), §6 (cổng G1), §10 (mẫu checkpoint tuần), §11 (những điều không được làm)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/READING_LIST.md` — §5 (87 mục), §6 (kỷ luật đọc), §7 (bốn bài quyết định)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — các nhánh Alt-1a…Alt-5b
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` — §4.1 (bảng phán đoét 5 hàng × 9 cột), **§4.5 (đường hợp pháp để lấy TODS 2021 — đường thoát cho mục L-5)**
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` — §6 (tuyên bố đã kiểm chứng lại), §7 (công thức tuyên bố được khuyến nghị)
- `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md` — §6 (ba nút điều khiển, năm họ đồ thị)
- `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/ALGORITHM_REVIEW.md` — §4, §5, §6
- `07_PUBLICATION/JOURNAL_SELECTION.md` — §5 (checks tác giả gây desk rejection), §7 (checklist xác minh bắt buộc trước khi nộp)

## Ghi chú về trạng thái xác minh

- **Trạng thái 78 mục checklist** ([§3](#3-tổng-hợp-trạng-thái)): **ĐỀ XUẤT** của tài liệu này —
  dựa trên đọc các tài liệu trong repo; cần tác giả rà lại và xác nhận, xem
  [§9](#9-vấn-đề-cần-tác-giả-quyết-định).
- **Phán đoán CONDITIONAL GO + CONDITIONAL READY**: **ĐỀ XUẤT** — phù hợp với
  `GO_NO_GO_DECISION.md` §1 (đã ký CONDITIONAL GO ngày 04/12/2026).
- **Ngày và giờ trong kế hoạch 30/60/90 ngày**: **ĐÃ XÁC MINH** bằng tính toán lịch từ 05/12/2026.
- **Thân phận TTP**: **ĐÃ XÁC MINH** — **Andre Byrd** (tác giả duy nhất), **Zenodo preprint
  2026**, DOI `10.5281/zenodo.20786402` / `10.5281/zenodo.20793383` / `10.5281/zenodo.20838847`.
  **Lưu ý:** `GO_NO_GO_DECISION.md` §5 K1 ghi *"Zou et al., TTP, VLDB 2025"* — thân phận đó
  **lệch**; dùng thân phận đã xác minh khi viết bài.
- **T1–T5**: **PROPOSED — CHƯA CÓ LỜI CHỨNG MINH**. Tài liệu này không viết lời chứng minh,
  và **không** coi bất kỳ mục nào trong checklist là đạt chỉ vì một định lý đã được **phát biểu**.
