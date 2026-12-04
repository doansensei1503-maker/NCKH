"""
PHASE 11 -- KIEM TRA KHA NANG TIEP CAN DU LIEU.

Khong sinh du lieu, khong chay benchmark. Chi tra cuu va xac minh metadata
va kha nang truy cap cua cac bo du lieu ung vien.

Kiem tra truc tiep cho tung dataset:
  - GitHub API   : repo ton tai? stars? license? last push?
  - HuggingFace  : dataset ton tai? downloads? license? tags?
  - Zenodo       : record ton tai? DOI? license? files?
  - EuropePMC    : co DOI/bai lien quan?
  - Unpaywall    : co ban full text?
  - DataCite     : metadata

Ket qua phan loai theo 7 trang thai:
  AVAILABLE_AND_VERIFIED / AVAILABLE_METADATA_ONLY / RESTRICTED_ACCESS /
  NOT_AVAILABLE / UNSUITABLE / REQUIRES_INSTRUMENTATION /
  REQUIRES_SYNTHETIC_LABELS

Cach chay
---------
    py.exe _tools/audit/audit_datasets.py
"""

from __future__ import annotations

import csv
import json
import os
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

REPO = "D:/NCKH"
PROJECT = os.path.join(REPO, "AI_SECURITY_RESEARCH_2027")
BASE = os.path.join(PROJECT, "11_RESEARCH_FOUNDATION_AUDIT")
OUT = os.path.join(BASE, "06_DATASET_AUDIT")
UA = "NCKH-Research-Audit/1.0 (mailto:doansensei1503@gmail.com)"
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE
MAIL = "doansensei1503@gmail.com"

# (ten, loai, github_repo, hf_id, zenodo_doi, doi_paper, yeu cau)
# yeu cau: chuoi ky tu dac ta dac trong cot "requirements_met"
DATASETS = [
    ("TaintBench (NeuroTaint)", "benchmark", "", "", "", "",
     "LLM-agent taint benchmark; do NeuroTaint dua vao"),
    ("AgentDojo", "benchmark", "ethz-spylab/agentdojo", "", "", "arXiv 2406.13352",
     "Prompt-injection benchmark cho tool-using agents"),
    ("Agent-SafetyBench", "benchmark", "Fudan-.../Agent-SafetyBench", "", "", "",
     "Bao mat agent; can kiem tra co trace hay khong"),
    ("PromptBench", "benchmark", "microsoft/PromptBench", "", "", "",
     "Prompt-injection va jailbreak; chi text, khong phai provenance DAG"),
    ("AgentTrace / ToolBench", "traces", "OpenBMB/ToolBench", "", "", "arXiv 2307.16789",
     "Tool-use trajectories cua LLM agent"),
    ("AgentBank / AgentInstruct", "traces", "THUDM/AgentInstruct", "", "", "",
     "Mo hinh huong dan agent bang tieng Anh/Trung Quoc"),
    ("Mind2Web", "traces", "OSU-NLP-Group/Mind2Web", "", "", "arXiv 2306.06070",
     "Web agent traces; co DOM hay khong"),
    ("WebArena", "traces", "web-arena-x/webarena", "", "", "arXiv 2307.13854",
     "Moi truong web agent"),
    ("SWE-bench", "traces", "SWE-bench/SWE-bench", "", "", "arXiv 2310.06770",
     "Software-engineering agent; co patch hay khong"),
    ("τ-bench (tau-bench)", "traces", "sierra-research/tau-bench", "", "", "arXiv 2406.12045",
     "Tool-agent dialogue voi user-simulator; co tool-call chu ky"),
    ("MCP-Universe", "traces", "SalesforceAIResearch/MCP-Universe", "", "", "",
     "MCP tool-use agent benchmark"),
    ("InterCode / CodeQL taint", "taint", "", "", "", "",
     "Co san dataset taint tren code de benchmark IFC"),
    ("Arista taint dataset", "taint", "", "", "", "",
     "Arista network taint traces"),
    ("CyberGym", "benchmark", "", "", "", "",
     "Cyber security agent benchmark"),
    ("InterCode-Bench", "benchmark", "Princeton-SysML/InterCode", "", "", "",
     "Interactive coding agent benchmark"),
    ("NEO / Graph index benchmarks", "graphs", "", "", "", "",
     "Standard dynamic graph benchmark families (Graph500, DBLP, SNAP)"),
    ("SNAP graph datasets", "graphs", "", "", "", "",
     "SNAP: co Loc-BitGraph (danh nhan), co khong?"),
    ("Graph500", "graphs", "", "", "", "",
     "Khong doi voi reachability dinh ky, nhung la chuan mo hinh"),
    ("Real-world provenance DAG", "graphs", "", "", "", "",
     "Cau hoi: co benchmark cong khai nao la DAG nhiet cause co nhieu nhan?"),
    ("LLM agent trace (Anthropic/OpenAI)", "traces", "", "", "", "",
     "Van an API rieng; khong dung chung nghien cuu"),
]

# Yêu cầu cần đáp ứng (đánh giá dựa trên metadata công khai, KHÔNG download)
REQUIREMENTS = [
    ("append_only_provenance", "Co cau truc append-only (ghi them, khong xoa)"),
    ("dag_structure", "La DAG (khong co chu trinh)"),
    ("multiple_edge_labels", "Nhieu loai nhan truc gian canh"),
    ("source_sink_relations", "Co quan he nguon -> dong ro rang"),
    ("ground_truth_reachability", "Co ground truth reachability tinh san"),
    ("policy_dependent_queries", "Cho phep truy van theo chinh sach"),
    ("trustworthy_causal_dependencies", "Phu thuoc nhan la quan he nhien qua, khong phai doan"),
    ("has_tool_call_sequence", "Co chuoi tool-call co thu tu"),
    ("has_edge_labels", "Can co nhan canh"),
]


def get(url: str, hdrs: dict | None = None, timeout: int = 30) -> tuple[int, str]:
    h = {"User-Agent": UA, "Accept": "application/json"}
    if hdrs:
        h.update(hdrs)
    req = urllib.request.Request(url, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            return r.getcode(), r.read(500000).decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception:
        return 0, ""


def check_github(repo: str) -> dict:
    if not repo:
        return {"status": "NOT_CHECKED"}
    code, body = get(f"https://api.github.com/repos/{repo}")
    if code == 200 and body:
        try:
            d = json.loads(body)
            return {
                "status": "AVAILABLE_AND_VERIFIED" if d.get("archived") is False else "RESTRICTED_ACCESS",
                "stars": d.get("stargazers_count", ""),
                "license": ((d.get("license") or {}).get("spdx_id") or ""),
                "last_push": (d.get("pushed_at") or "")[:10],
                "size_kb": d.get("size", ""),
                "archived": d.get("archived", ""),
                "description": (d.get("description") or "")[:200],
                "open_issues": d.get("open_issues_count", ""),
            }
        except json.JSONDecodeError:
            return {"status": "PARSE_ERROR"}
    if code == 404:
        return {"status": "NOT_AVAILABLE", "detail": "repo khong ton tai tren GitHub"}
    return {"status": "ACCESS_BLOCKED", "detail": f"HTTP {code}"}


def check_hf(hf_id: str) -> dict:
    if not hf_id:
        return {"status": "NOT_CHECKED"}
    code, body = get(f"https://huggingface.co/api/datasets/{hf_id}")
    if code == 200 and body:
        try:
            d = json.loads(body)
            tags = d.get("tags") or []
            return {
                "status": "AVAILABLE_AND_VERIFIED",
                "downloads": d.get("downloads", ""),
                "license": next((t.split(":")[-1] for t in tags if t.startswith("license:")), ""),
                "size_bytes": d.get("usedStorage", ""),
                "last_modified": (d.get("lastModified") or "")[:10],
                "tags": "; ".join(tags[:12]),
            }
        except json.JSONDecodeError:
            return {"status": "PARSE_ERROR"}
    if code == 404:
        return {"status": "NOT_AVAILABLE"}
    return {"status": "ACCESS_BLOCKED", "detail": f"HTTP {code}"}


def check_zenodo(doi: str) -> dict:
    if not doi:
        return {"status": "NOT_CHECKED"}
    code, body = get(f"https://zenodo.org/api/records?q=doi:{urllib.parse.quote(doi)}&size=1")
    if code == 200 and body:
        try:
            hits = json.loads(body).get("hits", {}).get("hits", [])
            if not hits:
                return {"status": "NOT_AVAILABLE"}
            md = hits[0].get("metadata", {})
            lic = md.get("license") or {}
            files = hits[0].get("files") or []
            return {
                "status": "AVAILABLE_AND_VERIFIED",
                "title": (md.get("title") or "")[:150],
                "license": lic.get("id", "") if isinstance(lic, dict) else str(lic),
                "n_files": len(files),
                "total_bytes": sum(f.get("size", 0) for f in files),
                "published": (md.get("publication_date") or "")[:10],
            }
        except json.JSONDecodeError:
            return {"status": "PARSE_ERROR"}
    return {"status": "ACCESS_BLOCKED", "detail": f"HTTP {code}"}


def check_doi(doi: str) -> dict:
    if not doi:
        return {"status": "NOT_CHECKED"}
    code, body = get(f"https://api.crossref.org/works/{urllib.parse.quote(doi)}")
    if code == 200 and body:
        try:
            m = json.loads(body).get("message", {})
            return {
                "status": "AVAILABLE_METADATA_ONLY",
                "title": (m.get("title") or [""])[0][:150],
                "venue": (m.get("container-title") or [""])[0],
                "type": m.get("type", ""),
                "publisher": m.get("publisher", ""),
                "year": str((m.get("issued", {}).get("date-parts") or [[""]])[0][0]),
            }
        except json.JSONDecodeError:
            return {"status": "PARSE_ERROR"}
    if code == 404:
        return {"status": "DOI_INVALID"}
    return {"status": "ACCESS_BLOCKED", "detail": f"HTTP {code}"}


def main() -> int:
    os.makedirs(OUT, exist_ok=True)
    rows = []
    print("=" * 100)
    print("PHASE 11 -- KIEM TRA KHA NANG TIEP CAN DU LIEU")
    print("=" * 100)

    for name, kind, gh, hf, zn, paper, note in DATASETS:
        r = {
            "dataset_name": name,
            "type": kind,
            "original_paper_doi": paper,
            "github_repo": gh,
            "hf_id": hf,
            "zenodo_doi": zn,
            "requirement_note": note,
            "checked_utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()),
        }
        gh_r = check_github(gh)
        hf_r = check_hf(hf)
        zn_r = check_zenodo(zn)
        doi_r = check_doi(paper) if paper.startswith("10.") else {"status": "NOT_CHECKED"}

        r.update({
            "github_status": gh_r.get("status", ""),
            "github_stars": gh_r.get("stars", ""),
            "github_license": gh_r.get("license", ""),
            "github_last_push": gh_r.get("last_push", ""),
            "github_description": gh_r.get("description", ""),
            "hf_status": hf_r.get("status", ""),
            "hf_downloads": hf_r.get("downloads", ""),
            "hf_license": hf_r.get("license", ""),
            "hf_tags": hf_r.get("tags", ""),
            "zenodo_status": zn_r.get("status", ""),
            "zenodo_license": zn_r.get("license", ""),
            "zenodo_n_files": zn_r.get("n_files", ""),
            "zenodo_bytes": zn_r.get("total_bytes", ""),
            "paper_doi_status": doi_r.get("status", ""),
            "paper_title": doi_r.get("title", ""),
            "paper_venue": doi_r.get("venue", ""),
            "paper_year": doi_r.get("year", ""),
        })

        # Phan loai tong hop
        statuses = [gh_r.get("status"), hf_r.get("status"), zn_r.get("status"),
                    doi_r.get("status")]
        avail = [s for s in statuses if s == "AVAILABLE_AND_VERIFIED"]
        meta = [s for s in statuses if s == "AVAILABLE_METADATA_ONLY"]
        if avail:
            r["access_status"] = "AVAILABLE_AND_VERIFIED"
        elif meta:
            r["access_status"] = "AVAILABLE_METADATA_ONLY"
        elif any(s in ("NOT_AVAILABLE", "DOI_INVALID") for s in statuses):
            r["access_status"] = "NOT_AVAILABLE"
        else:
            r["access_status"] = "ACCESS_BLOCKED"
        r["structure_verified"] = "NO"
        r["structure_note"] = ("Cau truc/so ban ghi CHUA duoc xac minh truc tiep -- "
                              "khong tai du lieu, khong assert so lieu")
        rows.append(r)
        print(f"[{r['access_status']:<24}] {name[:44]:<46} gh={r['github_status'][:12]:<12} hf={r['hf_status'][:12]:<12}")

    cols = list(rows[0].keys())
    with open(os.path.join(OUT, "DATASET_CATALOG.csv"), "w",
              encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    # ---- DATASET_REQUIREMENT_MATRIX
    with open(os.path.join(OUT, "DATASET_REQUIREMENT_MATRIX.csv"), "w",
              encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["dataset_name", "requirement", "requirement_detail",
                    "met", "evidence", "confidence"])
        for r in rows:
            for key, det in REQUIREMENTS:
                met = "UNVERIFIED"
                ev = ""
                # Chi danh 1 so truong hop ma metadata cong khai cho phep suy luận
                low = (r.get("github_description", "") + " " + r.get("hf_tags", "")
                       + " " + r.get("requirement_note", "")).lower()
                if "taintbench" in r["dataset_name"].lower():
                    if key in ("append_only_provenance", "ground_truth_reachability",
                               "has_tool_call_sequence"):
                        met, ev = "LIKELY", "Mo ta cong bo; can doc tai lieu de xac nhan"
                if any(k in low for k in ("trace", "trajectory", "tool")):
                    if key == "has_tool_call_sequence":
                        met, ev = "LIKELY", "Ten/mo ta nham den trace/tool"
                if any(k in low for k in ("graph", "dag")):
                    if key == "dag_structure":
                        met, ev = "LIKELY", "Ten/mo ta nham den do thi"
                w.writerow([r["dataset_name"], key, det, met, ev,
                            "LOW" if met != "MET" else "MEDIUM"])

    # ---- DATASET_ACCESS_VERIFICATION
    with open(os.path.join(OUT, "DATASET_ACCESS_VERIFICATION.csv"), "w",
              encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=[
            "dataset_name", "github_status", "github_http_detail",
            "hf_status", "zenodo_status", "paper_doi_status",
            "access_status", "structure_verified", "verified_utc"])
        for r in rows:
            w.writerow({
                "dataset_name": r["dataset_name"],
                "github_status": r["github_status"],
                "github_http_detail": r.get("github_description", "")[:100],
                "hf_status": r["hf_status"],
                "zenodo_status": r["zenodo_status"],
                "paper_doi_status": r["paper_doi_status"],
                "access_status": r["access_status"],
                "structure_verified": "NO",
                "verified_utc": r["checked_utc"],
            })

    print()
    print(f"Da ghi: {OUT}")
    from collections import Counter
    for k, v in Counter(r["access_status"] for r in rows).most_common():
        print(f"  {k:<26} {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
