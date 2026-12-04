import json, sys, time, urllib.request, urllib.parse, urllib.error

MAIL = "research@example.org"
UA = f"NCKHAudit/1.0 (mailto:{MAIL})"

DOIS = [
    "10.1145/3776737",
    "10.14778/1920841.1920879",
    "10.14778/3380750.3380753",
    "10.1145/3035918.3035955",
    "10.14778/3529337.3529348",
    "10.4230/LIPIcs.SEA.2025.9",
    "10.14778/3734839.3734840",
    "10.1145/3451159",
    "10.1109/icde55515.2023.00013",
    "10.1109/icde55515.2023.00172",
    "10.1145/3563339",
    "10.1109/icde65706.2022.00225",
    "10.5281/zenodo.20786402",
    "10.5281/zenodo.20793383",
    "10.5281/zenodo.20838847",
    "10.2139/ssrn.6973658",
    "10.48550/arXiv.2505.23643",
    "10.48550/arXiv.2604.23374",
    "10.48550/arXiv.2610.01349",
    "10.48550/arXiv.2203.08606",
    "10.48550/arXiv.2503.18813",
    "10.1145/3589334",
    "10.4230/LIPIcs.ICALP.2025.12",
]


def fetch(url, tries=6):
    delay = 5
    last = ""
    for _ in range(tries):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.status, r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}"
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(delay)
                delay = min(delay * 2, 60)
                continue
            return e.code, ""
        except Exception as e:  # noqa: BLE001
            last = f"ERR {type(e).__name__}: {e}"
            time.sleep(delay)
            delay = min(delay * 2, 60)
    return last, ""


results = []
for doi in DOIS:
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="") + f"?mailto={MAIL}"
    code, body = fetch(url)
    rec = {"doi": doi, "http": code, "title": "", "type": "", "container": "", "year": "", "authors": []}
    if code == 200 and body:
        try:
            m = json.loads(body)["message"]
            if m.get("title"):
                rec["title"] = m["title"][0]
            rec["type"] = m.get("type", "")
            if m.get("container-title"):
                rec["container"] = m["container-title"][0]
            for k in ("published-print", "published-online", "published", "issued"):
                if m.get(k, {}).get("date-parts"):
                    rec["year"] = str(m[k]["date-parts"][0][0])
                    break
            rec["authors"] = [
                (a.get("family", "") + ", " + a.get("given", "")).strip(", ")
                for a in m.get("author", [])
            ]
        except Exception as e:  # noqa: BLE001
            rec["parse_error"] = str(e)
    results.append(rec)
    print(f"{code!s:>6} | {doi} | {rec['year']} | {rec['container'][:48]} | {rec['title'][:80]}", flush=True)
    time.sleep(3)

with open("_tools/audit/_cache/crossref_verify_vi.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
print("SAVED")
