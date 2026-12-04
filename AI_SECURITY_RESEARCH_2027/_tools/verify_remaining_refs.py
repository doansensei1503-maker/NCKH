"""
Xac minh muc thu muc cua 4 muc con 'placeholder' trong REFERENCES.bib.

Muc tieu
--------
Tim va xac minh metadata (tac gia, tieu de, nam, DOI/URL, venue) cho:

  1. ttp2025crosssession  -- "Cross-Session Taint Tracking for LLM Agents" (Zenodo)
  2. ksubmod2025          -- k-submodular interdiction ... (Comput. Mgmt. Sci.)
  3. budgetsubmod2025     -- muc "budget" lien quan
  4. flare2021context     -- FLARE (context-aware reachability index)
  5. staticno2026         -- muc "static" lien quan

Nguon: Crossref, OpenAlex, arXiv, DBLP.  Chi doc.  Khong ghi ra ngoai _tools/.

Cach chay
---------
    py.exe _tools/verify_remaining_refs.py
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "NCKH-Research-Audit/1.0 (mailto:doansensei1503@gmail.com)"
TIMEOUT = 30

TARGETS = {
    "ttp2025crosssession": "Cross-Session Taint Tracking for LLM Agents",
    "ksubmod2025": "k-submodular interdiction problems under distributional "
                   "risk-receptiveness and robustness",
    "budgetsubmod2025": "budgeted k-submodular interdiction",
    "flare2021context": "FLARE context-aware reachability index",
    "staticno2026": "static reachability index no false negatives",
}


def fetch(url: str, retries: int = 2) -> str | None:
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                return resp.read().decode("utf-8", errors="replace")
        except Exception:
            if attempt < retries:
                time.sleep(2 + attempt * 3)
            else:
                return None
    return None


def clean(s: str | None) -> str:
    if not s:
        return ""
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"&[a-z]+;", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def crossref(query: str, rows: int = 8) -> list[dict]:
    url = ("https://api.crossref.org/works?query.bibliographic="
           + urllib.parse.quote(query)
           + f"&rows={rows}&select=DOI,title,author,issued,container-title,type,"
             "is-referenced-by-count,publisher")
    raw = fetch(url)
    if not raw:
        return []
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return []
    out = []
    for w in data["message"]["items"]:
        authors = []
        for a in (w.get("author") or [])[:12]:
            nm = " ".join(x for x in [a.get("given"), a.get("family")] if x)
            if nm:
                authors.append(nm)
        year = None
        try:
            year = w["issued"]["date-parts"][0][0]
        except (KeyError, IndexError, TypeError):
            pass
        out.append({
            "title": (w.get("title") or [None])[0],
            "authors": authors,
            "year": year,
            "doi": w.get("DOI"),
            "venue": (w.get("container-title") or [None])[0],
            "publisher": w.get("publisher"),
            "type": w.get("type"),
            "citations": w.get("is-referenced-by-count"),
        })
    return out


def openalex(query: str, per_page: int = 8) -> list[dict]:
    url = ("https://api.openalex.org/works?search=" + urllib.parse.quote(query)
           + f"&per-page={per_page}&select=id,doi,title,publication_year,"
             "authorships,primary_location,cited_by_count,type")
    raw = fetch(url)
    if not raw:
        return []
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return []
    out = []
    for w in data.get("results", []):
        authors = [(a.get("author") or {}).get("display_name")
                   for a in (w.get("authorships") or [])[:12]]
        authors = [a for a in authors if a]
        loc = w.get("primary_location") or {}
        out.append({
            "title": w.get("title"),
            "authors": authors,
            "year": w.get("publication_year"),
            "doi": w.get("doi"),
            "venue": (loc.get("source") or {}).get("display_name"),
            "type": w.get("type"),
            "citations": w.get("cited_by_count"),
        })
    return out


def dblp(query: str, hits: int = 8) -> list[dict]:
    url = ("https://dblp.org/search/publ/api?q=" + urllib.parse.quote(query)
           + f"&h={hits}&format=json")
    raw = fetch(url)
    if not raw:
        return []
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return []
    hits_obj = (data.get("result") or {}).get("hits") or {}
    out = []
    for h in hits_obj.get("hit", []):
        info = h.get("info", {})
        authors = info.get("authors", {})
        if isinstance(authors, dict):
            a_list = [authors.get("text", "")] if authors.get("text") else []
        else:
            a_list = [a.get("text", "") for a in authors if a.get("text")]
        year = None
        try:
            year = int(info["year"])
        except (ValueError, TypeError):
            pass
        out.append({
            "title": clean(info.get("title")),
            "authors": a_list,
            "year": year,
            "doi": info.get("doi"),
            "venue": info.get("venue"),
            "type": info.get("type"),
        })
    return out


def arxiv(query: str, max_results: int = 8) -> list[dict]:
    url = ("https://export.arxiv.org/api/query?search_query=all:"
           + urllib.parse.quote(query)
           + f"&max_results={max_results}&sortBy=relevance")
    raw = fetch(url)
    if not raw:
        return []
    out = []
    for e in re.findall(r"<entry>(.*?)</entry>", raw, re.S):
        def tag(name: str) -> str:
            m = re.search(rf"<{name}[^>]*>(.*?)</{name}>", e, re.S)
            return clean(m.group(1)) if m else ""

        aid = tag("id")
        m = re.search(r"arxiv\.org/abs/([^v]+)", aid)
        out.append({
            "title": tag("title"),
            "authors": [clean(a) for a in re.findall(r"<name>(.*?)</name>", e)][:12],
            "year": int(tag("published")[:4]) if len(tag("published")) >= 4 else None,
            "doi": "",
            "venue": "arXiv",
            "arxiv_id": m.group(1) if m else "",
            "url": aid,
        })
    return out


def main() -> int:
    report: dict[str, dict] = {}
    for key, query in TARGETS.items():
        print("=" * 92)
        print(f"[{key}]  query = {query}")
        hits: dict[str, list[dict]] = {}
        for name, fn in (("crossref", crossref), ("openalex", openalex),
                         ("dblp", dblp), ("arxiv", arxiv)):
            got = fn(query)
            hits[name] = got
            print(f"  {name:<10} -> {len(got)} ket qua")
            for h in got[:5]:
                print(f"      - {h.get('title')}")
                print(f"        tac gia : {', '.join(h.get('authors') or [])[:150]}")
                print(f"        nam     : {h.get('year')}   doi: {h.get('doi')}")
                print(f"        venue   : {h.get('venue')}")
            time.sleep(1.0)
        report[key] = {"query": query, "hits": hits}

    out = os.path.join(BASE, "_tools", "verify_remaining_refs.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=2)
    print("=" * 92)
    print(f"--> Ghi ra: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
