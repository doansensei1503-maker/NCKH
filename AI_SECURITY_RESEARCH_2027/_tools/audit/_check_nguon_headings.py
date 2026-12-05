"""Check whether the 'Nguồn tham khảo' section heading exists in each VI doc,
and how the TOC link is written.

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
    "22_DANH_MUC_TAI_LIEU_THAM_KHAO.md",
]

for fn in FILES:
    p = os.path.join(BASE, fn)
    text = open(p, encoding="utf-8").read()
    lines = text.split("\n")
    print("=" * 70)
    print(fn)
    for i, ln in enumerate(lines, 1):
        if re.match(r"^#{1,6}\s", ln) and ("Ngu" in ln or "ngu" in ln):
            print("  HEADING L%-5d %s" % (i, ln))
        if "](" in ln and "ngu" in ln.lower() and "#" in ln:
            print("  LINK    L%-5d %s" % (i, ln.strip()[:140]))
