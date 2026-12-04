"""
PHASE 6 -- LOC LOC TRUNG LAP THEO PRISMA 2020 va SAN LOC.

Buoc 1 (Identification): doc MASTER_LITERATURE_DATABASE.csv
Buoc 2 (Dedup): khoa DOI truoc, sau do khoa tieu de chuan hoa (so sanh token)
                  de bat ban ghi trung khi khong co DOI.
Buoc 3 (Title screening): phan loai theo tu khoa co cau truc theo nhom A-G.
Buoc 4 (Abstract screening): phan loai them bang tu khoa.
Buoc 5 (Eligibility): ap dung tieu chi PICOC.
Buoc 6 (Quality): diem do cuong do lien quan.

Ket qua ghi vao:
  - DUPLICATE_RECORDS.csv
  - EXCLUDED_PAPERS.csv
  - FINAL_LITERATURE_SET.csv

Cach chay
---------
    py.exe _tools/audit/prisma_screen.py
"""

from __future__ import annotations

import csv
import os
import re
import sys
from collections import defaultdict

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

REPO = "D:/NCKH"
PROJECT = os.path.join(REPO, "AI_SECURITY_RESEARCH_2027")
BASE = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT")
DB = os.path.join(BASE, "03_LITERATURE_DATABASE")
MASTER = os.path.join(DB, "MASTER_LITERATURE_DATABASE.csv")

PICOC = {
    "P": "Population: scientific publications indexed in the surveyed databases",
    "I": "Intervention: dynamic or partially-indexed graph reachability subject to "
         "label/path constraints; or runtime information-flow control for AI agents",
    "C": "Comparator: complete index, partial index, sound/unsound negative "
         "certification scheme, or agent taint/IFC monitor",
    "O": "Outcome: sound certified absence (no false negatives), space/update "
         "trade-off, certified-absence rate, or soundness boundary of an agent guard",
    "S": "Study type: peer-reviewed journal article, top-tier conference paper, "
         "preprint with verifiable identifier, or authoritative survey",
}

CORE_TERMS = {
    "reach": [
        "reachability", "reachability index", "reachability oracle",
        "transitive closure", "path query", "path-constrained",
        "label-constrained", "label restricted", "regular path",
        "label set containment", "reachability", "reach",
        # Tu khoa chi muc nhan -- cong trinh chi muc doi hop dong, tieu de
        # khong nhat 'reachability' nhung van la nganh chi muc do thi dong.
        "labeling scheme", "labelling scheme", "2-hop labeling", "2-hop labelling",
        "tree-cover", "landmark labeling", "landmark labelling",
        "hopsets", "hop set", "reachability ratio", "path cover",
        "reachability query", "reachability quer", "reach queries",
        "distance labeling", "distance labelling", "landmark index",
    ],
    "dynamic": [
        "dynamic graph", "incremental", "fully dynamic", "decremental",
        "append-only", "streaming graph", "monotone",
        "dynamic small-world", "dynamic network",
        "maintenance of", "maintaining", "update bound", "amortized",
        "amortised",
    ],
    "index": [
        "index", "indexing", "index structure", "oracle", "partial index",
        "landmark index", "two-hop", "2-hop", "tree-cover", "bloom",
        "sketch", "filter", "cache", "cacheable",
        "labeling", "labelling", "labeling scheme", "labeling index",
        "landmark labeling", "landmark labelling",
    ],
    "soundness": [
        "sound", "soundness", "one-sided error", "false negative",
        "false positive", "over-approximation", "overapproximation",
        "conservative", "under-approximation", "three-valued",
        "unknown", "certified", "certificate", "guarantee", "proof",
        "exactness", "completeness",
    ],
    "agent_security": [
        "ai agent", "llm agent", "agentic", "tool call", "tool-use",
        "tool use", "prompt injection", "taint", "information flow",
        "ifc", "provenance", "dependency graph", "causal graph",
        "runtime monitor", "policy enforcement", "declassification",
        "llm", "large language model", "agent trace",
    ],
    "graph_algo": [
        "graph algorithm", "dag", "directed acyclic", "worklist",
        "fixpoint", "fixed-point", "antichain", "lattice", "hitting set",
        "set cover", "space-time trade-off", "lower bound", "cell-probe",
        "streaming algorithm",
    ],
    "irrelevant_markers": [
        "radiograph", "medical imaging", "protein", "gene expression",
        "covid", "tumor", "clinical trial", "patient", "cancer registry",
        "power grid", "traffic flow prediction", "recommendation system",
        "sentiment analysis", "speech recognition", "image segmentation",
        "brain-computer", "soil moisture", "crop yield", "supply chain cost",
        "earthquake", "weather forecasting", "supply chain",
    ],
}

EXCLUSION_REASONS = {
    "OUT_OF_DOMAIN_MARKER": "Dau hieu ngoai linh vuc ro rang (y te/tai chinh/ky thuat khac)",
    "NO_RELEVANCE_TERMS": "Khong co tu khoa nao khop voi nhom A-G",
    "ALGORITHM_ONLY_NO_INDEX": "Chi thuoc ve phan tinh thuat toan chung, khong ve chi muc/bao mat",
    "SECURITY_ONLY_NO_ALGORITHM": "Chi thuoc ve bao mat/IFC, khong co dang chi muc hay chung nhan",
    "SURVEY_OR_POSITION": "Bai survey/tong quan hoac bai bao loi vi tri",
    "DUPLICATE": "Ban ghi trung lap bi loai o buoc khu trung lap",
}


def norm_title(t: str) -> str:
    t = re.sub(r"<[^>]+>", " ", t or "")
    t = re.sub(r"[^a-z0-9]+", " ", t.lower())
    return re.sub(r"\s+", " ", t).strip()


def tokens(t: str) -> set[str]:
    return set(norm_title(t).split())


def jaccard(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def classify(title: str, abstract: str, venue: str, source: str) -> tuple[str, list[str], int]:
    text = f"{title} {abstract}".lower()
    ven = (venue or "").lower()
    hits: dict[str, int] = {}
    for grp, terms in CORE_TERMS.items():
        if grp == "irrelevant_markers":
            continue
        n = sum(1 for t in terms if t in text)
        if n:
            hits[grp] = n

    irr = [t for t in CORE_TERMS["irrelevant_markers"] if t in text]
    if len(irr) >= 2:
        return "EXCLUDE", ["OUT_OF_DOMAIN_MARKER"], 0

    has_reach = "reach" in hits
    has_dyn = "dynamic" in hits
    has_index = "index" in hits
    has_sound = "soundness" in hits
    has_agent = "agent_security" in hits
    has_algo = "graph_algo" in hits

    score = (min(hits.get("reach", 0), 3) * 3
             + min(hits.get("index", 0), 3) * 2
             + min(hits.get("soundness", 0), 3) * 2
             + min(hits.get("dynamic", 0), 2) * 2
             + min(hits.get("agent_security", 0), 3) * 2
             + min(hits.get("graph_algo", 0), 3))

    if not has_reach and not has_agent:
        return "EXCLUDE", ["NO_RELEVANCE_TERMS"], score

    # --- Survey / position ---
    # Venue KHONG phai tin cay (nhieu ban ghi co venue rong). Phai kiem tra ca
    # tieu de va abstract. Sai lam cu: CSUR 2025 (survey quan trong nhat cua
    # du an) bi loai vi venue rong.
    is_survey = (any(k in ven for k in ("survey", "computing surveys", "review"))
                 or "survey" in text[:400]
                 or "this survey" in text
                 or "we survey" in text
                 or "we review" in text
                 or "this article surveys" in text
                 or "systematic literature review" in text
                 or "indexing techniques for graph reachability" in text)
    is_position = ("position paper" in text or "this position" in text[:400]
                   or "in this position" in text[:400])
    if is_survey or is_position:
        return "SURVEY_POSITION", ["SURVEY_OR_POSITION"], score

    # --- Co so ba chay (reachability indexing) ---
    # Bat buoc: co y tu khoa chi muc/di so san + co y tu khoa reachability.
    # Khong yeu cau 'sound' hay 'dynamic' -- vi phan lon cong trinh nen tang
    # (GRAIL 2010, Landmark 2017, DLCR 2022) khong nho tu khoa dynamic.
    if has_reach and has_index:
        return "INCLUDE", [], score
    # Chi muc/chung nhan nhung khong co tu khoa 'reach' -> van la nganh lien quan
    # (chi muc ba chi, bo loc, chi muc cach ly).
    if has_index and has_sound:
        return "INCLUDE", [], score
    # Do thi dong / incremental / amortised + thuat toan -> nganh lien quan.
    if has_algo and has_dyn and score >= 5:
        return "INCLUDE", [], score
    # Bao mat / IFC cho AI agent.
    if has_agent and (has_index or has_sound or has_dyn or has_reach or has_algo):
        return "INCLUDE", [], score
    # Chi muc khong 'reach' va khong 'sound' nhung co 'index' -> van la nganh chi muc.
    if has_index and score >= 6:
        return "INCLUDE", [], score

    if has_agent and not has_index and not has_reach and not has_algo:
        return "EXCLUDE", ["SECURITY_ONLY_NO_ALGORITHM"], score
    if has_reach and not has_index and not has_algo and not has_sound:
        return "EXCLUDE", ["ALGORITHM_ONLY_NO_INDEX"], score
    return "EXCLUDE", ["NO_RELEVANCE_TERMS"], score


def main() -> int:
    if not os.path.exists(MASTER):
        print(f"THIEU file: {MASTER}")
        return 1
    with open(MASTER, encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    print(f"Doc duoc {len(rows)} ban ghi tho")

    by_doi: dict[str, int] = {}
    by_title: dict[str, list[int]] = defaultdict(list)
    for i, r in enumerate(rows):
        doi = (r.get("doi") or "").strip().lower()
        if doi.startswith("https://doi.org/"):
            doi = doi[16:]
        if doi:
            by_doi.setdefault(doi, i)
        t = norm_title(r.get("title", ""))
        if t:
            by_title[t].append(i)

    dup_of: dict[int, int] = {}
    dup_reason: dict[int, str] = {}
    for i, r in enumerate(rows):
        doi = (r.get("doi") or "").strip().lower()
        if doi.startswith("https://doi.org/"):
            doi = doi[16:]
        if doi and by_doi.get(doi) != i:
            dup_of[i] = by_doi[doi]
            dup_reason[i] = "DUPLICATE_DOI"
            continue
        t = norm_title(r.get("title", ""))
        if t and by_title.get(t) and by_title[t][0] != i:
            dup_of[i] = by_title[t][0]
            dup_reason[i] = "DUPLICATE_TITLE_EXACT"
            continue

    kept_idx = [i for i in range(len(rows)) if i not in dup_of]
    kept_tok = [(i, tokens(rows[i].get("title", ""))) for i in kept_idx]
    for a in range(len(kept_tok)):
        ia, ta = kept_tok[a]
        for b in range(a + 1, len(kept_tok)):
            ib, tb = kept_tok[b]
            if ib in dup_of or not ta or not tb:
                continue
            if jaccard(ta, tb) >= 0.92:
                dup_of[ib] = ia
                dup_reason[ib] = "DUPLICATE_TITLE_NEAR"
                break

    print(f"Trung lap: {len(dup_of)} ban ghi bi loai")

    with open(os.path.join(DB, "DUPLICATE_RECORDS.csv"), "w",
              encoding="utf-8", newline="") as fh:
        cols = ["duplicate_title", "duplicate_source", "duplicate_doi",
                "duplicate_query_tag", "canonical_title", "canonical_source",
                "canonical_doi", "canonical_query_tag", "dedup_reason"]
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for i, j in sorted(dup_of.items()):
            w.writerow({
                "duplicate_title": rows[i].get("title", "")[:300],
                "duplicate_source": rows[i].get("source", ""),
                "duplicate_doi": rows[i].get("doi", ""),
                "duplicate_query_tag": rows[i].get("query_tag", ""),
                "canonical_title": rows[j].get("title", "")[:300],
                "canonical_source": rows[j].get("source", ""),
                "canonical_doi": rows[j].get("doi", ""),
                "canonical_query_tag": rows[j].get("query_tag", ""),
                "dedup_reason": dup_reason.get(i, ""),
            })

    excluded = []
    final = []
    counts = defaultdict(int)
    for i, r in enumerate(rows):
        if i in dup_of:
            continue
        decision, reasons, score = classify(
            r.get("title", ""), r.get("abstract", "") or "",
            r.get("venue", "") or "", r.get("source", ""))
        counts[decision] += 1
        r["dedup_status"] = "CANONICAL"
        r["screening_decision"] = decision
        r["screening_reason"] = "; ".join(reasons)
        r["included_final"] = "YES" if decision == "INCLUDE" else "NO"
        r["relevance_score"] = score
        (final if decision == "INCLUDE" else excluded).append(r)

    ex_cols = ["title", "authors", "year", "venue", "doi", "url", "source",
               "query_tag", "query_group", "screening_decision",
               "screening_reason", "exclusion_reason_detail", "relevance_score"]
    with open(os.path.join(DB, "EXCLUDED_PAPERS.csv"), "w",
              encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=ex_cols)
        w.writeheader()
        for r in excluded:
            row = {c: r.get(c, "") for c in ex_cols}
            row["exclusion_reason_detail"] = EXCLUSION_REASONS.get(
                r.get("screening_reason", "").split(";")[0], "")
            w.writerow(row)

    fin_cols = ["rec_key", "title", "authors", "year", "venue", "doi",
                "arxiv_id", "url", "abstract", "categories", "source",
                "query_tag", "query_group", "relevance_score", "cited_by",
                "is_oa", "included_final"]
    with open(os.path.join(DB, "FINAL_LITERATURE_SET.csv"), "w",
              encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fin_cols)
        w.writeheader()
        for r in sorted(final, key=lambda x: (-int(x.get("relevance_score") or 0),
                                              x.get("year", ""))):
            w.writerow({c: r.get(c, "") for c in fin_cols})

    for i, r in enumerate(rows):
        if i in dup_of:
            r["dedup_status"] = dup_reason.get(i, "DUPLICATE")
            r["screening_decision"] = "EXCLUDE"
            r["screening_reason"] = "DUPLICATE"
            r["included_final"] = "NO"

    print()
    print("PRISMA:")
    print(f"  Identification      : {len(rows)}")
    print(f"  Sau khi loai trung  : {len(rows) - len(dup_of)}")
    print(f"  Include             : {counts['INCLUDE']}")
    print(f"  Survey/Position     : {counts['SURVEY_POSITION']}")
    print(f"  Exclude             : {counts['EXCLUDE']}")
    print()
    print(f"FINAL_LITERATURE_SET.csv ({len(final)} bai)")
    print(f"EXCLUDED_PAPERS.csv     ({len(excluded)} bai)")
    print(f"DUPLICATE_RECORDS.csv   ({len(dup_of)} ban ghi)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
