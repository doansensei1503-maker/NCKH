# -*- coding: utf-8 -*-
"""
Phase 51 -- vong 4: don dep cac tham chieu con lai cua thiet ke "hai bien tom tat"
(S+ / S-) va so lieu cua vong 1 (3 281 / 10 000), chuyen sang thiet ke
"MOT bien tom tat toi thieu" va so lieu kiem chung chinh (phase51_verify_v2.py).
"""
import io
import os
import sys

BASE = os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..", "..", "15_Q1_RESEARCH_BLUEPRINT_VI",
))

LOG = []


def read_raw(path):
    with io.open(path, "rb") as f:
        return f.read()


def decode(raw):
    for enc in ("utf-8-sig", "utf-8"):
        try:
            txt = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        raise RuntimeError("Khong decode duoc")
    return txt.replace("\r\n", "\n").replace("\r", "\n")


def write_file(path, text, nl):
    nl_s = nl.decode("ascii") if isinstance(nl, bytes) else nl
    out = text.replace("\r\n", "\n").replace("\n", nl_s)
    with io.open(path, "wb") as f:
        f.write(out.encode("utf-8"))
    LOG.append(os.path.basename(path))


def rep(text, old, new, label, expect=1):
    old = old.replace("\r\n", "\n")
    new = new.replace("\r\n", "\n")
    n = text.count(old)
    if n != expect:
        raise RuntimeError(
            "%s: thay do = %d, mong doi = %d" % (label, n, expect))
    return text.replace(old, new)


# ---------------------------------------------------------------------------
def patch_final():
    p = os.path.join(BASE, "FINAL_Q1_RESEARCH_BLUEPRINT_VI.md")
    raw = read_raw(p); nl = b"\r\n" if b"\r\n" in raw else b"\n"
    t = decode(raw)

    t = rep(t,
        "> vi phạm **3 281** trường hợp; tóm tắt tối thiểu vi phạm **0**. Toàn bộ T1–T4, P1–P17, E-1..E-11",
        "> vi phạm âm tính sound **0** lần — nhưng vi phạm phép dương tính **1 809/3 412 (53,02 %)**.\n"
        "> Tóm tắt **tối thiểu** \\(S[v]=\\operatorname{amin}(\\mathcal{F}[v])\\) — **một biến duy nhất** — vi phạm\n"
        "> **0** ở **cả hai** chiều. Toàn bộ T1–T4, P1–P17, E-1..E-12 đã được đồng bộ.",
        "final/3281")

    write_file(p, t, nl)


# ---------------------------------------------------------------------------
def patch_readme():
    p = os.path.join(BASE, "README.md")
    raw = read_raw(p); nl = b"\r\n" if b"\r\n" in raw else b"\n"
    t = decode(raw)

    t = rep(t,
        "| 2b | **Âm tính sound cần biến tóm tắt TỐI THIỂU** | Tóm tắt tối đa (siêu xấp xỉ) **không** suy ra được âm tính sound — vi phạm 3 281/10 000 mẫu. Tóm tắt tối thiểu: 0/10 000. Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3 |",
        "| 2b | **MỘT biến tóm tắt TỐI THIỂU đủ cho cả hai chiều** | Tóm tắt tối đa (siêu xấp xỉ) **không** suy ra được phép dương tính — sai 1 809/3 412 (53,02 %) mẫu. Tóm tắt tối thiểu \\(S[v]=\\operatorname{amin}(\\mathcal{F}[v])\\): **0 sai ở cả hai chiều** (dương 0/3 412, âm 0/2 224). Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3, §4 |",
        "readme/2b")

    write_file(p, t, nl)


# ---------------------------------------------------------------------------
def patch_01():
    p = os.path.join(BASE, "01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md")
    raw = read_raw(p); nl = b"\r\n" if b"\r\n" in raw else b"\n"
    t = decode(raw)

    t = rep(t,
        "> 3 281 trường hợp. Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3.",
        "> phép dương tính ở **1 809/3 412** trường hợp (53,02 %). Tóm tắt **tối thiểu** vi phạm **0** ở cả hai\n"
        "> chiều. Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3.",
        "01/3281")

    write_file(p, t, nl)


# ---------------------------------------------------------------------------
def patch_17():
    p = os.path.join(BASE, "17_RUI_RO_VA_GO_NO_GO.md")
    raw = read_raw(p); nl = b"\r\n" if b"\r\n" in raw else b"\n"
    t = decode(raw)

    t = rep(t,
        "| **R-N-08** | *(mới, Phase 51)* **Dùng nhầm biến tóm tắt** — lập luận âm tính sound trên tóm tắt siêu xấp xỉ (tối đa) thay vì tóm tắt tối thiểu | **Cao** — đã xảy ra trong bản nháp, có thể tái diễn khi tác giả viết chứng minh | (a) Mọi định nghĩa trong `07_` ghi rõ **chiều** (+/−); (b) Bổ đề được tách thành P2⁺/P2⁻, P4⁺/P4⁻; (c) **Differential test bắt buộc** kiểm tra âm tính trên \\(S^{-}\\) | Harness báo FNR > 0 trên ≥1% truy vấn âm | Tác giả |",
        "| **R-N-08** | *(mới, Phase 51)* **Dùng nhầm biến tóm tắt** — lập luận âm tính sound trên tóm tắt siêu xấp xỉ (tối đa) thay vì tóm tắt tối thiểu | **Cao** — đã xảy ra trong bản nháp, có thể tái diễn khi tác giả viết chứng minh | (a) Mọi định nghĩa trong `07_` ghi rõ **chiều tối thiểu** cho Model A; (b) Bổ đề P2/P4 phát biểu trên \\(S[v]=\\operatorname{amin}(\\mathcal{F}[v])\\); (c) **Differential test bắt buộc** kiểm tra **cả hai** chiều trên \\(S[v]\\) | Harness báo FNR > 0 trên ≥1% truy vấn âm, **hoặc** báo sai dương tính trên ≥1% truy vấn dương | Tác giả |",
        "17/R-N-08")

    # them R-N-10 ngay sau R-N-09
    anchor = "| **R-N-09** |"
    i = t.find(anchor)
    if i < 0:
        raise RuntimeError("17: khong tim thay R-N-09")
    j = t.find("\n", i)
    new_row = (
        "\n| **R-N-10** | *(mới, Phase 51, vòng 3)* **Quên quy ước đường đi không rỗng** — nếu "
        "\\(\\mathcal{F}[v]\\) chứa \\(\\emptyset\\) (từ đường đi rỗng), thì \\(\\emptyset\\subseteq S\\) "
        "cho mọi \\(S\\), nên **không tồn tại** truy vấn âm nào → âm tính sound trở nên **vô nghĩa** "
        "| **Trung bình** — lỗi âm thầm, không biểu hiện bằng FNR | (a) Chốt quy ước "
        "\\(\\mathcal{F}[v]\\) chỉ gồm đường đi **có ít nhất một cạnh** trong định nghĩa D-4; "
        "(b) Oracle và chỉ mục dùng **cùng** quy ước; (c) Kiểm tra oracle bằng cách đếm số truy vấn "
        "âm — phải **> 0** | Oracle báo 0 truy vấn âm trên mọi workload | Tác giả |"
    )
    t = t[:j] + new_row + t[j:]

    write_file(p, t, nl)


# ---------------------------------------------------------------------------
def patch_10():
    p = os.path.join(BASE, "10_KIEM_TOAN_TINH_MOI.md")
    raw = read_raw(p); nl = b"\r\n" if b"\r\n" in raw else b"\n"
    t = decode(raw)

    old = "> 10 000 mẫu cho thấy tóm tắt tối đa vi phạm âm tính sound **3 281** lần, còn tóm tắt tối thiểu"
    if t.count(old) != 2:
        raise RuntimeError("10: so ban = %d" % t.count(old))
    new = (
        "> Kiểm chứng trên DAG ngẫu nhiên (6 000 mẫu, đường đi không rỗng) cho thấy tóm tắt **tối đa**\n"
        "> vi phạm phép **dương tính** **1 809/3 412 (53,02 %)** lần (không dùng được cho phép dương tính),\n"
        "> còn tóm tắt **tối thiểu**"
    )
    t = t.replace(old, new)

    write_file(p, t, nl)


# ---------------------------------------------------------------------------
def patch_08():
    p = os.path.join(BASE, "08_MO_HINH_TOI_UU_HOA.md")
    raw = read_raw(p); nl = b"\r\n" if b"\r\n" in raw else b"\n"
    t = decode(raw)

    t = rep(t,
        "Kiểm chứng Phase 51: tóm tắt tối đa vi phạm âm tính sound ở **3 281/10 000** mẫu, tóm tắt tối thiểu ở **0/10 000** |",
        "Kiểm chứng Phase 51: tóm tắt tối đa vi phạm phép **dương tính** ở **1 809/3 412 (53,02 %)** mẫu; tóm tắt **tối thiểu** sai **0** ở **cả hai** chiều (dương 0/3 412, âm 0/2 224) |",
        "08/D-2")

    write_file(p, t, nl)


# ---------------------------------------------------------------------------
def patch_exec():
    p = os.path.join(BASE, "EXECUTION_STATUS_VI.md")
    raw = read_raw(p); nl = b"\r\n" if b"\r\n" in raw else b"\n"
    t = decode(raw)

    t = rep(t,
        "| **Q-12** | **Biến tóm tắt cho âm tính sound** | **Hai biến**: \\(S^{+}[v]=\\operatorname{amax}(\\mathcal{F}[v])\\) (dương) và \\(S^{-}[v]=\\operatorname{amin}(\\mathcal{F}[v])\\) (âm) | **Phase 51.** Tóm tắt siêu xấp xỉ (tối đa) **không** suy ra được âm tính sound — vi phạm 3 281/10 000 mẫu; tối thiểu: 0/10 000. Toàn bộ P1–P8, T1, E-1..E-11 đã tách theo chiều \\(+\\)/\\(-\\) |",
        "| **Q-12** | **Biến tóm tắt cho âm tính sound** | **Một biến duy nhất**: \\(S[v]=\\operatorname{amin}(\\mathcal{F}[v])\\) — antichain **tối thiểu**, dùng cho **cả hai** chiều | **Phase 51 (vòng 2–3).** Tóm tắt siêu xấp xỉ (tối đa) **không** suy ra được phép dương tính — sai **1 809/3 412 (53,02 %)** mẫu. Tóm tắt **tối thiểu**: **0 sai** ở cả hai chiều (dương 0/3 412, âm 0/2 224). Toàn bộ P1–P8, T1, E-1..E-12 đã được viết lại theo thiết kế **một** biến |",
        "exec/Q-12")

    t = rep(t,
        "| **Q-13** | **Chứng nhận âm tính dựa trên biến nào** | **Biến âm tính \\(S^{-}\\)** | **Phase 51.** T1 (và P2⁻, P4⁻) dựa trên \\(S^{-}\\), **không** phải \\(S^{+}\\). Nhánh dự phòng: biến **upward-closed** đơn nhất \\(S^{\\uparrow}\\) (đánh đổi bộ nhớ cấp số mờ) |",
        "| **Q-13** | **Chứng nhận âm tính dựa trên biến nào** | **Cùng một biến**: \\(S[v]=\\operatorname{amin}(\\mathcal{F}[v])\\) | **Phase 51 (vòng 3).** T1 (và P2, P4) dựa trên **một** biến tối thiểu, dùng cho **cả hai** chiều. Nhánh dự phòng: biến **upward-closed** đơn nhất \\(S^{\\uparrow}\\) (tra cứu \\(O(1)\\) nhưng đánh đổi bộ nhớ cấp số mờ) |",
        "exec/Q-13")

    t = rep(t,
        "| **F-04** | **Dùng nhầm biến tóm tắt** — lập luận âm tính sound trên \\(S^{+}\\) | **Cao** (đã xảy ra trong bản nháp) | `07_...` §1 (D-4a/b), §2; `03_...` §1.5; `05_...` H1-a |",
        "| **F-04** | **Dùng nhầm biến tóm tắt** — lập luận âm tính sound (hoặc dương tính) trên tóm tắt **tối đa** | **Cao** (đã xảy ra trong bản nháp) | `07_...` §1 (D-4), §2; `03_...` §1.5; `05_...` H1-a |",
        "exec/F-04")

    t = rep(t,
        "| **E-3** | D-3 (và P1–P8, T1, E-1..E-11) dùng ngữ nghĩa **Mô hình B**; tóm tắt **siêu xấp xỉ** bị lấy làm cơ sở của âm tính sound | `07_...` | Tách D-4a/D-4b/D-4c; tách P1⁺/P1⁻ … P8⁺/P8⁻; T1 dựa trên \\(S^{-}\\) |",
        "| **E-3** | D-3 (và P1–P8, T1, E-1..E-12) dùng ngữ nghĩa **Mô hình B**; tóm tắt **siêu xấp xỉ** bị lấy làm cơ sở của âm tính sound | `07_...` | **Đã sửa (vòng 3)**: D-4 là **một** biến tối thiểu; P1–P8 viết lại trên biến đó; T1 dựa trên \\(S[v]=\\operatorname{amin}(\\mathcal{F}[v])\\) |",
        "exec/E-3")

    write_file(p, t, nl)


# ---------------------------------------------------------------------------
def patch_07():
    """07_ -- sua hai dong con tro toi S- trong P5 va E-1..E-11."""
    p = os.path.join(BASE, "07_KHUNG_DINH_LY_VA_BO_DE.md")
    raw = read_raw(p); nl = b"\r\n" if b"\r\n" in raw else b"\n"
    t = decode(raw)

    t = rep(t,
        "> của Mô hình A, khớp với biến \\(S^{-}\\).",
        "> của Mô hình A, khớp với biến tóm tắt tối thiểu \\(S[v]=\\operatorname{amin}(\\mathcal{F}[v])\\).",
        "07/P5-Sminus")

    write_file(p, t, nl)


def main():
    patch_final()
    patch_readme()
    patch_01()
    patch_17()
    patch_10()
    patch_08()
    patch_exec()
    patch_07()
    print("OK: da sua %d file" % len(LOG))
    for f in LOG:
        print("  - %s" % f)


if __name__ == "__main__":
    main()
