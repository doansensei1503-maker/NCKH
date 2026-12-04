"""Third pass: the remaining foundational DOIs, one at a time with long sleeps
to stay under Crossref's rate limit. Sequential and patient.

Read-only w.r.t. the repository; writes only to _cache.
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CACHE = "_tools/audit/_cache/foundational_dois_22_pass3.json"

# (label, doi_to_test, query)
TARGETS = [
    ("flowdroid2014", "10.1145/2594291.2595156", None),
    ("flowdroid2014_q", None, "FlowDroid Precise Context Flow Field Object-sensitive Lifecycle-aware Taint Analysis for Android Apps PLDI 2014"),
    ("tarjan1972_q", None, "Tarjan Depth-First Search and Linear Graph Algorithms SIAM Journal on Computing volume 1 1972"),
    ("tripp_shmatikov2005_q", None, "Taint Analysis with Language-Specific Libraries for Java CCS 2005 Tripp Shmatikov"),
    ("shmatikov_tripp2005_q", None, "One Framework to Rule Them All Practical Improvements to Information-Flow-Analysis Shmatikov Tripp"),
    ("sabelfeld_scott2018_q", None, "A Survey of Information-Flow Control and Taint Analysis Sabelfeld Scott 2018"),
    ("kitchenham2007_q", None, "Guidelines for Performing Systematic Literature Reviews in Software Engineering Kitchenham Charters"),
    ("abiteboul_vianu1991_q", None, "Abiteboul Vianu Maintaining transitive closure of a directed graph Algorithmica 1991"),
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
    try:
        if doi:
            url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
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
            print("OK   %-26s %s" % (label, rec["title"][:58]))
            print("     %s | v%s i%s p%s | %s | %s" % (
                rec["container"][:46], rec["volume"], rec["issue"], rec["page"],
                rec["issued"], rec["authors"][:5]))
        else:
            url = "https://api.crossref.org/works?rows=4&query.bibliographic=" + urllib.parse.quote(q)
            items = fetch(url)["message"]["items"]
            cand = [{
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
            } for it in items]
            rec["candidates"] = cand
            print("=== %s" % label)
            for c in cand:
                print("    %-54s %s" % (c["title"][:54], c["doi"]))
                print("       %s | v%s i%s p%s | %s | %s" % (
                    c["container"][:40], c["volume"], c["issue"], c["page"],
                    c["issued"], c["authors"][:4]))
        out[label] = rec
    except urllib.error.HTTPError as e:
        rec["status"] = e.code
        print("FAIL %-26s HTTP %s" % (label, e.code))
        out[label] = rec
    except Exception as e:  # noqa: BLE001
        rec["status"] = "ERR"
        rec["error"] = str(e)
        print("ERR  %-26s %s" % (label, e))
        out[label] = rec
    time.sleep(20.0)

json.dump(out, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("\nwrote", CACHE)
