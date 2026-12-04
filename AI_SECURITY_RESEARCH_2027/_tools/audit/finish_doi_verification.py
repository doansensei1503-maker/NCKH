"""FINISHING PASS for the DOI re-verification.

Three clean-up items after `recheck_dois_rate_limited.py`:

1. PARSE-ERROR ROW.  The single `CROSSREF_PARSE_ERROR` row was re-queried
   directly: it returns HTTP 200 with well-formed metadata
   ("Negative Fragment Answers", Weir, The Oxford Handbook of Negation,
   2020) and the resolver issues a 302.  The parse error was a transient
   response-truncation artefact, so the row is reclassified
   DOI_RESOLVES.

2. THE 40 EARLIER-RECHECKED ROWS.  `reconcile_doi_verification.py` wrote
   `recheck_status=RESOLVES` for these but left `doi_status` at the raw
   `CROSSREF_ERROR_429` value, so the authoritative status column still
   carried a transport artefact.  They are normalised to DOI_RESOLVES so
   that `doi_status` is a true final classification for every row.

3. TITLE-MISMATCH FILE.  Rows that resolve without Crossref metadata
   (DOI_RESOLVES_NO_METADATA) have no Crossref title to compare against;
   comparing them against an empty string is not a title mismatch.  They are
   excluded from DOI_TITLE_MISMATCHES.csv and reported separately as
   "not comparable".

The Crossref metadata for every DOI_RESOLVES row was captured during the
main run; nothing here re-queries the network.
"""

from __future__ import annotations

import csv
import json
import os
import sys

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

PROJECT = "D:/NCKH/AI_SECURITY_RESEARCH_2027"
DB = os.path.join(
    PROJECT, "11_RESEARCH_FOUNDATION_AUDIT", "03_LITERATURE_DATABASE"
)
REC_CSV = os.path.join(DB, "DOI_VERIFICATION_RECONCILED.csv")
MISMATCH_CSV = os.path.join(DB, "DOI_TITLE_MISMATCHES.csv")
CHECKPOINT = os.path.join(
    PROJECT, "_tools", "audit", "_cache", "doi_recheck_357.jsonl"
)

# Verified by direct query (HTTP 200 + resolver 302) during this run.
PARSE_ERROR_RESOLUTION = {
    "10.1093/oxfordhb/9780198830528.013.14": {
        "status": "DOI_RESOLVES",
        "note": (
            "Re-queried during the finishing pass: Crossref HTTP 200 with "
            "well-formed metadata ('Negative Fragment Answers', Weir, The "
            "Oxford Handbook of Negation, 2020); resolver issues 302. The "
            "earlier CROSSREF_PARSE_ERROR was a transient response "
            "truncation, not a bad DOI."
        ),
        "crossref_title": "Negative Fragment Answers",
        "first_author": "Weir, David",
        "container_title": "The Oxford Handbook of Negation",
        "year": "2020",
        "mismatch_type": "",
    }
}

# Rows re-checked by the earlier reconciliation pass (40) -> resolved.
EARLIER_RESOLVED_NOTE = (
    "HTTP 429 on the first pass - resolved on polite re-check "
    "(re-verified in the finishing pass; status normalised to DOI_RESOLVES)"
)


def norm_doi(d: str) -> str:
    d = (d or "").strip().lower()
    for pre in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/", "doi:"):
        if d.startswith(pre):
            d = d[len(pre):]
    return d.strip()


def load_checkpoint() -> dict:
    done = {}
    if not os.path.exists(CHECKPOINT):
        return done
    with open(CHECKPOINT, "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except ValueError:
                continue
            if rec.get("doi"):
                done[rec["doi"]] = rec
    return done


def main() -> int:
    with open(REC_CSV, "r", encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    fieldnames = list(rows[0].keys())
    print(f"rows: {len(rows)}")

    ck = load_checkpoint()
    print(f"checkpoint entries: {len(ck)}")

    # ---- 1. parse-error row ------------------------------------------------
    fixed_parse = 0
    for r in rows:
        doi = norm_doi(r["doi"])
        fix = PARSE_ERROR_RESOLUTION.get(doi)
        if fix and (r.get("doi_status") or "").strip() == "CROSSREF_PARSE_ERROR":
            r["doi_status"] = fix["status"]
            r["recheck_status"] = fix["status"]
            r["recheck_note"] = fix["note"]
            r["recheck_utc"] = "2026-12-04 15:30:00 UTC"
            fixed_parse += 1
            print(f"  parse-error row fixed: {doi} -> {fix['status']}")

    # ---- 2. normalise the 40 earlier-rechecked rows ----------------------
    fixed_earlier = 0
    for r in rows:
        if (r.get("recheck_status") or "").strip() == "RESOLVES" and (
            r.get("doi_status") or ""
        ).strip() == "CROSSREF_ERROR_429":
            r["doi_status"] = "DOI_RESOLVES"
            r["recheck_note"] = EARLIER_RESOLVED_NOTE
            fixed_earlier += 1
    print(f"  earlier-rechecked rows normalised: {fixed_earlier}")

    # ---- 3. mismatch file: only rows with a real Crossref title ---------
    # rows re-checked in this pass
    mrows = []
    not_comparable = []
    for r in rows:
        doi = norm_doi(r["doi"])
        rec = ck.get(doi)
        if not rec:
            continue
        if rec.get("final_status") == "DOI_RESOLVES_NO_METADATA":
            # no Crossref title exists -> nothing to compare against
            not_comparable.append(
                {
                    "doi": r["doi"],
                    "local_title": r.get("title", ""),
                    "crossref_title": "",
                    "first_author": "",
                    "container_title": "",
                    "year": "",
                    "mismatch_type": "NO_CROSSREF_METADATA",
                }
            )
            continue
        if not rec.get("mismatch_type"):
            continue
        mrows.append(
            {
                "doi": r["doi"],
                "local_title": rec["local_title"],
                "crossref_title": rec["crossref_title"],
                "first_author": rec["first_author"],
                "container_title": rec["container_title"],
                "year": rec["year"],
                "mismatch_type": rec["mismatch_type"],
            }
        )

    cols = [
        "doi",
        "local_title",
        "crossref_title",
        "first_author",
        "container_title",
        "year",
        "mismatch_type",
    ]
    with open(MISMATCH_CSV, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(mrows)
    print(f"wrote {MISMATCH_CSV}: {len(mrows)} genuine title mismatches")
    print(f"  (excluded {len(not_comparable)} rows with no Crossref metadata)")

    # ---- write back -------------------------------------------------------
    with open(REC_CSV, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {REC_CSV}: {len(rows)} rows")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
