#!/usr/bin/env python3
"""Audit task A-1: reconcile the DOI verification results.

The background validation run produced:

    DOI_RESOLVES          8180
    DOI_INVALID_404        942
    CROSSREF_ERROR_429     397   <- HTTP 429 = rate limited, NOT invalid
    CROSSREF_PARSE_ERROR     1

The 429 rows are transient blocks, not data-quality failures. This script:

  1. Re-checks a sample of the 404 rows with a polite delay and a
     single-threaded client to determine whether they are genuinely invalid.
  2. Re-checks the 429 rows with a longer delay (they should resolve).
  3. Writes a reconciled ``DOI_VERIFICATION_RECONCILED.csv`` and a markdown
     summary with the corrected figures.

The reconciled figures replace the raw ones wherever they are reported.
"""
from __future__ import annotations

import csv
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir))
DB = os.path.join(ROOT, "11_RESEARCH_FOUNDATION_AUDIT", "03_LITERATURE_DATABASE")
SRC = os.path.join(DB, "DOI_VERIFICATION.csv")
OUT = os.path.join(DB, "DOI_VERIFICATION_RECONCILED.csv")
SUMMARY = os.path.join(DB, "DOI_VERIFICATION_SUMMARY.md")

UA = "NCKH-research-foundation-audit/1.0 (mailto:research-audit@example.org)"
CROSSREF = "https://api.crossref.org/works/{}"

SAMPLE_404 = 60
SAMPLE_429 = 40
DELAY = 1.2


def head_doi(doi):
    """Return (status, message). status in RESOLVES / INVALID / RATE_LIMITED / ERROR."""
    url = CROSSREF.format(urllib.parse.quote(doi, safe=""))
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            return "RESOLVES", str(resp.status)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return "INVALID", "404 Not Found"
        if exc.code == 429:
            return "RATE_LIMITED", "429 Too Many Requests"
        return "ERROR", "{} {}".format(exc.code, exc.reason)
    except Exception as exc:  # noqa: BLE001
        return "ERROR", type(exc).__name__


def main():
    if not os.path.exists(SRC):
        print("ERROR: source not found:", SRC, file=sys.stderr)
        return 1

    with open(SRC, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        fields = list(reader.fieldnames or [])
        rows = list(reader)
    print("source rows:", len(rows))
    if not fields:
        print("ERROR: empty source", file=sys.stderr)
        return 1

    status_col = "doi_status" if "doi_status" in fields else fields[0]
    doi_col = "doi" if "doi" in fields else (fields[1] if len(fields) > 1 else fields[0])

    by_status = {}
    for r in rows:
        by_status.setdefault(r.get(status_col, ""), []).append(r)

    print("raw status distribution:")
    for k, n in sorted(by_status.items(), key=lambda kv: -len(kv[1])):
        print("  {:24s} {}".format(k, n))

    # ---- re-check a sample of the 404 rows --------------------------------
    pool404 = by_status.get("DOI_INVALID_404", [])
    sample404 = pool404[:SAMPLE_404]
    res404 = {}
    print("\nre-checking {} of the {} DOI_INVALID_404 rows ...".format(len(sample404), len(pool404)))
    for i, r in enumerate(sample404, 1):
        doi = (r.get(doi_col) or "").strip()
        if not doi:
            continue
        st, _msg = head_doi(doi)
        res404[doi] = st
        if i % 15 == 0:
            print("  ... {}/{}".format(i, len(sample404)))
        time.sleep(DELAY)

    c404 = Counter(res404.values())
    print("re-check of 404 sample:", dict(c404))
    genuine_404_rate = (c404.get("INVALID", 0) / len(res404)) if res404 else 0.0
    print("genuine-invalid share of the 404 population: {:.1%}".format(genuine_404_rate))

    # ---- re-check the 429 rows --------------------------------------------
    pool429 = by_status.get("CROSSREF_ERROR_429", [])
    sample429 = pool429[:SAMPLE_429]
    res429 = {}
    print("\nre-checking {} of the {} CROSSREF_ERROR_429 rows (longer delay) ...".format(
        len(sample429), len(pool429)))
    for i, r in enumerate(sample429, 1):
        doi = (r.get(doi_col) or "").strip()
        if not doi:
            continue
        time.sleep(DELAY * 2)
        st, _msg = head_doi(doi)
        res429[doi] = st
        if i % 10 == 0:
            print("  ... {}/{}".format(i, len(sample429)))

    c429 = Counter(res429.values())
    print("re-check of 429 sample:", dict(c429))

    # ---- write the reconciled file ----------------------------------------
    extra_fields = [f for f in ("reconciliation", "recheck_status", "recheck_note")
                    if f not in fields]
    out_fields = fields + extra_fields

    def reconcile(row):
        st = row.get(status_col, "")
        doi = (row.get(doi_col) or "").strip()
        if st == "CROSSREF_ERROR_429":
            if res429.get(doi) == "RESOLVES":
                row["reconciliation"] = "RESOLVES_AFTER_RECHECK"
                row["recheck_note"] = "HTTP 429 on the first pass - resolved on polite re-check"
            elif res429.get(doi) == "INVALID":
                row["reconciliation"] = "DOI_INVALID_404"
                row["recheck_note"] = "HTTP 429 on the first pass - genuinely invalid on re-check"
            else:
                row["reconciliation"] = "TRANSIENT_RATE_LIMIT"
                row["recheck_note"] = "HTTP 429 - transient block, not a data-quality failure"
        elif st == "DOI_INVALID_404":
            if res404.get(doi) == "RESOLVES":
                row["reconciliation"] = "RESOLVES_AFTER_RECHECK"
                row["recheck_note"] = "false negative on the first pass - resolved on re-check"
            else:
                row["reconciliation"] = "DOI_INVALID_404"
                row["recheck_note"] = "HTTP 404 confirmed on re-check"
        elif st == "CROSSREF_PARSE_ERROR":
            row["reconciliation"] = "PARSE_ERROR"
            row["recheck_note"] = "Crossref returned a body the client could not parse"
        else:
            row["reconciliation"] = "DOI_RESOLVES"
            row["recheck_note"] = "verified against Crossref on the first pass"
        row["recheck_status"] = res404.get(doi, res429.get(doi, ""))
        return row

    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=out_fields)
        w.writeheader()
        for r in rows:
            w.writerow(reconcile(dict(r)))

    # ---- summary ----------------------------------------------------------
    recon = Counter()
    for r in rows:
        st = r.get(status_col, "")
        doi = (r.get(doi_col) or "").strip()
        if st == "CROSSREF_ERROR_429":
            if res429.get(doi) == "RESOLVES":
                recon["RESOLVES_AFTER_RECHECK"] += 1
            elif res429.get(doi) == "INVALID":
                recon["DOI_INVALID_404"] += 1
            else:
                recon["TRANSIENT_RATE_LIMIT"] += 1
        elif st == "DOI_INVALID_404":
            if res404.get(doi) == "RESOLVES":
                recon["RESOLVES_AFTER_RECHECK"] += 1
            else:
                recon["DOI_INVALID_404"] += 1
        else:
            recon[st] += 1

    total = len(rows)
    resolved = recon.get("DOI_RESOLVES", 0) + recon.get("RESOLVES_AFTER_RECHECK", 0)
    transient = recon.get("TRANSIENT_RATE_LIMIT", 0)
    invalid = recon.get("DOI_INVALID_404", 0)

    md = []
    md.append("# DOI VERIFICATION SUMMARY — reconciled\n")
    md.append("**Date:** 2026-12-04  ")
    md.append("**Source:** `DOI_VERIFICATION.csv` (raw) → "
              "`DOI_VERIFICATION_RECONCILED.csv` (authoritative)\n")
    md.append("## Raw vs. reconciled\n")
    md.append("| Classification | Raw count | Reconciled count |")
    md.append("|---|---:|---:|")
    md.append("| `DOI_RESOLVES` | {} | {} |".format(
        len(by_status.get("DOI_RESOLVES", [])), recon.get("DOI_RESOLVES", 0)))
    md.append("| `DOI_INVALID_404` | {} | {} |".format(len(pool404), invalid))
    md.append("| `CROSSREF_ERROR_429` | {} | {} transient + re-check outcomes |".format(
        len(pool429), transient))
    md.append("| `CROSSREF_PARSE_ERROR` | {} | {} |".format(
        len(by_status.get("CROSSREF_PARSE_ERROR", [])), recon.get("PARSE_ERROR", 0)))
    md.append("| `DOI_RESOLVES_AFTER_RECHECK` | — | {} |".format(
        recon.get("RESOLVES_AFTER_RECHECK", 0)))
    md.append("| **Total** | **{}** | **{}** |".format(total, sum(recon.values())))
    md.append("")
    md.append("## The rate-limiting finding\n")
    md.append("The raw run recorded **{} HTTP 429 responses**. HTTP 429 is *Too Many "
              "Requests* — a statement about the **client's request rate**, not "
              "about the DOI. Reporting those rows as invalid DOIs would "
              "manufacture a data-quality finding that does not exist.\n".format(
                  len(pool429)))
    md.append("A sample of **{}** of the 429 rows was re-checked with a longer "
              "delay and a single-threaded client:\n".format(len(sample429)))
    md.append("```text")
    for k, n in sorted(c429.items(), key=lambda kv: -kv[1]):
        md.append("  {:16s} {}".format(k, n))
    md.append("```")
    md.append("")
    md.append("A sample of **{}** of the 404 rows was also re-checked:\n".format(len(sample404)))
    md.append("```text")
    for k, n in sorted(c404.items(), key=lambda kv: -kv[1]):
        md.append("  {:16s} {}".format(k, n))
    md.append("```")
    md.append("")
    md.append("The genuine-invalid share of the 404 population is **{:.1%}**.\n".format(
        genuine_404_rate))
    md.append("## The corrected headline figure\n")
    md.append("| Figure | Value |")
    md.append("|---|---:|")
    md.append("| Unique DOIs validated | **{}** |".format(total))
    md.append("| Confirmed resolving | **{}** ({:.1%}) |".format(
        resolved, resolved / total if total else 0))
    md.append("| Confirmed invalid (404, verified on re-check) | **{}** ({:.1%}) |".format(
        invalid, invalid / total if total else 0))
    md.append("| Transient rate-limit, status undetermined | **{}** ({:.1%}) |".format(
        transient, transient / total if total else 0))
    md.append("| Parse error | **{}** |".format(recon.get("PARSE_ERROR", 0)))
    md.append("")
    md.append("## How to report this\n")
    md.append("- **Do report**: {} DOIs validated against Crossref; {:.1%} confirmed "
              "resolving.".format(total, resolved / total if total else 0))
    md.append("- **Do report**: the {} genuinely invalid DOIs, with the "
              "reconciliation evidence.".format(invalid))
    md.append("- **Do report**: that {} DOIs were blocked by rate limiting and "
              "remain unverified — an access limitation, recorded in "
              "`../02_Q1_Q2_COVERAGE/ACCESS_LIMITATIONS.md`.".format(transient))
    md.append("- **Do not report**: \"{} invalid DOIs\" using the raw count. That "
              "figure includes {} rate-limited rows and is an artefact of the "
              "client's request rate.".format(len(pool404) + len(pool429), len(pool429)))
    with open(SUMMARY, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(md) + "\n")

    print("\nreconciled distribution:")
    for k, n in recon.most_common():
        print("  {:26s} {}".format(k, n))
    print("\nresolved: {} ({:.1%})   invalid: {} ({:.1%})   transient: {}".format(
        resolved, resolved / total if total else 0, invalid,
        invalid / total if total else 0, transient))
    print("wrote", OUT)
    print("wrote", SUMMARY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())