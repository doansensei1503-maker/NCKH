# 07 — MÔ HÌNH VÀ HƯỚNG THUẬT TOÁN

> **Tài liệu tự học (teaching document)** cho tác giả của đề tài
> **SARC**: *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs*
> và thuật toán **APEX** (*Absence Proof EXactness* — tên làm việc tạm thời của chỉ mục đề xuất).
>
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật được ghi song ngữ ở lần xuất hiện đầu tiên.
> Tên bài báo, tên tác giả, DOI, công thức, tên biến và mã định danh giữ nguyên tiếng Anh.
>
> **Đối tượng:** biết Python cơ bản, yếu toán học, chưa có kinh nghiệm nghiên cứu.
> Mục tiêu: hiểu **mô hình toán** và **hướng thuật toán** đủ sâu để tự viết phần "Mô hình" và
> "Thuật toán" trong bài báo, và đủ tỉnh táo để nhận ra chỗ nào thiết kế còn để ngỏ.

---

## 0. Ghi chú quan trọng về tình trạng khoa học

Trước khi đọc, hãy nắm bốn điều. Chúng quyết định cách bạn đọc mọi thứ sau đây.

**Một.** Tài liệu này **không chứng minh** bất cứ định lý nào của đề tài. Nó giải thích *mô hình*,
*ý tưởng thuật toán*, và *những chỗ còn để ngỏ*. Bảng dưới đây là bảng trạng thái bắt buộc.

| Mã | Nội dung | Trạng thái |
|---|---|---|
| **T1** | Định lý tính đúng đắn (soundness): chỉ mục trả `FALSE` chỉ khi truy vấn thực sự không thỏa mãn | **ĐỀ XUẤT — chưa được chứng minh** |
| **T2** | Đặc trưng không gian: \(\lvert S\rvert = O(\lvert V\rvert \cdot f(\lvert\mathcal{P}\rvert))\) | **ĐỀ XUẤT — chưa được chứng minh** |
| **T3** | Cận dưới (lower bound): không tồn tại chỉ mục sound-partial có không gian dưới bậc hai cho ngôn ngữ nhãn mã hóa nhóm tự do | **ĐỀ XUẤT — chưa được chứng minh** |
| **T4** | Cận khấu hao (amortised bound): tổng chi phí chèn \(O(\lvert V\rvert \cdot a)\) | **ĐỀ XUẤT — chưa được chứng minh** |
| **T5** | Tính cực đại (maximality) của ngữ nghĩa ba giá trị TRUE/FALSE/UNKNOWN | **ĐỀ XUẤT — chưa được chứng minh** |
| **P1–P5** | Năm bổ đề (lemma) tiền đề cho mọi định lý | **CẦN TÁC GIẢ NGHIÊN CỨU — chưa được chứng minh** |
| **F-01/F-02/F-03** | Ba lỗi sai âm (false negative) đã biết trong prototype hiện tại | **CÓ BẰNG CHỨNG MỘT PHẦN — đã truy vết bằng tay, chưa chạy máy** |

**Hai.** `ALGORITHM_REVIEW.md` (đánh giá độc lập, Phase 16) đã xếp hạng thuật toán đề xuất là
*"PROMISING, NOT READY"*. Cụ thể: **nhánh `FALSE` trong giả thuật chưa được định nghĩa**. Đây
không phải chi tiết kỹ thuật — đây **là** nội dung của đề tài. Mục 8 giải thích kỹ.

**Ba.** Nguyên tắc đạo đức khoa học của đề tài: **không được viết "chúng tôi chứng minh"** cho
bất kỳ mục nào trong bảng trên. Hãy viết *"chúng tôi đề xuất"*, *"chúng tôi lập luận rằng"*.

**Bốn.** Tài liệu này dùng **ký hiệu (notation)** của dự án. Bảng ký hiệu ở Mục 1.2 là bắt buộc —
nếu bạn dùng ký hiệu khác trong bài báo, reviewer sẽ không tìm được. Tham chiếu: `FINAL_RESEARCH_FRAMEWORK.md` §9.1.

---

## Mục lục (Table of Contents)

- [0. Ghi chú quan trọng về tình trạng khoa học](#0-ghi-chú-quan-trọng-về-tình-trạng-khoa-học)
- [1. Mô hình đồ thị nguồn gốc dữ liệu](#1-mô-hình-đồ-thị-nguồn-gốc-dữ-liệu)
  - [1.1. Định nghĩa: \(G_t = (V_t, E_t, \lambda_t)\)](11-định-nghĩa-g_t-v_t-e_t-lambda_t)
  - [1.2. Bảng ký hiệu](#12-bảng-ký-hiệu)
  - [1.3. Vì sao "chỉ chèn" (append-only) là mô hình tự nhiên](#13-vì-sao-chỉ-chèn-append-only-là-mô-hình-tự-nhiên)
  - [1.4. Ba tính chất của mô hình mà thuật toán dựa vào](#14-ba-tính-chất-của-mô-hình-mà-thuật-toán-dựa-vào)
- [2. Ngôn ngữ nhãn: bốn họ chính sách](#2-ngôn-ngữ-nhãn-bốn-họ-chính-sách)
  - [2.1. Định nghĩa chung](#21-định-nghĩa-chung)
  - [2.2. Họ Singletons](#22-họ-singletons)
  - [2.3. Họ Conjunctive](#23-họ-conjunctive)
  - [2.4. Họ Monotone](#24-họ-monotone)
  - [2.5. Họ Regular](#25-họ-regular)
  - [2.6. Quan hệ bao hàm giữa các họ](#26-quan-hệ-bao-hàm-giữa-các-họ)
  - [2.7. Đơn điệu — tính chất mà chỉ mục dựa vào](27-đơn-điệu-tính-chất-mà-chỉ-mục-dựa-vào)
  - [2.8. Vì sao phải lưu *tập nhãn* chứ không lưu *kết luận theo chính sách*](#28-vì-sao-phải-lưu-tập-nhãn-chứ-không-lưu-kết-luận-theo-chính-sách)
- [3. Ngữ nghĩa ba giá trị và điều kiện soundness](#3-ngữ-nghĩa-ba-giá-trị-và-điều-kiện-soundness)
  - [3.1. Ba giá trị](#31-ba-giá-trị)
  - [3.2. Điều kiện soundness](#32-điều-kiện-soundness)
  - [3.3. Cách đọc điều kiện soundness cho người yếu toán](#33-cách-đọc-điều-kiện-soundness-cho-người-yếu-toán)
- [4. Ba loại chỉ mục: đầy đủ, một phần, âm-đúng-đắn](#4-ba-loại-chỉ-mục-đầy-đủ-một-phần-âm-đúng-đắn)
  - [4.1. Chỉ mục đầy đủ (complete)](#41-chỉ-mục-đầy-đủ-complete)
  - [4.2. Chỉ mục một phần (partial)](#42-chỉ-mục-một-phần-partial)
  - [4.3. Chỉ mục âm-đúng-đắn (sound-negative)](#43-chỉ-mục-âm-đúng-đắn-sound-negative)
  - [4.4. "Một phần" và "âm-đúng-đắn" là hai trục độc lập](#44-một-phần-và-âm-đúng-đắn-là-hai-trục-độc-lập)
  - [4.5. Ma trận bốn tổ hợp](#45-ma-trận-bốn-tổ-hợp)
- [5. Nguyên tắc thiết kế: nội xấp xỉ trên bằng antichain](#5-nguyên-tắc-thiết-kế-nội-xấp-xỉ-trên-bằng-antichain)
  - [5.1. Vấn đề cốt lõi](#51-vấn-đề-cốt-lõi)
  - [5.2. Cơ chế 1: vật chất hoá tập khả đạt chính xác](#52-cơ-chế-1-vật-chất-hoá-tập-khả-đạt-chính-xác)
  - [5.3. Cơ chế 2: nội xấp xỉ trên có cấu trúc antichain/lattice](#53-cơ-chế-2-nội-xấp-xỉ-trên-có-cấu-trúc-antichainlattice)
  - [5.4. Bản chỉnh sửa B-4: nguyên tắc này *không* giải quyết câu hỏi nghiên cứu](#54-bản-chỉnh-sửa-b-4-nguyên-tắc-này-không-giải-quyết-câu-hỏi-nghiên-cứu)
  - [5.5. antichain_normalise giữ được tính chất "siêu tập"](55-antichain_normalise-giữ-được-tính-chất-siêu-tập)
- [6. Thuật toán đề xuất: giả thuật từng dòng](#6-thuật-toán-đề-xuất-giả-thuật-từng-dòng)
  - [6.1. INDEX_INSERT — dòng nào dòng nào](61-index_insert-dòng-nào-dòng-nào)
  - [6.2. QUERY — dòng nào dòng nào](#62-query-dòng-nào-dòng-nào)
  - [6.3. Vì sao TRUE không cần thăm dò](#63-vì-sao-true-không-cần-thăm-dò)
  - [6.4. Vì sao UNKNOWN là kết quả *có giá trị*, không phải thất bại](#64-vì-sao-unknown-là-kết-quả-có-giá-trị-không-phải-thất-bại)
- [7. Đối tượng trung tâm còn để ngỏ: điều kiện FRESH(s,P)](#7-đối-tượng-trung-tâm-còn-để-ngỏ-điều-kiện-freshsp)
  - [7.1. Ba đòi hỏi của B-1](#71-ba-đòi-hỏi-của-b-1)
  - [7.2. Vì sao FRESH phải phụ thuộc chính sách](#72-vì-sao-fresh-phải-phụ-thuộc-chính-sách)
  - [7.3. Ba cách giải quyết mâu thuẫn bất biến-append-only](#73-ba-cách-giải-quyết-mâu-thuẫn-bất-biến-append-only)
  - [7.4. Vì sao (c) không chấp nhận được với một monitor lúc chạy](#74-vì-sao-c-không-chấp-nhận-được-với-một-monitor-lúc-chạy)
- [8. Năm bổ đề P1–P5 phải có trước mọi định lý](#8-năm-bổ-đề-p1p5-phải-có-trước-mọi-định-lý)
- [9. Ba lỗi prototype đã biết: F-01, F-02, F-03](#9-ba-lỗi-prototype-đã-biết-f-01-f-02-f-03)
  - [9.1. F-01 — Biên cũ (stale frontier)](91-f-01-biên-cũ-stale-frontier)
  - [9.2. F-02 — Gộp lớp dưới xấp xỉ (class-merging under-approximation)](92-f-02-gộp-lớp-dưới-xấp-xỉ-class-merging-under-approximation)
  - [9.3. F-03 — Bao đóng cũ (stale closure)](93-f-03-bao-đóng-cũ-stale-closure)
  - [9.4. Một nguyên nhân gốc duy nhất](#94-một-nguyên-nhân-gốc-duy-nhất)
  - [9.5. Vì sao harness kiểm chứng vi sai (differential harness) là bắt buộc](#95-vì-sao-harness-kiểm-chứng-vi-sai-differential-harness-là-bắt-buộc)
- [10. So sánh với các baseline](#10-so-sánh-với-các-baseline)
  - [10.1. Bảng so sánh tổng hợp](#101-bảng-so-sánh-tổng-hợp)
  - [10.2. Giải thích từng baseline](#102-giải-thích-từng-baseline)
  - [10.3. Baseline còn thiếu: bounded-hop](#103-baseline-còn-thiếu-bounded-hop)
- [11. Tại sao các định lý T1–T5 vẫn chỉ là "đề xuất"](#11-tại-sao-các-định-lý-t1t5-vẫn-chỉ-là-đề-xuất)
- [12. Bài tập (12 bài, kèm đáp án)](#12-bài-tập-12-bài-kèm-đáp-án)
- [13. Vấn đề cần tác giả quyết định](#13-vấn-đề-cần-tác-giả-quyết-định)
- [Nguồn tham khảo](#nguồn-tham-kảo)

---

# 1. Mô hình đồ thị nguồn gốc dữ liệu

## 1.1. Định nghĩa: \(G_t = (V_t, E_t, \lambda_t)\)

**Định nghĩa 1.1 (Đồ thị nguồn gốc dữ liệu — provenance graph).** Tại thời điểm \(t\), một hệ thống
tác tử AI đang thực thi tạo ra đồ thị có hướng có nhãn:

\[
G_t = (V_t,\ E_t,\ \lambda_t)
\]

trong đó:

- \(V_t\) là **tập đỉnh** (vertex set) — mỗi đỉnh là một **bước thực thi** (execution step) của tác tử:
  một lời gọi công cụ, một lượt suy luận, một thao tác bộ nhớ, một lần tóm tắt.
- \(E_t \subseteq V_t \times V_t\) là **quan hệ phụ thuộc nhân quả** (causal dependency relation).
  Có cạnh \(u \to v\) nghĩa là: *"sự thực thi của \(v\) phụ thuộc nhân quả vào \(u\)"* — tức là
  \(v\) thực sự **tiêu thụ** một phần thông tin mà \(u\) đã tạo ra.
- \(\lambda_t : E_t \to \mathcal{L}\) là **hàm gán nhãn**: mỗi cạnh mang một nhãn từ bảng chữ cái
  hữu hạn \(\mathcal{L}\) (kiểu dữ liệu, nhóm công cụ, mức độ tin cậy…). Ta ký hiệu nhãn của
  cạnh \((u,v)\) là \(\ell(u,v)\).

**Điểm mấu chốt để nhớ:** nhãn nằm trên **cạnh**, không nằm trên đỉnh. Đây là điểm khác biệt
tuyệt đối so với các benchmark tác tử phổ biến, và nó là lý do dữ liệu công khai gần như không
dùng được (xem tài liệu `08_PHUONG_AN_DU_LIEU.md`).

### Hình ảnh trực quan

```
        ┌── pii ────► [ đọc DB ] ──── public ────► [ gọi API ] ──── untrusted ────► [ gửi email ]
        │                 ▲
        └─────────────────┘
          nguồn (source)     đích (sink)
```

Cạnh `pii` nghĩa là: dữ liệu PII đã đi từ `[đọc DB]` sang `[gọi API]`. Truy vấn
"có luồng vi phạm chính sách nào từ `[đọc DB]` tới `[gửi email]` không?" là một truy vấn
tính khả đạt có ràng buộc nhãn (label-constrained reachability, LCR).

## 1.2. Bảng ký hiệu

Dùng nhất quán bảng này. Nó khớp với `FINAL_RESEARCH_FRAMEWORK.md` §9.1 và
`05_NEN_TANG_TOAN_HOC.md` §0.3.

| Ký hiệu | Ý nghĩa |
|---|---|
| \(\mathcal{L}\) | Bảng chữ cái nhãn (label alphabet), hữu hạn, khác rỗng |
| \(\sigma = \lvert\mathcal{L}\rvert\) | Kích thước bảng chữ cái nhãn — tham số độc lập của cận không gian |
| \(G_t = (V_t, E_t, \lambda_t)\) | Đồ thị có hướng có nhãn tại thời điểm \(t\) |
| \(V_t\) | Tập đỉnh — các bước thực thi của tác tử |
| \(E_t\) | Quan hệ phụ thuộc nhân quả |
| \(\lambda_t\) | Hàm gán nhãn cạnh; \(\ell(u,v) = \lambda_t(u,v)\) |
| \(2^{\mathcal{L}}\) | Lũy thừa tập (power set) của \(\mathcal{L}\) |
| \(\mathcal{P} \subseteq 2^{\mathcal{L}}\) | Chính sách (policy): tập các tập nhãn *bắt buộc* |
| \(\Lambda(\pi)\) | **Tập nhãn** của đường đi \(\pi\): \(\Lambda(\pi) = \{\ell(e) : e \in \pi\} \subseteq \mathcal{L}\) |
| \(\pi \Vdash \mathcal{P}\) | Đường đi \(\pi\) **thỏa mãn** chính sách \(\mathcal{P}\): \(\exists P \in \mathcal{P}\) với \(P \subseteq \Lambda(\pi)\) |
| \(s \mathrel{\substack{\xrightarrow{\ \lambda\ }\\ \mathcal{P}}} t\) | Tồn tại đường đi từ \(s\) tới \(t\) thỏa mãn \(\mathcal{P}\) |
| \(q = (s,t,\mathcal{P})\) | Một truy vấn LCR |
| \(I(q)\) | Câu trả lời của chỉ mục \(I\) cho \(q\): `TRUE` \| `FALSE` \| `UNKNOWN` |
| \(S[v]\) | **Tóm tắt** (summary) của đỉnh \(v\): một antichain các tập nhãn |
| \(S = \bigcup_v S[v]\) | Kho lưu trữ (store) của chỉ mục |
| \(\mathcal{M}(s,t)\) | Họ nhãn tối thiểu (antichain) của các tập nhãn thỏa mãn từ \(s\) tới \(t\) |
| \(\sqsubseteq\) | Quan hệ bao hàm tập hợp: \(A \sqsubseteq B \iff A \subseteq B\) |

## 1.3. Vì sao "chỉ chèn" (append-only) là mô hình tự nhiên

**Định nghĩa 1.2 (Mô hình chỉ chèn — append-only).** Ta nói \(G_t\) là chỉ-chèn nếu:

\[
V_t \subseteq V_{t+1} \quad\text{và}\quad E_t \subseteq E_{t+1}
\]

Tức là: **không bao giờ** xóa đỉnh, **không bao giờ** xóa cạnh, **không bao giờ** đổi nhãn.

Lý do đây là mô hình tự nhiên cho nguồn gốc dữ liệu tác tử AI:

1. **Một bước thực thi đã xảy ra thì không thể "chưa xảy ra".** Agent đã gọi `payment_api`
   rồi thì bản ghi đó tồn tại. Xóa nó khỏi log là gian lận, không phải "cập nhật trạng thái".
2. **Viết lại lịch sử phá vỡ khả năng kiểm toán (auditability).** Một log nguồn gốc dữ liệu mà
   có thể sửa thì không còn là log nguồn gốc dữ liệu. Đây cũng là lý do TTP (Byrd, 2026) mô tả
   việc "cách ly" (quarantine) của mình là *append-only*: nó chỉ **thêm** chú thích taint, không
   xóa hay sửa bản ghi nào.
3. **Tính chất đơn điệu theo thời gian giúp chỉ mục có thể "đóng băng".** Khi tóm tắt của một
   đỉnh được tính một lần, nó không bao giờ cần sửa lại — đó là kỷ luật *immutability* mà
   SEA 2025 (Bulteau et al., 2025) cũng dùng.

**Hệ quả (rất quan trọng, và là nguồn gốc của toàn bộ khó khăn trong Mục 7):** vì các tóm tắt
được "đóng băng", một tóm tắt có thể **lỗi thời** (stale) so với đồ thị hiện tại. Và lỗi thời
theo hướng *dưới xấp xỉ* (under-approximation) là hướng **nguy hiểm** đối với một chứng nhận vắng mặt.
Đây chính là nơi F-01 và F-03 sống.

## 1.4. Ba tính chất của mô hình mà thuật toán dựa vào

**Tính chất 1 (Acyclic).** \(G_t\) là một DAG. Lý do: nguyên nhân đến trước hệ quả. Một bước
thực thi không thể phụ thuộc nhân quả vào chính nó.

**Tính chất 2 (Thứ tự chèn là thứ tự tôpông).** Khi chèn đỉnh \(v\), mọi cha (parent) của \(v\)
— tức mọi \(u\) với \((u,v) \in E\) — đã tồn tại. Điều này cho phép tính \(S[v]\) ngay khi
chèn \(v\), bằng cách hợp nhất (join) các tóm tắt cha.

**Tính chất 3 (Đơn điệu theo nhãn).** Xem Mục 2.7 — đây là tính chất mà cấu trúc antichain dựa vào.

---

# 2. Ngôn ngữ nhãn: bốn họ chính sách

## 2.1. Định nghĩa chung

Một **chính sách** (policy) là một tập \(\mathcal{P} \subseteq 2^{\mathcal{L}}\) các *tập nhãn bắt buộc*.
Một đường đi \(\pi\) với tập nhãn \(L = \Lambda(\pi)\) **thỏa mãn** \(\mathcal{P}\) nếu:

\[
\pi \Vdash \mathcal{P} \quad\iff\quad \exists P \in \mathcal{P} \text{ sao cho } P \subseteq L
\]

Nói bằng lời: *"đường đi này mang đủ các nhãn mà chính sách yêu cầu"*.

**Ví dụ 2.1.** Cho \(\mathcal{L} = \{\texttt{pii},\ \texttt{credential},\ \texttt{untrusted},\ \texttt{public}\}\).

- Chính sách \(\mathcal{P} = \{\{\texttt{pii},\ \texttt{credential}\}\}\) nghĩa là: *"chỉ quan tâm tới
  những luồng mang **cả** PII **và** credential"*.
- Chính sách \(\mathcal{P} = \{\{\texttt{pii}\},\ \{\texttt{untrusted}\}\}\) nghĩa là: *"chỉ quan tâm
  tới những luồng mang **PII hoặc** untrusted"*.

## 2.2. Họ Singletons

**Định nghĩa 2.2 (Singletons).** \(\mathcal{P} = \{\{l_1\},\dots,\{l_k\}\}\) — mỗi nhãn bắt buộc
phải xuất hiện. Tức là \(\pi \Vdash \mathcal{P}\) nếu \(\forall i,\ l_i \in \Lambda(\pi)\).

Đây là họ **hẹp nhất**: mỗi phần tử của \(\mathcal{P}\) có đúng một nhãn.

**Ý nghĩa trong bài báo:** *"luồng phải chứa ít nhất một cạnh `pii` và ít nhất một cạnh
`untrusted`"*.

## 2.3. Họ Conjunctive

**Định nghĩa 2.3 (Conjunctive).** \(\lvert\mathcal{P}\rvert = 1\), tức \(\mathcal{P} = \{P\}\) với
\(P = \{l_1,\dots,l_k\}\). Một đường đi thỏa mãn nếu **toàn bộ** các nhãn trong \(P\) đều xuất hiện.

Đây là họ **quan trọng nhất về mặt khoa học** trong đề tài, vì giả thuyết H1 đã được hiệu chỉnh
để nói đúng về họ này.

**Ý nghĩa:** *"luồng phải mang cả PII lẫn credential"*.

## 2.4. Họ Monotone

**Định nghĩa 2.4 (Monotone).** \(\mathcal{P}\) **đóng dưới phép hợp** (closed under union):
\(P, Q \in \mathcal{P} \Rightarrow P \cup Q \in \mathcal{P}\).

**Ý nghĩa:** *"luồng phải mang ít nhất một cạnh `untrusted` **hoặc** ít nhất một cạnh `pii`"* —
đây chính là họ đóng dưới hợp.

Vì sao họ này "đóng dưới hợp" lại tự nhiên? Vì nếu một luồng thỏa mãn "có `untrusted`" và một
luồng khác thỏa mãn "có `pii`", thì một luồng mang **cả hai** cũng nên thỏa mãn chính sách đó.
Tính đóng dưới hợp đảm bảo điều đó.

## 2.5. Họ Regular

**Định nghĩa 2.5 (Regular).** Thỏa mãn được định nghĩa bởi một **ô-tô-mát đều** (regular
automaton) \(\mathcal{A}\) trên **chuỗi** nhãn của đường đi: \(\pi \Vdash \mathcal{P}\) nếu
chuỗi nhãn của \(\pi\) được \(\mathcal{A}\) chấp nhận.

**Ý nghĩa:** *"luồng phải khớp với mẫu `tool.login → tool.pay → tool.read`"*.

**Khác biệt then chốt:** Regular ràng buộc **thứ tự** của nhãn. Các họ còn lại chỉ ràng buộc
**tập** nhãn. Đó là lý do Regular **không** nằm trong bất kỳ họ nào ở trên.

## 2.6. Quan hệ bao hàm giữa các họ

```
Singletons  ⊂  Conjunctive  ⊂  Monotone

Regular:  RIÊNG — không chứa trong họ nào, và biểu diễn được chúng
```

**Định nghĩa 2.6 (Quan hệ bao hàm).** Ta nói họ \(\mathcal{F}_1 \subseteq \mathcal{F}_2\) nếu mọi
chính sách thuộc \(\mathcal{F}_1\) cũng thuộc \(\mathcal{F}_2\).

- **Singletons ⊂ Conjunctive**: mọi tập singleton đều là một tập duy nhất.
- **Conjunctive ⊂ Monotone**: nếu \(\mathcal{P} = \{P\}\) thì \(P \cup P = P \in \mathcal{P}\). ✓
- **Conjunctive ⊂ Monotone** còn đúng theo hướng ngược lại (Monotone rộng hơn):
  \(\mathcal{P} = \{\{a\},\{b\},\{a,b\}\}\) là monotone nhưng không phải conjunctive.
- **Regular ⊄ Singletons, Conjunctive, Monotone**: vì Regular ràng buộc thứ tự.

**Vì sao điều này quan trọng về mặt nghiên cứu:** nó cho phép phát biểu một câu hỏi có trọng lượng —
*"chế độ sound-partial có tồn tại cho họ nào?"* — thay vì một câu hỏi mơ hồ. Giả thuyết H2 (đã
hiệu chỉnh) nói: chế độ sound-partial tồn tại cho conjunctive và monotone, và **thất bại** cho
regular với ô-tô-mát mã hóa được nhóm tự do. Đây là **giả thuyết**, không phải kết quả.

> **Ghi chú lịch sử quan trọng (bản chỉnh sửa B-9).** Trước Phase 16, các họ này *chồng lấn*
> và thiếu chính xác, khiến giả thuyết H1 gần như **vô nghĩa** (vacuous) và H2 không thể đánh giá.
> Bản ở trên là bản đã hiệu chỉnh. Nếu bạn đọc tài liệu cũ trong repo và thấy phát biểu khác,
> hãy tin bản ở đây.

## 2.7. Đơn điệu — tính chất mà chỉ mục dựa vào

**Định nghĩa 2.7 (Đơn điệu).** Với chính sách \(\mathcal{P}\) bất kỳ: nếu \(P \subseteq Q\) thì mọi
đường đi thỏa mãn \(Q\) cũng thỏa mãn \(P\). Tương đương: tập các đường đi thỏa mãn là **đóng
dưới** trong tập nhãn.

**Cách chứng minh bằng tay (rất ngắn).** Giả sử \(\pi \Vdash Q\), tức \(\exists Q_0 \in \mathcal{P}\) với
\(Q_0 \subseteq \Lambda(\pi)\). Vì \(P \subseteq Q\) và \(\mathcal{P}\) chứa \(Q_0\)… hmm, để
chứng minh đúng ta cần \(P \in \mathcal{P}\). Điều này **chỉ đúng** khi \(\mathcal{P}\) đóng dưới
tập con (downward-closed) — đây chính là điều kiện phải được giả định.

> **Cảnh báo chính xác:** Định nghĩa 2.7 như `FINAL_RESEARCH_FRAMEWORK.md` §9.2 viết đúng
> ("the satisfying-path set is downward-closed in the label set"), nhưng khi đọc kỹ, tính đơn điệu
> mà index dựa vào thực ra là: **nếu \(\pi \Vdash Q\) thì \(\pi \Vdash P\) với mọi \(P \in \mathcal{P}\)
> và \(P \subseteq Q\)** — tức điều kiện là *\(Q_0 \in \mathcal{P}\) tồn tại* và \(P \subseteq Q_0\).
> Với họ **Monotone** (đóng dướu hợp), tính đơn điệu theo tập con **không** tự động đúng — hãy
> coi đây là một điểm cần tác giả kiểm tra lại khi viết định nghĩa chính thức. Xem Mục 13.

**Điều này có ý nghĩa gì với cấu trúc dữ liệu?** Nếu một đường đi thỏa mãn với tập nhãn \(L\),
thì nó cũng thỏa mãn với mọi tập nhãn nhỏ hơn. Vậy thì tại sao lưu họ *tất cả* các tập nhãn thỏa
mãn? Vì chỉ cần lưu **các phần tử cực đại** (maximal elements) — xem Mục 5.5.

## 2.8. Vì sao phải lưu *tập nhãn* chứ không lưu *kết luận theo chính sách*

Đây là một điểm thiết kế dễ bỏ sót và có hậu quả bảo mật.

Giả sử chỉ mục lưu kết luận: "theo chính sách \(\mathcal{P}_1\), truy vấn \((s,t)\) là TRUE".
Khi chính sách đổi sang \(\mathcal{P}_2\), kết luận cũ trở nên vô nghĩa — và nếu ta lưu kết luận
sẵn cho một chính sách phổ biến, ta sẽ trả lời sai.

**Giải pháp:** chỉ mục lưu **tập nhãn** của các đường đi, không lưu kết luận. Khi đổi chính sách,
ta **chiếu** (project) lại tóm tắt theo chính sách mới.

Đây là lý do kỹ thuật mà đe dọa **policy drift** (chính sách trôi dạt) được xử lý *bằng thiết kế*
chứ không phải bằng cơ chế đặc biệt. Nhưng nó cũng là lý do điều kiện `FRESH` phải phụ thuộc
chính sách (Mục 7.2).

---

# 3. Ngữ nghĩa ba giá trị và điều kiện soundness

## 3.1. Ba giá trị

Một truy vấn là \(q = (s,t,\mathcal{P})\). Chỉ mục trả một trong ba giá trị:

```text
  true      ⟺  ∃ path s ⇝ t whose label set satisfies P
  false     ⟺  ¬∃ path s ⇝ t whose label set satisfies P        [CERTIFIED]
  unknown   ⟺  neither is established by the index
```

**Điểm cốt lõi:** `false` ở đây **không phải** "tôi không tìm thấy". Nó là **"tôi chứng nhận rằng
không tồn tại"** — một tuyên bố có thể dùng làm cơ sở để hành động (đóng cảnh báo, kết thúc
sự cố). Còn `unknown` là **"tôi không đủ thông tin"** — một tuyên bố *không* có giá trị hành động.

Đây là **đối xứng lỗi** (error asymmetry), và nó là luận điểm giá trị của toàn bộ đề tài:

| | Âm giả (false negative) | Dương giả (false positive) |
|---|---|---|
| **Heuristic monitor** | **Vô hình.** Luồng bị bỏ sót không bao giờ được báo → người vận hành không có lý do nghi ngờ | Thấy được → điều tra được |
| **Certified monitor** | **Không thể xảy ra** (đó là điều kiện soundness) | Thấy được → điều tra được |

Heuristic monitor có âm giả *vô hình*. Certified monitor có `UNKNOWN` — **nhìn thấy được và hành
động được** (fallback sang phân tích đắt). Đó là lập luận mà `FINAL_RESEARCH_FRAMEWORK.md`
§12.6 phát biểu, và nó cũng là lập luận mà khảo sát ACM Computing Surveys 2025 §5.1 lặp lại
ở bối cảnh đồ thị: phần lớn truy vấn trả False, nên chứng nhận mới là thứ *tránh được* việc duyệt.

## 3.2. Điều kiện soundness

**Định nghĩa 3.1 (Điều kiện soundness).** Chỉ mục \(I\) là **sound** (đúng đắn) nếu:

\[
\text{Sound}(I) \;\iff\; \forall q,\; I(q) = \mathsf{false} \;\Longrightarrow\; \neg\exists \text{ path } s \mathrel{\substack{\xrightarrow{\ \lambda\ }\\ \mathcal{P}}} t
\]

Tức là: **với mọi truy vấn \(q\), nếu \(I\) trả `false` thì thực sự không tồn tại đường đi nào
thỏa mãn chính sách.**

Trong từ vựng của tài liệu đọc: đây chính là **không có âm tính giả** (no false negative).

**Tại sao đây là điều kiện khó.** Vì soundness bắt buộc chỉ mục phải chứng minh một **phủ định
toàn cục** (global negative): "không có đường đi nào trong toàn bộ đồ thị thỏa mãn". Một tóm tắt
cục bộ (chỉ nhớ vài đỉnh) không thể làm điều đó — trừ khi nó là một **nội xấp xỉ trên** có cấu
trúc. Đó chính là nội dung của Mục 5.

## 3.3. Cách đọc điều kiện soundness cho người yếu toán

Đừng hoảng. Hãy đọc nó như một câu văn xuôi có vị từ hạn định:

> "**Với mọi** truy vấn \(q\), **nếu** chỉ mục trả `false`, **thì** không tồn tại đường đi thỏa mãn."

Ba vế, theo thứ tự:

1. **Với mọi** truy vấn — điều kiện phải đúng với *tất cả* truy vấn, không phải chỉ vài cái.
2. **Nếu chỉ mục trả `false`** — điều kiện chỉ nói về trường hợp `false`. Nó **không** cấm
   chỉ mục trả `true` khi thực tế là không thỏa mãn (đó là **dương giả** — được phép, chỉ tốn kém
   hơn vì bạn sẽ đi tìm thêm rồi không thấy).
3. **Thì không tồn tại đường đi** — kết luận.

**Hệ quả thực hành:** chỉ mục của bạn được phép trả `unknown` bất cứ lúc nào. `unknown` không
vi phạm soundness. Chỉ `false` mới bị ràng buộc.

**Cách kiểm tra soundness bằng máy (một trong các bài tập ở Mục 12):** với mỗi truy vấn mà chỉ mục
trả `false`, hãy kiểm tra bằng **duyệt tìm kiếm hết mọi đường đi** (brute-force DFS) rằng thật sự
không có đường đi nào thỏa mãn. Đây chính là ý tưởng của **harness kiểm chứng vi sai**
(differential certification harness) — xem Mục 9.5 và tài liệu `09_PHUONG_PHAP_NGHIEN_CRU.md`.

---

# 4. Ba loại chỉ mục: đầy đủ, một phần, âm-đúng-đắn

Đây là phần mà người đọc thiếu kinh nghiệm hay nhầm nhất. Hãy đọc kỹ.

## 4.1. Chỉ mục đầy đủ (complete)

Một chỉ mục là **đầy đủ** (complete) nếu nó **trả lời chính xác mọi truy vấn**: `true` khi và chỉ
khi tồn tại đường đi thỏa mãn; `false` khi và chỉ khi không tồn tại.

Ví dụ điển hình: **bảng bao đóng bắc cầu** (transitive closure). Nếu bạn lưu bảng
\(\text{reach}[s][t] \in \{0,1\}\) cho mọi cặp, bạn có một chỉ mục đầy đủ — và nó **không** có
âm giả lẫn dương giả.

**Cái giá:** không gian \(O(\lvert V\rvert \cdot \lvert E\rvert)\) — bậc hai. DLCR (PVLDB 2022) là
một chỉ mục đầy đủ, động, có ràng buộc nhãn, với không gian cùng cỡ.

**Điểm then chốt:** một chỉ mục đầy đủ **luôn** sound. Nó đã biết hết, nên `false` của nó
chắc chắn đúng. Nhưng nó **không bao giờ** là "một phần" — nó tốn không gian bậc hai, và đó là
lý do ta cần cái khác.

## 4.2. Chỉ mục một phần (partial)

Một chỉ mục là **một phần** (partial) nếu nó **không lưu đủ thông tin** để trả lời chính xác mọi
truy vấn — nó có thể phải nói "tôi không biết".

Điểm mấu chốt: **một chỉ mục một phần không nói được hướng nào của lỗi.** Đây là điều hay bị
bỏ qua. Hai chỉ mục một phần hoàn toàn khác nhau về mặt "an toàn":

- **Chỉ mục một phần hướng âm giả** (false-negative-oriented): khi nó nói "không có đường đi",
  nó **có thể sai**. Ví dụ: **GRAIL** (PVLDB 2010) dùng cây phủ (tree cover); một cặp đỉnh được
  phủ bởi cây khác nhau sẽ không được nhận ra là liên kết. Câu trả lời "không" của nó **không
  chứng minh được gì cả**.
- **Chỉ mục một phần hướng dương giả** (false-positive-oriented): khi nó nói "có đường đi", nó
  **có thể sai**, nhưng khi nó nói "không có đường đi", nó **chắc chắn đúng**. Ví dụ:
  **Landmark Indexing** (SIGMOD 2017) — nó đảo chiều lỗi so với GRAIL, đổi lại mất khả năng
  chứng nhận phủ định.

## 4.3. Chỉ mục âm-đúng-đắn (sound-negative)

Một chỉ mục là **âm-đúng-đắn** (sound-negative) nếu: **mọi** câu trả lời `false` của nó đều đúng.

Đây là điều kiện mà đề tài SARC nhắm tới. Nó **mạnh hơn** yêu cầu của một chỉ mục một phần
thông thường: nó không chỉ nói "tôi không lưu đủ", mà nói "khi tôi *có thể* nói 'không', nó
chắc chắn là 'không'".

**Quan hệ với định nghĩa Mục 3.2:** âm-đúng-đắn **chính là** điều kiện `Sound(I)`. Đây không
phải hai khái niệm khác nhau — đó là hai cách gọi cùng một thứ.

**Quan hệ với "một phần":** âm-đúng-đắn **không** đòi hỏi chỉ mục phải một phần. Một chỉ mục
đầy đủ cũng âm-đúng-đắn (trên thực tế nó trả `false` khi và chỉ khi đúng). Nhưng nếu ta muốn
**vừa** âm-đúng-đắn **vừa** một phần (để tiết kiệm không gian), thì đó mới là kỹ thuật khó.

## 4.4. "Một phần" và "âm-đúng-đắn" là hai trục độc lập

Đây là điểm mà tài liệu nào cũng dễ dạy sai. Hãy vẽ nó ra:

```
                        âm-đúng-đắn (sound-negative)
                        không có                  có
                 ┌────────────────────────┬────────────────────────┐
   một phần     │                        │                        │
   (partial)    │  VÙNG TRỐNG            │  ★ ĐỀ TÀI SARC/APEX ★    │
                 │  (vô dụng cho mục      │  (mục tiêu)            │
                 │   đích của đề tài)     │                        │
                 ├────────────────────────┼────────────────────────┤
   đầy đủ       │  KHÔNG TỒN TẠI          │  DLCR, SEA 2025,        │
   (complete)   │  (vô lý)               │  Chen&Singh, RLC       │
                 │                        │  (tốn không gian)      │
                 └────────────────────────┴────────────────────────┘
```

**Hai trục độc lập nghĩa là gì?**

- Bạn có thể có một chỉ mục **đầy đủ và không âm-đúng-đắn**? Không — đầy đủ thì tự nó đã
  âm-đúng-đắn. (Ô dưới-trái vì lý do này là "vô lý", không phải "chưa biết".)
- Bạn có thể có một chỉ mục **một phần và không âm-đúng-đắn**? Có — rất nhiều: GRAIL, và cả
  **bounded-hop** (giới hạn số bước nhảy). Chúng rẻ và hữu ích, nhưng `false` của chúng không
  chứng minh được gì.

**Bốn ô trong bảng trên đọc ngược lại:**

| Ô | Tình trạng | Ví dụ |
|---|---|---|
| Một phần + không âm-đúng-đắn | **Đã có nhiều** — không phải khoảng trống nghiên cứu | GRAIL (2010), bounded-hop |
| Đầy đủ + âm-đúng-đắn | **Đã có** — nhưng tốn không gian bậc hai | DLCR (2022), SEA 2025, Chen & Singh (2021), RLC (2023) |
| Một phần + âm-đúng-đắn | **★ ĐÂY LÀ KHOẢNG TRỐNG ★** | **mục tiêu của SARC/APEX** |
| Đầy đủ + không âm-đúng-đắn | **vô lý** | — |

**Kết luận chiến lược:** khoảng trống nghiên cứu của đề tài **không** nằm ở ô "một phần" (đã có
nhiều) và cũng không nằm ở ô "âm-đúng-đắn" (đã có, dưới dạng đầy đủ). Nó nằm ở **giao** của hai
trục, cộng thêm hai điều kiện nữa từ `RECOMMENDED_DIRECTION.md` §2: **động** (dynamic) và
**có ràng buộc nhãn** (label-constrained).

**Vì sao phải nói rõ điều này trong bài báo:** `RECOMMENDED_DIRECTION.md` §2 liệt kê ba câu
phải **xoá hoặc viết lại** trong bản thảo hiện tại:

| Câu cũ | Vì sao sai | Viết lại |
|---|---|---|
| "first dynamic label-constrained reachability index" | Sai — DLCR 2022 | "the first **partial** one" |
| "first index with sound absence certificates" | Sai — họ BFL (plain, static) | "the first with certified negatives **for dynamic, label-constrained** reachability" |
| "guarantees the absence of any policy-violating flow" | Chưa chứng minh; mâu thuẫn với F-01..F-03 | "is **designed to** certify the absence …, **subject to** the soundness theorem of §X and the **empirical verification** of §Y" |

## 4.5. Ma trận bốn tổ hợp

| | Âm giả (false negative) | Dương giả (false positive) | Đầy đủ | Ba giá trị |
|---|:---:|:---:|:---:|:---:|
| **GRAIL (PVLDB 2010)** | ✓ | | | |
| **Landmark (SIGMOD 2017)** | | ✓ | | |
| **DLCR (PVLDB 2022)** | | | ✓ | |
| **SEA 2025 (Bulteau et al.)** | | | ✓ | |
| **Chen & Singh (TODS 2021)** | | | ✓ | |
| **Zhang et al., RLC (ICDE 2023)** | | | ✓ | |
| **IFCA (ICDE 2023)** | | | ✓ | |
| **TTP (Byrd, 2026)** | | | ✓ | |
| **Bounded-hop** | ✓ | | | |
| **APEX (đề xuất)** | **không** | có | | ✓ |

Lưu ý về dòng **RLC (ICDE 2023)**: đây là bài của Zhang, Bonifati, Kapp, Haprian, Lozi —
*không phải* bài của Pang–Zou–Liu. Trong tài liệu nội bộ của dự án có sự nhầm lẫn lịch sử
giữa hai bài ICDE 2023; xem `DECISIVE_PAPERS_REPORT.md` §4.2 (mục E2, E3). Hãy dùng đúng tên.

---

# 5. Nguyên tắc thiết kế: nội xấp xỉ trên bằng antichain

## 5.1. Vấn đề cốt lõi

Đây là phần lý thuyết trung tâm. Hãy đọc chậm.

**Bài toán (trực giác).** Bạn có một đồ thị nguồn gốc dữ liệu đang lớn dần. Người vận hành hỏi
liên tục: *"có luồng thỏa chính sách nào từ bước \(s\) tới bước \(t\) không?"*. Bạn muốn trả lời
**nhanh** và muốn câu trả lời "không" **là chắc chắn**.

Nếu bạn lưu đủ thông tin để trả lời chính xác, bạn phải lưu bảng bao đóng bắc cầu → \(O(\lvert V\rvert\lvert E\rvert)\).
Quá lớn cho đồ thị thực tế.

**Vậy làm sao?** Đây là ý tưởng trung tâm:

> **Nếu tóm tắt của bạn là một SIÊU TẬP (superset) của tập các tập nhãn thực sự thỏa mãn, thì việc
> "đích \(t\) không nằm trong tóm tắt" trở thành một BẰNG CHỨNG rằng không có đường đi thỏa mãn.**

Hãy đọc lại câu đó ba lần. Nó là toàn bộ ý tưởng.

**Vì sao?** Vì nếu tóm tắt chứa **mọi** tập nhãn thỏa mãn (và thêm nữa), mà đích \(t\) **không**
xuất hiện trong bất kỳ tập nhãn thỏa mãn nào, thì chắc chắn không có đường đi thỏa mãn nào tới
\(t\). Tóm tắt không cần chứa *đúng* những gì thật — chỉ cần chứa **nhiều hơn**.

**Đánh đổi:** giữ siêu tập dễ hơn giữ tập chính xác, nhưng tốn nhiều không gian hơn. Đó là
đánh đổi không gian–độ chính xác (space–precision trade-off), và nó là nguồn gốc của bài toán
đặc trưng không gian T2.

## 5.2. Cơ chế 1: vật chất hoá tập khả đạt chính xác

Cơ chế đầu tiên để có một chỉ mục âm-đúng-đắn: lưu **đúng** tập khả đạt (reachable set) của
mỗi đỉnh, cùng với tập nhãn thỏa mãn tương ứng.

- **Ví dụ:** DLCR (PVLDB 2022), và mọi hướng "đầy đủ".
- **Chi phí:** \(O(\lvert V\rvert \cdot \lvert E\rvert)\) — bậc hai.
- **Đánh giá:** âm-đúng-đắn ✓, một phần ✗. Không đủ cho đề tài.

## 5.3. Cơ chế 2: nội xấp xỉ trên có cấu trúc antichain/lattice

Cơ chế thứ hai: thay vì lưu tập khả đạt chính xác, lưu một **nội xấp xỉ trên** (sound
over-approximation) có cấu trúc.

**Định nghĩa 5.1 (Antichain — họ tối thiểu).** Một họ \(\mathcal{A} \subseteq 2^{\mathcal{L}}\) là
một **antichain** nếu không có hai phần tử nào của nó so sánh được theo \(\subseteq\); tức là:

\[
\forall A, B \in \mathcal{A},\ A \neq B \Rightarrow A \not\subseteq B \text{ và } B \not\subseteq A
\]

**Định nghĩa 5.2 (Phần tử cực đại).** Với một họ \(\mathcal{F} \subseteq 2^{\mathcal{L}}\), ký hiệu:

\[
\mathcal{F}^{\max} = \{ B \in \mathcal{F} : \nexists A \in \mathcal{F},\ A \subsetneq B \}
\]

**Ví dụ 5.2.** Cho \(\mathcal{L} = \{a,b,c\}\) và \(\mathcal{F} = \{\{a\}, \{a,b\}, \{c\}\}\).
- \(\{a\} \subsetneq \{a,b\}\) → \(\{a\}\) không cực đại.
- \(\{c\}\) không nằm trong tập nào khác → cực đại.
- \(\{a,b\}\) cực đại.
Vậy \(\mathcal{F}^{\max} = \{\{a,b\}, \{c\}\}\).

**Định nghĩa 5.3 (Chuẩn hóa antichain).** `antichain_normalise(F) := F^{\max}`.

**Vì sao bỏ các phần tử không cực đại là an toàn?** Vì nếu một tập nhãn \(A\) thỏa mãn chính sách
thì tập nhãn \(B \supseteq A\) cũng thỏa mãn (theo tính đơn điệu, Mục 2.7). Vậy giữ \(B\) thay
cho \(A\) **không mất** khả năng nhận ra sự thỏa mãn. Và giữ \(B\) cũng giữ tính chất "siêu tập".

**Định nghĩa 5.4 (Phép hợp lattice).** Trên \(2^{\mathcal{L}}\) với thứ tự bao hàm tập hợp, phép hợp
là phép join của một lưới (lattice) hữu hạn:

\[
A \sqcup B = A \cup B
\]

Còn trên tập các antichain, phép join là:

\[
\mathcal{A} \sqcup \mathcal{B} = \text{antichain\_normalise}\bigl(\mathcal{A} \cup \mathcal{B}\bigr)
\]

**Điểm quan trọng:** join trên antichain là **giao hoán** và **kết hợp**. Nghĩa là thứ tự xử lý
các cha của một đỉnh **không ảnh hưởng** kết quả. Đây chính là **bổ đề P3** ở Mục 8 — và nó
là điều kiện tiên quyết để một lỗi kiểu "non-determinism bug" không thể xảy ra.

## 5.4. Bản chỉnh sửa B-4: nguyên tắc này *không* giải quyết câu hỏi nghiên cứu

**Đây là điểm dễ dẫn tới trọng sai nhất trong toàn bộ đề tài. Hãy đọc kỹ.**

`FINAL_RESEARCH_FRAMEWORK.md` §9.4 ghi rõ (đây là văn bản đã hiệu chỉnh):

> Nguyên tắc nội xấp xỉ trên xác lập rằng **chứng nhận phủ định là khả thi về nguyên tắc**. Nó
> **không** xác lập rằng một chỉ mục **một phần** (dưới bậc hai) **âm-đúng-đắn** tồn tại. Phần
> "thổi phồng" giữa tập khả đạt thật và bất kỳ biểu diễn siêu tập nào có thể **bản thân nó**
> siêu bậc hai — và đo lường mức thổi phồng đó chính là câu hỏi còn mở (GAP-02, GAP-08) và
> chính là giả thuyết H1/H3.

**Nói cách khác:**

> "Tôi có thể chứng nhận phủ định" ✓ (đã biết, kỹ thuật chuẩn)
> "Tôi có thể chứng nhận phủ định **với không gian dưới bậc hai**" ✗ (**đây là câu hỏi nghiên cứu**)

Nếu bạn viết bài báo mà gộp hai điều này lại, reviewer sẽ bắt được ngay, và bạn sẽ mất toàn bộ
uy tín. Đây là lý do tài liệu này nhấn mạnh nó.

**Hệ quả thực hày:** đừng viết "bằng nguyên tắc nội xấp xỉ trên, ta có thể xây dựng chỉ mục một
phần âm-đúng-đắn". Hãy viết: "nguyên tắc nội xấp xỉ trên cho phép chứng nhận phủ định **về nguyên
tắc**; sự tồn tại của một biểu diễn **đồng thời** một phần và âm-đúng-đắn là nội dung của
H1/RQ5 và là điều chúng ta sẽ kiểm chứng bằng **đo đạc** trước khi định lý hoá."

## 5.5. `antichain_normalise` giữ được tính chất "siêu tập"

**Bổ đề 5.1 (tính chất siêu tập — superset preservation).** *([GIẢ THUYẾT — cần tác giả chứng minh;
xem P2 ở Mục 8])* Nếu \(\mathcal{F} \subseteq 2^{\mathcal{L}}\) và \(\mathcal{F}^{\max} \subseteq \mathcal{F}\)
thì:

\[
\forall A \in \mathcal{F},\ \exists B \in \mathcal{F}^{\max} \text{ sao cho } A \subseteq B
\]

**Vì sao đúng (lập luận, chưa phải bằng chứng chính thức):** với \(A \in \mathcal{F}\), tập các
phần tử của \(\mathcal{F}\) chứa \(A\) là hữu hạn và không rỗng, nên có một phần tử cực đại \(B\)
trong đó; \(B \in \mathcal{F}^{\max}\) và \(A \subseteq B\). ∎

**Hệ quả:** `antichain_normalise` **không** làm mất thông tin thỏa mãn. Nó chỉ làm tóm tắt
**nhỏ hơn** mà vẫn **siêu tập** của tập thỏa mãn. Đây là nơi **chi phí không gian** của chỉ mục
nằm: kích thước antichain.

---

# 6. Thuật toán đề xuất: giả thuật từng dòng

**Trạng thái:** đây là **giả thuật tổng quát (sketch), không phải đặc tả (specification)**. Nó
được trích từ `FINAL_RESEARCH_FRAMEWORK.md` §11, với các sửa đổi B-1 và B-2 đã được đánh dấu.
`ALGORITHM_REVIEW.md` §2.1 xếp hạng cấu trúc antichain là **A-CORRECT** (lựa chọn đúng) nhưng các
tính chất của nó là **A-UNPROVED** (chưa có lập luận).

```text
INDEX_INSERT(G, v):
    # v is a new node; all its parents already exist (topological order)
    S[v] ← ∅
    for each (u, λ) ∈ parents(v):
        S[v] ← S[v] ⊔ contribute(S[u], λ)      # lattice join, monotone
    S[v] ← antichain_normalise(S[v])            # keep only maximal elements
    # note: antichain_normalise is what makes the summary a SUPERSET
    # LEMMA P3: the join is associative and commutative → the result is
    #           independent of the order in which parents are processed.
    #           (the harness must test this: parent-order permutation test)

QUERY(G, s, t, P):
    cand ← project(S[s], P)                    # B-1: must be specified,
                                                #   with its space and time
    if ∃ σ ∈ cand with t ∈ members(σ):         # B-1: "members" must be
        return TRUE                            #   specified — NOT a traversal
    if FRESH(s, P):                            # B-1: DEFINED OBJECT — see below
        return FALSE                            #   CERTIFIED: soundness
    return UNKNOWN
```

Bây giờ hãy đọc từng dòng bằng tiếng Việt.

## 6.1. INDEX_INSERT — dòng nào dòng nào

**Dòng `S[v] ← ∅`.** Bắt đầu với tóm tắt rỗng. Đỉnh \(v\) chưa có tóm tắt nào.

**Dòng `for each (u, λ) ∈ parents(v)`.** Lặp qua tất cả cha của \(v\). Theo Tính chất 2
(Mục 1.4), mọi cha đã tồn tại, nên \(S[u]\) đã có sẵn. Với mỗi cha, ta có nhãn \(\lambda\) của
cạnh \((u,v)\).

**Dòng `S[v] ← S[v] ⊔ contribute(S[u], λ)`.** Đây là dòng **quan trọng nhất** của phần chèn.
Ý nghĩa: *"đóng góp của \(u\) qua cạnh nhãn \(\lambda\)"*. Hàm `contribute` biến tóm tắt của
\(u\) thành những gì \(u\) đóng góp cho \(v\) khi đi qua cạnh nhãn \(\lambda\).

Cụ thể, nếu \(S[u]\) chứa tập nhãn \(L\), thì đường đi \(u \xrightarrow{\lambda} v \to \cdots\)
mang tập nhãn \(L \cup \{\lambda\}\). Vậy:

\[
\text{contribute}(S[u], \lambda) = \text{antichain\_normalise}\bigl(\{L \cup \{\lambda\} : L \in S[u]\}\bigr)
\]

**Điều kiện cần chứng minh:** `contribute` phải **đơn điệu** — nếu \(S \subseteq S'\) thì
\(\text{contribute}(S,\lambda) \subseteq \text{contribute}(S',\lambda)\). Đây là **bổ đề P1**.

**Vì sao đơn điệu lại quan trọng?** Vì nó bảo đảm rằng "tóm tắt càng lớn thì không bao giờ
khiến ta bỏ sót một đường đi" — tức tính chất siêu tập được bảo toàn qua mỗi bước.

**Dòng `S[v] ← antichain_normalise(S[v])`.** Bỏ các phần tử không cực đại. Nhớ lại Mục 5.5:
điều này giữ được tính chất siêu tập và giảm kích thước. **Chi phí không gian của chỉ mục nằm
ở kích thước antichain sau bước này** — và đó chính là biến đo được quan trọng nhất của đề tài
(RQ5 / A3).

**Ghi chú P3.** Bổ đề P3 nói phép join kết hợp và giao hoán, nên thứ tự duyệt các cha không
ảnh hưởng kết quả. Đây không phải chi tiết nhỏ: nếu sai, hai lần chèn cùng một đồ thị với
thứ tự cha khác nhau sẽ cho hai tóm tắt khác nhau — một **lỗi non-determinism** mà
harness kiểm chứng vi sai sẽ bắt được ngay lập tức. Vì vậy harness **phải** có một bài test
hoán vị thứ tự cha (parent-order permutation test).

## 6.2. QUERY — dòng nào dòng nào

**Dòng `cand ← project(S[s], P)`.** **Chiếu** tóm tắt của \(s\) theo chính sách \(P\). Tức là:
trong các tập nhãn mà \(s\) có thể mang, giữ lại những cái **thỏa mãn** \(P\).

Đây là một trong hai đối tượng mà `ALGORITHM_REVIEW.md` §2.2 xếp hạng **A-UNDEFINED** — chưa
được đặc tả. Cần xác định chính xác:
- `project` trả về cái gì? (một antichain? một tập các cặp (tập nhãn, tập đỉnh)?)
- `project` tốn bao nhiêu thời gian và không gian?
- Có cần duyệt toàn bộ \(S[s]\) không?

**Dòng `if ∃ σ ∈ cand with t ∈ members(σ)`.** Kiểm tra: có tập nhãn nào trong `cand` mà đỉnh
\(t\) là một "thành viên" của nó không?

**`members(σ)` là gì?** Đây là điểm then chốt và cũng là chỗ hay bị hiểu sai. Nếu
\(\sigma\) là một tập nhãn, thì `members(σ)` phải là **tập các đỉnh mà \(s\) có thể đi tới bằng một
đường đi mang tập nhãn \(\sigma\)**. Nói cách khác, mỗi phần tử của antichain được ghép với một
*tập đỉnh đích*.

Điểm mấu chốt: `members(σ)` phải được tính **mà không duyệt đồ thị**. Đó là lý do thiết kế
phải chọn "vùng không dương giả" (false-positive-free region) mà `ALGORITHM_REVIEW.md` §2.2
nhắc tới — vùng mà tóm tắt ghi trực tiếp các đỉnh đích, không cần duyệt.

> **Ghi chú tự phê bình:** `ALGORITHM_REVIEW.md` §2.2 cảnh báo rằng nếu `members(σ)` được hiểu
> là "duyệt đồ thị để tìm đỉnh đích", thì toàn bộ mục đích của dự án sập. Đây là một điểm bạn
> **phải** giải quyết bằng văn bản trước khi viết bài báo. Xem Mục 13.

**Dòng `return TRUE`.** Trả TRUE. Lưu ý: **TRUE không phải lời hứa soundness.** Điều kiện
soundness chỉ ràng buộc `FALSE`. Nếu chỉ mục nói TRUE mà thực tế không có đường đi, đó là dương
giả — được phép, chỉ tốn kém thôi.

**Dòng `if FRESH(s, P)`.** **Đây là dòng quan trọng nhất của toàn bộ thuật toán.** Nếu
điều kiện này đúng, ta có thể chứng nhận phủ định. Mục 7 dành riêng cho nó.

**Dòng `return FALSE`.** Trả FALSE — **có chứng nhận** (certified). Chỉ an toàn khi `FRESH` đúng.

**Dòng `return UNKNOWN`.** Trả UNKNOWN. **Đây không phải lỗi — đây là hành vi được thiết kế.**
Nếu chỉ mục phải luôn trả TRUE/FALSE, nó trở thành chỉ mục đầy đủ và mất hết ý nghĩa.

## 6.3. Vì sao TRUE không cần thăm dò

Một nhận xét có giá trị cho phần hiệu năng: nhánh TRUE **không** cần thăm dò đồ thị, vì
tóm tắt đã lưu sẵn tập đỉnh đích cho từng tập nhãn. Ngược lại, nhánh FALSE *có thể* cần
kiểm tra điều kiện `FRESH` — và nếu `FRESH` phải quét nhật ký chèn (insertion log), thì nhánh
FALSE **không rẻ**.

**Hệ quả cho chỉ số CAR:** nếu `FRESH` đắt, thì việc "chứng nhận phủ định" tốn kém gần bằng
việc duyệt — và lợi thế của toàn bộ cách tiếp cận sẽ biến mất. Đây là lý do `FRESH` phải là
đối tượng có **chi phí được tuyên bố**.

## 6.4. Vì sao UNKNOWN là kết quả *có giá trị*, không phải thất bại

Hãy nói rõ điều này vì nó là điểm dễ bị hiểu sai nhất khi trình bày với reviewer bảo mật.

`UNKNOWN` là **kết quả hợp lệ** của một hệ thống giám sát *có* bảo đảm. Nó nói: *"tôi không đủ
thông tin để khẳng định, và tôi sẽ không đoán — hãy chạy phân tích đắt hơn."*

So sánh với một monitor heuristic đang nói "không" một cách sai — người vận hành **không có
lý do** để nghi ngờ, họ sẽ đóng cảnh báo. `UNKNOWN` **là** lý do để nghi ngờ.

Đây chính là lập luận ở `FINAL_RESEARCH_FRAMEWORK.md` §12.6 và nó phải xuất hiện trong phần
"đóng góp" của bài báo. Tài liệu `09_PHUONG_PHAP_NGHIEN_CRU.md` sẽ nói rõ hơn về cách **đo**
được đối xứng lỗi này (chỉ số tỉ lệ chứng nhận vắng mặt, CAR).

---

# 7. Đối tượng trung tâm còn để ngỏ: điều kiện FRESH(s,P)

## 7.1. Ba đòi hỏi của B-1

`FINAL_RESEARCH_FRAMEWORK.md` §11 (bản hiệu chỉnh B-1) định nghĩa ba yêu cầu cho `FRESH`:

**Đòi hỏi 1 — Phụ thuộc chính sách (policy-relative).**
`FRESH(s,P)` phải là hàm của \((s, P, \text{insertion log})\), **không** chỉ của đồ thị.
Lý do: một đỉnh \(w\) chèn sau khi \(S[s]\) được tính có thể tạo ra đường đi thỏa mãn **mới**,
mà không tạo ra cặp khả đạt mới. Vậy nên "tươi" (fresh) không phải là thuộc tính của đồ thị.

**Đòi hỏi 2 — Đúng đắn (sound).**
\[
\text{FRESH}(s,P) \Longrightarrow \text{không có đường đi thỏa mãn } \mathcal{P} \text{ nào từ } s \text{ tới } t
\text{ được tạo ra sau khi } S[s] \text{ được tính}
\]

**Đòi hỏi 3 — Kiểm tra được với chi phí đã tuyên bố.**
Nếu điều kiện cần quét nhật ký chèn, thì nhánh `FALSE` không rẻ, và **ý nghĩa của chỉ số CAR
thay đổi**.

> **Đây là "đối tượng chưa được định nghĩa lớn nhất trong thiết kế"** — theo
> `FINAL_RESEARCH_FRAMEWORK.md` §9.4, và là **điểm dừng chặn (blocking correction) B-2**:
> phải chọn một trong ba cách giải quyết ở Mục 7.3 **trước khi** bắt đầu viết mã.

## 7.2. Vì sao FRESH phải phụ thuộc chính sách

Hãy làm ví dụ cụ thể để bạn thấy rõ.

Giả sử \(S[s]\) được tính ở thời điểm \(\tau(s)\). Sau đó chèn đỉnh \(w\) với cạnh
\(w \xrightarrow{\texttt{untrusted}} t\).

- **Chính sách \(\mathcal{P}_1\)** *loại trừ* các luồng chứa `untrusted`: cạnh đó **không** tạo ra
  đường đi thỏa mãn. Vậy \(w\) **không** ảnh hưởng đến câu trả lời cho \(\mathcal{P}_1\).
- **Chính sách \(\mathcal{P}_2\)** *yêu cầu* `untrusted`: cạnh đó **có thể** tạo ra đường đi
  thỏa mãn. Vậy \(w\) **có** ảnh hưởng.

Nếu `FRESH` không phụ thuộc chính sách, thì nó phải là "đúng" cho mọi chính sách (tức rất
bảo thủ, thường sai ⇒ nhiều `UNKNOWN`), hoặc "đúng" cho chính sách cụ thể (tức phải tính
theo chính sách ⇒ có thể đắt). **Không có lựa chọn miễn phí nào.** Đây là lý do điều kiện này
là trung tâm.

## 7.3. Ba cách giải quyết mâu thuẫn bất biến-append-only

**Bối cảnh (B-2):** nếu \(S[s]\) bị đóng băng ở kỷ nguyên \(\tau(s)\), một đỉnh \(w\) chèn sau đó
có thể tạo ra đường đi thỏa mãn \(s \leadsto w \leadsto t\) mà \(S[s]\) không biết. Lúc đó,
một kết luận `FALSE` từ \(S[s]\) là **không sound**.

| Cách | Cơ chế | Chi phí | Ghi chú |
|---|---|---|---|
| **(a)** | **Tóm tắt có phiên bản** (versioned summaries) — giữ \(S[s]\) cộng một **đuôi kỷ nguyên** (epoch tail) gồm các lần chèn kể từ \(\tau(s)\); `FRESH` kiểm tra đuôi này theo chính sách | Bộ nhớ cho các đuôi | **Đáng khả năng nhất**; làm `FRESH` \(O(\lvert\text{tail}\rvert)\) |
| **(b)** | **Kiểm chứng lười** (lazy re-validation) — đánh dấu tóm tắt là *bẩn* (dirty) và tính lại khi cần | Chi phí cập nhật trở thành phụ thuộc chính sách | Cần lập luận khấu hao trên *chuỗi truy vấn* |
| **(c)** | **Làm yếu bảo đảm** (weaken the guarantee) — `FALSE` nghĩa là "không có đường đi thỏa mãn *tại thời điểm* \(\tau(s)\)" | — | **Phá hủy tuyên bố bảo mật. Không chấp nhận được.** |

## 7.4. Vì sao (c) không chấp nhận được với một monitor lúc chạy

Hãy nghĩ kỹ về điều này, vì nó là điểm phân biệt giữa một bài báo hợp lệ và một bài báo vô nghĩa.

Cách (c) nói: chứng nhận của bạn chỉ có hiệu lực **tại thời điểm nó được tính**. Với một monitor
lúc chạy (runtime monitor), điều đó có nghĩa:

- Agent tiếp tục chạy. Một luồng vi phạm xảy ra **sau** thời điểm đó sẽ **không** bị phát hiện
  bởi chứng nhận cũ.
- Nhưng người vận hành **không biết** chứng nhận đó đã cũ — họ chỉ thấy "FALSE, có chứng nhận,
  đóng cảnh báo".
- Kết quả: chứng nhận **vô dụng về mặt vận hành** trong kịch bản mà nó sinh ra.

Nói cách khác: (c) biến "chứng nhận" thành **"lịch sử"**. Một lịch sử không thể dùng để ra quyết
định về hiện tại.

**Vì sao điều này là "không chấp nhận được" chứ không phải "kém hấp dẫn":** `FINAL_RESEARCH_FRAMEWORK.md`
§12.1 nói rõ rằng bảo đảm là **tương đối theo đồ thị** (graph-relative) và tách nó thành hai
thuộc tính:

| # | Thuộc tính | Loại | Nơi xác lập |
|---|---|---|---|
| **S-1** | Tính đúng đắn của chỉ mục — câu trả lời `FALSE` đúng w.r.t. \(G_t\) và \(\mathcal{P}\) | **lý thuyết** | Định lý T1 |
| **S-2** | Độ trung thực của mô hình (model fidelity) — \(G_t\) phản ánh đúng phụ thuộc thật | **thực nghiệm** | Phần đánh giá (§18) |

Nếu dùng (c), thì S-1 vẫn đúng *theo đồ thị* — nhưng nó **không còn** là một bảo đảm cho hệ
thống đang chạy. Và đó chính xác là điều mà tuyên bố bảo mật cần. **Gộp S-1 và S-2 là lỗi
kinh điển của các bài báo IFC** — `FINAL_RESEARCH_FRAMEWORK.md` §12.1 nói thẳng điều này.

**Do đó: cách (a) hoặc (b) là bắt buộc. Đây là quyết định mà tác giả phải đưa ra, không phải
quyết định mà AI được phép tự quyết.**

---

# 8. Năm bổ đề P1–P5 phải có trước mọi định lý

`ALGORITHM_REVIEW.md` §2.1 liệt kê đúng năm thuộc tính mà thiết kế đòi hỏi mà giả thuật hiện
tại **chưa** xác lập. Đây là danh sách việc thực tế của bạn ở Phase P3.

| # | Thuộc tính cần chứng minh | Vì sao cần | Nguồn |
|---|---|---|---|
| **P1** | `contribute(S[u], λ)` **đơn điệu**: \(S \subseteq S' \Rightarrow \text{contribute}(S,\lambda) \subseteq \text{contribute}(S',\lambda)\) | Đảm bảo tích lũy giữ tính chất siêu tập | `ALGORITHM_REVIEW.md` §2.1 |
| **P2** | `antichain_normalise` giữ được tính chất **siêu tập** | Toàn bộ lập luận soundness | `ALGORITHM_REVIEW.md` §2.1 |
| **P3** | Phép join **kết hợp và giao hoán** | Không phụ thuộc thứ tự cha — chống lỗi non-determinism | `ALGORITHM_REVIEW.md` §2.1 |
| **P4** | Tóm tắt **bất biến** sau khi chèn mà vẫn sound | Kỷ luật append-only (điểm mạnh của SEA 2025) | `ALGORITHM_REVIEW.md` §2.1 |
| **P5** | Điều kiện "đóng dưới kỷ nguyên cập nhật" **kiểm tra được** với chi phí đã tuyên bố, và **phụ thuộc chính sách** | Điều kiện `FALSE` — chi phí và tính đúng của nó | `ALGORITHM_REVIEW.md` §2.1 |

**Nguyên tắc mà `ALGORITHM_REVIEW.md` §8 mục 4 nêu rõ:** *"Prove P1–P5 as lemmas before writing
any theorem statement."*

**Tại sao thứ tự này quan trọng.** Một định lý soundness (T1) dựa trên P1–P5 sẽ là một chuỗi
lập luận: **P1 ∧ P2 ∧ P3 ∧ P4 ∧ P5 ⟹ T1**. Nếu bạn viết T1 trước rồi tìm bổ đề sau, bạn sẽ
thấy một bổ đề "buộc phải đúng" mà mình không có cách nào chứng minh — đó là dấu hiệu sớm
của một thiết kế hỏng.

**Mẹo thực hành:** hãy viết từng bổ đề theo khuôn:

```text
BỔ ĐỀ Pk (tên).
[Phát biểu chính xác, dùng ký hiệu của §1.2.]

Chứng minh.
  [Các bước. Mỗi bước phải trích dẫn một định nghĩa hoặc một bổ đề đã chứng minh.]

∎
```

Và **kiểm tra chéo bằng máy**: mỗi bổ đề nên có một bài test tương ứng trong harness. P3 →
parent-order permutation test. P2 → "mọi tập nhãn thỏa mãn thật đều bị bao phủ bởi một phần tử
của antichain". P1 → kiểm tra đơn điệu trên các cặp tóm tắt ngẫu nhiên.

---

# 9. Ba lỗi prototype đã biết: F-01, F-02, F-03

**Trạng thái:** `INDEPENDENT_RESEARCH_AUDIT/03_COUNTEREXAMPLES.md` ghi CE-1, CE-2, CE-3 là
**✔ CONFIRMED** — "đã truy vết bằng tay qua giả thuật đặc tả", nhưng **chưa được chạy máy**
(vì máy phát triển không được phép thực thi). Các ví dụ dưới đây là **bản dựng lại của tôi**,
độc lập với các bản gốc, để bạn có thể tự kiểm chứng. Chúng được ghi rõ là minh họa.

> ⚠️ **Ghi chú về tính chất:** ba ví dụ dưới đây là **ví dụ minh họa do tác giả dựng, chưa phải
> phản chứng đã kiểm chứng**. Chúng phản ánh cơ chế lỗi đã được tài liệu nội bộ ghi nhận, và
> mục đích của chúng ở đây là **dạy bạn cách nhận ra loại lỗi này**, không phải thay thế
> harness kiểm chứng vi sai.

## 9.1. F-01 — Biên cũ (stale frontier)

**Triệu chứng.** Chỉ mục có một "biên" (frontier) — tập đỉnh đã biết là đạt được — được **mở rộng
chỉ khi nó rỗng**. Nếu biên đã có phần tử nhưng đã lỗi thời (vì có cạnh mới chèn vào), nó
**không** được mở rộng. Kết quả: một `FALSE` được trả về dựa trên biên cũ, trong khi thực tế
đã có đường đi.

**Ví dụ minh họa do tác giả dựng, chưa phải phản chứng đã kiểm chứng.**

Cho bảng chữ cái nhãn \(\mathcal{L} = \{a\}\), chính sách \(\mathcal{P} = \{\{a\}\}\).

```
      a                 a
  r -------> z      r -------> t
```

Trạng thái ban đầu: chỉ có cạnh \(r \xrightarrow{a} z\). Truy vấn \(q = (r, t, \mathcal{P})\):

- Sự thật: \(t\) **không** khả đạt từ \(r\) (không có đường đi nào tới \(t\)).
- Chỉ mục: biên của \(r\) là \(\{z\}\), không rỗng; \(t \notin \{z\}\) ⇒ trả **`FALSE`**.
- **Kết luận: đúng.** ✓

Bây giờ chèn cạnh thứ hai \(r \xrightarrow{a} t\) — **giữa hai lần truy vấn**:

- Sự thật: giờ có đường đi \(r \xrightarrow{a} t\), tập nhãn \(\{a\} \subseteq \{a\}\), nên
  \(t\) **không** còn bị "vắng mặt".
- Chỉ mục: biên của \(r\) **vẫn là** \(\{z\}\) — nó đã có phần tử nên điều kiện "mở rộng khi
  rỗng" **không kích hoạt**. \(t \notin \{z\}\) ⇒ trả **`FALSE`**.
- **Kết luận: SAI.** ✘ Đây là **âm tính giả** (false negative): chứng nhận vắng mặt một luồng
  đang tồn tại.

**Bài học.** Cơ chế "vô hiệu hoá bằng cờ bẩn" (invalidation flag) đã được viết trong mã
(`dirty[c].push(c)`) nhưng **không bao giờ được đọc** trên đường truy vấn. Một cấu trúc dữ liệu
được ghi nhưng không bao giờ đọc hoặc là **mã chết**, hoặc là **một nhánh còn thiếu**. Trong
workspace này, nó là nhánh còn thiếu. Đây là một **lớp lỗi** đáng gọi tên trong bài báo:
*"cơ chế vô hiệu hoá tồn tại nhưng không được nối vào cơ chế dùng dữ liệu đã lưu"*.

## 9.2. F-02 — Gộp lớp dưới xấp xỉ (class-merging under-approximation)

**Triệu chứng.** Để tiết kiệm không gian, thuật toán gộp các đỉnh có hành vi tương đương vào
một "lớp" (class), dùng **một đại diện** (representative) và chia sẻ biên của đại diện đó cho
mọi thành viên.

**Lập luận được nêu trong đặc tả gốc** (`PROPOSED_ALGORITHM.md` §4, bất biến I4) là:

> *"nếu hai nguồn bị gộp nhầm vào một lớp, biên của lớp đó **lớn hơn** biên thật của một
> thành viên nào đó ⇒ ta có thể **không chứng nhận được** … nhưng ta **không bao giờ chứng
> nhận sai** — vì biên lớn chỉ loại trừ **ít hơn** đích ra khỏi tập 'vắng mặt được chứng nhận'.
> **Tính đúng đắn được bảo toàn.**"*

**Lập luận này sai.** Vì biên chia sẻ được tính bằng cách mở rộng **từ đại diện**, nó bằng đúng
biên của đại diện — **không phải** hợp của các biên thành viên. Nên nó có thể là
**nội xấp xỉ dưới** (under-approximation) so với biên thật của một thành viên. Lập luận
"một chiều" bị **đảo ngược**.

**Ví dụ minh họa do tác giả dựng, chưa phải phản chứng đã kiểm chứng.**

Cho \(\mathcal{L} = \{a,b\}\), chính sách \(\mathcal{P} = \{\{a\}\}\) (chỉ quan tâm tới cạnh nhãn \(a\)).

```
      a                 b                 a
  s -------> t      r -------> z     r -------> z2
```

Nhánh đầu tiên: \(s\) đi tới \(t\) bằng cạnh nhãn \(a\) ⇒ \(t\) **khả đạt** từ \(s\) theo chính sách.
Nhánh sau: đại diện \(r\) có cạnh \(b\) tới \(z\) (**không** thuộc chính sách, bị bỏ qua) và
cạnh \(a\) tới \(z_2\) (thuộc chính sách).

- Biên dùng chung (mở rộng từ đại diện \(r\)): \(\{z_2\}\) — **không rỗng**.
- Truy vấn \(q = (s, t, \mathcal{P})\): \(t \notin \{z_2\}\) ⇒ trả **`FALSE`**.
- **Sự thật:** đường đi \(s \xrightarrow{a} t\) **tồn tại** và thỏa mãn chính sách.
- **Kết luận: SAI.** ✘ Âm tính giả.

**Bài học.** Câu này trong bài báo rất đáng giữ: *"việc gộp lớp chỉ an toàn nếu biên chia sẻ là
**hợp** (union) của các biên thành viên; nếu nó là biên của một đại diện, tính đúng đắn không
được bảo toàn."* Đây cũng là một ví dụ đẹp về việc **lập luận trực giác có thể sai** — đó là lý do
tại sao bạn cần harness, không chỉ cần suy nghĩ kỹ.

## 9.3. F-03 — Bao đóng cũ (stale closure)

**Triệu chứng.** Có một "đường tắt" (fast path): nếu tập nhãn khả đạt (label closure) của \(s\),
gọi là \(U[s]\), **không giao** với chính sách, thì trả `FALSE` ngay — không cần duyệt.

Lập luận đằng sau là hợp lý: nếu không nhãn nào của \(s\) nằm trong chính sách, thì không thể
có đường đi thỏa mãn. **Nhưng** nó chỉ đúng nếu \(U[s]\) là **bao đóng nhãn thật** (true label
closure). Và trong mã, \(U[s]\) **không được cập nhật** trên đường chèn — nó chỉ được dựng lại
khi chính sách thay đổi.

**Ví dụ minh họa do tác giả dựng, chưa phải phản chứng đã kiểm chứng.**

Cho \(\mathcal{L} = \{a,b\}\), chính sách \(\mathcal{P} = \{\{a\}\}\).

```
  s --b--> x          (trạng thái ban đầu)
  s --a--> t          (chèn thêm giữa hai lần truy vấn)
```

- Trạng thái ban đầu: \(U[s] = \{b\}\). Truy vấn \((s,t,\mathcal{P})\): \(\{a\} \cap \{b\} = \varnothing\)
  ⇒ `FALSE`. **Đúng** ✓ (không có đường đi nhãn \(a\) nào từ \(s\)).
- Chèn cạnh \(s \xrightarrow{a} t\). Sự thật: giờ **có** đường đi nhãn \(a\) từ \(s\) tới \(t\).
- Nhưng \(U[s]\) **vẫn là** \(\{b\}\) (cũ). \(\{a\} \cap \{b\} = \varnothing\) ⇒ `FALSE`.
- **Kết luận: SAI.** ✘ Âm tính giả.

**Phân tích hướng.** Dưới chèn append-only, \(U_{\text{thật}}(s) \supseteq U_{\text{cũ}}(s)\).
Tức là bao đóng cũ là một **nội xấp xỉ dưới** — và đó **chính là hướng nguy hiểm** đối với một
chứng nhận vắng mặt.

**Bài học — điểm mấu chốt để nhớ cả đời về thiết kế chỉ mục:**

> Một cache cũ luôn là **nội xấp xỉ trên** của trạng thái thật **nếu** bạn chỉ *thêm* thông tin.
> Nhưng khi bạn *tính lại* từ đầu theo một phép chiếu giữ được tính đơn điệu, bạn có thể vô tình
> **loại bỏ** thông tin — và khi đó cache trở thành nội xấp xỉ dưới.
>
> Với **tính khả đạt thuần túy**, nội xấp xỉ dưới vẫn "cứu được" vì có đường tắt: nếu báo "không
> khả đạt" sai, hệ thống sẽ duyệt lại và tìm thấy. Nhưng với **chứng nhận vắng mặt**, **không có
> đường tắt** — chứng nhận sai là chứng nhận sai.
>
> **Đây là lý do chỉ mục âm-đúng-đắn khó hơn nhiều so với chỉ mục đầy đủ, dù đôi khi chúng
> cùng kích thước.**

## 9.4. Một nguyên nhân gốc duy nhất

Đọc ba lỗi trên, bạn sẽ thấy chúng **không phải ba lỗi riêng biệt**. Chúng là ba biểu hiện của
một nguyên nhân:

> **Các chứng nhận của thiết kế gốc là sound như các đối tượng toán học, nhưng các *bộ nhớ đệm*
> (cache) hiện thực hoá chúng được phép đi lỗi thời — và sự lỗi thời dưới chèn append-only là
> một nội xấp xỉ dưới, tức là hướng duy nhất mà một chứng nhận vắng mặt có thể sai.**

(`INDEPENDENT_RESEARCH_AUDIT/03_COUNTEREXAMPLES.md` §12.)

**Hệ quả thực hành cho thiết kế của bạn:** đừng cố sửa từng lỗi. Hãy làm một việc:

> Biến **tính hợp lệ của cache** (cache validity) thành một **điều kiện tường minh được kiểm tra**,
> chứ không phải một thuộc tính "nổi lên" từ luồng dữ liệu.

Cụ thể: mỗi tóm tắt mang một **số phiên bản** (version) hoặc **kỷ nguyên** (epoch); điều kiện
`FRESH` kiểm tra nó; và `FRESH` là **tham số của định lý soundness T1**, không phải một kiểm tra
bổ sung.

## 9.5. Vì sao harness kiểm chứng vi sai (differential harness) là bắt buộc

Ba lỗi trên **đều** lọt qua bộ test hiện có (`verify_theorem.py`) vì bộ test đó:
- chỉ kiểm tra **một** chứng nhận (bao đóng nhãn ở cấp đỉnh),
- trên đồ thị **tĩnh** (static),
- **không** có lần chèn nào xen giữa các lần truy vấn,
- **không** có gộp lớp.

Harness cần có: chèn xen kẽ với truy vấn; chỉ mục và oracle nhìn **cùng một** đồ thị (đây là
lỗi kiểm thử phổ biến nhất trong thuật toán động — chèn vào đồ thị mà không chèn vào chỉ mục
hoặc ngược lại, thì bài test không kiểm tra được gì); oracle độc lập; và các kiểm tra bất biến
(biên đã bão hoà? bao đóng có chứa tập thật?).

Đây là nội dung của **GAP-07** — và nó là **đóng góp không phụ thuộc** (unconditional
contribution) sống sót qua mọi nhánh pivot D-A / D-B / D-C / D-D.

---

# 10. So sánh với các baseline

## 10.1. Bảng so sánh tổng hợp

Cột "nhãn" ghi loại ràng buộc nhãn mà công trình đó hỗ trợ.

| Công trình | Năm | Nhãn | Động | Mô hình cập nhật | Một phần | Đầy đủ | Âm-đúng-đắn | Truy vấn | Không gian |
|---|---|---|---|---|:---:|:---:|:---:|---|---|
| **GRAIL** (PVLDB 2010) | 2010 | — | ✗ | tĩnh | ✓ | ✗ | ✗ (âm giả) | | |
| **Landmark** (SIGMOD 2017) | 2017 | ✓ (bộ lọc) | ✗ | tĩnh | ✓ | ✗ | ✗ (dương giả) | | |
| **DLCR** (PVLDB 2022) | 2022 | ✓ (tập/alternation) | ✓ (chèn+xóa) | đầy đủ | ✗ | ✓ | ✓ | | \(O(\lvert V\rvert\lvert E\rvert)\) |
| **SEA 2025** (Bulteau et al.) | 2025 | — | ✓ (chỉ chèn) | đầy đủ | ✗ | ✓ | ✓ | \(O(1)\) | phụ thuộc bề rộng \(w(G)\) |
| **DAGGER** (2013) | 2013 | — | ✓ (đầy đủ) | đầy đủ | ✗ | ✓ | ✓ | | |
| **DBL** (2021) | 2021 | — | ✓ (chỉ chèn) | đầy đủ | ✗ | ✓ | ✓ | | |
| **IFCA** (ICDE 2023) | 2023 | — | ✓ | index-free | ✗ | ✓ | ✓ | | |
| **Zhang et al., RLC** (ICDE 2023) | 2023 | ✓ (nối chuỗi/concatenation) | ✗ | tĩnh + tập trung | ✗ | ✓ | ✓ | \(O(\lvert\text{Lout}(s)\rvert+\lvert\text{Lin}(t)\rvert)\) | \(O(\lvert V\rvert^2\lvert L\rvert^k)\) |
| **Chen & Singh** (TODS 2021) | 2021 | ✓ (tập/alternation) | ✗ | tĩnh | ✗ | ✓ | ✓ | khoảng thứ | bảo đóng bắc cầu nén (đầy đủ) |
| **TTP** (Byrd, 2026) | 2026 | — | ✓ (chỉ chèn) | đầy đủ (duyệt BFS) | ✗ | ✓ | ✗ (không có chứng nhận) | tuyến tính theo \(\lvert B(p)\rvert\) | \(O(n^2)\) cạnh/phiên |
| **Bounded-hop** | — | tùy | tùy | — | ✓ | ✗ | ✗ (âm giả) | | rất nhỏ |
| **APEX (đề xuất)** | — | ✓ | ✓ | chỉ chèn | ✓ | ✗ | **✓ (theo thiết kế)** | | dưới bậc hai (**chưa chứng minh**) |

**Đọc bảng:** chỉ có **hai** ô trống cần lấp: "một phần" **và** "âm-đúng-đắn" cùng lúc, cộng
với "động" và "có ràng buộc nhãn". Đó chính xác là tuyên bố bốn tính từ của đề tài.

## 10.2. Giải thích từng baseline

**Brute-force DFS (duyệt tìm kiếm hết)** — không phải một đối thủ mà là **oracle** (đáp án chuẩn)
và **điểm hòa vốn** (break-even point). Nó trả lời chính xác mọi truy vấn, nhưng tốn \(O(\lvert E\rvert)\) mỗi
truy vấn. Đây cũng là **baseline mà bạn phải triển khai trước tiên**, vì mọi thứ khác được kiểm
chứng bằng nó.

**DLCR (PVLDB 2022)** — chỉ mục **đầy đủ**, **động** (chèn + xóa), **có ràng buộc nhãn theo tập
(alternation)**. Đây là **điểm tham chiếu cho ràng buộc nhãn**. Nó trả lời chính xác, nên nó
sound — nhưng không gian \(O(\lvert V\rvert\lvert E\rvert)\). **Đây là bài báo phải đọc đầy đủ ở
Tuần 1** (`RESEARCH_ROADMAP.md` §2, mục R2): đọc §4.1.6 (đoạn nói về âm giả) và §5 (dựng chỉ
mục), ghi lại cận không gian.

**SEA 2025 (Bulteau et al.)** — chỉ mục **chỉ-chèn, chính xác, truy vấn \(O(1)\)** qua phân rã
chuỗi (chain decomposition). Đây là **so sánh nguy hiểm nhất** vì nó có truy vấn \(O(1)\). Nó
đầy đủ nên không thể một phần; và nó phụ thuộc bề rộng đồ thị \(w(G)\) — bảng so sánh của bạn
**phải** báo cáo \(w(G)\). Đọc đầy đủ ở Tuần 2.

**Landmark Indexing (SIGMOD 2017)** — chỉ mục **một phần, có ràng buộc nhãn, hướng dương giả**.
Đây là **bài báo chứng minh rằng "một phần" không đồng nghĩa với "âm-đúng-đắn"**, và nó là
**phản ví dụ cụ thể** cho phần "Vì sao chúng ta khác". Phải báo cáo **tỉ lệ dương giả** của
nó. Đọc §3–4 ở Tuần 2.

**GRAIL (PVLDB 2010)** — chỉ mục **một phần, tĩnh, hướng âm giả** (cây phủ). Nó **không** có
thể chứng nhận phủ định. Hãy dùng nó để nói rõ: *"ngay cả khi bạn chấp nhận âm giả, bạn vẫn
không thể đồng thời có nhãn + động"*.

**DAGGER (2013)** — chỉ mục **đầy đủ động** (chèn + xóa), **không nhãn**. `ALGORITHM_REVIEW.md`
§5 đánh giá là **"liên quan yếu"** — thêm nếu còn thời gian; nó không phải nơi so sánh cắt sẽ
cắt.

**DBL (2021)** — chỉ mục **đầy đủ, chỉ-chèn**, không nhãn. Cùng nhận xét: thứ tự ưu tiên thấp.

**IFCA (ICDE 2023)** — Pang, Zou, Liu. **Động** nhưng **tính khả đạt thuần túy** (không nhãn) và
**index-free** (không dùng chỉ mục). Nó **trả lời chính xác** cả hai hướng — nên có "sound ở cả
hai cực" — nhưng **không có ràng buộc nhãn**, và `DECISIVE_PAPERS_REPORT.md` §4.2 (mục E4) cảnh
báo rằng tuyên bố "truy vấn \(O(1)\)" của nó là **CHƯA XÁC MINH** — không nên lặp lại. Trạng thái
toàn văn: **METADATA_ONLY**.

**Zhang et al., RLC (ICDE 2023)** — đã đọc toàn văn. Chỉ mục **đầy đủ** với ràng buộc nhãn theo
**nối chuỗi** (concatenation / Kleene-plus), trên đồ thị **tĩnh và tập trung** (theo tuyên bố
tường minh của chính bài báo). Không gian kém nhất \(O(\lvert V\rvert^2\lvert L\rvert^k)\).
**Cảnh báo thuật ngữ:** bài báo dùng chữ "sound and complete" theo nghĩa **hai chiều** (nghĩa
"đúng và đầy đủ"), **KHÔNG** theo nghĩa "âm-đúng-đắn" của SARC. SARC **phải xử lý sự va chạm
thuật ngữ này tường minh** — reviewer chỉ đọc abstract RLC có thể nghĩ rằng đề tài đã có sẵn.

**Chen & Singh (TODS 2021)** — trạng thái **ABSTRACT_ONLY** (bị trả phí). Phân tích ở mức
abstract: chỉ mục **đầy đủ** (bảo đóng bắc cầu nén thành khoảng trên cây phủ), **tĩnh**, ràng buộc
nhãn theo **tập**. Không có cơ chế chứng nhận vắng mặt. Cần lấy được bản toàn văn qua
**truy cập ACM của trường** hoặc **gửi yêu cầu luận văn SNU của Najafi tới Thư viện SNU qua
kênh bình thường** — **không** được thử vượt rào JS.

**TTP (Byrd, 2026)** — đã đọc toàn văn. Đồ thị nguồn gốc dữ liệu **chỉ-chèn** với cạnh phụ
thuộc; `B(p)` được tính bằng **duyệt BFS tiến**. Không có chỉ mục, không có chứng nhận, ngữ nghĩa
nhị phân, không có ràng buộc nhãn, và các tính chất P1/P2/P4 được **lập luận không chứng minh**.
Rất quan trọng: TTP **đo** được rằng độ bao phủ chéo phiên làm recall suy giảm **100 % → 3 %** khi
phụ thuộc vượt biên phiên mà không được đọc lại — và bản companion đo được việc sửa (kênh bàn
giao có instrumentation) đưa recall về lại **100 %**. Đây là **đóng góp tích cực** cho đề tài:
TTP **không** chứng minh rằng chứng nhận vắng mặt là bất khả thi; nó đo **chính xác** ranh giới
nơi chứng nhận cần một giả định instrumentation được nêu rõ.

## 10.3. Baseline còn thiếu: bounded-hop

`ALGORITHM_REVIEW.md` §5 nói rõ: một reviewer **chắc chắn** sẽ hỏi về nhóm chỉ mục "trả lời
phủ định kiểu bổ sung" và cơ chế **giới hạn số bước nhảy** (bounded-hop / bounded-visit).

**Bounded-hop** trả `false` khi số bước nhảy vượt quá hạn mức. Nó **không sound** theo hướng
âm: nó tạo **âm tính giả**. Nhưng nó **rẻ**, và nó làm cho lập luận soundness **cụ thể** khi
đặt cạnh nhau.

**Vì sao đây là baseline tốt:** nó cho phép bạn nói: *"bounded-hop là cách rẻ để có `FALSE`, và
đó chính xác là cách **không sound**. Chúng ta đo được cái giá của việc chọn rẻ: tỉ lệ âm giả
của nó."* Đó là một so sánh có câu chuyện, không chỉ là một con số.

`FINAL_RESEARCH_FRAMEWORK.md` §18 yêu cầu báo cáo cho bounded-hop: **tỉ lệ âm tính giả** —
"lượng định cái giá của lựa chọn rẻ không sound".

---

# 11. Tại sao các định lý T1–T5 vẫn chỉ là "đề xuất"

Hãy nói thẳng, vì đây là điểm dễ bị phạm lỗi nghiêm trọng nhất.

| Định lý | Nội dung | Trạng thái |
|---|---|---|
| **T1** | Soundness: chỉ mục trả `false` chỉ khi truy vấn thực sự không thỏa mãn | **ĐỀ XUẤT — chưa có chứng minh** |
| **T2** | Đặc trưng không gian: \(\lvert S\rvert = O(\lvert V\rvert \cdot f(\lvert\mathcal{P}\rvert))\) | **ĐỀ XUẤT — chưa có chứng minh** |
| **T3** | Cận dưới: không tồn tại chỉ mục sound-partial không gian dưới bậc hai cho ngôn ngữ mã hóa nhóm tự do | **ĐỀ XUẤT — chưa có chứng minh** |
| **T4** | Cận khấu hao: tổng chi phí chèn \(O(\lvert V\rvert \cdot a)\) | **ĐỀ XUẤT — chưa có chứng minh** |
| **T5** | Tính cực đại của ngữ nghĩa ba giá trị | **ĐỀ XUẤT — chưa có chứng minh** |

**Tài liệu này cố tình KHÔNG viết chứng minh cho T1–T5.** Đây không phải thiếu sót — đây là
quyết định có ý thức, theo đúng quy tắc của audit:

1. Viết một "chứng minh" bằng văn xuôi cho một định lý chưa được kiểm chứng bằng máy là **tạo
   ra bằng chứng giả**. Đó là vi phạm liêm chính học học.
2. Người đọc tài liệu này là **bạn** — và bạn sẽ viết lại những chứng minh đó bằng tay, trong
   `PAPER/theory.md`, sau khi chứng minh được P1–P5 và sau khi harness xanh.
3. `GO_NO_GO_DECISION.md` §5 (K3) nói rõ: **"nếu sau 12 tuần mà lập luận soundness không thể
   ngay cả được làm chặt chẽ, hãy pivot sang D-C."** Viết trước một chứng minh giả sẽ khiến bạn
   không bao giờ nhận ra mình đang ở nguy cơ.

**Nhắc lại:** `FINAL_RESEARCH_FRAMEWORK.md` §10 ghi "None of T1–T5 has been proved." Hãy giữ
nguyên câu đó trong bài báo.

---

# 12. Bài tập (12 bài, kèm đáp án)

**Bài 12.1.** Cho \(\mathcal{L} = \{a,b,c\}\), chính sách \(\mathcal{P} = \{\{a,b\}\}\).
Đường đi \(\pi\) có tập nhãn \(\Lambda(\pi) = \{a,c\}\). \(\pi \Vdash \mathcal{P}\)?

<details><summary>Đáp án</summary>

**Không.** Cần \(\exists P \in \mathcal{P}\) với \(P \subseteq \Lambda(\pi)\). Tập \(\mathcal{P}\) chỉ
có một phần tử \(\{a,b\}\), và \(\{a,b\} \not\subseteq \{a,c\}\) vì \(b \notin \{a,c\}\). Vậy
\(\pi \not\Vdash \mathcal{P}\). (Đường đi có nhãn \(a\) nhưng thiếu nhãn \(b\) bắt buộc.)
</details>

**Bài 12.2.** Chính sách nào sau đây thuộc họ Monotone? (a) \(\mathcal{P}=\{\{a\},\{b\}\}\);
(b) \(\mathcal{P}=\{\{a,b\}\}\); (c) \(\mathcal{P}=\{\{a\},\{b\},\{a,b\}\}\); (d) \(\mathcal{P}=\{\varnothing\}\).

<details><summary>Đáp án</summary>

- (a) **Không**: \(\{a\}\cup\{b\} = \{a,b\} \notin \mathcal{P}\).
- (b) **Có**: \(\{a,b\}\cup\{a,b\} = \{a,b\} \in \mathcal{P}\).
- (c) **Có**: \(\{a\}\cup\{b\} = \{a,b\}\in\mathcal{P}\); \(\{a\}\cup\{a,b\}\in\mathcal{P}\);
  \(\{b\}\cup\{a,b\}\in\mathcal{P}\).
- (d) **Có**: \(\varnothing\cup\varnothing = \varnothing \in \mathcal{P}\).

Ghi chú: (b) và (c) đều thuộc họ Conjunctive? Không — (c) có ba phần tử nên \(|\mathcal{P}|=3\neq1\),
vậy (c) **không** là conjunctive, dù nó cũng là monotone. Đây là ví dụ cho thấy các họ **lồng
nhau nhưng không trùng nhau**.
</details>

**Bài 12.3.** Chứng minh `Regular` không phải là `Conjunctive`, bằng một ví dụ cụ thể.

<details><summary>Đáp án</summary>

Lấy ô-tô-mát buộc chuỗi nhãn phải đúng bằng `a` rồi `b` (đều đúng theo thứ tự). Rồi xét
đường đi có chuỗi nhãn `b` rồi `a`: nó **không** được ô-tô-mát chấp nhận, nên
\(\pi \not\Vdash \mathcal{P}\). Nhưng tập nhãn của nó là \(\{a,b\}\), và với
\(\mathcal{P} = \{\{a,b\}\}\) (conjunctive), ta có \(\{a,b\} \subseteq \{a,b\}\) ⇒ thỏa mãn.
Vậy hai ngôn ngữ cho hai kết luận **khác nhau** trên cùng một đường đi ⇒ không chứa nhau.
</details>

**Bài 12.4.** Cho \(\mathcal{F} = \{\{a\},\{a,b\},\{b,c\}\}\) trên \(\mathcal{L} = \{a,b,c\}\).
Tính \(\mathcal{F}^{\max}\).

<details><summary>Đáp án</summary>

\(\{a\} \subsetneq \{a,b\}\) nên \(\{a\}\) không cực đại. \(\{a,b\}\) và \(\{b,c\}\) không so sánh
được (\(\{a,b\}\nsubseteq\{b,c\}\) vì \(a\notin\{b,c\}\), và ngược lại) nên cả hai đều cực đại.
Vậy \(\mathcal{F}^{\max} = \{\{a,b\},\{b,c\}\}\).
</details>

**Bài 12.5.** Với \(\mathcal{F} = \{\{a\},\{a,b\},\{b,c\}\}\), hãy chỉ ra một tập nhãn thỏa mãn thật
sự mà **không** còn xuất hiện sau khi `antichain_normalise`. Vì sao việc loại bỏ đó vẫn an toàn?

<details><summary>Đáp án</summary>

Tập \(\{a\}\) bị loại. Giả sử thực tế có một đường đi mang đúng tập nhãn \(\{a\}\) thỏa mãn chính sách
\(\mathcal{P}=\{\{a\},\{b,c\}\}\). Sau khi chuẩn hóa, phần tử "chứa \(\{a\}\)" là \(\{a,b\}\).
Vì \(\{a,b\} \supseteq \{a\}\), theo tính đơn điệu, đường đi thỏa mãn \(\{a\}\) cũng thỏa mãn
\(\{a,b\}\) — nên nhận ra nó vẫn thành công. Việc loại bỏ **an toàn** vì mọi tập bị loại đều có
một phần tử cực đại bao hàm nó (Bổ đề 5.1).
</details>

**Bài 12.6.** Một chỉ mục một phần hướng dương giả (như Landmark) trả `false` cho một truy vấn mà
thực tế **có** đường đi thỏa mãn. Chỉ mục đó có "âm giả" không? Nêu lý do.

<details><summary>Đáp án</summary>

**Không** — theo định nghĩa. "Âm giả" = trả `false` (hoặc "không") khi thực tế **có** đường đi.
Chỉ mục hướng dương giả nói **đúng** trong trường hợp đó (nó không nói `false` cho một truy vấn
có đường đi — nó nói `true` rồi mới không tìm thấy, hoặc nó nói `true` một cách sai). Lỗi của nó
nằm ở hướng ngược lại: nói `true` khi không có đường đi. Vì vậy Landmark **không** thể chứng
nhận phủ định: một `false` của nó không mang thông tin đáng tin.
</details>

**Bài 12.7.** Hãy nĩa ra một câu hỏi truy vấn \(q\) mà chỉ mục đầy đủ (DLCR) trả `false` **đúng**,
và một câu hỏi mà nó trả `false` **đúng** nhưng bằng một lập luận **khác** (vì nó biết tập
đầy đủ, còn chỉ mục một phần chỉ biết "siêu tập rỗng"). Giải thích vì sao sự khác biệt này quan
trọng khi viết bài báo.

<details><summary>Đáp án</summary>

Cả hai đều trả `false` đúng, nhưng **lập luận khác nhau**:
- DLCR biết *bộ đóng bắc cầu đầy đủ* nên `false` là **sự kiện thực**.
- Chỉ mục một phần âm-đúng-đắn biết *"tập siêu tập không chứa \(t\)"* nên `false` là **một
  chứng nhận (certificate)** — một đối tượng có thể kiểm chứng độc lập mà không cần cấu trúc đầy đủ.

Sự khác biệt này quyết định **tính cực đại của đóng góp**: nếu chỉ mục của bạn đầy đủ, nó là
DLCR và không có gì mới. Giá trị nằm ở việc **chứng minh vắng mặt với cấu trúc không đầy đủ**.
Đây cũng là lý do GAP-09 ("chứng nhận vắng mặt") là một khoảng trống thật.
</details>

**Bài 12.8.** Xét lỗi F-01 (biên cũ). Trong ví dụ minh họa ở Mục 9.1, tại thời điểm chèn cạnh
\(r \xrightarrow{a} t\), **cơ chế vô hiệu hoá nào** trong mã gốc *đáng lẽ* phải kích hoạt? Vì sao
nó không kích hoạt?

<details><summary>Đáp án</summary>

Cơ chế vô hiệu hoá là cờ `dirty[c].push(c)` trong `InsertEdge`. Nó **không** kích hoạt vì
`dirty` được **ghi** (push) nhưng **không bao giờ được đọc** trên đường truy vấn — nó chỉ bị
*xóa* (`clear()`) trong `AdvancePolicy`. Biên chỉ được mở rộng khi nó **rỗng** (`IF F IS EMPTY`),
mà biên đã có phần tử \(\{z\}\) nên điều kiện không kích hoạt. Kết quả: một cấu trúc dữ liệu
được ghi nhưng không bao giờ đọc — mã chết hoặc nhánh còn thiếu.
</details>

**Bài 12.9.** Xét lỗi F-02 (gộp lớp). Giả sử ta sửa bằng cách chia sẻ biên là **hợp** của các
biên thành viên thay vì biên của đại diện. Lập luận "một chiều" (I4) có còn đúng không?

<details><summary>Đáp án</summary>

**Có, lập luận trở lại đúng** — vì biên chia sẻ khi đó là **siêu tập** của biên thật của *mọi*
thành viên. Một siêu tập chỉ **loại trừ ít hơn** đích khỏi tập "vắng mặt được chứng nhận" ⇒ không
thể chứng nhận sai. Đây chính là điều kiện để lập luận trở lại thành hiệu lực, và nó cho thấy
điều kiện cần thiết chính là **siêu tập**, chứ không phải "hợp" theo nghĩa khác.
*Nhưng* lưu ý: cách sửa này tốn không gian (phải lưu hợp các biên) — đó là cái giá của việc
giữ tính đúng đắn. Và đây chính là cái giá mà `FINAL_RESEARCH_FRAMEWORK.md` §9.4 nói là chưa
được định lượng.
</details>

**Bài 12.10.** Bài toán của bạn: chọn giữa (a) tóm tắt có phiên bản, (b) kiểm chứng lười, hoặc
(c) làm yếu bảo đảm — cho một **monitor lúc chạy** trên một agent dài hạn (nhiều giờ). Lập luận.

<details><summary>Đáp án</summary>

**(c) bị loại** — như Mục 7.4 giải thích: nó biến chứng nhận thành lịch sử, và trên agent dài hạn
thì chứng nhận luôn lỗi thời ⇒ tuyên bố bảo mật mất hiệu lực.

**(b) là khả thi nhưng đắt theo chính sách**: chi phí cập nhật trở thành phụ thuộc chính sách, và
cần một lập luận khấu hao trên chuỗi truy vấn (chứ không phải trên chuỗi chèn). Với agent dài
hạn và chính sách thay đổi, điều này có thể không chấp nhận được.

**(a) là lựa chọn khả thi**: chi phí là bộ nhớ cho các đuôi kỷ nguyên; `FRESH` là
\(O(\lvert\text{tail}\rvert)\) theo đánh giá của `FINAL_RESEARCH_FRAMEWORK.md` §11. Nhưng nó đòi hỏi
thêm một quyết định: đuôi được cắt từ bao giờ, và cắt thì mất tính đúng đắn — nên cần một
cơ chế cắt an toàn (ví dụ: cắt khi đuôi không còn chứa cạnh có thể thỏa mãn chính sách nào).

*Lưu ý:* đây **không** phải lời giải "đúng duy nhất" — đề tài giao quyết định này cho tác giả.
Bài tập này để bạn **thực hày lập luận**, không để bạn trả lời đúng.
</details>

**Bài 12.11.** Vì sao `ALGORITHM_REVIEW.md` nói phải **đo** kích thước antichain **trước khi** viết
T2 hay T3? Nêu hai lý do.

<details><summary>Đáp án</summary>

**Lý do 1 (chi phí – lợi ích):** Đo đắt hơn nhiều so với viết định lý. Và phép đo trả lời câu
hỏi "viết định lý nào đáng viết". `ALGORITHM_REVIEW.md` §4 nói thẳng: *"Measure the antichain size
on synthetic labelled DAGs before writing T2 or T3 — this measurement decides which theory is worth
writing."*

**Lý do 2 (tránh viết lý thuyết trên giả định sai):** Giả định A3 ("tập khả đạt đủ nhỏ để biểu
diễn antichain dưới bậc hai") là giả định **gánh trọng** cho claim *đồ thị*. Nếu đo ra rằng
antichain **không** nhỏ, thì T2 (đặc trưng không gian dưới bậc hai) là **không thể** — và bạn
đã tiết kiệm hàng tuần. Đây chính là nội dung kill criterion K4.
</details>

**Bài 12.12.** Hãy viết một đoạn "đóng góp" 5 câu cho bài báo, mô tả đóng góp của đề tài,
**không** dùng bất kỳ cụm từ nào trong bảng "ba câu phải xoá" của `RECOMMENDED_DIRECTION.md` §2.
Gợi ý: dùng đúng bốn tính từ.

<details><summary>Đáp án</summary>

Một ví dụ (hãy viết của riêng bạn — điểm của bài tập là **bạn** phải viết được):

> *"We contribute a framework for **partial**, **dynamic**, **label-constrained** reachability
> indexing whose negative answers are **certified**: the index returns `FALSE` only for genuinely
> unsatisfiable queries, and returns `UNKNOWN` otherwise. The contribution is the *combination*:
> each of the four properties is known separately, but no prior work provides all four together.
> We formalise a three-valued semantics with a soundness condition, present an index over
> append-only labelled provenance DAGs, and evaluate it against complete dynamic label-constrained
> indexes (DLCR, SEA 2025), a partial false-positive-oriented index (Landmark) and a cheap unsound
> alternative (bounded-hop). The soundness theorem, the space characterisation and the amortised
> bound are stated as proposed results; the certified-absence rate and break-even points are
> measured."*

Chấm điểm: (i) có đủ bốn tính từ (partial, dynamic, label-constrained, certified)? (ii) có nói
"first" không? — **không được**; (iii) có nói "guarantees" không? — **không được**, chỉ nên nói
"designed to … subject to …"; (iv) có nói rõ trạng thái chưa chứng minh của các định lý không?
</details>

---

# 13. Vấn đề cần tác giả quyết định

Tài liệu này **không** đổi hướng nghiên cứu. Nhưng trong quá trình viết, có vài điểm mà tôi
ghi lại để tác giả quyết định. Tôi **không** tự quyết, và **không** đề xuất đổi hướng.

| # | Vấn đề | Vì sao cần quyết định | Các lựa chọn |
|---|---|---|---|
| **V-1** | **Định nghĩa "tính đơn điệu"** (Mục 2.7) — `FINAL_RESEARCH_FRAMEWORK.md` §9.2 phát biểu "đường đi thỏa mãn là đóng dưới trong tập nhãn", nhưng điều đó **không** tự động đúng cho họ Monotone (đóng dưới **hợp** ≠ đóng dưới **tập con**). | Tính đơn điệu là giả định nền của cấu trúc antichain. Định nghĩa sai ⇒ P1/P2 sai ⇒ T1 không thể chứng minh. | (a) Sửa định nghĩa để nói đúng điều kiện thật: \(\pi \Vdash Q \Rightarrow \pi \Vdash P\) cho mọi \(P \in \mathcal{P}, P \subseteq Q\); (b) thêm giả định rằng \(\mathcal{P}\) đóng dưới tập con; (c) giới hạn H1/H2 chỉ tới họ conjunctive. **Khuyến nghị:** (a) — đó là cách diễn đạt đúng nhất, và nó không thu hẹp phạm vi. |
| **V-2** | **Chi phí của `FRESH`** | Nếu `FRESH` quét nhật ký chèn, nhánh `FALSE` mất ý nghĩa kinh tế và chỉ số CAR trở nên vô nghĩa. | (a) Định nghĩa `FRESH` với chi phí \(O(\lvert\text{tail}\rvert)\) (cách (a) ở Mục 7.3); (b) chấp nhận chi phí tuyến tính và định nghĩa lại CAR theo chi phí; (c) từ bỏ chứng nhận và chuyển sang D-D. |
| **V-3** | **Định nghĩa `members(σ)`** | `ALGORITHM_REVIEW.md` §2.2 cảnh báo rằng nếu hiểu là duyệt đồ thị thì mục đích sập. Cần đặc tả chính xác trước khi viết mã. | (a) Vùng không dương giả với tóm tắt ghi trực tiếp tập đỉnh đích; (b) định nghĩa lại `cand` để mang cặp (tập nhãn, tập đỉnh) ngay từ đầu; (c) thêm một bước "materialise" có kiểm soát kích thước. |
| **V-4** | **`project(S[s], P)`** | Xếp hạng **A-UNDEFINED** trong `ALGORITHM_REVIEW.md` §2.2 — chưa có không gian/thời gian. Cần cho T2. | (a) Chiếu trực tiếp trên antichain, \(O(\lvert S[s]\rvert \cdot \lvert\mathcal{P}\rvert)\); (b) lưu chỉ số phụ theo nhãn; (c) định nghĩa lại chính sách để chuẩn hóa về conjunctive trước. |

**Các quyết định trên thuộc về tác giả.** Tài liệu `23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` quy
định rõ công việc nào bạn phải tự làm.

---

# Nguồn tham khảo

Tất cả các tệp dưới đây nằm trong kho `D:\NCKH\AI_SECURITY_RESEARCH_2027\`. Đường dẫn tương đối
tính từ thư mục gốc của kho.

| # | Đường dẫn tương đối | Cái gì lấy từ đó |
|---|---|---|
| 1 | `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` | §9.1 mô hình đồ thị; §9.2 họ ngôn ngữ nhãn + sửa B-9; §9.3 ngữ nghĩa ba giá trị + điều kiện soundness; §9.4 nguyên tắc thiết kế + sửa B-4; §9.5 mô hình cập nhật; §10 bảng T1–T5; §11 giả thuật + sửa B-1/B-2; §12 khung bảo mật (S-1/S-2, tiền đề gán nhãn, bảng đối xứng lỗi); §18 khung đánh giá; §19 baseline |
| 2 | `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` | Quyết định CONDITIONAL GO; kill criteria K1–K5; bảng bằng chứng E1–E5 và phản chứng C1–C7 |
| 3 | `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/RESEARCH_ROADMAP.md` | Lịch tuần; Phase P0–P5; giao điểm quyết định; "những điều tác giả không bao giờ được làm" |
| 4 | `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/ALGORITHM_REVIEW.md` | §2.1 định nghĩa P1–P5; §2.2 định nghĩa `project`/`members` (A-UNDEFINED); §2.3 nhánh `FALSE`; §3 ba cách giải quyết mâu thuẫn bất biến; §4 đánh giá độ phức tạp; §5 baseline còn thiếu (bounded-hop); §6 yêu cầu harness; §8 checklist sửa đổi |
| 5 | `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` | Danh tính thư mục đã kiểm chứng của ba bài quyết định; bảng so sánh 5 hàng; §4.2 chín lỗi thư mục; tình trạng ABSTRACT_ONLY / FULL_TEXT_READ / METADATA_ONLY |
| 6 | `11_RESEARCH_FOUNDATION_AUDIT/08_RESEARCH_DIRECTIONS/RECOMMENDED_DIRECTION.md` | §2 bốn tính từ + ba câu phải xoá; §4 kill criteria; §6 rủi ro dữ liệu; §7 chọn venue |
| 7 | `11_RESEARCH_FOUNDATION_AUDIT/08_RESEARCH_DIRECTIONS/ALTERNATIVE_DIRECTIONS.md` | Các nhánh pivot Alt-1a…Alt-5b; bảng quyết định |
| 8 | `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` | GAP-01…GAP-09; phân loại bằng chứng AUTHOR_CONFIRMED / INFERRED; §6 cái đã giải quyết |
| 9 | `INDEPENDENT_RESEARCH_AUDIT/03_COUNTEREXAMPLES.md` | CE-1 (F-01 biên cũ), CE-2 (F-02 gộp lớp), CE-3 (F-03 bao đóng cũ); §10.2/§10.3 yêu cầu harness; §12 nguyên nhân gốc |
| 10 | `14_RESEARCH_STARTER_KIT_VI/05_NEN_TANG_TOAN_HOC.md` | Bảng ký hiệu dùng chung; phong cách trình bày |
| 11 | `14_RESEARCH_STARTER_KIT_VI/06_NEN_TANG_AI_SECURITY.md` | Bảng thuật ngữ song ngữ; định hướng về bảo đảm bảo mật |
| 12 | `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md` | Sự phân biệt trajectory ≠ provenance; bảng yêu cầu R1–R7; hai tuyến đã cam kết |

## Trích dẫn bên ngoài đã kiểm chứng

| Mã | Tài liệu | DOI / định danh | Tình trạng |
|---|---|---|---|
| **[TODS21]** | Yangjun Chen, Gagandeep Singh. *Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries.* ACM TODS 46(2):1–50, 2021. | `10.1145/3451159` | **ABSTRACT_ONLY** — bị trả phí; phân tích ở mức abstract |
| **[RLC23]** | Chao Zhang, Angela Bonifati, Hugo Kapp, Vlad Ioan Haprian, Jean-Pierre Lozi. *A Reachability Index for Recursive Label-Concatenated Graph Queries.* ICDE 2023, pp. 67–81. | `10.1109/icde55515.2023.00013`, arXiv `2203.08606` | Đã đọc toàn văn |
| **[IFCA23]** | Yue Pang, Lei Zou, Yu Liu. *IFCA: Index-Free Community-Aware Reachability Processing Over Large Dynamic Graphs.* ICDE 2023, pp. 2220–2234. | `10.1109/icde55515.2023.00172` | **METADATA_ONLY** — tuyên bố "O(1)" là **CHƯA XÁC MINH** |
| **[TTP26]** | Andre Byrd (tác giả đơn). *Transitive Taint Propagation for Shared Agent State* (3 bản Zenodo, 2026). | `10.5281/zenodo.20786402` / `20793383` / `20838847`; SSRN `10.2139/ssrn.6973658` | Đã đọc toàn văn |
| **[DLCR22]** | Chen, X.; Peng, Y.; Wang, S.; Yu, J. X. *DLCR: Efficient Indexing for Label-Constrained Reachability Queries on Large Dynamic Graphs.* PVLDB 15(8):1645–1657, 2022. | `10.14778/3529337.3529348` | Đọc ở Tuần 1 (`RESEARCH_ROADMAP.md` P0) |
| **[SEA25]** | Bulteau, L.; David, P.-Y.; Horn, F.; Tran-Girard, E. *Incremental Reachability Index.* SEA 2025, LIPIcs vol. 338, pp. 9:1–9:16. | `10.4230/LIPIcs.SEA.2025.9` | Đọc ở Tuần 2 |
| **[LM17]** | Valstar, L. D. J.; Fletcher, G. H. L.; Yoshida, Y. *Landmark Indexing for Evaluation of Label-Constrained Reachability Queries.* SIGMOD 2017:345–358. | `10.1145/3035918.3035955` | Đọc ở Tuần 2 |
| **[GRAIL10]** | Yildirim, H.; Chaoji, V.; Zaki, M. J. *GRAIL: Scalable Reachability Index for Large Graphs.* PVLDB 3(1–2):276–284, 2010. | `10.14778/1920841.1920879` | Tham chiếu |
| **[CSUR25]** | Zhang, C.; Bonifati, A.; Özsu, M. T. *Indexing Techniques for Graph Reachability Queries.* ACM Computing Surveys 58(6), Art. 156, 2025. | `10.1145/3776737` | Bằng chứng GAP-01; đọc ở Tuần 1 |

### Ghi chú về các mục chưa xác minh

| Mục | Tình trạng | Cách đối chiếu |
|---|---|---|
| Mô hình cập nhật cụ thể của DLCR (chèn + xóa) | **CÓ BẰNG CHỨNG MỘT PHẦN** — từ CSUR §5.1 và corpus, chưa đọc toàn văn DLCR | Đọc DLCR toàn văn, Tuần 1 (`NOTES/W01_dlcr_csur.md`) |
| Kích thước bảng chữ cái nhãn trong DLCR / SEA 2025 | **CHƯA XÁC MINH** | Đọc toàn văn |
| Cận không gian chính xác của DLCR | **CÓ BẰNG CHỨNG MỘT PHẦN** — \(O(\lvert V\rvert\lvert E\rvert)\) theo `FINAL_RESEARCH_FRAMEWORK.md` §3 và CSUR §5.1 | Đọc §5 DLCR |
| Nguồn thống kê chi tiết của DAGGER (2013) và DBL (2021) | **CHƯA XÁC MINH** — chỉ có tên và năm trong corpus | Tra `MASTER_LITERATURE_DATABASE.csv`; ghi DOI vào tài liệu tham khảo trước khi trích dẫn |
| Ngày và DOI chính xác của "Zou et al., TTP, VLDB 2025" | **KHÔNG TỒN TẠI** — đã sửa: TTP là bản Zenodo năm 2026 của Andre Byrd, tác giả đơn | Đã sửa trong `DECISIVE_PAPERS_REPORT.md` §4.2 (E1) |
