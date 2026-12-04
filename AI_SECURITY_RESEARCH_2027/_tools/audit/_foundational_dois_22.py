"""Look up the CORRECT DOIs for foundational graph-algorithm and IFC papers by
bibliographic query. Never guess DOIs — always resolve them.

Read-only w.r.t. the repository; writes only to _cache.
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CACHE = "_tools/audit/_cache/foundational_dois_22.json"

QUERIES = {
    "tarjan1972": "Depth-First Search and Linear Graph Algorithms Tarjan",
    "abiteboul_vianu": "Efficient Algorithms for Maintaining Transitive Closure of a DAG Abiteboul Vianu",
    "denning1976": "A Lattice Model of Secure Information Flow Denning",
    "myers_liskov1997": "A Decentralized Model for Information Flow Control Myers Liskov",
    "flowdroid": "FlowDroid Precise Context Flow Field Object-sensitive Lifecycle-aware Taint Analysis",
    "landmark_sigmod": "Landmark Indexing for Evaluation of Label-Constrained Reachability Queries",
    "kjolstad_gjova": "Kjolstad Gjova label-constrained reachability",
    "chakraborty_nik": "Improved Graph Indexing Algorithms for Label-Constrained Reachability Queries",
    "yang2022_icde": "Yang Gao Zhou reachability index label-constrained",
    "prisma": "PRISMA 2020 statement updated guideline reporting systematic reviews",
    "shmatikov_tripp": "One Framework to Rule Them All Practical Improvements to Information-Flow-Analysis",
    "sabelfeld_scott": "A Survey of Information-Flow Control and Taint Analysis Sabelfeld Scott",
    "tripp_shmatikov_java": "Taint Analysis with Language-Specific Libraries for Java Tripp Shmatikov",
    "kitchenham": "Guidelines for Performing Systematic Literature Reviews in Software Engineering",
    "hunter_mda": "Integrating the MD&A Method into the Systematic Review Process Hunter",
}


def fetch(url):
    req = urllib.request.Request(
        url, headers={"User-Agent": "NCKH-audit/1.0 (mailto:audit@example.org)"}
    )
    with urllib.request.urlopen(req, timeout=40) as resp:
        return json.load(resp)


out = {}
for name, q in QUERIES.items():
    url = "https://api.crossref.org/works?rows=5&query.bibliographic=" + urllib.parse.quote(q)
    try:
        items = fetch(url)["message"]["items"]
        recs = []
        print("=== %s :: %s" % (name, q))
        for it in items:
            rec = {
                "title": (it.get("title") or [""])[0],
                "doi": it.get("DOI", ""),
                "container": (it.get("container-title") or [""])[0],
                "volume": it.get("volume", ""),
                "issue": it.get("issue", ""),
                "page": it.get("page", ""),
                "issued": str((it.get("issued") or {}).get("date-parts", "")),
                "type": it.get("type", ""),
                "authors": [
                    " ".join(filter(None, [a.get("given", ""), a.get("family", "")]))
                    for a in it.get("author", [])[:8]
                ],
            }
            recs.append(rec)
            print("  %-56s %s" % (rec["title"][:56], rec["doi"]))
            print("      %s | v%s i%s p%s | %s | %s" % (
                rec["container"][:42], rec["volume"], rec["issue"], rec["page"],
                rec["issued"], rec["authors"][:3]))
        out[name] = recs
        print()
    except Exception as e:  # noqa: BLE001
        print("FAIL %s -> %s" % (q, e))
        out[name] = {"error": str(e)}
    time.sleep(2.0)

json.dump(out, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("wrote", CACHE)
