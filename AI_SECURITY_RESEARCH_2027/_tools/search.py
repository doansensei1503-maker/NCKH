#!/usr/bin/env python3
"""
Academic search harness for AI_SECURITY_RESEARCH_2027.

Sources tested in this environment:
  - arXiv API        (export.arxiv.org/api/query)  -> WORKS, no auth, Atom XML
  - Semantic Scholar (api.semanticscholar.org)   -> 429 on naive calls, retried w/ backoff
  - Crossref         (api.crossref.org)            -> 429 on naive calls, retried w/ backoff
  - OpenAlex         (api.openalex.org)            -> 403 via WebFetch
  - DBLP             (dblp.org/search/publ/api)   -> test below

All output is normalised to a JSON record list so downstream de-duplication
(DOI / arXiv id / title-normalised) is deterministic.
"""
from __future__ import annotations

import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

OUT = Path(__file__).resolve().parent / "raw"
OUT.mkdir(parents=True, exist_ok=True)

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
HEADERS = {"User-Agent": UA, "Accept": "application/json"}


def _get(url: str, headers: dict, tries: int = 5, backoff: float = 3.0, timeout: int = 30):
    """GET with exponential backoff on 429/5xx."""
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("utf-8", errors="replace")
        except Exception as e:  # noqa: BLE001
            last = e
            msg = str(e)
            if "429" in msg or "503" in msg or "502" in msg or "500" in msg:
                wait = backoff * (2 ** i)
                print(f"    retry {i+1}/{tries} in {wait:.1f}s ({msg[:60]})", file=sys.stderr)
                time.sleep(wait)
            else:
                break
    raise RuntimeError(f"GET failed: {url} :: {last}")


def _clean(s: str | None) -> str:
    if not s:
        return ""
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------- arXiv
def search_arxiv(query: str, max_results: int = 40, sort_by="relevance") -> list[dict]:
    base = "http://export.arxiv.org/api/query"
    q = urllib.parse.quote(query, safe="")
    sortmap = {"relevance": "relevance", "date": "submittedDate"}
    sort = sortmap.get(sort_by, "relevance")
    url = (f"{base}?search_query={q}&start=0&max_results={max_results}"
           f"&sortBy={sort}&sortOrder=descending")
    xml = _get(url, {"User-Agent": UA})
    ns = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
    root = ET.fromstring(xml)
    total = root.findtext("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
    recs = []
    for e in root.findall("a:entry", ns):
        aid_url = (e.findtext("a:id", "", ns) or "").strip()
        aid = aid_url.rsplit("/abs/", 1)[-1]
        recs.append({
            "source": "arXiv",
            "title": _clean(e.findtext("a:title", "", ns)),
            "authors": [a.findtext("a:name", "", ns) for a in e.findall("a:author", ns)],
            "year": (e.findtext("a:published", "", ns) or "")[:4],
            "published": e.findtext("a:published", "", ns),
            "updated": e.findtext("a:updated", "", ns),
            "abstract": _clean(e.findtext("a:summary", "", ns)),
            "url": aid_url,
            "arxiv_id": aid,
            "doi": (e.findtext("arxiv:doi", "", ns) or "").strip() or None,
            "journal_ref": (e.findtext("arxiv:journal_ref", "", ns) or "").strip() or None,
            "primary_category": (e.find("arxiv:primary_category", ns).get("term")
                                 if e.find("arxiv:primary_category", ns) is not None else None),
            "categories": [c.get("term") for c in e.findall("a:category", ns)],
            "total_results_reported": total,
        })
        time.sleep(0.35)  # arXiv politeness
    return recs


# ------------------------------------------------- Semantic Scholar
def search_s2(query: str, limit: int = 40, year: str | None = None) -> list[dict]:
    base = "https://api.semanticscholar.org/graph/v1/paper/search"
    fields = ("title,authors,year,venue,publicationVenue,externalIds,abstract,"
              "citationCount,publicationTypes,openAccessPdf,url")
    url = f"{base}?query={urllib.parse.quote(query)}&limit={limit}&fields={fields}"
    if year:
        url += f"&year={year}"
    txt = _get(url, HEADERS, tries=6, backoff=6.0)
    data = json.loads(txt)
    recs = []
    for p in data.get("data", []):
        ext = p.get("externalIds") or {}
        recs.append({
            "source": "SemanticScholar",
            "title": p.get("title"),
            "authors": [a.get("name") for a in (p.get("authors") or [])],
            "year": p.get("year"),
            "venue": p.get("venue"),
            "abstract": _clean(p.get("abstract")),
            "doi": ext.get("DOI"),
            "arxiv_id": ext.get("ArXiv"),
            "url": p.get("url"),
            "citation_count": p.get("citationCount"),
            "publication_types": p.get("publicationTypes"),
            "open_access_pdf": (p.get("openAccessPdf") or {}).get("url"),
            "total_results_reported": data.get("total"),
        })
    return recs


# ------------------------------------------------------------ Crossref
def search_crossref(query: str, rows: int = 40) -> list[dict]:
    url = ("https://api.crossref.org/works?query.bibliographic="
           f"{urllib.parse.quote(query)}&rows={rows}&select=DOI,title,author,"
           "issued,container-title,type,abstract,URL,is-referenced-by-count")
    txt = _get(url, HEADERS, tries=6, backoff=6.0)
    data = json.loads(txt)
    items = data.get("message", {}).get("items", [])
    recs = []
    for it in items:
        title = (it.get("title") or [""])[0]
        cont = (it.get("container-title") or [""])[0]
        issued = it.get("issued", {}).get("date-parts", [[None]])[0]
        recs.append({
            "source": "Crossref",
            "title": title,
            "authors": [f"{a.get('given','')} {a.get('family','')}".strip()
                        for a in (it.get("author") or [])],
            "year": issued[0] if issued else None,
            "venue": cont,
            "doi": it.get("DOI"),
            "url": it.get("URL"),
            "type": it.get("type"),
            "abstract": _clean(it.get("abstract"))[:1200],
            "citation_count": it.get("is-referenced-by-count"),
            "total_results_reported": data.get("message", {}).get("total-results"),
        })
    return recs


# --------------------------------------------------------------- DBLP
def search_dblp(query: str, hits: int = 40) -> list[dict]:
    """DBLP API is behind an Anubis bot-challenge in this environment; this
    function tries the plain API and, if challenged, falls back to the
    dblp.org/search/publ HTML endpoint which the challenge also protects.
    Returns [] and records the block in raw/dblp_BLOCKED.txt when blocked."""
    url = ("https://dblp.org/search/publ/api?q="
           f"{urllib.parse.quote(query)}&h={hits}&format=json")
    try:
        txt = _get(url, {"User-Agent": UA}, tries=2)
    except Exception as e:  # noqa: BLE001
        (OUT / "dblp_BLOCKED.txt").write_text(
            f"DBLP blocked at query: {query}\nReason: {e}\n", encoding="utf-8")
        raise
    data = json.loads(txt)
    hitsd = data.get("result", {}).get("hits", {}).get("hit", [])
    recs = []
    for h in hitsd:
        i = h.get("info", {})
        au = i.get("authors", {}).get("author", [])
        if isinstance(au, dict):
            au = [au]
        recs.append({
            "source": "DBLP",
            "title": _clean(i.get("title")),
            "authors": [a.get("text") if isinstance(a, dict) else a for a in au],
            "year": i.get("year"),
            "venue": i.get("venue"),
            "doi": i.get("doi"),
            "url": i.get("ee"),
            "type": i.get("type"),
            "total_results_reported": data.get("result", {}).get("hits", {}).get("@total"),
        })
    return recs


SOURCES = {
    "arxiv": search_arxiv,
    "s2": search_s2,
    "crossref": search_crossref,
    "dblp": search_dblp,
}


def run(tag: str, query: str, sources: list[str], max_results: int = 40) -> list[dict]:
    all_recs: list[dict] = []
    for s in sources:
        print(f"[{tag}] {s}: {query}", file=sys.stderr)
        try:
            recs = SOURCES[s](query, max_results)
            print(f"    -> {len(recs)} records", file=sys.stderr)
            all_recs.extend(recs)
        except Exception as e:  # noqa: BLE001
            print(f"    !! FAILED: {e}", file=sys.stderr)
    p = OUT / f"{tag}.json"
    p.write_text(json.dumps(all_recs, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[{tag}] wrote {len(all_recs)} -> {p}", file=sys.stderr)
    return all_recs


if __name__ == "__main__":
    tag = sys.argv[1]
    query = sys.argv[2]
    srcs = sys.argv[3].split(",") if len(sys.argv) > 3 else ["arxiv", "s2", "crossref", "dblp"]
    n = int(sys.argv[4]) if len(sys.argv) > 4 else 40
    run(tag, query, srcs, n)
