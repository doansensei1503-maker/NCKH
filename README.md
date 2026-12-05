# AI Security Research 2027 — SARC / APEX

> **Kho nghiên cứu khoa học một tác giả** về **chứng nhận vắng mặt (absence certification)** cho truy vấn
> khả đạt có ràng buộc nhãn trên đồ thị nguồn gốc dữ liệu (provenance graph) động của AI Agent.
>
> **Trạng thái:** `CONDITIONAL GO` — đề tài được phép tiếp tục, **có điều kiện**.
> **Số định lý đã chứng minh:** **0**. **Số quyết định tác giả đã ký:** **0**.
> **Trạng thái tiếp theo:** `READY_FOR_AUTHOR_SELF_STUDY`.

---

## Mục lục

1. [Giới thiệu dự án](#1-giới-thiệu-dự-án)
2. [Mục tiêu nghiên cứu](#2-mục-tiêu-nghiên-cứu)
3. [Định hướng khoa học hiện tại](#3-định-hướng-khoa-học-hiện-tại)
4. [Phạm vi và giới hạn nghiên cứu](#4-phạm-vi-và-giới-hạn-nghiên-cứu)
5. [Các đóng góp dự kiến](#5-các-đóng-góp-dự-kiến)
6. [Sơ đồ cấu trúc repository](#6-sơ-đồ-cấu-trúc-repository)
7. [Chức năng từng thư mục](#7-chức-năng-từng-thư-mục)
8. [Lộ trình đọc tài liệu](#8-lộ-trình-đọc-tài-liệu)
9. [Trạng thái Phase 51 và Phase 52](#9-trạng-thái-phase-51-và-phase-52)
10. [Quyết định khoa học còn chờ tác giả](#10-quyết-định-khoa-học-còn-chờ-tác-giả)
11. [Định lý chưa được chứng minh](#11-định-lý-chưa-được-chứng-minh)
12. [Trạng thái thực nghiệm và dataset](#12-trạng-thái-thực-nghiệm-và-dataset)
13. [Hướng dẫn bắt đầu nghiên cứu](#13-hướng-dẫn-bắt-đầu-nghiên-cứu)
14. [Hướng dẫn chạy công cụ kiểm chứng](#14-hướng-dẫn-chạy-công-cụ-kiểm-chứng)
15. [Nguyên tắc tái lập nghiên cứu và trích dẫn](#15-nguyên-tắc-tái-lập-nghiên-cứu-và-trích-dẫn)
16. [Thuật ngữ](#16-thuật-ngữ)

---

## 1. Giới thiệu dự án

### 1.1. Bài toán trong một câu

> **Cho một đồ thị nhân quả có nhãn của các bước thực thi tác tử AI, đang lớn dần theo thời gian,
> trả lời câu hỏi: "có một dòng dữ liệu nào đi từ bước A đến bước B mà *vi phạm chính sách*
> không? — và nếu câu trả lời là KHÔNG, hãy *chứng minh* rằng không có."**

Ba vế trong câu đó là ba việc khác nhau. Đề tài này tập trung vào **vế ba**.

| # | Câu hỏi | Loại trả lời | Ai chịu trách nhiệm trong kho này |
|---|---|---|---|
| **Q1** | *Có* đường đi vi phạm chính sách nào không? | Có / Không / Không biết | Chỉ mục (index) — "không biết" là một đáp án **hợp lệ** |
| **Q2** | Nếu câu trả lời là "Không", nó **đúng** không? | Chứng minh / Không chứng minh | **Lý thuyết** — nội dung chính của kho này |
| **Q3** | Đồ thị ta dựng có **phản ánh đúng** hệ thống thật không? | Thực nghiệm | **Model fidelity** — điều kiện tiên quyết, **không** phải kết quả thu được |

### 1.2. Vì sao câu trả lời âm đáng tin là thứ quý nhất

| | Monitor A (heuristic) | Monitor B (certified) |
|---|---|---|
| Âm tính giả (false negative) bị bỏ sót | **Vô hình** — không ai biết là sai | **Không thể xảy ra** (theo thiết kế) |
| Dương tính giả (false positive) | Nhìn thấy, chấp nhận được | Nhìn thấy, chấp nhận được |
| "Không biết" | Không có khái niệm này | Có, và **có thể hành động** (fallback) |
| Dùng làm cơ sở đóng cảnh báo? | **Không** | **Có** |

Monitor B **không** "chính xác hơn" theo nghĩa độ chính xác. Nó **khác loại**. Giá của nó là những câu
trả lời "Không biết" — và những câu trả lời đó có giá trị vì chúng nói cho người vận hành biết
**phải làm gì tiếp theo**.

### 1.3. Nguyên tắc chi phối toàn bộ kho

> *Dự án tạo ra một tuyên bố về tính đúng đắn (soundness) thì bản thân nó phải bị buộc tuân thủ
> chuẩn mực của tính đúng đắn.*

Mọi tuyên bố trong kho này mang **một** nhãn trạng thái nhất quán (xem §1.4). Mọi tài liệu đều ở
UTF-8. Mọi lỗi tìm được bởi tự kiểm toán đều được **công bố trước khi nộp**, không phải sau.

### 1.4. Thang trạng thái bằng chứng (dùng xuyên suốt kho này)

Năm mức này **không được đồng nhất với nhau**. Đây là điều kiện tiên quyết để tài liệu không tự
đánh giá quá cao.

| Mức | Định nghĩa | Ai quyết định | Ví dụ trong kho này |
|---|---|---|---|
| **`PROVEN`** | Có lập luận toán học đầy đủ, hợp lệ, đã qua thủ bản | **Chỉ tác giả** | **Hiện chưa có mục nào.** T1–T4, P1–P17 vẫn `PROPOSED` |
| **`TESTED`** | Đã kiểm chứng bằng máy trên tập mẫu **hữu hạn**; **không** suy ra tính đúng đắn nói chung | Script kiểm chứng | EQ52-1 (0/40 856 cặp), PO52-P2a/b (0/160 000), PO52-P4a (0/492 552) |
| **`SUPPORTED`** | Được bổ trợ bởi tài liệu đã công bố, hoặc bằng chứng cấu trúc | Tài liệu tham khảo | NP-completeness của Model B (Zhang et al. 2023 §III); giới hạn Sperner (P9) |
| **`UNVERIFIED`** | Có phát biểu nhưng **chưa** có bằng chứng nào | — | PO52-P5 (`FRESH` checkable), P6, P7, P8, T1–T4, CE-5..CE-9 |
| **`PENDING`** | Cần **quyết định khoa học** của tác giả — máy **không** quyết được | **Tác giả** | **Q1–Q8** trong sổ đăng ký quyết định |
| **`REFUTED`** | Đã bị bác bỏ — giữ lại để chống lặp lại sai lầm | — | "Model B không sử dụng được antichain" (đã bị bác bỏ, 0/5 000 sai) |

> **Lưu ý quan trọng:** `TESTED` với tỉ lệ sai \(0/N\) **không** nâng lên `PROVEN`. Việc nâng
> cấp trạng thái là **hành động của tác giả**, sau khi viết và thủ bản lập luận.

---

## 2. Mục tiêu nghiên cứu

### 2.1. Mục tiêu tổng thể

Xây dựng **một chỉ mục một phần** (partial index) trên đồ thị có hướng không chu trình, được cập
nhật tăng dần (append-only), có nhãn cạnh, sao cho:

1. **Âm tính sound** — khi chỉ mục trả `FALSE`, thì **chắc chắn** không có đường đi thỏa chính sách
   trong đồ thị đã quan sát (tức: không có âm tính giả);
2. **Dương tính đúng đắn** — khi chỉ mục trả `TRUE`, thì **chắc chắn** có đường đi thỏa;
3. **Bộ nhớ giới hạn** — kích thước chỉ mục bị chặn trên bởi \(\kappa\cdot\lvert V\rvert\cdot w\),
   với \(\kappa\) chỉ phụ thuộc vào kích thước bảng chữ cái nhãn và họ chính sách;
4. **Bảo trì tăng dần** — tổng chi phí cập nhật được khấu hao qua một hàm tiềm năng.

### 2.2. Bốn trục — bốn chiều độc lập cùng tồn tại

| # | Trục | Câu hỏi | Tiền lệ đã làm |
|---|---|---|---|
| 1 | **Một phần** (partial) | Chỉ mục có nhỏ hơn \(O(\lvert V\rvert\lvert E\rvert)\) không? | GRAIL (2010) — nhưng **sai âm** |
| 2 | **Động** (dynamic) | Có cập nhật được khi đồ thị lớn dần không? | SEA 2025 — nhưng **không có nhãn** |
| 3 | **Ràng buộc nhãn** (label-constrained) | Trả lời được truy vấn có điều kiện nhãn không? | DLCR (2022) — nhưng **đầy đủ** |
| 4 | **Âm đúng đắn** (sound-negative) | Có chứng minh được "không có" không? | BFL (đồ thị phẳng, tĩnh) |

**Ô trống** là sự kết hợp cả bốn trục. Đó là khoảng trống mà đề tài nhắm tới.

### 2.3. Khoảng trống nghiên cứu — đã xác minh, lời giải thì chưa

Khảo sát ACM Computing Surveys 2025/2026 (Zhang, Bonifati, Özsu — *Indexing Techniques for Graph
Reachability Queries*, DOI `10.1145/3776737`), §5.1, phát biểu nguyên văn:

> *"For path-constrained reachability queries, designing partial indexes without false negatives for
> dynamic graphs remains an open challenge."*

| | |
|---|---|
| ✅ **Có nghĩa** | Khoảng trống **có thật**, do chính lĩnh vực nói ra. Rà soát 900 bài của dự án không tìm thấy chỉ mục nào hội tụ đủ bốn trục. |
| ❌ **KHÔNG có nghĩa** | Rằng lời giải **tồn tại**. |
| ❌ **KHÔNG có nghĩa** | Rằng lời giải **là mới** nếu bạn làm được. |

**Trạng thái:** trạng thái của khoảng trống là **ĐÃ XÁC MINH** (đọc toàn văn, trích nguyên văn).
Trạng thái của lời giải là **CHƯA XÁC MINH**.

---

## 3. Định hướng khoa học hiện tại

### 3.1. Mô hình toán học chính thức — Model A

Đồ thị có nhãn \(G_t = (V_t, E_t, \lambda_t)\), với \(\mathcal{L}\) là bảng chữ cái nhãn hữu hạn
(\(\sigma = \lvert\mathcal{L}\rvert\)). Mô hình A định nghĩa một đường đi **thỏa** tập nhãn được
phép \(P\) khi và chỉ khi:

\[
\pi \models P \;\iff\; \Lambda(\pi) \sqsubseteq P
\qquad\text{ở đó}\qquad
\Lambda(\pi) = \bigl\{\lambda(e_i) : 1 \le i \le m\bigr\} \subseteq \mathcal{L}
\]

Tức: **mọi** nhãn trên đường đi đều phải nằm trong tập nhãn được phép. \(\Lambda\) là **tập**, không
phải chuỗi — nhãn lặp trên một đường đi chỉ tính một lần.

> **Model B** (đường đi phải **chứa đủ** tập nhãn bắt buộc, \(P \sqsubseteq \Lambda(\pi)\)) là
> **hướng tương lai**, **không** phải mô hình chính. Hai mô hình **không tương đương** — đã kiểm
> chứng bằng máy: chúng trả lời khác nhau ở **12 397 / 20 000** bộ ngẫu nhiên.
>
> **Không** lặp lại tuyên bố "Model B không sử dụng được antichain" — tuyên bố đó **đã bị bác bỏ**
> (0/5 000 sai). Model B **có** thể dùng antichain về mặt toán học; lý do chọn Model A là **ngữ nghĩa**,
> không phải vì Model B bất khả thi toán học (Model B đầy đủ là **NP-complete** trên DAG).

### 3.2. Biến tóm tắt duy nhất — antichain tối thiểu

Định nghĩa đã khóa tại `PHASE52_FORMAL_DEFINITIONS_VI.md` (D52-1 … D52-16):

\[
\boxed{\;S[v] \;=\; \operatorname{amin}\bigl(\mathcal{F}[v]\bigr)\;}
\qquad\text{với}\qquad
\mathcal{F}[v] = \bigl\{\Lambda(\pi) : \pi \text{ là đường đi không rỗng từ } v\bigr\}
\]

- \(\operatorname{amin}(\mathcal{F}) = \{x \in \mathcal{F} : \nexists\, y \in \mathcal{F},\ y \sqsubset x\}\)
  — giữ các phần tử **tối thiểu** (không còn phần tử nào chứa nó);
- phép kiểm tra là **bao hàm ngược**: \(\mathsf{Check}(v,P) \iff \exists\, x \in S[v],\ x \sqsubseteq P\);
- đây là **biến tóm tắt duy nhất** phục vụ **cả hai** chiều dương tính và âm tính sound.

> **Vì sao `amin` chứ không phải `amax` (tóm tắt tối đa)?** Bằng chứng máy:
>
> | Phép thử | Kết quả |
> |---|---|
> | `amin` + bao hàm ngược | dương **0/30 861** sai, âm **0/14 251** sai |
> | `amax` + bao hàm ngược | **15 407 / 30 994** sai ở chiều dương |
> | `amin` + phép **thành viên** \(P \in S[v]\) | **20 776 / 31 310** sai ở chiều dương |
>
> Tức `amax` **hỏng ở cả hai chiều**. Đây là lập luận mạnh nhất cho chiều tối thiểu.

### 3.3. Ba giả thiết cấu trúc

| Mã | Giả thiết | Nội dung | Vì sao cần |
|---|---|---|---|
| **AG-1** | **DAG** | \(G_t\) không chứa chu trình có hướng | Mọi đường đi là **đơn giản** → loại bỏ nhánh NP-completeness của Model B; cho phép quy nạp theo thứ tự tôpô |
| **AG-2** | **Bảng chữ cái hữu hạn** | \(\lvert\mathcal{L}\rvert = \sigma < \infty\) | Cho giới hạn Sperner (P9); cho phép biểu diễn tóm tắt hữu hạn |
| **AG-3** | **Mô hình cập nhật U1** | Chèn đỉnh mới theo thứ tự tôpô; **không** xoá cạnh; **không** đổi nhãn cạnh | Cho bất biến tóm tắt tại \(\tau(v)\) (P4) và cơ chế `FRESH` |

### 3.4. Quy ước đường đi không rỗng

Mọi đường đi trong định nghĩa chính phải có **ít nhất một cạnh** (\(\lvert\pi\rvert \ge 1\)).

> **Vì sao bắt buộc:** đường đi rỗng có \(\Lambda = \emptyset\), và \(\emptyset \sqsubseteq S\) cho
> **mọi** \(S \subseteq \mathcal{L}\). Nếu tính đường đi rỗng thì **không tồn tại** truy vấn âm nào
> trên bất kỳ đồ thị nào → âm tính sound trở nên **vô nghĩa**.
>
> **Bằng chứng máy (Phase 52, độc lập):** bật đường đi rỗng → `amin(F[v])` chứa `\emptyset` ở
> **3 000 / 3 000** họ giả thiết.

### 3.5. Vị từ `FRESH` — bổ đề rủi ro cao nhất

Tóm tắt \(S[s]\) được tính **một lần** tại \(\tau(s)\) và không đổi sau đó. Đường đi **mới** sinh
ra sau đó không được phản ánh. Vì vậy một kết luận `FALSE` dựa trên \(S[s]\) có thể **sai** ở
thời điểm \(t > \tau(s)\).

\[
\mathrm{FRESH}(s,\mathcal{P},t,\log)
\;\Longrightarrow\;
\nexists\, \pi: s\rightsquigarrow t \text{ trong } G_t \setminus G_{\tau(s)} \text{ với } \Lambda(\pi)\sqsubseteq P,\ P \in \mathcal{P}
\]

`FRESH` phải thỏa **ba** yêu cầu: (1) **Sound**, (2) **Checkable** trong
\(O(\lvert\mathrm{tail}(s,t)\rvert\cdot\mathrm{polylog}\,n)\) hoặc \(O(1)\), (3) **Policy-relative**.

> **Bằng chứng máy về tính bắt buộc:** không có `FRESH` → **101 404 / 492 552** cặp cho kết quả
> `FALSE` **sai**. Đây là lý do `FRESH` là **giả thiết**, không phải chi tiết kỹ thuật.
>
> **Trạng thái:** `UNVERIFIED` — P5 **chưa có** chứng minh. P6 ("đường đi mới chỉ qua đuôi") và P7
> ("kiểm tra đuôi đủ") **chưa tồn tại** — tác giả phải phát biện.

### 3.6. Hướng khoa học đã chốt

| # | Quyết định | Nội dung | Trạng thái |
|---|---|---|---|
| **AD-1** | **Giữ Mô hình A** | \(\Lambda(\pi)\sqsubseteq P\) | **CHỐT** (Phase 51) |
| **AD-2** | **Không khôi phục Model B** thành mô hình chính | Model B đầy đủ là NP-complete trên DAG | **CHỐT** |
| **AD-3** | **Không** lặp lại "Model B không dùng được antichain" | Đã bị bác bỏ | **CHỐT** |
| **AD-4** | **Không** tuyên bố ngữ nghĩa Model A là tính mới | Có tiền lệ dày (DLCR, Chen & Singh, Landmark, P2H+) | **CHỐT** |
| **AD-5** | **Không** đánh dấu định lý nào là `PROVEN` | T1–T4, P1–P17 vẫn `PROPOSED` | **CHỐT** |
| **AD-6** | **Không** tạo số liệu thực nghiệm giả | Mọi số đều truy ngược được tới script | **CHỐT** |
| **AD-7** | **Không** ghi đè tài liệu Phase 51 | Lịch sử được giữ | **CHỐT** |

---

## 4. Phạm vi và giới hạn nghiên cứu

### 4.1. Bốn tầng bảo đảm — phân biệt bắt buộc

Bốn tầng này **không tương đương** và bài báo phải phân biệt rõ.

| Tầng | Nội dung | Ai chịu trách nhiệm | Đề tài này đảm bảo? |
|---|---|---|---|
| **T1-ĐG** | **Soundness cấp đồ thị**: `FALSE` ⟹ không có đường đi thỏa trong đồ thị **đã quan sát** | Chỉ mục | **✓ Có** — *nếu T1 chứng minh được* |
| **T2-ĐG** | **Tính đầy đủ của provenance**: đồ thị đã quan sát chứa **mọi** phụ thuộc thật | Hệ thống ghi log | **✗ Không** |
| **T3-CS** | **Tính đúng đắn của chính sách**: chính sách diễn đạt đúng ý muốn bảo mật | Người thiết kế chính sách | **✗ Không** |
| **T4-HS** | **An toàn hệ thống**: agent không bị ảnh hưởng bởi bất kỳ tấn công nào | Toàn hệ thống | **✗ Không** |

> **Tuyên bố chuẩn phải dùng trong bài báo:**
>
> *"Chúng tôi chứng minh tính đúng đắn cấp đồ thị: khi chỉ mục trả `FALSE`, không tồn tại đường
> đi thỏa chính sách trong đồ thị provenance đã ghi nhận. Chúng tôi **không** chứng minh rằng đồ thị
> đã ghi nhận là đầy đủ, rằng chính sách là đúng, hay rằng hệ thống nói chung là an toàn."*

**Bằng chứng ngoài lý thuyết cho giới hạn T2-ĐG** (`VERIFIED FACT`): TTP (Byrd 2026) đo được
recall chéo phiên giảm từ **100 % → 3 %** khi phụ thuộc đi qua ranh giới phiên mà không được đọc
lại. Một chỉ mục sound trên một đồ thị **không đầy đủ** vẫn có thể bỏ sót đường đi thỏa.

### 4.2. Trong phạm vi

- Mô hình A; đồ thị có hướng không chu trình (DAG); mô hình cập nhật U1 (chèn đỉnh theo thứ tự tôpô).
- Bảng chữ cái nhãn hữu hạn \(\mathcal{L}\), \(\sigma \ge 1\).
- Truy vấn ba giá trị: `TRUE` / `FALSE` / `UNKNOWN`.
- Tóm tắt `amin` một biến; phép kiểm tra bao hàm ngược.
- Vị từ `FRESH` theo chiều âm.

### 4.3. Ngoài phạm vi

| # | Ngoài phạm vi | Ghi chú |
|---|---|---|
| **1** | **Model B** (đường đi phải chứa đủ tập nhãn bắt buộc) | Hướng tương lai; NP-complete trên DAG |
| **2** | **U2** (chèn cạnh) | Làm tính bất biến tóm tắt **không còn đúng về nguyên tế** |
| **3** | **Nhãn cạnh động** | Giả thiết AS-3: nhãn bất biến sau khi gán |
| **4** | **Xoá phụ thuộc** | Mô hình U1 |
| **5** | **Multi-agent** | — |
| **6** | **Phát hiện prompt injection** | Là bài toán khác (NeuroTaint, TTP) |
| **7** | **Hành vi nguyển không có luồng thông tin** | Reachability không mô tả được ý định |
| **8** | **Cơ chế thực thi (enforcement)** | Đây là công cụ **pháp y** (forensic), sau sự việc |
| **9** | **\(\sigma = 0\)** | E-8 giả thiết \(\sigma \ge 1\) |
| **10** | **Các định lý chưa chứng minh** | T1–T4, P1–P17 |

### 4.4. Những tuyên bố bị cấm rõ ràng

Theo `NOVELTY_VERIFICATION_REPORT.md` §7 và `RESOLVED_PROBLEMS.md`:

- ❌ "chỉ mục động có ràng buộc nhãn **đầu tiên**" — DLCR (2022) đã có.
- ❌ "chứng nhận vắng mặt cho khả đạt **đầu tiên**" — BFL đã có (đồ thị phẳng, tĩnh).
- ❌ "chỉ mục khả đạt một phần **đầu tiên**" — GRAIL (2010) đã có.
- ❌ "kết hợp đúng đắn và động **đầu tiên**" — BFL + DBL/SEA 2025.
- ❌ "không có công trình nào trước đó" — tìm kiếm theo tên đơn thuần **đã được chứng minh là không
  đáng tin**: danh sách 47 tài liệu gốc của dự án **bỏ sót 7 bài** trực tiếp liên quan (DAGGER,
  IFCA, Chen & Singh, DLQ, Dyck-CFL, Bulteau et al., M2HL) — tất cả chỉ lộ ra qua rà soát 404
  truy vấn có hệ thống.
- ❌ "chúng tôi đã chứng minh" cho bất kỳ mệnh đề nào — `PROVED = 0` tại thời điểm hiện tại.
- ❌ "chúng tôi đã kiểm tra toàn bộ các trường hợp biên" — CE-5..CE-9 và CEA-3 **chưa** được kiểm
  chứng.

---

## 5. Các đóng góp dự kiến

> **Phân biệt bắt buộc:** cột "Trạng thái" cho biết đóng góp nào **đã xác minh** và đóng góp nào
> **còn là giả thuyết**. Không đóng góp nào ở trạng thái `PROVEN`.

### 5.1. Đóng góp **đã xác minh** (có bằng chứng truy vết được)

| # | Đóng góp | Bằng chứng | Mức | Nguồn |
|---|---|---|---|---|
| **V-1** | Khoảng trống "partial index without false negatives for dynamic graphs" là **có thật** | Trích nguyên văn §5.1 của CSUR 2025/2026, DOI `10.1145/3776737` | `VERIFIED FACT` | `14_.../01_` §2.4 |
| **V-2** | Model A và Model B **không tương đương** | 12 397 / 20 000 bộ ngẫu nhiên trả lời khác nhau | `TESTED` | `phase51_verify_v2.py` |
| **V-3** | Đẳng ẫu \(\mathcal{F}[v] \leftrightarrow \operatorname{amin}(\mathcal{F}[v])\) trong phạm vi giả thiết chính xác | 0 / 40 856 cặp sai | `TESTED` | `phase52_verify.py` EQ52-1 |
| **V-4** | `amin` + bao hàm ngược cho **cả hai** chiều | dương 0/30 861 sai; âm 0/14 251 sai | `TESTED` | EQ52-3a/3b |
| **V-5** | `amax` **không dùng được** cho cả hai chiều | 15 407 / 30 994 sai | `TESTED` | EQ52-6 |
| **V-6** | Phép **thành viên** trên `amin` sai ở chiều dương | 20 776 / 31 310 sai | `TESTED` | EQ52-4 |
| **V-7** | Join trên `amin` giữ **âm tính sound** (cả hai chiều) | 0 / 160 000 sai | `TESTED` | PO52-P2a/b |
| **V-8** | Join trên `amin` **không** giữ bảo hàm theo \(\sqsubseteq\) | 14 644 / 20 000 vi phạm | `TESTED` | PO52-P2c |
| **V-9** | Bất biến U1 của tóm tắt tại \(\tau(v)\) kèm âm tính sound | 0 / 492 552 sai | `TESTED` | PO52-P4a |
| **V-10** | **`FRESH` là bắt buộc** — đóng băng tóm tắt mà không có `FRESH` → âm tính giả | 101 404 / 492 552 cặp | `TESTED` | PO52-P4b (CE-1) |
| **V-11** | Quy ước đường đi không rỗng là **bắt buộc** cho âm tính sound | `amin` chứa `\emptyset` ở 3 000/3 000 khi bật đường đi rỗng | `TESTED` | EQ52-2b |
| **V-12** | Tóm tắt tách được khỏi chính sách (policy-independent) | 0 / 2 721 hộ sai | `TESTED` | PO52-P10 |
| **V-13** | Harness **có** khả năng phát hiện âm tính giả (bẫy kiểm chứng CT-1..CT-6) | 6 bẫy đều được phát hiện | `TESTED` | `PHASE52_COUNTEREXAMPLES.md` §4 |
| **V-14** | Nhật ký provenance thiếu phụ thuộc làm hỏng soundness của hệ thống thật | TTP (Byrd 2026) đo recall 100 % → 3 %; đính chính: đây là bằng chứng **cho giới hạn T2-ĐG**, không phải cho kết quả của đề tài | `VERIFIED FACT` | `13_...` §0.1 |
| **V-15** | Model B (đầy đủ) là **NP-complete** trên DAG | Zhang et al. 2023 §III | `ESTABLISHED PRIOR ART` | `03_...` §1.1 |

### 5.2. Đóng góp **còn là giả thuyết** (chưa chứng minh, chưa đo)

| # | Đóng góp | Loại | Trạng thái | Nghĩa vụ chứng minh |
|---|---|---|---|---|
| **H-1** | **T1 (Soundness)** — `FALSE` ⟹ không có đường đi thỏa | Định lý | `PROPOSED` — `NOT STARTED` | `PO52-T1` |
| **H-2** | **T2 (Ràng buộc bộ nhớ)** — \(\operatorname{mem}(I) \le \kappa\lvert V\rvert w\), \(\kappa\) không phụ thuộc \(\lvert\mathcal{P}\rvert\) | Định lý | `PROPOSED` — `NOT STARTED` | `PO52-T2` |
| **H-3** | **T3 (Bảo trì tăng dần)** — \(\sum T_{\text{ins}} \le \alpha\Phi(I_n)-\Phi(I_0)+\beta n\) | Định lý | `PROPOSED` — `NOT STARTED` | `PO52-T3` |
| **H-4** | **T4 (Trade-off bộ nhớ – khả năng chứng nhận)** — \(\mathrm{CR}^{+}\) so với ngân sách \(B\) | Định lý | `PROPOSED` — `NOT STARTED` | `PO52-T4` |
| **H-5** | **P5/P6/P7** — vị từ `FRESH` sound, checkable, policy-relative | Bổ đề | `UNVERIFIED` — `NOT STARTED` | `PO52-P5/P6/P7` |
| **H-6** | Đặc trưng \(\mathcal{F}(B)\) — đường cong \(\mathrm{CR}^{+}\) so với ngân sách bộ nhớ | Đối tượng đo | `UNVERIFIED` — **chưa đo** | `NA-14` |
| **H-7** | Bộ chứng nhận vi sai (differential certification harness) | Phương pháp | `PROPOSED` — một phần đã có (`CT-*`) | O5 |
| **H-8** | Instantiation cho runtime monitoring của AI Agent | Ứng dụng | `PROPOSED` — **chỉ là instantiation**, không phải trụ cột | O7 |

### 5.3. Đóng góp **vô điều kiện**

| # | Đóng góp | Vì sao vô điều kiện |
|---|---|---|
| **U-1** | **Bộ chứng nhận vi sai** (differential certification harness) | Không phụ thuộc vào việc chỉ mục có tồn tại hay không; là "sàn" của dự án — nếu mọi thứ khác thất bại, nó vẫn còn giá trị và vẫn xuất bản được |

---

## 6. Sơ đồ cấu trúc repository

```
NCKH/                                          ← repository gốc (public)
├── README.md                                  ← tài liệu này
├── .gitignore
├── scimagojr 2025.csv                         ← SCImago 2025 (quartile tạp chí)
│
└── AI_SECURITY_RESEARCH_2027/                 ← toàn bộ không gian nghiên cứu
    ├── README.md                              ← mục lục chi tiết của kho nghiên cứu
    ├── RESEARCH_PROGRESS.md
    ├── CLAIM_EVIDENCE_LEDGER.csv              ← sổ theo dõi tuyên bố & bằng chứng
    ├── PROVENANCE_DATA_CONTRACT.md            ← hợp đồng dữ liệu & kiểm tra provenance
    │
    ├── 00_EXECUTIVE_SUMMARY/                  ← quyết định, bằng chứng, cổng
    ├── 01_LITERATURE_REVIEW/                  ← giao thức tìm kiếm, log, ma trận, papers đã xác minh
    ├── 02_NOVELTY_ANALYSIS/                   ← tương đương toán học, khoảng trống, báo cáo novelty
    ├── 03_TOPIC_SELECTION/                    ← đề tài cuối, ứng viên, phân tích độ nhạy
    ├── 04_MATHEMATICAL_MODEL/                 ← định nghĩa, phát biểu bài toán, độ phức tạp, phản ví dụ
    ├── 05_ALGORITHM/                          ← thuật toán đề xuất, baseline, mã giả, so sánh
    ├── 06_EXPERIMENTS/                        ← kế hoạch thực nghiệm, dataset, oracle, tái lập
    ├── 07_PUBLICATION/                        ← chọn tạp chí, tuyên bố novelty, dàn ý, đóng góp
    ├── 08_LEARNING_ROADMAP/                   ← lộ trình học 52 tuần, tài nguyên, toán học
    ├── 09_PEER_REVIEW/                        ← phản biện giả lập, quyết định biên tập
    ├── 10_RESEARCH_PORTFOLIO/                 ← kế hoạch sự nghiệp, đối chiếu sự nghiệp
    ├── 11_RESEARCH_FOUNDATION_AUDIT/           ← kiểm toán nền tảng (SLR, PRISMA, novelty audit, dataset audit)
    ├── 13_FINAL_RESEARCH_VALIDATION/          ← kiểm tra trùng lặp, phản ví dụ, thuật toán đã sửa
    ├── 14_RESEARCH_STARTER_KIT_VI/            ← bộ tài liệu tự học bằng tiếng Việt (cho người mới)
    ├── 15_Q1_RESEARCH_BLUEPRINT_VI/           ← ★ BỘ KHUNG CHÍNH — 31 tài liệu Q1
    ├── INDEPENDENT_RESEARCH_AUDIT/            ← kiểm toán độc lập, chứng minh soundness, tái lập
    │
    └── _tools/                                ← công cụ kiểm chứng (Python)
        ├── audit/                             ← scanner nhất quán, verify toán học, đối chiếu DOI
        └── papers/                            ← toàn văn bài báo đã đọc (có bản quyền → chỉ trích dẫn)
```

### 6.1. Quy ước đường dẫn

Tất cả đường dẫn trong tài liệu này là **tương đối so với thư mục gốc repository** (`NCKH/`).
Các tài liệu trong `AI_SECURITY_RESEARCH_2027/` dùng đường dẫn tương đối so với
`AI_SECURITY_RESEARCH_2027/`.

---

## 7. Chức năng từng thư mục

| Thư mục | Chức năng | Trạng thái |
|---|---|---|
| `00_EXECUTIVE_SUMMARY/` | Quyết định nghiên cứu, bằng chứng tổng hợp, các cổng (gates) | Hoàn tất |
| `01_LITERATURE_REVIEW/` | Giao thức tìm kiếm PRISMA, log 34 truy vấn, ma trận 27 công trình × 34 trường, 10 phân tích mức phương pháp/chứng minh/thực nghiệm | Hoàn tất |
| `02_NOVELTY_ANALYSIS/` | 18 bài toán chuẩn được phân xử, OP-1..OP-8, báo cáo novelty với sổ rủi ro | Hoàn tất |
| `03_TOPIC_SELECTION/` | 7 ứng viên được đánh giá lại + 12 ứng viên mới, MCDA, phân tích độ nhạy (kể cả kịch bản thù địch) | Hoàn tất |
| `04_MATHEMATICAL_MODEL/` | Định nghĩa, phát biểu bài toán, phân tích độ phức tạp, ứng viên định lý, phản ví dụ | Hoàn tất |
| `05_ALGORITHM/` | Thuật toán đề xuất (APEX), baseline, mã giả, bảng so sánh | **Thiết kế — chưa hiện thực** |
| `06_EXPERIMENTS/` | Kế hoạch thực nghiệm, kế hoạch dataset, oracle, tiêu chí thành công, hướng dẫn tái lập | **Kế hoạch — chưa chạy** |
| `07_PUBLICATION/` | Chọn tạp chí (SCImago 2025), tuyên bố novelty, dàn ý, tuyên bố đóng góp | Kế hoạch |
| `08_LEARNING_ROADMAP/` | Lộ trình học 52 tuần, tài nguyên học tập, lộ trình toán học, lịch 1 950 giờ | Hoàn tất |
| `09_PEER_REVIEW/` | Ba reviewer giả lập (toán học, thuật toán, AI security) + quyết định biên tập | Hoàn tất |
| `10_RESEARCH_PORTFOLIO/` | Kế hoạch hồ sơ năng lực, đối chiếu định hướng sự nghiệp | Hoàn tất |
| `11_RESEARCH_FOUNDATION_AUDIT/` | Kiểm toán nền tảng: SLR theo PRISMA, ma trận 10 trục, audit novelty (mối đe dọa/bằng chứng ngược), audit dataset, khoảng trống, hướng nghiên cứu | Hoàn tất |
| `13_FINAL_RESEARCH_VALIDATION/` | Kiểm tra trùng lặp, phản ví dụ, thuật toán đã sửa, phương án nghiên cứu | Hoàn tất |
| `14_RESEARCH_STARTER_KIT_VI/` | **Bộ 20 tài liệu tự học bằng tiếng Việt** cho người mới: tổng quan đề tài, nền tảng toán, nền tảng AI security, mô hình, dữ liệu, phương pháp, kế hoạch 15 tháng, tự đánh giá | Hoàn tất |
| `15_Q1_RESEARCH_BLUEPRINT_VI/` | **★ Bộ khung Q1 chính** — 31 tài liệu: định hướng, phạm vi, phát biểu bài toán, câu hỏi nghiên cứu, giả thuyết, đóng góp, định lý, mô hình tối ưu, thuật toán, kiểm toán novelty, thực nghiệm, ứng dụng AI agent, chiến lược công bố, phản biện, rủi ro, roadmap 1 950 giờ, việc tác giả phải tự làm | Hoàn tất (Phase 52) |
| `INDEPENDENT_RESEARCH_AUDIT/` | Kiểm toán kỹ thuật, kiểm chứng toán học, chứng minh soundness, phân tích độ phức tạp, giao thức thực nghiệm, so sánh baseline, hướng dẫn tái lập, quyết định nghiên cứu, changelog | Hoàn tất |
| `_tools/audit/` | Các script kiểm chứng: scanner nhất quán Phase 51/52, verify toán học 23 phát biểu, đối chiếu DOI/quartile, sinh ma trận so sánh | Hoạt động |
| `_tools/papers/` | Toàn văn bài báo đã đọc (DLCR, SEA 2025, NeuroTaint, PACE, Fides, RLC, TTP, GRAIL, Landmark, P2H+…) | Kiểm kê — **không** được đưa toàn văn có bản quyền lên repo công khai |

---

## 8. Lộ trình đọc tài liệu

> **Không** đọc tuần tự. Dưới đây là bốn lộ trình theo vai trò.

### 8.1. Tác giả — bắt đầu tuần 1 (≈ 8 giờ)

| # | Tài liệu | Mục đích | Giờ |
|---|---|---|---|
| 1 | `15_.../00_DOC_TRUOC_KHI_BAT_DAU.md` | Bứng tranh toàn cảnh + checklist 30 ngày | 45 |
| 2 | `15_.../FINAL_Q1_RESEARCH_BLUEPRINT_VI.md` | Bản tóm tắt một tài liệu duy nhất | 60 |
| 3 | `15_.../02_PHAM_VI_VA_GIOI_HAN.md` | Biết rõ **không** làm gì | 40 |
| 4 | `15_.../03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` | Bài toán chính xác | 90 |
| 5 | `15_.../04_CAU_HOI_NGHIEN_CRU.md` | Ba RQ | 70 |
| 6 | `15_.../06_DONG_GOP_KHOA_HOC_COT_LOI.md` | Đóng góp cốt lõi + 16 tuyên bố cấm | 60 |
| 7 | `15_.../17_RUI_RO_VA_GO_NO_GO.md` | Tiêu chí giết + cổng chặn | 60 |
| 8 | `15_.../19_CONG_VIEC_TAC_GIA_PHAI_TU_NGHIEN_CU.md` | Biết việc nào **của bạn** | 45 |
| | | | **≈ 470 phút ≈ 8 giờ** |

**Sau đó:** `20_` (câu hỏi mở) → `07_` (định lý) → `08_` (mô hình tối ưu) → `09_` (thuật toán) →
`12_` (thực nghiệm) → `13_` (AI Agent) → `10_` (kiểm toán novelty) → `15_`/`16_` (công bố) →
`14_` (sản phẩm) → `18_` (roadmap) → `21_` (tài liệu tham khảo).

### 8.2. Người mới bắt đầu — bộ tự học 14_

| Bước | Tài liệu | Thời gian |
|---|---|---|
| 0 | `14_.../01_TONG_QUAN_DE_TAI.md` → `02_BO_KHUNG_NGHIEN_CRU.md` | 1 buổi |
| 1 | `14_.../05_NEN_TANG_TOAN_HOC.md` (§12, §14, §16, §18, §22, §24) | 2–3 tuần |
| 2 | `14_.../07_MO_HINH_VA_HUONG_THUAT_TOAN.md` (§7, §9) | 1 tuần |
| 3 | `14_.../06_NEN_TANG_AI_SECURITY.md` (phần V) | 1 tuần |
| 4 | `14_.../03_KHOANG_TRONG_VA_TINH_MOI.md` → `04_TONG_QUAN_TAI_LIEU.md` → `15_` → `22_` | 2–3 tuần |
| 5 | `14_.../09_PHUONG_PHAP_NGHIEN_CRU.md` → `08_PHUONG_AN_DU_LIEU.md` → `23_` | 1 tuần |

### 8.3. Người đọc bên ngoài — muốn nắm nhanh

| # | Tài liệu | Nội dung |
|---|---|---|
| 1 | `15_.../FINAL_Q1_RESEARCH_BLUEPRINT_VI.md` | Toàn bộ khung trong 1 file |
| 2 | `15_.../16_PHAN_BIEN_KHOA_HOC_GIA_LAP.md` | Ba reviewer giả lập — **đọc để biết đề tài yếu ở đâu** |
| 3 | `15_.../20_CAU_HOI_KHOA_HOC_CHUA_CO_LOI_GIAI.md` | Trạng thái từng tuyên bố |
| 4 | `AI_SECURITY_RESEARCH_2027/CLAIM_EVIDENCE_LEDGER.csv` | Sổ tuyên bố & bằng chứng — bảng tra cứu nhanh |

### 8.4. Người đọc kỹ thuật — muốn kiểm tra tính nghiêm ngặt

| # | Tài liệu | Nội dung |
|---|---|---|
| 0 | `15_.../SEMANTIC_CONSISTENCY_AUDIT.md` | **Bắt đầu ở đây** — kiểm toán mâu thuẫn Model A/B |
| 1 | `15_.../PHASE52_FORMAL_DEFINITIONS_VI.md` | **16 định nghĩa đã khóa** (D52-0..D52-16) |
| 2 | `15_.../PHASE52_AUTHOR_DECISION_REGISTER.md` | 8 quyết định còn bỏ ngỏ — **tất cả `PENDING`** |
| 3 | `15_.../PHASE52_PROOF_OBLIGATIONS.md` | T1–T4, P1–P17 — phân rã nghĩa vụ chứng minh |
| 4 | `15_.../03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` | Định nghĩa chuẩn xác |
| 5 | `15_.../07_KHUNG_DINH_LY_VA_BO_DE.md` | T1–T4, bổ đề, phản ví dụ — trạng thái `PROPOSED` |
| 6 | `15_.../12_PHUONG_PHAP_THUC_NGHIEM.md` | Giao thức kiểm chứng |
| 7 | `15_.../21_DANH_MUC_TAI_LIEU_DA_XAC_MINH.md` | DOI nào đã xác minh, DOI nào **sai** |

---

## 9. Trạng thái Phase 51 và Phase 52

### 9.1. Phase 51 — Kiểm toán nhất quán ngữ nghĩa

**Commit:** `2a58c00` · **Tài liệu:** `15_.../SEMANTIC_CONSISTENCY_AUDIT.md`

| Phát hiện | Mức độ | Xử lý |
|---|---|---|
| Bản nháp trước đây dùng công thức của **Model B** (\(P\subseteq\Lambda(\pi)\)) trong khi tuyên bố **Model A** (\(\Lambda(\pi)\subseteq P\)) | **Mâu thuẫn mức định nghĩa** | ✅ Đã sửa toàn bộ |
| Lấy tóm tắt **siêu xấp xỉ** (phần tử tối đa) làm cơ sở của âm tính sound | **Sai chiều** | ✅ Đã sửa → dùng `amin` |
| Mã giả oracle không đếm cạnh \(k \ge 1\) | Sai quy ước | ✅ Đã sửa (M-5) |
| Tuyên bố "Model B không sử dụng được antichain" | **Bị bác bỏ** (0/5 000 sai) | ✅ Gỡ bỏ, ghi lại là `REFUTED` để chống lặp lại |

**Kết quả quét cuối:** 0 lỗi, 0 cảnh báo.

### 9.2. Phase 52 — Đóng băng lý thuyết & sổ quyết định tác giả

**Commit:** `02dc8f9` · **6 tài liệu mới** trong `15_.../`

| Tài liệu | Nội dung |
|---|---|
| `PHASE52_AUTHOR_DECISION_REGISTER.md` | Sổ đăng ký **Q1–Q8** — 9 cột, **tất cả `PENDING`** |
| `PHASE52_FORMAL_DEFINITIONS_VI.md` | **16 định nghĩa đã khóa** (D52-0..D52-16) |
| `PHASE52_PROOF_OBLIGATIONS.md` | **21 nghĩa vụ** (P1–P17) + **4 định lý** (T1–T4) + đồ thị phụ thuộc |
| `PHASE52_COUNTEREXAMPLES.md` | CE-1..CE-9 (4 đã dựng máy, 5 còn phải dựng) + CEA-1..CEA-6 + CT-1..CT-6 |
| `PHASE52_CONSISTENCY_REPORT.md` | 6 lớp nhất quán (C1–C6) + 7 mức độ kiện (X1–X7) + 7 lỗi đã sửa (ERR-52-01..07) |
| `PHASE52_NEXT_ACTIONS.md` | Lộ trình ≈ 193 giờ, Giai đoạn 0–4, cổng G0 / G-L / G-E |

**Thống kê Phase 52:**

| Hạng mục | Số lượng |
|---|---|
| Định nghĩa đã khóa | **16** (D52-0..D52-16) |
| Nghĩa vụ chứng minh đã phân rã | **21** (P1–P17) + T1–T4 |
| Phát biểu kiểm chứng bằng máy | **23** → **23/23 PASS** |
| Định lý ở trạng thái `PROVEN` | **0** |
| Quyết định tác giả tự ý ghi `ACCEPTED` | **0** — tất cả Q1–Q8 vẫn `PENDING` |
| Phản ví dụ đã dựng | **16** (CE-1..CE-4, CEA-1..CEA-6, CT-1..CT-6) |
| Phản ví dụ còn phải dựng | **5** (CE-5..CE-9) |
| Lỗi nhất quán đã sửa | **7** (ERR-52-01..07) |
| Quét tự động | 2 scanner, 31 file, 13 820 dòng, 686 bảng → **0 lỗi, 0 cảnh báo** |

### 9.3. Số liệu kiểm chứng máy (Phase 52) — đầy đủ

| Phép thử | Tập mẫu | Kết quả | Mức |
|---|---|---|---|
| EQ52-1 — đẳng ẫu \(\mathcal{F}[v]\leftrightarrow\operatorname{amin}\) | 40 856 cặp | **0 sai** | `TESTED` |
| EQ52-2a — EQ52-1 khi bao gồm đường đi rỗng | 24 000 | 0 sai | `TESTED` |
| EQ52-2b — `amin` chứa \(\emptyset\) khi bật đường đi rỗng | 3 000 | 3 000/3 000 (hỏng) | `TESTED` |
| EQ52-3a — dương tính sound | 30 861 mẫu | **0 sai** | `TESTED` |
| EQ52-3b — âm tính sound | 14 251 mẫu | **0 sai** | `TESTED` |
| EQ52-4 — phép thành viên trên `amin` | 31 310 mẫu | 20 776 sai | `TESTED` (hỏng) |
| EQ52-6 — `amax` | 30 994 mẫu | 15 407 sai | `TESTED` (hỏng) |
| PO52-P2a/b — join âm tính sound | 160 000 cặp | **0 sai** | `TESTED` |
| PO52-P2c — join giữ bảo hàm | 20 000 | 14 644 vi phạm | `TESTED` (hỏng) |
| PO52-P3a/b — join kết hợp / giao hoán | 20 000 × 2 | 0 vi phạm | `TESTED` |
| PO52-P4a — bất biến U1 tại \(\tau(v)\) | 492 552 cặp | **0 sai** | `TESTED` |
| PO52-P4b — đóng băng mà không có `FRESH` | 492 552 cặp | 101 404 sai | `TESTED` (hỏng) |
| PO52-P10 — tách độc lập chính sách | 2 721 hộ | 0 sai | `TESTED` |
| E-1, E-9, E-12, E-11 — trường hợp biên | 3 000 / 2 715 / 6 256 / 22 077 | 0 vi phạm | `TESTED` |

> **Giới hạn bắt buộc:** tất cả đều là **kiểm chứng máy trên mẫu ngẫu nhiên hữu hạn**. Chúng
> **không** thay thế chứng minh. Đây là lý do mọi nghĩa vụ trong `PHASE52_PROOF_OBLIGATIONS.md`
> đều có mục "Phần chưa chứng minh".

---

## 10. Quyết định khoa học còn chờ tác giả

Tám quyết định sau **chưa** được tác giả ký. Chúng **không** thể được giải quyết bằng máy — đây
là lựa chọn khoa học.

| # | Quyết định | Lựa chọn | Khuyến nghị kỹ thuật | Trạng thái | Ưu tiên |
|---|---|---|---|---|---|
| **Q1** | Biến tóm tắt nào làm cơ sở | (a) một antichain **tối thiểu**; (b) một biến **upward-closed** | **(a)** | `PENDING` | Rất cao |
| **Q2** | Phạm vi âm tính sound trong T1 | (a) chỉ âm tính; (b) cả hai chiều | **(b)** | `PENDING` | Cao |
| **Q3** | Có nêu Model B là hướng tương lai không | (a) Có; (b) Không | **(a)** | `PENDING` | Cao |
| **Q4** | Phạm vi tuyên bố tính mới | (a) Thu hẹp; (b) Giữ rộng | **(a)** | `PENDING` | Rất cao |
| **Q5** | Có dùng `FRESH` theo chiều âm không | (a) Có; (b) Chỉ chiều dương | **(a)** | `PENDING` | Cao |
| **Q6** | Ngân sách giờ cho giai đoạn sửa lại khung | (a) Không tính; (b) Phân bổ lại | **(a)** | `PENDING` | Trung bình |
| **Q7** | Có thực hiện KC-1 (đối chiếu BFL) sớm không | (a) Có, tháng 1; (b) Trì hoãn | **(a)** | `PENDING` | Cao |
| **Q8** | Quy ước đường đi không rỗng trong bài báo | (a) ≥ 1 cạnh; (b) xử lý riêng \(s=t\) | **(a)** | `PENDING` | Rất cao |

> **Khuyến nghị của agent KHÔNG phải quyết định của tác giả.** Cột "Khuyến nghị kỹ thuật" ghi lại
> đánh giá kèm căn cứ; nó **không** tự động chuyển trạng thái. Bảng ký nằm ở §12 của
> `PHASE52_AUTHOR_DECISION_REGISTER.md`.

**Cổng G0** (đầu Giai đoạn 1 — tuần 2–6): **không** viết bất kỳ lập luận toán học nào trước khi
Q1–Q8 được chốt, vì Q1 quyết định **toàn bộ** phát biểu của P1–P17 và T1–T4.

---

## 11. Định lý chưa được chứng minh

### 11.1. Bốn định lý chính

| Mã | Phát biểu (rút gọn) | Phụ thuộc | Trạng thái |
|---|---|---|---|
| **T1** | Nếu chỉ mục thỏa âm tính sound + bất biến U1 + `FRESH` thì `I(Q)=FALSE` ⟹ không có đường đi thỏa \(\mathcal{P}\) (tức \(\mathrm{FNR}(I)=0\)) | P1–P4, P5, P8 | **`NOT STARTED`** |
| **T2** | \(\exists\,\kappa=\kappa(\sigma,\mathscr{P})\) sao cho \(\operatorname{mem}(I)\le\kappa\lvert V\rvert w\), và \(\kappa\) **không** phụ thuộc \(\lvert\mathcal{P}\rvert\) | P9, P10, P11 | **`NOT STARTED`** |
| **T3** | \(\sum_{i=1}^n T_{\text{ins}}(v_i) \le \alpha\Phi(I_n)-\Phi(I_0)+\beta n\), và sau mỗi lần chèn \(I_i\) vẫn thỏa T1 | P12–P15 | **`NOT STARTED`** |
| **T4** | \(\mathrm{CR}^{+}(I)\le\min(1,\varphi(\operatorname{mem}(I)/n))\); và với mọi \(\varepsilon>0\), tồn tại \(I_\varepsilon\) với \(\operatorname{mem}(I_\varepsilon)=O(n)\) và \(\mathrm{CR}^{+}(I_\varepsilon)\ge\alpha-\varepsilon\) | P15–P17 | **`NOT STARTED`** |

### 11.2. Bổ đề then chốt

| Mã | Nội dung | Trạng thái | Rủi ro |
|---|---|---|---|
| **PO52-EQ1** | Đẳng ẫu \(\mathcal{F}[v]\leftrightarrow\operatorname{amin}(\mathcal{F}[v])\) | `MACHINE-CHECKED` + lập luận sơ bộ | Nền tảng |
| **PO52-P2** | Âm tính sound của phép join trên `amin` | `MACHINE-CHECKED` | **Rất cao** |
| **PO52-P3** | Join kết hợp – giao hoán (chiều tối thiểu) | `MACHINE-CHECKED` | Cao |
| **PO52-P4** | Bất biến U1 + âm tính sound tại \(\tau(v)\) | `MACHINE-CHECKED` | **Rất cao** |
| **PO52-P5** | `FRESH` kiểm tra được (sound + checkable + policy-relative) | **`UNVERIFIED`** | **RỦI RO CAO NHẤT** |
| **PO52-P6** | Đường đi mới chỉ qua đuôi | **`NOT STARTED`** | Rất cao — **tác giả phải phát biện** |
| **PO52-P7** | Kiểm tra đuôi đủ | **`NOT STARTED`** | Cao |
| **PO52-P8** | `project` giữ âm tính sound | **`NOT STARTED`** | Rất cao |
| **PO52-P9** | Giới hạn Sperner | `NOT STARTED` | Thấp — ~1 giờ |
| **PO52-P10** | Tách độc lập chính sách | `MACHINE-CHECKED` | Cao |
| **PO52-P11** | Chi phí `project` | `NOT STARTED` | Trung bình |
| **PO52-P12** | Đơn điệu chi phí cập nhật | `NOT STARTED` | Cao |
| **PO52-P13** | Chặn tổng tăng kích thước tóm tắt | `NOT STARTED` | Trung bình |
| **PO52-P14** | `FRESH` tương thích cập nhật | `NOT STARTED` | Cao |
| **PO52-P15** | Chuẩn hoá giữ \(\mathrm{CR}^{+}\) | `NOT STARTED` | Trung bình |
| **PO52-P16** | Đơn điệu theo tham số cấu hình | `NOT STARTED` | Trung bình |
| **PO52-P17** | Trần trên cho cấu trúc cụ thể | `NOT STARTED` | Cao |

### 11.3. Phản ví dụ còn phải dựng

| Mã | Nội dung | Trạng thái | Ảnh hưởng |
|---|---|---|---|
| **CE-5** | Lớp đồ thị mà mọi chỉ mục sound-partial cần \(\Omega(\lvert V\rvert^2)\) bộ nhớ | `CHƯA DỰNG` | Phủ định **T2** |
| **CE-6** | Lịch sử chèn mà tổng chi phí là \(\Omega(n^2)\) | `CHƯA DỰNG` | Phủ định **T3** (RB-3.2) |
| **CE-7** | Lịch sử chèn mà \(\Phi(I_n)\) không phản ánh công việc tồn đọng | `CHƯA DỰNG` | Phải làm **trước** CE-6 |
| **CE-8** | Lớp workload mà \(\mathrm{CR}^{+}\to0\) khi \(B=O(n)\) | `CHƯA DỰNG` | Phủ định phần cận dưới của **T4** |
| **CE-9** | Lớp đồ thị mà mọi cấu trúc đều có trần trên thấp hơn nhiều | `CHƯA DỰNG` | \(\alpha\) là giới hạn |
| **CEA-3** | \(\sigma = 0\) | `CHƯA DỰNG` | Đã loại trừ bằng giả thiết \(\sigma\ge1\) (E-8) |

> **Nguyên tắc phòng ngừa tự đánh giá quá cao:** không được viết "chúng tôi đã kiểm tra toàn bộ
> các trường hợp biên" khi 5 phản ví dụ (CE-5..CE-9) và 1 trường hợp biên (CEA-3) **chưa** được
> kiểm chứng. Và: **không** tìm được phản ví dụ **không phải** bằng chứng định lý đúng.

### 11.4. Điều kiện ý nghĩa khoa học cho T1

| Mã | Kiểm tra | Nội dung | Trạng thái |
|---|---|---|---|
| **KC-1** | So sánh với điều kiện soundness của họ **BFL** | Nếu T1 chỉ là BFL viết lại → đóng góp yếu | **CHƯA LÀM** — ưu tiên cao nhất, tháng 1, 4–6 giờ |
| **KC-2** | T1 có chỉ là **mệnh đề định nghĩa** không? | Phải chứng minh `FRESH` **thực sự** suy ra nó | Phụ thuộc PO52-P5/P6/P7 |
| **KC-3** | T1 có là hệ quả của DLCR (đầy đủ) không? | Nếu có → đóng góp không có | Chưa làm |

---

## 12. Trạng thái thực nghiệm và dataset

### 12.1. Trạng thái thực nghiệm — **chưa có kết quả nào**

> **Không** có tuyên bố nào về kết quả thực nghiệm của đề tài ở trạng thái "VERIFIED" — vì đề tài
> **chưa** chạy thực nghiệm nào. Đó là **đúng** và **phải giữ nguyên**.

| Hạng mục | Trạng thái |
|---|---|
| Oracle (đáp án chuẩn) | **Thiết kế** — `12_...` §1.2 định nghĩa Oracle A và Oracle B (cả hai là **hai hiện thực của Model A**, không phải Model A / Model B) |
| Harness kiểm chứng vi sai | **Một phần** — các bẫy `CT-1..CT-6` đã được dựng và xác nhận |
| Workload generator | **Chưa hiện thực** |
| Baseline comparison | **Chưa chạy** |
| \(\mathrm{CR}^{+}\) thực tế với biến tối thiểu | **CHƯA ĐO** — khoảng trống đã biết từ Phase 51 |
| Bộ nhớ thực tế của thiết kế một biến tối thiểu | **CHƯA ĐO** |
| Đường cong \(\mathcal{F}(B)\) | **CHƯA DỰNG** |

### 12.2. Dataset — ba nhóm, trạng thái thu thập

| Nhóm | Mục đích | Trạng thái |
|---|---|---|
| **D1** — Dataset công khai (agent-trace) | Đánh giá quyết định; cấu trúc nhân quả + đa dạng nhãn thật | **Chưa thu thập.** Rà soát 20 ứng viên, 7 truy cập được, **0** thỏa cả 7 yêu cầu |
| **D2** — Trace tự sinh có instrumentation | Đầu vào có ground truth cạnh — loại bỏ lỗi suy luận | **Chưa triển khai.** Khả thi, kiểm soát được |
| **D3** — Đồ thị tổng hợp (synthetic) | Kiểm soát cấu trúc; quét \(n\) tới \(10^5\) | **Kế hoạch** — 8 họ generator (`SYN-CHAIN`, `SYN-LAYER`, `SYN-TREE`, `SYN-DAG`, `SYN-GRID`, `SYN-WIDE`, `SYN-BRANCH`, `SYN-ANTICHAIN`), tất cả seeded |
| **D4** — Benchmark chuẩn | Bối cảnh, không phải đánh giá chính | **Không dùng làm bằng chứng bảo mật** — nhãn là tự chọn nên số liệu \(\mathrm{CR}^{+}\) trên đó **không có nghĩa** cho tuyên bố an toàn |

> **Phương án C (lý thuyết + synthetic) là mặc định**, không phải dự phòng. Vấn đề thực sự của
> ứng dụng **không phải** là thiếu dữ liệu, mà là **tính đầy đủ của việc ghi log** — điều mà một
> dataset sẵn có không giải quyết được.

### 12.3. Yêu cầu dữ liệu tối thiểu (cổng tuần 24)

- [ ] ≥ 1 dataset công khai **hoặc** một corpus tự sinh có tài liệu, kèm `MANIFEST.json` + checksum.
- [ ] Đồ thị provenance với cạnh **tường minh, đáng tin** cho đánh giá chính.
- [ ] \(k_{\text{eff}} \ge 4\) trên dataset chính (hoặc thu hẹp tuyên bố).
- [ ] ≥ 2 chính sách khác nhau về \(\lvert\Psi\rvert\).
- [ ] Có cả dương tính thật **và** âm tính thật (để monitor không thể "đúng" một cách tầm thường).
- [ ] Generator tổng hợp sinh được \(n = 10^5\) một cách tất định.

### 12.4. Hợp đồng dữ liệu

Chi tiết schema, quy tắc tính hợp lệ, kiểm tra provenance, và quản trị dataset:
[`AI_SECURITY_RESEARCH_2027/PROVENANCE_DATA_CONTRACT.md`](AI_SECURITY_RESEARCH_2027/PROVENANCE_DATA_CONTRACT.md).

---

## 13. Hướng dẫn bắt đầu nghiên cứu

### 13.1. Việc tác giả phải tự thực hiện

> **Ranh giới AI ↔ tác giả.** Tài liệu này **không** thay bạn đưa ra quyết định khoa học, viết
> chứng minh, hay tạo ra số liệu.

| AI **đã** làm | Tác giả **phải** làm |
|---|---|
| Khung lý thuyết, định nghĩa, giả thuyết | **Chứng minh** hoặc **bác bỏ** |
| Thiết kế phương pháp thực nghiệm | **Chạy** và tạo ra số liệu |
| Ma trận so sánh, khung phản biện | **Đối chiếu** với công trình mới |
| Tổng hợp tài liệu tham khảo | **Đọc toàn văn**, trích dẫn chính xác |
| Đề xuất cấu trúc thuật toán | **Thiết kế và hiện thực** |
| Viết bản nháp các tài liệu này | **Viết bài báo** |

Chi tiết: `15_.../19_CONG_VIEC_TAC_GIA_PHAI_TU_NGHIEN_CU.md`.

### 13.2. Năm việc đầu tiên (≈ 25 giờ)

| # | Việc | Ước lượng | Ưu tiên |
|---|---|---|---|
| 1 | Đọc `PHASE52_AUTHOR_DECISION_REGISTER.md` và đóng **Q1** | 2 giờ | **Tuyệt đối** |
| 2 | Đóng **Q2–Q8** (đặc biệt Q8 — gần như đã chốt) | 8 giờ | Cao |
| 3 | Chạy NA-4 — bổ sung 6 trường hợp biên B1–B6 vào `phase52_verify.py` | 6 giờ | Cao |
| 4 | Chạy NA-5 — đọc BFL và đối chiếu điều kiện soundness (**KC-1**) | 8 giờ | **Cao nhất** |
| 5 | Cập nhật `15_.../README.md` + `EXECUTION_STATUS_VI.md` sau khi chốt | 1 giờ | Thấp |

### 13.3. Ngân sách và mốc thời gian

| # | Mốc | Ngày | Nội dung |
|---|---|---|---|
| 1 | **Bắt đầu** | **07/12/2026** | Tuần 1 |
| 2 | **G2** | 23/01/2027 | Đọc xong 4 bài quyết định → kết luận K1/K2/K6 |
| 3 | G4 (K5) | 26/03/2027 | Generator tổng hợp hoặc prototype instrumentation |
| 4 | **G5/G6** | 02/04/2027 | Bản nháp T1 + kết quả đo antichain |
| 5 | G7 | 08/10/2027 | \(\mathcal{F}(B)\) đo được; ít nhất một RQ PASS |
| 6 | G8 | 03/12/2027 | Bản thảo + artifact |
| 7 | **Nộp** | **06/02/2028** | Hạn cứng tuần 61 |
| 8 | Kết thúc | 05/03/2028 | Tuần 65 |

**Ngân sách:** 1 950 giờ · 30 giờ/tuần · 65 tuần. Chi tiết:
`15_.../18_LIEN_KET_VOI_ROADMAP_1950_GIO.md`.

---

## 14. Hướng dẫn chạy công cụ kiểm chứng

> Tất cả công cụ đều **chỉ đọc** đầu vào từ repository và **không** ghi ra ngoài phạm vi `_tools/audit/`.

### 14.1. Yêu cầu

- **Python 3.10+** (khuyến nghị 3.13 — đã kiểm chứng trên 3.13).
- Không cần package ngoài: các script kiểm chứng dùng **chỉ thư viện chuẩn**
  (`random`, `itertools`, `collections`, `re`, `pathlib`).
- Chạy từ thư mục `AI_SECURITY_RESEARCH_2027/_tools/audit/`.

### 14.2. Ba script kiểm chứng chính

```powershell
cd AI_SECURITY_RESEARCH_2027\_tools\audit

# 1) Scanner nhất quán Phase 51 — 9 quy tắc kỹ thuật trên 31 file Markdown
py.exe phase51_final_scan.py

# 2) Scanner nhất quán Phase 52 — 6 lớp C1–C6 + 7 mức độ kiện X1–X7
py.exe phase52_consistency_scan.py

# 3) Kiểm chứng toán học — 23 phát biểu trên mẫu DAG ngẫu nhiên
py.exe phase52_verify.py
```

**Điều kiện đạt:** cả **3** script trả exit code `0`.

**Kết quả kỳ vọng (đã xác nhận tại commit `02dc8f9`):**

```
=== PHASE 52 — QUET 31 file Markdown trong 15_Q1_RESEARCH_BLUEPRINT_VI ===
    Tong so dong: 13820 | So bang: 686
    Lop nhat quan: C1 (Model A/B), C2 (amin/amax), C3 (sound/complete),
                   C4 (duong di rong), C5 (huu han -> tong quat), C6 (novelty)

OK: khong phat hien mau thuan con lai.

  Tong so phat bieu kiem chung: 23
  PASS (nhu mong doi):  23
  FAIL (can xem lai):   0
```

**Đầu ra được lưu tại:** `phase51_final_scan_output.txt`, `phase52_consistency_output.txt`,
`phase52_verify_output.txt`.

### 14.3. Quét secret (bắt buộc trước mỗi lần push)

```powershell
cd AI_SECURITY_RESEARCH_2027\_tools
py.exe secret_scan.py
```

> **Lưu ý:** scanner có **tỉ lệ báo động giả** khá cao — nó tự khớp trên chính regex của nó. Mỗi
> hit phải được **xem xét thủ công**. Tại thời điểm hiện tại, **4** hit là **ví dụ minh hoạ** — chuỗi
> `id_rsa` trong danh sách loại trừ của `.gitignore` và trong ví dụ prompt injection của tài liệu
> Phase 33 — **không phải** secret thật.

### 14.4. Công cụ kiểm chứng khác (dùng khi cần)

| Script | Mục đích |
|---|---|
| `phase51_verify_v2.py` | Kiểm chứng Phase 51 (Model A/B không tương đương, antichain) |
| `phase51_model_check*.py` | Các phép thử mô hình của Phase 51 |
| `phase51_counterexample.py` | Dựng phản ví dụ Phase 51 |
| `verify_dois.py`, `crosscheck_doi_titles.py` | Đối chiếu DOI và tiêu đề qua Crossref/DataCite |
| `verify_quartiles.py` | Kiểm tra quartile tạp chí (SCImago 2025) |
| `build_file_inventory.py` | Lập kiểm kê file |
| `build_65_week_plan.py` | Sinh lịch 65 tuần / 1 950 giờ |
| `audit_datasets.py` | Kiểm toán dataset |

### 14.5. Quy trình bắt buộc sau mỗi lần sửa tài liệu trong `15_...`

```powershell
# 1) Chạy cả 3 scanner — phải exit code 0
cd AI_SECURITY_RESEARCH_2027\_tools\audit
py.exe phase51_final_scan.py
py.exe phase52_consistency_scan.py
py.exe phase52_verify.py

# 2) Quét secret
cd ..\..
py.exe secret_scan.py

# 3) Kiểm tra diff
cd D:\NCKH
git diff --check
git status --porcelain
```

> **Không** xoá cảnh báo của scanner đi mù — mỗi cảnh báo phải được **xem xét thủ công**.

---

## 15. Nguyên tắc tái lập nghiên cứu và trích dẫn

### 15.1. Nguyên tắc tái lập

| # | Nguyên tắc | Thực hiện |
|---|---|---|
| 1 | **Mọi số liệu** đều truy ngược được tới một script cụ thể | Mỗi con số trong tài liệu kèm mã phép thử (EQ52-1, PO52-P2a…) và tập mẫu |
| 2 | **Mọi generator** đều seeded và ghi seed + checksum | `MANIFEST.json` |
| 3 | **Dữ liệu thô không bao giờ bị sửa** | Mọi biến đổi đều bằng script |
| 4 | **Checksum SHA-256** cho mọi file | `MANIFEST.json` + `verify_data.py` |
| 5 | **Mọi thí nghiệm** phải báo cáo cả **số mẫu** lẫn **kích thước** | Bảng kết quả bắt buộc |
| 6 | **Kết quả phải được phân tầng** theo lớp truy vấn | Báo cáo `overall` + `stratified` |
| 7 | **Workload không được thiên lệch** mà không nói rõ | 25 % near-miss → báo cáo kèm workload 100 % uniform |

### 15.2. Mức truy cập tài liệu tham khảo

| Mức | Nghĩa | Được trích dẫn? |
|---|---|---|
| `FULL_TEXT_READ` | Đã đọc **toàn văn** | ✅ Có |
| `METADATA_VERIFIED` | Chỉ xác minh metadata (DOI, tiêu đề, tác giả) | ⚠️ Chỉ trích dẫn metadata |
| `ABSTRACT_ONLY` | Chỉ đọc abstract | ⚠️ Không trích dẫn kết luận |
| `NOT_ACCESSED` | Chưa truy cập được toàn văn | ❌ Không trích dẫn nội dung |

Danh mục chi tiết: `15_.../21_DANH_MUC_TAI_LIEU_DA_XAC_MINH.md`.

### 15.3. Quy tắc bản quyền

| # | Quy tắc |
|---|---|
| 1 | **Không** đưa toàn văn bài báo có bản quyền lên repo công khai |
| 2 | **Không** đưa log provenance thật có dữ liệu nhạy cảm |
| 3 | Chỉ trích dẫn + DOI cho công trình của người khác |
| 4 | Dữ liệu tổng hợp: CC0 / CC-BY-4.0 |
| 5 | Mã của đề tài: Apache-2.0 hoặc MIT |
| 6 | **Không** force-push; quét secret trước mỗi lần push |

### 15.4. Trích dẫn đề tài

Khi trích dẫn kho này, vui lòng dẫn tới **tài liệu cụ thể và mục cụ thể**, không dẫn tới "kho này".
Ví dụ:

> Tác giả (2026). *Soundness cấp đồ thị đối với chỉ mục một phần có ràng buộc nhãn.*
> `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/PHASE52_FORMAL_DEFINITIONS_VI.md`,
> §5 (D52-7 … D52-10).
> Trạng thái: `PROPOSED` — **chưa được chứng minh**.

> **Bắt buộc:** luôn kèm **trạng thái bằng chứng** khi trích dẫn. Không trích dẫn một tuyên bố
> `PROPOSED` mà không nói rõ nó chưa được chứng minh.

---

## 16. Thuật ngữ

| Tiếng Việt | Tiếng Anh |
|---|---|
| tác tử | agent |
| đồ thị nguồn gốc dữ liệu | provenance graph |
| tính khả đạt | reachability |
| chỉ mục / chỉ mục một phần | index / partial index |
| âm tính giả | false negative |
| dương tính giả | false positive |
| chứng nhận vắng mặt | absence certificate |
| tính đúng đắn | soundness |
| tính đầy đủ | completeness |
| bảng chữ cái nhãn | label alphabet |
| đường đi | path |
| tập phản chuỗi | antichain |
| tóm tắt tối thiểu / tối đa | minimal / maximal summary |
| đơn điệu | monotonicity |
| nội xấp xỉ trên | sound over-approximation |
| cây phủ | tree-cover |
| chỉ mục mốc | landmark index |
| tỉ lệ khả đạt | reachability ratio |
| chi phí khấu hao | amortised cost |
| tỉ lệ chứng nhận vắng mặt | CAR (Certified Absence Rate) |
| bộ chứng nhận vi sai | differential certification harness |
| kiểm soát luồng thông tin | information flow control (IFC) |
| phân tích ô nhiễm | taint analysis |
| nguồn / đích | source / sink |
| độ trung thành mô hình | model fidelity |
| dấu vết thực thi | execution trace |
| đồ thị có hướng không chu trình | DAG (directed acyclic graph) |
| chỉ-chèn | append-only |
| nhãn cạnh | edge label |
| chính sách | policy |

---

## Trạng thái bàn giao

```
READY_FOR_AUTHOR_SELF_STUDY
```

| Tiêu chí | Trạng thái |
|---|---|
| Đã đọc toàn bộ tài liệu liên quan | ✅ |
| Đã phân tích đủ Q1–Q8 | ✅ — 8/8, tất cả `PENDING` |
| Quyết định chưa duyệt vẫn giữ `PENDING` | ✅ — không tự ý chốt |
| Định nghĩa không còn mâu thuẫn | ✅ — 16 định nghĩa, 2 vòng quét sạch |
| Proof obligations được phân rã rõ ràng | ✅ — 21 nghĩa vụ + 4 định lý + đồ thị phụ thuộc |
| Phản ví dụ được lưu lại | ✅ — CE-1..CE-9, CEA-1..CEA-6, CT-1..CT-6 |
| Có báo cáo kiểm tra nhất quán cuối cùng | ✅ — `PHASE52_CONSISTENCY_REPORT.md` |
| Sổ tuyên bố & bằng chứng | ✅ — `CLAIM_EVIDENCE_LEDGER.csv` |
| Hợp đồng dữ liệu provenance | ✅ — `PROVENANCE_DATA_CONTRACT.md` |
| **Số định lý `PROVEN`** | **0** — *đúng trạng thái tại thời điểm này* |
| **Số quyết định tác giả đã ký** | **0** — *đúng trạng thái tại thời điểm này* |

> **Không** mở phase mới, không tạo tài liệu trùng lặp, không nghiên cứu thay tác giả.
> Trạng thái tiếp theo là **tự học, đọc bài báo, đưa ra quyết định khoa học, xây dựng giả thuyết,
> chứng minh định lý, thiết kế thuật toán và thực hiện thực nghiệm**.
