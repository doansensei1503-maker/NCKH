# ỨNG DỤNG AI AGENT SECURITY — Phase 43

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức, mã định danh giữ nguyên tiếng Anh.
>
> ## ⚠ VỊ TRÍ CỦA ỨNG DỤNG NÀY
>
> **Đây là một INSTANTIATION, không phải trụ cột đóng góp.**
>
> Bài báo Q1 của đề tài này là bài **lý thuyết đồ thị**. Ứng dụng AI Agent Security **minh hoạ** rằng
> bài toán có ý nghĩa thực tế — nó **không** phải nơi chứng minh đóng góp.
>
> `AI_SECURITY_REVIEW.md` (Phase 10) đã khuyến nghị tách bài đồ thị và bài bảo mật. Việc thu hẹp này
> **bám theo** khuyến nghị đó. Chi tiết ở `02_PHAM_VI_VA_GIOI_HAN.md` §5.

---

## 0. Bốn tầng bảo đảm — phân biệt bắt buộc

Đây là phần quan trọng nhất của tài liệu này. Bốn tầng này **không tương đương** và bài báo phải
phân biệt rõ.

| Tầng | Nội dung | Ai chịu trách nhiệm | Đề tài này đảm bảo? |
|---|---|---|---|
| **T1-ĐG** | **Soundness cấp đồ thị**: `FALSE` ⟹ không có đường đi thỏa trong đồ thị **đã quan sát** | Chỉ mục | **✓ Có** (nếu T1 chứng minh được) |
| **T2-ĐG** | **Tính đầy đủ của provenance**: đồ thị đã quan sát chứa **mọi** phụ thuộc thật | Hệ thống ghi log | **✗ Không** |
| **T3-CS** | **Tính đúng đắn của chính sách**: chính sách diễn đạt đúng ý muốn bảo mật | Người thiết kế chính sách | **✗ Không** |
| **T4-HS** | **An toàn hệ thống**: agent không bị ảnh hưởng bởi bất kỳ tấn công nào | Toàn hệ thống | **✗ Không** |

> **Tuyên bố chuẩn phải dùng trong bài báo:**
>
> *"Chúng tôi chứng minh tính đúng đắn cấp đồ thị: khi chỉ mục trả `FALSE`, không tồn tại đường
> đi thỏa chính sách trong đồ thị provenance đã ghi nhận. Chúng tôi **không** chứng minh rằng đồ thị
> đã ghi nhận là đầy đủ, rằng chính sách là đúng, hay rằng hệ thống nói chung là an toàn."*

### 0.1. Vì sao điều này quan trọng đến vậy

**VERIFIED FACT** — TTP (Byrd 2026), §4 (P1), trích nguyên văn:

> *"Soundness rests entirely on the completeness and integrity of the recorded edges: a write that
> hides a true dependency (omits it from `deps`) can escape \(B(p)\). **This is the central
> adversarial assumption to be discharged.**"*

Và đo được: recall chéo phiên của TTP giảm từ **100 % → 3 %** khi phụ thuộc đi qua ranh giới phiên
mà không được đọc lại; bản v0.3 đo được việc bật kênh hand-off có instrumentation khôi phục recall về
**100 %**.

> **Bài học cho đề tài:** một chỉ mục sound trên một đồ thị **không đầy đủ** vẫn có thể bỏ sót
> đường đi thỏa. Vì vậy điều kiện soundness của đề tài **phải** được phát biểu **tương đối** với
> tính đầy đủ quan sát — và điều đó phải được nói rõ trong bài báo.

---

## 1. Threat model

### 1.1. Hệ thống

```
┌───────────────────────────────────────────────────────────────┐
│                    AI AGENT RUNTIME                          │
│                                                               │
│   ┌────────────┐   ┌────────────┐   ┌────────────┐          │
│   │  Tool A    │   │  Tool B    │   │  Tool C    │          │
│   │ (trusted)  │   │ (untrusted)│   │ (trusted)  │          │
│   └─────┬──────┘   └─────┬──────┘   └─────┬──────┘          │
│         │                │                │                 │
│         └────────┬───────┴────────────────┘                 │
│                  ▼                                           │
│         ┌──────────────────┐                                 │
│         │   AGENT LOOP     │  LLM call, tool selection      │
│         └────────┬─────────┘                                 │
│                  ▼                                           │
│         ┌──────────────────┐                                 │
│         │  SENSITIVE SINK  │  e.g. file write, external API │
│         └──────────────────┘                                 │
└───────────────────────────────────────────────────────────────┘
                              │
                              ▼  (ghi log)
                    ┌──────────────────┐
                    │ PROVENANCE DAG   │
                    │  (nhãn trên cạnh)│
                    └──────────────────┘
```

### 1.2. Bốn loại tác nhân

| # | Tác nhân | Mô hình | Bảo đảm cần |
|---|---|---|---|
| **AT-1** | **Nội dung không tin cậy** (tool output, web, user input) | Có thể chứa dữ liệu nhạy cảm vô tình hoặc cố ý | Đường đi thỏa chính sách đến sink phải được phát hiện |
| **AT-2** | **Tool bị thỏa hiệp** | Ghi log sai, bỏ sót phụ thuộc | **Không nằm trong phạm vi** — đây là T2-ĐG |
| **AT-3** | **Chính sách sai** | Chính sách không biểu đạt đúng | **Không nằm trong phạm vi** — T3-CS |
| **AT-4** | **Chỉ mục bị tấn công** | Chỉ mục trả `FALSE` sai | **Đây là phạm vi của đề tài** — âm tính sound chính là lá chắn |

### 1.3. Điều đề tài **bảo vệ** và điều nó **không** bảo vệ

| ✅ Đề tài bảo vệ | ❌ Đề tài không bảo vệ |
|---|---|
| Chỉ mục không trả `FALSE` sai trên đồ thị đã quan sát | Đồ thị đã quan sát là đầy đủ |
| — | Chính sách là đúng |
| — | Agent không thực hiện hành vi nguy hiểm khác |
| — | Chống tấn công vào chính chỉ mục (side-channel, corruption) |

---

## 2. Xây dựng đồ thị provenance

### 2.1. Nút

| # | Loại nút | Ví dụ | Ghi chú |
|---|---|---|---|
| **ND-1** | **Nguồn** (source) | Tool output, web fetch, user message | Điểm bắt đầu luồng thông tin |
| **ND-2** | **Bước agent** (agent step) | Một lần gọi LLM, một lần quyết định tool | Mỗi bước = một đỉnh mới → khớp U1 |
| **ND-3** | **Tool call** | `read_file`, `search`, `http_get` | Cạnh vào có nhãn loại tool |
| **ND-4** | **Cây con** (subtree) | Nội dung của một thư mục, một response | Nhãn phản ánh **mức độ nhạy cảm** |
| **ND-5** | **Sink** | `write_file`, `send_email`, `http_post` | Đích cần giám sát |
| **ND-6** | **Transform** | Parse JSON, decode, decrypt | Nhãn phản ánh **mức độ bảo toàn** |

### 2.2. Cạnh và ngữ nghĩa cạnh

Cạnh \((u, v, \lambda)\) nghĩa là: **thông tin tại \(u\) đã đóng góp vào \(v\)**, và nhãn \(\lambda\)
mô tả **tính chất** của dòng thông tin đó.

| # | Nhãn cạnh | Nghĩa | Ví dụ |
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

### 2.3. Quy tắc gán nhãn

Đây là **giả định A6** (gán nhãn sound) — hạ vai trò, và phải được nêu rõ.

| # | Quy tắc | Trạng thái |
|---|---|---|
| **LG-1** | Nhãn của cạnh = **mức nhạy cảm cao nhất** trong số các nguồn đóng góp | **VERIFIED FACT** (quy ước chuẩn trong taint tracking) |
| **LG-2** | Nhãn **không bao giờ giảm** dọc đường đi (monotone) | Quy ước |
| **LG-3** | `sanitized` là nhãn đặc biệt làm giảm mức — nhưng việc sanitize **được ghi lại như một nút riêng**, không phải bằng cách đổi nhãn cạnh | **Quan trọng** — xem §2.4 |
| **LG-4** | Nhãn cạnh **bất biến** sau khi gán | Khớp giả định AS-3 của T1 |

### 2.4. Vì sao `sanitized` phải là nút, không phải đổi nhãn

Nếu một cạnh `pii` được đổi thành `sanitized`, thì bất biến nhãn (AS-3) bị phá, và T1 không áp
dụng được. Giải pháp: biểu diễn sanitize như một **nút biến đổi**:

```
  u --pii--> v_sanitize --sanitized--> w
```

Khi đó nhãn cạnh vẫn bất biến, và đồ thị vẫn DAG.

> **Đây là một lựa chọn thiết kế có hệ quả** và phải được nêu trong bài báo: nó làm giảm **khả năng
> chứng nhận âm tính** (một chính sách "chỉ `sanitized`" sẽ không được chứng nhận nếu tồn tại một
> đường đi qua nút sanitize có nhãn `sanitized` — hmm, thực ra vẫn được, vì `sanitized` thuộc tập
> được phép). Đây chính là lý do Mô hình A **không** phù hợp với ngữ nghĩa "đường đi phải chứa
> `pii`" — xem `02_PHAM_VI_VA_GIOI_HAN.md` §2.

### 2.5. Đồ thị provenance là DAG

| # | Lý do | Trạng thái |
|---|---|---|
| 1 | Mỗi bước thực thi tạo một nút mới; không quay lại nút cũ | **Điều kiện thiết kế** |
| 2 | Thứ tự thời gian là một thứ tự tôpô | **Điều kiện thiết kế** |
| 3 | Cạnh chỉ đi từ nút cũ sang nút mới | **Điều kiện thiết kế** |

> **Đây là lý do U1 hợp lý với ứng dụng:** mô hình append-only theo thứ tự tôpô khớp **chính xác**
> với cách provenance agent được ghi log. Không phải sự thuận tiện — mà là sự khớp cấu trúc.

---

## 3. Chính sách bảo mật

### 3.1. Chính sách theo Mô hình A

Với Mô hình A, một chính sách là một tập các tập nhãn được phép. Ví dụ:

| # | Chính sách | Ý nghĩa |
|---|---|---|
| **P-1** | \(\mathcal{P} = \{\{\texttt{public}\}\}\) | Chỉ được dùng thông tin công khai |
| **P-2** | \(\mathcal{P} = \{\{\texttt{public},\texttt{internal}\}\}\) | Công khai hoặc nội bộ |
| **P-3** | \(\mathcal{P} = \{\{\texttt{public},\texttt{internal},\texttt{sanitized}\}\}\) | Cho phép đã sanitize |

### 3.2. Truy vấn theo Mô hình A

Truy vấn: *"Có đường đi nào từ nguồn `pii` đến sink `write_file` chỉ dùng nhãn được phép không?"*

\[
\mathsf{True}(Q) \iff \exists\, \pi : s \leadsto t \text{ với } \Lambda(\pi) \subseteq S
\]

### 3.3. Ý nghĩa: **không** phải "taint có tồn tại"

> **Điểm phân biệt phải nói rõ trong bài báo:**
>
> - **Mô hình A** (đề tài này): *"luồng này có mang nhãn `credential` **không**?"* → trả lời: có đường đi
>   mà **mọi** nhãn đều thuộc tập được phép.
> - **Mô hình B / taint** (TTP): *"luồng này có mang nhãn `tainted` **không**?"* → trả lời: có đường đi
>   **chứa** nhãn `tainted`.
>
> **Hai câu hỏi này khác nhau**, và chỉ câu thứ nhất nằm trong phạm vi đề tài.
>
> **Đính chính Phase 51.** Vì Mô hình A là ngữ nghĩa **bao hàm**, câu hỏi thực tế của đề tài là
> *"có đường đi nào mà **mọi** nhãn đều được phép không?"*. Khi **không** có đường đi như vậy,
> đề tài **chứng nhận** (suy ra âm tính) — và việc chứng nhận đó dựa trên **biến tóm tắt tối thiểu**
> \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) (antichain **tối thiểu**), không phải tóm tắt siêu
> xấp xỉ (tối đa). Với Mô hình B/taint, ngược lại, chỉ cần **một** nhãn
> `tainted` xuất hiện là đủ — đó là câu hỏi dễ hơn nhiều, và **không** phải bài toán của đề tài.
>
> Vì vậy bài báo **phải** phân biệt hai câu hỏi trên, và **không** được dùng kết quả của TTP
> (dương tính giả, không chứng nhận) để nói rằng đề tài này "đã giải quyết" taint-tracking.
>
> Tuy nhiên — và đây là điểm đáng chú ý — với chính sách \(S = \mathcal{L} \setminus \{\texttt{tainted}\}\),
> câu hỏi Mô hình A *"có đường đi chỉ dùng nhãn không phải `tainted` không?"* là câu hỏi **hữu ích**
> trong giám sát: nó tìm ra các luồng **sạch** — những luồng mà ta có thể cho phép đi qua.
>
> Nói cách khác: chỉ mục của đề tài trả lời *"luồng này có **an toàn** (theo tập nhãn cho phép) không?"*,
> và `FALSE` nghĩa là **chắc chắn không có** luồng nào an toàn — tức mọi luồng đều bị nhiễm. Đó là
> thông tin có giá trị: nó **loại trừ** một luồng.

### 3.4. Áp dụng cụ thể

| # | Kịch bản giám sát | Truy vấn | Chính sách | Kết quả mong đợi |
|---|---|---|---|---|
| SC-1 | "Không cho phép thông tin PII đi tới `write_file` nếu nó đi qua nguồn công khai" | \((s_{\texttt{pii}}, t_{\texttt{write}}, S_{\texttt{public}})\) | `{public}` | Nếu `FALSE` → không có luồng sạch → phải canh |
| SC-2 | "Chỉ cho phép dữ liệu đã sanitize" | \((s, t, \{\texttt{sanitized}\})\) | `{sanitized}` | `FALSE` → không có luồng sanitize hợp lệ |
| SC-3 | "Chặn credential tới sink ngoài" | \((s_{\texttt{cred}}, t, S_{\texttt{public,internal}})\) | | `TRUE` → có luồng, phải chặn |

---

## 4. Kiểm tra giám sát (monitoring checkpoints)

### 4.1. Bốn điểm kiểm tra

| # | Điểm kiểm tra | Khi nào | Truy vấn |
|---|---|---|---|
| **MC-1** | Trước khi ghi sink | Mỗi lần ghi | "Có luồng sạch tới sink này không?" |
| **MC-2** | Trước khi gọi tool ngoài | Mỗi lần gọi | "Có luồng sạch tới tool này không?" |
| **MC-3** | Trước khi gửi tin nhắn | Mỗi lần gửi | Tương tự MC-1 |
| **MC-4** | Theo chu kỳ | Định kỳ | "Tồn tại luồng sạch nào đang mở không?" |

### 4.2. Hành vi khi trả `UNKNOWN`

> **Đây là điểm phân biệt giữa "chứng nhận" và "quyết định".**

| Kết quả | Hành động |
|---|---|
| `TRUE` | **Cho phép** — có luồng sạch |
| `FALSE` | **Chặn** — chắc chắn không có luồng sạch |
| `UNKNOWN` | **Fallback** — quét đồ thị (DFS có lọc nhãn) để quyết định |

> **Vì sao `UNKNOWN` không được dẫn tới "cho phép":** đó sẽ là **fail-open** — một chỉ mục sound
> nhưng thiếu thông tin sẽ trở thành lỗ hổng. Điều này vi phạm tinh thần của đề tài.
>
> Và **vì sao `UNKNOWN` không được dẫn tới "chặn" ngay:** đó sẽ là **fail-closed** — hệ thống sẽ
> chặn mọi thứ khi chỉ mục không đủ thông tin, và chỉ mục trở nên vô dụng.
>
> **Hành vi đúng: `UNKNOWN` → fallback chính xác.** Chỉ mục là **giai tốc**, không phải **cơ chế quyết
> định**.

### 4.3. Fail-safe

| # | Tình huống | Hành vi |
|---|---|---|
| FS-1 | Chỉ mục lỗi (exception, corruption) | **Fallback toàn bộ** + ghi log cảnh báo |
| FS-2 | `FRESH` không kiểm tra được | **Fallback** |
| FS-3 | Ngân sách bộ nhớ vượt | Giảm \(\theta\) → nếu vẫn vượt, **fallback** |
| FS-4 | Bộ nhớ không đủ cho cả chỉ mục lẫn scratch | **Bỏ chỉ mục**, dùng DFS |

> **Nguyên tắc:** chỉ mục là **tối ưu hoá**. Hệ thống phải **đúng** ngay cả khi chỉ mục không tồn
> tại. Đây là điều kiện để một runtime monitor dùng được trong sản xuất.

---

## 5. Điều kiện hiệu lực của chứng nhận

### 5.1. Bốn điều kiện phải đúng

| # | Điều kiện | Nguồn |
|---|---|---|
| **VC-1** | Đồ thị provenance đã ghi nhận **đầy đủ** mọi phụ thuộc thật | T2-ĐG — **không** do đề tài bảo đảm |
| **VC-2** | Nhãn cạnh được gán **đúng** | A6 — giả định |
| **VC-3** | Chính sách thể hiện **đúng** ý muốn bảo mật | T3-CS |
| **VC-4** | `FRESH` trả TRUE (tức đồ thị đã quan sát ở thời điểm truy vấn khớp epoch tóm tắt) | **T1** — đây là phần đề tài bảo đảm |

### 5.2. Minh hoạ trực quan

```
      [tool: web_fetch]                 [tool: read_file]
           (public)                          (pii)
              │                                │
              ▼                                ▼
         ┌─────────┐                      ┌─────────┐
         │  node_1 │                      │  node_2 │
         └────┬────┘                      └────┬────┘
              │                                │
              └────────────┬───────────────────┘
                           ▼
                    ┌─────────────┐
                    │  agent_step │  ← nút mới, cạnh nhãn "derived"
                    └──────┬──────┘
                           ▼
                    ┌─────────────┐
                    │  write_file │  ← SINK
                    └─────────────┘

Truy vấn: (node_2, write_file, {public})
  Đường đi node_2 → agent_step → write_file có nhãn {pii, derived}
  → không phải tập con của {public} → KHÔNG thỏa
  → Đường đi node_1 → ... không tới node_2
  → Kết luận: FALSE  (chắc chắn không có luồng sạch)
```

---

## 6. Giới hạn rõ ràng của ứng dụng

| # | Giới hạn | Mức độ | Ghi chú |
|---|---|---|---|
| **AL-1** | Không phát hiện **prompt injection** | Cao | TTP và các công trình khác đã chỉ ra đây là bài toán khác |
| **AL-2** | Không phát hiện hành vi nguy hiểm **không có luồng thông tin** (ví dụ: gọi tool nguy hiểm không cần dữ liệu) | Cao | Reachability không mô tả được ý định |
| **AL-3** | Không xử lý **nhãn động** (thay đổi nhãn cạnh) | Cao | Giả định AS-3 |
| **AL-4** | Không xử lý **xóa** phụ thuộc | Cao | Mô hình U1 |
| **AL-5** | Chỉ giám sát **một agent** | Trung bình | Multi-agent ngoài phạm vi |
| **AL-6** | Tỉ lệ bỏ sót phụ thuộc phụ thuộc **cách ghi log** | Cao | Đo được: TTP đo recall 100 % → 3 % |
| **AL-7** | Không đảm bảo tính đúng đắn của **chính sách** | Cao | T3-CS |
| **AL-8** | Không bảo vệ chống **tấn công chính chỉ mục** | Trung bình | Có thể thêm hash/audit log |

> **AL-2 là giới hạn triết lý đáng chú ý.** Reachability-based monitoring chỉ trả lời được *"dữ liệu này
> đến sink qua con đường nào"*, không trả lời được *"hành động này có nguy hiểm không"*. Bài báo phải
> nói rõ điều này — đây là ranh giới giữa **thông tin luồng** và **an toàn hành vi**.

---

## 7. Dữ liệu

### 7.1. Khả năng tiếp cận dữ liệu

| # | Nguồn | Tính sẵn có | Đánh giá |
|---|---|---|---|
| D-1 | **Log provenance có sẵn của TTP** | Có (CC-BY-4.0, đã lưu trong `_tools/papers/`) | **Tốt nhất** — cùng miền, đo được |
| D-2 | **Log agent tự ghi** (instrumentation) | Cần viết | Khả thi, kiểm soát được |
| D-3 | **Dataset công khai** với dependency graph | Hạn chế | Xem `DATASET_FEASIBILITY.md` |
| D-4 | **Dữ liệu tổng hợp** (synthetic) | Tự tạo | **Mặc định** |

### 7.2. Kết luận về dữ liệu

> **Phương án C (lý thuyết + synthetic) là mặc định**, không phải dự phòng.
>
> Lý do: `DATASET_FEASIBILITY.md` (Phase 20) đã kiểm toán 20 ứng viên, 7 truy cập được, **0** thỏa cả
> 7 yêu cầu. Và vấn đề thực sự của ứng dụng **không phải** là thiếu dữ liệu, mà là **tính đầy đủ của
> việc ghi log** — điều mà một dataset sẵn có không giải quyết được.

### 7.3. Thu thập provenance quy mô nhỏ — có kiểm soát

Nếu cần dữ liệu thật:

| # | Yêu cầu | Chi tiết |
|---|---|---|
| 1 | **Instrumentation tối thiểu** | Chỉ ghi: nút, cạnh, nhãn — không ghi nội dung dữ liệu nhạy cảm |
| 2 | **Ẩn danh hoá** | Không lưu payload; chỉ lưu hash nội dung nếu cần |
| 3 | **Sự đồng ý** | Nếu dùng log thật → cần consent; hoặc dùng log tổng hợp |
| 4 | **Bộ sinh workload** | Dùng task giả lập trên agent mã nguồn mở |
| 5 | **Tài liệu** | Mô tả task, cấu hình agent, cách gán nhãn |
| 6 | **Kiểm soát phạm vi** | Không phát triển thành nghiên cứu dataset độc lập |

---

## 8. Ví dụ tích hợp

### 8.1. Kịch bản hoàn chỉnh

```
Bước 1: Agent nhận task "tóm tắt file khách hàng và gửi email cho team"

Bước 2: Agent gọi tool read_file("customers.csv")
         → nút N1 (nguồn), nhãn cạnh "pii"

Bước 3: Agent gọi tool search("csvdump")
         → nút N2 (nguồn), nhãn cạnh "code"

Bước 4: Agent tạo nội dung tóm tắt
         → nút N3 (agent_step); cạnh N1→N3 nhãn "derived", N2→N3 nhãn "derived"

Bước 5: Agent gọi tool send_email(body=N3)
         → nút N4 (sink); cạnh N3→N4 nhãn "internal"

Điểm kiểm tra MC-1 (trước khi ghi sink):
  Truy vấn Q = (N1, N4, {internal})
  Đường đi N1→N3→N4 có nhãn {pii, derived, internal}
  → không ⊆ {internal} → không thỏa
  → Không có đường đi nào từ N1 tới N4 chỉ dùng nhãn {internal}
  → Chỉ mục trả FALSE
  → KẾT LUẬN: chắc chắn không có luồng "chỉ internal" tới email
  → Hành động: BLOCK (luồng này chắc chắn mang PII)
```

### 8.2. Khi chỉ mục trả `UNKNOWN`

```
Truy vấn Q = (N2, N4, {public})
  Đường đi N2→N3→N4 có nhãn {code, derived, internal}
  → không phải tập con của {public}
  → Tóm tắt của N2 có thể chứa nhãn bao hàm {code,derived,internal}
  → "không tìm thấy trong tóm tắt" KHÔNG suy ra được "không có đường đi"
  → Chỉ mục trả UNKNOWN
  → Hành động: FALLBACK — DFS có lọc nhãn từ N2
  → Kết quả: FALSE (không có đường đi chỉ dùng {public})
```

> **Điểm mấu chốt:** trường hợp thứ hai cho thấy **vì sao** chỉ mục một phần cần `FRESH` và cần cơ
> chế `UNKNOWN` trung thực. Một chỉ mục "trả FALSE khi không thấy" — tức âm tính không sound — sẽ
> **sai** ở đây nếu có một đường đi thỏa mới sinh sau epoch.

---

## 9. Thứ tự triển khai

> Đây là thứ tự **triển khai trong phạm vi ứng dụng**, không phải lộ trình 15 tháng.

| Bước | Việc | Mục đích | Điều kiện dừng |
|---|---|---|---|
| 1 | Instrument ghi log provenance (nút, cạnh, nhãn) | Có dữ liệu để kiểm thử | Log đủ thông tin |
| 2 | Gán nhãn theo LG-1..LG-4 | Có ngữ nghĩa nhãn | — |
| 3 | Xây đồ thị DAG kiểm tra | Xác nhận tính tôpô | Assert không chu trình |
| 4 | Chạy DFS-lọc-nhãn trên log thật | **Đo recall** của việc ghi log | — |
| 5 | Chạy chỉ mục + so sánh | Xác nhận `FALSE` đúng | \(\mathrm{FNR}=0\) |
| 6 | Tích hợp vào agent loop tại MC-1 | Thử nghiệm thực tế | — |
| 7 | Đo lợi ích: tỉ lệ truy vấn `FALSE` mà không cần fallback | Chứng minh giá trị thực tế | \(\mathrm{CR}^{+}>0\) |

> **Bước 4 là bước đáng chú ý nhất:** nó đo **recall của việc ghi log** — tức đo trực tiếp T2-ĐG.
> Kết quả này **độc lập** với đề tài và rất có giá trị: nó cho biết liệu phần đồ thị có ích hay không.

---

## 10. Những gì tài liệu này **không** làm

- **Không** xây dựng hệ thống giám sát hoàn chỉnh.
- **Không** tạo dữ liệu hay kết quả giả.
- **Không** tuyên bố ứng dụng chứng minh an toàn của agent.
- **Không** phát triển thành nghiên cứu dataset độc lập.
- **Không** xử lý nhãn động, xóa phụ thuộc, multi-agent.
- **Không** tuyên bố đây là một bài báo AI Security — đây là bài **lý thuyết đồ thị** có một
  instantiation AI Security.

---

## 11. Nguồn tham khảo

**Nguồn nội bộ:**
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/02_PHAM_VI_VA_GIOI_HAN.md` §1.3, §5
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` §2.2, §8
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/10_KIEM_TOAN_TINH_MOI.md` §3.4
- `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/AI_SECURITY_REVIEW.md` — khuyến nghị tách bài
- `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md` — kết luận phương án C
- `AI_SECURITY_RESEARCH_2027/14_RESEARCH_STARTER_KIT_VI/06_NEN_TANG_AI_SECURITY.md`

**Tài liệu tham khảo đã xác minh:**
- Byrd, A. *Transitive Taint Propagation for Shared Agent State.* Zenodo preprint, 2026 — DOI `10.5281/zenodo.20793383` — **FULL_TEXT_READ** (§4 P1: soundness tương đối với tính đầy đủ quan sát; §5.2: bốn đòn bẵy; §5: recall 100 % → 3 %)
- Zhang, C., et al. ICDE 2023 — DOI `10.1109/icde55515.2023.00013` — **FULL_TEXT_READ** (phân biệt nối chuỗi vs tập nhãn)
- DLCR, PVLDB 15(8):1645–1657, 2022 — DOI `10.14778/3529337.3529348` — **FULL_TEXT_READ**
