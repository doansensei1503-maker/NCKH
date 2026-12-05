"""Phase 51 - batch 2: 05_, 09_, 12_."""
from __future__ import annotations

import io
import os

BASE = r"D:\NCKH\AI_SECURITY_RESEARCH_2027\15_Q1_RESEARCH_BLUEPRINT_VI"

# ------------------------------------------------------------------ 05_
F05 = "05_GIA_THUYET_KHOA_HOC.md"
R05 = [
    (
        r"""### H1-a — Bảo toàn tính siêu xấp xỉ

> **Phát biểu.** Tồn tại một cấu trúc tóm tắt một phần \(\mathcal{S}\), đóng dưới phép join trên
> antichain, sao cho với mọi lịch sình chèn U1 và mọi đỉnh \(v\), tóm tắt \(S[v]\) **siêu xấp xỉ**
> tập tất cả tập nhãn đường đi đi ra từ \(v\):
> \[
> \forall\,\pi : v \leadsto w \text{ trong } G_{\tau(v)},\qquad \Lambda(\pi) \subseteq S[v]
> \]

**Trạng thái:** **RESEARCH HYPOTHESIS** — tương đương với bổ đề P2 + P4 trong
`07_KHUNG_DINH_LY_VA_BO_DE.md`.""",
        r"""### H1-a — Bảo toàn tính siêu xấp xỉ (chiều dương tính) **và** âm tính sound (chiều âm tính)

> **Phát biểu (đã sửa theo Phase 51).** Tồn tại một cấu trúc tóm tắt một phần \(\mathcal{S}\),
> đóng dưới phép join trên antichain, với **hai biến tóm tắt cho mỗi đỉnh**:
>
> \[
> S^{+}[v] = \operatorname{amax}\bigl(\mathcal{F}[v]\bigr)
> \quad\text{và}\quad
> S^{-}[v] = \operatorname{amin}\bigl(\mathcal{F}[v]\bigr),
> \qquad
> \mathcal{F}[v] = \{\Lambda(\pi) : \pi \text{ đường đi từ } v\}
> \]
>
> sao cho với mọi lịch sử chèn U1 và mọi đỉnh \(v\):
>
> **(a) Dương tính (siêu xấp xỉ):**
> \[
> \forall\,\pi : v \leadsto w \text{ trong } G_{\tau(v)},\qquad \Lambda(\pi) \subseteq S^{+}[v]
> \]
>
> **(b) Âm tính sound:**
> \[
> \forall\, S \text{ (tập nhãn được phép)},\quad
> \Bigl[\nexists\,\pi : v \leadsto w \text{ trong } G_{\tau(v)} \text{ với } \Lambda(\pi)\subseteq S\Bigr]
> \;\Longrightarrow\;
> \Bigl[\nexists\, x \in S^{-}[v] \text{ với } x \subseteq S\Bigr]
> \]

**Trạng thái:** **RESEARCH HYPOTHESIS** — tương đương với bổ đề P2⁺/P4⁺ (chiều a) và
P2⁻/P4⁻ (chiều b) trong `07_KHUNG_DINH_LY_VA_BO_DE.md`.

> **⚠ Đính chính Phase 51 — H1-a đã bị thu hẹp, và phần bị thu hẹp là phần quan trọng nhất.**
> Bản nháp trước đây phát biểu H1-a **chỉ** với chiều (a) — tức tính siêu xấp xỉ trên **một**
> biến tóm tắt \(S[v]\). Điều đó **không đủ** để dẫn tới T1, vì âm tính sound đòi hỏi suy ra
> "không có đường đi thỏa" — chiều ngược với chiều mà antichain theo phần tử **tối đa** cung cấp.
>
> Kiểm chứng trực tiếp bằng máy trên 10 000 mẫu ngẫu nhiên cho thấy: nếu T1 được lập luận từ
> tóm tắt **tối đa**, thì âm tính sound bị vi phạm ở **3 281 trường hợp**. Với tóm tắt
> **tối thiểu**, số sai là **0/10 000**.
>
> Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3 và §3.2.""",
    ),
    (
        r"""| **Cách kiểm chứng** | (a) Chứng minh bằng quy nạp theo thứ tự tôpô; (b) **Differential test với oracle** trên đồ thị ngẫu nhiên; (c) Kiểm tra bao hàm trực tiếp: với mọi đường đi \(\pi\) mà oracle tìm được, kiểm tra \(\Lambda(\pi) \subseteq S[v]\) |
| **Phép thử bác bỏ** | Tồn tại một đồ thị \(G\), một lịch sử chèn U1 và một đường đi \(\pi\) sao cho \(\Lambda(\pi) \not\subseteq S[v]\). Đây chính là lỗi **F-02** |""",
        r"""| **Cách kiểm chứng** | (a) Chứng minh bằng quy nạp theo thứ tự tôpô; (b) **Differential test với oracle** trên đồ thị ngẫu nhiên; (c) Kiểm tra bao hàm trực tiếp: với mọi đường đi \(\pi\) mà oracle tìm được, kiểm tra \(\Lambda(\pi) \subseteq S^{+}[v]\); (d) **kiểm tra âm tính**: với mọi tập nhãn được phép \(S\) mà oracle trả FALSE, kiểm tra \(\nexists\,x\in S^{-}[v]\) với \(x\subseteq S\) |
| **Phép thử bác bỏ** | (i) Chiều (a): tồn tại một đồ thị \(G\), một lịch sử chèn U1 và một đường đi \(\pi\) sao cho \(\Lambda(\pi) \not\subseteq S^{+}[v]\) — đây chính là lỗi **F-02**; (ii) Chiều (b): tồn tại một cặp \((G, S)\) mà oracle trả FALSE nhưng \(\exists\,x\in S^{-}[v]\) với \(x\subseteq S\) |""",
    ),
    (
        r"""> **Ghi chú quan trọng:** H1-a là **không** phát minh nguyên lý siêu xấp xỉ — đó là abstract
> interpretation / conservative data-flow, **ESTABLISHED PRIOR ART**. Điều mới là **việc nguyên lý đó
> sống sót** qua tích sản nhãn và qua mô hình cập nhật U1.""",
        r"""> **Ghi chú quan trọng:** H1-a là **không** phát minh nguyên lý siêu xấp xỉ — đó là abstract
> interpretation / conservative data-flow, **ESTABLISHED PRIOR ART**. Điều mới là **việc nguyên lý đó
> sống sót** qua tích sản nhãn và qua mô hình cập nhật U1.
>
> **Không** được coi phần (b) (âm tính sound trên tóm tắt tối thiểu) là hiển nhiên: đó là phần
> **chưa** có tiền lệ trực tiếp trong lớp chỉ mục một phần, và là nơi giá trị nghiên cứu của đề tài
> nằm. Tuy nhiên, **đừng** coi phần (a) một mình là đóng góp — nó là prior art.""",
    ),
]

# ------------------------------------------------------------------ 09_
F09 = "09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md"
R09 = [
    (
        r"""**Cấu trúc cụ thể (minh hoạ):** với mỗi đỉnh nguồn \(s \in S_{\text{src}}\), lưu một tập các cặp
\((t, \Lambda(\pi))\) với \(\Lambda(\pi)\) là tập nhãn của một đường đi thỏa từ \(s\) tới \(t\), đã chuẩn
hoá thành antichain.""",
        r"""**Cấu trúc cụ thể (minh hoạ):** với mỗi đỉnh nguồn \(s \in S_{\text{src}}\), lưu một tập các cặp
\((t, \Lambda(\pi))\) với \(\Lambda(\pi)\) là tập nhãn của một đường đi thỏa từ \(s\) tới \(t\), đã chuẩn
hoá thành antichain.

> **Đính chính Phase 51.** Hướng A vốn chỉ nêu **một** antichain cho mỗi nguồn. Theo `07_...` D-4a/D-4b
> và `03_...` §1.5, cần lưu **hai** antichain: \(S^{+}\) (phần tử **tối đa** — dùng để trả `TRUE`)
> và \(S^{-}\) (phần tử **tối thiểu** — dùng để chứng nhận `FALSE`). Nếu chỉ lưu một, hướng A
> **không** đạt được âm tính sound, và chi phí bộ nhớ ước lượng phải nhân đôi cho phần antichain.""",
    ),
    (
        r"""Mỗi đỉnh \(v\) mang một antichain \(S[v] \subseteq 2^{\mathcal{L}}\). Cập nhật:

```
S[v] ← antichain_normalise( ⨆_{u ∈ parents(v)} contribute(S[u], λ(u,v)) )
```""",
        r"""Mỗi đỉnh \(v\) mang **hai** antichain: \(S^{+}[v] \subseteq 2^{\mathcal{L}}\) (phần tử **tối đa**)
và \(S^{-}[v] \subseteq 2^{\mathcal{L}}\) (phần tử **tối thiểu**). Cập nhật:

```
S⁺[v] ← amax_normalise( ⨆⁺_{u ∈ parents(v)} contribute⁺(S⁺[u], λ(u,v)) )
S⁻[v] ← amin_normalise( ⨆⁻_{u ∈ parents(v)} contribute⁻(S⁻[u], λ(u,v)) )
```

> **Đính chính Phase 51.** Bản nháp trước đây dùng **một** antichain \(S[v]\) cho cả hai chiều. Điều đó
> **sai** về mặt toán học: \(\operatorname{amax}\) bảo toàn tính siêu xấp xỉ (dương tính) nhưng
> **không** bảo toàn âm tính sound. Phép join trên antichain tối thiểu \(\sqcup^{-}\) là một phép
> **khác** và cần được chứng minh riêng (P2⁻).
>
> Kiểm chứng: join trên tóm tắt tối thiểu vi phạm quan hệ bao hàm ở **522/20 000** mẫu, nhưng
> **âm tính sound vẫn được bảo toàn tuyệt đối** (**0/20 000** sai). Nói cách khác: join \(\sqcup^{-}\)
> **không** bảo toàn bao hàm, nhưng **có** bảo toàn đúng thứ mà T1 cần. Xem
> `SEMANTIC_CONSISTENCY_AUDIT.md` §2.4.""",
    ),
    (
        r"""| Có thể đạt âm tính sound | **Có** — với tóm tắt chính xác |
| Có thể đạt `FRESH` rẻ | **Khó** |

---

### 1.3. HƯỚNG C — Label-aware compressed summaries (nén nhận biết nhãn)""",
        r"""| Có thể đạt âm tính sound | **Có** — nhưng **chỉ** với biến tóm tắt **tối thiểu** \(S^{-}\), không phải tóm tắt tối đa |
| Có thể đạt `FRESH` rẻ | **Khó** |

---

### 1.3. HƯỚNG C — Label-aware compressed summaries (nén nhận biết nhãn)""",
    ),
    (
        r"""| **SD-2** | Nén theo hướng siêu xấp xỉ có cho phép truy vấn "tập nhãn bao hàm \(P\)" trong \(O(\sigma)\) không? | Hướng C | OPEN QUESTION |""",
        r"""| **SD-2** | Nén theo hướng siêu xấp xỉ có cho phép truy vấn "tập nhãn bao hàm \(P\)" trong \(O(\sigma)\) không? | Hướng C | OPEN QUESTION |
| **SD-2′** | *(mới, Phase 51)* Có thể nén **đồng thời** hai biến \(S^{+}\) và \(S^{-}\) xuống một biểu diễn duy nhất mà vẫn giữ âm tính sound, mà không tăng bộ nhớ so với việc lưu hai biến riêng? | Hướng C | OPEN QUESTION — **có thể là một bổ đề thú vị** |""",
    ),
]

# ------------------------------------------------------------------ 12_
F12 = "12_PHUONG_PHAP_THUC_NGHIEM.md"
R12 = [
    (
        r"""| 1 | Oracle A + Oracle B + kiểm tra | 12–18 |""",
        r"""| 1 | Oracle A + Oracle B + kiểm tra | 12–18 |""",
    ),
]


def apply(fname: str, pairs) -> tuple[int, list[str]]:
    path = os.path.join(BASE, fname)
    with io.open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    ok, miss = 0, []
    for old, new in pairs:
        if old in text:
            text = text.replace(old, new, 1)
            ok += 1
        else:
            miss.append(old.split("\n")[0][:90])
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return ok, miss


def main() -> None:
    for fname, pairs in [(F05, R05), (F09, R09)]:
        ok, miss = apply(fname, pairs)
        print(f"{fname}: {ok}/{len(pairs)} thanh cong")
        for m in miss:
            print(f"   KHONG KHOP: {m}")


if __name__ == "__main__":
    main()
