"""Lay bang xep hang SJR 2024 tu cac mirror HTML (dung SSL context khong xac minh
chi doc, khong dung de truy cap noi dung bi chan)."""

from __future__ import annotations

import os
import re
import ssl
import sys
import urllib.request

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "_cache")
os.makedirs(CACHE, exist_ok=True)
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 NCKH-Research-Audit/1.0"

URLS = [
    ("sjr_ctm_2024.html",
     "https://kniznica.umb.sk/app/cmsSiteBoxAttachment.php?ID=6317&cmsDataID=0"),
]


def main() -> int:
    for name, u in URLS:
        dest = os.path.join(CACHE, name)
        try:
            req = urllib.request.Request(u, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120, context=CTX) as r:
                body = r.read()
            with open(dest, "wb") as fh:
                fh.write(body)
            text = body.decode("utf-8", errors="replace")
            rows = re.findall(r"<tr[^>]*>(.*?)</tr>", text, re.S)
            print(f"OK {name}: {len(body):,d} bytes, {len(rows)} table rows")
            for probe in ("ACM Transactions on Graph Theory", "Discrete Applied Mathematics",
                          "Data &amp; Knowledge", "Computational Biology and Bioinformatics",
                          "Journal of Information Security and Cyber", "Big Data and Information Analytics",
                          "Journal of Information Technology Research",
                          "Information Assurance and Cybersecurity", "Technology and Society",
                          "Photonics", "Lecture Notes in Computer Science"):
                hit = [x for x in rows if probe.lower() in x.lower()]
                if hit:
                    cells = [re.sub(r"<[^>]+>", "", c).strip()
                             for c in re.split(r"</t[dh]>", hit[0])]
                    cells = [c for c in cells if c]
                    print(f"   {probe[:48]:<50} {cells[:6]}")
                else:
                    print(f"   {probe[:48]:<50} NOT FOUND")
        except Exception as exc:  # noqa: BLE001
            print(f"FAIL {name}: {type(exc).__name__}: {exc}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
