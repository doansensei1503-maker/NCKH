"""Verify specific journal titles against the SCImago 2025 export."""
import csv
import re

csv.field_size_limit(10**9)
src = list(
    csv.DictReader(
        open(r"D:\NCKH\scimagojr 2025.csv", encoding="utf-8-sig", newline=""),
        delimiter=";",
    )
)

print("=== search 'national academy of sciences' ===")
for r in src:
    if "national academy of sciences" in r["Title"].lower():
        print(
            f'  "{r["Title"]}" | issn={r["Issn"]} | type={r["Type"]} | '
            f'q={r["SJR Best Quartile"]} | h={r["H index"]} | cats={r["Categories"][:80]}'
        )

print()
print("=== search 'transactions on information and system security' ===")
for r in src:
    t = r["Title"].lower()
    if "information and system security" in t or "tisssec" in t:
        print(
            f'  "{r["Title"]}" | issn={r["Issn"]} | type={r["Type"]} | '
            f'q={r["SJR Best Quartile"]} | h={r["H index"]} | cats={r["Categories"][:80]}'
        )

print()
print("=== search 'graph theory and applications' ===")
for r in src:
    t = r["Title"].lower()
    if "graph theory" in t:
        print(
            f'  "{r["Title"]}" | issn={r["Issn"]} | type={r["Type"]} | '
            f'q={r["SJR Best Quartile"]} | h={r["H index"]} | cats={r["Categories"][:80]}'
        )

print()
print("=== all journals whose Categories include 'Graph Theory' ===")
n = 0
for r in src:
    if "Graph Theory" in r["Categories"]:
        n += 1
        if n <= 30:
            print(
                f'  "{r["Title"]}" | q={r["SJR Best Quartile"]} | h={r["H index"]:<4} '
                f'| {r["Categories"][:95]}'
            )
print(f"  ... total journals with Graph Theory category: {n}")

print()
print("=== journals with 'Computational Theory and Mathematics' (count) ===")
n2 = sum(1 for r in src if "Computational Theory and Mathematics" in r["Categories"])
print("  ", n2)
print("=== journals with 'Theoretical Computer Science' (count) ===")
n3 = sum(1 for r in src if "Theoretical Computer Science" in r["Categories"])
print("  ", n3)
print("=== journals with 'Discrete Mathematics' (count) ===")
n4 = sum(1 for r in src if "Discrete Mathematics" in r["Categories"])
print("  ", n4)
print("=== journals with 'Software Engineering' (count) ===")
n5 = sum(1 for r in src if "Software Engineering" in r["Categories"])
print("  ", n5)
print("=== journals with 'Artificial Intelligence' (count) ===")
n6 = sum(1 for r in src if "Artificial Intelligence" in r["Categories"])
print("  ", n6)
