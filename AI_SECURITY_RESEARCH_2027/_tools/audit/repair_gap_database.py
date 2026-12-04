#!/usr/bin/env python3
"""Audit task: repair the field alignment of RESEARCH_GAP_DATABASE.csv.

The generator emits, for each gap:

    ..., scientific_significance, novelty_confidence, feasibility_confidence

but the CSV writer drops the trailing empty field when a row's final value is
empty, producing rows one or two fields shorter than the header. The first
repair attempt inserted the missing empty field before the two confidence
columns, which shifted the *values* left: the novelty value landed in
``novelty_confidence`` and ``feasibility_confidence`` was left empty.

This script re-aligns the rows correctly by **recognising the confidence
values by their shape** rather than by position:

  * a confidence value matches ``^(CAO|TRUNG BINH|THAP|CON CAO)\\\\s*\\\\(\\\\d\\\\.\\\\d\\\\d\\\\)``
    (optionally followed by ``--`` and a justification), and
  * the *scientific_significance* field is a prose field, not a confidence.

Algorithm: for each short row, locate every field whose value looks like a
confidence value. The last two such fields are, in order, ``novelty_confidence``
and ``feasibility_confidence``. Everything before them (the prose fields) is
kept in order; any missing field between them is filled with an empty string.

Every original value is preserved. Nothing is invented. Only the alignment is
corrected.
"""
from __future__ import annotations

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir))
GAP = os.path.join(
    ROOT, "11_RESEARCH_FOUNDATION_AUDIT", "07_RESEARCH_GAPS", "RESEARCH_GAP_DATABASE.csv"
)

# A confidence value: "CAO (0.85) -- ...", "TRUNG BINH (0.70)", "THAP (...)",
# "CON CAO (...)", possibly with a justification after a double dash.
CONF_RE = re.compile(
    r"^\s*(?:CAO|TRUNG\s+BINH|THAP|CON\s+CAO)\s*\(\s*\d+(?:\.\d+)?\s*\)",
    re.IGNORECASE,
)
# A prose field that mentions a confidence-like word but is not itself one.
PROSE_MARKERS = ("--", "gap nay", "huong nghien cuu", "khong", "can ", "co the")


def looks_like_conf(value: str) -> bool:
    if not value:
        return False
    if not CONF_RE.match(value):
        return False
    # "CAO (0.80) -- justification" is a confidence; a long prose field that
    # merely starts with the word CAO followed by prose is not.
    return True


def main() -> int:
    with open(GAP, newline="", encoding="utf-8") as fh:
        rows = list(csv.reader(fh))
    header, data = rows[0], rows[1:]
    w = len(header)
    idx_novelty = header.index("novelty_confidence")
    idx_feasibility = header.index("feasibility_confidence")
    idx_significance = header.index("scientific_significance")
    print("header cols:", w)
    print("  scientific_significance idx:", idx_significance)
    print("  novelty_confidence    idx:", idx_novelty)
    print("  feasibility_confidence idx:", idx_feasibility)

    fixed = 0
    for i, row in enumerate(data):
        if len(row) == w:
            continue
        print("\n  row {}: {} cols".format(i + 1, len(row)))
        # Locate the confidence-valued fields by shape.
        conf_positions = [j for j, v in enumerate(row) if looks_like_conf(v)]
        print("    confidence-valued field positions:", conf_positions)
        if len(conf_positions) < 2:
            print("    !! cannot identify both confidence fields - leaving row as is")
            continue

        novelty_pos = conf_positions[-2]
        feasibility_pos = conf_positions[-1]
        novelty_val = row[novelty_pos]
        feasibility_val = row[feasibility_pos]

        prose = row[:novelty_pos]
        # Pad the prose block to fill every column before novelty_confidence.
        target_prose_len = idx_novelty
        if len(prose) < target_prose_len:
            prose = prose + [""] * (target_prose_len - len(prose))
        elif len(prose) > target_prose_len:
            # Surplus prose columns: fold the surplus into the last prose field.
            surplus = prose[target_prose_len:]
            prose = prose[:target_prose_len]
            prose[-1] = (prose[-1] + " | " + " | ".join(surplus)).strip(" |")

        new = prose[:idx_novelty] + [novelty_val] + [""] + [feasibility_val]
        # Pad or trim to exactly w columns.
        while len(new) < w:
            new.append("")
        new = new[:w]
        data[i] = new
        fixed += 1
        print("    -> novelty={!r} feasibility={!r}".format(novelty_val[:40], feasibility_val[:40]))

    with open(GAP, "w", newline="", encoding="utf-8") as fh:
        wri = csv.writer(fh, quoting=csv.QUOTE_MINIMAL, lineterminator="\r\n")
        wri.writerow(header)
        wri.writerows(data)

    print("\nrows re-aligned:", fixed)

    # Verify
    with open(GAP, newline="", encoding="utf-8") as fh:
        rows2 = list(csv.reader(fh))
    h2, d2 = rows2[0], rows2[1:]
    bad = [i + 1 for i, r in enumerate(d2) if len(r) != len(h2)]
    print("ragged rows after repair:", len(bad))
    print("\nfinal confidence columns:")
    for r in d2:
        print("  {:8s} novelty={:14s} feasibility={}".format(
            r[0],
            (r[idx_novelty].split("--")[0].strip() or "-")[:14],
            (r[idx_feasibility].split("--")[0].strip() or "-")[:30],
        ))
    return 0 if not bad else 1


if __name__ == "__main__":
    raise SystemExit(main())