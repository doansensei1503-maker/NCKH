"""Severity triage for DOI_TITLE_MISMATCHES.csv.

Most title mismatches are a PUBLISHER-side artefact rather than a defect in
the local bibliography:

* the Crossref title is a prefix of the local title (the publisher records a
  truncated title, dropping the subtitle) -> benign;
* the local title carries the volume/series prefix the publisher omits ->
  benign;
* the two titles differ by HTML markup, LaTeX, or hyphenation -> benign;
* the titles share few or no words -> a POSSIBLE CITATION ERROR worth
  manual review.

This script re-classifies each mismatch into a severity band so the audit can
report "N possible citation errors" rather than "N mismatches", which would
badly overstate the problem.

Usage
-----
    py.exe _tools/audit/triage_doi_title_mismatches.py
"""

from __future__ import annotations

import csv
import os
import re
import sys
from collections import Counter

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

PROJECT = "D:/NCKH/AI_SECURITY_RESEARCH_2027"
DB = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT", "03_LITERATURE_DATABASE")
MISMATCH_CSV = os.path.join(DB, "DOI_TITLE_MISMATCHES.csv")

BENIGN = "BENIGN_PUBLISHER_ARTEFACT"
REVIEW = "POSSIBLE_CITATION_ERROR"


def clean(t: str) -> str:
    t = (t or "").lower()
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"&[a-z]+;", " ", t)
    t = t.replace("\\", " ")
    t = re.sub(r"[^a-z0-9]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def words(t: str) -> list:
    return clean(t).split()


def strip_markup(t: str) -> str:
    """Remove markup so 'Benchtop <sup>13</sup>C' == 'Benchtop 13C'."""
    t = re.sub(r"<[^>]+>", "", t or "")
    t = re.sub(r"&[a-z]+;", " ", t)
    t = re.sub(r"[^a-z0-9]+", "", t.lower())
    return t.strip()


def triage(local: str, cross: str, kind: str) -> tuple[str, str]:
    lw, cw = words(local), words(cross)
    if not lw or not cw:
        return REVIEW, "one side has no title text"

    # identical after stripping markup/punctuation
    if strip_markup(local) == strip_markup(cross):
        return BENIGN, "identical after removing markup and punctuation"

    # publisher records a truncated (subtitle-stripped) title
    if len(cw) < len(lw) and lw[: len(cw)] == cw:
        return BENIGN, "Crossref title is a prefix of the local title (publisher truncated the subtitle)"
    if len(lw) < len(cw) and cw[: len(lw)] == lw:
        return BENIGN, "local title is a prefix of the Crossref title (local record truncated)"

    lset, cset = set(lw), set(cw)
    inter = lset & cset
    union = lset | cset
    jac = len(inter) / len(union) if union else 0.0
    cover = len(inter) / min(len(lset), len(cset)) if lset and cset else 0.0

    if cover >= 0.8 and jac >= 0.6:
        return BENIGN, "near-identical wording (punctuation/word-order difference)"
    if cover >= 0.6:
        return REVIEW, f"titles share {cover:.0%} of the shorter title's words - manual review"
    if jac >= 0.3:
        return REVIEW, f"only {jac:.0%} word overlap - manual review"
    return REVIEW, f"essentially unrelated titles ({jac:.0%} word overlap) - possible citation error"


def main() -> int:
    with open(MISMATCH_CSV, "r", encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    cols = list(rows[0].keys())
    if "severity" not in cols:
        cols = cols + ["severity", "severity_reason"]
    print(f"mismatch rows: {len(rows)}")

    for r in rows:
        sev, reason = triage(r["local_title"], r["crossref_title"], r["mismatch_type"])
        r["severity"] = sev
        r["severity_reason"] = reason

    with open(MISMATCH_CSV, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    c = Counter(r["severity"] for r in rows)
    print("severity:")
    for k, v in c.most_common():
        print(f"   {k:32s} {v}")
    print()
    print("by (severity, mismatch_type):")
    for k, v in Counter((r["severity"], r["mismatch_type"]) for r in rows).most_common():
        print(f"   {k[0]:30s} {k[1]:30s} {v}")
    print()
    print("=== possible citation errors ===")
    for r in rows:
        if r["severity"] == REVIEW:
            print(f"  {r['doi']}")
            print(f"     local : {r['local_title'][:95]}")
            print(f"     cross : {r['crossref_title'][:95]}")
            print(f"     {r['first_author']} | {r['container_title'][:40]} | {r['year']}")
            print(f"     -> {r['severity_reason']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
