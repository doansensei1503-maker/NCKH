# 12 — TIÊU CHÍ ĐÁNH GIÁ VÀ QUY TẮC QUYẾT ĐỊNH

> **Tài liệu tự học (teaching document)** cho tác giả của đề tài SARC / APEX.
>
> **SARC**: *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs*
> và thuật toán **APEX** (*Absence Proof EXactness* — tên làm việc tạm thời của chỉ mục đề xuất).
>
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật được ghi song ngữ ở lần xuất hiện đầu tiên.
> Tên bài báo, tên tác giả, DOI, công thức, tên biến và mã định danh giữ nguyên tiếng Anh.
>
> **Đối tượng:** biết Python cơ bản, yếu toán học, chưa có kinh nghiệm nghiên cứu.

---

## 0. Ba điều tài liệu này làm — và một điều nó **không** làm

Tài liệu này trả lời ba câu hỏi:

1. **Khi nào tôi được coi là đã xong?** → Tiêu chí READY / CONDITIONAL READY / NOT READY, và
   ngưỡng pass khách quan cho từng RQ.
2. **Khi nào tôi phải dừng lại?** → Năm tiêu chí giết K1–K5, trích nguyên văn từ
   `GO_NO_GO_DECISION.md` §5.
3. **Nếu kết quả là âm, tôi báo cáo thế nào?** → Giao thức kết quả âm (theo "negative result
   protocol").

**Điều nó KHÔNG làm:** tài liệu này **không** viết lời chứng minh cho bất kỳ định lý nào, và
**không** phát minh thêm ngưỡng mà không gắn được với một phép đo.

> **Trạng thái các định lý:** **T1** (soundness), **T2** (đặc trưng không gian), **T3** (cận
> dưới), **T4** (chi phí khấu hao), **T5** (tính cực đại của ngữ nghĩa ba giá trị) đều là
> **PROPOSED — CHƯA CÓ LỜI CHỨNG MINH NÀO TỒN TẠI**. Bất kỳ tiêu chí nào ở đây mà đòi hỏi
> "T1 đã chứng minh" là một tiêu chí mà bạn **chắc chắn sẽ không đạt** trong ngắn hạn — hãy
> đọc [§3.3](#33-ngưỡng-có-hai-bản-và-vì-sao) trước khi dùng chúng.

---

## Mục lục (Table of Contents)

- ](#0-ba-điều-tài-liệu-này-làm-và-một-điều-nó-không-làm)
- ](#1-ba-mức-phán-đoán-ready-conditional-ready-not-ready)
  - [1.1. Định nghĩa ba mức](#11-định-nghĩa-ba-mức)
  - [1.2. Điều kiện đi kèm của CONDITIONAL READY](#12-điều-kiện-đi-kèm-của-conditional-ready)
- ](#2-ngưỡng-pass-theo-từng-rq-khách-quan-và-kiểm-tra-được)
  - ](#21-rq1-ngữ-nghĩa-nào-cho-phép-chứng-nhận-âm-tính)
  - ](#22-rq2-chỉ-mục-đó-phải-lớn-cỡ-nào)
  - ](#23-rq3-bảo-trì-với-chi-phí-khấu-hao-dưới-chỉ-chèn)
  - ](#24-rq4-tỉ-lệ-chứng-nhận-vắng-mặt-và-tổng-chi-phí)
  - ](#25-rq5-soundness-có-sống-sót-qua-tích-sản-nhãn-không)
  - [2.6. Bảng tổng hợp ngưỡng](#26-bảng-tổng-hợp-ngưỡng)
- ](#3-tiêu-chí-giết-k1k5-trích-nguyên-văn)
  - [3.1. Văn bản gốc](#31-văn-bản-gốc)
  - ](#32-phân-rã-thành-điều-kiện-kích-hoạt-phép-đo-quy-tắc-quyết-định)
  - [3.3. Ngưỡng có hai bản, và vì sao](#33-ngưỡng-có-hai-bản-và-vì-sao)
- [4. Giao thức kết quả âm](#4-giao-thức-kết-quả-âm)
  - ](#41-ba-loại-kết-quả-âm-và-chỉ-một-loại-là-kết-quả-âm-thật)
  - [4.2. Kết quả âm hợp lệ cho RQ5](#42-kết-quả-âm-hợp-lệ-cho-rq5)
  - [4.3. Bốn lỗi phổ biến khi báo cáo kết quả âm](#43-bốn-lỗi-phổ-biến-khi-báo-cáo-kết-quả-âm)
  - [4.4. Mẫu đoạn báo cáo kết quả âm](#44-mẫu-đoạn-báo-cáo-kết-quả-âm)
- [5. Bốn mức độ của một tuyên bố](#5-bốn-mức-độ-của-một-tuyên-bố)
- ](#6-ma-trận-truy-vết-tuyên-bố-bằng-chứng)
- [7. Checklist dành cho reviewer](#7-checklist-dành-cho-reviewer)
- [8. Cây quyết định cho tác giả theo từng nhánh](#8-cây-quyết-định-cho-tác-giả-theo-từng-nhánh)
  - ](#81-d-a-sarcapex-đầy-đủ)
  - ](#82-d-b-chỉ-đồ-thị)
  - ](#83-d-c-đặc-trưng-hóa-kết-quả-âm)
  - ](#84-d-d-harness-semantics-generator)
- [9. Bài tập (8 bài, kèm đáp án)](#9-bài-tập-8-bài-kèm-đáp-án)
- [10. Vấn đề cần tác giả quyết định](#10-vấn-đề-cần-tác-giả-quyết-định)
- [Nguồn tham khảo](#nguồn-tham-khảo)

---

# 1. Ba mức phán đoán: READY / CONDITIONAL READY / NOT READY

## 1.1. Định nghĩa ba mức

| Mức | Nghĩa là gì | Hành động tiếp theo |
|---|---|---|
| **READY** | Tất cả tiêu chí bắt buộc ở ](#12-tiêu-chí-đánh-giá-và-quy-tắc-quyết-định) đều đạt, **và** không có tiêu chí giết nào kích hoạt, **và** không có mục nào ở trạng thái BLOCKED | Nộp bài |
| **CONDITIONAL READY** | Các tiêu chí cốt lõi đạt, nhưng còn **một hoặc nhiều** mục chưa đạt mà **không** làm mất điểm bản chất của đóng góp | Nộp bài **với các điều kiện nêu ở [§1.2](#12-điều-kiện-đi-kèm-của-conditional-ready)**, ghi rõ trong bài báo |
| **NOT READY** | Một tiêu chí giết đã kích hoạt, **hoặc** một mục BLOCKED ảnh hưởng đến đóng góp cốt lõi, **hoặc** chưa trả lời RQ nào | **Dừng.** Pivot theo [§8](#8-cây-quyết-định-cho-tác-giả-theo-từng-nhánh) |

**Lưu ý về nguồn của ba mức này:** ba nhãn READY / CONDITIONAL READY / NOT READY được lấy từ
`GO_NO_GO_DECISION.md`, vốn đã dùng **CONDITIONAL GO** cho chính dự án này (ngày 2026-12-04).
Mức **CONDITIONAL READY** có nghĩa là **"có điều kiện"**, và **điều kiện phải được viết ra** —
nếu không viết, nó không phải CONDITIONAL READY, nó là một cụm từ trống.

## 1.2. Điều kiện đi kèm của CONDITIONAL READY

Mỗi điều kiện phải có **năm trường**. Một điều kiện không có đủ năm trường là một **ý tưởng**,
không phải một điều kiện.

| Trường | Ví dụ |
|---|---|
| **Nội dung** | "T1 vẫn chưa có lời chứng minh" |
| **Hệ quả cụ thể** | "Bài báo không được dùng từ 'chứng minh'; tuyên bố soundness phải được diễn đạt là điều kiện thiết kế + kiểm chứng thực nghiệm" |
| **Việc phải làm** | "Viết lại §3.2 theo `NOVELTY_VERIFICATION_REPORT.md` §6; thay '(proved)' bằng '(proposed)'" |
| **Hạn** | "Trước khi nộp" (tương đối so với mốc nộp) hoặc một ngày |
| **Người chịu trách nhiệm** | Tác giả (một người) |

**Mẫu điều kiện:**

```text
ĐIỀU KIỆN CR-1
  Nội dung:        T1 (soundness) chưa có lời chứng minh.
  Hệ quả cụ thể:   Không được viết "chúng tôi chứng minh" ở bất kỳ đâu.
                    Mọi tuyên bố soundness phải là: "thiết kế thỏa điều kiện soundness
                    (Định nghĩa X) và đã kiểm chứng thực nghiệm trên N bản thể hiện".
  Việc phải làm:   Rà soát toàn bộ bản thảo; sửa mọi cụm "(proved)".
  Hạn:             Trước mốc nộp.
  Người chịu trách nhiệm: Tác giả.
```

**Vì sao phải nghiêm ngặt về hình thức:** một điều kiện không có "việc phải làm" và "hạn" sẽ
**không bao giờ** được thực hiện. Và một điều kiện không có "hệ quả cụ thể" sẽ không thay đổi
được gì trong bài báo — nó chỉ là một ghi chú.

---

# 2. Ngưỡng pass theo từng RQ — khách quan và kiểm tra được

**Nguyên tắc:** mỗi ngưỡng phải trả lời được ba câu hỏi: (i) **kiểm tra được bằng gì?**,
(ii) **ai kiểm tra?** (iii) **có thể kiểm tra lại độc lập không?** — câu (iii) chỉ trả lời "có"
khi câu trả lời nằm trong artefact.

## 2.1. RQ1 — Ngữ nghĩa nào cho phép chứng nhận âm tính?

**Phát biểu RQ1 (nguyên văn):** *"Ngữ nghĩa nào cho phép một chỉ mục **chứng nhận âm tính** mà
vẫn **một phần** dưới ràng buộc nhãn?"*

| # | Ngưỡng (objective) | Kiểm tra bằng gì | Artefact? |
|---|---|---|---|
| **RQ1.1** | Cả **4** họ chính sách (`Singletons`, `Conjunctive`, `Monotone`, `Regular`) đã có **đặc tả văn bản**: định nghĩa ngữ nghĩa, hàm thỏa mãn, hàm `project` | `PAPER/semantics.md` | Có |
| **RQ1.2** | `FRESH(s, P)` đã có **định nghĩa chính thức** và **chi phí đã được tuyên bố** | `PAPER/semantics.md` §FRESH | Có |
| **RQ1.3** | Với **mỗi** họ: ≥ **10⁵** bản thể hiện harness **riêng biệt**, không âm tính giả | Log harness, tách theo họ | Có |
| **RQ1.4** | Ma trận 4 họ × 4 trục đã điền, **mỗi ô** có một nguồn: định lý / phép đo / "chưa biết" | Bảng trong `semantics.md` | Có |
| **RQ1.5** | Không họ nào nào bị **bỏ qua** vì "không thuận tiện" | Bảng có đủ 4 hàng | Có |

**Điều kiện PASS:** RQ1.1 ∧ RQ1.2 ∧ RQ1.3 ∧ RQ1.4 ∧ RQ1.5.

**Điều kiện FAIL:** thiếu bất kỳ ô nào trong ma trận, **hoặc** chưa đạt số bản thể hiện, **hoặc**
`FRESH` chưa có định nghĩa.

**Điều kiện PARTIAL (chỉ dẫn tới CONDITIONAL READY):** đạt RQ1.1–RQ1.2 và RQ1.4–RQ1.5, nhưng
chưa đạt RQ1.3 (số bản thể hiện chưa đủ). Hệ quả cụ thể: bài báo phải ghi rõ số bản thể hiện
thực tế và **không** được tuyên bố "soundness đã kiểm chứng".

> **Về T1:** RQ1 **không** đòi hỏi T1. RQ1 được trả lời bằng **đặc tả + kiểm chứng thực nghiệm**.
> Viết "T1 chứng minh rằng…" là **sai** — xem VĐ-1 của `09_PHUONG_PHAP_NGHIEN_CRU.md`.

## 2.2. RQ2 — Chỉ mục đó phải lớn cỡ nào?

**Phát biểu RQ2 (nguyên văn):** *"Chỉ mục đó **phải lớm cỡ nào**? (cận dưới không gian)"*
*(lỗi chính tả có sẵn trong nguồn — xem `18_TIEU_CHI_DANH_GIA_TIEN_DO.md` VĐ-1)*

| # | Ngưỡng | Kiểm tra bằng gì | Artefact? |
|---|---|---|---|
| **RQ2.1** | Kích thước chỉ mục đo bằng **byte** trên ≥ **25** cấu hình (≥ 5 cấu hình × 5 họ đồ thị) | Bảng byte + byte/đỉnh | Có |
| **RQ2.2** | Mỗi cấu hình có ≥ **5** bản thể hiện; đã báo cáo **phương sai** (trung vị + p25/p75 + CI bootstrap) | Strip plot / bảng phụ lục | Có |
| **RQ2.3** | Đường biên Pareto không gian–thời gian đã vẽ | Hình | Có |
| **RQ2.4** | Cột so sánh DLCR (**byte**) đã có | Bảng | Có |
| **RQ2.5** | **T2 đã được phát biểu** — dù chưa chứng minh | `PAPER/theory.md` | Có |

**Điều kiện PASS:** RQ2.1 ∧ RQ2.2 ∧ RQ2.3 ∧ RQ2.4 ∧ RQ2.5.

**Điều kiện FAIL:** thiếu RQ2.1 hoặc RQ2.2 — vì đó là **nền** của mọi tuyên bố về không gian.

**Điều kiện PARTIAL:** đạt RQ2.1–RQ2.4 nhưng **T2 chưa chứng minh**. Hệ quả cụ thể: tuyên bố
về không gian phải được diễn đạt là **kết quả đo**, không phải **đặc trưng lý thuyết**.

**Điều kiện riêng — câu KHÔNG được viết:** *"chỉ mục của chúng tôi có không gian dưới bậc
hai"*. Đây là một tuyên bố về **hành vi nhân với kích thước**, và nó đòi T2. Nếu T2 chưa có,
bạn chỉ có thể viết: *"kích thước đo được là X byte/đỉnh ở cấu hình Y"*.

## 2.3. RQ3 — Bảo trì với chi phí khấu hao dưới chỉ-chèn?

**Phát biểu RQ3 (nguyên văn):** *"Có thể bảo trì nó với chi phí **khấu hao** dưới chỉ-chèn
không, và với chi phí mỗi lần chèn bao nhiêu?"*

| # | Ngưỡng | Kiểm tra bằng gì | Artefact? |
|---|---|---|---|
| **RQ3.1** | Chi phí chèn đo theo thời gian trên **cả hai** chế độ chèn: tôpông **và** đối địch | Hai đường cong | Có |
| **RQ3.2** | Chi phí **xây dựng** đo **riêng** (không gộp vào chi phí chèn) | Cột riêng | Có |
| **RQ3.3** | Độ trễ chèn báo cáo **p50/p95/p99** | Bảng phân vị | Có |
| **RQ3.4** | Tổng chi phí bảo trì đã được **tích phân** trên chuỗi chèn và so sánh với chi phí cập nhật của DLCR và SEA 2025 | Bảng | Có |
| **RQ3.5** | **T4 đã được phát biểu** — dù chưa chứng minh | `PAPER/theory.md` | Có |

**Điều kiện PASS:** RQ3.1 ∧ RQ3.2 ∧ RQ3.3 ∧ RQ3.4 ∧ RQ3.5.

**Điều kiện FAIL:** thiếu RQ3.1 (chỉ đo tôpông) — vì toàn bộ vấn đề về tính tươi là về thứ
tự chèn.

**Điều kiện PARTIAL:** đạt RQ3.1–RQ3.4 nhưng T4 chưa chứng minh. Hệ quả: tuyên bố về khấu
hao phải là **quan sát**, không phải **định lý**.

**Điều kiện riêng — kết quả bất lợi vẫn là PASS:** nếu chi phí chèn **bùng nổ** dưới chế độ
đối địch, đó là một **phát hiện** và RQ3 vẫn PASS — miễn là nó **được báo cáo**. Điều kiện
FAIL chỉ xảy ra khi bạn **không báo cáo**.

## 2.4. RQ4 — Tỉ lệ chứng nhận vắng mặt và tổng chi phí

**Phát biểu RQ4 (nguyên văn):** *"Tỉ lệ chứng nhận vắng mặt đạt được trong thực tế là bao
nhiêu, và so với duyệt brute-force thì tổng chi phí ra sao?"*

| # | Ngưỡng | Kiểm tra bằng gì | Artefact? |
|---|---|---|---|
| **RQ4.1** | **`Soundness rate` = 1,0** trên **tất cả** cấu hình | Báo cáo harness | Có |
| **RQ4.2** | Bộ metric đầy đủ đã đo cho **mọi** baseline theo `18_TIEU_CHI_DANH_GIA_TIEN_DO.md` §5.1 — **không có ô trống** | Bảng | Có |
| **RQ4.3** | **`UNKNOWN rate`** đã báo cáo cùng CAR | Bảng | Có |
| **RQ4.4** | Điểm **hòa vốn** đã xác định và **công bố** | Hình / đường biên | Có |
| **RQ4.5** | Bốn baseline không hỗ trợ nhãn đã được xử lý theo `10` §5.3 (có chú thích hoặc bảng riêng) | Chú thích bảng | Có |
| **RQ4.6** | Thống kê đã áp dụng: CI bootstrap cho mọi trung bình; nêu rõ có dùng kiểm định hay không và vì sao | Phần thống kê | Có |
| **RQ4.7** | Dữ liệu thô theo từng bản thể hiện đã có trong artefact | Strip plot / phụ lục | Có |
| **RQ4.8** | Máy đo, phiên bản Python, cấu hình đã ghi | §"thiết lập thực nghiệm" | Có |

**Điều kiện PASS:** RQ4.1 ∧ RQ4.2 ∧ RQ4.3 ∧ RQ4.4 ∧ RQ4.5 ∧ RQ4.6 ∧ RQ4.7 ∧ RQ4.8.

**Điều kiện FAIL tuyệt đối:** **RQ4.1 thất bại**. Nếu `Soundness rate` < 1,0 ở bất kỳ đâu,
mọi con số còn lại trong bảng RQ4 **không có nghĩa** và RQ4 **chưa được trả lời**. Đây không
phải một "PARTIAL" — đây là một **FAIL**, và nó kích hoạt K3.

**Điều kiện riêng — kết quả bất lợi vẫn là PASS:** nếu APEX **thua** DLCR ở một số cấu
hình, RQ4 vẫn PASS — miễn là điều đó **được báo cáo** và điểm hòa vốn được công bố.

## 2.5. RQ5 — Soundness có sống sót qua tích sản nhãn không?

**Phát biểu RQ5 (nguyên văn):** *"**Thuộc tính soundness có sống sót qua tích sản nhãn
không?** — tức tính chất "tập khả đạt nhỏ" khiến BFL khả thi có còn giữ được khi tập khả đạt
trở thành *một họ* chỉ mục theo tập nhãn không?"*

| # | Ngưỡng | Kiểm tra bằng gì | Artefact? |
|---|---|---|---|
| **RQ5.1** | Kích thước antichain đo trên **5 họ đồ thị** | Bảng | Có |
| **RQ5.2** | Quét theo dải \(\sigma\) (kích thước bảng chữ cái nhãn), ít nhất **4 giá trị** | Đường cong | Có |
| **RQ5.3** | Đo trên **cả hai** chế độ gán nhãn: **i.i.d.** và **tương quan** | Hai bộ đường cong | Có |
| **RQ5.4** | Đo trên **cả hai** chế độ chèn: tôpông và đối địch | Hai bộ đường cong | Có |
| **RQ5.5** | **Chỉ số fidelity** đã đo — hoặc nếu không có đồ thị tác tử thật, đã ghi rõ **đe dọa độ tin cậy** | Bảng fidelity hoặc đoạn tuyên bố đe dọa | Có |
| **RQ5.6** | Kết luận đã viết theo **đúng một** trong ba mẫu tại `10` §8.5.1 | `PAPER/evaluation.md` | Không (nằm trong bài) |

**Điều kiện PASS:** RQ5.1 ∧ RQ5.2 ∧ RQ5.3 ∧ RQ5.4 ∧ RQ5.5 ∧ RQ5.6.

**Điều kiện FAIL:** thiếu RQ5.3 (chỉ đo nhãn i.i.d.) — vì khi đó một kết luận âm **không
có thông tin** (xem `08_PHUONG_AN_DU_LIEU.md` §7.3). Thiếu RQ5.3 là **FAIL**, không phải
PARTIAL, vì nó làm **mất** khả năng trả lời câu hỏi.

**Điều kiện PARTIAL:** kết quả **phụ thuộc** họ đồ thị hoặc chế độ gán nhãn → kết luận phải
theo mẫu thứ ba ("phụ thuộc"), và đây là kết quả **hợp lệ**, không phải thất bại.

**Điều kiện riêng — kết quả âm vẫn là PASS:** nếu antichain siêu bậc hai một cách nhất quán
trên **cả 5 họ** và **cả 2 chế độ gán nhãn**, thì RQ5 **PASS** với kết luận D-C (chế độ
sound-partial rỗng). Đó là một **kết quả có thể xuất bản độc lập**.

## 2.6. Bảng tổng hợp ngưỡng

| RQ | Số ngưỡng | Ngưỡng "cứng" (FAIL nếu thiếu) | Có thể PARTIAL? |
|---|---|---|---|
| **RQ1** | 5 | RQ1.1, RQ1.2 (định nghĩa `FRESH`) | Có (RQ1.3 — số bản thể hiện) |
| **RQ2** | 5 | RQ2.1, RQ2.2 (đo byte + phương sai) | Có (RQ2.5 — T2) |
| **RQ3** | 5 | RQ3.1 (cả hai chế độ chèn) | Có (RQ3.5 — T4) |
| **RQ4** | 8 | **RQ4.1** (`Soundness rate` = 1,0), RQ4.2 (bộ metric đầy đủ) | Không — hoặc PASS hoặc FAIL |
| **RQ5** | 6 | RQ5.3 (cả hai chế độ gán nhãn), RQ5.6 (kết luận đúng mẫu) | Có (kết quả phụ thuộc) |

**Quy tắc tổng hợp:**

- **Tất cả** RQ đều **bắt buộc** phải PASS hoặc PARTIAL-hợp-lệ. RQ nào FAIL → **NOT READY**.
- **Ít nhất một** RQ phải ở mức **PASS đầy đủ** để có **một** đóng góp kiến tạo. Nếu tất cả
  đều PARTIAL vì lý thuyết chưa có → xem ](#83-d-c-đặc-trưng-hóa-kết-quả-âm).
- **Không RQ nào** được báo cáo là "đã trả lời" nếu chưa đạt ngưỡng.

---

# 3. Tiêu chí giết K1–K5 — trích nguyên văn

## 3.1. Văn bản gốc

Nguồn: `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` §5
*"Dated kill criteria"* (quyết định ngày 2026-12-04). **Trích nguyên văn, không diễn giải.**

> ### K1 — Prior-art collision (by **end of Week 4**, i.e. 2027-01-01)
>
> **Check:** Read, in full, the three decisive papers:
> - Chen & Singh, *ACM TODS* 2021 (doi `10.1145/3459997` region — verify exact
>   DOI from the corpus) — target: does it characterise the sound-partial regime?
> - Pang et al., *ICDE* 2023 (IFCA) — target: does it support partial variants?
> - Zou et al., TTP, *VLDB* 2025 — target: does it already give certified
>   absence for agents?
>
> **Fire if:** any of the three provides a *sound-negative, partial, dynamic,
> label-constrained* mechanism, or certified agent-level absence.
>
> **Pivot:** D-B (pure graph algorithms — the theory survives as characterisation
> work) or D-C (characterisation of the sound-partial regime, including negative
> results).

> ### K2 — Security-framing redundancy (by **end of Week 4**)
>
> **Fire if:** TTP, Fides, PACE, or another paper in the 900-paper corpus already
> provides certified absence / sound non-leakage for AI-agent flows across
> sessions, at a comparable level of rigour.
>
> **Pivot:** D-B or D-C, with the agent framing deferred to a second paper that
> applies the graph contribution.

> ### K3 — Theoretical infeasibility (by **end of Week 12**, i.e. 2027-03-19)
>
> **Check:** Attempt the soundness proof (T1) and get a *complete* first draft of
> the space characterisation (T2) plus a serious attempt at the lower bound (T3).
>
> **Fire if:** after 12 weeks, the soundness argument cannot even be made
> rigorous, or the lower-bound attempt reveals that the sound-partial regime is
> trivially empty or trivially equivalent to a complete index.
>
> **Pivot:** D-C (pure characterisation, which needs fewer heavy proofs and
> admits negative results as contributions) or D-D (the certification harness and
> tooling — the *unconditional* contribution).

> ### K4 — Label-product emptiness (by **end of Week 12**)
>
> **Check:** Measure the antichain sizes on labelled DAGs. Does the
> label-set lattice stay small?
>
> **Fire if:** measured antichain sizes are super-quadratic in practice — i.e.
> the label product destroys A3.
>
> **Pivot:** D-C, and re-frame the contribution as *"the sound-partial regime is
> empty under label constraints"* — a publishable characterisation/negative
> result, and an honest one.

> ### K5 — Dataset blocker (by **end of Week 10**, i.e. 2027-03-05)
>
> **Check:** Commit to and deliver the synthetic labelled-DAG generator with
> published ground truth (2–3 weeks) **and** make a good-faith attempt at the
> instrumentation route (6–10 weeks).
>
> **Fire if:** by Week 10 neither a working synthetic pipeline nor a credible
> instrumentation prototype exists.
>
> **Pivot:** D-D (harness + generator + specification as the contribution),
> because the synthetic generator *is* the dataset contribution in that branch.

## 3.2. Phân rã thành: điều kiện kích hoạt — phép đo — quy tắc quyết định

Để tiêu chí giết **thực thi được**, mỗi tiêu chí cần ba phần: **điều kiện kích hoạt** (khi
nào), **phép đo** (bằng cái gì), và **quy tắc quyết định** (rồi làm gì).

| # | Điều kiện kích hoạt (Fire if) | Phép đo | Quy tắc quyết định | Hạn (theo nguồn) |
|---|---|---|---|---|
| **K1** | Bất kỳ bài nào trong ba bài quyết định cung cấp cơ chế **âm đúng đắn + một phần + động + ràng buộc nhãn**, hoặc **chứng nhận vắng mặt cấp tác tử** | Đọc **toàn văn** ba bài; điền bảng 5 hàng × 9 cột của `DECISIVE_PAPERS_REPORT.md` §4.1 cho từng bài; trả lời **bằng văn bản** mục tiêu từng bài | Nếu **có** → pivot **D-B hoặc D-C**. Nếu **không** → K1 không kích hoạt; tiếp tục D-A | **Cuối Tuần 4** (nguồn: 2027-01-01) |
| **K2** | TTP, Fides, PACE, hoặc bài khác trong kho 900 bài **đã** cung cấp chứng nhận vắng mặt / sound non-leakage cho luồng tác tử **qua nhiều phiên**, ở mức độ kỹ thuật tương đương | Cùng bảng 5 hàng × 9 cột; **thêm** một hàng đánh giá "sound non-leakage qua phiên" cho mỗi bài | Nếu **có** → pivot **D-B hoặc D-C**, framing tác tử hoãn sang bài thứ hai. Nếu **không** → framing bảo mật sống sót; tiếp tục D-A | **Cuối Tuần 4** |
| **K3** | Sau 12 tuần, lập luận soundness **không thể** làm nghiêm ngặt được, HOẶC nỗ lực tìm cận dưới cho thấy chế độ sound-partial **rỗng một cách tầm thường** hoặc **tương đương một chỉ mục đầy đủ** | Bản nháp **hoàn chỉnh** của lời chứng minh T1 + bản nháp T2 + nỗ lực nghiêm túc cho T3; **đánh giá bởi một người đọc khác** nếu có thể | Nếu **có** → pivot **D-C** hoặc **D-D**. Nếu **không** → tiếp tục D-A | **Cuối Tuần 12** (nguồn: 2027-03-19) |
| **K4** | Kích thước antichain đo được **siêu bậc hai trong thực tế** — tức tích số nhãn phá hủy A3 | Đo kích thước antichain trên DAG có nhãn, trên ≥ 5 họ đồ thị × dải \(\sigma\) × cả hai chế độ gán nhãn | Nếu **có** → pivot **D-C**, định khung lại đóng góp là *"chế độ sound-partial rỗng dưới ràng buộc nhãn"*. Nếu **không** → H1 còn sống | **Cuối Tuần 12** |
| **K5** | Đến Tuần 10, **không** có cả pipeline tổng hợp chạy được **lẫn** prototype instrumentation đáng tin | Kiểm tra artefact: (i) bộ sinh DAG có nhãn chạy được với ground truth công bố, (ii) prototype instrumentation thu thập được DAG nhân quả có nhãn từ một phiên tác tử thật | Nếu **có** → pivot **D-D** (bộ sinh tổng hợp *là* đóng góp dữ liệu của nhánh đó). Nếu **không** → tiếp tục D-A | **Cuối Tuần 10** (nguồn: 2027-03-05) |

**Bốn điều cần nói thẳng về bảng này:**

1. **K1 và K2 cùng hạn.** Cả hai đều là Tuần 4. Nghĩa là chúng được quyết định **cùng một
   lúc**, bằng **cùng một** hoạt động đọc. Không phải đọc K1 rồi mới đọc K2.

2. **K1 nói "đọc ba bài quyết định", nhưng `RECOMMENDED_DIRECTION.md` §3 nói bốn bài** (thêm
   M2HL). Đây là **khác biệt giữa hai tài liệu gốc**. Khuyến nghị của tôi: đọc **bốn** —
   chi phí thêm ~3 giờ, và M2HL là bài mà khảo sát CSUR §5.1 xem là "người hàng xóm gần nhất".
   Xem VĐ-2.

3. **Thân phận bài báo trong bản trích nguyên văn có điểm cần lưu ý.** `GO_NO_GO_DECISION.md`
   §5 K1 ghi *"Chen & Singh, ACM TODS 2021 (doi `10.1145/3459997` region — verify exact DOI
   from the corpus)"* và *"Zou et al., TTP, VLDB 2025"*. Các tài liệu đã xác minh sau đó cho
   thấy: DOI đúng của Chen & Singh là **`10.1145/3451159`** (`04_TONG_QUAN_TAI_LIEU.md` §6.5
   dòng 10; `22_DANH_MUC_TAI_LIEU_THAM_KHAO.md`), và TTP là **Andre Byrd (tác giả duy nhất)**,
   **Zenodo preprint 2026**, DOI `10.5281/zenodo.20786402` / `10.5281/zenodo.20793383` /
   `10.5281/zenodo.20838847` — không phải "Zou et al., VLDB 2025".
   → **Đây là ví dụ điển hình của việc phải dùng nguồn đã hiệu chỉnh.** Hãy trích nguyên văn
   tiêu chí giết nhưng dùng **thân phận đã xác minh** khi thực thi. Xem VĐ-3.

4. **K3 có tiêu chí "hoặc" rộng.** "Không thể làm nghiêm ngặt **hoặc** chế độ rỗng tầm thường /
   tương đương chỉ mục đầy đủ" — nghĩa là có **hai** con đường kích hoạt. Đừng chờ con đường
   thứ hai để bắt đầu pivot.

## 3.3. Ngưỡng có hai bản, và vì sao

`GO_NO_GO_DECISION.md` §5 và `RECOMMENDED_DIRECTION.md` §4 đưa ra **hai bản** của K1–K5, và chúng
**khác nhau**. Đây là một điểm mà người mới rất dễ bỏ sót, và nó đã được ghi nhận trong
`09_PHUONG_PHAP_NGHIEN_CRU.md` VĐ-11.

| Tiêu chí | `GO_NO_GO_DECISION.md` §5 | `RECOMMENDED_DIRECTION.md` §4 | Ghi chú |
|---|---|---|---|
| **K1** | Cuối Tuần 4 (2027-01-01) | Cuối Tuần 4 | **Hạn khớp**; nội dung tương đương |
| **K2** | Cuối Tuần 4 | Cuối Tuần 4 | **Hạn khớp** |
| **K3** | Cuối Tuần 12 (2027-03-19) | **Cuối Tuần 16** | ⚠️ **Khác hạn** |
| **K4** | Cuối Tuần 12 | **Cuối Tuần 26** | ⚠️ **Khác hạn** |
| **K5** | Cuối Tuần 10 (2027-03-05) | **Cuối Tuần 34** | ⚠️ **Khác hạn** |

**Nguyên tắc giải quyết (theo khuyến nghị đã có sẵn trong VĐ-11 của `09`):**

1. **Giữ hạn sớm của `GO_NO_GO_DECISION.md`** (Tuần 4 / 10 / 12) vì đó là **quyết định đã ký**
   ngày 2026-12-04, và nó **ràng buộc** bạn. Hạn muộn trong `RECOMMENDED_DIRECTION.md` là
   **phiên bản mềm hơn**, được viết để cho người đọc có thể điều chỉnh.
2. **Ghi rõ** trong tài liệu quyết định tiếp theo (`REVISED_DECISION.md`) rằng bạn đang dùng
   hạn nào và **vì sao**.
3. **Phân biệt K3 và K4 theo bản chất:** K4 dựa trên **ĐO** (kích thước antichain) nên có thể
   làm sớm; K3 dựa trên **CHỨNG MINH** nên cần lâu hơn. Đây là lý do khuyến nghị giữ Tuần 12
   cho K4 và Tuần 26 cho K3 — nhưng **kèm** hạn Tuần 12 cho K3 như một **điểm kiểm tra sớm**
   (smoke test), không phải điểm quyết định.

**Cách vận hành trên lịch 15 tháng của `10_KE_HOACH_15_THANG.md`:** lịch đó bắt đầu 07/12/2026
và chạy 65 tuần, nên **Tuần 4 của lộ trình 52 tuần** (từ 2027-01-04) rơi vào **Tuần 5–6**
của lịch 15 tháng. Bảng ở ](#23-rq3-bảo-trì-với-chi-phí-khấu-hao-dưới-chỉ-chèn)
dùng **số tuần theo lộ trình gốc** để khớp với nguồn; `10_KE_HOACH_15_THANG.md` ánh xạ sang
ngày thực tế.

---

# 4. Giao thức kết quả âm

## 4.1. Ba loại kết quả âm — và chỉ một loại là "kết quả âm thật"

| Loại | Định nghĩa | Ví dụ | Có thể xuất bản độc lập? |
|---|---|---|---|
| **Â-1: Kết quả âm thật** | Một **khẳng định định lý** về việc một thứ **không** tồn tại, được **chứng minh** | "Không tồn tại chỉ mục sound-partial dưới bậc hai trên họ đồ thị \(\mathcal{F}\)" | ✅ **Có** — đây là H3 |
| **Â-2: Kết quả âm thực nghiệm** | Một **phép đo** cho thấy hiện tượng không xảy ra trên phạm vi đã khảo sát, với **điều kiện đầy đủ** | "Kích thước antichain vượt bậc hai trên cả 5 họ đồ thị, cả hai chế độ gán nhãn" | ✅ **Có** — nếu phạm vi đủ rộng và điều kiện được nêu |
| **Â-3: Kết quả âm vụng vặt** | Một thứ **đơn giản không đạt** một ngưỡng tuỳ ý | "Chỉ mục không đạt 95 % CAR" | ❌ **Không** — đây là thất bại của một lựa chọn thiết kế, không phải kết quả khoa học |

**Đây là ranh giới quan trọng nhất của tài liệu này.** Rất nhiều bài báo rơi vào Â-3 và gọi
nó là "kết quả âm". Một kết quả Â-3 **không** có giá trị xuất bản và, tệ hơn, nó **tiêu tốn**
điểm uy tín của bạn — reviewer sẽ nghĩ "ông ấy gọi cái này là kết quả âm thì những gì khác
ông ấy gọi là kết quả?".

**Cách kiểm tra một kết quả âm có phải thật hay không — ba câu hỏi:**

1. **Nó có phát biểu về một lớp đối tượng không?** (một họ đồ thị, một ngôn ngữ nhãn, một mô
   hình đồ thị) — nếu không, nó là Â-3.
2. **Điều kiện đầy đủ có được nêu không?** — nếu không, người đọc không biết kết quả áp dụng
   cho cái gì.
3. **Nó có làm thay đổi điều gì không?** — nếu nó không đổi được một quyết định (làm thế nào
   thiết kế, có nên tiếp tục, có nên pivot), nó không phải kết quả.

## 4.2. Kết quả âm hợp lệ cho RQ5

Theo `02_BO_KHUNG_NGHIEN_CRU.md` §5.1: nếu RQ5 trả lời "không", đóng góp kiến tạo của đề tài
**rỗng**, và chỉ còn lại kết quả **đặc trưng hóa** (nhánh D-C). Và giả thuyết **H3** được giữ
lại như "một kết quả âm có thể công bố độc lập".

**Kết quả âm hợp lệ cho RQ5 phải thỏa TẤT CẢ các điều kiện sau:**

| # | Điều kiện | Vì sao |
|---|---|---|
| **N-1** | Đo trên **5 họ đồ thị** | Một họ đồ thị là một mẫu, không phải một quy luật |
| **N-2** | Đo trên **cả hai** chế độ gán nhãn: i.i.d. **và** tương quan | Nếu chỉ i.i.d., kết luận âm **không có thông tin** (`08` §7.3) |
| **N-3** | Đo trên **cả hai** chế độ chèn: tôpông **và** đối địch | Đối địch có thể tạo ra khối lớn hơn |
| **N-4** | Dải \(\sigma\) quét **rộng**, không chỉ một vài giá trị | Nếu chỉ \(\sigma = 2\), kết luận "tích số nhãn phá hủy" là vô nghĩa |
| **N-5** | **Điều kiện giới hạn** được nêu rõ: kết luận chỉ đúng trên các họ đồ thị đã khảo sát, với các phân phối nhãn đã khảo sát | Đây là **điều kiện** của kết quả âm — làm cho nó **trung thực** |
| **N-6** | **Chỉ số fidelity** đã đo, hoặc đe dọa độ tin cậy đã nêu rõ | Không có điều này, kết quả âm **không có thông tin** |
| **N-7** | Phát biểu theo **đúng một** trong ba mẫu tại `10` §8.5.1 | Đảm bảo ngôn ngữ không vượt quá bằng chứng |

**Và nếu một trong N-1…N-6 không đạt:** kết quả **không** được gọi là "kết quả âm". Nó được
gọi là "một quan sát trên một phạm vi hẹp", và phải được trình bày như vậy.

## 4.3. Bốn lỗi phổ biến khi báo cáo kết quả âm

| # | Lỗi | Cách sửa |
|---|---|---|
| **L-1** | **Phủ định quá rộng**: viết "ràng buộc nhãn phá hủy chế độ sound-partial" khi chỉ đo trên một họ đồ thị hoặc một chế độ gán nhãn | Viết theo mẫu "trên các họ đồ thị đã khảo sát" + nêu điều kiện |
| **L-2** | **Thiếu đối chứng**: báo cáo kết quả âm mà không báo cáo trường hợp **dương** mà cho thấy bạn đã tìm | Báo cáo **cả** hai chiều. Đây là N-1…N-3 |
| **L-3** | **Đảo ngược vai trò**: coi kết quả âm là **thất bại** của đề tài | Nhớ: đây là **H3**, một giả thuyết được giữ lại **đặc biệt** để làm đóng góp nếu nó đúng |
| **L-4** | **Lạm dụng từ "negative"**: gọi mọi thứ không đạt là "kết quả âm" | Áp dụng phân loại Â-1/Â-2/Â-3 ở ](#41-ba-loại-kết-quả-âm-và-chỉ-một-loại-là-kết-quả-âm-thật) |

## 4.4. Mẫu đoạn báo cáo kết quả âm

**Mẫu cho Â-2 (kết quả âm thực nghiệm) — dùng khi N-1…N-7 đều đạt:**

> *"We measured the size of the antichain summary on labelled DAGs from five graph families
> (Erdős–Rényi, scale-free, R-MAT, preferential attachment, and layered agent-shaped), across
> label-alphabet sizes \(\sigma \in \{2, 4, 6, 8\}\), under two label-assignment regimes
> (independent and profile-correlated) and two insertion orders (topological and adversarial).
> **On all five families and under both label-assignment regimes, the measured antichain sizes
> grew super-quadratically in the number of vertices.** Our finding is therefore: **the
> sound-partial regime is empty under label constraints, for the graph families and label
> distributions surveyed here.** We make no claim beyond this scope: graphs outside these five
> families, or label distributions outside the two regimes studied, may exhibit different
> behaviour. This is a negative result for RQ5; it motivates the characterisation framing of
> D-C, and it does not depend on the existence of the index."*

**Mẫu cho trường hợp kết quả phụ thuộc (không đủ N-1…N-7):**

> *"Measured antichain sizes were super-quadratic on the `layered_agent` family under
> independent label assignment, but remained sub-quadratic on the other four families under
> profile-correlated assignment. Our result is therefore **dependent on the joint
> (graph structure, label distribution) pair**, and we do not draw a binary conclusion about
> RQ5. This is evidence that the label-product effect is a property of the *pair*, not of label
> constraints alone, and it identifies the need for a structural characterisation of the
> graphs on which the effect occurs — the question posed by H3."*

**Mẫu cho trường hợp không đủ dữ liệu (dưới ngưỡng):**

> *"We observed super-quadratic antichain growth on two of five families. Because the remaining
> three families were not measured under the adversarial insertion order, and because we did not
> measure profile-correlated assignment on the `layered_agent` family, **we cannot conclude
> that the sound-partial regime is empty**. We report this as a preliminary observation on a
> subset of the survey space, and we state explicitly the measurements that remain to be
> completed."*

**Ba mẫu này cho thấy điều quan trọng:** mẫu thứ ba **cũng là một đoạn báo cáo hợp lệ**. Bạn
không bắt buộc phải có kết quả âm. Bạn bắt buộc phải **báo cáo trung thực** — và mẫu thứ ba
làm đúng điều đó.

---

# 5. Bốn mức độ của một tuyên bố

Mỗi tuyên bố trong bài báo phải được gắn một trong bốn nhãn. Đây là bộ nhãn chuẩn — bạn có thể
dùng nguyên văn trong bài báo, và reviewer sẽ hiểu.

| Nhãn | Nghĩa là gì | Điều kiện | Ví dụ |
|---|---|---|---|
| **ĐÃ XÁC MINH** (verified) | Được chứng minh bằng lời chứng minh **hoặc** bằng phép đo có ground truth, với **điều kiện đầy đủ** được nêu | Có lời chứng minh (đã qua kiểm tra) **hoặc** phép đo có đối chứng độc lập | "Độ trung thành mô hình của bộ sinh đạt 0,82 theo chỉ số fidelity (Phụ lục B)" |
| **CÓ BẰNG CHỨNG MỘT PHẦN** (partially supported) | Bằng chứng có nhưng **chưa đủ** để khẳng định toàn bộ tuyên bố | Bằng chứng chỉ trên một tập con, hoặc cỡ mẫu nhỏ, hoặc điều kiện chưa đầy đủ | "Trên 3/5 họ đồ thị, chi phí chèn thấp hơn DLCR; chưa đo trên 2 họ còn lại" |
| **KHÔNG ĐƯỢC HỖ TRỢ** (not supported) | Bằng chứng **không** đủ để ủng hộ, nhưng cũng **không** phủ nhận | Đo được nhưng kết quả không ủng hộ, hoặc phạm vi đo quá hẹp | "Chưa đo trên cấu hình \(n > 10^5\)" |
| **BỊ BÁC BỎ** (refuted) | Có bằng chứng **ngược lại** | Phép đo hoặc lời chứng minh mâu thuẫn với tuyên bố | "Giả thuyết H1 (không gian dưới bậc hai) bị bác bỏ bởi phép đo kích thước antichain" |

**Bốn quy tắc sử dụng:**

1. **Mỗi tuyên bố định lượng** trong bài báo phải có một nhãn. Cách rẻ nhất và chuyên nghiệp
   nhất: ghi nhãn trong **bảng** (một cột "mức độ bằng chứng") thay vì rải trong văn xuôi.
2. **"BỊ BÁC BỎ" không phải xấu — "không nói" mới xấu.** Nếu bạn đã đo và bị bác bỏ, ghi rõ là
   **bị bác bỏ**. Đó là khoa học hoạt động.
3. **Đừng dùng "CÓ BẰNG CHỨNG MỘT PHẦN" như cách nói lịch sự của "ĐÃ XÁC MINH".** Người đọc
   chuyên nghiệp hiểu sự khác biệt, và họ sẽ **ghét** khi bạn phủ định nó.
4. **"KHÔNG ĐƯỢC HỖ TRỢ" phải đi kèm "cần gì để hỗ trợ".** Đó là lúc nó trở thành **kế hoạch**,
   không phải sự trống.

**Bảng nhãn — mẫu:**

| Tuyên bố | Bằng chứng | Nhãn | Cần gì để nâng mức |
|---|---|---|---|
| "APEX trả `FALSE` chỉ khi không có đường đi thỏa mãn" | Harness, 2 314 077 bản thể hiện, 7 bộ sinh | **ĐÃ XÁC MINH** (trên các bản thể hiện đã thử) | T1 (lời chứng minh) để nâng lên mức tuyên bố toàn phần |
| "Không gian chỉ mục dưới bậc hai" | Chưa có; T2 chưa chứng minh | **KHÔNG ĐƯỢC HỖ TRỢ** | Chứng minh T2, hoặc một tuyên bố định lượng yếu hơn đã đo |
| "Tổng chi phí thấp hơn DLCR ở cấu hình tỉ lệ khả đạt thấp" | 9/10 bản thể hiện, CI bootstrap [2,6×, 4,0×] | **CÓ BẰNG CHỨNG MỘT PHẦN** (chỉ 7/10 cấu hình) | Mở rộng lên cấu hình \(\sigma\) lớn hơn |
| "Chế độ sound-partial rỗng dưới ràng buộc nhãn" | Đo trên 5 họ, 2 chế độ gán nhãn | **ĐÃ XÁC MINH** (trong phạm vi đã khảo sát) | H3 (lời chứng minh) để nâng lên tuyên bố toàn phần |

---

# 6. Ma trận truy vết tuyên bố → bằng chứng

**Định nghĩa 6.1 (Ma trận truy vết).** Một bảng liệt kê **mọi** tuyên bố định lượng và
định tính quan trọng trong bài báo, và chỉ ra **bằng chứng** cụ thể cho từng tuyên bố.

**Vì sao nó quan trọng:** đây là công cụ **chống bị bác bỏ sai**. Khi một reviewer hỏi
"tuyên bố này dựa trên đâu?", bạn có **một ô trong bảng** trả lời, thay vì phải tìm lại.

**Cấu trúc bảy cột:**

| # | Tuyên bố | Loại | Bằng chứng | Nhãn | Vị trí trong bài | Nguồn tương đối |
|---|---|---|---|---|---|---|
| **T-01** | Khoảng trống nghiên cứu có thật | Định tính | CSUR §5.1, hai câu trích nguyên văn | **ĐÃ XÁC MINH** | §1, §2 | `_tools/papers/CSUR2026_Reachability_Survey_FULL.md` §5.1 |
| **T-02** | Không chỉ mục nào trong kho 900 bài hội tụ đủ bốn trục | Định tính | Rà soát 18 071 bản ghi, 900 bài | **CÓ BẰNG CHỨNG MỘT PHẦN** (phạm vi: kho 900 bài) | §2 | `DECISIVE_PAPERS_REPORT.md` |
| **T-03** | DLCR không thể chứng nhận phủ định | Định tính | DLCR §4.1.6 | **ĐÃ XÁC MINH** | §2, §3 | `_tools/papers/DLCR_vldb2022.md` §4.1.6 |
| **T-04** | APEX trả `FALSE` chỉ khi không có đường đi thỏa mãn | Định tính (thiết kế) | Điều kiện soundness + harness 2 314 077 bản thể hiện | **ĐÃ XÁC MINH** (trên các bản thể hiện đã thử) | §3, §5 | `src/harness/`, `harness/SPEC.md` |
| **T-05** | T1 (soundness) | Định lý | — | **KHÔNG ĐƯỢC HỖ TRỢ** (PROPOSED) | §3 | `PAPER/theory.md` |
| **T-06** | Không gian chỉ mục dưới bậc hai | Định lý | — | **KHÔNG ĐƯỢC HỖ TRỢ** (T2 chưa chứng minh) | §3, §4 | `PAPER/theory.md` |
| **T-07** | Tổng chi phí APEX < DLCR ở cấu hình tỉ lệ khả đạt thấp | Định lượng | 9/10 bản thể hiện, CI bootstrap | **CÓ BẰNG CHỨNG MỘT PHẦN** | §4 | `results/`, `Table A3` |
| **T-08** | Điểm hòa vốn tại \(\sigma = \times\) | Định lượng | Đường biên | **ĐÃ XÁC MINH** | §4 | `results/` |
| **T-09** | Chế độ sound-partial rỗng dưới ràng buộc nhãn | Định tính (nhân quả) | Đo trên 5 họ, 2 chế độ gán nhãn | **ĐÃ XÁC MINH** (trong phạm vi đã khảo sát) | §4, §5 | `results/` |
| **T-10** | Bộ sinh có độ trung thành mô hình 0,82 | Định lượng | Chỉ số fidelity | **ĐÃ XÁC MINH** (nếu có đồ thị tác tử thật) / **CÓ BẰNG CHỨNG MỘT PHẦN** (nếu không) | §4 | `results/fidelity` |
| **T-11** | Framing bảo mật tác tử là **mới** | Định tính | — | **KHÔNG ĐƯỢC HỖ TRỢ** — và **không được tuyên bố** | — | `NOVELTY_VERIFICATION_REPORT.md` §7 |

**Bốn quy tắc dùng ma trận này:**

1. **Mọi ô đều phải có nội dung.** Ô trống = tuyên bố không có bằng chứng = tuyên bố phải bị
   xoá hoặc hạ nhãn.
2. **Cột "Nguồn tương đối" phải trỏ tới một đường dẫn thật** trong repo hoặc artefact. Không
   phải "xem tài liệu nội bộ".
3. **Dòng T-11 minh họa một quy tắc quan trọng:** một tuyên bố mà bạn **không** dùng vẫn nên
   có trong ma trận, với nhãn **KHÔNG ĐƯỢC HỖ TRỢ** và ghi chú *"không được tuyên bố"*. Nhờ vậy,
   bạn có bằng chứng rằng bạn **đã cân nhắc** nó — và một reviewer hỏi về nó sẽ nhận được câu
   trả lời đã có sẵn.
4. **Ma trận phải được cập nhật**, không phải làm một lần lúc viết. Mỗi lần thêm một con số
   vào bài báo, thêm một dòng.

---

# 7. Checklist dành cho reviewer

Đây là bản checklist mà một reviewer thực sự có thể dùng — và mà **bạn phải tự kiểm** trước
khi nộp. Viết checklist mà bạn tự **không** đạt là vô nghĩa.

**Nhóm A — Tính đúng đắn**

| # | Câu hỏi | Đạt? |
|---|---|---|
| A1 | Tác giả có phân biệt rõ **soundness của chỉ mục** (S-1) với **độ trung thành mô hình** (S-2)? | ☐ |
| A2 | Có mục riêng nói rõ **tiền đề A6** (gán nhãn đúng đắn so với ngữ nghĩa chính sách)? | ☐ |
| A3 | Tác giả có ghi rõ **phạm vi đảm bảo** chỉ là luồng dữ liệu tường minh, không phải decision hijacking? | ☐ |
| A4 | Có tuyên bố nào trong bài **không** được kiểm chứng bị viết như đã chứng minh? | ☐ |

**Nhóm B — Thiết kế thực nghiệm**

| # | Câu hỏi | Đạt? |
|---|---|---|
| B1 | Hạt giống có được **cố định và ghi log** không? Có commit cùng kết quả? | ☐ |
| B2 | Có ≥ 5 bản thể hiện ngẫu nhiên cho mỗi cấu hình không? | ☐ |
| B3 | **Phương sai** có được báo cáo không (không chỉ trung bình)? | ☐ |
| B4 | Lượt khởi động có được **loại trừ** và **ghi lại** không? | ☐ |
| B5 | Có **p50/p95/p99** không (không chỉ trung bình)? | ☐ |
| B6 | Chi phí **xây dựng** có được báo cáo riêng không? | ☐ |
| B7 | Kích thước chỉ mục có đo bằng **byte** không? | ☐ |
| B8 | Có báo cáo **mọi** chiều scaling, hay chỉ một điểm? | ☐ |
| B9 | Cả hai chế độ chèn (tôpông và **đối địch**) có được báo cáo không? | ☐ |
| B10 | Có cùng máy, cùng cấu hình cho mọi baseline không? | ☐ |

**Nhóm C — Đối chiếu**

| # | Câu hỏi | Đạt? |
|---|---|---|
| C1 | Có baseline nào bị **loại bỏ im lặng** không? | ☐ |
| C2 | Baseline không hỗ trợ nhãn có được ghi chú **tường minh** không? | ☐ |
| C3 | Có nói rõ dùng **mã gốc hay cài lại** không? | ☐ |
| C4 | Có nói rõ baseline có được **hiệu chuẩn** không? | ☐ |
| C5 | Baseline nào thắng APEX đã được **báo cáo** không? | ☐ |
| C6 | Điểm **hòa vốn** có được công bố không? | ☐ |

**Nhóm D — Thống kê và trung thực**

| # | Câu hỏi | Đạt? |
|---|---|---|
| D1 | Có nói rõ **cỡ mẫu** và **giới hạn** của nó không? | ☐ |
| D2 | Nếu không dùng kiểm định, có giải thích **vì sao** không? | ☐ |
| D3 | Cỡ hiệu ứng có được báo cáo **kèm** p-value (hoặc thay thế) không? | ☐ |
| D4 | Dữ liệu thô theo từng bản thể hiện có trong artefact không? | ☐ |
| D5 | Có nhiều so sánh không, và có hiệu chỉnh (Holm-Bonferroni) không? | ☐ |

**Nhóm E — Chứng nhận và truy vết**

| # | Câu hỏi | Đạt? |
|---|---|---|
| E1 | Oracle có **độc lập** với chỉ mục không? Có hai cài đặt độc lập không? | ☐ |
| E2 | Có kiểm tra **divergence** giữa chỉ mục và đồ thị không? | ☐ |
| E3 | Mỗi lỗi soundness có **witness** tái lập được không (seed + chuỗi thao tác)? | ☐ |
| E4 | Có **log lỗi có cấu trúc** không? | ☐ |
| E5 | Artefact có tái lập được từ **checkout sạch** không? | ☐ |
| E6 | Harness có ghi rõ **không kiểm tra được gì** không? | ☐ |

**Nhóm F — Kết quả âm và giới hạn**

| # | Câu hỏi | Đạt? |
|---|---|---|
| F1 | Kết quả âm (nếu có) có đủ **5 họ đồ thị + 2 chế độ gán nhãn** không? | ☐ |
| F2 | Kết quả âm có nêu **điều kiện giới hạn** không? | ☐ |
| F3 | Có phân biệt **kết quả âm thật** với **thất bại cục bộ** không? | ☐ |
| F4 | Có mục "Giới hạn đã biết" / "Threats to validity" không? | ☐ |
| F5 | Mỗi giới hạn có nêu **cần gì để khắc phục** không? | ☐ |

**Nhóm G — Liêm chính học học**

| # | Câu hỏi | Đạt? |
|---|---|---|
| G1 | Mọi trích dẫn có DOI/URL **đã tra cứu** chưa? | ☐ |
| G2 | Có tuyên bố "chúng tôi là người đầu tiên" ở bất kỳ đâu không? | ☐ |
| G3 | Có số liệu nào **chưa đo** mà bị viết như đã đo không? | ☐ |
| G4 | Việc dùng AI có được **công bố** theo chính sách của venue không? | ☐ |
| G5 | Có tuyên bố "chứng minh" đối với T1–T5 không? | ☐ |

---

# 8. Cây quyết định cho tác giả theo từng nhánh

Cây quyết định dưới đây dùng bốn nhánh D-A / D-B / D-C / D-D từ
`RECOMMENDED_DIRECTION.md` §3 và `ALTERNATIVE_DIRECTIONS.md`.

## 8.1. D-A — SARC/APEX đầy đủ

**Điều kiện vào:** K1 **không** kích hoạt ∧ K2 **không** kích hoạt ∧ K3 **không** kích hoạt
∧ K4 **không** kích hoạt ∧ K5 **không** kích hoạt.

```text
D-A
 ├── Viết: O1 (ngữ nghĩa ba giá trị), O2 (chỉ mục + soundness), O3 (đặc trưng + cận dưới),
 │         O4 (khấu hao), O5 (harness), O6 (đánh giá), O7 (thể hiện tác tử)
 ├── Điều kiện cứng:
 │    ├── T1 phải CÓ lời chứng minh, hoặc phải được diễn đạt lại thành "điều kiện thiết kế
 │    │   + kiểm chứng thực nghiệm" (không được dùng từ "chứng minh")
 │    ├── `Soundness rate` = 1,0 trên mọi cấu hình
 │    └── Mọi RQ đạt ngưỡng ở §2 (PARTIAL được nếu có điều kiện đi kèm)
 ├── Nếu O7 không đạt (không có đồ thị tác tử thật):
 │    └── Chuyển sang D-B, giữ nguyên O1–O6, bỏ framing tác tử khỏi tiêu đề
 └── Tiêu đề (khung): *Sound Absence Certificates for Label-Constrained Reachability
                       in Dynamic AI-Agent Provenance Graphs*
```

**Điều kiện bắt buộc duy nhất để D-A sống:** `Soundness rate` = 1,0 **và** mọi tuyên bố
soundness đã được diễn đạt đúng (không nói "chứng minh" khi chưa chứng minh).

## 8.2. D-B — Chỉ đồ thị

**Điều kiện vào:** K2 **kích hoạt** (framing bảo mật thừa) **hoặc** O7 không đạt được
(K5 một phần) — trong khi K1, K3, K4 **không** kịp hoạt.

```text
D-B
 ├── Bỏ: framing tác tử AI, mọi tuyên bố về an toàn hệ thống thật, O7
 ├── Giữ: O1, O2, O3, O4, O5, O6 — toàn bộ lõi kỹ thuật giữ nguyên
 ├── Nguồn cảm hứng: kết quả âm của TTP trở thành "motivating negative result" ở phần mở đầu
 ├── Venue: PVLDB / TODS (đánh giá theo chuẩn benchmark đồ thị của chính các baseline đó)
 ├── Ưu điểm: bỏ hoàn toàn yêu cầu dataset tác tử
 └── Tiêu đề (khung): *Partial Label-Constrained Reachability Indexing with Certified
                       Negatives on Dynamic Graphs*
```

**Điều kiện bắt buộc:** các baseline phải chạy trên **benchmark đồ thị tiêu chuẩn**, vì
đó là chuẩn đánh giá của venue đích.

## 8.3. D-C — Đặc trưng hóa / kết quả âm

**Điều kiện vào:** K1 **kích hoạt** **hoặc** K3 **kích hoạt** **hoặc** K4 **kích hoạt** (và
bạn **không** định pivot sang D-D).

```text
D-C
 ├── Bỏ: tuyên bố "tồn tại chỉ mục sound-partial" (O2 phần kiến tạo)
 ├── Giữ: O1 (ngữ nghĩa ba giá trị), O3 (đặc trưng + cận dưới), O5 (harness), O6 (đánh giá
 │        kích thước antichain)
 ├── Hình thức kết quả: H3 — "tồn tại họ đồ thị có nhãn mà không tồn tại chỉ mục
 │        sound-partial nào có không gian dưới bậc hai"
 ├── Yêu cầu bắt buộc (theo N-1…N-7):
 │    ├── đo trên 5 họ đồ thị
 │    ├── đo trên cả 2 chế độ gán nhãn
 │    ├── đo trên cả 2 chế độ chèn
 │    └── nêu điều kiện giới hạn rõ ràng
 ├── Nếu H3 **không** chứng minh được (chỉ có kết quả thực nghiệm):
 │    └── phải giảm tuyên bố xuống Â-2 (kết quả âm thực nghiệm trong phạm vi đã khảo sát)
 └── Tiêu đề (khung): *Impossibility Boundary for Sound-Negative Partial
                       Label-Constrained Reachability Indexes*
```

**Điểm quan trọng:** D-C là nhánh mà **rủi ro bằng chứng thấp hơn** D-A, vì nó không đòi hỏi
một định lý kiến tạo khó. Nhưng nó đòi hỏi **kỷ luật phạm vi tuyệt đối**.

## 8.4. D-D — Harness + semantics + generator

**Điều kiện vào:** K3 **kích hoạt** **hoặc** K5 **kích hoạt** — hoặc bất kỳ lúc nào bạn cần
một nhánh **chắc chắn còn sống**.

```text
D-D
 ├── Bỏ: mọi tuyên bố về sự tồn tại của chỉ mục APEX
 ├── Giữ và phát triển thành sản phẩm chính:
 │    ├── O1: ngữ nghĩa ba giá trị, đặc tả thực thi được
 │    ├── O5: bộ chứng nhận vi sai — ĐÓNG GÓP VÔ ĐIỀU KIỆN
 │    └── bộ sinh DAG có nhãn với ground truth công bố (đây là "đóng góp dữ liệu")
 ├── Đặc điểm: giá trị nằm ở tính TÁI SỬ DỤNG — người khác có thể dùng harness để
 │    kiểm chứng monitor của họ
 ├── Yêu cầu bắt buộc:
 │    ├── artefact phải tái lập được từ checkout sạch
 │    ├── log lỗi có cấu trúc
 │    └── "Giới hạn đã biết" phải được ghi rõ
 └── Tiêu đề (khung): *Differential Certification of Runtime Monitors for
                       Label-Constrained Reachability: A Reference Semantics and an Open Harness*
```

**Điểm quan trọng nhất về D-D:** `GO_NO_GO_DECISION.md` §7 nói rõ:

> *"If K1–K5 all fire, the project does **not** end. The fallback is D-D — the differential
> certification harness plus the published reference semantics plus the synthetic generator.
> That branch is *unconditional*: it does not depend on the index existing, only on the
> semantics being specified and the harness detecting real defects (F-01/F-02/F-03). And it has
> detected them already."*

## 8.5. Bảng quyết định tổng hợp

| | K1 kích hoạt | K2 kích hoạt | K3 kích hoạt | K4 kích hoạt | K5 kích hoạt | → Nhánh |
|---|---|---|---|---|---|---|
| 1 | ✗ | ✗ | ✗ | ✗ | ✗ | **D-A** (nếu O7 đạt) / **D-B** (nếu O7 không đạt) |
| 2 | ✗ | ✓ | ✗ | ✗ | ✗ | **D-B** |
| 3 | ✓ | bất kỳ | bất kỳ | bất kỳ | bất kỳ | **D-C** (nếu H3 đo được) |
| 4 | ✗ | ✗ | ✓ | bất kỳ | bất kỳ | **D-C** hoặc **D-D** |
| 5 | ✗ | ✗ | ✗ | ✓ | bất kỳ | **D-C** |
| 6 | ✗ | ✗ | ✗ | ✗ | ✓ | **D-D** (bộ sinh tổng hợp là đóng góp dữ liệu) |
| 7 | ✓ | ✓ | ✓ | ✓ | ✓ | **D-D** — dự án **không** kết thúc |

**Đọc hàng 7:** đó là lý do quyết định là **CONDITIONAL GO** chứ không phải **NO-GO**.

---

# 9. Bài tập (8 bài, kèm đáp án)

**Bài 12.1.** Tác giả viết: *"Chúng tôi đã chứng minh rằng chỉ mục của chúng tôi âm đúng đắn và có
không gian dưới bậc hai."* Hãy phân tích từng vế, cho biết vế nào sai, vì sao sai, và viết lại
đoạn đó một cách trung thực.

<details><summary>Đáp án</summary>

**Phân tích từng vế:**

**Vế 1 — "chúng tôi đã chứng minh rằng chỉ mục âm đúng đắn":** **SAI**.

- **T1** là **PROPOSED — chưa có lời chứng minh nào tồn tại**. `FINAL_RESEARCH_FRAMEWORK.md`
  mở đầu bằng câu: *"Nothing here is a proven result, a completed contribution, or a validated
  implementation."*
- Bạn **có** thể nói "chúng tôi đã **kiểm chứng thực nghiệm** soundness trên N bản thể hiện" —
  đó là một tuyên bố thực nghiệm, **giới hạn** ở các bản thể hiện đã thử.
- Bạn **không** thể nói "chúng tóa đã chứng minh" cho một điều bạn chưa chứng minh. Đây là
  **sai lệch khoa học** (scientific misconduct), không phải viết chưa hay.

**Vế 2 — "và có không gian dưới bậc hai":** **SAI theo cách khác**.

- **T2** cũng **chưa chứng minh**. Không gian dưới bậc hai là một tuyên bố về **hành vi nhân
  với kích thước** — nó đòi một đặc trưng lý thuyết, không phải vài điểm đo.
- Bạn **có** thể nói: *"kích thước đo được là X byte/đỉnh ở cấu hình Y (n = 10³…10⁴), đã đo
  trên 5 họ đồ thị"*.

**Bản viết lại trung thực:**

> *"We **specify** a soundness condition for label-constrained reachability indexes on
> append-only labelled DAGs (Definition 3.1) and **verify empirically** that the index
> satisfies it on 2 314 077 randomised interleaved insert/query trials across seven graph
> generators and four label-language families, finding zero violations (two classes of
> violation found and fixed during development are documented in §6). A general soundness
> statement is stated as Proposition T1 and **remains unproved**. Regarding space, we
> **report** the measured index footprint of X bytes per vertex across five graph families at
> \(\lvert V\rvert \in [10^3, 10^4]\); a sub-quadratic space characterisation is stated as
> Proposition T2 and **remains unproved**."*

**Điểm cốt lõi của bản viết lại:** nó **giữ lại mọi thứ bạn thực sự có** (đặc tả, kiểm chứng
thực nghiệm, số liệu đo được) và **chỉ bỏ** những gì bạn không có (hai lời chứng minh).

**Và lưu ý:** bản viết lại này **không yếu hơn** — nó **mạnh hơn**, vì reviewer có thể
**kiểm tra** được nó. Một tuyên bố không kiểm tra được là một tuyên bố yếu.

</details>

**Bài 12.2.** Một reviewer nói: *"Bài này không có định lý nào được chứng minh. Tại sao tôi
nên tin rằng chỉ mục của các bạn sound?"* Hãy viết câu trả lời của bạn.

<details><summary>Đáp án</summary>

**Câu trả lời tốt:**

> *"Đó là một nhận xét đúng, và chúng tôi không tuyên bố ngược lại — T1 được phát biểu như một
> **đề xuất** và được dẫn chiếu như vậy ở §3 và trong bảng so sánh.
>
> Những gì chúng tôi đưa ra thay thế là **ba thứ kiểm tra được**:
> (i) **Đặc tả**: điều kiện soundness được phát biểu chính xác (Định nghĩa 3.1), nên bạn có
> thể kiểm tra xem chúng tôi đang nói gì và tự kiểm tra nó.
> (ii) **Kiểm chứng thực nghiệm**: bộ chứng nhận vi sai so sánh chỉ mục với một oracle
> brute-force **độc lập** trên 2 314 077 bản thể hiện xen kẽ chèn–truy vấn, với **không**
> âm tính giả nào; hai lớp lỗi đã được phát hiện và sửa trong quá trình phát triển được
> ghi lại kèm ví dụ tối giảu trong artefact.
> (iii) **Bất biến kiểm tra được**: tính siêu tập, đơn điệu của `contribute`, tính xác định —
> các kiểm tra này phụ thuộc **không** vào kích thước đồ thị và đã được kiểm tra trên cùng
> một đồ thị với hơn một triệu bản thể hiện.
>
> Chúng tôi **không** tuyên bố rằng điều này thay thế lời chứng minh. Đó là lý do chúng tôi
> giữ T1 ở dạng đề xuất và đưa nó vào §"Giới hạn" cùng với việc đề xuất một đặc tả tương lai."*

**Vì sao câu này mạnh:**
1. Nó **thừa nhận** ngay — không tranh cãi với reviewer.
2. Nó **đưa ra** ba thứ cụ thể thay vì nói "chúng tôi đã kiểm tra kỹ".
3. Nó nói rõ **giới hạn** ("không thay thế lời chứng minh") — đây là điều reviewer tin.
4. Nó **đặt T1 ở đúng chỗ** và **giới thiệu** hướng tương lai — biến điểm yếu thành hướng nghiên cứu.

**Điều KHÔNG được làm:** nói "điều kiện soundness hiển nhiên là đúng" (nó không hiển nhiên — đó
là T1); hoặc nói "harness đã chứng minh" (harness **kiểm tra**, không chứng minh); hoặc trích
một tuyên bố cũ từ tài liệu nội bộ mà không kiểm tra lại.

</details>

**Bài 12.3.** Bạn đo được: antichain siêu bậc hai trên họ `layered_agent` với nhãn i.i.d.; dưới
bậc hai trên 4 họ còn lại với nhãn tương quan. Hãy viết kết luận RQ5 **đúng như nguyên văn
nguồn** (dùng nguyên văn từ `02_BO_KHUNG_NGHIEN_CRU.md` §5), và cho biết nó thuộc loại kết quả
âm nào.

<details><summary>Đáp án</summary>

**Phát biểu RQ5 (nguyên văn, từ `02_BO_KHUNG_NGHIEN_CRU.md` §5):**

> *"**Thuộc tính soundness có sống sót qua tích sản nhãn không?** — tức tính chất "tập khả đạt
> nhỏ" khiến BFL khả thi có còn giữ được khi tập khả đạt trở thành *một họ* chỉ mục theo tập
> nhãn không?"*

**Phân loại kết quả:** **Â-2 (kết quả âm thực nghiệm có điều kiện)** — *nếu* bạn đủ điều kiện
N-1…N-7. Trong trường hợp đã cho (kết quả phụ thuộc), bạn **không** đạt đủ điều kiện để gọi
là kết quả âm theo nghĩa đầy đủ — bạn đạt mẫu thứ **ba** trong ba mẫu của
`18_TIEU_CHI_DANH_GIA_TIEN_DO.md` §8.5.1.

**Kết luận đúng:**

> *"The measured antichain sizes were super-quadratic on the `layered_agent` family under
> independent label assignment, but remained sub-quadratic on the other four families under
> profile-correlated assignment. **Our result is therefore dependent on the joint (graph
> structure, label distribution) pair, and we do not draw a binary conclusion about RQ5.**
> This is evidence that the label-product effect is a property of the *pair*, not of label
> constraints alone, and it identifies the need for a structural characterisation of the graphs
> on which the effect occurs — the question posed by H3."*

**Vì sao không phải mẫu thứ nhất hay thứ hai:**
- Mẫu thứ nhất ("dưới bậc hai một cách nhất quán") — sai, vì không nhất quán.
- Mẫu thứ hai ("siêu bậc hai một cách nhất quán trên cả 5 họ") — sai, vì chỉ 1/5 họ.
- Mẫu thứ ba ("phụ thuộc") — **đúng**.

**Và đây là điểm quan trọng:** kết luận này **không phải** thất bại của đề tài. Nó **chỉ ra
một câu hỏi nghiên cứu cụ thể** (đặc trưng hóa cấu trúc các đồ thị mà hiệu ứng xảy ra) —
chính xác là nội dung của **H3** và của nhánh **D-C**.

**Điều KHÔNG được viết:** "ràng buộc nhãn phá hủy chế độ sound-partial". Và **không** được
viết "kết quả âm" một cách chung chung — vì theo phân loại, đây là **kết quả phụ thuộc**, và
gọi nó là "kết quả âm" là **L-4** ở [§4.3](#43-bốn-lỗi-phổ-biến-khi-báo-cáo-kết-quả-âm).

</details>

**Bài 12.4.** Bạn muốn tuyên bố "APEX nhanh hơn DLCR 3,2×". Bạn có 10 bản thể hiện, APEX thắng
9/10. Hãy viết tuyên bố đúng, kèm **nhãn mức độ bằng chứng** theo [§5](#5-bốn-mức-độ-của-một-tuyên-bố).

<details><summary>Đáp án</summary>

**Tuyên bố đúng:**

> *"Under the low-reachability, low-selectivity configurations, APEX had lower total cost than
> DLCR in 9 of 10 random instances (median speedup 3,2×; 95 % bootstrap CI on the median:
> [2,6×, 4,0×]). This effect was consistent across 7 of 10 configurations; in 2 configurations
> DLCR was cheaper in 10/10 instances, and we report the break-even point rather than an overall
> win. We do not report a hypothesis test for the median difference: with 10 instances the
> attainable power is too low to make the median difference informative, and we report the
> effect size (Cliff's delta) and instance-level consistency instead."*

**Nhãn mức độ bằng chứng:** **CÓ BẰNG CHỨNG MỘT PHẦN**.

**Lý do là "một phần" chứ không phải "ĐÃ XÁC MINH":**
1. Hiệu ứng chỉ **nhất quán trong 7/10 cấu hình**; 2 cấu hình DLCR thắng hoàn toàn.
2. Cỡ mẫu \(n = 10\) và **không** có kiểm định hỗ trợ (lực lượng thống kê quá thấp).
3. Kết luận **có điều kiện** ("under the low-reachability, low-selectivity configurations") —
   nên nó không khái quát hoá được.

**Cột "Cần gì để nâng mức" trong ma trận truy vết:** *"mở rộng sang cấu hình \(\sigma\) lớn hơn;
tăng số bản thể hiện lên 30 để có lực lượng kiểm định; và phủ cấu hình tỉ lệ khả đạt cao."*

**Điểm quan trọng:** tuyên bố này **không yếu hơn** một tuyên bố không kèm điều kiện. Nó
**mạnh hơn**, vì một reviewer có thể **kiểm tra** điều kiện "9/10, 7/10 cấu hình, có 2 cấu hình
DLCR thắng" và tìm thấy nó trong artefact.

**Điều KHÔNG được làm:** nhãn "ĐÃ XÁC MINH" cho một tuyên bố có điều kiện và cỡ mẫu 10;
hoặc bỏ "in 2 configurations DLCR was cheaper" (đó là **L-1** ở [§4.3](#43-bốn-lỗi-phổ-biến-khi-báo-cáo-kết-quả-âm)).

</details>

**Bài 12.5.** Đội của bạn muốn nộp bài ngay, nhưng T1 chưa có lời chứng minh và còn hai lỗi
soundness chưa sửa xong. Hãy viết danh sách **điều kiện** mà bài báo phải kèm theo, theo mẫu
năm trường ở [§1.2](#12-điều-kiện-đi-kèm-của-conditional-ready).

<details><summary>Đáp án</summary>

**Danh sách điều kiện:**

```text
ĐIỀU KIỆN CR-1  — T1 chưa có lời chứng minh
  Nội dung:        Proposition T1 (soundness) được phát biểu nhưng chưa chứng minh.
  Hệ quả cụ thể:   Không dùng từ "chúng tôi chứng minh" ở bất kỳ đâu. Mọi tuyên bố
                    soundness phải là: "điều kiện soundness (Định nghĩa 3.1) đã được
                    kiểm chứng thực nghiệm trên N bản thể hiện; lời chứng minh tổng quát
                    chưa có".
  Việc phải làm:   Rà soát toàn bộ bản thảo; sửa mọi "(proved)" thành "(proposed)".
  Hạn:             Trước mốc nộp.
  Người chịu trách nhiệm: Tác giả.

ĐIỀU KIỆN CR-2  — Hai lỗi soundness chưa sửa
  Nội dung:        Harness phát hiện 2 âm tính giả chưa được sửa tại thời điểm nộp.
  Hệ quả cụ thể:   Bảng đánh giá KHÔNG ĐƯỢC xuất bản. `Soundness rate` < 1,0 làm mất
                    nghĩa mọi metric khác (CAR, chi phí chứng nhận, điểm hòa vốn).
  Việc phải làm:   Sửa, chạy lại harness từ đầu, thêm bài test hồi quy cho mỗi lỗi.
  Hạn:             Trước mốc nộp.
  Người chịu trách nhiệm: Tác giả.

ĐIỀU KIỆN CR-3  — Chưa có đồ thị tác tử thật
  Nội dung:        Không có dữ liệu đồ thị nguồn gốc tác tử thật với nhãn cạnh.
  Hệ quả cụ thể:   Bỏ mục "thể hiện trên tác tử" (O7) khỏi tiêu đề và khỏi abstract;
                    chuyển framing sang D-B; mọi tuyên bố về an toàn hệ thống thật bị bỏ.
  Việc phải làm:   Viết lại tiêu đề, abstract và phần ứng dụng.
  Hạn:             Trước mốc nộp.
  Người chịu trách nhiệm: Tác giả.

ĐIỀU KIỆN CR-4  — Không có chứng nhận chạy được trong artefact
  Nội dung:        Cơ chế witness (W-1/W-2/W-3) chưa có đặc tả cuối cùng.
  Hệ quả cụ thể:   Không được tuyên bố "mỗi FALSE đều kèm chứng nhận kiểm tra được".
                    Chỉ được nói "chúng tôi định nghĩa một hướng tiếp cận chứng nhận (§X),
                    chưa hiện thực hoá".
  Việc phải làm:   Hoặc hiện thực hoá tối thiểu W-1, hoặc chuyển sang thành "future work"
                    và sửa mọi tuyên bố liên quan.
  Hạn:             Trước mốc nộp.
  Người chịu trách nhiệm: Tác giả.

ĐIỀU KIỆN CR-5  — Không có mô hình đối kháng (adversarial model)
  Nội dung:        Chưa có mô hình tấn công được định nghĩa và phân tích.
  Hệ quả cụ thể:   Mọi tuyên bố về độ bền trước tấn công phải được gạch chân là "chưa
                    đánh giá".
  Việc phải làm:   Viết mục "Mô hình đối kháng" tối thiểu 1 trang; hoặc bỏ các tuyên bố.
  Hạn:             Trước mốc nộp.
  Người chịu trách nhiệm: Tác giả.
```

**Điểm cần nhấn mạnh:** **CR-2 là điều kiện không thể thương lượng.** Nếu còn âm tính giả
chưa sửa, bài báo **không nên** được nộp ở dạng hiện tại — đó là lý do K3 tồn tại.

**Và:** nếu bạn không thể đáp ứng tất cả các điều kiện trước mốc nộp, thì **đây chính là
tình huống CONDITIONAL READY** — và điều kiện phải được **ghi ra** để người đọc biết.

</details>

**Bài 12.6.** Bạn đã viết ma trận truy vết với 15 tuyên bố. Ba tuyên bố có nhãn **KHÔNG ĐƯỢC
HỖ TRỢ**. Hãy nói bạn làm gì với từng cái, và giải thích tại sao việc **giữ lại** chúng trong
ma trận lại tốt hơn việc xoá.

<details><summary>Đáp án</summary>

**Với từng tuyên bố, ba lựa chọn (không loại trừ nhau):**

| Tuyên bố | Xử lý |
|---|---|
| **T-05: T1 (soundness)** | (a) **Giữ** trong ma trận với nhãn "PROPOSED / chưa chứng minh"; (b) trong bài bài, đặt nó ở §3 với nhãn rõ ràng và thêm vào §"Giới hạn"; (c) **KHÔNG** dùng nó làm tiền đề cho bất kỳ tuyên bố nào khác. |
| **T-06: không gian dưới bậc hai** | (a) **Hạ** tuyên bố xuống mức đo được ("X byte/đỉnh ở cấu hình Y"); (b) nếu bài báo **cần** tuyên bố không gian, thì nó phải là tuyên bố **có điều kiện** với dải đo; (c) ghi rõ trong §Giới hạn rằng đặc trưng lý thuyết chưa có. |
| **T-11: framing bảo mật tác tử là mới** | (a) **Không dùng** nó; (b) nhưng **giữ** trong ma trận với nhãn "KHÔNG ĐƯỢC HỖ TRỢ — không được tuyên bố" để ghi nhận rằng bạn đã cân nhắc; (c) nếu bài báo còn framing tác tử, phải nói rõ nó là **ứng dụng tiềm năng**, không phải đóng góp. |

**Vì sao giữ lại trong ma trận lại TỐT hơn việc xoá:**

1. **Vì sao thực tế:** ma trận truy vết của bạn là **tài liệu chống bác bỏ**. Khi reviewer hỏi
   "tại sao các bạn nói soundness mà không có định lý?", bạn mở ma trận và chỉ vào dòng T-05:
   *"chúng tôi đã ghi rõ đây là đề xuất chưa chứng minh"*. Nếu bạn **xoá** dòng đó, bạn mất
   dấu vết của sự trung thực đó.
2. **Vì sao học thuật:** ma trận truy vết là **tài liệu cho chính bạn** trong lúc viết. Khi
   bạn đang phân vân "có nên viết câu này không", câu trả lời nằm ở ma trận.
3. **Vì sao với reviewer:** một người đọc có ma trận truy vết **tin** tác giả hơn tác giả
   không có. Vì sao? Vì tác giả không có ma trận đó thường **không biết** mình đã tuyên bố quá
   — và sẽ nói "chúng tôi đã xem xét điều này" một cách miệng.

**Tuy nhiên — một ranh giới quan trọng:** giữ trong ma trận **không** có nghĩa là giữ trong
**bài báo**. Ma trận truy vết là **artefact nội bộ / phụ lục**, không phải mục chính của bài
báo. Bài báo phải:
- **Có** một §"Giới hạn" hoặc "Threats to Validity" nói thẳng những gì chưa có.
- **Không** có một danh sách dài các tuyên bố không được hỗ trợ trong phần thân bài — đó là
  thông tin cho **tác giả**, không phải cho người đọc.

**Một lỗi cần tránh:** đừng dùng ma trận truy vết để **ngụy trang** một bài báo yếu. Một ma
trận có 3/15 dòng là "KHÔNG ĐƯỢC HỖ TRỢ" và các điều kiện đi kèm **nhiều** là dấu hiệu bài
báo chưa sẵn sàng — và khi đó, phản ứng đúng là **chưa nộp**, không phải nộp kèm điều kiện.

</details>

**Bài 12.7.** `GO_NO_GO_DECISION.md` nói K3 hạn Tuần 12; `RECOMMENDED_DIRECTION.md` nói K3 hạn Tuần
16 và K4 hạn Tuần 26. Bạn phải chọn. Hãy nêu lựa chọn của bạn kèm lập luận, và nói rõ bạn
sẽ **ghi** lựa chọn đó ở đâu.

<details><summary>Đáp án</summary>

**Lựa chọn:** **giữ hạn sớm của `GO_NO_GO_DECISION.md`** (K1/K2: Tuần 4; K5: Tuần 10;
K3/K4: Tuần 12) với một **điểm kiểm tra sớm** cho K3 ở Tuần 16, và **ghi rõ** lựa chọn này
trong tài liệu quyết định tiếp theo.

**Ba lập luận:**

1. **Lập luận về tính ràng buộc:** `GO_NO_GO_DECISION.md` là **quyết định đã ký** ngày
   2026-12-04 với **người ký** và **phạm vi cấp quyền** (4 tuần đọc + audit prototype +
   harness). Hạn sớm trong đó **ràng buộc** bạn. `RECOMMENDED_DIRECTION.md` là **đề xuất
   hướng** với bảng tiêu chí linh hoạt hơn — nó nói "đề xuất" các hạn đó, không ký chúng.

2. **Lập luận về nội dung:** K4 dựa trên **ĐO** (kích thước antichain) — có thể làm sớm.
   K3 dựa trên **CHỨNG MINH** — cần lâu hơn. Nên phân biệt: **Tuần 12 cho K4** (đo được sớm),
   và cho K3 thì lấy Tuần 12 làm **điểm kiểm tra sớm** (smoke test) còn quyết định chính thức
   ở Tuần 16.

3. **Lập luận về hậu quả:** hạn sớm **ép bạn pivot kịp**. Pivot muộn là nguyên nhân phổ biến
   nhất khiến một dự án nghiên cứu chết. `RESEARCH_ROADMAP.md` §11 mục 5 nói rõ:
   *"Continue past a fired kill criterion without writing the pivot decision. The cost of pivoting
   late is the whole project."*

**Ghi lựa chọn ở đâu — cụ thể:**

| Nơi | Nội dung ghi |
|---|---|
| `REVISED_DECISION.md` (Tuần 4) | Một mục "Hạn tiêu chí giết đã chọn" nói rõ bạn dùng bảng nào, và vì sao. Đây là **tài liệu kế tiếp** được `GO_NO_GO_DECISION.md` §8 chỉ định. |
| `NOTES/CHECKPOINT_YYYY-Www.md` (hàng "Kill criteria status") | Ghi trạng thái K1…K5 mỗi tuần — mẫu đã có trong `RESEARCH_ROADMAP.md` §10. |
| `10_KE_HOACH_15_THANG.md` (mục cổng chặn) | Ánh xạ Tuần 4/10/12 của lộ trình gốc sang tuần 5–6 / 13–14 / 16–17 của lịch 15 tháng (lịch bắt đầu 07/12/2026, lộ trình gốc bắt đầu 04/01/2027). |

**Một lưu ý về hạn ngày:** `GO_NO_GO_DECISION.md` nói K1 hạn **2027-01-01** — đó là **Thứ Sáu**,
không phải Chủ nhật kết tuần. Với lịch 15 tháng bắt đầu 07/12/2026, Tuần 4 của lộ trình gốc
(04/01/2027 – 31/01/2027) tương ứng **Tuần 5–6** của lịch 15 tháng. Hãy **đặt hạn thực tế
trước 31/01/2027** để có buffer — ví dụ hạn quyết định nộp `REVISED_DECISION.md` là
**23/01/2027** (Thứ Sáu của Tuần 6).

</details>

**Bài 12.8.** Bạn vừa viết xong bản thảo. Hãy dựng một quy trình kiểm tra gồm 5 bước, dùng
checklist ở [§7](#7-checklist-dành-cho-reviewer), để bắt lỗi trước khi nộp. Mục tiêu: bắt được
lỗi trong vòng 2 giờ.

<details><summary>Đáp án</summary>

**Quy trình 5 bước, tổng ~2 giờ:**

| Bước | Việc | Thời gian | Nhóm checklist | Bài kiểm tra tự động |
|---|---|---|---|---|
| **1** | **Quét từ khóa cấm** | 10 phút | G2, G5, A4 | `grep -n "we prove\|chúng tôi chứng minh\|first to\|đầu tiên\|(proved)"` trên file bài báo. Mỗi kết quả phải được đọc và **giải thích**. |
| **2** | **Đối chiếu ma trận truy vết** | 30 phút | A1, D3, F2 | Lấy mỗi con số trong bài báo, tra ma trận. Con số nào **không** có trong ma trận → hoặc thêm dòng, hoặc gỡ khỏi bài. |
| **3** | **Rà soát đường dẫn bằng chứng** | 40 phút | E1–E6, G1 | Mở từng đường dẫn trong ma trận cột cuối. File phải **tồn tại**. DOI phải **tra cứu lại**. |
| **4** | **Đọc bảng số liệu với con mắt reviewer** | 25 phút | B1–B10, C1–C6, D1–D5 | Hỏi từng câu trong nhóm B và C. Đánh dấu ☐. Bất kỳ ☐ nào còn lại → ghi vào danh sách sửa. |
| **5** | **Chạy lại artefact từ sạch** | 15 phút | E5, E6 | `git clone` vào thư mục mới + `make reproduce` + so kết quả. |

**Bước 1 là bước có giá trị cao nhất theo giờ.** Một lệnh `grep` 10 phút bắt được loại lỗi
nghiêm trọng nhất (tuyên bố vượt quá bằng chứng). Đây là "bài test" cho **ngôn ngữ** của bài
báo.

**Bước 2 là bước có giá trị cao nhất về mặt hệ thống.** Nó biến ma trận truy vết từ "tài
liệu trang trí" thành **cơ chế kiểm soát**: mọi con số trong bài báo đều phải có dòng tương
ứng. Đây là cách phát hiện "con số mồ côi" — con số có trong bài báo nhưng không có nguồn.

**Bước 5 phải làm TRƯỚC khi nộp, không phải sau.** `RESEARCH_ROADMAP.md` P5 Tuần 43–44 nói
đúng: *"check reproducibility from a clean checkout"*. Nếu bạn làm sau khi nộp, bạn sẽ phát
hiện nó quá muộn.

**Một quy tắc cho toàn bộ quy trình:** mọi phát hiện phải được ghi vào một danh sách
**"cần sửa"** có mức độ (blocker / nên / hay), và **blocker** phải được xử lý trước khi cân
nhắc việc đẹp lại bản thảo.

**Và một câu hỏi tự kiểm tra cuối cùng:** *"Nếu reviewer của tôi chỉ có 30 phút và đọc
duy nhất §4 (đánh giá) và ma trận truy vết, họ sẽ hiểu đúng những gì bài báo tuyên bố không?"*
— Nếu câu trả lời là không, bài báo chưa sẵn sàng.

</details>

---

# 10. Vấn đề cần tác giả quyết định

Tài liệu này **không đổi hướng nghiên cứu**. Nhưng có vài điểm mà tôi ghi lại để tác giả quyết
định. Tôi **không** tự quyết.

| # | Vấn đề | Vì sao cần tác giả quyết định | Các lựa chọn |
|---|---|---|---|
| **VĐ-1** | **Ngưỡng RQ2.** RQ2 hỏi "chỉ mục phải lớn cỡ nào", nhưng T2 chưa chứng minh. Tôi tách RQ2 thành "RQ2-đo" và "RQ2-lý thuyết" để tránh nghịch lý "đã trả lời" mà chưa có đặc trưng. | Đây quyết định bài báo có thể nói gì về không gian. | (a) Tách như tôi đề xuất; (b) giữ RQ2 là một, và coi RQ2 đạt khi **đo xong** (bỏ yêu cầu T2); (c) chỉ giữ RQ2-lý thuyết. **Khuyến nghị:** (a) — khớp với cách `02` §6 đã tách H1 khỏi H3. |
| **VĐ-2** | **Số bài quyết định: ba hay bốn?** `GO_NO_GO_DECISION.md` §5 K1 nói **ba** (TODS 2021, IFCA 2023, TTP). `RECOMMENDED_DIRECTION.md` §3 nói **bốn** (thêm M2HL, DOI `10.14778/3734839.3734840`). | K1 là tiêu chí giết — bạn không nên bỏ sót bài nào có thể bác bỏ. | (a) Đọc ba (đúng nguồn K1); (b) đọc bốn (đúng nguồn `RECOMMENDED_DIRECTION`); (c) đọc bốn, ghi rõ trong `REVISED_DECISION.md` rằng bạn mở rộng ra bốn. **Khuyến nghị:** (c) — chi phí thêm ~3 giờ, M2HL là "người hàng xóm gần nhất" theo CSUR §5.1. |
| **VĐ-3** | **Thân phận bài báo trong bản trích nguyên văn của K1 là sai** so với các tài liệu đã xác minh sau đó: DOI TODS 2021 là `10.1145/3451159` (không phải "10.1145/3459997 region"), và TTP là **Andre Byrd (tác giả duy nhất)**, **Zenodo preprint 2026**, không phải "Zou et al., VLDB 2025". | Bạn **không** được trích một thân phận sai vào bài báo. Nhưng `GO_NO_GO_DECISION.md` là **quyết định đã ký** — sửa nó cần cẩn thận. | (a) Trích nguyên văn trong tài liệu nội bộ, dùng thân phận đã xác minh khi thực thi, ghi chú ở đây; (b) sửa `GO_NO_GO_DECISION.md` và commit kèm ghi chú; (c) không sửa gì, dùng thân phận đúng trong mọi văn bản đi xuống. **Khuyến nghị:** (c) — `GO_NO_GO_DECISION.md` là **bản ghi quyết định lịch sử**; sửa nó phá hỏng tính chân thực của bản ghi. Thêm một mục "Ghi chú hiệu chỉnh (2026-12-05)" nếu cần. |
| **VĐ-4** | **Ngưỡng PASS cho RQ4 rất nghiêm** (8 ngưỡng, không có PARTIAL). Tôi cho rằng đó là đúng về mặt kỹ thuật, nhưng nó có nghĩa là một thiếu sót nhỏ (ví dụ thiếu cột DLCR) khiến RQ4 **không** đạt. | Nghiêm thì tốt, nhưng có thể tạo ra một "NOT READY" do thủ tục. | (a) Giữ nghiêm; (b) cho phép PARTIAL nếu thiếu ≤ 2 ngưỡng phụ và có ghi chú; (c) tách RQ4 thành "RQ4-chính" (bắt buộc) và "RQ4-phụ" (khuyến nghị). **Khuyến nghị:** (c) — RQ4.1 (soundness) và RQ4.2 (bộ metric đầy đủ) là bắt buộc; RQ4.3–RQ4.8 nên được coi là khuyến nghị với điều kiện đi kèm. |
| **VĐ-5** | **Mỗi RQ cần bao nhiêu bằng chứng?** Tôi đặt RQ1 cần 10⁵ bản thể hiện **riêng biệt cho mỗi họ ngôn ngữ**. `RESEARCH_ROADMAP.md` P2 nói "≥ 10⁵ trials" (tổng). | 4 họ × 10⁵ = 4×10⁵, tốn gấp 4 lần so với lộ trình. | (a) 10⁵ tổng; (b) 10⁵ mỗi họ (4×10⁵ tổng); (c) 10⁵ tổng, phân bố ≥ 10⁴ mỗi họ. **Khuyến nghị:** (c) — vừa đạt con số lộ trình, vừa tránh việc một họ nào không được kiểm tra. Xem VĐ-4 của `12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md`. |
| **VĐ-6** | **Tiêu chí READY yêu cầu "không có mục nào BLOCKED".** Với TODS 2021 bị paywall, mục "đọc toàn văn TODS 2021" sẽ **luôn** ở trạng thái đó nếu bạn không có quyền truy cập. | Đây là hệ quả thực tế của VĐ-1 trong `03_KHOANG_TRONG_VA_TINH_MOI.md`. | (a) Hạ tiêu chí READY xuống "không có mục BLOCKED ảnh hưởng đóng góp cốt lõi" — TODS 2021 ảnh hưởng **định khung lý thuyết**, nên nó **là** mục cốt lõi; (b) coi TODS 2021 là CONDITIONAL (đọc ở mức abstract + hai nguồn độc lập) → CONDITIONAL READY; (c) bắt buộc phải có toàn văn trước khi nộp. **Khuyến nghị:** (b) — nó khớp với đánh giá của `03` VĐ-1 ("(c) là chấp nhận được"), và nó cho bạn một lựa chọn **có thể hành động** ngay: xin luận văn SNU của Najafi qua kênh bình thường. |

</details>

---

# Nguồn tham khảo

Tất cả đường dẫn tương đối so với thư mục gốc `AI_SECURITY_RESEARCH_2027/`.

## Tài liệu trong bộ khởi động (tiếng Việt)

- `14_RESEARCH_STARTER_KIT_VI/01_TONG_QUAN_DE_TAI.md` — §0 (trạng thái khoa học), §2.2 (bất đối xứng lỗi), §4.3 (S-1/S-2, tiền đề A6), §5 (O1–O7, O5 vô điều kiện)
- `14_RESEARCH_STARTER_KIT_VI/02_BO_KHUNG_NGHIEN_CRU.md` — §4 (O1–O7), §5 (phát biểu RQ1–RQ5 nguyên văn), §5.1 (RQ5 có thể giết chết đề tài; H3 là kết quả âm công bố được), §6 (H1–H5), §11 (VĐ-1…VĐ-5)
- `14_RESEARCH_STARTER_KIT_VI/03_KHOANG_TRONG_VA_TINH_MOI.md` — §11 (VĐ-1…VĐ-6)
- `14_RESEARCH_STARTER_KIT_VI/07_MO_HINH_VA_HUONG_THUAT_TOAN.md` — §3 (điều kiện soundness), §6 (giả thuật APEX), §7 (`FRESH`), §9 (F-01/F-02/F-03), §10 (bảng so sánh baseline)
- `14_RESEARCH_STARTER_KIT_VI/08_PHUONG_AN_DU_LIEU.md` — §7.3 (mối đe dọa "kết luận âm không có thông tin"), §8 (chỉ số fidelity)
- `14_RESEARCH_STARTER_KIT_VI/09_PHUONG_PHAP_NGHIEN_CRU.md` → đường dẫn thực tế: `14_RESEARCH_STARTER_KIT_VI/09_PHUONG_PHAP_NGHIEN_CRU.md` — §6 (mười quy tắc, chỉ số chính), §7 (giao thức baseline), §8 (thống kê), §9 (artefact, harness), §10.3 (kill criteria như tiền đăng ký), §11 (liêm chính học học), VĐ-10…VĐ-14
- `14_RESEARCH_STARTER_KIT_VI/18_TIEU_CHI_DANH_GIA_TIEN_DO.md` — §2 (chỉ số chính), §5.1 (giao thức baseline), §5.3 (baseline không hỗ trợ nhãn), §8 (quy tắc dừng theo RQ), §8.5.1 (ba mẫu kết luận RQ5), §9 (thống kê)
- `14_RESEARCH_STARTER_KIT_VI/12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md` — §1.3 (hai oracle độc lập), §2 (giao thức kiểm thử vi sai), §7 (phân loại lỗi), VĐ-4 (ngưỡng số bản thể hiện)
- `14_RESEARCH_STARTER_KIT_VI/_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md` — các nhánh dự phòng D-A/D-B/D-C/D-D
- `14_RESEARCH_STARTER_KIT_VI/10_KE_HOACH_15_THANG.md` — ánh xạ Tuần 4/10/12 của lộ trình gốc sang tuần của lịch 15 tháng
- `14_RESEARCH_STARTER_KIT_VI/_SUP_21_QUYET_DINH_READY.md` — checklist sẵn sàng và phán đoán READY / CONDITIONAL READY / NOT READY
- `14_RESEARCH_STARTER_KIT_VI/23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` — §2 (lịch trình và mốc chặn), §10 (trích dẫn và liêm chính học học)

## Tài liệu nền của cơ sở nghiên cứu (tiếng Anh) — nguồn thẩm quyền

- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — **§5 (tiêu chí giết K1–K5 — NGUỒN TRÍCH NGUYÊN VĂN cho §3.1)**, §1 (quyết định trong một đoạn), §2 (bằng chứng ủng hộ E1–E5), §3 (phản chứng C1–C7), §6 (trạng thái 7 cổng G1–G7), §7 (nếu mọi tiêu chí kích hoạt → D-D), §8 (cam kết rõ ràng), §9 (khối chữ ký)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` — §3 (cấu trúc D-A → D-B/C với D-D là sàn), §4 (bảng tiêu chí giết — **bản thứ hai**, khác hạn), §6 (rủi ro không thể ghi điểm số), §7 (chọn venue)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — các nhánh Alt-1a…Alt-5b; bảng quyết định; ba tài sản sống sót
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/RESEARCH_ROADMAP.md` — §2–§7 (P0–P5), §8 (đường tắc then chốt), §9 (phân bổ 1 300 giờ), §10 (mẫu checkpoint tuần), §11 (những điều không được làm)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` — §7 (RQ), §8 (H), §10 (T1–T5 trạng thái PROPOSED), §12.1 (S-1/S-2), §13 (A1–A7), §18 (hiệu chỉnh F-7/F-8/F-9), §20 (sửa tiêu chí P8), §29 (tiêu chí giết)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/READING_LIST.md` — §5 (đếm 87 mục), §6 (kỷ luật đọc), §7 (bốn bài quyết định)
- `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/ALGORITHM_REVIEW.md` — §4, §5, §6
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` — §4.1 (bảng phán đoết 5 hàng), §4.5 (đường hợp pháp để lấy TODS 2021, IFCA 2023)
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` — §6 (tuyên bố đã kiểm chứng lại), §7 (công thức tuyên bố được khuyến nghị)
- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` — GAP-05…GAP-09
- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/RESOLVED_PROBLEMS.md` — §5 (bảng được phép / không được phép tuyên bố)
- `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md` — §6 (ba nút điều khiển, năm họ đồ thị)
- `07_PUBLICATION/JOURNAL_SELECTION.md` — §5 (checks tác giả gây desk rejection), §7 (checklist xác minh bắt buộc trước khi nộp)
- `INDEPENDENT_RESEARCH_AUDIT/03_COUNTEREXAMPLES.md` — §10.2, §10.3, §11, §12

## Ghi chú về trạng thái xác minh

- **K1–K5**: trích **nguyên văn** từ `GO_NO_GO_DECISION.md` §5 — **ĐÃ XÁC MINH** (nguồn nội bộ).
- Sự **khác biệt** giữa hai bảng tiêu chí giết: **ĐÃ XÁC MINH** (đọc trực tiếp hai tài liệu).
- **Thân phận bài báo trong bản trích nguyên văn** của K1 (DOI `10.1145/3459997` "region",
  "Zou et al., TTP, VLDB 2025"): **lệch** so với các tài liệu đã xác minh sau đó
  (`10.1145/3451159`; TTP = Andre Byrd, Zenodo preprint 2026, DOI `10.5281/zenodo.20786402` /
  `10.5281/zenodo.20793383` / `10.5281/zenodo.20838847`). Xem VĐ-3.
- **Ngưỡng pass** ở ](#12-tiêu-chí-đánh-giá-và-quy-tắc-quyết-định) và
  **mẫu kết luận RQ5**: **ĐỀ XUẤT** của tài liệu này — cần tác giả xác nhận, xem
  [§10](#10-vấn-đề-cần-tác-giả-quyết-định).
- **T1–T5**: **PROPOSED — CHƯA CÓ LỜI CHỨNG MINH**. Tài liệu này không viết lời chứng minh.
