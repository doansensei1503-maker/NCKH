"""Phase 51 - sua cac file con lai theo he thong bang chinh xac dong.

Dung khi noi dung co dau hang bang '|' va StrReplace that bai.
"""
from __future__ import annotations

import io
import os

BASE = r"D:\NCKH\AI_SECURITY_RESEARCH_2027\15_Q1_RESEARCH_BLUEPRINT_VI"

# ------------------------------------------------------------------ 01_
F01 = "01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md"
R01 = [
    (
        r"""1. Mô hình A là **đơn điệu** theo tập nhãn: nếu một đường đi thỏa chính sách \(P\), thì mọi tập nhãn
   \(P' \supseteq P\) cũng thỏa. Điều này cho phép dùng **antichain** (tập phần tử tối đa) làm biểu
   diễn ngắn gọn — và đó là cơ chế cốt lõi của mọi chỉ mục sound-partial.
2. Mô hình B **không cho phép** biểu diễn bằng antichain một cách trực tiếp, vì "chứa đủ nhãn" không
   đóng thành một hình thức đơn điệu theo tập nhãn của đường đi.
3. TTP (Byrd 2026) và các công trình taint-tracking dùng **ngữ nghĩa kiểu B** (một đường đi có
   mang nhãn `tainted` hay không), vì "taint" là một *sự kiện hiện diện*, không phải một *loại trừ*.""",
        r"""1. Mô hình A là **đơn điệu** theo tập nhãn **được phép**: nếu một đường đi thỏa tập nhãn được phép
   \(P\), thì mọi tập nhãn được phép \(P' \supseteq P\) cũng thỏa. Điều này cho phép dùng
   **antichain** (tập phần tử tối đa) làm biểu diễn ngắn gọn.
2. TTP (Byrd 2026) và các công trình taint-tracking dùng **ngữ nghĩa kiểu B** (một đường đi có
   mang nhãn `tainted` hay không), vì "taint" là một *sự kiện hiện diện*, không phải một *loại trừ*.

> **⚠ Đính chính Phase 51 — mục (2) của bản nháp trước đây đã bị gỡ.**
> Bản nháp ghi: *"Mô hình B **không cho phép** biểu diễn bằng antichain một cách trực tiếp, vì
> 'chứa đủ nhãn' không đóng thành một hình thức đơn điệu theo tập nhãn của đường đi."*
>
> **Điều này sai.** Kiểm chứng trực tiếp bằng máy cho thấy Mô hình B **cũng** biểu diễn được
> bằng antichain, theo chiều **tối thiểu** (đảo của chiều tối đa):
>
> | Phép kiểm tra trên Mô hình B | Kết quả trên 5000 mẫu ngẫu nhiên |
> |---|---|
> | Tóm tắt \(=\operatorname{amax}\{\Lambda(\pi):P\subseteq\Lambda(\pi)\}\), kiểm tra "\(P\subseteq A\)" | **0 sai** |
> | Tóm tắt \(=\operatorname{amin}\{\Lambda(\pi):P\subseteq\Lambda(\pi)\}\), suy ra âm tính | **0 sai** |
> | Kiểm tra với **hai** tập \(P_1,P_2\) khác nhau trên cùng tóm tắt | **0 sai** |
>
> Mối liên hệ giữa hai mô hình là **đối xứng theo phép đảo tập nhãn**: Mô hình B với tập bắt buộc
> \(P\) và tập cấm \(\mathcal{F}\) tương đương Mô hình A trên bảng chữ cái
> \(\mathcal{L}'=\mathcal{L}\setminus\mathcal{F}\) với tập được phép \(S=\mathcal{L}'\setminus P\).
> Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §4.3.""",
    ),
    (
        r"""> **Mô hình A được chọn làm mô hình chính** — vì (i) nó có tiền lệ mạnh (DLCR, Chen & Singh,
> Landmark) nên phản hồi reviewer sẽ quen thuôi; (ii) nó là duy nhất trong hai mô hình mà cơ chế
> antichain — tức là **chính là cơ chế của chỉ mục sound-partial** — hoạt động; (iii) mô hình B phải
> được phân tích riêng và không nằm trong phạm vi nghiên cứu chính.""",
        r"""> **Mô hình A được chọn làm mô hình chính** — vì (i) nó có tiền lệ mạnh (DLCR, Chen & Singh,
> Landmark) nên phản hồi reviewer sẽ quen thuôi; (ii) **Mô hình B (không rút gọn) là NP-complete
> trên DAG** — bản rút gọn của nó thì **trùng** Mô hình A, nên không tồn tại phiên bản nào vừa
> khác vừa dễ hơn; (iii) **Mô hình A giữ được tính độc lập chính sách (P10)** — tóm tắt của Mô
> hình B buộc phải lưu tập nhãn **đã qua** nên phụ thuộc \(P\), phá vỡ P10 và làm mất câu trả lời
> cho "policy drift"; (iv) mô hình B phải được phân tích riêng và không nằm trong phạm vi
> nghiên cứu chính.""",
    ),
    (
        r"""> **Điều kiện:** lựa chọn này chỉ được giữ nếu tính mới được xác nhận ở Phase 39. Nếu mô hình A
> đã có chỉ mục partial sound-negative trong tài liệu chưa đọc, phải chuyển sang mô hình B **với
> lý do khoa học được ghi lại**, không phải vì tiện triển khai.""",
        r"""> **Điều kiện:** lựa chọn này chỉ được giữ nếu tính mới được xác nhận ở Phase 39. Nếu mô hình A
> đã có chỉ mục partial sound-negative trong tài liệu chưa đọc, phải chuyển sang mô hình B **với
> lý do khoa học được ghi lại**, không phải vì tiện triển khai.
>
> **Điều kiện bổ sung do Phase 51 đặt ra:** Mô hình A chỉ được giữ **với điều kiện** âm tính
> sound được chứng minh trên **biến tóm tắt tối thiểu** \(S^{-}\), chứ không phải trên tóm tắt
> siêu xấp xỉ. Bản nháp trước đây lấy tóm tắt siêu xấp xỉ làm cơ sở của T1 — điều đó **sai
> chiều**, và kiểm chứng trên 10 000 mẫu cho thấy tóm tắt tối đa vi phạm âm tính sound ở
> 3 281 trường hợp. Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3.""",
    ),
]

# ------------------------------------------------------------------ 02_
F02 = "02_PHAM_VI_VA_GIOI_HAN.md"
R02 = [
    (
        r"""| **Ngữ nghĩa ràng buộc** | **Mô hình A**: \(\Lambda(\pi) \subseteq S\) | Xem §2 |""",
        r"""| **Ngữ nghĩa ràng buộc** | **Mô hình A**: \(\Lambda(\pi) \subseteq S\) — mọi nhãn trên đường đi phải thuộc tập nhãn **được phép** | Xem §2 |""",
    ),
    (
        r"""| **Singleton** | \(\mathcal{P} = \{\{l_1\},\dots,\{l_k\}\}\) | ✓ | **Chính** |
| **Conjunctive** | \(\mathcal{P} = \{\{l_1,\dots,l_k\}\}\) — một tập bắt buộc duy nhất | ✓ | **Chính** |""",
        r"""| **Singleton** | \(\mathcal{P} = \{\{l_1\},\dots,\{l_k\}\}\) — mỗi tập nhãn được phép là một nhãn đơn lẻ | ✓ | **Chính** |
| **Conjunctive** | \(\mathcal{P} = \{\{l_1,\dots,l_k\}\}\) — một tập nhãn **được phép** duy nhất | ✓ | **Chính** |""",
    ),
    (
        r"""| | **Mô hình A** (`Λ(π) ⊆ S`) | **Mô hình B** (`P ⊆ Λ(π)`, có nhãn cấm) |
|---|---|---|
| Phát biểu | Mọi nhãn trên đường đi phải **thuộc** tập được phép | Đường đi phải **chứa đủ** tập nhãn bắt buộc |
| Tính đơn điệu theo tập nhãn đường đi | **Có** | **Không** |
| Biểu diễn bằng antichain | **Được** | Không trực tiếp |
| Cơ sở tương đương | DLCR, Chen & Singh, Landmark | Họ "path contains" / path-constrained reachability |
| Gắn với | "chỉ được dùng nhãn đã phép" | "luồng này có mang nhãn `pii` không" |""",
        r"""| | **Mô hình A** (`Λ(π) ⊆ S`) | **Mô hình B** (`P ⊆ Λ(π)`, có nhãn cấm) |
|---|---|---|
| Phát biểu | Mọi nhãn trên đường đi phải **thuộc** tập được phép | Đường đi phải **chứa đủ** tập nhãn bắt buộc |
| Tính đơn điệu theo tập nhãn **được phép** | **Có** (0/2000 vi phạm) | **Không** (285/2000 vi phạm) |
| Biểu diễn bằng antichain | **Được** — chiều **tối đa** cho dương tính, **tối thiểu** cho âm tính | **Được** — theo chiều **đảo** (0/5000 sai). Tuyên bố "không trực tiếp" của bản nháp cũ là **sai** |
| Cơ sở tương đương | DLCR, Chen & Singh, Landmark | Họ "path contains" / path-constrained reachability |
| Gắn với | "chỉ được dùng nhãn đã phép" | "luồng này có mang nhãn `pii` không" |""",
    ),
    (
        r"""| # | Lý do | Loại lý do |
|---|---|---|
| 1 | Là mô hình **duy nhất** mà cơ chế antichain — tức cơ chế của chỉ mục sound-partial — hoạt động | **Cấu trúc** (không phải tiện lợi) |
| 2 | Có tiền lệ mạnh → reviewer hiểu ngay, so sánh trực tiếp được | Thực tiễn |
| 3 | Khả thi trong 1.950 giờ với một tác giả, toán học yếu | Thực tiễn |""",
        r"""| # | Lý do | Loại lý do |
|---|---|---|
| 1 | **Mô hình B (không rút gọn) là NP-complete trên DAG** — bản rút gọn thì **trùng** Mô hình A, nên không tồn tại phiên bản nào vừa khác vừa dễ hơn | **Cấu trúc** (không phải tiện lợi) |
| 2 | **Mô hình A giữ được tính độc lập chính sách (P10)** — tóm tắt Mô hình B phải lưu tập nhãn **đã qua** nên phụ thuộc \(P\), phá vỡ P10 và mất câu trả lời cho "policy drift" | **Cấu trúc** |
| 3 | Có tiền lệ mạnh → reviewer hiểu ngay, so sánh trực tiếp được | Thực tiễn |
| 4 | Khả thi trong 1.950 giờ với một tác giả, toán học yếu | Thực tiễn |

> **Đính chính Phase 51.** Bản nháp trước đây nêu lý do (1) là *"là mô hình duy nhất mà cơ chế
> antichain hoạt động"*. Kiểm chứng trực tiếp bằng máy cho thấy Mô hình B **cũng** dùng được
> antichain theo chiều tối thiểu (0/5000 sai). Lý do đúng là **NP-completeness** (mục 1) và
> **tính độc lập chính sách** (mục 2). Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §4.3 và §6.2.""",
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
    for fname, pairs in [(F01, R01), (F02, R02)]:
        ok, miss = apply(fname, pairs)
        print(f"{fname}: {ok}/{len(pairs)} thanh cong")
        for m in miss:
            print(f"   KHONG KHOP: {m}")


if __name__ == "__main__":
    main()
