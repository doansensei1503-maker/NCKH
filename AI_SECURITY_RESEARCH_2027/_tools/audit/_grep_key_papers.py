"""Locate the key papers inside DOI_VERIFICATION_RECONCILED.csv and print their
verification status. Read-only; used to ground the VI starter-kit documents.
"""
import csv
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

PATH = (
    "11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/"
    "DOI_VERIFICATION_RECONCILED.csv"
)

PATTERN = re.compile(
    r"GRAIL|DAGGER|Landmark Index|P2H|DLCR|Incremental Reachability|M2HL|"
    r"Chakraborty|label-concatenated|Transitive Taint|NeuroTaint|PACE|Fides|"
    r"Reachability Index for|Indexing Techniques for Graph Reachability|"
    r"Dyck|IFCA|Dynamic Label|Answering billion|Chen|Landmark",
    re.I,
)

rows = list(csv.DictReader(open(PATH, encoding="utf-8-sig")))
print("total rows:", len(rows))
out = []
for r in rows:
    title = r["title"] or ""
    if PATTERN.search(title):
        out.append(
            "{} | {} | oa={}/{} | {} | {}".format(
                r["doi_status"],
                r["doi"],
                r["is_oa"],
                r["oa_status"],
                (r["journal_name_up"] or "")[:26],
                title[:86],
            )
        )
print("matched:", len(out))
print("\n".join(out))
