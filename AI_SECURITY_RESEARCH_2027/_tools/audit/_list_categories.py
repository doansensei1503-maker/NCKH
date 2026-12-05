"""List every distinct SCImago 2025 category name with counts, so the
relevance whitelist is built from the DATA, not from assumption."""
import csv
import re
from collections import Counter

csv.field_size_limit(10**9)
src = list(
    csv.DictReader(
        open(r"D:\NCKH\scimagojr 2025.csv", encoding="utf-8-sig", newline=""),
        delimiter=";",
    )
)

cats = Counter()
for r in src:
    if r["Type"] != "journal":
        continue
    for part in r["Categories"].split(";"):
        part = part.strip()
        m = re.match(r"^(.*?)\s*\((Q[1-4])\)\s*$", part)
        if m:
            cats[m.group(1)] += 1

print(f"distinct journal categories: {len(cats)}")
print()
for name, n in sorted(cats.items()):
    print(f"{n:6d}  {name}")
