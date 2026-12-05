# -*- coding: utf-8 -*-
"""Phase 51 -- vong 7: sua 3 loi bang Markdown con lai."""
import io
import os

BASE = os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..", "..", "15_Q1_RESEARCH_BLUEPRINT_VI",
))
LOG = []


def load(fn):
    p = os.path.join(BASE, fn)
    with io.open(p, "rb") as f:
        raw = f.read()
    nl = b"\r\n" if b"\r\n" in raw else b"\n"
    for enc in ("utf-8-sig", "utf-8"):
        try:
            t = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        raise RuntimeError("Khong decode duoc")
    return p, nl, t.replace("\r\n", "\n").replace("\r", "\n")


def save(p, t, nl):
    nl_s = nl.decode("ascii") if isinstance(nl, bytes) else nl
    with io.open(p, "wb") as f:
        f.write(t.replace("\r\n", "\n").replace("\n", nl_s).encode("utf-8"))
    LOG.append(os.path.basename(p))


def rep(t, old, new, label, expect=1):
    old = old.replace("\r\n", "\n")
    new = new.replace("\r\n", "\n")
    n = t.count(old)
    if n != expect:
        raise RuntimeError("%s: thay do = %d, mong doi = %d" % (label, n, expect))
    return t.replace(old, new)


def fix_12():
    p, nl, t = load("12_PHUONG_PHAP_THUC_NGHIEM.md")
    # Header 16 cot -> separator 17 dau '|'
    t = rep(
        t,
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
        "12/sep",
    )
    save(p, t, nl)


def fix_17():
    p, nl, t = load("17_RUI_RO_VA_GO_NO_GO.md")

    # R-N-08: them cot "Tac dong" (giua XS va Giam thieu)
    t = rep(
        t,
        "| **R-N-08** | *(mới, Phase 51)* **Dùng nhầm biến tóm tắt** — lập luận âm tính sound "
        "trên tóm tắt siêu xấp xỉ (tối đa) thay vì tóm tắt tối thiểu | **Cao** — đã xảy ra trong bản nháp, "
        "có thể tái diễn khi tác giả viết chứng minh | (a) Mọi định nghĩa trong `07_` ghi rõ "
        "**chiều tối thiểu** cho Model A;",
        "| **R-N-08** | *(mới, Phase 51)* **Dùng nhầm biến tóm tắt** — lập luận âm tính sound "
        "trên tóm tắt siêu xấp xỉ (tối đa) thay vì tóm tắt tối thiểu | **Cao** | "
        "Chứng minh T1 viết trên tóm tắt tối đa **sẽ không thành lập** — lỗi âm thầm, "
        "chỉ lộ ra khi reviewer kiểm tra chứng minh | (a) Mọi định nghĩa trong `07_` ghi rõ "
        "**chiều tối thiểu** cho Model A;",
        "17/R-N-08",
    )

    # R-N-10: them cot "Tac dong"
    t = rep(
        t,
        "| **R-N-10** | *(mới, Phase 51, vòng 3)* **Quên quy ước đường đi không rỗng** — nếu "
        "\\(\\mathcal{F}[v]\\) chứa \\(\\emptyset\\) (từ đường đi rỗng), thì \\(\\emptyset\\subseteq S\\) "
        "cho mọi \\(S\\), nên **không tồn tại** truy vấn âm nào → âm tính sound trở nên **vô nghĩa** | "
        "**Trung bình** — lỗi âm thầm, không biểu hiện bằng FNR | (a) Chốt quy ước",
        "| **R-N-10** | *(mới, Phase 51, vòng 3)* **Quên quy ước đường đi không rỗng** — nếu "
        "\\(\\mathcal{F}[v]\\) chứa \\(\\emptyset\\) (từ đường đi rỗng), thì \\(\\emptyset\\subseteq S\\) "
        "cho mọi \\(S\\), nên **không tồn tại** truy vấn âm nào → âm tính sound trở nên **vô nghĩa** | "
        "**Trung bình** | Âm tính sound **không còn nghĩa lý** — mọi truy vấn âm trả TRUE, "
        "\\(\\mathrm{CR}^{-}\\) trở nên vô nghĩa mà **không** biểu hiện bằng FNR | (a) Chốt quy ước",
        "17/R-N-10",
    )

    save(p, t, nl)


def main():
    fix_12()
    fix_17()
    print("OK: %d file" % len(LOG))


if __name__ == "__main__":
    main()
