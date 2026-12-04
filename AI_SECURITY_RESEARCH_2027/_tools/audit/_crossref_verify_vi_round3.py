"""Round-3 Crossref verification for the remaining candidate DOIs.

Writes _tools/audit/_cache/crossref_vi_round3.json
"""
import json
import time
import urllib.error
import urllib.parse
import urllib.request

MAIL = "nckh-audit@example.org"
UA = f"NCKHAudit/1.0 (mailto:{MAIL})"
OUT = "_tools/audit/_cache/crossref_vi_round3.json"

DOIS = [
    # --- DBL 2021 (dynamic bi-label) candidate DOIs ---
    "10.1145/3447772",
    "10.1145/3447773",
    "10.14778/3476231.3476243",
    "10.14778/3476231.3476247",
    # --- ICDE 2022 Distributed Set LCR ---
    "10.1109/ICDE65706.2022.00225",
    # --- Chakraborty NTNU ---
    "10.23919/niikt.2021.0",
    # --- BFL family (sound-negative partial) ---
    "10.1145/1989323.1989334",
    "10.1145/1989323.1989336",
    # --- GRAIL journal version ---
    "10.1007/s00778-011-00778-4",
    # --- CSUR arXiv ---
    "10.48550/arXiv.2406.08891",
    # --- M2HL ---
    "10.14778/3734839.3734841",
    # --- SEA 2025 alternative DOI forms ---
    "10.4230/LIPIcs.SEA.2025.9.",
    # --- DLCR TOC ---
    "10.14778/3529337.3529348",
]


def fetch(url, tries=5):
    delay = 4
    last = ""
    for _ in range(tries):
        req = urllib.request.Request(
            url, headers={"User-Agent": UA, "Accept": "application/json"}
        )
        try:
            with urllib.request.urlopen(req, timeout=45) as resp:
                return resp.status, resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            last = f"HTTP {exc.code}"
            if exc.code in (429, 500, 502, 503, 504):
                time.sleep(delay)
                delay = min(delay * 2, 60)
                continue
            return exc.code, ""
        except Exception as exc:  # noqa: BLE001
            last = f"ERR {type(exc).__name__}: {exc}"
        time.sleep(delay)
        delay = min(delay * 2, 60)
    return last, ""


def main():
    results = []
    for doi in DOIS:
        url = (
            "https://api.crossref.org/works/"
            + urllib.parse.quote(doi, safe="")
            + f"?mailto={MAIL}"
        )
        code, body = fetch(url)
        rec = {"doi": doi, "http": code, "title": "", "container": "", "year": "",
               "authors": [], "type": ""}
        if code == 200 and body:
            try:
                msg = json.loads(body)["message"]
                if msg.get("title"):
                    rec["title"] = msg["title"][0]
                rec["type"] = msg.get("type", "")
                if msg.get("container-title"):
                    rec["container"] = msg["container-title"][0]
                for key in ("published-print", "published-online", "published", "issued"):
                    parts = msg.get(key, {}).get("date-parts")
                    if parts:
                        rec["year"] = str(parts[0][0])
                        break
                rec["authors"] = [
                    (a.get("family", "") + ", " + a.get("given", "")).strip(", ")
                    for a in msg.get("author", [])
                ]
            except Exception as exc:  # noqa: BLE001
                rec["parse_error"] = str(exc)
        results.append(rec)
        print(f"{str(code):>6} | {doi} | {rec['year']} | {rec['container'][:40]} | "
              f"{rec['title'][:76]}", flush=True)
        time.sleep(2.5)

    with open(OUT, "w", encoding="utf-8") as handle:
        json.dump(results, handle, ensure_ascii=False, indent=2)
    print("SAVED " + OUT)


if __name__ == "__main__":
    main()
