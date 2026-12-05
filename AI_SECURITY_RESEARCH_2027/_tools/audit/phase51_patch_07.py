"""Phase 51 - sua cac dong bang bang trong 07_ bang thay the theo dong.

Dung khi StrReplace that bai vi dau dong bang co/khong co ky tu '|' de dau.
"""
from __future__ import annotations

import io
import sys

PATH = r"D:\NCKH\AI_SECURITY_RESEARCH_2027\15_Q1_RESEARCH_BLUEPRINT_VI\07_KHUNG_DINH_LY_VA_BO_DE.md"

REPLACEMENTS = [
    # (mau khop, dong thay the)
    (
        "| P1 | Đơn điệu của `contribute` | — | PROPOSED | Cao |",
        "| P1⁺ | Đơn điệu của `contribute` (tối đa) | — | PROPOSED | Trung bình |\n"
        "| **P1⁻** | **Đơn điệu của `contribute` (tối thiểu)** | — | PROPOSED | **Cao — T1 dựa vào** |",
    ),
    (
        "| **P2** | **Join bảo toàn siêu xấp xỉ** | — | PROPOSED | **Rất cao — quyết định T1** |",
        "| **P2⁺** | **Join bảo toàn siêu xấp xỉ (tối đa)** | — | PROPOSED | Cao |\n"
        "| **P2⁻** | **Join bảo toàn âm tính sound (tối thiểu)** | — | PROPOSED | **Rất cao — quyết định T1** |",
    ),
    (
        "| P3 | Join kết hợp & giao hoán | — | PROPOSED | Cao |",
        "| P3⁺ | Join kết hợp & giao hoán (tối đa) | — | PROPOSED | Trung bình |\n"
        "| P3⁻ | Join kết hợp & giao hoán (tối thiểu) | — | PROPOSED | Cao — không suy ra từ P3⁺ |",
    ),
    (
        "| P4 | Tương thích bất biến U1 | — | PROPOSED | Rất cao |",
        "| P4⁺ | Tương thích bất biến U1 (dương tính) | — | PROPOSED | Cao |\n"
        "| **P4⁻** | **Tương thích bất biến U1 (âm tính)** | — | PROPOSED | **Rất cao — T1 dựa vào** |",
    ),
    (
        "| P8 | `project` giữ siêu xấp xỉ | P2 | PROPOSED (chưa có) | Cao |",
        "| P8⁺ | `project` giữ siêu xấp xỉ | P2⁺ | PROPOSED (chưa có) | Trung bình |\n"
        "| **P8⁻** | **`project` giữ âm tính sound** | **P2⁻, P1⁻** | PROPOSED (chưa có) | **Rất cao — T1 dựa vào** |",
    ),
    (
        "| P9 | Giới hạn kích thước antichain (Sperner) | — | PROPOSED (gần như có sẵn) | Thấp — 1 giờ |",
        "| P9 | Giới hạn kích thước antichain (Sperner) | — | PROPOSED (gần như có sẵn) | Thấp — 1 giờ |\n"
        "| **P9⁺** | **Giới hạn biến upward-closed** (≤ 2^σ) | — | PROPOSED (chưa có) | Thấp — nhưng **ảnh hưởng κ** |",
    ),
    (
        "| **T1** | **Soundness** | P1–P8 | **PROPOSED** | **Tất cả** |",
        "| **T1** | **Soundness** | **P1⁻–P4⁻, P5–P8⁻** | **PROPOSED** | **Tất cả** |",
    ),
    (
        "> - Bổ đề P1–P5: **PROPOSED** — chưa có chứng minh.\n"
        "> - Bổ đề P6–P8: **PROPOSED** — chưa tồn tại, tác giả phải phát biện.",
        "> - Bổ đề P1⁺–P5: **PROPOSED** — chưa có chứng minh.\n"
        "> - Bổ đề P6–P8⁻: **PROPOSED** — chưa tồn tại, tác giả phải phát biện.\n"
        "> - Bổ đề P1⁻–P4⁻, P8⁻ (chuỗi **âm tính sound**): **PROPOSED** — chưa có chứng minh.\n"
        "> - **Kiểm chứng máy** (không phải chứng minh): phép join trên biến tối thiểu cho âm\n"
        ">   tính đúng **0/20 000** mẫu ngẫu nhiên; biến tối đa sai **3 281/10 000** mẫu.",
    ),
]


def main() -> None:
    with io.open(PATH, "r", encoding="utf-8") as fh:
        text = fh.read()

    ok = 0
    miss = []
    for old, new in REPLACEMENTS:
        if old in text:
            text = text.replace(old, new, 1)
            ok += 1
        else:
            miss.append(old[:70])

    with io.open(PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    print(f"Thay the thanh cong: {ok}/{len(REPLACEMENTS)}")
    for m in miss:
        print(f"  KHONG KHOP: {m}")


if __name__ == "__main__":
    main()
