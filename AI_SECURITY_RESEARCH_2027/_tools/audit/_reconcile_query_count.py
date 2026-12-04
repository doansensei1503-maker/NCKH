"""Reconcile the query-count discrepancy between PRISMA_FLOW.md (312) and the
user-supplied figure (404) by counting rows in SEARCH_QUERIES.csv and
SEARCH_LOG.csv.

Read-only.
"""
import csv
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE = "11_RESEARCH_FOUNDATION_AUDIT/01_SEARCH_PROTOCOL/"


def load(name):
    with open(BASE + name, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


for name in ("SEARCH_QUERIES.csv", "SEARCH_LOG.csv"):
    rows = load(name)
    print("=" * 60)
    print(name, "-> rows:", len(rows))
    print("columns:", list(rows[0].keys()))
    for col in rows[0].keys():
        vals = [r[col] for r in rows]
        uniq = Counter(vals)
        if len(uniq) <= 25:
            print("  ", col, "->", dict(uniq))
        else:
            print("  ", col, "->", len(uniq), "distinct")
    print("--- first 5 rows ---")
    for r in rows[:5]:
        print("   ", {k: (v[:60] if isinstance(v, str) else v) for k, v in r.items()})
