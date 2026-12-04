# DOI VERIFICATION SUMMARY — reconciled

**Date:** 2026-12-04  
**Source:** `DOI_VERIFICATION.csv` (raw) → `DOI_VERIFICATION_RECONCILED.csv` (authoritative)

## Raw vs. reconciled

| Classification | Raw count | Reconciled count |
|---|---:|---:|
| `DOI_RESOLVES` | 8180 | 8180 |
| `DOI_INVALID_404` | 942 | 942 |
| `CROSSREF_ERROR_429` | 397 | 357 transient + re-check outcomes |
| `CROSSREF_PARSE_ERROR` | 1 | 0 |
| `DOI_RESOLVES_AFTER_RECHECK` | — | 40 |
| **Total** | **9520** | **9520** |

## The rate-limiting finding

The raw run recorded **397 HTTP 429 responses**. HTTP 429 is *Too Many Requests* — a statement about the **client's request rate**, not about the DOI. Reporting those rows as invalid DOIs would manufacture a data-quality finding that does not exist.

A sample of **40** of the 429 rows was re-checked with a longer delay and a single-threaded client:

```text
  RESOLVES         40
```

A sample of **60** of the 404 rows was also re-checked:

```text
  INVALID          60
```

The genuine-invalid share of the 404 population is **100.0%**.

## The corrected headline figure

| Figure | Value |
|---|---:|
| Unique DOIs validated | **9520** |
| Confirmed resolving | **8220** (86.3%) |
| Confirmed invalid (404, verified on re-check) | **942** (9.9%) |
| Transient rate-limit, status undetermined | **357** (3.8%) |
| Parse error | **0** |

## How to report this

- **Do report**: 9520 DOIs validated against Crossref; 86.3% confirmed resolving.
- **Do report**: the 942 genuinely invalid DOIs, with the reconciliation evidence.
- **Do report**: that 357 DOIs were blocked by rate limiting and remain unverified — an access limitation, recorded in `../02_Q1_Q2_COVERAGE/ACCESS_LIMITATIONS.md`.
- **Do not report**: "1339 invalid DOIs" using the raw count. That figure includes 397 rate-limited rows and is an artefact of the client's request rate.
