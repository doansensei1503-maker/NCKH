"""Fast dedup + normalise: DOI -> arXiv id -> normalised title -> inverted-index fuzzy merge."""
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

RAW = Path(__file__).resolve().parent / "raw"
OUT = Path(__file__).resolve().parent

STOP = {"a", "an", "the", "of", "for", "and", "in", "on", "with", "to", "via", "using"}


def norm_title(t: str) -> str:
    t = unicodedata.normalize("NFKD", t or "").lower()
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def toks(t: str) -> set:
    return {w for w in norm_title(t).split() if w not in STOP}


def key_of(r: dict) -> str:
    if r.get("doi"):
        return "doi:" + r["doi"].lower().strip()
    if r.get("arxiv_id"):
        return "arxiv:" + r["arxiv_id"].split("v")[0].lower()
    return "title:" + norm_title(r.get("title", ""))


def main():
    pool = {}
    per_tag = {}
    raw_total = 0
    for f in sorted(RAW.glob("*.json")):
        if f.name.endswith("_summary.json"):
            continue
        try:
            recs = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(recs, list):
            continue
        per_tag[f.stem] = len(recs)
        raw_total += len(recs)
        for r in recs:
            k = key_of(r)
            if k not in pool:
                r["_srcs"] = [r.get("source", "?")]
                pool[k] = r
            else:
                pool[k]["_srcs"].append(r.get("source", "?"))
                if not pool[k].get("abstract") and r.get("abstract"):
                    pool[k]["abstract"] = r["abstract"]
                if not pool[k].get("doi") and r.get("doi"):
                    pool[k]["doi"] = r["doi"]
                if not pool[k].get("year") and r.get("year"):
                    pool[k]["year"] = r["year"]
                if not pool[k].get("venue") and r.get("venue"):
                    pool[k]["venue"] = r["venue"]

    # --- inverted index fuzzy merge ---
    inv = defaultdict(list)
    items = list(pool.values())
    for i, r in enumerate(items):
        for w in toks(r.get("title", "")):
            inv[w].append(i)

    parent = list(range(len(items)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    tokcache = [toks(r.get("title", "")) for r in items]

    for w, idxs in inv.items():
        if len(idxs) > 200:          # skip very common tokens
            continue
        for a in range(len(idxs)):
            for b in range(a + 1, len(idxs)):
                i, j = idxs[a], idxs[b]
                if find(i) == find(j):
                    continue
                ti, tj = tokcache[i], tokcache[j]
                if not ti or not tj:
                    continue
                inter = len(ti & tj)
                if inter == 0:
                    continue
                jac = inter / len(ti | tj)
                cont = inter / min(len(ti), len(tj))
                if jac >= 0.85 or cont >= 0.92:
                    union(i, j)

    groups = defaultdict(list)
    for i in range(len(items)):
        groups[find(i)].append(i)

    merged = []
    for _, idxs in groups.items():
        idxs.sort(key=lambda i: (
            bool(items[i].get("abstract")), bool(items[i].get("doi")),
            len(items[i].get("abstract") or "")), reverse=True)
        rep = dict(items[idxs[0]])
        rep["_n_dupes"] = len(idxs)
        rep["_alt_titles"] = [items[i].get("title") for i in idxs[1:6]]
        rep["_sources"] = sorted({s for i in idxs for s in items[i].get("_srcs", [])})
        merged.append(rep)

    merged.sort(key=lambda r: (-(int(r.get("year") or 0)), r.get("title") or ""))
    (OUT / "pool.json").write_text(
        json.dumps(merged, ensure_ascii=False, indent=1), encoding="utf-8")

    stats = {
        "raw_total": raw_total,
        "queries": len(per_tag),
        "unique_after_dedup": len(merged),
        "dedup_rate": round(1 - len(merged) / max(1, raw_total), 4),
        "with_abstract": sum(1 for r in merged if r.get("abstract")),
        "with_doi": sum(1 for r in merged if r.get("doi")),
        "by_source": {},
        "by_year": {},
    }
    for r in merged:
        for s in r.get("_sources", ["?"]):
            stats["by_source"][s] = stats["by_source"].get(s, 0) + 1
        y = str(r.get("year") or "?")
        stats["by_year"][y] = stats["by_year"].get(y, 0) + 1
    stats["by_year"] = dict(sorted(stats["by_year"].items()))
    (OUT / "pool_stats.json").write_text(
        json.dumps(stats, indent=1), encoding="utf-8")
    print(json.dumps(stats, indent=1))


if __name__ == "__main__":
    main()
