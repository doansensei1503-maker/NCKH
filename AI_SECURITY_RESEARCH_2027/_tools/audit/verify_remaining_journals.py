"""Xac minh metadata tap chi con lai qua OpenAlex (ten, ISSN, publisher, subjects)."""

from __future__ import annotations

import json
import os
import ssl
import sys
import time
import urllib.parse
import urllib.request

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE
UA = "NCKH-Research-Audit/1.0 (mailto:doansensei1503@gmail.com)"

PROBES = [
    "ACM Transactions on Graph Theory and Applications",
    "Discrete Applied Mathematics",
    "Data & Knowledge Engineering",
    "IEEE Transactions on Computational Biology and Bioinformatics",
    "Journal of Information Security and Cyber Applications",
    "Big Data and Information Analytics",
    "Journal of Information Technology Research",
    "International Journal of Information Assurance and Cybersecurity",
    "IEEE Transactions on Technology and Society",
    "Photonics",
    "Lecture Notes in Computer Science",
    "Proceedings of the National Academy of Sciences",
    "Applied Cryptography and Network Security",
    "Science",
]


def main() -> int:
    for p in PROBES:
        u = ("https://api.openalex.org/sources?search="
             + urllib.parse.quote(p) + "&per-page=3")
        try:
            req = urllib.request.Request(u, headers={"User-Agent": UA})
            d = json.load(urllib.request.urlopen(req, timeout=45, context=CTX))
            results = d.get("results", [])
            best = None
            for r in results:
                if r.get("display_name", "").lower() == p.lower():
                    best = r
                    break
            if best is None and results:
                best = results[0]
            if best:
                topics = ", ".join(t.get("display_name", "")
                                   for t in (best.get("topics") or [])[:4])
                print(f"{p[:52]:<54} | {best.get('display_name')[:52]:<54} | "
                      f"issn={best.get('issn_l')} | h={best.get('h_index')} | "
                      f"type={best.get('type')} | {topics}")
            else:
                print(f"{p[:52]:<54} | NOT FOUND")
        except Exception as exc:  # noqa: BLE001
            print(f"{p[:52]:<54} | ERR {type(exc).__name__}: {exc}")
        time.sleep(0.3)
    return 0


if __name__ == "__main__":
    sys.exit(main())
