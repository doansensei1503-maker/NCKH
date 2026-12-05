# 02 — BỘ KHUNG NGHIÊN CỨU

> **Tài liệu tự học (teaching document)** cho tác giả của đề tài SARC / APEX.
>
> **SARC**: *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs*
> và thuật toán **APEX** (*Absence Proof EXactness* — tên làm việc tạm thời của chỉ mục đề xuất).
>
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật được ghi song ngữ ở lần xuất hiện đầu tiên.
> Tên bài báo, tên tác giả, DOI, công thức, tên biến và mã định danh giữ nguyên tiếng Anh.
>
> **Đối tượng:** biết Python cơ bản, yếu toán học, chưa có kinh nghiệm nghiên cứu.
>
> **Phân biệt với `07_MO_HINH_VA_HUONG_THUAT_TOAN.md`:** tài liệu này là **bản cô đọng của toàn bộ
> khung nghiên cứu** — mục tiêu, câu hỏi, giả thuyết, mô hình, khung bảo mật, giả định, phạm vi,
> các nhánh pivot, tiêu chí giết. `07` là **bản dạy sâu** về mô hình toán và thiết kế thuật toán.
> Đọc `02` trước để có bản đồ; đọc `07` sau để đi sâu vào phần mô hình.

---

## 0. Cảnh báo quan trọng nhất của tài liệu này

> **Mọi đóng góp nêu trong tài liệu này là một ĐÓNG GÓP Ý ĐỊNH (intended contribution).
> KHÔNG đóng góp nào đã đạt được.**
>
> Mục tiêu O1–O7: **ý định**. Câu hỏi RQ1–RQ5: **chưa trả lời**. Giả thuyết H1–H5: **giả thuyết**,
> chưa phải định lý. Định lý T1–T5: **PROPOSED — không có lời chứng minh nào tồn tại**.
> Prototype hiện tại: **có ba lỗi sai âm đã biết** (F-01, F-02, F-03).
>
> Lý do nhấn mạnh: một reviewer sẽ kiểm tra điều này trước tiên. Viết "chúng tôi chứng minh"
> cho bất kỳ mục nào ở trên là một lỗi nghiêm trọng, không phải lỗi văn phong.

**Quy ước nhãn thực thể (epistemic labels)** dùng xuyên suốt bộ tài liệu này:

| Nhãn | Nghĩa |
|---|---|
| **ĐÃ XÁC MINH** | Có bằng chứng kiểm chứng được (nguồn gốc đã đọc, hoặc DOI đã truy vấn thành công) |
| **CÓ BẰNG CHỨNG MỘT PHẦN** | Có bằng chứng nhưng chưa đầy đủ (ví dụ: chỉ đọc abstract) |
| **GIẢ THUYẾT** | Mệnh đề chưa được chứng minh hoặc bác bỏ |
| **ĐỀ XUẤT** | Cấu trúc/thiết kế được đề xuất, chưa hiện thực hoá |
| **CHƯA XÁC MINH** | Chưa kiểm chứng được; không dùng làm bằng chứng |
| **CẦN TÁC GIẢ NGHIÊN CỨU** | Cần người đọc làm việc mới; không thể ủy quyền |

---

## Mục lục (Table of Contents)

- [0. Cảnh báo quan trọng nhất của tài liệu này](#0-cảnh-báo-quan-trọng-nhất-của-tài-liệu-này)
- [1. Lĩnh vực và miền nghiên cứu](#1-lĩnh-vực-và-miền-nghiên-cứu)
- [2. Động lực](#2-động-lực)
- [3. Bài toán nghiên cứu](#3-bài-toán-nghiên-cứu)
- [4. Mục tiêu O1–O7](#4-mục-tiêu-o1o7)
- [5. Câu hỏi nghiên cứu RQ1–RQ5](#5-câu-hỏi-nghiên-cứu-rq1rq5)
- [6. Giả thuyết H1–H5](#6-giả-thuyết-h1h5)
- [7. Tóm tắt mô hình toán](#7-tóm-tắt-mô-hình-toán)
  - [7.1. Đồ thị nguồn gốc có nhãn](#71-đồ-thị-nguồn-gốc-có-nhãn)
  - [7.2. Bốn họ ngôn ngữ nhãn](#72-bốn-họ-ngôn-ngữ-nhãn)
  - [7.3. Ngữ nghĩa ba giá trị và điều kiện soundness](#73-ngữ-nghĩa-ba-giá-trị-và-điều-kiện-soundness)
- [8. Hướng thuật toán đề xuất và đối tượng trung tâm FRESH(s,P)](#8-hướng-thuật-toán-đề-xuất-và-đối-tượng-trung-tâm-freshsp)
- [9. Khung bảo mật: hai thuộc tính tách biệt S-1 và S-2](#9-khung-bảo-mật-hai-thuộc-tính-tách-biệt-s-1-và-s-2)
- [10. Giả định A1–A7](#10-giả-định-a1a7)
- [11. Phạm vi vào / ra](#11-phạm-vi-vào--ra)
- [12. Bốn nhánh nghiên cứu D-A / D-B / D-C / D-D](#12-bốn-nhánh-nghiên-cứu-d-a--d-b--d-c--d-d)
- [13. Tiêu chí giết K1–K5 có hạn cớ](#13-tiêu-chí-giết-k1k5-có-hạn-cớ)
- [14. Phương pháp và đánh giá (tóm tắt)](#14-phương-pháp-và-đánh-giá-tóm-tắt)
- [15. Vấn đề cần tác giả quyết định](#15-vấn-đề-cần-tác-giả-quyết-định)
- [Nguồn tham khảo](#nguồn-tham-khảo)

---

# 1. Lĩnh vực và miền nghiên cứu

| | |
|---|---|
| **Lĩnh vực** | Khoa học máy tính (Computer Science) |
| **Miền** | Thuật toán đồ thị (Graph Algorithms); Kiểm soát luồng thông tin (Information Flow Control); Bảo mật tác tử AI (AI Agent Security) |

**Vị trí.** Đề tài nằm ở **đường tiếp giáp** của ba cộng đồng đã thành lập:

- Đóng góp thuật toán bị đánh giá bởi reviewer của thuật toán đồ thị.
- Đóng góp bảo mật bị đánh giá bởi reviewer của bảo mật.
- Framing ứng dụng bị đánh giá bởi reviewer của hệ thống.

**Cái giá của đường tiếp giáp** vừa là cơ hội vừa là rủi ro: một bài báo bị đánh giá đồng
thời bởi cả ba ghế sẽ trượt cả ba. Vì vậy khung nghiên cứu này **cam kết một hội nghị chính
(primary venue)** được chọn ở Tuần 1, chứ không viết một bài lai.

> **Lưu ý:** con số ghế/điểm khác nhau giữa các nguồn trong repo là do đo ở các quy mô khác
> nhau (điểm 0–5 ở một nơi, 1–5 ở nơi khác). Vì thế **không** so sánh chéo các con số từ các
> file khác nhau.

---

# 2. Động lực

Ba lý do, theo thứ tự sức nặng.

**Lý do 1 — Trường hợp phổ biến là câu trả lời ÂM, và câu trả lời âm phải *đáng tin*.**
Khảo sát ACM Computing Surveys 2025 §5.1 nói thẳng: tỉ lệ khả đạt trong đồ thị thật rất
thấp, nên *"most queries are likely to return False"*. Một chỉ mục chỉ chứng nhận dương thì
**không làm được gì** trong trường hợp phổ biến nhất.

**Lý do 2 — Chỉ mục tiêu chuẩn đánh đổi tính đúng đắn lấy không gian.** Các chỉ mục cây phủ
(GRAIL, PVLDB 2010) sinh **âm tính giả (false negative)** — chúng nói "không có đường đi" khi
thực ra có, nên âm tính của chúng **không chứng minh được gì cả**. Landmark Indexing
(SIGMOD 2017) **đảo ngược** chế độ lỗi và sinh **dương tính giả**, nên nó chứng nhận được một
câu trả lời *dương* nhưng **không** chứng nhận được một câu trả lời *âm*. DLCR (PVLDB 2022)
chính xác, động, có ràng buộc nhãn — nhưng là chỉ mục **đầy đủ**, tốn \(O(\lvert V\rvert\lvert
E\rvert)\) không gian.

**Lý do 3 — Tác tử AI là nơi cần chứng nhận âm nhất, và cũng là nơi khó nhất.**
Các hệ thống giám sát tác tử hiện có (NeuroTaint, PACE, TTP) là **heuristic**: một kết quả
"clean" không phải là bằng chứng. Và TTP (Byrd, 2026) đo được rằng độ tin cậy chứng nhận vắng
mặt **sụp từ 100 % xuống 3 %** khi phụ thuộc vượt qua ranh giới phiên mà không được đọc lại —
một thuộc tính của **độ phủ instrumentation**, không phải một bất khả thi thuật toán.

**Không có chỉ mục nào trong 900 bài đã sàng lọc kết hợp cả bốn: một phần ∧ động ∧ ràng buộc
nhãn ∧ âm đúng đắn.**

---

# 3. Bài toán nghiên cứu

> Cho một đồ thị nhân quả có nhãn, đang lớn dần theo thời gian, của các bước thực thi tác tử AI,
> trả lời các truy vấn khả đạt có ràng buộc chính sách — *"có một dòng dữ liệu nào nối hai bước
> này và thỏa chính sách này không?"* — với bảo đảm rằng một câu trả lời âm là **được chứng
> nhận**, không phải chỉ *có khả năng* đúng.

Khác với bài toán gốc ở ba điểm:

| | Bài toán gốc | Bài toán SARC |
|---|---|---|
| **Đồ thị** | Tĩnh | Chỉ-chèn, thay đổi liên tục |
| **Ràng buộc** | Không nhãn hoặc nhãn đơn giản | Tập nhãn bắt buộc \(\mathcal{P} \subseteq 2^{\mathcal{L}}\) |
| **Kết quả** | Đúng / sai | Đúng / sai **có chứng nhận** / **không biết** |

**Vế khó** không phải là bài toán — mà là **lời giải**. Các thành phần đều đã có sẵn; cái
chưa có là sự kết hợp.

---

# 4. Mục tiêu O1–O7

| # | Mục tiêu | Loại | Trạng thái |
|---|---|---|---|
| **O1** | Hình thức hóa ngữ nghĩa ba giá trị, âm-đúng-đắn cho khả đạt có ràng buộc nhãn động | Lý thuyết | **ĐỀ XUẤT** |
| **O2** | Thiết kế một chỉ mục một phần chứng nhận âm tính trên DAG có nhãn chỉ-chèn, và chứng minh tính đúng đắn của nó | Lý thuyết + thuật toán | **ĐỀ XUẤT** |
| **O3** | Suy ra đặc trưng không gian–thời gian và một cận dưới cho chế độ sound-partial | Lý thuyết | **ĐỀ XUẤT** |
| **O4** | Xác lập chi phí bảo trì khấu hao dưới chỉ-chèn | Thuật toán | **ĐỀ XUẤT** |
| **O5** | Xây một bộ chứng nhận vi sai và dùng nó để kiểm chứng hiện thực | Thực nghiệm / phương pháp | **ĐỀ XUẤT** — **vô điều kiện** dưới mọi nhánh |
| **O6** | Đánh giá CAR, tỉ lệ đúng đắn, và điểm hòa vốn so với DLCR, SEA 2025, Landmark, DAGGER, DBL | Thực nghiệm | **ĐỀ XUẤT** |
| **O7** | Thể hiện trên đồ thị nguồn gốc của tác tử | Ứng dụng | **ĐỀ XUẤT** — phụ thuộc K2 |

---

# 5. Câu hỏi nghiên cứu RQ1–RQ5

| # | Câu hỏi | Ghi chú |
|---|---|---|
| **RQ1** | Ngữ nghĩa nào cho phép một chỉ mục **chứng nhận âm tính** mà vẫn **một phần** dưới ràng buộc nhãn? | |
| **RQ2** | Chỉ mục đó **phải lớn cỡ nào**? (cận dưới không gian) | |
| **RQ3** | Có thể bảo trì nó với chi phí **khấu hao** dưới chỉ-chèn không, và với chi phí mỗi lần chèn bao nhiêu? | |
| **RQ4** | Tỉ lệ chứng nhận vắng mặt đạt được trong thực tế là bao nhiêu, và so với duyệt brute-force thì tổng chi phí ra sao? | |
| **RQ5** | **Thuộc tính soundness có sống sót qua tích sản phẩm nhãn không?** — tức tính chất "tập khả đạt nhỏ" khiến BFL khả thi có còn giữ được khi tập khả đạt trở thành *một họ* chỉ mục theo tập nhãn không? | ⬇ |

## 5.1. RQ5 là câu hỏi có thể giết chết đề tài

> **RQ5 được thiết kế cố ý là một câu hỏi nghiên cứu, không phải một giả định.**

Lý do. BFL đạt được âm đúng đắn trên đồ thị phẳng tĩnh bằng cách dựa vào việc *tập khả đạt
của mỗi đỉnh đủ nhỏ*. Khi có ràng buộc nhãn, thứ phải biểu diễn **không còn là một tập khả đạt**
mà là **một họ các tập khả đạt**, mỗi phần tử ứng với một tập nhãn được phép. Số tập nhãn được
phép có thể **cấp số nhân** — và lập luận tiết kiệm không gian của BFL **không tự động** sống
sót.

**Nếu RQ5 trả lời "không"**, thì đóng góp kiến tạo của đề tài **rỗng**, và chỉ còn lại kết quả
**đặc trưng hóa** (nhánh D-C) — vốn vẫn là một đóng góp có thể xuất bản, nhưng yếu hơn nhiều.

Đây chính là lý do giả thuyết **H3** (tồn tại họ đồ thị mà không có chỉ mục sound-partial
dưới bậc hai nào tồn tại) được giữ lại như một **kết quả âm có thể công bố độc lập**.

> **Mốc:** RQ5 = **CẦN TÁC GIẢ NGHIÊN CỨU** — chưa được đo. Đây là thứ được đo đầu tiên trong
> Tuần 9–16 (K4, hạn 2027-03-19).

---

# 6. Giả thuyết H1–H5

> **Tất cả H1–H5 là GIẢ THUYẾT.** Không cái nào là định lý. Cả năm đều đã bị **hiệu chỉnh**
> trong quá trình audit — và bản hiệu chỉnh là bản phải dùng.

| # | Giả thuyết (bản hiệu chỉnh) | Trạng thái | Ghi chú audit |
|---|---|---|---|
| **H1** | Tồn tại chỉ mục một phần \(I\) trên DAG có nhãn chỉ-chèn sao cho (i) mọi câu trả lời `FALSE` từ \(I\) là đúng, và (ii) với mọi chính sách **conjunctive** trên bảng chữ cái nhãn cỡ \(\sigma\), không gian là \(O(\lvert V\rvert \cdot f(\sigma,k))\) với \(f\) dưới bậc hai trong \(\lvert V\rvert\). | **GIẢ THUYẾT** | Bản gốc (*"at least one non-trivial label language"*) **gần như vô nghĩa** — đã sửa. |
| **H2** | Chế độ sound-partial **không rỗng nhưng hẹp**: nó tồn tại cho chính sách conjunctive và monotone, và **thất bại** cho chính sách regular mà ô-tô-mát có thể mã hóa một nhóm tự do. | **GIẢ THUYẾT** | Được đánh giá là **giả thuyết được đặt tốt nhất** trong bộ (đánh giá toán học). |
| **H3** | Tồn tại một họ đồ thị có nhãn động trên đó **không** tồn tại chỉ mục sound-partial nào có không gian dưới bậc hai. | **GIẢ THUYẾT** | Nếu đúng, đây là một **kết quả âm có thể công bố độc lập**. |
| **H4** | Khấu hao trên một *chuỗi chèn* với một hàm tiềm năng đã nêu, chỉ mục sound-negative một phần có tổng chi phí bảo trì bị chặn trên dưới chỉ-chèn. | **GIẢ THUYẾT** | Dạng gốc (*mỗi lần chèn \(O(1)\)*) **có lẽ đã sai** — đã sửa. |
| **H5** | Không tồn tại chỉ mục sound-partial tính được trong cùng lớp phức tạp với ngữ nghĩa bốn giá trị và bảo đảm soundness yếu hơn — tức ngữ nghĩa ba giá trị là **cực đại** cho lớp này. | **GIẢ THUYẾT** | Từ *"cực đại"* trước đây **chưa được định nghĩa** — đã sửa. |

**Bài học từ các lần hiệu chỉnh.** Cả năm giả thuyết đều không cần phải chứng minh, và cả năm
đều đã bị sửa trong quá trình audit. Đó là bình thường và lành mạnh. Nhưng **H1 và H5 bản gốc
sẽ bị reviewer bắt** nếu bạn viết lại.

---

# 7. Tóm tắt mô hình toán

## 7.1. Đồ thị nguồn gốc có nhãn

Tại thời điểm \(t\), \(G_t = (V_t, E_t, \lambda_t)\):

- \(V_t\) — tập đỉnh; mỗi đỉnh là một bước thực thi của tác tử.
- \(E_t \subseteq V_t \times V_t\) — quan hệ phụ thuộc nhân quả; \(u \to v\) nghĩa là *"sự thực
  thi của \(v\) phụ thuộc nhân quả vào \(u\)"*.
- \(\lambda_t : E_t \to \mathcal{L}\) — gán nhãn cho mỗi cạnh (loại dữ liệu, nhóm công cụ, mức độ
  tin cậy…).

\(\mathcal{L}\) là bảng chữ cái nhãn hữu hạn; \(\sigma = \lvert\mathcal{L}\rvert\) là tham số
độc lập phải xuất hiện trong **mọi** định lý.

**Chỉ-chèn (append-only):** \(V_t \subseteq V_{t+1}\) và \(E_t \subseteq E_{t+1}\).

**Ký hiệu chính:**

| Ký hiệu | Ý nghĩa |
|---|---|
| \(2^{\mathcal{L}}\) | Lũy thừa tập của \(\mathcal{L}\) |
| \(\mathcal{P} \subseteq 2^{\mathcal{L}}\) | Chính sách: tập các tập nhãn **bắt buộc** |
| \(\Lambda(P)\) | Tập nhãn của đường đi \(P\): \(\Lambda(P) = \{\ell(e) : e \in P\} \subseteq \mathcal{L}\) |
| \(P \subseteq L\) | Đường đi có tập nhãn \(L\) **thỏa mãn** \(\mathcal{P}\) nếu \(\exists P \in \mathcal{P}\) với \(P \subseteq L\) |
| \(s \mathrel{\substack{\xrightarrow{\ \lambda\ }\\ \mathcal{P}}} t\) | Tồn tại đường đi \(s \leadsto t\) thỏa \(\mathcal{P}\) |
| \(I(q)\) | Câu trả lời của chỉ mục \(I\) cho truy vấn \(q\): `TRUE` / `FALSE` / `UNKNOWN` |

## 7.2. Bốn họ ngôn ngữ nhãn

| Họ | Định nghĩa | Đóng dưới | Ví dụ |
|---|---|---|---|
| **Singletons** | \(\mathcal{P} = \{\{l_1\},\dots,\{l_k\}\}\) — mỗi nhãn bắt buộc phải xuất hiện | tối thiểu | "luồng phải có một cạnh `pii` **và** một cạnh `untrusted`" |
| **Conjunctive** | \(\mathcal{P} = \{\{l_1,\dots,l_k\}\}\) — một tập bắt buộc, tất cả nhãn trong đó phải xuất hiện | \(\lvert\mathcal{P}\rvert = 1\) | "luồng phải mang **cả** `pii` **và** `credential`" |
| **Monotone** | \(\mathcal{P}\) đóng dưới **hợp**: \(P,Q\in\mathcal{P} \Rightarrow P\cup Q\in\mathcal{P}\) | dưới hợp | "luồng phải có ít nhất một cạnh `untrusted` **hoặc** `pii`" |
| **Regular** | Thỏa bằng ô-tô-mát \(\mathcal{A}\) trên **chuỗi** nhãn | — | "luồng phải khớp `tool.login → tool.pay → tool.read`" |

**Quan hệ bao hàm.** `Singleton ⊂ Conjunctive ⊂ Monotone` (cả hai đều đóng dưới hợp).
**`Regular` không nằm trong họ nào** và biểu đạt mạnh hơn hẳn: nó ràng buộc *thứ tự* nhãn,
điều mà cách biểu diễn theo **tập** nhãn mà chỉ mục dựa vào **không thể** diễn đạt.

**Đơn điệu mà chỉ mục dựa vào.** Với bất kỳ \(\mathcal{P}\) nào, nếu \(P \subseteq Q\) thì mọi
đường đi thỏa \(Q\) cũng thỏa \(P\) — tập các đường đi thỏa là **đóng dưới trong tập nhãn**.
Tương đương: vị từ thỏa mãn **đơn điệu theo tập nhãn**. Đây là tính chất làm cho biểu diễn
bằng **antichain** là sound: một antichain các tập nhãn *cực đại* xác định tập tất cả các đường
đi thỏa.

**Vì sao quan trọng với yêu cầu "chính sách thay đổi":** dưới chính sách khác \(\mathcal{P}'\),
phép chiếu \(\text{project}(S, \mathcal{P}')\) là một antichain **khác** — nên chỉ mục buộc phải
giữ **tập nhãn**, không phải kết luận theo từng chính sách. Đây là lý do kỹ thuật của việc
đề tài xử lý "chính sách trôi" (policy drift) **theo thiết kế**.

## 7.3. Ngữ nghĩa ba giá trị và điều kiện soundness

Truy vấn là \(Q = (s, t, \mathcal{P})\).

```text
  true      ⟺  ∃ path s ⇝ t whose label set satisfies P
  false     ⟺  ¬∃ path s ⇝ t whose label set satisfies P        [CHỨNG NHẬN]
  unknown   ⟺  neither is established by the index
```

**Điều kiện soundness** (đối tượng nghiên cứu trung tâm):

\[
\text{Sound}(I) \;\iff\; \forall q,\; I(q) = \mathsf{false} \;\Longrightarrow\; \neg\exists \text{ path } s \mathrel{\substack{\xrightarrow{\ \lambda\ }\\ \mathcal{P}}} t
\]

Tương đương, theo văn học: **không có âm tính giả (no false negatives)**. Đây chính xác là
thuộc tính mà một chỉ mục kiểu landmark (hướng sai dương) **không thể** có — `DLCR` §4.1.6 giải
thích rõ.

**Cấu trúc chỉ mục.** Một chỉ mục \(I\) là một cặp \((S, \pi)\): \(S\) là kho lưu các tóm tắt
tập nhãn theo đỉnh, \(\pi\) là thủ tục quyết định. Soundness là thuộc tính của \(\pi\) *so với*
\(S\). Bài toán thiết kế là chọn \(S\) sao cho (a) soundness quyết định được, (b) \(\lvert S\rvert\)
dưới bậc hai, (c) tỉ lệ âm giả bằng 0.

**Vì sao soundness đắt — và nguyên tắc thiết kế.** Điều kiện soundness buộc \(I\) phải chứng
minh được một sự **vắng mặt toàn cục**. Cơ chế đã biết:

1. **Vật chất hóa chính xác tập khả đạt** (DLCR, đường hoàn chỉnh) — tốn \(O(\lvert V\rvert\lvert
E\rvert)\).
2. **Nội xấp xỉ trên bảo thủ với cấu trúc antichain/lattice** — tóm tắt lưu thông tin *siêu tập*,
   nên phán đoán "không nằm trong siêu tập" **là** một bằng chứng vắng mặt.

Cơ chế 2 là cơ chế có thể vừa một phần vừa sound, vì lưu *siêu tập* làm cho phán đoán "không có
đường đi" trở thành chứng nhận được, đổi lại tốn nhiều không gian hơn mức cần. Đây là cái đánh
đổi kinh điển của **sound over-approximation**.

> **⚠️ Hiệu chỉnh B-4 — đọc kỹ.** Nguyên tắc nội xấp xỉ trên chỉ chứng minh rằng việc chứng
> nhận là **khả thi về nguyên tắc**. Nó **KHÔNG** chứng minh rằng một chỉ mục **một phần**
> (dưới bậc hai) **âm đúng đắn** **tồn tại**. Sự phình giữa tập khả đạt thật và bất kỳ biểu
> diễn siêu tập nào **có thể bản thân nó siêu bậc hai** — và đo lại sự phình đó **chính là**
> câu hỏi nghiên cứu (GAP-02, GAP-08), chính là H1/H3.
>
> Phát biểu đúng là: *"Nội xấp xỉ trên làm cho việc chứng nhận trở nên khả thi; liệu một biểu
> diễn **vừa một phần** có tồn tại dưới ràng buộc nhãn hay không — đó là câu hỏi nghiên cứu, không
> phải một tiền kết đã giải."*

---

# 8. Hướng thuật toán đề xuất và đối tượng trung tâm FRESH(s,P)

> **Đây là bản phác thảo (sketch), không phải đặc tả (specification).**

```text
INDEX_INSERT(G, v):
   # v là đỉnh mới; mọi cha của v đã tồn tại (thứ tự topo)
   S[v] ← ∅
   for each (u, λ) ∈ parents(v):
       S[v] ← S[v] ⊔ contribute(S[u], λ)      # phép join trên lattice, đơn điệu
   S[v] ← antichain_normalise(S[v])            # giữ lại phần tử cực đại
   # LEMMA P3: join kết hợp và giao hoán → kết quả
   #           không phụ thuộc thứ tự xử lý cha.
   #           (harness phải kiểm tra điều này: phép thử hoán vị thứ tự cha)

QUERY(G, s, t, P):
   cand ← project(S[s], P)                    # B-1: phải đặc tả, kèm không gian và thời gian
   if ∃ σ ∈ cand with t ∈ members(σ):         # B-1: "members" phải được đặc tả — KHÔNG phải duyệt
       return TRUE
   if FRESH(s, P):                            # B-1: ĐỐI TƯỢNG ĐỊNH NGHĨA — xem bên dưới
       return FALSE                            # CHỨNG NHẬN: soundness
   return UNKNOWN
```

## 8.1. `FRESH(s, P)` — đối tượng trung tâm còn để ngỏ

**Đây là vật thể chưa được định nghĩa lớn nhất trong thiết kế.** Nó là phần xác thực chứng
nhận. Nó phải là một vị từ **có tên, kiểm chứng được**, có chi phí được nêu, và thỏa ba đòi hỏi:

1. **Tương đối với chính sách (policy-relative).** Một đỉnh chèn sau khi \(S[s]\) được tính có
   thể tạo ra một *đường đi thỏa* **mới** mà không tạo ra một *cặp khả đạt* mới — nên freshness
   **không thể** là thuộc tính của đồ thị một mình. `FRESH(s, P)` phải là hàm của \((s, P,
   \text{log chèn})\).
2. **Sound.** `FRESH(s, P)` ⟹ không có đường đi thỏa \(\mathcal{P}\) nào \(s \leadsto t\) được
   tạo ra sau khi \(S[s]\) được tính. (Đây là chủ đề của định lý epoch-freshness, gộp hai lỗi
   F-01 và F-03.)
3. **Kiểm chứng được với chi phí đã nêu.** Nếu vị từ đòi quét log chèn, nhánh `FALSE` **không
   rẻ**, và ý nghĩa của chỉ số CAR thay đổi.

## 8.2. B-2 — Căng thẳng giữa bất biến và soundness

Nếu \(S[s]\) bị đóng băng tại thời điểm \(\tau(s)\), thì một đỉnh \(w\) chèn sau đó có thể tạo
đường đi thỏa \(s \leadsto w \leadsto t\) mà \(S[s]\) không biết — và phán đoán `FALSE` từ
\(S[s]\) khi đó là **unsound**.

**Ba cách giải quyết, và phải chọn một:**

| Cách | Cơ chế | Chi phí | Nhận xét |
|---|---|---|---|
| **(a)** | **Tóm tắt có phiên bản** — giữ \(S[s]\) cộng một *đuôi phiên bản* (epoch tail) các lần chèn kể từ \(\tau(s)\); `FRESH` kiểm tra đuôi đó theo chính sách | Bộ nhớ cho đuôi | **Đáng khám phá nhất**; làm `FRESH` \(O(\lvert\text{đuôi}\rvert)\) |
| **(b)** | **Kiểm chứng lười (lazy re-validation)** — đánh dấu tóm tắt bẩn và tính lại khi cần | Chi phí cập nhật trở thành phụ thuộc chính sách | Cần lập luận khấu hao trên chuỗi truy vấn |
| **(c)** | **Hạ yêu cầu** — `FALSE` nghĩa là "không có đường đi thỏa *tại thời điểm* \(\tau(s)\)" | — | **Phá hủy tuyên bố bảo mật.** Không chấp nhận được với một monitor lúc chạy. |

## 8.3. Năm quyết định thiết kế — mỗi cái là một rủi ro nghiên cứu

1. **Phép join trên lattice** — soundness đòi hỏi tích lũy đơn điệu. Lattice được chọn quyết
   định cả không gian lẫn độ chính xác.
2. **`antichain_normalise`** — giữ tóm tắt là **siêu tập**, nên làm cho `FALSE` chứng nhận được.
   Đây cũng là nơi **chi phí không gian** cư trú.
3. **Kiểm tra phiên bản (epoch check)** — phán đoán `FALSE` đòi hỏi không có đỉnh nào chèn từ
   lúc tính \(S[s]\) có thể mở rộng tập khả đạt. Đây là bản sửa của F-03, và **trái tim** của T1.
4. **`UNKNOWN` là kết quả hạng nhất** — toàn bộ ý nghĩa của đề tài. Một chỉ mục bắt buộc luôn
   trả `TRUE`/`FALSE` sẽ trở thành chỉ mục đầy đủ.
5. **Bổ đề P1–P5 phải có trước mọi định lý** — tính đơn điệu của `contribute`, tính bảo toàn
   siêu tập của `antichain_normalise`, tính kết hợp/giao hoán của join, tính tương thích với
   bất biến, và tính kiểm chứng được của `FRESH`.

---

# 9. Khung bảo mật: hai thuộc tính tách biệt S-1 và S-2

## 9.1. Bảo đảm được phát biểu đúng

**Mô hình đe dọa.** Đồ thị nguồn gốc \(G_t\) của tác tử, với chính sách \(\mathcal{P}\) (tập các
ràng buộc tập nhãn được phép). Monitor phải xác định có luồng vi phạm chính sách giữa hai bước
hay không.

**Bảo đảm là tương đối với đồ thị.** Monitor chứng nhận:

> Không tồn tại đường đi thỏa \(\mathcal{P}\) trong **đồ thị nguồn gốc \(G_t\) như đã dựng**.

Nó **không** chứng nhận gì về hệ thống tác tử thật. Bước từ "đồ thị" sang "hệ thống" là một
thuộc tính **độ trung thành instrumentation** — và đó là **thực nghiệm**, không phải lý thuyết.

## 9.2. Hai thuộc tính — không bao giờ gộp

| # | Thuộc tính | Loại | Ở đâu được xác lập |
|---|---|---|---|
| **S-1** | **Tính đúng đắn của chỉ mục (index soundness)** — câu trả lời `FALSE` đúng đối với \(G_t\) và \(\mathcal{P}\) | **Lý thuyết** | Định lý T1 (**chưa chứng minh**) |
| **S-2** | **Độ trung thành mô hình (model fidelity)** — \(G_t\) phản ánh đúng phụ thuộc thật của hệ thống | **Thực nghiệm** | Phần đánh giá (§14) |

> ### ⚠️ Gộp S-1 và S-2 là thất bại kinh điển của các bài báo IFC.
>
> Một định lý về S-1 **không phải** là một định lý về hệ thống. Nếu bài báo hùng biện bằng
> cách lặp lại bảo đảm S-1 như thể nó là bảo đảm S-2, reviewer bảo mật sẽ bác — và sẽ bác đúng.
>
> Đây là lý do khung nghiên cứu khuyến nghị **tách đề tài thành hai phần**: một bài đồ thị
> (bảo đảm được) và một framing bảo mật (có điều kiện).

## 9.3. Tiền đề cứng: tính đúng đắn của việc gán nhãn

Toàn bộ bảo đảm **có điều kiện** trên tính đúng đắn của việc gán nhãn. Nếu một cạnh mang `pii`
bị gán nhãn `public` bởi một bộ phân loại heuristic, thì đồ thị **sai**, và một chứng nhận
`FALSE` là unsound *đối với hệ thống* dù nó sound *đối với đồ thị*.

> **Tiền đề.** Nhãn cạnh được gán sound đối với ngữ nghĩa của chính sách — tức một nhãn \(\ell\)
> chỉ được gán cho cạnh \(e\) nếu *mọi* đường đi đi qua \(e\) đều thực sự mang thuộc tính mà
> \(\ell\) biểu dạng. Cho tiền đề này, và cho độ trung thành mô hình S-2, `FALSE` của monitor là
> một chứng nhận rằng không có luồng vi phạm chính sách nào xảy ra.

**Hệ quả.** Tính đúng đắn của đề tài là một thuộc tính **hợp thành**:

> đúng đắn của nhãn + đúng đắn của chỉ mục ⇒ đúng đắn của monitor

Điều này cũng có nghĩa: một dự án triển khai SARC/APEX phải kiểm chứng bước gán nhãn **cẩn thận
không kém** việc kiểm chứng bản thân chỉ mục. **Đây là một phát hiện thực chất, không phải
nghi thức.**

## 9.4. Phạm vi: chỉ luồng dữ liệu tường minh

NeuroTaint chỉ ra giới hạn bao trùm mọi cách tiếp cận dựa trên đồ thị:

> *"The core problem is not payload copying but decision hijacking: the malicious source changes
> which sink is invoked. Rigid variable- and path-based IFC does not reveal that causal dependence
> inside the LLM's reasoning process."*

NeuroTaint xử lý bằng **thăm dò phản đối (counterfactual probing)** — chạy lại tác tử với nội dung
bị thay thế và quan sát thay đổi hành vi. Đó là tín hiệu **hành vi**, không phải cạnh đồ thị.

**Do đó bảo đảm của đề tài chỉ bao phủ luồng dữ liệu tường minh.** Bài báo phải nói rõ điều này
và trích dẫn kỹ thuật thăm dò phản đối của NeuroTaint như cơ chế **bổ trợ** cho ảnh hưởng
điều khiển tiềm ẩn. Hai cơ chế **bổ sung cho nhau, không cạnh tranh**: chứng nhận đồ thị trả lời
*"có đường đi không?"*; thăm dò phản đối trả lời *"nội dung có làm thay đổi quyết định không?"*.

## 9.5. Quan hệ với IFC cổ điển

IFC cổ điển (Myers–Liskov; Schneider) là phân tích tĩnh dựa trên lattice, thực thi allow/deny tại
một điểm chương trình. Đề tài này khác trên bốn trục:

| Chiều | IFC cổ điển / Fides | Đề tài này |
|---|---|---|
| **Độ mịn** | Biến / điểm chương trình | Toàn bộ dấu vết, hậu kỳ, **pháp y (forensic)** |
| **Nhạy đường đi** | Thấp | Cao — chính sách áp dụng cho *chuỗi* nhãn |
| **Động** | Tĩnh, hoặc khởi động lại khi thay đổi | Chỉ-chèn, tăng dần |
| **Kết quả** | Cho / chặn | TRUE / FALSE / UNKNOWN, với **chứng nhận** ở FALSE |

**Rõ ràng:** đề tài này **không phải** là cơ chế thực thi. Nó **không chặn** gì cả.

## 9.6. Mô hình đe dọa

| # | Đe dọa | Trong phạm vi? | Đáp ứng |
|---|---|---|---|
| **T-A** | Kẻ tấn công chọn lời gọi công cụ và nội dung để gây luồng vi phạm | ✅ | Chứng nhận bao phủ **mọi** đường đi trong \(G_t\), nên không còn đường nào để né |
| **T-B** | **Chính sách trôi** — chính sách đổi giữa các truy vấn | ✅ | Chỉ mục lưu **tập nhãn**, không lưu kết luận theo chính sách; `FRESH` tương đối với chính sách |
| **T-C** | **Lật đổ instrumentation** — kẻ tấn công ảnh hưởng đến những gì được ghi | ❌ **Ngoài phạm vi** | Instrumentation được tin cậy (giả định IFC chuẩn). **Nói rõ.** |
| **T-D** | **Lan truyền qua phiên** (bộ nhớ dùng chung) | ✅ | Xử lý bằng mô hình chỉ-chèn trên *toàn bộ* dấu vết, không phải từng phiên. Sự sụp độ recall của DCPG (NeuroTaint) và TTP là **trường hợp đánh giá bắt buộc** |
| **T-E** | **Gán sai nhãn** | ⚠️ **Tiền đề**, không phải phòng thủ | Xem §9.3 |
| **T-F** | **Đồng thời / nhiều tác tử dùng chung kho** | ❌ **Ngoài phạm vi** | Đồ thị theo từng dấu vết tác tử. Nêu như giới hạn phạm vi |
| **T-G** | **Ảnh hưởng điều khiển tiềm ẩn** (decision hijacking) | ❌ **Ngoài phạm vi** | Xem §9.4; bổ trợ với thăm dò phản đối |

**Đã loại khỏi mô hình đe dọa:** hành vi *"trung thực nhưng sai"* của tác tử. Đó không phải kẻ
tấn công; đó là mối quan tâm **dương giả** và thuộc về phân tích lỗi trong đánh giá, không phải
mô hình đe dọa.

## 9.7. Đề xuất giá trị: bất đối xứng lỗi

> Âm giả của một monitor **heuristic** là **vô hình** — một lần lan truyền bị bỏ qua không
> được báo cáo, nên người vận hành không có lý do để mất niềm tin. `FALSE` của một monitor
> **có chứng nhận** là **đáng tin**, nên nó có thể dùng làm cơ sở để hành động (đóng cảnh báo,
> kết thúc sự cố) — điều mà heuristic **không bao giờ** hỗ trợ. Chi phí của monitor có chứng
> nhận là các câu trả lời `UNKNOWN`, vốn **nhìn thấy được và hành động được** (fallback sang
> phân tích đắt hơn).

Đây là cùng lập luận mà khảo sát CSUR 2025 đưa ra trong bối cảnh đồ thị: phần lớn truy vấn trả
False, nên việc chứng nhận là thứ tránh được duyệt. Bài báo **phải báo cáo tỉ lệ âm đáng tin
(tỉ lệ negative đáng tin)** bên cạnh độ chính xác / độ nhớ, để bất đối xứng này **đo được**.

---

# 10. Giả định A1–A7

| # | Giả định | Trạng thái | Nếu sai |
|---|---|---|---|
| **A1** | Đồ thị nguồn gốc là chỉ-chèn | **GIẢ ĐỊNH** — khớp mô hình của PACE | Mô hình cập nhật thay đổi; cần máy DLCR (chèn + xóa) |
| **A2** | Chính sách biểu đạt được như tập ràng buộc tập nhãn (conjunctive hoặc monotone) | **GIẢ ĐỊNH** | Phạm vi hẹp lại; trường hợp ngôn ngữ regular (H2) trở thành toàn bộ bài toán |
| **A3** | **Tập khả đạt đủ nhỏ để biểu diễn antichain dưới bậc hai** | **GIẢ ĐỊNH** — lập luận BFL | Đóng góp suy biến thành chỉ mục đầy đủ → **tiêu chí giết K4** |
| **A4** | Nhãn cạnh đến từ bảng chữ cái hữu hạn, cỡ nhỏ | **GIẢ ĐỊNH** | Lattice nhãn phình; ràng buộc không gian của H1 có thể thất bại |
| **A5** | Đồ thị thử nghiệm có tỉ lệ khả đạt thấp | **GIẢ ĐỊNH** — CSUR §5.1 | Động lực chứng nhận âm suy yếu (nhưng không biến mất) |
| **A6** | **Nhãn cạnh được gán sound** so với ngữ nghĩa của chính sách | **GIẢ ĐỊNH — tiền đề cứng (hiệu chỉnh B-8)** | Chứng nhận sound *về đồ thị* nhưng không sound *về hệ thống*; tuyên bố bảo mật **hỏng** trong khi tuyên bố đồ thị còn nguyên |
| **A7** | **Đồ thị nguồn gốc phản ánh đúng phụ thuộc thật** của hệ thống (độ trung thành mô hình, S-2) | **GIẢ ĐỊNH — thực nghiệm, không phải lý thuyết** | Như A6 |

## 10.1. Ba giả định gánh vác (load-bearing)

| Giả định | Gánh vác cái gì | Vì sao không được giả định có sẵn |
|---|---|---|
| **A3** | **Tuyên bố về đồ thị** | A3 **chính là RQ5**. Nó **không được giả định có sẵn** — nó phải được **đo**. |
| **A6** | **Tuyên bố bảo mật** | A6/A7 là giả định về **instrumentation**, không phải về thuật toán. Chúng là lý do hội đồng review Phase 16 khuyến nghị tách đề tài thành một bài đồ thị (bảo đảm được) và một framing bảo mật (có điều kiện). |
| **A7** | **Tuyên bố bảo mật** | Như A6. |

> **Nguyên tắc:** một giả định gánh vác không được nâng thành kết quả. Nếu A3 thất bại thì
> **K4** kích hoạt, và nhánh D-C (đặc trưng hóa) là nơi để đi — không phải "thử lại thêm".

---

# 11. Phạm vi vào / ra

## 11.1. Trong phạm vi

- Máy đơn.
- Một họ nhãn, một ngôn ngữ chính sách.
- Cập nhật chỉ-chèn.
- Đồ thị thử nghiệm tĩnh + (nếu đạt được) dấu vết tác tử có instrumentation.
- Hiện thực mã nguồn mở của chỉ mục và bộ chứng nhận.

## 11.2. Ngoài phạm vi

| Ngoài phạm vi | Nguồn |
|---|---|
| Dựng chỉ mục phân tán / song song | CSUR §5.4 |
| Tích hợp GDBMS | CSUR §5.5 |
| Ràng buộc đường đi regular tổng quát | CSUR §5.2 |
| Khả đạt trên đồ thị streaming / cửa sổ trượt | CSUR §5.1, mô hình `BIC` |
| Chỉ mục property-graph | CSUR §5.3 |
| Phân tích mưu diệm liên tác tử (collusion) | — |

**Nguyên tắc phạm vi:** các thách thức khác trong §5 của CSUR là **công việc tương lai**, không
phải phần của đề tài này.

---

# 12. Bốn nhánh nghiên cứu D-A / D-B / D-C / D-D

Bốn nhánh được chuẩn bị **trước khi** bắt đầu, để không phải quyết định dưới áp lực chi phí
chìm.

| Nhánh | Nội dung | Khi nào chọn | Hội nghị chính | Thành phẩm |
|---|---|---|---|---|
| **D-A** | **Bảo đảm bảo mật còn đứng vững** — bài đầy đủ SARC/APEX + D-D | K1 **và** K2 đều không kích hoạt | IEEE S&P, USENIX Security; dự phòng ACM CCS, NDSS, ACSAC | Có — harness + generator |
| **D-B** | **Chỉ thuần đồ thị** — đóng góp thuật toán thuần túy | K1 kích hoạt **hoặc** K2 kích hoạt | PVLDB, ACM TODS; dự phòng ICDE, EDBT, VLDB Journal | Có |
| **D-C** | **Đặc trưng hóa** — đặc trưng vùng tồn tại / biên bất khả thi | K3 hoặc K4 kích hoạt | ACM TODS, ICALP, ESA; dự phòng STOC (căng), LICS | Có |
| **D-D** | **Công cụ** — bộ chứng nhận + ngữ nghĩa tham chiếu + generator | K5 kích hoạt, hoặc tất cả kích hoạt | IEEE S&P workshops, RAID, ICST; bài artefact | Có |

## 12.1. Cấu trúc quyết định

```text
                    ┌──────────────────────────────────────────┐
                    │  GIAI ĐOẠN 0 (Tuần 1–4)  BẰNG CHỨNG        │
                    │  • Đọc TODS 2021 (10.1145/3451159)       │
                    │  • Đọc ICDE 2023 (…2023.00013)           │
                    │  • Đọc TTP (10.5281/zenodo.20793383)     │
                    │  • Đọc M2HL (10.14778/3734839.3734840)   │
                    └──────────────────┬───────────────────────┘
                                       │
        ┌──────────────────────────────┼──────────────────────────────┐
        │                              │                              │
   THREAT-6 & 7                 THREAT-10                    Tất cả sạch
   đã giải quyết                 tiêu cực                     (đa số)
        │                              │                              │
        ▼                              ▼                              ▼
┌───────────────┐            ┌───────────────┐            ┌───────────────┐
│  D-B / D-C    │            │  D-B (thuần   │            │  D-A (SARC/   │
│  đồ thị thuần │            │  đồ thị) +   │            │  APEX đầy đủ) │
│               │            │  D-D          │            │  + D-D        │
└───────────────┘            └───────────────┘            └───────────────┘
```

**D-D là vô điều kiện.** Nó cần dưới mọi nhánh, nó đóng GAP-07, và nó có thể xuất bản độc lập.
D-D là **sàn** của dự án, không phải phương án dự phòng.

## 12.2. Ba tài sản sống sót mọi thất bại

| Tài sản | Giá trị | Công sức |
|---|---|---|
| **D-D: bộ chứng nhận vi sai + ngữ nghĩa tham chiếu** | Đóng GAP-07; xuất bản như artefact; là xương sống thực nghiệm của D-C | 8 tuần |
| **Kho 900 bài đã sàng lọc + dấu vết PRISMA** | Một bản đồ hệ thống có thể trích dẫn; hữu ích cho phần related-work | đã xong |
| **Generator DAG có nhãn tổng hợp (đã công bố)** | Cần cho mọi nhánh; tái sử dụng được, trích dẫn được | 2 tuần |

Cả ba **không** phụ thuộc vào việc khoảng trống chỉ mục còn mở. **Đây là sàn của dự án, và chúng
nên được lên lịch trước.**

---

# 13. Tiêu chí giết K1–K5 có hạn cớ

Mỗi tiêu chí **kiểm chứng được khách quan**, và mỗi tiêu chí đã có **nhánh pivot chọn sẵn**,
nên không cần suy nghĩ thêm khi nó kích hoạt.

| # | Mốc | Kiểm tra | Kích hoạt khi | Pivot |
|---|---|---|---|---|
| **K1** | **Cuối Tuần 4** (2027-01-01) | Đọc đủ ba bài quyết định: Chen & Singh (TODS 2021), Zhang et al. (ICDE 2023), TTP (Byrd 2026) | Bất kỳ bài nào cung cấp cơ chế *sound-negative, partial, dynamic, label-constrained* hoặc chứng nhận vắng mặt cấp tác tử | **D-B** (thuần đồ thị) hoặc **D-C** (đặc trưng hóa, kể cả kết quả âm) |
| **K2** | **Cuối Tuần 4** | TTP, Fides, PACE hoặc bài khác trong kho 900 bài đã cung cấp chứng nhận vắng mặt / sound non-leakage cho luồng tác tử qua các phiên, ở mức nghiêm ngặt tương đương | Điều đó | **D-B** hoặc **D-C**, và framing tác tử hoãn sang bài thứ hai |
| **K3** | **Cuối Tuần 12** (2027-03-19) | Thử chứng minh soundness (T1), có bản nháp hoàn chỉnh của đặc trưng không gian (T2), và một nỗ lực nghiêm túc cho cận dưới (T3) | Sau 12 tuần, lập luận soundness **không thể** làm nghiêm ngặt được; hoặc nỗ lực cận dưới cho thấy chế độ sound-partial **trống rỗng một cách tầm thường** hoặc **tương đương** một chỉ mục đầy đủ | **D-C** (thuần đặc trưng hóa — cần ít chứng minh nặng hơn, và chấp nhận kết quả âm) hoặc **D-D** (đóng góp vô điều kiện) |
| **K4** | **Cuối Tuần 12** (2027-03-19) | Đo kích thước antichain trên DAG có nhãn. Lattice tập nhãn có giữ được nhỏ không? | Kích thước antichain đo được **siêu bậc hai** trong thực tế — tức tích sản phẩm nhãn phá hủy A3 | **D-C**, và đóng góp được đóng khung lại là *"chế độ sound-partial trống rỗng dưới ràng buộc nhãn"* — một kết quả đặc trưng hóa/kết quả âm **có thể xuất bản và trung thực** |
| **K5** | **Cuối Tuần 10** (2027-03-05) | Cam kết và bàn giao generator DAG có nhãn tổng hợp với ground truth công khai (2–3 tuần) **và** nỗ lực thiện chí với đường instrumentation (6–10 tuần) | Đến Tuần 10 mà **không** có pipeline tổng hợp chạy được **và** cũng không có prototype instrumentation đáng tin | **D-D** (harness + generator + đặc tả) — vì generator *chính là* đóng góp dataset của nhánh đó |

> **Ghi chú về K3.** K3 được viết cố ý để việc **phát hiện** một vi phạm **không phải** là thất bại
> của dự án — nó là một kết quả thành công của harness và là đòn kích hoạt D-C. Điều kiện thất
> bại là *"các vi phạm không sửa được"*, tức toàn bộ hướng tiếp cận không sound.

## 13.1. Nếu mọi tiêu chí đều kích hoạt

Dự án **không** kết thúc. Phương án dự phòng là **D-D** — bộ chứng nhận vi sai cộng ngữ nghĩa
tham chiếu cộng generator tổng hợp. Nhánh đó **vô điều kiện**: nó không phụ thuộc vào việc chỉ
mục có tồn tại hay không, chỉ phụ thuộc vào việc ngữ nghĩa được đặc tả và harness phát hiện được
lỗi thật (F-01/F-02/F-03 — và nó **đã** phát hiện được).

Đây là lý do cấu trúc quyết định là **CONDITIONAL GO** chứ không phải NO-GO: **luôn có một nhánh
khả thi**, và cách rẻ nhất để biết nhánh nào đúng là bốn tuần đọc và instrumentation.

---

# 14. Phương pháp và đánh giá (tóm tắt)

## 14.1. Lộ trình theo tuần

```text
Phase 0  (Tuần 1–4)     Đọc các bài quyết định: TODS 2021, ICDE 2023, TTP, M2HL
                         → chọn framing theo RECOMMENDED_DIRECTION.md §3
Phase 1  (Tuần 5–8)     Ngữ nghĩa hình thức (O1). Hiện thực tham chiếu của
                         ngữ nghĩa oracle (DFS brute-force) làm ground truth
Phase 2  (Tuần 9–16)    Bộ chứng nhận vi sai (O5). Chạy nó với prototype HIỆN TẠI
                         → kỳ vọng F-01/F-02/F-03 lộ ra. Sửa. Chạy lại
                         cho tới khi sạch trên ≥10^5 lần thử
Phase 3  (Tuần 17–26)   Thiết kế chỉ mục + chứng minh soundness (O2, O3, O4).
                         Kết quả âm là một kết quả chấp nhận được → pivot sang D-C
Phase 4  (Tuần 27–34)   Đánh giá (O6): CAR, tỉ lệ đúng đắn, đường hòa vốn.
                         Baseline: DLCR, SEA 2025, Landmark, DAGGER, DBL
Phase 5  (Tuần 35–52)   Viết, phát hành artefact, artefact evaluation
```

## 14.2. Chỉ số đo lường — chỉ số chính là TỔNG CHI PHÍ

| Chỉ số | Định nghĩa | Vai trò |
|---|---|---|
| **Tổng chi phí dưới tải cố định** | build + cập nhật khấu hao + thời gian truy vấn để trả lời **toàn bộ** tải truy vấn | ⭐ **CHỈ SỐ CHÍNH** — so sánh end-to-end trung thực |
| **CAR** (Certified Absence Rate) | tỉ lệ truy vấn được trả `FALSE` **không** duyệt đồ thị | cơ chế giải thích đằng sau chỉ số chính |
| **Tỉ lệ UNKNOWN** | tỉ lệ truy vấn trả `UNKNOWN` | **chi phí của bảo đảm soundness** — không có nó, CAR không diễn giải được |
| **Tỉ lệ đúng đắn** | tỉ lệ câu trả lời `FALSE` là đúng; **phải bằng 1.0** | **ràng buộc cứng, không phải chỉ số để tối ưu** |
| **Độ trễ câu trả lời đúng** | thời gian truy vấn cho truy vấn thực sự thỏa mãn | tính đầy đủ của chỉ mục |
| **Độ trễ câu trả lời âm** | thời gian truy vấn cho truy vấn chứng nhận âm | chi phí của chứng nhận |
| **Chi phí / kích thước chứng nhận** | kích thước đối tượng chứng nhận và chi phí xác minh | mặt vận hành của GAP-09 |
| **Điểm hòa vốn** | kích thước đồ thị / tính chọn lọc chính sách mà tại đó tổng chi phí bằng DFS brute-force | so sánh hiệu quả **có thể bị bác bỏ** |
| **Không gian chỉ mục** | byte mỗi đỉnh, so với \(O(\lvert V\rvert\lvert E\rvert)\) của DLCR | tuyên bố về không gian |
| **Chi phí cập nhật khấu hao** | chi phí mỗi lần chèn đo được | tuyên bố H4 |
| **Đường biên Pareto không gian–thời gian** | *đường* trên tham số đánh đổi nội bộ của chỉ mục | không phải một điểm đơn lẻ |
| **Độ trung thành** | bao nhiêu cấu trúc phụ thuộc của đồ thị có instrumentation mà generator tổng hợp tái tạo được | cấp phép cho các tuyên bố trên dữ liệu tổng hợp |

**Vì sao tổng chi phí là chính.** Một monitor chứng nhận gần như không có gì sẽ có CAR ≈ 0, trông
như **thất bại** dù monitor rất tốt. Tổng chi phí dưới tải cố định thì không nhập nhằng; CAR giải
thích **tại sao** nó thấp hoặc cao.

**Chiều báo cáo bắt buộc** — mọi chỉ số phải báo cáo **theo hàm của**, không phải tại một điểm:
tỉ lệ khả đạt; tính chọn lọc chính sách; **thứ tự chèn** (topo đối lập đối địch — toàn bộ vấn đề
freshness là về thứ tự chèn, và đánh giá một thứ tự sẽ bỏ lọt đúng lớp lỗi mà đề tài nói về);
và bề rộng đồ thị \(w(G)\) — bắt buộc để so sánh công bằng với SEA 2025, số chuỗi của họ phụ
thuộc bề rộng.

**Kỷ luật thống kê tối thiểu:** hạt giống cố định và ghi log; **≥ 5** bản thể hiện ngẫu nhiên
cho mỗi cấu hình; báo cáo **phương sai** chứ không chỉ trung bình; loại trừ lượt khởi động; đo
**p99** chứ không chỉ trung bình (monitor có đuôi không bị chặn là một vector từ chối dịch vụ, và
reviewer bảo mật **sẽ** hỏi); harness chạy như một **giai đoạn lặp lại**, không chỉ lúc phát
triển.

## 14.3. Baseline

| Baseline | Vì sao là baseline | Phải đo gì |
|---|---|---|
| **DFS brute-force** | oracle; định nghĩa điểm hòa vốn | tổng chi phí toàn tải; chi phí mỗi truy vấn |
| **DLCR** (PVLDB 2022) | tham chiếu động, có ràng buộc nhãn, đầy đủ | thời gian build; **kích thước chỉ mục bằng byte**; độ trễ truy vấn; độ trễ cập nhật |
| **SEA 2025** | chỉ mục chỉ-chèn gần nhất — **so sánh nguy hiểm nhất** | như trên, **cộng** bề rộng \(w(G)\) mà nó phụ thuộc |
| **Landmark** (SIGMOD 2017) | tham chiếu một phần, có ràng buộc nhãn | tỉ lệ dương giả của nó; và việc nó **không thể** chứng nhận âm |
| **DAGGER** (2013) / **DBL** (2021) | tham chiếu động thuần | cùng bộ chỉ số (ưu tiên thấp hơn) |
| **Bounded-hop** | phương án thay thế **rẻ** nhưng *không sound* — làm cho lập luận soundness cụ thể bằng đối chiếu | tỉ lệ âm giả của nó — **chi phí định lượng** của lựa chọn rẻ không sound |

## 14.4. Bộ dữ liệu

| Họ | Mục đích | Cảnh báo |
|---|---|---|
| **Benchmark đồ thị chuẩn** (SNAP, Graph500, DIMACS, biến thể có nhãn) | so sánh được với văn học và baseline | phần lớn **không có nhãn** — không kích thích được đóng góp |
| **DAG có nhãn tổng hợp** (generator được công bố) | kích thích **đúng** đóng góp: tích sản phẩm nhãn, tỉ lệ khả đạt, tính chọn lọc chính sách | phải mô phỏng **cấu trúc hình dạng tác tử** và **tương quan nhãn**, nếu không một kết quả âm về RQ5 là vô nghĩa |
| **TaintBench / các lần chạy có instrumentation** (nếu có) | neo tính hợp lệ — ground truth và độ trung thành | không phải neo quy mô; 400 kịch bản là nhỏ |

**Cả hai hơn là một** là bắt buộc, và bài báo phải nói rõ kết luận nào dựa trên họ nào.

---

# 15. Vấn đề cần tác giả quyết định

Xem thêm `23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` §12.

| # | Vấn đề | Vì sao cần tác giả quyết | Lựa chọn |
|---|---|---|---|
| **VĐ-1** | Chọn **hội nghị chính** trong Tuần 1 (IEEE S&P/USENIX Security nếu D-A; PVLDB/TODS nếu D-B; TODS/ICALP nếu D-C). | Chọn hội nghị **trước khi viết** quyết định reviewer bench nào phải thỏa và do đó framing nào đúng. Bài lai "đồ thị + bảo mật AI" là lựa chọn yếu nhất. | (a) Cam kết sớm theo nhánh; (b) viết dự phòng. **Không** để sau. |
| **VĐ-2** | Chọn giữa (a) **chỉ DAG tổng hợp**, (b) **thêm instrumentation**, (c) **cả hai** (khuyến nghị: (c) với (a) làm sàn trước). | GAP-05 là rủi ro **cấu trúc**. Instrumentation tốn ~15 % ngân sách, biến động cao. | (c), theo thứ tự (a) → (b). |
| **VĐ-3** | Chọn **cách giải quyết B-2** cho mâu thuẫn bất biến ↔ soundness: (a) tóm tắt có phiên bản, (b) kiểm chứng lười, (c) hạ yêu cầu. | Đây là **điều kiện chặn B-2** — phải chọn **trước khi** bắt đầu hiện thực. | (a) đáng khám phá nhất. **(c) không chấp nhận được** với monitor lúc chạy. |
| **VĐ-4** | Có nên tách đề tài thành **hai bài** (một bài đồ thị, một bài bảo mật) ngay từ đầu? | Review Phase 16 khuyến nghị tách. Nhưng hai bài từ một tác giả đơn làm tăng rủi ro tiến độ. | Chờ K2 (cuối Tuần 4) rồi quyết. **Không** quyết sớm. |
| **VĐ-5** | Chỉ số thành công P8 (`SUCCESS_CRITERIA.md`) là **sai** (F-05). Thay bằng điều kiện hòa vốn. | Tiêu chí sai trong tiêu chí thành công là lỗi nghiêm trọng. | Chấp nhận điều kiện hòa vốn. |

---

# Nguồn tham khảo

Tất cả đường dẫn tương đối so với thư mục gốc `AI_SECURITY_RESEARCH_2027/`.

## Tài liệu nền của cơ sở nghiên cứu (tiếng Anh) — nguồn gốc

- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` — **khung nghiên cứu gốc**; Mục 1–2 (lĩnh vực), §3–4 (bài toán & động lực), §6–8 (mục tiêu, RQ, H), §9 (mô hình toán), §11 (hướng thuật toán, FRESH), §12 (khung bảo mật, S-1/S-2), §13 (giả định), §14 (phạm vi), §17–18 (phương pháp & đánh giá), §27 (chiến lược xuất bản), §29 (tiêu chí giết)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — quyết định CONDITIONAL GO; §2 (bằng chứng ủng hộ), §3 (phản chứng), §5 (tiêu chí giết K1–K5), §6 (trạng thái 7 cổng), §7 (nếu mọi tiêu chí kích hoạt)
- `11_RESEARCH_FOUNDATION_AUDIT/08_RESEARCH_DIRECTIONS/RECOMMENDED_DIRECTION.md` — §2 (công thức tuyên bố hỗ trợ được), §3 (cấu trúc quyết định), §4 (tiêu chí giết), §7 (cam kết hội nghị)
- `11_RESEARCH_FOUNDATION_AUDIT/08_RESEARCH_DIRECTIONS/ALTERNATIVE_DIRECTIONS.md` — nhóm 1–5, các nhánh Alt-1a…Alt-5b, bảng quyết định, ba tài sản sống sót
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/KNOWLEDGE_MAP.md` — sơ đồ phụ thuộc kiến thức D1–D7; ba thành phần phải có
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/RESEARCH_EVOLUTION.md` — lịch sử lĩnh vực, §3 (SARC/APEX phải vượt qua gì), §4 (vòng cung AI-security)
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` — §1 (phân rã C1–C5), §3 (tìm bốn trục), §6 (tuyên bố cũ đã kiểm chứng lại), §7 (công thức tuyên bố được khuyến nghị)
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_THREATS.md` — THREAT-1…THREAT-13
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/COUNTER_EVIDENCE.md` — CE-1…CE-10, bảng tổng hợp phán đoán
- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` — GAP-01…GAP-09, lớp bằng chứng, §6 (những gì tài liệu đã giải)
- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/RESOLVED_PROBLEMS.md` — RP-01…RP-14, §5 (bảng được phép / không được phép tuyên bố), §6 (tám hiệu chỉnh)
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` — ba bài quyết định, §4.2 (10 lỗi thư mục E1–E10)
- `11_RESEARCH_FOUNDATION_AUDIT/01_SEARCH_PROTOCOL/SLR_PROTOCOL.md` — §3 (RQ của rà soát), §4.3 (tìm theo bánh xe), §8 (tiêu chí dừng)
- `11_RESEARCH_FOUNDATION_AUDIT/01_SEARCH_PROTOCOL/PRISMA_FLOW.md` — lưu đồ PRISMA 2020
- `11_RESEARCH_FOUNDATION_AUDIT/01_SEARCH_PROTOCOL/SCREENING_CRITERIA.md` — §2 (bộ phân loại 6 trục), §4 (quy tắc bao hồm R1–R3), §5 (quy tắc loại trừ E1–E6)
- `11_RESEARCH_FOUNDATION_AUDIT/02_Q1_Q2_COVERAGE/JOURNAL_COVERAGE_MATRIX.csv` — 117 tạp chí, 90 Q1/Q2
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/REFERENCES.bib` — 900 mục thư mục

## Tài liệu trong bộ khởi động (tiếng Việt)

- `14_RESEARCH_STARTER_KIT_VI/01_TONG_QUAN_DE_TAI.md` — tổng quan đề tài
- `14_RESEARCH_STARTER_KIT_VI/03_KHOANG_TRONG_VA_TINH_MOI.md` — khoảng trống và tính mới
- `14_RESEARCH_STARTER_KIT_VI/04_TONG_QUAN_TAI_LIEU.md` — tổng quan tài liệu
- `14_RESEARCH_STARTER_KIT_VI/07_MO_HINH_VA_HUONG_THUAT_TOAN.md` — bản dạy sâu về mô hình và thuật toán
- `14_RESEARCH_STARTER_KIT_VI/08_PHUONG_AN_DU_LIEU.md` — phương án dữ liệu
- `14_RESEARCH_STARTER_KIT_VI/09_PHUONG_PHAP_NGHIEN_CRU.md` — phương pháp nghiên cứu
- `14_RESEARCH_STARTER_KIT_VI/15_DANH_MUC_BAI_BAO_QUAN_TRONG.md` — danh mục bài báo quan trọng
- `14_RESEARCH_STARTER_KIT_VI/22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` — danh mục tài liệu tham khảo đầy đủ
- `14_RESEARCH_STARTER_KIT_VI/23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` — công việc tác giả phải tự làm

## Toàn văn bài báo trong kho (đã đọc)

- `_tools/papers/CSUR2026_Reachability_Survey_FULL.md` — khảo sát ACM Computing Surveys 2025/2026 (đã đọc toàn văn)
- `_tools/papers/DLCR_vldb2022.md` — DLCR, PVLDB 2022 (đã đọc toàn văn; §4.1.6 phân biệt hai chế độ lỗi)
- `_tools/papers/IncrementalReachabilityIndex_SEA2025.md` — SEA 2025 (đã đọc toàn văn)
- `_tools/papers/NeuroTaint_2604.23374.md` — NeuroTaint (đã đọc toàn văn)
- `_tools/papers/PACE_2610.01349.md` — PACE (đã đọc toàn văn)
- `_tools/papers/Fides_IFC_2505.23643.md` — Fides (đã đọc toàn văn)
- `_tools/papers/decisive/RLC_ICDE2023_2203.08606v5.md` — Zhang et al., ICDE 2023 (đã đọc toàn văn)
- `_tools/papers/decisive/TTP_primitive_v0_1_Zenodo20786402.md` — TTP bản lý thuyết (đã đọc toàn văn)
- `_tools/papers/decisive/TTP_empirical_v0_1_Zenodo20793383.md` — TTP bản thực nghiệm (đã đọc toàn văn)
- `_tools/papers/decisive/Chakraborty_Najafi_Satti_2021_NTNU_LCR_Indexing.md` — bản OA thay thế cho TODS 2021 (đã đọc toàn văn)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/grail-pvldb-2010.md` — GRAIL (đã đọc toàn văn)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/landmark-indexing-sigmod-2017.md` — Landmark (đã đọc toàn văn)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/p2h-pvldb-2020.md` — P2H+ (đã đọc toàn văn)
