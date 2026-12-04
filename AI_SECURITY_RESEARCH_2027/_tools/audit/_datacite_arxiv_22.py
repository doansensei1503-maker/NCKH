"""Verify the three arXiv papers via DataCite's 10.48550/arXiv.* prefix:
  NeuroTaint  2604.23374
  PACE        2610.01349
  Fides       2505.23643
Also verify the NIK DOI candidate for Chakraborty et al. (10.23919/niikt.2021.0).

Read-only w.r.t. the repository; writes only to _cache.
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CACHE = "_tools/audit/_cache/datacite_arxiv_22.json"

DATACITE = [
    "10.48550/arXiv.2604.23374",
    "10.48550/arXiv.2610.01349",
    "10.48550/arXiv.2505.23643",
]
CROSSREF = [
    "10.23919/niikt.2021.0",
    "10.1109/icde65706.2022.00225",
    "10.48550/arXiv.2604.23374",
]

out = {"datacite": {}, "crossref": {}}


def fetch(url):
    req = urllib.request.Request(
        url, headers={"User-Agent": "NCKH-audit/1.0 (mailto:audit@example.org)"}
    )
    with urllib.request.urlopen(req, timeout=40) as resp:
        return json.load(resp)


print("=== DataCite arXiv prefix ===")
for doi in DATACITE:
    url = "https://api.datacite.org/dois/" + urllib.parse.quote(doi, safe="")
    try:
        a = fetch(url)["data"]["attributes"]
        titles = a.get("titles") or []
        creators = [c.get("name", "") for c in (a.get("creators") or [])]
        rec = {
            "title": titles[0]["title"] if titles else "",
            "creators": creators,
            "publisher": a.get("publisher", ""),
            "year": a.get("publicationYear"),
            "url": a.get("url", ""),
            "dates": [d.get("date") for d in (a.get("dates") or [])],
        }
        out["datacite"][doi] = rec
        print("OK   %s" % doi)
        print("     title : %s" % rec["title"][:110])
        print("     by    : %s" % "; ".join(creators)[:220])
        print("     year  : %s  publisher=%s" % (rec["year"], rec["publisher"][:45]))
    except urllib.error.HTTPError as e:
        out["datacite"][doi] = {"status": e.code}
        print("FAIL %s -> HTTP %s" % (doi, e.code))
    except Exception as e:  # noqa: BLE001
        out["datacite"][doi] = {"status": "ERR", "error": str(e)}
        print("ERR  %s -> %s" % (doi, e))
    time.sleep(1.2)

print()
print("=== Crossref ===")
for doi in CROSSREF:
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
    try:
        msg = fetch(url)["message"]
        rec = {
            "title": (msg.get("title") or [""])[0],
            "container": (msg.get("container-title") or [""])[0],
            "volume": msg.get("volume", ""),
            "issue": msg.get("issue", ""),
            "page": msg.get("page", ""),
            "issued": str((msg.get("issued") or {}).get("date-parts", "")),
            "authors": [
                " ".join(filter(None, [a.get("given", ""), a.get("family", "")]))
                for a in msg.get("author", [])[:12]
            ],
        }
        out["crossref"][doi] = rec
        print("OK   %s" % doi)
        print("     title : %s" % rec["title"][:110])
        print("     cont  : %s | v%s i%s p%s | %s" % (
            rec["container"][:45], rec["volume"], rec["issue"], rec["page"], rec["issued"]))
        print("     by    : %s" % "; ".join(rec["authors"])[:220])
    except urllib.error.HTTPError as e:
        out["crossref"][doi] = {"status": e.code}
        print("FAIL %s -> HTTP %s" % (doi, e.code))
    except Exception as e:  # noqa: BLE001
        out["crossref"][doi] = {"status": "ERR", "error": str(e)}
        print("ERR  %s -> %s" % (doi, e))
    time.sleep(2.5)

json.dump(out, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("\nwrote", CACHE)
