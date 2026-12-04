#!/usr/bin/env python3
"""Match the archived full texts against the screened corpus.

Some archived papers are UTF-16 encoded and some have non-arXiv filenames, so
matching on identifiers alone is unreliable. This script therefore:

  1. Reads every archived file with encoding detection (utf-8 / utf-16 /
     latin-1 fallback) and extracts its H1 title and any DOI.
  2. Normalises titles (strip punctuation, casefold, collapse whitespace).
  3. Matches corpus records to archive files by, in order:
       a. exact normalised title,
       b. normalised title prefix / containment,
       c. arXiv identifier token,
       d. distinctive-token overlap (Jaccard >= 0.6) for the remaining cases.

It writes a mapping CSV and prints a report. It never modifies the corpus.
"""
from __future__ import annotations

import csv
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir))
AUDIT = os.path.join(ROOT, "11_RESEARCH_FOUNDATION_AUDIT")
DB = os.path.join(AUDIT, "03_LITERATURE_DATABASE")
PAPERS = os.path.join(ROOT, "_tools", "papers")
CORPUS = os.path.join(DB, "FINAL_LITERATURE_SET.csv")
OUT = os.path.join(DB, "FULL_TEXT_ARCHIVE_MAP.csv")

STOP = {
    "a", "an", "the", "of", "for", "and", "or", "in", "on", "to", "with",
    "via", "using", "based", "towards", "toward", "from", "by", "at", "as",
    "is", "are", "be", "its", "it", "we", "our", "this", "that", "can",
    "new", "towards", "under", "over", "into", "when", "how", "what", "why",
}


def read_text(path: str) -> str:
    """Read a file, detecting UTF-16/UTF-8 BOMs and falling back gracefully."""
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


def norm_title(t: str) -> str:
    t = (t or "").lower()
    t = re.sub(r"[^a-z0-9]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def tokens(t: str) -> set:
    return {w for w in norm_title(t).split() if w not in STOP and len(w) > 2}


def extract_title(text: str) -> str:
    """Take the first non-empty markdown H1 line."""
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("# "):
            t = s[2:].strip()
            if t:
                return t
        if s.startswith("#\u200b#") or s.startswith("## "):
            t = s.lstrip("#").lstrip("\u200b").strip()
            if t:
                return t
    # Fall back to the first non-empty line.
    for line in text.splitlines():
        if line.strip():
            return line.strip()[:300]
    return ""


ARXIV_RE = re.compile(r"\b(\d{4}\.\d{4,5})(?:v\d+)?\b")
DOI_RE = re.compile(r"\b(10\.\d{4,9}/[^\s\"'<>\]},]+)")


def norm_doi(d: str) -> str:
    if not d:
        return ""
    d = d.strip().lower()
    d = re.sub(r"^(https?://)?(dx\.)?doi\.org/", "", d)
    d = re.sub(r"^doi:\s*", "", d)
    return d.rstrip(".,;)")


def main() -> int:
    if not os.path.isdir(PAPERS):
        print("ERROR: no papers dir", file=sys.stderr)
        return 1

    archive = []
    for name in sorted(os.listdir(PAPERS)):
        if not name.lower().endswith(".md"):
            continue
        path = os.path.join(PAPERS, name)
        text = read_text(path)
        title = extract_title(text)
        dois = [norm_doi(m.group(1)) for m in DOI_RE.finditer(text[:20000])]
        arxids = sorted(set(ARXIV_RE.findall(name)))
        arxids += sorted(set(ARXIV_RE.findall(title)))
        archive.append({
            "file": os.path.join("_tools", "papers", name).replace("\\", "/"),
            "name": name[:-3],
            "title": title,
            "nt": norm_title(title),
            "tok": tokens(title),
            "dois": [d for d in dois if d],
            "arxids": sorted(set(arxids)),
        })

    with open(CORPUS, newline="", encoding="utf-8") as fh:
        records = list(csv.DictReader(fh))

    by_title = {}
    by_doi = {}
    by_arxiv = {}
    for a in archive:
        by_title.setdefault(a["nt"], a)
        for d in a["dois"]:
            by_doi.setdefault(d, a)
        for x in a["arxids"]:
            by_arxiv.setdefault(x, a)

    matched = {}
    how = defaultdict(int)
    unmatched_corpus = []
    for rec in records:
        title = (rec.get("title") or "").strip()
        nt = norm_title(title)
        tok = tokens(title)
        hit = None
        method = None

        if nt and nt in by_title:
            hit, method = by_title[nt], "exact_title"
        else:
            doi = norm_doi(rec.get("doi", ""))
            if doi and doi in by_doi:
                hit, method = by_doi[doi], "doi"
        if hit is None:
            ax = str(rec.get("arxiv_id") or "").strip()
            bare = re.sub(r"v\d+$", "", ax)
            if bare and bare in by_arxiv:
                hit, method = by_arxiv[bare], "arxiv_id"
        if hit is None and nt:
            # containment: archive title contains the corpus title or vice versa
            for a in archive:
                if len(a["nt"]) > 25 and (nt in a["nt"] or a["nt"] in nt):
                    hit, method = a, "title_containment"
                    break
        if hit is None and tok:
            best, best_j = None, 0.0
            for a in archive:
                inter = len(tok & a["tok"])
                if not inter:
                    continue
                j = inter / len(tok | a["tok"])
                if j > best_j:
                    best, best_j = a, j
            if best is not None and best_j >= 0.55:
                hit, method = best, "token_jaccard_{:.2f}".format(best_j)

        if hit is not None:
            key = (rec.get("title"), rec.get("doi"), rec.get("arxiv_id"))
            matched[key] = {"file": hit["file"], "method": method,
                            "archive_title": hit["title"]}
            how[method.split("_")[0] if method.startswith("token") else method] += 1
        else:
            unmatched_corpus.append(title)

    # Report archive files that matched nothing.
    used_files = {v["file"] for v in matched.values()}
    orphan_archive = [a for a in archive if a["file"] not in used_files]

    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["corpus_title", "corpus_doi", "corpus_arxiv_id",
                    "archive_file", "archive_title", "match_method"])
        for (t, d, a), v in matched.items():
            w.writerow([t, d, a, v["file"], v["archive_title"], v["method"]])

    print("archive files      : {}".format(len(archive)))
    print("corpus records     : {}".format(len(records)))
    print("corpus matched     : {}".format(len(matched)))
    print("corpus unmatched   : {}".format(len(unmatched_corpus)))
    print("archive orphans    : {}".format(len(orphan_archive)))
    print("\nmatch methods:")
    for m, n in sorted(how.items(), key=lambda kv: -kv[1]):
        print("  {:18s} {}".format(m, n))
    if orphan_archive:
        print("\narchive files with no corpus match (these are still local full texts):")
        for a in orphan_archive:
            print("  - {}  :: {}".format(a["file"], a["title"][:70]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())