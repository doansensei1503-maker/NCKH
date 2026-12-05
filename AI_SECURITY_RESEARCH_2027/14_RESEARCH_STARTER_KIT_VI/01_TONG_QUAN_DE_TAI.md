# 01 — TỔNG QUAN ĐỀ TÀI

> **Tài liệu tự học (teaching document)** cho người mới bắt đầu tìm hiểu đề tài SARC / APEX.
>
> **SARC**: *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs*
> và thuật toán **APEX** (*Absence Proof EXactness* — tên làm việc tạm thời của chỉ mục đề xuất).
>
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật được ghi song ngữ ở lần xuất hiện đầu tiên.
> Tên bài báo, tên tác giả, DOI, công thức, tên biến và mã định danh giữ nguyên tiếng Anh.
>
> **Đối tượng:** biết Python cơ bản, yếu toán học, chưa có kinh nghiệm nghiên cứu.
> Mục tiêu của tài liệu này: sau khi đọc, bạn hiểu **đề tài này làm cái gì**, **vì sao cái đó
> quan trọng**, và **đọc tiếp theo ở đâu** — chứ chưa cần hiểu toán.

---

## 0. Đọc trước tiên: đề tài này ở trạng thái nào

Trước khi đọc bất cứ điều gì, bạn cần biết bốn điều. Chúng quyết định cách bạn đọc mọi tài
liệu còn lại trong bộ.

    10|**Một.** Đề tài này **chưa có kết quả khoa học nào**. Các mục tiêu O1–O7, các câu hỏi
nghiên cứu RQ1–RQ5, các giả thuyết H1–H5 và các định lý T1–T5 đều là **ý định** (intended), chưa
đạt được. `FINAL_RESEARCH_FRAMEWORK.md` mở đầu bằng câu: *"Nothing here is a proven result, a
completed contribution, or a validated implementation."*

**Hai.** Quyết định của cơ sở nghiên cứu là **CONDITIONAL GO** (có điều kiện) — ngày 2026-12-04.
Nghĩa là: dự án được phép tiếp tục, nhưng chỉ trong bốn tuần đọc tài liệu quyết định, và kèm
năm **tiêu chí giết (kill criteria)** K1–K5 có hạn cót cụ thể. Xem `GO_NO_GO_DECISION.md` §5.

**Ba.** Khoảng trống nghiên cứu (research gap) mà đề tài nhắm tới **đã được xác minh** bằng
nguồn gốc: khảo sát ACM Computing Surveys 2025 nói rõ khoảng trống đó bằng **hai câu** (hai câu
này được trích nguyên văn ở [§2.4](#24-bằng-chứng-rằng-khoảng-trống-có-thật)). Nhưng **lời giải**
thì chưa biết — đó mới là câu hỏi nghiên cứu.

**Bốn.** Bản thân prototype hiện tại **có ba lỗi sai âm (false negative) đã biết**: F-01, F-02,
F-03. Nghĩa là chưa có bằng chứng thực nghiệm nào rằng thuật toán đề xuất hiện tại là đúng đắn.

> **Nguyên tắc bất di bất dịch của bộ tài liệu này:** mỗi khi nói về một kết quả của đề tài, luôn
> ghi rõ **"chưa được chứng minh"** hoặc **"ý định"**. Không có ngoại lệ.

---

## Mục lục (Table of Contents)

- [0. Đọc trước tiên: đề tài này ở trạng thái nào](#0-đọc-trước-tiên-đề-tài-này-ở-trạng-thái-nào)
- [1. Bài toán trong một câu](#1-bài-toán-trong-một-câu)
  - [1.1. Kịch bản cụ thể](#11-kịch-bản-cụ-thể)
  - [1.2. Ba câu hỏi mà một monitor thực sự phải trả lời](#12-ba-câu-hỏi-mà-một-monitor-thực-sự-phải-trả-lời)
- [2. Trực giác cốt lõi: tại sao câu trả lời ÂM đáng tin là thứ quý nhất](#2-trực-giác-cốt-lõi-tại-sao-câu-trả-lời-âm-đáng-tin-là-thứ-quý-nhất)
  - [2.1. So sánh hai loại monitor](#21-so-sánh-hai-loại-monitor)
  - [2.2. Bất đối xứng lỗi (error asymmetry)](#22-bất-đối-xứng-lỗi-error-asymmetry)
  - [2.3. Vì sao "phần lớn truy vấn trả False" là một sự thật đo được](#23-vì-sao-phần-lớn-truy-vấn-trả-false-là-một-sự-thật-đo-được)
  - [2.4. Bằng chứng rằng khoảng trống có thật](#24-bằng-chứng-rằng-khoảng-trống-có-thật)
- [3. Bốn trục của đề tài](#3-bốn-trục-của-đề-tài)
  - [3.1. Trục 1 — Một phần (partial)](#31-trục-1--một-phần-partial)
  - [3.2. Trục 2 — Động (dynamic)](#32-trục-2--động-dynamic)
  - [3.3. Trục 3 — Ràng buộc nhãn (label-constrained)](#33-trục-3--ràng-buộc-nhãn-label-constrained)
  - [3.4. Trục 4 — Âm đúng đắn (sound-negative)](#34-trục-4--âm-đúng-đắn-sound-negative)
  - [3.5. Bốn trục là bốn chiều độc lập](#35-bốn-trục-là-bốn-chiều-độc-lập)
- [4. Ứng dụng AI-agent: vì sao bài toán này xuất hiện đúng lúc này](#4-ứng-dụng-ai-agent-vì-sao-bài-toán-này-xuất-hiện-đúng-lúc-này)
  - [4.1. Đồ thị nguồn gốc dữ liệu của một tác tử](#41-đồ-thị-nguồn-gốc-dữ-liệu-của-một-tác-tử)
  - [4.2. Vì sao mô hình chỉ-chèn (append-only) là tự nhiên](#42-vì-sao-mô-hình-chỉ-chèn-append-only-là-tự-nhiên)
  - [4.3. Ba lớp bảo đảm mà một tuyên bố bảo mật phải phân biệt](#43-ba-lớp-bảo-đảm-mà-một-tuyên-bố-bảo-mật-phải-phân-biệt)
- [5. Sản phẩm bàn giao dự kiến](#5-sản-phẩm-bàn-giao-dự-kiến)
- [6. Đề tài này KHÔNG phải là gì](#6-đề-tài-này-không-phải-là-gì)
- [7. Lộ trình đọc cho người mới](#7-lộ-trình-đọc-cho-người-mới)
- [8. Bảng thuật ngữ Việt–Anh](#8-bảng-thuật-ngữ-việtanh)
- [9. Vấn đề cần tác giả quyết định](#9-vấn-đề-cần-tác-giả-quyết-định)
- [Nguồn tham khảo](#nguồn-tham-khảo)

---

# 1. Bài toán trong một câu

> **Cho một đồ thị nhân quả có nhãn của các bước thực thi tác tử AI, đang lớn dần theo thời gian,
> trả lời câu hỏi: "có một dòng dữ liệu nào đi từ bước A đến bước B mà *vi phạm chính sách*
> không? — và nếu câu trả lời là KHÔNG, hãy *chứng minh* rằng không có.**

Ba vế trong câu đó là ba việc khác nhau, và đề tài này tập trung vào **vế ba**.

## 1.1. Kịch bản cụ thể

Hãy hình dung một tác tử (agent) AI đang thực hiện một nhiệm vụ dài, nhiều bước:

```
  [1] Người dùng yêu cầu: "Tóm tắt hồ sơ khách hàng A và gửi qua Slack"

  [2] Tác tử đọc file hồ sơ khách hàng A        ← cạnh nhãn "pii"
  [3] Tác tử đọc tệp cấu hình nội bộ             ← cạnh nhãn "secret"
  [4] Tác tử gọi công cụ tóm tắt, truyền [2] vào
  [5] Tác tử gọi công cụ Slack, truyền [4] vào    ← cạnh nhãn "external"
  [6] Tác tử đọc phản hồi từ Slack
```

Mỗi bước là một **đỉnh** (vertex). Mỗi quan hệ "bước này tiêu thụ dữ liệu từ bước kia" là một
**cạnh** (edge). Mỗi cạnh mang một **nhãn** (label) cho biết loại dữ liệu chảy qua: `pii`,
`secret`, `external`, `public`…

Chính sách bảo mật (security policy) có thể là: *"không được để dữ liệu `secret` chạm tới
bước `external`"*.

Câu hỏi monitor cần trả lời: **có đường đi từ [3] đến [5] không?** Và nếu câu trả lời là "không
có", ta có thể *tin* được câu trả lời đó để đóng cảnh báo không?

## 1.2. Ba câu hỏi mà một monitor thực sự phải trả lời

| # | Câu hỏi | Loại trả lời | Ai trả lời trong đề tài này |
|---|---|---|---|
| **Q1** | *Có* đường đi vi phạm chính sách nào không? | Có / Không | **Chỉ mục (index)** — nhưng phải nói thêm: "không biết" là một đáp án hợp lệ |
| **Q2** | Nếu câu trả lời là "Không", nó **đúng** không? | Chứng minh / Không chứng minh | **Chứng nhận vắng mặt (absence certificate)** — đây là phần lý thuyết |
| **Q3** | Đồ thị ta dựng có **phản ánh đúng** hệ thống thật không? | Thực nghiệm | **Độ trung thành mô hình (model fidelity)** — phần thực nghiệm, nằm ngoài phạm vi lý thuyết |

Đề tài này tập trung vào **Q2**. Q3 là một điều kiện tiên quyết được nói thẳng ra, chứ không phải
một kết quả thu được từ lý thuyết. Xem [§4.3](#43-ba-lớp-bảo-đảm-mà-một-tuyên-bố-bảo-mật-phải-phân-biệt).

---

# 2. Trực giác cốt lõi: tại sao câu trả lời ÂM đáng tin là thứ quý nhất

## 2.1. So sánh hai loại monitor

Hãy giả sử hai hệ thống giám sát đều trả lời truy vấn "có luồng vi phạm từ [3] đến [5] không?".

**Monitor A (heuristic — dựa trên xấp xỉ):**

```
  Kết quả: "Có"        → đúng, gửi cảnh báo. Tốt.
  Kết quả: "Không"     → có thể SAI. Nhưng không ai biết là sai.
```

Vấn đề: một kết quả "Không" **bị sai** của Monitor A là **vô hình** (invisible). Không có
cảnh báo, không có log, không có tín hiệu nào cho biết nó đã sai. Người vận hành không có lý do
để mất niềm tin.

**Monitor B (certified — có chứng nhận):**

```
  Kết quả: "Có"        → đúng hoặc sai, không chắc. (Giống A.)
  Kết quả: "Không"     → CHẮC CHẮN không có luồng vi phạm trong đồ thị đã quan sát.
  Kết quả: "Không biết" → không đủ thông tin; cần chạy phân tích đắt hơn.
```

Vấn đề của Monitor B là **chi phí**: nó thường phải nói "Không biết". Nhưng đổi lại, khi nó nói
"Không", người vận hành **có thể dùng nó làm cơ sở để hành động** — đóng cảnh báo, kết thúc sự
cố, hoàn tất kiểm toán. Monitor A không bao giờ cho phép điều đó.

## 2.2. Bất đối xứng lỗi (error asymmetry)

Đây là điểm cốt lõi, và nó là **lý do** đề tài tồn tại:

| | Monitor A (heuristic) | Monitor B (certified) |
|---|---|---|
| Âm giả (false negative) bị bỏ sót | **Vô hình** — không ai biết | **Không thể xảy ra** (theo thiết kế) |
| Dương giả (false positive) | Nhìn thấy, chấp nhận được | Nhìn thấy, chấp nhận được |
| "Không biết" | Không có khái niệm này | Có, và **có thể hành động** (fallback) |
| Dùng làm cơ sở đóng cảnh báo? | **Không** | **Có** |

Ghi chú: Monitor B **không** "chính xác hơn" theo nghĩa độ chính xác (accuracy). Nó **khác loại**.
Giá của nó là những câu trả lời "Không biết" — và những câu trả lời đó **có giá trị** vì chúng
nói cho người vận hành biết *phải làm gì tiếp theo*.

> `FINAL_RESEARCH_FRAMEWORK.md` §12.6: *"The value proposition must not be 'we are more accurate'.
> It is [the trusted-negative rate]."*

## 2.3. Vì sao "phần lớn truy vấn trả False" là một sự thật đo được

Bạn có thể nghĩ "thế thì hầu hết các truy vấn đều là câu hỏi 'có không?', nên phần lớn là
'Không'". Điều đó **đúng**, và đây không phải suy đoán — khảo sát ACM Computing Surveys 2025
nói thẳng (§5.1):

> *"the reachability ratio in real-world graphs … is typically very low. As a result, most
> queries are likely to return False."*

Nghĩa là trong một đồ thị thật, tỉ lệ các cặp đỉnh thực sự có đường đi đi từ nguồn tới đích
(ratio khả đạt — reachability ratio) rất thấp. Với ràng buộc nhãn thì còn thấp hơn nữa.

**Hệ quả trực tiếp:** nếu chỉ mục của bạn chỉ giỏi *phát hiện* đường đi (dương) mà không
*chứng minh được* vắng mặt (âm), thì nó **không làm được việc gì cả** trong trường hợp phổ biến
nhất. Một chỉ mục chỉ trả lời "Có" thì vô dụng với 90 % truy vấn.

## 2.4. Bằng chứng rằng khoảng trống có thật

Đây là phần quan trọng nhất của chương này, và cũng là phần bạn **không được tự tin một cách
mù quáng** vào đó.

Khảo sát ACM Computing Surveys 2025/2026 (Zhang, Bonifati, Özsu — *Indexing Techniques for
Graph Reachability Queries*, DOI `10.1145/3776737`), §5.1, nói rõ **hai câu**:

> *"Designing partial indexes without false negatives for dynamic graphs remains an open challenge."*

> *"For path-constrained reachability queries, designing partial indexes without false negatives for
> dynamic graphs remains an open challenge."*

*(Bản dịch nghĩa: "Thiết kế chỉ mục một phần mà không có âm tính giả cho đồ thị động vẫn là một
thách thức mở." / "Đối với truy vấn khả đạt có ràng buộc đường đi, việc thiết kế chỉ mục một
phần mà không có âm tính giả cho đồ thị động vẫn là một thách thức mở.")*

**Điều này có nghĩa gì, và không có nghĩa gì:**

| | |
|---|---|
| ✅ **Có nghĩa** | Khoảng trống **có thật**, do chính lĩnh vực nói ra, bằng chính giọng của lĩnh vực. |
| ✅ **Có nghĩa** | Rà soát 900 bài của dự án không tìm thấy chỉ mục nào hội tụ đủ bốn trục. |
| ❌ **KHÔNG có nghĩa** | Rằng lời giải **tồn tại**. |
| ❌ **KHÔNG có nghĩa** | Rằng lời giải **là mới** nếu bạn làm được. |

Câu thứ hai của khảo sát gần như **viết ra tên đề tài này**. Đó là lý do dự án tồn tại. Nhưng
đó cũng là lý do đừng viết "chúng tôi là người đầu tiên giải quyết…" — đề tài phải được đặt
đúng chỗ.

> **Mốc kiểm chứng:** trạng thái của khoảng trống là **ĐÃ XÁC MINH** (có bằng chứng từ
> nguồn gốc, đọc toàn văn). Trạng thái của lời giải là **CHƯA XÁC MINH**.

---

# 3. Bốn trục của đề tài

Toàn bộ đề tài được mô tả bằng **bốn tính chất** phải có **cùng lúc**:

| # | Trục | Câu hỏi | Nguồn rủi ro |
|---|---|---|---|
| 1 | **Một phần** (partial) | Chỉ mục có nhỏ hơn \(O(\lvert V\rvert\lvert E\rvert)\) không? | GRAIL (2010) đã làm — nhưng sai hướng |
| 2 | **Động** (dynamic) | Có cập nhật được khi đồ thị lớn dần không? | SEA 2025 đã làm — nhưng không có nhãn |
| 3 | **Ràng buộc nhãn** (label-constrained) | Trả lời được truy vấn có điều kiện nhãn không? | DLCR (2022) đã làm — nhưng đầy đủ |
| 4 | **Âm đúng đắn** (sound-negative) | Có chứng minh được "không có" không? | BFL (đồ thị phẳng, tĩnh) đã làm |

## 3.1. Trục 1 — Một phần (partial)

**Chỉ mục đầy đủ (complete index)** lưu toàn bộ quan hệ khả đạt — tức "từ \(s\) có tới được
\(t\) không" cho **mọi** cặp. Với đồ thị \(n\) đỉnh, bảng này có tới \(n^2\) ô, và với ràng
buộc nhãn thì còn tệ hơn nữa.

**Chỉ mục một phần (partial index)** chỉ lưu *một phần* thông tin, đổi lại lấy không gian nhỏ
hơn nhiều. Cái đổi lại là: nó **có thể trả lời sai**.

Điểm then chốt: có **hai hướng sai** khác nhau, và chúng **không thể thay thế cho nhau**:

- **Sai âm (false negative)** — nói "Không có đường đi" trong khi thực ra có. Xảy ra với chỉ mục
  kiểu GRAIL (dùng cây phủ — tree-cover).
- **Sai dương (false positive)** — nói "Có đường đi" trong khi thực ra không. Xảy ra với chỉ mục
  kiểu Landmark (chỉ mục "mốc" — landmark index).

Đề tài này cần trục 4, tức **không sai âm**. Đó là hướng khó hơn — vì để không sai âm, chỉ mục
phải chứng minh được *vắng mặt*, mà để chứng minh vắng mặt thì thường phải biết *đủ*.

## 3.2. Trục 2 — Động (dynamic)

Đồ thị của một tác tử AI **không đứng yên**: mỗi bước thực thi mới thêm đỉnh và cạnh. Đề tài
dùng mô hình **chỉ-chèn (append-only)**: \(V_t \subseteq V_{t+1}\) và \(E_t \subseteq E_{t+1}\).

Vì sao? Vì một bước thực thi đã xảy ra thì không thể "hủy bỏ" — và viết lại lịch sử sẽ phá vỡ
khả năng kiểm toán (auditability).

Hệ quả cần cẩn thận: nếu tóm tắt (summary) của một đỉnh được tính lúc chèn vào rồi **đóng
băng**, thì sau đó một đỉnh mới có thể tạo ra một đường đi mà tóm tắt cũ không biết. Đây là
căng thẳng giữa "bất biến" và "đúng đắn" — và là một trong những điểm khó nhất của đề tài
(điều kiện `FRESH(s, P)`).

## 3.3. Trục 3 — Ràng buộc nhãn (label-constrained)

Không phải đường đi nào cũng "đáng bị nghi ngờ". Chỉ những đường đi mang (hoặc không mang) các
nhãn cụ thể mới vi phạm chính sách.

Trong đề tài này, chính sách \(\mathcal{P} \subseteq 2^{\mathcal{L}}\) là một **tập các tập nhãn
bắt buộc**. Đường đi \(P\) với tập nhãn \(L\) **thỏa mãn** \(\mathcal{P}\) nếu tồn tại \(P \in
\mathcal{P}\) với \(P \subseteq L\).

Bốn họ ngôn ngữ nhãn (chi tiết ở `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §2):

| Họ | Định nghĩa | Ví dụ |
|---|---|---|
| **Singletons** | \(\mathcal{P} = \{\{l_1\},\dots,\{l_k\}\}\) | "luồng phải có một cạnh `pii` **và** một cạnh `untrusted`" |
| **Conjunctive** | \(\mathcal{P} = \{\{l_1,\dots,l_k\}\}\) | "luồng phải mang **cả** `pii` **và** `credential`" |
| **Monotone** | \(\mathcal{P}\) đóng dưới hợp | "luồng phải có ít nhất một cạnh `untrusted` **hoặc** `pii`" |
| **Regular** | Thỏa bằng ô-tô-mát trên *chuỗi* nhãn | "luồng phải khớp `login → pay → read`" |

Quan hệ bao hàm: `Singleton ⊂ Conjunctive ⊂ Monotone`. **`Regular` không nằm trong họ nào** và
biểu đạt mạnh hơn hẳn, vì nó ràng buộc *thứ tự* — điều mà cách biểu diễn theo *tập nhãn* mà
chỉ mục dựa vào không thể diễn đạt.

## 3.4. Trục 4 — Âm đúng đắn (sound-negative)

Đây là trục mang **toàn bộ** đóng góp của đề tài.

**Định nghĩa (điều kiện soundness):**

\[
\text{Sound}(I) \;\iff\; \forall q,\; I(q) = \mathsf{false} \;\Longrightarrow\; \neg\exists \text{ path } s \mathrel{\substack{\xrightarrow{\ \lambda\ }\\ \mathcal{P}}} t
\]

Đọc bằng lời: **chỉ mục không bao giờ khẳng định "vắng mặt" một thứ thực sự tồn tại.**

Trong văn học, đây chính là *"không có âm tính giả (no false negatives)"*. Đây cũng chính là điều
mà một chỉ mục kiểu Landmark **không thể** làm — theo `DLCR` §4.1.6, chỉ mục landmark phải duy
trì một "vùng không sai dương", nên nó **không thể dùng để chứng nhận vắng mặt**.

Ba giá trị trả lời:

```
  true      ⟺  ∃ path s ⇝ t whose label set satisfies P
  false     ⟺  ¬∃ path s ⇝ t whose label set satisfies P        [CHỨNG NHẬN]
  unknown   ⟺  neither is established by the index
```

Ba giá trị này không phải chiêm nghiệm: một chỉ mục buộc phải luôn trả `TRUE`/`FALSE` sẽ trở
thành chỉ mục đầy đủ — tức mất trục 1. `UNKNOWN` là **cơ chế** để giữ được trục 1.

## 3.5. Bốn trục là bốn chiều độc lập

Quan trọng: bốn trục này **độc lập với nhau**. Mỗi trục đã có tiền lệ:

| | Một phần | Động | Ràng buộc nhãn | Âm đúng đắn |
|---|---|---|---|---|
| **GRAIL** (2010) | ✅ | ✗ | ✗ | ✗ (sai âm) |
| **DAGGER** (2013) | ✗ | ✅ | ✗ | ✗ |
| **Landmark** (2017) | ✅ | ✗ | ✅ | ✗ (sai dương) |
| **P2H+** (2020) | ✗ | ✗ | ✅ | ✅ (đầy đủ) |
| **DLCR** (2022) | ✗ | ✅ | ✅ | ✅ (đầy đủ) |
| **SEA 2025** | ✗ | ✅ | ✗ | ✅ (đầy đủ) |
| **SARC/APEX** (đề xuất) | ✅ | ✅ | ✅ | ✅ |

Hàng cuối cùng là **ô trống** trong bảng. Đó chính xác là khoảng trống.

---

# 4. Ứng dụng AI-agent: vì sao bài toán này xuất hiện đúng lúc này

## 4.1. Đồ thị nguồn gốc dữ liệu của một tác tử

**Đồ thị nguồn gốc dữ liệu (provenance graph)** là cách biểu diễn "dữ liệu này đến từ đâu".

Mô hình chính thức của đề tài:

\[
G_t = (V_t,\ E_t,\ \lambda_t)
\]

- \(V_t\) — tập đỉnh: mỗi đỉnh là một **bước thực thi** của tác tử (một lời gọi công cụ, một
  lượt suy luận, một thao tác bộ nhớ, một lần tóm tắt).
- \(E_t \subseteq V_t \times V_t\) — quan hệ phụ thuộc nhân quả. \(u \to v\) nghĩa là *"sự thực
  thi của \(v\) phụ thuộc nhân quả vào \(u\)"*.
- \(\lambda_t : E_t \to \mathcal{L}\) — gán nhãn cho mỗi cạnh: loại dữ liệu, nhóm công cụ, mức
  độ tin cậy…

Bảng chữ cái nhãn \(\mathcal{L}\) có kích thước \(\sigma = \lvert\mathcal{L}\rvert\). Đây là
**tham số độc lập** xuất hiện trong mọi ràng buộc về không gian.

Đề tài này **không** phát minh ra việc dựng đồ thị này. NeuroTaint dựng một *data-centric
provenance graph*; PACE dựng một đồ thị nguồn gốc **chỉ-chèn** — cùng mô hình với đề tài này.
Những đồ thị đó là **phía cung ứng** (supply side) của đường ống; đề tài này là **động cơ
truy vấn** (query engine) trên chúng.

## 4.2. Vì sao mô hình chỉ-chèn (append-only) là tự nhiên

Ba lý do:

1. **Không thể hủy bỏ quá khứ.** Một bước đã thực thi thì đã thực thi.
2. **Kiểm toán cần lịch sử bất biến.** Viết lại lịch sử phá vỡ khả năng kiểm toán — đúng thứ
   mà một công cụ bảo mật cần.
3. **Khớp với thực tế.** PACE (một trong các công trình bảo mật tác tử trong kho) cũng dùng mô
   hình chỉ-chèn.

Đổi lại, ta phải sống với hệ quả của trục 2: **tóm tắt bị đóng băng** tại thời điểm chèn, và
mọi phán đoán "vắng mặt" phải sống chung với điều đó.

## 4.3. Ba lớp bảo đảm mà một tuyên bố bảo mật phải phân biệt

Đây là phần mà một reviewer bảo mật sẽ hỏi đầu tiên, và là chỗ dễ sai lầm nhất.

| # | Thuộc tính | Loại | Ở đâu được xác lập |
|---|---|---|---|
| **S-1** | **Tính đúng đắn của chỉ mục (index soundness)** — `FALSE` là đúng *đối với đồ thị \(G_t\) và chính sách \(\mathcal{P}\)* | **Lý thuyết** | Định lý T1 (chưa chứng minh) |
| **S-2** | **Độ trung thành mô hình (model fidelity)** — \(G_t\) phản ánh đúng phụ thuộc thật của hệ thống | **Thực nghiệm** | Phần đánh giá |

**Cả hai bao giờ được gộp làm một.** Đó chính là **thất bại kinh điển của các bài báo IFC
(information flow control)**. Một định lý về S-1 **không phải** là định lý về hệ thống thật.

Và còn một điều kiện tiên quyết thứ ba, thường bị bỏ qua:

> **Tiền đề (A6).** Nhãn cạnh được gán **đúng đắn** so với ngữ nghĩa của chính sách — tức
> nhãn \(\ell\) chỉ được gán cho cạnh \(e\) nếu *mọi* đường đi đi qua \(e\) thực sự mang thuộc
> tính mà \(\ell\) biểu dạng. Nếu một cạnh mang `pii` bị phân loại nhầm là `public`, thì chứng
> nhận `FALSE` là đúng *đối với đồ thị* nhưng sai *đối với hệ thống*.

Đây là lý do tính đúng đắn của đề tài là một thuộc tính **hợp thành (compositional)**:

> đúng đắn của nhãn + đúng đắn của chỉ mục ⇒ đúng đắn của monitor

Và cũng là lý do một dự án triển khai SARC/APEX phải kiểm chứng bước gán nhãn **cẩn thận
không kém** việc kiểm chứng bản thân chỉ mục.

**Phạm vi đảm bảo: chỉ luồng dữ liệu tường minh (explicit data flow).** NeuroTaint chỉ ra
rằng vấn đề cốt lõi không phải sao chép dữ liệu mà là **chiếm quyền điều khiển (decision
hijacking)**: nguồn độc hại làm thay đổi *sink nào được gọi*. Rigid IFC không thấy được điều
đó. NeuroTaint xử lý bằng **thăm dò phản đối (counterfactual probing)** — chạy lại tác tử với
nội dung bị thay thế và quan sát hành vi. Đó là tín hiệu **hành vi**, không phải cạnh đồ thị.
Hai cơ chế **bổ trợ nhau**, không cạnh tranh.

---

# 5. Sản phẩm bàn giao dự kiến

Nếu mọi thứ suôn sẻ, dự án dự kiến tạo ra (tất cả đều là **ý định**):

| # | Sản phẩm | Loại | Ghi chú |
|---|---|---|---|
| 1 | Ngữ nghĩa ba giá trị cho khả đạt có ràng buộc nhãn động | Lý thuyết | O1 |
| 2 | Một chỉ mục một phần chứng nhận âm tính trên DAG có nhãn chỉ-chèn | Lý thuyết + thuật toán | O2 |
| 3 | Đặc trưng không gian–thời gian và cận dưới | Lý thuyết | O3 |
| 4 | Chi phí bảo trì khấu hao dưới chèn | Thuật toán | O4 |
| 5 | **Bộ chứng nhận vi sai (differential certification harness)** | Phương pháp | O5 — **vô điều kiện** dưới mọi nhánh |
| 6 | Đánh giá CAR / tỉ lệ đúng đắn / điểm hòa vốn | Thực nghiệm | O6 |
| 7 | Thể hiện trên đồ thị nguồn gốc của tác tử | Ứng dụng | O7 — phụ thuộc K2 |

**Điểm cần nhấn mạnh:** mục 5 (bộ chứng nhận) là **đóng góp vô điều kiện**. Nó không phụ thuộc
vào việc chỉ mục có tồn tại hay không, và nó là "sàn" (floor) của dự án — nếu mọi thứ khác
thất bại, nó vẫn còn giá trị và vẫn xuất bản được.

---

# 6. Đề tài này KHÔNG phải là gì

Đây là phần quan trọng. Bốn cái "không" này đã bị vi phạm trong các bản thảo trước của dự án,
và vi phạm chúng là cách nhanh nhất để bị bác.

| ❌ KHÔNG phải | ✅ Thực tế là |
|---|---|
| **Cơ chế thực thi (enforcement mechanism)** | Nó **không chặn** gì cả. Nó là công cụ **pháp y** (forensic), sau sự việc. `Fides` (arXiv `2505.23643`) mới là công cụ IFC hình thức — và bài đó tự nói giới hạn của nó: *"dependency complexity does not scale"*. |
| **Một kết quả đã hoàn thành** | Chưa định lý nào được chứng minh. T1–T5 đều là **PROPOSED**. Prototype có ba lỗi F-01/F-02/F-03 đã biết. |
| **Một chỉ mục "đầu tiên"** của bất cứ thứ gì | Mọi thành phần đều đã có tiền lệ: *một phần* (GRAIL 2010), *động* (DAGGER 2013, SEA 2025), *ràng buộc nhãn* (Landmark 2017, DLCR 2022), *âm đúng đắn* (BFL cho đồ thị phẳng tĩnh, theo CSUR §5.1). Chỉ **tổ hợp** là mới. |
| **Một công cụ giám sát tác tử AI** | Các công cụ đó đã có: NeuroTaint, PACE, CaMeL, AgentArmor, Progent, VeriGuard, RoMA. Đề tài này là **tầng chỉ mục** trên đồ thị mà chúng cung cấp. |

**Ngoài ra, các tuyên bố bị cấm rõ ràng** (theo `NOVELTY_VERIFICATION_REPORT.md` §7 và
`RESOLVED_PROBLEMS.md`):

- ❌ "chỉ mục động có ràng buộc nhãn **đầu tiên**" — DLCR (2022) đã có.
- ❌ "chứng nhận vắng mặt cho khả đạt **đầu tiên**" — BFL đã có (đồ thị phẳng, tĩnh).
- ❌ "chỉ mục khả đạt một phần **đầu tiên**" — GRAIL (2010) đã có.
- ❌ "kết hợp đúng đắn và động **đầu tiên**" — BFL + DBL/SEA 2025.
- ❌ "không có công trình nào trước đó" — tìm kiếm theo tên đơn thuần **đã được chứng minh là
  không đáng tin**: danh sách 47 tài liệu gốc của dự án **bỏ sót 7 bài** trực tiếp liên quan
  (DAGGER, IFCA, Chen & Singh, DLQ, Dyck-CFL, Bulteau et al., M2HL) — tất cả chỉ lộ ra qua
  rà soát 404 truy vấn có hệ thống.

---

# 7. Lộ trình đọc cho người mới

Đọc theo thứ tự sau. Mỗi bước **không** yêu cầu bước trước.

### Bước 0 — Bắt đầu ở đây
`01_TONG_QUAN_DE_TAI.md` (tài liệu bạn đang đọc) → `02_BO_KHUNG_NGHIEN_CUU.md`

### Bước 1 — Nền toán (2–3 tuần, tự học)
`05_NEN_TANG_TOAN_HOC.md` → đặc biệt §12 (đường đi và khả đạt), §14 (khả đạt có ràng buộc nhãn),
§16 (đơn điệu), §18 (tính đúng đắn), §22 (khấu hao), §24 (diễn giải trừu tượng).

### Bước 2 — Mô hình và thuật toán (1 tuần)
`07_MO_HINH_VA_HUONG_THUAT_TOAN.md` — đặc biệt §7 (điều kiện `FRESH(s,P)`) và §9 (F-01/F-02/F-03).

### Bước 3 — Bảo mật (1 tuần)
`06_NEN_TANG_AI_SECURITY.md` — phần V (bảo đảm bảo mật), và cách đọc "bất đối xứng lỗi".

### Bước 4 — Tài liệu và khoảng trống (2–3 tuần)
`03_KHOANG_TRONG_VA_TINH_MOI.md` → `04_TONG_QUAN_TAI_LIEU.md` → `15_DANH_MUC_BAI_BAO_QUAN_TRONG.md` →
`22_DANH_MUC_TAI_LIEU_THAM_KHAO.md`

### Bước 5 — Phương pháp và quy trình (1 tuần)
`09_PHUONG_PHAP_NGHIEN_CRU.md` → `08_PHUONG_AN_DU_LIEU.md` → `23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md`

### Tài liệu nền (đọc song song, không bắt buộc theo thứ tự)

| Tài liệu | Nội dung |
|---|---|
| `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` | Khung nghiên cứu gốc (tiếng Anh) — **tài liệu gốc** |
| `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` | Quyết định CONDITIONAL GO + tiêu chí giết K1–K5 |
| `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` | Phân tích tính mới |
| `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` | 9 khoảng trống (GAP-01…GAP-09) |
| `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/RESOLVED_PROBLEMS.md` | 14 vấn đề **đã giải** — đọc để tránh tuyên bố sai |
| `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` | Ba bài quyết định + 10 lỗi thư mục đã tìm ra |

---

# 8. Bảng thuật ngữ Việt–Anh

Khoảng 40 mục. Dùng bảng này như từ điển tra cứu nhanh.

| # | Tiếng Việt | Tiếng Anh (mã định danh gốc) |
|---:|---|---|
| 1 | tác tử | agent |
| 2 | đồ thị nguồn gốc dữ liệu | provenance graph |
| 3 | tính khả đạt | reachability |
| 4 | chỉ mục | index |
| 5 | chỉ mục một phần | partial index |
| 6 | chỉ mục đầy đủ | complete index |
| 7 | âm tính giả | false negative |
| 8 | dương tính giả | false positive |
| 9 | chứng nhận vắng mặt | absence certificate |
| 10 | tính đúng đắn | soundness |
| 11 | khoảng trống nghiên cứu | research gap |
| 12 | bảng chữ cái nhãn | label alphabet |
| 13 | đường đi | path |
| 14 | bao đóng bắc cầu | transitive closure |
| 15 | đồ thị có hướng không chu trình | DAG (directed acyclic graph) |
| 16 | chỉ-chèn | append-only |
| 17 | nhãn cạnh | edge label |
| 18 | chính sách | policy |
| 19 | tập phản chuỗi | antichain |
| 20 | lưới | lattice |
| 21 | hạn gặp / hạn gị | meet / join |
| 22 | đơn điệu | monotonicity |
| 23 | nội xấp xỉ trên | sound over-approximation |
| 24 | bao đóng | closure operator |
| 25 | cây phủ | tree-cover |
| 26 | gán nhãn hai bước | 2-hop labeling |
| 27 | chỉ mục mốc | landmark index |
| 28 | tỉ lệ khả đạt | reachability ratio |
| 29 | phân rã chuỗi | chain decomposition |
| 30 | chi phí khấu hao | amortised cost |
| 31 | điểm hòa vốn | break-even point |
| 32 | tỉ lệ chứng nhận vắng mặt | CAR (Certified Absence Rate) |
| 33 | bộ chứng nhận vi sai | differential certification harness |
| 34 | kiểm soát luồng thông tin | information flow control (IFC) |
| 35 | phân tích ô nhiễm | taint analysis |
| 36 | nguồn / đích | source / sink |
| 37 | cơ sở tin cậy | trusted computing base (TCB) |
| 38 | mô hình đe dọa | threat model |
| 39 | độ trung thành mô hình | model fidelity |
| 40 | dấu vết thực thi | execution trace |

---

# 9. Vấn đề cần tác giả quyết định

Ghi lại ở đây, **không tự ý quyết**. Xem thêm `23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` §12.

| # | Vấn đề | Vì sao cần tác giả quyết | Lựa chọn |
|---|---|---|---|
| **VĐ-1** | Không có dataset nào đáp ứng đủ yêu cầu (GAP-05): 20 ứng viên được thăm dò, 7 truy cập được, **0** đạt; tất cả đều là *trajectory* lời gọi công cụ, không phải đồ thị nhân quả có nhãn cạnh và ground truth. | Đây là rủi ro **cấu trúc**, không phải lỗi tìm kiếm — tìm thêm cũng không đóng được. | (a) Chỉ DAG tổng hợp có nhãn (2–3 tuần, sàn đã cam kết); (b) thêm đường instrumentation tác tử (6–10 tuần); (c) cả hai — khuyến nghị (c) với (a) làm sàn trước. |
| **VĐ-2** | Chỉ sách `SUCCESS_CRITERIA.md` P8 ("không bao giờ tốn hơn brute force") **sai** (F-05): mọi chỉ mục đều có chi phí xây dựng. | Tiêu chí sai trong tiêu chí thành công là lỗi nghiêm trọng. | Thay bằng **điều kiện hòa vốn**: \(T_{\text{build}} + \sum_t c_{\text{update}}(t) + \lvert Q\rvert \cdot T_q < \lvert Q\rvert \cdot T_{\text{DFS}}\). Đề xuất: chấp nhận. |
| **VĐ-3** | Có **một** bài đọc tới hạn chưa làm: `Chen & Singh, ACM TODS 46(2):1–50, 2021`, DOI `10.1145/3451159` — toàn văn bị **trả phí** (ACM DL), không có bản OA hợp lệ. | Đây là THREAT-6 — nguy cơ lớn nhất còn lại đối với luận điểm lý thuyết. | (a) Mượn qua thư viện đại học; (b) yêu cầu luận văn thạc sĩ của SNU (cùng nhóm nghiên cứu) qua kênh bình thường. Đề xuất: (b). |
| **VĐ-4** | `IFCA` (ICDE 2023) mới chỉ có **metadata**, chưa đọc toàn văn; file `ifca-icde-2023.md` hiện **không có abstract**. | Một dòng trong bảng so sánh đang dựa trên giả định, trong đó có một tuyên bố độ phức tạp ("O(1)") chưa được kiểm chứng. | Viết lại file này theo danh tính đã xác minh, ghi rõ "không có ràng buộc nhãn", bỏ tuyên bố O(1). Đề xuất: chấp nhận. |

---

# Nguồn tham khảo

Tất cả đường dẫn tương đối so với thư mục gốc `AI_SECURITY_RESEARCH_2027/`.

## Tài liệu trong bộ khởi động (tiếng Việt)

- `14_RESEARCH_STARTER_KIT_VI/01_TONG_QUAN_DE_TAI.md` — tài liệu này
- `14_RESEARCH_STARTER_KIT_VI/02_BO_KHUNG_NGHIEN_CRU.md`
- `14_RESEARCH_STARTER_KIT_VI/03_KHOANG_TRONG_VA_TINH_MOI.md`
- `14_RESEARCH_STARTER_KIT_VI/04_TONG_QUAN_TAI_LIEU.md`
- `14_RESEARCH_STARTER_KIT_VI/05_NEN_TANG_TOAN_HOC.md`
- `14_RESEARCH_STARTER_KIT_VI/06_NEN_TANG_AI_SECURITY.md`
- `14_RESEARCH_STARTER_KIT_VI/07_MO_HINH_VA_HUONG_THUAT_TOAN.md`
- `14_RESEARCH_STARTER_KIT_VI/08_PHUONG_AN_DU_LIEU.md`
- `14_RESEARCH_STARTER_KIT_VI/09_PHUONG_PHAP_NGHIEN_CRU.md`
- `14_RESEARCH_STARTER_KIT_VI/15_DANH_MUC_BAI_BAO_QUAN_TRONG.md`
- `14_RESEARCH_STARTER_KIT_VI/22_DANH_MUC_TAI_LIEU_THAM_KHAO.md`
- `14_RESEARCH_STARTER_KIT_VI/23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md`

## Tài liệu nền của cơ sở nghiên cứu (tiếng Anh)

- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` — khung nghiên cứu gốc
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — quyết định CONDITIONAL GO, tiêu chí giết K1–K5
- `11_RESEARCH_FOUNDATION_AUDIT/08_RESEARCH_DIRECTIONS/RECOMMENDED_DIRECTION.md` — hướng được khuyến nghị, nhánh D-A/D-B/D-C/D-D
- `11_RESEARCH_FOUNDATION_AUDIT/08_RESEARCH_DIRECTIONS/ALTERNATIVE_DIRECTIONS.md` — các nhánh dự phòng
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` — phân tích tính mới, 5 thành phần C1–C5
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_THREATS.md` — 13 mối đe dọa THREAT-1…13
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/COUNTER_EVIDENCE.md` — 10 bằng chứng ngược CE-1…CE-10
- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` — GAP-01…GAP-09 kèm lớp bằng chứng
- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/RESOLVED_PROBLEMS.md` — RP-01…RP-14, 14 vấn đề đã giải
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` — 3 bài quyết định, 10 lỗi thư mục
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/KNOWLEDGE_MAP.md` — bản đồ phụ thuộc kiến thức
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/RESEARCH_EVOLUTION.md` — lịch sử 40 năm của lĩnh vực
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/PAPER_ANALYSIS_INDEX.md` — chỉ mục phân tích bài (T1/T2/T3)
- `11_RESEARCH_FOUNDATION_AUDIT/01_SEARCH_PROTOCOL/SLR_PROTOCOL.md` — giao thức rà soát PRISMA 2020
- `11_RESEARCH_FOUNDATION_AUDIT/01_SEARCH_PROTOCOL/PRISMA_FLOW.md` — lưu đồ PRISMA
- `11_RESEARCH_FOUNDATION_AUDIT/01_SEARCH_PROTOCOL/SCREENING_CRITERIA.md` — tiêu chí bao hồm/loại trừ
- `11_RESEARCH_FOUNDATION_AUDIT/02_Q1_Q2_COVERAGE/JOURNAL_COVERAGE_MATRIX.csv` — 117 tạp chí, 90 tạp chí Q1/Q2
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/REFERENCES.bib` — 900 mục thư mục

## Toàn văn bài báo trong kho (đã đọc)

- `_tools/papers/CSUR2026_Reachability_Survey_FULL.md` — khảo sát ACM Computing Surveys 2025/2026 (đã đọc toàn văn)
- `_tools/papers/DLCR_vldb2022.md` — DLCR, PVLDB 2022 (đã đọc toàn văn)
- `_tools/papers/IncrementalReachabilityIndex_SEA2025.md` — SEA 2025 (đã đọc toàn văn)
- `_tools/papers/NeuroTaint_2604.23374.md` — NeuroTaint (đã đọc toàn văn)
- `_tools/papers/PACE_2610.01349.md` — PACE (đã đọc toàn văn)
- `_tools/papers/Fides_IFC_2505.23643.md` — Fides (đã đọc toàn văn)
- `_tools/papers/decisive/RLC_ICDE2023_2203.08606v5.md` — Zhang et al., ICDE 2023 (đã đọc toàn văn)
- `_tools/papers/decisive/TTP_primitive_v0_1_Zenodo20786402.md` — TTP bản lý thuyết (đã đọc toàn văn)
- `_tools/papers/decisive/TTP_empirical_v0_1_Zenodo20793383.md` — TTP bản thực nghiệm (đã đọc toàn văn)
- `_tools/papers/decisive/TTP_companion_v0_3_Zenodo20838847.md` — TTP bản bổ trợ (đã đọc toàn văn)
- `_tools/papers/decisive/Chakraborty_Najafi_Satti_2021_NTNU_LCR_Indexing.md` — bản OA thay thế cho TODS 2021 (đã đọc toàn văn)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/grail-pvldb-2010.md` — GRAIL (đã đọc toàn văn)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/landmark-indexing-sigmod-2017.md` — Landmark (đã đọc toàn văn)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/p2h-pvldb-2020.md` — P2H+ (đã đọc toàn văn)
