"""
Trích các công trình PHẢI ĐỐI CHIẾU từ kết quả tìm kiếm, để xây ma trận trùng lặp.

Mục đích
--------
Từ 1945 công trình tìm được, chọn ra 20–30 công trình có liên quan **thực sự** để
đưa vào ma trận so sánh (Mục VI §4 của yêu cầu: "phân tích tối thiểu 20–30 công
trình gần nhất và có liên quan thực sự").

Nguyên tắc
----------
CHỈ ĐỌC.  Không thực thi mã nghiên cứu nào.

Cách chạy
---------
    py.exe _tools/select_related.py
"""

from __future__ import annotations

import json
import os
import re
import sys

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IN = os.path.join(BASE, "_tools", "lit_search_results.json")
OUT = os.path.join(BASE, "_tools", "related_works.json")

# Các công trình trong kho -> tên ngắn dùng trong ma trận
ARCHIVED = {
    "Indexing Techniques for Graph Reachability Queries": "CSUR-2025",
    "DLCR": "DLCR",
    "Incremental Reachability Index": "SEA2025-Incremental",
    "Ghost in the Agent": "NeuroTaint",
    "PACE: Provenance-Aware": "PACE",
    "Defeating Prompt Injections by Design": "CaMeL",
    "Securing AI Agents with Information-Flow Control": "Fides",
    "ActGov": "ActGov",
    "VEPA": "VEPA",
    "Progent": "Progent",
    "AgentArmor": "AgentArmor",
    "Securing Large Language Model Agents": "AgentArmor",
    "AgentGuard": "AgentGuard",
    "VeriGuard": "VeriGuard",
    "Statistical Runtime Verification for LLMs": "RoMA",
    "Policy Compiler for Secure Agentic Systems": "PCAS",
    "The Limits of Information-Flow Control Enforcement": "LimitsOfIFC",
    "Design Patterns for Securing LLM Agents": "DesignPatterns",
    "Position: Certified Robustness": "CertRobustness",
    "Is Neural Network Verification Useful": "Johnson-NNV",
    "k-submodular interdiction": "KSubmodular",
}

# Ngưỡng: công trình phải có ít nhất 1 từ khóa "lõi" trong tiêu đề
CORE_TERMS = [
    "reachability", "transitive closure", "label-constrain", "label constrain",
    "label-concatenat", "pattern-constrain", "taint", "provenance",
    "information flow", "information-flow", "guardrail", "privilege",
    "partial index", "index size", "false negative", "certificate",
    "provenance-based", "agent runtime", "runtime monitor",
]


def norm(t: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (t or "").lower()).strip()


def main() -> int:
    data = json.load(open(IN, encoding="utf-8"))
    works = data["works"]

    scored = []
    for w in works:
        title = w.get("title") or ""
        tl = title.lower()
        core = sum(1 for t in CORE_TERMS if t in tl)
        if core == 0:
            continue
        # trọng số: số từ khóa lõi + điểm liên quan đã tính + năm
        year = w.get("year") or 0
        w2 = dict(w)
        w2["core_hits"] = core
        w2["select_score"] = core * 2 + w.get("relevance", 0) + min(year - 2000, 26) / 10
        scored.append(w2)

    scored.sort(key=lambda x: -x["select_score"])

    # Loại trùng tiêu đề
    seen = set()
    picked = []
    for w in scored:
        k = norm(w.get("title"))
        if not k or k in seen:
            continue
        seen.add(k)
        picked.append(w)

    # Gắn nhãn công trình đã lưu trong kho
    for w in picked:
        w["archived_label"] = None
        for frag, label in ARCHIVED.items():
            if frag.lower() in (w.get("title") or "").lower():
                w["archived_label"] = label
                break

    out = {"count": len(picked), "works": picked[:60]}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=2)

    print("=" * 118)
    print(f"CONG TRINH CHON DE DOI CHIEU: {len(picked)}")
    print("=" * 118)
    print()
    for i, w in enumerate(picked[:45], 1):
        tag = f"[{w['archived_label']}]" if w.get("archived_label") else "      "
        au = ", ".join((w.get("authors") or [])[:3])
        ident = w.get("doi") or w.get("arxiv_id") or ""
        print(f"{i:>3}. {tag} {(w.get('title') or '')[:78]}")
        print(f"     {au[:76]}")
        print(f"     {str(w.get('venue') or '')[:34]:<36} {w.get('year')} | core={w['core_hits']} | {ident[:52]}")

    print()
    print(f"--> Ghi ra: {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())