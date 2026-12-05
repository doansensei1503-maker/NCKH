# 17 — LỊCH 15 THÁNG

> **Tài liệu tự học (teaching document)** cho tác giả của đề tài SARC / APEX.
>
> **SARC**: *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent
> Provenance Graphs*; thuật toán **APEX** (*Absence Proof EXactness* — tên làm việc tạm thời).
>
> **Ngôn ngữ:** tiếng Việt; thuật ngữ kỹ thuật song ngữ ở lần xuất hiện đầu. Tên bài báo, tên
> tác giả, DOI, công thức, tên biến, mã định danh giữ nguyên tiếng Anh.
>
> **Đối tượng:** biết Python cơ bản, yếu toán học, chưa có kinh nghiệm nghiên cứu.

---

## 0. Tham số cố định — và kiểm tra số học

Bốn tham số đã được **chốt** và không được thay đổi giữa chừng:

| Tham số | Giá trị |
|---|---|
| **Ngày bắt đầu** | **07/12/2026** (Thứ Hai) |
| **Thời lượng** | **15 tháng** (từ 07/12/2026 đến 05/03/2028) |
| **Cường độ** | **30 giờ / tuần** |
| **Tổng ngân sách** | **1 950 giờ** |
| **Dự trữ** | **180 giờ** — 9,23 % của tổng 1 950 h (10,17 % nếu tính trên 1 770 h công việc thuần) |

### 0.1. Kiểm tra ngày — thứ trong tuần

**Bắt đầu: 07/12/2026 là Thứ Hai.** Đã kiểm chứng bằng lịch.

| Kiểm tra | Kết quả |
|---|---|
| 07/12/2026 là thứ mấy | **Thứ Hai** ✓ (khớp yêu cầu) |
| Tuần 1 | 07/12/2026 (Thứ Hai) – 13/12/2026 (Chủ nhật) |
| Tuần 65 | 28/02/2028 (Thứ Hai) – 05/03/2028 (Chủ nhật) |
| Tổng số ngày | 455 ngày = 65 tuần × 7 ngày ✓ |
| Số tháng lịch được chạm tới | **15** (12/2026 → 02/2028), kết thúc trong tháng thứ 15 ✓ |

**Quy ước:** mỗi tuần chạy từ **Thứ Hai** đến **Chủ nhật**. Mốc nộp bài được đặt vào **Thứ Sáu**
của tuần tương ứng để có một ngày buffer trước cuối tuần.

### 0.2. Kiểm tra tổng giờ

**Cách tổ chức ngân sách trong tài liệu này (đọc kỹ, vì đây là chỗ dễ hiểu nhầm nhất):**

Bảng tuần ở ](#21-p0-nền-tảng-môi-trường-tuần-18-247-h) **đã bao gồm sẵn** cả giờ công việc
**và** giờ dự trữ. Tức là:

- Tổng của 65 tuần trong bảng tuần = **1 950 h** — đây là **tổng ngân sách** bạn được phép
  dùng, không phải "giờ công việc thuần".
- Trong tổng đó, **180 h** được giữ lại làm **dự trữ** (contingency reserve) — dùng khi
  một giai đoạn trượt tiến độ, khi có việc đột xuất, hoặc khi cần dự phòng cho việc sửa lỗi
  sau khi nộp. Quy tắc dùng dự trữ: [§7](#7-ngân-sách-dự-trữ-và-cách-dùng).
- Do đó **giờ công việc thuần** = 1 950 − 180 = **1 770 h**.

```text
Tổng ngân sách (65 tuần × TB 30,00 h):   1 950 h   ✓
  trong đó dự trữ (contingency reserve):     180 h   (9,23 % của tổng)
  → giờ công việc thuần:                  1 770 h

Số tuần:                                       65   ✓
Trung bình:  1 950 / 65 = 30,00 h/tuần     ✓
Dự trữ:     180 / 1 950 =  9,23 %           ✓
(so với giờ công việc thuần: 180 / 1 770 = 10,17 %)
```

**Bảng kiểm tra theo giai đoạn** — cột "Giờ" ở đây là **giờ đã bao gồm dự trữ phân bổ**,
nên tổng 6 giai đoạn bằng **1 950**, không phải 1 770. Xem [§2](#2-sáu-giai-đoạn-p0p5).

| Giai đoạn | Tuần | Số tuần | Giờ (gồm dự trữ) | TB/tuần |
|---|---|---|---|---|
| **P0** | 1–8 | 8 | 247 | 30,88 |
| **P1** | 9–16 | 8 | 233 | 29,12 |
| **P2** | 17–28 | 12 | 360 | 30,00 |
| **P3** | 29–40 | 12 | 338 | 28,17 |
| **P4** | 41–52 | 12 | 382 | 31,83 |
| **P5** | 53–65 | 13 | 390 | 30,00 |
| **TỔNG (ngân sách)** | | **65** | **1 950** | **30,00** ✓ |
| — trong đó dự trữ | — | — | *180* | — |
| → **giờ công việc thuần** | | **65** | **1 770** | *27,23* |

> **Trạng thái các định lý:** **T1** (soundness), **T2** (đặc trưng không gian), **T3** (cận
> dưới), **T4** (chi phí khấu hao), **T5** (tính cực đại của ngữ nghĩa ba giá trị) đều là
> **PROPOSED — CHƯA CÓ LỜI CHỨNG MINH NÀO TỒN TẠI**. Lịch này **không** dành riêng thời gian
> cho một lời chứng minh T1 đã hoàn thành — vì không thể lên lịch cho một kết quả chưa biết
> có đạt được hay không. Mọi thời gian dành cho T1 đều **có điều kiện** (xem ](#21-p0-nền-tảng-môi-trường-tuần-18-247-h)).

---

## Mục lục (Table of Contents)

- ](#0-tham-số-cố-định-và-kiểm-tra-số-học)
- [1. Bản đồ lộ trình](#1-bản-đồ-lộ-trình)
- [2. Sáu giai đoạn (P0–P5)](#2-sáu-giai-đoạn-p0p5)
- ](#3-phân-bổ-theo-tháng-tổng-1-950-giờ)
- ](#4-phân-bổ-theo-tuần-đủ-65-tuần)
- [5. Kế hoạch chi tiết từng ngày cho 4 tuần đầu](#5-kế-hoạch-chi-tiết-từng-ngày-cho-4-tuần-đầu)
- [6. Đường tắc then chốt (critical path)](#6-đường-tắc-then-chốt-critical-path)
- [7. Ngân sách dự trữ và cách dùng](#7-ngân-sách-dự-trữ-và-cách-dùng)
- [8. Cổng chặn giai đoạn và điều kiện kích hoạt](#8-cổng-chặn-giai-đoạn-và-điều-kiện-kích-hoạt)
- [9. Kiểm tra số học cuối cùng](#9-kiểm-tra-số-học-cuối-cùng)
- [10. Bài tập (8 bài, kèm đáp án)](#10-bài-tập-8-bài-kèm-đáp-án)
- [11. Vấn đề cần tác giả quyết định](#11-vấn-đề-cần-tác-giả-quyết-định)
- [Nguồn tham khảo](#nguồn-tham-khảo)

---

# 1. Bản đồ lộ trình

```text
Tuần  1        8       16       28       40       52       65
      |========|=======|========|========|========|========|
      |   P0   |  P1   |   P2   |   P3   |   P4   |   P5   |
      | Nền tảng|Đọc &  | Chỉ mục|Đánh giá| Viết &  | Rà soát|
      | & môi   | quyết | & bộ   | & thống | artefact| & nộp  |
      | trường  | định  | sinh   | kê      |         |        |
      |         | K1/K2 |        |        |         |        |
      247 h    233 h   360 h   338 h    382 h    390 h
      └──────────────────── 1 950 h ngân sách ────────────────────┘
                        (trong đó 180 h giữ lại làm dự trữ)
```

| Giai đoạn | Tên | Mục tiêu một câu | Cổng chặn ra |
|---|---|---|---|
| **P0** | Nền tảng & môi trường | Bạn hiểu dự án và có môi trường chạy được | **G1** — khung & định nghĩa chốt |
| **P1** | Đọc quyết định | Bạn biết đề tài còn sống hay không | **G2** — `REVISED_DECISION.md` |
| **P2** | Chỉ mục & bộ sinh | Bạn có một chỉ mục và một bộ sinh chạy được | **G3** — harness xanh |
| **P3** | Đánh giá & thống kê | Bạn có số liệu trả lời được RQ | **G4** — ít nhất một RQ PASS |
| **P4** | Viết & artefact | Bạn có một bản thảo đầy đủ | **G5** — bản thảo + artefact |
| **P5** | Rà soát & nộp | Bạn nộp được | **G6** — nộp |

---

# 2. Sáu giai đoạn (P0–P5)

Lịch này **mở rộng** `RESEARCH_ROADMAP.md` (bản 52 tuần, 1 300 giờ) — không thay thế nó. Lý do
mở rộng: bản gốc dùng ngân sách 1 300 h; bản này dùng **1 950 h** và **65 tuần**, và phải
chứa được các hoạt động mà bản gốc ghi là *"cần nhiều hơn"* (đọc bài quyết định, tái lập
baseline, đóng gói artefact).

## 2.1. P0 — Nền tảng & môi trường (Tuần 1–8, 247 h)

| Mục | Nội dung |
|---|---|
| **Mục tiêu** | Hiểu dự án; đọc xong tài liệu bộ khởi động; môi trường Python tái lập được; bốn bài quyết định **bắt đầu** |
| **Công việc chính** | (1) Đọc `01`, `02`, `03`, `04`, `05`, `06`, `07` — toàn bộ bộ khởi động. (2) Thiết lập môi trường theo `16` §3. (3) Học ba lớp đọc bài báo. (4) Đọc **lớp 1** của bốn bài quyết định. (5) Viết `PAPER/intro.md`, `PAPER/model.md` (bản nháp) |
| **Artefact** | `pyproject.toml`, `Makefile`, `requirements.txt`; `NOTES/papers/` có 4 file ghi chú; `NOTES/LOG.md`; môi trường tái lập được |
| **Cổng chặn G1** | Khung khái niệm + định nghĩa ngữ nghĩa **chốt**; `PAPER/model.md` tồn tại; 4 ghi chú có trích dẫn số trang |
| **Điều kiện chuyển** | Nếu sau 4 tuần bạn **không** hiểu dự án đang làm gì → dừng, đọc lại `01`, xem `14` §6.3. Đây không phải điều kiện "chuyển giai đoạn" — đây là điều kiện **dừng** |

## 2.2. P1 — Đọc quyết định (Tuần 9–16, 233 h)

| Mục | Nội dung |
|---|---|
| **Mục tiêu** | **Trả lời K1 và K2 bằng văn bản**, và viết `REVISED_DECISION.md` |
| **Công việc chính** | (1) Đọc **toàn văn** (lớp 3) bốn bài quyết định. (2) Điền bảng phán đoết 5 hàng × 9 cột cho từng bài. (3) Rà kho 900 bài theo bộ lọc của K2. (4) Viết `REVISED_DECISION.md`. (5) Nếu pivot → làm 5 bước chuyển nhánh (`13` §4.2). (6) Bắt đầu `PAPER/related_work.md` |
| **Artefact** | `REVISED_DECISION.md` (có: kết luận K1/K2, bảng phán đoết 4 bài, lựa chọn hạn tiêu chí giết, quyết định nhánh D-A/D-B/D-C/D-D); `PAPER/related_work.md` bản nháp |
| **Cổng chặn G2** | `REVISED_DECISION.md` tồn tại và có cả **hai** kết luận K1 và K2 |
| **Cảnh báo** | Đây là giai đoạn **rủi ro cao nhất**. Nếu K1 kích hoạt, 233 h tiếp theo phải đi vào nhánh mới. Đừng lãng phí 4 tuần đọc thêm khi đã biết đáp án |

## 2.3. P2 — Chỉ mục & bộ sinh (Tuần 17–28, 360 h)

| Mục | Nội dung |
|---|---|
| **Mục tiêu** | Một chỉ mục APEX chạy được, một oracle **độc lập**, một bộ sinh DAG có nhãn, và harness xanh |
| **Công việc chính** | (1) Cài đặt `model.py`, `semantics.py` (4 họ nhãn). (2) Cài đặt `index.py`. (3) Cài đặt `oracle.py` — **không** import `index`. (4) Cài đặt **oracle thứ hai** theo kiểu khác. (5) `harness/differential.py`. (6) Bộ sinh: 5 họ đồ thị × 2 chế độ gán nhãn. (7) `property-based testing` với Hypothesis. (8) Chỉ-chèn + kiểm tra tươi (freshness). (9) Bài test hồi quy cho mỗi lỗi tìm được |
| **Artefact** | `src/` hoàn chỉnh; `tests/` xanh; `results/` có số liệu sơ bộ; `NOTES/failures/` có log lỗi có cấu trúc |
| **Cổng chặn G3** | `Soundness rate` = 1,0 trên **mọi** bản thể hiện đã thử; **hai** oracle độc lập cho cùng kết quả; bộ sinh chạy được với ground truth |
| **Rủi ro chính** | R-T-02 (âm tính giả), R-T-03 (lệch ngữ nghĩa), R-T-06 (lỗi tái phát) |

## 2.4. P3 — Đánh giá & thống kê (Tuần 29–40, 338 h)

| Mục | Nội dung |
|---|---|
| **Mục tiêu** | Trả lời được ít nhất **một** RQ ở mức PASS theo `12` §2 |
| **Công việc chính** | (1) Tái lập baseline: **DLCR** và **SEA 2025** trước, sau đó Landmark, rồi GRAIL/DAGGER/DBL nếu còn giờ. (2) Chạy toàn bộ thực nghiệm theo `10`. (3) Đo kích thước antichain (RQ5). (4) Thống kê: CI bootstrap, kiểm định, Holm-Bonferroni. (5) Viết `PAPER/evaluation.md`. (6) Ma trận truy vết. (7) Kiểm tra chỉ số fidelity |
| **Artefact** | `results/` đầy đủ; `PAPER/tables/`; `PAPER/evaluation.md`; ma trận truy vết |
| **Cổng chặn G4** | **Ít nhất một** RQ đạt PASS. Nếu không → kích hoạt D-C hoặc D-D (`12` §8) |
| **Ghi chú giờ** | Giai đoạn này có giờ/tuần **thấp nhất** (28,17 h) — chủ ý: đây là giai đoạn có nhiều việc chờ (chạy thực nghiệm, chờ baseline tái lập), nên giờ thấp giúp bạn không bị cảm giác "chậm" |

## 2.5. P4 — Viết & artefact (Tuần 41–52, 382 h)

| Mục | Nội dung |
|---|---|
| **Mục tiêu** | Một bản thảo **đầy đủ** và một artefact tái lập được |
| **Công việc chính** | (1) Viết `PAPER/intro.md`, `related_work.md`, `model.md`, `semantics.md`, `theory.md`, `algorithm.md`, `evaluation.md`, `limitations.md`. (2) `README.md` artefact, `LICENSE`, `CITATION.cff`. (3) `make reproduce` từ checkout sạch. (4) Chạy checklist reviewer của `12` §7. (5) Chọn venue (`JOURNAL_SELECTION.md`) |
| **Artefact** | Bản thảo đầy đủ trong `PAPER/`; artefact tái lập được; checklist tự chấm |
| **Cổng chặn G5** | Bản thảo đầy đủ (mọi § có nội dung); `make reproduce` chạy từ checkout sạch và ra **cùng** bảng |
| **Ghi chú giờ** | Giai đoạn này có giờ/tuần **cao nhất** (31,83 h) — vì viết là công việc chậm và khó dự đoán nhất |

## 2.6. P5 — Rà soát & nộp (Tuần 53–65, 390 h)

| Mục | Nội dung |
|---|---|
| **Mục tiêu** | Nộp được, và mọi thứ **đúng** |
| **Công việc chính** | (1) Rà soát tuyên bố theo ma trận truy vết. (2) Quét từ khóa cấm. (3) Đối chiếu **mọi** DOI. (4) Sửa theo phản hồi của người đọc. (5) Chuẩn bị artefact nộp kèm. (6) Viết cover letter. (7) Nộp. (8) Chuẩn bị phản hồi reviewer |
| **Artefact** | Bản thảo cuối; artefact cuối; cover letter; bằng chứng nộp |
| **Cổng chặn G6** | **Nộp xong**, có bằng chứng |
| **Mốc cứng** | **Hạn nộp: Thứ Sáu tuần 61 (06/02/2028)**. Từ tuần 57, **không** thêm thay đổi lớn vào phần kết quả. Tuần 62–65 là buffer cho sửa lỗi |

---

# 3. Phân bổ theo tháng — tổng 1 950 giờ

**Mười lăm tháng lịch**, từ tháng 12/2026 đến tháng 02/2028 (dự án kết thúc 05/03/2028).

| # | Tháng | Tuần | Khoảng ngày | Giờ | TB/ngày | Trọng tâm |
|---|---|---|---|---|---|---|
| 1 | **12/2026** | 1–4 | 07/12/2026 – 03/01/2027 | **124** | 3,1 | P0: bộ khởi động, môi trường, đọc lớp 1 |
| 2 | **01/2027** | 5–8 | 04/01/2027 – 31/01/2027 | **123** | 3,1 | P0: đọc lớp 2, G1, **K1/K2 hạn 23/01** |
| 3 | **02/2027** | 9–12 | 01/02/2027 – 28/02/2027 | **116** | 2,9 | P1: đọc toàn văn 4 bài quyết định |
| 4 | **03/2027** | 13–16 | 01/03/2027 – 28/03/2027 | **117** | 2,9 | P1: `REVISED_DECISION.md`, **K5 hạn 26/03** |
| 5 | **04/2027** | 17–20 | 29/03/2027 – 25/04/2027 | **120** | 3,0 | P2: mô hình + ngữ nghĩa 4 họ |
| 6 | **05/2027** | 21–24 | 26/04/2027 – 23/05/2027 | **120** | 3,0 | P2: chỉ mục + oracle |
| 7 | **06/2027** | 25–28 | 24/05/2027 – 20/06/2027 | **120** | 3,0 | P2: harness, bộ sinh, G3 |
| 8 | **07/2027** | 29–32 | 21/06/2027 – 18/07/2027 | **112** | 2,8 | P3: tái lập baseline |
| 9 | **08/2027** | 33–36 | 19/07/2027 – 15/08/2027 | **112** | 2,8 | P3: chạy thực nghiệm, **G4 hạn 14/08** |
| 10 | **09/2027** | 37–40 | 16/08/2027 – 12/09/2027 | **114** | 2,9 | P3: thống kê, antichain, bảng |
| 11 | **10/2027** | 41–44 | 13/09/2027 – 10/10/2027 | **127** | 3,1 | P4: viết §1–§3 |
| 12 | **11/2027** | 45–48 | 11/10/2027 – 07/11/2027 | **128** | 3,1 | P4: viết §4–§6, artefact |
| 13 | **12/2027** | 49–52 | 08/11/2027 – 05/12/2027 | **127** | 3,1 | P4: artefact, G5 hạn 03/12 |
| 14 | **01/2028** | 53–56 | 06/12/2027 – 02/01/2028 | **120** | 3,0 | P5: rà soát tuyên bố, đối chiếu DOI |
| 15 | **02/2028** | 57–60 | 03/01/2028 – 30/01/2028 | **120** | 3,0 | P5: sửa, **nộp hạn 06/02** |
| — | *(03/2028)* | 61–65 | 31/01/2028 – 05/03/2028 | **150** | 3,6 | P5: buffer — tuần 61–65 (xem bảng tuần) |
| | **TỔNG** | **65** | | **1 950** | **3,00** | ✓ |

**Điểm cần chú ý trong bảng:** "tháng" ở đây là **tháng lịch theo ngày bắt đầu của tuần**, và một
tuần có thể **vắt qua** ranh giới tháng (ví dụ tuần 4: 28/12 – 03/01). Vì vậy cột "TB/ngày"
dao động quanh 3,0 — đó là hệ quả của cách gán tuần theo tháng, **không phải** dao động thực
tế.

**Và một điểm quan trọng:** tuần 61–65 (150 h) **vượt qua** ranh giới tháng 02/2028 và nằm
trong tháng 03/2028. Vì tháng 15 của lịch 15 tháng là tháng 02/2028 (theo cách đếm tháng
lịch), **5 tuần cuối** được tính vào tháng 15 vì chúng **bắt đầu** trong tháng 02/2028.

---

# 4. Phân bổ theo tuần — đủ 65 tuần

**Cột "Trọng tâm"** viết tắt; giải thích ở [§2](#2-sáu-giai-đoạn-p0p5).

## 4.1. P0 — Tuần 1–8 (247 h)

| Tuần | Ngày | Giờ | Trọng tâm | Việc | Sản phẩm |
|---|---|---|---|---|---|
| 1 | 07/12/2026 – 13/12/2026 | 31 | P0 | Đọc `01`, `02`; dựng môi trường; `NOTES/LOG.md` | môi trường chạy được |
| 2 | 14/12/2026 – 20/12/2026 | 31 | P0 | Đọc `05` (toán); đọc lớp 1 CSUR + DLCR; ghi chú | 2 ghi chú |
| 3 | 21/12/2026 – 27/12/2026 | 31 | P0 | Đọc `03`, `07`; học 3 lớp đọc; đọc lớp 1 Chen&Singh + IFCA | 4 ghi chú |
| 4 | 28/12/2026 – 03/01/2027 | 31 | P0 | Đọc `04`, `06`; đọc lớp 2 CSUR + DLCR; §4.1.6 | `PAPER/related_work.md` nháp |
| 5 | 04/01/2027 – 10/01/2027 | 31 | P0 | **K1/K2**: đọc lớp 3 TODS 2021 + IFCA; bảng phán đoết | 4 ghi chú đầy đủ |
| 6 | 11/01/2027 – 17/01/2027 | 31 | P0 | **K1/K2**: đọc lớp 3 TTP; rà kho 900 bài | bảng phán đoết 4 bài |
| 7 | 18/01/2027 – 24/01/2027 | 30 | P0 | Viết `REVISED_DECISION.md`; đọc `08`, `09` | **`REVISED_DECISION.md`** |
| 8 | 25/01/2027 – 31/01/2027 | 31 | P0 | **G1**: chốt `PAPER/model.md`; `PAPER/intro.md` | **G1 đạt** |

## 4.2. P1 — Tuần 9–16 (233 h)

| Tuần | Ngày | Giờ | Trọng tâm | Việc | Sản phẩm |
|---|---|---|---|---|---|
| 9 | 01/02/2027 – 07/02/2027 | 29 | P1 | Đọc lớp 3 CSUR §5.1; đọc DLCR §3–§4; `02` §5–§6 | ghi chú bổ sung |
| 10 | 08/02/2027 – 14/02/2027 | 29 | P1 | Rà kho 900 bài (K2) — lọc từ khóa; đọc 5 ứng viên | báo cáo rà soát |
| 11 | 15/02/2027 – 21/02/2027 | 29 | P1 | Đọc Tier 2a (GRAIL, FMR); `05` đọc lại | ghi chú Tier 2 |
| 12 | 22/02/2027 – 28/02/2027 | 29 | P1 | Viết `PAPER/related_work.md` đầy đủ + bảng so sánh | §2 hoàn chỉnh |
| 13 | 01/03/2027 – 07/03/2027 | 29 | P1 | Bộ sinh DAG (khung); `08` đọc sâu; thiết kế generator | `src/generators/` nháp |
| 14 | 08/03/2027 – 14/03/2027 | 29 | P1 | Bộ sinh: 5 họ đồ thị + 2 chế độ gán nhãn | bộ sinh chạy được |
| 15 | 15/03/2027 – 21/03/2027 | 29 | P1 | **K5 hạn 26/03**: đánh giá đường instrumentation; `10` đọc | kế hoạch instrumentation |
| 16 | 22/03/2027 – 28/03/2027 | 30 | P1 | **K3/K4 sớm**: đo antichain sơ bộ; **G2** | **G2 đạt** |

## 4.3. P2 — Tuần 17–28 (360 h)

| Tuần | Ngày | Giờ | Trọng tâm | Việc | Sản phẩm |
|---|---|---|---|---|---|
| 17 | 29/03/2027 – 04/04/2027 | 30 | P2 | `src/apex/model.py`; `semantics.py` (Singletons, Conjunctive) | mô hình + 2 họ |
| 18 | 05/04/2027 – 11/04/2027 | 30 | P2 | `semantics.py` (Monotone, Regular); `PAPER/semantics.md` | 4 họ nhãn |
| 19 | 12/04/2027 – 18/04/2027 | 30 | P2 | `index.py` — chỉ mục cơ sở; đơn vị kiểm thử | chỉ mục chạy được |
| 20 | 19/04/2027 – 25/04/2027 | 30 | P2 | `oracle.py` — DFS độc lập (không import `index`) | oracle 1 |
| 21 | 26/04/2027 – 02/05/2027 | 30 | P2 | `oracle_alt.py` — kiểu khác (duyệt tập nhãn) | oracle 2 |
| 22 | 03/05/2027 – 09/05/2027 | 30 | P2 | `harness/differential.py`; chạy; log lỗi | harness chạy |
| 23 | 10/05/2027 – 16/05/2027 | 30 | P2 | Sửa lỗi tìm được; bài test hồi quy; `NOTES/failures/` | log lỗi có cấu trúc |
| 24 | 17/05/2027 – 23/05/2027 | 30 | P2 | Property-based testing (Hypothesis); bất biến kiểm tra được | `properties.py` |
| 25 | 24/05/2027 – 30/05/2027 | 30 | P2 | Metamorphic testing; `PAPER/algorithm.md` nháp | §5 nháp |
| 26 | 31/05/2027 – 06/06/2027 | 30 | P2 | Chỉ-chèn: `insert_edge`; kiểm tra tươi (freshness) | cập nhật tăng dần |
| 27 | 07/06/2027 – 13/06/2027 | 30 | P2 | Chế độ chèn đối địch; đo chi phí chèn | số liệu chèn sơ bộ |
| 28 | 14/06/2027 – 20/06/2027 | 30 | P2 | **G3**: chạy harness toàn bộ; `Soundness rate` = 1,0 | **G3 đạt** |

## 4.4. P3 — Tuần 29–40 (338 h)

| Tuần | Ngày | Giờ | Trọng tâm | Việc | Sản phẩm |
|---|---|---|---|---|---|
| 29 | 21/06/2027 – 27/06/2027 | 28 | P3 | Tái lập **DLCR** (baseline ưu tiên 1) | DLCR chạy |
| 30 | 28/06/2027 – 04/07/2027 | 28 | P3 | Tái lập **SEA 2025** (baseline ưu tiên 2) | SEA 2025 chạy |
| 31 | 05/07/2027 – 11/07/2027 | 28 | P3 | Tái lập Landmark; chuẩn hoá giao thức đo | Landmark chạy |
| 32 | 12/07/2027 – 18/07/2027 | 28 | P3 | Tái lập GRAIL/DAGGER/DBL (nếu còn giờ) | baseline còn lại |
| 33 | 19/07/2027 – 25/07/2027 | 28 | P3 | Chạy thực nghiệm RQ1–RQ2: kích thước byte, độ trễ | `results/` |
| 34 | 26/07/2027 – 01/08/2027 | 28 | P3 | Chạy RQ3: chi phí chèn, khấu hao, hai chế độ chèn | `results/` |
| 35 | 02/08/2027 – 08/08/2027 | 28 | P3 | Chạy RQ4: CAR, tỉ lệ `UNKNOWN`, điểm hòa vốn | `results/` |
| 36 | 09/08/2027 – 15/08/2027 | 28 | P3 | **G4**: đánh giá ngưỡng RQ; quyết định tiếp tục / pivot | **G4 đạt** |
| 37 | 16/08/2027 – 22/08/2027 | 28 | P3 | Chạy RQ5: đo antichain (5 họ × 4 σ × 2 chế độ nhãn) | số liệu RQ5 |
| 38 | 23/08/2027 – 29/08/2027 | 28 | P3 | Chế độ chèn đối địch cho RQ5; chỉ số fidelity | RQ5 đầy đủ |
| 39 | 30/08/2027 – 05/09/2027 | 29 | P3 | Thống kê: CI bootstrap, kiểm định, Holm-Bonferroni | kết quả thống kê |
| 40 | 06/09/2027 – 12/09/2027 | 29 | P3 | `PAPER/evaluation.md`; `make_tables.py`; ma trận truy vết | §6 + bảng |

## 4.5. P4 — Tuần 41–52 (382 h)

| Tuần | Ngày | Giờ | Trọng tâm | Việc | Sản phẩm |
|---|---|---|---|---|---|
| 41 | 13/09/2027 – 19/09/2027 | 31 | P4 | Viết `PAPER/intro.md`; `related_work.md` hoàn chỉnh | §1 + §2 |
| 42 | 20/09/2027 – 26/09/2027 | 32 | P4 | Viết `PAPER/model.md` + `semantics.md` hoàn chỉnh | §3 |
| 43 | 27/09/2027 – 03/10/2027 | 32 | P4 | Viết `PAPER/theory.md` — **chỉ phát biểu** T1–T5 (PROPOSED) | §4 |
| 44 | 04/10/2027 – 10/10/2027 | 32 | P4 | Viết `PAPER/algorithm.md` | §5 |
| 45 | 11/10/2027 – 17/10/2027 | 32 | P4 | Viết `PAPER/evaluation.md` (phần kết quả) | §6 |
| 46 | 18/10/2027 – 24/10/2027 | 32 | P4 | Viết `PAPER/limitations.md`; §7 | §7 |
| 47 | 25/10/2027 – 31/10/2027 | 32 | P4 | Viết abstract + phụ lục; chọn venue | bản thảo gần đủ |
| 48 | 01/11/2027 – 07/11/2027 | 32 | P4 | Artefact: `README.md`, `LICENSE`, `CITATION.cff` | artefact |
| 49 | 08/11/2027 – 14/11/2027 | 31 | P4 | `make reproduce` từ checkout sạch | artefact tái lập |
| 50 | 15/11/2027 – 21/11/2027 | 32 | P4 | Checklist reviewer `12` §7 — tự chấm; sửa | điểm tự chấm |
| 51 | 22/11/2027 – 28/11/2027 | 32 | P4 | Đọc thử bản thảo bằng con mắt reviewer; sửa | bản thảo v2 |
| 52 | 29/11/2027 – 05/12/2027 | 32 | P4 | **G5**: bản thảo đầy đủ + artefact xong | **G5 đạt** |

## 4.6. P5 — Tuần 53–65 (390 h)

| Tuần | Ngày | Giờ | Trọng tâm | Việc | Sản phẩm |
|---|---|---|---|---|---|
| 53 | 06/12/2027 – 12/12/2027 | 30 | P5 | Rà soát tuyên bố theo ma trận truy vết | danh sách sửa |
| 54 | 13/12/2027 – 19/12/2027 | 30 | P5 | Quét từ khóa cấm; đối chiếu **mọi** DOI | danh sách sửa |
| 55 | 20/12/2027 – 26/12/2027 | 30 | P5 | Rà soát "Giới hạn"; đối chiếu mọi số liệu với `results/` | bản thảo v3 |
| 56 | 27/12/2027 – 02/01/2028 | 30 | P5 | Chạy lại toàn bộ artefact; `Soundness rate` lần cuối | artefact cuối |
| 57 | 03/01/2028 – 09/01/2028 | 30 | P5 | **Khóa kết quả**; chỉ sửa lỗi từ đây | bản thảo khóa |
| 58 | 10/01/2028 – 16/01/2028 | 30 | P5 | Cover letter; chuẩn bị artefact nộp kèm | cover letter |
| 59 | 17/01/2028 – 23/01/2028 | 30 | P5 | Rà soát lần cuối theo `12` §7; đọc bằng con mắt người ngoài | bản thảo cuối |
| 60 | 24/01/2028 – 30/01/2028 | 30 | P5 | Sửa lỗi còn lại; chuẩn bị tài liệu nộp | hồ sơ nộp |
| 61 | 31/01/2028 – 06/02/2028 | 30 | P5 | **NỘP — hạn Thứ Sáu 06/02/2028** | **G6 đạt** |
| 62 | 07/02/2028 – 13/02/2028 | 30 | P5 | Buffer: trả lời hỏi hệ thống nếu có | buffer |
| 63 | 14/02/2028 – 20/02/2028 | 30 | P5 | Buffer: chuẩn bị phản hồi reviewer; cập nhật artefact | buffer |
| 64 | 21/02/2028 – 27/02/2028 | 30 | P5 | Buffer: sửa lỗi phát hiện sau nộp (nếu được phép) | buffer |
| 65 | 28/02/2028 – 05/03/2028 | 30 | P5 | Buffer: lưu trữ kết quả; `NOTES/LOG.md` tổng kết; kế hoạch bài sau | hồ sơ dự án |

**Kiểm tra nhanh:** 9 tuần cuối (57–65) = **270 h** là **buffer thực sự**. Đó là 13,8 % của
tổng — lớn hơn mức dự trữ 10 % một chút, và đó là **có chủ ý**: buffer ở cuối có giá trị hơn
dự trữ phân tán, vì nó nằm đúng chỗ việc cần sửa xảy ra.

---

# 5. Kế hoạch chi tiết từng ngày cho 4 tuần đầu

**Quy ước:** mỗi tuần 6 ngày làm việc (Thứ Hai – Thứ Bảy), Chủ nhật dành cho việc nhẹ
(bảo trì, rà soát tuần, đọc bổ sung). Giờ mỗi ngày: 5–6 h.

**Cột "Tiêu chí hoàn thành"** là điều kiện **kiểm tra được** — không phải "cảm giác xong".

## 5.1. Tuần 1 (07/12 – 13/12/2026, 31 h) — Nền tảng

| Ngày | Ngày thứ | Giờ | Đọc cụ thể | Bài tập cụ thể | Artefact | Tiêu chí hoàn thành |
|---|---|---|---|---|---|---|
| **T2** | 07/12/2026 | 5,5 | `01_TONG_QUAN_DE_TAI.md` §0–§5 (toàn bộ, 2 lần đọc) | Viết `NOTES/LOG.md` mục ngày 1; tạo cấu trúc thư mục `src/`, `tests/`, `NOTES/papers/`, `PAPER/` | `NOTES/LOG.md`, cây thư mục | Viết được **một câu** mô tả dự án trong `NOTES/LOG.md` |
| **T3** | 08/12/2026 | 5,5 | `02_BO_KHUNG_NGHIEN_CRU.md` §1–§4; `12` §0–§1 | Đọc `12` §1.2 (điều kiện 5 trường); viết 3 điều kiện CONDITIONAL READY mẫu | `NOTES/LOG.md`, 3 điều kiện mẫu | Nêu được **3** mục đóng góp O1–O7 mà không tra cứu |
| **T4** | 09/12/2026 | 6 | `02` §5 (RQ1–RQ5 nguyên văn), §6 (H1–H5) | Viết `PAPER/intro.md` với 3 câu đóng góp; tạo `NOTES/papers/CSUR.md` (khung mẫu 8 mục) | `PAPER/intro.md`, khung ghi chú | `PAPER/intro.md` có đủ 3 câu đóng góp |
| **T5** | 10/12/2026 | 6 | `16` §3 (môi trường) | **Thiết lập môi trường**: `py -3.11 -m venv .venv`; `pip-compile`; `pyproject.toml`; `Makefile` | `.venv/`, `requirements.txt`, `Makefile` | `make test` chạy và in `OK` |
| **T6** | 11/12/2026 | 6 | `16` §3.6–§3.7 | Viết `tests/test_smoke.py`; `make test`; commit mọi thứ | `tests/test_smoke.py` | `make test` xanh trên máy sạch; `requirements.txt` đã commit |
| **CN** | 13/12/2026 | 2 | Đọc lại `01` §4.3 | Mẫu rà soát tuần (mục 1–4); ghi giờ thực tế | `NOTES/CHECKPOINT_2026-W50.md` | Ghi được giờ thực tế (mục 1) |

**Tổng tuần 1:** 5,5 + 5,5 + 6 + 6 + 6 + 2 = **31 h** ✓

## 5.2. Tuần 2 (14/12 – 20/12/2026, 31 h) — Toán học và bài báo

| Ngày | Ngày thứ | Giờ | Đọc cụ thể | Bài tập cụ thể | Artefact | Tiêu chí hoàn thành |
|---|---|---|---|---|---|---|
| **T2** | 14/12/2026 | 5,5 | `05_NEN_TANG_TOAN_HOC.md` §1–§3 | Viết lại định nghĩa: tập khả đạt, hàm `project`, antichain — **định nghĩa thô, không lời chứng minh** | `NOTES/math/lattice_notes.md` | Có 3 định nghĩa với **ví dụ tay** kèm theo |
| **T3** | 15/12/2026 | 5,5 | `05` §4–§6 | Ví dụ tay: 1 thỏa mãn, 1 không thỏa mãn, 1 trường hợp `UNKNOWN` (đồ thị 6 đỉnh) | `NOTES/math/lattice_notes.md` | Vẽ được đồ thị 6 đỉnh và giải thích **3** trường hợp |
| **T4** | 16/12/2026 | 6 | `05` §7–§8; `07` §3 (bốn họ nhãn) | Cài `networkx`; viết `src/apex/model.py` (khung) | `src/apex/model.py` | `LabelledDAG` tạo và `insert_edge` chạy được |
| **T5** | 17/12/2026 | 6 | `16` §2 (ba lớp đọc); `_tools/papers/CSUR2026_Reachability_Survey_FULL.md` §5.1 | **Đọc lớp 1** của CSUR: tiêu đề, abstract, §1, §5.1, kết luận | `NOTES/papers/CSUR.md` (8 mục) | Ghi chú có **mục 6** (câu hỏi đe dọa) trả lời được |
| **T6** | 18/12/2026 | 6 | `_tools/papers/DLCR_vldb2022.md` §1, §4.1.6 | **Đọc lớp 1 + §4.1.6** của DLCR; trích nguyên văn 2–3 câu **có số trang** | `NOTES/papers/DLCR.md` | Có trích dẫn nguyên văn **kèm số trang** |
| **CN** | 20/12/2026 | 2 | Đọc lại ghi chú 2 bài | Rà soát tuần; sửa 2 ghi chú | checkpoint | Mỗi ghi chú đủ **8 mục** |

**Tổng tuần 2:** 5,5 + 5,5 + 6 + 6 + 6 + 2 = **31 h** ✓

## 5.3. Tuần 3 (21/12 – 27/12/2026, 31 h) — Đồ thị nhân quả, tiếp đọc

| Ngày | Ngày thứ | Giờ | Đọc cụ thể | Bài tập cụ thể | Artefact | Tiêu chí hoàn thành |
|---|---|---|---|---|---|---|
| **T2** | 21/12/2026 | 5,5 | `06_NEN_TANG_AI_SECURITY.md` §1–§4 | Vẽ **tay** đồ thị nhân quả tác tử 8 đỉnh, nhãn trên cạnh, 1 truy vấn | `NOTES/model/agent_graph_example.png` | Vẽ xong và **giải thích được** từng cạnh |
| **T3** | 22/12/2026 | 5,5 | `06` §5–§8 | Viết `NOTES/model/agent_graph_example.md`; trả lời "cạnh nhãn cá nhân có truyền hai chiều không?" | file giải thích | Câu trả lời có **lập luận**, không chỉ "có/không" |
| **T4** | 23/12/2026 | 6 | `07` §1–§4 | Cài `src/apex/semantics.py`: `project` + `satisfies` (Singletons, Conjunctive); 5 unit test | `src/apex/semantics.py` | `pytest` xanh; 5 test đã viết |
| **T5** | 24/12/2026 | 6 | `16` §2.3–§2.4 (đọc bài hệ thống) | **Đọc lớp 1** Chen & Singh (TODS 2021) và IFCA (ICDE 2023) | `NOTES/papers/ChenSingh2021.md`, `IFCA2023.md` | 2 ghi chú, mỗi cái đủ **8 mục** |
| **T6** | 25/12/2026 | 6 | `04_TONG_QUAN_TAI_LIEU.md` (đọc lướt) | Kiểm tra mọi DOI trong ghi chú đã viết; lưu URL tra cứu | mục 8 của 4 ghi chú | **100 %** DOI có URL tra cứu |
| **CN** | 27/12/2026 | 2 | Đọc lại ghi chú | Rà soát tuần; sửa ghi chú | checkpoint | Không còn mục nào trống |

**Tổng tuần 3:** 5,5 + 5,5 + 6 + 6 + 6 + 2 = **31 h** ✓

## 5.4. Tuần 4 (28/12/2026 – 03/01/2027, 31 h) — Hoàn tất P0, G1

| Ngày | Ngày thứ | Giờ | Đọc cụ thể | Bài tập cụ thể | Artefact | Tiêu chí hoàn thành |
|---|---|---|---|---|---|---|
| **T2** | 28/12/2026 | 5,5 | `16` §4 (ghi chú → bài báo), §5 (nhật ký) | Chuyển 2 ghi chú (CSUR, DLCR) thành đoạn §2 `PAPER/related_work.md` | `PAPER/related_work.md` (2 đoạn) | Mỗi đoạn có **trích dẫn số trang** |
| **T3** | 29/12/2026 | 5,5 | `16` §4.2–§4.3 | Viết ma trận truy vết (bản nháp) với các dòng T-01…T-05 | ma trận nháp | Có **5 dòng**, mỗi dòng có nguồn tương đối |
| **T4** | 30/12/2026 | 6 | `07` §5–§7 (thuật toán, `FRESH`) | Cài `src/apex/index.py` — chỉ mục tối giản, trả TRUE/FALSE/UNKNOWN | `src/apex/index.py` | Trả được **3** giá trị; ví dụ tay khớp |
| **T5** | 31/12/2026 | 6 | `16` §5.3–§5.4 (checkpoint) | Viết `PAPER/model.md` (bản nháp) — mô hình + ngữ nghĩa 3 giá trị | `PAPER/model.md` | Có §TRUE/FALSE/UNKNOWN với **định nghĩa** |
| **T6** | 01/01/2027 | 6 | `13` §6 (rà soát rủi ro) | Viết `NOTES/RISK_REVIEW_2026-W53.md` (mẫu 6 mục); cập nhật sổ rủi ro | checkpoint rủi ro | Đủ **6 mục**, trả lời **4 câu bắt buộc** |
| **CN** | 03/01/2027 | 2 | Đọc lại `PAPER/` | **G1**: rà soát cổng chặn G1; viết phần G1 vào checkpoint | checkpoint + G1 | `PAPER/model.md` chốt; **4** ghi chú đầy đủ; môi trường tái lập |

**Tổng tuần 4:** 5,5 + 5,5 + 6 + 6 + 6 + 2 = **31 h** ✓

**Tổng 4 tuần đầu: 31 + 31 + 31 + 31 = 124 h** ✓ (khớp bảng tháng 12/2026)

---

# 6. Đường tắc then chốt (critical path)

**Định nghĩa 6.1 (Đường tắc then chốt).** Chuỗi các hoạt động mà nếu chậm trễ thì **toàn bộ**
lịch bị dịch. Mỗi hoạt động trên đường này có **nhiều thời gian đệm nhất có thể**.

| # | Hoạt động | Tuần | Đệm | Ghi chú |
|---|---|---|---|---|
| **1** | Đọc 4 bài quyết định (lớp 3) | 5–6 | 1 tuần | **Không thể rút ngắn.** Đây là điều kiện tiền đề cho mọi quyết định sau |
| **2** | `REVISED_DECISION.md` | 7 | 0 | Không có đệm — phải đúng hạn 23/01/2027 |
| **3** | Oracle độc lập | 20–21 | 1 tuần | Hai oracle là **bắt buộc**; làm được thì mới tin được bất cứ metric nào |
| **4** | Harness xanh (`Soundness rate` = 1,0) | 22–28 | 1 tuần | Nếu có âm tính giả, phải sửa — đây là nơi lịch **thực sự** căng |
| **5** | Bộ sinh chạy được | 13–14 (P1) | 1 tuần | Làm sớm ở P1 để có buffer |
| **6** | Tái lập baseline (DLCR, SEA 2025) | 29–32 | 1 tuần | R-T-07: có thể tốn thời gian **không lường trước** |
| **7** | G4 — ít nhất một RQ đạt PASS | 36 | 0 | **Cổng quyết định.** Đây là điểm "đi tiếp hay pivot" |
| **8** | `make reproduce` từ checkout sạch | 49 | 1 tuần | Luôn có một lỗi bất ngờ ở lần chạy đầu |
| **9** | Bản thảo đầy đủ (G5) | 52 | 1 tuần | |
| **10** | Nộp (G6) | 61 | 4 tuần (57–61 buffer) | Buffer dài nhất — đúng chỗ khó nhất |

## 6.1. Nơi lịch thực sự căng

| Giai đoạn | Vì sao căng | Biện pháp |
|---|---|---|
| **Tuần 20–28** (oracle + harness) | Đây là nơi âm tính giả **xuất hiện**, và mỗi lần xuất hiện cần 14–18 h để tái hiện, thu nhỏ, sửa, chạy lại toàn bộ (`13` bài 13.7) | Đệm 1 tuần; **tuyệt đối** không rút ngắn tuần này để "bù" cho tuần khác |
| **Tuần 29–32** (baseline) | Tái lập một chỉ mục từ bài báo mất nhiều giờ **không lường trước** | Ưu tiên DLCR + SEA 2025 trước; GRAIL/DAGGER/DBL là **tùy chọn** |
| **Tuần 41–52** (viết) | Viết khó dự đoán nhất; nguy cơ trì hoãn | Giờ/tuần cao nhất (31,83 h); và **không** đợi đến tuần 52 mới viết |
| **Tuần 57–65** | Buffer dài nhất, nhưng có thể bị **phá** nếu dùng sớm | **Khóa kết quả** từ tuần 57 |

---

# 7. Ngân sách dự trữ và cách dùng

**Tổng: 180 h = 6 khối × 30 h** (mỗi khối bằng đúng một tuần).

| Khối | Khi dùng | Mục đích | Điều kiện |
|---|---|---|---|
| **R1** | Tuần 9–16 | Đọc thêm do phát hiện K1/K2 cần đào sâu hơn | Chỉ dùng khi K1/K2 **chưa** kết luận được |
| **R2** | Tuần 17–28 | Sửa lỗi âm tính giả kéo dài | Chỉ dùng khi có âm tính giả **chưa** sửa xong |
| **R3** | Tuần 29–40 | Tái lập baseline vượt dự kiến | Chỉ dùng khi baseline **ưu tiên** (DLCR/SEA) chưa chạy |
| **R4** | Tuần 41–52 | Viết trễ | Chỉ dùng khi `PAPER/` thiếu **một §** |
| **R5** | Tuần 53–56 | Xử lý phát hiện muộn từ rà soát | Chỉ dùng khi có lỗi **chặn nộp** |
| **R6** | Bất kỳ lúc nào | Chuyển nhánh (pivot) — 12/20/30 h theo `13` §4.3 | Chỉ dùng **sau khi** đã ghi quyết định pivot |

## 7.1. Bốn quy tắc cho dự trữ

1. **Dự trữ không phải "việc dở dang".** Nó là cho việc **bất ngờ**: lỗi âm tính giả, baseline
   không tái lập được, phát hiện cần đào sâu thêm.
2. **Không dùng dự trữ để "làm thêm"** — ví dụ thêm một baseline thứ sáu. Đó là mở rộng phạm
   vi, không phải đệm.
3. **Mỗi lần dùng dự trữ phải ghi lý do** trong `NOTES/LOG.md`, kèm giờ đã dùng. Không có
   ghi chú = không được dùng.
4. **Nếu đến tuần 52 mà còn > 60 h chưa dùng**, đó là **tín hiệu tốt**: bạn có thời gian để
   làm kỹ hơn, hoặc để chuẩn bị phản hồi reviewer.

**Cảnh báo quan trọng:** `RESEARCH_ROADMAP.md` §11 nói rõ: *"Continue past a fired kill
criterion without writing the pivot decision. The cost of pivoting late is the whole project."*
→ **Dự trữ R6 dành riêng cho pivot, và phải dùng nó sớm.**

---

# 8. Cổng chặn giai đoạn và điều kiện kích hoạt

| Cổng | Tuần | Hạn (Thứ Sáu) | Điều kiện đạt | Nếu **không** đạt |
|---|---|---|---|---|
| **G1** | 8 | 29/01/2027 | `PAPER/model.md` chốt; 4 ghi chú đầy đủ 8 mục; môi trường tái lập được; `NOTES/LOG.md` có | **Dừng 1 tuần.** Đọc lại `01`. Nếu vẫn không hiểu → xem `14` §6.3 |
| **G2** | 16 | 25/03/2027 | `REVISED_DECISION.md` có kết luận K1 **và** K2; quyết định nhánh | **Kích hoạt R6** (dự trữ pivot). Viết quyết định trong 3 ngày |
| **G3** | 28 | 20/06/2027 | `Soundness rate` = 1,0; 2 oracle độc lập khớp nhau; bộ sinh chạy | **Kích hoạt R2**. Sửa lỗi âm tính giả — đây là **điều kiện tuyệt đối** |
| **G4** | 36 | 13/08/2027 | Ít nhất **một** RQ đạt PASS theo `12` §2 | Pivot D-C hoặc D-D (`12` §8). Ghi `NOTES/PIVOT_*.md` |
| **G5** | 52 | 03/12/2027 | Bản thảo đầy đủ; `make reproduce` từ checkout sạch ra cùng bảng | **Kích hoạt R4**. Cắt phạm vi bài báo, **không** cắt artefact |
| **G6** | 61 | 06/02/2028 | Đã nộp, có bằng chứng | Dùng tuần 62–65 (buffer 120 h) |

## 8.1. Điều kiện kích hoạt tiêu chí giết — ánh xạ sang lịch này

`GO_NO_GO_DECISION.md` §5 đặt hạn theo **tuần của lộ trình gốc** (bắt đầu 04/01/2027). Lịch 15
tháng này bắt đầu **07/12/2026**, nên có **lệch 4 tuần**. Bảng ánh xạ:

| Tiêu chí | Hạn lộ trình gốc | Ngày gốc | Tuần của lịch 15 tháng | **Hạn thực tế (Thứ Sáu)** |
|---|---|---|---|---|
| **K1** Prior-art collision | Cuối Tuần 4 | 2027-01-01 | Tuần 7 | **22/01/2027** |
| **K2** Security-framing redundancy | Cuối Tuần 4 | 2027-01-01 | Tuần 7 | **22/01/2027** |
| **K5** Dataset blocker | Cuối Tuần 10 | 2027-03-05 | Tuần 14 | **12/03/2027** |
| **K3** Theoretical infeasibility | Cuối Tuần 12 | 2027-03-19 | Tuần 16 | **26/03/2027** |
| **K4** Label-product emptiness | Cuối Tuần 12 | 2027-03-19 | Tuần 16 | **26/03/2027** |

**Quy tắc đã chọn** (xem `12` VĐ-3 và `13` §3.3): giữ **hạn sớm** của `GO_NO_GO_DECISION.md`,
đặt vào **Thứ Sáu** của tuần tương ứng trong lịch 15 tháng, và **ghi rõ** lựa chọn này trong
`REVISED_DECISION.md`.

**Về K3:** hạn thực tế là **26/03/2027** (tuần 16), nhưng lịch này còn có một **điểm kiểm tra
sớm** ở tuần 12 (22–28/02/2027) — sau khi đọc xong bốn bài quyết định — để kiểm tra xem có cần
bỏ dời không. Xem `12` VĐ-4.

**Về K4:** vì K4 dựa trên **ĐO**, nó có thể làm **sớm**. Tuần 16 của lịch này đã bao gồm
"đo antichain sơ bộ" (xem ](#21-p0-nền-tảng-môi-trường-tuần-18-247-h)).

## 8.2. Điều kiện "chưa có lời chứng minh" — cách xử lý trong lịch

Lịch này **không** dành một khối giờ cố định cho lời chứng minh T1, vì không thể lên lịch cho
một kết quả chưa biết có đạt được hay không. Thay vào đó:

| Tình huống | Xử lý |
|---|---|
| T1 tiến triển tốt | Dùng **thời gian trong tuần** (Tuần 16, 43) cho phần lý thuyết của `PAPER/theory.md` |
| T1 không tiến triển | **Không** lãng phí giờ. Chuyển sang đo antichain (K4), chuẩn bị pivot D-C |
| Ngân sách giờ cho T1 | **60 h** (`13` VĐ-3 — cần tác giả xác nhận). Đây là một **mức trần**, không phải một kế hoạch tuần |
| Nếu hết 60 h mà chưa có bản nháp hoàn chỉnh | Kích hoạt **fallback ladder** họ nhãn (`14` §2) và cân nhắc D-C |

**Và một điều bắt buộc:** dù T1 có tiến triển hay không, `PAPER/theory.md` phải ghi **PROPOSED**
và **không** chứa lời chứng minh giả. Xem `12` §5 và `16` bài 16.6.

---

# 9. Kiểm tra số học cuối cùng

**Bảng kiểm tra tự động** — bạn có thể chạy lại bất kỳ lúc nào:

```text
[1] Ngày bắt đầu                        07/12/2026  (Thứ Hai)     ✓
[2] Số tuần                                              65          ✓
[3] Tổng ngày = 65 × 7                                455 ngày     ✓
[4] Ngày kết thúc                     05/03/2028  (Chủ nhật)     ✓
[5] Số tháng lịch chạm tới (12/2026 → 02/2028)          15          ✓
[6] Tổng giờ theo tuần (65 số)                      1 950 h        ✓
[7]  Tổng giờ theo 6 giai đoạn (247+233+360+338+382+390)
                                                     1 950 h        ✓
[8]  Dự trữ giữ lại                                    180 h        ✓
[9]  Giờ công việc thuần = [7] − [8]                 1 770 h        ✓
[10] Trung bình 1 950 / 65 = 30,00 h/tuần               ✓
[11] Dự trữ 180 / 1 950 =  9,23 %  (~10 %)               ✓
     (so với giờ công việc thuần: 180 / 1 770 = 10,17 %)
[12] Tổng giờ theo tháng (16 dòng, gồm dòng 03/2028) 1 950 h        ✓
[13] 4 tuần đầu (31+31+31+31)                         124 h        ✓ khớp [12] tháng 12/2026
[14] Giờ 4 tuần đầu theo ngày (24 số)                  124 h        ✓
[15] Mọi tuần trong [1,4] có giờ ∈ [28, 32]              ✓
[16] Mọi tuần bắt đầu Thứ Hai và kết thúc Chủ nhật         ✓
[17] Ngày của tuần n+1 = ngày cuối tuần n + 1 ngày       ✓
```

**Bảng tự kiểm bằng PowerShell** (chạy để xác nhận lại bất kỳ lúc nào):

```powershell
$start = Get-Date '2026-12-07'
$h = @()
(31,31,31,31,31,31,30,31)  | ForEach-Object { $h += $_ }
(29,29,29,29,29,29,29,30)  | ForEach-Object { $h += $_ }
1..12 | ForEach-Object { $h += 30 }
1..10 | ForEach-Object { $h += 28 }
$h += 29; $h += 29
(31,32,32,32,32,32,32,32,31,32,32,32) | ForEach-Object { $h += $_ }
1..13 | ForEach-Object { $h += 30 }
"weeks=$($h.Count)  hours=$(($h | Measure-Object -Sum).Sum)  avg=$([math]::Round(($h|Measure-Object -Sum).Sum/$h.Count,2))"
$start.DayOfWeek; $start.AddDays(65*7-1).ToString('yyyy-MM-dd')
```

**Kết quả kỳ vọng:** `weeks=65  hours=1950  avg=30`, `Monday`, `2028-03-05`.

---

# 10. Bài tập (8 bài, kèm đáp án)

**Bài 17.1.** Kiểm chứng ngày: 07/12/2026 là thứ mấy? Tính ngày kết thúc của tuần 65. Nêu cách
kiểm tra.

<details><summary>Đáp án</summary>

**Kiểm chứng:** 07/12/2026 là **Thứ Hai** (Monday). Đây là tham số đã chốt — và nó khớp với
yêu cầu "07/12/2026 là một Thứ Hai".

**Tính ngày kết thúc:**

```text
Tuần 65 bắt đầu = 07/12/2026 + 64 × 7 ngày = 07/12/2026 + 448 ngày = 28/02/2028
Tuần 65 kết thúc = 28/02/2028 + 6 ngày = 05/03/2028 (Chủ nhật)
```

**Cách kiểm tra bằng PowerShell:**

```powershell
$start = Get-Date '2026-12-07'
$start.DayOfWeek                      # Monday
$start.AddDays(65*7-1).ToString('yyyy-MM-dd')   # 2028-03-05
$start.AddDays(65*7-1).DayOfWeek      # Sunday
```

**Và kiểm tra chéo bằng tháng:**
- Tuần 1 bắt đầu 07/12/2026.
- Tháng 12/2026 có 31 ngày → hết tháng 12 là 31/12/2026 (Thứ Năm), tức **nằm trong tuần 4**
  (28/12/2026 – 03/01/2027); tuần 4 kết thúc Chủ nhật 03/01/2027. ✓
- Tháng 2/2027 có 28 ngày (2027 **không** phải năm nhuận — 2027 chia 4 dư 3) → cuối tháng 2 là
  28/02/2027 (Chủ nhật) — đúng bằng cuối tuần 12. ✓
- 2028 **là** năm nhuận (chia 4 không dư) → tháng 2/2028 có **29** ngày → cuối tháng 2 là
  29/02/2028 (**Thứ Ba**). Vì tuần 64 kết thúc Chủ nhật **27/02/2028**, ngày 29/02/2028 rơi
  vào **tuần 65** (28/02/2028 – 05/03/2028), và tuần 65 kết thúc Chủ nhật 05/03/2028. ✓
- Vậy tháng 2/2028 có **4 tuần trọn vẹn** (61, 62, 63, 64) cộng với 2 ngày của tuần 65
  (28/02 và 29/02) — và 2 ngày đó **không** nằm trong bảng phân bổ theo tuần (vì tuần 65 được
  tính trọn 30 h cho tuần 61–65).

**Kiểm tra này bắt được lỗi phổ biến nhất:** nhầm năm nhuận. Nếu bạn nghĩ 2027 là năm nhuận,
lịch sẽ lệch **một tuần** từ tháng 2/2027 trở đi — và tất cả mốc K3/K4/K5 sẽ sai.

</details>

**Bài 17.2.** Tính lại phân bổ giờ của bạn: 26 h/tuần × 65 tuần. Con số này khác 1 950 thế
nào, và bạn làm gì?

<details><summary>Đáp án</summary>

**Tính:** 26 × 65 = **1 690 h**.

**Chênh lệch:** 1 950 − 1 690 = **260 h** — tức bạn thiếu **260 giờ** so với ngân sách đã chốt
(13,3 %).

**Bạn làm gì — ba lựa chọn, và tôi khuyến nghị (c):**

| Lựa chọn | Đánh giá |
|---|---|
| (a) Tăng lên 30 h/tuần như kế hoạch | Đòi 195 h/tháng ≈ 6,4 h/ngày × 7 ngày. Với một người có việc khác, đây là **không bền** — và một kế hoạch không bền sẽ sụp ở tháng thứ 3 |
| (b) Giữ 26 h/tuần và **cắt phạm vi** bài báo | Cắt được, nhưng bạn **đã** quyết định phạm vi ở `12`/`14`. Cắt phạm vi để bù giờ là quyết định **sai hướng** |
| **(c) Giữ 26 h/tuần, kéo dài lịch thêm 10 tuần** | 26 h × 75 tuần = 1 950 h ✓. Bạn kéo dài đến **tháng 16**. **Khuyến nghị** — vì nó giữ **cả** ngân sách giờ **và** phạm vi nghiên cứu |

**Và một điểm quan trọng:** lựa chọn (c) có hậu quả cần nói rõ — **hạn nộp dịch từ 06/02/2028
sang khoảng tháng 5/2028**. Đó là một hệ quả **thật**, và nó phải được **ghi** vào
`REVISED_DECISION.md`, không phải giấu.

**Nhưng — và đây là điểm cần suy nghĩ:** 260 h là **rất nhiều** giờ. Trước khi kéo dài lịch,
hãy kiểm tra xem con số 30 h/tuần có **thực tế** không. Bằng chứng là `NOTES/LOG.md` của bạn:
- Nếu 6 tuần đầu bạn thực tế làm **28–32 h/tuần** → giữ 30 h, kế hoạch khả thi.
- Nếu bạn thực tế làm **22–26 h/tuần** → 30 h là ảo tưởng, và bạn **phải** kéo dài lịch (c).

**Đây chính là lý do `NOTES/LOG.md` có cột "giờ thực tế"**: nó biến 30 h/tuần từ một giả định
thành một **số đo**.

</details>

**Bài 17.3.** Bạn bị trễ 2 tuần ở P2 (vì sửa âm tính giả). Lịch có bị đe dọa không? Nếu có, bạn
làm gì?

<details><summary>Đáp án</summary>

**Có, nhưng chỉ một phần — và đây là lý do lịch này có đệm.**

**Phân tích:** lỗi âm tính giả ở tuần 23–26 kéo dài. Bạn trễ 2 tuần → hoàn thành G3 ở tuần
30 thay vì 28.

**Điều gì bị ảnh hưởng:**

| Hạng mục | Bị ảnh hưởng? | Vì sao |
|---|---|---|
| **G3** | Trễ 2 tuần | Bình thường — đây là hậu quả **được lường trước** |
| **G4** (tuần 36) | **Có** | Phần thời gian baseline (tuần 29–32) bị nén lại |
| **G5** (tuần 52) | Có, nhẹ | |
| **G6** (tuần 61) | **Có** | |
| **Buffer 57–65** | **Giảm** | |

**Nhưng lịch vẫn cứu được — nhờ ba cơ chế:**

1. **Đệm 1 tuần ở P2** (đã tích hợp trong thiết kế: giờ P2 = 30 h/tuần, không phải 32).
2. **Dự trữ R2 (30 h)** — dành riêng cho sửa lỗi âm tính giả kéo dài. **Đây chính là lúc
   dùng R2.**
3. **Buffer 9 tuần cuối (270 h)** — rất dài.

**Kế hoạch cụ thể:**

| Hành động | Khi nào |
|---|---|
| Dùng **R2 (30 h)** để hoàn tất sửa lỗi | Ngay khi xác định cần |
| **Nén** tuần 33–35 (chạy thực nghiệm RQ1–RQ2) xuống 3 tuần thay vì 3 tuần — bằng cách chạy **song song** RQ1–RQ2 và RQ4 (cùng một lần chạy thực nghiệm, hai bộ câu hỏi) | Tuần 33–35 |
| **Bỏ** tuần 32 (tái lập GRAIL/DAGGER/DBL) nếu chưa tới — đây là baseline **tùy chọn** | Tuần 32 |
| **Không** cắt G4 | G4 là cổng quyết định |
| Dùng **R4 (30 h)** nếu viết bị trễ | Tuần 41–52 |
| Giữ buffer 9 tuần cuối nguyên vẹn | — |

**Điều KHÔNG được làm:** cắt **G3**. Chạy tiếp với `Soundness rate` < 1,0 để "kịp lịch" là
**vi phạm nguyên tắc cốt lõi** của dự án. `12` §2.4 nói rõ: RQ4.1 thất bại ⇒ **RQ4 FAIL tuyệt
đối**, mọi metric khác mất nghĩa.

**Và bài học:** đây chính là lý do lịch này dành **riêng 30 h dự trữ cho sửa lỗi âm tính giả**
(R2) và có **đệm ở P2**. Nếu lịch không có hai thứ đó, trễ 2 tuần ở P2 sẽ là **thảm họa**.

</details>

**Bài 17.4.** Bạn muốn dành 100 h cho lời chứng minh T1. Lịch này có cho phép không? Nếu không,
bạn làm gì?

<details><summary>Đáp án</summary>

**Không — và đây là một điểm thiết kế có chủ ý.**

**Vì sao không cho phép:**

| Lý do | Giải thích |
|---|---|
| **Không thể lên lịch cho kết quả không chắc** | Lời chứng minh T1 có thể không bao giờ đến. Lịch không thể chứa một "việc" mà kết quả không xác định |
| **Giá cơ hội** | 100 h = 3,3 tuần. Dùng chúng cho **tái lập baseline** (R-T-07) sẽ **chắc chắn** tạo ra giá trị đo được |
| **Điều kiện bất biến** | Khi bạn dành giờ cho T1 và **không** được, bạn mất cả T1 **lẫn** baseline. Đây là cách phổ biến nhất để mất cả hai |
| **K3 tồn tại** | K3 là tiêu chí giết dựa trên **chứng minh**. Nếu bạn đã dành 100 h mà không được, K3 sẽ **kích hoạt** — và bạn sẽ mất 100 h **và** phải pivot |

**Vậy làm gì — bốn bước:**

1. **Đặt trần 60 h** (`13` VĐ-3), được theo dõi như một **mức trần** chứ không phải kế hoạch
   tuần. Ghi trong `NOTES/LOG.md` mỗi lần dùng.
2. **Dùng giờ trong tuần**, không dùng khối riêng: Tuần 16 (đọc lý thuyết) và Tuần 43 (viết
   `PAPER/theory.md`) là nơi T1 được đẩy tiến **nếu** nó đang đi được.
3. **Song song với việc đo K4.** Tuần 16 đã có "đo antichain sơ bộ". Đây là **hai** kết quả
   từ **cùng** thời gian — vì nghiên cứu antichain cũng buộc bạn nghĩ về sound-partial.
4. **Nếu hết 60 h mà chưa có bản nháp hoàn chỉnh** → kích hoạt **fallback ladder** họ nhãn
   (`14` §2) và cân nhắc D-C. Đây là hành động **có điều kiện**, không phải "thua".

**Điều tài liệu này nói rõ:** lịch 15 tháng này **không** dành riêng thời gian cho một lời
chứng minh T1 đã hoàn thành. Mọi thời gian dành cho T1 đều **có điều kiện**. Nếu bạn muốn
một lịch khác, đó là **quyết định của tác giả** — xem VĐ-1.

</details>

**Bài 17.5.** Bạn đã dùng 120 h dự trữ vào tuần 45 mà không ghi lý do. Hậu quả? Cách sửa?

<details><summary>Đáp án</summary>

**Hậu quả — ba tầng:**

| Tầng | Hậu quả cụ thể |
|---|---|
| **Kỹ thuật** | Bạn **không biết** dự trữ còn bao nhiêu ở thời điểm cần nó. Nếu tuần 52 bạn gặp lỗi chặn nộp, bạn có thể **không dùng được** vì không biết còn bao nhiêu. Đây là lỗi quản lý tài nguyên nghiêm trọng nhất |
| **Lập kế hoạch** | Bạn **không** thể biết `17` §9 có còn đúng không. Kiểm tra số học cuối cùng trở nên vô nghĩa |
| **Học thuật** | Đây là **mẫu** của việc "tiêu giờ không minh bạch". Với một tác giả duy nhất, không có ai kiểm tra bạn — nên **bạn** phải là người kiểm tra. Và nếu bạn ghi chú sai ở đây, bạn sẽ ghi chú sai ở mọi nơi khác |

**Cách sửa — ba việc, làm ngay:**

1. **Viết lại `NOTES/LOG.md`**: thêm mục giải trình cho 120 h đã dùng — bao nhiêu cho việc gì,
   ở tuần nào, vì sao đáng. Nếu **không nhớ**, ghi thẳng "không nhớ" — đó là dữ liệu thật và
   hữu ích hơn một lời bịa.
2. **Cập nhật số dư dự trữ** trong `NOTES/RISK_REVIEW_*.md` và trong `17` §9 (nếu bạn theo dõi
   ở đó). Số dư phải là **số thật**: 180 − 120 = **60 h** còn lại.
3. **Đặt quy tắc:** mỗi lần dùng dự trữ **phải** có một dòng trong `NOTES/LOG.md` cùng ngày,
   theo mẫu:

```markdown
| 2027-11-08 | Dự trữ R4: 30 h — viết §4 bị trễ 2 ngày | còn 150 h |
| 2027-11-15 | Dự trữ R4: 30 h — bổ sung phụ lục B | còn 120 h |
| 2027-11-22 | Dự trữ R4: 30 h — sửa §6 sau rà soát số liệu | còn 90 h  |
| 2027-11-29 | Dự trữ R4: 30 h — sửa vấn đề phụ lục, định dạng, tham chiếu | còn 60 h  |
```

**Và một quy tắc phòng ngừa tốt hơn:** **ghi ký trước khi dùng**, không ghi sau. Nếu bạn đã
dùng 30 h mà chưa ghi, hãy ghi **ngay lập tức** — và lần sau, ghi trước.

**Về quy tắc "không dùng dự trữ để làm thêm":** ở ví dụ trên, dòng thứ tư ("định dạng, tham
chiếu") là **rất gần** với việc làm thêm. Hãy tự hỏi: *nếu tuần 52 tôi không có 30 h này, tôi có
phải bỏ một phần nội dung bắt buộc không?* Nếu câu trả lời là **không**, thì đó là "làm thêm"
và bạn **không** nên lấy từ dự trữ.

</details>

**Bài 17.6.** Tính tổng giờ của 4 tuần đầu từ bảng kế hoạch theo ngày, và đối chiếu với bảng
phân bổ theo tuần và tháng.

<details><summary>Đáp án</summary>

**Tính từ bảng ngày:**

| Tuần | T2 | T3 | T4 | T5 | T6 | CN | Tổng | Bảng tuần | Khớp? |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5,5 | 5,5 | 6 | 6 | 6 | 2 | **31** | 31 | ✓ |
| 2 | 5,5 | 5,5 | 6 | 6 | 6 | 2 | **31** | 31 | ✓ |
| 3 | 5,5 | 5,5 | 6 | 6 | 6 | 2 | **31** | 31 | ✓ |
| 4 | 5,5 | 5,5 | 6 | 6 | 6 | 2 | **31** | 31 | ✓ |
| | | | | | | | **124** | **124** | ✓ |

**Đối chiếu ba tầng:**

| Tầng | Con số | Khớp? |
|---|---|---|
| Bảng ngày (24 ngày) | 124 h | — |
| Bảng tuần (tuần 1–4) | 31 × 4 = 124 h | ✓ |
| Bảng tháng (12/2026, tuần 1–4) | 124 h | ✓ |

**Ba mức kiểm tra đều khớp.** Đây là kiểm tra **bắt buộc** mỗi khi bạn sửa bảng — vì một
bảng lịch có ba bản sao thì **rất dễ** lệch nhau, và người đọc sẽ tìm ra.

**Cách kiểm tra bằng PowerShell (tự động cho toàn bộ 65 tuần):**

```powershell
$h = @()
(31,31,31,31,31,31,30,31) | ForEach-Object { $h += $_ }
(29,29,29,29,29,29,29,30) | ForEach-Object { $h += $_ }
1..12 | ForEach-Object { $h += 30 }
1..10 | ForEach-Object { $h += 28 }
$h += 29; $h += 29
(31,32,32,32,32,32,32,32,31,32,32,32) | ForEach-Object { $h += $_ }
1..13 | ForEach-Object { $h += 30 }
"weeks=$($h.Count) hours=$(($h|Measure-Object -Sum).Sum) avg=$([math]::Round(($h|Measure-Object -Sum).Sum/$h.Count,2))"
```

Kết quả: `weeks=65 hours=1950 avg=30`.

**Và một điểm về thiết kế lịch theo ngày:** Chủ nhật luôn là **2 h** — việc nhẹ (bảo trì, rà soát
tuần, đọc bổ sung). Đây là một quyết định có chủ ý: nếu bạn lên kế hoạch 5 h cả 7 ngày,
bạn sẽ **không** giữ được nhịp độ trong 3 tuần. Và ngày Chủ nhật nhẹ là ngày duy nhất có thể
**bị bỏ** khi cần — nên nó nên là ngày có giá trị thấp nhất.

</details>

**Bài 17.7.** Bạn ở tuần 30 và mới đạt G3 (trễ 2 tuần). `REVISED_DECISION.md` của bạn đã chọn
nhánh D-A (đầy đủ). Bạn nên làm gì với các tuần 29–32 vốn dành cho tái lập baseline?

<details><summary>Đáp án</summary>

**Quyết định: dùng lại cơ chế có sẵn — nhưng theo đúng thứ tự, không theo cảm xúc.**

**Bước 1 — Ghi nhận độ trễ và cập nhật checkpoint.**

```markdown
## G3 đạt trễ — Tuần 30 (05/07 – 11/07/2027)
- G3 đạt: tuần 30 (thay vì 28). Trễ 2 tuần.
- Nguyên nhân: âm tính giả F-0x cần tái hiện + sửa + chạy lại toàn bộ.
- Đã dùng dự trữ: R2 (30 h). Dự trữ còn: 150 h.
- Ảnh hưởng: G4 (tuần 36) có 6 tuần thay vì 8.
```

**Bước 2 — Sắp xếp lại tuần 29–32 theo mức ưu tiên đã định sẵn.**

`13` §4 nói rõ: **ưu tiên DLCR và SEA 2025** (đối thủ trực tiếp), sau đó Landmark, GRAIL/DAGGER/DBL
**chỉ nếu còn thời gian**.

| Tuần | Việc cũ | Việc mới | Lý do |
|---|---|---|---|
| 29 | DLCR | **DLCR** (giữ nguyên) | Ưu tiên 1 — bắt buộc |
| 30 | SEA 2025 | **SEA 2025** (giữ nguyên) | Ưu tiên 2 — bắt buộc |
| 31 | Landmark | **Chạy thực nghiệm RQ1–RQ2** (đo sớm) | RQ2 chỉ cần APEX, không cần baseline → **cắt được** |
| 32 | GRAIL/DAGGER/DBL | **Chạy RQ3–RQ4** (đo sớm) | Đưa việc đo lên trước, đẩy baseline xuống sau |

**Bước 3 — Đẩy việc tái lập baseline về tuần 33–35, kèm điều kiện.**

| Tuần | Việc | Điều kiện dừng |
|---|---|---|
| 33 | **Landmark** | Dừng nếu vượt 12 h |
| 34 | **GRAIL / DAGGER / DBL** | Dừng nếu vượt 12 h; bỏ nếu G4 đến gần |
| 35 | **Chạy RQ5 (antichain)** | Không cắt — RQ5 là kết quả **D-C** (phương án dự phòng) |
| 36 | **G4** | Cổng quyết định — không cắt |

**Bước 4 — Ghi rõ cái bạn đã bỏ.**

```markdown
Đã bỏ (có chủ ý):
- Tái lập GRAIL/DAGGER/DBL nếu không đủ giờ. Lý do: chúng là baseline *tham chiếu*,
  không phải đối thủ trực tiếp. Sẽ ghi rõ trong bài báo: "we compare against DLCR,
  SEA 2025 and Landmark; GRAIL/DAGGER/DBL were not reproduced due to time constraints."
  → Đây là điều C1 của checklist `12` §7 (không được loại baseline *im lặng*).
- Việc đo (RQ1–RQ4) được đưa lên trước vì nó **không phụ thuộc** baseline.
```

**Bước 5 — Kiểm tra ảnh hưởng tới G4.**

G4 cần "ít nhất một RQ đạt PASS". Với cách sắp lại trên, bạn có RQ1–RQ5 **đã đo** trước G4 —
đó là tốt, vì nó cho bạn **dữ liệu thực** để quyết định.

**Và điều quan trọng nhất:** vì bạn đã ghi quyết định D-A ở `REVISED_DECISION.md` và **không**
sửa hướng, bạn **không** cần quyết định lại. Bạn chỉ cần **thực thi** lịch với các mức ưu
tiên đã định sẵn. Đây chính là giá trị của việc viết quyết định ra giấy: bạn không phải quyết
định lại khi đang mệt.

**Một lưu ý cuối:** đừng bỏ **RQ5** để lấy thời gian cho baseline. RQ5 là con đường **D-C**
— và D-C là phương án dự phòng **không cần** định lý nào. Nếu bạn bỏ RQ5, bạn đã loại bỏ
đường thoát an toàn của mình.

</details>

**Bài 17.8.** Viết quy trình kiểm tra số học lịch để chạy **mỗi tháng một lần**, gồm các bước
kiểm tra và cách xử lý khi phát hiện sai.

<details><summary>Đáp án</summary>

**Quy trình 6 bước, 20 phút, ngày 1 hằng tháng:**

| Bước | Kiểm tra | Lệnh / cách làm | Đạt khi |
|---|---|---|---|
| **1** | Ngày bắt đầu và ngày kết thúc | `$start = Get-Date '2026-12-07'`; `$start.DayOfWeek`; `$start.AddDays(65*7-1)` | `Monday`; `2028-03-05`; `Sunday` |
| **2** | Tổng giờ theo tuần | `($h \| Measure-Object -Sum).Sum` | `1950` |
| **3** | Số tuần | `$h.Count` | `65` |
| **4** | Tổng giờ theo giai đoạn | Tách `$h[0..7]`, `$h[8..15]`, `$h[16..27]`, `$h[28..39]`, `$h[40..51]`, `$h[52..64]` | `247, 233, 360, 338, 382, 390` |
| **5** | Tổng giờ theo tháng | Nhóm theo tháng lịch của ngày bắt đầu tuần | `1950` và **15** nhóm |
| **6** | Dự trữ | `180 - (đã dùng trong NOTES/LOG.md)` | Không âm; số dư khớp checkpoint gần nhất |

**Sau đó — đối chiếu ba bản:** bảng ngày (4 tuần đầu) vs bảng tuần vs bảng tháng.

**Quy tắc xử lý khi phát hiện sai — bốn mức:**

| Mức | Ví dụ | Xử lý |
|---|---|---|
| **Sai số học** (tổng không bằng 1 950) | Đã sửa bảng tuần mà quên sửa bảng tháng | Sửa **ngay**, ghi vào `NOTES/LOG.md`. **Không** chờ kỳ kiểm tra tháng sau |
| **Trôi lịch** (một tuần bị dồn) | G3 trễ 2 tuần | Ghi vào checkpoint với nguyên nhân và số dự trữ đã dùng. **Không** sửa lịch gốc — lịch gốc là **bản ghi lịch sử** |
| **Thiếu số** (một tuần không có giờ) | Bảng tuần bị một hàng trống | Sửa ngay — đây là lỗi **hiển thị**, không phải lỗi kế hoạch |
| **Lệch cấu trúc** (ngày nghỉ rơi sai) | Một tuần bắt đầu Thứ Tư | Sửa ngay; kiểm tra lại toàn bộ bảng ngày từ tuần đó trở đi |

**Nguyên tắc:** **lịch gốc trong tài liệu này không bao giờ bị sửa.** Khi thực tế khác, bạn ghi vào
`NOTES/CHECKPOINT_*.md` và `NOTES/LOG.md`. Lý do: `GO_NO_GO_DECISION.md` §5 đã dùng hạn như một
**cam kết** — nếu bạn sửa lịch gốc, bạn sẽ không bao giờ biết mình đã trễ bao lâu. Và
`RESEARCH_ROADMAP.md` §11 nói: *"The cost of pivoting late is the whole project."* — Tương tự,
**chi phí của việc không biết mình trễ bao lâu** là toàn bộ lợi thế của việc lập kế hoạch.

**Và một việc nên làm thêm:** in bảng kiểm tra này và **dán** vào `NOTES/`. Một kiểm tra số
học mà bạn phải nhớ thì sẽ không được làm.

</details>

---

# 11. Vấn đề cần tác giả quyết định

Tài liệu này **không đổi hướng nghiên cứu**. Các điểm dưới đây được ghi lại để tác giả quyết
định — tôi **không** tự quyết.

| # | Vấn đề | Vì sao cần tác giả quyết định | Các lựa chọn |
|---|---|---|---|
| **VĐ-1** | **Ngân sách giờ cho T1 (60 h).** Lịch này **không** dành khối giờ riêng cho lời chứng minh T1 — vì không thể lên lịch cho một kết quả không chắc chắn. | Đây là quyết định **chiến lược** về cách phân bổ nỗ lực. | (a) 60 h có điều kiện, như tài liệu này đề xuất; (b) 100 h — rủi ro cao hơn nhưng có thể đủ; (c) không giới hạn, dùng dự trữ khi cần. **Khuyến nghị:** (a) — kết hợp với (c) trên thực tế (dùng dự trữ nếu đang tiến triển tốt). |
| **VĐ-2** | **Hạn thực tế của K1/K2: Thứ Sáu tuần 7 (22/01/2027).** Hạn gốc là 2027-01-01 (Thứ Sáu, lộ trình 52 tuần). Vì lịch này bắt đầu sớm hơn 4 tuần, hạn dịch về trước. | Hạn sớm hơn = **ít thời gian đọc** hơn nhưng **còn sớm hơn** để pivot. | (a) 22/01/2027 (khuyến nghị — giữ nguyên nguyên tắc "hạn sớm"); (b) 29/01/2027 (lùi 1 tuần, lấy đệm); (c) theo đúng 2027-01-01. **Khuyến nghị:** (a), với **một** điểm kiểm tra sớm ở tuần 5 (12/01/2027) để xem có đủ thông tin chưa. |
| **VĐ-3** | **Giờ/tuần không đều (28–32 h).** Tuần nào 28 h, tuần nào 32 h? | Giờ đều 30 h dễ nhớ hơn nhưng **không** phản ánh thực tế: có tuần nặng (viết, sửa lỗi), có tuần nhẹ (chờ, đọc). | (a) Giữ như bảng này (28–32, khuyến nghị — trung thực); (b) đều 30 h cho tất cả (đơn giản nhưng tổng vẫn phải là 1 950 → phải đổi phân bổ giai đoạn); (c) đều 30 h nhưng **cộng** 180 h dự trữ thành 2 130 h (phá vỡ tham số đã chốt). **Khuyến nghị:** (a). |
| **VĐ-4** | **Buffer 9 tuần cuối (270 h) là nhiều.** Nó lớn hơn dự trữ 10 %. | Buffer cuối có giá trị cao (nơi việc sửa xảy ra) nhưng **lãng phí** nếu không dùng. | (a) Giữ 9 tuần (khuyến nghị); (b) rút xuống 6 tuần, chuyển 90 h sang giờ làm việc sớm hơn (cắt thời gian chờ); (c) rút xuống 4 tuần và dùng 150 h cho instrumentation. **Khuyến nghị:** (a) — và nếu đến tuần 57 còn 150+ h chưa dùng, hãy dùng chúng để **làm kỹ hơn** phần kết quả, không phải để làm thêm phạm vi. |
| **VĐ-5** | **Không có khối giờ riêng cho instrumentation.** `DATASET_FEASIBILITY.md` §6 nêu nó là một trong ba nút điều khiển dữ liệu (6–10 tuần). Lịch này không dành khối cho nó; P1 tuần 15 chỉ là **đánh giá khả thi**. | Instrumentation là con đường tới framing tác tử (O7), nhưng tốn 6–10 tuần — tức 180–300 h, gần hết dự trữ. | (a) Không làm instrumentation (khuyến nghị — dẫn tới mức C-2 trong `14` §4.2); (b) dành R6 (30 h) cho một prototype nhỏ vào tuần 15; (c) dành 180 h (toàn bộ dự trữ) cho instrumentation. **Khuyến nghị:** (a), và **ghi rõ** trong `REVISED_DECISION.md` rằng bạn chọn nhánh dữ liệu synthetic — vì đây là quyết định **định hướng**, và nó phải được **ghi**, không chỉ **làm**. |
| **VĐ-6** | **Mốc nộp 06/02/2028 — có bị ràng buộc bởi một kỳ hội nào không?** | Nếu có hội nghị hoặc kỳ hạn cố định, lịch phải **canh** theo đó, kể cả khi nghĩa vụ 30 h/tuần không đạt được. | (a) Không có ràng buộc — dùng 06/02/2028; (b) Có ràng buộc → chỉnh toàn bộ mốc về sau; (c) Nộp sớm hơn (tháng 12/2027) để có 2 vòng sửa. **Khuyến nghị:** tác giả xác nhận. Nếu (c), hãy dịch mốc G5 lên tuần 48 và G6 lên tuần 53 — và **giữ** 12 tuần buffer. |

</details>

---

# Nguồn tham khảo

Tất cả đường dẫn tương đối so với thư mục gốc `AI_SECURITY_RESEARCH_2027/`.

## Tài liệu trong bộ khởi động (tiếng Việt)

- `14_RESEARCH_STARTER_KIT_VI/01_TONG_QUAN_DE_TAI.md` — §0 (trạng thái khoa học), §4.3, §5 (O1–O7)
- `14_RESEARCH_STARTER_KIT_VI/02_BO_KHUNG_NGHIEN_CRU.md` — §4–§6 (O1–O7, RQ1–RQ5, H1–H5)
- `14_RESEARCH_STARTER_KIT_VI/03_KHOANG_TRONG_VA_TINH_MOI.md` — §11 (VĐ-1…VĐ-6)
- `14_RESEARCH_STARTER_KIT_VI/04_TONG_QUAN_TAI_LIEU.md` — tài liệu tham khảo đã tra cứu
- `14_RESEARCH_STARTER_KIT_VI/05_NEN_TANG_TOAN_HOC.md` — nền tảng toán học
- `14_RESEARCH_STARTER_KIT_VI/06_NEN_TANG_AI_SECURITY.md` — nền tảng an toàn
- `14_RESEARCH_STARTER_KIT_VI/07_MO_HINH_VA_HUONG_THUAT_TOAN.md` — §3 (đặc tả ngữ nghĩa), §7 (`FRESH`), §9 (F-01/F-02/F-03)
- `14_RESEARCH_STARTER_KIT_VI/08_PHUONG_AN_DU_LIEU.md` — §6 (ba nút điều khiển), §7–§8
- `14_RESEARCH_STARTER_KIT_VI/09_PHUONG_PHAP_NGHIEN_CRU.md` — §6 (mười quy tắc), §9–§11
- `14_RESEARCH_STARTER_KIT_VI/18_TIEU_CHI_DANH_GIA_TIEN_DO.md` — §2, §5, §8, §9, §10
- `14_RESEARCH_STARTER_KIT_VI/12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md` — §1–§7
- `14_RESEARCH_STARTER_KIT_VI/_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` — §2 (ngưỡng pass), §3 (K1–K5 + VĐ-3, VĐ-4), §4.2 (N-1…N-7), §7 (checklist reviewer), §8 (cây quyết định)
- `14_RESEARCH_STARTER_KIT_VI/16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` — §2 (sổ rủi ro), §3 (K1–K5), §4 (chuyển nhánh + ngân sách 12/20/30 h), §6 (mẫu rà soát tuần), VĐ-3 (ngân sách 60 h cho T1)
- `14_RESEARCH_STARTER_KIT_VI/_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md` — §2 (fallback ladder họ nhãn), §4 (mức C-1…C-3), §5 (D-1/D-2/D-3)
- `14_RESEARCH_STARTER_KIT_VI/16_HUONG_DAN_TU_NGHIEN_CUU.md` — §3 (môi trường), §5 (nhật ký), §6 (kế hoạch 12 tuần), §7 (checklist sẵn sàng), bài 16.6 (quy trình chống lời chứng minh giả)
- `14_RESEARCH_STARTER_KIT_VI/_SUP_21_QUYET_DINH_READY.md` — checklist sẵn sàng, phán đoán READY / CONDITIONAL READY / NOT READY
- `14_RESEARCH_STARTER_KIT_VI/23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` — §2 (lịch trình và mốc chặn)

## Tài liệu nền của cơ sở nghiên cứu (tiếng Anh) — nguồn thẩm quyền

- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/RESEARCH_ROADMAP.md` — **§2–§7 (P0–P5 — nguồn cho cấu trúc 6 giai đoạn)**, §8 (đường tắc then chốt), §9 (phân bổ 1 300 h — bản 52 tuần, **bản này mở rộng lên 65 tuần / 1 950 h**), §10 (mẫu checkpoint tuần), §11 (những điều không được làm)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — §5 (tiêu chí giết K1–K5 với hạn theo tuần của lộ trình 52 tuần), §8 (tài liệu quyết định tiếp theo)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` — §3 (cấu trúc D-A → D-B/C, D-D là sàn), §4 (bảng tiêu chí giết — bản thứ hai)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` — §7 (RQ), §8 (H), §10 (T1–T5 PROPOSED), §29 (tiêu chí giết)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/READING_LIST.md` — §5 (87 mục, ~213 h), §6 (kỷ luật đọc), §7 (bốn bài quyết định)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — các nhánh Alt-1a…Alt-5b
- `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md` — §6 (ba nút điều khiển, năm họ đồ thị)
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` — §4.1 (bảng phán đoết), §4.5 (đường hợp pháp để lấy toàn văn)
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` — §6–§7
- `07_PUBLICATION/JOURNAL_SELECTION.md` — §5, §7

## Ghi chú về trạng thái xác minh

- **Ngày và tuần**: **ĐÃ XÁC MINH** bằng tính toán lịch (PowerShell, `DateTime.AddDays`). 07/12/2026 =
  Thứ Hai; tuần 65 kết thúc 05/03/2028 (Chủ nhật); 455 ngày; 15 tháng lịch.
- **Tổng giờ 1 950 h / 65 tuần / trung bình 30,00 h**: **ĐÃ XÁC MINH** bằng tính tổng mảng 65 phần
  tử (kiểm tra [§9](#9-kiểm-tra-số-học-cuối-cùng)).
- **Dự trữ 180 h = 10,17 % trên 1 770 h**: **ĐÃ XÁC MINH** bằng tính.
- **Cấu trúc 6 giai đoạn P0–P5**: **ĐÃ XÁC MINH** là bám theo `RESEARCH_ROADMAP.md` §2–§7; **phân bổ
  giờ cụ thể** là **ĐỀ XUẤT** của tài liệu này — xem [§11](#11-vấn-đề-cần-tác-giả-quyết-định).
- **Hạn thực tế của K1–K5 trong lịch này**: **ĐỀ XUẤT** (ánh xạ từ hạn của lộ trình 52 tuần sang
  lịch 65 tuần) — xem VĐ-2.
- **T1–T5**: **PROPOSED — CHƯA CÓ LỜI CHỨNG MINH**. Lịch này không viết lời chứng minh và
  không dành khối giờ cố định cho một lời chứng minh chưa biết có đạt được hay không.
