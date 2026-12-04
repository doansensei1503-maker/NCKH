"""
Tìm kiếm học thuật độc lập trên các nguồn công khai, không cần khóa API.

Nguồn (tất cả đều trả lời 200/202 khi truy cập được):
  - OpenAlex   (api.openalex.org)      -- mở, rất lớn
  - Crossref   (api.crossref.org)      -- mở, DOI chuẩn
  - DBLP       (dblp.org/search/publ)  -- mở, CS chất lượng cao
  - arXiv      (export.arxiv.org)      -- mở, preprint CS

Không dùng Semantic Scholar (HTTP 429 từ IP này) và không dùng Google Scholar
(chặn bot).  Không dùng khóa API nào.

Nguyên tắc
----------
CHỈ ĐỌC và CHỈ GHI vào _tools/.  Không thực thi mã nghiên cứu nào.

Cách chạy
---------
    py.exe _tools/lit_search.py --out _tools/lit_search_results.json
"""

from __future__ import annotations

import argparse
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

# ---------------------------------------------------------------------------
# Nhóm từ khóa bắt buộc (Mục VI §2 của yêu cầu)
# ---------------------------------------------------------------------------

QUERY_GROUPS: dict[str, list[str]] = {
    "dynamic_label_constrained": [
        "dynamic label-constrained reachability",
        "incremental label-constrained reachability",
        "label-constrained reachability dynamic graph",
        "dynamic transitive closure label constraint",
    ],
    "partial_reachability_index": [
        "partial reachability index",
        "reachability index without false negatives",
        "sound negative reachability certificate",
        "reachability index false negatives",
    ],
    "dynamic_graph_reachability": [
        "dynamic graph reachability memory constraint",
        "incremental transitive closure",
        "incremental graph reachability caching",
        "bounded-memory reachability index",
        "exact reachability cache",
    ],
    "policy_filtered_reachability": [
        "policy-filtered graph reachability",
        "access control reachability index",
        "provenance reachability security index",
    ],
    "regular_path_queries": [
        "regular path query indexing",
        "dynamic regular path queries",
        "path-constrained reachability index",
    ],
    "incremental_maintenance": [
        "incremental view maintenance",
        "incremental datalog",
        "differential dataflow",
        "monotone fixed-point incremental evaluation",
    ],
    "information_flow_control": [
        "graph-based information-flow control",
        "taint tracking provenance graph",
        "information flow control agent provenance",
    ],
    "ai_agent_provenance": [
        "AI agent provenance",
        "LLM agent taint tracking",
        "provenance-based security enforcement agent",
        "prompt injection provenance graph",
    ],
    "formal_verification_agents": [
        "abstract interpretation security analysis",
        "runtime verification AI agents",
        "formal verification LLM agent",
    ],
    "agent_guardrails": [
        "agent guardrail runtime enforcement",
        "tool invocation policy enforcement LLM agent",
        "privilege control LLM agent",
    ],
}

HIGH_RELEVANCE_TERMS = [
    "label-constrained", "label constrained", "reachability index", "reachability query",
    "incremental reachability", "dynamic reachability", "transitive closure",
    "partial index", "sound absence", "certified absence", "negative certificate",
    "false negative", "regular path quer", "provenance graph", "taint",
    "information-flow", "information flow", "incremental view maintenance",
    "differential dataflow", "abstract interpretation", "fixed-point", "fixed point",
]


def fetch(url: str, retries: int = 2) -> str | None:
    """Tải URL, có thử lại nhẹ.  Trả None nếu thất bại."""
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


# ---------------------------------------------------------------------------
# Nguồn: OpenAlex
# ---------------------------------------------------------------------------


def search_openalex(query: str, per_page: int = 25) -> list[dict]:
    url = ("https://api.openalex.org/works?search=" + urllib.parse.quote(query)
           + f"&per-page={per_page}&select=id,doi,title,publication_year,type,"
             "authorships,primary_location,cited_by_count")
    raw = fetch(url)
    if not raw:
        return []
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return []
    out = []
    for w in data.get("results", []):
        authors = []
        for a in (w.get("authorships") or [])[:12]:
            n = (a.get("author") or {}).get("display_name")
            if n:
                authors.append(n)
        loc = w.get("primary_location") or {}
        src = (loc.get("source") or {}).get("display_name")
        out.append({
            "source": "openalex",
            "title": w.get("title"),
            "authors": authors,
            "year": w.get("publication_year"),
            "doi": w.get("doi"),
            "venue": src,
            "type": w.get("type"),
            "citations": w.get("cited_by_count"),
            "url": loc.get("landing_page_url"),
            "query": query,
        })
    return out


# ---------------------------------------------------------------------------
# Nguồn: Crossref
# ---------------------------------------------------------------------------


def search_crossref(query: str, rows: int = 20) -> list[dict]:
    url = ("https://api.crossref.org/works?query.bibliographic="
           + urllib.parse.quote(query)
           + f"&rows={rows}&select=DOI,title,author,issued,container-title,type,is-referenced-by-count")
    raw = fetch(url)
    if not raw:
        return []
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return []
    out = []
    for w in data.get("message", {}).get("items", []):
        authors = []
        for a in (w.get("author") or [])[:12]:
            nm = " ".join(x for x in [a.get("given"), a.get("family")] if x)
            if nm:
                authors.append(nm)
        title = (w.get("title") or [None])[0]
        year = None
        try:
            year = w["issued"]["date-parts"][0][0]
        except (KeyError, IndexError, TypeError):
            pass
        out.append({
            "source": "crossref",
            "title": title,
            "authors": authors,
            "year": year,
            "doi": w.get("DOI"),
            "venue": (w.get("container-title") or [None])[0],
            "type": w.get("type"),
            "citations": w.get("is-referenced-by-count"),
            "url": w.get("DOI"),
            "query": query,
        })
    return out


# ---------------------------------------------------------------------------
# Nguồn: DBLP
# ---------------------------------------------------------------------------


def search_dblp(query: str, hits: int = 25) -> list[dict]:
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
        if info.get("year"):
            try:
                year = int(info["year"])
            except ValueError:
                pass
        out.append({
            "source": "dblp",
            "title": clean(info.get("title")),
            "authors": a_list,
            "year": year,
            "doi": info.get("doi"),
            "venue": info.get("venue"),
            "type": info.get("type"),
            "citations": None,
            "url": info.get("ee"),
            "query": query,
        })
    return out


# ---------------------------------------------------------------------------
# Nguồn: arXiv
# ---------------------------------------------------------------------------


def search_arxiv(query: str, max_results: int = 25) -> list[dict]:
    url = ("https://export.arxiv.org/api/query?search_query=all:"
           + urllib.parse.quote(query)
           + f"&max_results={max_results}&sortBy=relevance")
    raw = fetch(url)
    if not raw:
        return []
    out = []
    entries = re.findall(r"<entry>(.*?)</entry>", raw, re.S)
    for e in entries:
        def tag(name: str) -> str:
            m = re.search(rf"<{name}[^>]*>(.*?)</{name}>", e, re.S)
            return clean(m.group(1)) if m else ""

        authors = re.findall(r"<name>(.*?)</name>", e)
        aid = tag("id")
        arxiv_id = ""
        m = re.search(r"arxiv\.org/abs/([^v]+)", aid)
        if m:
            arxiv_id = m.group(1)
        published = tag("published")
        year = None
        if len(published) >= 4:
            year = int(published[:4])
        primary = ""
        m = re.search(r'<arxiv:primary_category[^>]*term="([^"]+)"', e)
        if m:
            primary = m.group(1)
        out.append({
            "source": "arxiv",
            "title": tag("title"),
            "authors": [clean(a) for a in authors][:12],
            "year": year,
            "doi": "",
            "venue": f"arXiv:{primary}" if primary else "arXiv",
            "type": "preprint",
            "citations": None,
            "url": aid,
            "arxiv_id": arxiv_id,
            "query": query,
        })
    return out


SOURCES = {
    "openalex": search_openalex,
    "crossref": search_crossref,
    "dblp": search_dblp,
    "arxiv": search_arxiv,
}


def relevance_score(title: str, extra: str) -> int:
    """Đếm số cụm từ khóa phân biệt xuất hiện trong tiêu đề + venue."""
    blob = f"{title} {extra}".lower()
    return sum(1 for t in HIGH_RELEVANCE_TERMS if t in blob)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(BASE, "_tools", "lit_search_results.json"))
    ap.add_argument("--sources", default="openalex,crossref,dblp,arxiv")
    ap.add_argument("--delay", type=float, default=1.2,
                    help="giay ngi giua cac truy van")
    args = ap.parse_args()

    wanted = [s.strip() for s in args.sources.split(",") if s.strip()]
    results: list[dict] = []
    failures: list[dict] = []

    total_queries = sum(len(v) for v in QUERY_GROUPS.values())
    done = 0

    for group, queries in QUERY_GROUPS.items():
        for q in queries:
            done += 1
            for src in wanted:
                fn = SOURCES.get(src)
                if not fn:
                    continue
                got = fn(q)
                if not got:
                    failures.append({"source": src, "query": q, "group": group})
                    print(f"  [{done}/{total_queries}] {src:<10} {q[:44]:<46} -> 0 ket qua")
                else:
                    print(f"  [{done}/{total_queries}] {src:<10} {q[:44]:<46} -> {len(got)} ket qua")
                for r in got:
                    r["group"] = group
                    r["relevance"] = relevance_score(
                        r.get("title") or "", r.get("venue") or "")
                results.extend(got)
                time.sleep(args.delay)

    merged: dict[str, dict] = {}
    for r in results:
        key = (r.get("doi") or r.get("arxiv_id") or r.get("url")
               or (r.get("title") or "").lower().strip())
        if key in merged:
            m = merged[key]
            if r["source"] not in m["also_found_in"]:
                m["also_found_in"].append(r["source"])
            for f in ("doi", "authors", "venue", "year", "citations", "url"):
                if not m.get(f) and r.get(f):
                    m[f] = r[f]
            m["relevance"] = max(m["relevance"], r["relevance"])
        else:
            merged[key] = dict(r)
            merged[key]["also_found_in"] = []

    uniq = list(merged.values())
    uniq.sort(key=lambda r: (-r.get("relevance", 0), -(r.get("year") or 0)))

    payload = {
        "meta": {
            "total_queries": total_queries,
            "sources_used": wanted,
            "raw_hits": len(results),
            "unique_works": len(uniq),
            "failures": failures,
        },
        "works": uniq,
    }
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=2)

    print()
    print("=" * 90)
    print(f"Truy van : {total_queries}")
    print(f"Nguon    : {', '.join(wanted)}")
    print(f"Raw hits : {len(results)}")
    print(f"Unique   : {len(uniq)}")
    print(f"Failures : {len(failures)}")
    print(f"--> Ghi ra: {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())