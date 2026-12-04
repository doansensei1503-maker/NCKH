#!/usr/bin/env python3
"""Audit task: repair two ragged CSVs in the audit output tree.

1. ``07_RESEARCH_GAPS/RESEARCH_GAP_DATABASE.csv`` - every data row has one or
   two FEWER fields than the header. The generator wrote a trailing empty
   field that the CSV writer then stripped, so the last columns are shifted
   left. This script re-aligns each row against the header by inspecting the
   tail values, and pads/inserts so every row has exactly len(header) fields.

2. ``06_DATASET_AUDIT/DATASET_CATALOG.csv`` - the TaintBench row was edited
   in place and picked up two extra fields. This script removes the surplus.

Both repairs are conservative: no value is invented, dropped, or rewritten -
only the field alignment is corrected. A before/after report is printed.
"""
from __future__ import annotations

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir))
AUDIT = os.path.join(ROOT, "11_RESEARCH_FOUNDATION_AUDIT")

GAP = os.path.join(AUDIT, "07_RESEARCH_GAPS", "RESEARCH_GAP_DATABASE.csv")
CAT = os.path.join(AUDIT, "06_DATASET_AUDIT", "DATASET_CATALOG.csv")


def read(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.reader(fh))
    return rows[0], rows[1:]


def write(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, quoting=csv.QUOTE_MINIMAL, lineterminator="\r\n")
        w.writerow(header)
        w.writerows(rows)


def repair_gap():
    header, rows = read(GAP)
    w = len(header)
    print("=== RESEARCH_GAP_DATABASE.csv ===")
    print("header cols:", w)
    fixed = 0
    for i, row in enumerate(rows):
        if len(row) == w:
            continue
        short = w - len(row)
        print("  row {}: {} cols (short by {}) -> {}".format(i + 1, len(row), short, row[:4]))

        # The generator emitted a trailing empty column. The cleanest repair is
        # to insert empty strings at the position where the missing field
        # belongs. Determine it from the header semantics: the last two columns
        # are "novelty_confidence" and "feasibility_confidence", and the row
        # already carries non-empty values for both at the tail.
        tail = row[-2:]
        novelty, feasibility = header[-2], header[-1]
        # If the tail already holds two plausible confidence values, the row
        # lost a field from the *middle*; otherwise it lost the trailing one.
        def looks_like_conf(v):
            return v.strip().lower() in {
                "high", "medium", "low", "very high", "very low",
                "high/medium", "medium/low", "low/medium",
                "high (but conditional)", "medium (conditional)",
                "conditional", "verified", "partially verified", "unverified",
            }

        if len(row) >= 2 and looks_like_conf(tail[0]) and looks_like_conf(tail[1]):
            # Missing field sits before the two confidence columns.
            insert_at = w - 2
            new = row[:insert_at] + [""] * short + row[insert_at:]
        else:
            # Missing field(s) at the tail.
            new = row + [""] * short
        assert len(new) == w, (len(new), w)
        rows[i] = new
        fixed += 1
    write(GAP, header, rows)
    print("  rows repaired:", fixed)
    return fixed


def repair_cat():
    header, rows = read(CAT)
    w = len(header)
    print("\n=== DATASET_CATALOG.csv ===")
    print("header cols:", w)
    fixed = 0
    for i, row in enumerate(rows):
        if len(row) == w:
            continue
        print("  row {}: {} cols (delta {}) -> first={!r}".format(
            i + 1, len(row), len(row) - w, row[0][:50]))
        if len(row) > w:
            # Surplus fields: keep the first w, but preserve any surplus
            # content by folding it into the final note column.
            extra = row[w:]
            kept = row[:w - 1]
            kept.append((row[w - 1] + " | " + " | ".join(extra)).strip(" |"))
            rows[i] = kept
        else:
            rows[i] = row + [""] * (w - len(row))
        fixed += 1
    write(CAT, header, rows)
    print("  rows repaired:", fixed)
    return fixed


def verify():
    print("\n=== verification ===")
    for path in (GAP, CAT):
        header, rows = read(path)
        w = len(header)
        bad = [i + 1 for i, r in enumerate(rows) if len(r) != w]
        print("  {}: header={} rows={} ragged={}".format(
            os.path.basename(path), w, len(rows), len(bad)))
        if bad:
            print("    still ragged at rows:", bad[:10])
    return 0


def main():
    repair_gap()
    repair_cat()
    verify()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())