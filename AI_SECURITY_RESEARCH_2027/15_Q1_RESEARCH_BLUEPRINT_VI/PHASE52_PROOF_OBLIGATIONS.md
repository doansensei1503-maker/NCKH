# PROOF OBLIGATIONS — Phase 52

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức giữ nguyên tiếng Anh.
>
> **Phạm vi:** `15_Q1_RESEARCH_BLUEPRINT_VI/` — bộ khung SARC/APEX.
> **Cơ sở:** `PHASE52_FORMAL_DEFINITIONS_VI.md` (định nghĩa đã khóa).
>
> **Trạng thái tài liệu này:** **PHÂN RÃ NGHĨA VỤ CHỨNG MINH — KHÔNG ĐỘI MỘT ĐỊNH LÝ NÀO THÀNH TRẠNG THÁI ĐÃ CHỨNG MINH.**

---

## 0. Mục đích và nguyên tắc

Tài liệu này phân rã mỗi định lý và bổ đề thành **những việc cụ thể phải làm** để chứng minh,
kèm ranh giới rõ ràng giữa:

- phần **đã** có lập luận (nhưng chưa qua thủ bản);
- phần **đã** kiểm chứng bằng máy (nhưng **không** phải chứng minh);
- phần **chưa** có gì.

### 0.1. Nguyên tắc

| # | Nguyên tắc | Lý do |
|---|---|---|
| **PO-52.1** | Mỗi nghĩa vụ chứng minh có **mã** `PO52-*` để truy vết | Cho phép bảng tiến độ chứng minh (milestone) |
| **PO-52.2** | Mỗi nghĩa vụ có **phần đã chứng minh** và **phần chưa chứng minh** tách bạch | Không để lời lẽ "gần xong" che giấu phần thiếu |
| **PO-52.3** | Mỗi nghĩa vụ liệt kê **trường hợp biên** phải xử lý | Bỏ sót trường hợp biên là nguyên nhân phổ biến nhất của lỗi chứng minh |
| **PO-52.4** | Mỗi nghĩa vụ liệt kê **phản ví dụ có thể xảy ra** | Phải biết trước cái gì sẽ phá vỡ lập luận |
| **PO-52.5** | **Phụ thuộc** phải được vẽ ra dưới dạng đồ thị | Để biết có thể chứng minh theo thứ tự nào |
| **PO-52.6** | Kết quả kiểm chứng máy được dẫn **kèm số liệu cụ thể** | Không có số thì không truy vết được |

### 0.2. Quy ước trạng thái

| Trạng thái | Nghĩa |
|---|---|
| `NOT STARTED` | Chưa viết lập luận nào |
| `SKELETON` | Đã có lập luận sơ bộ (đã ghi ở đây), **chưa** đầy đủ |
| `MACHINE-CHECKED` | Đã kiểm chứng bằng máy trên tập mẫu hữu hạn — **không** phải chứng minh |
| `PROVED` | Có lập luận đầy đủ, hợp lệ, đã qua thủ bản — **hiện chưa nghĩa vụ nào ở mức này** |

---

## 1. Sơ đồ phụ thuộc

```
                        ┌─────────────────────────────────────┐
                        │  D52-11: EQ52-1 (đẳng ẫu)          │
                        │  ∃p∈F[v], p⊆S ⟺ ∃x∈amin(F[v]), x⊆S │
                        │  MACHINE-CHECKED: 0/40 856          │
                        └──────────────┬──────────────────────┘
                                       │ định nghĩa D52-9
                                       ▼
                        ┌─────────────────────────────────────┐
                        │  D52-12: EQ52-3 (hệ quả âm sound)  │
                        │  ¬Reach_A ⇒ ¬Check                   │
                        │  MACHINE-CHECKED: 0/14 251 âm       │
                        └──────────────┬──────────────────────┘
                                       │
        ┌──────────────────────────────┼──────────────────────────────┐
        ▼                              ▼                              ▼
┌───────────────────┐      ┌───────────────────┐          ┌────────────────────┐
│ PO52-P2           │      │ PO52-P4           │          │ PO52-P8            │
│ Join âm sound     │      │ Bất biến U1       │          │ `project` âm sound │
│ MACHINE: 0/160 000│      │ MACHINE: 0/492 552│          │ NOT STARTED        │
└─────────┬─────────┘      └─────────┬─────────┘          └─────────┬──────────┘
          │                          │                              │
          └────────────┬─────────────┴──────────────┬───────────────┘
                       ▼                            ▼
          ┌────────────────────────┐   ┌────────────────────────┐
          │ PO52-P6 (đường đi mới   │   │ PO52-T1              │
          │  chỉ qua đuôi)          │──▶│ SOUNDNESS             │
          │ NOT STARTED             │   │ NOT STARTED           │
          └────────────────────────┘   └───────────┬────────────┘
                                                   │
                                                   ▼
                                    ┌──────────────────────────┐
                                    │ PO52-T2 / T3 / T4        │
                                    │ NOT STARTED              │
                                    └──────────────────────────┘
```

> **Điểm cần chú ý:** T1 **không** chỉ dựa vào EQ52-1. Nó dựa vào **chuỗi**:
> P2 (join âm sound) → P4 (bất biến U1) → P6/P7 (`FRESH`) → T1.
> Nếu bất kỳ mắt xích nào đứt, T1 **không** chứng minh được.

---

## 2. PO52-EQ1 — Đẳng ẫu \(\mathcal{F}[v]\) ↔ \(\operatorname{amin}(\mathcal{F}[v])\)

> **Đây là nghĩa vụ nền tảng — được yêu cầu kiểm tra đặc biệt trong đề bài.**

| Mục | Nội dung |
|---|---|
| **Mã** | `PO52-EQ1` |
| **Phát biểu** | Với mọi tập hữu hạn \(\mathcal{F}\subseteq2^{\mathcal{L}}\) và mọi \(S\subseteq\mathcal{L}\): \(\exists p\in\mathcal{F},\,p\sqsubseteq S \iff \exists x\in\operatorname{amin}(\mathcal{F}),\,x\sqsubseteq S\) |
| **Trạng thái** | `MACHINE-CHECKED` — **0 / 40 856** cặp \((F[v],S)\) sai (`phase52_verify.py` EQ52-1) |

### 2.1. Giả thiết

| Mã | Giả thiết | Loại | Bắt buộc? | Kiểm tra được? |
|---|---|---|---|---|
| **A1** | \(\mathcal{L}\) hữu hạn, \(\sigma=|\mathcal{L}|\) | Cấu trúc | **Có** | — |
| **A2** | \(\mathcal{F}\) hữu hạn | Cấu trúc | **Có** | — |
| **A3** | \(S\subseteq\mathcal{L}\) bất kỳ | — | **Có** | — |
| **A4** | \(\mathcal{F}\) chỉ gồm tập nhãn của đường đi **không rỗng** | Ngữ nghĩa | **KHÔNG** cho EQ52-1 | — |
| **A5** | \(\mathcal{F}\) **không** chứa \(\emptyset\) | Ngữ nghĩa | **KHÔNG** cho EQ52-1 | — |

> **Phân biệt quan trọng (Phase 52 làm rõ):** A4/A5 **không** cần cho EQ52-1. Chúng cần cho
> **âm tính sound** (EQ52-3). Nhiều tài liệu trộn hai điều kiện này. Phase 51 cũng chưa nêu rõ.

### 2.2. Kết luận

\[
\exists\,p\in\mathcal{F},\ p\sqsubseteq S \iff \exists\,x\in\operatorname{amin}(\mathcal{F}),\, x\sqsubseteq S .
\]

### 2.3. Bổ đề cần thiết

| Mã | Bổ đề | Nội dung | Trạng thái |
|---|---|---|---|
| **L-EQ1.a** | Tồn tại phần tử tối thiểu | Mọi tập hữu hạn \(\mathcal{F}\subseteq2^{\mathcal{L}}\) có phần tử tối thiểu | `NOT STARTED` — chuẩn, quy nạp trên độ lớn |
| **L-EQ1.b** | Mọi phần tử \(p\) chứa một phần tử tối thiểu | Với \(\mathcal{F}\) hữu hạn và \(p\in\mathcal{F}\), tồn tại \(x\in\operatorname{amin}(\mathcal{F})\) với \(x\sqsubseteq p\) | `NOT STARTED` |
| **L-EQ1.c** | `amin` là antichain | \(\operatorname{amin}(\mathcal{F})\) không có hai phần tử chứa nhau | `NOT STARTED` — `MACHINE-CHECKED` 0/22 077 |
| **L-EQ1.d** | \(\operatorname{amin}(\mathcal{F})\subseteq\mathcal{F}\) | Trực tiếp từ định nghĩa | `NOT STARTED` — hiển nhiên |

### 2.4. Lập luận dự kiến (bản nháp, **chưa** phải `PROVED`)

**\((\Rightarrow)\)** Giả sử \(\exists\,p\in\mathcal{F}\) với \(p\sqsubseteq S\).
Vì \(\mathcal{F}\) hữu hạn, tồn tại \(x\in\mathcal{F}\) tối thiểu với \(x\sqsubseteq p\):
- Nếu không, khởi tạo \(p_0=p\); vì \(p_0\) không tối thiểu, tồn tại \(p_1\in\mathcal{F}\) với
  \(p_1\sqsubset p_0\); tiếp tục → dãy giảm nghiêm trong tập hữu hạn \(\mathcal{F}\) → **vô hạn** →
  mâu thuẫn.
- Do đó \(x\in\operatorname{amin}(\mathcal{F})\) và \(x\sqsubseteq p\sqsubseteq S\). ∎

**\((\Leftarrow)\)** Giả sử \(\exists\,x\in\operatorname{amin}(\mathcal{F})\) với \(x\sqsubseteq S\).
Vì \(\operatorname{amin}(\mathcal{F})\subseteq\mathcal{F}\), có \(x\in\mathcal{F}\), tức
\(x=\Lambda(\pi)\) cho đường đi không rỗng \(\pi\) nào đó, và \(\Lambda(\pi)=x\sqsubseteq S\). ∎

> **Phần còn thiếu:** lập luận trên **chưa** được viết theo dạng bài báo (chưa có phần định nghĩa
> trích dẫn, chưa có phần "áp dụng cho \(\mathcal{F}[v]\)"), và **chưa** qua thủ bản.
> Nghĩa vụ này ở mức `SKELETON`.

### 2.5. Trường hợp biên phải xử lý

| # | Trường hợp | Kết quả mong đợi | Đã kiểm chứng? |
|---|---|---|---|
| **B1** | \(\mathcal{F}=\emptyset\) | Vế phải false (không có phần tử nào); vế trái false → đẳng ẫu **đúng** | `NOT STARTED` |
| **B2** | \(\mathcal{F}=\{\emptyset\}\) | Với \(S=\emptyset\): vế trái true; vế phải: \(\emptyset\in\operatorname{amin}(\mathcal{F})\) → true. Đẳng ẫu **đúng** | `NOT STARTED` |
| **B3** | \(S=\emptyset\) | Vế trái true ⟺ \(\emptyset\in\mathcal{F}\); vế phải true ⟺ \(\emptyset\in\operatorname{amin}(\mathcal{F})\) ⟺ \(\emptyset\in\mathcal{F}\). Đẳng ẫu **đúng** | `NOT STARTED` |
| **B4** | \(\sigma=0\) | \(\mathcal{L}=\emptyset\) → \(2^{\mathcal{L}}=\{\emptyset\}\); \(\mathcal{F}\subseteq\{\emptyset\}\). Kiểm tra riêng | `NOT STARTED` — lưu ý `07_` E-8 giả thiết \(\sigma\ge1\) |
| **B5** | \(\mathcal{F}\) là antichain sẵn | \(\operatorname{amin}(\mathcal{F})=\mathcal{F}\) → đẳng ẫu **tầm thường** | `NOT STARTED` |
| **B6** | \(\sigma=1\) | \(\mathcal{L}=\{l\}\); các \(\mathcal{F}\) khả dĩ: \(\emptyset,\{l\},\{\emptyset\},\{l\},\{\emptyset,\{l\}\}\) | `NOT STARTED` |

> **B1–B3 chưa được kiểm chứng máy** — đây là **khoảng trống thực tế** trong script hiện tại. Xem
> `PHASE52_NEXT_ACTIONS.md` hạng mục NA-4.

### 2.6. Phản ví dụ có thể xảy ra

| # | Dạng | Trạng thái |
|---|---|---|
| **CEQ1-1** | Một \(\mathcal{F}\) hữu hạn mà `amin` trả về phần tử không tối thiểu → **không thể** (định nghĩa trực tiếp) | `REFUTED` — không thể xảy ra |
| **CEQ1-2** | Một \(\mathcal{F}\) **vô hạn** không có phần tử tối thiểu → đẳng ẫu **sai** | **CÓ THỂ** — nhưng bị loại bởi A2 |
| **CEQ1-3** | Dùng `amax` thay `amin` → đẳng ẫu **sai** ở chiều dương | **ĐÃ XÁC NHẬN** — `phase52_verify.py` EQ52-6: **15 407 / 30 994** sai |
| **CEQ1-4** | Dùng phép **thành viên** \(S\in S[v]\) trên `amin` → sai ở chiều dương | **ĐÃ XÁC NHẬN** — EQ52-4: **20 776 / 31 310** sai |

### 2.7. Phần đã chứng minh / chưa chứng minh

| | Nội dung |
|---|---|
| **ĐÃ** | Lập luận sơ bộ đầy đủ ở §2.4 (dự kiến) |
| **ĐÃ** | Kiểm chứng máy: 0/40 856 sai (EQ52-1) |
| **CHƯA** | Viết theo dạng bài báo với trích dẫn định nghĩa |
| **CHƯA** | Xử lý 6 trường hợp biên B1–B6 |
| **CHƯA** | Kiểm chứng B1–B3 bằng máy |
| **CHƯA** | Thủ bản |

---

## 3. PO52-P2 — Âm tính sound của phép join

| Mục | Nội dung |
|---|---|
| **Mã** | `PO52-P2` |
| **Phát biểu** | Với \(A,B\) antichain trên \(2^{\mathcal{L}}\), đặt \(J=\operatorname{amin}\{a\cup b : a\in A, b\in B\}\). Với mọi \(S\subseteq\mathcal{L}\): \(\bigl(\exists x\in J,\ x\sqsubseteq S\bigr) \iff \bigl(\exists a\in A,\ b\in B,\ a\cup b\sqsubseteq S\bigr)\) |
| **Trạng thái** | `MACHINE-CHECKED` — 0 / 160 000 sai (`phase52_verify.py` PO52-P2a/b) |

### 3.1. Giả thiết

| Mã | Giả thiết | Bắt buộc? |
|---|---|---|
| **B1** | \(A,B\) là antichain trên \(2^{\mathcal{L}}\), \(\mathcal{L}\) hữu hạn | **Có** |
| **B2** | Join là \(\operatorname{amin}\{a\cup b\}\) — **chiều tối thiểu** | **Có** |
| **B3** | \(S\subseteq\mathcal{L}\) bất kỳ | **Có** |

> **Cảnh báo — điều P2 KHÔNG phát biểu:** join trên `amin` **không** giữ bảo hàm theo \(\sqsubseteq\)
> (vi phạm **14 644** lần / 20 000 mẫu — `PO52-P2c`). P2 phải phát biểu theo **chiều âm sound**
> và **chiều đúng đắn hai chiều**, **không** theo chiều bảo hàm. Đây chính là lỗi của bản nháp
> Phase 51 vòng 1.

### 3.2. Kết luận

\[
\bigl(\exists x\in J,\ x\sqsubseteq S\bigr) \iff \bigl(\exists a\in A,\ b\in B,\ a\cup b\sqsubseteq S\bigr).
\]

### 3.3. Bổ đề cần thiết

| Mã | Bổ đề | Nội dung | Trạng thái |
|---|---|---|---|
| **L-P2.a** | Join là antichain | \(\operatorname{amin}\{a\cup b\}\) là antichain | `NOT STARTED` |
| **L-P2.b** | "Phần tử bị loại là tối thiểu" | Mọi \(x\) bị loại khỏi \(\operatorname{amin}\) có \(y\sqsubset x\) với \(y\) trong tập gốc | `NOT STARTED` |
| **L-P2.c** | Bảo toàn "tồn tại" | \(\exists a,b: a\cup b\sqsubseteq S \Rightarrow \exists x\in J: x\sqsubseteq S\) | `NOT STARTED` |
| **L-P2.d** | Bảo toàn "không tồn tại" | \(\nexists x\in J: x\sqsubseteq S \Rightarrow \nexists a,b: a\cup b\sqsubseteq S\) | `NOT STARTED` |

### 3.4. Trường hợp biên

| # | Trường hợp | Mong đợi | Đã kiểm chứng? |
|---|---|---|---|
| **B7** | \(A=\emptyset\) hoặc \(B=\emptyset\) | \(J=\emptyset\) → vế phải false → đẳng ẫu đúng | `NOT STARTED` |
| **B8** | \(A=B=\{\emptyset\}\) | \(J=\{\emptyset\}\) | `NOT STARTED` |
| **B9** | \(A,B\) rời nhau, không phần tử nào chứa phần tử nào của kia | \(J\) = hợp các \(a\cup b\) đã chuẩn hoá | `NOT STARTED` |
| **B10** | \(a=b\) | \(a\cup b=a\) | `NOT STARTED` |
| **B11** | \(\sigma=0\) | \(2^{\mathcal{L}}=\{\emptyset\}\) | `NOT STARTED` |

### 3.5. Phản ví dụ có thể xảy ra

| # | Dạng | Trạng thái |
|---|---|---|
| **CEP2-1** | Join trên `amax` giữ bảo hàm nhưng **không** dùng được cho phép dương tính | `SUPPORTED` — `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3 |
| **CEP2-2** | Join trên `amin` vi phạm bảo hàm theo \(\sqsubseteq\) | **ĐÃ XÁC NHẬN** — 14 644/20 000 |
| **CEP2-3** | Join trên `amin` vi phạm âm tính sound | **CHƯA TÌM THẤY** — 0/160 000 |

### 3.6. Phần đã chứng minh / chưa chứng minh

| | Nội dung |
|---|---|
| **ĐÃ** | Kiểm chứng máy 0/160 000 sai (cả hai chiều) |
| **CHƯA** | Lập luận toán học — **đây là nghĩa vụ khó nhất** |
| **CHƯA** | 5 trường hợp biên B7–B11 |
| **CHƯA** | Thủ bản |

---

## 4. PO52-P3 — Join kết hợp và giao hoán

| Mục | Nội dung |
|---|---|
| **Mã** | `PO52-P3` |
| **Phát biểu** | Phép \(\sqcup\) trên antichain (chiều tối thiểu) là kết hợp và giao hoán |
| **Trạng thái** | `MACHINE-CHECKED` — 0/20 000 vi phạm mỗi tính chất (`phase52_verify.py` PO52-P3a/b) |

### 4.1. Giả thiết

| Mã | Giả thiết | Bắt buộc? |
|---|---|---|
| **C1** | \(A,B,C\) antichain trên \(2^{\mathcal{L}}\), \(\mathcal{L}\) hữu hạn | **Có** |
| **C2** | Join là \(\operatorname{amin}\{a\cup b\}\) | **Có** |

> **Cảnh báo:** P3 **phải** chứng minh **riêng** cho chiều tối thiểu. **Không** được suy ra từ kết quả
> biết cho chiều tối đa — vì join trên `amin` không giữ bảo hàm theo \(\sqsubseteq\), nên cấu trúc
> khác hẳn.

### 4.2. Kết luận

\[
(A\sqcup B)\sqcup C = A\sqcup(B\sqcup C),
\qquad
A\sqcup B = B\sqcup A.
\]

### 4.3. Bổ đề cần thiết

| Mã | Bổ đề | Nội dung | Trạng thái |
|---|---|---|---|
| **L-P3.a** | Hợp phân phối | \((a\cup b)\cup c = a\cup(b\cup c)\) trên tập | `NOT STARTED` — hiển nhiên |
| **L-P3.b** | `amin` idempotent & hợp | \(\operatorname{amin}(X\cup X)=\operatorname{amin}(X)\) | `NOT STARTED` |
| **L-P3.c** | Hợp các hợp | \(\{a\cup b : a\in A, b\in B\}\cup\{c : c\in C\} = \{a\cup b\cup c\}\) | `NOT STARTED` |
| **L-P3.d** | `amin` bảo toàn đẳng thức tập | \(X=Y \Rightarrow \operatorname{amin}(X)=\operatorname{amin}(Y)\) | `NOT STARTED` — hiển nhiên |

### 4.4. Trường hợp biên

| # | Trường hợp | Mong đợi | Đã kiểm chứng? |
|---|---|---|---|
| **B12** | Một trong ba antichain rỗng | Hội dịch = antichain rỗng → bằng nhau | `NOT STARTED` |
| **B13** | \(A=B=C\) | Tính kết hợp trùng khớp | `NOT STARTED` |
| **B14** | \(\sigma=0\) | — | `NOT STARTED` |

### 4.5. Phản ví dụ có thể xảy ra

| # | Dạng | Trạng thái |
|---|---|---|
| **CEP3-1** | Thay antichain bằng danh sách **không chuẩn hoá** → hỏng | **CÓ THỂ** — `07_` §2 nêu đây là phản ví dụ cần tìm |
| **CEP3-2** | Join trên `amax` có tính kết hợp–giao hoán nhưng **đây là phép khác** | `SUPPORTED` — không phải suy ra được |

### 4.6. Phần đã chứng minh / chưa chứng minh

| | Nội dung |
|---|---|
| **ĐÃ** | Kiểm chứng máy 0/20 000 (kết hợp), 0/20 000 (giao hoán) |
| **CHƯA** | Lập luận toán học |
| **CHƯA** | 3 trường hợp biên |
| **CHƯA** | Phản ví dụ CEP3-1 chưa dựng |

---

## 5. PO52-P4 — Bất biến U1 kèm âm tính sound

| Mục | Nội dung |
|---|---|
| **Mã** | `PO52-P4` |
| **Phát biểu** | Trong mô hình U1, \(S[v]\) được tính **đúng một lần** tại \(\tau(v)\) và không đổi sau đó; và với mọi \(S\subseteq\mathcal{L}\): nếu **không** có đường đi thỏa \(S\) từ \(v\) trong \(G_{\tau(v)}\) thì **không** tồn tại \(x\in S[v]\) với \(x\sqsubseteq S\) |
| **Trạng thái** | `MACHINE-CHECKED` — 0 / 492 552 cặp \((v,\tau(v),S)\) sai (`phase52_verify.py` PO52-P4a) |

### 5.1. Giả thiết

| Mã | Giả thiết | Bắt buộc? |
|---|---|---|
| **D1** | AG-1 (DAG) | **Có** — cần quy nạp theo thứ tự tôpô |
| **D2** | AG-3 (U1) — chèn đỉnh mới theo thứ tự tôpô, không xoá, không đổi nhãn | **Có** |
| **D3** | \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) với \(\mathcal{F}[v]\) tính trên \(G_{\tau(v)}\) | **Có** |
| **D4** | \(G_{\tau(v)}\) = đồ thị giới hạn tại thời điểm chèn \(v\) | **Có** |

### 5.2. Kết luận

\[
\Bigl[\nexists\, \pi: v\rightsquigarrow t \text{ không rỗng trong } G_{\tau(v)} \text{ với } \Lambda(\pi)\sqsubseteq S\Bigr]
\;\Longrightarrow\;
\Bigl[\nexists\, x\in S[v] \text{ với } x\sqsubseteq S\Bigr].
\]

### 5.3. Bổ đề cần thiết

| Mã | Bổ đề | Nội dung | Trạng thái |
|---|---|---|---|
| **L-P4.a** | Tách đường đi theo cạnh đầu | Mọi đường đi không rỗng từ \(v\) đi qua đúng một cạnh đầu \((v,w)\) | `NOT STARTED` |
| **L-P4.b** | Phân rã tập nhãn | \(\Lambda(\pi) = \{\lambda(v,w)\}\cup\Lambda(\pi')\) với \(\pi'\) đường đi từ \(w\) | `NOT STARTED` |
| **L-P4.c** | Tương thích join | \(S[v]=\operatorname{amin}\Bigl(\bigcup_{w\in\mathrm{pa}(v)}\{x\cup\{\lambda(v,w)\}: x\in S[w]\}\Bigr)\) cho mọi \(v\) | `NOT STARTED` |
| **L-P4.d** | Quy nạp theo thứ tự tôpô | P4 đúng cho mọi \(v\), theo thứ tự tôpô của \(G_{\tau(v)}\) | `NOT STARTED` |

### 5.4. Trường hợp biên

| # | Trường hợp | Mong đợi | Đã kiểm chứng? |
|---|---|---|---|
| **B15** | \(v\) không có cha | \(\mathcal{F}[v]=\emptyset\) → \(S[v]=\emptyset\) → kết luận đúng (E-4, E-12) | `MACHINE-CHECKED` E-12: 0/6 256 |
| **B16** | \(v\) là đỉnh cuối cùng được chèn | \(G_{\tau(v)}=G_t\) → P4 đúng ở thời điểm hiện tại | Suy ra từ PO52-P4a |
| **B17** | Nhiều cha | Phải join trên tất cả cha — cần PO52-P2 để giữ âm sound | `NOT STARTED` |
| **B18** | Nhãn lặp giữa cạnh đầu và phần còn lại | \(\Lambda\) là tập → hợp bộ trùng lặp | Theo D52-1 |
| **B19** | \(S=\emptyset\) | Không đường đi không rỗng nào thỏa → kết luận đúng | `MACHINE-CHECKED` E-9: 0/2 715 |

### 5.5. Phản ví dụ có thể xảy ra

| # | Dạng | Trạng thái |
|---|---|---|
| **CEP4-1** | Đồ thị mà tóm tắt đóng băng tại \(\tau(v)\) dẫn tới kết luận `FALSE` **sai** ở thời điểm muộn hơn | **ĐÃ XÁC NHẬN** — `phase52_verify.py` PO52-P4b: **101 404 / 492 552** cặp. Đây là **vật liệu** cho CE-1 và chứng minh rằng `FRESH` là **bắt buộc**, không phải chi tiết kỹ thuật |
| **CEP4-2** | Áp dụng P4 ở thời điểm \(t>\tau(v)\) mà không có `FRESH` → âm tính giả | **ĐÃ XÁC NHẬN** — hệ quả trực tiếp của CEP4-1 |
| **CEP4-3** | Vi phạm AG-2 (U2 — chèn cạnh) | `SUPPORTED` — `03_` §1.3: tính bất biến **không còn đúng về nguyên tắc** |

### 5.6. Phần đã chứng minh / chưa chứng minh

| | Nội dung |
|---|---|
| **ĐÃ** | Kiểm chứng máy: 0/492 552 sai (chiều âm, tại thời điểm chèn) |
| **ĐÃ** | Xác nhận **phạm vi giới hạn** của P4 (chỉ đúng tại thời điểm chèn) |
| **CHƯA** | Lập luận quy nạp theo thứ tự tôpô |
| **CHƯA** | 5 trường hợp biên B15–B19 (mới 3 kiểm chứng máy) |
| **CHƯA** | Thủ bản |

> **Ghi chú quan trọng về phạm vi:** P4 **chỉ** nói về \(G_{\tau(v)}\). Đường đi mới sinh ra sau đó sẽ không
> được phản ánh. **Đó chính là lý do cần `FRESH`** — và là nơi F-01/F-03 xuất hiện.
> P4 **không** phải là tính bất biến "đúng" — nó là tính bất biến "đúng tại thời điểm".

---

## 6. PO52-P5 — `FRESH` kiểm tra được

| Mục | Nội dung |
|---|---|
| **Mã** | `PO52-P5` |
| **Phát biểu** | Tồn tại vị từ \(\mathrm{FRESH}(s,\mathcal{P},t,\log)\) thỏa: (1) **Sound**; (2) **Checkable** trong \(O(\lvert\mathrm{tail}(s,t)\rvert\cdot\mathrm{polylog}\,n)\) hoặc \(O(1)\); (3) **Policy-relative** |
| **Trạng thái** | **`UNVERIFIED` — chưa có lập luận nào.** Đây là bổ đề **rủi ro cao nhất** |

### 6.1. Giả thiết

| Mã | Giả thiết | Bắt buộc? |
|---|---|---|
| **E1** | AG-3 (U1) | **Có** |
| **E2** | D52-14 — chiều âm của Model A | **Có** |
| **E3** | Đường đi không rỗng | **Có** |
| **E4** | Có sẵn log chèn \(\log\) và cấu trúc đuôi \(\mathrm{tail}(s,t)\) | **Có** — định nghĩa D52-14 |

### 6.2. Kết luận

Ba tính chất (1)(2)(3) ở trên.

### 6.3. Bổ đề cần thiết

| Mã | Bổ đề | Nội dung | Trạng thái |
|---|---|---|---|
| **L-P5.a** | **PO52-P6** — Đường đi mới chỉ qua đuôi | Nếu một đường đi thỏa **mới** xuất hiện sau \(\tau(s)\), thì nó đi qua ít nhất một đỉnh trong \(\mathrm{tail}(s,t)\) | `NOT STARTED` — **tác giả phải phát biện** |
| **L-P5.b** | **PO52-P7** — Kiểm tra đuôi đủ | Nếu `FRESH` xác nhận không có đường đi thỏa nào qua đuôi, thì không có đường đi thỏa mới | `NOT STARTED` |
| **L-P5.c** | Chính sách-relative | `FRESH` là hàm của \((s,\mathcal{P},\log)\) | `NOT STARTED` |
| **L-P5.d** | Chi phí | Điều kiện (2) | `NOT STARTED` |

> **Lưu ý:** P5 **không** suy ra từ P1–P4. Nó là bổ đề **riêng**, có thể thất bại **độc lập**.

### 6.4. Trường hợp biên

| # | Trường hợp | Mong đợi | Đã kiểm chứng? |
|---|---|---|---|
| **B20** | Đuôi rỗng (\(t=\tau(s)\)) | `FRESH` trả TRUE ngay (E-5) | `NOT STARTED` |
| **B21** | Chính sách đổi | `FRESH` phải cho kết quả **khác** | `NOT STARTED` — cần phép thử policy-relativity |
| **B22** | Đường đi dài nhất qua đuôi | Trường hợp xấu nhất của chi phí (E-6) | `NOT STARTED` |
| **B23** | Đuôi có đỉnh không liên quan | `FRESH` không nên trả FALSE quá mứn | `NOT STARTED` |

### 6.5. Phản ví dụ có thể xảy ra

| # | Dạng | Trạng thái |
|---|---|---|
| **CEP5-1** | Đồ thị + chính sách + log mà `FRESH` trả TRUE nhưng có đường đi thỏa mới → **âm tính giả** (F-01/F-03) | **CHƯA DỰNG** — `CE-1` |
| **CEP5-2** | Chi phí đo được của `FRESH` ≥ chi phí fallback → `CR^{+}` mất ý nghĩa | `UNVERIFIED` |
| **CEP5-3** | `FRESH` không phụ thuộc chính sách → điều kiện (3) thất bại | `UNVERIFIED` |

### 6.6. Phần đã chứng minh / chưa chứng minh

| | Nội dung |
|---|---|
| **CHƯA** | **Không có lập luận nào cho P5** |
| **CHƯA** | **P6, P7 chưa tồn tại** |
| **CHƯA** | 4 trường hợp biên |
| **CHƯA** | CE-1 chưa dựng |
| **ĐÃ** | Định nghĩa D52-14 đã khóa (chiều âm, 3 yêu cầu) |

> **Đánh giá rủi ro:** P5 là bổ đề có **rủi ro cao nhất** trong toàn bộ khung. Điều kiện (1) là điều
> kiện soundness thực sự; (2) và (3) là điều kiện **tiện dụng**. Nếu chỉ chứng minh được (1), thì
> RQ1 chỉ đạt **một phần**.

---

## 7. PO52-T1 — Soundness (định lý chính)

| Mục | Nội dung |
|---|---|
| **Mã** | `PO52-T1` |
| **Phát biểu** | Cho chỉ mục \(I\) trên \(G_t\) thỏa (i) âm tính sound của tóm tắt \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) cho mọi \(v\) (P2, P4); (ii) bất biến theo U1 (P4); (iii) vị từ `FRESH` thỏa P5 — thì với mọi \(Q=(s,t,\mathcal{P})\), nếu \(I(Q)=\mathsf{FALSE}\) thì **không tồn tại** đường đi \(s\rightsquigarrow t\) trong \(G_t\) thỏa \(\mathcal{P}\). Tức \(\operatorname{FNR}(I)=0\). |
| **Trạng thái** | **`NOT STARTED`** — chưa có lập luận |

### 7.1. Giả thiết (đầy đủ)

| Mã | Giả thiết | Nguồn | Bắt buộc? |
|---|---|---|---|
| **T1-A1** | \(G_t\) là DAG | AS-1 | **Có** |
| **T1-A2** | Mô hình cập nhật là U1 | AS-2 | **Có** |
| **T1-A3** | Nhãn cạnh **không thay đổi** sau khi gán | AS-3 | **Có** |
| **T1-A4** | \(\mathcal{P}\) là chính sách **cố định** trong suốt đời đỉnh chỉ mục | AS-4 | **Có** — xem §7.5 |
| **T1-A5** | Tóm tắt được tính **đúng** (thuật toán cập nhật tuân thủ P2 và P3 trên chiều **tối thiểu**) | AS-5 | **Có** — giả định **triển khai**, không phải lý thuyết |
| **T1-A6** | Quy ước đường đi không rỗng (D52-2) | TA-2 | **Có** |
| **T1-A7** | Âm tính sound của tóm tắt: PO52-P2 + PO52-P4 | (i) | **Có** |
| **T1-A8** | `FRESH` thỏa P5 | (iii) | **Có** |

> **Ghi chú về AS-5:** đây là giả định **triển khai**, không phải lý thuyết — và nó chính là lý do
> cần harness. Nếu thuật toán cập nhật chỉ tuân thủ chiều **tối đa**, chỉ mục **không** sound và
> **không** phục vụ được phép dương tính.

### 7.2. Kết luận

\[
I(Q)=\mathsf{FALSE} \;\Longrightarrow\; \nexists\, \pi: s\rightsquigarrow t \text{ trong } G_t \text{ thỏa } \mathcal{P}.
\]

### 7.3. Chuỗi lập luận dự kiến

| Bước | Nội dung | Dựa trên | Trạng thái |
|---|---|---|---|
| **L1** | Nếu `I(Q) = FALSE` thì chỉ mục đã **xác nhận** không có đường đi thỏa → đã kiểm tra đuôi qua `FRESH` | Định nghĩa thuật toán | `NOT STARTED` |
| **L2** | `FRESH` sound ⟹ **không có** đường đi **mới** nào thỏa (sinh ra sau \(\tau(s)\)) | PO52-P5 | `NOT STARTED` |
| **L3** | Tóm tắt \(S[s]\) âm tính sound **tại** \(\tau(s)\) ⟹ nếu không có đường đi thỏa trong \(G_{\tau(s)}\) thì \(\nexists x\in S[s],\,x\sqsubseteq P\) | PO52-P4 + EQ52-1 | `NOT STARTED` |
| **L4** | Ghép L2 + L3: mọi đường đi thỏa ở thời điểm \(t\) hoặc là **cũ** (bị L3 loại) hoặc là **mới** (bị L2 loại) | — | `NOT STARTED` |

> **Điểm then chốt của lập luận:** L2 và L3 **loại trừ hai tập rời nhau** — đường đi cũ và đường đi mới.
> Đây chính là nơi T1 **thú vị** và **không** phải mệnh đề định nghĩa (KC-2).

### 7.4. Trường hợp biên

| # | Trường hợp | Mong đợi | Đã kiểm chứng? |
|---|---|---|---|
| **B24** | \(s=t\) | `FALSE` đúng (không đường đi không rỗng nào) | `MACHINE-CHECKED` E-1: 0/3 000 |
| **B25** | \(\mathcal{P}=\emptyset\) | `FALSE` cho mọi cặp | Suy ra từ E-3 |
| **B26** | \(\mathcal{P}=\{\emptyset\}\) | `FALSE` cho mọi cặp | Suy ra từ E-2 |
| **B27** | \(S=\emptyset\) | `FALSE` đúng | `MACHINE-CHECKED` E-9: 0/2 715 |
| **B28** | Đuôi rỗng | `FRESH` trả TRUE ngay → `FALSE` chỉ dựa trên tóm tắt tại \(\tau(s)\) | `NOT STARTED` |
| **B29** | Đường đi mới xuất hiện | **ĐÂY LÀ ĐIỂM CẦN `FRESH`** | `MACHINE-CHECKED` PO52-P4b: 101 404/492 552 |
| **B30** | Chính sách đổi giữa các truy vấn | AS-4 bị vi phạm → T1 không áp dụng | `NOT STARTED` |
| **B31** | Nhãn cạnh thay đổi | AS-3 bị vi phạm → T1 không áp dụng | `NOT STARTED` |

### 7.5. Vấn đề mở ảnh hưởng

| # | Vấn đề | Ảnh hưởng | Xử lý đã chọn (`07_` §7) |
|---|---|---|---|
| **Q-1** | Chính sách thay đổi giữa các truy vấn | T1 giả định AS-4 | **Chọn:** giữ AS-4 cho T1; phát biểu phiên bản yếu hơn cho chính sách động **nếu còn thời gian** |
| **Q-2** | Nhãn cạnh thay đổi | T1 giả định AS-3 | **Chọn:** giữ bất biến nhãn; nêu rõ trong "Limitations" |
| **Q-5** | Mô hình truy vấn B | T1 phụ thuộc Model A | **Chọn:** Model A; B là hướng tương lai |

### 7.6. Điều kiện để T1 có ý nghĩa khoa học

| Mã | Kiểm tra | Nội dung | Trạng thái |
|---|---|---|---|
| **KC-1** | So sánh với điều kiện soundness của họ **BFL** | Nếu T1 chỉ là BFL viết lại → đóng góp yếu | **CHƯA LÀM** — ưu tiên cao nhất, tháng 1, 4–6 giờ |
| **KC-2** | T1 có chỉ là **mệnh đề định nghĩa** không? | Phải chứng minh `FRESH` **thực sự** suy ra nó từ dữ liệu hạn chế | Phụ thuộc PO52-P5/P6/P7 |
| **KC-3** | T1 có là hệ quả của DLCR (đầy đủ) không? | Nếu có → đóng góp không có | Chưa làm |

### 7.7. Phần đã chứng minh / chưa chứng minh

| | Nội dung |
|---|---|
| **CHƯA** | **Không có lập luận nào cho T1** |
| **CHƯA** | Chuỗi L1–L4 chưa viết |
| **ĐÃ** | Các mắt xích được kiểm chứng máy: EQ52-1, PO52-P2, PO52-P4a |
| **CHƯA** | PO52-P5/P6/P7 — mắt xích **then chốt**, chưa có gì |
| **CHƯA** | KC-1 (đối chiếu BFL) |
| **CHƯA** | CE-1, CE-2, CE-3, CE-4 chưa dựng |

---

## 8. PO52-T2 — Ràng buộc bộ nhớ

| Mục | Nội dung |
|---|---|
| **Mã** | `PO52-T2` |
| **Phát biểu** | Với mọi chỉ mục \(I\) thỏa T1, tồn tại hằng số \(\kappa=\kappa(\sigma,\mathscr{P})\) sao cho \(\operatorname{mem}(I)\le\kappa\cdot\lvert V_t\rvert\cdot w\), \(w\) = độ rộng của \(G_t\), và \(\kappa\) phụ thuộc **chỉ** vào \(\sigma\) và họ chính sách — **không** phụ thuộc \(\lvert\mathcal{P}\rvert\) |
| **Trạng thái** | **`NOT STARTED`** |

### 8.1. Giả thiết

| Mã | Giả thiết | Nguồn |
|---|---|---|
| **U1** | Tóm tắt dùng biểu diễn **antichain chuẩn hoá** | AS-6 |
| **U2** | Mỗi antichain có kích thước bị chặn bởi hàm của \(\sigma\) và ngân sách | AS-7 |
| **U3** | Có cấu trúc phụ trợ phụ thuộc **chỉ** vào \(\sigma\) | AS-8 |
| **U4** | \(\operatorname{mem}(I)=\operatorname{mem}(S)+\operatorname{mem}(\text{phụ trợ})\) — **một** biến | `SEMANTIC_CONSISTENCY_AUDIT.md` §5.2 |

### 8.2. Kết luận

\(\exists\,\kappa=\kappa(\sigma,\mathscr{P})\) sao cho \(\operatorname{mem}(I)\le\kappa\lvert V_t\rvert w\), và \(\kappa\) **không** phụ thuộc \(\lvert\mathcal{P}\rvert\).

### 8.3. Bổ đề cần thiết

| Mã | Bổ đề | Nội dung | Trạng thái | Ưu tiên |
|---|---|---|---|---|
| **PO52-P9** | Giới hạn Sperner | \(|S[v]|\le\binom{\sigma}{\lfloor\sigma/2\rfloor}\) | `NOT STARTED` — **gần như có sẵn**, định lý Sperner, ~1 giờ | Thấp |
| **PO52-P9′** | Giới hạn biến upward-closed | \(|S^{\uparrow}[v]|\le2^\sigma\) | `NOT STARTED` — chỉ cần nếu Q1(b) | Thấp |
| **PO52-P10** | Tách độc lập chính sách | Tóm tắt tính được mà **không** phụ thuộc \(\mathcal{P}\) | `MACHINE-CHECKED` — 0/2 721 sai | Cao |
| **PO52-P11** | Chi phí `project` | Chiếu xuống tập nhãn được phép tốn \(O(\lvert S[s]\rvert)\) và **không** cần lưu gì thêm theo chính sách | `NOT STARTED` | Trung bình |

> **PO52-P10 là mắt xích then chốt của T2:** nó biến "không phụ thuộc \(\lvert\mathcal{P}\rvert\)" từ
> mong muốn thành **điều kiện kiểm chứng được**. Đây là **ưu thế cấu trúc thật** của Model A —
> Model B phải lưu tập nhãn đã qua → phụ thuộc \(P\) → **mất**.

### 8.4. Trường hợp biên

| # | Trường hợp | Mong đợi | Đã kiểm chứng? |
|---|---|---|---|
| **B32** | \(\sigma=1\) | \(\kappa=1\); tóm tắt có ≤1 phần tử | `NOT STARTED` |
| **B33** | \(\sigma\) lớn | \(\kappa\) tiến triển theo \(\binom{\sigma}{\lfloor\sigma/2\rfloor}\) — **cấp số mũ** | `NOT STARTED` |
| **B34** | \(w(G_t)=1\) (chuỗi) | Tóm tắt nhỏ; \(\mathrm{CR}^{+}\) có thể rất cao | `NOT STARTED` |
| **B35** | \(w(G_t)\) lớn | Bộ nhớ tăng tuyến tính theo \(w\) | `NOT STARTED` |
| **B36** | Chính sách đổi giữa các truy vấn | Bộ nhớ **không** tăng (E-19) | `MACHINE-CHECKED` PO52-P10 |

### 8.5. Phản ví dụ có thể xảy ra

| # | Dạng | Trạng thái |
|---|---|---|
| **CET2-1** | Một lớp đồ thị mà mọi chỉ mục sound-partial đều cần \(\Omega(\lvert V\rvert^2)\) bộ nhớ → **phủ định T2** | `UNVERIFIED` — trường hợp RB-1.1 |
| **CET2-2** | Một lớp đồ thị mà bộ nhớ chỉ mục **không** phụ thuộc \(w\) → định nghĩa độ rộng không cần thiết | `UNVERIFIED` — CE-5 |
| **CET2-3** | Nếu Q1(b) → \(\kappa\) chứa \(2^\sigma\) | `SUPPORTED` — `SEMANTIC_CONSISTENCY_AUDIT.md` §5.2 |

### 8.6. Phần đã chứng minh / chưa chứng minh

| | Nội dung |
|---|---|
| **ĐÃ** | PO52-P10 kiểm chứng máy (0/2 721) |
| **CHƯA** | PO52-P9 (Sperner) — gần như có sẵn |
| **CHƯA** | PO52-P11 |
| **CHƯA** | Lập luận chính của T2 |
| **CHƯA** | **Độ lớn thực tế của \(\mathrm{CR}^{+}\) với biến tối thiểu chưa đo** — khoảng trống đã biết từ Phase 51 |
| **CHƯA** | **Bộ nhớ thực tế của thiết kế một biến tối thiểu chưa đo** |

---

## 9. PO52-T3 — Bảo trì tăng dần

| Mục | Nội dung |
|---|---|
| **Mã** | `PO52-T3` |
| **Phát biểu** | Cho quy trình cập nhật \(\mathsf{Upd}\) thỏa (i) bất biến theo U1 và (ii) tính đúng đắn hai chiều sau mỗi lần chèn, tồn tại hàm tiềm năng \(\Phi\) và hằng số \(\alpha,\beta>0\) sao cho với **mọi** lịch sử chèn: \(\sum_{i=1}^n T_{\text{ins}}(v_i)\le\alpha\Phi(I_n)-\Phi(I_0)+\beta n\), và sau mỗi lần chèn \(I_i\) vẫn thỏa T1 |
| **Trạng thái** | **`NOT STARTED`** |

> **⚠ Sửa chữa Phase 52 — điều kiện (ii) của T3.**
> Bản nháp trong `07_` §5.1 ghi "(ii) tính **siêu xấp xỉ** sau mỗi lần chèn". Đây là **chiều bảo hàm**
> — **ngược** với điều kiện cần cho T1. Với thiết kế một biến tối thiểu, điều kiện đúng phải là
> **âm tính sound** (theo PO52-P2) — tức phát biểu đúng chiều.
>
> | | Mức |
> |---|---|
> | Bản nháp `07_` §5.1 | "tính siêu xấp xỉ sau mỗi lần chèn" — **chiều bảo hàm** |
> | Phase 52 | "tính **âm tính sound** (PO52-P2) và **đúng đắn hai chiều** sau mỗi lần chèn" — **đúng chiều** |
>
> Lý do: `SEMANTIC_CONSISTENCY_AUDIT.md` §5.3 nêu rõ *"rủi ro mới: Join trên tối thiểu **không** bảo hàm
> theo \(\subseteq\) → hàm tiềm năng không đơn điệu đơn giản như P12 giả định"*. Phát biểu theo chiều
> bảo hàm sẽ khiến T3 **không thể** được chứng minh từ PO52-P2.

### 9.1. Giả thiết

| Mã | Giả thiết | Nguồn |
|---|---|---|
| **V1** | Tóm tắt của một đỉnh được tính **đúng một lần** tại thời điểm chèn | AS-9 |
| **V2** | Hàm tiềm năng \(\Phi\) đo **lượng công việc còn tồn đọng** — không phải kích thước chỉ mục | AS-10 |
| **V3** | `FRESH` được kiểm tra khi **truy vấn**, không phải khi chèn | AS-11 |
| **V4** | Thuật toán cập nhật tuân thủ PO52-P2 (chiều tối thiểu) | AS-5 |

### 9.2. Kết luận

\[
\sum_{i=1}^n T_{\text{ins}}(v_i)\le\alpha\cdot\Phi(I_n)-\Phi(I_0)+\beta\cdot n,
\qquad \text{và } \operatorname{Sound}(I_i)\ \forall i .
\]

### 9.3. Bổ đề cần thiết

| Mã | Bổ đề | Nội dung | Trạng thái |
|---|---|---|---|
| **PO52-P12** | Đơn điệu chi phí cập nhật theo kích thước tóm tắt | \(T_{\text{ins}}(v)\) bị chặn trên bởi hàm bậc nhất của \(\lvert S[v]\rvert\) và số cha | `NOT STARTED` |
| **PO52-P13** | Chặn tổng tăng kích thước tóm tắt | \(\sum_v(\lvert S[v]\rvert-\lvert S^-_{\text{cha}}(v)\rvert)\) bị chặn trên bởi hàm của \(n,\lvert E\rvert,\sigma\) | `NOT STARTED` |
| **PO52-P14** | `FRESH` tương thích cập nhật | Cập nhật không phá vỡ tính đúng đắn của `FRESH` | `NOT STARTED` |
| **PO52-P15** | Chuẩn hoá giữ \(\mathrm{CR}^{+}\) | Chuẩn hoá không mất thông tin chứng nhận | `NOT STARTED` |

### 9.4. Trường hợp biên

| # | Trường hợp | Mong đợi | Đã kiểm chứng? |
|---|---|---|---|
| **B37** | Chèn đỉnh có nhiều cha | Chi phí cập nhật bằng tổng chi phí cha (E-15) | `NOT STARTED` |
| **B38** | Chèn đỉnh có tóm tắt lớn | \(\Phi\) tăng — cần giới hạn tăng trưởng (E-16) | `NOT STARTED` |
| **B39** | Chèn theo thứ tự tôpô | Trường hợp **thuận lợi**; phải báo cáo riêng | `NOT STARTED` |
| **B40** | Chèn theo thứ tự đối nghịch | Trường hợp **xấu nhất** (E-17) | `NOT STARTED` |
| **B41** | Chèn cạnh (U2) | **Ngoài phạm vi chính** (E-18) | — |

### 9.5. Phản ví dụ có thể xảy ra

| # | Dạng | Trạng thái |
|---|---|---|
| **CET3-1** | Lịch sử chèn mà tổng chi phí là \(\Omega(n^2)\) dù không khấu hao được | `UNVERIFIED` — RB-3.2 |
| **CET3-2** | \(\Phi(I_n)\) không phản ánh công việc tồn đọng → hàm tiềm năng chọn sai | `UNVERIFIED` — CE-7 |
| **CET3-3** | Kỹ thuật phân tích của SEA 2025 chuyển được nguyên vẹn sang trường hợp có nhãn → T3 là kết quả **đã biết** | **RỦI RO CAO NHẤT** — `07_` §5.7; đọc SEA 2025: 3–4 giờ |

### 9.6. Phần đã chứng minh / chưa chứng minh

| | Nội dung |
|---|---|
| **CHƯA** | Toàn bộ |
| **CHƯA** | Đọc SEA 2025 để đối chiếu — **ưu tiên cao**, 3–4 giờ |

---

## 10. PO52-T4 — Đánh đổi bộ nhớ – khả năng chứng nhận

| Mục | Nội dung |
|---|---|
| **Mã** | `PO52-T4` |
| **Phát biểu** | Với lớp đồ thị \(\mathcal{G}_{\sigma,\mathscr{P}}\) cố định, tồn tại \(\alpha\in(0,1]\) và hàm \(\varphi\) sao cho với mọi chỉ mục sound \(I\): \(\mathrm{CR}^{+}(I)\le\min(1,\varphi(\operatorname{mem}(I)/n))\); và với mọi \(\varepsilon>0\), tồn tại chỉ mục sound \(I_\varepsilon\) với \(\operatorname{mem}(I_\varepsilon)=O(n)\) và \(\mathrm{CR}^{+}(I_\varepsilon)\ge\alpha-\varepsilon\) |
| **Trạng thái** | **`NOT STARTED`** |

### 10.1. Giả thiết

| Mã | Giả thiết | Nguồn |
|---|---|---|
| **W1** | Lớp đồ thị \(\mathcal{G}_{\sigma,\mathscr{P}}\) được định nghĩa **cụ thể** | AS-12 |
| **W2** | Workload truy vấn cố định và **công bố** | AS-13 |
| **W3** | \(\mathrm{CR}^{+}\) đo trên các truy vấn **thực sự không thỏa** | AS-14 |

> **AS-13 phải được nói rõ trong bài báo.** Nếu \(\varphi\) phụ thuộc workload, thì đây là đặc trưng
> của **lớp (chỉ mục, workload)**, không phải của lớp chỉ mục.

### 10.2. Kết luận

Hai phần: **trần trên** và **cận dưới khả thi**.

### 10.3. Bổ đề cần thiết

| Mã | Bổ đề | Nội dung | Trạng thái |
|---|---|---|---|
| **PO52-P16** | Độ nhạy với tham số cấu hình | \(\mathrm{CR}^{+}\) tăng đơn điệu theo tham số cấu hình, tới một điểm bão hoà | `NOT STARTED` |
| **PO52-P17** | Trần trên cho cấu trúc cụ thể | Với cấu trúc \(C\), chứng minh \(\mathrm{CR}^{+}_C(B)\le\varphi_C(B)\) | `NOT STARTED` |
| **PO52-P15** | Chuẩn hoá giữ \(\mathrm{CR}^{+}\) | — | `NOT STARTED` |

### 10.4. Trường hợp biên

| # | Trường hợp | Mong đợi | Đã kiểm chứng? |
|---|---|---|---|
| **B42** | \(B\to\infty\) | \(\mathrm{CR}^{+}\to1\) (E-18) | `NOT STARTED` |
| **B43** | \(B=O(n)\) | \(\mathrm{CR}^{+}\ge\alpha-\varepsilon\) — **điểm mấu chốt** (E-20) | `NOT STARTED` |
| **B44** | \(B=O(1)\) | Chỉ mục rất nhỏ; \(\mathrm{CR}^{+}\) có thể \(\to0\) (E-21) | `NOT STARTED` |
| **B45** | \(\sigma\) tăng | \(\alpha\) giảm — cần định lượng (E-22) | `NOT STARTED` |

### 10.5. Phản ví dụ có thể xảy ra

| # | Dạng | Trạng thái |
|---|---|---|
| **CET4-1** | Lớp workload mà \(\mathrm{CR}^{+}\to0\) khi \(B=O(n)\) → phủ định phần cận dưới | `UNVERIFIED` — CE-8 |
| **CET4-2** | Lớp đồ thị mà mọi cấu trúc đều có trần trên thấp hơn nhiều → \(\alpha\) là giới hạn | `UNVERIFIED` — CE-9 |

### 10.6. Đánh giá khả thi (tự thực tế, theo `07_` §6.9)

| Hình thức | Khả thi trong 1.950 giờ? | Ghi chú |
|---|---|---|
| **T4 định tính** (chỉ hằng số \(\alpha>0\), không cần định lượng) | **Có** | Đủ để là một tuyên bố lý thuyết có giá trị |
| **T4 định lượng** (\(\varphi\) là hàm cụ thể) | Trung bình | Có thể vượt khả năng |
| **T4 đầy đủ** (cả trần trên chặt + cận dưới) | Thấp | **Không nên là mục tiêu bắt buộc** |

### 10.7. Phần đã chứng minh / chưa chứng minh

| | Nội dung |
|---|---|
| **CHƯA** | Toàn bộ |
| **CHƯA** | KC-7 (có phải \(\varphi\) chỉ là hằng số?), KC-8 (trần trên là định lý hay quan sát?), KC-9 (đã có công trình trade-off tương tự cho BFL chưa?) |
| **GHI CHÚ** | `17_` K4b: kích thước biến tóm tắt tối thiểu phải **siêu bậc hai nhất quán** — nếu không, nhánh pivot |

---

## 11. Bảng tổng hợp trạng thái

| Mã | Nghĩa vụ | Phụ thuộc | Trạng thái | Ưu tiên tác giả |
|---|---|---|---|---|
| **PO52-EQ1** | Đẳng ẫu \(\mathcal{F}\leftrightarrow\operatorname{amin}\) | — | `MACHINE-CHECKED` | **Rất cao** — nền tảng |
| **PO52-P2** | Âm tính sound của join | EQ1 | `MACHINE-CHECKED` | **Rất cao** — quyết định T1 |
| **PO52-P3** | Join kết hợp – giao hoán | — | `MACHINE-CHECKED` | Cao — chứng minh **riêng** cho chiều tối thiểu |
| **PO52-P4** | Bất biến U1 + âm tính sound | P2 | `MACHINE-CHECKED` | **Rất cao** |
| **PO52-P5** | `FRESH` kiểm tra được | P6, P7 | **`UNVERIFIED`** | **Rất cao — rủi ro cao nhất** |
| **PO52-P6** | Đường đi mới chỉ qua đuôi | P4 | **`NOT STARTED`** | Rất cao — tác giả phải phát biện |
| **PO52-P7** | Kiểm tra đuôi đủ | P6 | **`NOT STARTED`** | Cao |
| **PO52-P8** | `project` giữ âm tính sound | P2, P1 | **`NOT STARTED`** | **Rất cao** |
| **PO52-P1** | Đơn điệu của `contribute` | — | `NOT STARTED` | Cao |
| **PO52-P9** | Sperner | — | `NOT STARTED` | Thấp — ~1 giờ |
| **PO52-P10** | Tách độc lập chính sách | — | `MACHINE-CHECKED` | Cao |
| **PO52-P11** | Chi phí `project` | — | `NOT STARTED` | Trung bình |
| **PO52-P12** | Đơn điệu chi phí cập nhật | — | `NOT STARTED` | Cao |
| **PO52-P13** | Chặn tổng tăng kích thước tóm tắt | — | `NOT STARTED` | Trung bình |
| **PO52-P14** | `FRESH` tương thích cập nhật | P5 | `NOT STARTED` | Cao |
| **PO52-P15** | Chuẩn hoá giữ \(\mathrm{CR}^{+}\) | P2 | `NOT STARTED` | Trung bình |
| **PO52-P16** | Đơn điệu theo tham số cấu hình | — | `NOT STARTED` | Trung bình |
| **PO52-P17** | Trần trên cho cấu trúc cụ thể | — | `NOT STARTED` | Cao |
| **PO52-T1** | **Soundness** | P1–P4, P5, P8 | **`NOT STARTED`** | **Tất cả** |
| **PO52-T2** | Ràng buộc bộ nhớ | P9–P11 | `NOT STARTED` | Cao |
| **PO52-T3** | Bảo trì tăng dần | P12–P14 | `NOT STARTED` | Cao |
| **PO52-T4** | Trade-off bộ nhớ – chứng nhận | P15–P17 | `NOT STARTED` | Cao (định tính) |

**Thống kê Phase 52:**

| Trạng thái | Số lượng | Mã |
|---|---|---|
| `PROVED` | **0** | — |
| `MACHINE-CHECKED` | **4** | EQ1, P2, P3, P4, P10 *(5)* |
| `SKELETON` | **1** | EQ1 (lập luận sơ bộ §2.4) |
| `NOT STARTED` | **15** | P1, P5, P6, P7, P8, P9, P9′, P11, P12–P17, T1–T4 |

---

## 12. Những gì tài liệu này **không** làm

- **Không** viết chứng minh hoàn chỉnh thay tác giả.
- **Không** đánh dấu bất kỳ nghĩa vụ nào là `PROVED`.
- **Không** tạo số liệu thực nghiệm giả — mọi số đều từ `phase52_verify.py`.
- **Không** thay đổi phát biểu của T1–T4 ngoài **sửa chữa chiều** đã ghi rõ ở §9 (T3).

---

## 13. Nguồn tham khảo

**Nguồn nội bộ:**
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/PHASE52_FORMAL_DEFINITIONS_VI.md` — định nghĩa D52-1..D52-16
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/07_KHUNG_DINH_LY_VA_BO_DE.md` — §2 (P1–P5), §3 (T1), §4 (T2), §5 (T3), §6 (T4), §8
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/SEMANTIC_CONSISTENCY_AUDIT.md` — §2.3, §4.4, §5
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/PHASE52_AUTHOR_DECISION_REGISTER.md` — Q1–Q8

**Công cụ kiểm chứng:**
- `AI_SECURITY_RESEARCH_2027/_tools/audit/phase52_verify.py` — 23 phát biểu, 23/23 PASS
- `AI_SECURITY_RESEARCH_2027/_tools/audit/phase52_verify_output.txt`

---

**Tài liệu kết thúc.**
