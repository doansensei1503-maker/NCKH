"""Report the residual extraction damage in the archived paper text.

One archived source, _tools/papers/kSubmodularInterdiction_2025.md, was
produced by a PDF-to-text extraction that DROPPED mathematical glyphs
(⊆, ∪, Δ, ∅, ℕ, ∈, subscripts).  The U+FFFD REPLACEMENT CHARACTER marks
each lost glyph.  The English prose is fully intact; only the inline
mathematics is affected.

This script quantifies the damage so the limitation is documented rather
than silent, and it records which papers are affected (so the reader of
any claim citing that paper knows the extraction was lossy).

Usage:  py.exe audit_paper_extraction.py
"""
from __future__ import annotations

import glob
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPERS = os.path.join(BASE, "_tools", "papers")
REPORT = os.path.join(BASE, "_tools", "paper_extraction_audit.txt")


def main() -> None:
    lines: list[str] = []
    lines.append("ARCHIVED-PAPER EXTRACTION AUDIT")
    lines.append("=" * 70)
    lines.append("")
    lines.append("A U+FFFD marks a glyph that the PDF-to-text extraction dropped.")
    lines.append("Prose is unaffected; inline mathematics is affected.")
    lines.append("")

    total_files = 0
    affected: list[tuple[str, int, int]] = []
    for path in sorted(glob.glob(os.path.join(PAPERS, "*"))):
        if not os.path.isfile(path):
            continue
        total_files += 1
        raw = open(path, "rb").read()
        text = raw.decode("utf-8", errors="replace")
        n = text.count("\ufffd")
        n_lines = sum(1 for l in text.split("\n") if "\ufffd" in l)
        affected.append((os.path.basename(path), n, n_lines))

    lines.append(f"{'file':<52} {'glyphs':>7} {'lines':>6}")
    lines.append("-" * 70)
    for name, n, n_lines in affected:
        flag = "  <-- LOSSY" if n else ""
        lines.append(f"{name:<52} {n:>7} {n_lines:>6}{flag}")
    lines.append("-" * 70)
    clean = sum(1 for _, n, _ in affected if n == 0)
    lines.append(
        f"{total_files} archived sources; {clean} clean; "
        f"{total_files - clean} lossy (mathematics only)"
    )
    lines.append("")
    lines.append("CONSEQUENCE FOR THE PAPER")
    lines.append("-" * 70)
    lines.append(
        "The lossy source is kSubmodularInterdiction_2025.md. It is used ONLY"
    )
    lines.append(
        "as a comparison point for the 'is our problem submodular?' question"
    )
    lines.append(
        "(MATHEMATICAL_EQUIVALENCE.md). No claim in the paper depends on"
    )
    lines.append(
        "reading its mathematics from this archive; the submodularity verdict"
    )
    lines.append(
        "is argued directly from our own definitions."
    )
    lines.append("")
    lines.append(
        "If a reader needs the exact statements of that paper, retrieve the"
    )
    lines.append(
        "publisher version (DOI recorded in REFERENCES.bib) rather than this"
    )
    lines.append("extraction.")
    lines.append("")

    text = "\n".join(lines)
    with open(REPORT, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text.encode("ascii", "replace").decode())


if __name__ == "__main__":
    main()
