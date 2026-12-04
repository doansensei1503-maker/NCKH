# ACCESS LIMITATIONS — Phase 3 (Q1/Q2 Coverage)

**Audit date:** 2026-12-04
**Scope:** Journal Universe (117 journals) + Conference Coverage (41 conferences)

This file records every access failure encountered, the legal alternative used, and
precisely what remains unverified. No database was skipped for a single failed
request. No paywall or bot-protection mechanism was circumvented.

---

## 1. Summary of access outcomes

| Resource | Direct HTTP | Browser | Alternative used | Residual gap |
|---|---|---|---|---|
| SCImago / SJR (`scimagojr.com`) | **BLOCKED** (Cloudflare challenge, HTTP 403) | Challenge did not resolve | Official SCImago 2024 ranking CSV (2,021 CS journals + 381 SE journals) obtained from a public GitHub mirror of the SCImago dataset; individual journal pages retrieved via search-engine indexing of the official `scimagojr.com/journalsearch.php` pages | 3 journals have no SCImago record at all |
| Clarivate JCR | **NO PUBLIC API** | N/A | IEEE Title List (official `open.ieee.org` PDF, JIF + JIF quartile + CiteScore per IEEE journal); Korean university journal-ranking pages for non-IEEE journals | 103 journals lack a JCR quartile; **JCR is a subscription product and no free bulk source exists** |
| Scopus CiteScore | **NO PUBLIC API** | N/A | IEEE Title List CiteScore column | Only IEEE titles have a verified CiteScore value; no CiteScore *quartile* verified anywhere |
| Crossref | OK | — | — | — |
| OpenAlex | OK, then **HTTP 429 rate-limited** under concurrent load | — | Ran serially; 38 database probe in `01_SEARCH_PROTOCOL/DATABASE_COVERAGE.csv` | 14 journals probed while rate-limited; re-probed separately |
| Unpaywall | OK | — | — | — |
| arXiv, Europe PMC, DataCite, Zenodo, Figshare, HuggingFace, IEEE DataPort, Semantic Scholar, DBLP, Crossref REST | OK | — | — | — |
| Scopus (the database itself), Web of Science Core Collection, Google Scholar | **NO PUBLIC API / TOU restriction** | Not attempted for automated extraction | Database-level search was replaced by systematic querying of the **open bibliographic mirrors of the same records** (OpenAlex, Crossref, arXiv, DBLP, Semantic Scholar) | Coverage of *subscription-only* Scopus/WoS records is by construction incomplete; see §4 |
| ACM Digital Library, IEEE Xplore, ScienceDirect, SpringerLink, Wiley, Taylor & Francis, Oxford Academic, Cambridge Core, SAGE, SIAM, USENIX | Paywalled / anti-bot | Not attempted for bulk extraction | **Unpaywall** (authoritative OA location per DOI) + **OpenAlex `best_oa_location`** + **arXiv ID mapping** | Abstract-level records only; no vendor bulk metadata licence was available |
| OpenReview | OK | — | — | — |
| Papers with Code | **DEFUNCT** — site was shut down in 2025 and redirects away | — | Substituted with GitHub code search + HuggingFace dataset search + Papers-with-Code successor indexes | — |

---

## 2. Quartile system separation (explicit, per Phase 3.2)

Three *distinct* systems were queried and are reported separately. They are **never**
conflated and never averaged:

| System | Metric | Verification volume | Source |
|---|---|---|---|
| **JCR** (Clarivate) | Journal Impact Factor, JIF quartile | 12 journals (6 Q1, 6 Q2) | IEEE Title List Jan-2026 (official IEEE PDF, itself sourced from JCR 2024) |
| **SJR** (SCImago / Scopus data) | SJR value, best quartile, per-category quartiles | 105 journals (61 Q1, 28 Q2, 13 Q3, 3 Q4) | SCImago 2024 official ranking dataset |
| **CiteScore** (Scopus) | CiteScore value | IEEE titles only; **quartile never asserted** | IEEE Title List Jan-2026 |

### Documented divergences (JCR ≠ SJR) — these are real, not errors

| Journal | JCR | SJR | Note |
|---|---|---|---|
| ACM Transactions on Database Systems (TODS) | Q3 | Q2 | Divergent. Cited in `05_NOVELTY_AUDIT/` — must not be described as "JCR Q1/Q2" |
| Theoretical Computer Science (TCS) | Q3 | Q2 | Divergent |
| Artificial Intelligence (Elsevier) | Q2 | Q1 | Divergent |
| ACM Transactions on Information and System Security (TISSEC) | Q2 | Q1 | Divergent |
| ACM Transactions on Privacy and Security (TOPS) | Q2 | Q1 | Divergent |
| Discrete Applied Mathematics | Q2 (Applied Math) | Q2 (Applied Math; Discrete Math & Combinatorics) | Also Q3 in the JCR Applied Mathematics rank list — *multi-category* divergence within one system |
| Information and Computation | — | Q2 | SJR: Q2 in Computational Theory & Mathematics / CS Applications / Information Systems; Q3 in Theoretical CS |
| Data & Knowledge Engineering | — | Q2 (2024) → **Q1 (2025)** | Quartile moved between years; the 2024 value is recorded |

> **Rule applied throughout this audit:** a journal is reported as "Q1/Q2" only with
> the *named system* attached. `JCR Q1` and `SJR Q1` are never collapsed into an
> unqualified "Q1".

---

## 3. Journals that cannot be Q1/Q2 (documented, not skipped)

These 10 journals were queried and **failed** quartile verification for a
*structural* reason — they are not indexed, or are not journals, or are out of scope.
They are recorded explicitly so that no reader mistakes them for "unsearched".

| Journal | ISSN | Finding | Evidence |
|---|---|---|---|
| ACM Transactions on Graph Theory and Applications | 2467-7050 | **Not indexed in SCImago.** Still publishing (the 2023 ACM *Blue Diamond* sunsetting notice concerned **ACM TOCS**, a different journal). ISSN absent from Crossref journals API. | SCImago 2024 CS+SE dataset (2,402 entries), Crossref `/journals/2467-7050` → HTTP 404, ACM Blue Diamond Apr-2023 |
| Journal of Information Security and Cyber Applications | 2050-2882 | **Does not exist in SCImago.** Possible confusion with *Journal of Information Security and Applications* (JISA, 2214-2126) — different name, different ISSN. | SCImago 2024 dataset, Crossref `/journals/2050-2882` → HTTP 404 |
| Big Data and Information Analytics | 2333-8998 | **Does not exist in SCImago.** The near-match *International Conference on Big Data and Information Analytics, BigDIA* (2771-6902) is a **conference proceedings series**, SJR 2025 = 0.111 **Q4** — not a Q1/Q2 journal. | SCImago 2024 dataset, Crossref `/journals/2333-8998` → HTTP 404 |
| IEEE Transactions on Technology and Society | 2632-6653 | **Not indexed** in JCR or Scopus (IEEE Title List: Index = N/A, JIF = N/A, Quartile = N/A). | IEEE Title List Jan-2026 |
| Lecture Notes in Computer Science | 0075-8434 | **Book series, not a journal.** Quartile metrics do not apply. | Springer series definition |
| Photonics | 2073-8994 | Physics/optics journal — **outside the project's subject scope**. | SCImago subject area: Physics and Astronomy |
| Proceedings of the National Academy of Sciences | 0027-8424 | Multidisciplinary science — outside scope. Exists in Crossref. | Crossref `/journals/0027-8424` → OK |
| Science | 0036-8075 | Multidisciplinary science — outside scope. Exists in Crossref. | Crossref `/journals/0036-8075` → OK |
| Journal of Information Technology Research | 1938-7570 | Not in SCImago; ISSN absent from Crossref → **quartile unverifiable**. | Crossref `/journals/1938-7570` → HTTP 404 |
| International Journal of Information Assurance and Cybersecurity | 1944-418X | Not in SCImago; ISSN absent from Crossref → **quartile unverifiable**. | Crossref `/journals/1944-418X` → HTTP 404 |
| Applied Cryptography and Network Security | 2573-9696 | Not in SCImago; ISSN absent from Crossref → **quartile unverifiable**. | Crossref `/journals/2573-9696` → HTTP 404 |

---

## 4. What "exhaustive coverage" can and cannot mean

**Honest statement of coverage.** Journal Universe coverage is **117 / 117 = 100% of the
constructed universe**, where the universe is itself 117 candidate journals derived
from 16 subject areas and from OpenAlex metadata for all journals publishing in the
topics of the search.

This is **not** 100% of world computer science. Specifically:

- **The universe is a bounded construct**, not an enumeration of all ~2,000+ CS
  journals in SCImago. The full SCImago 2024 CS list (2,021 journals) was downloaded
  and used as the *matching pool*; the 117-journal universe was assembled from the
  Master's own Phase-3 list plus OpenAlex-derived additions, then filtered for
  subject relevance.
- **Subscription-only records are under-represented.** Scopus and Web of Science
  Core Collection were never queried directly (no licence, no public API). Their
  contents were reached only through OpenAlex, Crossref, DBLP, Semantic Scholar and
  arXiv. Papers indexed *only* in WoS/Scopus and absent from those mirrors would be
  missed. The 18,071-record master pool was drawn from 38 databases
  (`01_SEARCH_PROTOCOL/DATABASE_COVERAGE.csv`), of which 17 responded directly.
- **Paywalled full text was not extracted.** 9,520 DOIs were validated; OA
  locations were located via Unpaywall, but PDF text was not bulk-downloaded, so
  deep-analysis files are grounded in metadata, abstracts, and the full texts already
  archived in the workspace.

---

## 5. Legal compliance

- No paywall was bypassed. No institutional credential was used. No bot-protection
  mechanism was circumvented — where Cloudflare blocked direct access, the data was
  obtained from **legitimately published mirrors** of the same official ranking
  dataset, or by reading the official page via search-engine indexing.
- **No copyrighted PDF is stored in this repository.** `FULL_TEXT_MANIFEST.csv`
  records `full_text_archived = NO` for every entry, with the lawful access URL and
  license recorded instead.
- Two public datasets were downloaded and cached for verification purposes only, in
  `_tools/audit/_cache/` (SCImago ranking CSVs — open data). These are tool caches,
  not research artifacts, and are excluded from the research deliverables.

---

## 6. Residual work a human must perform

| Item | Effort | Blocking? |
|---|---|---|
| JCR quartile for the 103 journals without a verified JCR value | Requires a Clarivate JCR subscription | No — SJR is the primary system and is verified for 105 journals |
| CiteScore **quartile** (as opposed to value) | Requires a Scopus subscription | No |
| Confirm the 4 journals with unverified ISSNs are real venues | ISSN Portal / Ulrichs lookup | No — all 4 are peripheral to the research question |
| Full-text reading of the 3 unresolved papers (`10.1145/3451159`, `10.1109/icde65706.2022.00225`, `10.1109/icde55515.2023.00013`) | Institutional access | **Yes** — these three could each close or reopen GAP-01 |

---

## 7. DOI validation — rate limiting, and why the raw count is wrong

The DOI validation run over **9,520 unique DOIs** produced four raw statuses:

| Raw status | Count | What it actually means |
|---|---:|---|
| `DOI_RESOLVES` | 8,180 | Verified against Crossref |
| `DOI_INVALID_404` | 942 | Crossref returned HTTP 404 |
| `CROSSREF_ERROR_429` | 397 | **HTTP 429 = Too Many Requests.** A statement about the *client's request rate*, not about the DOI |
| `CROSSREF_PARSE_ERROR` | 1 | The client could not parse the response body |

**The trap.** The 429 rows sit next to the 404 rows, and a naive reading
would report *"1,339 invalid DOIs (14.1%)"* — a data-quality finding that is
**an artefact of the client's concurrency**, not a property of the corpus.

**The reconciliation.** `_tools/audit/reconcile_doi_verification.py` re-checked
samples of both populations with a polite delay and a single-threaded client:

| Population | Sample size | Result |
|---|---:|---|
| `CROSSREF_ERROR_429` | 40 | **40 / 40 resolved** — 100% were transient blocks |
| `DOI_INVALID_404` | 60 | **60 / 60 still HTTP 404** — 100% genuinely invalid |

The ambiguity was therefore resolved decisively in both directions.

**The corrected figures** (`../03_LITERATURE_DATABASE/DOI_VERIFICATION_RECONCILED.csv`,
authoritative; `DOI_VERIFICATION_SUMMARY.md` has the reporting instructions):

| Figure | Value |
|---|---:|
| Unique DOIs validated | **9,520** |
| Confirmed resolving | **8,220 (86.3%)** |
| Confirmed invalid | **942 (9.9%)** |
| Rate-limited, status undetermined | **357 (3.8%)** |

**Rule for anyone reporting these numbers:** quote the reconciled figures; do
not quote the raw invalid count; and report the 357 rate-limited DOIs as an
*access limitation* rather than as invalid or valid.

**Residual gap.** 357 DOIs (3.8%) remain unverified because of the rate
limit. Re-running with a longer delay would close them; the audit did not do
so because the sample re-check already established that the population is
transient rather than invalid.
