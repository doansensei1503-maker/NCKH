"""Second pass for foundational DOIs that hit Crossref rate limits.
Long sleeps, few queries, sequential.

Read-only w.r.t. the repository; writes only to _cache.
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CACHE = "_tools/audit/_cache/foundational_dois_22_pass2.json"

# (label, crossref_doi_or_None, bibliographic_query)
TARGETS = [
    ("tarjan1972", None, "Depth-First Search and Linear Graph Algorithms SIAM Journal on Computing 1972"),
    ("abiteboul_vianu1991", None, "Efficient Algorithms for Maintaining Transitive Closure of a DAG Abiteboul Vianu Algorithmica"),
    ("denning1976", None, "A Lattice Model of Secure Information Flow Communications of the ACM 1976"),
    ("flowdroid2014", "10.1145/2594291.2595156", None),
    ("tripp_shmatikov2005", None, "Taint Analysis with Language-Specific Libraries for Java Tripp Shmatikov CCS 2005"),
    ("shmatikov_tripp2005", None, "One Framework to Rule Them All Practical Improvements to Information-Flow-Analysis"),
    ("sabelfeld_scott2018", None, "A Survey of Information-Flow Control and Taint Analysis IEEE 2018 Sahu"),
    ("kitchenham2007", None, "Guidelines for Performing Systematic Literature Reviews in Software Engineering Kitchenham Charters technical report"),
    ("prismastatement2021", "10.1136/bmj.n71", None),
    ("voldman1989", None, "A transitive closure algorithm for DAGs Veldman"),
    ("yannakakis1989", None, "Efficient algorithms for testing subgraphs and large digraphs Yannakakis"),
]


def fetch(url):
    req = urllib.request.Request(
        url, headers={"User-Agent": "NCKH-audit/1.0 (mailto:audit@example.org)"}
    )
    with urllib.request.urlopen(req, timeout=45) as resp:
        return json.load(resp)


out = {}
for label, doi, q in TARGETS:
    rec = {"label": label, "doi": doi, "query": q}
    if doi:
        url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
        try:
            m = fetch(url)["message"]
            rec.update({
                "status": 200,
                "title": (m.get("title") or [""])[0],
                "container": (m.get("container-title") or [""])[0],
                "volume": m.get("volume", ""),
                "issue": m.get("issue", ""),
                "page": m.get("page", ""),
                "issued": str((m.get("issued") or {}).get("date-parts", "")),
                "authors": [
                    " ".join(filter(None, [a.get("given", ""), a.get("family", "")]))
                    for a in m.get("author", [])[:8]
                ],
            })
            print("OK   %-22s %s" % (label, rec["title"][:60]))
            print("     %s | v%s i%s p%s | %s | %s" % (
                rec["container"][:48], rec["volume"], rec["issue"], rec["page"],
                rec["issued"], rec["authors"][:5]))
        except urllib.error.HTTPError as e:
            rec["status"] = e.code
            print("FAIL %-22s HTTP %s" % (label, e.code))
        except Exception as e:  # noqa: BLE001
            rec["status"] = "ERR"
            rec["error"] = str(e)
            print("ERR  %-22s %s" % (label, e))
        out[label] = rec
        time.sleep(9.0)
        continue

    url = "https://api.crossref.org/works?rows=4&query.bibliographic=" + urllib.parse.quote(q)
    try:
        items = fetch(url)["message"]["items"]
        cand = []
        for it in items:
            cand.append({
                "title": (it.get("title") or [""])[0],
                "doi": it.get("DOI", ""),
                "container": (it.get("container-title") or [""])[0],
                "volume": it.get("volume", ""),
                "issue": it.get("issue", ""),
                "page": it.get("page", ""),
                "issued": str((it.get("issued") or {}).get("date-parts", "")),
                "authors": [
                    " ".join(filter(None, [a.get("given", ""), a.get("family", "")]))
                    for a in it.get("author", [])[:8]
                ],
            })
        rec["candidates"] = cand
        print("=== %s" % label)
        for c in cand:
            print("    %-54s %s" % (c["title"][:54], c["doi"]))
            print("       %s | v%s i%s p%s | %s | %s" % (
                c["container"][:40], c["volume"], c["issue"], c["page"],
                c["issued"], c["authors"][:4]))
    except urllib.error.HTTPError as e:
        rec["status"] = e.code
        print("FAIL %-22s HTTP %s" % (label, e.code))
    except Exception as e:  # noqa: BLE001
        rec["status"] = "ERR"
        rec["error"] = str(e)
        print("ERR  %-22s %s" % (label, e))
    out[label] = rec
    time.sleep(9.0)

json.dump(out, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("\nwrote", CACHE)
