"""
KIEM CHUNG TAT CA DOI va arXiv ID trong REFERENCES.bib.

Muc tieu
--------
Phat hien DAI/ARXIV ID GIA (gia doi doi khong ton tai), va DOI tro toi tieu de
khac voi tieu de trong muc.  Day la loai loi nguy hiem nhat trong danh muc
tham khao: no khong bi loi khi so luong muc, nhung lai lam cho moi trich dan
tro toi mot cong trinh sai.

Nguon
----
  - DOI        : doi.org (Content Negotiation) + api.crossref.org
  - arXiv ID   : export.arxiv.org/api/query?id_list=...

Chi doc.  Khong ghi ra ngoai _tools/.

Cach chay
---------
    py.exe _tools/validate_identifiers.py
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIB = os.path.join(BASE, "01_LITERATURE_REVIEW", "REFERENCES.bib")
OUT = os.path.join(BASE, "_tools", "identifier_validation.json")
UA = "NCKH-Research-Audit/1.0 (mailto:doansensei1503@gmail.com)"
TIMEOUT = 30


# ---------------------------------------------------------------------------
# Doc bib
# ---------------------------------------------------------------------------


def parse_bib(text: str) -> dict[str, dict]:
    """Tach cac muc tu REFERENCES.bib."""
    entries: dict[str, dict] = {}
    for chunk in re.split(r"(?m)(?=^@\w+\{)", text):
        m = re.match(r"@(\w+)\{([^,]+),", chunk)
        if not m:
            continue
        key = m.group(2).strip()
        entry: dict[str, str] = {"type": m.group(1)}
        for field in ("title", "author", "year", "journal", "booktitle",
                      "eprint", "doi", "note", "primaryClass"):
            fm = re.search(rf"  {field}\s*=\s*\{{(.+?)\}}\s*,?\s*\n", chunk, re.S)
            if fm:
                entry[field] = re.sub(r"\s+", " ", fm.group(1)).strip()
        entries[key] = entry
    return entries


def norm(t: str) -> str:
    t = re.sub(r"[^a-z0-9 ]", " ", (t or "").lower())
    return re.sub(r"\s+", " ", t).strip()


def title_agrees(a: str, b: str) -> bool:
    """Hai tieu de co 'cung noi dung' khong?

    So sanh token: >=70% token cua tieu de ngan hon xuat hien trong tieu de dai
    hon -> chung bai.  Tranh truong hop "Securing AI Agents with Information-Flow
    Control" vs "...in AI Agents" -- dung ngu doi tu bo sung.
    """
    ta, tb = norm(a), norm(b)
    if not ta or not tb:
        return True
    sa, sb = set(ta.split()), set(tb.split())
    if not sa or not sb:
        return True
    short, long_ = (sa, sb) if len(sa) <= len(sb) else (sb, sa)
    overlap = len(short & long_) / len(short)
    return overlap >= 0.70


# ---------------------------------------------------------------------------
# Truy van
# ---------------------------------------------------------------------------


def fetch(url: str, retries: int = 2) -> str | None:
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                return resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            if exc.code in (404, 400):
                return None
            if attempt < retries:
                time.sleep(2 + attempt * 3)
                continue
            return None
        except Exception:
            if attempt < retries:
                time.sleep(2 + attempt * 3)
                continue
            return None
    return None


def check_doi(doi: str) -> dict:
    """Kiem tra DOI co ton tai va tieu de co khop khong."""
    out: dict = {"doi": doi, "exists": False, "title": None, "ok": None,
                 "source": None, "error": None}
    try:
        # doi.org content negotiation: tra ve metadata citation
        raw = fetch("https://doi.org/" + urllib.parse.quote(doi))
        if raw:
            m = re.search(r'<meta\s+name="citation_title"\s+content="([^"]+)"', raw)
            if m:
                out["exists"] = True
                out["title"] = m.group(1).strip()
                out["source"] = "doi.org"
    except Exception as exc:
        out["error"] = str(exc)

    if not out["exists"]:
        raw = fetch("https://api.crossref.org/works/" + urllib.parse.quote(doi))
        if raw:
            try:
                msg = json.loads(raw)["message"]
                out["exists"] = True
                out["title"] = (msg.get("title") or [None])[0]
                out["source"] = "crossref"
            except (json.JSONDecodeError, KeyError, TypeError):
                pass
    return out


def check_arxiv(aid: str) -> dict:
    """Kiem tra ma arXiv co ton tai va tieu de co khop khong."""
    out: dict = {"arxiv_id": aid, "exists": False, "title": None, "authors": None,
                 "year": None, "ok": None, "error": None}
    raw = fetch("http://export.arxiv.org/api/query?id_list=" + urllib.parse.quote(aid))
    if not raw:
        out["error"] = "khong tra ve duoc"
        return out
    entries = re.findall(r"<entry>(.*?)</entry>", raw, re.S)
    if not entries:
        return out
    e = entries[0]

    def tag(name: str) -> str:
        m = re.search(rf"<{name}[^>]*>(.*?)</{name}>", e, re.S)
        return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""

    out["exists"] = True
    out["title"] = tag("title")
    out["authors"] = re.findall(r"<name>(.*?)</name>", e)
    pub = tag("published")
    out["year"] = pub[:4] if len(pub) >= 4 else None
    return out


# ---------------------------------------------------------------------------
# Chinh
# ---------------------------------------------------------------------------


def main() -> int:
    bib = parse_bib(open(BIB, encoding="utf-8").read())

    report: dict[str, dict] = {}
    problems: list[str] = []

    dois = [(k, e["doi"]) for k, e in bib.items() if e.get("doi")]
    arxivs = [(k, e["eprint"]) for k, e in bib.items() if e.get("eprint")]

    print("=" * 100)
    print(f"KIEM CHUNG DOI ({len(dois)} muc)")
    print("=" * 100)
    for key, doi in dois:
        r = check_doi(doi)
        if not r["exists"]:
            status = "KHONG TON TAI"
            problems.append(f"{key}: DOI {doi} KHONG TON TAI")
        else:
            agree = title_agrees(bib[key].get("title", ""), r["title"] or "")
            r["ok"] = agree
            status = "OK" if agree else "TIEU DE KHAC"
            if not agree:
                problems.append(
                    f"{key}: DOI {doi} tro toi tieu de KHAC: "
                    f"'{r['title']}' != '{bib[key].get('title','')}'")
        report.setdefault(key, {})["doi_check"] = r
        print(f"  {key:<28} {doi:<38} {status}")
        if r["title"]:
            print(f"      -> {r['title'][:88]}")
        time.sleep(0.4)

    print()
    print("=" * 100)
    print(f"KIEM CHUNG arXiv ID ({len(arxivs)} muc)")
    print("=" * 100)
    for key, aid in arxivs:
        r = check_arxiv(aid)
        if not r["exists"]:
            status = "KHONG TON TAI"
            problems.append(f"{key}: arXiv {aid} KHONG TON TAI")
        else:
            agree = title_agrees(bib[key].get("title", ""), r["title"] or "")
            r["ok"] = agree
            status = "OK" if agree else "TIEU DE KHAC"
            if not agree:
                problems.append(
                    f"{key}: arXiv {aid} tro toi tieu de KHAC: "
                    f"'{r['title']}' != '{bib[key].get('title','')}'")
        report.setdefault(key, {})["arxiv_check"] = r
        print(f"  {key:<28} {aid:<16} {status}")
        if r["title"]:
            print(f"      -> {r['title'][:88]}")
        time.sleep(0.6)

    # Tác giả: doi.org trả về citation_author
    print()
    print("=" * 100)
    print("KET QUA")
    print("=" * 100)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump({"report": report, "problems": problems},
                  fh, ensure_ascii=False, indent=2)

    if problems:
        print(f"PHAT HIEN {len(problems)} VAN DE:\n")
        for p in problems:
            print("  * " + p)
    else:
        print("KHONG PHAI HIEN VAN DE NAO: tat ca DOI va arXiv ID ton tai,")
        print("va tat ca tieu de deu khop.")
    print(f"\n--> Ghi ra: {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
