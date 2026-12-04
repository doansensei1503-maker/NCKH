"""One-off Crossref verification for the VI starter-kit documents.

Queries https://api.crossref.org/works/{doi} for every DOI the VI documents cite
and writes a JSON report to _tools/audit/_cache/crossref_vi_final.json.

Run:  py.exe _tools/audit/_crossref_verify_vi_final.py
"""
import json
import time
import urllib.error
import urllib.parse
import urllib.request

MAIL = "nckh-audit@example.org"
UA = f"NCKHAudit/1.0 (mailto:{MAIL})"
OUT = "_tools/audit/_cache/crossref_vi_final.json"

DOIS = [
    # --- CSUR survey ---
    "10.1145/3776737",
    # --- GRAIL 2010 ---
    "10.14778/1920841.1920879",
    # --- DAGGER 2013 ---
    "10.14778/3380750.3380753",
    # --- Landmark 2017 ---
    "10.1145/3035918.3035955",
    # --- P2H+ 2020 ---
    "10.14778/3529337.3529348",
    # --- DLCR 2022 ---
    "10.1145/3563339",
    # --- SEA 2025 ---
    "10.4230/LIPIcs.SEA.2025.9",
    # --- M2HL 2025 ---
    "10.14778/3734839.3734840",
    # --- Chen & Singh TODS 2021 ---
    "10.1145/3451159",
    # --- Zhang et al. RLC ICDE 2023 ---
    "10.1109/ICDE55515.2023.00013",
    # --- IFCA ICDE 2023 ---
    "10.1109/ICDE55515.2023.00172",
    # --- TTP (Byrd) Zenodo preprints ---
    "10.5281/zenodo.20786402",
    "10.5281/zenodo.20793383",
    "10.5281/zenodo.20838847",
    # --- TTP SSRN version ---
    "10.2139/ssrn.6973658",
    # --- NeuroTaint ---
    "10.48550/arXiv.2604.23374",
    # --- PACE ---
    "10.48550/arXiv.2610.01349",
    # --- Fides ---
    "10.48550/arXiv.2505.23643",
    # --- RLC arXiv ---
    "10.48550/arXiv.2203.08606",
    # --- P2H+ arXiv? ---
    "10.48550/arXiv.2503.18813",
    # --- DBL 2021 ---
    "10.1145/3589334",
    # --- ICALP 2025 ---
    "10.4230/LIPIcs.ICALP.2025.12",
    # --- DBL / other candidates ---
    "10.1145/3375077",
    "10.1145/3366423",
    "10.1609/aaai.v34i04.6132",
    "10.1145/2899063.2899078",
    "10.1145/1802166.1802187",
]


def fetch(url, tries=6):
    delay = 5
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
        rec = {
            "doi": doi,
            "http": code,
            "title": "",
            "type": "",
            "container": "",
            "year": "",
            "authors": [],
            "volume": "",
            "issue": "",
            "page": "",
            "publisher": "",
        }
        if code == 200 and body:
            try:
                msg = json.loads(body)["message"]
                if msg.get("title"):
                    rec["title"] = msg["title"][0]
                rec["type"] = msg.get("type", "")
                if msg.get("container-title"):
                    rec["container"] = msg["container-title"][0]
                rec["publisher"] = msg.get("publisher", "")
                rec["volume"] = msg.get("volume", "")
                rec["issue"] = msg.get("issue", "")
                rec["page"] = msg.get("page", "")
                for key in (
                    "published-print",
                    "published-online",
                    "published",
                    "issued",
                    "created",
                ):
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
        print(
            f"{str(code):>6} | {doi} | {rec['year']} | {rec['container'][:42]} | "
            f"{rec['title'][:78]}",
            flush=True,
        )
        time.sleep(2.5)

    with open(OUT, "w", encoding="utf-8") as handle:
        json.dump(results, handle, ensure_ascii=False, indent=2)
    print("SAVED " + OUT)


if __name__ == "__main__":
    main()
