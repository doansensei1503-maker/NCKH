# -*- coding: utf-8 -*-
"""Phase 51 vong 2 - sua cac doan van ban trong 03_ theo phat hien antichain toi thieu.

Dung phuong phac thay the theo MARKER (vi file CRLF va co dong trong rong,
khop chuoi rat deu nhay voi sai khac 1 ky tu).
"""
from __future__ import annotations

import io

PATH = r"D:\NCKH\AI_SECURITY_RESEARCH_2027\15_Q1_RESEARCH_BLUEPRINT_VI\03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md"

NEW_A = r"""> **Kiểm chứng máy (oracle đầy đủ trên DAG ngẫu nhiên, đường đi không rỗng, 6 000 mẫu;
> script `_tools/audit/phase51_verify_v2.py`):**
>
> | Biến tóm tắt | (A) sai ở chiều âm | (B) sai ở chiều âm | (B) sai ở chiều **dương** |
> |---|---|---|---|
> | **tối đa** (`amax`) | **0** | **0** | **1 809 / 3 412 (53,02 %)** |
> | **tối thiểu** (`amin`) | **0** | **0** | **0 / 3 412** |
> | **upward-closed** | **0** | **0** | **0 / 3 412** |
>
> *(Bản nháp đầu tiên của Phase 51 ghi con số 3 281 / 5 282 / 5 238 — **sai**, vì mẫu ngẫu nhiên
> không bảo đảm có trường hợp âm; con số đúng là số ở bảng trên.)*
>
> **Kết luận:** tóm tắt **tối đa** — mà bản nháp trước đây dùng làm cơ sở duy nhất cho T1 —
> **không suy ra được phép dương tính**. Đồng thời, phép **thành viên** (A) trên antichain
> tối thiểu cũng **không** dùng được cho phép dương tính.
"""

NEW_B = r"""### 1.5.2 Định nghĩa mới — MỘT biến tóm tắt

> **Quy ước quan trọng (Phase 51, vòng 2).** \(\mathcal{F}[v]\) chỉ gồm tập nhãn của các đường đi
> **có ít nhất một cạnh** (tức đường đi **không rỗng**). Lý do: đường đi rỗng có
> \(\Lambda(\pi)=\emptyset\), và \(\emptyset\subseteq S\) cho **mọi** \(S\) → nếu tính đường đi rỗng
> thì **không tồn tại** truy vấn âm nào → âm tính sound trở nên **vô nghĩa**. Kiểm chứng máy:
> ở chế độ bao gồm đường đi rỗng, số trường hợp âm là **0/6 000**. Xem `07_` E-1, E-9, E-10.

Với \(\mathcal{F}[v] = \{\Lambda(\pi) : \pi \text{ là đường đi không rỗng từ } v\}\), định nghĩa:

\[
S[v] \;=\; \operatorname{amin}\bigl(\mathcal{F}[v]\bigr)
\qquad\text{(antichain tối thiểu — phần tử tối thiểu theo quan hệ } \subseteq\text{)}
\]

**Phép kiểm tra duy nhất — bao hàm ngược:**

\[
\operatorname{Reach}_A(s,t,S)
\;\Longleftrightarrow\;
\exists\,x\in S[s] \text{ với } x\subseteq S
\]

| Chiều | Phép kiểm tra | Kết quả kiểm chứng | Chi phí |
|---|---|---|---|
| **Dương tính** — "có đường đi thỏa?" | \(\exists\,x\in S[s]\) với \(x\subseteq S\) | **đúng 100 %** (3 412/3 412) | \(O(\lvert S[s]\rvert)\) |
| **Âm tính** — "chắc chắn không có?" | \(\nexists\,x\in S[s]\) với \(x\subseteq S\) | **đúng 100 %** (0/2 224 sai) | \(O(\lvert S[s]\rvert)\) |

> **Vì sao MỘT biến tối thiểu đủ cho CẢ HAI chiều?** Vì hai vế sau là **đẳng ẩu**:
>
> - \((\Rightarrow)\) Nếu \(\exists\,p\in\mathcal{F}[s]\) với \(p\subseteq S\), thì \(p\) chứa một
>   phần tử **tối thiểu** \(x\) của \(\mathcal{F}[s]\) với \(x\subseteq p\subseteq S\), và
>   \(x\in\operatorname{amin}(\mathcal{F}[s])=S[s]\).
> - \((\Leftarrow)\) Nếu \(x\in S[s]\) và \(x\subseteq S\), thì \(x\in\mathcal{F}[s]\), tức \(x=\Lambda(\pi)\)
>   cho một đường đi \(\pi\) nào đó, và \(\Lambda(\pi)\subseteq S\).
>
> Vậy **một** antichain tối thiểu với **một** phép kiểm tra bao hàm ngược là **chính xác tuyệt đối**
> cho cả hai chiều. Tóm tắt **tối đa** thì **không** — nó loại mất các tập nhãn nhỏ hơn, nên
> không phát hiện được đường đi thỏa.

**Phương án thay thế:** một biến **upward-closed** duy nhất
\[
S^{\uparrow}[v] = \{C\subseteq\mathcal{L} : \exists\,A\in\mathcal{F}[v],\ A\subseteq C\}
\]
cho phép cả hai chiều với phép kiểm tra **thành viên** \(S\in S^{\uparrow}[v]\) — cũng chính xác
tuyệt đối — nhưng \(\lvert S^{\uparrow}[v]\rvert\le 2^\sigma\) là **không rút gọn**. Xem
`SEMANTIC_CONSISTENCY_AUDIT.md` §9 (Q1) để biết quyết định còn bỏ ngỏ.
"""


def to_crlf(s: str) -> str:
    return s.replace("\r\n", "\n").replace("\n", "\r\n")


def splice(text: str, start_marker: str, end_marker: str, new_block: str) -> str:
    """Thay toan bo doan tu start_marker (inclusive) den truoc end_marker."""
    i = text.find(start_marker)
    if i < 0:
        raise SystemExit("khong tim thay start_marker: %r" % start_marker[:60])
    j = text.find(end_marker, i + len(start_marker))
    if j < 0:
        raise SystemExit("khong tim thay end_marker: %r" % end_marker[:60])
    return text[:i] + to_crlf(new_block) + text[j:]


def main():
    with io.open(PATH, "r", encoding="utf-8", newline="") as f:
        text = f.read()

    text = splice(
        text,
        "> **Kiểm chứng máy (20 000 mẫu ngẫu nhiên, bảng chữ cái 3 nhãn):**",
        "### 1.5.2 Định nghĩa mới — hai biến tóm tắt",
        NEW_A,
    )
    text = splice(
        text,
        "### 1.5.2 Định nghĩa mới — hai biến tóm tắt",
        "> **Trạng thái:** đây là **PROPOSED DESIGN**.",
        NEW_B,
    )

    with io.open(PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("OK: da sua 03_ (2 khoi)")


if __name__ == "__main__":
    main()
