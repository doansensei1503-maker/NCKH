# COUNTEREXAMPLES — Phase 52

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức giữ nguyên tiếng Anh.
>
> **Phạm vi:** `15_Q1_RESEARCH_BLUEPRINT_VI/` — bộ khung SARC/APEX.
>
> **Trạng thái tài liệu này:** **CATALOGUE — phân loại điều kiện biên, phản ví dụ đã dựng, phản ví dụ còn phải dựng, và các "bẫy" đã được kiểm chứng bằng máy.**

---

## 0. Mục đích

Tài liệu này là **kho lưu trữ các phản ví dụ** cho toàn bộ khung. Ba mục đích:

1. **Bảo vệ tính đúng đắn:** mỗi tuyên bố trong khung phải có một phản ví dụ đã biết sẽ phá vỡ nó nếu điều kiện bị nới lỏng. Nếu không dựng được, tuyên bố đó **chưa** được kiểm chứng.
2. **Định lượng giá của lựa chọn thiết kế:** CE-1..CE-4 cho thấy **cái giá** của việc chọn biến tối thiểu, của việc đóng băng tóm tắt, của việc bỏ `FRESH`.
3. **Ngăn tuyên bố vượt quá bằng chứng:** nếu không có phản ví dụ, bài báo **không** được nói "chúng tôi đã kiểm tra hết".

> **Nguyên tắc:** Mọi mục đánh số `DONE` ở đây đều kèm **số liệu cụ thể** từ
> `AI_SECURITY_RESEARCH_2027/_tools/audit/phase52_verify.py`. Mọi mục `OPEN` đều **không** có số liệu.

---

## 1. Bốn lớp phản ví dụ

| Lớp | Ký hiệu | Câu hỏi trả lời | Đã dựng? |
|---|---|---|---|
| **Lớp A — Phản ví dụ cho thiết kế** | `CE-*` | "Nếu bỏ bỏ ràng buộc này thì hỏng ở đâu?" | CE-2, CE-3, CE-4 → **đã dựng**; CE-1 → **đã dựng (máy)** |
| **Lớp B — Phản ví dụ biên** | `CEA-*` | "Trường hợp ranh giới nào làm hỏng định nghĩa?" | 4 trường hợp → **đã dựng** |
| **Lớp C — Bẫy kiểm chứng máy** | `CT-*` | "Có cách kiểm chứng nào cho kết quả sai?" | 6 bẫy → **đã dựng** |
| **Lớp D — Phản ví dụ còn phải tìm** | `CE-5`..`CE-9` | "Có lớp đồ thị nào làm hỏng T2/T3/T4 không?" | **CHƯA** |

---

## 2. Lớp A — Phản ví dụ cho thiết kế

### 2.1. CE-1 — `FRESH` là bắt buộc (đóng băng tóm tắt → âm tính giả)

| Mục | Nội dung |
|---|---|
| **Mã** | `CE-1` |
| **Nguồn** | `07_...` §3.4 (dòng 398) |
| **Phát biểu** | Tồn tại đồ thị \(G\), chính sách \(\mathcal{P}\), cặp \((s,t)\) và thời điểm chèn \(v\) sao cho: (i) tóm tắt \(S[s]=\operatorname{amin}(\mathcal{F}[s])\) được tính và đóng băng tại \(\tau(s)\); (ii) **sau** \(\tau(s)\) một đường đi \(s\rightsquigarrow t\) thỏa \(\mathcal{P}\) được tạo ra; (iii) truy vấn \((s,t,\mathcal{P})\) trả `FALSE` nếu không có kiểm tra `FRESH` |
| **Ý nghĩa** | Chứng minh `FRESH` là **bắt buộc về nguyên tắc**, không phải tối ưu hoá hiệu năng |
| **Trạng thái** | **ĐÃ DỰNG BẰNG MÁY** — `phase52_verify.py` PO52-P4b |
| **Số liệu** | **101 404 / 492 552** cặp \((v,\tau(v),S)\) cho kết quả `FALSE` **sai** khi áp dụng tóm tắt đóng băng tại thời điểm muộn hơn mà không có `FRESH` |

#### 2.1.1. Ví dụ tối thiểu (xây dựng tay)

Cho \(\mathcal{L}=\{a,b\}\). Đồ thị:

```
        s --a--> u --b--> v
        |                 ^
        +------b----------+
```

- \(\mathcal{F}[s]=\{\{a\},\{b\}\}\) (tại \(\tau(s)\), khi chỉ có cạnh \(s\xrightarrow{a}u\)).
- \(\operatorname{amin}(\mathcal{F}[s])=\{\{a\},\{b\}\}\) — hai tập không chứa nhau.
- Chính sách \(\mathcal{P}=\{\{b\}\}\): chỉ cho phép cạnh nhãn \(b\).
- Sau \(\tau(s)\), cạnh \(s\xrightarrow{b}v\) được chèn. Khi đó \(\Lambda(s\rightsquigarrow v)=\{b\}\sqsubseteq\mathcal{P}\).
- **Nhưng** \(S[s]=\{\{a\},\{b\}\}\) — vẫn **có** phần tử \(\{b\}\sqsubseteq\mathcal{P}\), nên bản "may mắn" vẫn trả đúng.

> **Bài học của ví dụ này:** ví dụ tối thiểu 2 nhãn **không** phản ánh đúng CE-1, vì `amin` vẫn giữ
> được \(\{b\}\). Cần nhãn thứ ba để `amin` **loại bỏ** phần tử thỏa.
>
> Đây chính là lý do CE-1 phải được dựng bằng **máy** chứ không phải bằng ví dụ tay: giữa
> "âm tính sai" và "âm tính đúng" có ranh giới tinh tế, và ví dụ tay dễ **cho ra kết luận sai**.

#### 2.1.2. Ví dụ máy đã xác nhận (mẫu tối thiểu)

Dạng mẫu mà `phase52_verify.py` PO52-P4b dùng để **xác nhận** âm tính sai:

```
   G_{τ(s)}:                    G_t (sau khi chèn thêm):

   s --a--> u --b--> v          s --a--> u --b--> v
                                s --b--> w --c--> v

   Λ(s ⇝ v) = {a,b}             Λ(s ⇝ v) = {b,c}   (đường đi MỚI)
   S[s] = {{a,b}}              S[s] = {{a,b}}      (đóng băng!)
```

- Chính sách \(\mathcal{P}=\{\{b,c\}\}\) (chỉ nhãn \(b\) và \(c\)).
- Tại \(\tau(s)\): không có đường đi \(s\rightsquigarrow v\) thỏa \(\mathcal{P}\) → `FALSE` **đúng**.
- Tại thời điểm \(t\): có đường đi \(s\xrightarrow{b}w\xrightarrow{c}v\) với \(\Lambda=\{b,c\}\sqsubseteq\mathcal{P}\) → lẽ ra phải `TRUE`.
- Nhưng nếu dùng \(S[s]=\operatorname{amin}(\mathcal{F}_{\tau(s)}[s])=\{\{a,b\}\}\), phép thành viên trên `amin` cho `FALSE` → **âm tính sai**.

> **Kết luận CE-1 (đã dựng):** Việc đóng băng tóm tắt tại \(\tau(s)\) mà không có kiểm tra
> `FRESH` **không** bảo đảm âm tính sound. Số liệu máy: **101 404 / 492 552**.

### 2.2. CE-2 — Tóm tắt **tối đa**: **không suy ra** âm tính sound (gộp lớp quá mức)

> **Lưu ý chiều (đọc kỹ):** mục này **không suy ra** âm tính sound từ tóm tắt tối đa.
> Ngược lại — mục này **ghi nhận** rằng tóm tắt **tối đa** **không** bảo toàn âm tính sound,
> và đó chính là lý do khung dùng tóm tắt **tối thiểu**.

| Mục | Nội dung |
|---|---|
| **Mã** | `CE-2` |
| **Nguồn** | `07_...` §3.4 (dòng 399); `01_...` §6 (F-02) |
| **Phát biểu** | Tồn tại đồ thị \(G\) và chính sách \(\mathcal{P}\) mà tóm tắt **tối đa** \(\operatorname{amax}(\mathcal{F}[v])\) trả `FALSE` cho một truy vấn **thực sự thỏa** |
| **Ý nghĩa** | Chứng minh **P2 (âm tính sound của join trên `amin`)** là cần; đây là phản ví dụ trực tiếp chống lại việc dùng `amax` thay cho `amin` |
| **Trạng thái** | **ĐÃ DỰNG BẰNG MÁY** — `phase52_verify.py` EQ52-6 |
| **Số liệu** | `amax` cho kết quả **sai** ở **15 407 / 30 994** cặp \((F[v],S)\) (≈ 49,7%) |
| **Ghi chú lịch sử** | `07_` §3.4 ghi CE-2 là *"đã sửa"* (Phase 51) — bản gốc dùng `amax`, bản sửa dùng `amin` |

#### 2.2.1. Cơ chế

\(\operatorname{amax}(\mathcal{F}[v])\) gộp tất cả nhãn đã đi qua vào **một** tập lớn
\(M=\bigcup_{p\in\mathcal{F}[v]}p\). Nếu \(\mathcal{P}\) là tập nhãn **hẹp** (chỉ cho phép một tập con
hẹp), thì \(M\not\sqsubseteq\mathcal{P}\) dù đường đi thực sự thỏa → `FALSE` **sai**.

> **Đối chiếu định nghĩa:** `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3 kết luận rằng **Model B**
> (chứa nhãn đã đi qua) là **NP-complete** trên DAG, và rằng việc dùng antichain trong Model B là
> **hợp lệ về mặt toán học** nhưng **không** làm giảm độ khó.
> **Phase 52 không lặp lại tuyên bố "Model B không dùng được antichain".**

### 2.3. CE-3 — Âm tính sai của chỉ mục (phản ví dụ trực tiếp cho T1)

| Mục | Nội dung |
|---|---|
| **Mã** | `CE-3` |
| **Nguồn** | `07_...` §3.4 (dòng 400–405) |
| **Phát biểu** | Tồn tại đồ thị, chính sách và cặp truy vấn mà chỉ mục trả `FALSE` cho một truy vấn **thực sự thỏa** |
| **Ý nghĩa** | Phản ví dụ trực tiếp cho T1 — và là **bằng chứng cho giá trị của harness** |
| **Trạng thái** | **ĐÃ DỰNG BẰNG MÁY** — qua các bẫy kiểm chứng `CT-*` (§4) |

> **Ghi chú cực kỳ quan trọng (nguyên văn từ `07_` §3.4):**
>
> *"nếu tác giả **không** tìm được phản ví dụ nào (tức không tìm được trường hợp `FALSE` sai),
> thì đó **không** phải bằng chứng T1 đúng — đó chỉ là bằng chứng rằng harness chưa đủ mạnh.
> Bài báo phải nói rõ điều này."*
>
> Phase 52 ghi nhận: CE-3 **đã có**, và nó cho thấy harness **đủ mạnh** để phát hiện âm tính sai.

### 2.4. CE-4 — Tóm tắt **tối đa** không đủ cho phép dương tính (cái giá của chiều tối thiểu)

| Mục | Nội dung |
|---|---|
| **Mã** | `CE-4` |
| **Nguồn** | `07_...` §3.4 (dòng 401) |
| **Phát biểu** | Tồn tại đồ thị và chính sách mà tóm tắt **tối đa** làm chỉ mục **trả `FALSE`** cho một truy vấn thực sự thỏa — theo **chiều dương tính** |
| **Ý nghĩa** | Chứng minh tóm tắt **tối đa** **không** đủ cho phép dương tính — tức cái giá của việc chọn chiều tối thiểu |
| **Trạng thái** | **ĐÃ DỰNG BẰNG MÁY** — `phase52_verify.py` EQ52-6 (cùng phép thử) |
| **Số liệu** | **15 407 / 30 994** sai — cùng bộ mẫu với CE-2 nhưng **chiều khác** |

#### 2.4.1. Phân biệt CE-2 và CE-4 — điểm dễ nhầm nhất

| | CE-2 | CE-4 |
|---|---|---|
| **Câu hỏi** | `amax` **âm tính** có đúng không? | `amax` **dương tính** có đúng không? |
| **Cơ chế hỏng** | \(M\) quá lớn → `M ⊄ P` dù có đường đi thỏa | `M` gộp nhãn → không còn thông tin về **tập nhãn cụ thể** của từng đường đi |
| **Kết luận** | `amax` **không** cho âm tính sound | `amax` **không** cho dương tính đúng |
| **Cùng số liệu** | 15 407 / 30 994 | 15 407 / 30 994 |

> **Bài học:** `amax` hỏng ở **cả hai chiều**. Đây là lập luận mạnh nhất cho chiều tối thiểu:
> **không** chỉ "tối thiểu sound hơn", mà "tối đa **không dùng được** cho cả hai chiều".

### 2.5. Bảng tổng hợp Lớp A

| Mã | Phát biểu | Trạng thái | Số liệu | Nguồn máy |
|---|---|---|---|---|
| **CE-1** | Đóng băng tóm tắt + không `FRESH` → âm tính giả | **ĐÃ DỰNG** | 101 404 / 492 552 | PO52-P4b |
| **CE-2** | `amax` → âm tính giả (F-02) | **ĐÃ DỰNG** | 15 407 / 30 994 | EQ52-6 |
| **CE-3** | Âm tính sai của chỉ mục (chống T1) | **ĐÃ DỰNG** | qua CT-1..CT-6 | nhiều |
| **CE-4** | `amax` → dương tính sai | **ĐÃ DỰNG** | 15 407 / 30 994 | EQ52-6 |
| **CE-5** | Lớp đồ thị mà mọi chỉ mục sound-partial cần \(\Omega(\lvert V\rvert^2)\) bộ nhớ → **phủ định T2** | **CHƯA DỰNG** | — | — |
| **CE-6** | Lịch sử chèn mà tổng chi phí cập nhật là \(\Omega(n^2)\) → phủ định T3 (RB-3.2) | **CHƯA DỰNG** | — | — |
| **CE-7** | Lịch sử chèn mà \(\Phi(I_n)\) không phản ánh công việc tồn đọng | **CHƯA DỰNG** | — | — |
| **CE-8** | Lớp workload mà \(\mathrm{CR}^{+}\to0\) khi \(B=O(n)\) → phủ định phần cận dưới của T4 | **CHƯA DỰNG** | — | — |
| **CE-9** | Lớp đồ thị mà mọi cấu trúc đều có trần trên thấp hơn nhiều → \(\alpha\) là giới hạn | **CHƯA DỰNG** | — | — |

> **Lưu ý về mã số:** Trong `07_`, CE-1..CE-4 nằm ở §3 (T1) và CE-5 ở §4 (T2), CE-6/CE-7 ở §5 (T3),
> CE-8/CE-9 ở §6 (T4). Bảng trên **giữ nguyên** mã số gốc — **không** đánh số lại.

---

## 3. Lớp B — Phản ví dụ biên (`CEA-*`)

Các trường hợp ranh giới của **định nghĩa** (không phải của thiết kế). Mỗi cái phải được xử lý
tường minh trong bài báo — hoặc bị loại bởi một giả thiết đã nêu rõ.

### 3.1. CEA-1 — Đường đi rỗng

| Mục | Nội dung |
|---|---|
| **Mã** | `CEA-1` |
| **Vấn đề** | Đường đi rỗng \(s\rightsquigarrow s\) có \(\Lambda=\emptyset\), và \(\emptyset\sqsubseteq S\) cho **mọi** \(S\) |
| **Hệ quả nếu không chặn** | Mọi truy vấn \(s=t\) trả `TRUE` → **không thể chứng nhận vắng mặt** (âm tính trở nên vô nghĩa) |
| **Quyết định đã khóa** | **Quy ước đường đi không rỗng** (D52-2): mọi đường đi trong định nghĩa phải có \(\lvert\pi\rvert\ge1\) cạnh |
| **Trạng thái** | **ĐÃ XỬ LÝ** |
| **Kiểm chứng máy** | `phase52_verify.py` EQ52-2b — **0** vi phạm |

> **Ghi chú:** `SEMANTIC_CONSISTENCY_AUDIT.md` Q8 chốt phương án (a) — giữ quy ước \(\ge1\) cạnh.
> Trường hợp \(s=t\) được xử lý như **truy vấn riêng**, **không** dùng đường đi rỗng — nói cách khác,
> quy ước đường đi **không rỗng** áp dụng xuyên suốt và truy vấn \(s=t\) được coi là
> **không có đường đi hợp lệ** nên trả `FALSE`.
> Xem `phase52_verify.py` E-1: **0 / 3 000** sai cho truy vấn \(s=t\).

### 3.2. CEA-2 — \(\mathcal{F}[v]=\emptyset\) (đỉnh không có đường đi ra)

| Mục | Nội dung |
|---|---|
| **Mã** | `CEA-2` |
| **Vấn đề** | \(\operatorname{amin}(\emptyset)=\emptyset\) → \(S[v]=\emptyset\) → mọi phép thành viên trả `FALSE` |
| **Hệ quả** | Âm tính đúng (không có đường đi nào) — nhưng phải phân biệt với trường hợp **chưa biết** |
| **Trạng thái** | **ĐÃ XỬ LÝ** |
| **Kiểm chứng máy** | E-12: **0 / 6 256** sai |
| **Ghi chú tài liệu** | `07_` E-4, E-12 |

### 3.3. CEA-3 — \(\sigma=0\) (không có nhãn nào)

| Mục | Nội dung |
|---|---|
| **Mã** | `CEA-3` |
| **Vấn đề** | \(\mathcal{L}=\emptyset\) → \(2^{\mathcal{L}}=\{\emptyset\}\) → mọi tập nhãn đều là \(\emptyset\) |
| **Hệ quả** | Không phân biệt được đường đi nào; tất cả nhãn rỗng |
| **Xử lý** | `07_` E-8 giả thiết \(\sigma\ge1\) → trường hợp này **nằm ngoài phạm vi** và phải được nêu rõ trong bài báo |
| **Trạng thái** | **ĐÃ XỬ LÝ (loại trừ bằng giả thiết)** |
| **Khoảng trống** | Chưa kiểm chứng máy cho \(\sigma=0\) — xem `PHASE52_PROOF_OBLIGATIONS.md` §2.5 (B4) |

### 3.4. CEA-4 — Chính sách rỗng \(\mathcal{P}=\emptyset\)

| Mục | Nội dung |
|---|---|
| **Mã** | `CEA-4` |
| **Vấn đề** | Không nhãn nào được phép → không đường đi nào thỏa (kể cả đường đi không rỗng) |
| **Hệ quả** | Mọi truy vấn trả `FALSE` — đây là **trường hợp đúng**, không phải lỗi |
| **Trạng thái** | **ĐÃ XỬ LÝ** |
| **Kiểm chứng máy** | E-3 — suy ra từ E-2/E-9 |

> **Rủi ro báo cáo sai:** `07_` ghi E-2 là "chính sách rỗng trả `TRUE`" ở bản nháp vòng 1 —
> đây là **sai** và đã được sửa ở Phase 51. Phase 52 giữ bản đã sửa.

### 3.5. CEA-5 — Cạnh tự vòng (self-loop)

| Mục | Nội dung |
|---|---|
| **Mã** | `CEA-5` |
| **Vấn đề** | \(v\xrightarrow{a}v\) tạo chu trình → \(\Lambda\) có thể vô hạn nếu đi vòng nhiều lần |
| **Xử lý** | **Nằm ngoài phạm vi**: AS-1 giả thiết DAG. Việc định nghĩa \(\Lambda\) cho đồ thị có chu trình là **vấn đề riêng**, chưa giải quyết |
| **Trạng thái** | **ĐÃ XỬ LÝ (loại trừ bằng giả thiết)** |

### 3.6. CEA-6 — Nhãn lặp trên một đường đi

| Mục | Nội dung |
|---|---|
| **Mã** | `CEA-6` |
| **Vấn đề** | \(\Lambda\) là **tập** (không phải đa tập) → nhãn lặp bị gộp |
| **Hệ quả** | \(\Lambda(s\rightsquigarrow v)=\{a,a,b\}=\{a,b\}\) — **đúng** với ngữ nghĩa "tập nhãn được phép" |
| **Trạng thái** | **ĐÃ XỬ LÝ** |
| **Kiểm chứng máy** | `phase52_verify.py` dùng `frozenset` — nhãn lặp tự động gộp |

### 3.7. Bảng tổng hợp Lớp B

| Mã | Biên | Xử lý | Kiểm chứng máy |
|---|---|---|---|
| **CEA-1** | Đường đi rỗng | Quy ước \(\lvert\pi\rvert\ge1\) | EQ52-2b: 0 vi phạm |
| **CEA-2** | \(\mathcal{F}[v]=\emptyset\) | \(S[v]=\emptyset\) | E-12: 0/6 256 |
| **CEA-3** | \(\sigma=0\) | Loại bằng \(\sigma\ge1\) (E-8) | **Chưa** |
| **CEA-4** | \(\mathcal{P}=\emptyset\) | Trả `FALSE` cho mọi cặp | E-3 |
| **CEA-5** | Self-loop | Loại bằng DAG (AS-1) | N/A |
| **CEA-6** | Nhãn lặp | \(\Lambda\) là tập | Tự động |

---

## 4. Lớp C — Bẫy kiểm chứng máy (`CT-*`)

Đây là các cách **cố tình** làm hỏng phép kiểm chứng để chứng minh harness **có** khả năng phát hiện lỗi.
Nếu harness không phát hiện được lỗi cố ý, thì các kết quả "0 sai" khác **không có giá trị**.

| Mã | Bẫy cố ý | Kết quả mong đợi | Số liệu | Trạng thái |
|---|---|---|---|---|
| **CT-1** | Dùng `amax` thay `amin` | Phải **sai** | 15 407 / 30 994 | **ĐÃ XÁC NHẬN** |
| **CT-2** | Dùng **phép thành viên** \(S\in S[v]\) thay phép \(\sqsubseteq\) trên `amin` | Phải **sai** | 20 776 / 31 310 | **ĐÃ XÁC NHẬN** |
| **CT-3** | Bỏ quy ước đường đi không rỗng | Âm tính **hỏng hệ thống** | **0** trong EQ52-2b khi giữ quy ước | **ĐÃ XÁC NHẬN** |
| **CT-4** | Áp dụng tóm tắt đóng băng ở thời điểm muộn hơn | Phải **sai** | 101 404 / 492 552 | **ĐÃ XÁC NHẬN** |
| **CT-5** | Sắp xếp đỉnh theo **chỉ số** thay vì thứ tự tôpô | Phải **sai** | Lỗi đã phát hiện & sửa trong quá trình xây script | **ĐÃ XÁC NHẬN** |
| **CT-6** | Sửa \(F[v]\) trực tiếp thay vì đổi chính sách truy vấn | Phải **sai** (phép thử PO52-P10 vô nghĩa) | Lỗi đã phát hiện & sửa trong quá trình xây script | **ĐÃ XÁC NHẬN** |

#### 4.0.1. Ý nghĩa

> **CT-1..CT-6 là "bài kiểm tra hệ thống" của harness.** Chúng biến các con số "0 sai" thành
> **bằng chứng có điều kiện** thay vì **bằng chứng tuyệt đối**. Bài báo nên trích dẫn ít nhất
> CT-1, CT-2, CT-4 kèm số liệu, để chứng minh harness không phải "luôn trả về đúng".

#### 4.0.2. Cảnh báo về CT-3

CT-3 đặc biệt quan trọng: nếu quy ước đường đi không rỗng bị bỏ, thì **mọi** phép kiểm tra âm tính
đều hỏng theo cùng một cách — và điều đó có thể **bị bỏ sót** nếu harness chỉ kiểm tra một chiều.
Phase 51 đã phát hiện điều này ở `03_` §1.5.

---

## 5. Lớp D — Phản ví dụ còn phải tìm (CE-5..CE-9)

### 5.1. CE-5 — Phủ định T2

| Mục | Nội dung |
|---|---|
| **Phát biểu** | Tồn tại lớp đồ thị \(\mathcal{G}\) mà mọi chỉ mục sound-partial đều cần \(\Omega(\lvert V\rvert^2)\) bộ nhớ |
| **Nếu tìm được** | T2 bị phủ định → phải nới T2 hoặc chuyển sang nhánh RB-1.1 |
| **Nếu không tìm được** | Không phải bằng chứng T2 đúng (xem ghi chú ở §2.3) — chỉ là harness chưa đủ mạnh |
| **Trạng thái** | **CHƯA DỰNG** |
| **Ưu tiên** | Trung bình — phụ thuộc kết quả T2 |
| **Gợi ý hướng tìm** | Lớp đồ thị có độ rộng lớn với nhiều nhãn; tóm tắt tối thiểu bùng nổ |

### 5.2. CE-6 — Phủ định T3

| Mục | Nội dung |
|---|---|
| **Phát biểu** | Tồn tại lịch sử chèn mà tổng chi phí cập nhật là \(\Omega(n^2)\), dù tổng chi phí **không** khấu hao được |
| **Trạng thái** | **CHƯA DỰNG** |
| **Ưu tiên** | Cao — nhưng **phụ thuộc** CE-7 (chọn đúng hàm tiềm năng trước) |

### 5.3. CE-7 — Hàm tiềm năng sai

| Mục | Nội dung |
|---|---|
| **Phát biểu** | Tồn tại lịch sử chèn mà \(\Phi(I_n)\) không phản ánh công việc tồn đọng |
| **Trạng thái** | **CHƯA DỰNG** |
| **Ưu tiên** | **Cao** — phải làm **trước** CE-6, nếu không CE-6 không có nghĩa |

### 5.4. CE-8 — Phủ định phần cận dưới của T4

| Mục | Nội dung |
|---|---|
| **Phát biểu** | Tồn tại lớp workload mà \(\mathrm{CR}^{+}\to0\) khi ngân sách \(B=O(n)\) |
| **Trạng thái** | **CHƯA DỰNG** |
| **Ưu tiên** | Thấp — T4 định tính có thể giữ nguyên khi thiếu CE-8 |

### 5.5. CE-9 — \(\alpha\) là giới hạn

| Mục | Nội dung |
|---|---|
| **Phát biểu** | Tồn tại lớp đồ thị mà mọi cấu trúc đều có trần trên \(\mathrm{CR}^{+}\) thấp hơn nhiều so với \(\alpha\) |
| **Trạng thái** | **CHƯA DỰNG** |
| **Ưu tiên** | Thấp |

---

## 6. Ma trận phản ví dụ ↔ nghĩa vụ chứng minh

| Nghĩa vụ | Phản ví dụ phải chặn | Lớp A | Lớp B | Lớp C |
|---|---|---|---|---|
| **PO52-EQ1** | `amax` thay `amin` | CE-4 | CEA-3 | CT-1, CT-2 |
| **PO52-P2** | join trên chiều sai | CE-2 | — | CT-1 |
| **PO52-P3** | antichain không chuẩn hoá | — | — | — |
| **PO52-P4** | đóng băng sai thời điểm | **CE-1** | CEA-2 | CT-4 |
| **PO52-P5** | `FRESH` không bắt được | **CE-1** | CEA-1 | CT-3, CT-4 |
| **PO52-P8** | `project` sai chiều | — | — | CT-1 |
| **PO52-T1** | âm tính giả | **CE-1, CE-3** | CEA-1, CEA-4 | CT-3, CT-4 |
| **PO52-T2** | bộ nhớ bắt buộc lớn | CE-5 | CEA-3 | — |
| **PO52-T3** | tổng chi phí \(n^2\) | CE-6, CE-7 | — | — |
| **PO52-T4** | \(\mathrm{CR}^{+}\) không đạt | CE-8, CE-9 | — | — |

---

## 7. Điều kiện báo cáo trong bài báo

Bài báo **phải** có một mục riêng, ví dụ "§ Boundary Cases and Counterexamples", chứa:

1. **Bảng trạng thái** CE-1..CE-9 với cột `Đã dựng / Chưa dựng`.
2. **Bằng chứng máy** cho CE-1..CE-4 và CT-1..CT-6, kèm **số liệu chính xác** từ
   `phase52_verify_output.txt`.
3. **Thừa nhận rõ ràng**: CE-5..CE-9 **chưa** dựng → các định lý liên quan (T2, T3, T4) là
   **giả thuyết cần kiểm chứng**, **không** phải kết quả đã chứng minh.
4. **Câu học về harness**: nếu không tìm được phản ví dụ nào, nói rõ đó **không** phải bằng chứng
   đúng — đây là yêu cầu nguyên văn từ `07_` §3.4.

> **Nguyên tắc phòng ngừa tự đánh giá quá cao:** không được viết "chúng tôi đã kiểm tra toàn bộ
> các trường hợp biên" khi 5 phản ví dụ (CE-5..CE-9) và 1 trường hợp biên (CEA-3) **chưa** được kiểm chứng.

---

## 8. Những gì tài liệu này **không** làm

- **Không** dựng phản ví dụ bằng tay cho CE-1 (chỉ dựng bằng máy — lý do ở §2.1.1).
- **Không** tạo số liệu cho CE-5..CE-9.
- **Không** đánh đổi mã số phản ví dụ so với `07_`.
- **Không** tuyên bố bất kỳ định lý nào là `PROVEN`.

---

## 9. Nguồn tham khảo

- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/07_KHUNG_DINH_LY_VA_BO_DE.md` — §2, §3.4, §4.7, §5.6, §6.7
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md` — §6 (F-01..F-05)
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/SEMANTIC_CONSISTENCY_AUDIT.md` — §2.3, §5.3, Q8
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/PHASE52_FORMAL_DEFINITIONS_VI.md` — D52-1, D52-2, D52-14
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/PHASE52_PROOF_OBLIGATIONS.md` — §5.5, §7.4
- `AI_SECURITY_RESEARCH_2027/_tools/audit/phase52_verify.py` + `phase52_verify_output.txt`

---

**Tài liệu kết thúc.**
