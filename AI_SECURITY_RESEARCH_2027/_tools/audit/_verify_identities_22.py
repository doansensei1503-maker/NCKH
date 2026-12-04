"""Verify PACE and NeuroTaint identities via Crossref + arXiv API, and confirm
the true identity behind arXiv:2505.23643 (the paper the framework calls "Fides").

Read-only w.r.t. the repository; writes only to _cache.
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CACHE = "_tools/audit/_cache/identity_22.json"
out = {}


def fetch(url, accept="application/json"):
    req = urllib.request.Request(url, headers={"User-Agent": "NCKH-audit/1.0", "Accept": accept})
    with urllib.request.urlopen(req, timeout=40) as resp:
        raw = resp.read()
        try:
            return json.loads(raw)
        except Exception:  # noqa: BLE001
            return raw.decode("utf-8", errors="replace")


# ---- 1. arXiv API for the candidate IDs ----
print("=== arXiv API ===")
for aid in ["2505.23643", "2505.23643v1"]:
    url = "http://export.arxiv.org/api/query?id_list=" + urllib.parse.quote(aid)
    try:
        txt = fetch(url, accept="application/atom+xml")
        if isinstance(txt, str):
            import re

            def grab(tag):
                m = re.findall(r"<%s>(.*?)</%s>" % (tag, tag), txt, re.S)
                return [re.sub(r"\s+", " ", x).strip() for x in m]

            titles = grab("title")
            names = grab("name")
            published = grab("published")
            dois = grab("arxiv:doi")
            ids = grab("id")
            print("  arXiv:%s" % aid)
            print("    title    :", titles[0] if titles else "?")
            print("    authors :", "; ".join(names)[:250])
            print("    published:", published[0] if published else "?")
            print("    doi     :", dois[0] if dois else "(none in arXiv record)")
            print("    id      :", ids[0] if ids else "?")
            out.setdefault("arxiv", {})[aid] = {
                "title": titles[0] if titles else "",
                "authors": names,
                "published": published[0] if published else "",
                "doi": dois[0] if dois else "",
            }
    except Exception as e:  # noqa: BLE001
        print("  arXiv:%s -> %s" % (aid, e))
    time.sleep(3.0)

# ---- 2. Crossref queries for PACE and NeuroTaint ----
print()
print("=== Crossref bibliographic queries ===")
QUERIES = {
    "pace_prompt": "PACE prompt injection agent sandbox runtime policy enforcement",
    "neurotaint": "NeuroTaint dynamic context provenance graph LLM agent auditing",
    "fides_ifc": "Securing AI Agents with Information-Flow Control",
}
for name, q in QUERIES.items():
    url = "https://api.crossref.org/works?rows=10&query.bibliographic=" + urllib.parse.quote(q)
    try:
        items = fetch(url)["message"]["items"]
        print("--- %s" % q)
        recs = []
        for it in items:
            t = (it.get("title") or [""])[0]
            rec = {
                "title": t,
                "doi": it.get("DOI", ""),
                "container": (it.get("container-title") or [""])[0],
                "issued": str((it.get("issued") or {}).get("date-parts", "")),
                "authors": [
                    " ".join(filter(None, [a.get("given", ""), a.get("family", "")]))
                    for a in it.get("author", [])[:10]
                ],
            }
            recs.append(rec)
            print("  %-58s %s" % (t[:58], rec["doi"]))
            print("      %s | %s | %s" % (rec["container"][:48], rec["issued"], rec["authors"][:4]))
        out[name] = recs
        print()
    except Exception as e:  # noqa: BLE001
        print("  FAIL %s -> %s" % (q, e))
        out[name] = {"error": str(e)}
    time.sleep(1.5)

json.dump(out, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("wrote", CACHE)
