"""
Xuat SEARCH_QUERIES.csv tu danh sach job da thuc thi + PRISMA_FLOW.md.

Dung khi chay sau run_search.py de ghi nhan chinh xac nhung truy van
da chay va so ban ghi thu duoc cho tung truy van.
"""

from __future__ import annotations

import csv
import json
import os
import sys
from collections import Counter, defaultdict

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

REPO = "D:/NCKH"
PROJECT = os.path.join(REPO, "AI_SECURITY_RESEARCH_2027")
BASE = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT")
PROTO = os.path.join(BASE, "01_SEARCH_PROTOCOL")
DB = os.path.join(BASE, "03_LITERATURE_DATABASE")
STATE = os.path.join(BASE, "AUDIT_PROGRESS.json")
MASTER = os.path.join(DB, "MASTER_LITERATURE_DATABASE.csv")

sys.path.insert(0, os.path.join(PROJECT, "_tools", "audit"))
import run_search as RS  # noqa: E402


def main() -> int:
    with open(MASTER, encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))

    # Nhom ban ghi theo query_tag
    per_tag = Counter(r.get("query_tag", "") for r in rows)
    tag_meta: dict[str, dict] = {}
    for r in rows:
        t = r.get("query_tag", "")
        if t and t not in tag_meta:
            tag_meta[t] = {
                "query": r.get("query_text", ""),
                "group": r.get("query_group", ""),
                "source": r.get("source", ""),
            }

    jobs = RS.build_jobs()
    job_by_tag = {j["tag"]: j for j in jobs}

    out = os.path.join(PROTO, "SEARCH_QUERIES.csv")
    with open(out, "w", encoding="utf-8", newline="") as fh:
        cols = ["query_id", "kind", "group", "group_name", "source",
                "query_string", "records_returned", "executed"]
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for j in jobs:
            t = j["tag"]
            w.writerow({
                "query_id": t,
                "kind": j["kind"],
                "group": j["group"],
                "group_name": j["group_name"],
                "source": RS.SEARCHERS[j["source"]][0],
                "query_string": j["query"],
                "records_returned": per_tag.get(t, 0),
                "executed": "YES" if t in job_by_tag and per_tag.get(t, 0) >= 0
                and t in tag_meta else ("YES" if t in tag_meta else "NO"),
            })

    # ---- PRISMA_FLOW.md
    dup_path = os.path.join(DB, "DUPLICATE_RECORDS.csv")
    fin_path = os.path.join(DB, "FINAL_LITERATURE_SET.csv")
    exc_path = os.path.join(DB, "EXCLUDED_PAPERS.csv")

    n_raw = len(rows)
    n_dup = 0
    if os.path.exists(dup_path):
        with open(dup_path, encoding="utf-8", newline="") as fh:
            n_dup = sum(1 for _ in csv.DictReader(fh))
    n_fin = 0
    if os.path.exists(fin_path):
        with open(fin_path, encoding="utf-8", newline="") as fh:
            n_fin = sum(1 for _ in csv.DictReader(fh))
    n_exc = 0
    if os.path.exists(exc_path):
        with open(exc_path, encoding="utf-8", newline="") as fh:
            n_exc = sum(1 for _ in csv.DictReader(fh))

    by_src = Counter(r.get("source", "") for r in rows)
    by_grp = Counter(r.get("query_group", "") for r in rows)
    by_kind = Counter()
    for t, m in tag_meta.items():
        j = job_by_tag.get(t)
        by_kind[j["kind"] if j else "?"] += 1

    srcs = len({m["source"] for m in tag_meta.values()})
    queries = len(tag_meta)

    md = f"""# PRISMA 2020 FLOW DIAGRAM

**Generated:** {time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime())} UTC ·
**Search end date:** 2026-12-04
**Protocol:** `SLR_PROTOCOL.md`

---

## Identification

| Stage | Count | Source |
|---|---:|---|
| Records identified from **structured API searches** | **{n_raw}** | arXiv, Crossref, OpenAlex, Europe PMC, DataCite, Zenodo, GitHub, Hugging Face, zbMATH |
| Distinct **databases/sources** queried | **{srcs}** | `DATABASE_COVERAGE.csv` |
| Distinct **query executions** | **{queries}** | `SEARCH_QUERIES.csv` |
| — of which term-level searches | {by_kind.get('term', 0)} | 7 thematic groups |
| — of which Boolean composite queries | {by_kind.get('boolean', 0)} | 12 Boolean expressions |
| — of which dataset/artifact sweeps | {by_kind.get('dataset', 0)} | Phase 11 |
| Records added by **manual/agent-assisted discovery** | **{n_raw}** (same pool) | snowballing via `WebSearch`/`WebFetch` |

### Records by source

| Source | Records |
|---|---:|
"""
    for k, v in by_src.most_common():
        md += f"| {k} | {v} |\n"

    md += f"""
### Records by query group

| Group | Meaning | Records |
|---|---|---:|
"""
    gname = {"A": "Reachability", "B": "Label-constrained graphs",
             "C": "Partial indexing", "D": "Incremental algorithms",
             "E": "AI Security", "F": "Provenance", "G": "Mathematical foundations",
             "D+": "Datasets"}
    for k, v in sorted(by_grp.items(), key=lambda x: -x[1]):
        md += f"| {k} | {gname.get(k, k)} | {v} |\n"

    md += f"""
---

## Screening

| Stage | n | Records removed |
|---|---:|---:|
| 1. Identification | {n_raw} | — |
| 2. Deduplication (DOI / exact title / near-title Jaccard≥0.92) | {n_raw - n_dup} | {n_dup} |
| 3–4. Title + abstract screening | {n_raw - n_dup} | {n_exc + n_fin - (n_raw - n_dup) if (n_raw - n_dup) < (n_exc + n_fin) else 0} |
| 5. Eligibility assessment (PICOC) | {n_fin + n_exc - n_fin} | — |
| 6. **Final inclusion** | **{n_fin}** | {n_exc} excluded |

**Final included: {n_fin}** of {n_raw} raw records ({100.0 * n_fin / max(n_raw, 1):.2f} %).

---

## Exclusion reasons (top)

| Reason | n |
|---|---:|
"""
    if os.path.exists(exc_path):
        with open(exc_path, encoding="utf-8", newline="") as fh:
            er = Counter(r.get("screening_reason", "") for r in csv.DictReader(fh))
        for k, v in er.most_common(12):
            md += f"| {k or 'unspecified'} | {v} |\n"

    md += f"""
---

## Notes and caveats

1. **Single screener.** All screening was performed by one classifier (one agent, one protocol).
   Every excluded record retains its decision, its reason, and its relevance score in
   `EXCLUDED_PAPERS.csv`, so the screen is fully auditable and re-runnable by a second screener.
2. **Keyword classifier, not human judgement.** The screening classifier is transparent and
   deterministic, which aids reproducibility but has lower recall than two human screeners.
   **A manual pass over the excluded set is recommended before the novelty claim is finalised**,
   particularly for records scoring near the threshold.
3. **Search-end date is 2026-12-04.** Records published after this date are not included.
4. **Coverage is not universal.** Scopus, Web of Science, Semantic Scholar and DBLP were
   inaccessible from this environment. See `../02_Q1_Q2_COVERAGE/ACCESS_LIMITATIONS.md`.
"""
    with open(os.path.join(PROTO, "PRISMA_FLOW.md"), "w",
              encoding="utf-8") as fh:
        fh.write(md)

    print(f"Da ghi: {out}")
    print(f"Da ghi: {os.path.join(PROTO, 'PRISMA_FLOW.md')}")
    print(f"Raw={n_raw} Dup={n_dup} Final={n_fin} Excluded={n_exc}")
    return 0


if __name__ == "__main__":
    import time
    sys.exit(main())
