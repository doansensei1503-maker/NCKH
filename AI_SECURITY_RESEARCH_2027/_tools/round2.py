"""Round 2: AI Security domain x algorithmic lens (arXiv + Crossref)."""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import search  # noqa: E402

QUERIES = [
    ("S1_ifc_prompt_injection", "information flow control prompt injection LLM agent taint"),
    ("S2_agent_memory_poisoning", "agent memory poisoning provenance trust RAG"),
    ("S3_certified_robustness_lm", "certified robustness large language model randomized smoothing"),
    ("S4_nn_verification_dynamic", "neural network verification incremental dynamic abstract interpretation"),
    ("S5_abstraction_based_verif", "abstraction based neural network verification soundness completeness"),
    ("S6_graph_security_reach", "graph based security analysis attack graph reachability auditing"),
    ("S7_budget_aware_security", "budget aware security analysis cost constrained coverage attack surface"),
    ("S8_interdiction_network", "network interdiction critical assets budgeted max coverage robustness"),
    ("S9_taint_tracking_llm", "taint tracking information flow LLM prompt data provenance"),
    ("S10_runtime_monitor_policy", "runtime monitoring policy enforcement agent tool call authorization"),
    ("S11_certificate_robustness_dnn", "certified robustness certificate verification bound tightness neural network"),
    ("S12_submodular_security", "submodular maximization budget coverage influence maximization attack"),
    ("S13_agent_plan_verification", "formal verification LLM agent planning trace constraint checking"),
    ("S14_constraint_solving_security", "SMT solving security policy constraints counterexample generation agent"),
    ("S15_provenance_ai", "provenance data lineage AI training data integrity attestation"),
]

SOURCES = ["arxiv", "crossref"]

if __name__ == "__main__":
    only = sys.argv[1:] if len(sys.argv) > 1 else None
    summary = {}
    for tag, q in QUERIES:
        if only and tag not in only:
            continue
        recs = search.run(tag, q, SOURCES, max_results=40)
        summary[tag] = {"query": q, "n": len(recs)}
        print("### {} :: {} :: n={}".format(tag, q, len(recs)), flush=True)
        time.sleep(2.0)
    Path("raw/round2_summary.json").write_text(
        json.dumps(summary, indent=1), encoding="utf-8")
    print(json.dumps(summary, indent=1))
