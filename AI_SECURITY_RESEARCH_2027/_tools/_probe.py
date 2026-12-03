import search

QUERY = "incremental reachability label constrained"
for s in ["arxiv", "s2", "crossref", "dblp"]:
    try:
        f = getattr(search, "search_" + s)
        r = f(QUERY, 5)
        print("OK   {:8s}: {} recs".format(s, len(r)))
        for x in r[:2]:
            title = (x.get("title") or "")[:88]
            ident = x.get("doi") or x.get("arxiv_id") or x.get("url") or ""
            print("        - {} | {} | {}".format(title, x.get("year"), ident))
    except Exception as e:
        print("FAIL {:8s}: {}".format(s, str(e)[:200]))
