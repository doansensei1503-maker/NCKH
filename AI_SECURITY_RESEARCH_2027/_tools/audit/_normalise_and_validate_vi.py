"""Normalise the six VI starter-kit files to LF endings (no BOM, UTF-8) and
re-validate with a GitHub-compatible anchor slug algorithm.

GitHub slug rules:
  1. lowercase
  2. strip anything that is not a word char, space, or hyphen  (word = [A-Za-z0-9_] plus Unicode letters)
  3. spaces -> hyphens
Note: the em dash "—" is NOT a word char and is removed, so "A — B" becomes "a--b"
      (the surrounding spaces each become a hyphen, and the dash itself vanishes).

Read-only with respect to content: only line endings are rewritten.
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

# Unicode categories we keep: letters (L*), digits (N*), underscore
KEEP_CATS = ("L", "N", "M")


def github_slug(text):
    t = text.strip().lower()
    out = []
    for ch in t:
        if ch == " ":
            out.append("-")
            continue
        if ch == "-":
            out.append("-")
            continue
        cat = unicodedata.category(ch)
        if cat[0] in ("L", "N"):
            out.append(ch)
        elif cat[0] == "M":
            # combining marks attach to the previous char; keep them
            out.append(ch)
        elif ch == "_":
            out.append(ch)
        # everything else (punctuation, symbols, dashes) is dropped
    return "".join(out)


def normalise(path):
    raw = open(path, "rb").read()
    had_bom = raw[:3] == b"\xef\xbb\xbf"
    if had_bom:
        raw = raw[3:]
    before = raw.count(b"\r\n")
    fixed = raw.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    after = fixed.count(b"\r\n")
    if fixed != raw:
        with open(path, "wb") as fh:
            fh.write(fixed)
    return had_bom, before, after, len(fixed)


def validate(path):
    raw = open(path, "rb").read()
    bom = raw[:3] == b"\xef\xbb\xbf"
    crlf = raw.count(b"\r\n")
    text = raw.decode("utf-8")
    headings = re.findall(r"^#{1,6}\s+(.*)$", text, re.M)
    seen = {}
    anchors = set()
    for h in headings:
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
    return {
        "bytes": len(raw),
        "lines": text.count("\n") + 1,
        "bom": bom,
        "crlf": crlf,
        "headings": len(headings),
        "links": len(links),
        "broken": broken,
        "cjk": len(cjk),
    }


print("=== normalise ===")
for fn in FILES:
    p = os.path.join(BASE, fn)
    if not os.path.exists(p):
        print("  MISSING %s" % fn)
        continue
    bom, before, after, size = normalise(p)
    print("  %-42s CRLF %d -> %d | BOM %s | %d bytes" % (
        fn, before, after, "yes(stripped)" if bom else "no", size))

print()
print("=== validate ===")
all_ok = True
for fn in FILES:
    p = os.path.join(BASE, fn)
    if not os.path.exists(p):
        continue
    v = validate(p)
    ok = (not v["bom"]) and v["crlf"] == 0 and not v["broken"] and v["cjk"] == 0
    all_ok = all_ok and ok
    print("  %-42s %7d bytes  %5d lines  BOM=%s CRLF=%d CJK=%d  links=%d broken=%d  %s" % (
        fn, v["bytes"], v["lines"], v["bom"], v["crlf"], v["cjk"],
        v["links"], len(v["broken"]), "OK" if ok else "ISSUES"))
    if v["broken"]:
        for b in v["broken"]:
            print("       broken anchor: #%s" % b)

print()
print("OVERALL: %s" % ("PASS" if all_ok else "ISSUES REMAIN"))
