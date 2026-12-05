"""Compare the TOC link target against the true slug of the '# Nguồn tham khảo'
heading, byte by byte, to find the discrepancy.

Read-only.
"""
import os
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE = "14_RESEARCH_STARTER_KIT_VI"
FILES = [
    "01_TONG_QUAN_DE_TAI.md",
    "02_BO_KHUNG_NGHIEN_CRU.md",
    "03_KHOANG_TRONG_VA_TINH_MOI.md",
    "04_TONG_QUAN_TAI_LIEU.md",
    "15_DANH_MUC_BAI_BAO_QUAN_TRONG.md",
]


def slug(t):
    o = []
    for c in t.strip().lower():
        if c in " -":
            o.append("-")
        elif unicodedata.category(c)[0] in ("L", "N", "M") or c == "_":
            o.append(c)
    return "".join(o)


for fn in FILES:
    p = os.path.join(BASE, fn)
    text = open(p, encoding="utf-8").read()
    target = re.search(r"\[Nguồn tham khảo\]\(#([^)]+)\)", text).group(1)
    heading = None
    for ln in text.split("\n"):
        if ln.strip() == "# Nguồn tham khảo":
            heading = "Nguồn tham khảo"
            break
    s = slug(heading)
    print("==", fn)
    print("   link target : %r" % target)
    print("   true slug   : %r" % s)
    print("   equal       : %s" % (target == s))
    if target != s:
        print("   codepoints link : %s" % [hex(ord(c)) for c in target])
        print("   codepoints slug : %s" % [hex(ord(c)) for c in s])
