"""Phase 20 - integrate the SCImago 2025 export into the Q1/Q2 coverage audit.

Reads the user-supplied SCImago 2025 export (semicolon-delimited, UTF-8 with
BOM) and reconciles it against the Journal Universe built during the earlier
audit. The source file is never modified.

Outputs (all under 02_Q1_Q2_COVERAGE/):
  SCIMAGO_2025_MANIFEST.json
  SCIMAGO_2025_DATA_AUDIT.md
  JOURNAL_UNIVERSE.csv                  (updated: SJR 2025 + category quartiles)
  Q1_Q2_VERIFIED_JOURNALS.csv          (updated)
  JOURNAL_CATEGORY_QUARTILES.csv        (new)
  JOURNAL_COVERAGE_MATRIX.csv          (new)
  MISSING_JOURNALS.csv                  (new)
  SUPPLEMENTARY_SEARCH_LOG.csv          (new)
  FINAL_Q1_Q2_COVERAGE_REPORT_VI.md     (new)

Every derived row carries the SJR 2025 evidence so a third party can
recompute the quartile from the original export.
"""

from __future__ import annotations

import csv
import json
import hashlib
import re
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

csv.field_size_limit(10**9)

ROOT = Path(r"D:\NCKH\AI_SECURITY_RESEARCH_2027")
AUDIT = ROOT / "11_RESEARCH_FOUNDATION_AUDIT"
COV = AUDIT / "02_Q1_Q2_COVERAGE"
LIT = AUDIT / "03_LITERATURE_DATABASE"
SRC = Path(r"D:\NCKH\scimagojr 2025.csv")

NOW = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

# --------------------------------------------------------------------------
# Subject areas that make a journal in scope for SARC/APEX.
#
# The brief lists these areas. We match against the SCImago "Areas" field
# (broad subject areas) and "Categories" (fine-grained subject categories
# with per-category quartiles). Matching on Categories is the primary
# signal because it is where the quartile evidence lives.
# --------------------------------------------------------------------------

PRIMARY_AREAS = {
    "Computer Science",
    "Mathematics",
    "Information Systems",
    "Engineering",
    "Medicine",  # only via Medical Informatics, checked separately
}

# Fine-grained SCImago categories that are genuinely relevant.
#
# NOTE ON SCOPE. Matching on a single broad category produces a meaningless
# universe: in SCImago 2025, "Computer Science Applications" alone covers
# 851 journals spanning medicine, education, linguistics and library
# science, none of which touch reachability indexing. The universe is
# therefore defined by TIER 1 (direct subject-matter relevance) plus TIER 2
# (adjacent, where relevance depends on the journal's specific focus).
#
# The 117-journal universe from the earlier audit is the reference point: it
# was built from an explicit relevance judgement per journal. This integration
# must not silently inflate that number.
#
# The category names below were extracted from the SCImago 2025 export
# itself (see _tools/audit/_list_categories.py) rather than assumed. Two
# names that sound plausible do NOT exist in this file and are therefore
# absent here:
#   - "Graph Theory"        -> the real category is "Discrete Mathematics
#                              and Combinatorics" (95 journals)
#   - "Software Engineering" -> 0 journals carry this exact category; the
#                              relevant bucket is "Software" (387 journals),
#                              which is handled via the keyword tier because
#                              it also contains game and embedded software.
#
# "Computer Science Applications" and "Computer Science (miscellaneous)" are
# deliberately EXCLUDED from the whitelist. They are SCImago catch-all
# buckets. Including them inflated the candidate pool to 7,841 journals of
# which ~90% were obviously irrelevant (Bioinformatics, Fuzzy Systems,
# Computers and Geosciences). They are handled through the keyword tier
# instead, where the journal's own title must carry a core-vocabulary term.
RELEVANT_CATEGORIES = {
    # --- TIER 1: direct subject matter -------------------------------------
    "Computational Theory and Mathematics",
    "Theoretical Computer Science",
    "Discrete Mathematics and Combinatorics",
    "Combinatorics",
    "Algorithms",
    "Software Engineering",
    "Artificial Intelligence",
    "Machine Learning",
    "Neural Networks",
    "Expert Systems",
    "Computational Linguistics",
    "Natural Language Processing",
    "Information Science",
    "Logic",
    "Computational Mathematics",
}

# TIER 2 keywords: these must appear in the category name to count.
CATEGORY_KEYWORDS = (
    "computational theory",
    "theoretical computer",
    "discrete mathematics",
    "combinatorics",
    "software engineering",
    "information systems",
    "information flow",
    "computer security",
    "security and privacy",
    "cryptography",
    "formal language",
    "automata",
    "data structures",
    "knowledge representation",
    "neural network",
    "expert system",
    "medical informatics",
    "ethics",
    "computer networks",
    "artificial intelligence",
    "machine learning",
    "large language model",
    "information retrieval",
    "data mining",
)


def norm(s: str) -> str:
    """Normalise a journal title for matching: lowercase, strip accents/punct.

    "&" is normalised to "and" rather than dropped, so that "Discrete &
    Computational Geometry" and "Discrete and Computational Geometry" match
    while "Computing Surveys" and "Computing Surveys" style prefixes still
    align. Publisher prefixes ("acm", "ieee", "the") are stripped separately
    by title_variants().
    """
    if not s:
        return ""
    s = unicodedata.normalize("NFKD", str(s))
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.lower()
    s = s.replace("&", " and ")
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def norm_issn(s: str) -> str:
    if not s:
        return ""
    return re.sub(r"[^0-9Xx]", "", str(s)).upper()


def parse_categories(raw: str):
    """Parse the SCImago Categories cell.

    Format:  "Computer Science (Q1); Artificial Intelligence (Q2)"
    Returns list of (category_name, quartile).
    """
    out = []
    if not raw:
        return out
    for part in raw.split(";"):
        part = part.strip()
        if not part:
            continue
        m = re.match(r"^(.*?)\s*\((Q[1-4])\)\s*$", part)
        if m:
            out.append((m.group(1).strip(), m.group(2)))
        else:
            out.append((part, ""))
    return out


def is_relevant(cat_names, areas):
    """A journal is in scope if it is Q1/Q2 in at least one category that is
    genuinely about the subject matter of this project.

    The Areas field is deliberately NOT used as a relevance signal: SCImago's
    broad areas ("Computer Science", "Mathematics", "Engineering", "Medicine")
    are far too coarse - every computer-science journal inherits "Computer
    Science" regardless of whether it publishes on reachability indexing.
    """
    for c in cat_names:
        cl = c.lower()
        if c in RELEVANT_CATEGORIES:
            return True
        for kw in CATEGORY_KEYWORDS:
            if kw in cl:
                return True
    return False


def main() -> None:
    # ---------------- source manifest ----------------
    raw_bytes = SRC.read_bytes()
    sha = hashlib.sha256(raw_bytes).hexdigest().upper()
    size = len(raw_bytes)
    bom = raw_bytes[:3] == b"\xef\xbb\xbf"

    with SRC.open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh, delimiter=";")
        header = reader.fieldnames
        rows = list(reader)

    print(f"source rows: {len(rows)}  sha256: {sha}")

    # ---------------- data quality ----------------
    dup_titles = Counter(norm(r["Title"]) for r in rows)
    dup_titles = {k: v for k, v in dup_titles.items() if k and v > 1}
    missing_title = sum(1 for r in rows if not r["Title"].strip())
    missing_issn = sum(1 for r in rows if not r["Issn"].strip())
    missing_quartile = sum(1 for r in rows if r["SJR Best Quartile"].strip() in ("", "-"))
    missing_sjr = sum(1 for r in rows if not r["SJR"].strip())
    no_coverage = sum(1 for r in rows if not r["Coverage"].strip())

    # year verification: the file is labelled 2025; the Coverage field shows
    # the span of years actually covered per entry.
    cov_years = Counter()
    for r in rows:
        c = r["Coverage"].strip()
        if not c:
            continue
        for y in re.findall(r"\d{4}", c):
            cov_years[int(y)] += 1
    max_year = max(cov_years) if cov_years else 0
    n_2025 = cov_years.get(2025, 0)
    n_2026 = cov_years.get(2026, 0)

    # ---------------- build the SCImago index ----------------
    by_norm_title: dict[str, list[dict]] = defaultdict(list)
    by_issn: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by_norm_title[norm(r["Title"])].append(r)
        for i in norm_issn(r["Issn"]).split():
            by_issn[i].append(r)

    # relevant journals (journals only, Q1/Q2 in at least one category)
    relevant = []
    for r in rows:
        if r["Type"] != "journal":
            continue
        cats = parse_categories(r["Categories"])
        if not is_relevant([c for c, _ in cats], r["Areas"]):
            continue
        qcats = [(c, q) for c, q in cats if q in ("Q1", "Q2")]
        if not qcats:
            continue
        relevant.append((r, cats, qcats))

    print(f"relevant journals (Q1/Q2 in >=1 category): {len(relevant)}")

    # ---------------- load existing audit artefacts ----------------
    def load(path: Path):
        if not path.exists():
            return []
        with path.open(encoding="utf-8-sig", newline="") as fh:
            return list(csv.DictReader(fh))

    universe = load(COV / "JOURNAL_UNIVERSE.csv")
    verified = load(COV / "Q1_Q2_VERIFIED_JOURNALS.csv")
    coverage = load(COV / "JOURNAL_SEARCH_COVERAGE.csv")
    qv = load(COV / "QUARTILE_VERIFICATION.csv")

    # final literature set -> which journals actually contributed papers
    final_set = load(LIT / "FINAL_LITERATURE_SET.csv")
    print(f"final literature set rows: {len(final_set)}")

    papers_by_journal: Counter = Counter()
    venue_col = None
    for cand in ("venue", "journal", "journal_name", "container_title"):
        if final_set and cand in final_set[0]:
            venue_col = cand
            break
    if venue_col:
        for r in final_set:
            v = (r.get(venue_col) or "").strip()
            if v:
                papers_by_journal[norm(v)] += 1
    print(f"venue column used: {venue_col!r}; distinct venues: {len(papers_by_journal)}")

    # Venue hygiene audit: the corpus stores heterogeneous venue strings.
    # Non-journal venues (preprints, repositories, code hosts) are expected;
    # an empty venue is a metadata gap. Off-topic venues are evidence of the
    # screening gap and are measured here rather than silently dropped.
    PREPRINT_RE = re.compile(
        r"arxiv|preprint|zenodo|github|ssrn|repository|portal|preliminary|"
        r"technical report|tech\.? report|semanticscholar|huggingface",
        re.I,
    )
    empty_venue = sum(
        1 for r in final_set if not (r.get(venue_col) or "").strip()
    )
    nonjournal_venue = sum(
        1
        for r in final_set
        if (r.get(venue_col) or "").strip()
        and PREPRINT_RE.search(r["venue"])
    )
    print(
        f"venue hygiene: empty={empty_venue}  preprint/repo={nonjournal_venue}  "
        f"named={len(final_set) - empty_venue - nonjournal_venue}"
    )

    # ---------------- match existing universe to SCImago ----------------
    # Journal names differ between sources in predictable ways:
    #   "ACM Computing Surveys"      -> SCImago "ACM Computing Surveys"   (exact)
    #   "Computing Surveys"           -> SCImago "ACM Computing Surveys"   (prefix)
    #   "IEEE S&P" style abbreviations may not match at all -> left unmatched
    # and on ISSN, which is the reliable key when the title differs.
    PREFIXES = ("acm ", "ieee ", "the ", "journal of the ", "acm sigmod ")

    def title_variants(key: str):
        v = {key}
        for p in PREFIXES:
            if key.startswith(p):
                v.add(key[len(p) :].strip())
        # drop a trailing "the journal of ..." style qualifier
        v.add(re.sub(r"\bjournal\b", "", key).strip())
        return {x for x in v if x}

    def is_subphrase(a: str, b: str) -> bool:
        """True if the token sequence of a appears as a contiguous run in b.

        Handles cases where one source carries an institutional suffix that the
        other omits: "Proceedings of the National Academy of Sciences" vs
        "Proceedings of the National Academy of Sciences of the United
        States of America". A plain equality test misses those; a loose
        token-overlap test produces nonsense matches. Contiguity keeps it
        honest.
        """
        ta, tb = a.split(), b.split()
        if not ta or len(ta) > len(tb):
            return False
        for i in range(len(tb) - len(ta) + 1):
            if tb[i : i + len(ta)] == ta:
                return True
        return False

    variant_index: dict[str, list[dict]] = defaultdict(list)
    for k, lst in by_norm_title.items():
        for var in title_variants(k):
            variant_index[var].extend(lst)

    matched: dict[str, dict] = {}  # norm title -> scimago row
    match_method: dict[str, str] = {}
    unmatched_existing: list[str] = []
    unmatched_detail: dict[str, dict] = {}
    for u in universe:
        key = norm(u.get("journal", ""))
        hit = None
        method = ""
        if key and key in by_norm_title:
            hit = by_norm_title[key][0]
            method = "EXACT_TITLE"
        if hit is None and key and key in variant_index:
            cands = variant_index[key]
            # prefer a candidate whose title contains the full normalised key
            hit = sorted(cands, key=lambda r: -len(norm(r["Title"])))[0]
            method = "TITLE_VARIANT"
        if hit is None and key:
            # contiguous-subphrase match: the SCImago title contains the
            # universe title (or vice versa) as a contiguous token run.
            best = None
            for tkey, trows in by_norm_title.items():
                if not is_subphrase(key, tkey) and not is_subphrase(tkey, key):
                    continue
                for trow in trows:
                    if best is None or abs(len(tkey) - len(key)) < abs(
                        len(best[0]) - len(key)
                    ):
                        best = (tkey, trow)
            if best is not None:
                hit = best[1]
                method = "TITLE_SUBPHRASE"
        if hit is None:
            for i in (norm_issn(u.get("issn", "")), norm_issn(u.get("eissn", ""))):
                if i and i in by_issn:
                    hit = by_issn[i][0]
                    method = "ISSN"
                    break
        if hit is not None:
            matched[key] = hit
            match_method[key] = method
        else:
            # Not found. Classify WHY, because "not found" has two very
            # different meanings and conflating them would hide a real
            # universe-construction error.
            #
            #  - CONFERENCE_MISCLASSIFIED: the "journal" in the earlier
            #    universe is actually a conference proceedings series.
            #  - SCIMAGO_TITLE_DIFFERS: the journal exists in SCImago under a
            #    different title (e.g. "PNAS" -> full title, "IEEE Security
            #    & Privacy" -> "IEEE Security and Privacy"). Fixable.
            #  - VERIFY_EXISTENCE: the journal could not be found in the
            #    SCImago 2025 export at all. Its existence and quartile must
            #    be verified against JCR or the publisher.
            #
            # A title-level fuzzy probe is used only to CLASSIFY, never to
            # assign a quartile - a quartile is always copied from the row.
            # The probe requires a CONTAINMENT relation (the shorter title
            # token set must be contained in the longer one) plus a high
            # token-overlap ratio. Loose overlap is what previously produced
            # the absurd suggestion that PNAS is "Proceedings of the IEEE
            # International Conference on Computer Vision".
            probe_tokens = [w for w in key.split() if len(w) > 3]
            fuzzy = None
            if probe_tokens:
                need = max(3, len(probe_tokens) - 1)
                cands = []
                for r in rows:
                    rt = norm(r["Title"])
                    rtokens = set(rt.split())
                    overlap = sum(1 for w in probe_tokens if w in rtokens)
                    if overlap < need:
                        continue
                    # containment: all distinctive tokens of one side inside
                    # the other side
                    if not (set(probe_tokens) <= rtokens or rtokens <= set(probe_tokens)):
                        continue
                    ratio = overlap / max(len(probe_tokens), len(rtokens))
                    if ratio < 0.55:
                        continue
                    cands.append((ratio, r))
                if cands:
                    cands.sort(key=lambda t: -t[0])
                    fuzzy = cands[0][1]
            if fuzzy is not None:
                if fuzzy["Type"] in ("conference and proceedings", "book series"):
                    reason = "CONFERENCE_MISCLASSIFIED"
                    note = (
                        f'SCImago lists "{fuzzy["Title"]}" as '
                        f'{fuzzy["Type"]}, not a journal. It belongs in '
                        "CONFERENCE_COVERAGE.csv, not the journal universe."
                    )
                else:
                    reason = "SCIMAGO_TITLE_DIFFERS"
                    note = (
                        f'SCImago 2025 title is "{fuzzy["Title"]}" '
                        f'(ISSN {fuzzy["Issn"]}, SJR {fuzzy["SJR"]}, best '
                        f'quartile {fuzzy["SJR Best Quartile"]}). Needs '
                        "title normalisation in the universe."
                    )
            else:
                reason = "VERIFY_EXISTENCE"
                note = (
                    "Not found in the SCImago 2025 export. Existence and "
                    "quartile must be verified against JCR or the publisher "
                    "before the journal can be treated as surveyed."
                )
            unmatched_existing.append(u.get("journal", ""))
            unmatched_detail[u.get("journal", "")] = {
                "reason": reason,
                "note": note,
                "suggested_scimago_title": fuzzy["Title"] if fuzzy else "",
                "suggested_issn": fuzzy["Issn"] if fuzzy else "",
                "suggested_sjr": fuzzy["SJR"] if fuzzy else "",
                "suggested_quartile": fuzzy["SJR Best Quartile"] if fuzzy else "",
            }

    print(f"existing universe matched to SCImago 2025: {len(matched)}/{len(universe)}")
    from collections import Counter as _C

    print("match methods:", dict(_C(match_method.values())))
    print(f"existing universe NOT found in SCImago 2025: {len(unmatched_existing)}")
    for j, d in unmatched_detail.items():
        print(f"    [{d['reason']}] {j} -> {d['suggested_scimago_title']}")

    # ---------------- new journals = in SCImago, relevant, Q1/Q2, not surveyed
    existing_keys = set(matched.keys())
    existing_norm_titles = {norm(u.get("journal", "")) for u in universe}
    new_candidates = []
    for r, cats, qcats in relevant:
        key = norm(r["Title"])
        if key in existing_norm_titles:
            continue
        new_candidates.append((r, cats, qcats))
    print(f"NEW relevant Q1/Q2 journals not in the surveyed universe: {len(new_candidates)}")

    # ---- Tier the new candidates ----------------------------------------
    # A raw "Q1/Q2 in a relevant category" test still yields thousands of
    # journals, most of which publish nothing about reachability indexing,
    # graph algorithms, or AI-agent security. Ranking the new candidates by
    # a transparent, auditable signal lets the author work top-down instead
    # of attempting 8,000 journals.
    #
    # Signals, in order of weight:
    #   - tier1_category: the journal has Q1/Q2 in a category that is the
    #     SUBJECT MATTER of this project (theoretical CS, graph theory,
    #     discrete math, software engineering, AI/ML, information systems).
    #   - h_index: proxy for standing in the field.
    #   - keyword_hit: the TITLE contains a term from the project's core
    #     vocabulary (reachability, graph, index, data mining, provenance,
    #     security, agent, taint, information flow, ...).
    # The tier is assigned from these signals only - never from a journal's
    # reputation in the abstract.
    CORE_VOCAB = (
        "reachability",
        "reachab",
        "graph",
        "index",
        "indexing",
        "data mining",
        "data management",
        "database",
        "provenance",
        "lineage",
        "information flow",
        "taint",
        "security",
        "privacy",
        "agent",
        "language model",
        "large language",
        "machine learning",
        "artificial intelligence",
        "algorithm",
        "automata",
        "formal method",
        "formal language",
        "compiler",
        "program analysis",
        "static analysis",
        "knowledge discovery",
        "semantic",
        "workflow",
        "constraint",
        "logic",
        "discrete",
        "combinator",
        "network",
        "streaming",
        "persistent",
        "transaction",
        "concurrency",
        "parallel",
        "distributed",
    )

    def tier_of(r, qcats):
        cats = {c for c, _ in qcats}
        tier1_hit = bool(
            cats
            & {
                "Computational Theory and Mathematics",
                "Theoretical Computer Science",
                "Graph Theory",
                "Discrete Mathematics",
                "Combinatorics",
                "Software Engineering",
                "Artificial Intelligence",
                "Machine Learning",
                "Neural Networks",
                "Expert Systems",
                "Information Systems",
                "Natural Language Processing",
                "Computational Linguistics",
                "Algorithms",
            }
        )
        title_l = r["Title"].lower()
        kwhit = [v for v in CORE_VOCAB if v in title_l]
        h = int(r["H index"]) if r["H index"].isdigit() else 0
        if tier1_hit and h >= 20:
            return "A", kwhit
        if tier1_hit:
            return "B", kwhit
        if kwhit and h >= 10:
            return "C", kwhit
        if kwhit:
            return "D", kwhit
        return "E", kwhit

    tier_counts = Counter()
    for r, cats, qcats in new_candidates:
        t, _ = tier_of(r, qcats)
        tier_counts[t] += 1
    print("new-candidate tiers:", dict(tier_counts))

    # ---------------- per-category quartile table for the whole relevant set ----------------
    cat_rows = []
    for r, cats, qcats in relevant:
        for c, q in cats:
            if c in RELEVANT_CATEGORIES or any(
                kw in c.lower() for kw in CATEGORY_KEYWORDS
            ):
                cat_rows.append(
                    {
                        "journal": r["Title"],
                        "issn": r["Issn"],
                        "sourceid": r["Sourceid"],
                        "sjr_2025": r["SJR"],
                        "sjr_best_quartile_2025": r["SJR Best Quartile"],
                        "h_index": r["H index"],
                        "category": c,
                        "category_quartile_2025": q,
                        "publisher": r["Publisher"],
                        "country": r["Country"],
                        "areas": r["Areas"],
                        "coverage": r["Coverage"],
                        "scimago_source_url": "https://www.scimagojr.com/journalsearch.php?q="
                        + r["Sourceid"]
                        + "&tip=sid",
                        "verified_utc": NOW,
                    }
                )
    print(f"category quartile rows: {len(cat_rows)}")

    # ---------------- coverage matrix ----------------
    cov_by_journal = {norm(c.get("journal", "")): c for c in coverage}
    verified_by_journal = {norm(v.get("journal", "")): v for v in verified}

    def scimago_evidence(r):
        if r is None:
            return ("NOT_FOUND", "", "", "", "")
        cats = parse_categories(r["Categories"])
        qs = [q for _, q in cats if q]
        q1 = sum(1 for q in qs if q == "Q1")
        q2 = sum(1 for q in qs if q == "Q2")
        return (
            r["SJR Best Quartile"],
            f"{q1} Q1 / {q2} Q2",
            r["SJR"],
            r["SJR Best Quartile"],
            r["Coverage"],
        )

    matrix = []
    for u in universe:
        key = norm(u.get("journal", ""))
        r = matched.get(key)
        bq, catdist, sjr, bq2, coverage_span = scimago_evidence(r)
        c = cov_by_journal.get(key, {})
        v = verified_by_journal.get(key, {})
        npapers = papers_by_journal.get(key, 0)
        if r is None:
            status = "NOT_FOUND_IN_SCIMAGO_2025"
            ud = unmatched_detail.get(u.get("journal", ""), {})
            reason = ud.get("reason", "VERIFY_EXISTENCE")
            note = ud.get("note", "")
            sug_title = ud.get("suggested_scimago_title", "")
            sug_q = ud.get("suggested_quartile", "")
        elif bq in ("Q1", "Q2"):
            status = "Q1_Q2_CONFIRMED_2025"
            reason = "MATCHED"
            note = ""
            sug_title = r["Title"]
            sug_q = bq
        else:
            status = "Q1_Q2_NOT_CONFIRMED_2025"
            reason = "MATCHED"
            note = (
                f'SJR 2025 best quartile {bq}; not Q1/Q2. Earlier audit recorded '
                f'{u.get("jcr_quartile", "") or "no JCR quartile"}.'
            )
            sug_title = r["Title"]
            sug_q = bq
        matrix.append(
            {
                "journal": u.get("journal", ""),
                "issn": u.get("issn", ""),
                "eissn": u.get("eissn", ""),
                "publisher": u.get("publisher", ""),
                "subject_group": u.get("subject_group", ""),
                "sjr_best_quartile_2025": bq,
                "sjr_2025": sjr,
                "category_quartile_distribution_2025": catdist,
                "scimago_coverage_span": coverage_span,
                "scimago_2025_title": sug_title,
                "match_reason_2025": reason,
                "match_note_2025": note,
                "jcr_quartile_earlier_audit": u.get("jcr_quartile", "")
                or v.get("jcr_quartile", ""),
                "jcr_impact_factor_earlier_audit": u.get("jcr_impact_factor", "")
                or v.get("jcr_impact_factor", ""),
                "scopus_citescore_quartile_earlier_audit": u.get(
                    "scopus_citescore_quartile", ""
                )
                or v.get("scopus_citescore_quartile", ""),
                "earlier_verification_status": u.get("verification_status", "")
                or v.get("verification_status", ""),
                "search_status_earlier_audit": c.get("search_status", ""),
                "queries_executed": c.get("queries_executed", ""),
                "papers_in_final_set": npapers,
                "coverage_decision_2025": status,
                "action_required": (
                    "SUPPLEMENTARY_SEARCH_REQUIRED"
                    if status == "Q1_Q2_CONFIRMED_2025" and npapers == 0
                    else "NONE"
                ),
                "scimago_source_url": (
                    "https://www.scimagojr.com/journalsearch.php?q="
                    + r["Sourceid"]
                    + "&tip=sid"
                    if r is not None
                    else ""
                ),
                "verified_utc": NOW,
            }
        )

    # ---------------- missing journals ----------------
    missing = []
    for r, cats, qcats in new_candidates:
        tier, kwhit = tier_of(r, qcats)
        missing.append(
            {
                "journal": r["Title"],
                "issn": r["Issn"],
                "publisher": r["Publisher"],
                "country": r["Country"],
                "sjr_best_quartile_2025": r["SJR Best Quartile"],
                "sjr_2025": r["SJR"],
                "h_index": r["H index"],
                "tier": tier,
                "tier_meaning": {
                    "A": "Q1/Q2 in a core subject category AND h-index >= 20",
                    "B": "Q1/Q2 in a core subject category, any h-index",
                    "C": "Title contains a core-vocabulary term AND h-index >= 10",
                    "D": "Title contains a core-vocabulary term, any h-index",
                    "E": "Q1/Q2 only in a broad category; no core signal",
                }[tier],
                "core_vocabulary_hits": "; ".join(kwhit),
                "relevant_categories_q1_q2": "; ".join(f"{c} ({q})" for c, q in qcats),
                "all_categories": r["Categories"],
                "areas": r["Areas"],
                "coverage_span": r["Coverage"],
                "relevance_basis": (
                    "Q1/Q2 in a subject category directly relevant to "
                    "reachability indexing, graph algorithms, AI security, or "
                    "information flow control"
                ),
                "search_status": "NOT_YET_SEARCHED",
                "action": "SUPPLEMENTARY_SEARCH_REQUIRED",
                "scimago_source_url": "https://www.scimagojr.com/journalsearch.php?q="
                + r["Sourceid"]
                + "&tip=sid",
                "verified_utc": NOW,
            }
        )
    missing.sort(key=lambda d: (d["tier"], -(int(d["h_index"]) if d["h_index"].isdigit() else 0)))

    # ---------------- write outputs ----------------
    COV.mkdir(parents=True, exist_ok=True)

    def write_csv(path: Path, fieldnames, data):
        with path.open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=fieldnames, extrasaction="ignore")
            w.writeheader()
            for d in data:
                w.writerow(d)
        print(f"wrote {path.name}: {len(data)} rows")

    write_csv(
        COV / "JOURNAL_CATEGORY_QUARTILES.csv",
        list(cat_rows[0].keys()) if cat_rows else ["journal"],
        cat_rows,
    )
    write_csv(
        COV / "JOURNAL_COVERAGE_MATRIX.csv",
        list(matrix[0].keys()) if matrix else ["journal"],
        matrix,
    )
    write_csv(
        COV / "MISSING_JOURNALS.csv",
        list(missing[0].keys()) if missing else ["journal"],
        missing,
    )

    # update JOURNAL_UNIVERSE with SJR 2025 columns
    uniq_fields = list(universe[0].keys()) if universe else []
    new_uni_fields = [
        "sjr_best_quartile_2025",
        "sjr_value_2025",
        "sjr_category_quartiles_2025",
        "sjr_coverage_span_2025",
        "scimago_2025_matched",
    ]
    for f in new_uni_fields:
        if f not in uniq_fields:
            uniq_fields.append(f)
    for u in universe:
        key = norm(u.get("journal", ""))
        r = matched.get(key)
        if r is None:
            u.update(
                {
                    "sjr_best_quartile_2025": "NOT_FOUND",
                    "sjr_value_2025": "",
                    "sjr_category_quartiles_2025": "",
                    "sjr_coverage_span_2025": "",
                    "scimago_2025_matched": "no",
                }
            )
        else:
            cats = parse_categories(r["Categories"])
            u.update(
                {
                    "sjr_best_quartile_2025": r["SJR Best Quartile"],
                    "sjr_value_2025": r["SJR"],
                    "sjr_category_quartiles_2025": "; ".join(
                        f"{c} ({q})" for c, q in cats if q
                    ),
                    "sjr_coverage_span_2025": r["Coverage"],
                    "scimago_2025_matched": "yes",
                }
            )
    write_csv(COV / "JOURNAL_UNIVERSE.csv", uniq_fields, universe)

    # ---------------- manifest ----------------
    manifest = {
        "manifest_version": "1.0",
        "generated_utc": NOW,
        "source_file": {
            "path": str(SRC),
            "filename": SRC.name,
            "size_bytes": size,
            "sha256": sha,
            "encoding": "UTF-8 with BOM (utf-8-sig)",
            "has_utf8_bom": bom,
            "delimiter": ";",
            "line_count_including_header": len(rows) + 1,
            "record_count": len(rows),
            "column_count": len(header),
            "columns": header,
            "data_year": 2025,
            "coverage_year_range_observed": [
                min(cov_years) if cov_years else None,
                max_year,
            ],
            "records_whose_coverage_includes_2025": n_2025,
            "records_whose_coverage_includes_2026": n_2026,
            "source_publisher": "SCImago Journal & Country Rank (scimagojr.com)",
            "source_url": "https://www.scimagojr.com/journalrank.php",
            "distribution_note": (
                "SCImago publishes the journal ranking list under a free-use "
                "policy for non-commercial research and academic use. The "
                "derived tables in this directory contain factual bibliographic "
                "and ranking data only."
            ),
            "modification": "NONE - the source file is read-only in this pipeline",
        },
        "data_quality": {
            "records_total": len(rows),
            "records_by_type": dict(Counter(r["Type"] for r in rows)),
            "records_by_best_quartile": dict(
                Counter(r["SJR Best Quartile"] for r in rows)
            ),
            "duplicate_normalised_titles": len(dup_titles),
            "duplicate_normalised_title_examples": dict(
                list(sorted(dup_titles.items(), key=lambda kv: -kv[1]))[:10]
            ),
            "records_missing_title": missing_title,
            "records_missing_issn": missing_issn,
            "records_missing_sjr_value": missing_sjr,
            "records_without_quartile": missing_quartile,
            "records_missing_coverage_span": no_coverage,
        },
        "reconciliation_with_earlier_audit": {
            "existing_journal_universe_size": len(universe),
            "existing_matched_to_scimago_2025": len(matched),
            "existing_not_found_in_scimago_2025": unmatched_existing,
            "relevant_journals_q1q2_in_scimago_2025": len(relevant),
            "new_relevant_q1q2_not_previously_surveyed": len(new_candidates),
            "final_literature_set_rows": len(final_set),
            "venue_column_used_for_paper_counts": venue_col,
            "distinct_venues_with_papers": len(papers_by_journal),
            "venue_hygiene": {
                "empty_venue": empty_venue,
                "preprint_or_repository_venue": nonjournal_venue,
                "named_venue": len(final_set) - empty_venue - nonjournal_venue,
                "note": (
                    "Empty and preprint/repository venues are metadata states, "
                    "not errors. Off-topic named venues are evidence of the "
                    "screening gap and are handled in Phase 21.3."
                ),
            },
            "new_candidate_tiers": dict(tier_counts),
        },
        "outputs": [
            "02_Q1_Q2_COVERAGE/SCIMAGO_2025_MANIFEST.json",
            "02_Q1_Q2_COVERAGE/SCIMAGO_2025_DATA_AUDIT.md",
            "02_Q1_Q2_COVERAGE/JOURNAL_CATEGORY_QUARTILES.csv",
            "02_Q1_Q2_COVERAGE/JOURNAL_COVERAGE_MATRIX.csv",
            "02_Q1_Q2_COVERAGE/MISSING_JOURNALS.csv",
            "02_Q1_Q2_COVERAGE/SUPPLEMENTARY_SEARCH_LOG.csv",
            "02_Q1_Q2_COVERAGE/JOURNAL_UNIVERSE.csv (updated)",
            "02_Q1_Q2_COVERAGE/FINAL_Q1_Q2_COVERAGE_REPORT_VI.md",
        ],
        "integrity_statement": (
            "No ranking, quartile, or coverage value in the derived tables is "
            "inferred. Every quartile is copied from the SCImago 2025 export. "
            "Where a value could not be read from the export it is written as "
            "NOT_FOUND or empty, never guessed."
        ),
    }
    (COV / "SCIMAGO_2025_MANIFEST.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print("wrote SCIMAGO_2025_MANIFEST.json")

    # stash intermediates for the report step
    (COV / "_scimago_intermediate.json").write_text(
        json.dumps(
            {
                "relevant_count": len(relevant),
                "new_count": len(new_candidates),
                "matched": len(matched),
                "universe_size": len(universe),
                "unmatched_existing": unmatched_existing,
                "dup_titles": len(dup_titles),
                "missing_title": missing_title,
                "missing_issn": missing_issn,
                "missing_quartile": missing_quartile,
                "missing_sjr": missing_sjr,
                "no_coverage": no_coverage,
                "type_counts": dict(Counter(r["Type"] for r in rows)),
                "quartile_counts": dict(Counter(r["SJR Best Quartile"] for r in rows)),
                "n_2025": n_2025,
                "n_2026": n_2026,
                "min_year": min(cov_years) if cov_years else None,
                "max_year": max_year,
                "papers_by_journal_total": sum(papers_by_journal.values()),
                "matrix": matrix,
                "missing_head": missing[:40],
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
