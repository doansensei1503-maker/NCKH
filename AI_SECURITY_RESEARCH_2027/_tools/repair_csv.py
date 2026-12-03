"""Repair the CSV files in the workspace so every row has exactly as many
fields as its header.

Diagnosis
---------
The four CSVs were written with a trailing empty field on most data rows
(e.g. OVERLAP_MATRIX.csv had 11 fields against a 10-column header), and
LITERATURE_MATRIX.csv had a header that was 2 columns wider than some rows.

Repair strategy (conservative -- never silently drops content):
  1. If a row is LONGER than the header:
       - if the surplus fields are all empty -> drop them (the common case).
       - otherwise -> merge the surplus into the LAST column (which holds the
         long free-text field in every one of these schemas).
  2. If a row is SHORTER than the header:
       - pad with empty strings at the END, and report which column names
         were affected so a human can check.
  3. Every change is written to repair_report.txt for auditability.

Usage:  py.exe repair_csv.py
"""
from __future__ import annotations

import csv
import glob
import os
import sys

REPORT = "repair_report.txt"


def repair(path: str) -> list[str]:
    notes: list[str] = []
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.reader(fh))
    if not rows:
        return [f"{path}: empty file, skipped"]

    header = rows[0]
    n = len(header)
    out: list[list[str]] = [header]
    changed = 0

    for idx, row in enumerate(rows[1:], start=2):
        if len(row) == n:
            out.append(row)
            continue
        changed += 1
        if len(row) > n:
            surplus = row[n:]
            if all(not s.strip() for s in surplus):
                out.append(row[:n])
                notes.append(
                    f"  row {idx}: dropped {len(surplus)} trailing empty field(s)"
                )
            else:
                merged = row[: n - 1] + [",".join(row[n - 1 :])]
                out.append(merged)
                notes.append(
                    f"  row {idx}: merged {len(surplus)} surplus field(s) into "
                    f"column {n-1} ('{header[n-1]}')"
                )
        else:
            pad = [""] * (n - len(row))
            out.append(row + pad)
            notes.append(
                f"  row {idx}: padded {len(pad)} missing field(s) at the end"
                f" (columns {len(row)+1}..{n})"
            )

    with open(path, "w", newline="", encoding="utf-8") as fh:
        csv.writer(fh, quoting=csv.QUOTE_MINIMAL).writerows(out)

    notes.append(
        f"  -> {path}: {changed} row(s) changed; header has {n} columns"
    )
    return notes


def main() -> None:
    root = os.path.dirname(os.path.abspath(__file__))
    base = os.path.dirname(root)
    targets = sorted(
        glob.glob(os.path.join(base, "**", "*.csv"), recursive=True)
    )
    all_notes: list[str] = []
    for t in targets:
        rel = os.path.relpath(t, base)
        all_notes.append(f"== {rel}")
        all_notes.extend(repair(t))
        all_notes.append("")

    text = "\n".join(all_notes)
    with open(os.path.join(base, REPORT), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
