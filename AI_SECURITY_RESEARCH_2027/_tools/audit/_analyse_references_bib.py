"""Analyse REFERENCES.bib: count entries, list keys, and extract the metadata
needed for the annotated reference list in 22_DANH_MUC_TAI_LIEU_THAM_KHAO.md.

Read-only.
"""
import csv
import re
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BIB = "11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/REFERENCES.bib"
RECON = "11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DOI_VERIFICATION_RECONCILED.csv"

text = open(BIB, encoding="utf-8", errors="replace").read()

# Split on @type{key,
entries = re.findall(r"@(\w+)\s*\{\s*([^,]+),", text)
print("bib entries:", len(entries))
print("types:", Counter(t.lower() for t, _ in entries))
print()
print("--- first 12 keys ---")
for t, k in entries[:12]:
    print(" ", t, "|", k.strip())

# Build field extractor
def fields(block):
    out = {}
    for m in re.finditer(
        r"(\w+)\s*=\s*[{\"](.*?)[}\"]\s*,?\s*(?=\n\s*\w+\s*=|\n\s*\}\s*$)",
        block,
        re.S,
    ):
        out[m.group(1).lower()] = re.sub(r"\s+", " ", m.group(2)).strip()
    return out


blocks = re.findall(r"@\w+\s*\{\s*[^,]+,(.*?)\n\}", text, re.S)
recs = []
for b in blocks:
    f = fields(b)
    if f:
        recs.append(f)

print()
print("parsed field blocks:", len(recs))
for f in recs[:3]:
    print(" ", {k: v[:60] for k, v in f.items()})

# DOI presence
dois = [f.get("doi", "").strip() for f in recs if f.get("doi")]
print()
print("entries with doi field:", len(dois))
print("entries without doi field:", len(recs) - len(dois))

# Cross-check against reconciled DOI CSV
rec_by_doi = {}
try:
    for r in csv.DictReader(open(RECON, encoding="utf-8-sig")):
        rec_by_doi[(r["doi"] or "").strip().lower()] = r
    print("reconciled rows:", len(rec_by_doi))
    hit = miss = 0
    missing = []
    for d in dois:
        if d.lower() in rec_by_doi:
            hit += 1
        else:
            miss += 1
            missing.append(d)
    print("bib DOIs found in reconciled CSV:", hit, " not found:", miss)
    print("--- not found (sample 25) ---")
    for d in missing[:25]:
        print("   ", d)
except Exception as exc:  # noqa: BLE001
    print("reconciled CSV read failed:", exc)

# Status tally for bib DOIs present in reconciled
tally = Counter()
for d in dois:
    r = rec_by_doi.get(d.lower())
    if r:
        tally[r["doi_status"]] += 1
print()
print("doi_status tally for bib entries present in reconciled CSV:", dict(tally))
