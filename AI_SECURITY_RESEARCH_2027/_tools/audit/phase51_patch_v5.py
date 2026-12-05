# -*- coding: utf-8 -*-
"""Phase 51 -- vong 5: sua cac loi con lai phat hien boi phase51_final_scan.py."""
import io
import os
import sys

BASE = os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..", "..", "15_Q1_RESEARCH_BLUEPRINT_VI",
))

LOG = []


def read_raw(p):
    with io.open(p, "rb") as f:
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


def write_file(p, t, nl):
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


def load(fn):
    p = os.path.join(BASE, fn)
    raw = read_raw(p)
    nl = b"\r\n" if b"\r\n" in raw else b"\n"
    return p, raw, nl, decode(raw)


# ---------------------------------------------------------------------------
def fix_01():
    p, raw, nl, t = load("01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md")
    t = rep(t,
        "> chiều**, và kiểm chứng trên 10 000 mẫu cho thấy tóm tắt tối đa vi phạm âm tính sound ở\n"
        "> phép dương tính ở **1 809/3 412** trường hợp (53,02 %). Tóm tắt **tối thiểu** vi phạm **0** ở cả hai\n"
        "> chiều. Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3.",
        "> chiều**. Kiểm chứng trên DAG ngẫu nhiên (6 000 mẫu, đường đi không rỗng) cho thấy tóm tắt\n"
        "> **tối đa** vi phạm phép **dương tính** ở **1 809/3 412** trường hợp (53,02 %). Tóm tắt\n"
        "> **tối thiểu** vi phạm **0** ở cả hai chiều. Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3.",
        "01/grammar")
    write_file(p, t, nl)


# ---------------------------------------------------------------------------
def fix_03():
    p, raw, nl, t = load("03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md")
    t = rep(t,
        "> kiểm chứng trên 20 000 bộ ngẫu nhiên cho thấy chúng trả lời **khác nhau** ở 12 438 trường hợp.",
        "> kiểm chứng trên 20 000 bộ ngẫu nhiên cho thấy chúng trả lời **khác nhau** ở 12 397 trường hợp.",
        "03/12397")
    write_file(p, t, nl)


# ---------------------------------------------------------------------------
def fix_09():
    """09_ L136 -- so lieu 522/20 000: ghi ro day la vi pham bao ham (khong phai loi soundness)."""
    p, raw, nl, t = load("09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md")
    t = rep(t,
        "> Kiểm chứng: join trên tóm tắt tối thiểu vi phạm quan hệ bao hàm ở **522/20 000** mẫu, nhưng",
        "> Kiểm chứng: join trên tóm tắt tối thiểu vi phạm quan hệ bao hàm ở **522/20 000** mẫu\n"
        "> (vi phạm **bao hàm**, **không** phải vi phạm soundness), nhưng",
        "09/522")
    write_file(p, t, nl)


# ---------------------------------------------------------------------------
def fix_12():
    """12_ L389-390 -- bang lech so cot."""
    p, raw, nl, t = load("12_PHUONG_PHAP_THUC_NGHIEM.md")
    lines = t.split("\n")
    for i in range(385, 392):
        if i < len(lines):
            print("12_ L%d: %r" % (i + 1, lines[i][:220]))
    write_file(p, t, nl)


# ---------------------------------------------------------------------------
def fix_17():
    """17_ -- kiem tra cac bang lech so cot."""
    p, raw, nl, t = load("17_RUI_RO_VA_GO_NO_GO.md")
    lines = t.split("\n")
    for i in [45, 46, 47, 48, 64, 65, 66, 67, 69, 70, 71, 72, 73]:
        print("17_ L%d: %r" % (i + 1, lines[i][:240]))
    write_file(p, t, nl)


def main():
    fix_01()
    fix_03()
    fix_09()
    print("--- 12_ ---")
    fix_12()
    print("--- 17_ ---")
    fix_17()
    print("OK: %d file" % len(LOG))


if __name__ == "__main__":
    main()
