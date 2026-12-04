#!/usr/bin/env python3
"""Correct the TaintBench rows in DATASET_REQUIREMENT_MATRIX.csv.

Audit action A-5: the Phase 16 AI-security review read the full NeuroTaint
paper, which provides paper-stated evidence for several TaintBench
requirements. This script raises the confidence of those rows and records the
evidence, while keeping genuinely unverified properties (edge labels,
append-only-ness, public availability) as UNVERIFIED.

Evidence source (verbatim, NeuroTaint full text archived at
_tools/papers/NeuroTaint_2604.23374.md):

  "Since we are unaware of an existing benchmark that directly labels
   source-to-sink propagation in LLM-agent executions, we build our main
   empirical evaluation around a new benchmark, TaintBench."

  "our 400-scenario benchmark across 20 real-world agent frameworks"

  "NeuroTaint first constructs a Dynamic Context Provenance Graph (DCPG) that
   records how source content enters the agent context, flows through tool
   calls and memory operations, persists lineage across storage boundaries,
   and rehydrates that lineage when stored content is later retrieved."
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# The matrix lives in the audit output tree, two levels up from _tools/audit/.
AUDIT_ROOT = os.path.abspath(
    os.path.join(HERE, os.pardir, os.pardir, "11_RESEARCH_FOUNDATION_AUDIT")
)
PATH = os.path.join(AUDIT_ROOT, "06_DATASET_AUDIT", "DATASET_REQUIREMENT_MATRIX.csv")
TARGET = "TaintBench (NeuroTaint)"

# property -> (new_verdict, new_evidence, new_confidence)
UPDATES = {
    "append_only_provenance": (
        "UNVERIFIED",
        "Full text NeuroTaint (read 2026-12-04) describes the DCPG as recording lineage "
        "across storage boundaries and session restarts, which is consistent with append-only, "
        "but the paper does not state an append-only guarantee; must check the artefact.",
        "LOW",
    ),
    "dag_structure": (
        "LIKELY",
        "Paper text: DCPG 'records how source content enters the agent context, flows through "
        "tool calls and memory operations' - a causal lineage graph over execution steps is "
        "acyclic by construction; not directly stated.",
        "MEDIUM",
    ),
    "multiple_edge_labels": (
        "UNVERIFIED",
        "NOT stated in the paper text read; this is THE decisive open question for the project, "
        "because the index's contribution is over the label-constrained setting.",
        "LOW",
    ),
    "source_sink_relations": (
        "LIKELY",
        "Paper text: 'untrusted external inputs are sources, privileged tool calls are sinks'; "
        "the benchmark labels source-to-sink propagation directly.",
        "HIGH",
    ),
    "ground_truth_reachability": (
        "MET",
        "Paper text: 'a new benchmark, TaintBench ... that directly labels source-to-sink "
        "propagation in LLM-agent executions'; precision/recall are measured against it.",
        "HIGH",
    ),
    "policy_dependent_queries": (
        "LIKELY",
        "The benchmark labels source-to-sink propagation (a specific policy pair); arbitrary "
        "policy families would still have to be constructed by the project.",
        "MEDIUM",
    ),
    "trustworthy_causal_dependencies": (
        "LIKELY",
        "Explicit propagation is modelled in the DCPG, but NeuroTaint handles IMPLICIT control "
        "influence by counterfactual probing, NOT by a graph edge - so the graph is a "
        "superset of the causal structure and edges are not all soundly causal.",
        "MEDIUM",
    ),
    "has_tool_call_sequence": (
        "MET",
        "Paper text: 'flows through tool calls and memory operations'; 400 scenarios across 20 "
        "agent frameworks.",
        "HIGH",
    ),
    "has_edge_labels": (
        "UNVERIFIED",
        "NOT stated in the paper text read; decisive for the project.",
        "LOW",
    ),
}


def main() -> int:
    with open(PATH, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        fieldnames = reader.fieldnames
        rows = list(reader)

    if not fieldnames:
        print("ERROR: could not read header", file=sys.stderr)
        return 1

    changed = 0
    for row in rows:
        if row.get("dataset_name") != TARGET:
            continue
        req = row.get("requirement")
        if req not in UPDATES:
            continue
        verdict, evidence, confidence = UPDATES[req]
        if row.get("met") == verdict and row.get("confidence") == confidence:
            continue
        row["met"] = verdict
        row["evidence"] = evidence
        row["confidence"] = confidence
        changed += 1

    with open(PATH, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"TaintBench requirement rows updated: {changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
