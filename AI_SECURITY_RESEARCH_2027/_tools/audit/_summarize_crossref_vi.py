"""Summarise the three Crossref verification rounds into a compact table for the
VI documents. Read-only.
"""
import json
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

FILES = [
    "_tools/audit/_cache/crossref_vi_final.json",
    "_tools/audit/_cache/crossref_vi_round2.json",
    "_tools/audit/_cache/crossref_vi_round3.json",
]

seen = {}
for f in FILES:
    for r in json.load(open(f, encoding="utf-8")):
        key = r["doi"].lower()
        if key not in seen:
            seen[key] = r

print("total unique DOIs queried:", len(seen))
print()
ok = [r for r in seen.values() if r["http"] == 200]
bad = [r for r in seen.values() if r["http"] != 200]
print("HTTP 200:", len(ok), " non-200:", len(bad))
print()
print("=" * 110)
print("RESOLVED (HTTP 200)")
print("=" * 110)
for r in sorted(ok, key=lambda x: x["doi"].lower()):
    print("DOI:   ", r["doi"])
    print("  year:", r["year"], "| type:", r["type"], "| container:", r["container"])
    print("  title:", r["title"])
    if r.get("authors"):
        print("  auth: ", "; ".join(r["authors"])[:110])
    print()
print("=" * 110)
print("NOT RESOLVED ON CROSSREF (HTTP != 200)")
print("=" * 110)
for r in sorted(bad, key=lambda x: x["doi"].lower()):
    print(f"  {str(r['http']):>6} | {r['doi']}")
