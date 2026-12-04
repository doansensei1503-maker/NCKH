"""
Trích xuất siêu dữ liệu (metadata) từ các bài báo đã lưu trữ.

Mục đích
--------
Lập bảng đối chiếu giữa `REFERENCES.bib` và **nội dung thật** của các file trong
`_tools/papers/`, để xác định:
  - tiêu đề thật,
  - tập tác giả thật,
  - định danh arXiv / DOI,
  - năm.

Nguyên tắc
----------
CHỈ ĐỌC.  Không thực thi mã nghiên cứu nào.  Không gọi mạng.

Cách chạy
---------
    py.exe _tools/extract_paper_metadata.py
"""

from __future__ import annotations

import json
import os
import re
import sys

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPERS = os.path.join(BASE, "_tools", "papers")
OUT = os.path.join(BASE, "_tools", "paper_metadata.json")

# ---------------------------------------------------------------------------
# TAC GIA DA XAC MINH THU CONG (2026-12-04)
# ---------------------------------------------------------------------------
# Cac file ban luu co header bi cat / bien doi, nen bo tach tu dong khong duoc
# tin cay.  Bang duoi day la danh sach TAC GIA THAT da doc truc tiep tu:
#   - khoi "## Authors" cua ban luu (khi co), HOAC
#   - arXiv API (export.arxiv.org/api/query?id_list=...), HOAC
#   - OpenAlex / Crossref (doi doi chieu).
# GHI DE co y do (ly do), khong ghi de khong ghi chu.
#
# GIA TRI:  danh sach ten tach "Họ, Tên" cho bibtex, hoac None de boc qua.
OVERRIDES: dict[str, tuple[list[str] | None, str]] = {
    "NeuroTaint_2604.23374.md": (
        ["Cai, Yuandao", "Tang, Wensheng", "Wen, Cheng", "Qin, Shengchao"],
        "arXiv API 2604.23374 + OpenAlex: header ban luu bi cat giua danh sach",
    ),
    "CaMeL_2503.18813.md": (
        ["Debenedetti, Edoardo", "Shumailov, Ilia", "Fan, Tianqi",
         "Hayes, Jamie", "Carlini, Nicholas", "Fabian, Daniel",
         "Kern, Christoph", "Shi, Chongyang", "Terzis, Andreas",
         "Tramèr, Florian"],
        "doc header cua ban luu (co 'Affiliation' xen giua cac ten)",
    ),
    "VEPA_2610.12813.md": (
        ["Nguyen, Duy", "Miculicich, Lesly", "Dalvi Mishra, Bhavana",
         "Li, Shuo", "Dvijotham, Krishnamurthy Dj", "Bansal, Mohit",
         "Pfister, Tomas", "Le, Long T."],
        "doc header cua ban luu",
    ),
    "Progent_2504.11703.md": (
        ["Shi, Tianneng", "He, Jingxuan", "Wang, Zhun", "Li, Hongwei",
         "Wu, Linyu", "Guo, Wenbo", "Song, Dawn"],
        "doc header cua ban luu",
    ),
    "AgentArmor_2508.01249.md": (
        ["Wang, Peiran", "Liu, Yang", "Lu, Yunfei", "Cai, Yifeng",
         "Chen, Hongbo", "Yang, Qingyou", "Zhang, Jie", "Hong, Jue",
         "Wu, Ye"],
        "doc header cua ban luu",
    ),
    "VeriGuard_2510.05156.md": (
        ["Miculicich, Lesly", "Parmar, Mihir", "Palangi, Hamid",
         "Dvijotham, Krishnamurthy Dj", "Montanari, Mirko",
         "Pfister, Tomas", "Le, Long T."],
        "doc header cua ban luu",
    ),
    "Fides_IFC_2505.23643.md": (
        ["Costa, Manuel", "Köpf, Boris", "Kolluri, Aashish",
         "Paverd, Andrew", "Russinovich, Mark", "Salem, Ahmed",
         "Tople, Shruti", "Wutschitz, Lukas",
         "Zanella-Béguelin, Santiago"],
        "doc header cua ban luu",
    ),
    "PCAS_2602.16708.md": (
        ["Palumbo, Nils", "Choudhary, Sarthak", "Choi, Jihye",
         "Chalasani, Prasad", "Christodorescu, Mihai", "Jha, Somesh"],
        "doc header cua ban luu",
    ),
    "PACE_2610.01349.md": (
        ["Li, Fengpeng", "Wang, Qizhou", "Hu, Yuke", "Li, Kemou",
         "Liu, Jun", "Wu, Haiwei", "Zhou, Jiantao", "Wang, Di"],
        "doc header cua ban luu",
    ),
    "CertRobustnessNotSecurity_2506.13024.md": (
        ["Cullen, Andrew C.", "Montague, Paul", "Erfani, Sarah M.",
         "Rubinstein, Benjamin I. P."],
        "muc '## Authors' cua ban luu",
    ),
    "LimitsOfIFC_2611.10395.md": (
        ["Gregory, Jonathan", "Domico, Kyle", "Li, Kunyang",
         "Noirot Ferrand, Jean-Charles", "McDaniel, Patrick Drew"],
        "muc '## Authors' cua ban luu",
    ),
    "DesignPatterns_2506.08837.md": (
        ["Beurer-Kellner, Luca", "Buesser, Beat", "Creţu, Ana-Maria",
         "Debenedetti, Edoardo", "Dobos, Daniel", "Fabian, Daniel",
         "Fischer, Marc", "Froelicher, David", "Grosse, Kathrin",
         "Naeff, Daniel", "Ozoani, Ezinwanne", "Paverd, Andrew",
         "Tramèr, Florian", "Volhejn, Václav"],
        "doc header cua ban luu",
    ),
    "Johnson_NNVerification_Allerton2025.md": (
        ["Johnson, Taylor T."],
        "doc header cua ban luu (ten file 'Allerton2025' KHONG khop venue "
        "trong ban luu: day la 'AIES 2025')",
    ),
    "kSubmodularInterdiction_2025.md": (
        ["Park, Seonghun", "Bansal, Manish"],
        "muc '## Authors' cua ban luu + Crossref doi 10.1007/s10287-025-00541-6",
    ),
    "ActGov_2609.24446.md": (
        ["Zhang, Kaiyuan", "Peng, Yuke", "Jiang, Ke", "Zhang, Yinqian"],
        "doc header cua ban luu",
    ),
    # Ba ban luu cua cung mot bai khao sat ACM CSUR.  Ten tep khong mang
    # arXiv ID, va ban luu khong co dong "arXiv:NNNN.NNNNN" o header, nen bo
    # tach de khong ghi nham arXiv ID.  DOI/venue lay tu trang ACM DL.
    "CSUR2026_Reachability_Survey.md": (
        ["Zhang, Chao", "Bonifati, Angela", "Özsu, M. Tamer"],
        "tac gia ghi trong ban luu (dong 'Authors:')",
    ),
    "CSUR2026_Reachability_Survey_FULL.md": (
        ["Zhang, Chao", "Bonifati, Angela", "Özsu, M. Tamer"],
        "tac gia ghi trong ban luu (dong 'Authors:')",
    ),
    "CSUR2026_Reachability_Survey_arxiv_full.md": (
        ["Zhang, Chao", "Bonifati, Angela", "Özsu, M. Tamer"],
        "tac gia ghi trong ban luu (header khoang 'Affiliation')",
    ),
}


def read_text(path: str) -> str:
    """Đọc file, xử lý UTF-16LE/UTF-16BE (một số bản thảo được lưu dạng này)."""
    raw = open(path, "rb").read()
    if raw[:2] == b"\xff\xfe":
        return raw.decode("utf-16-le", errors="replace").lstrip("\ufeff")
    if raw[:2] == b"\xfe\xff":
        return raw.decode("utf-16-be", errors="replace").lstrip("\ufeff")
    if raw[:3] == b"\xef\xbb\xbf":
        return raw[3:].decode("utf-8", errors="replace")
    for enc in ("utf-8", "cp1252", "latin-1"):
        try:
            txt = raw.decode(enc)
        except UnicodeDecodeError:
            continue
        # Một số file bản thảo lưu UTF-16 nhưng KHÔNG có BOM: mỗi ký tự
        # bị ngăn cách bởi một byte NUL.  Phát hiện theo mẫu NUL xen kẽ.
        if txt.count("\x00") > len(txt) * 0.2:
            try:
                txt = raw.decode("utf-16-le", errors="replace")
            except UnicodeDecodeError:
                pass
        return txt
    return raw.decode("utf-8", errors="replace")


def normalize(text: str) -> str:
    """Gộp khoảng trắng, loại ký tự điều khiển."""
    text = text.replace("\u00a0", " ")
    text = re.sub(r"[\u200b-\u200f\ufeff]", "", text)
    return re.sub(r"[ \t]+", " ", text).strip()


def extract_title(text: str) -> str | None:
    """Tiêu đề = dòng đầu tiên bắt đầu bằng '# ' (hoặc dòng đầu tiên không rỗng
    nếu tài liệu không dùng tiền tố markdown)."""
    lines = text.splitlines()
    for line in lines[:40]:
        s = normalize(line)
        if s.startswith("# ") and len(s) > 8:
            return re.sub(r"^#+\s*", "", s).strip()
    # Dự phòng: dòng đầu tiên không rỗng, trông giống tiêu đề
    for line in lines[:10]:
        s = normalize(line)
        if 12 <= len(s) <= 250 and not s.lower().startswith(
                ("arxiv:", "abstract", "published", "submitted", "http")):
            return s
    return None


def extract_arxiv(text: str, prefer: str | None = None) -> None | str:
    """Tìm mã arXiv.

    CHI tin:  (1) mã trong tên tệp,  (2) mã trong vung HEADER (40 dong dau).
    TUYET DOI KHONG quet toan bo noi dung:  phan "Full text" cua bai khao sat
    trich dan hang loat cong trinh khac, nen so regex toan van se tra ve
    arXiv ID cua bai DUOC TRICH DAN, khong phai cua bai dang luu.
    """
    if prefer:
        m = re.search(r"(\d{4}\.\d{4,5})", prefer)
        if m:
            return m.group(1)
    head = "\n".join(text.splitlines()[:40])
    m = re.search(r"arXiv[:\s/]*(\d{4}\.\d{4,5})\b", head, re.IGNORECASE)
    if m:
        return m.group(1)
    m = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", head, re.IGNORECASE)
    if m:
        return m.group(1)
    return None


def extract_authors(text: str) -> list[str]:
    """Tác giả = dòng ngay sau tiêu đề (dòng trống rồi tới tên tác giả)."""
    lines = [normalize(l) for l in text.splitlines()[:40]]
    for i, line in enumerate(lines):
        is_title = line.startswith("# ") and len(line) > 8
        if not is_title:
            continue
        for j in range(i + 1, min(i + 6, len(lines))):
            cand = lines[j]
            if not cand or cand.startswith("#"):
                continue
            # Dòng "Author: X Affiliation: Y" -> lấy phần trước "Affiliation"
            cand = re.split(r"\s*Affiliation", cand)[0]
            cand = re.split(r"\s*Authors? Info", cand)[0]
            cand = re.split(r"\s*CCS:", cand)[0]
            if ":" in cand and re.match(
                    r"^\s*(author|affiliation|authors|email|corresponding)\b",
                    cand, re.IGNORECASE):
                cand = cand.split(":", 1)[1].strip()
            cand = re.split(r"\s*arXiv", cand)[0]
            cand = re.sub(r"\*", "", cand).strip()
            if not cand or "@" in cand:
                continue
            if len(cand) < 4:
                continue
            return split_authors(cand)
    return []


def split_authors(line: str) -> list[str]:
    """Tách danh sách tác giả theo dấu phẩy, bỏ ' và ' / ' and '."""
    line = re.sub(r"\*", "", line)
    parts = re.split(r",(?![^(]*\))", line)
    out = []
    for p in parts:
        p = p.strip()
        p = re.sub(r"\s+and\s+.*$", "", p)
        p = re.sub(r"\s*\d+\s*$", "", p)          # bỏ chỉ số affiliation
        p = re.sub(r"\s*\d{4}\s*$", "", p)        # bỏ năm
        p = p.strip(" .;")
        if 2 <= len(p) <= 60 and "@" not in p:
            out.append(p)
    return out


def extract_year(text: str) -> str | None:
    """Năm xuất bản.

    Uu tien cac cum co tinh hien thi:
      - "arXiv:NNNN.NNNNN ... Published: DD Month YYYY"
      - "Published: DD Month YYYY"
      - "Volume 58, Issue 6 ... 2025"
    Chi quet HEADER (3000 ky tu dau).  Neu quet ca noi dung, se ra nam cua
    cong trinh duoc trich dan chu khong phai nam cua bai dang luu.
    """
    head = text[:3000]
    pats = [
        r"Published:?\s*\d{0,2}\s*[A-Za-z]{3,9},?\s*(20[0-2]\d)",
        r"Published:?\s*(20[0-2]\d)",
        r"arXiv:[\d.]+\.\s*(20[0-2]\d)",
        r"Submitted\s+\d{0,2}\s*[A-Za-z]{3,9},?\s*(20[0-2]\d)",
    ]
    for pat in pats:
        m = re.search(pat, head, re.IGNORECASE)
        if m:
            return m.group(1)
    years = re.findall(r"\b(20[0-2]\d)\b", head)
    if years:
        from collections import Counter
        return Counter(years).most_common(1)[0][0]
    return None


# ---------------------------------------------------------------------------
# GHI DE arXiv / NAM / TIEU DE -- vi cac truong nay KHONG nen suy dien tu noi dung
# ---------------------------------------------------------------------------
# GIA TRI:  (arxiv_id | None, year | None, title | None)
OVERRIDE_META: dict[str, tuple[str | None, str | None, str | None]] = {
    # Ba ban luu cua cung mot bai khao sat ACM CSUR.
    # arXiv ID that la 2311.03542 (preprint cua chinh bai nay, cung tac gia).
    # "1407.8373" (Optimal Hub Labeling is NP-complete) la arXiv ID cua bai
    # KHAC bi trich dan trong noi dung -> KHONG dung.
    # Nam cong bo: 08/12/2025 (ACM DL).
    "CSUR2026_Reachability_Survey.md": (
        "2311.03542", "2025", "Indexing Techniques for Graph Reachability Queries"),
    "CSUR2026_Reachability_Survey_FULL.md": (
        "2311.03542", "2025", "Indexing Techniques for Graph Reachability Queries"),
    "CSUR2026_Reachability_Survey_arxiv_full.md": (
        "2311.03542", "2025", "Indexing Techniques for Graph Reachability Queries"),
    # Ten tep chua "Allerton2025" nhung ban luu noi ro hoi thoi la AIES 2025.
    # "2109.00498" la arXiv ID cua mot bai khac bi trich dan trong ban luu.
    "Johnson_NNVerification_Allerton2025.md": (
        "", "2025",
        "Is Neural Network Verification Useful and What Is Its Role in AI Safety?"),
    # DLCR: tieu de bi "## " dan vao; lam sach.
    "DLCR_vldb2022.md": (
        None, "2022",
        "DLCR: Efficient Indexing for Label-Constrained Reachability Queries "
        "on Large Dynamic Graphs"),
    # Ban luu khong co dong "arXiv:" o header; nam lay tu arXiv API.
    "ActGov_2609.24446.md": (None, "2026", None),
    "AgentArmor_2508.01249.md": (None, "2025", None),
    "AgentGuard_2509.23864.md": (None, "2025", None),
    "CaMeL_2503.18813.md": (None, "2025", None),
    "DesignPatterns_2506.08837.md": (None, "2025", None),
    "Fides_IFC_2505.23643.md": (None, "2025", None),
    "NeuroTaint_2604.23374.md": (None, "2026", None),
    "PACE_2610.01349.md": (None, "2026", None),
    "PCAS_2602.16708.md": (None, "2026", None),
    "Progent_2504.11703.md": (None, "2025", None),
    "VEPA_2610.12813.md": (None, "2026", None),
    "VeriGuard_2510.05156.md": (None, "2025", None),
}


def extract_venue(text: str) -> str | None:
    """Thử nhận diện venue từ các mẫu thường gặp."""
    head = text[:4000]
    patterns = [
        r"(?:Published (?:as|at|in)\s+)([^\n]{3,80}?)(?:\.|\n|$)",
        r"(?:In Proceedings of\s+)([^\n]{3,80}?)(?:\.|\n|$)",
        r"(?:To appear in\s+)([^\n]{3,80}?)(?:\.|\n|$)",
        r"(?:Accepted (?:at|to)\s+)([^\n]{3,80}?)(?:\.|\n|$)",
    ]
    for pat in patterns:
        m = re.search(pat, head, re.IGNORECASE)
        if m:
            return normalize(m.group(1))[:120]
    return None


def main() -> int:
    if not os.path.isdir(PAPERS):
        print(f"KHONG THAY: {PAPERS}")
        return 1

    results = []
    for name in sorted(os.listdir(PAPERS)):
        if not name.lower().endswith(".md"):
            continue
        path = os.path.join(PAPERS, name)
        text = read_text(path)
        authors, src = extract_authors(text), "tu-dong"
        if name in OVERRIDES:
            over, src = OVERRIDES[name]
            if over is not None:
                authors = over
            src = f"XAC-MINH: {src}"
        title = extract_title(text)
        arxiv = extract_arxiv(text, prefer=name)
        year = extract_year(text)
        if name in OVERRIDE_META:
            o_arxiv, o_year, o_title = OVERRIDE_META[name]
            if o_arxiv is not None:
                arxiv = o_arxiv
            if o_year is not None:
                year = o_year
            if o_title is not None:
                title = o_title
        results.append({
            "file": name,
            "bytes": os.path.getsize(path),
            "title": title,
            "authors": authors,
            "author_source": src,
            "arxiv": arxiv,
            "year": year,
            "venue": extract_venue(text),
        })

    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(results, fh, ensure_ascii=False, indent=2)

    print("=" * 100)
    print("METADATA TRICH XUAT TU _tools/papers/ (CHI DOC)")
    print("=" * 100)
    for r in results:
        print()
        print(f"[{r['file']}]  ({r['bytes']} bytes)")
        print(f"  TIEU DE  : {r['title']}")
        if r["authors"]:
            print(f"  TAC GIA  : {', '.join(r['authors'][:8])}")
            print(f"  NGUON TG : {r['author_source']}")
        print(f"  ARXIV    : {r['arxiv']}")
        print(f"  NAM      : {r['year']}")
        if r["venue"]:
            print(f"  VENUE    : {r['venue']}")

    print()
    print(f"--> Ghi ra: {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
