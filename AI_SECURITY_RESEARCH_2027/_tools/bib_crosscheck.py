"""Cross-check the archived paper titles/authors against REFERENCES.bib.

READ-ONLY: it only reads files. It writes a report into _tools/.
It does NOT import or execute any workspace research code.
"""
from __future__ import annotations

import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPERS = os.path.join(BASE, "_tools", "papers")
BIB = os.path.join(BASE, "01_LITERATURE_REVIEW", "REFERENCES.bib")
OUT = os.path.join(BASE, "_tools", "bib_title_crosscheck.txt")


def main() -> None:
    bib = open(BIB, encoding="utf-8").read()

    # Split the bib into entries.
    entries = {}
    for m in re.finditer(r"@(\w+)\{([^,]+),(.*?)\n\}", bib, re.S):
        key = m.group(2).strip()
        body = m.group(3)
        tm = re.search(r"title\s*=\s*\{(.+?)\}\s*,\s*\n", body, re.S)
        am = re.search(r"author\s*=\s*\{(.+?)\}\s*,\s*\n", body, re.S)
        entries[key] = (
            re.sub(r"\s+", " ", tm.group(1)).strip() if tm else "",
            re.sub(r"\s+", " ", am.group(1)).strip() if am else "",
        )

    lines = []
    lines.append("BIBTEX <-> ARCHIVED FULL-TEXT TITLE CROSS-CHECK")
    lines.append("=" * 78)
    lines.append("")

    # For each archived paper, take the first markdown H1 as the authoritative title.
    archived = {}
    for f in sorted(os.listdir(PAPERS)):
        p = os.path.join(PAPERS, f)
        if not os.path.isfile(p):
            continue
        text = open(p, encoding="utf-8", errors="replace").read()
        h1 = ""
        for line in text.split("\n"):
            if line.startswith("# "):
                h1 = line[2:].strip()
                break
        archived[f] = h1

    lines.append("ARCHIVED SOURCES (first H1 = the title on the paper itself)")
    lines.append("-" * 78)
    for f, t in archived.items():
        lines.append(f"{f}")
        lines.append(f"    {t}")
    lines.append("")

    lines.append("BIBTEX ENTRIES")
    lines.append("-" * 78)
    placeholder = []
    for k, (t, a) in entries.items():
        flag = ""
        if "Various authors" in a:
            flag = "   <-- PLACEHOLDER AUTHOR"
            placeholder.append(k)
        lines.append(f"[{k}]")
        lines.append(f"    title : {t}")
        lines.append(f"    author: {a}{flag}")
    lines.append("")
    lines.append(f"placeholder-author entries: {len(placeholder)} of {len(entries)}")
    lines.append(", ".join(placeholder))
    lines.append("")

    # Try to match each bib title against the archived titles by keyword overlap.
    def toks(s):
        return {w.lower() for w in re.findall(r"[A-Za-z0-9]+", s) if len(w) > 3}

    lines.append("TITLE OVERLAP BETWEEN BIB ENTRIES AND ARCHIVED SOURCES")
    lines.append("-" * 78)
    for k, (t, a) in entries.items():
        tb = toks(t)
        best = None
        bestscore = 0.0
        for f, at in archived.items():
            if not at:
                continue
            ab = toks(at)
            if not tb or not ab:
                continue
            score = len(tb & ab) / len(tb | ab)
            if score > bestscore:
                bestscore = score
                best = (f, at)
        if best:
            marker = ""
            if bestscore < 0.25:
                marker = "   <-- LOW OVERLAP: title may not match the archived paper"
            lines.append(f"[{k}] Jaccard={bestscore:.2f} -> {best[0]}{marker}")
            if marker:
                lines.append(f"    bib    : {t}")
                lines.append(f"    archived: {best[1]}")
    lines.append("")

    text = "\n".join(lines)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text.encode("ascii", "replace").decode())


if __name__ == "__main__":
    main()
