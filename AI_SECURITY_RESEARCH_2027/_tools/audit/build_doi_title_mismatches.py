"""Build DOI_TITLE_MISMATCHES.csv from the full-population cross-check.

`crosscheck_doi_titles.py` recorded the local title, the Crossref title and
the mismatch label for every DOI_RESOLVES row.  The mismatch file also needs
first_author / container_title / year, which the cross-check did not store,
so those are fetched here for the mismatching rows only (a few hundred
DOIs, so this is cheap).

Usage
-----
    py.exe _tools/audit/build_doi_title_mismatches.py
"""

from __future__ import annotations

import csv
import json
import os
import random
import sys
import time
import urllib.parse

import requests

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

PROJECT = "D:/NCKH/AI_SECURITY_RESEARCH_2027"
DB = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT", "03_LITERATURE_DATABASE")
MISMATCH_CSV = os.path.join(DB, "DOI_TITLE_MISMATCHES.csv")
CHECKPOINT = os.path.join(
    PROJECT, "_tools", "audit", "_cache", "doi_title_crosscheck.jsonl"
)

UA = "NCKH-Research-Audit/1.0 (mailto:doansensei1503@gmail.com)"
_SESSION = requests.Session()
_SESSION.headers.update({"User-Agent": UA, "Accept": "application/json"})


def first_author(msg: dict) -> str:
    authors = msg.get("author") or []
    if not authors:
        return ""
    a = authors[0]
    fam = (a.get("family") or "").strip()
    giv = (a.get("given") or "").strip()
    return f"{fam}, {giv}".strip(", ") if fam or giv else ""


def container_of(msg: dict) -> str:
    c = msg.get("container-title") or []
    return c[0] if c else ""


def year_of(msg: dict) -> str:
    for key in ("published-print", "published-online", "issued", "created"):
        part = msg.get(key)
        if isinstance(part, dict):
            dp = part.get("date-parts")
            if dp and dp[0] and dp[0][0]:
                return str(dp[0][0])
    return ""


def main() -> int:
    done = {}
    with open(CHECKPOINT, "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            rec = json.loads(line)
            done[rec["doi"]] = rec

    mism = [r for r in done.values() if r.get("mismatch_type")]
    print(f"cross-checked: {len(done)}  mismatches: {len(mism)}")

    cols = [
        "doi",
        "local_title",
        "crossref_title",
        "first_author",
        "container_title",
        "year",
        "mismatch_type",
    ]
    rows = []
    for i, r in enumerate(mism, 1):
        doi = r["doi"]
        author = container = year = ""
        try:
            resp = _SESSION.get(
                "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/.:;()"),
                timeout=40,
            )
            if resp.status_code == 200:
                msg = resp.json().get("message") or {}
                author = first_author(msg)
                container = container_of(msg)
                year = year_of(msg)
            else:
                print(f"  ! {doi} -> HTTP {resp.status_code}")
            time.sleep(0.35 + random.uniform(0, 0.1))
        except requests.RequestException as exc:
            print(f"  ! {doi} -> {type(exc).__name__}")
            time.sleep(1.5)

        rows.append(
            {
                "doi": doi,
                "local_title": r["local_title"],
                "crossref_title": r["crossref_title"],
                "first_author": author,
                "container_title": container,
                "year": year,
                "mismatch_type": r["mismatch_type"],
            }
        )
        if i % 50 == 0 or i == len(mism):
            print(f"  [{i}/{len(mism)}]", flush=True)

    with open(MISMATCH_CSV, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {MISMATCH_CSV}: {len(rows)} rows")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
