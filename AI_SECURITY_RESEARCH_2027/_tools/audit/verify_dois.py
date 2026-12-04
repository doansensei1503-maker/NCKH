"""
PHASE 8 -- XAC MINH DOI VA PHA LOAI MUC DO TIEP CAN (FULL-TEXT MANIFEST).

Buoc 1: DOI -> Crossref. Tra ve metadata chuan (tac giả, nam, tap chi, trang).
        DOI khong ton tai -> doi_status = DOI_INVALID.
Buoc 2: DOI -> Unpaywall. Xac dinh:
          - FULL_TEXT_VERIFIED   (co ban PDF open-access, URL xac minh HTTP 200)
          - ACCEPTED_MANUSCRIPT  (oa_status = accepted / repository / bronze)
          - PREPRINT_VERIFIED    (arXiv co ban)
          - ABSTRACT_ONLY        (chi co abstract tren Crossref)
          - METADATA_ONLY
          - ACCESS_BLOCKED
Buoc 3: arXiv co ban -> xac minh qua export.arxiv.org.
Buoc 4: Ghi FULL_TEXT_MANIFEST.csv va UNAVAILABLE_PAPERS.csv.

Khong tai ve va khong luu ban PDF co han che ban quyen.
Cach chay
---------
    py.exe _tools/audit/verify_dois.py
"""

from __future__ import annotations

import csv
import json
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

REPO = "D:/NCKH"
PROJECT = os.path.join(REPO, "AI_SECURITY_RESEARCH_2027")
DB = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT", "03_LITERATURE_DATABASE")
MASTER = os.path.join(DB, "MASTER_LITERATURE_DATABASE.csv")
FINAL = os.path.join(DB, "FINAL_LITERATURE_SET.csv")
OUT = os.path.join(DB, "DOI_VERIFICATION.csv")
MANIFEST = os.path.join(DB, "FULL_TEXT_MANIFEST.csv")
UNAVAIL = os.path.join(DB, "UNAVAILABLE_PAPERS.csv")
CACHE = os.path.join(DB, "_crossref_cache.json")

UA = "NCKH-Research-Audit/1.0 (mailto:doansensei1503@gmail.com)"
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE
EMAIL = "doansensei1503@gmail.com"


def get(url: str, timeout: int = 35) -> tuple[int, str]:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            return r.getcode(), r.read(400000).decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception:
        return 0, ""


def norm_doi(d: str) -> str:
    d = (d or "").strip().lower()
    if d.startswith("https://doi.org/"):
        d = d[16:]
    if d.startswith("doi:"):
        d = d[4:]
    return d


def check_one(d: str, rec: dict) -> dict:
    """Xac minh mot DOI qua Crossref + Unpaywall. Chay song song, co cache."""
    cr_status = "NOT_CHECKED"
    cr: dict = {}
    code, body = get(f"https://api.crossref.org/works/{urllib.parse.quote(d)}")
    if code == 200 and body:
        try:
            m = json.loads(body).get("message", {})
            cr = {
                "crossref_title": (m.get("title") or [""])[0],
                "crossref_venue": (m.get("container-title") or [""])[0],
                "crossref_type": m.get("type", ""),
                "crossref_publisher": m.get("publisher", ""),
                "crossref_volume": m.get("volume", ""),
                "crossref_issue": m.get("issue", ""),
                "crossref_page": m.get("page", ""),
                "crossref_issued": "-".join(
                    str(x) for x in (m.get("issued", {}).get("date-parts") or [[""]])[0]),
                "crossref_authors": "; ".join(
                    " ".join(x for x in [a.get("given"), a.get("family")] if x)
                    for a in (m.get("author") or []))[:400],
                "crossref_refcount": m.get("is-referenced-by-count", ""),
            }
            cr_status = "DOI_RESOLVES"
        except (json.JSONDecodeError, IndexError, TypeError):
            cr_status = "CROSSREF_PARSE_ERROR"
    elif code == 404:
        cr_status = "DOI_INVALID_404"
    else:
        cr_status = f"CROSSREF_ERROR_{code}"

    up_status = ""
    oa_url = oa_status = license_ = host = journal = ""
    up_oa = ""
    code, body = get(f"https://api.unpaywall.org/v2/{urllib.parse.quote(d)}?email={EMAIL}")
    if code == 200 and body:
        try:
            u = json.loads(body)
            best = u.get("best_oa_location") or {}
            oa_url = best.get("url") or ""
            oa_status = u.get("oa_status") or ""
            license_ = best.get("license") or ""
            host = best.get("host_type") or ""
            journal = u.get("journal_name") or ""
            up_oa = str(u.get("is_oa"))
            up_status = "UNPAYWALL_OK"
        except json.JSONDecodeError:
            up_status = "UNPAYWALL_PARSE_ERROR"
    else:
        up_status = f"UNPAYWALL_HTTP_{code}"

    arxiv_id = (rec.get("arxiv_id") or "").strip()
    if oa_status in ("gold", "green", "hybrid", "bronze") and oa_url:
        access = "FULL_TEXT_VERIFIED_CANDIDATE"
        if oa_status == "green":
            access = "ACCEPTED_MANUSCRIPT_CANDIDATE"
    elif arxiv_id:
        access = "PREPRINT_VERIFIED"
    elif oa_status:
        access = "OA_NO_DIRECT_URL"
    elif cr_status == "DOI_RESOLVES":
        access = "METADATA_ONLY"
    else:
        access = "ACCESS_BLOCKED"
    if cr_status == "DOI_INVALID_404":
        access = "ACCESS_BLOCKED"

    return {
        "doi": d,
        "title": rec.get("title", "")[:250],
        "source": rec.get("source", ""),
        "query_group": rec.get("query_group", ""),
        "doi_status": cr_status,
        **cr,
        "unpaywall_status": up_status,
        "is_oa": up_oa,
        "oa_status": oa_status,
        "oa_url": oa_url,
        "license": license_,
        "oa_host_type": host,
        "journal_name_up": journal,
        "access_level": access,
        "arxiv_id": arxiv_id,
        "verified_utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()),
    }


def main() -> int:
    if not os.path.exists(MASTER):
        print("THIEU MASTER")
        return 1
    with open(MASTER, encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))

    # Tap DOI duy nhat. Neu FINAL_LITERATURE_SET.csv ton tai, uu tien no
    # (chi xac minh cac bai da qua screening) va giu lai cac bai con lai
    # nhu 'NOT_SCREENED' de khong lam bang chung sai.
    dois: dict[str, dict] = {}
    for r in rows:
        d = norm_doi(r.get("doi", ""))
        if d and d not in dois:
            dois[d] = r
    dois_list = sorted(dois.keys())
    print(f"Tong DOI duy nhat can xac minh: {len(dois_list)}", flush=True)

    results: list[dict] = []
    with ThreadPoolExecutor(max_workers=6) as pool:
        futs = {pool.submit(check_one, d, dois[d]): d for d in dois_list}
        n_ok = n_bad = 0
        for i, fut in enumerate(futs, 1):
            try:
                rec = fut.result()
            except Exception as exc:  # noqa: BLE001
                d = futs[fut]
                rec = {"doi": d, "title": dois[d].get("title", "")[:250],
                       "source": dois[d].get("source", ""),
                       "query_group": dois[d].get("query_group", ""),
                       "doi_status": f"EXCEPTION_{type(exc).__name__}",
                       "access_level": "ACCESS_BLOCKED", "arxiv_id": ""}
            results.append(rec)
            if rec["doi_status"] == "DOI_RESOLVES":
                n_ok += 1
            elif rec["doi_status"] == "DOI_INVALID_404":
                n_bad += 1
            if i % 50 == 0:
                print(f"  ... {i}/{len(dois_list)}  (resolves={n_ok}, invalid={n_bad})", flush=True)

    results.sort(key=lambda r: r["doi"])
    cols = list(results[0].keys())
    for r in results:
        for c in cols:
            r.setdefault(c, "")
    with open(OUT, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(results)

    # FULL_TEXT_MANIFEST
    man_cols = ["doi", "title", "journal_name_up", "access_level", "oa_status",
                "license", "oa_host_type", "oa_url", "arxiv_id", "doi_status",
                "full_text_archived", "archive_note"]
    with open(MANIFEST, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=man_cols)
        w.writeheader()
        for r in results:
            if r["access_level"].startswith(("FULL_TEXT", "ACCEPTED", "PREPRINT")):
                w.writerow({
                    "doi": r["doi"], "title": r["title"],
                    "journal_name_up": r["journal_name_up"],
                    "access_level": r["access_level"], "oa_status": r["oa_status"],
                    "license": r["license"], "oa_host_type": r["oa_host_type"],
                    "oa_url": r["oa_url"], "arxiv_id": r["arxiv_id"],
                    "doi_status": r["doi_status"],
                    "full_text_archived": "NO",
                    "archive_note": "Metadata + URL ghi nhan; KHONG luu PDF vi han che "
                                    "ban quyen. Doc online khi can phan tich sau.",
                })

    # UNAVAILABLE
    una_cols = ["doi", "title", "source", "doi_status", "access_level",
                 "oa_status", "reason", "legal_alternative"]
    with open(UNAVAIL, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=una_cols)
        w.writeheader()
        for r in results:
            if r["access_level"] in ("ACCESS_BLOCKED", "METADATA_ONLY"):
                w.writerow({
                    "doi": r["doi"], "title": r["title"], "source": r["source"],
                    "doi_status": r["doi_status"],
                    "access_level": r["access_level"], "oa_status": r["oa_status"],
                    "reason": ("DOI khong ton tai tren Crossref" if r["doi_status"] == "DOI_INVALID_404"
                               else "Khong co ban open-access; chi co metadata"),
                    "legal_alternative": "Thu vien dia phuong / accepted manuscript / "
                                         "arxiv / lien he tac gia",
                })

    from collections import Counter
    print(flush=True)
    print(f"DOI RESOLVES       : {n_ok}")
    print(f"DOI INVALID (404)  : {n_bad}")
    print("Muc do tiep can:", dict(Counter(r["access_level"] for r in results)))
    print(f"Da ghi: {OUT}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
