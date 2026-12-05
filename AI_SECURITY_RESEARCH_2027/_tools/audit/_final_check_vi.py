"""Final content integrity check for the six VI starter-kit documents."""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

B = "14_RESEARCH_STARTER_KIT_VI"
F = [
    "01_TONG_QUAN_DE_TAI.md",
    "02_BO_KHUNG_NGHIEN_CRU.md",
    "03_KHOANG_TRONG_VA_TINH_MOI.md",
    "04_TONG_QUAN_TAI_LIEU.md",
    "15_DANH_MUC_BAI_BAO_QUAN_TRONG.md",
    "22_DANH_MUC_TAI_LIEU_THAM_KHAO.md",
]

print("%-42s %8s %7s %5s %5s %6s %7s %6s" % (
    "file", "bytes", "lines", "toc", "src", "DOIs", "tblrows", "refs"))
print("-" * 96)
for fn in F:
    p = os.path.join(B, fn)
    raw = open(p, "rb").read()
    t = raw.decode("utf-8")
    toc = "yes" if "Mục lục" in t else "NO"
    src = "yes" if "Nguồn tham khảo" in t else "NO"
    dois = len(set(re.findall(r"10\.\d{4,5}/[^\s`)\|,;\"]+", t)))
    tblrows = sum(1 for ln in t.split("\n") if ln.strip().startswith("|"))
    refs = len(re.findall(r"\*\*\[\d+\]\*\*", t))
    print("%-42s %8d %7d %5s %5s %6d %7d %6d" % (
        fn, len(raw), t.count("\n") + 1, toc, src, dois, tblrows, refs))
