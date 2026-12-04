"""
KIEM TRA KHA NANG TRUY CAP CUAT CAC CO SO DU LIEU (PHASE 2, §2.2).

Khong bo qua co so du lieu nao. Moi nguon duoc thu truc tiep bang HTTP va
ghi nhan ket qua: WORKS / BLOCKED / PARTIAL + ly do.

Ket qua duoc ghi vao 01_SEARCH_PROTOCOL/DATABASE_COVERAGE.csv.

Cach chay
---------
    py.exe _tools/audit/probe_databases.py
"""

from __future__ import annotations

import csv
import json
import os
import ssl
import sys
import time
import urllib.error
import urllib.request

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

REPO = "D:/NCKH"
PROJECT = os.path.join(REPO, "AI_SECURITY_RESEARCH_2027")
OUT_DIR = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT", "01_SEARCH_PROTOCOL")
UA = "NCKH-Research-Audit/1.0 (systematic literature review; mailto:doansensei1503@gmail.com)"
BROWSER_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")

# Ten, endpoint, cach xac nhan "WORKS", phuong thuc thu them
SOURCES = [
    # --- Academic indexing ---
    ("Crossref", "https://api.crossref.org/works?rows=1&query.bibliographic=reachability",
     "json", "api"),
    ("OpenAlex", "https://api.openalex.org/works?search=reachability&per-page=1",
     "json", "api"),
    ("Semantic Scholar", "https://api.semanticscholar.org/graph/v1/paper/search?query=reachability&limit=1",
     "json", "api"),
    ("DBLP", "https://dblp.org/search/publ/api?q=reachability&format=json&h=1",
     "json", "api"),
    ("arXiv", "http://export.arxiv.org/api/query?search_query=all:reachability&max_results=1",
     "xml", "api"),
    ("Europe PMC", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=reachability&format=json&pageSize=1",
     "json", "api"),
    ("CORE", "https://api.core.ac.uk/v3/search/works?q=reachability&limit=1",
     "json", "api"),
    ("Unpaywall", "https://api.unpaywall.org/v2/10.1145/3776737?email=doansensei1503@gmail.com",
     "json", "api"),
    ("DataCite", "https://api.datacite.org/dois?query=reachability&page[size]=1",
     "json", "api"),
    ("Lens.org", "https://api.lens.org/scholarly/search",
     "json", "api"),
    ("Dimensions", "https://app.dimensions.ai/discover/publication",
     "html", "browser"),
    ("Scopus", "https://api.elsevier.com/content/search/scopus?query=reachability",
     "json", "api"),
    ("Web of Science", "https://www.webofscience.com/wos/woscc/basic-search",
     "html", "browser"),
    # --- Publishers ---
    ("IEEE Xplore", "https://ieeexplore.ieee.org/search/searchresult.jsp?queryText=reachability",
     "html", "browser"),
    ("ACM Digital Library", "https://dl.acm.org/action/doSearch?AllField=reachability",
     "html", "browser"),
    ("ScienceDirect", "https://www.sciencedirect.com/search?qs=reachability",
     "html", "browser"),
    ("SpringerLink", "https://link.springer.com/search?query=reachability",
     "html", "browser"),
    ("Wiley Online Library", "https://onlinelibrary.wiley.com/action/doSearch?AllField=reachability",
     "html", "browser"),
    ("Taylor & Francis", "https://www.tandfonline.com/action/doSearch?AllField=reachability",
     "html", "browser"),
    ("Oxford Academic", "https://academic.oup.com/search-results?page=1&q=reachability",
     "html", "browser"),
    ("Cambridge Core", "https://www.cambridge.org/core/search?q=reachability",
     "html", "browser"),
    ("SAGE Journals", "https://journals.sagepub.com/action/doSearch?AllField=reachability",
     "html", "browser"),
    ("SIAM", "https://epubs.siam.org/action/doSearch?AllField=reachability",
     "html", "browser"),
    ("USENIX", "https://www.usenix.org/search/site/reachability",
     "html", "browser"),
    ("JMLR", "https://www.jmlr.org/papers/",
     "html", "browser"),
    # --- Preprints / registries ---
    ("OpenReview", "https://api.openreview.net/notes?content.title=reachability&limit=1",
     "json", "api"),
    ("SSRN", "https://api.ssrn.com/content/v1/papers",
     "json", "api"),
    ("RePEc", "https://api.repec.org/call/json/search",
     "json", "api"),
    ("zbMATH", "https://api.zbmath.org/v1/document/_structured_search",
     "json", "api"),
    ("DBLP mirror (dawson)", "https://dblp.org/search/publ/api?q=reachability&format=json",
     "json", "api"),
    # --- Artifacts ---
    ("GitHub Search API", "https://api.github.com/search/repositories?q=reachability+index&per_page=1",
     "json", "api"),
    ("Zenodo", "https://zenodo.org/api/records?q=reachability&size=1",
     "json", "api"),
    ("Figshare", "https://api.figshare.com/v2/articles",
     "json", "api"),
    ("Hugging Face Datasets", "https://huggingface.co/api/datasets?search=reachability&limit=1",
     "json", "api"),
    ("Papers with Code", "https://paperswithcode.com/api/v1/papers/?q=reachability",
     "json", "api"),
    ("IEEE DataPort", "https://ieee-dataport.org/",
     "html", "browser"),
    ("Datasets on HuggingFace", "https://huggingface.co/api/datasets?search=taint&limit=1",
     "json", "api"),
    ("ACM DL Artifact", "https://dl.acm.org/action/doSearch?AllField=artifact+evaluation",
     "html", "browser"),
]


def probe(url: str, method: str, timeout: int = 25) -> tuple[str, str, int]:
    """Tra ve (status, mo ta, http_code)."""
    ua = UA if method == "api" else BROWSER_UA
    headers = {"User-Agent": ua, "Accept": "*/*"}
    req = urllib.request.Request(url, headers=headers)
    ctx = ssl.create_default_context()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            body = resp.read(400000).decode("utf-8", errors="replace")
            code = resp.getcode()
    except urllib.error.HTTPError as e:
        body = ""
        try:
            body = e.read(2000).decode("utf-8", errors="replace")
        except Exception:
            pass
        return ("BLOCKED", f"HTTP {e.code}: {e.reason}", e.code)
    except urllib.error.URLError as e:
        return ("BLOCKED", f"URL error: {e.reason}", 0)
    except Exception as e:
        return ("BLOCKED", f"{type(e).__name__}: {e}", 0)

    if not body.strip():
        return ("BLOCKED", "empty body", code)
    low = body.lower()
    # Anti-bot / interstitial
    for marker in ("anubis", "captcha", "cf-browser-verification",
                   "checking your browser", "unusual traffic", "access denied",
                   "enable javascript", "just a moment"):
        if marker in low[:6000]:
            return ("BLOCKED", f"anti-bot interstitial: '{marker}'", code)
    # Subscription wall signals
    for marker in ("purchase this article", "institutional access", "get access",
                   "rent this article", "subscribe to read"):
        if marker in low[:6000]:
            return ("BLOCKED", f"paywall: '{marker}'", code)
    return ("WORKS", f"HTTP {code}, {len(body)} bytes", code)


def main() -> int:
    os.makedirs(OUT_DIR, exist_ok=True)
    rows = []
    print("=" * 100)
    print("KIEM TRA KHA NANG TRUY CAP CO SO DU LIEU")
    print("=" * 100)
    for name, url, kind, method in SOURCES:
        status, detail, code = probe(url, method)
        rows.append({
            "database": name,
            "endpoint": url,
            "status": status,
            "http_code": code,
            "detail": detail,
            "probed_utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()),
        })
        flag = {"WORKS": "OK  ", "BLOCKED": "FAIL"}.get(status, "?")
        print(f"[{flag}] {name:<28} {detail[:58]}")
        time.sleep(1.2)

    out = os.path.join(OUT_DIR, "DATABASE_COVERAGE.csv")
    with open(out, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=[
            "database", "endpoint", "status", "http_code", "detail", "probed_utc"])
        w.writeheader()
        w.writerows(rows)

    works = [r for r in rows if r["status"] == "WORKS"]
    blocked = [r for r in rows if r["status"] == "BLOCKED"]
    print()
    print(f"HOAT DONG : {len(works)}/{len(rows)}")
    print(f"BIO CHAN  : {len(blocked)}/{len(rows)}")
    print(f"Ghi ra    : {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
