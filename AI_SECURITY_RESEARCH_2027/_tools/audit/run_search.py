"""
BO SUNG TRUY VAN TIM KIEM (PHASE 5) va BO SUNG CO SO DU LIEU (PHASE 2).

Mo rong 7 nhom tu khoa thanh cac truy van Boolean (AND/OR) theo dung
yeu cau: khong chi tim theo ten de tai ma con theo synonym, tuong duong
toan hoc, bai toan lien quan, thuat ngu lich su va cach phat bieu khac.

Nguon su dung: arXiv API, Crossref API, OpenAlex API, Europe PMC,
Unpaywall, DataCite, Zenodo, GitHub Search, HuggingFace, zbMATH.

Co che:
  - Rat gioi han, co backoff, va ghi log moi loi.
  - Ket qua ghi vao MASTER_LITERATURE_DATABASE.csv (raw) de khu loc PRISMA.
  - Co checkpoint de chay tiep (resume) khong lam lai viec da xong.

Cach chay
---------
    py.exe _tools/audit/run_search.py --batch 1
    py.exe _tools/audit/run_search.py --status
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

REPO = "D:/NCKH"
PROJECT = os.path.join(REPO, "AI_SECURITY_RESEARCH_2027")
BASE = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT")
DB_DIR = os.path.join(BASE, "03_LITERATURE_DATABASE")
PROTO_DIR = os.path.join(BASE, "01_SEARCH_PROTOCOL")
STATE_PATH = os.path.join(BASE, "AUDIT_PROGRESS.json")

UA = "NCKH-Research-Audit/1.0 (systematic literature review; mailto:doansensei1503@gmail.com)"
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE

# =========================================================================
# PHASE 5 -- BO TRUY VAN (7 nhom A-G, mo rong thanh truy van Boolean)
# =========================================================================

GROUPS = {
    "A": {
        "name": "Reachability",
        "terms": [
            "graph reachability", "dynamic reachability", "incremental reachability",
            "decremental reachability", "fully dynamic reachability",
            "directed acyclic graph reachability", "transitive closure",
            "dynamic transitive closure", "reachability oracle",
            "reachability indexing", "reachability caching",
            "reachability index space trade-off", "reachability query processing",
        ],
    },
    "B": {
        "name": "Label-constrained graphs",
        "terms": [
            "label-constrained reachability", "label-restricted reachability",
            "path-constrained reachability", "regular path queries",
            "regular language constrained paths", "edge-labelled graphs",
            "label-aware graph indexing", "policy-constrained reachability",
            "path language reachability", "context-free language reachability",
            "label set containment query", "alternation-based reachability",
        ],
    },
    "C": {
        "name": "Partial indexing",
        "terms": [
            "partial reachability index", "budget-constrained indexing",
            "memory-bounded indexing", "approximate reachability",
            "exact negative certification", "one-sided error graph index",
            "sound negative answers", "absence certificates",
            "non-reachability certificates", "reachability filters",
            "three-valued reachability", "conservative approximation reachability",
            "negative query processing", "false negative free reachability index",
        ],
    },
    "D": {
        "name": "Incremental algorithms",
        "terms": [
            "incremental graph algorithms", "amortised graph algorithms",
            "dynamic graph indexing", "worklist algorithms",
            "incremental fixpoint computation", "incremental view maintenance",
            "dynamic Datalog", "differential dataflow",
            "monotone graph algorithms", "incremental transitive closure maintenance",
            "append-only graph index", "streaming graph algorithms",
        ],
    },
    "E": {
        "name": "AI Security",
        "terms": [
            "AI agent security", "LLM agent security", "agentic AI security",
            "autonomous agent security", "runtime security monitoring",
            "information flow control LLM", "agent information flow",
            "taint analysis LLM agent", "dynamic taint tracking",
            "prompt injection defense", "indirect prompt injection",
            "tool-use security", "policy enforcement agent",
            "runtime verification LLM agent", "agent trace security",
        ],
    },
    "F": {
        "name": "Provenance",
        "terms": [
            "AI agent provenance", "agent execution traces",
            "provenance DAG", "causal provenance graph", "data dependency graph",
            "information flow graph", "program dependence graph",
            "data lineage security", "security provenance",
            "attack provenance", "provenance-based intrusion detection",
            "tool call dependency graph",
        ],
    },
    "G": {
        "name": "Mathematical foundations",
        "terms": [
            "abstract interpretation", "sound over-approximation",
            "fixed-point theory monotone", "monotone frameworks dataflow",
            "data-flow analysis soundness", "formal verification reachability",
            "lattice-based information flow", "graph partitioning reachability",
            "space-time trade-off graph algorithm", "cell-probe lower bounds",
            "streaming graph algorithms lower bound", "parameterized complexity graph",
            "antichain lattice boolean", "hitting set reduction",
        ],
    },
}

# Truy van Boolean (Phase 5 yeu cau)
BOOLEAN_QUERIES = [
    ("BQ01", "A+B", '("label-constrained reachability" OR "path-constrained reachability") '
     'AND ("dynamic" OR "incremental") AND ("index" OR "oracle")'),
    ("BQ02", "A+C", '("reachability index" OR "reachability filter") AND '
     '("sound negative" OR "one-sided error" OR "absence certificate")'),
    ("BQ03", "E+F", '("AI agent" OR "LLM agent") AND ("information flow" OR '
     '"taint analysis" OR "provenance")'),
    ("BQ04", "A+C+D", '("incremental reachability" OR "dynamic transitive closure") AND '
     '("memory budget" OR "partial index" OR "bounded space")'),
    ("BQ05", "B+D", '("label constrained" OR "path constrained") AND ("incremental" OR '
     '"fully dynamic") AND ("partial" OR "sound")'),
    ("BQ06", "C+G", '("sound over-approximation" OR "monotone framework") AND '
     '("absence" OR "non-reachability") AND ("certificate" OR "index")'),
    ("BQ07", "E+C", '("runtime monitoring" OR "policy enforcement") AND ("LLM agent" OR '
     '"tool call") AND ("certified" OR "sound" OR "guarantee")'),
    ("BQ08", "A+B+G", '("path constrained reachability" OR "label constrained") AND '
     '("partial index" OR "bounded space") AND ("lower bound" OR "trade-off")'),
    ("BQ09", "D+G", '("incremental" OR "dynamic") AND ("fixpoint" OR "worklist") AND '
     '("label" OR "provenance")'),
    ("BQ10", "F+E", '("provenance graph" OR "dependency graph") AND ("agent" OR "LLM") AND '
     '("runtime" OR "monitoring" OR "security")'),
    ("BQ11", "A+D+G", '("reachability" OR "transitive closure") AND ("streaming" OR '
     '"amortised") AND ("lower bound" OR "space")'),
    ("BQ12", "C+E", '("absence certificate" OR "certified absence" OR "sound negative") AND '
     '("security" OR "taint" OR "access control")'),
]


def _norm_title(t: str) -> str:
    t = re.sub(r"<[^>]+>", " ", t or "")
    t = re.sub(r"[^a-z0-9 ]+", " ", t.lower())
    return re.sub(r"\s+", " ", t).strip()


def _norm_authors(a: str) -> str:
    if not a:
        return ""
    a = re.sub(r"[^a-zA-Z,; ]+", "", a)
    return re.sub(r"\s+", " ", a).strip().lower()[:400]


def _key(title: str, doi: str) -> str:
    if doi:
        return "doi:" + doi.lower().strip()
    return "ti:" + hashlib.sha1(_norm_title(title).encode()).hexdigest()[:16]


class Fetcher:
    """Fetch voi rate-limit rieng cho tung nguon."""

    def __init__(self) -> None:
        self.last: dict[str, float] = {}
        self.min_gap = {
            "arxiv": 3.5, "crossref": 0.6, "openalex": 0.6, "europepmc": 0.6,
            "datacite": 0.6, "unpaywall": 0.4, "zenodo": 0.6, "github": 2.0,
            "huggingface": 0.6, "zbmath": 1.5, "springer": 1.5, "cambridge": 1.5,
        }
        self.log: list[dict] = []

    def get(self, url: str, source: str, timeout: int = 40) -> str | None:
        gap = self.min_gap.get(source, 1.0)
        wait = self.last.get(source, 0)
        delta = time.time() - wait
        if delta < gap:
            time.sleep(gap - delta)
        req = urllib.request.Request(url, headers={
            "User-Agent": UA, "Accept": "*/*"})
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
                body = r.read(1_500_000).decode("utf-8", errors="replace")
            self.last[source] = time.time()
            return body
        except urllib.error.HTTPError as e:
            self.last[source] = time.time()
            self.log.append({"source": source, "url": url, "error": f"HTTP {e.code}"})
            return None
        except Exception as e:
            self.last[source] = time.time()
            self.log.append({"source": source, "url": url, "error": str(e)[:120]})
            return None

    def save_log(self) -> None:
        if not self.log:
            return
        p = os.path.join(PROTO_DIR, "SEARCH_LOG.csv")
        exists = os.path.exists(p)
        with open(p, "a", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=["source", "url", "error"])
            if not exists:
                w.writeheader()
            w.writerows(self.log)


# ---------------------------------------------------------------- parsers

def parse_arxiv(xml: str) -> list[dict]:
    out = []
    for m in re.finditer(r"<entry>(.*?)</entry>", xml, re.S):
        e = m.group(1)

        def g(tag: str) -> str:
            mm = re.search(rf"<{tag}[^>]*>(.*?)</{tag}>", e, re.S)
            return re.sub(r"\s+", " ", mm.group(1)).strip() if mm else ""

        aid = re.search(r"<id>(.*?)</id>", e, re.S)
        doi = re.search(r"<arxiv:doi[^>]*>(.*?)</arxiv:doi>", e, re.S)
        jref = re.search(r"<arxiv:journal_ref[^>]*>(.*?)</arxiv:journal_ref>", e, re.S)
        pub = re.search(r"<published>(.*?)</published>", e, re.S)
        authors = re.findall(r"<author>\s*<name>(.*?)</name>", e, re.S)
        cats = re.findall(r'<category[^>]*term="([^"]+)"', e)
        out.append({
            "source": "arXiv",
            "title": g("title"),
            "authors": "; ".join(a.strip() for a in authors),
            "year": (pub.group(1)[:4] if pub else ""),
            "venue": jref.group(1)[:120] if jref else "arXiv preprint",
            "doi": doi.group(1).strip() if doi else "",
            "url": aid.group(1).strip() if aid else "",
            "arxiv_id": re.sub(r"^.*/abs/", "", aid.group(1).strip()) if aid else "",
            "abstract": g("summary")[:3000],
            "categories": "; ".join(cats[:6]),
        })
    return out


def parse_crossref(items: list[dict]) -> list[dict]:
    out = []
    for it in items:
        ct = it.get("container-title") or []
        year = ""
        for field in ("issued", "published-print", "published-online", "created"):
            dp = (it.get(field) or {}).get("date-parts")
            if dp and dp[0] and dp[0][0]:
                year = str(dp[0][0])
                break
        out.append({
            "source": "Crossref",
            "title": (it.get("title") or [""])[0],
            "authors": "; ".join(
                " ".join(x for x in [a.get("given"), a.get("family")] if x)
                for a in (it.get("author") or [])),
            "year": year,
            "venue": ct[0] if ct else "",
            "doi": it.get("DOI", ""),
            "url": it.get("URL", ""),
            "arxiv_id": "",
            "abstract": re.sub(r"<[^>]+>", " ", it.get("abstract", "") or "")[:3000],
            "categories": it.get("type", ""),
        })
    return out


def parse_openalex(items: list[dict]) -> list[dict]:
    out = []
    for w in items:
        loc = w.get("primary_location") or {}
        src = loc.get("source") or {}
        ids = w.get("ids") or {}
        doi = (ids.get("doi") or "").replace("https://doi.org/", "")
        authors = "; ".join(
            a.get("author", {}).get("display_name", "")
            for a in (w.get("authorships") or [])[:40])
        out.append({
            "source": "OpenAlex",
            "title": w.get("title") or w.get("display_name") or "",
            "authors": authors,
            "year": str(w.get("publication_year") or ""),
            "venue": src.get("display_name") or "",
            "doi": doi,
            "url": loc.get("landing_page_url") or w.get("id") or "",
            "arxiv_id": "",
            "abstract": "",  # OpenAlex tra abstract duoc khi reconstruct
            "categories": w.get("type", ""),
            "cited_by": w.get("cited_by_count", 0),
            "is_oa": (w.get("open_access") or {}).get("is_oa", ""),
            "type": w.get("type", ""),
        })
    return out


def parse_generic_json_records(items: list[dict], source: str) -> list[dict]:
    """Doi chieu chung cho Europe PMC / DataCite / Zenodo."""
    out = []
    for it in items:
        doi = ""
        if "doi" in it:
            doi = it["doi"]
        elif "identifiers" in it and isinstance(it["identifiers"], dict):
            doi = it["identifiers"].get("doi", "")
        elif "pids" in it:
            for p in it.get("pids") or []:
                if p.get("type") == "doi":
                    doi = p.get("value", "")
        title = (it.get("title") or it.get("display_name") or "")
        if isinstance(title, list):
            title = title[0] if title else ""
        year = str(it.get("year") or it.get("publication_year")
                   or it.get("issued", {}).get("date-parts", [[""]])[0][0]
                   if isinstance(it.get("issued"), dict) else "")
        venue = (it.get("container-title") or it.get("host_venue") or
                 it.get("publisher") or "")
        if isinstance(venue, list):
            venue = venue[0] if venue else ""
        authors = it.get("authors") or it.get("creators") or []
        anames = []
        for a in authors:
            if isinstance(a, str):
                anames.append(a)
            elif isinstance(a, dict):
                anames.append(a.get("name") or a.get("display_name") or
                              " ".join(x for x in [a.get("given"), a.get("family")] if x))
        out.append({
            "source": source,
            "title": title,
            "authors": "; ".join(x for x in anames if x)[:400],
            "year": year,
            "venue": str(venue)[:120],
            "doi": doi,
            "url": it.get("url") or it.get("doi") or "",
            "arxiv_id": "",
            "abstract": re.sub(r"<[^>]+>", " ", str(it.get("abstract") or ""))[:2000],
            "categories": it.get("type", ""),
        })
    return out


# ---------------------------------------------------------------- searchers

def search_arxiv(f: Fetcher, query: str, rows: int = 60) -> list[dict]:
    q = urllib.parse.quote(query)
    url = (f"http://export.arxiv.org/api/query?search_query=all:{q}"
           f"&start=0&max_results={rows}&sortBy=relevance")
    xml = f.get(url, "arxiv")
    return parse_arxiv(xml) if xml else []


def search_crossref(f: Fetcher, query: str, rows: int = 60) -> list[dict]:
    q = urllib.parse.quote(query)
    url = (f"https://api.crossref.org/works?query.bibliographic={q}"
           f"&rows={rows}&select=DOI,title,author,issued,container-title,abstract,"
           f"URL,type,container-title")
    body = f.get(url, "crossref")
    if not body:
        return []
    try:
        items = json.loads(body).get("message", {}).get("items", [])
    except json.JSONDecodeError:
        return []
    return parse_crossref(items)


def search_openalex(f: Fetcher, query: str, rows: int = 50) -> list[dict]:
    q = urllib.parse.quote(query)
    url = (f"https://api.openalex.org/works?search={q}&per-page={rows}"
           f"&mailto=doansensei1503@gmail.com")
    body = f.get(url, "openalex")
    if not body:
        return []
    try:
        items = json.loads(body).get("results", [])
    except json.JSONDecodeError:
        return []
    return parse_openalex(items)


def search_europepmc(f: Fetcher, query: str, rows: int = 40) -> list[dict]:
    q = urllib.parse.quote(query)
    url = (f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query={q}"
           f"&format=json&pageSize={rows}&resultType=core")
    body = f.get(url, "europepmc")
    if not body:
        return []
    try:
        res = json.loads(body).get("resultList", {}).get("result", [])
    except json.JSONDecodeError:
        return []
    out = []
    for r in res:
        out.append({
            "source": "EuropePMC",
            "title": r.get("title", ""),
            "authors": (r.get("authorString") or "")[:400],
            "year": r.get("pubYear", ""),
            "venue": r.get("journalTitle", ""),
            "doi": r.get("doi", ""),
            "url": f"https://europepmc.org/article/{r.get('source','MED')}/{r.get('id','')}",
            "arxiv_id": "",
            "abstract": (r.get("abstractText") or "")[:3000],
            "categories": r.get("pubTypeList", {}).get("pubType", [""])[0]
            if isinstance(r.get("pubTypeList"), dict) else "",
        })
    return out


def search_datacite(f: Fetcher, query: str, rows: int = 30) -> list[dict]:
    q = urllib.parse.quote(query)
    url = f"https://api.datacite.org/dois?query={q}&page[size]={rows}"
    body = f.get(url, "datacite")
    if not body:
        return []
    try:
        items = json.loads(body).get("data", [])
    except json.JSONDecodeError:
        return []
    return parse_generic_json_records([i.get("attributes", {}) for i in items], "DataCite")


def search_unpaywall(f: Fetcher, doi: str) -> dict:
    url = (f"https://api.unpaywall.org/v2/{urllib.parse.quote(doi)}"
           f"?email=doansensei1503@gmail.com")
    body = f.get(url, "unpaywall")
    if not body:
        return {}
    try:
        d = json.loads(body)
    except json.JSONDecodeError:
        return {}
    return {
        "is_oa": d.get("is_oa"),
        "oa_status": d.get("oa_status"),
        "best_oa_url": ((d.get("best_oa_location") or {}).get("url")),
        "license": ((d.get("best_oa_location") or {}).get("license")),
        "host_type": (d.get("best_oa_location") or {}).get("host_type"),
        "journal_name": d.get("journal_name"),
        "journal_issn": d.get("journal_issn"),
        "publisher": d.get("publisher"),
        "is_in_doaj": d.get("is_in_doaj"),
        "genoa": "",
    }


def search_zenodo(f: Fetcher, query: str, rows: int = 20) -> list[dict]:
    q = urllib.parse.quote(query)
    url = f"https://zenodo.org/api/records?q={q}&size={rows}"
    body = f.get(url, "zenodo")
    if not body:
        return []
    try:
        hits = json.loads(body).get("hits", {}).get("hits", [])
    except json.JSONDecodeError:
        return []
    out = []
    for h in hits:
        md = h.get("metadata", {})
        doi = ""
        for ident in md.get("identifiers", []) or []:
            if ident.get("scheme") == "doi":
                doi = ident.get("identifier", "")
        out.append({
            "source": "Zenodo",
            "title": md.get("title", ""),
            "authors": "; ".join(c.get("name", "") for c in md.get("creators", []))[:400],
            "year": str((md.get("publication_date") or "")[:4]),
            "venue": "Zenodo",
            "doi": doi,
            "url": h.get("doi") or (h.get("links") or {}).get("html", ""),
            "arxiv_id": "",
            "abstract": re.sub(r"<[^>]+>", " ", md.get("description", ""))[:2000],
            "categories": md.get("resource_type", {}).get("type", "") if isinstance(
                md.get("resource_type"), dict) else "",
        })
    return out


def search_github(f: Fetcher, query: str, rows: int = 10) -> list[dict]:
    q = urllib.parse.quote(query)
    url = f"https://api.github.com/search/repositories?q={q}&per_page={rows}"
    body = f.get(url, "github")
    if not body:
        return []
    try:
        items = json.loads(body).get("items", [])
    except json.JSONDecodeError:
        return []
    out = []
    for it in items:
        out.append({
            "source": "GitHub",
            "title": it.get("full_name", ""),
            "authors": (it.get("owner") or {}).get("login", ""),
            "year": str((it.get("created_at") or "")[:4]),
            "venue": "GitHub repository",
            "doi": "",
            "url": it.get("html_url", ""),
            "arxiv_id": "",
            "abstract": (it.get("description") or "")[:1000],
            "categories": "artifact",
        })
    return out


def search_hf_datasets(f: Fetcher, query: str, rows: int = 20) -> list[dict]:
    q = urllib.parse.quote(query)
    url = f"https://huggingface.co/api/datasets?search={q}&limit={rows}"
    body = f.get(url, "huggingface")
    if not body:
        return []
    try:
        items = json.loads(body)
    except json.JSONDecodeError:
        return []
    out = []
    for it in items:
        out.append({
            "source": "HuggingFace",
            "title": it.get("id", ""),
            "authors": "",
            "year": str((it.get("createdAt") or "")[:4]),
            "venue": "HuggingFace dataset",
            "doi": "",
            "url": "https://huggingface.co/datasets/" + it.get("id", ""),
            "arxiv_id": "",
            "abstract": "",
            "categories": "dataset",
        })
    return out


def search_zbmath(f: Fetcher, query: str, rows: int = 30) -> list[dict]:
    q = urllib.parse.quote(query)
    url = (f"https://api.zbmath.org/v1/document/_structured_search?"
           f"search_string={q}&page=0&results_per_page={rows}")
    body = f.get(url, "zbmath")
    if not body:
        return []
    try:
        d = json.loads(body)
    except json.JSONDecodeError:
        return []
    res = d.get("result", {})
    items = res.get("result", [])
    if isinstance(items, dict):
        items = items.get("result", [])
    out = []
    for it in items if isinstance(items, list) else []:
        t = it.get("title") or {}
        if isinstance(t, dict):
            t = t.get("title", "")
        out.append({
            "source": "zbMATH",
            "title": str(t),
            "authors": str(it.get("author", ""))[:400],
            "year": str(it.get("year", "")),
            "venue": str(it.get("source", ""))[:120],
            "doi": str(it.get("doi", "")),
            "url": f"https://zbmath.org/{it.get('document_id','')}",
            "arxiv_id": "",
            "abstract": "",
            "categories": str(it.get("MSC", "")),
        })
    return out


# ---------------------------------------------------------------- orchestration

SEARCHERS = {
    "arxiv": ("arXiv", search_arxiv),
    "crossref": ("Crossref", search_crossref),
    "openalex": ("OpenAlex", search_openalex),
    "europepmc": ("EuropePMC", search_europepmc),
    "datacite": ("DataCite", search_datacite),
    "zenodo": ("Zenodo", search_zenodo),
    "github": ("GitHub", search_github),
    "huggingface": ("HuggingFace", search_hf_datasets),
    "zbmath": ("zbMATH", search_zbmath),
}


def build_jobs() -> list[dict]:
    """Sinh danh sach cong viec (term x nguon + truy van Boolean)."""
    jobs = []
    for gid, g in GROUPS.items():
        for term in g["terms"]:
            for src in ("arxiv", "crossref", "openalex"):
                jobs.append({
                    "kind": "term", "group": gid, "group_name": g["name"],
                    "query": term, "source": src,
                    "tag": f"{gid}_{src}_{term[:40]}",
                })
    # Nguon rieng cho nhom E/F (AI security + provenance): them zenodo, europepmc, github, hf
    for gid in ("E", "F"):
        for term in GROUPS[gid]["terms"][:8]:
            for src in ("zenodo", "europepmc", "github"):
                jobs.append({
                    "kind": "term", "group": gid, "group_name": GROUPS[gid]["name"],
                    "query": term, "source": src,
                    "tag": f"{gid}_{src}_{term[:40]}",
                })
    # Nguon phu: zbMATH cho nhom G va A (toan hoc)
    for gid in ("A", "G"):
        for term in GROUPS[gid]["terms"][:10]:
            jobs.append({
                "kind": "term", "group": gid, "group_name": GROUPS[gid]["name"],
                "query": term, "source": "zbmath",
                "tag": f"{gid}_zbmath_{term[:40]}",
            })
    # Truy van Boolean
    for tag, groups, q in BOOLEAN_QUERIES:
        for src in ("arxiv", "crossref", "openalex"):
            jobs.append({
                "kind": "boolean", "group": groups, "group_name": "BOOLEAN",
                "query": q, "source": src, "tag": f"{tag}_{src}",
            })
    # Truy van dataset (Phase 11)
    for term in ["agent execution trace", "llm tool use trajectory",
                 "taint analysis benchmark", "provenance graph dataset",
                 "agent security benchmark", "prompt injection benchmark",
                 "information flow dataset", "causal dependency graph"]:
        for src in ("huggingface", "zenodo", "github"):
            jobs.append({
                "kind": "dataset", "group": "D", "group_name": "DATASET",
                "query": term, "source": src, "tag": f"DS_{src}_{term[:30]}",
            })
    return jobs


def load_state() -> dict:
    if os.path.exists(STATE_PATH):
        try:
            with open(STATE_PATH, encoding="utf-8") as fh:
                return json.load(fh)
        except (json.JSONDecodeError, OSError):
            pass
    return {}


def save_state(state: dict) -> None:
    with open(STATE_PATH, "w", encoding="utf-8") as fh:
        json.dump(state, fh, ensure_ascii=False, indent=2)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", type=int, default=0,
                    help="So job thuc thi moi lan (0 = het)")
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--max-rows", type=int, default=60)
    args = ap.parse_args()

    os.makedirs(DB_DIR, exist_ok=True)
    os.makedirs(PROTO_DIR, exist_ok=True)

    state = load_state()
    if args.status:
        s = state.get("search", {})
        print(f"Jobs total     : {s.get('total_jobs','?')}")
        print(f"Jobs da xong   : {s.get('done_jobs',0)}")
        print(f"Records thu    : {s.get('raw_records',0)}")
        print(f"Queries da chay: {len(s.get('completed',[]))}")
        return 0

    jobs = build_jobs()
    done = set(state.get("search", {}).get("completed", []))
    todo = [j for j in jobs if j["tag"] not in done]
    if args.batch:
        todo = todo[: args.batch]

    print(f"Tong cong viec : {len(jobs)}")
    print(f"Da xong        : {len(done)}")
    print(f"Con lai        : {len(todo)}")
    print(f"Batch nay      : {len(todo) if not args.batch else min(len(todo), args.batch)}")
    print()

    out_csv = os.path.join(DB_DIR, "MASTER_LITERATURE_DATABASE.csv")
    cols = ["rec_key", "source", "title", "authors", "year", "venue", "doi",
            "arxiv_id", "url", "abstract", "categories", "query_tag",
            "query_group", "query_text", "searched_at", "cited_by", "is_oa",
            "dedup_status", "screening_decision", "screening_reason",
            "access_level", "included_final"]
    exists = os.path.exists(out_csv)
    f = Fetcher()
    n_rec = 0
    n_new = 0
    with open(out_csv, "a", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        if not exists:
            w.writeheader()
        for i, job in enumerate(todo, 1):
            src_name, fn = SEARCHERS[job["source"]]
            recs = fn(f, job["query"], args.max_rows)
            for r in recs:
                r["rec_key"] = _key(r.get("title", ""), r.get("doi", ""))
                r["query_tag"] = job["tag"]
                r["query_group"] = job["group"]
                r["query_text"] = job["query"]
                r["searched_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
                r.setdefault("cited_by", "")
                r.setdefault("is_oa", "")
                r["dedup_status"] = "UNIQUE"
                r["screening_decision"] = ""
                r["screening_reason"] = ""
                r["access_level"] = ""
                r["included_final"] = ""
                w.writerow({c: r.get(c, "") for c in cols})
                n_rec += 1
                n_new += 1
            done.add(job["tag"])
            state.setdefault("search", {})
            state["search"].update({
                "total_jobs": len(jobs),
                "done_jobs": len(done),
                "raw_records": state["search"].get("raw_records", 0) + n_rec,
                "completed": sorted(done),
                "last_batch_at": time.strftime("%Y-%m-%d %H:%M:%S"),
                "next_action": "continue remaining jobs" if len(done) < len(jobs)
                else "screening stage",
            })
            save_state(state)
            print(f"[{i}/{len(todo)}] {job['tag'][:58]:<60} {len(recs):>3} rec")
            if i % 10 == 0:
                print(f"    ... tong thu: {n_rec} ban ghi")

    f.save_log()
    print()
    print(f"Ban ghi ghi them : {n_rec}")
    print(f"Tong ban ghi    : {state['search']['raw_records']}")
    print(f"Jobs con lai    : {len(jobs) - len(done)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
