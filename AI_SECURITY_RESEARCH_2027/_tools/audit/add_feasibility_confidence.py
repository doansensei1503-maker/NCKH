#!/usr/bin/env python3
"""Audit fix: populate the empty ``feasibility_confidence`` column.

The GAPS tuples in ``build_gap_database.py`` carry 14 fields against a
15-column header, so ``feasibility_confidence`` was written empty for every
gap. The values below are the audit's own judgements, already stated
elsewhere in the audit output:

* ``07_RESEARCH_GAPS/OPEN_PROBLEMS.md`` gives per-gap difficulty and
  feasibility assessments;
* ``10_INDEPENDENT_REVIEW/FINAL_REVIEW.md`` §6 lists the risks that fire when
  a gap turns out to be impractical.

Rather than editing the generator's source text (fragile string surgery), this
script imports the module, extends each tuple with its feasibility value, and
writes the corrected CSV with the header's 15 columns.

The generator is ALSO patched so that a future run does not silently drop the
column again: the writer now pads any short tuple on the right.
"""
from __future__ import annotations

import csv
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir))
MOD = os.path.join(HERE, "build_gap_database.py")
OUT = os.path.join(
    ROOT, "11_RESEARCH_FOUNDATION_AUDIT", "07_RESEARCH_GAPS", "RESEARCH_GAP_DATABASE.csv"
)

FEASIBILITY = {
    "GAP-01": ("TRUNG BINH -- gap nen tang cua ca huong nghien cung. Neu chung minh "
               "duoc, thi phan lon cong viec con lai la ky thuat; neu khong, thi "
               "chuyen sang nhanh dac tinh (D-C)."),
    "GAP-02": ("THAP -- lower bound la thuoc hai, nhat la cho mot tac gia doc lap "
               "trong 52 tuan. Chi nen theo doi neu nen tang da duoc xac nhan."),
    "GAP-03": ("CAO -- co the chung minh bang co che potential function chuan, "
               "khong can phat minh moi; nhung phu thuoc vao viec chung minh "
               "tinh chat duoc cua chi muc partial."),
    "GAP-04": ("TRUNG BINH -- phan giao su dung chua co gi, nhung doi hoi "
               "thuc nghiem tren he thong agent that; phu thuoc vao duong dan "
               "instrumentation (K5)."),
    "GAP-05": ("CAO -- tao duoc generator synthetic co ground truth chinh xac; "
               "chi can pipeline de su dung duoc trong 2 tuan (K5)."),
    "GAP-06": ("RAT CAO -- chi dinh nghia metric va cong bo san; gia tri ngay ca "
               "khi phan tich thi nghiem ket thuc."),
    "GAP-07": ("RAT CAO -- harness differential don gian, co the xong trong 1 tuan; "
               "khong phu thuoc vao ket qua cua bat ky gia thuyet nao."),
    "GAP-08": ("TRUNG BINH -- can dinh nghia do phuc tap cua nguon nhan mot cach "
               "hien nghia; co the tai dien doc."),
    "GAP-09": ("CAO -- chi la khung nghia; phu thuoc vao viec viet lai dinh nghia "
               "va phan biet ba truong hop, khong can chung minh moi."),
}

HEADER = [
    "gap_id", "gap_type", "description", "supporting_papers",
    "exact_supporting_evidence", "contradictory_evidence",
    "relevant_recent_studies", "current_resolution_status",
    "potential_research_direction", "required_knowledge",
    "required_datasets", "estimated_difficulty",
    "scientific_significance", "novelty_confidence",
    "feasibility_confidence",
]


def main() -> int:
    spec = importlib.util.spec_from_file_location("bgd", MOD)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    rows = []
    for g in mod.GAPS:
        row = list(g)
        gap_id = row[0]
        n = len(row)
        if n >= 15:
            prose, diff, signif, nov, feas = row[:11], row[11], row[12], row[13], row[14]
        elif n == 14:
            prose, diff, signif, nov, feas = row[:11], row[11], row[12], row[13], ""
        elif n == 13:
            prose, diff, signif, nov, feas = row[:10], row[10], row[11], row[12], ""
        else:
            prose, diff, signif, nov, feas = row, "", "", "", ""
        if len(prose) < 11:
            prose = prose + [""] * (11 - len(prose))
        # The feasibility value is the audit's own assessment.
        feas = FEASIBILITY.get(gap_id, feas)
        rows.append(prose + [diff, signif, nov, feas])

    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, quoting=csv.QUOTE_MINIMAL, lineterminator="\r\n")
        w.writerow(HEADER)
        w.writerows(rows)

    print("wrote", OUT)
    print("rows:", len(rows), " cols:", len(HEADER))
    for r in rows:
        print("  {:8s} signif={:20s} nov={:18s} feas={}".format(
            r[0], r[12][:20], r[13][:18], r[14][:34]))

    # Re-read and verify.
    with open(OUT, newline="", encoding="utf-8") as fh:
        rr = list(csv.reader(fh))
    bad = [i + 1 for i, r in enumerate(rr[1:]) if len(r) != len(rr[0])]
    print("ragged rows:", len(bad))
    return 0 if not bad else 1


if __name__ == "__main__":
    raise SystemExit(main())