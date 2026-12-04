"""Try to identify and verify PACE, NeuroTaint, Fides and the CSUR survey authors
via Crossref bibliographic queries and the DataCite arXiv prefix.

Read-only w.r.t. the repository; writes only to _cache.
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CACHE = "_tools/audit/_cache/crossref_query_22.json"


def fetch(url):
    req = urllib.request.Request(
        url, headers={"User-Agent": "NCKH-audit/1.0 (mailto:audit@example.org)"}
    )
    with urllib.request.urlopen(req, timeout=40) as resp:
        return json.load(resp)


out = {}

# --- 1. Crossref bibliographic queries ---
QUERIES = {
    "neurotaint": "NeuroTaint",
    "pace_agent": "PACE prompt agent privacy",
    "fides": "Fides faithful trace diffusion LLM agents",
    "csur_survey": "Indexing Techniques for Graph Reachability Queries",
    "dbro": "DBRO dynamic bidirectional reachability oracle",
}

for name, q in QUERIES.items():
    url = "https://api.crossref.org/works?rows=8&query.bibliographic=" + urllib.parse.quote(q)
    try:
        data = fetch(url)
        items = data["message"]["items"]
        out[name] = []
        print("=== QUERY:", q, "===")
        for it in items:
            rec = {
                "title": (it.get("title") or [""])[0],
                "doi": it.get("DOI", ""),
                "container": (it.get("container-title") or [""])[0],
                "issued": str((it.get("issued") or {}).get("date-parts", "")),
                "type": it.get("type", ""),
                "authors": [
                    " ".join(filter(None, [a.get("given", ""), a.get("family", "")]))
                    for a in it.get("author", [])[:10]
                ],
                "publisher": it.get("publisher", ""),
            }
            out[name].append(rec)
            print("  %-52s %s" % (rec["title"][:52], rec["doi"]))
            print("      %s | %s | %s" % (rec["container"][:45], rec["issued"], rec["authors"][:4]))
        print()
    except urllib.error.HTTPError as e:
        out[name] = {"status": e.code}
        print("FAIL query %s -> HTTP %s" % (q, e.code))
    except Exception as e:  # noqa: BLE001
        out[name] = {"status": "ERR", "error": str(e)}
        print("ERR query %s -> %s" % (q, e))
    time.sleep(1.5)

# --- 2. DataCite arXiv prefix for Fides ---
print("=== DataCite arXiv prefix ===")
for doi in ["10.48550/arXiv.2505.23643", "10.48550/arXiv.2505.23643v1"]:
    url = "https://api.datacite.org/dois/" + urllib.parse.quote(doi, safe="")
    try:
        a = fetch(url)["data"]["attributes"]
        titles = a.get("titles") or []
        print("OK   %-30s %s" % (doi, titles[0]["title"] if titles else ""))
        print("      creators=%s" % "; ".join(c.get("name", "") for c in (a.get("creators") or []))[:200])
        out.setdefault("datacite_arxiv", {})[doi] = {
            "title": titles[0]["title"] if titles else "",
            "creators": [c.get("name", "") for c in (a.get("creators") or [])][:10],
            "publisher": a.get("publisher", ""),
            "year": a.get("publicationYear"),
        }
    except urllib.error.HTTPError as e:
        print("FAIL %-30s HTTP %s" % (doi, e.code))
        out.setdefault("datacite_arxiv", {})[doi] = {"status": e.code}
    except Exception as e:  # noqa: BLE001
        print("ERR  %-30s %s" % (doi, e))
    time.sleep(1.2)

json.dump(out, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("\nwrote", CACHE)
