#!/usr/bin/env python3
"""Report the exact field layout of every GAPS tuple in build_gap_database.py.

Read-only: parses the source with ``ast`` and prints, per gap, the tuple
length and the value of each field from index 8 onwards, so the correct
mapping onto the 15-column header can be established.
"""
from __future__ import annotations

import ast
import os

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "build_gap_database.py")

HEADER = [
    "gap_id", "gap_type", "description", "supporting_papers",
    "exact_supporting_evidence", "contradictory_evidence",
    "relevant_recent_studies", "current_resolution_status",
    "potential_research_direction", "required_knowledge",
    "required_datasets", "estimated_difficulty",
    "scientific_significance", "novelty_confidence",
    "feasibility_confidence",
]


def main() -> int:
    with open(MOD, encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=MOD)

    gaps = None
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "GAPS":
                    gaps = ast.literal_eval(node.value)
    if gaps is None:
        print("ERROR: GAPS not found")
        return 1

    print("header has {} columns\n".format(len(HEADER)))
    for g in gaps:
        print("{}  (tuple len = {})".format(g[0], len(g)))
        for i, v in enumerate(g):
            name = HEADER[i] if i < len(HEADER) else "<<OVERFLOW>>"
            print("   [{:2d}] {:24s} {}".format(i, name, repr(v)[:88]))
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())