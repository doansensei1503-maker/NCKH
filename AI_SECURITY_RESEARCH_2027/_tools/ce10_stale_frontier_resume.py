"""
CE-10 — Stale Frontier Resume (MỘT PHẦN GIẢ ĐỘC LẬP).

Mục đích
--------
Chứng minh bằng máy rằng `GrowFrontier` trong
`INDEPENDENT_RESEARCH_AUDIT/05_CORRECTED_APEX_ALGORITHM.md` §3.3 **không** phát hiện
cạnh mới nối từ một đỉnh đã nằm trong frontier, dẫn tới chứng nhận FALSE sai.

Tính độc lập
-------------
Tệp này TỰ VIẾT LẠI thuật toán từ mô tả tiếng Việt/Anh của đặc tả, KHÔNG import
`_tools/proto_target_aware.py` hay bất kỳ mã nghiên cứu nào khác.  Mục đích là để lỗi
được phát hiện bởi một thực thi độc lập với mã đã bị nghi ngờ.

Cảnh báo an toàn
-----------------
Tệp này chỉ dùng thư viện chuẩn của Python.  Không gọi mạng, không đọc/ghi tệp ngoài
tệp này, không thực thi mã nào khác trong workspace.

Cách chạy
---------
    py.exe _tools/ce10_stale_frontier_resume.py
"""

from __future__ import annotations

import sys
from dataclasses import dataclass, field

# Console của Windows mặc định dùng cp1252, không in được tiếng Việt có dấu.
# Ép UTF-8 cho stdout để tương thích với `fix_encoding.py` trong workspace.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass


# ---------------------------------------------------------------------------
# 1. Mô hình đồ thị nhãn — bản tối giản, chỉ phục vụ phản ví dụ
# ---------------------------------------------------------------------------


@dataclass
class Graph:
    """Đồ thị có hướng với nhãn trên mỗi cạnh."""

    adj: dict[str, list[tuple[str, str]]] = field(default_factory=dict)
    version: int = 0

    def add_vertex(self, v: str) -> None:
        self.adj.setdefault(v, [])

    def insert_edge(self, u: str, v: str, label: str) -> None:
        """Chèn cạnh (append-only)."""
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj[u].append((v, label))
        self.version += 1

    def out_edges(self, v: str) -> list[tuple[str, str]]:
        return self.adj.get(v, [])


# ---------------------------------------------------------------------------
# 2. Bản cài đặt TRUNG THỰC của GrowFrontier theo đặc tả §3.3
#    (mã giả được dịch nguyên văn, giữ nguyên cấu trúc)
# ---------------------------------------------------------------------------


def grow_frontier_v2(graph: Graph, s: str, psi: set[str], frontier: dict | None,
                     kappa_cap: int = 10**9) -> tuple[set[str], bool]:
    """Bản dịch trung thực của `GrowFrontier` trong §3.3 của đặc tả đã hiệu chỉnh.

    Trả về (frontier, abandoned).
    """
    if frontier is not None:
        f = set(frontier)
        work: list[str] = []
    else:
        f = set()
        work = []

    # --- Seed: các cạnh Ψ-ra của chính nguồn. ---
    for (w, lbl) in graph.out_edges(s):
        if lbl in psi and w not in f:
            f.add(w)
            work.append(w)

    # --- Đóng bão hòa: mọi cạnh Ψ-ra của mọi đỉnh trong F đều ở lại trong F. ---
    while work:
        v = work.pop()
        for (w, lbl) in graph.out_edges(v):
            if lbl in psi and w not in f:
                f.add(w)
                work.append(w)

    if len(f) > kappa_cap:
        return set(), True

    return f, False


# ---------------------------------------------------------------------------
# 3. Oracle độc lập: duyệt kiểm tra (BFS) trên đồ thị lọc theo policy
# ---------------------------------------------------------------------------


def brute_reach(graph: Graph, s: str, t: str, psi: set[str]) -> bool:
    """Oracle: t có bằng đường đi s→t chỉ dùng nhãn trong psi không?

    Không bao gồm đường đi độ dài 0 (quy ước: s == t được xử lý riêng).
    """
    if s == t:
        return True  # Convention D0
    seen = {s}
    stack = [s]
    while stack:
        v = stack.pop()
        for (w, lbl) in graph.out_edges(v):
            if lbl not in psi:
                continue
            if w == t:
                return True
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return False


# ---------------------------------------------------------------------------
# 4. Phản ví dụ CE-10
# ---------------------------------------------------------------------------


def build_ce10_graph() -> Graph:
    """Dựng đồ thị phản ví dụ CE-10.

    Bước 1: s --a--> x      (chính sách Ψ = {a})
    Bước 2: x --a--> t      (chèn SAU, đây là cạnh gây lỗi)
    """
    g = Graph()
    g.insert_edge("s", "x", "a")
    return g


def run_ce10() -> dict:
    """Chạy kịch bản CE-10 và trả về bằng chứng."""
    psi = {"a"}
    g = build_ce10_graph()

    # -- Trạng thái trước khi chèn cạnh thứ hai --
    f0, abandoned0 = grow_frontier_v2(g, "s", psi, frontier=None)
    truth_before = brute_reach(g, "s", "t", psi)

    # -- Chèn cạnh x --a--> t --
    g.insert_edge("x", "t", "a")

    # -- Frontier được TIẾP TỤC (resume) từ f0, đúng như đặc tả --
    f1, abandoned1 = grow_frontier_v2(g, "s", psi, frontier=f0)

    truth_after = brute_reach(g, "s", "t", psi)

    # -- Kết luận của thuật toán (theo Certify §3.4): t ∉ F ⇒ FALSE --
    algorithm_answer = "t" not in f1

    return {
        "graph_before": "s --a--> x",
        "graph_after": "s --a--> x --a--> t",
        "frontier_before": sorted(f0),
        "frontier_after": sorted(f1),
        "truth_before": truth_before,
        "truth_after": truth_after,
        "t_in_frontier_after": "t" in f1,
        "algorithm_answers_FALSE": algorithm_answer,
        "ground_truth_is_REACHABLE": truth_after,
        "UNSOUND": algorithm_answer and truth_after,
        "abandoned": abandoned1,
    }


# ---------------------------------------------------------------------------
# 5. Kiểm tra biến thể: cùng lỗi với nhiều nhãn và nhiều tầng
# ---------------------------------------------------------------------------


def run_variants() -> list[dict]:
    """Các biến thể của cùng lỗi, để xác nhận đây không phải sự cố của riêng một ví dụ."""
    out = []

    # (a) Đường đi dài 3: s -> x -> y -> t
    g = Graph()
    g.insert_edge("s", "x", "a")
    f0, _ = grow_frontier_v2(g, "s", {"a"}, None)
    g.insert_edge("x", "y", "a")
    g.insert_edge("y", "t", "a")
    f1, _ = grow_frontier_v2(g, "s", {"a"}, f0)
    out.append({
        "name": "a) đường đi dài 3",
        "truth": brute_reach(g, "s", "t", {"a"}),
        "algorithm_says_FALSE": "t" not in f1,
        "frontier": sorted(f1),
    })

    # (b) Nhãn khác trong cùng chính sách
    g = Graph()
    g.insert_edge("s", "x", "a")
    f0, _ = grow_frontier_v2(g, "s", {"a", "b"}, None)
    g.insert_edge("x", "t", "b")
    f1, _ = grow_frontier_v2(g, "s", {"a", "b"}, f0)
    out.append({
        "name": "b) nhãn khác (b) trong cùng chính sách",
        "truth": brute_reach(g, "s", "t", {"a", "b"}),
        "algorithm_says_FALSE": "t" not in f1,
        "frontier": sorted(f1),
    })

    # (c) Nhiều nguồn: chỉ một nguồn bị ảnh hưởng
    g = Graph()
    g.insert_edge("s1", "x", "a")
    g.insert_edge("s2", "y", "a")
    f1, _ = grow_frontier_v2(g, "s1", {"a"}, None)
    f2, _ = grow_frontier_v2(g, "s2", {"a"}, None)
    g.insert_edge("x", "t", "a")
    f1b, _ = grow_frontier_v2(g, "s1", {"a"}, f1)
    f2b, _ = grow_frontier_v2(g, "s2", {"a"}, f2)
    out.append({
        "name": "c) nhiều nguồn: s1 sai, s2 đúng",
        "truth_s1": brute_reach(g, "s1", "t", {"a"}),
        "algorithm_says_FALSE_s1": "t" not in f1b,
        "truth_s2": brute_reach(g, "s2", "t", {"a"}),
        "algorithm_says_FALSE_s2": "t" not in f2b,
        "frontier_s1": sorted(f1b),
        "frontier_s2": sorted(f2b),
    })

    # (d) Đối chứng: nếu KHÔNG resume (dựng lại từ đầu) thì đúng
    g = Graph()
    g.insert_edge("s", "x", "a")
    grow_frontier_v2(g, "s", {"a"}, None)
    g.insert_edge("x", "t", "a")
    f_rebuild, _ = grow_frontier_v2(g, "s", {"a"}, None)
    out.append({
        "name": "d) đối chứng: dựng lại từ đầu (KHÔNG resume)",
        "truth": brute_reach(g, "s", "t", {"a"}),
        "algorithm_says_FALSE": "t" not in f_rebuild,
        "frontier": sorted(f_rebuild),
    })

    return out


# ---------------------------------------------------------------------------
# 6. Chương trình chính
# ---------------------------------------------------------------------------


def main() -> int:
    print("=" * 78)
    print("CE-10 — PHẢN VÍ DỤ: FRONTIER CŨ KHÔNG QUÉT LẠI CẠNH MỚI")
    print("=" * 78)
    print()

    r = run_ce10()
    print("Kịch bản phản ví dụ (người dùng đề xuất):")
    print(f"  Trước : {r['graph_before']}")
    print(f"  Sau   : {r['graph_after']}")
    print()
    print(f"  Frontier trước khi chèn cạnh thứ hai : {r['frontier_before']}")
    print(f"  Frontier sau khi resume               : {r['frontier_after']}")
    print(f"  't' có trong frontier sau không?      : {r['t_in_frontier_after']}")
    print()
    print(f"  Sự thật (oracle BFS): t reachable = {r['ground_truth_is_REACHABLE']}")
    print(f"  Thuật toán trả lời FALSE?            : {r['algorithm_answers_FALSE']}")
    print()
    if r["UNSOUND"]:
        print("  ==> KẾT LUẬN: PHẢN VÍ DỤ HỢP LỆ. Thuật toán CHỨNG NHẬN FALSE SAI.")
        print("      Đây là vi phạm tính đúng đắn (soundness), hướng an toàn.")
    else:
        print("  ==> KẾT LUẬN: phản ví dụ KHÔNG tái hiện được trên bản cài đặt này.")
    print()

    print("-" * 78)
    print("CÁC BIẾN THỂ")
    print("-" * 78)
    for v in run_variants():
        print(f"  {v['name']}")
        for k, val in v.items():
            if k != "name":
                print(f"      {k}: {val}")
        print()

    print("=" * 78)
    print("NGUỒN NHÂN QUẢ")
    print("=" * 78)
    print("""
Lỗi nằm ở §3.3 của `05_CORRECTED_APEX_ALGORITHM.md`:

    // Seed: the source's own Ψ-out-edges.
    FOR EACH (w, ℓ') IN adj[s]:
        IF ℓ' ∈ Ψ AND w ∉ F:          <-- w đã có trong F thì KHÔNG vào work
            F[w] = 1; work.push(w)

    WHILE work ≠ []:                  <-- work rỗng => vòng lặp không chạy
        v = work.pop()
        ...

Khi resume, mọi đỉnh đã nằm trong F đều KHÔNG được đưa vào `work`. Vì vậy cạnh
Ψ mới xuất hiện từ một đỉnh đã thuộc F (ví dụ x --a--> t) không bao giờ được quét.

CHỨNG MINH TRONG `04_FORMAL_SOUNDNESS_PROOF.md` (Lemma 2, dòng ~325) nói:
    "The worklist re-scans the *newly affected* region and adds everything reachable."

Đó là một khẳng định về cơ chế mà MÃ GIẢ KHÔNG có.  Đây là lỗ hổng giữa chứng minh
và đặc tả — không phải lỗi trong chứng minh.
""")
    return 0 if r["UNSOUND"] else 1


if __name__ == "__main__":
    sys.exit(main())
