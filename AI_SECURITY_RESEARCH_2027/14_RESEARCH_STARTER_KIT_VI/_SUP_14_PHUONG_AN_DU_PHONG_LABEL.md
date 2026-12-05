# 14 — PHƯƠNG ÁN DỰ PHÒNG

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

## 0. Nguyên tắc của tài liệu này

Tài liệu này **không** nói "nếu có vấn đề thì chúng ta sẽ điều chỉnh cho phù hợp". Nó nói
**cụ thể**: khi tình huống X xảy ra, bạn làm gì, bài báo trở thành gì, bạn phải bỏ tuyên bố
nào, tiêu đề và abstract đổi thành gì, và reviewer nào sẽ nhận.

**Bốn quy tắc:**

1. **Mỗi phương án dự phòng phải trả lời 5 câu hỏi:** (i) đóng góp của bài báo trở thành gì;
   (ii) phải bỏ những tuyên bố nào; (iii) tiêu đề và abstract đổi thế nào; (iv) reviewer nào
   chấp nhận; (v) **cấu trúc bài báo** thay đổi ra sao.
2. **Phương án dự phòng không phải "kế hoạch B"** — nó là một **quyết định đã viết sẵn**. Nếu
   bạn phải nghĩ lại khi đã xảy ra chuyện, bạn sẽ nghĩ sai (vì lúc đó bạn mệt và đã đầu tư
   tâm lý).
3. **Thứ tự dự phòng là thứ tự giảm mức độ tham vọng**, không phải ngẫu nhiên. Bạn luôn
   chuyển sang bước kế tiếp theo thứ tự, không nhảy cóc.
4. **Mỗi phương án dự phòng đều phải là một bài báo có thể xuất bản.** Không có phương án nào
   ở đây là "viết tạm rồi nghĩ sau".

> **Trạng thái các định lý:** **T1** (soundness), **T2** (đặc trưng không gian), **T3** (cận
> dưới), **T4** (chi phí khấu hao), **T5** (tính cực đại của ngữ nghĩa ba giá trị) đều là
> **PROPOSED — CHƯA CÓ LỜI CHỨNG MINH NÀO TỒN TẠI**. Tài liệu này **không** viết lời chứng
> minh cho bất kỳ định lý nào, kể cả trong các phương án dự phòng. Khi một phương án dự phòng
> được chọn, các định lý đó vẫn được giữ ở dạng **đề xuất trong phụ lục**, hoặc bị xoá hẳn.

---

## Mục lục (Table of Contents)

- [0. Nguyên tắc của tài liệu này](#0-nguyên-tắc-của-tài-liệu-này)
- [1. Bản đồ toàn bộ phương án dự phòng](#1-bản-đồ-toàn-bộ-phương-án-dự-phòng)
- ](#2-dự-phòng-a-họ-nhãn-khi-t1-không-chứng-minh-được-cho-họ-mạnh-nhất)
- ](#3-dự-phòng-b-tính-động-khi-không-giữ-được-soundness-dưới-chỉ-chèn)
- ](#4-dự-phòng-c-dữ-liệu-khi-không-có-tập-dữ-liệu-công-khai-nào-dùng-được)
- ](#5-dự-phòng-d-kết-quả-âm-khi-đo-ra-kết-quả-âm)
  - ](#51-d-1-đóng-góp-thuần-lý-thuyết)
  - ](#52-d-2-đóng-góp-hệ-thống)
  - ](#53-d-3-đóng-góp-phương-pháp-thực-nghiệm)
  - ](#54-bảng-so-sánh-d-1-d-2-d-3)
- ](#6-dự-phòng-cấp-bài-báo-khi-nào-bài-báo-không-còn-đáng-viết)
- [7. Ma trận quyết định nhanh](#7-ma-trận-quyết-định-nhanh)
- [8. Bài tập (8 bài, kèm đáp án)](#8-bài-tập-8-bài-kèm-đáp-án)
- [9. Vấn đề cần tác giả quyết định](#9-vấn-đề-cần-tác-giả-quyết-định)
- [Nguồn tham khảo](#nguồn-tham-khảo)

---

# 1. Bản đồ toàn bộ phương án dự phòng

Bốn trục dự phòng, độc lập nhau. Bạn có thể kích hoạt nhiều trục cùng lúc.

```text
                    ┌──────────────────────────────────────────┐
   (a) HỌ NÃN       │  T1 không chứng minh được cho họ mạnh     │
                    │  Monotone → Conjunctive → Singletons      │
                    └──────────────────┬───────────────────────┘
                                       │
   (b) TÍNH ĐỘNG    │  Không giữ được soundness dưới chỉ-chèn   │
                    │  versioned summaries → lazy re-validation  │
                    │  → weaker but explicit guarantee           │
                    └──────────────────┬───────────────────────┘
                                       │
   (c) DỮ LIỆU      │  Không có tập công khai nào dùng được     │
                    │  instrumentation → synthetic              │
                    └──────────────────┬───────────────────────┘
                                       │
   (d) KẾ QUẢ ÂM    │  Kết quả thực nghiệm là âm               │
                    │  D-1 (lý thuyết) | D-2 (hệ thống) |        │
                    │  D-3 (phương pháp thực nghiệm)             │
                    └──────────────────┬───────────────────────┘
                                       ▼
                          ┌───────────────────────────┐
                          │  BÀI BÁNH CUỐI CÙNG      │
                          │  (xem §6)                │
                          └───────────────────────────┘
```

**Bốn trục này không cùng mức độ nghiêm trọng:**

| Trục | Mức | Hệ quả |
|---|---|---|
| **(a) Họ nhãn** | **Nhẹ** — thu hẹp phạm vi, không mất đóng góp | Giữ nguyên cấu trúc bài báo, chỉ giảm phạm vi tuyên bố |
| **(b) Tính động** | **Trung bình** — đổi đối tượng nghiên cứu | Phải viết lại §3 và §4 |
| **(c) Dữ liệu** | **Nặng nếu đến mức mất framing tác tử** | Mất O7; framing tác tử → "ứng dụng tiềm năng" |
| **(d) Kết quả âm** | **Nặng** — đóng góp kiến tạo biến thành đặc trưng hóa | Viết lại tiêu đề, abstract, §1, §5 |

**Quy tắc ưu tiên:** xử lý trục (a) và (b) **trước**, vì chúng rẻ và giữ được cấu trúc bài báo.
Trục (c) và (d) đòi hỏi viết lại.

---

# 2. Dự phòng (a) — Họ nhãn: khi T1 không chứng minh được cho họ mạnh nhất

## 2.1. Bốn họ nhãn và thứ tự rút gọn

Từ `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §3 và `02_BO_KHUNG_NGHIEN_CRU.md` §6:

| Họ | Nhãn trên cạnh | Nghĩa là gì | Độ mạnh | Thứ tự rút gọn |
|---|---|---|---|---|
| **Singletons** | nhãn đơn | cạnh mang **một** nhãn; truy vấn hỏi "đường đi qua tất cả nhãn trong S?" | yếu nhất | **giữ cuối cùng** |
| **Conjunctive** | tập nhãn | cạnh mang **tập** nhãn; đường đi thỏa mãn nếu hợp các tập nhãn trên đường **chứa** S | trung bình | rút gọn 2 |
| **Monotone** | tập nhãn có thứ tự | thêm quan hệ **thứ tự** trên nhãn: đường đi thỏa mãn nếu mọi nhãn yêu cầu đều "đạt" theo thứ tự | mạnh | rút gọn 3 |
| **Regular** | tập nhãn + regex | đường đi thỏa mãn nếu tập nhãn khớp một **biểu thức chính quy** | mạnh nhất | **rút gọn 4** |

**Thứ tự rút gọn (ladder) theo yêu cầu:**

```text
Regular  →  Monotone  →  Conjunctive  →  Singletons
(giữ)      (giữ)        (giữ)           (giữ — luôn khả thi)
```

**Quy tắc:** bạn đi **một bước** mỗi lần, không nhảy. Và bạn **không** xoá họ nào khỏi bài
báo — họ bị rút gọn được **đặt ở phụ lục** với kết quả của riêng nó.

## 2.2. Bốn mức dự phòng — bảng chi tiết

| Mức | Điều kiện kích hoạt | Đóng góp còn lại | Tuyên bố phải bỏ | Tiêu đề mới | Abstract mới | Reviewer nào chấp nhận |
|---|---|---|---|---|---|---|
| **A-1** | T1 **đã** chứng minh cho **cả 4 họ** | Không đổi — nhánh D-A nguyên vẹn | (không bỏ gì) | *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs* | Không đổi | Đồ thị/SQL/DB: PVLDB, TODS, ICDE, VLDBJ. An toàn: IEEE S&P, USENIX Security, CCS, NDSS |
| **A-2** | T1 chứng minh cho **Singletons + Conjunctive**; **Monotone** và **Regular** chỉ có đặc tả + kiểm chứng thực nghiệm | O1–O6 giữ nguyên; **thêm** đóng góp: *"ngữ nghĩa phân cấp — chứng nhận âm tính trở nên dễ hơn khi giảm quyền hạn nhãn"*, kèm bằng chứng thực nghiệm cho 2 họ còn lại | "T1 cho **mọi** họ nhãn" → "T1 cho `Singletons` và `Conjunctive`"; "hỗ trợ `Regular`" → "đặc tả `Regular`, kiểm chứng thực nghiệm, chưa chứng minh" | *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs* — **giữ nguyên** | Bổ sung câu: *"Our soundness result covers the Singleton and Conjunctive label languages; for Monotone and Regular we report an experimental verification of the same condition."* | Như A-1, kèm: reviewer đồ thị thường chấp nhận "chứng minh cho một lớp nhãn + đo cho lớp khác" nếu ranh giới rõ |
| **A-3** | T1 chứng minh cho **`Singletons` + `Conjunctive`**; `Monotone` và `Regular` **không** có kết quả | Như A-2, nhưng thêm phần **phân tích tại sao** mở rộng lên `Monotone`/`Regular` khó (đây là **đóng góp thực sự**: xác định ranh giới) | Thêm: mọi tuyên bố "hỗ trợ 4 họ"; thêm "hỗ trợ `Monotone`" | *Sound Absence Certificates for Label-Constrained Reachability: Soundness for Conjunctive Labels and a Boundary for Monotone Labels* | *"…We prove soundness for the Conjunctive label language, and we show that extending the certificate construction to the Monotone language introduces a specific obstruction: …"* | Đồ thị: TODS, PVLDB (họ chấp nhận "kết quả có ranh giới"). An toàn: NDSS, IEEE S&P — nếu framing tác tử còn |
| **A-4** | T1 chứng minh được cho **`Singletons`**, và **không** cho `Conjunctive` | Chỉ còn: ngữ nghĩa ba giá trị, chứng nhận âm tính cho nhãn đơn, harness, đánh giá | Bỏ: mọi tuyên bố về `Conjunctive`/`Monotone`/`Regular`; bỏ O2 nếu O2 phụ thuộc ràng buộc nhãn mạnh | *Certified Absence for Single-Label Constraints in Dynamic Provenance Graphs* | *"…We characterise the boundary of certified absence: for single-label constraints we obtain a sound and complete certificate; for set-label constraints we identify the obstacle that prevents a sound partial index…"* | PVLDB, TODS, ICDE (nếu có phần đặc trưng hóa). **Ít khả năng** ở venue an toàn — framing tác tử mỏng. Cân nhắc **workshop** hoặc **short paper** |

## 2.3. Cái **không** đổi ở mọi mức dự phòng (a)

Bất kể bạn rút gọn đến đâu, **năm thứ sau giữ nguyên**:

1. **O1 — ngữ nghĩa ba giá trị** (`TRUE` / `FALSE` / `UNKNOWN`) và đặc tả thực thi được.
2. **O5 — bộ chứng nhận vi sai** (differential harness). Nó **không** phụ thuộc vào T1.
3. **Bộ sinh DAG có nhãn** với ground truth công bố.
4. **Kết quả đo** (byte, độ trễ, CAR, tỉ lệ `UNKNOWN`) — trên phạm vi họ nhãn còn lại.
5. **Tác giả dùng** `14` để **ghi rõ** họ nhãn nào đã chứng minh, họ nào chỉ kiểm chứng thực
   nghiệm. Trung thực ở đây **không tốn** gì và **giữ được** điểm.

## 2.4. Bảng điểm "giá trị đóng góp" theo mức dự phòng (a)

Để bạn **quyết định nhanh** khi nhiều phương án cùng khả thi:

| Mức | "Số lượng đóng góp" | So với bản D-A gốc | Đánh giá |
|---|---|---|---|
| A-1 | 4 họ nhãn | 100 % | — |
| A-2 | 2 họ chứng minh + 2 họ kiểm chứng + phân tích phân cấp | ~75 % | Chấp nhận được |
| A-3 | 1 họ chứng minh mạnh + ranh giới | ~55 % | Chấp nhận được nếu ranh giới rõ |
| A-4 | 1 họ chứng minh + 1 ranh giới | ~40 % | Cần thêm phần đặc trưng hóa (→ D-C) để đủ sức |

**Quy tắc:** nếu bạn rút gọn xuống **A-4**, hãy **kết hợp** với nhánh **D-C** (đặc trưng hóa).
Một bài báo chỉ có "chứng minh cho nhãn đơn" mà không có đặc trưng hóa là bài báo **yếu**.

---

# 3. Dự phòng (b) — Tính động: khi không giữ được soundness dưới chỉ-chèn

## 3.1. Vì sao đây là vấn đề nghiêm trọng nhất về mặt kỹ thuật

Soundness của chỉ mục phụ thuộc vào **tính tươi** (freshness). Nếu bạn chèn một cạnh mới mà
chỉ mục **không** cập nhật đúng, thì:

- Chỉ mục có thể trả `FALSE` (không có đường đi) cho một cặp **đã** có đường đi mới → **âm
  tính giả** → mất toàn bộ nghĩa.
- Với chỉ-chèn (append-only), bạn **không** có phép xoá — nên lỗi không tự chữa được, nó **tích
  luỹ**.

Ba lớp dự phòng, theo thứ tự **giảm dần mức độ mạnh của đảm bảo**:

## 3.2. Ba mức dự phòng — bảng chi tiết

| Mức | Điều kiện kích hoạt | Đóng góp còn lại | Tuyên bố phải bỏ | Tiêu đề mới | Abstract mới | Reviewer nào chấp nhận |
|---|---|---|---|---|---|---|
| **B-1** | Bạn không giữ được soundness trên **chỉ-chèn tôpông** (chỉ thêm cạnh không phá vỡ thứ tự) | **Giữ nguyên O1–O6.** Chỉ thu hẹp phạm vi: động **giới hạn** ở chỉ-chèn tôpông | Bỏ: "chỉ-chèn tôpông" → thay bằng "chỉ-chèn tôpông **hoặc** chỉ-chèn đối địch có kiểm soát"; bỏ mọi tuyên bố "append-only nói chung" | *Sound Absence Certificates for Label-Constrained Reachability in Incrementally Extended Provenance Graphs* | *"…our soundness argument covers topological insertion order; for adversarial insertion orders we report an experimental characterization of when the certificate remains sound…"* | Đồ thị: PVLDB, TODS, ICDE, VLDBJ. An toàn: NDSS, IEEE S&P (nếu framing tác tử còn) |
| **B-2** | Soundness chỉ giữ được **sau khi tái kiểm định** — tức chỉ mục tạm thời có thể trả sai, nhưng một bước `revalidate` khôi phục lại | **Đóng góp thay đổi bản chất:** từ "chỉ mục âm đúng đắn luôn luôn" sang "**chứng nhận có điều kiện**": mọi `FALSE` đều đi kèm **điều kiện tái kiểm định** | Bỏ: "sound-negative" **ở mọi thời điểm**; bỏ tuyên bố "không bao giờ âm tính giả"; **thêm** tuyên bố về chi phí tái kiểm định | *Conditional Absence Certificates for Label-Constrained Reachability in Dynamic Provenance Graphs* | *"…a FALSE answer is issued with a validity condition; when the condition is violated, the index revalidates. We characterize the revalidation cost and give the conditions under which no revalidation is required…"* | Đồ thị: PVLDB, TODS, ICDE, VLDBJ. An toàn: **giảm khả năng** — reviewer an toàn thường đòi bảo đảm không thời điểm |
| **B-3** | Không giữ được soundness dưới chỉ-chèn nào; chỉ giữ được trên **ảnh chụp tĩnh** (snapshot) | **Đóng góp thay đổi bản chất:** bài báo trở thành về **ảnh chụp** (snapshot) + **quy trình tái dựng** (rebuild), không phải về cập nhật tăng dần | Bỏ: **toàn bộ** O4 (khấu hao) và mọi tuyên bố về chi phí chèn; bỏ O7 nếu cần động | *Certified Absence for Label-Constrained Reachability in Versioned Provenance Snapshots* | *"…we characterise the soundness of the certificate under snapshot semantics, and we quantify the cost of periodic full revalidation as a function of the update rate…"* | Đồ thị: TODS, ICDE, VLDBJ; PVLDB (nếu đóng góp đặc trưng hóa đủ mạnh). An toàn: **khó** — đây gần như là bài báo đồ thị thuần |

## 3.3. Ba mức "bảo đảm yếu hơn nhưng nói rõ" — định nghĩa chính xác

Đây là phần hay bị nói mơ hồ. Mỗi mức là **một cách nói khác** về cùng một cơ chế, và mỗi cách
nói **một** điều khác nhau:

| Mức | Phát biểu chính xác (bản dùng trong bài báo) | Điều nó **KHÔNG** nói |
|---|---|---|
| **B-1** | *"For every insertion sequence in which each inserted edge preserves a fixed topological order of the graph, the index answers every query soundly: a FALSE answer implies the absence of a satisfying path in the current graph."* | Không nói gì về chuỗi chèn đối địch |
| **B-2** | *"For an arbitrary append-only insertion sequence, the index answers every query soundly **after revalidation**. Each FALSE answer is accompanied by a validity condition on the insertion prefix; if the condition is violated, the answer is retracted by a revalidation step whose cost we characterise."* | Không nói gì về việc câu trả lời là **tức thời** |
| **B-3** | *"For every snapshot \(G_t\), the index built over \(G_t\) answers every query soundly with respect to \(G_t\). We characterise the amortised cost of the rebuild policy required to maintain this property under an append-only update stream."* | Không nói gì về việc câu trả lời còn đúng ở thời điểm \(t+1\) |

**Ba phát biểu này đều thành thật** — và **không** phát biểu nào nói "chúng tôi chứng minh".

**Cảnh báo về B-2:** "điều kiện tái kiểm định" phải là **kiểm tra được**, không phải "ta sẽ kiểm
tra lại khi cần". Cụ thể: một điều kiện phải là một **thuộc tính quan sát được** của chuỗi
chèn (ví dụ: "mọi cạnh mới không tạo đường đi nào tới `n`"), và phải **kiểm tra được trong
thời gian poly**. Nếu không, B-2 không khác gì B-3.

## 3.4. Mất gì khi rơi từ B-1 xuống B-2 / B-3

| Mất | Ảnh hưởng |
|---|---|
| **Tuyên bố "sound-negative" không điều kiện** | Đây là **tên của đề tài**. Mất nó = mất framing |
| **O4 (khấu hao)** | Ở B-3, mất hẳn O4. Ở B-2, O4 biến thành "chi phí tái kiểm định" — vẫn giữ được nhưng phải đo lại |
| **Venue an toàn** | B-2, B-3 gần như **không** vào được NDSS / IEEE S&P / USENIX Security nếu framing tác tử là chính |
| **Điểm mới** | B-2 vẫn có điểm mới: *"soundness có điều kiện + chi phí tái kiểm định"* là một vấn đề **chưa** được nghiên cứu kỹ trong tài liệu này. Nhưng bạn phải **chứng minh** nó còn mới — `NOVELTY_VERIFICATION_REPORT.md` |

**Khuyến nghị thực tế:** B-1 và B-2 đều **đáng đi tiếp**. B-3 là **sàn** — nó biến bài báo
thành bài báo đồ thị, và lúc đó hãy cân nhắc nhánh D-B (`12` §8.2).

---

# 4. Dự phòng (c) — Dữ liệu: khi không có tập dữ liệu công khai nào dùng được

## 4.1. Ba bước, theo đúng thứ tự yêu cầu

```text
Bước 1: INSTRUMENTATION (thu thập có ghi nhãn)
    ↓ thất bại?
Bước 2: SYNTHETIC có ground truth công bố
    ↓ thất bại?
Bước 3: BỎ framing tác tử (chuyển D-B)
```

**Lưu ý về thứ tự này:** trong `GO_NO_GO_DECISION.md` §5 K5, điều kiện là *"neither a working
synthetic pipeline **nor** a credible instrumentation prototype"* — tức **cả hai** phải thất bại
mới kích hoạt K5. Vì vậy trên thực tế, **bước 2 (synthetic) dễ hơn và nhanh hơn bước 1**, và
với lịch 15 tháng, tài liệu `10_KE_HOACH_15_THANG.md` đặt bộ sinh tổng hợp ở Tuần 13–15 và
instrumentation ở Tuần 16–24. Nghĩa là **synthetic đến trước** — và đó là **đúng**: nếu
instrumentation thất bại, bạn vẫn còn synthetic để dựa vào.

## 4.2. Ba mức dự phòng — bảng chi tiết

| Mức | Điều kiện kích hoạt | Đóng góp còn lại | Tuyên bố phải bỏ | Tiêu đề mới | Abstract mới | Reviewer nào chấp nhận |
|---|---|---|---|---|---|---|
| **C-1** | Instrumentation **thành công**: thu được DAG nhân quả có nhãn từ ≥ 1 phiên tác tử thật | **Mạnh nhất.** Giữ O1–O7. Thêm: "hiệu lực thực địa" | Bỏ: giới hạn "không có dữ liệu thật" | *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs* | Không đổi (thêm câu: *"We validate on provenance graphs collected from N live agent sessions."*) | Tất cả: đồ thị (PVLDB, TODS, ICDE, VLDBJ) **và** an toàn (IEEE S&P, USENIX Security, CCS, NDSS). Đây là **nhánh duy nhất** mở được cả hai nhóm venue |
| **C-2** | Instrumentation **thất bại**, synthetic **thành công** | Giữ O1–O6 + bộ sinh. Framing tác tử trở thành **ứng dụng tiềm năng** | Bỏ: mọi tuyên bố "trong thực tế"; bỏ O7 như một mục; bỏ "hiệu lực thực địa" | *Sound Absence Certificates for Label-Constrained Reachability in Dynamic Provenance Graphs* (bỏ "AI-Agent") **+** một câu phụ đề về ứng dụng | *"…We motivate the problem with AI-agent provenance graphs and provide an agent-shaped synthetic generator; our evaluation is on synthetic data, and we do not claim empirical validity on live agent systems."* | Đồ thị: PVLDB, TODS, ICDE, VLDBJ. An toàn: **có thể** — NDSS, IEEE S&P, USENIX Security, CCS — **với điều kiện** framing phải được diễn đạt đúng ngay từ abstract, không phải thêm vào sau |
| **C-3** | Cả hai đều thất bại | Chỉ giữ O1, O5, bộ sinh. **Không** còn đóng góp thực nghiệm về tác tử | Bỏ: **mọi** tuyên bố về tác tử AI; bỏ O7; bỏ mọi framing "an toàn hệ thống thật" | *Differential Certification of Runtime Monitors for Label-Constrained Reachability* (nhánh D-D) | *"…We specify a three-valued reference semantics for label-constrained reachability and provide an open differential certification harness with a labelled-DAG generator and published ground truth. The harness detects real defects in two independently written index implementations…"* | Tất cả venue đồ thị (vì không cần dữ liệu thật); **rất khó** ở venue an toàn — bài báo không có tuyên bố an toàn nào |

## 4.3. Bảng "claim điều kiện" — C-2 là trạng thái khó nhất

C-2 là trạng thái **nguy hiểm nhất về mặt liêm chính học học**, vì nó cho phép bạn **giữ**
framing tác tử trong khi **không có** bằng chứng trên tác tử. Đây là chính xác loại lỗi mà
reviewer an toàn hay bắt.

| Viết thế này | Vấn đề | Viết thế này |
|---|---|---|
| ❌ *"We evaluate APEX on real AI-agent provenance graphs"* | Không có | ✅ *"We motivate the problem with AI-agent provenance graphs and provide an agent-shaped synthetic generator; our evaluation is on synthetic data."* |
| ❌ *"APEX detects no data leakage in agent flows"* | Không có đồ thị thật → không có dữ liệu để phát hiện | ✅ *"On synthetic agent-shaped graphs, APEX certifies absence for N% of label-constrained reachability queries."* |
| ❌ *"This makes agent systems safer"* | Không có bằng chứng | ✅ *"Our results are a necessary building block for such guarantees; we do not evaluate real-agent safety."* |
| ❌ *"We show APEX is sound on agent provenance"* | Chỉ đo trên tổng hợp | ✅ *"We verify the soundness condition on synthetic agent-shaped graphs; the condition itself is stated independently of any dataset."* |

**Nguyên tắc:** trong C-2, từ **"agent"** xuất hiện trong abstract chỉ được dùng để **mô tả
động cơ** (motivation) và **hình dạng** (shape) của đồ thị tổng hợp. Nó **không** được dùng
để **mô tả kết quả**.

## 4.4. Bổ sung: nếu chỉ có một hệ thống thật

Một trường hợp thực tế rất hay xảy ra: bạn **có** instrumentation trên **một** hệ thống
nội bộ. Khi đó:

- **Được gọi là "case study"**, không phải "đánh giá trên dữ liệu thật".
- Bắt buộc có: (i) mô tả **chi tiết** hệ thống (đây là loại thông tin mà reviewer hệ thống
  **muốn** có, và là nơi bạn có thể tạo lợi thế); (ii) **giới hạn độ nội tại** rõ ràng
  ("một hệ thống, một mô hình tác tử, một loại chính sách"); (iii) **không** dùng nó để
  khái quát hoá.
- **Không** được công bố dữ liệu thô nếu có rủi ro pháp lý — chỉ công bố **đặc trưng đã tổng
  hợp** hoặc cung cấp truy cập có kiểm soát.

---

# 5. Dự phòng (d) — Kết quả âm: khi đo ra kết quả âm

**Điều kiện tiên quyết:** kết quả âm phải đạt đủ **N-1…N-7** trong `_SUP_12_TIEU_CHI_DANH_GIA_RQ.md`
§4.2 (5 họ đồ thị, 2 chế độ gán nhãn, 2 chế độ chèn, dải \(\sigma\) rộng, điều kiện giới
hạn, chỉ số fidelity hoặc đe dọa độ tin cậy, kết luận đúng mẫu). Nếu **không** đạt, đây **không**
phải kết quả âm — nó là một quan sát trên phạm vi hẹp, và bạn **không** được dùng D-1/D-2/D-3.

## 5.1. D-1 — Đóng góp thuần lý thuyết

**Khi nào chọn:** bạn **có** thể chứng minh một đặc trưng (H3) và muốn bài báo là **lý thuyết**.

| Mục | Nội dung |
|---|---|
| **Đóng góp trở thành** | Một **đặc trưng** (characterisation) của chế độ sound-partial dưới ràng buộc nhãn: chế độ **rỗng** trong họ đồ thị nào, và bằng chứng không phải trong họ nào |
| **Tuyên bố phải bỏ** | (1) "Tồn tại chỉ mục sound-partial hiệu quả" — **bỏ hẳn**; (2) mọi tuyên bố về CAR/độ trễ của APEX — **bỏ**; (3) O7 (tác tử) nếu không có dữ liệu; (4) framing "chứng nhận vắng mặt là chìa khoá cho an toàn" → thành **bài học rút ra** |
| **Tiêu đề mới** | *Impossibility Boundary for Sound-Negative Partial Label-Constrained Reachability Indexes* |
| **Abstract mới** | *"We characterise the regime in which a sound-negative, partial index for label-constrained reachability can exist. We show that under label constraints the antichain summary that a sound partial index must maintain is super-quadratic in the worst case, and we identify a structural condition on the labelled graph family under which this bound is attained. We also give a positive case: for [họ X] the regime is non-empty and a [họ] certificate exists. Our characterisation is independent of any proposed index and holds for all four label languages we consider."* |
| **Cấu trúc bài báo** | §1 Vấn đề → §2 Ngữ nghĩa ba giá trị (O1) → §3 Định nghĩa chế độ sound-partial → §4 **Đặc trưng và cận dưới** (giữ chỗ cho T2/T3, đã chứng minh) → §5 Hệ quả: chế độ rỗng → §6 Thực nghiệm xác nhận kích thước antichain → §7 Mở rộng và giới hạn |
| **Điểm mạnh** | Không cần thuật toán hiệu quả. Kết quả âm **là** kết quả. Chỉ cần lời chứng minh đúng. |
| **Điểm yếu** | Cần **kỷ luật phạm vi tuyệt đ absol**. Một lỗi phạm vi = desk reject. |
| **Reviewer nào chấp nhận** | **TODS**, **PVLDB**, **ICDE**, **VLDBJ** (đặc trưng hóa là loại bài chuẩn ở đây). **VLDBJ** phù hợp nhất vì chấp nhận kết quả lý thuyết. An toàn: **rất khó** — cần framing bảo mật riêng |

## 5.2. D-2 — Đóng góp hệ thống

**Khi nào chọn:** bạn **không** có lời chứng minh, nhưng bạn **có** một hệ thống chạy tốt, một
bộ chứng nhận vi sai mạnh, và các phép đo thuyết phục.

| Mục | Nội dung |
|---|---|
| **Đóng góp trở thành** | Một **hệ thống** thực thi: chỉ mục APEX (hoặc một monitor khác) + bộ chứng nhận vi sai + quy trình tái kiểm định + bộ sinh. Bài báo là **"một hệ thống đo và chứng nhận"** |
| **Tuyên bố phải bỏ** | (1) Mọi tuyên bố lý thuyết về T1–T5 → chuyển sang phụ lục "đề xuất"; (2) "chứng minh" → "kiểm chứng thực nghiệm"; (3) tuyên bố novelty về thuật toán → chuyển sang novelty về **hệ thống** |
| **Tiêu đề mới** | *An Open Differential Certification Harness for Runtime Monitors on Labelled Provenance Graphs* |
| **Abstract mới** | *"We present a differential certification harness for runtime monitors that answer label-constrained reachability queries on dynamic labelled provenance graphs. The harness maintains an independent brute-force oracle and, for every negative answer a monitor issues, verifies a machine-checkable witness. We report the harness's detection of three classes of defect in two independently written monitor implementations, and provide a labelled-DAG generator with published ground truth. The artefact is designed to be reused: third-party monitors can be certified against the same reference semantics."* |
| **Cấu trúc bài báo** | §1 Vấn đề (giám sát runtime) → §2 Ngữ nghĩa tham chiếu (O1) → §3 Mô hình tài trọng & đe dọa → §4 Thiết kế harness → §5 Kết quả phát hiện lỗi (F-01…F-0x) → §6 Bộ sinh & đánh giá → §7 Tái sử dụng & giới hạn |
| **Điểm mạnh** | **Không phụ thuộc** vào việc chỉ mục có tồn tại. Đây là nhánh "**vô điều kiện**" (`GO_NO_GO_DECISION.md` §7). F-01/F-02/F-03 **đã** được phát hiện → bằng chứng giá trị thực |
| **Điểm yếu** | Bài báo phải thuyết phục reviewer rằng **công cụ** đáng publish. Cần: tài liệu sử dụng tốt, artefact sạch, và **ví dụ** về việc người khác đã dùng nó |
| **Reviewer nào chấp nhận** | **ICSE**, **FSE**, **ASE**, **TOSEM**, **EMSE** (hướng công cụ & phương pháp). **PVLDB** (nếu gắn mạnh với đồ thị). An toàn: **rất khó** — không có tuyên bố an toàn |

## 5.3. D-3 — Đóng góp phương pháp thực nghiệm

**Khi nào chọn:** bạn **không** có lời chứng minh, **không** có đồ thị tác tử thật, nhưng bạn
**có**: bộ sinh tổng hợp có ground truth, một đồ thị tham chiếu, và một **phát hiện về phương
pháp** đáng publish (ví dụ: "các phép đo reachability phổ biến đều sai theo một cách cụ thể",
hoặc "đánh giá hiện tại về nhãn trên đồ thị nhân quả là không đủ").

| Mục | Nội dung |
|---|---|
| **Đóng góp trở thânh** | Một **phương pháp đo** (benchmark, bộ sinh có ground truth công bố, quy trình đánh giá) kèm một **phát hiện về phương pháp** |
| **Tuyên bố phải bỏ** | (1) Mọi tuyên bố về APEX như một đóng góp; (2) T1–T5 → phụ lục; (3) mọi tuyên bố "chứng nhận" nếu bộ chứng nhận không đủ mạnh → giữ ở mức "công cụ kiểm chứng" |
| **Tiêu đề mới** | *How Well Do We Measure Label-Constrained Reachability? A Ground-Truth Benchmark for Labelled Provenance Graphs* |
| **Abstract mới** | *"Reachability on labelled provenance graphs is widely measured with metrics whose soundness is rarely verified. We build a labelled-DAG generator with published ground truth, and use it to audit [N] existing reachability evaluation practices across [M] papers. We find that [phát hiện cụ thể, đã đo]. We release the generator, the ground truth, and the audit protocol so that future evaluations can report certified coverage."* |
| **Cấu trúc bài báo** | §1 Vấn đề (đo sai ở đâu) → §2 Mô hình nhãn → §3 Bộ sinh + ground truth → §4 Kiểm toán các thực hành đánh giá hiện có → §5 Phát hiện → §6 Bộ protocol & artefact → §7 Giới hạn |
| **Điểm mạnh** | Phát hiện về phương pháp có **giá trị dài hạn** và **không** phụ thuộc vào thuật toán của bạn. Bài báo này **vẫn đúng** ngay cả khi APEX thất bại |
| **Điểm yếu** | Cần **thật sự** kiểm toán được N thực hành đánh giá — tốn thời gian đọc. Và "phát hiện" phải **đủ cụ thể**, không phải "chúng tôi thấy chưa ai làm tốt" |
| **Reviewer nào chấp nhận** | **VLDBJ** (đặc trưng đánh giá), **PVLDB** (nếu có phát hiện kỹ thuật), **ICSE/FSE/ASE** (nếu kiểm toán phần mềm), **EMSE** (phương pháp thực nghiệm) |

## 5.4. Bảng so sánh D-1 / D-2 / D-3

| Tiêu chí | **D-1** (lý thuyết) | **D-2** (hệ thống) | **D-3** (phương pháp) |
|---|---|---|---|
| **Phụ thuộc T1** | ❌ Cần lời chứng minh **khác** (đặc trưng), nhưng không cần T1 | ❌ **Không** | ❌ **Không** |
| **Phụ thuộc dữ liệu thật** | ❌ Không | ⚠️ Không bắt buộc, nhưng càng nhiều càng tốt | ❌ Không, nhưng cần nhiều bài để kiểm toán |
| **Công sức lớn nhất** | Lời chứng minh đặc trưng | Làm harness **dùng được** | Đọc và kiểm toán N thực hành |
| **Rủi ro lớn nhất** | Sai phạm vi → desk reject | Reviewer nói "chỉ là công cụ" | "Phát hiện" quá yếu |
| **Venue tốt nhất** | TODS, PVLDB, VLDBJ | ICSE, FSE, ASE, TOSEM | VLDBJ, EMSE, PVLDB |
| **Venue an toàn** | Rất khó | Rất khó | Không |
| **Có thể dùng lại cho bài sau** | Không | ✅ Có | ✅ Có |
| **Rủi ro thời gian** | Cao (lời chứng minh) | Trung bình | Trung bình |

**Quy tắc chọn (dứt khoát):**

1. **Nếu bạn có thể chứng minh H3** → **D-1**. Đây là lựa chọn **tốt nhất** về mặt học thuật.
2. **Nếu bạn không có lời chứng minh, nhưng harness có giá trị thật** → **D-2**.
3. **Nếu bạn không có lời chứng minh, harness chưa đủ mạnh, nhưng bạn có bộ sinh + phát hiện
   về phương pháp** → **D-3**.
4. **Nếu cả ba đều không** → xem ](#6-dự-phòng-cấp-bài-báo-khi-nào-bài-báo-không-còn-đáng-viết).

**Và một điều cần nhấn mạnh:** D-2 và D-3 là **vô điều kiện** — chúng không phụ thuộc vào việc
APEX tồn tại hay không. `GO_NO_GO_DECITION.md` §7 nói rõ điều này, và đó là lý do quyết định
tổng thể là **CONDITIONAL GO** chứ không phải **NO-GO**.

---

# 6. Dự phòng cấp bài báo — Khi nào bài báo không còn đáng viết

Đây là mức dự phòng cuối cùng, và nó phải **tồn tại** — không có nó, bạn sẽ không bao giờ dừng.

## 6.1. Bốn điều kiện đồng thời

Bài báo **không còn đáng viết dưới dạng một bài báo** nếu **cả bốn** điều sau đồng thời:

1. **Không có** lời chứng minh nào (T1–T5 đều chưa chứng minh, và không có lời chứng minh
   **thay thế** nào cho H3);
2. **Không có** kết quả âm đạt đủ N-1…N-7;
3. **Không có** artefact nào đáng dùng (harness không phát hiện lỗi nào nữa, bộ sinh không dùng
   được, tài liệu sử dụng không tồn tại);
4. **Không có** phát hiện nào về phương pháp đánh giá (D-3).

**Lưu ý điều kiện 3:** điều này **hiếm**, vì F-01/F-02/F-03 **đã** được phát hiện. Vì vậy
điều kiện 3 gần như **không bao giờ** thành sự thật — trừ khi bạn **không** làm gì để giữ
harness ở trạng thái phát hiện lỗi. Nói cách khác: **hãy giữ harness sống**.

## 6.2. Khi đó thì sao?

| Việc | Chi tiết |
|---|---|
| **Dừng dự án nghiên cứu** | Ghi kết thúc trong `NOTES/`. Đây là một **quyết định có giá trị**. |
| **Không nộp bài hấp dẫn** | Một bài báo yếu **tốn uy tín hơn** là không nộp. |
| **Lưu lại artefact** | Đưa lên kho công khai (Zenodo) với **DOI** (Zenodo cấp DOI miễn phí). Đây là **một tài sản** có trích dẫn được. TTP là tiền lệ: nó là **một tác giả duy nhất**, preprint trên Zenodo. |
| **Bài báo "học"** | Một bài báo tổng quan ngắn ở venue nhỏ: *"What We Learned Trying to Build a Sound-Negative Partial Label-Constrained Reachability Index"* — **loại bài này có sức sống riêng** trong cộng đồng, và nó **trung thực**. |
| **Chuyển kỹ năng** | Bạn sẽ có: harness kiểm thử vi sai, thiết kế thực nghiệm có hạt giống, thống kê không tham định, quy trình nghiên cứu có tài liệu. Tất cả đều **chuyển ngành được**. |

## 6.3. Quy tắc 5 phút

Khi bạn đang phân vân "bài báo này còn đáng viết không?", hãy trả lời **năm câu hỏi này** — mỗi
câu chỉ mất một phút:

1. Nếu reviewer hỏi "đóng góp chính của bạn là gì?", tôi có câu trả lời **một câu** không?
2. Nếu reviewer hỏi "bằng chứng ở đâu?", tôi chỉ được vào **một** artefact cụ thể không?
3. Nếu reviewer hỏi "cái này mới ở chỗ nào?", tôi có **một** câu trả lời với **phạm vi** không?
4. Nếu reviewer hỏi "bạn đã thử gì và nó không hiệu quả?", câu trả lời của tôi **làm bài báo mạnh hơn** chứ không làm bài báo yếu hơn?
5. Nếu reviewer hỏi "tại sao tôi nên tin bạn?", tôi có **một** câu trả lời kiểm tra được không?

**Nếu bạn trả lời "không" cho bất kỳ câu nào** → đó là thông tin. Đừng ép mình nộp. Hãy đi
đến D-2 hoặc D-3, hoặc [§6.2](#62-khi-đó-thì-sao).

---

# 7. Ma trận quyết định nhanh

Dùng bảng này khi bạn **đang phân vân**, để xem bạn đang ở đâu và có thể đi đâu.

| Tình huống | Bạn đang ở đâu | Đi đến | Mất gì | Còn giữ gì |
|---|---|---|---|---|
| T1 không chứng minh được cho `Regular` | A-1 | **A-2** | Tuyên bố "chứng minh cho mọi họ" | Toàn bộ đóng góp kiến tạo |
| T1 không chứng minh được cho `Conjunctive` | A-2 | **A-3** | Tuyên bố về `Conjunctive` + `Monotone` + `Regular` | O1, O5, O6; thêm phân tích ranh giới |
| Không giữ soundness dưới chèn đối địch | B-1 | **B-1 thu hẹp** | Tuyên bố "append-only nói chung" | Không mất gì quan trọng |
| Không giữ soundness dưới bất kỳ chèn nào | B-1/B-2 | **B-2** | Tuyên bố "sound-negative luôn luôn"; O4 đổi nghĩa | O1, O2 (điều kiện), O5, O6 |
| Chỉ giữ được soundness trên snapshot | B-2 | **B-3** | O4; framing động | O1, O5, O6 (đo trên snapshot) |
| Không có dữ liệu thật | C-1 | **C-2** | "hiệu lực thực địa"; O7 như một mục | O1–O6; framing tác tử → động cơ |
| Không có dữ liệu thật **và** không có synthetic | C-2 | **C-3** | Mọi tuyên bố về tác tử | O1, O5, bộ sinh |
| Đo ra kết quả âm đủ điều kiện | D-A | **D-1** | Tuyên bố "tồn tại chỉ mục" | O1, O3, O5, O6 |
| Không chứng minh được, harness tốt | D-A | **D-2** | T1–T5 → phụ lục; novelty về thuật toán | O1, O5, bộ sinh, F-01…F-0x |
| Không chứng minh được, harness yếu, có phát hiện về đo lường | D-A | **D-3** | T1–T5; APEX như đóng góp | Bộ sinh + phát hiện về phương pháp |
| Cả bốn điều kiện §6.1 đều đúng | — | **[§6.2](#62-khi-đó-thì-sao)** | Bài báo | Artefact + kỹ năng + uy tín |

---

# 8. Bài tập (8 bài, kèm đáp án)

**Bài 14.1.** Bạn chỉ chứng minh được T1 cho `Singletons` và `Conjunctive`. Hãy viết:
(a) tiêu đề mới, (b) abstract mới (≤ 200 từ), (c) danh sách tuyên bố phải bỏ, (d) cấu trúc
bài báo mới, (e) venue phù hợp.

<details><summary>Đáp án</summary>

Đây là mức **A-3** (vì `Monotone` và `Regular` không có kết quả).

**(a) Tiêu đề mới:**

> *Sound Absence Certificates for Label-Constrained Reachability: Soundness for Conjunctive Labels and a Boundary for Monotone Labels*

**(b) Abstract mới:**

> *"Label-constrained reachability asks whether a path exists whose accumulated label set contains
> a given label set. We study whether an index over dynamic labelled provenance graphs can
> *certify absence* — answer "no such path" — while occupying less than a quadratic amount of
> space. We specify a three-valued semantics in which an index may answer TRUE, FALSE (certified
> absence) or UNKNOWN, and we state a soundness condition under which a FALSE answer implies the
> absence of a satisfying path. We prove this condition for the Conjunctive label language, in
> which edges carry label sets and a path satisfies a query when the union of its edge labels
> covers the query set. For the Monotone language, where labels are partially ordered and
> satisfaction is monotone in that order, we show that the certificate construction requires an
> antichain summary that is super-quadratic in the worst case, which bounds the admissible
> regime for partial sound-negative indexing under monotone constraints. We make no claim for the
> Regular language, which we leave open. All results are stated independently of any proposed
> index, and we provide a differential certification harness that empirically verifies the
> soundness condition on synthetic labelled DAGs."*

**(c) Tuyên bố phải bỏ:**

| Bỏ | Thay bằng |
|---|---|
| "T1 chứng minh cho **mọi** họ nhãn" | "T1 chứng minh cho `Conjunctive`" |
| "chúng tôi hỗ trợ `Monotone`" | "`Monotone` được đặc tả và **phân tích**; chứng minh soundness **chưa** có" |
| "chúng tôi hỗ trợ `Regular`" | "`Regular` **chưa** được đề cập trong kết quả chính; đưa vào §Mở rộng" |
| "kết quả âm cho `Monotone`" | "**phân tích** cận dưới cho `Monotone`" — và phải cẩn thận: nếu chưa chứng minh thì đây là **trực giác có cơ sở**, ghi rõ nhãn |
| Mọi tuyên bố về hiệu quả của APEX **trên `Monotone`/`Regular`** | Chỉ báo cáo cho `Conjunctive` (và `Singletons` nếu có) |
| "chứng minh" cho T2/T3/T4/T5 nếu chưa có | Đề xuất trong phụ lục |

**(d) Cấu trúc bài báo mới:**

```text
§1  Introduction
    1.1 Label-constrained reachability on dynamic provenance graphs
    1.2 What "certified absence" means, and why it is hard
    1.3 Contributions (đã cập nhật theo A-3)
§2  Background and Related Work
§3  Model and Three-Valued Semantics          [O1 — không đổi]
§4  The Soundness Condition                    [O2 — thu hẹp cho Conjunctive]
§5  Soundness for the Conjunctive Label Language
    5.1 The condition
    5.2 Theorem (soundness, Conjunctive)  ← LỜI CHỨNG MINH THẬT
    5.3 Discussion: why Singleton labels are a special case
§6  A Boundary for Monotone Labels              ← PHẦN ĐẶC TRƯNG HÓA MỚI
    6.1 Monotone semantics
    6.2 The antichain summary and its cost
    6.3 Proposition (obstruction)  ← định lý đề xuất, nêu rõ trạng thái
§7  Experimental Protocol and the Certification Harness    [O5 — không đổi]
§8  Evaluation on Synthetic Labelled DAGs                [O6 — thu hẹp phạm vi]
§9  Limitations and Open Problems
    9.1 The Regular language is untouched
    9.2 Section 6 gives a boundary analysis, not a complete characterisation
    9.3 No general soundness proof for Monotone labels
§A  Proposed but Unproved Statements (T2, T3, T4, T5)  ← chuyển T1-T5 ra phụ lục
```

**(e) Venue:**

- **Tốt nhất:** **TODS** (chấp nhận cả đặc trưng lý thuyết lẫn hệ thống) hoặc **PVLDB**.
- **Cũng tốt:** **ICDE**, **VLDBJ**.
- **An toàn:** **NDSS** / **IEEE S&P** — **chỉ khi** framing tác tử vẫn còn và bạn **thành thật**
  rằng đánh giá là trên đồ thị tổng hợp.
- **Không phù hợp:** venue đòi hỏi cả 4 họ nhãn được chứng minh.

**Điểm quan trọng của câu trả lời:** bản viết lại này **không** giảm giá trị của bài báo — nó
**làm bài báo trung thực hơn**, và thay đổi **loại** đóng góp từ "chứng minh rộng" sang
"chứng minh hẹp + ranh giới". Ranh giới là **một kết quả**, không phải một sự thiếu vắng.

</details>

**Bài 14.2.** Instrumentation thất bại, synthetic thành công. Hãy viết đoạn abstract (≤ 200 từ)
cho mức C-2, **và** đánh dấu rõ chỗ nào từ "agent" được phép xuất hiện và chỗ nào không.

<details><summary>Đáp án</summary>

**Abstract mới (mức C-2):**

> *"Label-constrained reachability asks whether a path exists whose accumulated label set contains
> a given label set. This problem arises when monitoring provenance graphs in which edges carry
> labels such as data classifications, tool invocations, or agent actions. We study indexes that
> can *certify absence*: answer that no satisfying path exists, rather than merely failing to find
> one. We specify a three-valued semantics in which an index may answer TRUE, FALSE (certified
> absence) or UNKNOWN, and we state a soundness condition under which a FALSE answer implies the
> absence of a satisfying path; we prove this condition for the Conjunctive label language and
> state it as an open proposition for the remaining languages. We evaluate the resulting index
> against an independent brute-force oracle on synthetic labelled DAGs generated by a
> labelled-DAG generator that we release with published ground truth. **We motivate the problem
> with AI-agent provenance graphs and provide an agent-shaped synthetic generator; our evaluation
> is on synthetic data, and we make no claim about empirical behaviour on live agent systems.**"*

**Đánh dấu các chỗ "agent":**

| Vị trí | Chỗ "agent" | Được phép? | Vì sao |
|---|---|---|---|
| Câu 2 | "agent actions" (mô tả **nhãn cạnh** có thể mang gì) | ✅ **Được** | Đây là **mô tả động cơ**: nó nói nhãn trong thế giới tác tử có thể là gì. Không phải kết quả. |
| Câu cuối | "AI-agent provenance graphs" (nguồn cảm hứng) | ✅ **Được** | Là **động cơ**, ngay trước mệnh đề giới hạn. |
| Câu cuối | "agent-shaped synthetic generator" | ✅ **Được** | Mô tả **hình dạng** của dữ liệu tổng hợp. Nói rõ là *shaped*. |
| — | "We evaluate on real agent provenance graphs" | ❌ **Không** | Không có dữ liệu thật. |
| — | "APEX detects no leakage in agent flows" | ❌ **Không** | Không có luồng thật để phát hiện. |
| — | "APEX is sound on agent provenance graphs" | ❌ **Không** | Chỉ đo trên tổng hợp. |
| — | "This improves agent system security" | ❌ **Không** | Không có bằng chứng. |
| — | "Our results validate the approach for agent deployment" | ❌ **Không** | Vượt quá bằng chứng. |

**Ba câu bắt buộc phải có trong abstract của C-2:**

1. **Một câu giới hạn tường minh** ("our evaluation is on synthetic data, and we make no claim
   about empirical behaviour on live agent systems").
2. **Một câu nói rõ tầm của kết quả** ("we prove … for the Conjunctive label language and state
   it as an open proposition for the remaining languages").
3. **Từ "agent" chỉ đi kèm với mô tả/động cơ/hình dạng**, không đi kèm với động từ kết quả
   ("we show", "we find", "our results demonstrate") mà không có "on synthetic".

**Điểm cốt lõi:** một reviewer an toàn sẽ không phạt bạn vì thiếu dữ liệu thật — họ sẽ phạt
bạn vì **giấu** việc thiếu dữ liệu thật. Câu giới hạn tường minh là thứ **biếu quyền bạn
từ "trông giống quảng cáo" thành "đáng tin"**.

</details>

**Bài 14.3.** Bạn chỉ giữ được soundness trên **ảnh chụp tĩnh**. Hãy mô tả bài báo mới: tiêu đề,
abstract, mục O4 xử lý thế nào, và cấu trúc §3–§4.

<details><summary>Đáp án</summary>

Đây là mức **B-3**.

**(a) Tiêu đề:**

> *Certified Absence for Label-Constrained Reachability in Versioned Provenance Snapshots*

**(b) Abstract:**

> *"Label-constrained reachability asks whether a path exists whose accumulated label set contains
> a given label set. We study how far a *partial* index over a labelled provenance graph can be
> pushed towards certifying absence — answering that no satisfying path exists — rather than
> merely failing to find one. Because the soundness of such a certificate depends on the
> freshness of the index, we distinguish three regimes and give an explicit guarantee for each:
> a sound and complete index over a static snapshot; a sound index under topological insertion
> order; and, under arbitrary append-only insertion, an index whose certificates carry validity
> conditions that are discharged by a revalidation step whose cost we characterise. We quantify
> the trade-off between update frequency, revalidation cost, and the fraction of queries that can
> be answered with a certificate, and we report the resulting curve on synthetic labelled DAGs.
> Our results are stated independently of any proposed index, and we provide a differential
> certification harness with a published generator and ground truth."*

**(c) O4 (chi phí khấu hao) xử lý thế nào:**

| Khía cạnh | Xử lý |
|---|---|
| **T4 (đề xuất định lý khấu hao)** | Chuyển sang **phụ lục "Các phát biểu đề xuất chưa chứng minh"**, nêu rõ **chưa** chứng minh |
| **Chi phí chèn** | **Không còn là metric chính**. Thay bằng: **chi phí tái dựng toàn bộ** (full rebuild cost) như một hàm của tỉ lệ chèn |
| **Số liệu cần đo** | (i) chi phí rebuild toàn bộ theo chu kỳ; (ii) **tỉ lệ truy vấn** được trả lời `FALSE` hợp lệ **giữa hai lần rebuild**; (iii) **cửa sổ staleness** (số chèn tối đa trước khi phải rebuild) |
| **Metric mới** | **"Cửa sổ hiệu lực"** (validity window): số cạnh chèn mà index chịu được trước khi chứng nhận trở nên không đáng tin. Đây là một **metric tự nhiên** và **có thể đo** |
| **Kết luận** | Không còn nói "APEX cập nhật hiệu quả". Nói: *"Given an insertion rate \(\lambda\), a rebuild period of \(T\) yields a validity window of \(\lambda T\) insertions; we report the resulting trade-off."* |

**(d) Cấu trúc §3–§4:**

```text
§3  Model and Three-Valued Semantics                    [O1 — không đổi]
    3.1 Labelled provenance DAGs, append-only streams
    3.2 The four label languages
    3.3 TRUE / FALSE / UNKNOWN and what a certificate is
§4  Freshness and the Regimes of Guarantee              ← MỚI, thay cho §4 cũ
    4.1 The freshness requirement: why soundness needs it
    4.2 Regime S — static snapshot: sound and complete
    4.3 Regime T — topological insertion: sound, incremental
    4.4 Regime A — arbitrary append-only: conditional soundness with
        revalidation, and the validity-window bound
    4.5 Proposition (revalidation bound)  ← đề xuất, nêu rõ trạng thái
§5  A Soundness Condition and its Consequence            [điều kiện thiết kế]
§6  Experimental Protocol and the Certification Harness
§7  Evaluation: rebuild cost, validity window, certified fraction
§8  Limitations and Open Problems
```

**Điểm quan trọng:** ở B-3, bạn **không** bỏ §3–§4 — bạn **viết lại** chúng. Đặc tả ngữ nghĩa
và điều kiện soundness **vẫn có giá trị**, và chúng trở thành phần **"khi nào đảm bảo có hiệu
lực"**, là câu hỏi trung tâm của bài báo.

**Điểm thứ hai:** B-3 **gần như không còn là bài báo an toàn**. Nếu framing tác tử là trọng
tâm, hãy cân nhắc chuyển sang nhánh D-B (bài báo đồ thị thuần) — vì khi đã chấp nhận mất
tính động, bạn đang viết bài báo đồ thị có gắn "chứng nhận", và đó là một bài báo hợp lệ,
chỉ là **không phải bài báo an toàn**.

</details>

**Bài 14.4.** Bạn đo ra kết quả âm đủ điều kiện (5 họ đồ thị, 2 chế độ gán nhãn, 2 chế độ
chèn) nhưng **không** chứng minh được T1. Bạn chọn nhánh nào? Viết tiêu đề và abstract.

<details><summary>Đáp án</summary>

**Chọn nhánh D-1** (đặc trưng hóa / kết quả âm) — **nhưng** với một điều kiện quan trọng:
bài báo phải phát biểu kết quả âm như **kết quả thực nghiệm có điều kiện** (Â-2 trong
`_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` §4.1), **không** phải đặc trưng lý thuyết đã chứng minh. Đây là
điểm khác biệt giữa D-1 "đầy đủ" và D-1 "thực nghiệm" — và tôi khuyến nghị **đặt tên
riêng** cho bản thực nghiệm để không nhầm với đặc trưng đã chứng minh.

**(a) Tiêu đề:**

> *When Does Certified Absence Become Impossible? An Empirical Soundness Boundary for Label-Constrained Reachability Indexes*

*(Chữ "Empirical" trong tiêu đề là **có chủ đích** — nó báo cho reviewer ngay rằng đây là
kết quả đo, không phải định lý.)*

**(b) Abstract:**

> *"Partial reachability indexes trade space for query cost by refusing to decide reachability
> when their summary is insufficient. We ask when such an index can go further and *certify
> absence* — answer that no satisfying path exists — for label-constrained reachability, where
> the space cost of the label summary may grow with the product of the label sets encountered.
> We specify a three-valued semantics for certified absence, state the soundness condition an
> index must satisfy to certify absence soundly, and identify the summary that such an index
> must maintain: an antichain over accumulated label sets. We then measure the size of that
> antichain on labelled DAGs from five graph families, across four label-alphabet sizes, under
> both independent and profile-correlated label assignment, and under both topological and
> adversarial insertion order. **On all five families and under both label-assignment regimes,
> the measured antichain sizes grew super-quadratically in the number of vertices. Our finding
> is therefore that, within the graph families and label distributions surveyed here, the
> sound-partial regime for label-constrained certified absence is empty.** We make no claim
> beyond this scope: graphs outside these families, or label distributions outside the two
> regimes studied, may behave differently. We report the measurement protocol, the generator with
> published ground truth, and a differential certification harness so that the finding can be
> independently reproduced and extended."*

**(c) Vì sao D-1 chứ không phải D-2 hay D-3:**

| Tiêu chí | Đánh giá |
|---|---|
| Có kết quả âm đủ điều kiện? | ✅ → D-1 là lựa chọn đầu tiên |
| Có lời chứng minh H3? | ❌ → không được gọi là "đặc trưng đã chứng minh"; phải là **thực nghiệm** |
| Harness có đủ mạnh để là sản phẩm chính? | Không rõ → giữ O5 như **hỗ trợ tái lập**, không phải đóng góp chính |
| Có phát hiện về phương pháp đo lường? | Không → D-3 không phải lựa chọn |

**(d) Các tuyên bố phải bỏ:**

1. "Chúng tôi đề xuất một chỉ mục sound-negative hiệu quả" — **bỏ hẳn**, và phải bỏ ở
   **abstract**, không chỉ ở §5.
2. Mọi tuyên bố về CAR/độ trễ của APEX — **bỏ** hoặc chuyển sang phụ lục minh hoạ.
3. T1–T5 → phụ lục "Các phát biểu đề xuất chưa chứng minh".
4. Framing "đây là giải pháp cho an toàn hệ thống tác tử" → thành **bài học rút ra**:
   *"certified absence for label-constrained reachability is not attainable at acceptable space cost under the surveyed conditions; tools that need this property should assume complete reachability semantics instead."*

**(e) Venue:** **VLDBJ** (chấp nhận đặc trưng đánh giá — lựa chọn tốt nhất), **PVLDB**, **TODS**
(nếu có thêm phần lý thuyết), **ICDE**.

**Điểm mạnh nhất của câu trả lời:** bản abstract đã **nhúng sẵn** điều kiện giới hạn vào trong
chính nó ("within the graph families and label distributions surveyed here"; "We make no claim
beyond this scope"). Đây là mẫu từ `_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` §4.4 — áp dụng ngay.

**Và lưu ý:** từ "Empirical" trong tiêu đề là **sự trung thực chi phí** — nó giảm kỳ vọng của
reviewer, và nhờ vậy tăng khả năng được chấp nhận.

</details>

**Bài 14.5.** Bạn không chứng minh được gì, harness phát hiện lỗi tốt, nhưng không có dữ liệu tác
tử thật và không có phát hiện về phương pháp đo lường. Chọn nhánh nào và viết abstract.

<details><summary>Đáp án</summary>

**Chọn nhánh D-2** (đóng góp hệ thống / công cụ).

**(a) Tiêu đề:**

> *An Open Differential Certification Harness for Runtime Monitors on Labelled Provenance Graphs*

**(b) Abstract:**

> *"A monitor that watches a labelled provenance graph must decide reachability questions under
> time and space constraints, and it must decide them *soundly* if downstream policy depends on
> the answer. Verifying that property is difficult: a monitor that under-approximates reachability
> may report "no such path" for paths that exist, and the failure is silent. We present an open
> differential certification harness for such monitors. The harness maintains an independent
> brute-force oracle — implemented twice, in two different styles — over the same insertion
> stream, and checks three properties of every monitor under test: it never reports absence when
> a satisfying path exists; every absence it reports is accompanied by a witness that a reviewer
> can follow to confirm the absence independently; and its behaviour is invariant under
> relabelling, node renumbering, and edge reordering. We report the harness's detection of three
> classes of defect in two independently written monitor implementations, one of which
> (class-merging under-approximation) had produced incorrect absence answers that the monitor's
> own tests did not surface. We provide the labelled-DAG generator with published ground truth,
> a structured failure log format, and documentation sufficient for a third-party monitor author
> to certify their own implementation against the same reference semantics."*

**(c) Tuyên bố phải bỏ:**

1. T1–T5 → **phụ lục** "Các phát biểu đề xuất chưa chứng minh".
2. "Chúng tôi chứng minh soundness" → "chúng tôi **đặc tả** một điều kiện soundness và
   **kiểm chứng** nó thực nghiệm".
3. Mọi tuyên bố về **hiệu quả** của chỉ mục → bỏ (đây không phải bài báo về hiệu quả).
4. Mọi tuyên bố về **tác tử AI** → giữ ở mức "ứng dụng tiềm năng" trong §1 và §7, **không**
   ở abstract.
5. Tuyên bố novelty về **thuật toán** → chuyển sang novelty về **công cụ kiểm chứng**.

**(d) Cấu trúc bài báo:**

```text
§1  Motivation: the silent failure mode of runtime monitors
§2  A Three-Valued Reference Semantics for Label-Constrained Reachability   [O1]
§3  Threat Model and Testing Model
    3.1 What the harness can and cannot decide
    3.2 Why independent-oracle testing is the only sound approach
§4  The Harness
    4.1 Two independent oracle implementations
    4.2 The differential protocol and its three invariants
    4.3 Witness verification
    4.4 Metamorphic relations
    4.5 Structured failure logging
§5  Defects Detected
    5.1 F-01 stale frontier
    5.2 F-02 class-merging under-approximation
    5.3 F-03 stale closure
    5.4 What the monitors' own test suites did not surface
§6  Generator, Ground Truth, and Reproduction
§7  Reuse, Limitations, and Extensions
```

**(e) Venue:** **ICSE**, **FSE**, **ASE**, **TOSEM**, **EMSE**. Nếu gắn mạnh với đồ thị:
**PVLDB** (dạng artefact/experimental track). **Không** ở venue an toàn — bài báo không có tuyên
bố an toàn nào.

**Điểm quan trọng:** bản abstract này **không hề nhắc** "AI agent" — và đó là **đúng**.
D-2 là bài báo về **công cụ kiểm chứng**, và đóng góp của nó đứng độc lập với miền ứng dụng.
Thêm "agent" vào chỉ để hấp dẫn sẽ **làm yếu** bài báo, vì reviewer sẽ hỏi "vậy bạn đánh giá
trên hệ thống tác tử chưa?" và câu trả lời là "chưa".

**Điểm thứ hai:** câu *"one of which had produced incorrect absence answers that the monitor's
own tests did not surface"* là **bằng chứng giá trị** của harness. Đây là thứ biến bài báo
từ "chúng tôi làm một cái đồ chơi" thành "chúng tôi cho thấy một lớp lỗi thật".

</details>

**Bài 14.6.** Viết "kịch bản bỏ APEX hoàn toàn" theo ](#6-dự-phòng-cấp-bài-báo-khi-nào-bài-báo-không-còn-đáng-viết),
và cho biết bốn điều kiện đồng thời.

<details><summary>Đáp án</summary>

**Bốn điều kiện đồng thời:**

1. **Không** có lời chứng minh nào — T1–T5 đều chưa chứng minh **và** không có lời chứng
   minh **thay thế** nào cho H3.
2. **Không** có kết quả âm đạt đủ N-1…N-7 (`12` §4.2).
3. **Không** có artefact nào đáng dùng — harness không phát hiện lỗi nào nữa, bộ sinh không
   dùng được, tài liệu sử dụng không tồn tại.
4. **Không** có phát hiện nào về phương pháp đánh giá (D-3).

**Vì sao điều kiện 3 gần như không bao giờ đúng:** vì F-01/F-02/F-03 **đã** được phát hiện.
Điều này có nghĩa là **hãy giữ harness sống** — đừng bao giờ để nó "chạy xong" rồi bỏ không.

**Khi đó thì sao (bảng chi tiết):**

| Việc | Chi tiết |
|---|---|
| **Dừng dự án nghiên cứu** | Ghi kết thúc trong `NOTES/`. Đây là quyết định **có giá trị**. |
| **Không nộp bài hấp dẫn** | Một bài báo yếu tốn uy tín hơn là không nộp. |
| **Lưu artefact** | Zenodo, có **DOI** (miễn phí). TTP là tiền lệ: tác giả duy nhất, preprint Zenodo 2026, DOI `10.5281/zenodo.20786402` / `10.5281/zenodo.20793383` / `10.5281/zenodo.20838847` |
| **Bài báo "học"** | *What We Learned Trying to Build a Sound-Negative Partial Label-Constrained Reachability Index* — loại bài này **có sức sống riêng** trong cộng đồng, và nó **trung thực** |
| **Chuyển kỹ năng** | Harness kiểm thử vi sai, thiết kế thực nghiệm có hạt giống, thống kê không tham định, quy trình nghiên cứu có tài liệu — tất cả chuyển ngành được |

**Và một lưu ý về bài báo "học":** nó **không** phải bài báo khoe một thất bại. Nó là một bài
báo trả lời: *"những gì chúng tôi học được về ranh giới của vấn đề này"*. Ở cộng đồng đồ thị và
cộng đồng an toàn, những bài báo dạng này (negative/experience reports) **được đọc** và
**được trích dẫn** — đặc biệt khi chúng có **phương pháp rõ ràng** và **bằng chứng cụ thể**.

**Quy tắc 5 phút** (từ §6.3) là công cụ thực tế để quyết định. Nếu bạn trả lời "không" cho
bất kỳ câu nào, hãy đi đến D-2 / D-3 trước khi kết luận.

</details>

**Bài 14.7.** Bạn đã ở mức A-3 (chứng minh cho `Conjunctive`, có phân tích ranh giới cho
`Monotone`). Bây giờ bạn **không** đạt được điều kiện N-1…N-7 cho kết quả âm (chỉ đo trên 3
họ đồ thị, chỉ chế độ nhãn i.i.d.). Bạn có thể vẫn dùng hình thức "ranh giới" trong tiêu đề
không?

<details><summary>Đáp án</summary>

**Không — không được giữ nguyên hình thức "boundary" trong tiêu đề nếu kết quả âm chưa đủ
điều kiện.** Đây là một câu trả lời dứt khoát, và lý do rất cụ thể:

**Vấn đề:** "ranh giới" (boundary) là một khẳng định về **vị trí** giữa "có thể" và "không
thể". Một ranh giới đòi hỏi bằng chứng ở **cả hai phía**: (i) bên "không thể" — bằng chứng
đủ mạnh; (ii) bên "có thể" — một ví dụ phản chứng. Nếu bạn chỉ đo trên 3/5 họ đồ thị và 1/2
chế độ gán nhãn, bạn **không** xác định được ranh giới — bạn chỉ có một **điểm dữ liệu**.

**Và đây là hậu quả thực tế:** một reviewer đọc tiêu đề có chữ "boundary", hứa một đặc trưng,
rồi đọc §6 và thấy chỉ 3 họ đồ thị với 1 chế độ gán nhãn. Kết quả: reviewer đánh giá là
**"claims overreach the evidence"** — và đây là loại phản hồi gây **từ chối** chứ không phải
loại phản hồi "sửa thêm". Nó cũng làm **hỏng** uy tín của bạn cho các lần nộp sau.

**Ba lựa chọn, và tôi khuyến nghị (b):**

**(a) Giữ tiêu đề như cũ, ghi chú điều kiện trong abstract.** ✗ Không nên — abstract là
thứ ít người đọc kỹ nhất.

**(b) Đổi hình thức từ "ranh giới" sang "hiện tượng quan sát được".** ✅ **Khuyến nghị.**

> *Sound Absence Certificates for Label-Constrained Reachability: Soundness for Conjunctive Labels and an Observed Growth of the Label Summary under Monotone Labels*

Và trong abstract:

> *"For the Monotone language we report an observed phenomenon: on three of five surveyed graph
> families, under independent label assignment, the antichain summary that a sound partial index
> must maintain grew super-quadratically. Because we have not yet surveyed the remaining two
> families under profile-correlated assignment, we present this as an observation rather than a
> boundary claim, and we state the measurements required to complete the characterisation."*

**(c) Bỏ hẳn mục `Monotone` khỏi bài báo.** Không khuyến nghị — bạn mất dữ liệu đã thu thập,
và dữ liệu thực nghiệm có **giá trị**.

**Và một bước nữa bạn nên làm ngay:** **hoàn thành** N-1…N-7. Đây là **4–6 tuần công
sức đo**, không phải 4–6 tháng. Đo thêm 2 họ đồ thị × 1 chế độ gán nhãn × 1 chế độ chèn
là đủ để đạt N-1…N-4; thêm chỉ số fidelity là đủ N-5, N-6; và viết kết luận theo đúng
mẫu là N-7. **Đây là một trong những đầu tư có tỷ lệ lợi nhuận cao nhất trong toàn bộ dự
án** — vì nó biến một tuyên bố yếu thành một tuyên bố mạnh.

**Bài học tổng quát:** khi bằng chứng yếu, **giảm từ trong tiêu đề**, đừng giảm từ trong
abstract. Người đọc quyết định dựa trên tiêu đề và abstract; phần thân bài họ đọc sau khi
đã bị thuyết phục.

</details>

**Bài 14.8.** Bạn đang ở C-2 (synthetic, không có dữ liệu tác tử thật). Reviewer hỏi: *"Vậy
tại sao bài này liên quan đến AI agent? Chẳng phải đó chỉ là một bài báo đồ thị sao?"* Hãy viết
câu trả lời 150 từ, **không** được hứa hẹn quá mức.

<details><summary>Đáp án</summary>

**Câu trả lời tốt:**

> *"Cảm ơn — đó là một nhận xét đúng phần lớn, và chúng tôi muốn nói rõ điều gì đã và
> chưa được cho thấy. Có ba lý do để giữ framing tác tử. Thứ nhất, đặc tả ngữ nghĩa của
> chúng tôi được lấy từ ngữ nghĩa nhãn đã dùng trong giám sát luồng tác tử: nhãn cạnh biểu
> diễn hành động của tác tử và phân loại dữ liệu, và truy vấn là một câu hỏi như "có đường đi
> nào chứa một chuỗi hành động bị cấm không". Thứ hai, bộ sinh của chúng tôi có một hình dạng
> *agent-shaped* cụ thể — độ sâu lớp, độ rộng nhánh, tỉ lệ nhãn theo vai trò — và chúng tôi
> công bố nó để người khác dùng lại. Thứ ba, chúng tôi đưa ra một điều kiện soundness và
> một bộ chứng nhận vi sai mà chúng tôi cho rằng là **có thể dùng lại** cho bất kỳ giám sát
> nào trên đồ thị nhân quả có nhãn.
>
> Nhưng chúng tôi **không** tuyên bố gì về hệ thống tác tử thật. Đánh giá của chúng tôi là
> trên dữ liệu tổng hợp, và chúng tôi đã ghi rõ điều này ở abstract và §8. Nếu chúng tôi
> không có một đóng góp lý thuyết hoặc thực nghiệm độc lập nào ngoài miền ứng dụng, thì
> bài báo này nên được đọc như một bài báo đồ thị, và chúng tôi sẽ không phản đối."*

**Vì sao câu này mạnh:**

1. Nó **thừa nhận** — "đúng phần lớn" và "chúng tôi sẽ không phản đối". Sự thừa nhận này
   **rất** quan trọng: một reviewer ghét một tác giả cố giữ framing bằng mọi giá.
2. Nó nêu **ba lý do cụ thể**, và cả ba đều **nằm trong phạm vi bài báo** (đặc tả ngữ nghĩa,
   bộ sinh, điều kiện + harness) — không phải "tương lai sẽ thử".
3. Nó nói rõ **ranh giới** ("chúng tôi không tuyên bố gì về hệ thống tác tử thật").
4. Nó đưa ra **điều kiện** ("nếu không có đóng góp độc lập ngoài miền ứng dụng, hãy đọc nó
   như bài báo đồ thị") — điều này cho reviewer một **lối thoát** và làm họ cảm thấy an toàn
   khi chấp nhận.

**Điều KHÔNG được làm:** hứa "chúng tôi sẽ thu thập dữ liệu tác tử thật trong công trình
tương lai" như một lập luận — đó là **lập luận yếu**, vì nó đòi reviewer tin vào kế hoạch
tương lai. Nếu muốn nói về tương lai, hãy nói: *"Dữ liệu tác tử thật là một hướng công trình
tương lai; artefact của chúng tôi được thiết kế để làm việc đó khả thi."* — đó là một tuyên
bố về **thiết kế**, không phải về kết quả.

**Ghi chú thêm:** câu trả lời này là **mẫu** — bạn nên lưu nó vào `NOTES/` cùng với các câu
trả lời tương tự, để dùng lại được khi reviewer hỏi. Đó là lợi thế của việc chuẩn bị trước:
một câu trả lời viết sẵn, cân bằng, không phản ứng cảm xúc, sẽ tốt hơn nhiều so với một
câu trả lời nghĩ tức thời lúc 2 giờ sáng.

</details>

---

# 9. Vấn đề cần tác giả quyết định

Tài liệu này **không đổi hướng nghiên cứu**. Các điểm dưới đây được ghi lại để tác giả quyết
định — tôi **không** tự quyết.

| # | Vấn đề | Vì sao cần tác giả quyết định | Các lựa chọn |
|---|---|---|---|
| **VĐ-1** | **Thứ tự rút gọn họ nhãn.** Tài liệu này dùng `Regular → Monotone → Conjunctive → Singletons`. Thứ tự này dựa trên mức độ mạnh của ràng buộc nhãn. | Nếu thứ tự khác với trực giác của bạn về "họ nào quan trọng nhất với miền ứng dụng", thì thứ tự rút gọn nên ưu tiên **giá trị ứng dụng** chứ không chỉ mức độ mạnh. | (a) Theo mức độ mạnh (khuyến nghị, tức đồng nhất với nguyên tắc "thu hẹp phạm vi tuần tự"); (b) Theo giá trị ứng dụng — ví dụ `Conjunctive` là họ quan trọng nhất cho giám sát nên giữ nó lâu nhất; (c) Thu hẹp **song song** (giữ `Singletons` + `Conjunctive` luôn, rút gọn `Monotone`/`Regular` song song). **Khuyến nghị:** (c) — nó khớp với mức A-2 và tránh việc bạn phải chọn giữa hai họ có thể giữ cùng lúc. |
| **VĐ-2** | **Mức B-2 (soundness có điều kiện) có thật sự là một đóng góp publishable không?** Đây là điểm tôi **không chắc**. | Nếu B-2 không được coi là đóng góp, thì bạn chỉ còn B-3, và bài báo trở thành bài báo đồ thị thuần. | (a) Chấp nhận B-2 là đóng góp độc lập; (b) coi B-2 là bước trung gian, và nếu đến Tuần 26 chưa có kết quả riêng cho nó → hạ xuống B-3; (c) **kiểm tra novelty của B-2** trong kho 900 bài trước khi cam kết. **Khuyến nghị:** (c) — đây là một tuyên bố về khoảng trống nghiên cứu mới, và bạn **không được** tuyên bố nó nếu chưa kiểm tra. |
| **VĐ-3** | **Ngưỡng "đủ điều kiện" cho kết quả âm.** Tài liệu này dùng N-1…N-7 từ `12` §4.2. | Nó quyết định khi nào bạn được dùng hình thức "ranh giới"/"impossibility". | (a) Giữ N-1…N-7; (b) nới thành N-1…N-4 + ghi chú điều kiện; (c) thêm N-8 (kiểm tra lại với một bộ sinh **khác**). **Khuyến nghị:** (a), và nếu có thể thì (c) — vì một bộ sinh thứ hai loại bỏ nghi vấn "kết quả là đặc sản của generator". |
| **VĐ-4** | **Có nên giữ framing tác tử ở mức C-2 không?** Tôi nêu 3 lý do giữ và 3 tuyên bố phải bỏ, nhưng **cuối cùng** đây là quyết định về **chiến lược** và **uy tín**. | Giữ framing tốt hơn cho "câu chuyện" nhưng tăng rủi ro bị bắt lỗi. Bỏ framing an toàn hơn nhưng có thể làm giảm cơ hội vào venue an toàn. | (a) Giữ framing tác tử, giới hạn chặt (mức C-2); (b) Bỏ "AI-Agent" khỏi tiêu đề, giữ trong §1 và §7; (c) Bỏ hoàn toàn → D-B. **Khuyến nghị:** (b) — bạn vẫn có lý do ứng dụng mà không tạo ra một kỳ vọng mà dữ liệu không đáp ứng. |
| **VĐ-5** | **Bài báo "học" ở §6.2 có nên trở thành kế hoạch dự phòng thứ năm, hay chỉ là ghi chú?** | Bài báo dạng này có thể **được viết trong 3 tuần** từ artefact đã có. Nhưng nó chỉ nên viết khi thật sự không còn lựa chọn nào khác. | (a) Chỉ là ghi chú trong `NOTES/`; (b) trở thành kế hoạch dự phòng chính thức với điều kiện kích hoạt rõ; (c) viết **sớm** như một bản nháp, và quyết định sau. **Khuyến nghị:** (a) — viết nó sớm sẽ tạo tâm lý "đã chấp nhận thất bại" và làm giảm nỗ lực ở 6 tuần cuối. |
| **VĐ-6** | **Ngân sách giờ cho các nhánh dự phòng.** `13` §4.3 đề xuất 12 / 20 / 30 giờ cho D-A→D-B / →D-C / →D-D. | Các con số này phải khớp với ngân sách dự trữ 180 h trong `10_KE_HOACH_15_THANG.md`. | (a) 12/20/30 (đề xuất, tổng 62 h, nằm trong 180 h dự trữ); (b) 12/25/40 (tổng 77 h, cho phép đóng gói artefact kỹ hơn); (c) tính theo **phần trăm** (10 % / 15 % / 20 % của ngân sách giai đoạn đó). **Khuyến nghị:** (a) — nó đơn giản, kiểm tra được, và để lại 118 h dự trữ cho việc thực sự bất ngờ. |

</details>

---

# Nguồn tham khảo

Tất cả đường dẫn tương đối so với thư mục gốc `AI_SECURITY_RESEARCH_2027/`.

## Tài liệu trong bộ khởi động (tiếng Việt)

- `14_RESEARCH_STARTER_KIT_VI/01_TONG_QUAN_DE_TAI.md` — §4.3 (S-1/S-2, tiền đề A6), §5 (O1–O7; O5 vô điều kiện)
- `14_RESEARCH_STARTER_KIT_VI/02_BO_KHUNG_NGHIEN_CRU.md` — §4 (O1–O7), §5 (phát biểu RQ1–RQ5 nguyên văn), §5.1 (RQ5 có thể giết chết đề tài; H3 là kết quả âm công bố được), §6 (H1–H5), §11 (VĐ-1…VĐ-5)
- `14_RESEARCH_STARTER_KIT_VI/03_KHOANG_TRONG_VA_TINH_MOI.md` — §11 (VĐ-1…VĐ-6)
- `14_RESEARCH_STARTER_KIT_VI/07_MO_HINH_VA_HUONG_THUAT_TOAN.md` — §3 (đặc tả ngữ nghĩa; bốn họ nhãn), §7 (`FRESH`), §9 (F-01/F-02/F-03)
- `14_RESEARCH_STARTER_KIT_VI/08_PHUONG_AN_DU_LIEU.md` — §6 (ba nút điều khiển dữ liệu), §7.3 (mối đe dọa: kết luận âm không có thông tin), §8 (chỉ số fidelity)
- `14_RESEARCH_STARTER_KIT_VI/09_PHUONG_PHAP_NGHIEN_CRU.md` — §10 (artefact, harness), §11 (liêm chính học học), VĐ-10…VĐ-14
- `14_RESEARCH_STARTER_KIT_VI/18_TIEU_CHI_DANH_GIA_TIEN_DO.md` — §2 (chỉ số chính), §5 (giao thức baseline), §8.5.1 (ba mẫu kết luận RQ5), §9 (thống kê)
- `14_RESEARCH_STARTER_KIT_VI/12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md` — §1.3 (hai oracle độc lập), §2 (giao thức kiểm thử vi sai), §5 (property-based testing), §6 (metamorphic testing), §7 (phân loại lỗi)
- `14_RESEARCH_STARTER_KIT_VI/_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` — §1.2 (điều kiện 5 trường của CONDITIONAL READY), §4.2 (N-1…N-7 cho kết quả âm), §4.4 (mẫu đoạn báo cáo kết quả âm), §8 (cây quyết định theo nhánh)
- `14_RESEARCH_STARTER_KIT_VI/16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` — §2 (sổ rủi ro), §3 (K1–K5 với điều kiện–phép đo–quy tắc quyết định), §4 (cơ chế chuyển nhánh, ngân sách giờ), §5 (kịch bản bỏ APEX hoàn toàn)
- `14_RESEARCH_STARTER_KIT_VI/10_KE_HOACH_15_THANG.md` — phân bổ 1 950 h, dự trữ 180 h, cổng chặn Tuần 36, mốc nộp Tuần 61
- `14_RESEARCH_STARTER_KIT_VI/_SUP_21_QUYET_DINH_READY.md` — checklist sẵn sàng và phán đoán READY / CONDITIONAL READY / NOT READY
- `14_RESEARCH_STARTER_KIT_VI/23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` — §2 (lịch trình và mốc chặn), §10 (trích dẫn và liêm chính học học)

## Tài liệu nền của cơ sở nghiên cứu (tiếng Anh) — nguồn thẩm quyền

- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — §1 (quyết định trong một đoạn), §3 (phản chứng C1–C7), §5 (tiêu chí giết K1–K5), §6 (trạng thái 7 cổng G1–G7), **§7 (nếu mọi tiêu chí kích hoạt → D-D; nhánh "vô điều kiện")**, §8 (cam kết rõ ràng)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` — §3 (cấu trúc D-A → D-B/C, D-D là sàn), §4 (bảng tiêu chí giết — bản thứ hai), §7 (chọn venue)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — các nhánh Alt-1a…Alt-5b; bảng quyết định; ba tài sản sống sót
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/RESEARCH_ROADMAP.md` — §2–§7 (P0–P5), §8 (đường tắc then chốt), §9 (phân bổ giờ), §11 (những điều không được làm)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` — §7 (RQ), §8 (H, gồm H3), §10 (T1–T5 trạng thái PROPOSED), §12.1 (S-1/S-2), §13 (A1–A7), §29 (tiêu chí giết)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/READING_LIST.md` — §5 (đếm 87 mục), §7 (bốn bài quyết định)
- `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/ALGORITHM_REVIEW.md` — §4, §5, §6
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` — §4.1 (bảng phán đoết 5 hàng), §4.5 (đường hợp pháp để lấy TODS 2021, IFCA 2023)
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` — §6, §7 (công thức tuyên bố được khuyến nghị)
- `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md` — §6 (ba nút điều khiển, năm họ đồ thị)
- `07_PUBLICATION/JOURNAL_SELECTION.md` — §5 (checks tác giả gây desk rejection), §7 (checklist xác minh bắt buộc trước khi nộp)

## Ghi chú về trạng thái xác minh

- **Các tiêu chí "điều kiện kích hoạt", "tuyên bố phải bỏ", "thay đổi tiêu đề/abstract"**: **ĐỀ XUẤT**
  của tài liệu này — chúng là quyết định chiến lược, cần tác giả xác nhận, xem
  [§9](#9-vấn-đề-cần-tác-giả-quyết-định).
- **T1–T5**: **PROPOSED — CHƯA CÓ LỜI CHỨNG MINH**. Tài liệu này không viết lời chứng minh, kể
  cả trong các phương án dự phòng. Khi một phương án dự phòng được chọn, T1–T5 được giữ ở
  dạng **đề xuất trong phụ lục**, hoặc bị xoá hẳn.
- **Tên venue** trong bảng: dựa trên `07_PUBLICATION/JOURNAL_SELECTION.md` và
  `RECOMMENDED_DIRECTION.md` §7 — **CHƯA XÁC MINH** chi tiết về phạm vi/chính sách của từng
  venue tại thời điểm này; cần kiểm tra lại call-for-papers trước khi nộp.
