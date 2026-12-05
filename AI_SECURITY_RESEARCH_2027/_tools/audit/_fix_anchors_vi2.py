"""Fix the remaining broken intra-file anchors:
  - 'nguồn-tham-kảo' -> 'nguồn-tham-khảo'  (missing 'h' in 'khảo')
  - document 04's V-3 link must point at document 22's anchor, so it becomes a
    plain cross-file reference (no '#' anchor) with the file named explicitly.

Read-only with respect to content: only link targets are rewritten.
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


def slug(t):
    o = []
    for c in t.strip().lower():
        if c in " -":
            o.append("-")
        elif unicodedata.category(c)[0] in ("L", "N", "M") or c == "_":
            o.append(c)
    return "".join(o)


# 1. Fix the 'nguồn-tham-kảo' typo in every file
for fn in FILES:
    p = os.path.join(BASE, fn)
    text = open(p, encoding="utf-8").read()
    if "(#nguồn-tham-kảo)" in text:
        n = text.count("(#nguồn-tham-kảo)")
        text = text.replace("(#nguồn-tham-kảo)", "(#nguồn-tham-khảo)")
        with open(p, "wb") as fh:
            fh.write(text.encode("utf-8"))
        print("  FIXED %-42s nguồn-tham-kảo -> nguồn-tham-khảo (%d)" % (fn, n))

# 2. Document 04's V-3 link points into document 22 -> make it a cross-file reference
p = os.path.join(BASE, "04_TONG_QUAN_TAI_LIEU.md")
text = open(p, encoding="utf-8").read()
old = "[22, V-3](#v-3-doi-nik-của-chakrabortynajafisatti-không-phân-giải)"
new = "`22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` §10 V-3"
if old in text:
    text = text.replace(old, new)
    with open(p, "wb") as fh:
        fh.write(text.encode("utf-8"))
    print("  FIXED 04_TONG_QUAN_TAI_LIEU.md          V-3 link -> cross-file reference")

# 3. Re-validate
print()
print("=== final validation ===")
all_ok = True
for fn in FILES:
    p = os.path.join(BASE, fn)
    raw = open(p, "rb").read()
    text = raw.decode("utf-8")
    seen = {}
    anchors = set()
    for h in re.findall(r"^#{1,6}\s+(.*)$", text, re.M):
        s = slug(h)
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
    # table integrity
    lines = text.split("\n")
    bad = 0
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith("|") and i + 1 < len(lines) and re.match(
            r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]
        ):
            n = lines[i].count("|")
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                if lines[j].count("|") != n:
                    bad += 1
                j += 1
            i = j
        else:
            i += 1
    ok = not bom and crlf == 0 and not broken and not cjk and bad == 0
    all_ok = all_ok and ok
    print("  %-42s %6d bytes %5d lines | BOM=%s CRLF=%d CJK=%d badrows=%d broken=%d | %s" % (
        fn, len(raw), text.count("\n") + 1, bom, crlf, len(cjk), bad, len(broken),
        "OK" if ok else "ISSUES"))
    for b in broken:
        print("       #%s" % b)
print()
print("OVERALL: %s" % ("PASS" if all_ok else "ISSUES REMAIN"))
