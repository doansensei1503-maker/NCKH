"""Repair the broken intra-file anchors in the six VI documents.

GitHub's slug algorithm removes punctuation but each *space* becomes a hyphen.
The em dash / en dash are punctuation, so they vanish (leaving a double hyphen
where " -- " became " " + dropped dash + " " -> "--"). Our links were written
assuming the dash became a hyphen, so we correct them to the true slug.

Read-only with respect to content: only anchor targets are rewritten.
"""
import os
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE = "14_RESEARCH_STARTER_KIT_VI"

# (filename, old_fragment_in_link, new_fragment_in_link)
FIXES = [
    ("01_TONG_QUAN_DE_TAI.md",
     "(#12-ba-câu-hỏi-mà-monitor-thực-sự-phải-trả-lời)",
     "(#12-ba-câu-hỏi-mà-một-monitor-thực-sự-phải-trả-lời)"),
    ("01_TONG_QUAN_DE_TAI.md",
     "(#8-bảng-thuật-ngữ-việt--anh)",
     "(#8-bảng-thuật-ngữ-việtanh)"),
    ("02_BO_KHUNG_NGHIEN_CRU.md", "(#nguồn-tham-khảo)", "(#nguồn-tham-khảo)"),
    ("03_KHOANG_TRONG_VA_TINH_MOI.md", "(#nguồn-tham-khảo)", "(#nguồn-tham-khảo)"),
    ("04_TONG_QUAN_TAI_LIEU.md", "(#nguồn-tham-khảo)", "(#nguồn-tham-khảo)"),
    ("04_TONG_QUAN_TAI_LIEU.md",
     "(#v-3-doi-nik-của-chakraborty--najafi--satti-không-phân-giải)",
     "(#v-3-doi-nik-của-chakrabortynajafisatti-không-phân-giải)"),
    ("15_DANH_MUC_BAI_BAO_QUAN_TRONG.md", "(#nguồn-tham-khảo)", "(#nguồn-tham-khảo)"),
    ("22_DANH_MUC_TAI_LIEU_THAM_KHAO.md",
     "(#04-quy-ước-nhãn-hiệu-lực)",
     "(#04-quy-ước-nhãn-hiệu-lực-epistemic-labels)"),
    ("22_DANH_MUC_TAI_LIEU_THAM_KHAO.md",
     "(#v-3-doi-nik-của-chakraborty--najafi--satti-không-phân-giải)",
     "(#v-3-doi-nik-của-chakrabortynajafisatti-không-phân-giải)"),
]


def github_slug(text):
    t = text.strip().lower()
    out = []
    for ch in t:
        if ch in " -":
            out.append("-")
            continue
        if unicodedata.category(ch)[0] in ("L", "N", "M") or ch == "_":
            out.append(ch)
    return "".join(out)


for fn, old, new in FIXES:
    p = os.path.join(BASE, fn)
    text = open(p, encoding="utf-8").read()
    if old not in text:
        print("  SKIP (not found) %-42s %s" % (fn, old))
        continue
    if old == new:
        # no-op: the "Nguồn tham khảo" link is already correct
        print("  OK (no change needed) %-38s %s" % (fn, old))
        continue
    n = text.count(old)
    text = text.replace(old, new)
    with open(p, "wb") as fh:
        fh.write(text.encode("utf-8"))
    print("  FIXED %-44s %s -> %s  (%d)" % (fn, old[:44], new[:44], n))

print()
print("=== re-validate ===")
FILES = [
    "01_TONG_QUAN_DE_TAI.md",
    "02_BO_KHUNG_NGHIEN_CRU.md",
    "03_KHOANG_TRONG_VA_TINH_MOI.md",
    "04_TONG_QUAN_TAI_LIEU.md",
    "15_DANH_MUC_BAI_BAO_QUAN_TRONG.md",
    "22_DANH_MUC_TAI_LIEU_THAM_KHAO.md",
]
all_ok = True
for fn in FILES:
    p = os.path.join(BASE, fn)
    raw = open(p, "rb").read()
    text = raw.decode("utf-8")
    seen = {}
    anchors = set()
    for h in re.findall(r"^#{1,6}\s+(.*)$", text, re.M):
        s = github_slug(h)
        if s in seen:
            seen[s] += 1
            s = "%s-%d" % (s, seen[s])
        else:
            seen[s] = 0
        anchors.add(s)
    links = re.findall(r"\]\(#([^)]+)\)", text)
    broken = sorted({l for l in links if l not in anchors})
    cjk = [c for c in text if "\u4e00" <= c <= "\u9fff" or "\u3400" <= c <= "\u4dbf"]
    bom = raw[:3] == b"\xef\xbb\xbf"
    crlf = raw.count(b"\r\n")
    ok = not bom and crlf == 0 and not broken and not cjk
    all_ok = all_ok and ok
    print("  %-42s %7d bytes %5d lines BOM=%s CRLF=%d CJK=%d broken=%d  %s" % (
        fn, len(raw), text.count("\n") + 1, bom, crlf, len(cjk), len(broken),
        "OK" if ok else "ISSUES"))
    for b in broken:
        print("       #%s" % b)
print()
print("OVERALL: %s" % ("PASS" if all_ok else "ISSUES REMAIN"))
