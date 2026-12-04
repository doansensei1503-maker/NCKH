"""PHASE 8b -- RE-VERIFY THE CROSSREF-RATE-LIMITED DOI POPULATION.

The first validation pass (`verify_dois.py`) hit HTTP 429 from Crossref on
397 rows. HTTP 429 is a statement about the CLIENT's request rate, not about
the DOI: those rows were left undetermined, and 40 of them were later
re-checked successfully by `reconcile_doi_verification.py`.

This script re-checks the REMAINING 357 rate-limited DOIs (and optionally
confirms the 942 DOI_INVALID_404 rows are still invalid) so that the final
reconciled table carries a real classification for every row instead of a
transport artefact.

Design constraints
------------------
* SINGLE-THREADED.  No concurrency.  One request at a time.
* Exponential backoff with jitter on 429, targeting ~1 request / 1.6 s.
* RESUMABLE.  Every attempt is appended to a JSONL checkpoint; on start the
  checkpoint is replayed and already-attempted DOIs are skipped.
* TWO INDEPENDENT SIGNALS per DOI:
    1. Crossref metadata   -> https://api.crossref.org/works/{doi}
    2. DOI resolver        -> https://doi.org/{doi}
  The resolver is what proves the DOI is *registered with a registration
  agency*; Crossref is what proves *metadata exists*.  A DOI can have
  Crossref metadata but no publisher landing page, and vice versa.
* The resolver answer is judged on the REDIRECT CHAIN, not on the final
  status code: doi.org answers 302 -> publisher, and many publishers then
  answer 403 to non-browser clients (bot blocking).  A 403 reached *after*
  a redirect still means the DOI is registered; a 404 with no redirect at
  all means it is not.

Usage
-----
    py.exe _tools/audit/recheck_dois_rate_limited.py
    py.exe _tools/audit/recheck_dois_rate_limited.py --also-invalid
    py.exe _tools/audit/recheck_dois_rate_limited.py --limit 25   # smoke test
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

REPO = "D:/NCKH"
PROJECT = os.path.join(REPO, "AI_SECURITY_RESEARCH_2027")
DB = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT", "03_LITERATURE_DATABASE")
RAW_CSV = os.path.join(DB, "DOI_VERIFICATION.csv")
REC_CSV = os.path.join(DB, "DOI_VERIFICATION_RECONCILED.csv")
MISMATCH_CSV = os.path.join(DB, "DOI_TITLE_MISMATCHES.csv")
CHECKPOINT = os.path.join(
    PROJECT, "_tools", "audit", "_cache", "doi_recheck_357.jsonl"
)
PREFIX_CACHE = os.path.join(
    PROJECT, "_tools", "audit", "_cache", "crossref_prefixes.json"
)

UA = "NCKH-Research-Audit/1.0 (mailto:doansensei1503@gmail.com)"
EMAIL = "doansensei1503@gmail.com"

CROSSREF_W = "https://api.crossref.org/works/{doi}"
CROSSREF_PREFIX = "https://api.crossref.org/prefixes/{prefix}"
RESOLVER = "https://doi.org/{doi}"

# ~1 request / 1.6 s baseline; jitter on top.
BASE_DELAY = 1.6
JITTER = 0.45
# Backoff ladder for HTTP 429 (seconds).  The final rung is the final answer.
BACKOFF_LADDER = [3.0, 8.0, 20.0, 45.0]
MAX_ATTEMPTS_PER_SIGNAL = len(BACKOFF_LADDER) + 1

TIMEOUT = 40

# ---------------------------------------------------------------- statuses
DOI_RESOLVES = "DOI_RESOLVES"
DOI_INVALID_404 = "DOI_INVALID_404"
DOI_RESOLVES_NO_METADATA = "DOI_RESOLVES_NO_METADATA"
ACCESS_LIMITED = "ACCESS_LIMITED"
RATE_LIMITED = "RATE_LIMITED"
PARSE_ERROR = "PARSE_ERROR"
HTTP_ERROR = "HTTP_ERROR"

VALID_STATUSES = {
    DOI_RESOLVES,
    DOI_INVALID_404,
    DOI_RESOLVES_NO_METADATA,
    ACCESS_LIMITED,
    RATE_LIMITED,
    PARSE_ERROR,
    HTTP_ERROR,
}

_SESSION = requests.Session()
_SESSION.headers.update(
    {
        "User-Agent": UA,
        "Accept": "application/json, text/html;q=0.8, */*;q=0.5",
    }
)


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def norm_doi(d: str) -> str:
    d = (d or "").strip().lower()
    for pre in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/", "doi:"):
        if d.startswith(pre):
            d = d[len(pre):]
    return d.strip()


def doi_prefix(doi: str) -> str:
    """'10.1145/abc' -> '10.1145'."""
    doi = norm_doi(doi)
    if "/" in doi:
        return doi.split("/", 1)[0]
    if "." in doi:
        return doi.split(".", 1)[0] + "." + doi.split(".", 1)[1]
    return doi


def sleep_base() -> None:
    time.sleep(BASE_DELAY + random.uniform(0, JITTER))


# ------------------------------------------------------------------ crossref
def query_crossref(doi: str) -> dict:
    """Return {'status', 'http', 'msg', 'message'} for one DOI."""
    url = CROSSREF_W.format(doi=urllib.parse.quote(doi, safe="/.:;()"))
    attempt = 0
    while attempt < MAX_ATTEMPTS_PER_SIGNAL:
        attempt += 1
        try:
            r = _SESSION.get(url, timeout=TIMEOUT, allow_redirects=True)
            code = r.status_code
        except requests.RequestException as exc:
            return {
                "status": HTTP_ERROR,
                "http": 0,
                "msg": f"transport: {type(exc).__name__}: {exc}"[:200],
                "message": None,
            }
        if code == 200:
            try:
                payload = r.json()
                msg = payload.get("message")
            except (ValueError, json.JSONDecodeError) as exc:
                return {
                    "status": PARSE_ERROR,
                    "http": code,
                    "msg": f"json decode failed: {exc}"[:200],
                    "message": None,
                }
            if not isinstance(msg, dict):
                return {
                    "status": PARSE_ERROR,
                    "http": code,
                    "msg": "message field is not an object",
                    "message": None,
                }
            return {"status": "OK", "http": code, "msg": "", "message": msg}
        if code == 429:
            if attempt >= MAX_ATTEMPTS_PER_SIGNAL:
                return {
                    "status": RATE_LIMITED,
                    "http": code,
                    "msg": f"429 after {attempt} attempts",
                    "message": None,
                }
            wait = BACKOFF_LADDER[min(attempt - 1, len(BACKOFF_LADDER) - 1)]
            time.sleep(wait + random.uniform(0, JITTER))
            continue
        if code == 404:
            return {"status": "NOT_FOUND", "http": code, "msg": "", "message": None}
        if code in (401, 403):
            return {"status": ACCESS_LIMITED, "http": code, "msg": "", "message": None}
        return {
            "status": HTTP_ERROR,
            "http": code,
            "msg": f"unexpected status {code}",
            "message": None,
        }
    return {"status": HTTP_ERROR, "http": 0, "msg": "loop exhausted", "message": None}


# ------------------------------------------------------------------ resolver
def query_resolver(doi: str) -> dict:
    """Query the DOI resolver; classify on the redirect chain.

    doi.org answers 302 -> publisher for a REGISTERED doi, and 404 with no
    redirect for an unregistered one.  The publisher's final status may be
    403 (bot blocking) -- that is still a registered DOI, so it is folded
    into 'redirected'.

    Two request shapes are used, in this order:

    1. FIRST HOP (`allow_redirects=False`).  The 302 + Location header is
       the authoritative proof that the DOI is registered with a
       registration agency.  It is also the only shape that cannot fail:
       following the redirect chain reaches third-party publishers that
       reset or abort connections (RemoteDisconnected), which would
       otherwise be misreported as an indeterminate HTTP_ERROR.
    2. FOLLOWED CHAIN (`allow_redirects=True`), used only when the first
       hop gave no verdict, to confirm the landing page exists.
    """
    url = RESOLVER.format(doi=urllib.parse.quote(doi, safe="/.:;()"))

    # ---- attempt 1: first hop, no redirect following ------------------
    attempt = 0
    first_hop = None
    while attempt < MAX_ATTEMPTS_PER_SIGNAL:
        attempt += 1
        try:
            r = _SESSION.head(url, timeout=TIMEOUT, allow_redirects=False)
            code = r.status_code
        except requests.RequestException as exc:
            first_hop = {
                "status": HTTP_ERROR,
                "http": 0,
                "redirected": False,
                "final_url": "",
                "msg": f"transport: {type(exc).__name__}: {exc}"[:200],
            }
            break
        if code == 429:
            if attempt >= MAX_ATTEMPTS_PER_SIGNAL:
                first_hop = {
                    "status": RATE_LIMITED,
                    "http": code,
                    "redirected": False,
                    "final_url": "",
                    "msg": f"429 after {attempt} attempts",
                }
                break
            wait = BACKOFF_LADDER[min(attempt - 1, len(BACKOFF_LADDER) - 1)]
            time.sleep(wait + random.uniform(0, JITTER))
            continue
        if code in (301, 302, 303, 307, 308):
            first_hop = {
                "status": "RESOLVED",
                "http": code,
                "redirected": True,
                "final_url": r.headers.get("Location", ""),
                "msg": "first hop redirect",
            }
            break
        if code == 404:
            first_hop = {
                "status": "NOT_FOUND",
                "http": code,
                "redirected": False,
                "final_url": "",
                "msg": "first hop 404, no redirect",
            }
            break
        first_hop = {
            "status": "UNRESOLVED",
            "http": code,
            "redirected": False,
            "final_url": "",
            "msg": f"first hop status {code}",
        }
        break

    if first_hop and first_hop["status"] in ("RESOLVED", "NOT_FOUND", "RATE_LIMITED"):
        return first_hop

    # ---- attempt 2: follow the chain to confirm the landing page ------
    attempt = 0
    while attempt < MAX_ATTEMPTS_PER_SIGNAL:
        attempt += 1
        try:
            r = _SESSION.head(url, timeout=TIMEOUT, allow_redirects=True)
            code = r.status_code
            history = [h.status_code for h in r.history]
            final = r.url
        except requests.RequestException as exc:
            # The first hop already gave us the registration verdict; a
            # broken publisher chain is not a DOI-level failure.
            if first_hop and first_hop["status"] == "UNRESOLVED":
                return {
                    "status": HTTP_ERROR,
                    "http": 0,
                    "redirected": False,
                    "final_url": "",
                    "msg": f"transport: {type(exc).__name__}: {exc}"[:200],
                }
            return {
                "status": "RESOLVED" if first_hop and first_hop["redirected"] else HTTP_ERROR,
                "http": 0,
                "redirected": bool(first_hop and first_hop.get("redirected")),
                "final_url": (first_hop or {}).get("final_url", ""),
                "msg": f"publisher chain failed ({type(exc).__name__}); "
                f"first-hop verdict retained",
            }
        if code == 429:
            if attempt >= MAX_ATTEMPTS_PER_SIGNAL:
                return {
                    "status": RATE_LIMITED,
                    "http": code,
                    "redirected": False,
                    "final_url": "",
                    "msg": f"429 after {attempt} attempts",
                }
            wait = BACKOFF_LADDER[min(attempt - 1, len(BACKOFF_LADDER) - 1)]
            time.sleep(wait + random.uniform(0, JITTER))
            continue
        redirected = bool(history) or (code in (301, 302, 303, 307, 308))
        if code == 404 and not redirected:
            return {
                "status": "NOT_FOUND",
                "http": code,
                "redirected": False,
                "final_url": final,
                "msg": "",
            }
        if redirected or code == 200:
            return {
                "status": "RESOLVED",
                "http": code,
                "redirected": True,
                "final_url": final,
                "msg": f"chain={history}",
            }
        if code in (401, 403):
            return {
                "status": ACCESS_LIMITED,
                "http": code,
                "redirected": False,
                "final_url": final,
                "msg": "403 without redirect",
            }
        return {
            "status": HTTP_ERROR,
            "http": code,
            "redirected": False,
            "final_url": final,
            "msg": f"unexpected status {code}",
        }
    if first_hop and first_hop["status"] == "UNRESOLVED":
        return first_hop
    return {
        "status": HTTP_ERROR,
        "http": 0,
        "redirected": False,
        "final_url": "",
        "msg": "loop exhausted",
    }


# ------------------------------------------------------------------- prefixes
def load_prefixes(prefixes: list[str]) -> dict:
    """Map prefix -> {'registered': bool, 'name': str, 'member': str}."""
    cache = {}
    if os.path.exists(PREFIX_CACHE):
        try:
            with open(PREFIX_CACHE, "r", encoding="utf-8") as fh:
                cache = json.load(fh)
        except (OSError, ValueError):
            cache = {}

    out = {}
    todo = [p for p in prefixes if p not in cache]
    for i, p in enumerate(todo, 1):
        try:
            r = _SESSION.get(CROSSREF_PREFIX.format(prefix=p), timeout=TIMEOUT)
            if r.status_code == 200:
                try:
                    msg = r.json().get("message") or {}
                    cache[p] = {
                        "registered": True,
                        "name": msg.get("name", ""),
                        "member": msg.get("member", ""),
                    }
                except (ValueError, json.JSONDecodeError):
                    cache[p] = {"registered": None, "name": "", "member": ""}
            elif r.status_code == 404:
                cache[p] = {"registered": False, "name": "", "member": ""}
            elif r.status_code in (401, 403):
                cache[p] = {"registered": None, "name": "", "member": ""}
            else:
                cache[p] = {"registered": None, "name": "", "member": ""}
        except requests.RequestException:
            cache[p] = {"registered": None, "name": "", "member": ""}
        print(
            f"  prefix {i}/{len(todo)} {p} -> "
            f"{cache[p]['registered']} {cache[p]['name'][:40]}",
            flush=True,
        )
        sleep_base()

    try:
        with open(PREFIX_CACHE, "w", encoding="utf-8") as fh:
            json.dump(cache, fh, ensure_ascii=False, indent=1)
    except OSError:
        pass

    for p in prefixes:
        out[p] = cache.get(p, {"registered": None, "name": "", "member": ""})
    return out


# --------------------------------------------------------------- title match
def _norm_title(t: str) -> str:
    t = (t or "").lower()
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"&[a-z]+;", " ", t)
    t = re.sub(r"[^a-z0-9]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def _tokens(t: str) -> set:
    return set(_norm_title(t).split())


def compare_titles(local: str, crossref_title: str) -> str:
    """Return '' if titles agree, else a mismatch label."""
    lt, ct = _norm_title(local), _norm_title(crossref_title)
    if not lt and not ct:
        return ""
    if not lt or not ct:
        return "MISSING_TITLE"
    if lt == ct:
        return ""
    ltok, ctok = set(lt.split()), set(ct.split())
    if ltok == ctok:
        return ""
    # containment: one title is a subset of the other's tokens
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


# ------------------------------------------------------------------ classify
def classify(cr: dict, rs: dict) -> tuple[str, str]:
    """Fold the two signals into exactly one final status + a note."""
    cr_ok = cr["status"] == "OK" and isinstance(cr.get("message"), dict)
    rs_ok = rs["status"] == "RESOLVED"
    rs_404 = rs["status"] == "NOT_FOUND"

    if cr_ok and rs_ok:
        return DOI_RESOLVES, "Crossref metadata present and DOI resolver redirects"
    if cr_ok and rs_404:
        # Metadata exists at Crossref but the resolver does not know the DOI:
        # registered with Crossref, not (yet) registered with the agency.
        return (
            DOI_RESOLVES,
            "Crossref metadata present; resolver returned 404 (Crossref-registered only)",
        )
    if cr_ok:
        # metadata exists, resolver inconclusive (429/5xx/transport)
        return (
            DOI_RESOLVES,
            f"Crossref metadata present; resolver signal indeterminate ({rs['status']}/HTTP {rs['http']})",
        )
    if not cr_ok and rs_ok:
        # resolver redirects to a landing page but Crossref has no record
        return (
            DOI_RESOLVES_NO_METADATA,
            "DOI resolver redirects to a landing page; no Crossref metadata record",
        )
    if not cr_ok and rs_404:
        return (
            DOI_INVALID_404,
            "Neither Crossref nor the DOI resolver knows this DOI",
        )
    if cr["status"] == ACCESS_LIMITED or rs["status"] == ACCESS_LIMITED:
        return (
            ACCESS_LIMITED,
            f"HTTP 401/403 (Crossref {cr['http']}, resolver {rs['http']}) - exists but not freely resolvable",
        )
    if cr["status"] == RATE_LIMITED or rs["status"] == RATE_LIMITED:
        return (
            RATE_LIMITED,
            f"Still rate-limited after the full backoff sequence (Crossref {cr['http']}, resolver {rs['http']})",
        )
    if cr["status"] == PARSE_ERROR or rs["status"] == PARSE_ERROR:
        return (
            PARSE_ERROR,
            f"Malformed response (Crossref {cr['status']}: {cr.get('msg','')[:120]})",
        )
    return (
        HTTP_ERROR,
        f"HTTP error (Crossref {cr['http']} {cr.get('msg','')[:80]}; resolver {rs['http']} {rs.get('msg','')[:80]})",
    )


# ---------------------------------------------------------------- checkpoint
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
            d = rec.get("doi")
            if d:
                done[d] = rec
    return done


def append_checkpoint(rec: dict) -> None:
    os.makedirs(os.path.dirname(CHECKPOINT), exist_ok=True)
    with open(CHECKPOINT, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        fh.flush()


# ---------------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--also-invalid",
        action="store_true",
        help="also re-check the DOI_INVALID_404 population",
    )
    ap.add_argument("--limit", type=int, default=0, help="stop after N DOIs")
    ap.add_argument(
        "--retry-indeterminate",
        action="store_true",
        help="re-probe checkpointed DOIs whose resolver/crossref signal was "
        "indeterminate (transport error)",
    )
    ap.add_argument(
        "--no-invalid",
        action="store_true",
        help="skip the invalid population entirely",
    )
    args = ap.parse_args()

    with open(REC_CSV, "r", encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    fieldnames = list(rows[0].keys())
    print(f"reconciled rows: {len(rows)}")

    targets = []
    invalid_rows = []
    for r in rows:
        st = (r.get("doi_status") or "").strip()
        rc = (r.get("reconciliation") or "").strip()
        recheck = (r.get("recheck_status") or "").strip()
        if st == "CROSSREF_ERROR_429" and rc == "TRANSIENT_RATE_LIMIT" and not recheck:
            targets.append(r)
        elif st == "DOI_INVALID_404" and not recheck:
            invalid_rows.append(r)

    print(f"rate-limited targets: {len(targets)}")
    print(f"invalid (not yet re-checked): {len(invalid_rows)}")

    done = load_checkpoint()
    print(f"checkpoint entries replayed: {len(done)}")

    todo = list(targets)
    if args.also_invalid or args.no_invalid is False:
        if args.also_invalid:
            todo += invalid_rows
    if args.limit:
        todo = todo[: args.limit]

    # --retry-indeterminate: re-probe only the checkpointed DOIs whose
    # resolver signal was indeterminate (transport error / HTTP 0), so a
    # transient network fault never survives as the final verdict.
    if args.retry_indeterminate:
        retry_dois = {
            d
            for d, rec in done.items()
            if rec.get("resolver_http") == 0
            or rec.get("resolver_state") in ("HTTP_ERROR", "UNRESOLVED")
            or rec.get("crossref_state") in ("HTTP_ERROR", "PARSE_ERROR")
        }
        todo = [r for r in rows if norm_doi(r["doi"]) in retry_dois]
        # drop them from `done` so they are re-probed and re-appended
        for d in retry_dois:
            done.pop(d, None)
        print(f"retry-indeterminate: re-probing {len(todo)} DOIs")

    if not todo:
        print("nothing to do")
        return 0

    # prefix registry
    prefixes = sorted({doi_prefix(r["doi"]) for r in todo})
    print(f"distinct prefixes: {len(prefixes)}")
    pref_info = load_prefixes(prefixes)

    processed = 0
    for idx, r in enumerate(todo, 1):
        doi = norm_doi(r["doi"])
        if doi in done:
            continue
        pref = doi_prefix(doi)
        pinfo = pref_info.get(pref, {"registered": None, "name": "", "member": ""})

        cr = query_crossref(doi)
        sleep_base()
        rs = query_resolver(doi)
        sleep_base()

        status, note = classify(cr, rs)
        msg = cr.get("message") or {}
        cr_title = ""
        if isinstance(msg, dict):
            tl = msg.get("title") or []
            cr_title = tl[0] if tl else ""
        mismatch = compare_titles(r.get("title", ""), cr_title)

        rec = {
            "doi": doi,
            "local_title": r.get("title", ""),
            "crossref_title": cr_title,
            "first_author": first_author(msg) if isinstance(msg, dict) else "",
            "container_title": container_of(msg) if isinstance(msg, dict) else "",
            "year": year_of(msg) if isinstance(msg, dict) else "",
            "mismatch_type": mismatch,
            "final_status": status,
            "note": note,
            "crossref_http": cr["http"],
            "crossref_state": cr["status"],
            "resolver_http": rs["http"],
            "resolver_state": rs["status"],
            "resolver_redirected": bool(rs.get("redirected")),
            "resolver_final_url": rs.get("final_url", ""),
            "prefix": pref,
            "prefix_registered": pinfo.get("registered"),
            "prefix_name": pinfo.get("name", ""),
            "checked_utc": now_iso(),
        }
        append_checkpoint(rec)
        done[doi] = rec
        processed += 1
        if processed % 25 == 0 or idx == len(todo):
            print(
                f"[{idx}/{len(todo)}] processed={processed} "
                f"last={status} {doi}",
                flush=True,
            )

    # ------------------------------------------------------------- write back
    for r in rows:
        doi = norm_doi(r["doi"])
        rec = done.get(doi)
        if not rec:
            continue
        r["doi_status"] = rec["final_status"]
        r["recheck_status"] = rec["final_status"]
        r["recheck_note"] = rec["note"]
        r["recheck_utc"] = rec["checked_utc"]

    for col in ("recheck_utc",):
        if col not in fieldnames:
            fieldnames.append(col)

    with open(REC_CSV, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {REC_CSV} ({len(rows)} rows)")

    # ------------------------------------------------------ title mismatches
    mrows = []
    for r in rows:
        doi = norm_doi(r["doi"])
        rec = done.get(doi)
        if not rec or not rec.get("mismatch_type"):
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
    with open(MISMATCH_CSV, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(
            fh,
            fieldnames=[
                "doi",
                "local_title",
                "crossref_title",
                "first_author",
                "container_title",
                "year",
                "mismatch_type",
            ],
        )
        w.writeheader()
        w.writerows(mrows)
    print(f"wrote {MISMATCH_CSV} ({len(mrows)} mismatches)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
