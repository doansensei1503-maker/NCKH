# -*- coding: utf-8 -*-
"""
Phase 51 -- vong 6: sua cac bang Markdown bi lech so cot trong 17_ va 12_.

17_:
  - Bang kill criteria (K6..K9): header 7 cot, nhung K7/K8/K9 thieu cot "Ten".
    -> them gia tri "Ten" cho K7/K8/K9.
  - Bang rui ro: header 8 cot (co cot "#"), nhung body khong co cot "#".
    -> bo cot "#" khoi header + separator.
12_:
  - Bang mau §6.3: separator bi thieu 2 dau '|'.
"""
import io
import os
import sys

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


def fix_17():
    p, nl, t = load("17_RUI_RO_VA_GO_NO_GO.md")

    # --- 1) Bang kill criteria K6..K9: them cot "Ten" cho K7/K8/K9 ---
    t = rep(
        t,
        "| **K7** | **Không đo được \\(\\mathcal{F}(B)\\)** | Tồn tại đường biên nhưng **không ổn định**:",
        "| **K7** | **Đường biên không ổn định** | **Không đo được \\(\\mathcal{F}(B)\\)** | "
        "Tồn tại đường biên nhưng **không ổn định**:",
        "17/K7-ten",
    )
    t = rep(
        t,
        "| **K8** | **Âm tính giả không loại trừ được** |",
        "| **K8** | **Âm tính giả không loại trừ được** | **Âm tính giả không loại trừ được** |",
        "17/K8-ten",
    )
    t = rep(
        t,
        "| **K9** | **Chi phí tổng vượt chi phí thuần** |",
        "| **K9** | **Chi phí tổng vượt chi phí thuần** | **Chi phí tổng vượt chi phí thuần** |",
        "17/K9-ten",
    )

    # --- 2) Bang rui ro: bo cot "#" khoi header + separator ---
    t = rep(
        t,
        "| # | Mã | Rủi ro | XS | Tác động | Giảm thiểu | Tín hiệu cảnh báo sớm | Chủ sở hữu |\n"
        "|---|---|---|---|---|---|---|---|",
        "| Mã | Rủi ro | XS | Tác động | Giảm thiểu | Tín hiệu cảnh báo sớm | Chủ sở hữu |\n"
        "|---|---|---|---|---|---|---|",
        "17/risk-header",
    )

    save(p, t, nl)


def fix_12():
    p, nl, t = load("12_PHUONG_PHAP_THUC_NGHIEM.md")
    # separator phai co 17 dau '|' cho 16 cot
    old_sep = "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"
    new_sep = "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"
    t = rep(t, old_sep, new_sep, "12/sep")
    save(p, t, nl)


def main():
    fix_17()
    fix_12()
    print("OK: %d file" % len(LOG))
    for f in LOG:
        print("  - %s" % f)


if __name__ == "__main__":
    main()
