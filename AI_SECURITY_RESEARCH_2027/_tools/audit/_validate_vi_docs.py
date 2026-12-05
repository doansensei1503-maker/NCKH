"""Verify the six VI starter-kit files: encoding, BOM, line endings, anchor
link integrity, and Vietnamese-language sanity (no CJK characters).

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


def slug(text):
    """GitHub-style anchor slug."""
    t = text.strip().lower()
    t = re.sub(r"[^\w\s\-À-ỹ]", "", t)
    t = re.sub(r"\s+", "-", t)
    return t


ok = True
for fn in FILES:
    path = os.path.join(BASE, fn)
    if not os.path.exists(path):
        print("MISSING  %s" % fn)
        ok = False
        continue
    raw = open(path, "rb").read()
    bom = raw[:3] == b"\xef\xbb\xbf"
    crlf = raw.count(b"\r\n")
    lone_cr = raw.count(b"\r") - crlf
    lf = raw.count(b"\n")
    try:
        text = raw.decode("utf-8")
        dec = "utf-8 OK"
    except UnicodeDecodeError as e:
        text = ""
        dec = "DECODE FAIL %s" % e
        ok = False

    # CJK check
    cjk = [
        ch
        for ch in text
        if "\u4e00" <= ch <= "\u9fff" or "\u3400" <= ch <= "\u4dbf"
    ]

    # anchors
    headings = re.findall(r"^#{1,6}\s+(.*)$", text, re.M)
    anchors = {slug(h) for h in headings}
    links = re.findall(r"\]\(#([^)]+)\)", text)
    broken = sorted({l for l in links if l not in anchors})

    # tables: rows whose pipe count differs from their header
    bad_tables = 0
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith("|") and i + 1 < len(lines) and re.match(
            r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]
        ):
            ncol = lines[i].count("|")
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                if lines[j].count("|") != ncol:
                    bad_tables += 1
                j += 1
            i = j
        else:
            i += 1

    print("=" * 78)
    print("%s" % fn)
    print("  bytes        : %d" % len(raw))
    print("  lines        : %d" % (lf + 1 if raw else 0))
    print("  encoding     : %s" % dec)
    print("  BOM          : %s" % ("YES  <-- PROBLEM" if bom else "no (correct)"))
    print("  CRLF count   : %d %s" % (crlf, "<-- PROBLEM" if crlf else "(LF only, correct)"))
    print("  lone CR      : %d %s" % (lone_cr, "<-- PROBLEM" if lone_cr else ""))
    print("  CJK chars    : %d %s" % (
        len(cjk),
        "<-- PROBLEM: " + "".join(sorted(set(cjk)))[:40] if cjk else "(Vietnamese only, correct)"))
    print("  headings     : %d" % len(headings))
    print("  anchor links : %d, broken: %d" % (len(links), len(broken)))
    if broken:
        print("     BROKEN -> %s" % broken[:12])
    print("  bad table rows: %d %s" % (
        bad_tables, "<-- PROBLEM" if bad_tables else "(all rows well-formed)"))
    if bom or crlf or lone_cr or cjk or broken or bad_tables:
        ok = False

print()
print("=" * 78)
print("OVERALL: %s" % ("PASS" if ok else "ISSUES FOUND"))
