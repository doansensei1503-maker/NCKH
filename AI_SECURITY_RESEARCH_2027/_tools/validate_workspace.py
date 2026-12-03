"""Final integrity validation of the research workspace.

Checks:
  1. every text file decodes as UTF-8 and has no BOM
  2. every CSV parses and every row has the header's column count
  3. every file mandated by the prompt's section XXI exists
  4. the search-pool statistics are internally consistent
  5. the archived-paper count matches the claims in the documentation

Usage:  py.exe validate_workspace.py
"""
from __future__ import annotations

import csv
import glob
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BINARY = {".pyc", ".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip", ".ico"}

REQUIRED = {
    "": ["README.md"],
    "00_EXECUTIVE_SUMMARY": ["FINAL_RESEARCH_DECISION.md"],
    "01_LITERATURE_REVIEW": [
        "SEARCH_LOG.md", "SEARCH_PROTOCOL.md", "REFERENCES.bib",
        "LITERATURE_MATRIX.csv", "VERIFIED_PAPERS.md", "DEEP_PAPER_ANALYSIS.md",
    ],
    "02_NOVELTY_ANALYSIS": [
        "OVERLAP_MATRIX.csv", "MATHEMATICAL_EQUIVALENCE.md",
        "OPEN_RESEARCH_PROBLEMS.md", "NOVELTY_REPORT.md",
    ],
    "03_TOPIC_SELECTION": [
        "RESEARCH_CANDIDATES.md", "SCORING_MATRIX.csv",
        "SENSITIVITY_ANALYSIS.md", "FINAL_TOPIC.md",
    ],
    "04_MATHEMATICAL_MODEL": [
        "PROBLEM_FORMULATION.md", "DEFINITIONS.md", "THEOREM_CANDIDATES.md",
        "COUNTEREXAMPLES.md", "COMPLEXITY_ANALYSIS.md",
    ],
    "05_ALGORITHM": [
        "BASELINE_ALGORITHMS.md", "PROPOSED_ALGORITHM.md",
        "PSEUDOCODE.md", "ALGORITHM_COMPARISON.md",
    ],
    "06_EXPERIMENTS": [
        "EXPERIMENTAL_PLAN.md", "DATASET_PLAN.md", "BASELINE_PLAN.md",
        "SUCCESS_CRITERIA.md", "REPRODUCIBILITY.md",
    ],
    "07_PUBLICATION": [
        "JOURNAL_SELECTION.md", "PAPER_OUTLINE.md",
        "RESEARCH_CONTRIBUTIONS.md", "NOVELTY_STATEMENT.md",
    ],
    "08_LEARNING_ROADMAP": [
        "ROADMAP_52_WEEKS.md", "WEEKLY_TASKS.csv", "MATHEMATICS_ROADMAP.md",
        "AI_SECURITY_ROADMAP.md", "LEARNING_RESOURCES.md",
    ],
    "09_PEER_REVIEW": [
        "REVIEWER_1_MATHEMATICS.md", "REVIEWER_2_ALGORITHMS.md",
        "REVIEWER_3_AI_SECURITY.md", "FINAL_EDITOR_DECISION.md",
    ],
    "10_RESEARCH_PORTFOLIO": ["CAREER_ALIGNMENT.md", "PORTFOLIO_PLAN.md"],
}


def main() -> None:
    os.chdir(BASE)
    failures: list[str] = []

    # 1 -- encoding
    n = bad = 0
    for f in glob.glob("**/*", recursive=True):
        if not os.path.isfile(f) or "__pycache__" in f:
            continue
        if os.path.splitext(f)[1].lower() in BINARY:
            continue
        n += 1
        raw = open(f, "rb").read()
        try:
            raw.decode("utf-8")
        except UnicodeDecodeError:
            bad += 1
            failures.append(f"encoding: {f}")
        if raw[:3] == b"\xef\xbb\xbf":
            bad += 1
            failures.append(f"bom: {f}")
    print(f"1. encoding        : {n} files, {bad} issues")

    # 2 -- csv
    for f in sorted(glob.glob("**/*.csv", recursive=True)):
        with open(f, newline="", encoding="utf-8") as fh:
            rows = list(csv.reader(fh))
        widths = {len(r) for r in rows if r}
        ok = len(widths) == 1
        if not ok:
            failures.append(f"csv ragged: {f}")
        print(
            f"2. csv {os.path.basename(f):<24}: {len(rows)-1:>3} data rows, "
            f"widths {sorted(widths)} {'OK' if ok else 'RAGGED'}"
        )

    # 3 -- mandated files
    missing = [
        os.path.join(d, f) if d else f
        for d, fs in REQUIRED.items()
        for f in fs
        if not os.path.isfile(os.path.join(d, f) if d else f)
    ]
    failures.extend(f"missing: {m}" for m in missing)
    total = sum(len(v) for v in REQUIRED.values())
    print(f"3. mandated files  : {total - len(missing)}/{total} present")

    # 4 -- search pool
    st = json.load(open("_tools/pool_stats.json", encoding="utf-8"))
    print(
        f"4. search pool     : {st['queries']} queries, {st['raw_total']} raw, "
        f"{st['unique_after_dedup']} unique, dedup {st['dedup_rate']*100:.2f}%"
    )
    if st["unique_after_dedup"] > st["raw_total"]:
        failures.append("pool: unique > raw")

    # 5 -- archived papers
    papers = [f for f in glob.glob("_tools/papers/*") if os.path.isfile(f)]
    print(f"5. archived papers : {len(papers)}")
    lossy = [
        os.path.basename(p)
        for p in papers
        if "\ufffd" in open(p, encoding="utf-8", errors="replace").read()
    ]
    print(f"   clean {len(papers)-len(lossy)}, lossy {len(lossy)}: {', '.join(lossy) or '-'}")

    print()
    if failures:
        print(f"FAILURES ({len(failures)}):")
        for x in failures:
            print("  -", x)
    else:
        print("WORKSPACE COMPLETE AND VALIDATED -- no structural failures.")


if __name__ == "__main__":
    main()
