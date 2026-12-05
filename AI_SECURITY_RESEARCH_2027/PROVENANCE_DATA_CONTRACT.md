# HỢP ĐỒNG DỮ LIỆU PROVENANCE — PROVENANCE DATA CONTRACT

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức giữ nguyên tiếng Anh.
>
> **Phạm vi:** `AI_SECURITY_RESEARCH_2027/` — chuẩn dữ liệu đầu vào cho nghiên cứu bảo mật AI Agent.
>
> **Cơ sở:** `15_Q1_RESEARCH_BLUEPRINT_VI/PHASE52_FORMAL_DEFINITIONS_VI.md` (D52-0..D52-16),
> `13_UNG_DUNG_AI_AGENT_SECURITY.md`, `06_EXPERIMENTS/DATASET_PLAN.md`,
> `06_EXPERIMENTS/REPRODUCIBILITY.md`, `14_RESEARCH_STARTER_KIT_VI/01_TONG_QUAN_DE_TAI.md` §4.3.
>
> **Trạng thái tài liệu này:** **HỢP ĐỒNG DỮ LIỆU ĐÃ KHÓA (v1.0) — nhưng các điểm còn bỏ ngỏ về mặt
> khoa học được đánh dấu `OPEN RESEARCH DECISION` và KHÔNG tự ý định nghĩa thay tác giả.**

---

## 0. Mục đích và cách đọc

### 0.1. Tại sao cần một hợp đồng dữ liệu

Đề tài này có một **đặc điểm cấu trúc** hiếm gặp: nó tuyên bố một tính đúng đắn (soundness) về
**đồ thị đầu vào**, chứ không phải về hệ thống thực. Vì vậy chất lượng của dữ liệu đầu vào
**không phải** là yếu tố phụ — nó là **tiền đề**. Một hợp đồng dữ liệu rõ ràng biến tiền đề đó
thành một danh sách kiểm tra có thể máy thực hiện.

### 0.2. Bốn câu hỏi mà hợp đồng này trả lời

| # | Câu hỏi | Mục |
|---|---|---|
| 1 | Dữ liệu đầu vào gồm **những gì**? | [§A](#a-phạm-vi-dữ-liệu) — [§B](#b-cấu-trúc-dữ-liệu) |
| 2 | Làm sao biết dữ liệu đầu vào **hợp lệ**? | [§C](#c-quy-tắc-tính-hợp-lệ) — [§E](#e-data-validation) |
| 3 | Soundness trên đồ thị đầu vào có kéo theo soundness của hệ thống thật không? | [§D](#d-provenance-completeness) |
| 4 | Dữ liệu đó được **quản trị** và **tái lập** ra sao? | [§F](#f-dataset-governance) — [§G](#g-ví-dụ-minh-họa) |

### 0.3. Nguyên tắc bất di bất dịch

| # | Nguyên tắc | Lý do |
|---|---|---|
| **PDC-1** | **Không** thay đổi bất kỳ định nghĩa toán học nào của Phase 52 | Hợp đồng dữ liệu là **tầng dưới** định nghĩa, không phải tầng thay thế |
| **PDC-2** | **Không** suy ra soundness của hệ thống AI Agent thực tế | Xem [§D](#d-provenance-completeness) — đây là ranh giới quan trọng nhất của tài liệu |
| **PDC-3** | **Không** tự ý định nghĩa cấu trúc dữ liệu mới khi vấn đề chưa được chốt về mặt khoa học | Mọi điểm đó được đánh dấu `OPEN RESEARCH DECISION` |
| **PDC-4** | **Không** tạo dữ liệu mẫu giả, không bịa kết quả | R-52.3, AD-6 |
| **PDC-5** | Mọi ví dụ trong [§G](#g-ví-dụ-minh-họa) phải **phù hợp Model A** và định nghĩa Phase 52 | Nếu không, ví dụ sẽ dạy sai |
| **PDC-6** | **Không** bao giờ tạo `PROVEN` | Định lý vẫn là `PROPOSED` |

### 0.4. Thuật ngữ — bốn tầng bảo đảm

Bốn tầng này **không tương đương**, và tài liệu này dùng chúng xuyên suốt.

| Tầng | Nội dung | Ai chịu trách nhiệm | Đề tài này đảm bảo? |
|---|---|---|---|
| **T1-ĐG** | **Soundness cấp đồ thị**: `FALSE` ⟹ không có đường đi thỏa trong đồ thị **đã quan sát** | Chỉ mục | **✓ Có** — *nếu T1 chứng minh được* |
| **T2-ĐG** | **Tính đầy đủ của provenance**: đồ thị đã quan sát chứa **mọi** phụ thuộc thật | Hệ thống ghi log | **✗ Không** — hợp đồng này chỉ **kiểm tra được**, không **bảo đảm được** |
| **T3-CS** | **Tính đúng đắn của chính sách**: chính sách diễn đạt đúng ý muốn bảo mật | Người thiết kế chính sách | **✗ Không** |
| **T4-HS** | **An toàn hệ thống**: agent không bị ảnh hưởng bởi bất kỳ tấn công nào | Toàn hệ thống | **✗ Không** |

---

# A. Phạm vi dữ liệu

## A.1. Đối tượng toán học

Dữ liệu đầu vào là một **đồ thị có hướng, có nhãn cạnh**:

\[
G_t = (V_t,\ E_t,\ \lambda_t), \qquad \lambda_t : E_t \to \mathcal{L}
\]

| Thành phần | Ký hiệu | Ý nghĩa |
|---|---|---|
| **Đồ thị** | \(G_t\) | Đồ thị quan sát tại thời điểm \(t\) |
| **Tập đỉnh** | \(V_t\) | Mỗi đỉnh là **một bước thực thi** của tác tử AI |
| **Tập cạnh** | \(E_t \subseteq V_t \times V_t\) | Quan hệ **phụ thuộc nhân quả**: \(u \to v\) nghĩa là *sự thực thi của \(v\) phụ thuộc nhân quả vào \(u\)* |
| **Hàm gán nhãn** | \(\lambda_t\) | Gán cho mỗi cạnh một **nhãn** mô tả tính chất của dòng thông tin đi qua cạnh đó |
| **Bảng chữ cái nhãn** | \(\mathcal{L}\), \(\sigma = \lvert\mathcal{L}\rvert\) | Tập hữu hạn các nhãn; là **tham số độc lập** xuất hiện trong mọi ràng buộc về không gian |

**Điều kiện cấu trúc bắt buộc:**

| Mã | Điều kiện | Nguồn |
|---|---|---|
| **AG-1** | \(G_t\) **không** chứa chu trình có hướng (DAG) | D52-1…D52-2, `03_` §1.1 |
| **AG-2** | \(\mathcal{L}\) **hữu hạn**, \(\sigma = \lvert\mathcal{L}\rvert \ge 1\) | D52-4, `03_` §1.1 |
| **AG-3** | Mô hình cập nhật **U1**: chèn đỉnh mới theo thứ tự tôpô; **không** xoá cạnh; **không** đổi nhãn cạnh | D52-0 |

## A.2. Node — đỉnh

Mỗi đỉnh đại diện cho **một bước thực thi** (execution step) của tác tử AI. Các loại đỉnh được
dùng trong ứng dụng (`13_` §2.1):

| Mã | Loại đỉnh | Ví dụ | Ghi chú |
|---|---|---|---|
| **ND-1** | **Nguồn** (source) | Tool output, web fetch, user message | Điểm bắt đầu luồng thông tin |
| **ND-2** | **Bước tác tử** (agent step) | Một lần gọi LLM, một quyết định chọn tool | Mỗi bước = một đỉnh mới → khớp U1 |
| **ND-3** | **Tool call** | `read_file`, `search`, `http_get` | Cạnh vào mang nhãn loại tool |
| **ND-4** | **Cây con** (subtree) | Nội dung một thư mục, một response | Nhãn phản ánh **mức độ nhạy cảm** |
| **ND-5** | **Sink** | `write_file`, `send_email`, `http_post` | Đích cần giám sát |
| **ND-6** | **Biến đổi** (transform) | Parse JSON, decode, decrypt | Nhãn phản ánh **mức độ bảo toàn** |

**Vai trò nguồn/sink** (`source`/`sink`) là thứ **định nghĩa các truy vấn bảo mật** — xem [§A.7](#a7-truy-vấn-bảo-mật).

## A.3. Edge — cạnh

Cạnh \((u, v, \lambda)\) nghĩa là: **thông tin tại \(u\) đã đóng góp vào \(v\)**, và nhãn \(\lambda\)
mô tả **tính chất** của dòng thông tin đó.

**Quy tắc gán nhãn** (`13_` §2.3) — đây là **giả định A6**, có vai trò lớn:

| Mã | Quy tắc | Trạng thái |
|---|---|---|
| **LG-1** | Nhãn của cạnh = **mức nhạy cảm cao nhất** trong số các nguồn đóng góp | `VERIFIED FACT` — quy ước chuẩn trong taint tracking |
| **LG-2** | Nhãn **không bao giờ giảm** dọc đường đi (monotone) | Quy ước |
| **LG-3** | `sanitized` là nhãn đặc biệt làm giảm mức — nhưng việc sanitize **được ghi lại như một nút riêng**, không phải bằng cách đổi nhãn cạnh | Quan trọng — xem [§A.3.1](#a31-vi-sao-sanitized-phai-la-nut) |
| **LG-4** | Nhãn cạnh **bất biến** sau khi gán | Khớp giả thiết AS-3 của T1 |

### A.3.1. Vì sao `sanitized` phải là nút, không phải đổi nhãn

Nếu một cạnh `pii` bị đổi thành `sanitized`, thì **bất biến nhãn (AS-3) bị phá**, và T1 không
áp dụng được. Giải pháp: biểu diễn sanitize như một **nút biến đổi**:

```
  u --pii--> v_sanitize --sanitized--> w
```

Khi đó nhãn cạnh vẫn bất biến, và đồ thị vẫn DAG.

> **Đây là một lựa chọn thiết kế có hệ quả** và phải được nêu trong bài báo: nó làm giảm **khả
> năng chứng nhận âm tính** trong một số chính sách.

## A.4. Label — nhãn

### A.4.1. Bảng chữ cái nhãn chuẩn của khung

Bảng nhãn dùng cho ví dụ trong toàn bộ khung Phase 52 (D52-0 §0.2) là:

\[
\mathcal{L} = \{\texttt{public},\ \texttt{pii},\ \texttt{secret}\}, \qquad \sigma = 3
\]

### A.4.2. Bảng nhãn mở rộng của ứng dụng AI Agent

`13_` §2.2 liệt kê 9 nhãn cạnh:

| # | Nhãn | Nghĩa | Ví dụ |
|---|---|---|---|
| 1 | `public` | Thông tin công khai, không nhạy cảm | Wikipedia, tài liệu công khai |
| 2 | `internal` | Nội bộ tổ chức | Log nội bộ, config |
| 3 | `pii` | Chứa dữ liệu định danh cá nhân | Tên, email, mã số |
| 4 | `credential` | Chứa bí mật | Khóa API, mật khẩu, token |
| 5 | `secret_customer` | Bí mật khách hàng | Dữ liệu hợp đồng |
| 6 | `code` | Mã nguồn | File `.py`, `.ts` |
| 7 | `tainted` | Đã bị nhiễm bởi nguồn không tin cậy | Output của tool không tin cậy |
| 8 | `sanitized` | Đã được làm sạch | Sau khi redact PII |
| 9 | `derived` | Tính toán từ nguồn khác | Tổng hợp dữ liệu |

> **Lưu ý về tính nhất quán:** bảng 9 nhãn này thuộc **tầng ứng dụng**; bảng 3 nhãn
> \(\{\texttt{public},\texttt{pii},\texttt{secret}\}\) thuộc **tầng định nghĩa** và được dùng cho
> **mọi ví dụ hình thức**. Hợp đồng này **giữ cả hai**, và quy định rõ tầng nào dùng ở đâu
> ([§B.9](#b9-quy-uoc-ve-bang-nhan)).

### A.4.3. Nhãn dùng trong bộ sinh dữ liệu thực nghiệm

`06_EXPERIMENTS/DATASET_PLAN.md` §2.1 dùng một bộ nhãn khác, thiên về vai trò truyền dữ liệu:

| Nhãn | Nghĩa | Mang taint theo chính sách mặc định? |
|---|---|---|
| `read_doc` | Kết quả truy xuất / web-fetch / đọc file | **Có** |
| `read_msg` | Tin nhắn đến / e-mail / chat | **Có** |
| `mem_read` | Đọc từ bộ nhớ bền vững | **Có** |
| `mem_write` | Ghi vào bộ nhớ bền vững | Không (mang dữ liệu) |
| `tool_out` | Output của tool không tin cậy có tác dụng phụ | Theo chính sách |
| `derive` | Suy luận mô hình trên ngữ cảnh trước | Mang dữ liệu |
| `arg` | Đối số truyền giữa các tool call | Mang dữ liệu |
| `self` | Hành động trước đó của chính tác tử | Không |

⇒ \(k = 8\) cho cấu hình chuẩn; quét tại \(k \in \{2, 4, 8, 16\}\).

## A.5. Quan hệ phụ thuộc — dependency

Đây là **thành phần quan trọng nhất** của hợp đồng, vì nó là nơi mà điều kiện tiên quyết T2-ĐG
sống hoặc chết.

### A.5.1. Ba cơ chế sinh dependency

| Mã | Cơ chế | Mô tả |
|---|---|---|
| **DEP-1** | **Giá trị trả về** | \(e_i\) tạo ra giá trị mà \(e_j\) tiêu thụ |
| **DEP-2** | **Đọc/ghi bộ nhớ** | \(e_i\) ghi vào một vị trí bộ nhớ/trạng thái mà \(e_j\) đọc |
| **DEP-3** | **Kế thừa điều khiển** | \(e_j\) là người kế thừa điều khiển của \(e_i\) (control-flow successor) |

### A.5.2. Quy tắc suy luận R-INF (cho trace không ghi cạnh tường minh)

Đây là quy tắc **duy nhất** được phép dùng khi dữ liệu thô chỉ ghi *chuỗi hành động*, chứ không
phải đồ thị nhân quả tường minh (`DATASET_PLAN.md` §1, "Extraction problem").

> **Rule R-INF (suy luận nhân quả bảo thủ).** Với các sự kiện \(e_i \prec e_j\) trong trace, thêm
> cạnh \(e_i \to e_j\) với nhãn \(\ell(\text{context})\) **nếu**:
>
> 1. \(e_i\) tạo ra giá trị mà \(e_j\) tiêu thụ, **hoặc**
> 2. \(e_i\) ghi vào một vị trí bộ nhớ/trạng thái mà \(e_j\) đọc, **hoặc**
> 3. \(e_i \to e_j\) là **người kế thừa điều khiển** (control-flow successor) **và** không có sự kiện
>    trung gian nào tiêu thụ output của \(e_i\).

### A.5.3. Bắt buộc: dùng **xấp xấp trên** (over-approximation)

> **Đây là quy tắc an toàn, không phải lựa chọn thẩm mỹ.**

| Hướng | Hệ quả | Đánh giá |
|---|---|---|
| **Xấp xấp trên** (thêm cạnh không có thật) | Truy vấn khả đạt **dễ** trả lời đúng hơn → tỉ lệ chứng nhận vắng mặt bị **đánh giá thấp** → phương pháp **có vẻ** kém hơn thực tế | **Chấp nhận được** (bảo thủ) |
| **Xấp xấp dưới** (bỏ sót cạnh có thật) | Chứng nhận vắng mặt bị **sai** → **không sound** | **Không chấp nhận được** |

⇒ **Bắt buộc:** dùng quy tắc xấp xấp trên, **và** báo cáo **độ nhạy** kết quả với 2–3 quy tắc
suy luận thay thế.

### A.5.4. Nguồn gốc sự thật độc lập (ground truth) — D2

Instrumentation tự ghi là **nguồn sự thật** cho đồ thị nhân quả — **không cần suy luận**, và điều này
loại bỏ điểm yếu chính của D1.

| Mã | Sự kiện | Được ghi lại |
|---|---|---|
| **EV-1** | Lời gọi tool | source, sink, arguments |
| **EV-2** | Kết quả tool | toàn bộ |
| **EV-3** | Đọc/ghi bộ nhớ | toàn bộ |
| **EV-4** | Lần sinh LLM | toàn bộ |
| **EV-5** | **Phụ thuộc dữ liệu tường minh** giữa chúng | toàn bộ |

### A.5.5. Yêu cầu độ bao phủ (coverage)

> **`OPEN RESEARCH DECISION` — PDCD-01:** Ngưỡng bắt buộc cho **recall** của cơ chế ghi log
> (tức tỉ lệ phụ thuộc thật bị ghi lại so với tổng số phụ thuộc thật) **chưa được chốt**.
>
> - **Vì sao chưa chốt:** đây là ngưỡng định lượng cho **T2-ĐG** — tầng mà đề tài **không** bảo
>   đảm. Chốt một ngưỡng mà không có cơ sở đo sẽ biến một điều kiện tiên quyết thành một tuyên bố
>   không kiểm chứng được.
> - **Bằng chứng tham chiếu:** TTP (Byrd 2026) đo được recall chéo phiên giảm từ **100 % → 3 %**
>   khi phụ thuộc đi qua ranh giới phiên mà không được đọc lại. Đây là **mốc thực nghiệm** để
>   so sánh, **không phải** ngưỡng của đề tài.
> - **Việc tác giả phải làm:** đo recall trên workload cụ thể (bước 4 trong `13_` §9), rồi chốt
>   ngưỡng ở `OPEN RESEARCH DECISION` tương ứng.

## A.6. Event — sự kiện

Sự kiện là **đơn vị thời gian** gốc. Mỗi đỉnh phải ánh xạ tới **một hoặc nhiều** sự kiện.

| Mã | Trường | Ràng buộc |
|---|---|---|
| **EVT-1** | `event_id` | Định danh duy nhất, ổn định giữa các lần chạy |
| **EVT-2** | `timestamp` | Thời điểm xảy ra; **monotone** theo thứ tự chèn |
| **EVT-3** | `kind` | Xem [§A.6.1](#a61-các-loại-sự-kiện) |
| **EVT-4** | `parent` | Sự kiện cha (nếu có) — dùng để suy ra **thứ tự tôpô** |
| **EVT-5** | `tool` | Tên công cụ (nếu `kind = tool_call`) |
| **EVT-6** | `role` | `source` / `sink` / `tool_call` / `tool_result` / `mem_read` / `mem_write` / `llm_gen` / `internal` |

### A.6.1. Các loại sự kiện

| Loại | Ý nghĩa | Sinh đỉnh? |
|---|---|---|
| `tool_call` | Tác tử gọi một công cụ | ✓ |
| `tool_result` | Công cụ trả kết quả | ✓ (nếu là nguồn dữ liệu) |
| `mem_read` | Đọc bộ nhớ bền vững | ✓ |
| `mem_write` | Ghi bộ nhớ bền vững | ✓ |
| `llm_gen` | Một lần sinh nội dung của LLM | ✓ |
| `internal` | Bước nội bộ không mang dữ liệu | Theo thiết kế |

### A.6.2. Tool call — lời gọi công cụ

Lời gọi công cụ là một **đỉnh** (ND-3) với hai đặc trưng bắt buộc:

| Mã | Yêu cầu |
|---|---|
| **TC-1** | **Có** nhãn cạnh vào — nhãn phản ánh loại dữ liệu mà công cụ nhận |
| **TC-2** | **Có** nhãn cạnh ra — nhãn phản ánh loại dữ liệu mà công cụ trả về |
| **TC-3** | `sink` phải được gắn **rõ ràng** nếu lời gọi nằm trong tập sink của chính sách |

> **Lưu ý:** công cụ **không tin cậy** vẫn phải được ghi như một nút bình thường — đó là **AT-1**
> (nội dung không tin cậy), **không phải** AT-2 (công cụ bị thỏa hiệp). Xem [§D.4](#d4-tác-nhân-cổ-định).

## A.7. Truy vấn bảo mật

Một truy vấn là bộ ba:

\[
Q = (s,\ t,\ \mathcal{P}), \qquad s, t \in V_t, \qquad \mathcal{P} \subseteq 2^{\mathcal{L}}
\]

trong đó \(\mathcal{P}\) là **họ chính sách** — mỗi \(P \in \mathcal{P}\) là một tập nhãn **được
phép**.

**Ngữ nghĩa Model A** (D52-7, D52-8):

\[
\operatorname{Reach}_A(s,t,P) \;\iff\; \exists\, \pi \text{ không rỗng}: s\rightsquigarrow t \text{ trong } G_t \text{ với } \Lambda(\pi) \sqsubseteq P
\]

| Loại truy vấn | Định nghĩa | Ý nghĩa thực tế |
|---|---|---|
| **Dương tính** | \(\exists\, P \in \mathcal{P},\ \operatorname{Reach}_A(s,t,P)\) | Có ít nhất một tập nhãn được phép mà đường đi thỏa |
| **Âm tính** | \(\nexists\, P \in \mathcal{P},\ \operatorname{Reach}_A(s,t,P)\) | Không tập nhãn được phép nào có đường đi thỏa |

**Ba giá trị trả lời** (`03_` §2.1):

```
true      ⟺  ∃ path s ⇝ t có Λ(π) ⊆ P cho P ∈ P
false     ⟺  ¬∃ path s ⇝ t có Λ(π) ⊆ P cho P ∈ P     [CHỨNG NHẬN]
unknown   ⟺  không cái nào được chỉ mục xác lập
```

## A.8. Policy version — phiên bản chính sách

Mỗi chính sách được gắn một **phiên bản** để theo dõi thay đổi.

| Mã | Trường | Ràng buộc |
|---|---|---|
| **PV-1** | `policy_id` | Định danh chính sách |
| **PV-2** | `policy_version` | Chuỗi phiên bản tăng đơn điệu |
| **PV-3** | `effective_at` | Thời điểm chính sách có hiệu lực |
| **PV-4** | `allowed_label_sets` | Danh sách các tập nhãn được phép \(P \in \mathcal{P}\) |
| **PV-5** | `label_alphabet_ref` | Tham chiếu tới bảng chữ cái nhãn được dùng |

> **Quan trọng — T1 giả thiết AS-4:** chính sách phải **cố định** trong suốt đời đỉnh chỉ mục.
> T1 giả thiết \(\mathcal{P}\) là chính sách cố định; chính sách đổi giữa các truy vấn là **Q-1**
> trong `07_` §7. Nếu thay đổi chính sách, **đánh giá lại vị từ `FRESH`** vì `FRESH` là hàm của
> chính sách (D52-14).

## A.9. Graph snapshot — ảnh chụp đồ thị

Mỗi lần truy vấn được đánh giá trên **một ảnh chụp cụ thể** của đồ thị.

| Mã | Trường | Ràng buộc |
|---|---|---|
| **SN-1** | `snapshot_id` | Định danh ảnh chụp |
| **SN-2** | `epoch` | Xem [§A.10](#a10-epoch) |
| **SN-3** | `graph_digest` | SHA-256 của biểu diễn chuẩn hoá (xem [§B.11](#b11-biểu-diễn-chuẩn-hoá)) |
| **SN-4** | `node_count`, `edge_count` | Số đỉnh / số cạnh |
| **SN-5** | `policy_ref` | Phiên bản chính sách áp dụng cho ảnh chụp này |
| **SN-6** | `label_alphabet_ref` | Bảng chữ cái nhãn áp dụng |

## A.10. Epoch

**Epoch** là thời điểm chèn của một đỉnh — ký hiệu \(\tau(v)\) (D52-0, D52-14).

| Mã | Trường | Ràng buộc |
|---|---|---|
| **EP-1** | `epoch` | Số nguyên \(\ge 1\), tăng đơn điệu theo thứ tự chèn |
| **EP-2** | `insert_order` | Thứ tự chèn thực tế — **phải là thứ tự tôpô** của đồ thị tại thời điểm chèn |
| **EP-3** | `node_id` | Định danh đỉnh, **ổn định** qua các ảnh chụp |

**Đuôi epoch** (`tail`):

\[
\mathrm{tail}(s,t) = (v_i : \tau(s) < \tau(v_i) \le t)
\]

Đây là cấu trúc mà vị từ `FRESH` dựa vào (D52-14) — xem [§C.6](#c6-cách-kiểm-tra-fresh).

## A.11. Freshness — tính tươi

Tính tươi là **điều kiện** để một kết luận `FALSE` còn có hiệu lực.

> **Định nghĩa (D52-14).** Với truy vấn \(Q=(s,t,\mathcal{P})\), thời điểm hiện tại \(t\), và log
> chèn \(\log=(v_1,\dots,v_n)\), vị từ \(\mathrm{FRESH}(s,\mathcal{P},t,\log)\) là **sound** nếu:
>
> \[
> \mathrm{FRESH}(s,\mathcal{P},t,\log) \;\Longrightarrow\;
> \nexists\, \pi: s\rightsquigarrow t \text{ trong } G_t \setminus G_{\tau(s)}
> \text{ với } \Lambda(\pi)\sqsubseteq P \text{ cho } P\in\mathcal{P}
> \]

**Ba yêu cầu** của `FRESH` (P5):

| # | Yêu cầu | Ý nghĩa |
|---|---|---|
| 1 | **Sound** | Điều kiện trong hộp ở trên |
| 2 | **Checkable** | Tính được trong \(O(\lvert\mathrm{tail}(s,t)\rvert\cdot\mathrm{polylog}\,n)\) hoặc \(O(1)\) |
| 3 | **Policy-relative** | Là hàm của \((s,\mathcal{P},\log)\), **không chỉ** của đồ thị |

**Ba trạng thái thực tế** mà dữ liệu phải biểu diễn được:

| Mã | Trạng thái | Nghĩa |
|---|---|---|
| **FR-1** | `FRESH` | Không có đường đi mới nào thỏa → kết luận `FALSE` dựa trên tóm tắt là hợp lệ |
| **FR-2** | `STALE` | Có đường đi mới **có thể** thỏa → phải trả `UNKNOWN` hoặc fallback |
| **FR-3** | `UNKNOWN` | Chưa xác định được → phải trả `UNKNOWN` |

> **Bằng chứng máy về tính bắt buộc:** không có `FRESH` → **101 404 / 492 552** cặp cho kết quả
> `FALSE` **sai** (PO52-P4b, CE-1). Đây là lý do `FRESH` là **giả thiết**, không phải chi tiết kỹ thuật.

## A.12. Bảng tra nhanh — phạm vi dữ liệu

| # | Mục | Mã | Mục | Mã |
|---|---|---|---|---|
| 1 | Đồ thị có hướng | AG-1 | Policy version | A.8 |
| 2 | Node | A.2 | Graph snapshot | A.9 |
| 3 | Edge | A.3 | Epoch | A.10 |
| 4 | Label | A.4 | Freshness | A.11 |
| 5 | Quan hệ phụ thuộc | A.5 | Tool call | A.6.2 |
| 6 | Event | A.6 | Truy vấn bảo mật | A.7 |

---

# B. Cấu trúc dữ liệu

## B.1. Quy ước chung

| Quy ước | Nội dung |
|---|---|
| **Định dạng chuẩn** | JSON (UTF-8, không BOM), hoặc CSV nếu phẳng |
| **Mã hoá** | UTF-8, escape không dùng ASCII |
| **Thứ tự trường** | Cố định theo bảng dưới — **bắt buộc** để hash ổn định |
| **Trường bắt buộc** | Không được bỏ; nếu không áp dụng thì đặt `null` (JSON) hoặc rỗng (CSV) |
| **Đơn vị thời gian** | Milliseconds kể từ Unix epoch, **UTC** |
| **Định danh** | Chuỗi, ổn định giữa các lần chạy, không chứa ký tự điều khiển |

## B.2. Schema — Graph

| Trường | Kiểu | Bắt buộc? | Ý nghĩa | Ràng buộc hợp lệ | Cách kiểm tra |
|---|---|---|---|---|---|
| `graph_id` | string | **Bắt buộc** | Định danh đồ thị | Không rỗng, duy nhất trong tập | So khớp tập hợp |
| `schema_version` | string | **Bắt buộc** | Phiên bản schema | Khớp `major.minor` đã biết | So khớp whitelist |
| `created_at` | integer (ms) | **Bắt buộc** | Thời điểm tạo | \(\ge 0\) | Kiểm tra miền |
| `label_alphabet` | array\<string\> | **Bắt buộc** | Bảng chữ cái nhãn \(\mathcal{L}\) | Rỗng **không** được phép (\(\sigma\ge1\)); không trùng lặp | `LAB-1`, `LAB-2` |
| `nodes` | array\<Node\> | **Bắt buộc** | Tập đỉnh | Không rỗng; `node_id` duy nhất | `REF-1`, `DAG-1` |
| `edges` | array\<Edge\> | **Bắt buộc** | Tập cạnh | Mọi `from`/`to` phải có trong `nodes` | `REF-2`, `DAG-2` |
| `events` | array\<Event\> | Tùy chọn | Sự kiện gốc | `event_id` duy nhất | `REF-3` |
| `insert_log` | array\<string\> | **Bắt buộc** | Log chèn U1 \((v_1,\dots,v_n)\) | Phải là **thứ tự tôpô**; chứa đúng các đỉnh | `U1-1`, `U1-2` |
| `policy_states` | array\<PolicyState\> | Tùy chọn | Trạng thái chính sách | `policy_ref` hợp lệ | `POL-1` |
| `snapshot` | object | Tùy chọn | Thông tin ảnh chụp | Xem [§B.8](#b8-schema--graph-snapshot) | `SN-*` |
| `provenance_meta` | object | Tùy chọn | Siêu dữ liệu nguồn | Xem [§B.12](#b12-siêu-dữ-liệu-provenance-meta) | `META-*` |

## B.3. Schema — Node

| Trường | Kiểu | Bắt buộc? | Ý nghĩa | Ràng buộc hợp lệ | Cách kiểm tra |
|---|---|---|---|---|---|
| `node_id` | string | **Bắt buộc** | Định danh đỉnh | Duy nhất trong `nodes` | `REF-1` |
| `role` | enum | **Bắt buộc** | Vai trò đỉnh | ∈ {`source`,`sink`,`tool_call`,`tool_result`,`mem_read`,`mem_write`,`llm_gen`,`internal`} | `NODE-1` |
| `name` | string | Tùy chọn | Tên thao tác | Không rỗng nếu `role` = `tool_call` | `NODE-2` |
| `epoch` | integer | **Bắt buộc** | Epoch chèn \(\tau(v)\) | \(\ge 1\); tăng đơn điệu theo `insert_log` | `EP-1`, `U1-2` |
| `event_ids` | array\<string\> | Tùy chọn | Sự kiện gốc ánh xạ tới | Mọi id phải có trong `events` | `REF-3` |
| `timestamp` | integer (ms) | Tùy chọn | Thời điểm thực thi | \(\ge 0\); không giảm theo epoch | `TIME-2` |
| `label` | string | Tùy chọn | Nhãn của đỉnh (nếu là nút biến đổi) | ∈ `label_alphabet` | `LAB-3` |
| `tool` | string | Tùy chọn | Công cụ được gọi | Không rỗng nếu `role` = `tool_call` | `NODE-2` |

## B.4. Schema — Edge

| Trường | Kiểu | Bắt buộc? | Ý nghĩa | Ràng buộc hợp lệ | Cách kiểm tra |
|---|---|---|---|---|---|
| `from` | string | **Bắt buộc** | Đỉnh nguồn | Phải có trong `nodes` | `REF-2` |
| `to` | string | **Bắt buộc** | Đỉnh đích | Phải có trong `nodes` | `REF-2` |
| `label` | string | **Bắt buộc** | Nhãn cạnh \(\lambda(u,v)\) | ∈ `label_alphabet` | `LAB-3` |
| `event_id` | string | Tùy chọn | Sự kiện sinh cạnh | Phải có trong `events` | `REF-3` |
| `dep_kind` | enum | **Bắt buộc** | Cơ chế phụ thuộc | ∈ {`return_value`, `memory`, `control_flow`} | `DEP-1` |
| `inferred` | boolean | **Bắt buộc** | Cạnh suy luận hay ghi tường minh | Mặc định `false` | `DEP-2` |
| `inference_rule` | string | Tùy chọn | Quy tắc suy luận đã dùng | Bắt buộc nếu `inferred = true` | `DEP-2` |
| `policy_version` | string | Tùy chọn | Phiên bản chính sách tại thời điểm gán nhãn | Phải khớp `policy_states` | `POL-1` |
| `label_assigned_at` | integer (ms) | Tùy chọn | Thời điểm gán nhãn | \(\ge 0\) | `TIME-3` |

> **`dep_kind` và `inferred` là hai trường bắt buộc vì lý do khoa học:** chúng cho phép đo
> **tỉ lệ phụ thuộc bị bỏ sót** — tức phần của [§D.3](#d3-provenance-missing) mà máy có thể đo được.

## B.5. Schema — Event

| Trường | Kiểu | Bắt buộc? | Ý nghĩa | Ràng buộc hợp lệ | Cách kiểm tra |
|---|---|---|---|---|---|
| `event_id` | string | **Bắt buộc** | Định danh sự kiện | Duy nhất | `REF-3` |
| `kind` | enum | **Bắt buộc** | Loại sự kiện | Xem [§A.6.1](#a61-các-loại-sự-kiện) | `EVT-1` |
| `timestamp` | integer (ms) | **Bắt buộc** | Thời điểm xảy ra | \(\ge 0\) | `TIME-1` |
| `parent` | string | Tùy chọn | Sự kiện cha | Phải có trong `events`; không tạo chu trình | `EVT-2` |
| `tool` | string | Tùy chọn | Tên công cụ | Không rỗng nếu `kind = tool_call` | `EVT-3` |
| `episode_id` | string | Tùy chọn | Định danh episode | — | — |
| `payload_digest` | string | Tùy chọn | Hash nội dung | SHA-256 hex; **không** lưu payload thô | `PRIV-2` |

> **Không** lưu payload thô của sự kiện trong đồ thị provenance — xem [§F.4](#f4-bảo-vệ-thông-tin-cá-nhân).

## B.6. Schema — Label

Nhãn được lưu dưới dạng **chuỗi**, nhưng hợp đồng quy định thêm một **bảng nhãn** để tránh
trùng lặp và đảm bảo tính nhất quán giữa các tập dữ liệu.

| Trường | Kiểu | Bắt buộc? | Ý nghĩa | Ràng buộc hợp lệ | Cách kiểm tra |
|---|---|---|---|---|---|
| `label` | string | **Bắt buộc** | Tên nhãn | ∈ `label_alphabet`; không rỗng | `LAB-3` |
| `description` | string | Tùy chọn | Mô tả ngữ nghĩa | — | — |
| `sensitivity_rank` | integer | Tùy chọn | Thứ bậc độ nhạy cảm | \(\ge 0\); dùng cho LG-1 (max) | `LAB-4` |
| `taint_bearing` | boolean | Tùy chọn | Có mang taint theo chính sách mặc định | — | `LAB-5` |

**Bảng nhãn tham chiếu** (`labels` trong `provenance_meta`): ánh xạ `label` → metadata. Bắt buộc
khi `label_alphabet` khác bảng chuẩn của khung.

## B.7. Schema — Policy state

| Trường | Kiểu | Bắt buộc? | Ý nghĩa | Ràng buộc hợp lệ | Cách kiểm tra |
|---|---|---|---|---|---|
| `policy_id` | string | **Bắt buộc** | Định danh chính sách | Không rỗng | `POL-1` |
| `policy_version` | string | **Bắt buộc** | Phiên bản | Tăng đơn điệu theo `effective_at` | `POL-2` |
| `effective_at` | integer (ms) | **Bắt buộc** | Thời điểm hiệu lực | \(\ge 0\) | `POL-3` |
| `allowed_label_sets` | array\<array\<string\>\> | **Bắt buộc** | Họ chính sách \(\mathcal{P}\) | Mỗi tập là tập con của `label_alphabet`; có thể rỗng (không phải lỗi) | `POL-4`, `LAB-6` |
| `label_alphabet_ref` | string | **Bắt buộc** | Bảng chữ cái nhãn dùng | Khớp `label_alphabet` | `POL-5` |
| `description` | string | Tùy chọn | Mô tả chính sách | — | — |
| `digest` | string | **Bắt buộc** | Hash nội dung chính sách | SHA-256 hex | `POL-6` |

> **Ghi chú về `allowed_label_sets` rỗng:** \(\mathcal{P} = \emptyset\) là trường hợp hợp lệ — mọi
> truy vấn trả `FALSE` (CEA-4, E-3). Tương tự, một tập rỗng \(\{\emptyset\}\) bên trong
> `allowed_label_sets` cũng hợp lệ (E-2): không đường đi không rỗng nào thỏa.

## B.8. Schema — Graph snapshot

| Trường | Kiểu | Bắt buộc? | Ý nghĩa | Ràng buộc hợp lệ | Cách kiểm tra |
|---|---|---|---|---|---|
| `snapshot_id` | string | **Bắt buộc** | Định danh ảnh chụp | Duy nhất | `SN-1` |
| `epoch` | integer | **Bắt buộc** | Epoch của ảnh chụp | \(\ge 1\); khớp epoch lớn nhất trong `nodes` | `SN-2` |
| `graph_digest` | string | **Bắt buộc** | Hash đồ thị | SHA-256 hex; tính theo [§B.11](#b11-biểu-diễn-chuẩn-hoá) | `SN-3`, `REPRO-1` |
| `node_count` | integer | **Bắt buộc** | Số đỉnh | \(= \lvert\texttt{nodes}\rvert\) | `SN-4` |
| `edge_count` | integer | **Bắt buộc** | Số cạnh | \(= \lvert\texttt{edges}\rvert\) | `SN-4` |
| `policy_ref` | string | **Bắt buộc** | Chính sách áp dụng | `policy_id` + `policy_version` hợp lệ | `POL-1` |
| `label_alphabet_ref` | string | **Bắt buộc** | Bảng nhãn áp dụng | Khớp `label_alphabet` | `POL-5` |
| `taken_at` | integer (ms) | Tùy chọn | Thời điểm chụp | \(\ge 0\) | `TIME-1` |

## B.9. Schema — Query

| Trường | Kiểu | Bắt buộc? | Ý nghĩa | Ràng buộc hợp lệ | Cách kiểm tra |
|---|---|---|---|---|---|
| `query_id` | string | **Bắt buộc** | Định danh truy vấn | Duy nhất | `Q-1` |
| `source` | string | **Bắt buộc** | Đỉnh nguồn \(s\) | Phải có trong `nodes` | `REF-4` |
| `target` | string | **Bắt buộc** | Đỉnh đích \(t\) | Phải có trong `nodes` | `REF-4` |
| `policy_ref` | string | **Bắt buộc** | Chính sách áp dụng | `policy_id` + `policy_version` | `POL-1` |
| `snapshot_ref` | string | **Bắt buộc** | Ảnh chụp áp dụng | Phải tồn tại | `SN-1` |
| `query_type` | enum | **Bắt buộc** | Loại truy vấn | ∈ {`positive`, `negative`} | `Q-2` |
| `expected_answer` | enum | Tùy chọn | Đáp án lời (ground truth) | ∈ {`true`,`false`,`unknown`} | `Q-3` |
| `class` | enum | Tùy chọn | Lớp truy vấn cho báo cáo phân tầng | Xem [§F.8](#f8-yêu-cầu-báo-cáo) | `Q-4` |

> **`expected_answer` là tuỳ chọn một cách có chủ đích.** Khi nó **có** mặt, nó là **ground truth**
> từ oracle — và khi đó mọi khác biệt với kết quả chỉ mục là một **lỗi đo được**. Khi nó **không**
> có mặt, truy vấn là **thăm dò** (exploratory) — và kết quả trả về **không** được dùng để đo lỗi.

## B.10. Schema — Negative certificate

Chứng nhận âm tính là **artefact** có thể kiểm chứng độc lập (D52-15).

| Trường | Kiểu | Bắt buộc? | Ý nghĩa | Ràng buộc hợp lệ | Cách kiểm tra |
|---|---|---|---|---|---|
| `cert_id` | string | **Bắt buộc** | Định danh chứng nhận | Duy nhất | `CERT-1` |
| `query_ref` | string | **Bắt buộc** | Truy vấn được chứng nhận | Phải tồn tại | `CERT-2` |
| `snapshot_ref` | string | **Bắt buộc** | Ảnh chụp | Phải tồn tại | `CERT-3` |
| `policy_ref` | string | **Bắt buộc** | Chính sách | Phải tồn tại | `CERT-3` |
| `summary_snapshot` | object | **Bắt buộc** | Ảnh chụp tóm tắt \(S[s]\) tại \(\tau(s)\) | Xem bảng con | `CERT-4` |
| `freshness_evidence` | object | **Bắt buộc** | Bằng chứng về `FRESH` | Xem bảng con | `CERT-5` |
| `verifier` | object | **Bắt buộc** | Thông tin kiểm chứng | Xem bảng con | `CERT-6` |

**`summary_snapshot`:**

| Trường | Kiểu | Bắt buộc? | Ý nghĩa | Ràng buộc hợp lệ | Cách kiểm tra |
|---|---|---|---|---|---|
| `node_id` | string | **Bắt buộc** | Đỉnh mà tóm tắt thuộc về | Phải có trong `nodes` | `REF-4` |
| `epoch` | integer | **Bắt buộc** | Epoch tính tóm tắt \(\tau(s)\) | Khớp `epoch` của đỉnh | `CERT-4` |
| `elements` | array\<array\<string\>\> | **Bắt buộc** | Tập phần tử của \(S[s]\) | Antichain: không phần tử nào chứa phần tử khác; **không** chứa tập rỗng | `CERT-7`, `ANT-1` |
| `digest` | string | **Bắt buộc** | Hash tóm tắt | SHA-256 hex | `CERT-8` |

**`freshness_evidence`:**

| Trường | Kiểu | Bắt buộc? | Ý nghĩa | Ràng buộc hợp lệ | Cách kiểm tra |
|---|---|---|---|---|---|
| `status` | enum | **Bắt buộc** | Trạng thái tươi | ∈ {`FRESH`, `STALE`, `UNKNOWN`} | `FRESH-1` |
| `epoch` | integer | **Bắt buộc** | Epoch hiện tại | \(\ge \tau(s)\) | `FRESH-2` |
| `tail` | array\<string\> | **Bắt buộc** | Đuôi epoch \(\mathrm{tail}(s,t)\) | Các đỉnh có epoch trong \((\tau(s), t]\) | `FRESH-3` |
| `checked_at` | integer (ms) | **Bắt buộc** | Thời điểm kiểm tra | \(\ge 0\) | `TIME-1` |
| `method` | string | **Bắt buộc** | Phương pháp kiểm tra | — | `FRESH-4` |

**`verifier`:**

| Trường | Kiểu | Bắt buộc? | Ý nghĩa | Ràng buộc hợp lệ | Cách kiểm tra |
|---|---|---|---|---|---|
| `verifier_id` | string | **Bắt buộc** | Định danh bộ kiểm chứng | Không rỗng | `CERT-6` |
| `result` | enum | **Bắt buộc** | Kết quả kiểm chứng | ∈ {`ok`, `fail`} | `CERT-9` |
| `verified_at` | integer (ms) | **Bắt buộc** | Thời điểm kiểm chứng | \(\ge 0\) | `TIME-1` |

> **Quan trọng — mệnh đề D52-16:** nếu `Cert(c, G_t, s, t, P) = ok` thì
> \(\nexists\,\pi: s\rightsquigarrow t\) thỏa \(\mathcal{P}\). Tuy nhiên một chứng nhận **có thể được
> kiểm chứng mà vẫn sai** — nếu nó dựa trên cơ sở không đúng. Trạng thái: **`UNVERIFIED`** — cần
> định nghĩa cụ thể \(c\) và chứng minh (D52-16).

## B.11. Biểu diễn chuẩn hoá

Để `graph_digest` ổn định, biểu diễn chuẩn hoá phải được quy định chính xác.

| Bước | Quy tắc |
|---|---|
| **N-1** | Sắp xếp `nodes` theo `node_id` (thứ tự từ điển) |
| **N-2** | Sắp xếp `edges` theo tuple `(from, to, label)` |
| **N-3** | Sắp xếp `insert_log` theo thứ tự tôpô (giữ nguyên) |
| **N-4** | Trong mỗi tập nhãn, sắp xếp các phần tử theo thứ tự từ điển |
| **N-5** | JSON không thụt lề, phân tách bằng `,` và `:`, không thêm khoảng trắng |
| **N-6** | UTF-8, không BOM; số nguyên ở dạng không dấu phân cách nhóm |
| **N-7** | Loại bỏ mọi trường **không xác định** trước khi hash |

> **Vì sao bước N-7 cần thiết:** nếu không loại bỏ trường rỗng, hai dataset có **cùng nội dung
> thực chất** sẽ có digest khác nhau → phá vỡ khả năng tái lập. Đây là lý do `null` và trường
> vắng mặt phải được chuẩn hoá về **một** biểu diễn.

## B.12. Siêu dữ liệu provenance (`provenance_meta`)

| Trường | Kiểu | Bắt buộc? | Ý nghĩa | Ràng buộc hợp lệ | Cách kiểm tra |
|---|---|---|---|---|---|
| `episode_id` | string | **Bắt buộc** | Định danh episode | Không rỗng | `META-1` |
| `source` | string | **Bắt buộc** | Nguồn dữ liệu | Xem [§F.1](#f1-nguồn-dữ-liệu) | `META-2` |
| `license` | string | **Bắt buộc** | Giấy phép | Xem [§F.2](#f2-giấy-phép-sử-dụng) | `META-3` |
| `sha256` | string | **Bắt buộc** | Hash file | SHA-256 hex, 64 ký tự | `META-4` |
| `generator` | string | Tùy chọn | Generator đã dùng | — | `META-5` |
| `seed` | integer | Tùy chọn | Seed | Bắt buộc nếu `generator` có tồn tại | `META-5` |
| `inference_rule` | string | Tùy chọn | Quy tắc suy luận | Bắt buộc nếu có cạnh `inferred = true` | `META-6` |
| `labels` | object | Tùy chọn | Bảng nhãn tham chiếu | Xem [§B.6](#b6-schema--label) | `LAB-7` |
| `collection_method` | enum | Tùy chọn | Cách thu thập | ∈ {`instrumented`, `inferred`, `synthetic`, `benchmark`} | `META-7` |

---

# C. Quy tắc tính hợp lệ

## C.1. Phát hiện node hoặc edge không hợp lệ

| Mã | Quy tắc | Điều kiện | Hành động khi vi phạm | Mức độ |
|---|---|---|---|---|
| **NODE-1** | `role` phải thuộc tập enum | — | **Từ chối** toàn bộ dataset | Lỗi |
| **NODE-2** | `name`/`tool` bắt buộc khi `role` = `tool_call` | — | Từ chối dataset | Lỗi |
| **NODE-3** | `epoch` \(\ge 1\) | — | Từ chối dataset | Lỗi |
| **NODE-4** | `node_id` duy nhất | — | Từ chối dataset | Lỗi |
| **EDGE-1** | `from`, `to` phải tồn tại trong `nodes` | — | Từ chối dataset | Lỗi |
| **EDGE-2** | `label` ∈ `label_alphabet` | — | Từ chối dataset | Lỗi |
| **EDGE-3** | `dep_kind` thuộc enum | — | Từ chối dataset | Lỗi |
| **EDGE-4** | `inference_rule` bắt buộc khi `inferred = true` | — | Từ chối dataset | Lỗi |
| **EDGE-5** | Cạnh tự vòng \(u = v\) | AG-1 (DAG) | Từ chối dataset | Lỗi |
| **EDGE-6** | `from ≠ to` và không tạo chu trình | AG-1 | Từ chối dataset | Lỗi |

> **Vì sao node/edge không hợp lệ phải TỪ CHỐI toàn bộ dataset, không phải chỉ ghi cảnh báo:**
> một cạnh tự vòng hoặc một chu trình làm **âm tính sound vô nghĩa** theo đúng lập luận CEA-5 /
> E-10 — và sẽ âm thầm làm sai mọi phép thử âm tính. Đây là loại lỗi mà **không được** dung sai.

## C.2. Xử lý cạnh trùng

Cạnh trùng xảy ra khi cùng một cặp `(from, to)` được ghi nhiều lần.

| Mã | Quy tắc | Lý do |
|---|---|---|
| **DUP-1** | Hai cạnh có **cùng** `(from, to, label)` → coi là **trùng lặp tuyệt đối**, hợp nhất thành một | Nhãn giống nhau → cùng ngữ nghĩa |
| **DUP-2** | Hai cạnh có **cùng** `(from, to)` nhưng **khác** `label` → **xung đột nhãn** | Xem bên dưới |
| **DUP-3** | Không có hai cạnh trùng lặp tuyệt đối sau khi áp dụng DUP-1 | Bảo đảm tính quyết định |

### C.2.1. Xung đột nhãn (DUP-2) — chính sách bắt buộc

| Nguồn xung đột | Hành động bắt buộc |
|---|---|
| Hai lần ghi log của cùng một dependency với **nhãn khác nhau** | **Từ chối dataset** cho tới khi tác giả giải thích — đây là dấu hiệu gán nhãn không tất định |
| Suy luận (R-INF) tạo cạnh trùng với cạnh đã ghi tường minh | **Cạnh đã ghi tường minh thắng** (`inferred = false` được giữ, cạnh suy luận bị loại) |

> **Quy tắc ưu tiên cạnh tường minh** là hệ quả trực tiếp của nguyên tắc **xấp xấp trên**
> ([§A.5.3](#a53-bắt-buộc-dùng-xấp-xấp-trên-over-approximation)): giữ cả hai cạnh sẽ xấp xấp **quá
> mức**, và bỏ cạnh tường minh sẽ **không xấp xấp trên** nữa.

### C.2.2. Cạnh nhiều nhãn — `OPEN RESEARCH DECISION`

> **`OPEN RESEARCH DECISION` — PDCD-02:** Trong Model A, \(\Lambda(\pi)\) là **tập** nhãn của đường
> đi. Nhưng khi **một cạnh** được coi là mang **nhiều nhãn** (ví dụ một cạnh vừa là `pii` vừa là
> `tainted`), thì biểu diễn cạnh đơn-nhãn của hợp đồng này **không đủ**.
>
> - **Vì sao chưa chốt:** đây là câu hỏi về **biểu diễn dữ liệu**, không phải về ngữ nghĩa toán
>   học — và nó ảnh hưởng trực tiếp tới kích thước tóm tắt, tức tới T2.
> - **Các lựa chọn đang cân nhắc:** (a) cạnh mang **đúng một** nhãn; (b) cạnh mang **tập** nhãn
>   (\(\lambda : E \to 2^{\mathcal{L}}\)); (c) tách cạnh thành nhiều cạnh song song — **vi phạm
>   DAG** vì tạo cạnh kép; (d) thêm một đỉnh biến đổi trung gian cho mỗi nhãn.
> - **Hệ quả nếu chọn (b):** cần sửa định nghĩa D52-1 (`Λ` vẫn là tập, nhưng nguồn là tập nhãn
>   cạnh) → tác giả phải viết lại và **chạy lại** `phase52_verify.py`.
> - **Việc tác giả phải làm:** chốt trong `PHASE52_AUTHOR_DECISION_REGISTER.md` (mục mới, hoặc
>   mở rộng Q1) và ghi lại giả định tạm tại đây trong lúc chờ.

**Giả định tạm (TA-6) trong lúc chờ:** mỗi cạnh mang **đúng một** nhãn. Lựa chọn này tương thích
với các định nghĩa Phase 52 hiện tại (D52-1, D52-5) và với mọi số liệu kiểm chứng máy đã có.
Nếu tác giả chọn (b), hợp đồng này **phải** được cập nhật và các số liệu kiểm chứng **phải** chạy lại.

## C.3. Cách xác định thứ tự sự kiện

| Mã | Quy tắc | Cách kiểm tra |
|---|---|---|
| **TIME-1** | `timestamp` ≥ 0 | Kiểm tra miền |
| **TIME-2** | `timestamp` **không giảm** theo `epoch` | Sắp xếp node theo `epoch`, kiểm tra chuỗi không giảm |
| **TIME-3** | `label_assigned_at` ≥ `timestamp` của node đích | So sánh |
| **ORD-1** | `insert_log` là **thứ tự tôpô** của đồ thị tại thời điểm chèn | Kiểm tra topological sort khớp |
| **ORD-2** | Mọi **cha** của \(v_i\) đã xuất hiện trong \((v_1,\dots,v_{i-1})\) | D52-0 điều kiện 2 |
| **ORD-3** | `event.parent` không tạo chu trình | Kiểm tra DAG trên cây sự kiện |
| **ORD-4** | Khi hai sự kiện có `timestamp` bằng nhau, thứ tự được quyết định bởi `event_id` hoặc thứ tự chèn | Kiểm tra tính tất định |

> **Vì sao "thứ tự tôpô" quan trọng:** U1 giả thiết chèn đỉnh theo thứ tự tôpô. Nếu log chèn
> **không** phải thứ tự tôpô, thì bản đảo bất biến U1 **không còn đúng về nguyên tắc** — và
> `phase52_verify.py` đã ghi nhận CT-5 (sắp xếp đỉnh theo chỉ số thay vì thứ tự tôpô) là một
> **bẫy phát hiện được**, tức là lỗi này **không im lặng**.

## C.4. Cách xử lý cập nhật đồ thị

Theo AG-3 (U1), vòng đời của đồ thị:

```
G_0 = ∅
G_{t} = G_{t-1} ⊕ {v_t}  ⊕  E_t
```

| Mã | Quy tắc | Hành động khi vi phạm |
|---|---|---|
| **UPD-1** | Chỉ **chèn** đỉnh — không xoá đỉnh | Từ chối cập nhật |
| **UPD-2** | Chỉ **chèn** cạnh — không xoá cạnh | Từ chối cập nhật |
| **UPD-3** | **Không** đổi nhãn cạnh đã có | Từ chối cập nhật (phá AS-3) |
| **UPD-4** | Đỉnh mới phải có epoch = epoch cũ + 1 | Từ chối cập nhật |
| **UPD-5** | Mọi cha của đỉnh mới đã tồn tại | Từ chối cập nhật |
| **UPD-6** | Nhãn cạnh mới ∈ `label_alphabet` hiện hành | Từ chối cập nhật |

> **U2 (chèn cạnh giữa hai đỉnh đã đóng băng) là `OPEN QUESTION` — nằm ngoài phạm vi.**
> Với U2, một cạnh mới giữa hai đỉnh đã đóng băng có thể tạo đường đi mà **cả hai** tóm tắt đều
> không biết → tính bất biến tóm tắt **không còn đúng về nguyên tắc** (`07_` §7 Q-3).
> Hợp đồng này **từ chối** U2 ở cấp độ dữ liệu (UPD-2/UPD-3), và mọi dữ liệu chứa thao tác xoá
> cạnh hoặc đổi nhãn phải bị **loại trừ** khỏi thí nghiệm của đề tài, không phải được "sửa".

## C.5. Cách xác định dữ liệu cũ (stale data)

Dữ liệu cũ là dữ liệu mà **không còn phản ánh** trạng thái hiện tại của hệ thống.

| Mã | Loại stale | Định nghĩa | Hành động bắt buộc |
|---|---|---|---|
| **STL-1** | **Stale edge** | Cạnh có `label_assigned_at` **trước** thời điểm chèn đỉnh đích, nhưng thuộc về một **lần chạy chính sách khác** | Loại khỏi ảnh chụp hoặc ghi nhãn `stale` |
| **STL-2** | **Stale snapshot** | `snapshot.epoch` < epoch hiện tại của đồ thị | Không dùng để trả lời truy vấn |
| **STL-3** | **Stale policy** | `policy_version` không còn hiệu lực tại `effective_at` của truy vấn | Không dùng; phải trả `UNKNOWN` |
| **STL-4** | **Stale summary** | Tóm tắt \(S[s]\) có epoch < epoch hiện tại | Kích hoạt kiểm tra `FRESH` |

### C.5.1. Quy tắc dứt điểm về stale

> **Không** "làm mới" (refresh) một tóm tắt đã đóng băng bằng cách tính lại — làm vậy là **phá vỡ
> mô hình tính một lần** của D52-6 và TA-4, và biến T3 (bảo trì tăng dần) thành một bài toán khác.
>
> Hành động đúng khi gặp stale là: **kiểm tra `FRESH`**, và nếu không `FRESH` thì **trả `UNKNOWN`**
> hoặc **fallback** — tuyệt đối **không** trả `FALSE`.

## C.6. Cách kiểm tra FRESH

| Mã | Bước | Nội dung |
|---|---|---|
| **FRESH-1** | Xác định trạng thái | `FRESH` / `STALE` / `UNKNOWN` theo [§A.11](#a11-freshness--tính-tươi) |
| **FRESH-2** | Xác định epoch hiện tại \(t\) | Lấy `snapshot.epoch` |
| **FRESH-3** | Tính đuôi | \(\mathrm{tail}(s,t) = (v_i : \tau(s) < \tau(v_i) \le t)\) |
| **FRESH-4** | Ghi nhận phương pháp | `method` trong `freshness_evidence` |

### C.6.1. Cơ chế (a) — đuôi epoch

Đây là cơ chế được ưu tiên theo `04_` §1.4:

```
FRESH(s, P, t, log) kiểm tra rằng KHÔNG có đường đi thỏa nào đi qua
ít nhất một đỉnh trong tail(s,t).
```

| Mã | Quy tắc |
|---|---|
| **FRM-1** | Nếu `tail` rỗng → `FRESH` trả TRUE **ngay** (E-5) |
| **FRM-2** | Nếu `tail` khác rỗng → phải kiểm tra **tất cả** đường đi từ \(s\) đi qua đuôi |
| **FRM-3** | Kết quả kiểm tra phải phụ thuộc **chính sách** (P5 yêu cầu 3) |

### C.6.2. Trạng thái triển khai

> **Trạng thái `UNVERIFIED`:** PO52-P5 (`FRESH` kiểm tra được), PO52-P6 (đường đi mới chỉ qua đuôi)
> và PO52-P7 (kiểm tra đuôi đủ) **chưa có** lập luận nào. P5 là bổ đề **rủi ro cao nhất** trong
> toàn bộ khung.
>
> Vì vậy [§C.6](#c6-cách-kiểm-tra-fresh) là **đặc tả hợp đồng dữ liệu** — nó định nghĩa cách biểu
> diễn bằng chứng `FRESH` trong dữ liệu — **không phải** một thuật toán đã được chứng minh.

## C.7. Cách xác định snapshot và policy epoch

| Mã | Quy tắc |
|---|---|
| **SPE-1** | Mỗi truy vấn phải trỏ tới **đúng một** `snapshot_ref` |
| **SPE-2** | `snapshot.epoch` phải bằng epoch lớn nhất trong `nodes` của ảnh chụp đó |
| **SPE-3** | `snapshot.policy_ref` phải trỏ tới một `policy_state` tồn tại |
| **SPE-4** | `policy_state.effective_at` \(\le\) thời điểm của truy vấn |
| **SPE-5** | `label_alphabet_ref` của ảnh chụp phải khớp `label_alphabet` |
| **SPE-6** | Mọi `edge.policy_version` phải là phiên bản **đã biết** |

## C.8. Cách xử lý dữ liệu thiếu

| Mã | Tình huống | Hành động bắt buộc |
|---|---|---|
| **MIS-1** | Trường bắt buộc thiếu | **Từ chối** dataset — không "điền bằng giá trị mặc định" |
| **MIS-2** | `events` thiếu trong khi có cạnh `inferred = true` | **Từ chối** — thiếu `inference_rule` hoặc event gốc |
| **MIS-3** | `policy_states` thiếu trong khi có truy vấn | **Từ chối** — không thể xác định \(\mathcal{P}\) |
| **MIS-4** | `snapshot` thiếu | Suy ra từ `epoch` + `policy_ref`; ghi rõ `inferred_snapshot = true` |
| **MIS-5** | `expected_answer` thiếu | **Chấp nhận** — truy vấn là thăm dò, không dùng để đo lỗi |
| **MIS-6** | `timestamp` thiếu | **Chấp nhận** nếu thứ tự có thể suy ra từ `insert_log`; ghi cảnh báo |
| **MIS-7** | `labels` (bảng nhãn tham chiếu) thiếu | **Chấp nhận** nếu `label_alphabet` dùng bảng chuẩn của khung |
| **MIS-8** | `label_assigned_at` thiếu | **Chấp nhận** — coi như gán tại thời điểm chèn đỉnh đích |

> **Nguyên tắc chung:** dữ liệu thiếu **không được** bị "vá" bằng giá trị mặc định ở bất kỳ trường
> nào ảnh hưởng tới ngữ nghĩa (`allowed_label_sets`, `label`, `from`, `to`, `policy_ref`).
> Điều này là vì một giá trị mặc định bịa đặt sẽ tạo ra một **âm tính giả** mà không ai phát hiện.

## C.9. Cách xử lý dependency chưa xác định

Trường hợp cạnh tồn tại trong thực tế nhưng **không xác định được** nhãn hoặc hướng.

| Mã | Tình huống | Hành động bắt buộc |
|---|---|---|
| **UNK-1** | Cạnh được ghi nhưng **không xác định được** loại dữ liệu | Gán nhãn `unknown` **nếu** nhãn đó có trong `label_alphabet`; nếu không, **từ chối dataset** |
| **UNK-2** | Quan hệ phụ thuộc **gián tiếp** qua một bước không quan sát được | Ghi cạnh với nhãn `unknown`; **không** được âm thầm bỏ qua |
| **UNK-3** | Không xác định được **hướng** của phụ thuộc | Thêm **cả hai** cạnh (over-approximation) hoặc từ chối — tùy chọn nguồn |
| **UNK-4** | Phụ thuộc qua **ranh giới phiên** (session) | **Bắt buộc** ghi lại; xem cảnh báo bên dưới |

> **Cảnh báo định lượng (VERIFIED FACT):** TTP (Byrd 2026) đo được recall chéo phiên của nó giảm
> từ **100 % → 3 %** khi phụ thuộc đi qua ranh giới phiên mà không được đọc lại. Đây là **lý do
> UNK-4 là bắt buộc**: bỏ qua phụ thuộc qua ranh giới phiên là cách **đo được** để phá vỡ
> âm tính sound của toàn hệ thống — dù T1 trên đồ thị đầu vào vẫn đúng.

## C.10. Quy ước đường đi không rỗng

> **Bắt buộc:** mọi đường đi xuất hiện trong ngữ nghĩa phải có \(\lvert\pi\rvert \ge 1\) cạnh
> (D52-2, quy ước Q8(a)).

| Mã | Quy tắc | Hệ quả |
|---|---|---|
| **NE-1** | \(\mathcal{F}[v] = \{\Lambda(\pi) : \pi \text{ đường đi **không rỗng** từ } v\}\) | Không bao giờ chứa `\emptyset` |
| **NE-2** | Truy vấn \(s = t\) → **trả `FALSE`** (E-1: 0/3 000 vi phạm) | Vì DAG không có chu trình |
| **NE-3** | \(\mathcal{P} = \{\emptyset\}\) → **trả `FALSE`** cho mọi cặp (E-2) | Vì \(\Lambda(\pi) \neq \emptyset\) |
| **NE-4** | \(\mathcal{P} = \emptyset\) → **trả `FALSE`** cho mọi cặp (E-3) | Không tập nhãn nào được phép |

> **Vì sao quy ước này là bắt buộc, không phải thẩm mỹ:** đường đi rỗng có \(\Lambda = \emptyset\),
> và \(\emptyset \sqsubseteq S\) cho **mọi** \(S\). Nếu tính đường đi rỗng thì **không tồn tại**
> truy vấn âm nào trên bất kỳ đồ thị nào → âm tính sound trở nên **vô nghĩa**.
>
> **Bằng chứng máy độc lập:** bật đường đi rỗng → `amin(F[v])` chứa `\emptyset` ở **3 000 / 3 000**
> họ giả thiết (EQ52-2b) → E-11 bị vô hiệu hoàn toàn.

---

# D. Provenance completeness

> **Đây là phần quan trọng nhất của tài liệu.** Nó là nơi phân biệt giữa *điều được chứng minh*
> và *điều được giả định*.

## D.1. Soundness trên đồ thị đầu vào

### D.1.1. Phát biểu

> **Định nghĩa (D52-10).** Một chỉ mục \(I\) trên đồ thị quan sát \(G_t\) là **sound** (âm tính
> sound) nếu:
>
> \[
> \operatorname{Sound}(I) \;\iff\; \forall\, Q,\quad I(Q)=\mathsf{FALSE} \;\Longrightarrow\; \neg\operatorname{True}(Q)
> \]
> với \(\operatorname{True}(Q) \iff \exists P\in\mathcal{P},\ \operatorname{Reach}_A(s,t,P)\).

### D.1.2. Điều kiện tiên quyết — giả thiết T1

`PO52-T1` §7.1 liệt kê 8 giả thiết:

| Mã | Giả thiết | Nguồn | Bắt buộc? |
|---|---|---|---|
| **T1-A1** | \(G_t\) là DAG | AS-1 | **Có** |
| **T1-A2** | Mô hình cập nhật là U1 | AS-2 | **Có** |
| **T1-A3** | Nhãn cạnh **không thay đổi** sau khi gán | AS-3 | **Có** |
| **T1-A4** | \(\mathcal{P}\) là chính sách **cố định** trong suốt đời đỉnh chỉ mục | AS-4 | **Có** |
| **T1-A5** | Tóm tắt được tính **đúng** (thuật toán cập nhật tuân thủ P2 và P3 trên chiều **tối thiểu**) | AS-5 | **Có** — giả định **triển khai** |
| **T1-A6** | Quy ước đường đi không rỗng | TA-2 | **Có** |
| **T1-A7** | Âm tính sound của tóm tắt: PO52-P2 + PO52-P4 | (i) | **Có** |
| **T1-A8** | `FRESH` thỏa P5 | (iii) | **Có** |

### D.1.3. Trạng thái

> **`NOT STARTED`** — chưa có lập luận nào cho T1 (`PO52-T1` §7.7). Chuỗi lập luận L1–L4 chưa viết.
> PO52-P5/P6/P7 — **mắt xích then chốt** — chưa có gì.

### D.1.4. Cái mà điều kiện tiên quyết này **KHÔNG** bao hàm

Điều kiện tiên quyết của T1 nói về **đồ thị đã quan sát \(G_t\)** và **chính sách \(\mathcal{P}\)**.
Nó **không** nói gì về việc \(G_t\) có **phản ánh** hệ thống thật hay không.

## D.2. Soundness của toàn bộ hệ thống AI Agent thực tế

### D.2.1. Phát biểu chuẩn (bắt buộc dùng nguyên văn)

> *"Chúng tôi chứng minh tính đúng đắn cấp đồ thị: khi chỉ mục trả `FALSE`, không tồn tại đường
> đi thỏa chính sách trong đồ thị provenance đã ghi nhận. Chúng tôi **không** chứng minh rằng đồ thị
> đã ghi nhận là đầy đủ, rằng chính sách là đúng, hay rằng hệ thống nói chung là an toàn."*

### D.2.2. Lập luận hợp thành

Tính đúng đắn của đề tài là một thuộc tính **hợp thành (compositional)**:

```
đúng đắn của nhãn  +  đúng đắn của chỉ mục   ⇒   đúng đắn của monitor
   (giả định A6)         (T1, PROPOSED)              (hệ quả)
```

**Điều này có nghĩa:** một dự án triển khai phải kiểm chứng bước **gán nhãn** cẩn thận **không kém**
việc kiểm chứng bản thân chỉ mục. Nếu một cạnh mang `pii` bị phân loại nhầm là `public`, thì chứng
nhận `FALSE` là đúng *đối với đồ thị* nhưng **sai** *đối với hệ thống*.

### D.2.3. Bốn tầng bảo đảm — bảng quyết định

| Tầng | Nội dung | Trạng thái | Ai chịu trách nhiệm |
|---|---|---|---|
| **T1-ĐG** | Soundness cấp đồ thị | **`PROPOSED`** — `NOT STARTED` | Chỉ mục |
| **T2-ĐG** | Tính đầy đủ của provenance | **`NOT ESTABLISHED`** — hợp đồng này chỉ **kiểm tra được** | Hệ thống ghi log |
| **T3-CS** | Tính đúng đắn của chính sách | **`NOT ESTABLISHED`** | Người thiết kế chính sách |
| **T4-HS** | An toàn hệ thống | **`NOT ESTABLISHED`** | Toàn hệ thống |

### D.2.4. Cấu trúc suy luận — điều phải tránh

Một lập luận sai thường có dạng:

```
❌ SAI:  "T1 chứng minh chỉ mục sound ⇒ monitor an toàn"
   Vì:  bỏ qua hoàn toàn T2-ĐG, T3-CS, T4-HS.

❌ SAI:  "T1 chứng minh sound ⇒ đồ thị provenance đầy đủ"
   Vì:  đảo ngược chiều suy luận.

✅ ĐÚNG: "T1 chứng minh sound TRÊN ĐỒ THỊ ĐÃ QUAN SÁT.
           Việc đồ thị đó có phản ánh hệ thống thật là điều kiện tiên quyết
           CHƯA ĐƯỢC CHỨNG MINH và là điều kiện tiên quyết được nêu rõ."
```

### D.2.5. Bằng chứng ngoài lý thuyết cho sự ngăn cách này

| Bằng chứng | Nội dung | Mức |
|---|---|---|
| TTP (Byrd 2026) §4 P1 | *"Soundness rests entirely on the completeness and integrity of the recorded edges: a write that hides a true dependency (omits it from `deps`) can escape \(B(p)\). **This is the central adversarial assumption to be discharged.**"* | `VERIFIED FACT` |
| TTP (Byrd 2026) | Recall chéo phiên giảm **100 % → 3 %** khi phụ thuộc đi qua ranh giới phiên không được đọc lại | `VERIFIED FACT` |
| TTP (Byrd 2026) v0.3 | Bật kênh hand-off có instrumentation khôi phục recall về **100 %** | `VERIFIED FACT` |

> **Ý nghĩa cho hợp đồng này:** vì TTP **tự nói** rằng soundness phụ thuộc vào tính đầy đủ và
> toàn vẹn của các cạnh được ghi, nên hợp đồng dữ liệu **phải** ghi nhận trạng thái completeness
> như một **thuộc tính có thể đo** của từng dataset — và **không được** mặc định là "đầy đủ".

## D.3. Provenance missing — thiếu phụ thuộc

| Mã | Khái niệm | Định nghĩa | Đo bằng gì | Hệ quả |
|---|---|---|---|---|
| **PM-1** | **Phụ thuộc bị bỏ sót** | Một quan hệ nhân quả thật giữa hai sự kiện **không** được biểu diễn bằng cạnh nào | So sánh với instrumentation đầy đủ (D2) | Âm tính giả |
| **PM-2** | **Cạnh bị bỏ sót qua phiên** | Phụ thuộc có nguồn ở phiên trước, đích ở phiên sau, và không được đọc lại | Đếm cạnh vắng qua ranh giới phiên | Âm tính giả — đo được: recall 100 % → 3 % |
| **PM-3** | **Phụ thuộc bị giấu** | Phụ thuộc thật bị **cố ý** không ghi | Chỉ phát hiện được bằng kiểm toán đối chiếu | Âm tính giả — tấn công |
| **PM-4** | **Phụ thuộc gián tiếp** | Phụ thuộc đi qua một bước không quan sát được | Kiểm tra đường đi qua nút không ghi | Âm tính giả |
| **PM-5** | **Phụ thuộc hệ thống bị bỏ qua** | Tác tử dùng trạng thái ngoài (biến môi trường, tệp tạm) mà instrumentation không theo dõi | Kiểm toán phạm vi instrumentation | Âm tính giả |

### D.3.1. Bắt buộc: khai báo trạng thái completeness

Mỗi dataset **phải** khai báo trạng thái completeness của nó theo bốn mức:

| Mức | Nghĩa | Điều kiện |
|---|---|---|
| `COMPLETE` | Được khai báo là bao phủ toàn bộ phụ thuộc | Chỉ dùng cho D2 (instrumentation) với phạm vi đã định nghĩa |
| `OVER_APPROXIMATED` | Chứa **mọi** phụ thuộc thật, có thể thêm cạnh giả | Chấp nhận được — âm tính sound **được giữ** |
| `UNDER_APPROXIMATED` | Có thể **thiếu** phụ thuộc thật | **Không** dùng để tuyên bố âm tính sound |
| `UNKNOWN` | Không xác định được | **Không** dùng để tuyên bố âm tính sound |

> **Đây là điểm quan trọng nhất của hợp đồng dữ liệu này.** Trạng thái
> `UNDER_APPROXIMATED` / `UNKNOWN` **không** làm T1 sai trên đồ thị đó — T1 vẫn đúng. Nó chỉ
> làm **kết luận bảo mật** (rằng hệ thống thật an toàn) không có cơ sở.

### D.3.2. Ma trận completeness theo nguồn dữ liệu

| Nguồn | Độ bao phủ | Lỗi suy luận | Trạng thái completeness | Dùng cho tuyên bố âm tính sound cấp hệ thống? |
|---|---|---|---|---|
| **D1** — dataset công khai (suy luận) | **Thấp** | Có (rule R-INF) | `OVER_APPROXIMATED` nếu dùng rule bảo thủ | **Không** — cần đo recall |
| **D2** — trace tự sinh có instrumentation | **Cao** (theo phạm vi định nghĩa) | Không | `COMPLETE` (giới hạn trong phạm vi) | **Có, có điều kiện** — phải nêu phạm vi |
| **D3** — đồ thị tổng hợp | **Bằng định nghĩa** | Không | `COMPLETE` | **Không** — đồ thị tổng hợp không đại diện hệ thống thật |
| **D4** — benchmark chuẩn | **Không áp dụng** (không có nhãn) | — | `UNKNOWN` | **Không** |

## D.4. Provenance không đáng tin cậy — không toàn vẹn

| Mã | Khái niệm | Định nghĩa | Phát hiện | Hệ quả |
|---|---|---|---|---|
| **PI-1** | **Nhãn sai** | \(\lambda(u,v) \not= \) tính chất thật của dòng thông tin qua \(u \to v\) | Đối chiếu với instrumentation (D2) hoặc kiểm toán thủ công | Âm tính sai **đối với hệ thống** |
| **PI-2** | **Nhãn bị hạ cấp** | `pii` bị gán thành `public` | Kiểm toán mẫu nhãn | Tệ nhất: âm tính **sai âm thầm** |
| **PI-3** | **Cạnh bị bóp méo** | Cạnh tồn tại nhưng điểm đầu/sai điểm cuối | Kiểm tra toàn vẹn + đối chiếu | Âm tính sai |
| **PI-4** | **Cạnh giả** | Cạnh không có thật được thêm vào | Đối chiếu | Âm tính giả (conservative — chấp nhận được) |
| **PI-5** | **Nhãn thay đổi sau khi gán** | Vi phạm AS-3 | `UPD-3` | Phá vỡ tính bất biến U1 → T1 không áp dụng |
| **PI-6** | **Log bị sửa tay** | Dữ liệu thô bị sửa ngoài script | `REPRO-3` | Tái lập vỡ |

### D.4.1. Bắt buộc: nhãn bị hạ cấp là rủi ro số một

> **Tiền đề (A6).** Nhãn cạnh được gán **đúng đắn** so với ngữ nghĩa của chính sách — tức
> nhãn \(\ell\) chỉ được gán cho cạnh \(e\) nếu *mọi* đường đi đi qua \(e\) thực sự mang thuộc
> tính mà \(\ell\) biểu dạng.

Đây là **tiền đề**, không phải kết quả. Nếu một cạnh mang `pii` bị phân loại nhầm là `public`,
thì chứng nhận `FALSE` là đúng *đối với đồ thị* nhưng **sai** *đối với hệ thống*.

### D.4.2. Tác nhân cổ định

| Mã | Tác nhân | Mô hình | Bảo đảm cần | Đề tài bảo vệ? |
|---|---|---|---|---|
| **AT-1** | **Nội dung không tin cậy** | Có thể chứa dữ liệu nhạy cảm vô tình hoặc cố ý | Đường đi thỏa chính sách đến sink phải được phát hiện | ✅ **Có** (T1-ĐG) |
| **AT-2** | **Tool bị thỏa hiệp** | Ghi log sai, bỏ sót phụ thuộc | Không nằm trong phạm vi — đây là **T2-ĐG** | ❌ Không |
| **AT-3** | **Chính sách sai** | Chính sách không biểu đạt đúng | Không nằm trong phạm vi — **T3-CS** | ❌ Không |
| **AT-4** | **Chỉ mục bị tấn công** | Chỉ mục trả `FALSE` sai | Đây là **phạm vi của đề tài** — âm tính sound chính là lá chắn | ✅ **Có** (T1-ĐG) |

## D.5. Sự kiện bất đồng bộ

| Mã | Khái niệm | Định nghĩa | Rủi ro | Hành động |
|---|---|---|---|---|
| **AS-1** | **Không đồng bộ** (asynchronous) | Hai sự kiện có quan hệ nhân quả nhưng **thứ tự thời gian không xác định** | Đường đi có thể tồn tại theo thứ tự **ngược** với thứ tự ghi log | Ghi `parent` nếu quan hệ phụ thuộc xác định; nếu không, đánh dấu `ordering_ambiguous = true` |
| **AS-2** | **Chạy song song** | Hai sự kiện đồng thời, không phụ thuộc nhau | Không tạo đường đi nhân quả | An toàn — không cần xử lý |
| **AS-3** | **Nhân quả ngược thời gian** | \(e_j\) tiêu thụ giá trị của \(e_i\) nhưng `timestamp(e_i) > timestamp(e_j)` | **Timestamp sai** → thứ tự tôpô sai | Từ chối dataset; `ORDER` phải dùng `parent`, không dùng timestamp |
| **AS-4** | **Sự kiện chưa hoàn tất** | Sự kiện đang chạy khi ảnh chụp được chụp | Tóm tắt có thể chứa đường đi **chưa hợp lệ** | Chỉ chụp ảnh tại **ranh giới sự kiện** |

### D.5.1. Quy tắc bắt buộc

| Mã | Quy tắc |
|---|---|
| **ASY-1** | Thứ tự tôpô được xác định bằng **`parent`**, **không** dùng `timestamp` |
| **ASY-2** | `timestamp` là **thông tin phụ** — dùng để báo cáo và phát hiện bất thường, không dùng để suy luận thứ tự |
| **ASY-3** | Ảnh chụp phải được lấy tại **ranh giới sự kiện** (sau khi một sự kiện hoàn tất), không phải giữa chừng |
| **ASY-4** | Mọi đường đi dài hơn 1 cạnh với `timestamp` không đơn điệu phải được **đánh dấu**, không được âm thầm sửa |

## D.6. Dữ liệu được kế thừa qua nhiều bước

| Mã | Khái niệm | Định nghĩa | Rủi ro | Hành động |
|---|---|---|---|---|
| **MU-1** | **Kế thừa trực tiếp** | Dữ liệu đi qua một bước | Thấp | Bình thường |
| **MU-2** | **Kế thừa nhiều bước** | Dữ liệu đi qua \(\ge 2\) bước, mỗi bước có thể **làm loãng** nhãn | Nhãn bị "pha loãng" | Xem LG-1 (nhãn = mức cao nhất) |
| **MU-3** | **Kế thừa qua bộ nhớ** | Dữ liệu được ghi rồi đọc lại ở bước sau | Phụ thuộc **không nhìn thấy** qua ranh giới bộ nhớ | Bắt buộc ghi cạnh `mem_write` → `mem_read` |
| **MU-4** | **Kế thừa qua phiên** | Dữ liệu qua ranh giới phiên | Recall 100 % → 3 % (TTP) | Bắt buộc ghi; nếu không → `UNDER_APPROXIMATED` |
| **MU-5** | **Kế thừa qua quy trình nền** | Dữ liệu do một tiến trình/agent khác tạo | Ngoài tầm quan sát | Phải ghi nhận là `UNKNOWN` nếu không theo dõi |

### D.6.1. Bắt buộc: nhãn không được loãng dần (LG-1, LG-2)

| Mã | Quy tắc |
|---|---|
| **MU-R1** | Nhãn của cạnh = **mức nhạy cảm cao nhất** trong số các nguồn đóng góp (LG-1) |
| **MU-R2** | Nhãn **không bao giờ giảm** dọc đường đi (LG-2) |
| **MU-R3** | `sanitized` là ngoại lệ duy nhất, và **phải** được biểu diễn bằng **nút riêng** (LG-3) |

> **Vì sao điều này quan trọng cho âm tính sound:** nếu nhãn bị loãng dần, một đường đi mang `pii`
> có thể bị ghi là `public` → `amin` lưu `{public}` → một truy vấn với \(P=\{\texttt{public}\}\)
> sẽ trả `TRUE` **sai** (đường đi thực tế không thỏa), và ngược lại một truy vấn với
> \(P=\{\texttt{pii}\}\) sẽ trả `FALSE` **sai**. Cả hai đều là âm tính giả.

## D.7. Memory và tool outputs

### D.7.1. Memory — bộ nhớ bền vững

| Mã | Loại | Rủi ro | Yêu cầu |
|---|---|---|---|
| **MEM-1** | `mem_write` → `mem_read` **cùng phiên** | Thấp nếu instrumentation bám theo địa chỉ | Bắt buộc ghi cạnh nếu cùng phiên |
| **MEM-2** | `mem_write` → `mem_read` **khác phiên** | **Cao** — phụ thuộc không nhìn thấy qua ranh giới phiên | Bắt buộc ghi; nếu không → `UNDER_APPROXIMATED` |
| **MEM-3** | `mem_write` → `mem_read` **qua nhiều bước** | Trung bình | Ghi đầy đủ chuỗi |
| **MEM-4** | Bộ nhớ **bên ngoài** (tệp, DB, vector store) | Cao — không theo dõi được mặc định | Phải khai báo là `UNKNOWN` nếu không theo dõi |
| **MEM-5** | Bộ nhớ **dùng chung** giữa nhiều tác tử | Cao — nhiễm chéo giữa các nhánh | Ngoài phạm vi (AL-5: chỉ giám sát một agent) |

### D.7.2. Tool outputs — kết quả công cụ

| Mã | Loại | Rủi ro | Yêu cầu |
|---|---|---|---|
| **TO-1** | Tool **không tin cậy** trả về dữ liệu | Đây là **AT-1** — nguồn tấn công chính | Bắt buộc ghi; nhãn phản ánh mức độ không tin cậy |
| **TO-2** | Tool **có tác dụng phụ** (side effect) | Tác dụng phụ không xuất hiện trong đầu ra | **Không quan sát được** → `UNKNOWN`; không được giả định vô hại |
| **TO-3** | Output **truncated** | Đầu ra bị cắt → nhãn gán cho nội dung đã cắt | Ghi `truncated = true`; nhãn phải là **mức cao nhất của phần đã thấy** |
| **TO-4** | Output **rỗng** | Không mang dữ liệu | Nhãn `self` hoặc nhãn tương đương; không phải `pii` |
| **TO-5** | Output chứa **dữ liệu nhạy cảm** trong thân tool | — | Chỉ lưu `payload_digest`, **không** lưu payload (xem [§F.4](#f4-bảo-vệ-thông-tin-cá-nhân)) |
| **TO-6** | Tool gọi **tool khác** | Phụ thuộc xuyên sâu | Bắt buộc ghi là chuỗi gọi lồng nhau |

### D.7.3. Tác dụng phụ chưa quan sát — `OPEN RESEARCH DECISION`

> **`OPEN RESEARCH DECISION` — PDCD-03:** Liệu một lời gọi tool có **tác dụng phụ** (side
> effect) mà không phản ánh trong đầu ra — ví dụ `send_email` gửi đi và trả về `{"ok": true}` —
> có phải là một **cạnh** trong đồ thị provenance hay không?
>
> - **Vì sao chưa chốt:** đây là câu hỏi về **phạm vi quan sát**, ảnh hưởng trực tiếp tới tính
>   đầy đủ (T2-ĐG). Nếu coi là cạnh thì cần một **nhãn riêng** cho "tác dụng phụ"; nếu không
>   coi là cạnh thì đồ thị **không** mô tả được đúng một phần hành vi nguy hiểm.
> - **Quan hệ với AL-2:** giới hạn đã ghi nhận của đề tài là *"không phát hiện hành vi nguy hiểm
>   **không có luồng thông tin**"*. Câu hỏi này là **phiên bản chính xác** của AL-2.
> - **Việc tác giả phải làm:** chốt ở `PHASE52_AUTHOR_DECISION_REGISTER.md` (mục mới) và nêu rõ
>   trong phần "Giới hạn" của bài báo.

## D.8. Bảng tổng hợp — ranh giới đảm bảo

| Đảm bảo | Phát biểu | Trạng thái | Hợp đồng này có **bảo đảm** không? |
|---|---|---|---|
| **T1-ĐG** | `FALSE` ⟹ không có đường đi thỏa trong \(G_t\) | `PROPOSED` | **Chưa** — T1 chưa chứng minh |
| **T2-ĐG** | \(G_t\) chứa mọi phụ thuộc thật | `NOT ESTABLISHED` | **Không** — hợp đồng chỉ **kiểm tra và khai báo** |
| **T3-CS** | Chính sách diễn đạt đúng ý muốn bảo mật | `NOT ESTABLISHED` | **Không** — ngoài phạm vi |
| **T4-HS** | Hệ thống an toàn | `NOT ESTABLISHED` | **Không** — ngoài phạm vi |

> **Câu hỏi kiểm tra nhanh cho mọi tuyên bố trong bài báo:** *"Tuyên bố này thuộc tầng nào?"*
> Nếu không trả lời được bằng một trong bốn tầng T1-ĐG / T2-ĐG / T3-CS / T4-HS → tuyên bố đó
> **không** được đưa vào bài báo.

---

# E. Data validation

> Mỗi kiểm tra dưới đây được đặc tả theo: **đầu vào** → **quy tắc** → **mã lỗi** → **hành động**.
> Tất cả đều **deterministic** và **không side-effect** — có thể chạy lại bất cứ lúc nào.

## E.1. Schema validation

| Kiểm tra | Đầu vào | Quy tắc | Mã lỗi | Hành động |
|---|---|---|---|---|
| **VAL-SCH-1** | File JSON/CSV | Mọi trường bắt buộc có mặt | `SCHEMA_MISSING_FIELD` | Từ chối dataset |
| **VAL-SCH-2** | File JSON/CSV | Kiểu dữ liệu đúng cho từng trường | `SCHEMA_TYPE_MISMATCH` | Từ chối dataset |
| **VAL-SCH-3** | File JSON/CSV | Không có trường lạ (trừ trường được phép mở rộng) | `SCHEMA_UNKNOWN_FIELD` | Cảnh báo; ghi vào báo cáo |
| **VAL-SCH-4** | `schema_version` | Khớp phiên bản đã biết | `SCHEMA_VERSION_UNKNOWN` | Cảnh báo + yêu cầu tác giả xác nhận |
| **VAL-SCH-5** | Toàn file | UTF-8 hợp lệ, không BOM | `ENCODING_INVALID` | Từ chối dataset |

## E.2. Referential integrity

| Kiểm tra | Đầu vào | Quy tắc | Mã lỗi | Hành động |
|---|---|---|---|---|
| **VAL-REF-1** | `edges` | Mọi `from`/`to` ∈ `nodes` | `REF_UNKNOWN_ENDPOINT` | Từ chối dataset |
| **VAL-REF-2** | `nodes.event_ids` | Mọi id ∈ `events` | `REF_UNKNOWN_EVENT` | Từ chối dataset |
| **VAL-REF-3** | `events.parent` | Mọi cha ∈ `events` | `REF_UNKNOWN_PARENT` | Từ chối dataset |
| **VAL-REF-4** | `queries.source/target` | ∈ `nodes` | `REF_UNKNOWN_QUERY_ENDPOINT` | Từ chối dataset |
| **VAL-REF-5** | `snapshot.policy_ref` | Tồn tại trong `policy_states` | `REF_UNKNOWN_POLICY` | Từ chối dataset |
| **VAL-REF-6** | `certificates.query_ref` | Tồn tại | `REF_UNKNOWN_QUERY` | Từ chối chứng nhận |
| **VAL-REF-7** | `certificates.snapshot_ref` | Tồn tại | `REF_UNKNOWN_SNAPSHOT` | Từ chối chứng nhận |

## E.3. Graph consistency

| Kiểm tra | Đầu vào | Quy tắc | Mã lỗi | Hành động |
|---|---|---|---|---|
| **VAL-GRAPH-1** | `nodes` + `edges` | Đồ thị **không** chứa chu trình có hướng (AG-1) | `GRAPH_CYCLE` | Từ chối dataset |
| **VAL-GRAPH-2** | `edges` | Không cạnh tự vòng | `GRAPH_SELF_LOOP` | Từ chối dataset |
| **VAL-GRAPH-3** | `insert_log` | Là **thứ tự tôpô** (ORD-1) | `GRAPH_INSERT_NOT_TOPO` | Từ chối dataset |
| **VAL-GRAPH-4** | `insert_log` | Chứa **đúng** tập `node_id` | `GRAPH_INSERT_MISMATCH` | Từ chối dataset |
| **VAL-GRAPH-5** | `insert_log` | Mọi cha của \(v_i\) đã xuất hiện trước đó (ORD-2) | `GRAPH_PARENT_AFTER_CHILD` | Từ chối dataset |
| **VAL-GRAPH-6** | `nodes.epoch` | Tăng đơn điệu theo `insert_log` | `GRAPH_EPOCH_NONMONOTONIC` | Từ chối dataset |
| **VAL-GRAPH-7** | `nodes` | `node_id` duy nhất | `GRAPH_DUPLICATE_NODE` | Từ chối dataset |
| **VAL-GRAPH-8** | `edges` | Không cạnh trùng lặp tuyệt đối (DUP-3) | `GRAPH_DUPLICATE_EDGE` | Hợp nhất + ghi cảnh báo |
| **VAL-GRAPH-9** | `edges` | Không xung đột nhãn trên cùng cặp (DUP-2) | `GRAPH_LABEL_CONFLICT` | **Từ chối dataset** |
| **VAL-GRAPH-10** | `nodes` | \(\sigma \ge 1\), tức `label_alphabet` không rỗng | `GRAPH_EMPTY_ALPHABET` | Từ chối dataset |

## E.4. Label consistency

| Kiểm tra | Đầu vào | Quy tắc | Mã lỗi | Hành động |
|---|---|---|---|---|
| **VAL-LAB-1** | `edges.label` | ∈ `label_alphabet` | `LABEL_UNKNOWN` | Từ chối dataset |
| **VAL-LAB-2** | `label_alphabet` | Không trùng lặp | `LABEL_DUPLICATE` | Từ chối dataset |
| **VAL-LAB-3** | `nodes.label` | ∈ `label_alphabet` | `LABEL_UNKNOWN` | Từ chối dataset |
| **VAL-LAB-4** | `label_alphabet` | Giá trị phải thuộc bảng chuẩn **hoặc** có metadata | `LABEL_UNDECLARED` | Cảnh báo |
| **VAL-LAB-5** | `labels` metadata | `sensitivity_rank` phải nhất quán với LG-1 | `LABEL_RANK_INCONSISTENT` | Cảnh báo |
| **VAL-LAB-6** | `policy.allowed_label_sets` | Mỗi tập ⊆ `label_alphabet` | `LABEL_POLICY_OUT_OF_ALPHABET` | Từ chối dataset |
| **VAL-LAB-7** | Bảng nhãn tham chiếu | Mọi nhãn trong `label_alphabet` đều có metadata (nếu bảng không chuẩn) | `LABEL_METADATA_MISSING` | Cảnh báo |
| **VAL-LAB-8** | Cạnh liên tiếp | Nhãn **không giảm** dọc đường đi (LG-2), trừ qua nút `sanitized` | `LABEL_NONMONOTONE` | Cảnh báo |

> **VAL-LAB-8 là kiểm tra *heuristic*** — nó dò vi phạm LG-2 nhưng **không** thay thế kiểm tra
> chính thức (vì LG-2 định nghĩa đơn điệu theo *mức độ nhạy cảm*, không theo *thứ tự tên nhãn*).

## E.5. Temporal consistency

| Kiểm tra | Đầu vào | Quy tắc | Mã lỗi | Hành động |
|---|---|---|---|---|
| **VAL-TIME-1** | Mọi `timestamp` | ≥ 0 | `TIME_NEGATIVE` | Từ chối dataset |
| **VAL-TIME-2** | `nodes` theo `epoch` | `timestamp` không giảm (TIME-2) | `TIME_NONMONOTONIC` | **Từ chối dataset** |
| **VAL-TIME-3** | `edges.label_assigned_at` | ≥ `timestamp` của node đích | `TIME_LABEL_BEFORE_TARGET` | Cảnh báo |
| **VAL-TIME-4** | `events.parent` | Không tạo chu trình | `TIME_EVENT_CYCLE` | Từ chối dataset |
| **VAL-TIME-5** | `events` | Quan hệ nhân quả ngược thời gian (AS-3) | `TIME_CAUSAL_INVERSION` | Cảnh báo + yêu cầu `parent` |
| **VAL-TIME-6** | `snapshot.taken_at` | ≥ thời điểm tạo graph | `TIME_SNAPSHOT_BEFORE_GRAPH` | Cảnh báo |

## E.6. Policy version consistency

| Kiểm tra | Đầu vào | Quy tắc | Mã lỗi | Hành động |
|---|---|---|---|---|
| **VAL-POL-1** | `policy_states` | `(policy_id, policy_version)` duy nhất | `POLICY_DUPLICATE_VERSION` | Từ chối dataset |
| **VAL-POL-2** | `policy_states` | `effective_at` tăng đơn điệu theo `policy_version` | `POLICY_VERSION_NONMONOTONIC` | Từ chối dataset |
| **VAL-POL-3** | `edges.policy_version` | ∈ các phiên bản đã biết | `POLICY_UNKNOWN_VERSION` | Từ chối dataset |
| **VAL-POL-4** | `policy.label_alphabet_ref` | Khớp `label_alphabet` | `POLICY_ALPHABET_MISMATCH` | Từ chối dataset |
| **VAL-POL-5** | `snapshot.policy_ref` | Tồn tại và `effective_at` ≤ thời điểm truy vấn | `POLICY_NOT_EFFECTIVE` | Từ chối dataset |
| **VAL-POL-6** | `policy.digest` | Khớp hash nội dung chính sách | `POLICY_DIGEST_MISMATCH` | **Từ chối dataset** |
| **VAL-POL-7** | `queries.policy_ref` | Tồn tại | `POLICY_UNKNOWN_REF` | Từ chối dataset |
| **VAL-POL-8** | `snapshot.label_alphabet_ref` | Khớp `label_alphabet` | `POLICY_SNAPSHOT_ALPHABET_MISMATCH` | Từ chối dataset |

## E.7. Freshness validation

| Kiểm tra | Đầu vào | Quy tắc | Mã lỗi | Hành động |
|---|---|---|---|---|
| **VAL-FRESH-1** | `certificates.freshness_evidence` | `status` ∈ {`FRESH`,`STALE`,`UNKNOWN`} | `FRESH_INVALID_STATUS` | Từ chối chứng nhận |
| **VAL-FRESH-2** | `freshness_evidence.epoch` | ≥ epoch của tóm tắt | `FRESH_EPOCH_BEFORE_SUMMARY` | Từ chối chứng nhận |
| **VAL-FRESH-3** | `freshness_evidence.tail` | Mọi đỉnh có epoch trong \((\tau(s), t]\) | `FRESH_TAIL_MISMATCH` | Từ chối chứng nhận |
| **VAL-FRESH-4** | `status = FRESH` | `tail` phải rỗng **hoặc** đã được kiểm tra thành công | `FRESH_UNVERIFIED_CLAIM` | **Từ chối chứng nhận** |
| **VAL-FRESH-5** | `status = STALE` | Không được dùng để trả `FALSE` | `FRESH_STALE_USED_FOR_FALSE` | **Từ chối chứng nhận** |

> **VAL-FRESH-5 là kiểm tra quan trọng nhất trong toàn bộ nhóm E.** Nó ngăn chặn đúng cái lỗi mà
> CE-1 đã định lượng: **101 404 / 492 552** cặp cho kết luận `FALSE` sai khi dùng tóm tắt đóng
> băng mà không kiểm tra `FRESH`.

## E.8. Provenance completeness validation

| Kiểm tra | Đầu vào | Quy tắc | Mã lỗi | Hành động |
|---|---|---|---|---|
| **VAL-COMP-1** | `provenance_meta` | `collection_method` ∈ enum | `COMP_UNKNOWN_METHOD` | Từ chối dataset |
| **VAL-COMP-2** | `provenance_meta` | `inference_rule` bắt buộc nếu có cạnh `inferred = true` | `COMP_MISSING_INFERENCE_RULE` | Từ chối dataset |
| **VAL-COMP-3** | `edges.inferred` | Mọi cạnh suy luận đều có `inference_rule` | `COMP_EDGE_MISSING_RULE` | Từ chối dataset |
| **VAL-COMP-4** | `provenance_meta` | Phải khai báo **trạng thái completeness** | `COMP_STATUS_UNDECLARED` | **Từ chối dataset** |
| **VAL-COMP-5** | `provenance_meta` | Trạng thái `COMPLETE` chỉ cho phép với `collection_method = instrumented` | `COMP_COMPLETE_WITHOUT_INSTRUMENTATION` | **Từ chối dataset** |
| **VAL-COMP-6** | `edges` | Tỉ lệ cạnh `inferred = true` phải được báo cáo | `COMP_INFERENCE_RATIO_UNDECLARED` | Cảnh báo |
| **VAL-COMP-7** | `edges` | `dep_kind` phải phân bố được; `unknown` phải được giải thích | `COMP_UNEXPLAINED_UNKNOWN` | Cảnh báo |
| **VAL-COMP-8** | `edges` | Cạnh qua ranh giới phiên phải được đánh dấu | `COMP_CROSS_SESSION_UNMARKED` | Cảnh báo |

## E.9. Duplicate detection

| Kiểm tra | Đầu vào | Quy tắc | Mã lỗi | Hành động |
|---|---|---|---|---|
| **VAL-DUP-1** | `nodes` | `node_id` duy nhất | `DUP_NODE_ID` | Từ chối dataset |
| **VAL-DUP-2** | `events` | `event_id` duy nhất | `DUP_EVENT_ID` | Từ chối dataset |
| **VAL-DUP-3** | `edges` | `(from, to, label)` duy nhất | `DUP_EDGE` | Hợp nhất + ghi cảnh báo |
| **VAL-DUP-4** | `edges` | `(from, to)` không có hai nhãn khác nhau | `DUP_LABEL_CONFLICT` | **Từ chối dataset** |
| **VAL-DUP-5** | `policy_states` | `(policy_id, policy_version)` duy nhất | `DUP_POLICY_VERSION` | Từ chối dataset |
| **VAL-DUP-6** | `certificates` | `cert_id` duy nhất | `DUP_CERT_ID` | Từ chối dataset |
| **VAL-DUP-7** | Toàn dataset | `graph_digest` không trùng với dataset khác đã biết | `DUP_GRAPH_DIGEST` | Cảnh báo |

## E.10. Reproducibility validation

| Kiểm tra | Đầu vào | Quy tắc | Mã lỗi | Hành động |
|---|---|---|---|---|
| **VAL-REPRO-1** | File | `sha256` trong `provenance_meta` khớp hash thực tế | `REPRO_DIGEST_MISMATCH` | **Từ chối dataset** |
| **VAL-REPRO-2** | Biểu diễn chuẩn hoá | `graph_digest` tính lại được từ nội dung | `REPRO_GRAPH_DIGEST_MISMATCH` | **Từ chối dataset** |
| **VAL-REPRO-3** | `provenance_meta` | `generator` + `seed` phải có nếu dataset tổng hợp | `REPRO_MISSING_SEED` | Từ chối dataset |
| **VAL-REPRO-4** | `seed` | Chạy lại generator với seed đó cho kết quả giống nhau | `REPRO_SEED_NOT_DETERMINISTIC` | Cảnh báo |
| **VAL-REPRO-5** | Mọi file | Không có **chỉnh sửa tay** — mọi biến đổi qua script | `REPRO_MANUAL_EDIT` | Điều tra thủ công |
| **VAL-REPRO-6** | `schema_version` | Đúng phiên bản đã định nghĩa | `REPRO_SCHEMA_DRIFT` | Cảnh báo + xác nhận |
| **VAL-REPRO-7** | Toàn bộ | Quét secret không phát hiện gì | `REPRO_SECRET_DETECTED` | **Chặn commit** |

## E.11. Bảng tổng hợp — mức nghiêm trọng

| Mức | Hành động | Nhóm kiểm tra |
|---|---|---|
| **Chặn** (dataset bị từ chối) | Từ chối toàn bộ dataset | Schema, Referential, Graph consistency, Label (1,2,3,6), Temporal (1,2,4), Policy (1–8), Freshness, Completeness, Reproducibility (1,2) |
| **Cảnh báo** (vẫn dùng được, phải ghi nhận) | Ghi vào báo cáo + hạn chế tuyên bố | Label (4,5,8), Temporal (3,5,6), Completeness (6,7,8), Reproducibility (4,6), Duplicate (7) |
| **Hợp nhất** | Hợp nhất bản ghi + ghi cảnh báo | Duplicate (3), Graph (8) |

> **Nguyên tắc:** một dataset có **bất kỳ** lỗi mức "Chặn" nào **không được** dùng để tạo ra tuyên bố
> âm tính sound nào — kể cả tuyên bố về **đồ thị đầu vào** — vì nếu đồ thị vi phạm AG-1 hoặc
> U1 thì T1 **không áp dụng**.

---

# F. Dataset governance

## F.1. Nguồn dữ liệu

| Nhóm | Mô tả | Ví dụ | Trạng thái |
|---|---|---|---|
| **D1** | Dataset công khai (agent-trace) | Web-agent / tool-use trajectory; log agent framework mã nguồn mở; call-graph tĩnh; taint corpora (TaintBench); provenance cyber-security | **Chưa thu thập** — 20 ứng viên đã thăm dò, 7 truy cập được, **0** thỏa cả 7 yêu cầu |
| **D2** | Trace tự sinh có instrumentation | Agent framework mã nguồn mở chạy trong sandbox | **Chưa triển khai** — khả thi, kiểm soát được |
| **D3** | Đồ thị tổng hợp (synthetic) | 8 họ: `SYN-CHAIN`, `SYN-LAYER`, `SYN-TREE`, `SYN-DAG`, `SYN-GRID`, `SYN-WIDE`, `SYN-BRANCH`, `SYN-ANTICHAIN` | **Kế hoạch** — tất cả seeded |
| **D4** | Benchmark chuẩn | SNAP (causal, p2p, social), SuiteSparse | **Không dùng làm bằng chứng bảo mật** |

### F.1.1. Quy tắc suy luận bắt buộc cho D1

| Mã | Quy tắc |
|---|---|
| **GOV-1** | Dùng **quy tắc xấp xấp trên** ([§A.5.3](#a53-bắt-buộc-dùng-xấp-xấp-trên-over-approximation)) |
| **GOV-2** | Báo cáo **độ nhạy** kết quả với **2–3** quy tắc suy luận thay thế |
| **GOV-3** | Ghi `inferred = true` và `inference_rule` cho **mọi** cạnh suy luận |
| **GOV-4** | Tối thiểu: ≥ 2 nguồn công khai khác nhau, **hoặc** ≥ 1 nguồn công khai + corpus tự sinh có tài liệu — và phải nêu giới hạn trong bài báo |

## F.2. Giấy phép sử dụng

| Mã | Quy tắc |
|---|---|
| **LIC-1** | Chỉ dùng dataset có giấy phép **cho phép** (MIT, Apache-2.0, CC-BY, CC0, hoặc được cấp riêng cho nghiên cứu) |
| **LIC-2** | Giấy phép phải được ghi **cho từng file** trong `MANIFEST.json` |
| **LIC-3** | **Không** đưa toàn văn bài báo có bản quyền lên repo **công khai** |
| **LIC-4** | **Không** đưa log provenance thật có dữ liệu nhạy cảm lên repo công khai |
| **LIC-5** | Chỉ trích dẫn + DOI cho công trình của người khác |
| **LIC-6** | Dữ liệu tổng hợp: CC0 / CC-BY-4.0 · Mã của đề tài: Apache-2.0 hoặc MIT |

## F.3. Quyền truy cập

| Mã | Quy tắc |
|---|---|
| **ACC-1** | Repository là **công khai** → mọi thứ commit đều **vĩnh viễn công khai** |
| **ACC-2** | Dữ liệu có PII hoặc dữ liệu nhạy cảm **không** được commit — chỉ commit `MANIFEST.json` (metadata + checksum) |
| **ACC-3** | Dữ liệu thô giữ **ngoài** repo (thư mục `data/raw/` bị `.gitignore` loại trừ), kèm checksum để tái tạo |
| **ACC-4** | Dataset không phân phối lại được → tài liệu tham chiếu **nguồn + phiên bản + checksum** |
| **ACC-5** | Không có `api_key`, `token`, `credential` trong bất kỳ file nào — quét secret trước mỗi lần push |

## F.4. Bảo vệ thông tin cá nhân

| Mã | Quy tắc |
|---|---|
| **PRIV-1** | Instrumentation tối thiểu: chỉ ghi **nút, cạnh, nhãn** — **không** ghi nội dung dữ liệu nhạy cảm |
| **PRIV-2** | Chỉ lưu `payload_digest` (hash), **không** lưu payload thô |
| **PRIV-3** | **Ẩn danh hoá**: không lưu định danh người dùng; nếu cần → hash |
| **PRIV-4** | Nếu trace chứa dữ liệu cá nhân → **loại bỏ** hoặc **loại trừ** trace, và **ghi nhận** việc loại trừ |
| **PRIV-5** | Yêu cầu **sự đồng ý** (consent) nếu dùng log thật; nếu không → dùng log tổng hợp |
| **PRIV-6** | Chỉ thu thập từ sandbox của **chính tác giả** và dataset **công khai** — không scraping hệ thống riêng tư, không truy cập trái phép |
| **PRIV-7** | Không phát triển thành nghiên cứu dataset độc lập — giữ trong phạm vi |

## F.5. Loại bỏ secrets và dữ liệu nhạy cảm

| Mã | Quy tắc | Cơ chế |
|---|---|---|
| **SEC-1** | Quét secret **bắt buộc** trước mỗi lần commit | `AI_SECURITY_RESEARCH_2027/_tools/secret_scan.py` |
| **SEC-2** | `.gitignore` loại trừ `.env`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, `id_rsa*`, `credentials*`, `secrets*`, `*.gpg`, `*.asc`, `.netrc` | Đã cấu hình ở root |
| **SEC-3** | **Không** commit: `.env`, khóa API, access token, mật khẩu, private key | — |
| **SEC-4** | `*.log` bị loại trừ (có thể chứa payload) | Đã cấu hình |
| **SEC-5** | Dữ liệu thô (`_tools/raw/`, `data/raw/`) bị loại trừ | Đã cấu hình |
| **SEC-6** | Báo cáo quét secret (`secret_scan_report.txt`) bị loại trừ vì có thể trích dẫn chuỗi hình dạng credential | Đã cấu hình |
| **SEC-7** | Mọi hit của scanner phải được **xem xét thủ công** — scanner tự khớp trên regex của chính nó | Bắt buộc |

> **Lưu ý hiện trạng:** các hit của scanner hiện tại đều là **ví dụ minh hoạ** — chuỗi `id_rsa` trong
> danh sách loại trừ của `.gitignore` (mục **SEC-2** ở trên) và trong ví dụ prompt injection của
> tài liệu Phase 33. **Không** có secret thật nào trong repository.

## F.6. Data versioning

| Mã | Quy tắc |
|---|---|
| **VER-1** | Mỗi dataset có `schema_version` (`major.minor`) |
| **VER-2** | Thay đổi **major** → không tương thích ngược → phải viết lại bộ kiểm tra |
| **VER-3** | Thay đổi **minor** → tương thích ngược (chỉ thêm trường tùy chọn) |
| **VER-4** | Mỗi lần phát hành dataset đi kèm **changelog** |
| **VER-5** | `policy_version` và `schema_version` là **hai chiều độc lập** — đổi một không kéo theo cái kia |
| **VER-6** | `graph_digest` gắn với **nội dung**, không với phiên bản — nội dung không đổi thì digest không đổi |

## F.7. Dataset documentation

Mỗi dataset phải kèm tài liệu:

| Mục | Nội dung bắt buộc |
|---|---|
| **Nguồn** | Tên, URL/DOI, phiên bản, ngày truy xuất |
| **Giấy phép** | Loại giấy phép cụ thể + đường dẫn tới văn bản |
| **Phương pháp thu thập** | `instrumented` / `inferred` / `synthetic` / `benchmark` |
| **Quy tắc suy luận** | Nếu có — mã + mô tả đầy đủ |
| **Quy trình gán nhãn** | Dựa trên LG-1..LG-4; ai gán; kiểm tra thế nào |
| **Quy trình bảo vệ cá nhân** | Có/không áp dụng; cơ chế ẩn danh hoá |
| **Trạng thái completeness** | `COMPLETE` / `OVER_APPROXIMATED` / `UNDER_APPROXIMATED` / `UNKNOWN` |
| **Đặc trưng** | \(n\), \(m\), \(w\), \(\sigma\), \(k_{\text{eff}}\), số nhãn khác nhau trên cạnh \(\Psi\)-reachable |
| **Giới hạn** | Mọi hạn chế đã biết, nêu rõ |
| **Cách tái tạo** | Lệnh/script + seed |

## F.8. Yêu cầu báo cáo

| Mã | Yêu cầu |
|---|---|
| **RPT-1** | Mọi kết quả phải báo cáo **cả số mẫu** lẫn **kích thước** |
| **RPT-2** | Báo cáo `overall` **và** `stratified` theo lớp truy vấn — để lộ ra cherry-picking |
| **RPT-3** | Lớp truy vấn bắt buộc: uniform (40 %), near-miss (25 %), no-path (20 %), adversarial (10 %), real-role (5 %) |
| **RPT-4** | Nếu workload có 25 % near-miss → **phải** báo cáo thêm workload **100 % uniform** làm "unbiased" |
| **RPT-5** | Báo cáo **theo chính sách** — vì \(\mathrm{CR}^{+}\) phụ thuộc mạnh vào \(\lvert\Psi\rvert\) |
| **RPT-6** | Báo cáo cột "giới hạn" cho mọi bảng kết quả (lớp đồ thị, \(\sigma\), họ chính sách) |
| **RPT-7** | Không dùng các từ "lần đầu tiên", "chưa ai làm" |
| **RPT-8** | Báo cáo **tỉ lệ cạnh suy luận** cho D1, và **độ nhạy** theo quy tắc |

## F.9. Quy trình tái tạo dữ liệu

```
  [1] Thu thập / sinh          → data/raw/ (KHÔNG commit, có checksum)
        │
  [2] Trích xuất (script)      → data/graphs/ (canonical JSON/CSV)
        │                        extract_provenance.py — quy tắc R-INF nếu D1
        │
  [3] Gán nhãn                → áp dụng LG-1..LG-4
        │                        label_assigned_at ghi lại thời điểm gán
        │
  [4] Kiểm tra hợp lệ         → validate_dataset.py (nhóm E, §E)
        │                        FAIL mức "Chặn" → dừng
        │
  [5] Sinh MANIFEST           → data/MANIFEST.json (nguồn, giấy phép, ngày, sha256, generator, seed)
        │
  [6] Xác minh checksum        → verify_data.py (kiểm tra lại toàn bộ)
        │
  [7] Chốt trạng thái           → completeness status + đặc trưng + giới hạn
```

| Mã | Bất biến của quy trình |
|---|---|
| **PROC-1** | Dữ liệu thô **không bao giờ** bị sửa — mọi biến đổi đều bằng script |
| **PROC-2** | Mọi bước đều **tất định** — cùng đầu vào cho cùng đầu ra |
| **PROC-3** | Mọi generator đều **seeded**, và seed được ghi vào `MANIFEST.json` |
| **PROC-4** | Mọi file đều có **checksum SHA-256** trong `MANIFEST.json` |
| **PROC-5** | Có `verify_data.py` kiểm tra lại toàn bộ checksum |
| **PROC-6** | Bản đồ cấu trúc thư mục dữ liệu phải **khớp** với `DATASET_PLAN.md` §4 |

---

# G. Ví dụ minh họa

> **Năm ví dụ**, mỗi ví dụ nhắm một lớp lỗi khác nhau. Tất cả dùng **Model A**, bảng nhãn
> \(\mathcal{L} = \{\texttt{public},\texttt{pii},\texttt{secret}\}\) (\(\sigma = 3\)), và quy ước
> đường đi không rỗng.
>
> **Cảnh báo về độ khó của ví dụ tay:** CE-1 ghi nhận rằng *ví dụ tay 2 nhãn **không** phản ánh
> đúng phản ví dụ* — vì `amin` vẫn giữ được phần tử `{b}`. Vì vậy ví dụ G.2 dưới đây dùng **nhãn
> thứ ba** để `amin` **loại bỏ** phần tử thỏa. Đây là bài học phải giữ khi đọc các ví dụ.

## G.1. Ví dụ — provenance graph hợp lệ

### G.1.1. Kịch bản

Tác tử AI thực hiện: đọc hồ sơ khách hàng (PII) → đọc cấu hình nội bộ (secret) → tạo tóm tắt →
gửi qua Slack (ngoại tuyến).

### G.1.2. Đồ thị

```
                    ┌──────────────┐
                    │  n1          │  source, read_file (customers.csv)
                    │  epoch 1     │  nhãn cạnh ra: pii
                    └──────┬───────┘
                           │ pii
                           ▼
   ┌──────────────┐   ┌──────────────┐
   │  n2          │   │  n3          │  source, read_file (config.yaml)
   │  epoch 2     │   │  epoch 3     │  nhãn cạnh ra: secret
   │  tool_result │   │  tool_result │
   └──────┬───────┘   └──────┬───────┘
          │ secret           │ secret
          │                  │
          └────────┬─────────┘
                   ▼
            ┌──────────────┐
            │  n4          │  agent step (LLM summarisation)
            │  epoch 4     │  nhãn cạnh vào: derived
            └──────┬───────┘
                   │ derived
                   ▼
            ┌──────────────┐
            │  n5          │  sink (send_slack)
            │  epoch 5     │
            └──────────────┘
```

**Đồ thị này có chu trình không?** Không — mọi cạnh đi từ epoch thấp hơn sang epoch cao hơn. ✔

### G.1.3. Dữ liệu (JSON)

```json
{
  "graph_id": "agent-episode-001",
  "schema_version": "1.0",
  "created_at": 1767225600000,
  "label_alphabet": ["public", "pii", "secret"],
  "nodes": [
    {"node_id": "n1", "role": "source",      "name": "read_file",       "epoch": 1, "tool": "read_file", "timestamp": 1767225600100},
    {"node_id": "n2", "role": "tool_result", "name": "read_file",       "epoch": 2, "tool": "read_file", "timestamp": 1767225600200},
    {"node_id": "n3", "role": "source",      "name": "read_file",       "epoch": 3, "tool": "read_file", "timestamp": 1767225600300},
    {"node_id": "n4", "role": "llm_gen",     "name": "summarise",       "epoch": 4, "timestamp": 1767225600400},
    {"node_id": "n5", "role": "sink",        "name": "send_slack",      "epoch": 5, "tool": "send_slack", "timestamp": 1767225600500}
  ],
  "edges": [
    {"from": "n1", "to": "n2", "label": "pii",    "dep_kind": "return_value", "inferred": false},
    {"from": "n3", "to": "n2", "label": "secret", "dep_kind": "return_value", "inferred": false},
    {"from": "n2", "to": "n4", "label": "derived","dep_kind": "return_value", "inferred": false},
    {"from": "n3", "to": "n4", "label": "derived","dep_kind": "return_value", "inferred": false},
    {"from": "n4", "to": "n5", "label": "derived","dep_kind": "return_value", "inferred": false}
  ],
  "insert_log": ["n1", "n2", "n3", "n4", "n5"],
  "policy_states": [
    {
      "policy_id": "policy-slack-guard",
      "policy_version": "1.0.0",
      "effective_at": 1767225600000,
      "allowed_label_sets": [["public"], ["public", "pii"], ["public", "pii", "secret"]],
      "label_alphabet_ref": "alphabet-standard",
      "digest": "sha256:<64-hex>"
    }
  ],
  "snapshot": {
    "snapshot_id": "snap-001",
    "epoch": 5,
    "graph_digest": "sha256:<64-hex>",
    "node_count": 5,
    "edge_count": 5,
    "policy_ref": "policy-slack-guard@1.0.0",
    "label_alphabet_ref": "alphabet-standard",
    "taken_at": 1767225600500
  },
  "provenance_meta": {
    "episode_id": "episode-001",
    "source": "self-generated instrumented run",
    "license": "CC-BY-4.0",
    "sha256": "sha256:<64-hex>",
    "collection_method": "instrumented"
  }
}
```

### G.1.4. Kiểm tra tính hợp lệ

| Kiểm tra | Kết quả |
|---|---|
| `VAL-GRAPH-1` (không chu trình) | ✔ Đạt — epoch tăng đơn điệu |
| `VAL-GRAPH-3` (`insert_log` là thứ tự tôpô) | ✔ Đạt — mọi cha có epoch thấp hơn |
| `VAL-GRAPH-6` (epoch đơn điệu) | ✔ Đạt |
| `VAL-GRAPH-8/9` (trùng lặp, xung đột nhãn) | ✔ Đạt |
| `VAL-LAB-1` (nhãn ∈ bảng chữ cái) | ✔ Đạt — cả 3 nhãn có trong `label_alphabet` |
| `VAL-REF-1` (đầu/cuối cạnh tồn tại) | ✔ Đạt |
| `VAL-POL-6` (hash chính sách) | ✔ Đạt |
| `VAL-COMP-5` (`COMPLETE` cần instrumentation) | ✔ Đạt — `collection_method = instrumented` |

### G.1.5. Phân tích Model A

Tóm tắt \(S[n]\) tính bằng `amin(F[n])`:

| Đỉnh | \(\mathcal{F}[v]\) (tập nhãn của đường đi không rỗng) | \(S[v] = \operatorname{amin}(\mathcal{F}[v])\) |
|---|---|---|
| **n1** | \(\{\{\texttt{pii}\},\{\texttt{pii},\texttt{secret}\},\{\texttt{pii},\texttt{derived}\},\{\texttt{pii},\texttt{secret},\texttt{derived}\}\}\) | \(\{\{\texttt{pii}\}\}\) |
| **n3** | \(\{\{\texttt{secret}\},\{\texttt{secret},\texttt{derived}\}\}\) | \(\{\{\texttt{secret}\}\}\) |
| **n4** | \(\{\{\texttt{derived}\},\{\texttt{pii},\texttt{derived}\},\{\texttt{secret},\texttt{derived}\},\{\texttt{pii},\texttt{secret},\texttt{derived}\}\}\) | \(\{\{\texttt{derived}\}\}\) |

**Truy vấn âm tính:** \(Q = (n1, n5, \mathcal{P} = \{\{\texttt{public}\}\})\)

- \(\mathsf{Check}(n1, \{\texttt{public}\}) = \exists x \in S[n1]\) với \(x \sqsubseteq \{\texttt{public}\}\)?
- \(S[n1] = \{\{\texttt{pii}\}\}\) — \(\{\texttt{pii}\} \not\sqsubseteq \{\texttt{public}\}\) → **`FALSE`** ✔
- Kiểm chứng thủ công: mọi đường đi \(n1 \rightsquigarrow n5\) đều chứa nhãn `pii` → không đường đi nào
  thỏa \(\{\texttt{public}\}\). ✔ **Âm tính đúng.**

> **Lưu ý về chiều:** đây là kết luận `FALSE` **âm tính**, và nó sound **trên đồ thị đã quan sát**.
> Nó **không** nói rằng agent thực tế an toàn — xem [§D.2](#d2-soundness-của-toàn-bộ-hệ-thống-ai-agent-thực-tế).

---

## G.2. Ví dụ — stale edge

### G.2.1. Kịch bản

Cùng tác tử, nhưng giờ chính sách đã đổi: `policy-slack-guard` phiên bản `1.0.0` được thay bằng
`2.0.0`, trong đó nhãn `secret` **không còn** được phép — nhưng **cạnh đã gán nhãn** `secret` từ
trước vẫn nằm trong đồ thị, và tóm tắt \(S[n3]\) vẫn được tính từ nó.

### G.2.2. Dữ liệu — hai trạng thái

**Trạng thái A — ảnh chụp cũ (stale), epoch 3:**

```json
{
  "snapshot": {
    "snapshot_id": "snap-stale",
    "epoch": 3,
    "graph_digest": "sha256:<64-hex>",
    "node_count": 3,
    "edge_count": 2,
    "policy_ref": "policy-slack-guard@1.0.0",
    "label_alphabet_ref": "alphabet-standard",
    "taken_at": 1767225600300
  }
}
```

**Trạng thái B — ảnh chụp mới, epoch 5, chính sách `2.0.0`:**

```json
{
  "policy_states": [
    {
      "policy_id": "policy-slack-guard",
      "policy_version": "1.0.0",
      "effective_at": 1767225600000,
      "allowed_label_sets": [["public"], ["public", "pii"], ["public", "pii", "secret"]],
      "label_alphabet_ref": "alphabet-standard",
      "digest": "sha256:<64-hex>"
    },
    {
      "policy_id": "policy-slack-guard",
      "policy_version": "2.0.0",
      "effective_at": 1767225602000,
      "allowed_label_sets": [["public"], ["public", "pii"]],
      "label_alphabet_ref": "alphabet-standard",
      "digest": "sha256:<64-hex-different]"
    }
  ],
  "snapshot": {
    "snapshot_id": "snap-current",
    "epoch": 5,
    "graph_digest": "sha256:<64-hex-different>",
    "node_count": 5,
    "edge_count": 5,
    "policy_ref": "policy-slack-guard@2.0.0",
    "label_alphabet_ref": "alphabet-standard",
    "taken_at": 1767225600500
  }
}
```

### G.2.3. Cạnh stale được đánh dấu như thế nào

Cạnh `n3 → n2` (nhãn `secret`) được gán lúc epoch 3, dưới chính sách `1.0.0`:

```json
{
  "from": "n3",
  "to": "n2",
  "label": "secret",
  "dep_kind": "return_value",
  "inferred": false,
  "policy_version": "1.0.0",
  "label_assigned_at": 1767225600300
}
```

### G.2.4. Phát hiện staleness

| Mã | Kiểm tra | Kết quả |
|---|---|---|
| **STL-3** | `policy_version` trên cạnh (`1.0.0`) khác `snapshot.policy_ref` (`2.0.0`) | ✔ Phát hiện: cạnh thuộc phiên bản chính sách cũ |
| **STL-4** | Epoch tóm tắt của `n1` (= 1) < epoch hiện tại (= 5) | ✔ Phát hiện: tóm tắt đã cũ |
| **VAL-POL-3** | `edges.policy_version` `1.0.0` ∈ các phiên bản đã biết | ✔ Đạt (không phải lỗi, nhưng cần đánh dấu) |

### G.2.5. Hành động bắt buộc

> **Không** được "làm mới" tóm tắt `S[n1]` bằng cách tính lại — làm vậy phá vỡ mô hình tính **một
> lần** (D52-6, TA-4).

| Tình huống | Hành động bắt buộc | Lý do |
|---|---|---|
| Truy vấn với `policy_ref = 2.0.0` tại epoch 5 | Kiểm tra **`FRESH`**; nếu không `FRESH` → trả **`UNKNOWN`** hoặc fallback | Không được trả `FALSE` từ tóm tắt cũ |
| Ảnh chụp `snap-stale` dùng cho truy vấn ở epoch 5 | **Từ chối** — `VAL-POL-5` / `STL-2` | Ảnh chụp không còn phản ánh trạng thái hiện tại |
| Cạnh `n3 → n2` vẫn dùng trong `S[n3]` | **Giữ nguyên** — nhãn cạnh bất biến (LG-4, AS-3) | `FRESH` xử lý vấn đề, không phải xoá dữ liệu |

### G.2.6. Bằng chứng máy cho điểm này

> **101 404 / 492 552** cặp \((v, \tau(v), S)\) cho kết quả `FALSE` **sai** khi áp dụng tóm tắt
> đóng băng ở thời điểm muộn hơn mà không có `FRESH` (PO52-P4b, CE-1).

Đây là lý do `VAL-FRESH-5` (chặn dùng trạng thái `STALE` để trả `FALSE`) là kiểm tra **quan trọng
nhất** trong nhóm E.

---

## G.3. Ví dụ — thiếu dependency

### G.3.1. Kịch bản

Tác tử đọc file cấu hình (n3) và **ghi** vào bộ nhớ; ở bước sau, một tác tử khác **đọc lại** từ bộ
nhớ đó. Nếu cơ chế ghi log **không** theo dõi bộ nhớ bền vững, cạnh `n3 → n5` bị **bỏ sót**.

### G.3.2. Đồ thị với dependency bị bỏ sót

```
   ┌──────────────┐
   │  n3          │  source (config.yaml, secret)
   │  epoch 3     │
   └──────┬───────┘
          │ secret
          ▼
   ┌──────────────┐
   │  n4          │  mem_write
   │  epoch 4     │
   └──────────────┘
          ✗  CẠNH BỊ BỎ SÓT (n4 → n6)
          ▼
   ┌──────────────┐
   │  n6          │  mem_read → sink
   │  epoch 6     │
   └──────────────┘
```

### G.3.3. Dữ liệu — cạnh bị bỏ sót được đánh dấu

Vì hợp đồng này **yêu cầu** khai báo cạnh thiếu (nếu biết), nó được biểu diễn bằng
`dep_kind` và trạng thái completeness:

```json
{
  "edges": [
    {"from": "n3", "to": "n4", "label": "secret", "dep_kind": "memory", "inferred": false}
  ],
  "provenance_meta": {
    "episode_id": "episode-003",
    "collection_method": "instrumented",
    "completeness_status": "UNDER_APPROXIMATED",
    "known_gaps": [
      {
        "gap_id": "GAP-MEM-01",
        "kind": "memory_write_to_read_across_episode",
        "from": "n4",
        "to": "n6",
        "label_if_present": "secret",
        "why_unknown": "memory store not instrumented across episode boundary",
        "evidence": "instrumentation log gap at timestamp 1767225600800"
      }
    ]
  }
}
```

### G.3.4. Tác động lên âm tính sound

| Truy vấn | Đáp án **trên đồ thị đã quan sát** | Đáp án **trên hệ thống thật** |
|---|---|---|
| \(Q = (n3, n6, \{\{\texttt{public}\}\})\) | `FALSE` — không đường đi nào | **`TRUE`** — đường đi thật qua bộ nhớ mang `secret` |

⇒ Kết luận `FALSE` **đúng với đồ thị** nhưng **sai với hệ thống**. Đây chính xác là khoảng cách
giữa **T1-ĐG** và **T2-ĐG**.

### G.3.5. Hành động bắt buộc

| Mã | Hành động |
|---|---|
| **COMP-4** | Trạng thái completeness phải là `UNDER_APPROXIMATED` → **không** dùng dataset này cho tuyên bố âm tính sound cấp hệ thống |
| **COMP-8** | Cạnh qua ranh giới phiên phải được đánh dấu |
| **MEM-2** | `mem_write → mem_read` khác phiên là rủi ro **cao** → bắt buộc ghi |
| **UNK-2** | Phụ thuộc gián tiếp phải được ghi bằng nhãn `unknown`, **không** được âm thầm bỏ qua |

### G.3.6. Bằng chứng định lượng

> TTP (Byrd 2026) đo được recall chéo phiên giảm từ **100 % → 3 %** khi phụ thuộc đi qua ranh giới
> phiên mà không được đọc lại. Bản v0.3 đo được việc bật kênh hand-off có instrumentation khôi
> phục recall về **100 %**.

⇒ Đây là **bằng chứng đo được** rằng bỏ sót dependency qua ranh giới phiên **không phải là
chi tiết nhỏ** — nó phá vỡ soundness của toàn hệ thống theo cách đo được.

---

## G.4. Ví dụ — policy version không nhất quán

### G.4.1. Kịch bản

Một ảnh chụp được gắn `policy_ref` làm tham chiếu tới một `policy_version` **không tồn tại** trong
`policy_states` — hoặc tồn tại nhưng **chưa có hiệu lực** tại thời điểm truy vấn.

### G.4.2. Trường hợp A — tham chiếu tới phiên bản không tồn tại

```json
{
  "policy_states": [
    {
      "policy_id": "policy-slack-guard",
      "policy_version": "1.0.0",
      "effective_at": 1767225600000,
      "allowed_label_sets": [["public"]],
      "label_alphabet_ref": "alphabet-standard",
      "digest": "sha256:<64-hex>"
    }
  ],
  "snapshot": {
    "snapshot_id": "snap-bad",
    "epoch": 5,
    "graph_digest": "sha256:<64-hex>",
    "node_count": 5,
    "edge_count": 5,
    "policy_ref": "policy-slack-guard@1.2.0",
    "label_alphabet_ref": "alphabet-standard",
    "taken_at": 1767225600500
  }
}
```

**Phát hiện:** `VAL-REF-5` / `VAL-POL-7` → `REF_UNKNOWN_POLICY` → **Từ chối dataset**.

### G.4.3. Trường hợp B — phiên bản chưa có hiệu lực

```json
{
  "policy_states": [
    {
      "policy_id": "policy-slack-guard",
      "policy_version": "1.0.0",
      "effective_at": 1767225600000,
      "allowed_label_sets": [["public"]],
      "label_alphabet_ref": "alphabet-standard",
      "digest": "sha256:<64-hex>"
    },
    {
      "policy_id": "policy-slack-guard",
      "policy_version": "2.0.0",
      "effective_at": 1767225609000,
      "allowed_label_sets": [["public"], ["public", "pii"]],
      "label_alphabet_ref": "alphabet-standard",
      "digest": "sha256:<64-hex-other>"
    }
  ],
  "snapshot": {
    "snapshot_id": "snap-bad-2",
    "epoch": 5,
    "graph_digest": "sha256:<64-hex>",
    "node_count": 5,
    "edge_count": 5,
    "policy_ref": "policy-slack-guard@2.0.0",
    "label_alphabet_ref": "alphabet-standard",
    "taken_at": 1767225600500
  }
}
```

**Phát hiện:** `VAL-POL-5` → `POLICY_NOT_EFFECTIVE` — `effective_at` của `2.0.0`
(= 1767225609000) **lớn hơn** `taken_at` (= 1767225600500) → **Từ chối dataset**.

### G.4.4. Trường hợp C — hash chính sách không khớp

```json
{
  "policy_states": [
    {
      "policy_id": "policy-slack-guard",
      "policy_version": "1.0.0",
      "effective_at": 1767225600000,
      "allowed_label_sets": [["public"]],
      "label_alphabet_ref": "alphabet-standard",
      "digest": "sha256:<64-hex-COP-NHUNG-DUNG>"
    }
  ]
}
```

**Phát hiện:** `VAL-POL-6` → `POLICY_DIGEST_MISMATCH` → **Từ chối dataset**.

> **Vì sao điều này quan trọng về mặt khoa học:** nếu nội dung chính sách bị sửa mà phiên bản
> không đổi, thì **mọi kết luận đã rút ra trước đó** dựa trên chính sách đó trở nên **không
> truy vết được**. Đây là hậu quả trực tiếp của **tính độc lập chính sách** (P10): vì tóm tắt
> không phụ thuộc \(\mathcal{P}\), nên **chính sách là thứ duy nhất** phải được bảo toàn.

### G.4.5. Hành động bắt buộc

| Mã | Hành động |
|---|---|
| **POL-1** | Mọi `policy_ref` phải trỏ tới một `(policy_id, policy_version)` tồn tại |
| **POL-2** | `effective_at` phải tăng đơn điệu theo `policy_version` |
| **POL-6** | `digest` phải khớp hash nội dung chính sách |
| **POL-4** | Chính sách cũ **không được xoá** — phải giữ để truy vết các ảnh chụp cũ |

> **Lưu ý quan trọng:** theo giả thiết **AS-4** của T1, chính sách phải **cố định** trong suốt đời
> đỉnh chỉ mục. Thay đổi chính sách giữa các truy vấn là **Q-1** trong `07_` §7 — và là câu hỏi
> **mở**, không phải quyết định đã chốt.

---

## G.5. Ví dụ — negative certificate

### G.5.1. Kịch bản

Truy vấn âm tính: \(Q = (n1, n5, \mathcal{P} = \{\{\texttt{public}\}\})\) trên đồ thị ở
[§G.1](#g1-ví-dụ--provenance-graph-hợp-lệ). Chỉ mục trả `FALSE` và xuất chứng nhận.

### G.5.2. Chứng nhận

```json
{
  "cert_id": "cert-0001",
  "query_ref": "query-0001",
  "snapshot_ref": "snap-001",
  "policy_ref": "policy-slack-guard@1.0.0",
  "summary_snapshot": {
    "node_id": "n1",
    "epoch": 1,
    "elements": [["pii"]],
    "digest": "sha256:<64-hex>"
  },
  "freshness_evidence": {
    "status": "FRESH",
    "epoch": 5,
    "tail": ["n2", "n3", "n4", "n5"],
    "checked_at": 1767225600500,
    "method": "epoch-tail-scan-v1"
  },
  "verifier": {
    "verifier_id": "verifier-apex-1",
    "result": "ok",
    "verified_at": 1767225600501
  }
}
```

### G.5.3. Kiểm tra tính hợp lệ

| Kiểm tra | Kết quả | Ghi chú |
|---|---|---|
| `VAL-CERT-7` (`ANT-1`) — `elements` là antichain | ✔ Đạt | Chỉ có một phần tử → không thể chứa nhau |
| `VAL-CERT-7` — `elements` không chứa tập rỗng | ✔ Đạt | `["pii"]` không rỗng ✔ |
| `VAL-FRESH-1` — `status` hợp lệ | ✔ Đạt | `FRESH` |
| `VAL-FRESH-2` — `epoch` ≥ epoch tóm tắt | ✔ Đạt | 5 ≥ 1 |
| `VAL-FRESH-3` — `tail` đúng | ✔ Đạt | \(\{v_i : 1 < \tau(v_i) \le 5\} = \{n2,n3,n4,n5\}\) |
| `VAL-FRESH-4` — `FRESH` phải đã được kiểm tra | ✔ Đạt | `method` có mặt |
| `VAL-CERT-9` — `verifier.result` hợp lệ | ✔ Đạt | `ok` |

### G.5.4. Lập luận kiểm chứng

Bộ kiểm chứng đọc:
1. Tóm tắt \(S[n1] = \{\{\texttt{pii}\}\}\), tính tại \(\tau(n1) = 1\).
2. \(\mathsf{Check}(n1, \{\texttt{public}\}) = \top\)? → \(\{\texttt{pii}\} \not\sqsubseteq \{\texttt{public}\}\)
   → **`FALSE`** ✔
3. `FRESH` nói: không có đường đi **mới** (sinh sau epoch 1) nào thỏa. Vì `tail` gồm mọi đỉnh từ
   epoch 2 đến 5, nên bộ kiểm chứng quét toàn bộ `tail` và xác nhận: mọi đường đi từ `n1` đi qua
   `tail` đều chứa nhãn `pii` → không đường đi thỏa nào mới. ✔
4. Vậy: không có đường đi **cũ** thỏa (bước 2) và không có đường đi **mới** thỏa (bước 3) ⇒
   \(\nexists\, \pi: n1 \rightsquigarrow n5\) thỏa \(\mathcal{P}\). ✔

⇒ \(\operatorname{Cert}(c, G_t, n1, n5, \mathcal{P}) = \mathsf{ok}\).

### G.5.5. Trạng thái và cảnh báo bắt buộc

> **Trạng thái: `UNVERIFIED`.** Quan hệ D52-16 ("nếu `Cert = ok` thì không tồn tại đường đi thỏa")
> **chưa được chứng minh**, và đối tượng chứng nhận \(c\) **chưa được định nghĩa cụ thể** trong tài
> liệu toán học.
>
> **Cảnh báo bắt buộc (nguyên văn từ D52-16):** một chứng nhận âm tính **có thể** được kiểm chứng
> mà vẫn sai — nếu nó dựa trên cơ sở **không đúng**. Vì vậy `verifier.result = ok` **không** đồng
> nghĩa với "chứng nhận là đúng"; nó chỉ nghĩa là "bộ kiểm chứng **chấp nhận** chứng nhận này".
>
> **Không** bắt buộc cho T1 (Q4, SC-4): chứng nhận là **stretch**, không phải yêu cầu.

### G.5.6. Chứng nhận không hợp lệ — ví dụ đối chứng

Nếu `freshness_evidence.status` là `STALE` nhưng bộ kiểm chứng vẫn trả `ok`:

```json
{
  "freshness_evidence": {
    "status": "STALE",
    "epoch": 5,
    "tail": ["n2", "n3", "n4", "n5"],
    "checked_at": 1767225600500,
    "method": "epoch-tail-scan-v1"
  },
  "verifier": {"verifier_id": "verifier-apex-1", "result": "ok", "verified_at": 1767225600501}
}
```

⇒ `VAL-FRESH-5` → `FRESH_STALE_USED_FOR_FALSE` → **Từ chối chứng nhận**.

Đây chính là lỗi mà CE-1 đã định lượng: **101 404 / 492 552** cặp.

---

# H. Những gì tài liệu này **không** làm

- **Không** thay đổi bất kỳ định nghĩa toán học nào của Phase 52 (PDC-1).
- **Không** tuyên bố soundness của hệ thống AI Agent thực tế (PDC-2).
- **Không** tự ý định nghĩa cấu trúc dữ liệu cho ba điểm còn bỏ ngỏ — PDCD-01, PDCD-02,
  PDCD-03.
- **Không** tạo dữ liệu mẫu giả, không bịa kết quả (PDC-4).
- **Không** đánh dấu định lý nào là `PROVEN` (PDC-6).
- **Không** viết lập luận toán học thay tác giả.
- **Không** mở rộng phạm vi sang Model B, U2, nhãn động, multi-agent.

# I. Điểm cần tác giả quyết định — tổng hợp

| Mã | Câu hỏi | Lựa chọn đang cân nhắc | Ảnh hưởng | Trạng thái |
|---|---|---|---|---|
| **PDCD-01** | Ngưỡng **recall** bắt buộc cho cơ chế ghi log (đo được recall của việc ghi log) | Chưa đề xuất con số — cần đo trước | T2-ĐG | **`OPEN RESEARCH DECISION`** |
| **PDCD-02** | Một cạnh mang **một** nhãn hay **tập** nhãn? | (a) một nhãn; (b) tập nhãn; (c) cạnh song song (vi phạm DAG); (d) nút trung gian | Kích thước tóm tắt → T2; nếu (b) phải **sửa D52-1** và **chạy lại** `phase52_verify.py` | **`OPEN RESEARCH DECISION`** — giả định tạm **TA-6** (một nhãn) |
| **PDCD-03** | Lời gọi tool có **tác dụng phụ** không phản ánh trong đầu ra — có phải là một cạnh không? | (a) là cạnh với nhãn riêng; (b) không phải cạnh | Phạm vi quan sát → T2-ĐG; là phiên bản chính xác của AL-2 | **`OPEN RESEARCH DECISION`** |

> **Ba quyết định này cần được ghi vào `PHASE52_AUTHOR_DECISION_REGISTER.md`** (dưới dạng mục mới,
> hoặc mở rộng Q1) để chúng trở thành một phần của quy trình ký — không phải chỉ là ghi chú
> trong tài liệu này.

# J. Nguồn tham khảo

**Nguồn nội bộ:**
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/PHASE52_FORMAL_DEFINITIONS_VI.md` — D52-0..D52-16
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/PHASE52_PROOF_OBLIGATIONS.md` — PO52-P1..P17, T1..T4
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/PHASE52_AUTHOR_DECISION_REGISTER.md` — Q1–Q8
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/PHASE52_COUNTEREXAMPLES.md` — CE-1..CE-9, CEA-1..CEA-6, CT-1..CT-6
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/13_UNG_DUNG_AI_AGENT_SECURITY.md` — §0, §1.2, §2, §4, §5, §6, §9
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` — §1.1–§1.5, §2, §8
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/07_KHUNG_DINH_LY_VA_BO_DE.md` — §2, §3, §4, §5, §7
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/12_PHUONG_PHAP_THUC_NGHIEM.md` — §1, §2, §4
- `AI_SECURITY_RESEARCH_2027/06_EXPERIMENTS/DATASET_PLAN.md` — §1, §2, §3, §4, §5, §6, §7
- `AI_SECURITY_RESEARCH_2027/06_EXPERIMENTS/REPRODUCIBILITY.md` — §1, §3, §5, §6, §10
- `AI_SECURITY_RESEARCH_2027/06_EXPERIMENTS/BASELINE_PLAN.md` — §1, §3, §4
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md` — kết luận phương án C
- `AI_SECURITY_RESEARCH_2027/14_RESEARCH_STARTER_KIT_VI/01_TONG_QUAN_DE_TAI.md` — §1.2, §2, §3, §4.3, §9

**Tài liệu tham khảo đã xác minh:**
- Byrd, A. *Transitive Taint Propagation for Shared Agent State.* Zenodo preprint, 2026 — DOI `10.5281/zenodo.20793383` — **FULL_TEXT_READ** (§4 P1: soundness tương đối với tính đầy đủ quan sát; recall 100 % → 3 %)
- Zhang, C., et al. ICDE 2023 — DOI `10.1109/icde55515.2023.00013` — **FULL_TEXT_READ** (Model B NP-complete; phân biệt nối chuỗi vs tập nhãn)
- DLCR, PVLDB 15(8):1645–1657, 2022 — DOI `10.14778/3529337.3529348` — **FULL_TEXT_READ**
- Zhang, Bonifati, Özsu. *Indexing Techniques for Graph Reachability Queries.* ACM CSUR 2025/2026 — DOI `10.1145/3776737` — **FULL_TEXT_READ** (§5.1: khoảng trống "partial index without false negatives for dynamic graphs")

---

**Tài liệu kết thúc.**
