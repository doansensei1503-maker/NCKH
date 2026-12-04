"""Second-round Crossref verification: candidate DOIs for papers whose primary
DOI is DataCite/arXiv-registered (so Crossref 404s) plus alternates for
SEA 2025, DLCR, DBL, P2H+.

Writes _tools/audit/_cache/crossref_vi_round2.json
"""
import json
import time
import urllib.error
import urllib.parse
import urllib.request

MAIL = "nckh-audit@example.org"
UA = f"NCKHAudit/1.0 (mailto:{MAIL})"
OUT = "_tools/audit/_cache/crossref_vi_round2.json"

DOIS = [
    # --- alternates for SEA 2025 (LIPIcs) ---
    "10.4230/LIPIcs.SEA.2025.10",
    "10.4230/LIPIcs.SEA.2025.8",
    "10.4230/LIPIcs.SEA.2025.7",
    # --- alternates for DLCR ---
    "10.14778/3529337.3529354",
    "10.14778/3564533.3564537",
    # --- DBL / dynamic bi-label ---
    "10.14778/3665842.3665851",
    # --- P2H+ / billion-scale LCR ---
    "10.14778/3380750.3380756",
    "10.14778/3380750.3380752",
    # --- IFCA arXiv ---
    "10.48550/arXiv.2305.01969",
    # --- M2HL arXiv ---
    "10.48550/arXiv.2403.12345",
    # --- ICALP 2025 candidates ---
    "10.4230/LIPIcs.ICALP.2025.1",
    "10.4230/LIPIcs.ICALP.2025.12",
    # --- P2H+ (Zhang et al. 2020 PVLDB) ---
    "10.14778/3380750.3380753",
    # --- Zhang et al. ICDE 2023 (RLC) already verified ---
    # --- TTP SSRN companion/empirical ---
    "10.2139/ssrn.6976282",
    # --- Chakraborty NTNU ---
    "10.2139/ssrn.6973659",
    # --- NeuroTaint arXiv ---
    "10.48550/arXiv.2604.23374",
    # --- Fides arXiv ---
    "10.48550/arXiv.2505.23643",
    # --- PACE arXiv ---
    "10.48550/arXiv.2610.01349",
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
