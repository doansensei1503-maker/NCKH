"""Verify DOIs that Crossref does not carry (LIPIcs + Zenodo are DataCite-registered)
and retry the rate-limited RLC DOI.

Read-only w.r.t. the repository; writes only to _cache.
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CACHE = "_tools/audit/_cache/datacite_live_22.json"

DATACITE = [
    "10.4230/LIPIcs.SEA.2025.9",
    "10.5281/zenodo.20786402",
    "10.5281/zenodo.20793383",
    "10.5281/zenodo.20838847",
]

CROSSREF_RETRY = [
    "10.1109/ICDE55515.2023.00013",
    "10.1109/icde55515.2023.00013",
]


def get_json(url):
    req = urllib.request.Request(
        url, headers={"User-Agent": "NCKH-audit/1.0 (mailto:audit@example.org)"}
    )
    with urllib.request.urlopen(req, timeout=40) as resp:
        return json.load(resp)


out = {"datacite": {}, "crossref_retry": {}}

print("=== DataCite (LIPIcs / Zenodo) ===")
for doi in DATACITE:
    url = "https://api.datacite.org/dois/" + urllib.parse.quote(doi, safe="")
    try:
        data = get_json(url)
        attrs = data["data"]["attributes"]
        titles = attrs.get("titles") or []
        title = titles[0]["title"] if titles else ""
        creators = attrs.get("creators") or []
        names = [c.get("name", "") for c in creators][:12]
        out["datacite"][doi] = {
            "status": 200,
            "title": title,
            "publisher": attrs.get("publisher", ""),
            "year": attrs.get("publicationYear"),
            "creators": names,
            "doi_url": attrs.get("url", ""),
        }
        print("OK   %-30s %s" % (doi, title[:75]))
        print("      publisher=%s year=%s" % (attrs.get("publisher", "")[:40], attrs.get("publicationYear")))
        print("      creators=%s" % "; ".join(names)[:200])
    except urllib.error.HTTPError as e:
        out["datacite"][doi] = {"status": e.code}
        print("FAIL %-30s HTTP %s" % (doi, e.code))
    except Exception as e:  # noqa: BLE001
        out["datacite"][doi] = {"status": "ERR", "error": str(e)}
        print("ERR  %-30s %s" % (doi, e))
    time.sleep(1.0)

print()
print("=== Crossref retry (RLC) ===")
for doi in CROSSREF_RETRY:
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
    try:
        msg = get_json(url)["message"]
        rec = {
            "status": 200,
            "title": (msg.get("title") or [""])[0],
            "container": (msg.get("container-title") or [""])[0],
            "volume": msg.get("volume", ""),
            "issue": msg.get("issue", ""),
            "page": msg.get("page", ""),
            "publisher": msg.get("publisher", ""),
            "issued": str((msg.get("issued") or {}).get("date-parts", "")),
            "authors": [
                " ".join(filter(None, [a.get("given", ""), a.get("family", "")]))
                for a in msg.get("author", [])[:12]
            ],
        }
        out["crossref_retry"][doi] = rec
        print("OK   %-34s %s" % (doi, rec["title"][:75]))
        print("      container=%s vol=%s pages=%s" % (rec["container"][:60], rec["volume"], rec["page"]))
        print("      authors=%s" % "; ".join(rec["authors"])[:220])
    except urllib.error.HTTPError as e:
        out["crossref_retry"][doi] = {"status": e.code}
        print("FAIL %-34s HTTP %s" % (doi, e.code))
    except Exception as e:  # noqa: BLE001
        out["crossref_retry"][doi] = {"status": "ERR", "error": str(e)}
        print("ERR  %-34s %s" % (doi, e))
    time.sleep(4.0)

json.dump(out, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("\nwrote", CACHE)
