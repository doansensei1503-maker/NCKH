"""Diagnose remaining broken anchors: separate intra-file (real bugs) from
cross-file references (legitimate links to a sibling document).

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


def anchors_of(path):
    text = open(path, encoding="utf-8").read()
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
    return text, anchors


# Build a global anchor set per file, and a union across all files
per_file = {}
union = set()
for fn in FILES:
    p = os.path.join(BASE, fn)
    text, a = anchors_of(p)
    per_file[fn] = (text, a)
    union |= a

print("=== anchor diagnosis ===")
for fn in FILES:
    text, anchors = per_file[fn]
    # find links with surrounding context
    for m in re.finditer(r"\[([^\]]{0,60})\]\(#([^)]+)\)", text):
        label, target = m.group(1), m.group(2)
        if target in anchors:
            continue
        line_no = text[:m.start()].count("\n") + 1
        line = text.split("\n")[line_no - 1]
        # is it a cross-file reference? look for a filename in the same line
        cross = bool(re.search(r"\d\d_[A-Z0-9_]+\.md", line))
        where = "CROSS-FILE" if cross else "INTRA-FILE BUG"
        if cross and target in union:
            where = "CROSS-FILE (target exists in a sibling doc)"
        elif cross:
            where = "CROSS-FILE (target NOT found anywhere!)"
        print("  %-42s L%-5d #%-60s %s" % (fn, line_no, target, where))
        if where.startswith("INTRA") or "NOT found" in where:
            print("        line: %s" % line.strip()[:150])

print()
print("=== headings available for repair ===")
for fn in FILES:
    text, anchors = per_file[fn]
    for h in re.findall(r"^#{1,6}\s+(.*)$", text, re.M):
        s = github_slug(h)
        if s in ("nguồn-tham-kảo",) or "bảng thuật ngữ" in h.lower() or "câu hỏi mà monitor" in h.lower() or "quy ước nhãn hiệu lực" in h.lower() or "đối nik" in h.lower() or "v-3" in h.lower():
            print("  %-42s %-70s -> #%s" % (fn, h[:70], s))
