"""Tai bang xep hang SCImago 2024 tu mirror cong khai (GitHub) de xac minh SJR quartile."""

from __future__ import annotations

import os
import sys
import urllib.request

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

UA = "NCKH-Research-Audit/1.0 (mailto:doansensei1503@gmail.com)"
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cache")
os.makedirs(CACHE, exist_ok=True)

URLS = [
    "https://raw.githubusercontent.com/RusiaL/SCImago/main/data/ScimagoJR-2024-CS-jour.csv",
    "https://raw.githubusercontent.com/RusiaL/SCImago/main/data/ScimagoJR-2024-SE-jour.csv",
    "https://raw.githubusercontent.com/RusiaL/SCImago/main/data/ScimagoJR-2024-CS-conf.csv",
]


def main() -> int:
    for u in URLS:
        name = u.rsplit("/", 1)[-1]
        dest = os.path.join(CACHE, name)
        if os.path.exists(dest) and os.path.getsize(dest) > 1000:
            print(f"SKIP {name} (da co)")
            continue
        try:
            req = urllib.request.Request(u, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=90) as r:
                body = r.read()
            with open(dest, "wb") as fh:
                fh.write(body)
            print(f"OK   {name:<52} {len(body):>9,d} bytes  {body.count(10):>5,d} lines")
        except Exception as exc:  # noqa: BLE001
            print(f"FAIL {name:<52} {type(exc).__name__}: {exc}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
