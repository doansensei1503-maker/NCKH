"""Live Crossref verification for the DOIs to be listed in
22_DANH_MUC_TAI_LIEU_THAM_KHAO.md, plus candidate rescues for SEA 2025.

Read-only w.r.t. the repository; writes only to _cache.
"""
import json
import sys
import time
import urllib.error
import urllib.request

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CACHE = "_tools/audit/_cache/crossref_live_22.json"

DOIS = [
    "10.14778/1920841.1920879",      # GRAIL 2010
    "10.14778/3380750.3380753",      # P2H+ 2020
    "10.14778/3529337.3529348",      # DLCR 2022
    "10.14778/3734839.3734840",      # M2HL 2025
    "10.1109/ICDE55515.2023.00013",  # RLC
    "10.1109/ICDE55515.2023.00172",  # IFCA
    "10.1145/3451159",               # Chen & Singh TODS 2021
    "10.1145/3563339",               # Dyck-CFL PACMPL 2022
    "10.1145/3776737",               # CSUR survey
    "10.2139/ssrn.6976282",          # TTP SSRN
    "10.2139/ssrn.6973658",          # TTP SSRN (alt)
    "10.5281/zenodo.20786402",       # TTP primitive
    "10.5281/zenodo.20793383",       # TTP empirical
    "10.5281/zenodo.20838847",       # TTP companion
    "10.4230/LIPIcs.SEA.2025.9",     # SEA 2025 (candidate)
    "10.4230/LIPIcs.SEA.2025.9",     # SEA 2025 (case variant)
    "10.1145/3035918.3035955",       # Landmark 2017
    "10.1145/3614224.3628263",       # candidate Landmark ACM
    "10.1016/j.databases.2021.08",   # candidate DBL journal
    "10.1016/j.databases.2021.08.001",
    "10.14778/3607354.3607404",
    "10.1145/3531978.3532735",
    "10.1145/3564247.3564807",
    "10.1609/aaai.v40i14.35210",     # candidate NeuroTaint
    "10.1609/aaai.v38i9.28986",      # candidate NeuroTaint older
]

out = {}
for doi in DOIS:
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
    req = urllib.request.Request(url, headers={"User-Agent": "NCKH-audit/1.0 (mailto:audit@example.org)"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            msg = json.load(resp)["message"]
            out[doi] = {
                "status": 200,
                "title": (msg.get("title") or [""])[0],
                "container": (msg.get("container-title") or [""])[0],
                "volume": msg.get("volume", ""),
                "issue": msg.get("issue", ""),
                "page": msg.get("page", ""),
                "publisher": msg.get("publisher", ""),
                "type": msg.get("type", ""),
                "issued": str((msg.get("issued") or {}).get("date-parts", "")),
                "authors": [
                    " ".join(filter(None, [a.get("given", ""), a.get("family", "")]))
                    for a in msg.get("author", [])[:12]
                ],
            }
            print("OK   %-42s %s" % (doi, out[doi]["title"][:70]))
    except urllib.error.HTTPError as e:
        out[doi] = {"status": e.code}
        print("FAIL %-42s HTTP %s" % (doi, e.code))
    except Exception as e:  # noqa: BLE001
        out[doi] = {"status": "ERR", "error": str(e)}
        print("ERR  %-42s %s" % (doi, e))
    time.sleep(0.7)

json.dump(out, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("\nwrote", CACHE)
