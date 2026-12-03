"""Round 1: core algorithmic kernels of the 7 previously-proposed candidates."""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import search  # noqa: E402

QUERIES = [
    ("A1_andor_evidence_graph", "AND-OR graph evidence dependency inference"),
    ("A2_both_evidence_reasoning", "both-cause AND cause OR inference probabilistic logic"),
    ("A3_truth_maintenance_belief_revision", "belief revision truth maintenance system retraction"),
    ("C1_readonce_boolean", "read-once Boolean function evaluation exact algorithm"),
    ("C2_stochastic_boolean_eval", "stochastic Boolean function evaluation bounded error read-once"),
    ("C3_dnf_size_approx", "approximation of DNF size stochastic read-once DNF"),
    ("C4_dnf_hitting_set", "hitting set DNF evaluation approximation ratio streaming"),
    ("D1_st_connectivity_cost", "st-connectivity queries graph edge failures inspection cost"),
    ("D2_budgeted_connectivity", "budgeted reliability network interdiction s-t connectivity"),
    ("D3_stochastic_connectivity_cost", "stochastic s-t connectivity sequence dependent cost"),
    ("E1_incremental_verification_policy", "incremental verification policy change model checking"),
    ("E2_incremental_smt_context", "incremental SAT solving assumption change context"),
    ("E3_incremental_model_checking", "incremental model checking reuse proof obligations"),
    ("F1_dynamic_reachability_partial", "dynamic reachability partial indexing no false negatives"),
    ("F2_dynamic_label_reachability", "fully dynamic label constrained reachability queries"),
    ("F3_regular_path_query", "regular path queries reachability automata labels"),
    ("F4_incremental_transitive_closure", "incremental transitive closure maintenance dynamic graph"),
    ("G1_partial_indexing_sound", "partial indexing sound negative filtering dynamic graph"),
    ("G2_conditional_reachability", "conditional reachability query subgraph constraints"),
]

SOURCES = ["arxiv", "crossref"]

if __name__ == "__main__":
    only = sys.argv[1:] if len(sys.argv) > 1 else None
    summary = {}
    for tag, q in QUERIES:
        if only and tag not in only:
            continue
        recs = search.run(tag, q, SOURCES, max_results=40)
        summary[tag] = {
            "query": q,
            "n": len(recs),
            "arxiv": sum(1 for r in recs if r["source"] == "arXiv"),
            "crossref": sum(1 for r in recs if r["source"] == "Crossref"),
        }
        print("### {} :: {} :: {}".format(tag, q, summary[tag]), flush=True)
        time.sleep(2.0)
    Path("raw/round1_summary.json").write_text(
        json.dumps(summary, indent=1), encoding="utf-8")
    print(json.dumps(summary, indent=1))
