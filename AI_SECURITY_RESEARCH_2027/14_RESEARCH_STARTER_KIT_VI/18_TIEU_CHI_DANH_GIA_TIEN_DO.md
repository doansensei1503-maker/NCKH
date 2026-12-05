# 10 — THIẾT KẾ THỰC NGHIỆM VÀ QUY TRÌNH ĐÁNH GIÁ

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

## 0. Cảnh báo: tài liệu này mô tả **thiết kế**, không phải **kết quả**

> **CHƯA XÁC MINH — toàn bộ số liệu.**
>
> Tài liệu này là **đặc tả thí nghiệm**: nó nói bạn sẽ đo gì, đo như thế nào, và dừng lại
> khi nào. **Không có một phép đo nào trong đây đã được chạy.** Không có một con số nào ở đây
> là kết quả thực nghiệm của đề tài.
>
> Tương tự: các định lý **T1** (soundness), **T2** (đặc trưng không gian), **T3** (cận dưới),
> **T4** (chi phí khấu hao) và **T5** (tính cực đại của ngữ nghĩa ba giá trị) là
> **PROPOSED — CHƯA CÓ LỜI CHỨNG MINH NÀO TỒN TẠI**. Tài liệu này **không** viết lời chứng minh
> cho chúng, và cũng **không** giả định chúng đúng ở bất cứ bước đo nào.
>
> Hệ quả thực hày quan trọng nhất: **mọi ngưỡng ngăn ở đây đều là "ngưỡng đo được" chứ không
> phải "kỳ vọng về kết quả"**. Ví dụ, ngưỡng của RQ2 là *"đo được kích thước chỉ mục bằng byte
> và báo cáo nó"*, không phải *"kích thước chỉ mục phải nhỏ hơn \(X\)"*.

---

## Mục lục (Table of Contents)

- [0. Cảnh báo: tài liệu này mô tả thiết kế, không phải kết quả](#0-cảnh-báo-tài-liệu-này-mô-tả-thiết-kế-không-phải-kết-quả)
- [1. Năm câu hỏi nghiên cứu RQ1–RQ5](#1-năm-câu-hỏi-nghiên-cứu-rq1rq5)
  - [1.1. Vì sao phải gắn RQ với một phép đo cụ thể](#11-vì-sao-phải-gắn-rq-với-một-phép-đo-cụ-thể)
  - ](#12-bảng-ánh-xạ-rq-phép-đo-sản-phẩm)
- [2. Chỉ số chính: TỔNG CHI PHÍ dưới tải cố định](#2-chỉ-số-chính-tổng-chi-phí-dưới-tải-cố-định)
  - [2.1. Vì sao không phải CAR](#21-vì-sao-không-phải-car)
  - [2.2. Bộ metric đầy đủ](#22-bộ-metric-đầy-đủ)
  - ](#23-điều-kiện-hòa-vốn-thay-cho-tiêu-chí-p8-sai-f-05)
- [3. Mô hình tải thử (workload model)](#3-mô-hình-tải-thử-workload-model)
  - [3.1. Bốn tính chất bắt buộc của tải](#31-bốn-tính-chất-bắt-buộc-của-tải)
  - [3.2. Cấu trúc tải truy vấn](#32-cấu-trúc-tải-truy-vấn)
  - ](#33-thứ-tự-chèn-tôpông-và-đối-địch)
- [4. Quy tắc thực nghiệm mười điều](#4-quy-tắc-thực-nghiệm-mười-điều)
  - [4.1. Hạt giống cố định và được ghi log](#41-hạt-giống-cố-định-và-được-ghi-log)
  - [4.2. Bản thể hiện, phương sai, và loại trừ khởi động](#42-bản-thể-hiện-phương-sai-và-loại-trừ-khởi-động)
  - [4.3. Độ trễ p50/p95/p99 và vùng đuôi](#43-độ-trễ-p50p95p99-và-vùng-đuôi)
  - [4.4. Kích thước chỉ mục bằng byte và bộ nhớ](#44-kích-thước-chỉ-mục-bằng-byte-và-bộ-nhớ)
- [5. Giao thức báo cáo theo từng baseline](#5-giao-thức-báo-cáo-theo-từng-baseline)
  - [5.1. Bảng giao thức chính](#51-bảng-giao-thức-chính)
  - [5.2. Giải thích từng dòng](#52-giải-thích-từng-dòng)
  - [5.3. Bốn baseline không hỗ trợ nhãn](#53-bốn-baseline-không-hỗ-trợ-nhãn)
  - [5.4. Quy tắc công bằng khi cài baseline](#54-quy-tắc-công-bằng-khi-cài-baseline)
- [6. Các chiều scaling](#6-các-chiều-scaling)
- [7. Ma trận ablation](#7-ma-trận-ablation)
- [8. Quy tắc dừng cho từng RQ](#8-quy-tắc-dừng-cho-từng-rq)
- [9. Thống kê: bốn công cụ theo đúng thứ tự ưu tiên](#9-thống-kê-bốn-công-cụ-theo-đúng-thứ-tự-ưu-tiên)
- [10. Bài tập (10 bài, kèm đáp án)](#10-bài-tập-10-bài-kèm-đáp-án)
- [11. Vấn đề cần tác giả quyết định](#11-vấn-đề-cần-tác-giả-quyết-định)
- [Nguồn tham khảo](#nguồn-tham-khảo)

---

# 1. Năm câu hỏi nghiên cứu RQ1–RQ5

## 1.1. Vì sao phải gắn RQ với một phép đo cụ thể

Một câu hỏi nghiên cứu mà không gắn với một phép đo cụ thể là một **ý định**, không phải một
câu hỏi. Vấn đề này đã xảy ra trong dự án: `SUCCESS_CRITERIA.md` có tiêu chí P8
("không bao giờ tốn hơn brute force") — và tiêu chí đó **sai về mặt toán học** (mọi chỉ mục đều
tốn thời gian xây dựng), đồng thời **không kiểm tra được** (không nói đo cái gì).

Vì vậy, ở đây mỗi RQ được gắn với **ba thứ**: một phép đo, một sản phẩm (artefact), và một
**quy tắc dừng** (khi nào thôi và viết gì).

## 1.2. Bảng ánh xạ RQ → phép đo → sản phẩm

Các phát biểu RQ1–RQ5 dưới đây được lấy **nguyên văn** từ `02_BO_KHUNG_NGHIEN_CRU.md` §5
(nguồn: `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` §7).
**Không sửa, không diễn giải lại, không bổ sung.**

| # | Phát biểu RQ (nguyên văn) | Phép đo | Sản phẩm | Quy tắc dừng |
|---|---|---|---|---|
| **RQ1** | *"Ngữ nghĩa nào cho phép một chỉ mục **chứng nhận âm tính** mà vẫn **một phần** dưới ràng buộc nhãn?"* | Phân tích 4 họ chính sách (`Singletons ⊂ Conjunctive ⊂ Monotone`, `Regular` tách rời) trên cùng một bộ chỉ mục; kiểm tra điều kiện soundness cho từng họ | `PAPER/semantics.md` + ma trận bốn họ × bốn trục | Xem ](#81-rq1-ngữ-nghĩa-nào-cho-phép-chứng-nhận-âm-tính) |
| **RQ2** | *"Chỉ mục đó **phải lớm cỡ nào**? (cận dưới không gian)"* | Kích thước chỉ mục **bằng byte** và **bằng byte/đỉnh**, trên 5 họ đồ thị × dải \(\sigma\) × dải tỉ lệ khả đạt | Bảng không gian + đường biên Pareto không gian–thời gian | Xem ](#23-điều-kiện-hòa-vốn-thay-cho-tiêu-chí-p8-sai-f-05) |
| **RQ3** | *"Có thể bảo trì nó với chi phí **khấu hao** dưới chỉ-chèn không, và với chi phí mỗi lần chèn bao nhiêu?"* | Chi phí chèn theo thời gian, trên **hai** thứ tự chèn (tôpông và đối địch); đo cả chi phí xây dựng | Đường cong chi phí chèn theo thời gian | Xem ](#23-điều-kiện-hòa-vốn-thay-cho-tiêu-chí-p8-sai-f-05) |
| **RQ4** | *"Tỉ lệ chứng nhận vắng mặt đạt được trong thực tế là bao nhiêu, và so với duyệt brute-force thì tổng chi phí ra sao?"* | **Tổng chi phí dưới tải cố định** (chỉ số chính) + CAR + `UNKNOWN rate` + điểm hòa vốn | Bảng tổng chi phí theo baseline; đường biên break-even | Xem ](#84-rq4-tỉ-lệ-chứng-nhận-vắng-mặt-và-tổng-chi-phí) |
| **RQ5** | *"**Thuộc tính soundness có sống sót qua tích sản nhãn không?** — tức tính chất "tập khả đạt nhỏ" khiến BFL khả thi có còn giữ được khi tập khả đạt trở thành *một họ* chỉ mục theo tập nhãn không?"* | **Kích thước antichain** đo được trên DAG có nhãn, theo 5 họ đồ thị × dải kích thước tích số nhãn | Bảng kích thước antichain + phán đoán D-C hay không | Xem ](#23-điều-kiện-hòa-vốn-thay-cho-tiêu-chí-p8-sai-f-05) |

> **Ghi chú về RQ5.** Đây là câu hỏi **có thể giết chết đề tài**. Nó được thiết kế cố ý là một
> câu hỏi nghiên cứu, không phải một giả định. `02_BO_KHUNG_NGHIEN_CRU.md` §5.1 nói rõ: nếu
> RQ5 trả lời "không", đóng góp kiến tạo của đề tài **rỗng**, và chỉ còn lại kết quả đặc trưng hóa
> (nhánh D-C). Xem `_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md` §5(d) để biết cách báo cáo kết quả âm mà không
> nói quá.

> **Ghi chú về RQ2.** Trong bảng trên, tôi đã để nguyên chữ "phải lớm cỡ nào" — đây là lỗi
> chính tả **có sẵn trong tài liệu nguồn** (`02_BO_KHUNG_NGHIEN_CRU.md` §5, dòng RQ2: *"Chỉ mục đó
> **phải lớm cỡ nào**?"*; và `FINAL_RESEARCH_FRAMEWORK.md` §7 dùng *"phải lớn cỡ nào"*).
> Vì nhiệm vụ là dùng **nguyên văn** các phát biểu đã có, tôi giữ nguyên và ghi chú ở đây.
> **Xem [§11](#11-vấn-đề-cần-tác-giả-quyết-định) VĐ-1.**

---

# 2. Chỉ số chính: TỔNG CHI PHÍ dưới tải cố định

## 2.1. Vì sao không phải CAR

**CAR** (*Certified Absence Rate*) là tỉ lệ truy vấn được chứng nhận `FALSE` **mà không phải duyệt
đồ thị**. Nó là một đóng góp **định nghĩa** quan trọng (GAP-06) và **phải được báo cáo**.

Nhưng nó **không** được dùng làm chỉ số chính, và lý do rất cụ thể:

Xét một monitor gần như **không** chứng nhận gì. CAR của nó ≈ 0. Trực giác nói "đó là thất bại".
Nhưng thực tế, một monitor không chứng nhận gì **không nhất thiết là tệ** — nó chỉ cung cấp
ít giá trị chứng nhận, và có thể vẫn **rẻ hơn** một monitor khác về tổng chi phí. Với CAR làm
chỉ số chính, bạn sẽ **tối ưu sai**: để tăng CAR, hệ thống sẽ chứng nhận nhiều hơn, kể cả khi
việc chứng nhận đó đắt hơn nhiều so với việc duyệt thẳng.

Còn tổng chi phí dưới tải cố định thì trả lời đúng câu hỏi: *"phương pháp nào rẻ hơn trên
cùng một tải?"*.

**Định nghĩa 2.1 (Tổng chi phí dưới tải cố định).** Với một tải truy vấn cố định \(W\) (một tập
truy vấn **đã chọn trước**, không phụ thuộc vào phương pháp), tổng chi phí của phương pháp \(M\)
là:

\[
\text{TotalCost}(M) \;=\; \text{Build}(M) \;+\; \sum_{v \in \text{insertions}} \text{Update}_v(M) \;+\; \sum_{q \in W} \text{QueryTime}(q, M)
\]

**Điểm then chốt về tính công bằng:** \(W\) phải là **cùng một tập** cho mọi phương pháp, và
phải được **chọn trước khi** đo. Nếu bạn chọn \(W\) sau khi nhìn kết quả, bạn đã hỏng phép so
sánh.

**Cách trình bày trong bài báo** (câu này nên dùng gần như nguyên văn):

> *"Our **primary metric** is total cost under a fixed query workload. We also report the
> **Certified Absence Rate (CAR)**, the fraction of queries answered `FALSE` **without graph
> traversal**; CAR explains the **mechanism** behind the primary metric, but is not itself an
> objective to maximise — a monitor that certifies almost nothing has CAR ≈ 0, which looks like
> failure even when the monitor is excellent."*

**Và bảng số liệu phải có `UNKNOWN rate`.** Đây là **cái giá của bảo đảm soundness**. Không có
`UNKNOWN rate`, con số CAR **không diễn giải được**: bạn không biết CAR thấp là do soundness
hay do thiết kế. Một `UNKNOWN rate` cao kèm CAR thấp nghĩa là "chỉ mục không chứng nhận được
gì cả"; một `UNKNOWN rate` thấp kèm CAR thấp nghĩa là "chỉ mục đã cố chứng nhận và thất bại".

## 2.2. Bộ metric đầy đủ

| Metric | Định nghĩa | Vai trò |
|---|---|---|
| **Tổng chi phí dưới tải cố định** | build + cập nhật khấu hao + truy vấn cho **toàn bộ** tải | **★ CHỈ SỐ CHÍNH** |
| **CAR** | tỉ lệ truy vấn trả `FALSE` **không** duyệt đồ thị | cơ chế giải thích |
| **`UNKNOWN rate`** | tỉ lệ truy vấn trả `UNKNOWN` | **cái giá của bảo đảm soundness** |
| **Soundness rate** | tỉ lệ câu trả lời `FALSE` **đúng**; **phải bằng 1,0** | **ràng buộc cứng, không phải chỉ số tối ưu** |
| **Độ trễ truy vấn `TRUE`** | thời gian cho truy vấn thực sự thỏa mãn | tính đầy đủ của chỉ mục |
| **Độ trễ truy vấn `FALSE`** | thời gian cho truy vấn được chứng nhận | **chi phí của chứng nhận** |
| **Độ trễ truy vấn `UNKNOWN`** | thời gian cho truy vấn không kết luận | phải báo cáo riêng |
| **Chi phí / kích thước chứng nhận** | kích thước đối tượng chứng nhận và chi phí kiểm tra | mặt vận hành của GAP-09 |
| **Điểm hòa vốn** (break-even) | cấu hình mà tại đó tổng chi phí bằng DFS | so sánh hiệu quả có thể bị bác bỏ |
| **Không gian chỉ mục** | byte và byte/đỉnh | tuyên bố về không gian (RQ2) |
| **Thời gian xây dựng** | thời gian dựng chỉ mục từ đầu | bắt buộc, tách riêng |
| **Chi phí cập nhật khấu hao** | chi phí mỗi lần chèn đo được | tuyên bố H4/RQ3 |
| **Đường biên Pareto không gian–thời gian** | **đường cong** trên tham số đánh đổi nội bộ | không phải một điểm |
| **Fidelity** | mức cấu trúc phụ thuộc mà bộ sinh tổng hợp tái tạo lại | **cấp phép** cho các tuyên bố tổng hợp |

> **Về `Soundness rate` phải bằng 1,0.** Đây là **ràng buộc**, không phải chỉ số tối ưu. Nếu
> `Soundness rate` < 1,0 thì mọi con số còn lại trong bảng **không có nghĩa** — vì chỉ mục đã
> sai. Một âm tính giả (false negative) làm hỏng mọi tuyên bố về CAR và về chi phí chứng nhận.

## 2.3. Điều kiện hòa vốn — thay cho tiêu chí P8 sai (F-05)

`SUCCESS_CRITERIA.md` P8 ("never costs more than brute force") là **sai** khi phát biểu đó:
bất kỳ chỉ mục nào cũng có chi phí xây dựng, nên ở quy mô nhỏ nó luôn tốn hơn.

**Điều kiện thay thế (đề xuất đã được ghi nhận — cần tác giả xác nhận, xem VĐ-2):**

\[
T_{\text{build}} \;+\; \sum_{v} c_{\text{update}}(v) \;+\; \lvert Q\rvert \cdot T_q \;<\; \lvert Q\rvert \cdot T_{\text{DFS}}
\]

Nói bằng lời: APEX thắng khi tổng chi phí (xây + cập nhật + truy vấn) **nhỏ hơn** chi phí
duyệt brute-force trên cùng tải. Đây là **điều kiện có thể bị bác bỏ** — và việc nó có thể bị
bác bỏ **không** làm hỏng bài báo, miễn là bạn báo cáo điểm hòa vốn trung thực.

---

# 3. Mô hình tải thử (workload model)

## 3.1. Bốn tính chất bắt buộc của tải

Một tải thử mà chỉ gồm "các cặp đỉnh ngẫu nhiên" là **vô dụng** — nó không kích thích được
đóng góp của đề tài. Tải phải có bốn tính chất sau:

| # | Tính chất | Vì sao | Cách hiện thực |
|---|---|---|---|
| **1** | **Hình dạng tác tử** (agent-shaped) | Nếu tải không giống tác tử, kết luận không nói được gì về tác tử | Truy vấn lấy từ các cặp (nguồn, đích) **có thật** trong dấu vết tác tử: bước đọc dữ liệu → bước gọi công cụ → bước gửi ra ngoài |
| **2** | **Chỉ-chèn** (append-only) | Toàn bộ vấn đề về tính tươi (`FRESH`) là về **thứ tự chèn** | Tải gồm một chuỗi lần chèn xen kẽ với các lần truy vấn |
| **3** | **Tương quan nhãn** (label-correlated) | Nhãn i.i.d. làm tích số nhãn mất kiểm soát; chính sách hành xử kỳ lạ | Nhãn gán theo **hồ sơ nhãn** (label profile), với tham số mức tương quan |
| **4** | **Chính sách thay đổi** (policy-varying) | `FRESH(s, P)` phụ thuộc chính sách; đánh giá với một chính sách cố định sẽ bỏ sót lớp lỗi | Mỗi truy vấn lấy một chính sách ngẫu nhiên từ dải tính chọn lọc đã định nghĩa |

> **Điểm 3 là mấu chốt.** `08_PHUONG_AN_DU_LIEU.md` §7.3 nói thẳng: nếu bạn sinh đồ thị tổng hợp
> với nhãn **i.i.d.** và đo ra antichain bị thổi phồng, thì kết luận "ràng buộc nhãn phá hủy chế
> độ sound-partial" **không có thông tin gì** — vì đồ thị của bạn không giống đồ thị tác tử.
> Rất có thể trong đồ thị tác tử thật, tương quan nhãn mạnh làm antichain **nhỏ hơn**, và kết
> luận của bạn **sai theo hướng đối lập**. Vì vậy, nếu bạn không có đồ thị tác tử thật, bài báo
> **phải** nói đây là một mối đe dọa độ tin cậy (threat to validity).

## 3.2. Cấu trúc tải truy vấn

Tải \(W\) được chia thành bốn phân khúc, **tỉ lệ cố định và công bố**:

| Phân khúc | Ý nghĩa | Tỉ lệ đề xuất |
|---|---|---|
| **Q-sat** | Truy vấn có đường đi thỏa mãn chính sách (trả `TRUE`) | 10 % |
| **Q-cert** | Truy vấn không có đường đi thỏa mãn, **nhưng** có đường đi không thỏa mãn (ứng viên chứng nhận) | 40 % |
| **Q-abs** | Truy vấn không có đường đi nào từ nguồn tới đích (không ứng viên) | 40 % |
| **Q-dun** | Truy vấn "được biết là khó" — nguồn/đích gần nhau trong cấu trúc, chính sách chọn lọc cao | 10 % |

**Vì sao cần bốn phân khúc:** nếu tải chỉ gồm `Q-sat`, bạn đo một chỉ mục trả `TRUE` — không
có gì về chứng nhận. Nếu chỉ gồm `Q-abs`, bạn đo một chỉ mục toàn `FALSE` — nguy hiểm. Tỷ lệ
40/40 giữa `Q-cert` và `Q-abs` là điểm cân bằng để CAR và `UNKNOWN rate` đều có ý nghĩa.

> **Lưu ý:** các tỉ lệ trên là **ĐỀ XUẤT** (lựa chọn thiết kế của tác giả), không phải quy ước
> từ văn học. Bạn phải **công bố** chúng và **giải thích** lý do, vì reviewer sẽ hỏi.

## 3.3. Thứ tự chèn: tôpông và đối địch

Đây là chiều đánh giá **quan trọng nhất** và thường bị bỏ sót nhất.

| Chế độ | Định nghĩa | Nó bắt lỗi gì |
|---|---|---|
| **Tôpông** (topological) | Cha luôn được chèn trước con | Lỗi cơ bản về tính toàn vẹn của tóm tắt |
| **Đối địch** (adversarial) | Cố tình **trì hoãy** việc chèn một đỉnh cho tới khi nó **đóng** một đường đi thỏa mãn vốn trước đó vắng mặt | Tấn công có mục tiêu vào cơ chế `FRESH` |

Cơ chế `FRESH` trong `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §7 là nơi dễ hỏng nhất của thiết kế.
Chế độ đối địch chính là "đòn tấn công có mục tiêu" vào đúng chỗ đó.

**Hãy dùng chế độ đối địch như một hàng riêng trong bảng kết quả.** Đó là hàng thuyết phục nhất
trong bài báo: nó cho thấy bạn đã **cố** phá soundness của chính hệ thống mình.

---

# 4. Quy tắc thực nghiệm mười điều

Đây là các yêu cầu từ `FINAL_RESEARCH_FRAMEWORK.md` §18 (hiệu chỉnh F-9). Chúng là **điều kiện
để so sánh có ý nghĩa**, không phải "khuyến nghị".

| # | Quy tắc | Vì sao | Cách làm |
|---|---|---|---|
| **1** | **Hạt giống cố định và được ghi log** | Người đọc phải tái lập được chính xác | Một tệp `seeds.json` ghi seed cho từng bản thể hiện; **commit seed cùng kết quả** |
| **2** | **≥ 5 bản thể hiện ngẫu nhiên** cho mỗi cấu hình | Một bản thể hiện **là một mẫu**; phương sai giữa các bản thể hiện **là** thanh sai | ≥ 5, **tốt hơn là 10**. Báo cáo giá trị đơn vị **và** độ lệch |
| **3** | **Báo cáo phương sai**, không chỉ trung bình | Một trung bình không cho biết có bao nhiêu bản thể hiện tệ | Báo cáo trung vị, p25/p75, khoảng tin cậy |
| **4** | **Loại trừ lượt khởi động** (warm-up exclusion) | Lần chạy Python đầu chậm hơn nhiều (biên dịch, cấp phân bộ nhớ) | Chạy \(w\) lượt khởi động không ghi lại; đo \(n\) lượt sau đó |
| **5** | **Đo p99, không chỉ trung bình** | Monitor có đuôi không bị chặn là một **vector từ chối dịch vụ**; reviewer bảo mật **sẽ** hỏi | Báo cáo p50, p95, p99, max |
| **6** | **Harness kiểm chứng vi sai chạy như một giai đoạn lặp lại** | Lỗi soundness xuất hiện khi bạn thêm tính năng | Chạy harness trên **mỗi** commit; báo cáo tổng số bản thể hiện tích lũy trong bài báo |
| **7** | **Mọi metric báo cáo theo một hàm của các biến** | Một điểm đơn lẻ không cho biết hành vi | Xem [§6](#6-các-chiều-scaling) |
| **8** | **Đo cả chi phí xây dựng** và chi phí cập nhật | Chỉ mục hoàn hảo nhưng xây 10 giờ thì không dùng được | Báo cáo riêng, không gộp |
| **9** | **Đo kích thước chỉ mục bằng byte** | Bài khác dùng byte; so sánh phải cùng đơn vị | `sys.getsizeof` hoặc `tracemalloc` |
| **10** | **Cùng máy, cùng cấu hình** cho mọi baseline | So sánh hai hệ thống trên hai máy là vô nghĩa | Ghi CPU, RAM, phiên bản Python, hệ điều hành, flag trình biên dịch |

**Về quy tắc 2 — điểm cần nhấn mạnh nhất.** "≥ 5 bản thể hiện" nghĩa là: với mỗi cấu hình
(kích thước × tỉ lệ khả đạt × tính chọn lọc chính sách × phương pháp), bạn chạy **ít nhất 5**
đồ thị **khác nhau** (khác seed), và mỗi đồ thị là **một quan sắc độc lập**.

Vì sao một bản thể hiện là một mẫu? Vì một đồ thị ngẫu nhiên có "độ khó riêng". Đo trên một
đồ thị là đo **đồ thị đó**, không phải **phương pháp**. Muốn nói về phương pháp, bạn cần phân phối.

**Hệ quả thực tế:** bạn sẽ có **rất nhiều** số. 10 cấu hình × 10 bản thể hiện × 7 phương
pháp = 700 lần chạy. Đó là lý do quy tắc 4 và quy tắc 6 là bắt buộc chứ không phải tiện lợi.

## 4.1. Hạt giống cố định và được ghi log

Cấu trúc tệp `seeds.json` tối thiểu:

```json
{
  "global_seed": 20261207,
  "date": "2026-12-07",
  "configurations": [
    {
      "config_id": "V1000_RR01_PS10",
      "graph_family": "layered_agent",
      "n_vertices": 1000,
      "sigma": 4,
      "reachability_ratio": 0.01,
      "policy_selectivity": 0.10,
      "insertion_order": "topological",
      "instance_seeds": [101, 202, 303, 404, 505, 606, 707, 808, 909, 1010]
    }
  ]
}
```

**Quy tắc bất di bất dịch:** *cùng một `config_id` phải cho ra cùng một bộ đồ thị, bất kể bạn chạy
khi nào, trên máy nào.* Nếu bạn thay đổi mã bộ sinh, `config_id` phải **đổi phiên bản** (ví dụ
`V1000_RR01_PS10_v2`) — nếu không, kết quả cũ và mới không còn so sánh được.

## 4.2. Bản thể hiện, phương sai, và loại trừ khởi động

**Kích thước mẫu.** Quy tắc 2 nói "≥ 5". Tài liệu này **đề xuất 10** cho các cấu hình trung
tâm của RQ4 (nơi so sánh phương pháp là trọng tâm) và **5** cho các cấu hình quét rộng của
RQ2/RQ3/RQ5 (nơi bạn cần phủ nhiều điểm hơn là phân tích sâu).

**Phương sai.** Báo cáo **đồ thị**, không chỉ đường:
- Với \(n = 5\): báo cáo **từng giá trị** (bảng hoặc strip plot) + trung vị.
- Với \(n = 10\): trung vị + p25/p75 + khoảng tin cậy bootstrap 95 %.

**Loại trừ khởi động.** Quy tắc cụ thể:
- Chạy **1 vòng** warm-up toàn bộ tải, **không** ghi lại.
- Lý do: lần đầu tiến trình Python biên dịch bytecode, cấp phân bộ nhớ cho interpreter, và
  cache hệ thống tệp lạnh.
- **Ghi số warm-up vào bài báo** (ví dụ "1 warm-up pass excluded"), vì đó là thông tin mà
  người tái lập cần.

## 4.3. Độ trễ p50/p95/p99 và vùng đuôi

Báo cáo **bốn phân vị** cho mỗi ô:

| Phân vị | Dùng để nói gì |
|---|---|
| **p50** | trải nghiệm điển hình |
| **p95** | trải nghiệp xấu thường gặp |
| **p99** | **đuôi — vùng mà reviewer bảo mật sẽ nhìn** |
| **max** | trường hợp xấu nhất đã quan sát |

**Về p99:** một monitor có đuôi không bị chặn là một **vector từ chối dịch vụ** (denial-of-service
vector). Đây không phải chi tiết thẩm mỹ — nó là một câu hỏi tuân thủ mà reviewer bảo mật sẽ hỏi,
và câu trả lời "chúng tôi chỉ báo cáo trung bình" là câu trả lời **không đạt**.

**Cách đo đúng:** dùng `time.perf_counter_ns()` (độ phân giải nanosecond, không bị điều chỉnh
đồng hồ). Mỗi lần đo là **một truy vấn**, lặp lại đủ nhiều lần để có ≥ 1000 mẫu cho mỗi
phân khúc.

**Cảnh báo về nhiễu hệ thống:** nếu chạy trên một máy có nhiều việc khác, p99 sẽ là nhiễu chứ
không phải tính chất của thuật toán. Hãy đo trên máy tĩnh, và **ghi lại** điều kiện đó.

## 4.4. Kích thước chỉ mục bằng byte và bộ nhớ

**Kích thước chỉ mục.** Đo bằng byte, không bằng "số phần tử". Cụ thể:

```python
import sys
from collections import Counter

def deep_sizeof(obj, seen=None):
    """Kích thước byte thực sự của một cấu trúc, tính cả phần tử bên trong."""
    if seen is None:
        seen = set()
    oid = id(obj)
    if oid in seen:
        return 0
    seen.add(oid)
    size = sys.getsizeof(obj)
    if isinstance(obj, dict):
        size += sum(deep_sizeof(k, seen) + deep_sizeof(v, seen)
                    for k, v in obj.items())
    elif isinstance(obj, (list, tuple, set, frozenset)):
        size += sum(deep_sizeof(i, seen) for i in obj)
    return size
```

**Bộ nhớ (RAM).** Đo bằng `tracemalloc`:
```python
import tracemalloc
tracemalloc.start()
idx = ApexIndex(graph)
snap = tracemalloc.take_snapshot()
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
```
Báo cáo cả **current** (đang dùng) và **peak** (đỉnh khi xây).

**Đừng quên chi phí của chính việc đo.** `tracemalloc` làm chậm thời gian chạy. Vì vậy:
- **Đo thời gian và đo bộ nhớ ở hai lần chạy tách biệt.**
- Nếu buộc phải đo cùng lúc, ghi rõ trong bài báo rằng số thời gian bị ảnh hưởng bởi
  profiler — và **đừng** so sánh trực tiếp số thời gian đó với số của baseline không bị
  ảnh hưởng.

---

# 5. Giao thức báo cáo theo từng baseline

`FINAL_RESEARCH_FRAMEWORK.md` §18 (hiệu chỉnh F-8) nói: *"For each baseline, the following
**must** be reported, or the comparison is inconclusive."* Đây là **bảng hợp đồng** — dùng nó như
một checklist khi viết phần đánh giá.

## 5.1. Bảng giao thức chính

| Baseline | Số liệu **bắt buộc** phải báo cáo | Ghi chú thêm |
|---|---|---|
| **Brute-force DFS** | Tổng chi phí cho **toàn bộ** tải truy vấn; chi phí mỗi truy vấn | Đây là **oracle** và là **điểm hòa vốn**. Phải viết **độc lập** với chỉ mục — xem `12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md` |
| **DLCR** (PVLDB 2022) | Thời gian xây dựng; **kích thước chỉ mục bằng byte**; độ trễ truy vấn; độ trễ cập nhật | Là chỉ mục đầy đủ động có ràng buộc nhãn — **trục không gian**. Không gian \(O(\lvert V\rvert\lvert E\rvert)\) |
| **SEA 2025** | Như trên, **cộng thêm bề rộng đồ thị** \(w(G)\) mà nó phụ thuộc vào | **So sánh nguy hiểm nhất** — có truy vấn \(O(1)\). Phải cài đúng phân rã chuỗi của nó |
| **Landmark** (SIGMOD 2017) | Tỉ lệ dương giả của nó; và việc nó **không thể** chứng nhận phủ định | Là **phản ví dụ cụ thể** cho phân biệt dương giả/âm giả. Phải nói rõ: `false` của nó **không** mang thông tin chứng nhận |
| **GRAIL** (PVLDB 2010) | Cùng bộ metric; **cộng tỉ lệ âm giả** | Chỉ mục một phần theo cây phủ; âm giả là hướng hỏng của nó. Cần **đặc biệt** cẩn thận khi báo cáo "âm giả" |
| **DAGGER** (2013) | Cùng bộ metric | Thứ tự ưu tiên thấp — `ALGORITHM_REVIEW.md` §5 nói *"weak relevance"* |
| **DBL** (2021) | Cùng bộ metric | Thứ tự ưu tiên thấp |
| **Bounded-hop DFS** | **Tỉ lệ âm giả** | "Lượng định cái giá của lựa chọn rẻ không sound". Gần như miễn phí để cài, và làm cho lập luận soundness **cụ thể** khi đặt cạnh nhau |
| **APEX (đề tài)** | Toàn bộ bộ metric ở [§2.2](#22-bộ-metric-đầy-đủ), **cộng** tỉ lệ `UNKNOWN` | Tỉ lệ `UNKNOWN` là thứ **phân biệt** APEX với DLCR |

## 5.2. Giải thích từng dòng

**DLCR (PVLDB 2022).** Đây là đối chiếu **quan trọng nhất về mặt không gian**: chỉ mục đầy đủ
động có ràng buộc nhãn. Nếu APEX thắng DLCR về không gian nhưng thua về thời gian truy vấn,
đó là một kết quả **thành thật và có giá trị** — không phải thất bại.

**SEA 2025.** Bản incremental reachability index của Bulteau et al. — động, chỉ-chèn, nhưng
**không có nhãn** và **đầy đủ**. Vì không có nhãn, nó **không trả lời được** truy vấn có ràng buộc
nhãn. Bạn vẫn phải báo cáo nó, vì nó là "đối thủ động mạnh nhất", nhưng **phải nói rõ** nó
đang trả lời một câu hỏi **khác** (khả đạt thuần), và so sánh phải được ghi nhãn là so sánh
trên **cùng cơ sở đồ thị, khác ngữ nghĩa truy vấn**.

**Landmark (SIGMOD 2017).** Đây là baseline **quan trọng về mặt khái niệm**, không phải về mặt
hiệu năng. Landmark duy trì một "vùng không sai dương", nên nó **không thể** dùng để chứng nhận
vắng mặt. Bạn phải báo cáo tỉ lệ dương giả của nó, và **chỉ ra** rằng `false` của nó không
mang thông tin chứng nhận. Đây là bằng chứng **thực nghiệm** cho phân biệt dương giả/âm giả
mà toàn bộ framing của đề tài dựa vào.

**GRAIL (PVLDB 2010).** GRAIL dùng cây phủ (tree-cover) — đây là nguồn gốc của vấn đề âm tính
giả mà đề tài phải tránh. Khi báo cáo GRAIL, **phải** báo cáo tỉ lệ âm giả của nó, và phải
**không** dùng `false` của nó làm sự thật đối chứng.

**DAGGER (2013) và DBL (2021).** Cả hai là baseline động **không có nhãn**. Chúng ở thứ tự ưu
tiên thấp theo `ALGORITHM_REVIEW.md` §5. Nếu thời gian thu hẹp, hãy cài theo thứ tự:
**brute-force DFS → DLCR → SEA 2025 → Landmark**, vì hai cái đầu quyết định tuyên bố của bài.

**Bounded-hop DFS.** Gần như miễn phí để cài (giới hạn số bước DFS), nhưng giá trị cao: nó
cho thấy **cái giá của việc chọn lựa chọn rẻ mà không sound**. Một hàng so sánh có bounded-hop
biến lập luận "soundness có giá" từ khẩu hiệu thành **phép đo**.

**APEX.** Cột cuối cùng là cột **duy nhất** có `UNKNOWN rate`. Bất kỳ baseline nào cũng không có
nó — vì chúng đều **đầy đủ** (trừ Landmark và bounded-hop, vốn không có khái niệm `UNKNOWN`).

Đây là **điểm mấu chốt để nói thẳng trong bài báo**: sự khác biệt không phải "chúng tôi nhanh
hơn" — nó là **"chúng tôi có thể nói 'không' một cách có chứng nhận, và nói 'không biết' khi
không chắc"**. Một chỉ mục đầy đủ **không thể** nói "không biết" — nó buộc phải trả lời, và
đó chính là lý do nó tốn \(O(\lvert V\rvert\lvert E\rvert)\).

## 5.3. Bốn baseline không hỗ trợ nhãn

Đây là một điểm thực hành mà người mới hay bỏ sót: **SEA 2025, DAGGER, DBL và (về mặt nhãn)
IFCA không hỗ trợ truy vấn có ràng buộc nhãn.**

Bạn **không được** lặng lẽ bỏ chúng khỏi bảng so sánh rồi báo cáo "APEX thắng 5/5 baseline".
Đó là so sánh thiên lệch (strawman baseline) và reviewer sẽ bắt.

Có ba cách xử lý hợp lệ, theo thứ tự ưu tiên:

1. **Báo cáo chúng trên cùng cơ sở đồ thị với nhãn bị bỏ qua**, và ghi rõ trong chú thích
   bảng: *"SEA 2025 / DAGGER / DBL do not support label-constrained queries; they are reported
   on the same graphs with the label constraint dropped, to indicate the cost of the label
   layer."* — Đây là cách **trung thực nhất** và nó cho thấy **giá của lớp nhãn**.
2. **Báo cáo chúng ở một bảng riêng** ("baselines without label support"), tách khỏi bảng
   chính, và nói rõ lý do tách.
3. **Không báo cáo**, nhưng **phải nói rõ** trong phần "đánh giá" rằng bạn đã loại trừ chúng
   và vì sao. Tốt hơn nhiều so với im lặng.

> **Khuyến nghị:** phương án 1. Nó biến một hạn chế thành một phát hiện: *"lớp nhãn làm tăng
> chi phí bao nhiêu?"*

## 5.4. Quy tắc công bằng khi cài baseline

Khi bạn cài lại một baseline, **phải** nói rõ trong bài báo:

| Câu hỏi phải trả lời | Ví dụ trả lời tốt |
|---|---|
| Bạn dùng **mã gốc** hay **cài lại**? | Với DLCR và SEA 2025, ưu tiên mã gốc nếu có. Với Landmark, GRAIL, DAGGER, DBL — nói rõ mã gốc có sẵn / không |
| Cài lại có được **hiệu chuẩn** (tuned) không? | Nếu không, nói rõ — và **đừng** tinh chỉnh baseline theo hướng làm nó **chậm hơn** |
| Ngôn ngữ và phiên bản có khác nhau không? | RLC có mã Java CC0-1.0 tại `github.com/g-rpqs/rlc-index` — dùng mã gốc sẽ công bằng hơn |
| Bạn có **giới hạn tài nguyên** cho baseline không? | Không được giới hạn một baseline mà không giới hạn APEX |

**Nguyên tắc chung:** một reviewer sẽ không bao giờ đoán xem bạn đã công bằng. Hãy **tự nói**.

---

# 6. Các chiều scaling

Mọi metric phải được báo cáo như một **hàm của**, không phải tại một điểm.

| Chiều | Dải đề xuất | Vì sao chiều này quan trọng |
|---|---|---|
| **\(\lvert V\rvert\)** (số đỉnh) | 10³ → 10⁵ (thang log) | Chiều cơ bản; phải bao trùm cả vùng mà brute-force còn khả thi và vùng nó không |
| **\(\lvert E\rvert\)** (số cạnh) | theo mật độ cạnh (2×, 4×, 8× \(\lvert V\rvert\)) | Chỉ số DLCR là \(O(\lvert V\rvert\lvert E\rvert)\) — mật độ cạnh quyết định không gian của nó |
| **\(\sigma\)** (kích thước bảng chữ cái nhãn) | 2 → 8 | **★ Chiều mang tải khoa học cao nhất** — quyết định liệu sound-partiality còn sống hay không (RQ5/H1/A3) |
| **Tỉ lệ khả đạt** (reachability ratio) | 0,1 % → 50 % | Biến **chi phối** độ trễ truy vấn. CSUR §5.1: đồ thị thật có tỉ lệ rất thấp |
| **Tính chọn lọc của chính sách** (policy selectivity) | 0,1 % → 100 % | Quyết định CAR và kích thước antichain |
| **Tỉ lệ chèn** (insertion rate) | 10 %, 50 %, 100 % số đỉnh ban đầu là chèn mới | Quyết định tỉ lệ chi phí cập nhật so với chi phí xây dựng — trực tiếp phục vụ RQ3 và H4 |
| **Bề rộng đồ thị** \(w(G)\) | báo cáo như một đặc trưng của input | Bắt buộc để so sánh công bằng với SEA 2025, số chuỗi của nó phụ thuộc bề rộng |
| **Thứ tự chèn** | tôpông + đối địch | Toàn bộ vấn đề về tính tươi là về thứ tự chèn |

**Về \(\sigma\).** Đây là tham số độc lập phải xuất hiện trong **mọi** định lý. Về mặt thực
nghiệm, `08_PHUONG_AN_DU_LIEU.md` §7.3 nhấn mạnh: nếu nhãn i.i.d., tích số nhãn không kiểm soát
được, và kết luận âm về RQ5 **không có thông tin**. Vì vậy khi quét \(\sigma\), bạn phải quét
**cả hai** chế độ gán nhãn: i.i.d. (để thấy hiện tượng thô) và tương quan (để thấy hiện tượng
có thật), và **báo cáo cả hai**.

**Về họ đồ thị.** Bải báo phải cho thấy kết luận **robust trên cả năm** họ (Erdős–Rényi,
scale-free, R-MAT, preferential attachment, layered DAG kiểu tác tử). Đây là điều kiện để
chứng minh rằng đánh giá chỉ-tổng-hợp **không** quá yếu.

---

# 7. Ma trận ablation

Ablation (phân tích thành phần) trả lời: **thành phần nào của APEX đóng góp cho hiệu năng và
cho tính đúng đắn?** Mỗi hàng là một phiên bản APEX với **một** thành phần bị loại bỏ.

| # | Phiên bản | Thành phần bị loại | Kỳ vọng quan sát được | Nếu quan sát khác điều gì nghĩa |
|---|---|---|---|---|
| **A0** | **APEX đầy đủ** | — | baseline của ablation | — |
| **A1** | Không `antichain_normalise` | Chuẩn hóa antichain | Chỉ mục **to hơn nhiều**; cùng chứng minh | Nếu nhỏ hơn → `antichain_normalise` **đang loại bỏ thông tin** ⇒ **âm tính giả** (vi phạm tính siêu tập) |
| **A2** | Không kiểm tra `FRESH` | Điều kiện tươi | Trả `FALSE` **nhiều hơn**, rẻ hơn — **và sai** | Đây là **minh họa trực tiếp** cái giá của soundness. Bắt buộc phải có |
| **A3** | `FRESH` chỉ kiểm tra phiên bản đỉnh | Không kiểm tra thời điểm | Sai ở các trường hợp chèn **đối địch** | Báo cáo theo cả hai chế độ chèn — cho thấy chế độ đối địch bắt được |
| **A4** | Không chuẩn hóa `project` theo chính sách | Chiếu chính sách | Nhiều `UNKNOWN` hơn; **không** sai | Cho thấy giá trị của việc chiếu |
| **A5** | Duyệt thay vì lưu tập đích trong `members(σ)` | Vùng không dương giả | **Chậm hơn nhiều** | Cho thấy vùng không dương giả là **đóng góp hiệu năng**, không phải chi tiết triển khai |
| **A6** | `contribute` không đơn điệu (bỏ bảo toàn superset) | Đơn điệu | **Sai âm** — âm tính giả | Không dùng phiên bản này để đo hiệu năng; chỉ dùng để **minh họa lớp lỗi** |
| **A7** | Không có `UNKNOWN` (luôn trả TRUE/FALSE) | Ba giá trị | Chỉ mục **đầy đủ** về mặt hành vi; không gian \(O(\lvert V\rvert\lvert E\rvert)\) | Chứng minh **bằng thực nghiệm** rằng `UNKNOWN` là cơ chế giữ được trục "một phần" |
| **A8** | Không có chứng nhận (chỉ trả kết luận) | Đối tượng chứng nhận | Rẻ hơn một chút | Cho thấy giá của việc **kiểm chứng được** chứng nhận |

**Bốn quy tắc cho ma trận ablation:**

1. **A0 là bắt buộc** và phải báo cáo trong cùng bảng.
2. **Mỗi phiên bản phải được kiểm tra soundness** bằng harness. Nếu một phiên bản ablation
   **sai âm**, đó không phải thất bại của ablation — đó là **phát hiện** và phải được báo cáo
   như vậy.
3. **Các phiên bản cố ý sai (A2, A6) không được dùng để đo "hiệu năng"** theo nghĩa tối ưu.
   Chúng là **minh họa lớp lỗi**.
4. **Báo cáo ablation trên ít nhất hai cấu hình**: một cấu hình "thuận lợi" (đồ thị nhỏ, tỉ lệ
   khả đạt thấp) và một cấu hình "bất lợi" (đồ thị lớn, \(\sigma\) lớn).

> **Ghi chú.** Nếu một thành phần **không** tạo ra khác biệt đo được, đó là phát hiện có giá
> trị và phải được báo cáo — đừng giấu. "Chúng tôi đã thử, và thành phần X đóng góp không
> đáng kể" là thông tin thật.

---

# 8. Quy tắc dừng cho từng RQ

"Quy tắc dừng" ở đây không phải "dừng thu thập dữ liệu cho đủ" — mà là: **điều kiện khách quan
mà tại đó bạn đã có đủ bằng chứng để viết kết luận, và bạn không được viết kết luận mạnh hơn
mức đó.**

## 8.1. RQ1 — Ngữ nghĩa nào cho phép chứng nhận âm tính?

**Điều kiện dừng (objective):**

| Điều kiện | Kiểm tra được bằng gì |
|---|---|
| Cả 4 họ chính sách đã được **đặc tả** bằng văn bản (ngữ nghĩa, điều kiện thỏa mãn, hàm `project`) | `PAPER/semantics.md` tồn tại và có phần định nghĩa cho từng họ |
| Với **mỗi** họ, đã có ít nhất **một** kết quả kiểm tra soundness trên harness với **≥ 10⁵** bản thể hiện | Log harness, số bản thể hiện tích lũy ghi trong `harness/SPEC.md` |
| Ma trận 4 họ × 4 trục đã điền, với **mỗi ô** có một nguồn (định lý, phép đo, hoặc "chưa biết") | Bảng trong `PAPER/semantics.md` |
| Điều kiện `FRESH(s, P)` đã có **định nghĩa chính thức** và **chi phí được tuyên bố** | `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §7 → bản đặc tả cuối cùng |

**Điều kiện dừng nghĩa là:** khi cả 4 dòng trên đều đạt, bạn **được phép** viết phát biểu RQ1.
Bạn **không** được viết phát biểu RQ1 trước khi cả 4 dòng đạt — kể cả khi bạn "tin" là mình
đã hiểu.

**Về T1:** RQ1 **không** đòi hỏi T1 phải chứng minh. T1 là **PROPOSED**. RQ1 được trả lời bằng
**đặc tả + kiểm chứng thực nghiệm**, không bằng lời chứng minh. Nếu bạn viết "T1 chứng minh
rằng…", bạn đã viết sai.

## 8.2. RQ2 — Chỉ mục đó phải lớn cỡ nào?

**Điều kiện dừng:**

| Điều kiện | Kiểm tra được bằng gì |
|---|---|
| Kích thước chỉ mục đã đo bằng **byte** trên **≥ 5 cấu hình** mỗi họ đồ thị (≥ 25 cấu hình) | Bảng byte + byte/đỉnh |
| Phương sai đã báo cáo (≥ 5 bản thể hiện mỗi cấu hình) | Strip plot hoặc bảng giá trị |
| Đường biên Pareto không gian–thời gian đã vẽ | Hình |
| So sánh với DLCR đã có (byte) | Cột DLCR trong bảng |
| **T2 đã được phát biểu chính xác** — dù chưa chứng minh | `PAPER/theory.md` có phát biểu T2 |

**Điều kiện dừng nghĩa là:** bạn đã có **con số đo được** cho câu hỏi "lớn cỡ nào". Bạn **không**
được kết luận "dưới bậc hai" trừ khi T2 **đã được chứng minh**. Nếu T2 chưa chứng minh, câu
kết luận phải là: *"kích thước đo được là X byte/đỉnh ở cấu hình Y; đây là **kết quả đo**,
chưa phải **đặc trưng lý thuyết**."*

> **Cảnh báo về bẫy này.** Rất nhiều bài hệ thống rơi vào bẫy: đo thấy không gian nhỏ ở vài
> cấu hình, rồi viết "chỉ mục của chúng tôi có không gian dưới bậc hai". Đó là **sai**, và một
> reviewer tốt sẽ bắt ngay. Không gian dưới bậc hai là một **tuyên bố về hành vi nhân với
> kích thước**, không phải về vài điểm đo.

## 8.3. RQ3 — Bảo trì với chi phí khấu hao dưới chỉ-chèn?

**Điều kiện dừng:**

| Điều kiện | Kiểm tra được bằng gì |
|---|---|
| Chi phí chèn đã đo theo thời gian trên **cả hai** chế độ chèn (tôpông, đối địch) | Hai đường cong |
| Chi phí xây dựng đã đo **riêng** | Cột riêng trong bảng |
| Chi phí chèn đã báo cáo **p50/p95/p99** | Bảng phân vị |
| Phân tích khấu hao đã thử: có hàm tiềm năng nào giải thích được tổng chi phí không? | `PAPER/theory.md`, phần T4 |
| So sánh với chi phí cập nhật của DLCR và SEA 2025 | Bảng so sánh |

**Điều kiện dừng nghĩa là:** bạn có **con số**, không phải **lời hứa**. Nếu T4 chưa chứng minh,
bạn viết: *"chi phí chèn đo được là X; chúng tôi **quan sát** rằng tổng chi phí bảo trì tăng
theo X, và **chúng tôi chưa chứng minh** một cận trên khấu hao."* Đó là câu chấp nhận được.

**Điều kiện dừng đặc biệt:** nếu chế độ chèn đối địch cho thấy chi phí chèn **bùng nổ**, hãy
**báo cáo điều đó** — nó là phát hiện, không phải thất bại.

## 8.4. RQ4 — Tỉ lệ chứng nhận vắng mặt và tổng chi phí

**Điều kiện dừng:**

| Điều kiện | Kiểm tra được bằng gì |
|---|---|
| Bộ metric đầy đủ đã đo cho **mọi** baseline theo [§5.1](#51-bảng-giao-thức-chính) | Bảng — không có ô trống |
| `Soundness rate` = **1,0** trên tất cả cấu hình (đây là **điều kiện tiên quyết**, không phải kết quả) | Báo cáo harness |
| Điểm hòa vốn đã xác định và **công bố** | Hình/đường biên |
| Bốn baseline không hỗ trợ nhãn đã được xử lý theo [§5.3](#53-bốn-baseline-không-hỗ-trợ-nhãn) | Chú thích bảng hoặc bảng riêng |
| Thống kê đã áp dụng theo [§9](#9-thống-kê-bốn-công-cụ-theo-đúng-thứ-tự-ưu-tiên) | Phần thống kê |
| Dữ liệu thô theo từng bản thể hiện đã được cung cấp trong artefact | Strip plot / bảng phụ lục |

**Điều kiện dừng nghĩa là:** bạn có một bảng mà một reviewer có thể **kiểm tra lại**. Nếu
`Soundness rate` < 1,0 ở bất kỳ đâu, **RQ4 chưa được trả lời** và phải sửa trước.

## 8.5. RQ5 — Soundness có sống sót qua tích sản nhãn không?

Đây là quy tắc dừng **quan trọng nhất** trong tài liệu này, vì RQ5 có thể trả lời "không".

| Điều kiện | Kiểm tra được bằng gì |
|---|---|
| Kích thước antichain đã đo trên **≥ 5 họ đồ thị** | Bảng |
| Quét theo **dải \(\sigma\)** từ 2 đến 8 | Đường cong |
| Đã đo trên **cả hai** chế độ gán nhãn: i.i.d. **và** tương quan | Hai bộ đường cong |
| Thứ tự chèn: **cả hai** chế độ | Hai bộ đường cong |
| **Chỉ số fidelity** đã đo (nếu có đồ thị tác tử thật) | Bảng fidelity |
| Phán đoán đã được viết thành **một trong ba câu** ở [§8.5.1](#851-ba-câu-kết-luận-được-phép-và-câu-không-được-phép) | `PAPER/evaluation.md` |

### 8.5.1. Ba câu kết luận được phép — và câu không được phép

| Kết quả đo | Câu được viết |
|---|---|
| Kích thước antichain **giữ dưới bậc hai** một cách nhất quán trên cả 5 họ đồ thị, cả hai chế độ gán nhãn | *"Trên các họ đồ thị đã khảo sát, kích thước antichain vẫn dưới bậc hai; **điều này không chứng minh** H1, nhưng cho thấy chế độ sound-partial **không rỗng trong thực tế**."* |
| Kích thước antichain **siêu bậc hai** một cách nhất quán **trên cả 5 họ** | *"Chế độ sound-partial **rỗng dưới ràng buộc nhãn** trên các họ đồ thị đã khảo sát."* → đây là **kết quả đặc trưng hóa/phủ định**, nhánh D-C, và nó **có thể xuất bản độc lập** |
| Kết quả **phụ thuộc** họ đồ thị hoặc chế độ gán nhãn | *"Kết quả **phụ thuộc** cấu trúc đồ thị và phân phối nhãn; chúng tôi không đưa ra kết luận nhị phân."* |

**Câu KHÔNG được viết:** *"Ràng buộc nhãn phá hủy chế độ sound-partial"* — trừ khi nó đúng trên
**cả** 5 họ đồ thị **và** cả hai chế độ gán nhãn.

**Lý do** (`08_PHUONG_AN_DU_LIEU.md` §7.3): nếu bạn chỉ đo trên nhãn i.i.d., kết luận âm **không
có thông tin** — vì rất có thể trong đồ thị tác tử thật, tương quan nhãn mạnh làm antichain
**nhỏ hơn**, và kết luận của bạn **sai theo hướng đối lập**. Xem thêm
`_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md` §5(d) và `_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` §4.

---

# 9. Thống kê: bốn công cụ theo đúng thứ tự ưu tiên

## 9.1. (1) Khoảng tin cậy bootstrap — công cụ mặc định

**Khi nào dùng:** luôn luôn, cho mọi số trung bình. Bạn không biết phân phối của thời gian
chạy (dữ liệu thời gian thường lệch phải), nên khoảng tin cậy **bootstrap** là lựa chọn an toàn.

**Cách làm:**
1. Có \(n \ge 5\) quan sát (mỗi bản thể hiện là một quan sát).
2. Lấy mẫu lại **có thay thế** từ \(n\) quan sát, lặp \(B = 10\,000\) lần.
3. Mỗi lần, tính thống kê (thường là trung vị).
4. Khoảng tin cậy 95 % = các phân vị 2,5 % và 97,5 % của \(B\) giá trị thống kê.

**Vì sao bootstrap thay vì phân phối chuẩn:** dữ liệu thời gian thường không chuẩn hóa, và
\(n = 5\) làm giả định chuẩn rất yếu. Bootstrap chỉ cần tính đúng.

**Điểm quan trọng:** với \(n = 5\), khoảng tin cậy bootstrap sẽ **rộng**. **Đừng ngạc nhiên và
đừng che giấu** — hãy **báo cáo** nó. Khoảng tin cậy rộng với \(n = 5\) là **thông tin trung
thực**, và nó bảo vệ bạn.

## 9.2. (2) Kiểm định phi tham số — khi cần so sánh hai phương pháp

| Kiểm định | Khi nào dùng | Ghi chú |
|---|---|---|
| **Wilcoxon signed-rank** | Cùng bộ bản thể hiện, đo trên cùng đồ thị (paired) | **Phù hợp nhất** cho thiết kế paired của bạn |
| **Mann-Whitney U** | Hai nhóm độc lập | Chọn khi không paired |
| **Sign test** | Khi phân phối quá méo | Yếu hơn nhưng cực kỳ an toàn |

**Về giả định:** với \(n = 5\), các kiểm định này có **lực lượng rất thấp** — bạn sẽ không
phát hiện được khác biệt nhỏ. Đây là điều phải **công khai** trong bài báo, không phải giấu.

**Với \(n = 10\), `sign test` an toàn hơn Wilcoxon** (không cần giả định phân phối).

## 9.3. (3) Cỡ hiệu ứng — luôn luôn kèm theo p-value

**Vì sao:** với \(n = 5\), một p-value = 0,03 nói rất ít. Cỡ hiệu ứng nói **độ lớn** thực tế.

| Cỡ hiệu ứng | Cách đọc |
|---|---|
| **Cliff's delta** | \(\delta \in [-1,1]\). \(\lvert\delta\rvert < 0{,}147\) = rất nhỏ; \(> 0{,}474\) = lớn (ngưỡng Romano) |
| **Rank-biserial correlation** | Bản "thân thiện với p" của Cliff's delta cho signed-rank |
| **Tỉ lệ thay đổi** (relative difference) | Dễ hiểu nhất: "APEX nhanh hơn 3,2×" |

**Khuyến nghị cụ thể:** báo cáo **Cliff's delta** kèm khoảng tin cậy bootstrap, cộng **tỉ lệ
thay đổi**. Ba thứ đó cùng tạo nên một tuyên bố mà reviewer tin được.

## 9.4. (4) Hiệu chỉnh nhiều so sánh

**Vấn đề:** nếu bạn chạy 20 kiểm định ở mức \(\alpha = 0{,}05\), xác suất có ít nhất một kết
quả "có ý nghĩa thống kê" **bằng tình cờ** là \(1 - 0{,}95^{20} \approx 64\%\).

| Phương pháp | Khi nào dùng | Nhận xét |
|---|---|---|
| **Holm-Bonferroni** | **Mặc định** khi có nhiều so sánh | Hiệu quả hơn Bonferroni thuần, dễ giải thích |
| **Benjamini-Hochberg (FDR)** | Khi bạn coi mọi kết quả là "khám phá" | Phổ biến, nhưng kém thận trọng hơn |
| **Bonferroni thuần** | Chỉ khi rất ít so sánh | Quá bảo thủ, giảm lực lượng |

**Khuyến nghị:** **Holm-Bonferroni** ở \(\alpha = 0{,}05\) toàn cục, và **nói rõ** trong bài báo.

## 9.5. Khi nào không thể dùng thống kê — và cách nói thẳng

Có những trường hợp mà **không có phương pháp thống kê nào** cứu được bạn. Khi \(n = 5\) và
hiệu ứng nhỏ, **không có kiểm định nào đáng tin**. Cách duy nhất là **nói thẳng**.

**Ba câu chữ, từ mạnh nhất đến trung thực nhất:**

1. *"Across 10 random instances per configuration, APEX had lower total cost than DLCR in 10/10
   instances (Wilcoxon signed-rank \(p = 0{,}002\); median speedup 3,2×."*
2. *"Across 10 random instances per configuration, APEX had lower total cost in 9/10 instances
   (sign test \(p = 0{,}021\)); median speedup 3,2×, 95 % CI on the median [2,8×, 4,1×]."*
3. *"With 10 instances per configuration, the observed difference in total cost is consistent
   across instances (APEX faster in 10/10), but we cannot claim statistical significance for the
   median difference at this sample size; the 95 % bootstrap CI is [X, Y]. We therefore report the
   effect size and instance-level consistency rather than a hypothesis test."*

**Nguyên tắc:** một reviewer thành thạc **không** đánh giá thấp bài báo vì \(n = 5\). Họ đánh giá
thấp bài báo **che giấu** việc \(n = 5\) và dùng ngôn ngữ không vững.

**Và:** với 5–10 bản thể hiện, hãy **báo cáo dữ liệu thô** (hoặc ít nhất strip plot). Người đọc
tự nhìn thấy sự phân tán.

---

# 10. Bài tập (10 bài, kèm đáp án)

**Bài 10.1.** Một monitor trả `FALSE` cho 5 % truy vấn, `UNKNOWN` cho 90 %, `TRUE` cho 5 %.
Một monitor khác trả `FALSE` cho 60 %, `UNKNOWN` cho 30 %, `TRUE` cho 10 %. Bạn phải chọn
monitor nào làm chỉ số chính. Hãy giải thích bằng CAR và bằng tổng chi phí, và nói rõ điều
gì còn thiếu để quyết định.

<details><summary>Đáp án</summary>

**Câu trả lời ngắn: chưa thể quyết định bằng hai con số này — và đó chính là lý do CAR
không phải chỉ số chính.**

**Về CAR:** monitor 2 có CAR cao hơn (60 % trả `FALSE` không duyệt, so với 5 %). Nhưng bạn
**không biết** trong 60 % đó, bao nhiêu là "chứng nhận rẻ" và bao nhiêu là "chứng nhận đắt".
`UNKNOWN rate` 30 % của monitor 2 cho biết nó có cơ hội chứng nhận nhiều hơn mà đã không làm —
điều đó gợi ý nó **giữ lại thông tin** ít hơn, hoặc thiết kế kém hơn.

**Về tổng chi phí:** bạn cần thêm bốn thứ mà hai con số trên không cho:
1. **Chi phí xây dựng** `Build(M)` — một chỉ mục tốn 10 giờ để xây có thể thắng ở một tải rất
   lớn và thua ở một tải nhỏ.
2. **Chi phí cập nhật** `Σ Update_v(M)` — với đồ thị chỉ-chèn, đây có thể là phần lớn tổng.
3. **Thời gian mỗi truy vấn** — truy vấn `TRUE` có thể rẻ, truy vấn `FALSE` có thể đắt (nếu
   `FRESH` phải quét nhật ký chèn).
4. **Tải truy vấn cụ thể** \(W\) — tổng chi phí chỉ có nghĩa **so với một tải cố định**.

**Điểm cốt lõi:** hai monitor này có thể đảo thứ tự khi tải thay đổi. Monitor 1 (nhiều
`UNKNOWN`) có thể thắng nếu tải lớn và phần lớn truy vấn là `TRUE` rẻ; monitor 2 thắng nếu
phần lớn truy vấn là `FALSE` và chứng nhận rẻ hơn duyệt. **Đó chính là lý do tổng chi phí
phải là chỉ số chính, và CAR phải là cơ chế giải thích.**

**Việc tác giả phải làm:** định nghĩa \(W\) **trước**, đo tổng chi phí trên \(W\) đó, rồi mới
báo cáo CAR cùng `UNKNOWN rate` như hai metric phụ.

</details>

**Bài 10.2.** Bạn đo APEX và DLCR trên 10 cấu hình, mỗi cấu hình 10 bản thể hiện. APEX thắng
9/10 ở 7 cấu hình, thua 10/10 ở 2 cấu hình, và thắng 5/10 ở 1 cấu hình. Hãy viết kết luận
RQ4 (4–6 câu) mà bạn sẽ đưa vào bài báo.

<details><summary>Đáp án</summary>

Một bản trả lời tốt:

> *"Under the low-reachability, low-selectivity configurations, APEX had lower total cost than
> DLCR in 9/10 random instances (7 of 10 configurations); the median speedup was 3,1× (95 %
> bootstrap CI on the median: [2,6×, 4,0×]). Under the high-selectivity configurations, DLCR was
> cheaper in 10/10 instances in 2 configurations, and the difference was within the 95 % CI of
> the median in the remaining configuration. We report the break-even point between the two
> regimes rather than a single overall win, and per-instance measurements are provided in the
> artefact (Table A3). We do not report a hypothesis test: with 10 instances the attainable
> power is too low to make the median difference informative."*

**Điểm cần có trong đáp án:**
(i) **số đếm phân tán** (9/10, 7/10 cấu hình); (ii) **khoảng tin cậy**; (iii) **nói rõ tại
sao không dùng kiểm định**; (iv) **chỉ ra dữ liệu thô**; (v) **điểm hòa vốn** thay vì một
"thắng chung".

**Điểm KHÔNG được có:** một tuyên bố "APEX nhanh hơn DLCR" không kèm điều kiện cấu hình;
hoặc giấu 2 cấu hình mà DLCR thắng; hoặc trích một p-value mà không nói rõ điều kiện.

**Điểm hay thêm:** việc có **2 cấu hình mà DLCR thắng hoàn toàn** là dữ liệu quý — nó cho
thấy chỉ mục đầy đủ thắng được khi phần lớn truy vấn là `TRUE` và phải trả lời bắt buộc.
Nói thẳng điều đó **tăng** độ tin cậy của bài báo, không giảm.

</details>

**Bài 10.3.** Chỉ số `Soundness rate` của bạn là 0,998 (2 âm tính giả trong 1 000 câu `FALSE`).
Hãy nói bạn sẽ làm gì, và nói rõ điều gì **không** được làm.

<details><summary>Đáp án</summary>

**Việc phải làm, theo thứ tự:**

1. **Dừng báo cáo mọi metric khác.** Bảng RQ4 **không được** xuất bản với `Soundness rate`
   = 0,998. Lý do: mọi con số về CAR, về chi phí chứng nhận, về điểm hòa vốn đều **mất
   nghĩa** khi chỉ mục đã sai âm — vì chứng nhận sai là chứng nhận sai, dù nó nhanh.

2. **Thu nhỏ lỗi đến mức tối thiểu.** Hai lỗi phải được **tái lập** (reproduce) từ log
   harness. Mỗi lỗi cần: seed, chuỗi thao tác đầy đủ, và **phân tích nguyên nhân gốc** —
   thuộc lớp F-01 (biên cũ), F-02 (gộp lớp dưới xấp xỉ), F-03 (bao đóng cũ), hay một lớp
   mới?

3. **Sửa, rồi chạy lại harness từ đầu.** Không sửa một lỗi rồi đo tiếp.

4. **Đưa phân tích đối kháng vào bài báo.** Theo `09_PHUONG_PHAP_NGHIEN_CRU.md` §9.3, đây là
   cách biến điểm yếu thành bằng chứng về chiều sâu phân tích: *"đây là cách thiết kế đầu
   tiên của chúng tôi bị không sound, đây là điều kiện chính xác dưới đó nó trở thành sound,
   và đây là bất biến chúng tôi duy trì từ nay"*.

**Điều KHÔNG được làm:**
- ❌ Báo cáo `Soundness rate` = 0,998 rồi ghi chú "tỷ lệ lỗi rất nhỏ" và tiếp tục so sánh hiệu
  năng. Đây là **sai về mặt khoa học** — điều kiện soundness là **ràng buộc**, không phải
  chỉ số.
- ❌ Chỉ "giảm xác suất" lỗi bằng cách đổi seed. Đó là **che giấu**, không phải sửa.
- ❌ Gọi 2 lỗi là "sai sót hiếm gặp" và tiếp tục.
- ❌ Bỏ qua và không báo cáo — đây là **liêm chính học học** (`09_PHUONG_PHAP_NGHIEN_CRU.md` §11).

**Nếu không sửa được:** đó là **K3 kích hoạt** → nhánh D-C (đặc trưng hóa/phủ định). Xem
`_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md`.

</details>

**Bài 10.4.** Viết định nghĩa chính thức (bằng văn bản, không phải code) của
`TotalCost(M)` và giải thích vì sao \(W\) phải được chọn **trước khi** đo.

<details><summary>Đáp án</summary>

**Định nghĩa.** Cho một chỉ mục \(M\), một chuỗi chèn \(I = (i_1, \dots, i_m)\) và một tải
truy vấn cố định \(W = (q_1, \dots, q_k)\), tổng chi phí của \(M\) trên \((I, W)\) là:

\[
\text{TotalCost}(M; I, W) \;=\; \text{Build}(M; G_0) \;+\; \sum_{j=1}^{m} \text{Update}_{i_j}(M) \;+\; \sum_{\ell=1}^{k} \text{QueryTime}(q_\ell; M)
\]

Trong đó \(\text{Build}(M; G_0)\) là thời gian dựng chỉ mục từ đồ thị ban đầu \(G_0\), và
\(\text{Update}_{i_j}(M)\) là thời gian xử lý lần chèn thứ \(j\).

**Vì sao \(W\) phải chọn trước:**

1. **Lý do phòng ngừa tự chọn thắng (self-selection bias).** Nếu bạn chọn \(W\) sau khi nhìn
   kết quả, bạn sẽ vô tình chọn những truy vấn mà APEX thắng. Khi đó bạn **không còn đo** hiệu
   năng của APEX — bạn đo khả năng chọn tải của bạn.
2. **Lý do công bằng giữa các baseline.** Mọi phương pháp phải trả lời **cùng một tập** truy
   vấn. Nếu mỗi phương pháp có tải riêng, so sánh vô nghĩa.
3. **Lý do tái lập.** Người đọc artefact phải tái tạo **đúng** tập đó. Nếu \(W\) phụ thuộc
   vào kết quả, người đọc không tái tạo được.

**Cách làm đúng:** (i) định nghĩa \(W\) từ **cấu trúc** (bốn phân khúc `Q-sat`, `Q-cert`,
`Q-abs`, `Q-dun` theo tỉ lệ cố định, lấy mẫu bằng seed riêng); (ii) **ghi** \(W\) vào
`seeds.json`; (iii) **commit** nó cùng kết quả.

**Ghi chú thêm:** \(W\) phải được tách khỏi seed sinh **đồ thị**, để mỗi cấu hình có thể dùng
cùng một tải trên nhiều bản thể hiện khác nhau (paired design) — đó là điều kiện để dùng
Wilcoxon signed-rank.

</details>

**Bài 10.5.** Bạn quyết định dùng `tracemalloc` để đo bộ nhớ chỉ mục. Vấn đề gì sẽ xảy ra với
số thời gian của bạn, và bạn phải làm gì?

<details><summary>Đáp án</summary>

**Vấn đề:** `tracemalloc` ghi lại **mọi** cấp phân bộ bộ nhớ trong Python. Điều này làm
**chậm** mọi phép đo thời gian trong lúc nó bật — thường là **2–5×** trong Python thuần, và
tệ hơn nhiều nếu chỉ mục cấp phát nhiều object nhỏ (antichain là một tập hợp các tập hợp —
đúng loại dữ liệu gây áp lực cấp phát lớn nhất).

**Nếu bạn đo cùng lúc**, số thời gian của bạn sẽ **không còn so sánh được** với số của
baseline không bị ảnh hưởng — và đó là một so sánh **thiên lệch theo hướng bất lợi cho
APEX** (APEX chậm hơn vì bị đo đo).

**Phải làm (theo thứ tự):**

1. **Tách hai lần chạy.** Một lần chạy đo **thời gian** (không `tracemalloc`), một lần chạy
   đo **bộ nhớ** (có `tracemalloc`). Kết quả ghép lại theo `config_id`.
2. **Nếu buộc phải đo cùng lúc:** báo cáo số thời gian với profiler **và** báo cáo riêng
   "thời gian không profiler" cho ít nhất một cấu hình để cho thấy **mức độ ảnh hưởng**.
3. **Không bao giờ** so sánh số thời gian có profiler với số thời gian không profiler mà
   không nói rõ.
4. **Ghi lại** cách đo trong bài báo — đây là thông tin tái lập.

**Lưu ý thêm về `sys.getsizeof`:** nó chỉ cho kích thước **shallow** (của một object), không
đếm các object bên trong. Với một antichain gồm nhiều tập con, `getsizeof` **đánh giá thấp** rất
nhiều. Đó là lý do cần hàm `deep_sizeof` như trong [§4.4](#44-kích-thước-chỉ-mục-bằng-byte-và-bộ-nhớ).

**Cảnh báo thêm:** Python có **bộ nhớ đệm đối tượng nhỏ** (small object allocator) — nhiều
object nhỏ dùng chung một khối, nên tổng byte của bộ nhớ process **không** bằng tổng
`getsizeof`. Vì vậy hãy báo cáo **cả hai**: byte cấu trúc (mô hình) và byte thực (process).

</details>

**Bài 10.6.** Bạn phải chọn giữa "báo cáo trung bình" và "báo cáo p99" cho độ trễ truy vấn.
Hãy nêu lập luận của mỗi bên, và cho biết bạn chọn gì và vì sao.

<details><summary>Đáp án</summary>

**Lập luận của bên "trung bình":**
- Dễ hiểu, quen thuộc với nhiều reviewer.
- Ổn định hơn khi n < 10.
- Phù hợp với mô hình "chi phí kỳ vọng".

**Lập luận của bên "p99":**
- Một monitor có đuôi không bị chặn là một **vector từ chối dịch vụ**. Một hệ thống có p50 = 1 ms
  nhưng p99 = 30 s **không** dùng được trong vận hành.
- Reviewer bảo mật **sẽ hỏi** về đuôi. Câu trả lời "chúng tôi chỉ báo cáo trung bình" là
  câu trả lời **không đạt** cho câu hỏi tuân thủ đó.
- Đường biên Pareto của đề tài là **không gian–thời gian**, và độ trễ đuôi thuộc về "thời gian".

**Chọn gì:** **cả hai, và thêm nữa.** Báo cáo **p50, p95, p99, max** cho mọi ô độ trễ.

**Vì sao đây là câu trả lời đúng, không phải câu trả lời né:**
1. Độ trễ đuôi là thông tin **chi phí** của cơ chế chứng nhận — nó cho biết việc kiểm tra
   `FRESH` có đắt không. Đây là **lập luận trung tâm** của đề tài.
2. Với một bài của **một tác giả** và \(n \le 10\), báo cáo phân vị là **đủ**; bạn không cần
   thống kê phức tạp. Bốn con số thay cho một.
3. Bạn có thể thêm một biểu đồ "strip plot" để người đọc thấy phân tán.

**Một điểm phòng thủ nên nói trong bài báo:** nếu p99 của APEX **xấu hơn** p99 của DLCR (ví dụ
vì kiểm tra `FRESH` đắt), hãy nói thẳng và **giải thích cơ chế**. Đây là nguyên tắc của
tài liệu `09_PHUONG_PHAP_NGHIEN_CRU.md` §8: báo cáo trung thực, kể cả khi bất lợi.

</details>

**Bài 10.7.** Bạn cài SEA 2025, DAGGER và DBL. Cả ba **không hỗ trợ** truy vấn có ràng buộc
nhãn. Hãy chọn cách xử lý và giải thích vì sao phương án bạn chọn là trung thực.

<details><summary>Đáp án</summary>

**Phương án chọn: (1)** — báo cáo chúng trên cùng cơ sở đồ thị **với nhãn bị bỏ qua**, kèm
chú thích bảng giải thích.

**Vì sao (1) là trung thực nhất:**
- Nó **không** tạo ra một so sánh mà bạn không có quyền có.
- Nó biến một hạn chế thành một **phát hiện**: *"giá của lớp nhãn"*.
- Nó cho thấy bạn **hiểu** sự khác biệt về ngữ nghĩa, thay vì lặng lẽ loại bỏ.

**Chú thích bảng nên viết gần như nguyên văn:**

> *"SEA 2025, DAGGER and DBL do not support label-constrained queries. We report them on the
> same graphs with the label constraint dropped, to quantify the cost of the label layer. These
> numbers answer a different question from the label-constrained columns and should not be read
> as a like-for-like comparison."*

**Vì sao (3) — không báo cáo — là tệ nhất:** nếu bạn loại bỏ chúng mà không nói, bạn đang tạo
ra một bảng "APEX thắng 5/5 baseline" trong đó 3 baseline **không hề trả lời cùng câu hỏi**.
Đó là **so sánh thiên lệch**, và reviewer sẽ bắt. Im lặng về một so sánh bất lợi là một
dạng **che giấu**, không phải một dạng trình bày gọn.

**Một lưu ý thêm:** vì ba baseline này **không có nhãn**, chỉ số `Soundness rate` của chúng
**không áp dụng** theo nghĩa SARC (chúng trả đúng kỳ vọng theo ngữ nghĩa của chúng). Đừng
ghi "Soundness rate = N/A" một cách mơ hồ — hãy giải thích: chúng không có khái niệm chứng
nhận vắng mặt, nên so sánh soundness không có ý nghĩa với chúng.

</details>

**Bài 10.8.** Viết một hàng của ma trận ablation cho biến thể "không có `UNKNOWN` (luôn trả
TRUE/FALSE)" và giải thích vì sao đây là một phép đo quan trọng.

<details><summary>Đáp án</summary>

**Hàng ablation:**

| # | Phiên bản | Thành phần bị loại | Kỳ vọng quan sát được |
|---|---|---|---|
| **A7** | Không có `UNKNOWN` | Ba giá trị → hai giá trị | Chỉ mục **đầy đủ** về mặt hành vi; không gian ~\(O(\lvert V\rvert\lvert E\rvert)\) |

**Vì sao đây là phép đo quan trọng:**

Biến thể này trả lời một câu hỏi **mà không có số liệu nào khác trả lời được**: *"Có thật sự
cần `UNKNOWN` không, hay đó chỉ là chi tiết trang trí?"*

Cơ chế: nếu bạn không bao giờ trả `UNKNOWN`, bạn buộc phải trả lời `TRUE` hoặc `FALSE` cho
mọi truy vấn. Để làm điều đó mà **không sai âm**, chỉ mục phải biết **đủ** thông tin — tức
là nó trở thành **chỉ mục đầy đủ** (mất trục "một phần"). Không gian của nó bùng nổ lên
\(O(\lvert V\rvert\lvert E\rvert)\).

Vì vậy biến thể này biến **một tuyên bố định tính** ("`UNKNOWN` là cơ chế giữ được trục
'một phần'") thành **một phép đo định lượng**: đường biên Pareto không gian–thời gian của
biến thể A7 nằm ở đâu so với APEX đầy đủ.

**Cách trình bày trong bài báo:** đây là **bằng chứng thực nghiệm** cho một luận điểm lý thuyết
quan trọng — rằng ngữ nghĩa ba giá trị không phải là sự xuất hiện tùy tiện.

**Lưu ý thực hành:** biến thể A7 có thể **rất chậm** và **rất tốn bộ nhớ** ở cấu hình lớn.
Hãy giới hạn nó ở một dải cấu hình nhỏ và **ghi rõ giới hạn** trong bài báo, thay vì để nó
chạy đến khi hết bộ nhớ.

</details>

**Bài 10.9.** Bạn đo kích thước antichain và thấy nó siêu bậc hai trên **một** họ đồ thị với
nhãn i.i.d., nhưng vẫn dưới bậc hai trên 4 họ còn lại với nhãn tương quan. Bạn được viết kết
luận RQ5 như thế nào?

<details><summary>Đáp án</summary>

**Bạn KHÔNG được viết** "ràng buộc nhãn phá hủy chế độ sound-partial". Lý do đã nêu ở
[§8.5.1](#851-ba-câu-kết-luận-được-phép-và-câu-không-được-phép): kết quả của bạn **phụ thuộc**
cấu trúc đồ thị và phân phối nhãn, nên nó **không đủ thông tin** để khẳng định.

**Bạn được viết (theo hàng thứ ba của bảng):**

> *"Kích thước antichain vượt bậc hai trên họ đồ thị `layered_agent` với phân phối nhãn i.i.d.,
> nhưng vẫn dưới bậc hai trên bốn họ còn lại với phân phối nhãn tương quan. Kết quả của chúng
> tôi **phụ thuộc cấu trúc đồ thị và phân phối nhãn**; chúng tôi không đưa ra kết luận nhị
> phân về RQ5. Đây là bằng chứng cho rằng **hiệu tượng tích sản nhãn là một thuộc tính của
> *cặp* (cấu trúc, phân phối nhãn), chứ không phải của ràng buộc nhãn nói chung."*

**Tại sao câu này mạnh hơn một kết luận nhị phân:**
1. Nó **thành thật** — và bạn có số liệu để bảo vệ.
2. Nó **tự xác định** một hướng nghiên cứu tiếp theo: cần một tiêu chí đặc tính **loại đồ
   thị** mà trên đó antichain vượt bậc hai. Đó là chính là nội dung của **H3** và của nhánh D-C.
3. Nó **tránh** một lỗi mà reviewer bảo mật rất dễ bắt: kết luận âm dựa trên một cấu hình
   không đại diện.

**Việc bắt buộc đi kèm:** bạn phải **công bố** chỉ số fidelity (hoặc nói rõ là không có đồ thị
tác tử thật để đo), để reviewer đánh giá được mức độ đại diện của `layered_agent`.

</details>

**Bài 10.10.** Một reviewer nói: *"Các bảng của bạn không có error bar. Chúng tôi cần CI 95 %."*
Bạn có \(n = 10\) bản thể hiện. Hãy viết câu trả lời của bạn.

<details><summary>Đáp án</summary>

**Câu trả lời tốt:**

> *"Cảm ơn — chúng tôi đã bổ sung khoảng tin cậy bootstrap 95 % cho mọi số trung bình trong
> bảng, và dữ liệu theo từng bản thể hiện trong Phụ lục A (strip plot, Hình A1). Chúng tôi dùng
> bootstrap (B = 10 000, lấy mẫu có thay thế) thay vì khoảng tin cậy chuẩn vì dữ liệu thời
> gian không chuẩn hóa và \(n = 10\) làm giả định chuẩn rất yếu. Chúng tôi **không** báo cáo
> kiểm định giả thuyết cho khác biệt trung vị: với 10 quan sát, lực lượng thống kê quá thấp
> để kết luận đáng tin, và chúng tôi thành thật hơn khi báo cáo cỡ hiệu ứng (Cliff's delta)
> cùng khoảng tin cậy. Chúng tôi cũng nêu rõ điều kiện hòa vốn, nơi DLCR trở nên rẻ hơn."*

**Điểm cốt lõi của câu trả lời này:** nó **không** phòng thủ. Nó (i) nhận việc reviewer đề
ra; (ii) nói rõ **đã** làm gì; (iii) giải thích **tại sao** chọn bootstrap; (iv) nói rõ
**không** làm gì và **vì sao**; (v) chỉ ra dữ liệu thô.

**Điều reviewer thực sự muốn biết** không phải là "có CI không" — mà là **"bạn có che giấu
gì không"**. Câu trả lời của bạn phải cho thấy bạn **không** che giấu: bạn báo cáo phân tán,
bạn nói rõ giới hạn của mẫu, và bạn không dùng một p-value để che một hiệu ứng nhỏ.

**Nếu bạn thực sự chưa làm:** câu trả lời đúng là **"Cảm ơn, đây là thiếu sót thật, chúng tôi
sẽ bổ sung"** — không phải "chúng tôi nghĩ không cần". Và thêm một câu: **"Chúng tôi sẽ bổ
sung vào bản sửa đổi"** — vì đó là cam kết có thể kiểm chứng.

</details>

---

# 11. Vấn đề cần tác giả quyết định

Tài liệu này **không đổi hướng nghiên cứu**. Nhưng có vài điểm mà tôi ghi lại để tác giả quyết
định. Tôi **không** tự quyết.

| # | Vấn đề | Vì sao cần tác giả quyết định | Các lựa chọn |
|---|---|---|---|
| **VĐ-1** | **Lỗi chính tả trong phát biểu RQ2**: `02_BO_KHUNG_NGHIEN_CRU.md` §5 ghi *"Chỉ mục đó **phải lớm cỡ nào**?"* (nguồn: `FINAL_RESEARCH_FRAMEWORK.md` §7 dùng *"phải lớn cỡ nào"*). Tôi giữ nguyên văn để không tự sửa nguồn. | Đây là lỗi **chính tả** trong tài liệu nguồn; sửa nó là việc cơ học nhưng chạm vào file đã commit. | (a) Sửa `02_BO_KHUNG_NGHIEN_CRU.md` thành "phải lớn cỡ nào"; (b) Giữ nguyên và ghi chú ở đây; (c) Sửa cả hai file nguồn. **Khuyến nghị:** (c), và ghi log thay đổi. |
| **VĐ-2** | **Ngưỡng RQ2**: tôi **không** đặt ngưỡng "không gian phải dưới bậc hai" vì T2 **chưa chứng minh**. Vậy ngưỡng pass của RQ2 nên là gì? | Nếu không có ngưỡng, RQ2 không thể "đạt" hay "không đạt" — và `_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` cần một ngưỡng khách quan. | (a) RQ2 "đạt" khi **đo xong** và báo cáo trung thực (không cần T2); (b) RQ2 chỉ "đạt" khi T2 có lời chứng minh; (c) Tách: RQ2-đo và RQ2-lý-thuyết thành hai mục riêng. **Khuyến nghị:** (c) — nó khớp với cách `02_BO_KHUNG_NGHIEN_CRU.md` §6 đã tách H1 khỏi H3. |
| **VĐ-3** | **Tỉ lệ phân khúc tải** (`Q-sat` 10 %, `Q-cert` 40 %, `Q-abs` 40 %, `Q-dun` 10 %) là **ĐỀ XUẤT** của tôi, không phải quy ước từ văn học. | Tải quyết định kết quả RQ4. Một tỉ lệ tùy ý có thể bị coi là chọn để thắng. | (a) Dùng tỉ lệ này và **công bố lý do**; (b) quét **nhiều** tỉ lệ và báo cáo độ nhạy; (c) cả hai. **Khuyến nghị:** (c) — quét độ nhạy là câu trả lời mạnh nhất cho "bạn có chọn tải để thắng không". |
| **VĐ-4** | **Số baseline bắt buộc**: `RESEARCH_ROADMAP.md` P4 nói ưu tiên 4 baseline (DFS → DLCR → SEA 2025 → Landmark), còn `ALGORITHM_REVIEW.md` §5 nói DAGGER/DBL là "weak relevance". Tôi liệt kê **8** trong bảng giao thức. | Chi phí cài 5–8 baseline là 3–5 tuần, đáng kể trong ngân sách 1 950 h. | (a) Cài đủ 8; (b) cài 4 theo lộ trình và ghi rõ phần còn lại là "tương lai"; (c) cài 4 + bounded-hop + GRAIL (bỏ DBL). **Khuyến nghị:** (c) — vì GRAIL là nguồn gốc của cấp ý âm giả, nên có nó làm phản ví dụ có sức nặng. |
| **VĐ-5** | **Có báo cáo "tỉ lệ âm giả" của GRAIL trong bài báo không?** Đây là một con số làm **đối thủ của bạn** trông xấu. | Việc cung cấp số liệu về baseline khác là **đạo đức** và tăng độ tin cậy; nhưng có nguy cơ reviewer dùng nó để nói "bài của bạn hưng". | (a) Báo cáo đầy đủ, kèm giải thích cơ chế; (b) báo cáo nhưng đặt trong phụ lục; (c) không báo cáo. **Khuyến nghị:** (a) — vì bạn **không** có lựa chọn (a): bỏ đi là **không trung thực**, và reviewer có thể tự chạy lại. |
| **VĐ-6** | **Ngưỡng "≥ 5 bản thể hiện" cho RQ2/RQ3/RQ5** vs **10 cho RQ4**: tôi đề xuất 5 cho các quét rộng, 10 cho RQ4. | Quy tắc 2 của `FINAL_RESEARCH_FRAMEWORK.md` §18 nói ≥ 5; con số 10 cho RQ4 là đề xuất của tôi. | (a) 5 ở mọi nơi (đơn giản, rẻ); (b) 10 ở mọi nơi (đắt: ~2× thời gian đo); (c) 5 rộng + 10 trọng tâm. **Khuyến nghị:** (c). |

</details>

---

# Nguồn tham khảo

Tất cả đường dẫn tương đối so với thường mục gốc `AI_SECURITY_RESEARCH_2027/`.

## Tài liệu trong bộ khởi động (tiếng Việt)

- `14_RESEARCH_STARTER_KIT_VI/01_TONG_QUAN_DE_TAI.md` — §2 (bất đối xứng lỗi), §2.3 (tỉ lệ khả đạt thấp), §3 (bốn trục), §5 (sản phẩm bàn giao)
- `14_RESEARCH_STARTER_KIT_VI/02_BO_KHUNG_NGHIEN_CRU.md` — §4 (O1–O7), §5 (phát biểu RQ1–RQ5 nguyên văn), §5.1 (RQ5 có thể giết đề tài), §6 (H1–H5), §7 (mô hình toán), §11 (VĐ-1…VĐ-5)
- `14_RESEARCH_STARTER_KIT_VI/03_KHOANG_TRONG_VA_TINH_MOI.md` — §11 (VĐ-1…VĐ-6), §9.2 (năm điều có thể bác bỏ đề tài)
- `14_RESEARCH_STARTER_KIT_VI/07_MO_HINH_VA_HUONG_THUAT_TOAN.md` — §2 (bốn họ ngôn ngữ), §6 (giả thuật APEX), §7 (điều kiện `FRESH`), §9 (F-01/F-02/F-03), §10 (bảng so sánh baseline)
- `14_RESEARCH_STARTER_KIT_VI/08_PHUONG_AN_DU_LIEU.md` — §7 (thiết kế bộ sinh, ba nút điều khiển), §7.2 (knob #1), §7.3 (mối đe dọa "kết luận âm không có thông tin"), §8 (chỉ số fidelity)
- `14_RESEARCH_STARTER_KIT_VI/09_PHUONG_PHAP_NGHIEN_CRU.md` — §6 (mười quy tắc, chỉ số chính), §6.2 (vì sao là tổng chi phí), §6.3 (chiều báo cáo), §7 (giao thức baseline), §8 (thống kê), §9 (artefact, harness)
- `14_RESEARCH_STARTER_KIT_VI/12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md` — oracle độc lập, giao thức kiểm thử vi sai
- `14_RESEARCH_STARTER_KIT_VI/_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` — ngưỡng pass cho từng RQ
- `14_RESEARCH_STARTER_KIT_VI/_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md` — nhánh dự phòng khi RQ5 trả lời "không"
- `14_RESEARCH_STARTER_KIT_VI/23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` — phạm vi trách nhiệm của tác giả
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` — §7 (RQ), §10 (T1–T5 trạng thái PROPOSED), §18 (mười quy tắc, hiệu chỉnh F-7/F-8/F-9, họ dataset, đe dọa hình dạng tác tử), §20 (sửa tiêu chí P8)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — §5 (tiêu chí giết K1–K5)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/RESEARCH_ROADMAP.md` — §6 (P4, ưu tiên cài baseline, hạn mức instrumentation 2 tuần), §9 (phân bổ giờ), §11 (những điều không được làm)
- `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/ALGORITHM_REVIEW.md` — §4 (đo antichain trước khi viết T2/T3), §5 (mức liên quan từng baseline, baseline còn thiếu bounded-hop), §6 (năm tính năng harness)
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` — thân phận đã xác minh của ba bài quyết định
- `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md` — §6 (ba nút điều khiển, năm họ đồ thị), §10 (mục chưa xác minh)
- `INDEPENDENT_RESEARCH_AUDIT/03_COUNTEREXAMPLES.md` — §10.2 (ba điều kiện then chốt của harness), §10.3 (bảng kiểm tra bổ sung), §11 (khuyến nghị mục "phân tích đối kháng")
- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` — GAP-05 (không có dataset), GAP-06 (chưa có chỉ số chung), GAP-08, GAP-09

## Toàn văn bài báo trong kho (đã đọc)

- `_tools/papers/CSUR2026_Reachability_Survey_FULL.md` — CSUR 2025/2026 §5.1 (tỉ lệ khả đạt thực tế rất thấp)
- `_tools/papers/DLCR_vldb2022.md` — DLCR PVLDB 2022 §4.1.6 (vì sao chỉ mục một phần không thể chứng nhận phủ định), §5 (dựng chỉ mục)
- `_tools/papers/IncrementalReachabilityIndex_SEA2025.md` — SEA 2025 (incremental reachability index)
- `_tools/papers/decisive/RLC_ICDE2023_2203.08606v5.md` — Zhang et al., ICDE 2023
- `_tools/papers/decisive/TTP_empirical_v0_1_Zenodo20793383.md` — TTP bản thực nghiệm
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/grail-pvldb-2010.md` — GRAIL PVLDB 2010 (chế độ hỏng âm tính giả)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/landmark-indexing-sigmod-2017.md` — Landmark SIGMOD 2017

## Baseline được trích dẫn (thân phận đã xác minh)

| Baseline | Tham chiếu | Ghi chú |
|---|---|---|
| DLCR | DLCR, PVLDB 2022 | Chỉ mục đầy đủ động có ràng buộc nhãn; không gian \(O(\lvert V\rvert\lvert E\rvert)\) |
| SEA 2025 | Bulteau et al., SEA 2025 | Incremental reachability index; động, chỉ-chèn, **không nhãn**, đầy đủ |
| Landmark | Valstar et al., SIGMOD 2017 | Chỉ mục một phần; **dương giả**, không thể chứng nhận phủ định |
| GRAIL | Yildirim et al., PVLDB 2010 | Chỉ mục cây phủ một phần; nguồn gốc của cấp ý âm tính giả |
| DAGGER | Yildirim et al., 2013 (`arXiv:1301.0977`) | Baseline động, **không nhãn**; DOI arXiv không phân giải trên Crossref — xem `22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` §10 V-3 |
| DBL | Lyu et al., 2021 | Baseline động chỉ-chèn, **không nhãn** |
| Bounded-hop DFS | — | Baseline tự định nghĩa: giới hạn số bước DFS; đo cái giá của lựa chọn rẻ không sound |
| Brute-force DFS | — | Oracle độc lập và điểm hòa vốn |

## Ghi chú về trạng thái xác minh

- Toàn bộ **số liệu** trong tài liệu này: **CHƯA XÁC MINH** — chưa có phép đo nào được chạy.
- **T1–T5**: **PROPOSED — CHƯA CÓ LỜI CHỨNG MINH**. Tài liệu này không viết lời chứng minh.
- Thân phận các baseline: **ĐÃ XÁC MINH** qua `DECISIVE_PAPERS_REPORT.md` và các file toàn
  văn trong `_tools/papers/` và `04_DEEP_ANALYSIS/papers/`.
- Định nghĩa tải truy vấn, tỉ lệ phân khúc, ngưỡng ablation, số bản thể hiện: **ĐỀ XUẤT**
  của tài liệu này, cần tác giả xác nhận — xem [§11](#11-vấn-đề-cần-tác-giả-quyết-định).
