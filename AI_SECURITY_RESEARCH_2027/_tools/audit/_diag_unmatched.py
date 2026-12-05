"""Diagnose the journals from the 117-universe that SCImago 2025 did not match."""
import csv
import re
import unicodedata

csv.field_size_limit(10**9)


def norm(s):
    s = unicodedata.normalize("NFKD", str(s or ""))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


src = list(
    csv.DictReader(
        open(r"D:\NCKH\scimagojr 2025.csv", encoding="utf-8-sig", newline=""),
        delimiter=";",
    )
)
titles = {norm(r["Title"]): r for r in src}
issns = {}
for r in src:
    for i in re.sub(r"[^0-9Xx]", "", r["Issn"]).upper().split():
        issns.setdefault(i, []).append(r)

targets = [
    ("ACM Transactions on Information and System Security", "1076-9930"),
    ("ACM Transactions on Graph Theory and Applications", "2467-7050"),
    ("IEEE Security & Privacy", "1540-5973"),
    ("Journal of Information Security and Cyber Applications", "2050-2882"),
    ("Big Data and Information Analytics", "2333-8998"),
    ("Journal of Ambient Intelligence", "1574-0862"),
    ("Discrete & Computational Geometry", "0179-5376"),
    ("Applied Cryptography and Network Security", "2573-9696"),
    ("Journal of Information Technology Research", "1938-7570"),
    ("International Journal of Information Assurance and Cybersecurity", "1944-418X"),
    ("Proceedings of the National Academy of Sciences", "0027-8424"),
]

for name, issn in targets:
    print("---", name, "| issn", issn)
    n = norm(name)
    print("   exact title?", n in titles)
    clean = re.sub(r"[^0-9Xx]", "", issn).upper()
    hits = issns.get(clean, [])
    if hits:
        for h in hits[:3]:
            print(
                f'   byISSN -> "{h["Title"]}" type={h["Type"]} q={h["SJR Best Quartile"]} '
                f'h={h["H index"]} cats={h["Categories"][:100]}'
            )
    else:
        key = [w for w in n.split() if len(w) > 4]
        cands = [
            r
            for r in src
            if sum(1 for w in key if w in norm(r["Title"])) >= max(2, len(key) - 2)
        ]
        if cands:
            for c in cands[:4]:
                print(
                    f'   fuzzy -> "{c["Title"]}" issn={c["Issn"]} type={c["Type"]} '
                    f'q={c["SJR Best Quartile"]} h={c["H index"]}'
                )
        else:
            print("   no candidate found")
    print()
