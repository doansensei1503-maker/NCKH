"""Extract full metadata for a curated list of key papers from REFERENCES.bib,
joined with the reconciled DOI verification CSV, for the annotated reference
list in 22_DANH_MUC_TAI_LIEU_THAM_KHAO.md.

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

FIELDS = re.compile(
    r"(\w+)\s*=\s*[{\"](.*?)[}\"]\s*,?\s*(?=\n\s*\w+\s*=|\n\s*\}\s*$)", re.S
)


def parse_blocks():
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,]+),(.*?)\n\}", text, re.S):
        btype, key, body = m.group(1), m.group(2).strip(), m.group(3)
        f = {k.lower(): re.sub(r"\s+", " ", v).strip() for k, v in FIELDS.findall(body)}
        f["_type"] = btype.lower()
        f["_key"] = key
        yield f


recs = list(parse_blocks())
print("parsed:", len(recs))

rec_by_doi = {}
for r in csv.DictReader(open(RECON, encoding="utf-8-sig")):
    rec_by_doi[(r["doi"] or "").strip().lower()] = r

# Curated: title fragments to locate
WANT = [
    "GRAIL",
    "Landmark Indexing",
    "Answering billion-scale label-constrained",
    "DLCR",
    "Incremental Reachability Index",
    "Efficient Maintenance of 2-Hop Labeling",
    "IFCA: Index-Free",
    "A Reachability Index for Recursive Label-Concatenated",
    "Graph Indexing for Efficient Evaluation of Label-constrained",
    "Improved Graph Indexing Algorithms for Label-Constrained",
    "Transitive Taint Propagation",
    "DAGGER",
    "Indexing the extended Dyck-CFL",
    "Indexing Techniques for Graph Reachability",
    "Partial Label Learning",
    "Efficient processing of label-constraint reachability",
]

found = {}
for f in recs:
    t = f.get("title", "")
    for w in WANT:
        if w.lower() in t.lower() and w not in found:
            found[w] = f

print("matched wishlist:", len(found), "of", len(WANT))
missing = [w for w in WANT if w not in found]
print("NOT in bib:", missing)
print()

for w in WANT:
    f = found.get(w)
    if not f:
        continue
    doi = f.get("doi", "")
    v = rec_by_doi.get(doi.lower()) if doi else None
    print("=" * 100)
    print("MATCH:", w)
    print("  key    :", f["_key"], "| type:", f["_type"])
    print("  title  :", f.get("title", "")[:110])
    print("  author :", f.get("author", "")[:110])
    print("  year   :", f.get("year", ""), "| journal:", f.get("journal", "")[:60],
          "| booktitle:", f.get("booktitle", "")[:60])
    print("  vol/iss/pages:", f.get("volume", ""), "/", f.get("number", ""), "/",
          f.get("pages", ""))
    print("  doi    :", doi or "(none)", "| url:", f.get("url", "")[:70])
    print("  eprint :", f.get("eprint", ""), "| howpublished:", f.get("howpublished", "")[:50])
    if v:
        print("  VERIFY : status=%s oa=%s/%s journal=%s arxiv=%s" % (
            v["doi_status"], v["is_oa"], v["oa_status"],
            (v["journal_name_up"] or "")[:40], v["arxiv_id"]))
        print("           oa_url:", (v["oa_url"] or "")[:80])
    else:
        print("  VERIFY : (no DOI field -> not in reconciled CSV)")

print()
print("=" * 100)
print("STATUS TALLY over ALL 900 bib entries")
tally = Counter()
no_doi = 0
for f in recs:
    doi = f.get("doi", "").strip()
    if not doi:
        no_doi += 1
        continue
    v = rec_by_doi.get(doi.lower())
    tally[v["doi_status"] if v else "NOT_IN_RECONCILED"] += 1
print(dict(tally))
print("entries with no DOI field:", no_doi)
print("entries with DOI that resolves:", tally.get("DOI_RESOLVES", 0))
print("entries with DOI that 404s:", tally.get("DOI_INVALID_404", 0))
print("entries with DOI but no metadata:", tally.get("DOI_RESOLVES_NO_METADATA", 0))
