"""Inspection helper for the Phase 20 SCImago integration outputs."""
import csv
import sys
from collections import Counter

csv.field_size_limit(10**9)
COV = r"D:\NCKH\AI_SECURITY_RESEARCH_2027\11_RESEARCH_FOUNDATION_AUDIT\02_Q1_Q2_COVERAGE"

rows = list(csv.DictReader(open(COV + r"\MISSING_JOURNALS.csv", encoding="utf-8-sig", newline="")))

for t in ("A", "B"):
    sel = [r for r in rows if r["tier"] == t]
    sel.sort(key=lambda r: -(int(r["h_index"]) if r["h_index"].isdigit() else 0))
    print(f"===== TIER {t} ({len(sel)}) top 32 by h-index =====")
    for r in sel[:32]:
        h = r["h_index"].rjust(4)
        j = r["journal"][:60].ljust(60)
        print(f"  h={h} {r['sjr_best_quartile_2025']:>3} {j} | {r['core_vocabulary_hits'][:45]}")
    print()

print("===== TIER C top 20 =====")
sel = [r for r in rows if r["tier"] == "C"]
sel.sort(key=lambda r: -(int(r["h_index"]) if r["h_index"].isdigit() else 0))
for r in sel[:20]:
    h = r["h_index"].rjust(4)
    j = r["journal"][:60].ljust(60)
    print(f"  h={h} {r['sjr_best_quartile_2025']:>3} {j} | {r['core_vocabulary_hits'][:45]}")

print()
print("===== unmatched existing universe =====")
m = list(csv.DictReader(open(COV + r"\JOURNAL_COVERAGE_MATRIX.csv", encoding="utf-8-sig", newline="")))
for r in m:
    if r["coverage_decision_2025"] == "NOT_FOUND_IN_SCIMAGO_2025":
        print(f"  {r['journal'][:70]:<70} issn={r['issn']:<18} jcr={r['jcr_quartile_earlier_audit']}")

print()
print("===== decision distribution =====")
print(dict(Counter(r["coverage_decision_2025"] for r in m)))
print("action_required:", dict(Counter(r["action_required"] for r in m)))
print()
print("===== journals confirmed Q1/Q2 2025 but with 0 papers in corpus =====")
for r in m:
    if r["action_required"] == "SUPPLEMENTARY_SEARCH_REQUIRED":
        print(f"  {r['journal'][:70]:<70} {r['sjr_best_quartile_2025']}  papers={r['papers_in_final_set']}")
