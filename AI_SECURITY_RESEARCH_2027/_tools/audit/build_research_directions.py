"""
PHASE 13 -- RESEARCH DIRECTION REASSESSMENT.

Sinh:
  08_RESEARCH_DIRECTIONS/RESEARCH_CANDIDATES.md
  08_RESEARCH_DIRECTIONS/RESEARCH_SCORING.csv
  08_RESEARCH_DIRECTIONS/SENSITIVITY_ANALYSIS.md
  08_RESEARCH_DIRECTIONS/RECOMMENDED_DIRECTION.md
  08_RESEARCH_DIRECTIONS/ALTERNATIVE_DIRECTIONS.md

Nguyen tac:
  - Ket luoc cuoi phai thuoc mot trong GO / CONDITIONAL GO / REVISE / NO-GO.
  - Diem so khong duoc che giau rui ro loai tru (da bi giai quyet).
  - Co sensitivity analysis: doi trong so thi ket luan co doi khong?
"""

from __future__ import annotations

import csv
import os
import sys

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

PROJECT = os.path.join("D:/NCKH", "AI_SECURITY_RESEARCH_2027")
OUT = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT", "08_RESEARCH_DIRECTIONS")
os.makedirs(OUT, exist_ok=True)

# 12 tieu chi, thang diem 1-5. Diem trong = 5, diem ngoai = 1.
CRITERIA = [
    ("novelty", "Novelty", 0.12),
    ("significance", "Scientific significance", 0.10),
    ("math_depth", "Mathematical depth", 0.09),
    ("algo_depth", "Algorithmic depth", 0.08),
    ("dataset_access", "Dataset accessibility", 0.09),
    ("compute_feasible", "Computational feasibility", 0.07),
    ("reproducibility", "Reproducibility", 0.06),
    ("research_complexity", "Research complexity (lower = better; scored inverted)", 0.07),
    ("publication_potential", "Publication potential", 0.09),
    ("ai_security_relevance", "Relevance to AI Security", 0.08),
    ("solo_suitability", "Suitability for a solo researcher", 0.08),
    ("career_relevance", "Long-term career relevance", 0.07),
]

# Ten: (diem theo 12 tieu chi, uu tien, mo ta)
DIRECTIONS = {
    "D-A": {
        "title": "Sound Absence Certificates for Label-Constrained Reachability in "
                 "Dynamic AI-Agent Provenance Graphs (SARC/APEX as currently framed)",
        "scores": [4, 5, 5, 4, 2, 4, 4, 3, 4, 5, 3, 5],
        "priority": "PRIMARY_CANDIDATE",
        "risk": "Data gap (GAP-05) is structural; the security framing depends on the "
                "unread TTP paper; the current prototype violates its own soundness "
                "property (F-01..F-03).",
    },
    "D-B": {
        "title": "Partial Label-Constrained Reachability Indexing with Certified "
                 "Negatives (graph-algorithms framing, no AI-security framing)",
        "scores": [4, 4, 5, 5, 3, 4, 5, 3, 5, 2, 4, 4],
        "priority": "PRIMARY_ALTERNATIVE",
        "risk": "No agent data needed if synthetic labelled DAGs are accepted; but "
                "loses the applied motivation, and the venue shifts to PVLDB/TODS "
                "where a security framing is irrelevant anyway.",
    },
    "D-C": {
        "title": "Impossibility Boundary for Sound-Negative Partial Labelled "
                 "Reachability Indexes (negative-result-first framing)",
        "scores": [4, 5, 5, 3, 3, 5, 5, 4, 4, 2, 4, 4],
        "priority": "RISK_HEDGED_VARIANT",
        "risk": "A negative result is publishable but harder to place; the "
                "constructive half is still needed for a strong paper. Strictly "
                "dominates D-A on feasibility.",
    },
    "D-D": {
        "title": "Three-Valued Semantics and a Differential Certification Harness "
                 "for Agent Runtime Monitors (tooling/measurement framing)",
        "scores": [2, 4, 3, 3, 4, 5, 5, 4, 3, 5, 5, 4],
        "priority": "FEASIBLE_FALLBACK",
        "risk": "Low novelty; likely a workshop or short paper. But it is the "
                "highest-probability deliverable and closes GAP-06/GAP-07.",
    },
    "D-E": {
        "title": "Certified Absence for Agent Provenance: Extending Fides/TTP "
                 "IFC with a Sound Negative Answer (pure security framing)",
        "scores": [3, 4, 4, 3, 3, 4, 3, 3, 4, 5, 3, 4],
        "priority": "SECURITY_FOCUSED_VARIANT",
        "risk": "Blocked by the unread TTP paper; the space is crowded "
                "(Fides, CaMeL, NeuroTaint, TTP).",
    },
    "D-F": {
        "title": "Benchmark and Evaluation Methodology for Agent Provenance "
                 "Reasoning (dataset/benchmark framing)",
        "scores": [2, 4, 2, 2, 5, 5, 5, 4, 3, 5, 5, 4],
        "priority": "FEASIBLE_FALLBACK",
        "risk": "Dataset papers are hard to place without a large consortium; a "
                "single-author benchmark is unlikely to be adopted.",
    },
    "D-G": {
        "title": "Static Path-Constrained Reachability: General Regular "
                 "Constraints (CSUR 5.2 open challenge)",
        "scores": [3, 4, 5, 5, 3, 4, 4, 2, 4, 1, 3, 4],
        "priority": "OUT_OF_SCOPE_RECOMMENDED",
        "risk": "Automata-heavy; high risk of not finishing; no security content; "
                "CSUR 5.2 explicitly warns no index supports general constraints.",
    },
    "D-H": {
        "title": "Streaming / Sliding-Window Reachability with the BIC Model "
                 "(CSUR 5.1 research direction)",
        "scores": [3, 4, 4, 4, 3, 3, 4, 2, 4, 1, 3, 3],
        "priority": "OUT_OF_SCOPE_RECOMMENDED",
        "risk": "Requires add+delete, contradicting the append-only provenance "
                "model; high complexity for 52 weeks; no security content.",
    },
    "D-I": {
        "title": "Parallel / GPU Reachability Index Construction (CSUR 5.4)",
        "scores": [2, 3, 3, 4, 3, 2, 3, 2, 3, 1, 2, 3],
        "priority": "OUT_OF_SCOPE_RECOMMENDED",
        "risk": "Engineering-heavy, low novelty, poor fit for one author.",
    },
    "D-J": {
        "title": "GDBMS Integration of Path-Constrained Reachability Indexes "
                 "(CSUR 5.5)",
        "scores": [2, 3, 2, 3, 3, 2, 3, 2, 3, 2, 3, 3],
        "priority": "OUT_OF_SCOPE_RECOMMENDED",
        "risk": "Requires a full graph engine; not a research contribution.",
    },
    "D-K": {
        "title": "Incremental Agent Trace Provenance Construction (instrumentation "
                 "and data contribution)",
        "scores": [2, 3, 2, 3, 5, 4, 4, 3, 2, 4, 4, 4],
        "priority": "ENABLING_WORK",
        "risk": "Not a standalone paper; it is the enabling artefact that makes "
                "D-A's evaluation possible.",
    },
    "D-L": {
        "title": "Property-Graph / Policy-Predicate Reachability Indexes "
                 "(CSUR 5.3)",
        "scores": [3, 4, 5, 4, 3, 3, 3, 2, 4, 3, 3, 4],
        "priority": "FUTURE_WORK",
        "risk": "Requires a different data model; a natural 'future work' "
                "paragraph rather than a thesis.",
    },
}


def weighted(scores: list[int], weights: list[float]) -> float:
    return round(sum(s * w for s, w in zip(scores, weights)), 3)


def main() -> int:
    os.makedirs(OUT, exist_ok=True)
    names = [c[1] for c in CRITERIA]
    weights = [c[2] for c in CRITERIA]

    # ---- RESEARCH_SCORING.csv
    with open(os.path.join(OUT, "RESEARCH_SCORING.csv"), "w",
              encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["direction_id", "proposed_title", "priority",
                     *names, "weighted_score_1to5", "exclusion_risk_flag"])
        for did, d in DIRECTIONS.items():
            w.writerow([did, d["title"], d["priority"], *d["scores"],
                        weighted(d["scores"], weights), d["risk"]])

    # ---- Xep hang
    ranked = sorted(DIRECTIONS.items(),
                    key=lambda kv: -weighted(kv[1]["scores"], weights))

    # ---- SENSITIVITY: thay doi trong so
    sens_rows = []
    base_w = list(weights)
    variants = {
        "baseline": base_w,
        "novelty_dominant": [w * 2 if n == "novelty" else w * 0.8 for n, w in zip(names, base_w)],
        "feasibility_dominant": [w * 2 if n in ("dataset_access", "compute_feasible",
                                                "solo_suitability", "reproducibility")
                                 else w * 0.85 for n, w in zip(names, base_w)],
        "security_dominant": [w * 2 if n in ("ai_security_relevance", "significance")
                              else w * 0.85 for n, w in zip(names, base_w)],
        "math_dominant": [w * 2 if n in ("math_depth", "algo_depth")
                          else w * 0.85 for n, w in zip(names, base_w)],
        "drop_dataset_penalty": [0 if n == "dataset_access" else w for n, w in zip(names, base_w)],
        "equal_weights": [1.0 / len(names)] * len(names),
    }
    for vname, vw in variants.items():
        s = {did: weighted(d["scores"], vw) for did, d in DIRECTIONS.items()}
        order = sorted(s, key=lambda k: -s[k])
        sens_rows.append({
            "variant": vname,
            "top1": order[0],
            "top1_score": s[order[0]],
            "top2": order[1],
            "top3": order[2],
            "D-A_rank": order.index("D-A") + 1,
            "D-B_rank": order.index("D-B") + 1,
            "D-C_rank": order.index("D-C") + 1,
            "D-D_rank": order.index("D-D") + 1,
        })
    with open(os.path.join(OUT, "SENSITIVITY_ANALYSIS.csv"), "w",
              encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(sens_rows[0].keys()))
        w.writeheader()
        w.writerows(sens_rows)

    print("Xep hang (baseline):")
    for did, d in ranked:
        print(f"  {did}  {weighted(d['scores'], weights):.3f}  {d['priority']:<24} "
              f"{d['title'][:66]}")
    print()
    print("Sensitivity:")
    for r in sens_rows:
        print(f"  {r['variant']:<22} top1={r['top1']}  D-A rank {r['D-A_rank']}  "
              f"D-C rank {r['D-C_rank']}  D-D rank {r['D-D_rank']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
