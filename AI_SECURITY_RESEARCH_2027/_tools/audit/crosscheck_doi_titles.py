"""FULL-POPULATION TITLE CROSS-CHECK.

`recheck_dois_rate_limited.py` could only compare titles for the DOIs it
re-queried (the 357 rate-limited rows).  A title-mismatch count drawn from
357 of 9520 DOIs would understate the audit, so this script re-queries
Crossref for EVERY row whose final status is DOI_RESOLVES and compares the
recorded title against the Crossref `title` field.

It is resumable: every DOI is appended to a JSONL checkpoint and skipped on
a restart.  It is single-threaded and rate-limited.

Usage
-----
    py.exe _tools/audit/crosscheck_doi_titles.py
    py.exe _tools/audit/crosscheck_doi_titles.py --limit 50
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import random
import re
import sys
import time
import urllib.parse
from datetime import datetime, timezone

import requests

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

PROJECT = "D:/NCKH/AI_SECURITY_RESEARCH_2027"
DB = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT", "03_LITERATURE_DATABASE")
REC_CSV = os.path.join(DB, "DOI_VERIFICATION_RECONCILED.csv")
MISMATCH_CSV = os.path.join(DB, "DOI_TITLE_MISMATCHES.csv")
CHECKPOINT = os.path.join(
    PROJECT, "_tools", "audit", "_cache", "doi_title_crosscheck.jsonl"
)

UA = "NCKH-Research-Audit/1.0 (mailto:doansensei1503@gmail.com)"
CROSSREF_W = "https://api.crossref.org/works/{doi}"
DELAY = 0.40
BACKOFF = [3.0, 8.0, 20.0, 45.0]
MAX_ATTEMPTS = len(BACKOFF) + 1
TIMEOUT = 40

_SESSION = requests.Session()
_SESSION.headers.update({"User-Agent": UA, "Accept": "application/json"})


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def norm_doi(d: str) -> str:
    d = (d or "").strip().lower()
    for pre in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/", "doi:"):
        if d.startswith(pre):
            d = d[len(pre):]
    return d.strip()


def _norm_title(t: str) -> str:
    """Lowercase, strip markup/entities/punctuation, collapse whitespace.

    Hyphens are REMOVED rather than turned into spaces: 'Non-Negative' and
    'Nonnegative' are the same word in publisher metadata and in local
    titles, and splitting them produced spurious mismatches.
    """
    t = (t or "").lower()
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"&[a-z]+;", " ", t)
    t = re.sub(r"[^a-z0-9]+", "", t)
    return t.strip()


def compare_titles(local: str, crossref_title: str) -> str:
    """Return '' if the titles agree, else a mismatch label."""
    lt, ct = _norm_title(local), _norm_title(crossref_title)
    if not lt and not ct:
        return ""
    if not lt or not ct:
        return "MISSING_TITLE"
    if lt == ct:
        return ""
    ltok = set(re.split(r"\W+", local.lower())) - {""}
    ctok = set(re.split(r"\W+", crossref_title.lower())) - {""}
    ltok = {w.replace("-", "") for w in ltok}
    ctok = {w.replace("-", "") for w in ctok}
    if ltok == ctok:
        return ""
    if ltok and ltok <= ctok:
        return "LOCAL_TITLE_SUBSET"
    if ctok and ctok <= ltok:
        return "CROSSREF_TITLE_SUBSET"
    inter = ltok & ctok
    if ltok and ctok and len(inter) / len(ltok | ctok) >= 0.75:
        return "MINOR_WORDING_DIFFERENCE"
    if inter:
        return "PARTIAL_OVERLAP"
    return "DIFFERENT_TITLE"


def query(doi: str) -> dict:
    url = CROSSREF_W.format(doi=urllib.parse.quote(doi, safe="/.:;()"))
    attempt = 0
    while attempt < MAX_ATTEMPTS:
        attempt += 1
        try:
            r = _SESSION.get(url, timeout=TIMEOUT, allow_redirects=True)
            code = r.status_code
        except requests.RequestException as exc:
            return {"state": "HTTP_ERROR", "http": 0, "msg": f"{type(exc).__name__}"}
        if code == 200:
            try:
                msg = r.json().get("message")
            except ValueError:
                return {"state": "PARSE_ERROR", "http": code, "msg": "json decode"}
            if not isinstance(msg, dict):
                return {"state": "PARSE_ERROR", "http": code, "msg": "not an object"}
            return {"state": "OK", "http": code, "msg": "", "message": msg}
        if code == 429:
            if attempt >= MAX_ATTEMPTS:
                return {"state": "RATE_LIMITED", "http": code, "msg": "429 exhausted"}
            time.sleep(BACKOFF[min(attempt - 1, len(BACKOFF) - 1)] + random.uniform(0, 0.4))
            continue
        return {"state": "HTTP_ERROR", "http": code, "msg": f"status {code}"}
    return {"state": "HTTP_ERROR", "http": 0, "msg": "exhausted"}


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
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    with open(REC_CSV, "r", encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    print(f"rows: {len(rows)}")

    targets = [r for r in rows if (r.get("doi_status") or "").strip() == "DOI_RESOLVES"]
    print(f"DOI_RESOLVES rows to cross-check: {len(targets)}")

    done = load_checkpoint()
    print(f"checkpoint entries replayed: {len(done)}")

    todo = [r for r in targets if norm_doi(r["doi"]) not in done]
    if args.limit:
        todo = todo[: args.limit]
    print(f"to query now: {len(todo)}")

    processed = 0
    for idx, r in enumerate(todo, 1):
        doi = norm_doi(r["doi"])
        res = query(doi)
        time.sleep(DELAY + random.uniform(0, 0.15))

        msg = res.get("message") or {}
        cr_title = ""
        if isinstance(msg, dict):
            tl = msg.get("title") or []
            cr_title = tl[0] if tl else ""
        mismatch = compare_titles(r.get("title", ""), cr_title)

        rec = {
            "doi": doi,
            "local_title": r.get("title", ""),
            "crossref_title": cr_title,
            "crossref_state": res["state"],
            "crossref_http": res["http"],
            "mismatch_type": mismatch,
            "checked_utc": now_iso(),
        }
        os.makedirs(os.path.dirname(CHECKPOINT), exist_ok=True)
        with open(CHECKPOINT, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
            fh.flush()
        done[doi] = rec
        processed += 1
        if processed % 250 == 0 or idx == len(todo):
            print(f"[{idx}/{len(todo)}] processed={processed}", flush=True)

    print(f"done this run: {processed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
