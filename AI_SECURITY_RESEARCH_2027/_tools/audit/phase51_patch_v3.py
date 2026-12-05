# -*- coding: utf-8 -*-
"""
Phase 51 -- vong 3: dong bo cac file con lai sang thiet ke MOT bien tom tat
(antichain TOI THIEU) theo phat hien cua phase51_verify_v2.py.

Quy tac:
  - Chi sua file trong 15_Q1_RESEARCH_BLUEPRINT_VI/
  - Giu CRLF nhung neu file goc dung LF
  - Moi thay the phai co xac nhan so lan xuat hien (expect count)
  - Idempotent: chay lai khong hong
"""
import io
import os
import sys

BASE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..", "..", "15_Q1_RESEARCH_BLUEPRINT_VI",
)
BASE = os.path.normpath(BASE)

LOG = []


def read_raw(path):
    with io.open(path, "rb") as f:
        return f.read()


def detect_newline(raw):
    if b"\r\n" in raw:
        return b"\r\n"
    return b"\n"


def decode(raw):
    for enc in ("utf-8-sig", "utf-8"):
        try:
            txt = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        raise RuntimeError("Khong decode duoc")
    # Chuan hoa EOL ve LF trong RAM; write_file se khoi phuc lai EOL goc.
    return txt.replace("\r\n", "\n").replace("\r", "\n")


def splice(text, start_marker, end_marker, new_block, label):
    """Thay toan bo khoi [start_marker, end_marker) bang new_block."""
    i = text.find(start_marker)
    if i < 0:
        raise RuntimeError("Khong tim thay START cho %s" % label)
    j = text.find(end_marker, i)
    if j < 0:
        raise RuntimeError("Khong tim thay END cho %s" % label)
    return text[:i] + new_block + text[j:]


def replace_once(text, old, new, label, expect=1):
    # Chuẩn hoá EOL để so khớp ổn định bất kể CRLF/LF.
    old = old.replace("\r\n", "\n")
    new = new.replace("\r\n", "\n")
    n = text.count(old)
    if n != expect:
        raise RuntimeError(
            "Kiem tra so lan xuat hien sai cho %s: thay do = %d, mong doi = %d"
            % (label, n, expect)
        )
    return text.replace(old, new)


def write_file(path, text, nl):
    nl_s = nl.decode("ascii") if isinstance(nl, bytes) else nl
    out = text.replace("\r\n", "\n").replace("\n", nl_s)
    with io.open(path, "wb") as f:
        f.write(out.encode("utf-8"))
    LOG.append(os.path.basename(path))


# ----------------------------------------------------------------------------
# 1) 04_CAU_HOI_NGHIEN_CUU.md -- bo khoi dinh nghia trung lap, sua H1-a
# ----------------------------------------------------------------------------
def patch_04():
    path = os.path.join(BASE, "04_CAU_HOI_NGHIEN_CUU.md")
    raw = read_raw(path)
    nl = detect_newline(raw)
    t = decode(raw)

    if "Vì vậy định nghĩa đúng của RQ1 chỉ cần yêu cầu chỉ mục có" in t:
        print("SKIP 04_ (da sua vong 3)")
        return

    # (a) Xoa khoi "Dinh chinh Phase 51" bi lap (hai lan) va thay bang khoi moi
    start = "> **Đính chính Phase 51 — định nghĩa toán học của RQ1 phải nêu đúng biến tóm tắt.**"
    end = "> **Ba cơ chế đã được đề xuất trong khung cũ**"
    i = t.find(start)
    j = t.find(end)
    if i < 0 or j < 0:
        raise RuntimeError("patch_04: khong tim thay khoi dinh nghia RQ1")
    if t.count(start) != 2:
        raise RuntimeError("patch_04: so lan xuat hien khoi = %d (mong doi 2)" % t.count(start))

    new_block = (
        "> **Đính chính Phase 51 — định nghĩa toán học của RQ1 phải nêu đúng biến tóm tắt.**\n"
        "> Vì truy vấn âm tính sound là **chiều ngược** của chiều bảo hàm, tóm tắt **siêu xấp xỉ** (tối đa)\n"
        "> **không** suy ra được nhánh \\(\\mathsf{FALSE}\\). Kiểm chứng trực tiếp trên DAG ngẫu nhiên\n"
        "> (6 000 mẫu, đường đi không rỗng; script `_tools/audit/phase51_verify_v2.py`): tóm tắt **tối đa**\n"
        "> vi phạm âm tính sound **0** lần **nhưng** vi phạm phép dương tính **1 809 / 3 412 (53,02 %)**;\n"
        "> tóm tắt **tối thiểu** \\(S[v]=\\operatorname{amin}(\\mathcal{F}[v])\\) vi phạm **0** lần ở **cả hai**\n"
        "> chiều.\n"
        ">\n"
        "> Vì vậy định nghĩa đúng của RQ1 chỉ cần yêu cầu chỉ mục có **một** biến tóm tắt **tối thiểu**,\n"
        "> dùng cho **cả** dương tính và âm tính:\n"
        ">\n"
        "> \\[\n"
        "> I(Q)=\\mathsf{FALSE} \\;\\Longrightarrow\\;\n"
        "> \\Bigl[\\nexists\\,\\pi : s\\leadsto t \\text{ thỏa } \\mathcal{P}\\Bigr]\n"
        "> \\;\\wedge\\;\n"
        "> \\Bigl[\\nexists\\, x\\in S[s] \\text{ với } x\\subseteq P \\text{ cho } P\\in\\mathcal{P}\\Bigr]\n"
        "> \\]\n"
        ">\n"
        "> Tóm tắt **tối đa** **không** được dùng để suy ra \\(\\mathsf{FALSE}\\) (và cũng không dùng\n"
        "> được để suy ra \\(\\mathsf{TRUE}\\)). Xem `07_KHUNG_DINH_LY_VA_BO_DE.md` D-4 và\n"
        "> `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3, §4.\n"
        "\n"
    )
    t = t[:i] + new_block + t[j:]

    # (b) H1-a: mot bien tom tat toi thieu
    t = replace_once(
        t,
        "| **H1-a** | Tồn tại một cấu trúc tóm tắt một phần, đóng dưới phép join trên antichain, với **hai biến tóm tắt** \\(S^{+}\\) (phần tử tối đa — dương tính) và \\(S^{-}\\) (phần tử tối thiểu — âm tính), **bảo toàn âm tính sound** khi áp dụng mô hình U1 | **RESEARCH HYPOTHESIS** | Chứng minh bổ đề (P2⁻ + P4⁻); **và** differential test với oracle |",
        "| **H1-a** | Tồn tại một cấu trúc tóm tắt một phần, đóng dưới phép join trên antichain, với **một** biến tóm tắt \\(S[v]=\\operatorname{amin}(\\mathcal{F}[v])\\) (phần tử **tối thiểu**), **bảo toàn tính đúng đắn ở cả hai chiều** (dương tính *và* âm tính sound) khi áp dụng mô hình U1 | **RESEARCH HYPOTHESIS** | Chứng minh bổ đề (P2 + P4 trên \\(\\operatorname{amin}\\)); **và** differential test với oracle |",
        "patch_04/H1-a",
    )

    write_file(path, t, nl)


# ----------------------------------------------------------------------------
# 2) 05_GIA_THUYET_KHOA_HOC.md -- H1-a viet lai theo mot bien
# ----------------------------------------------------------------------------
def patch_05():
    path = os.path.join(BASE, "05_GIA_THUYET_KHOA_HOC.md")
    raw = read_raw(path)
    nl = detect_newline(raw)
    t = decode(raw)

    if "Đính chính Phase 51 (vòng 3)" in t:
        print("SKIP 05_ (da sua vong 3)")
        return

    # (a) Bang tom tat gia thuyet: H1-a
    t = replace_once(
        t,
        "| **H1-a** | RQ1 | Tồn tại cấu trúc tóm tắt một phần đóng dưới join antichain, bảo toàn tính siêu xấp xỉ trên U1 | Hình thức | — | **RESEARCH HYPOTHESIS** |",
        "| **H1-a** | RQ1 | Tồn tại cấu trúc tóm tắt một phần đóng dưới join antichain, với **một** biến tóm tắt **tối thiểu** \\(S[v]=\\operatorname{amin}(\\mathcal{F}[v])\\), bảo toàn **tính đúng đắn ở cả hai chiều** (dương tính + âm tính sound) trên U1 | Hình thức | — | **RESEARCH HYPOTHESIS** |",
        "patch_05/bang-H1a",
    )

    # (b) Phan H1-a: viet lai toan bo khoi
    start = "### H1-a — Bảo toàn tính siêu xấp xỉ (chiều dương tính) **và** âm tính sound (chiều âm tính)"
    end = "### H1-b"
    new_block = r"""### H1-a — Bảo toàn tính đúng đắn hai chiều trên **một** biến tóm tắt tối thiểu

> **⚠ Đính chính Phase 51 (vòng 3) — H1-a đã được viết lại.**
> Bản nháp trước đây phát biểu H1-a với **hai** biến tóm tắt: \(S^{+}[v]\) (tối đa, cho dương
> tính) và \(S^{-}[v]\) (tối thiểu, cho âm tính), và đòi hỏi bảo toàn **cả hai** chiều.
> Kiểm chứng lại bằng oracle đầy đủ trên DAG ngẫu nhiên cho thấy cách tách đó là **thừa**:
> **một** antichain **tối thiểu** đã đúng ở **cả hai** chiều.

> **Phát biểu (bản hiện hành).** Với bảng chữ cái nhãn hữu hạn \(\mathcal{L}\), với đồ thị chương
> trình \(G_t\), đặt
>
> \[
> \mathcal{F}[v] = \{\Lambda(\pi) : \pi \text{ là đường đi \emph{không rỗng} từ } v\}
> \]
>
> \[
> S[v] \;=\; \operatorname{amin}\bigl(\mathcal{F}[v]\bigr)
> \qquad\text{(antichain \emph{tối thiểu} theo quan hệ } \subseteq\text{)}
> \]
>
> và định nghĩa phép truy vấn
>
> \[
> \operatorname{Reach}_A(s,t,S)
> \;\Longleftrightarrow\;
> \exists\,x\in S[s] \text{ với } x\subseteq S
> \]
>
> thì tồn tại một phép join \(\sqcup\) trên antichain tối thiểu, đóng dưới mô hình cập nhật
> **U1** (chèn nút mới theo thứ tự tôpô, không xóa, không sửa cạnh cũ), sao cho sau mỗi lần cập
> nhật, với mọi \(S\subseteq\mathcal{L}\):
>
> \[
> I(Q)=\mathsf{TRUE}\;\Longleftrightarrow\;\operatorname{Reach}_A(s,t,S)
> \qquad\text{(chiều dương tính — không có false positive)}
> \]
>
> \[
> I(Q)=\mathsf{FALSE}\;\Longrightarrow\;\neg\operatorname{Reach}_A(s,t,S)
> \qquad\text{(chiều âm tính — âm tính sound)}
> \]

> **Vì sao MỘT biến tối thiểu đủ cho CẢ HAI chiều.** Hai vế sau là **đẳng ẩu**:
>
> - \((\Rightarrow)\) Nếu \(\exists\,p\in\mathcal{F}[s]\) với \(p\subseteq S\), thì \(p\) chứa một
>   phần tử **tối thiểu** \(x\) của \(\mathcal{F}[s]\) với \(x\subseteq p\subseteq S\), và
>   \(x\in\operatorname{amin}(\mathcal{F}[s])=S[s]\).
> - \((\Leftarrow)\) Nếu \(x\in S[s]\) và \(x\subseteq S\), thì \(x\in\mathcal{F}[s]\), tức
>   \(x=\Lambda(\pi)\) cho một đường đi \(\pi\) nào đó, và \(\Lambda(\pi)\subseteq S\).
>
> Vậy **một** antichain tối thiểu với **một** phép kiểm tra bao hàm ngược là **chính xác tuyệt đối**
> cho Model A — ở cả hai chiều.

> **Quy ước đường đi không rỗng (bắt buộc).** \(\mathcal{F}[v]\) chỉ gồm tập nhãn của các đường đi
> **có ít nhất một cạnh**. Lý do: đường đi rỗng có \(\Lambda(\pi)=\emptyset\), và
> \(\emptyset\subseteq S\) cho **mọi** \(S\) — nếu tính đường đi rỗng thì **không tồn tại** truy vấn
> âm nào, và âm tính sound trở nên **vô nghĩa**. Kiểm chứng máy: ở chế độ bao gồm đường đi rỗng,
> số trường hợp âm là **0/6 000**.

> **Chi phí.** Phép kiểm tra là \(O(|S[s]|)\) — không phải \(O(1)\). Đây là cái giá của việc dùng
> antichain rút gọn thay vì tập upward-closed (tra cứu \(O(1)\) nhưng không rút gọn,
> \(|S^{\uparrow}[v]|\le 2^\sigma\)).

| Mục | Nội dung |
|---|---|
| **Cách kiểm chứng** | (a) Chứng minh bằng quy nạp theo thứ tự tôpô; (b) **Differential test với oracle** trên đồ thị ngẫu nhiên; (c) Kiểm tra bao hàm trực tiếp: với mọi đường đi \(\pi\) mà oracle tìm được, kiểm tra \(\Lambda(\pi)\subseteq S[v]\) cho **mọi** \(v\) trên đường đi; (d) **kiểm tra âm tính**: với mọi tập nhãn được phép \(S\) mà oracle trả FALSE, kiểm tra \(\nexists\,x\in S[v]\) với \(x\subseteq S\) |
| **Phép thử bác bỏ** | Tồn tại một đồ thị \(G\), một lịch sử chèn U1, một đường đi \(\pi\) và một tập \(S\) sao cho oracle trả TRUE nhưng \(\nexists\,x\in S[v]\) với \(x\subseteq S\) (lỗi **F-02**), **hoặc** oracle trả FALSE nhưng \(\exists\,x\in S[v]\) với \(x\subseteq S\) (vi phạm âm tính sound) |
| **Kết quả kiểm chứng máy** | `_tools/audit/phase51_verify_v2.py`, oracle đầy đủ trên DAG ngẫu nhiên, đường đi không rỗng, 6 000 mẫu: dương tính **0 / 3 412 sai**; âm tính **0 / 2 224 sai**. Join trên antichain tối thiểu qua U1: vi phạm âm tính sound **0 / 20 000** |
| **Phụ thuộc** | Bổ đề P2 (join giữ tính đúng đắn hai chiều trên antichain tối thiểu), P4 (bất biến theo U1), P1, P3, P8 — xem `07_KHUNG_DINH_LY_VA_BO_DE.md` |

> **Ghi chú quan trọng:** H1-a là **không** phát minh nguyên lý siêu xấp xỉ — đó là abstract
> interpretation tiêu chuẩn. Đóng góp của đề tài (nếu có) là ở **tổ hợp** các thành phần, không
> ở riêng kỹ thuật antichain. Xem `10_KIEM_TOAN_TINH_MOI.md`.

"""
    t = splice(t, start, end, new_block, "patch_05/H1-a")

    # (c) Bang "cach chung minh" cho T1 -- sua dong H1-a
    t = replace_once(
        t,
        "| **H1-a** | T1 | P1, P2, P3, P4, P8 | Bao hàm \\(\\Lambda(\\pi)\\subseteq S[v]\\) trên mọi đường đi oracle tìm được | T-E (bảng kiểm tra bao hàm) |",
        "| **H1-a** | T1 | P1, P2, P3, P4, P8 | Bao hàm \\(\\Lambda(\\pi)\\subseteq S[v]\\) trên mọi đường đi oracle tìm được **và** không có false negative trên phép bao hàm ngược | T-E (bảng kiểm tra bao hàm) + T-N (bảng kiểm tra âm tính) |",
        "patch_05/bang-T1",
    )

    write_file(path, t, nl)


# ----------------------------------------------------------------------------
# 3) 09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md -- mo ta cau truc mot bien
# ----------------------------------------------------------------------------
def patch_09():
    path = os.path.join(BASE, "09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md")
    raw = read_raw(path)
    nl = detect_newline(raw)
    t = decode(raw)

    if "Đính chính Phase 51 (vòng 3)" in t:
        print("SKIP 09_ (da sua vong 3)")
        return

    t = replace_once(
        t,
        "> **Đính chính Phase 51.** Hướng A vốn chỉ nêu **một** antichain cho mỗi nguồn. Theo `07_...` D-4a/D-4b\n"
        "> và `03_...` §1.5, cần lưu **hai** antichain: \\(S^{+}\\) (phần tử **tối đa** — dùng để trả `TRUE`)\n"
        "> và \\(S^{-}\\) (phần tử **tối thiểu** — dùng để chứng nhận `FALSE`). Nếu chỉ lưu một, hướng A\n"
        "> **không** đạt được âm tính sound, và chi phí bộ nhớ ước lượng phải nhân đôi cho phần antichain.",
        "> **Đính chính Phase 51 (vòng 3).** Hướng A vốn chỉ nêu **một** antichain cho mỗi nguồn. Theo\n"
        "> `07_...` D-4 và `03_...` §1.5, chỉ cần lưu **một** antichain **tối thiểu**\n"
        "> \\(S[v]=\\operatorname{amin}(\\mathcal{F}[v])\\), dùng cho **cả hai** chiều: trả `TRUE` khi\n"
        "> \\(\\exists\\,x\\in S[s]\\) với \\(x\\subseteq S\\), chứng nhận `FALSE` khi không có phần tử nào\n"
        "> \\(\\subseteq S\\). Vì vậy chi phí bộ nhớ **không** phải nhân đôi cho phần antichain.\n"
        "> (Tóm tắt **tối đa** thì **không** dùng được cho phép dương tính — xem `SEMANTIC_CONSISTENCY_AUDIT.md` §4.)",
        "patch_09/intro",
    )

    t = replace_once(
        t,
        "| Ngân sách bộ nhớ | **Khó** — \\(|S_{\\text{src}}| \\cdot n\\) nhân lên nhanh (×2 nếu lưu cả \\(S^{+}\\) và \\(S^{-}\\)) |",
        "| Ngân sách bộ nhớ | **Khó** — \\(|S_{\\text{src}}| \\cdot n\\) nhân lên nhanh (hệ số 1 — thiết kế **một** biến tối thiểu) |",
        "patch_09/bang-ngan-sach",
    )

    t = replace_once(
        t,
        "| Có thể đạt âm tính sound | **Có** — nhưng **chỉ** với biến tóm tắt **tối thiểu** \\(S^{-}\\), không phải tóm tắt tối đa |",
        "| Có thể đạt âm tính sound | **Có** — với biến tóm tắt **tối thiểu** \\(S[v]=\\operatorname{amin}(\\mathcal{F}[v])\\), **và** biến này cũng cho phép dương tính. Tóm tắt **tối đa** không cho cả hai |",
        "patch_09/bang-am-tinh",
    )

    # Cau truc chi muc: viet lai khoi "Moi dinh ... mang hai antichain"
    start = "Mỗi đỉnh \\(v\\) mang **hai** antichain: \\(S^{+}[v] \\subseteq 2^{\\mathcal{L}}\\) (phần tử **tối đa**)"
    end = "Mỗi đỉnh \\(v\\) mang **hai** antichain"
    # tim block theo hai moc them
    i = t.find("Mỗi đỉnh \\(v\\) mang **hai** antichain")
    if i < 0:
        raise RuntimeError("patch_09: khong tim thay cau truc chi muc")
    # xac dinh dong ket thuc cua doan mo ta cap nhat
    j = t.find("\n\n", t.find("Cập nhật:", i))
    if j < 0:
        raise RuntimeError("patch_09: khong tim thay END cau truc chi muc")
    new_block = (
        "Mỗi đỉnh \\(v\\) mang **một** antichain **tối thiểu** "
        "\\(S[v]=\\operatorname{amin}(\\mathcal{F}[v]) \\subseteq 2^{\\mathcal{L}}\\).\n"
        "Phép kiểm tra là **bao hàm ngược** \\(\\exists\\,x\\in S[s]\\) với \\(x\\subseteq S\\):\n"
        "đúng → trả `TRUE`; không có phần tử nào \\(\\subseteq S\\) → trả `FALSE` (âm tính sound).\n"
        "Phép join là \\(\\sqcup\\) trên antichain tối thiểu."
    )
    t = t[:i] + new_block + t[j:]

    # SD-2' -- chuyen thanh cau hoi da dong
    t = replace_once(
        t,
        "| **SD-2′** | *(mới, Phase 51)* Có thể nén **đồng thời** hai biến \\(S^{+}\\) và \\(S^{-}\\) xuống một biểu diễn duy nhất mà vẫn giữ âm tính sound, mà không tăng bộ nhớ so với việc lưu hai biến riêng? | Hướng C | OPEN QUESTION — **có thể là một bổ đề thú vị** |",
        "| **SD-2′** | *(mới, Phase 51)* Có thể nén **đồng thời** hai biến \\(S^{+}\\) và \\(S^{-}\\) xuống một biểu diễn duy nhất mà vẫn giữ âm tính sound, mà không tăng bộ nhớ so với việc lưu hai biến riêng? | Hướng C | **ĐÃ TRẢ LỜI (Phase 51, vòng 3)** — **Có**, và còn mạnh hơn: **một** antichain tối thiểu là đủ cho **cả hai** chiều. Bổ đề tương đương: \\(\\exists\\,p\\in\\mathcal{F}[v],\\ p\\subseteq S \\iff \\exists\\,x\\in\\operatorname{amin}(\\mathcal{F}[v]),\\ x\\subseteq S\\). Xem `07_` D-4 |",
        "patch_09/SD-2",
    )

    write_file(path, t, nl)


# ----------------------------------------------------------------------------
# 4) 13_UNG_DUNG_AI_AGENT_SECURITY.md
# ----------------------------------------------------------------------------
def patch_13():
    path = os.path.join(BASE, "13_UNG_DUNG_AI_AGENT_SECURITY.md")
    raw = read_raw(path)
    nl = detect_newline(raw)
    t = decode(raw)

    t = replace_once(
        t,
        "> \\(S^{-}\\), không phải tóm tắt siêu xấp xỉ. Với Mô hình B/taint, ngược lại, chỉ cần **một** nhãn",
        "> \\(S[v]=\\operatorname{amin}(\\mathcal{F}[v])\\) (antichain **tối thiểu**), không phải tóm tắt siêu\n"
        "> xấp xỉ (tối đa). Với Mô hình B/taint, ngược lại, chỉ cần **một** nhãn",
        "patch_13/S-",
    )

    write_file(path, t, nl)


# ----------------------------------------------------------------------------
# 5) 17_RUI_RO_VA_GO_NO_GO.md -- K4b, R-N-08 (bi lap), them R-N-10
# ----------------------------------------------------------------------------
def patch_17():
    path = os.path.join(BASE, "17_RUI_RO_VA_GO_NO_GO.md")
    raw = read_raw(path)
    nl = detect_newline(raw)
    t = decode(raw)

    t = replace_once(
        t,
        "| **K4b** | *(mới, Phase 51)* | Kích thước **cả hai** biến tóm tắt \\(S^{+}\\), \\(S^{-}\\) đều siêu bậc hai nhất quán — **hoặc** biến upward-closed vượt ngân sách | Nhánh **D-C**; hoặc chuyển sang thiết kế **một biến upward-closed** | Tuần 17 (02/04/2027) |",
        "| **K4b** | *(mới, Phase 51)* | Kích thước biến tóm tắt **tối thiểu** \\(S[v]=\\operatorname{amin}(\\mathcal{F}[v])\\) siêu bậc hai nhất quán — **hoặc** biến upward-closed vượt ngân sách | Nhánh **D-C**; hoặc chuyển sang thiết kế **một biến upward-closed** | Tuần 17 (02/04/2027) |",
        "patch_17/K4b",
    )

    # R-N-08 bi lap 2 lan -> xoa 1 ban, sua phan con lai
    r08_old = "| **R-N-08** | *(mới, Phase 51)* **Dùng nhầm biến tóm tắt** — lập luận âm tính sound trên tóm tắt siêu xấp xỉ (tối đa) thay vì tóm tắt tối thiểu | **Cao** — đã xảy ra trong bản nháp, có thể tái diễn khi tác giả viết chứng minh | (a) Mọi định nghĩa trong `07_` ghi rõ **chiều** (+/−); (b) Bổ đề được tách thành P2⁺/P2⁻, P4⁺/P4⁻; (c) **Differential test bắt buộc** kiểm tra âm tính trên \\(S^{-}\\) | Harness báo FNR > 0 trên ≥1% truy vấn âm | Tác giả |"
    if t.count(r08_old) != 2:
        raise RuntimeError("patch_17: so ban R-N-08 = %d (mong doi 2)" % t.count(r08_old))
    r08_new = "| **R-N-08** | *(mới, Phase 51)* **Dùng nhầm biến tóm tắt** — lập luận âm tính sound trên tóm tắt siêu xấp xỉ (tối đa) thay vì tóm tắt tối thiểu | **Cao** — đã xảy ra trong bản nháp, có thể tái diễn khi tác giả viết chứng minh | (a) Mọi định nghĩa trong `07_` ghi rõ **chiều** (tối thiểu cho Model A); (b) **Differential test bắt buộc** kiểm tra âm tính trên \\(S[v]=\\operatorname{amin}(\\mathcal{F}[v])\\) | Harness báo FNR > 0 trên ≥1% truy vấn âm | Tác giả |"
    # xoa ban trung, giu ban cuoi
    i = t.find(r08_old)
    j = t.find(r08_old, i + 1)
    t = t[:j] + r08_new + t[j + len(r08_old):]

    write_file(path, t, nl)


# ----------------------------------------------------------------------------
# 6) 01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md
# ----------------------------------------------------------------------------
def patch_01():
    path = os.path.join(BASE, "01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md")
    raw = read_raw(path)
    nl = detect_newline(raw)
    t = decode(raw)

    t = replace_once(
        t,
        "> sound được chứng minh trên **biến tóm tắt tối thiểu** \\(S^{-}\\), chứ không phải trên tóm tắt",
        "> sound được chứng minh trên **biến tóm tắt tối thiểu** \\(S[v]=\\operatorname{amin}(\\mathcal{F}[v])\\)\n"
        "> (biến **duy nhất**, dùng cho **cả hai** chiều), chứ không phải trên tóm tắt",
        "patch_01/S-",
    )

    write_file(path, t, nl)


# ----------------------------------------------------------------------------
# 7) FINAL_Q1_RESEARCH_BLUEPRINT_VI.md
# ----------------------------------------------------------------------------
def patch_final():
    path = os.path.join(BASE, "FINAL_Q1_RESEARCH_BLUEPRINT_VI.md")
    raw = read_raw(path)
    nl = detect_newline(raw)
    t = decode(raw)

    t = replace_once(
        t,
        "> 20 000 bộ ngẫu nhiên cho thấy chúng trả lời **khác nhau** ở 12 438 trường hợp. Model B yêu cầu",
        "> 20 000 bộ ngẫu nhiên cho thấy chúng trả lời **khác nhau** ở 12 397 trường hợp. Model B yêu cầu",
        "patch_final/12397",
    )

    t = replace_once(
        t,
        "> được chứng minh trên **biến tóm tắt tối thiểu** \\(S^{-}[v] = \\operatorname{amin}(\\mathcal{F}[v])\\),\n"
        "> **không** phải trên tóm tắt siêu xấp xỉ \\(S^{+}[v] = \\operatorname{amax}(\\mathcal{F}[v])\\).",
        "> được chứng minh trên **biến tóm tắt tối thiểu** \\(S[v] = \\operatorname{amin}(\\mathcal{F}[v])\\) —\n"
        "> **một biến duy nhất**, dùng cho **cả hai** chiều — chứ **không** phải trên tóm tắt siêu xấp xỉ\n"
        "> \\(S^{+}[v] = \\operatorname{amax}(\\mathcal{F}[v])\\).",
        "patch_final/S-min",
    )

    t = replace_once(
        t,
        "> của T1 **phụ thuộc** vào việc chứng minh được chuỗi P2⁻/P4⁻ trên \\(S^{-}\\).",
        "> của T1 **phụ thuộc** vào việc chứng minh được chuỗi P2/P4 trên \\(S[v]=\\operatorname{amin}(\\mathcal{F}[v])\\).",
        "patch_final/P2-P4",
    )

    write_file(path, t, nl)


# ----------------------------------------------------------------------------
# 8) README.md
# ----------------------------------------------------------------------------
def patch_readme():
    path = os.path.join(BASE, "README.md")
    raw = read_raw(path)
    nl = detect_newline(raw)
    t = decode(raw)

    t = replace_once(
        t,
        "12 438/20 000 mẫu trả lời khác nhau",
        "12 397/20 000 mẫu trả lời khác nhau",
        "patch_readme/12397",
    )

    write_file(path, t, nl)


def main():
    # Idempotent: bo qua file da duoc sua o vong truoc.
    patch_04()
    patch_05()
    patch_09()
    patch_13()
    patch_17()
    patch_01()
    patch_final()
    patch_readme()
    print("OK: da sua %d file" % len(LOG))
    for f in LOG:
        print("  - %s" % f)


if __name__ == "__main__":
    main()
