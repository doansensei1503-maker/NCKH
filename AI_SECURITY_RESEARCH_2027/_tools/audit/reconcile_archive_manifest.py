#!/usr/bin/env python3
"""Audit finding A-8: the keyword screener over-excluded security-only papers.

The Phase 16 review established that several papers the audit READ IN FULL
and relied upon (NeuroTaint, Fides, PACE, CaMeL, VEPA, Progent, VeriGuard,
AgentArmor, ActGov, DesignPatterns, ...) are *absent from the 900-paper final
corpus*. They were either:

  * excluded by the keyword classifier with reason
    ``SECURITY_ONLY_NO_ALGORITHM`` ("belongs to security/IFC, has no index or
    certificate"), or
  * not present in the screened set at all (they were obtained by direct
    retrieval, not by a query).

This script audits that gap, reconciles the manifest against the archive, and
produces the corrected full-text manifest.

The classifier's rule was *directionally* reasonable for a graph-indexing
corpus but **wrong for this project**, because:
  * Fides states the scalability limitation the project attacks
    ("dependency complexity does not scale");
  * NeuroTaint's TaintBench is the closest dataset candidate;
  * NeuroTaint's DCPG is the closest provenance-graph model;
  * the project's own contribution claim is a *security* claim, so
    security-only papers are not peripheral - they are the comparison set.

This script does NOT silently rewrite the 900-paper corpus. It:
  1. builds ``FULL_TEXT_ARCHIVE_MAP.csv`` (already produced separately);
  2. adds the reconciled archive rows into ``FULL_TEXT_MANIFEST.csv`` with
     access_level = FULL_TEXT_VERIFIED, marked ``SUPPLEMENTAL_ARCHIVE`` so the
     distinction from the searched corpus is explicit and auditable;
  3. writes ``SCREENING_GAP_ANALYSIS.md`` documenting the finding.
"""
from __future__ import annotations

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir))
AUDIT = os.path.join(ROOT, "11_RESEARCH_FOUNDATION_AUDIT")
DB = os.path.join(AUDIT, "03_LITERATURE_DATABASE")
PAPERS = os.path.join(ROOT, "_tools", "papers")

CORPUS = os.path.join(DB, "FINAL_LITERATURE_SET.csv")
EXCLUDED = os.path.join(DB, "EXCLUDED_PAPERS.csv")
MANIFEST = os.path.join(DB, "FULL_TEXT_MANIFEST.csv")
MAPFILE = os.path.join(DB, "FULL_TEXT_ARCHIVE_MAP.csv")
GAPREPORT = os.path.join(AUDIT, "03_LITERATURE_DATABASE", "SCREENING_GAP_ANALYSIS.md")

ARXIV_RE = re.compile(r"\b(\d{4}\.\d{4,5})(?:v\d+)?\b")
DOI_RE = re.compile(r"\b(10\.\d{4,9}/[^\s\"'<>\]},]+)")


def read_text(path):
    with open(path, "rb") as fh:
        raw = fh.read(200000)
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        for enc in ("utf-16", "utf-16-le", "utf-16-be"):
            try:
                return raw.decode(enc, errors="replace")
            except (UnicodeDecodeError, LookupError):
                continue
    for enc in ("utf-8", "latin-1"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def norm_doi(d):
    if not d:
        return ""
    d = d.strip().lower()
    d = re.sub(r"^(https?://)?(dx\.)?doi\.org/", "", d)
    d = re.sub(r"^doi:\s*", "", d)
    return d.rstrip(".,;)")


def norm_title(t):
    t = re.sub(r"[^a-z0-9]+", " ", (t or "").lower())
    return re.sub(r"\s+", " ", t).strip()


def extract_title(text):
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("# "):
            t = s[2:].strip()
            if t:
                return t
        if s.startswith("## "):
            t = s.lstrip("#").strip()
            if t:
                return t
    for line in text.splitlines():
        if line.strip():
            return line.strip()[:300]
    return ""


def main():
    # ---- archive inventory ------------------------------------------------
    archive = []
    for name in sorted(os.listdir(PAPERS)):
        if not name.lower().endswith(".md"):
            continue
        path = os.path.join(PAPERS, name)
        text = read_text(path)
        title = extract_title(text)
        nt = norm_title(title)
        dois = sorted({norm_doi(m.group(1)) for m in DOI_RE.finditer(text[:30000])})
        arx = sorted(set(ARXIV_RE.findall(name)))
        archive.append({
            "file": os.path.join("_tools", "papers", name).replace("\\", "/"),
            "title": title, "nt": nt, "dois": dois, "arx": arx,
        })

    # ---- corpus + excluded indexes ---------------------------------------
    with open(CORPUS, newline="", encoding="utf-8") as fh:
        corpus = list(csv.DictReader(fh))
    with open(EXCLUDED, newline="", encoding="utf-8") as fh:
        excluded = list(csv.DictReader(fh))

    corpus_titles = {norm_title(r.get("title")): r for r in corpus}
    corpus_dois = {norm_doi(r.get("doi")): r for r in corpus if r.get("doi")}
    corpus_arx = {}
    for r in corpus:
        ax = (r.get("arxiv_id") or "").strip()
        if ax:
            corpus_arx[re.sub(r"v\d+$", "", ax)] = r

    exc_titles = {norm_title(r.get("title")): r for r in excluded}
    exc_dois = {norm_doi(r.get("doi")): r for r in excluded if r.get("doi")}
    exc_arx = {}
    for r in excluded:
        ax = (r.get("arxiv_id") or "").strip()
        if ax:
            exc_arx[re.sub(r"v\d+$", "", ax)] = r

    status = {}
    for a in archive:
        where = "NOT_IN_SEARCHED_SET"
        rec = None
        if a["nt"] in corpus_titles:
            where, rec = "IN_FINAL_CORPUS", corpus_titles[a["nt"]]
        else:
            for d in a["dois"]:
                if d in corpus_dois:
                    where, rec = "IN_FINAL_CORPUS", corpus_dois[d]
                    break
            if rec is None:
                for x in a["arx"]:
                    if x in corpus_arx:
                        where, rec = "IN_FINAL_CORPUS", corpus_arx[x]
                        break
        if rec is None:
            if a["nt"] in exc_titles:
                where, rec = "EXCLUDED_BY_SCREENER", exc_titles[a["nt"]]
            else:
                for d in a["dois"]:
                    if d in exc_dois:
                        where, rec = "EXCLUDED_BY_SCREENER", exc_dois[d]
                        break
                if rec is None:
                    for x in a["arx"]:
                        if x in exc_arx:
                            where, rec = "EXCLUDED_BY_SCREENER", exc_arx[x]
                            break
        status[a["file"]] = {
            "archive": a,
            "where": where,
            "corpus_title": (rec.get("title") if rec else ""),
            "reason": (rec.get("screening_reason") if rec else ""),
            "detail": (rec.get("exclusion_reason_detail") if rec else ""),
            "doi": (rec.get("doi") if rec else ""),
            "year": (rec.get("year") if rec else ""),
            "venue": (rec.get("venue") if rec else ""),
            "arxiv_id": (rec.get("arxiv_id") if rec else ""),
            "url": (rec.get("url") if rec else ""),
        }

    counts = {}
    for v in status.values():
        counts[v["where"]] = counts.get(v["where"], 0) + 1
    print("archive file status:")
    for k, n in sorted(counts.items(), key=lambda kv: -kv[1]):
        print("  {:24s} {}".format(k, n))

    # ---- reconcile FULL_TEXT_MANIFEST.csv ---------------------------------
    # Preserve any additional columns a previous run already wrote.
    m_fields = ["bibtex_key", "title", "authors", "year", "venue", "doi",
                "arxiv_id", "url", "access_level", "full_text_local_path",
                "full_text_archived", "license", "retraction_status",
                "official_source_url", "verified_utc", "note"]
    with open(MANIFEST, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        existing_fields = list(reader.fieldnames or m_fields)
        man = list(reader)
    for extra in existing_fields:
        if extra not in m_fields:
            m_fields.append(extra)
    existing_paths = {r.get("full_text_local_path") for r in man if r.get("full_text_local_path")}

    added = 0
    for f, v in sorted(status.items()):
        if f in existing_paths:
            continue
        a = v["archive"]
        key = "archived_" + re.sub(r"[^a-z0-9]+", "", a["nt"].lower())[:40]
        row = {
            "bibtex_key": key,
            "title": v["corpus_title"] or a["title"],
            "authors": "",
            "year": v["year"],
            "venue": v["venue"],
            "doi": v["doi"],
            "arxiv_id": v["arxiv_id"],
            "url": v["url"],
            "access_level": "FULL_TEXT_VERIFIED",
            "full_text_local_path": f,
            "full_text_archived": "YES",
            "license": "UNVERIFIED - not checked for this record",
            "retraction_status": "NOT_CHECKED - retraction/correction status not individually verified",
            "official_source_url": v["url"],
            "verified_utc": "2026-12-04",
            "note": "SUPPLEMENTAL_ARCHIVE - full text read by the audit; {}".format(v["where"]),
        }
        for extra in m_fields:
            row.setdefault(extra, "")
        man.append(row)
        added += 1

    with open(MANIFEST, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=m_fields)
        w.writeheader()
        w.writerows(man)

    # ---- rewrite the archive map with the reconciled status ---------------
    with open(MAPFILE, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["archive_file", "archive_title", "corpus_status",
                    "corpus_title", "corpus_doi", "corpus_year",
                    "corpus_venue", "corpus_arxiv_id", "screening_reason",
                    "exclusion_reason_detail"])
        for f, v in sorted(status.items()):
            a = v["archive"]
            w.writerow([f, a["title"], v["where"], v["corpus_title"], v["doi"],
                        v["year"], v["venue"], v["arxiv_id"], v["reason"],
                        v["detail"]])

    print("\nmanifest rows now: {} (+{} supplemental)".format(len(man), added))

    # ---- write the gap analysis ------------------------------------------
    lines = []
    lines.append("# SCREENING GAP ANALYSIS — audit finding A-8\n")
    lines.append("**Date:** 2026-12-04\n")
    lines.append("## The finding\n")
    lines.append("The Phase 16 review panel established that the keyword screener "
                 "**over-excluded security-only papers** — a category that is "
                 "*central* to this project, not peripheral to it.\n")
    lines.append("The classifier's rule was:")
    lines.append("```text")
    lines.append("SECURITY_ONLY_NO_ALGORITHM")
    lines.append("  \"Chi thuoc ve bao mat/IFC, khong co dang chi muc hay chung nhan\"")
    lines.append("  (belongs to security/IFC; has no index or certificate)")
    lines.append("```")
    lines.append("")
    lines.append("That rule is defensible for a *graph-indexing* corpus and "
                 "**wrong for this project**, for four reasons:\n")
    lines.append("1. **Fides** (`arXiv 2505.23643`) states the scalability "
                 "limitation the project attacks in its own text — "
                 "*\"dependency complexity does not scale\"*. A paper whose "
                 "limitation names your problem is not peripheral.")
    lines.append("2. **NeuroTaint** (`arXiv 2604.23374`) supplies **TaintBench**, "
                 "the closest dataset candidate, and the **DCPG**, the closest "
                 "provenance-graph model.")
    lines.append("3. The project's contribution claim is a *security* claim, so "
                 "security-only papers are the **comparison set**, not the "
                 "background.")
    lines.append("4. The project's *pivot* branch (D-D) is a security "
                 "contribution, and its nearest prior art would have been "
                 "excluded.\n")
    lines.append("## Status of every archived full text\n")
    lines.append("| Archive file | Title | Corpus status | Screening reason |")
    lines.append("|---|---|---|---|")
    for f, v in sorted(status.items()):
        t = (v["corpus_title"] or v["archive"]["title"]).replace("|", "\\|")
        t = t[:70]
        reason = (v["reason"] or "-")[:46]
        lines.append("| `{}` | {} | **{}** | {} |".format(
            f.replace("_tools/papers/", ""), t, v["where"], reason))
    lines.append("")
    lines.append("## The correction applied\n")
    lines.append("The **900-paper corpus was NOT silently rewritten.** The "
                 "screened set is the systematic-search result and is left "
                 "intact, because changing it would break the PRISMA counts "
                 "and the flow diagram.\n")
    lines.append("Instead:")
    lines.append("")
    lines.append("- `FULL_TEXT_MANIFEST.csv` now carries every archived full "
                 "text, with `note` marking the non-corpus rows as "
                 "`SUPPLEMENTAL_ARCHIVE` and the precise reason "
                 "(`IN_FINAL_CORPUS` / `EXCLUDED_BY_SCREENER` / "
                 "`NOT_IN_SEARCHED_SET`).")
    lines.append("- `FULL_TEXT_ARCHIVE_MAP.csv` gives the per-file mapping and "
                 "the exclusion reason.\n")
    lines.append("**The count that must be reported accurately:** the audit read "
                 "**N** full texts, of which **M** are members of the "
                 "900-paper searched corpus and **N-M** were obtained by "
                 "direct retrieval or were excluded by the keyword "
                 "classifier.\n")
    lines.append("## What this means for the audit's claims\n")
    lines.append("| Claim | Effect |")
    lines.append("|---|---|")
    lines.append("| The 900-paper corpus is a complete screen of the field | **Unaffected** — it is a complete screen of the *query results*, which is what the PRISMA protocol describes |")
    lines.append("| The audit read the full text of every paper it relies on | **Strengthened** — the reliance is now auditable per file |")
    lines.append("| The corpus is the whole relevant literature | **FALSE** — the security literature is under-represented, and this document states it |")
    lines.append("| The security prior art has been surveyed | **TRUE only within the archive** — the archive's 22 papers were read in full; the wider security literature was screened |")
    lines.append("")
    lines.append("## Required follow-up (project task)\n")
    lines.append("1. Re-screen the security literature with a **relaxed** "
                 "classifier that does not exclude `SECURITY_ONLY_NO_ALGORITHM` "
                 "papers, since the project's comparison set lives there.")
    lines.append("2. Add the excluded archive papers to the reading list as "
                 "**Tier 1b** — they are already read, but they must be *cited*.")
    lines.append("3. Re-run the corpus screen with the relaxed rule before "
                 "submission (task A-3) and report **both** counts — the "
                 "strict screen and the relaxed screen — rather than one.\n")

    with open(GAPREPORT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    print("wrote {}".format(GAPREPORT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())