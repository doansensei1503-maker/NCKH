"""
KIEM CHUNG TAT CA DINH DANH TRONG TOAN BO DU AN -- khong chi REFERENCES.bib.

Quet tat ca file .md / .bib / .csv (bo qua _tools/papers/ -- ban luu nguyen ban),
trich moi DOI va ma arXiv, roi kiem chung tung cai mot qua:
  - DOI : doi.org (content negotiation) + Crossref
  - arXiv: export.arxiv.org (id_list)

Ket qua ghi ra _tools/project_identifier_scan.json.

Chi doc -- khong sua gi.

Cach chay
---------
    py.exe _tools/validate_project_identifiers.py
"""

from __future__ import annotations

import json
import os
import re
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

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "_tools", "project_identifier_scan.json")

UA = "NCKH-Research-Audit/1.0 (mailto:doansensei1503@gmail.com)"
SKIP_DIRS = {"papers", ".git", "__pycache__", "node_modules"}

DOI_RE = re.compile(r"\b10\.\d{4,9}/[^\s`\)\]\}\",;]+")
ARX_RE = re.compile(r"\b(\d{4}\.\d{4,5})\b")

# Nhung nam hien co the la so, khong phai ma arXiv.
# Mot ma arXiv co 4-5 ky tu phia sau dau cham. Khu vuc '2023.00013' / '2024.00251'
# la hieu ung cua regex DOI tren cac chuoi "10.1109/ICDE55515.2023.00013".
YEARISH = re.compile(r"^(19|20)\d{2}\.\d{4,5}$")


def _clean_doi(d: str) -> str:
    """Bo dau cham markdown/dau cuoi va ** dua vao trong ngoac hay dau nhay."""
    d = d.strip().rstrip(".,;:")
    # cat '**' o cuoi (markdown bold)
    while d.endswith("*"):
        d = d[:-1]
    # cat ngoac/nhay dung o cuoi
    d = d.rstrip(")]}'\"")
    return d


def http(url: str, timeout: int = 30) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return f"__HTTP_{e.code}__"
    except Exception as e:  # noqa: BLE001
        return f"__ERR_{type(e).__name__}__"


def check_doi(doi: str) -> tuple[str, str]:
    doi = doi.rstrip(".").strip()
    body = http("https://doi.org/" + urllib.parse.quote(doi))
    if body.startswith("__HTTP_404"):
        # doi.org 404 -> thu Crossref truoc khi ket luan
        cr = http("https://api.crossref.org/works/" + urllib.parse.quote(doi))
        if '"status":"ok"' in cr:
            mm = re.search(r'"title":\s*\[(.*?)\]', cr, re.S)
            return "OK", "(doi.org 404 nhung Crossref co) " + (
                mm.group(1)[:100] if mm else "")
        return "KHONG_TON_TAI", "doi.org 404 va Crossref khong co ban ghi"
    if body.startswith("__"):
        # loi mang (403/timeout) -> thu Crossref
        cr = http("https://api.crossref.org/works/" + urllib.parse.quote(doi))
        if '"status":"ok"' in cr:
            mm = re.search(r'"title":\s*\[(.*?)\]', cr, re.S)
            return "OK", "(doi.org loi mang, Crossref OK) " + (
                mm.group(1)[:100] if mm else "")
        return "LOI_MANG", body[:80]
    m = re.search(r'<meta\s+name="citation_title"\s+content="([^"]+)"', body)
    if m:
        return "OK", m.group(1)
    # doi.org co the redirect -> dung Crossref
    cr = http("https://api.crossref.org/works/" + urllib.parse.quote(doi))
    if '"status":"ok"' in cr:
        mm = re.search(r'"title":\s*\[(.*?)\]', cr, re.S)
        return "OK", (mm.group(1)[:120] if mm else "(khong lay duoc tieu de)")
    return "KHONG_TON_TAI", "khong tra ve ban ghi"


def check_arxiv(ax: str) -> tuple[str, str]:
    body = http("http://export.arxiv.org/api/query?id_list=" + ax)
    if body.startswith("__"):
        return "LOI_MANG", body[:80]
    tot = re.search(r"opensearch:totalResults[^>]*>(\d+)<", body)
    n = int(tot.group(1)) if tot else 0
    if n == 0:
        return "KHONG_TON_TAI", "arXiv khong co ban ghi"
    t = re.search(r"<entry>.*?<title>(.*?)</title>", body, re.S)
    a = re.findall(r"<entry>.*?<name>(.*?)</name>", body, re.S)
    title = re.sub(r"\s+", " ", t.group(1)).strip() if t else ""
    auth = "; ".join(a[:4])
    return "OK", f"{title} | {auth}"


def main() -> int:
    found: dict[str, set[str]] = {}
    for root, dirs, files in os.walk(BASE):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fn in files:
            if not fn.endswith((".md", ".bib", ".csv")):
                continue
            p = os.path.join(root, fn)
            try:
                text = open(p, encoding="utf-8").read()
            except (UnicodeDecodeError, OSError):
                continue
            rel = os.path.relpath(p, BASE)
            for d in DOI_RE.findall(text):
                d = _clean_doi(d)
                if d:
                    found.setdefault(d, set()).add(rel)
            for a in ARX_RE.findall(text):
                # bo qua so trong dieu kien tam giac DOI (vd 2023.00013)
                if YEARISH.match(a):
                    continue
                found.setdefault("arXiv:" + a, set()).add(rel)

    print("=" * 78)
    print("KIEM CHUNG DINH DANH TOAN DU AN")
    print("=" * 78)
    print(f"Tong dinh danh duoc tim thay: {len(found)}\n")

    # Cac dinh danh da BI BI GIA -> chi duoc phep xuat hien trong ghi chu
    # "sua loi", khong duoc dung nhu trich dan song.
    KNOWN_FABRICATED = {
        "10.1007/978-3-030-39357-3_29",
        "10.1145/3093983.3094043",
        "10.1145/362268.362286",
        "10.1145/432833.432846",
        "arXiv:1211.33761",
        "arXiv:2503.09323",
        "arXiv:2109.02833",
    }
    # Kiem tra phan biet "dinh danh gia con xuat hien o trong ghi chu sua loi"
    # voi "dinh danh gia dang duoc dung nhu trich dan song".
    # So sanh KHONG phan biet hoa thuong (note trong .bib viet "SUA LOI", "KHONG TON TAI").
    DOC_MARKERS = (
        "sua loi", "gia", "loai bo", "khong ton tai", "khong co ban ghi",
        "doi.org 404", "no entry", "sai",
    )

    def _norm(s: str) -> str:
        """Chuan hoa chuoi de so sanh khong phan biet dau tieng Viet."""
        s = s.replace("đ", "d").replace("Đ", "D")
        for a, b in (("à", "a"), ("á", "a"), ("ả", "a"), ("ã", "a"), ("ạ", "a"),
                     ("â", "a"), ("ầ", "a"), ("ấ", "a"), ("ẩ", "a"), ("ẫ", "a"),
                     ("ậ", "a"), ("ă", "a"), ("ằ", "a"), ("ắ", "a"), ("ẳ", "a"),
                     ("ẵ", "a"), ("ặ", "a"),
                     ("è", "e"), ("é", "e"), ("ẻ", "e"), ("ẽ", "e"), ("ẹ", "e"),
                     ("ê", "e"), ("ề", "e"), ("ế", "e"), ("ể", "e"), ("ễ", "e"),
                     ("ệ", "e"),
                     ("ì", "i"), ("í", "i"), ("ỉ", "i"), ("ĩ", "i"), ("ị", "i"),
                     ("ò", "o"), ("ó", "o"), ("ỏ", "o"), ("õ", "o"), ("ọ", "o"),
                     ("ô", "o"), ("ồ", "o"), ("ố", "o"), ("ổ", "o"), ("ỗ", "o"),
                     ("ộ", "o"), ("ơ", "o"), ("ờ", "o"), ("ớ", "o"), ("ở", "o"),
                     ("ỡ", "o"), ("ợ", "o"),
                     ("ù", "u"), ("ú", "u"), ("ủ", "u"), ("ũ", "u"), ("ụ", "u"),
                     ("ư", "u"), ("ừ", "u"), ("ứ", "u"), ("ử", "u"), ("ữ", "u"),
                     ("ự", "u"), ("ỳ", "y"), ("ý", "y"), ("ỷ", "y"), ("ỹ", "y"),
                     ("ỵ", "y")):
            s = s.replace(a, b).replace(a.upper(), b.upper())
        return s.lower()

    DOC_MARKERS_N = tuple(_norm(m) for m in DOC_MARKERS)

    def is_documented(path: str, ident: str) -> bool:
        """True neu dinh danh chi xuat hien trong nghicanh 'sua loi'.

        Chu y: khoa so sanh la phan ID, KHONG co tien to 'arXiv:'.
        """
        bare = ident.split(":", 1)[1] if ident.startswith("arXiv:") else ident
        try:
            text = open(path, encoding="utf-8", errors="replace").read()
        except OSError:
            return False
        lines = text.splitlines()
        for i, line in enumerate(lines):
            if bare not in line:
                continue
            ctx = "\n".join(lines[max(0, i - 3):i + 4])
            if any(m in _norm(ctx) for m in DOC_MARKERS_N):
                return True
        return False

    results = []
    bad = 0
    for ident in sorted(found):
        where = sorted(found[ident])
        if ident.startswith("arXiv:"):
            status, detail = check_arxiv(ident.split(":", 1)[1])
        else:
            status, detail = check_doi(ident)
        results.append({
            "identifier": ident,
            "status": status,
            "detail": detail,
            "files": where,
        })
        if status == "OK":
            print(f"   [OK           ] {ident}")
            continue
        if ident in KNOWN_FABRICATED:
            live = [w for w in where if not is_documented(
                os.path.join(BASE, w), ident)]
            if not live:
                print(f"   [GHI CHU SUA LOI] {ident}")
                print(f"       (chi xuat hien trong ghi chu giai thich -> OK)")
                results[-1]["status"] = "OK_DOCUMENTED"
                results[-1]["detail"] = "ghi chu sua loi: da bi loai bo"
                continue
            bad += 1
            print(f"!! [DUNG SAI ] {ident}  <-- van xuat hien o: {live}")
            for w in live:
                print(f"     - {w}")
            continue
        bad += 1
        flag = "!!"
        print(f"{flag} [{status:<13}] {ident}")
        print(f"     {detail}")
        for w in where:
            print(f"     - {w}")
        time.sleep(1.1)

    n_ok = sum(1 for r in results if r["status"] == "OK")
    n_doc = sum(1 for r in results if r["status"] == "OK_DOCUMENTED")
    print()
    print("=" * 78)
    print(f"Tong: {len(found)} | OK: {n_ok} | Ghi chu sua loi: {n_doc} "
          f"| Van de thu su: {bad}")
    print("=" * 78)

    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump({
            "generated": time.strftime("%Y-%m-%d"),
            "total": len(found),
            "ok": n_ok,
            "documented_fabrications": n_doc,
            "live_problems": bad,
            "results": results,
        }, fh, ensure_ascii=False, indent=2)
    print(f"Ghi ra: {OUT}")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
