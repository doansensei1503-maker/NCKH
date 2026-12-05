# 11 — ORACLE THAM CHIẾU VÀ BỘ CHỨNG NHẬN VI SAI

> **Tài liệu tự học (teaching document)** cho tác giả của đề tài SARC / APEX.
>
> **SARC**: *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs*
> và thuật toán **APEX** (*Absence Proof EXactness* — tên làm việc tạm thời của chỉ mục đề xuất).
>
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật được ghi song ngữ ở lần xuất hiện đầu tiên.
> Tên bài báo, tên tác giả, DOI, công thức, tên biến và mã định danh giữ nguyên tiếng Anh.
>
> **Đối tượng:** biết Python cơ bản, yếu toán học, chưa có kinh nghiệm nghiên cứu.

---

## 0. Vì sao tài liệu này là tài liệu **quan trọng nhất** trong bộ

> **Trạng thái khoa học:**
> - Bộ chứng nhận vi sai (differential certification harness) là **đóng góp vô điều kiện** —
>   nó tồn tại được dưới **mọi** nhánh pivot D-A / D-B / D-C / D-D.
> - Nó **không** phụ thuộc vào việc chỉ mục APEX có tồn tại hay không.
> - Nó **đã** phát hiện ra ba lỗi soundness đã biết: **F-01** (biên cũ), **F-02** (gộp lớp
>   dưới xấp xỉ), **F-03** (bao đóng cũ). Xem `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §9.
>
> **Nhưng:** các ví dụ F-01/F-02/F-03 trong `07` là **bản dựng minh họa của tác giả**, ghi rõ là
> *"chưa phải phản chứng đã kiểm chứng"*. Bộ chứng nhận vi sai là thứ **biến** chúng thành
> phản chứng **thật**, có seed tái lập được.
>
> **Về các định lý:** **T1** (soundness), **T2** (đặc trưng không gian), **T3** (cận dưới),
> **T4** (chi phí khấu hao), **T5** (tính cực đại) đều là **PROPOSED — CHƯA CÓ LỜI CHỨNG MINH
> NÀO TỒN TẠI**. Bộ chứng nhận vi sai **không** thay thế được chứng minh, và tài liệu này
> **không** viết lời chứng minh cho bất kỳ định lý nào. Nó làm một việc khác: nó **phát hiện**
> chỗ sai, để bạn biết cần sửa gì trước khi đi tìm lời chứng minh.

---

## Mục lục (Table of Contents)

- [0. Vì sao tài liệu này là tài liệu quan trọng nhất trong bộ](#0-vì-sao-tài-liệu-này-là-tài-liệu-quan-trọng-nhất-trong-bộ)
- [1. Oracle: định nghĩa và tính độc lập](#1-oracle-định-nghĩa-và-tính-độc-lập)
  - [1.1. Ba hợp đồng của oracle](#11-ba-hợp-đồng-của-oracle)
  - [1.2. Vì sao oracle KHÔNG được viết lại từ mã chỉ mục](#12-vì-sao-oracle-không-được-viết-lại-từ-mã-chỉ-mục)
  - [1.3. Hai cài đặt oracle độc lập](#13-hai-cài-đặt-oracle-độc-lập)
  - [1.4. Những thứ oracle KHÔNG được làm](#14-những-thứ-oracle-không-được-làm)
- [2. Giao thức kiểm thử vi sai](#2-giao-thức-kiểm-thử-vi-sai)
  - [2.1. Vòng lặp cơ sở](#21-vòng-lặp-cơ-sở)
  - [2.2. Ba điều kiện then chốt](#22-ba-điều-kiện-then-chốt)
  - ](#23-luật-true-false-unknown)
  - [2.4. Bảy kiểm tra bổ sung](#24-bảy-kiểm-tra-bổ-sung)
- [3. Kiểm chứng chứng nhận bằng witness](#3-kiểm-chứng-chứng-nhận-bằng-witness)
  - [3.1. Ba loại witness](#31-ba-loại-witness)
  - [3.2. Cách một reviewer kiểm lại một `FALSE`](#32-cách-một-reviewer-kiểm-lại-một-false)
  - [3.3. Witness phải chứa gì](#33-witness-phải-chứa-gì)
  - [3.4. Vì sao witness quan trọng với `UNKNOWN`](#34-vì-sao-witness-quan-trọng-với-unknown)
- [4. Kiểm thử thuộc tính (property-based testing)](#4-kiểm-thử-thuộc-tính-property-based-testing)
  - [4.1. Mô hình Hypothesis được mô tả](#41-mô-hình-hypothesis-được-mô-tả)
  - [4.2. Bảy chiến lược sinh đồ thị](#42-bảy-chiến-lược-sinh-đồ-thị)
  - [4.3. Bảy thuộc tính cần kiểm tra](#43-bảy-thuộc-tính-cần-kiểm-tra)
  - [4.4. Thuộc tính bất biến metamorphic](#44-thuộc-tính-bất-biến-metamorphic)
- [5. Kiểm thử metamorphic](#5-kiểm-thử-metamorphic)
  - [5.1. Sáu quan hệ metamorphic tổng quát](#51-sáu-quan-hệ-metamorphic-tổng-quát)
  - [5.2. Bốn quan hệ metamorphic riêng cho bài toán này](#52-bốn-quan-hệ-metamorphic-riêng-cho-bài-toán-này)
  - [5.3. Bảng kiểm tra nhanh](#53-bảng-kiểm-tra-nhanh)
- [6. Checklist gói artefact](#6-checklist-gói-artefact)
- ](#7-ví-dụ-một-lần-kiểm-thử-vi-sai-thất-bại-và-cách-phân-loại)
- [8. Bài tập (10 bài, kèm đáp án)](#8-bài-tập-10-bài-kèm-đáp-án)
- [9. Vấn đề cần tác giả quyết định](#9-vấn-đề-cần-tác-giả-quyết-định)
- [Nguồn tham khảo](#nguồn-tham-khảo)

---

# 1. Oracle: định nghĩa và tính độc lập

## 1.1. Ba hợp đồng của oracle

**Định nghĩa 1.1 (Oracle).** Oracle là một **cài đặt độc lập** của ngữ nghĩa ba giá trị, trả
lời truy vấn trên một đồ thị đã cho, và **không** dùng bất kỳ mã nào của chỉ mục APEX.

Oracle có ba hợp đồng:

| # | Hợp đồng | Nghĩa là gì | Kiểm tra được bằng gì |
|---|---|---|---|
| **O-1** | **Đúng** | Với mọi \((s, t, \mathcal{P})\): oracle trả `TRUE` ⟺ tồn tại đường đi \(s \leadsto t\) thỏa mãn \(\mathcal{P}\) | Đối chiếu với oracle thứ hai |
| **O-2** | **Đầy đủ** | Với mọi \((s, t, \mathcal{P})\): oracle trả `TRUE` hoặc `FALSE` (không bao giờ `UNKNOWN`) | Kiểm tra kiểu trả về |
| **O-3** | **Độc lập** | Oracle **không** import, **không** gọi, và **không** chia sẻ cấu trúc dữ liệu với mã chỉ mục | Kiểm tra import bằng công cụ lint; review thủ công |

**Điểm về O-2.** Oracle của ta luôn trả `TRUE`/`FALSE` — nó **không** có khái niệm `UNKNOWN`.
Đây là đúng: `UNKNOWN` là quyết định **thiết kế** của chỉ mục (trả lời "không đủ thông tin"
mà không duyệt đồ thị), không phải thuộc tính của ngữ nghĩa. Ngữ nghĩa toán học của bài toán
là **hai giá trị**: hoặc có đường đi thỏa mãn, hoặc không.

## 1.2. Vì sao oracle KHÔNG được viết lại từ mã chỉ mục

Đây là điều quan trọng nhất của toàn bộ tài liệu, và người mới hay làm sai theo cách
"tiện nhất": viết oracle bằng cách gọi hàm `certify()` của chỉ mục và kiểm tra kết quả.

**Vì sao điều đó vô nghĩa:** nếu oracle dùng cùng mã với chỉ mục, thì khi mã đó **sai**, cả
hai **sai cùng cách**, và kiểm thử **không phát hiện được gì**. Bạn sẽ có một bài test xanh
tuyệt đối trên một thuật toán sai — và bạn sẽ tin vào đó.

**Sai lầm tương tự (tinh vi hơn):** oracle dùng cùng **cấu trúc dữ liệu** với chỉ mục (ví dụ
cùng cách biểu diễn antichain), chỉ khác thuật toán. Điều này cũng **không** đủ, vì lỗi
thường nằm ở **chính cách biểu diễn**, không chỉ ở thuật toán.

**Quy tắc thực hành — ba tầng độc lập:**

| Tầng | Thứ gì phải khác nhau giữa oracle và chỉ mục | Ví dụ |
|---|---|---|
| **T1 — Thuật toán** | Cách tìm đường đi | Oracle: DFS/BFS duyệt tất cả; Chỉ mục: tóm tắt antichain |
| **T2 — Cấu trúc dữ liệu** | Cách lưu thông tin | Oracle: không lưu gì, tính lại mỗi lần; Chỉ mục: \(S[v]\) dạng antichain |
| **T3 — Đường đi mã** | Không chung import, không chung module | `src/oracle/` **không** được `import` từ `src/apex/` |

**Tại sao T3 cần kiểm tra tự động:** vì người ta viết mã theo thói quen, và thói quen sẽ
kéo bạn về việc tái sử dụng. Một lệnh kiểm tra đơn giản:

```bash
# Oracle KHÔNG được import mã chỉ mục
grep -rn "from src.apex\|import apex\|from apex" src/oracle/ || echo "OK: oracle độc lập"
```

Chạy lệnh này trong CI. Nếu nó in ra bất cứ dòng nào, harness **không còn đáng tin**.

## 1.3. Hai cài đặt oracle độc lập

`RESEARCH_ROADMAP.md` P1 (Tuần 6) yêu cầu rõ:

> *"Include an independent brute-force **set-of-paths** implementation as a cross-check for the
> **set-of-label-sets** implementation."*

Đây là yêu cầu **rất** quan trọng, và lý do là: hai cài đặt có **thể thức tính khác nhau**,
nên chúng sai theo những cách khác nhau.

| | **Oracle A — set-of-paths** | **Oracle B — set-of-label-sets** |
|---|---|---|
| Ý tưởng | Duyệt **tất cả** đường đi, gom lại tập nhãn của mỗi đường | Duyệt tất cả đường đi nhưng **chỉ giữ** tập nhãn đã thỏa mãn |
| Cấu trúc | Danh sách/tập các `frozenset` nhãn của từng đường đi | Tập các `frozenset` nhãn thỏa mãn (đã lọc) |
| Bộ nhớ | **Tốn** — có thể tích lũy rất nhiều | **Ít hơn** — chỉ giữ kết quả |
| Lỗi đặc trưng | Lỗi ở **đếm đường đi** hoặc gom nhãn | Lỗi ở **điều kiện thỏa mãn** hoặc lọc |
| Kết luận | `TRUE` nếu tồn tại đường đi thỏa mãn | `TRUE` nếu tập nhãn thỏa mãn khác rỗng |

**Kỹ thuật đệ quy để hai oracle này thực sự khác nhau:**

```python
# Oracle A: duyệt đường đi, gom TẤT CẢ tập nhãn
def oracle_a_paths(G, s, t, policy):
    """Trả về tập tất cả tập nhãn của mọi đường đi s -> t."""
    labelsets = set()
    def dfs(node, visited, acc):
        if node == t:
            labelsets.add(frozenset(acc))
            return
        for (nxt, lam) in G.out_edges(node):
            if nxt in visited:
                continue          # DAG: visited chống lặp
            dfs(nxt, visited | {nxt}, acc | {lam})
    dfs(s, {s}, frozenset())
    return labelsets

# Oracle B: duyệt đường đi, CHỈ giữ tập nhãn thỏa mãn
def oracle_b_satisfying(G, s, t, policy):
    """Trả về tập các tập nhãn THỎA MÃN chính sách."""
    satisfying = set()
    def dfs(node, visited, acc):
        if node == t:
            if policy.satisfied_by(acc):
                satisfying.add(frozenset(acc))
            return
        for (nxt, lam) in G.out_edges(node):
            if nxt in visited:
                continue
            dfs(nxt, visited | {nxt}, acc | {lam})
    dfs(s, {s}, frozenset())
    return satisfying
```

**Điểm khác biệt then chốt:** Oracle A gom **mọi** tập nhãn rồi mới hỏi "có tập nào thỏa mãn
không"; Oracle B hỏi "tập này có thỏa mãn không" **ngay khi tìm thấy** và chỉ giữ lại khi đúng.
Lỗi ở hai chỗ khác nhau → chúng **bắt nhau**.

**Giao thức kiểm tra chéo bắt buộc:**

```
for mỗi (G, s, t, P):
    A = oracle_a_paths(G, s, t, P)
    B = oracle_b_satisfying(G, s, t, P)
    assert (A ∩ satisfying(P)) ≠ ∅  ⟺  B ≠ ∅
```

Và phải chạy giao thức này **trên toàn bộ** tập truy vấn của harness, **không** phải vài
trường hợp.

## 1.4. Những thứ oracle KHÔNG được làm

| KHÔNG | Vì sao |
|---|---|
| **Không** dùng chỉ mục APEX, dù chỉ một phần | Vi phạm O-3 |
| **Không** dùng thư viện chỉ mục đồ thị bên thứ ba (vd `networkx`) | Nó có thể che giấu lỗi của bạn, và bạn không kiểm soát được tính đúng đắn của nó |
| **Không** tối ưu hoá | Oracle **phải** chậm. Một oracle tối ưu sẽ có thêm bất biến (cache) và có thể sai |
| **Không** giới hạn kích thước đồ thị mà không ghi log | Bạn sẽ âm thầm bỏ qua các trường hợp khó nhất (đồ thị lớn = nhiều đường đi) |
| **Không** trả `UNKNOWN` | Oracle phải **trả lời** — đó là mục đích của nó |
| **Không** dùng cùng thuật toán "đệ quy có nhớ" cho cả hai oracle | Xem [§1.3](#13-hai-cài-đặt-oracle-độc-lập) — hai bản phải khác nhau một cách **có chủ ý** |

**Về việc giới hạn kích thước:** nếu oracle quá chậm trên đồ thị lớn, hãy giới hạn **oracle**
chứ **không** giới hạn chỉ mục — và **ghi rõ** giới hạn đó trong bài báo. Việc này tạo ra một
"vùng chỉ mục thắng" có thể bị hiểu nhầm, nên phải nói rõ: *"oracle was not run on
configurations with \(n > 10^4\); APEX's advantage in that regime is therefore **not
measured against a ground truth**."*

---

# 2. Giao thức kiểm thử vi sai

**Định nghĩa 2.1 (Bộ chứng nhận vi sai — differential certification harness).** Một hệ thống
kiểm thử so sánh **kết quả của chỉ mục** với **kết quả của một cài đặt độc lập** của cùng
ngữ nghĩa, trên **cùng một** chuỗi thao tác, và **báo động** khi chỉ mục trả `FALSE` trong khi
oracle nói không.

## 2.1. Vòng lặp cơ sở

```python
for seed in range(N_SEEDS):
    G = random_dag(labels=Sigma, n=n, seed=seed)
    idx = ApexIndex(G)                      # chỉ mục xây trên G
    for step in range(STEPS):
        op = random.choice(["insert", "query", "query_batch", "policy_change"])
        if op == "insert":
            u, v = random.sample(V, 2)
            lam = random.choice(Sigma)
            if not creates_cycle(G, u, v):
                G.add_edge(u, v, lam)
                idx.insert_edge(u, v, lam)   # PHẢI gọi CẢ HAI
        elif op == "query":
            s, t = random.sample(V, 2)
            Psi = random_policy(Sigma)
            ans = idx.certify(s, t, Psi)
            truth = brute_reach(G, s, t, Psi)
            if ans == FALSE:
                assert truth is False, f"false absence certificate at step {step}"
```

**Ba dòng được in đậm là ba dòng dễ sai nhất.** Đặc biệt dòng
`idx.insert_edge(u, v, lam)`: nếu bạn quên nó, bạn đang kiểm thử cái gì đó **không phải**
thuật toán động.

## 2.2. Ba điều kiện then chốt

`INDEPENDENT_RESEARCH_AUDIT/03_COUNTEREXAMPLES.md` §10.2 nêu rõ, và đây là những điều kiện
**thường bị bỏ sót nhất**:

### Điều kiện 1 — Chỉ mục và oracle phải thấy CÙNG một đồ thị

Một harness chèn vào đồ thị mà không chèn vào chỉ mục (hoặc ngược lại) **không kiểm tra được
gì cả**. Đây là **lỗi kiểm thử phổ biến nhất** trong thuật toán động.

**Cách phát hiện:** thêm một bài test riêng gọi là *divergence detector*:

```python
def test_index_and_graph_stay_in_sync():
    """Sau MỌI thao tác chèn, chỉ mục và đồ thị phải thống nhất."""
    G = random_dag(labels=Sigma, n=50, seed=7)
    idx = ApexIndex(G)
    for step in range(200):
        u, v = random.sample(list(G.vertices), 2)
        lam = random.choice(Sigma)
        if not creates_cycle(G, u, v):
            G.add_edge(u, v, lam)
            idx.insert_edge(u, v, lam)
        # So số cạnh
        assert idx.edge_count() == G.edge_count(), (
            f"Divergence tại bước {step}: chỉ mục {idx.edge_count()} cạnh, "
            f"đồ thị {G.edge_count()} cạnh"
        )
```

Nếu bài test này **không** tồn tại trong harness của bạn, hãy thêm vào **ngay**.

### Điều kiện 2 — Truy vấn phải xen kẽ với lần chèn

Chỉ kiểm thử trên đồ thị **tĩnh** **không** tìm được F-01 (biên cũ) — vì F-01 chỉ xuất
hiện khi có cạnh mới chèn **giữa hai lần truy vấn**. Đây chính là lý do F-01/F-02/F-03
lọt qua bộ test hiện có (`verify_theorem.py`), theo `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §9.5.

**Quy tắc bắt buộc:** tỉ lệ thao tác truy vấn trong chuỗi phải **≥ 50 %**. Nếu không, bạn
đang viết một bài test về hiệu năng chèn, không phải về soundness.

### Điều kiện 3 — Oracle phải độc lập

Xem [§1.2](#12-vì-sao-oracle-không-được-viết-lại-từ-mã-chỉ-mục).

## 2.3. Luật TRUE / FALSE / UNKNOWN

Bộ chứng nhận phải kiểm tra **ba luật**, không chỉ một:

| Luật | Điều kiện | Nếu vi phạm |
|---|---|---|
| **L-1: Không âm giả** | Chỉ mục trả `FALSE` ⟹ oracle nói **không** có đường đi thỏa mãn | **LỖI NGHIÊM TRỌNG** — vi phạm điều kiện soundness. Dừng mọi thứ |
| **L-2: Không dương giả vô hại** | Chỉ mục trả `TRUE` ⟹ oracle nói **có** đường đi thỏa mãn | Dương giả — **được phép** về mặt soundness, nhưng phải **đếm và báo cáo** (nó ảnh hưởng đến hiệu năng và tới ý nghĩa của CAR) |
| **L-3: `UNKNOWN` là hợp lệ** | Chỉ mục trả `UNKNOWN` ⟹ **không** kết luận được | Hợp lệ — nhưng **phải** kiểm tra rằng nó **không** xảy ra khi oracle nói "có" (tức `UNKNOWN` không được che một sự thật đã biết) |

**Về L-2:** đây là điểm mà người mới hiểu sai. Theo `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §6.2:
*"TRUE không phải là lời hứa soundness. Điều kiện soundness chỉ ràng buộc `FALSE`. Nếu chỉ mục
nói TRUE mà thực tế không có đường đi, đó là dương giả — được phép, chỉ tốn kém thôi."*

Vậy tại sao phải đếm? Vì dương giả **làm tăng CAR một cách giả** — nếu bạn trả `TRUE` cho
thứ không có, bạn không mất mất gì về mặt soundness, nhưng bạn **không** được báo cáo
"chỉ mục của chúng tôi trả đúng" một cách chung chung.

**Tỉ lệ L-2 phải được báo cáo trong bài báo** — dưới tên **precision** của nhánh `TRUE`.
Đây là một metric mà ít bài làm, và nó **bảo vệ** bạn.

**Về L-3 (chi tiết):** nếu oracle nói "có đường đi thỏa mãn" (`TRUE` theo oracle) mà chỉ mục
trả `UNKNOWN`, đó **không phải lỗi soundness** — đó là hệ quả của việc chỉ mục một phần.
Nhưng nó **phải** được đếm, vì nó cho biết chỉ mục "bỏ lỡ" bao nhiêu. Metric này gọi là
**recall** của nhánh `TRUE`, và nó là thứ định nghĩa `CAR` có ý nghĩa hay không.

## 2.4. Bảy kiểm tra bổ sung

`INDEPENDENT_RESEARCH_AUDIT/03_COUNTEREXAMPLES.md` §10.3 liệt kê các kiểm tra bổ sung; mỗi
kiểm tra bắt một lỗi cụ thể:

| # | Kiểm tra | Bắt được | Cách viết |
|---|---|---|---|
| **T-1** | **Bão hoà** (saturation) sau mỗi lần chèn | F-01, F-04 | Tính lại tóm tắt từ đầu; so sánh với tóm tắt tăng dần |
| **T-2** | **Tính hợp lệ** (version/validity): mọi biên đã cache đều hiện hành | F-01, F-08 | Kiểm tra số phiên bản/kỷ nguyên trên mọi mục cache |
| **T-3** | **Siêu tập bao đóng**: \(U_{\text{thật}}(v) \subseteq U[v]\), tính lại từ đầu | F-03 | Tính bao đóng thật bằng DFS; kiểm tra chứa |
| **T-4** | **Chứa hàm** (containment) nếu còn giữ gộp lớp: \(F_\Psi(s) \subseteq F\) cho mỗi thành viên | F-02 | Kiểm tra hợp biên, không kiểm tra biên đại diện |
| **T-5** | **Trường hợp suy biến**: \(s = t\) không bao giờ trả `FALSE`, ở **cả** `certify` lẫn `query_batch` | F-05 | Kiểm tra riêng hai đường vào |
| **T-6** | **Chu trình**: mọi lần chèn giữ tính acyclic | F-09 | Kiểm tra DAG sau mỗi lần chèn |
| **T-7** | **Chi phí**: công việc mỗi lần chèn nằm trong cận khấu hao | F-06, F-07 | Đo thời gian chèn; kiểm tra tổng trên một chuỗi chèn |

**Về T-4 — điểm tinh tế và quan trọng.** `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §9.2 giải thích
F-02: khi gộp lớp, biên chia sẻ được tính bằng cách mở rộng **từ đại diện**, nên nó **nhỏ hơn**
hợp của các biên thành viên — tức là **nội xấp xỉ dưới**, hướng duy nhất mà một chứng nhận vắng
mặt có thể sai.

Vì vậy kiểm tra đúng không phải "biên của đại diện" mà là "**hợp** của các biên thành viên".
Một kiểm tra so sánh sai sẽ **bỏ sót** đúng lớp lỗi này.

**Về T-1 — vì sao "tính lại từ đầu" là mẹo mạnh nhất.** Cách kiểm tra tổng quát nhất cho
mọi lỗi cache: **tính lại toàn bộ chỉ mục từ đầu** (bằng một hàm `rebuild_from_scratch`)
rồi so sánh kết quả với chỉ mục tăng dần. Nếu hai cái khác nhau, bạn đã có một lỗi — không
cần biết trước lỗi nào.

Cái giá: `rebuild_from_scratch` là \(O(\lvert V\rvert)\) hoặc hơn, nên kiểm tra này **chỉ chạy
trên đồ thị nhỏ**. Đó là một đánh đổi chấp nhận được: 1 000 bản thể hiện nhỏ với kiểm tra
đầy đủ có giá trị hơn 10⁶ bản thể hiện lớn mà không kiểm tra gì.

---

# 3. Kiểm chứng chứng nhận bằng witness

## 3.1. Ba loại witness

Khi chỉ mục trả `FALSE`, nó phải kèm theo một **đối tượng chứng nhận** (certificate) mà người
khác có thể **kiểm tra lại độc lập** mà không tin vào chỉ mục.

| Loại | Nội dung | Kiểm chứng thế nào |
|---|---|---|
| **W-1: Phủ định bao đóng** | "Tập nhãn khả đạt của \(s\) không giao với chính sách" | Kiểm tra \(U[s] \cap \mathcal{P} = \varnothing\) và \(U[s]\) là **bao đóng thật** |
| **W-2: Đường chặn** (blocking cut) | "Mọi đường đi từ \(s\) tới \(t\) đều phải đi qua một đỉnh/cạnh không thỏa mãn" | Kiểm tra bằng cách **cắt** đồ thị tại điểm chặn và thấy \(t\) không còn khả đạt |
| **W-3: Phiên bản + kỷ nguyên** | "Tóm tắt dùng để trả lời là bản \(k\), hợp lệ tại thời điểm chèn \(j\)" | Kiểm tra số phiên bản khớp với lịch sử chèn |

> **Trạng thái:** Đây là **ĐỀ XUẤT** — thiết kế của tài liệu này, chưa được hiện thực hoá.
> Tài liệu `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §6 nói rõ rằng `project` và `members(σ)` là
> hai đối tượng được xếp hạng **A-UNDEFINED** — chưa có đặc tả. Việc định nghĩa cơ chế sinh
> witness **chưa** được thực hiện và là **việc của tác giả**.

## 3.2. Cách một reviewer kiểm lại một `FALSE`

Đây là kịch bản cụ thể mà bạn phải làm cho reviewer:

> *"Chỉ mục của bạn nói không có đường đi thỏa mãn. Chứng minh đi."*

**Bước 1 — Reviewer đọc witness.** Witness phải **tự chứa** đủ thông tin để kiểm tra mà
không cần truy cập vào trạng thái nội bộ của chỉ mục.

**Bước 2 — Reviewer kiểm tra tính toàn vẹn của witness.**
- Với **W-1**: \(U[s]\) phải chứa mọi tập nhãn của mọi đường đi từ \(s\). Cách kiểm tra độc
  lập: **duyệt toàn bộ đồ thị từ \(s\)** và thu thập tập nhãn — rồi kiểm tra
  \(U[s] \supseteq\) tập thu thập được.
- Với **W-2**: kiểm tra rằng sau khi **cắt** tại điểm chặn, \(t\) **không** còn khả đạt từ
  \(s\) — một kiểm tra duyệt đồ thị đơn giản.
- Với **W-3**: kiểm tra số phiên bản của mọi mục cache được dùng trong câu trả lời, và
  kiểm tra chúng khớp với lịch sử chèn.

**Bước 3 — Reviewer kết luận.** Nếu witness hợp lệ, reviewer có **chứng nhận độc lập** rằng
không có đường đi thỏa mãn. Nếu witness **không** hợp lệ, chứng nhận bị bác bỏ.

**Đây chính là ý nghĩa của "chứng nhận" (certificate).** Một chỉ mục nói "không" mà không
có witness chỉ là một **phỏng đoán** — và hệ thống giám sát heuristic cũng nói "không" được.
Sự khác biệt **duy nhất** là ở chỗ này.

## 3.3. Witness phải chứa gì

Một witness **tốt** phải có:

| Trường | Ví dụ | Vì sao |
|---|---|---|
| **Định danh truy vấn** | \((s, t, \mathcal{P})\) | Reviewer phải biết đang kiểm tra cái gì |
| **Phiên bản chỉ mục** | `index_version = 142, graph_epoch = 87` | Để xác nhận witness không cũ |
| **Loại witness** | `W-1` / `W-2` / `W-3` | Để reviewer biết **quy trình kiểm tra** nào áp dụng |
| **Nội dung** | \(U[s]\) hoặc tập điểm chặn | Nội dung kiểm chứng |
| **Tham chiếu kiểm chứng** | `"verify": "python -m harness.verify_witness witness.json"` | Để có **một lệnh** kiểm tra |
| **Kết quả kiểm chứng** | `{"verified": true, "checks": 3, "checks_passed": 3}` | Để reviewer không phải tự viết script |

**Điểm quan trọng:** dòng **"tham chiếu kiểm chứng"** biến witness từ "thứ gì đó để đọc" thành
"thứ gì đó **để chạy**". Đó là khác biệt giữa một tuyên bố và một **bằng chứng có thể kiểm tra**.

## 3.4. Vì sao witness quan trọng với `UNKNOWN`

`UNKNOWN` là câu trả lời "tôi không đủ thông tin". Nhưng một `UNKNOWN` **không có witness**
vẫn có thể là một lời trả lời **vô nghĩa** — hoặc tệ hơn, một cách né tránh.

**Hỏi thêm một câu:** "`UNKNOWN` này có **lý do** không?" Nếu câu trả lời là "vì điều kiện
`FRESH` không đúng", thì `UNKNOWN` đó có **nội dung** — nó nói "tôi sẽ chứng nhận được
ngay khi đồ thị thay đổi". Nếu câu trả lời là "vì không biết", thì `UNKNOWN` đó là **rác**.

**Đề xuất (ĐỀ XUẤT):** `UNKNOWN` nên mang theo một **lý do phân loại**:

| Mã lý do | Nghĩa | Ý nghĩa vận hành |
|---|---|---|
| `FRESH_FAIL` | Điều kiện `FRESH(s, P)` không đúng | Có thể chứng nhận sau khi có thay đổi đồ thị |
| `PROJECT_EMPTY` | `project(S[s], P)` rỗng | Chắc chắn không chứng nhận được với chính sách này |
| `MEMBERS_MISS` | Có tập nhãn thỏa mãn nhưng `members` không chứa \(t\) | Cần thăm dò đồ thị |
| `BOUND` | Không trả lời trong ngân sách thời gian | Cần tăng thời gian hoặc dùng phương pháp khác |

**Vì sao đây là đề xuất có giá trị thực tế:** nó biến `UNKNOWN` từ một **kết quả trống** thành một
**chỉ dẫn hành động**. Một monitor nói "`UNKNOWN` vì `FRESH_FAIL`, hãy thử lại sau khi có
thay đổi" là **có dụng** cho người vận hành; một monitor chỉ nói "không biết" thì không.

> **Ghi chú:** Metric này chưa có tiền lệ đã xác minh trong văn học mà tôi biết. Nếu bạn đưa nó
> vào bài báo, hãy trích dẫn nó như một **đóng góp thiết kế** (design contribution) của bạn,
> **không** như một thứ đã có. Xem VĐ-2.

---

# 4. Kiểm thử thuộc tính (property-based testing)

## 4.1. Mô hình Hypothesis được mô tả

> **Trạng thái:** phần này **mô tả** cách kiểm thử thuộc tính sẽ hoạt động. **Nó không
> implement** và **không** báo cáo kết quả. `08_PHUONG_AN_DU_LIEU.md` §7.4 nói rõ nguyên tắc:
> *"Thiết kế và implement bộ sinh là **việc của tác giả**."*

**Hypothesis** là thư viện kiểm thử thuộc tính của Python. Thay vì viết `assert` cho một
trường hợp cụ thể, bạn viết **thuộc tính** (property) và để Hypothesis **sinh** ra hàng trăm
trường hợp khó một cách có hệ thống.

**Ba khái niệm:**

| Khái niệm | Nghĩa là gì | Ví dụ trong dự án này |
|---|---|---|
| **Strategy** | Cách sinh dữ liệu | `st.builds(...)` cho một cặp `(s, t, P)` hợp lệ |
| **Composite strategy** | Kết hợp nhiều strategy | Đồ thị + chính sách + truy vấn |
| **Shrinking** | Khi một trường hợp thất bại, Hypothesis **thu nhỏ** nó về trường hợp tối giản | Từ 200 đỉnh về 4 đỉnh |

**Shrinking là phần có giá trị nhất** cho nghiên cứu này: một lỗi soundness được thu nhỏ về
5 đỉnh và 2 cạnh là một lỗi mà bạn có thể **đưa vào bài báo** làm ví dụ minh họa, và một lỗi
thu nhỏ về 5 đỉnh là một lỗi bạn có thể **chứng minh bằng tay**.

**Ví dụ (minh họa, chưa implement):**

```python
from hypothesis import given, settings, HealthCheck
import hypothesis.strategies as st

@st.composite
def labelled_dags(draw, max_n=12, max_labels=3):
    """Sinh DAG có nhãn, nhỏ, với đỉnh được đánh số tôpông."""
    n = draw(st.integers(min_value=2, max_value=max_n))
    sigma = draw(st.lists(st.sampled_from("abc"), min_size=1,
                          max_size=max_labels).map(lambda xs: sorted(set(xs))))
    edges = draw(st.lists(
        st.tuples(st.integers(0, n - 1), st.integers(0, n - 1),
                  st.sampled_from(sigma)),
        max_size=4 * n))
    # Chỉ giữ cạnh đi từ đỉnh thấp hơn sang đỉnh cao hơn -> chắc chắn acyclic
    edges = [(u, v, l) for (u, v, l) in edges if u < v]
    return n, sigma, edges

@settings(max_examples=500, deadline=None,
          suppress_health_check=[HealthCheck.too_slow])
@given(labelled_dags())
def test_apex_never_says_false_when_a_path_exists(case):
    n, sigma, edges = case
    G = build_dag(n, edges)
    idx = ApexIndex(G)
    s, t = random.Random(0).sample(range(n), 2)
    P = random_policy(sigma, seed=1)
    ans = idx.certify(s, t, P)
    if ans == FALSE:
        assert not brute_reach(G, s, t, P), "âm tính giả!"
```

**Ghi chú quan trọng về `deadline`:** `deadline=None` là bắt buộc trong dự án này. Mặc định
Hypothesis giới hạn 200 ms mỗi ví dụ; oracle brute-force trên đồ thị lớn sẽ **vi phạm** điều
đó và Hypothesis sẽ báo lỗi — một lỗi **giả** che mất lỗi thật.

## 4.2. Bảy chiến lược sinh đồ thị

Harness phải sinh đồ thị theo **nhiều chiến lược**, không chỉ một:

| # | Chiến lược | Sinh cái gì | Bắt lỗi gì |
|---|---|---|---|
| **G-1** | DAG nhỏ tùy ý | \(n \le 12\), cạnh ngẫu nhiên có hướng | Lỗi logic cơ bản |
| **G-2** | DAG hình thang | Mỗi đỉnh có 1–2 cha, nhiều đỉnh lá | Lỗi ở cấu trúc cây |
| **G-3** | DAG "bụi" (dense) | Cạnh xác suất cao, nhiều đường đi | Lỗi ở **tích số đường đi** — nơi oracle dễ hụt |
| **G-4** | DAG chuỗi dài | Một đường dài \(n\) cạnh | Lỗi ở độ sâu đệ quy, stack overflow |
| **G-5** | DAG nhiều nhãn | \(\sigma\) lớn, nhãn lặp lại | Lỗi ở **tích số nhãn** |
| **G-6** | DAG nhãn tương quan | Nhãn theo hồ sơ, không i.i.d. | Lỗi chỉ xuất hiện khi nhãn tương quan |
| **G-7** | DAG "chống đối kháng" | Được sinh để **phá** chỉ mục (xem [§5.2](#52-bốn-quan-hệ-metamorphic-riêng-cho-bài-toán-này)) | Lỗi ở cơ chế `FRESH` |

**Vì sao chiến lược G-3 quan trọng:** khi đồ thị có nhiều đường đi, oracle A (gom mọi tập
nhãn) và oracle B (chỉ giữ tập thỏa mãn) **khác nhau rõ nhất** — chính xác lúc bạn cần hai
oracle bắt nhau.

**Về G-7:** đây là chiến lược **có mục tiêu**. Xem `ALGORITHM_REVIEW.md` §6: *"Adversarial
insertion sequences — insert a node that closes a satisfying path that was previously absent.
This is the targeted attack on freshness."*

## 4.3. Bảy thuộc tính cần kiểm tra

| # | Thuộc tính | Phát biểu | Ưu tiên |
|---|---|---|---|
| **P-1** | **Không âm giả** | `certify == FALSE` ⟹ không tồn tại đường đi thỏa mãn | **Tuyệt đối** |
| **P-2** | **Không dương giả trên `TRUE`** | `certify == TRUE` ⟹ tồn tại đường đi thỏa mãn | Cao |
| **P-3** | **Đơn điệu của `contribute`** | \(S \subseteq S' \Rightarrow \text{contribute}(S, \lambda) \subseteq \text{contribute}(S', \lambda)\) | Cao (bổ đề P1) |
| **P-4** | **Giao khoán/liên kết của `join`** | Thứ tự duyệt các cha không ảnh hưởng kết quả | Cao (bổ đề P3) |
| **P-5** | **Tính siêu tập** | Tóm tắt chứa mọi tập nhãn thật của đỉnh | Cao |
| **P-6** | **Tính đơn điệu của `FRESH`** | Thêm cạnh không làm `FRESH` đi từ đúng sang sai | Trung bình |
| **P-7** | **Tính xác định** | Cùng đầu vào ⟹ cùng đầu ra (không non-determinism) | Cao |

**Về P-6 — điều kiện monotonicity của `FRESH`.** Vì `FRESH` phụ thuộc vào lịch sử chèn
(`FRESH(s, P)` là hàm của \((s, P, \text{insertion log})\)), nên khi thêm cạnh, `FRESH` có thể
chỉ đi từ **đúng** sang **sai** — và **không bao giờ** ngược lại. Đây là một thuộc tính **rất
quan trọng** về tính an toàn của cơ chế: nó đảm bảo một chứng nhận đã cấp **không** bị thu hồi
một cách im lặng.

Đây là **ĐỀ XUẤT** — điều kiện monotonicity cụ thể phụ thuộc vào định nghĩa cuối cùng của
`FRESH`, mà `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §7 nói là **đối tượng còn để ngỏ**. Việc
chính xác hoá `FRESH` là **VĐ-3** ở [§9](#9-vấn-đề-cần-tác-giả-quyết-định).

## 4.4. Thuộc tính bất biến metamorphic

**Định nghĩa 4.1 (Thuộc tính metamorphic).** Một thuộc tính phát biểu rằng: nếu ta biến đổi
đầu vào theo một cách **đã biết trước** \(T\), thì đầu ra phải biến đổi theo một cách
**đã biết trước** \(T'\), **không phụ thuộc** vào việc chỉ mục có đúng hay không.

**Vì sao mạnh hơn kiểm thử thuộc tính thông thường:** thuộc tính metamorphic **không cần
oracle**! Nó chỉ cần **hai lần chạy** của cùng chỉ mục trên hai đầu vào liên hệ với nhau.
Điều này làm nó đặc biệt giá trị ở kích thước mà oracle không chạy nổi.

**Đây là lý do metamorphic testing là công cụ **bổ sung** cho kiểm thử vi sai, không thay thế
nó.** Xem [§5](#5-kiểm-thử-metamorphic).

---

# 5. Kiểm thử metamorphic

## 5.1. Sáu quan hệ metamorphic tổng quát

| # | Quan hệ | Biến đổi | Kết quả mong đợi |
|---|---|---|---|
| **M-1** | **Đổi nhãn cạnh** (relabelling) | Gán lại nhãn của các cạnh theo một phép hoán vị \(\pi: \mathcal{L} \to \mathcal{L}\) | Chỉ mục với \(\pi(G)\) và chính sách \(\pi(\mathcal{P})\) phải cho **cùng** câu trả lời |
| **M-2** | **Đánh số lại đỉnh** (node renumbering) | Đổi nhãn đỉnh \(v \mapsto \sigma(v)\), giữ nguyên cạnh | Câu trả lời cho \((s,t,\mathcal{P})\) và \((\sigma(s), \sigma(t), \mathcal{P})\) phải **giống nhau** |
| **M-3** | **Đảo thứ tự cạnh** (edge reordering) | Đảo thứ tự lưu cạnh trong cấu trúc dữ liệu | Kết quả phải **giống hệt** (kiểm tra non-determinism) |
| **M-4** | **Đảo thứ tự đỉnh** | Đảo thứ tự duyệt các cha | Kết quả phải **giống hệt** (kiểm tra bổ đề P3) |
| **M-5** | **Siêu tập chính sách** (policy superset) | \(\mathcal{P}' \supseteq \mathcal{P}\) (nghĩa là thêm một tập nhãn bắt buộc) | Tập truy vấn trả `TRUE` với \(\mathcal{P}\) **phải** là tập con của tập trả `TRUE` với \(\mathcal{P}'\) |
| **M-6** | **Thêm đỉnh biệt lập** | Thêm một đỉnh \(z\) không có cạnh vào/ra | Câu trả lời cho mọi cặp cũ phải **giống hệt** |

**Về M-1 — một chi tiết quan trọng.** Phép hoán vị \(\pi\) phải áp dụng **đồng thời** cho cả
nhãn cạnh **và** chính sách. Nếu bạn chỉ đổi nhãn cạnh mà không đổi chính sách, bạn đang đổi
**bài toán**, và kết quả **không** phải giống nhau — đó không phải lỗi của chỉ mục.

**Về M-5 — đây là quan hệ quan trọng nhất về mặt soundness.** Chính sách superset khó hơn
(tập nhãn bắt buộc nhiều hơn) ⟹ **ít** đường đi thỏa mãn hơn. Vì vậy:

- Tập `TRUE` với \(\mathcal{P}'\) ⊆ tập `TRUE` với \(\mathcal{P}\).
- Tập `FALSE` với \(\mathcal{P}\) ⊆ tập `FALSE` với \(\mathcal{P}'\).

**Quan hệ này là một kiểm tra âm tính giả độc lập với oracle**: nếu chỉ mục trả `FALSE` cho
một truy vấn với chính sách superset mà lại trả `TRUE` cho chính sách con, đó là **âm tính
giả** — bắt được mà **không cần oracle**.

## 5.2. Bốn quan hệ metamorphic riêng cho bài toán này

Ngoài sáu quan hệ tổng quát, bài toán này có bốn quan hệ riêng, đặc trưng cho ngữ nghĩa nhãn:

| # | Quan hệ | Biến đổi | Kết quả mong đợi | Vì sao riêng cho bài toán này |
|---|---|---|---|---|
| **M-7** | **Mở rộng nhãn cạnh** | Thêm một nhãn vào một cạnh (tập nhãn đường đi **lớn hơn**) | Tập `TRUE` với chính sách con **phải** gồm tập `TRUE` cũ (vì nhãn nhiều hơn ⟹ thỏa mãn nhiều hơn) | Kiểm tra tính **đơn điệu của tập nhãn** |
| **M-8** | **Siêu tập đường đi** | Thêm một cạnh (tạo thêm đường đi) | Tập `TRUE` phải **chỉ lớn thêm**, không được thu nhỏ — tức chỉ mục không được mất đường đi | Bắt F-01/F-03: nếu chỉ mục **co** lại khi thêm cạnh, đó là dấu hiệu cache lỗi thời |
| **M-9** | **Thu hẹp chính sách theo nhãn** | \(\mathcal{P} = \{\{l\}\}\) → \(\mathcal{P}' = \{\{l, l'\}\}\) | Tập `TRUE` phải **thu nhỏ**; tập `FALSE` phải **lớn thêm** | Kiểm tra ràng buộc nhãn có được xử lý đúng, không phải chỉ "có nhãn / không nhãn" |
| **M-10** | **Chèn đối địch** | Chèn một đỉnh đóng một đường đi thỏa mãn vốn vắng mặt | Chỉ mục phải trả `TRUE` hoặc `UNKNOWN` — **tuyệt đối không** `FALSE` | Đòn tấn công có mục tiêu vào cơ chế `FRESH` |

**Về M-10 — đây là quan hệ quan trọng nhất trong bốn quan hệ này.** Nó là đòn tấn công trực
tiếp vào điểm yếu được ghi nhận: `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §9.4 kết luận rằng cả
F-01, F-02 và F-03 đều là biểu hiện của **một** nguyên nhân gốc — *"các bộ nhớ đệm hiện
thực hoá được phép đi lỗi thời, và sự lỗi thời dưới chèn append-only là một nội xấp xỉ
dưới"*.

**Cách kiểm tra M-10 không cần oracle:**

```python
def test_adversarial_insert_never_produces_false():
    """Chèn một đỉnh đóng đường đi thỏa mãn vốn vắng mặt."""
    G = random_dag(labels=Sigma, n=30, seed=11)
    idx = ApexIndex(G)
    # Tìm một cặp (s, t) hiện chưa có đường đi thỏa mãn
    s, t, P = find_absent_satisfying_pair(G, Sigma)
    assert idx.certify(s, t, P) != FALSE     # trước khi chèn
    # Chèn cạnh đóng đường đi
    lam = choose_label_in_policy(P)
    G.add_edge(s, t, lam)
    idx.insert_edge(s, t, lam)
    ans = idx.certify(s, t, P)
    assert ans != FALSE, (
        "âm tính giả sau chèn đối địch: đường đi thỏa mãn đã tồn tại "
        f"nhưng chỉ mục vẫn trả FALSE (s={s}, t={t})"
    )
```

**Lưu ý:** bài test này **không** cần oracle — nó chỉ cần biết rằng sau khi chèn cạnh
\(s \xrightarrow{\lambda} t\) với \(\lambda\) thỏa mãn \(\mathcal{P}\), đường đi đó **chắc chắn**
tồn tại. Đây là một kiểm tra **rẻ** và **mạnh**, và nó nên chạy ở tần suất cao.

## 5.3. Bảng kiểm tra nhanh

Dùng bảng này như một checklist trước khi nộp artefact:

| # | Quan hệ | Kiểm tra tự động? | Chạy trên đồ thị lớn? | Chạy hàng triệu lần? |
|---|---|---|---|---|
| M-1 Đổi nhãn | ✅ | ✅ | ✅ |
| M-2 Đánh số lại đỉnh | ✅ | ✅ | ✅ |
| M-3 Đảo thứ tự cạnh | ✅ | ✅ | ✅ |
| M-4 Đảo thứ tự đỉnh | ✅ | ✅ | ✅ |
| M-5 Siêu tập chính sách | ✅ | ✅ | ✅ |
| M-6 Thêm đỉnh biệt lập | ✅ | ✅ | ✅ |
| M-7 Mở rộng nhãn cạnh | ✅ | ⚠️ cần giải thích | ✅ |
| M-8 Siêu tập đường đi | ✅ | ⚠️ cần giải thích | ✅ |
| M-9 Thu hẹp chính sách | ✅ | ✅ | ✅ |
| M-10 Chèn đối địch | ✅ | ✅ | ✅ |

**Về "cần giải thích" ở M-7 và M-8:** vì nhãn và cạnh là **dữ liệu đầu vào**, khi bạn biến đổi
chúng, bạn đang thay đổi bài toán — và có những biến đổi mà kết quả **không** bảo toàn (ví dụ
thêm cạnh có thể làm giảm *tập* `TRUE` được chứng nhận, vì chỉ mục có thể phải trả `UNKNOWN`
thay vì `FALSE`). Vì vậy quan hệ đúng là: **tập các cặp có đường đi thỏa mãn** chỉ **lớn thêm**,
còn **câu trả lời của chỉ mục** thì không nhất thiết giữ nguyên. Hãy phát biểu quan hệ đúng
trong mã test.

---

# 6. Checklist gói artefact

Bộ chứng nhận vi sai phải được đóng gói sao cho người khác **tái lập được** và **kiểm tra
được**. Dựa trên `09_PHUONG_PHAP_NGHIEN_CRU.md` §9.2 và §9.3:

| # | Hạng mục | Yêu cầu cụ thể | Kiểm tra được bằng gì |
|---|---|---|---|
| **A-1** | **Mã nguồn** | Kho riêng, giấy phép rõ ràng (MIT hoặc Apache-2.0), có commit hash **được trích dẫn trong bài báo** | `LICENSE` tồn tại; hash trong bài báo khớp commit |
| **A-2** | **Hạt giống** | Tất cả seed dùng trong kết quả, trong một tệp, **commit cùng kết quả** | `seeds.json` |
| **A-3** | **Môi trường** | `requirements.txt` **có ghim phiên bản**; ghi phiên bản Python | `python --version` ghi trong `README` |
| **A-4** | **Lệnh tái lập** | **Một lệnh** tái tạo toàn bộ bảng kết quả chính | `make reproduce` hoặc `python -m harness.run_all` |
| **A-5** | **Kiểm tra từ sạch** | **Bắt buộc**: clone vào thư viện mới, chạy lệnh, xem kết quả có khớp không | Xem ](#74-ví-dụ-một-lần-kiểm-thử-vi-sai-thất-bại-và-cách-phân-loại) — kiểm tra sạch là một trong các kiểm tra |
| **A-6** | **Log lỗi có cấu trúc** | Mỗi lỗi phải có: seed, chuỗi thao tác đầy đủ, đồ thị, câu hỏi, và phân tích nguyên nhân | `logs/*.jsonl` |
| **A-7** | **Ví dụ chạy được trong 5 phút** | README có ví dụ chạy được | `README.md` |
| **A-8** | **Đặc tả harness** | `harness/SPEC.md` — ngữ nghĩa tham chiếu, các bất biến, giới hạn đã biết | Tệp tồn tại |
| **A-9** | **Tổng số bản thể hiện tích lũy** | Báo cáo trong bài báo (quy tắc 6 của `18_TIEU_CHI_DANH_GIA_TIEN_DO.md`) | Con số trong bài báo khớp log |
| **A-10** | **Không commit đồ thị lớn** | Commit script sinh + seed + hash, không commit dữ liệu | `.gitignore` |
| **A-11** | **Kiểm tra độc lập của oracle** | Bằng chứng rằng oracle không import mã chỉ mục | Lệnh `grep` trong CI |
| **A-12** | **Giới hạn đã biết** | Harness **phải** ghi rõ nó **không** kiểm tra được gì | `harness/SPEC.md` §"Known limitations" |

**Về A-12 — mục này hay bị bỏ sót nhất, và nó làm artefact của bạn đáng tin hơn.** Một harness
không nói "tôi không kiểm tra cái gì" khiến người đọc phải tự đoán. Bạn nói ra, bạn điều khiển
cuộc hội thoại.

**Về A-9:** con số này có sức mạnh đặc biệt. Nếu bạn đã chạy harness trên **mỗi** commit trong
suốt 9 tháng và tích luỹ 2,3 triệu bản thể hiện, con số đó **tự nó** là một phát hiện về
độ tin cậy. Nhưng nó chỉ có giá trị nếu bạn **không** chỉ chạy lại các trường hợp đã đóng băng
— hãy ghi rõ tổng số **bản thể hiện duy nhất** đã chạy.

---

# 7. Ví dụ một lần kiểm thử vi sai thất bại — và cách phân loại

## 7.1. Ví dụ minh họa

> **Ghi chú:** Ví dụ dưới đây là **bản dựng minh họa** của tài liệu này, theo đúng kỷ luật
> của `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §9. Nó phản ánh **cơ chế lỗi** đã được ghi nhận,
> chứ không phải một phản chứng đã kiểm chứng. Việc biến nó thành phản chứng thật là **mục
> tiêu của harness**.

**Bối cảnh:** \(\mathcal{L} = \{a\}\), \(\mathcal{P} = \{\{a\}\}\).

**Bước 1 — Đồ thị ban đầu:** một cạnh \(r \xrightarrow{a} z\). Truy vấn \((r, t, \mathcal{P})\).

```
      a
  r -------> z        (t chưa tồn tại trong đồ thị này)
```

**Bước 2 — Truy vấn.** Chỉ mục trả `FALSE`: \(t\) không khả đạt. **Đúng.**

**Bước 3 — Chèn cạnh thứ hai, giữa hai lần truy vấn:** \(r \xrightarrow{a} t\).

```
      a                 a
  r -------> z      r -------> t
```

**Bước 4 — Truy vấn lại.** Sự thật: giờ **có** đường đi \(r \xrightarrow{a} t\), tập nhãn
\(\{a\} \subseteq \{a\}\), nên \(t\) **không còn** bị vắng mặt. Nhưng chỉ mục — nếu cơ chế
"mở rộng biên khi biên rỗng" không được kích hoạt vì biên đã có phần tử — vẫn trả `FALSE`.

**Kết luận:** **âm tính giả**. Đây là cơ chế **F-01** (biên cũ) đã được ghi nhận.

**Bước 5 — Harness bắt được.** Giả sử `certify` trả `FALSE`, oracle trả `TRUE` → khẳng định
`assert truth is False` **thất bại**, và log ghi lại:

```json
{
  "seed": 1847,
  "step": 23,
  "graph_family": "G-2",
  "sigma": ["a"],
  "policy": [["a"]],
  "query": {"s": "r", "t": "t"},
  "apex_answer": "FALSE",
  "oracle_answer": "TRUE",
  "violation_type": "L-1_FALSE_NEGATIVE",
  "suspected_class": "F-01"
}
```

## 7.2. Quy trình phân loại (bắt buộc)

Khi harness báo lỗi, **không** được sửa ngay. Hãy đi qua bốn bước:

| Bước | Việc | Đầu ra |
|---|---|---|
| **1. Tái lập** | Chạy lại đúng seed đó, xác nhận lỗi **lặp lại** | Xác nhận: lỗi thật, không phải nhiễu |
| **2. Thu nhỏ** | Dùng Hypothesis shrinking, hoặc cắt bỏ thao tác không liên quan, để có trường hợp **tối giản** | Đồ thị nhỏ nhất vẫn lỗi |
| **3. Phân loại** | Xác định lớp lỗi: F-01 / F-02 / F-03 / F-04… / **lớp mới** | Nhãn lớp lỗi |
| **4. Truy nguyên** | Tìm **nguyên nhân gốc**, không phải triệu chứng | Mô tả nguyên nhân trong 1–3 câu |

**Bước 3 có hai kết quả, và cả hai đều có giá trị:**

- **Khớp lớp đã biết** (F-01/F-02/F-03): xác nhận rằng lỗi nằm trong cơ chế đã hiểu.
- **Lớp mới:** đây là **phát hiện khoa học**, và nó là nội dung của mục "Phân tích đối kháng với
  thiết kế của chính chúng ta" mà `03_COUNTEREXAMPLES.md` §11 khuyến nghị.

## 7.3. Cách phân biệt lớp lỗi

| Triệu chứng bạn thấy | Nhiều khả năng là | Cách xác nhận |
|---|---|---|
| Chỉ mục trả `FALSE` **ngay sau** một lần chèn; trước đó trả `FALSE` đúng | **F-01** (biên cũ) / **F-03** (bao đóng cũ) | Chạy lại với `rebuild_from_scratch`: nếu chỉ mục dựng lại cho kết quả **đúng**, thì đó là lỗi cache |
| Tóm tắt **nhỏ hơn** sau khi chèn so với tính lại từ đầu | **F-03** (nội xấp xừ dưới) | Kiểm tra \(U_{\text{thật}}(v) \subseteq U[v]\) |
| Chỉ mục có **gộp lớp** và biên chia sẻ **không phải hợp** của biên thành viên | **F-02** (gộp lớp dưới xấp xỉ) | Kiểm tra \(F_\Psi(s) \subseteq F\) cho **mọi** thành viên, không chỉ đại diện |
| Kết quả **khác nhau** khi đảo thứ tự duyệt cha | Vi phạm bổ đề **P3** | Chạy M-4 |
| Kết quả **khác nhau** khi đảo thứ tự cạnh | Non-determinism | Chạy M-3 |
| Chỉ mục trả `FALSE` cho \((s,s)\) | Lỗi trường hợp suy biến (F-05) | Kiểm tra T-5 |
| Chỉ mục trả `TRUE` khi oracle nói không | Dương giả (L-2) — **được phép**, nhưng phải đếm |
| Chỉ mục trả `UNKNOWN` khi oracle nói có | Giảm recall, không phải lỗi soundness | Đếm và báo cáo |

## 7.4. Ví dụ một lần kiểm thử vi sai thất bại — và cách phân loại

> **Phần này bổ sung cho ](#7-ví-dụ-một-lần-kiểm-thử-vi-sai-thất-bại-và-cách-phân-loại):
> một lần kiểm thử thất bại ở cấp độ khác — cấp độ **artefact**.**

**Tình huống:** bạn đóng gói artefact, clone vào thư viện mới trên máy sạch, chạy lệnh tái lập.
Lệnh **thất bại** với lỗi:

```
ModuleNotFoundError: No module named 'harness'
```

**Phân loại đây là gì?** Không phải lỗi thuật toán. Đây là lỗi **đóng gói**. Nhưng nó
**phá hủy** toàn bộ giá trị của artefact — vì reviewer đánh giá artefact bằng cách **chạy** nó.

**Quy trình 5 bước (tổng quát hoá của [§7.2](#72-quy-trình-phân-loại-bắt-buộc)):**

| Bước | Câu hỏi | Ví dụ ở đây |
|---|---|---|
| 1. **Tái lập** | Lỗi có lặp lại không? | Có — luôn lỗi |
| 2. **Thu nhỏ** | Lỗi tối giản là gì? | `python -c "import harness"` |
| 3. **Phân loại** | Đây là loại lỗi nào? | **Lỗi đóng gói / môi trường** |
| 4. **Truy nguyên** | Nguyên nhân gốc? | Thiếu `pyproject.toml` hoặc `pip install -e .` chưa được ghi trong README |
| 5. **Sửa + chống tái phát** | Làm sao để không xảy ra lại? | Thêm `pip install -e .` vào README **và** thêm một bài test CI clone-then-import |

**Bước 5 là bước làm nên khác biệt.** Sửa lỗi mà không thêm bài test chống tái phát nghĩa là
bạn sẽ gặp lại nó ở lần gói artefact tiếp theo — và lần này có thể sau khi bạn đã nộp.

**Nguyên tắc chung cho mọi lần kiểm thử thất bại:** *mỗi lần thất bại phải để lại một bài test
tự động*. Đó là cách một harness **tiến bộ** thay vì chỉ phát hiện lỗi.

---

# 8. Bài tập (10 bài, kèm đáp án)

**Bài 11.1.** Bạn viết oracle bằng cách gọi `idx.certify(s, t, P)` rồi kiểm tra kết quả trả về
có hợp lệ không. Hãy nêu đây là loại lỗi gì, và tại sao nó **nguy hiểm** hơn cả việc không
viết oracle.

<details><summary>Đáp án</summary>

**Đây là lỗi "oracle giả" — và nó nguy hiểm hơn việc không có oracle, vì nó tạo ra **sự tự tin
giả**.

**Lý do cụ thể:** nếu oracle dùng cùng mã với chỉ mục, thì khi mã đó **sai**, cả hai **sai
cùng cách**. Kiểm thử sẽ **luôn xanh**. Bạn sẽ có:
- Một bộ test xanh tuyệt đối.
- Một hồ sơ artefact trông rất chuyên nghiệp.
- Một **cảm giác** rằng thuật toán đã được kiểm chứng.

Và cảm giác đó sẽ **mở rộng** thành tuyên bố trong bài báo: *"chúng tôi đã kiểm chứng soundness
bằng 10⁵ bản thể hiện"*. Đó là một tuyên bố **sai** — và loại sai lệch này (tuyên bố dựa trên
bằng chứng không hợp lệ) nguy hiểm hơn nhiều so với việc bạn không viết gì.

**Ba điều kiện độc lập mà oracle phải có** (xem [§1.2](#12-vì-sao-oracle-không-được-viết-lại-từ-mã-chỉ-mục)):
- **T1 — Thuật toán** khác: oracle duyệt đường đi, chỉ mục dùng tóm tắt.
- **T2 — Cấu trúc dữ liệu** khác: oracle không lưu gì.
- **T3 — Đường đi mã** khác: `src/oracle/` không import `src/apex/`.

**Cách kiểm tra T3 tự động:** đặt một lệnh `grep` trong CI. Nếu nó tìm thấy import, hãy
**làm hỏng** CI (fail build) chứ không chỉ in cảnh báo.

**Bài học chung:** một kiểm thử chỉ có giá trị **khi nó có thể thất bại**. Nếu bạn không thể
chỉ ra cách một thay đổi trong thuật toán sẽ làm nó đỏ, thì nó không phải là kiểm thử.

</details>

**Bài 11.2.** `RESEARCH_ROADMAP.md` yêu cầu **hai** cài đặt oracle độc lập: một dựa trên "tập
đường đi", một dựa trên "tập tập nhãn". Hãy giải thích bằng một ví dụ cụ thể xem **hai
cài đặt này có thể sai theo những cách khác nhau** như thế nào.

<details><summary>Đáp án</summary>

**Ví dụ:** đồ thị với một đường đi duy nhất từ \(s\) tới \(t\), cạnh mang nhãn \(a\). Chính
sách \(\mathcal{P} = \{\{a, b\}\}\) (cần **cả** `a` **và** `b`).

| | Oracle A (gom mọi tập nhãn) | Oracle B (chỉ giữ tập thỏa mãn) |
|---|---|---|
| Nhận đường đi | Gom được \(\{a\}\) | Thấy \(\{a\}\), hỏi "thỏa mãn?" → **không** |
| Kết quả | Tập \(\{\{a\}\}\) — không có phần tử thỏa mãn → `FALSE` | Tập rỗng → `FALSE` |
| **Cùng kết quả** | | |

**Bây giờ xem chúng sai khác nhau thế nào:**

**Sai của Oracle A:** nếu A dùng **sai** phép kiểm tra "thỏa mãn" — ví dụ kiểm tra
"\(P \cap L \neq \varnothing\)" (bất ký giao) thay vì "\(P \subseteq L\)" (chứa) — thì A nói
`TRUE` trong khi thực tế là `FALSE`. Đây là lỗi ở **điều kiện thỏa mãn**.

**Sai của Oracle B:** nếu B dùng **đúng** điều kiện thỏa mãn nhưng lọc quá sớm — ví dụ
dừng DFS ngay khi tìm thấy **một** đường đi bất kỳ (kể cả không thỏa mãn) — thì B nói
`FALSE` trong khi thực tế có đường đi thỏa mãn **ở nhánh khác**. Đây là lỗi ở **tìm kiếm**.

**Vì sao hai lỗi này không trùng nhau:** Oracle A **không** có khả năng bị lỗi kiểu thứ hai
(vì nó không lọc); Oracle B **không** có khả năng bị lỗi kiểu thứ nhất (vì nó dùng đúng điều
kiện). Chúng **bắt nhau**.

**Cơ chế bắt nhau trong mã:**

```python
def cross_check(G, s, t, P):
    A = oracle_a_paths(G, s, t, P)      # mọi tập nhãn
    B = oracle_b_satisfying(G, s, t, P) # chỉ tập thỏa mãn
    a_truth = any(P_req <= L for L in A for P_req in P)
    b_truth = len(B) > 0
    assert a_truth == b_truth, "oracle A và B không đồng thuận"
```

**Và một điểm về hiệu năng:** Oracle A **tốn bộ nhớ** vì gom mọi đường đi. Đây không phải là
phí lãng phí — nó là cách bạn phát hiện lỗi ở Oracle B. Nhưng bạn phải **ghi rõ** giới hạn:
Oracle A chỉ chạy được trên đồ thị nhỏ.

</details>

**Bài 11.3.** Bạn viết harness và mọi thứ đều xanh. Nhưng bạn nhận ra mình đã quên gọi
`idx.insert_edge(...)` trong vòng lặp. Hãy nói chính xác harness của bạn đang kiểm tra cái
gì, và viết bài test phát hiện ra điều đó.

<details><summary>Đáp án</summary>

**Harness của bạn đang kiểm tra:** rằng chỉ mục trả `FALSE` ⟹ oracle nói không, **trên một đồ
thị không bao giờ thay đổi**. Nó **không** kiểm tra thuật toán động **chút nào** — nó chỉ là
một bài test cho thuật toán **tĩnh**, chạy nhiều lần.

Đây chính xác là lỗi mà `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §9.5 gọi là điều khiến F-01/F-02/F-03
lọt qua bộ test hiện có.

**Bài test phát hiện — divergence detector:**

```python
def test_index_and_graph_stay_in_sync():
    G = random_dag(labels=Sigma, n=50, seed=7)
    idx = ApexIndex(G)
    for step in range(200):
        u, v = random.sample(list(G.vertices), 2)
        lam = random.choice(Sigma)
        if not creates_cycle(G, u, v):
            G.add_edge(u, v, lam)
            idx.insert_edge(u, v, lam)
        assert idx.edge_count() == G.edge_count(), (
            f"Divergence tại bước {step}: "
            f"chỉ mục={idx.edge_count()} cạnh, đồ thị={G.edge_count()} cạnh"
        )
```

**Tại sao bài test này bắt được:** nếu bạn quên `idx.insert_edge`, số cạnh của chỉ mục đứng
yên trong khi đồ thị tăng → khẳng định thất bại **ngay lần chèn đầu tiên**.

**Nhưng cần thêm một bài test nữa**, vì divergence detector chỉ bắt được lỗi **đếm cạnh**:
```python
def test_index_sees_new_edges_semantically():
    """Chèn một cạnh tạo đường đi thỏa mãn; chỉ mục phải thấy."""
    G = random_dag(labels=Sigma, n=20, seed=9)
    idx = ApexIndex(G)
    s, t = 0, 19
    P = [{sigma_label}]
    assert idx.certify(s, t, P) != FALSE      # trước
    G.add_edge(s, t, sigma_label)
    idx.insert_edge(s, t, sigma_label)
    assert idx.certify(s, t, P) != FALSE, (
        "chỉ mục không thấy cạnh vừa chèn -> chỉ mục và đồ thị đã phân kỳ"
    )
```

Bài test này bắt được trường hợp `insert_edge` được gọi nhưng **không có tác dụng** (ví dụ
ghi vào một bảng khác với bảng mà `certify` đọc).

**Nguyên tắc:** mọi harness phải có ít nhất **một** bài test phát hiện phân kỳ giữa chỉ mục và
đồ thị, và bài test đó phải **được viết TRƯỚC** khi viết phần còn lại.

</details>

**Bài 11.4.** Bạn chạy harness trên 10⁵ bản thể hiện và tìm ra **một** âm tính giả. Hãy mô tả
quy trình xử lý đầy đủ, và nói rõ điều gì bạn **không** được làm.

<details><summary>Đáp án</summary>

**Quy trình 4 bước (không được bỏ bước nào):**

1. **Tái lập.** Chạy lại đúng seed. Xác nhận lỗi lặp lại. Nếu **không** lặp lại, đó là
   **nhiễu** (race condition, thứ tự dict, v.v.) — và đó cũng là một lỗi cần sửa (tính xác
   định, thuộc tính P-7), nhưng không phải âm tính giả.

2. **Thu nhỏ.** Dùng Hypothesis shrinking để có trường hợp **tối giản**. Mục tiêu: vài
   đỉnh, vài cạnh. Một lỗi thu nhỏ về 5 đỉnh là một lỗi bạn có thể **chứng minh bằng tay**
   và **đưa vào bài báo** làm ví dụ.

3. **Phân loại lớp lỗi.** F-01 / F-02 / F-03 / lớp mới? Dùng bảng ở
   [§7.3](#73-cách-phân-biệt-lớp-lỗi). Nếu là lớp mới → **đây là phát hiện khoa học** và
   phải được viết vào mục "Phân tích đối kháng với thiết kế của chính chúng ta".

4. **Truy nguyên nguyên nhân gốc**, không phải triệu chứng. Theo `07` §9.4, hãy tìm **một**
   nguyên nhân chung nếu có thể. Sửa ở mức **cơ chế**, không phải ở mức **triệu chứng**.

**Điều KHÔNG được làm:**
- ❌ Sửa xong rồi **không** chạy lại harness từ đầu. Bạn phải chứng minh việc sửa không phá
  gì khác.
- ❌ "Điều chỉnh" điều kiện kiểm tra để lỗi biến mất mà không hiểu vì sao. Đây là **che
  giấu**, và nó là hành vi mà `09_PHUONG_PHAP_NGHIEN_CRU.md` §11 cấm.
- ❌ Đổi seed để né lỗi. Đây là **đánh lừa**.
- ❌ Không ghi lại lỗi. Mỗi lỗi đã sửa là **một mục trong bài báo**, và là bằng chứng về
  chiều sâu phân tích của bạn.
- ❌ Báo cáo "soundness rate = 0,99999" và coi như không có gì. Đây là **sai về mặt khoa học** —
  soundness là **ràng buộc**, không phải chỉ số.

**Điều PHẢI làm sau khi sửa:** thêm bài test hồi quy (regression test) cho lỗi đó, với seed
cố định, để nó **không bao giờ** quay lại. Đây là điều làm cho lỗi thành **tài sản** của dự án
thay vì là một lần lặp lại.

</details>

**Bài 11.5.** Chỉ mục trả `TRUE` nhưng oracle nói không có đường đi thỏa mãn. Đây có phải là
lỗi không? Nếu không, bạn phải làm gì với nó?

<details><summary>Đáp án</summary>

**Không phải lỗi soundness.** Theo `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §6.2:

> *"TRUE không phải là lời hứa soundness. Điều kiện soundness chỉ ràng buộc `FALSE`. Nếu chỉ
> mục nói TRUE mà thực tế không có đường đi, đó là dương giả — được phép, chỉ tốn kém thôi."*

**Lý do sâu hơn:** chứng nhận vắng mặt có **giá trị hành động**. Khi chỉ mục nói "không có",
người vận hành sẽ **đóng cảnh báo**. Nếu chỉ mục nói "có" một cách sai, cảnh báo bị bật
lên thừa — chỉ tốn thời gian của con người. Lỗi của chỉ mục một phần đúng đắn là **điểm yếu
đã được chấp nhận có chủ ý**.

**Nhưng bạn PHẢI làm ba việc:**

1. **Đếm.** Gọi đây là **precision của nhánh `TRUE`**. Báo cáo trong bài báo.

2. **Kiểm tra nó không phá hoại chỉ số CAR.** Đây là điểm mấu chốt. Nếu chỉ mục trả `TRUE` cho
   thứ không có, thì nó **không** trả `FALSE` cho chúng → CAR **giảm** → CAR trông thấp hơn
   thực. Nghĩa là dương giả làm CAR **thận trọng**, không phải tự do. Đây là điều tốt: **không
   có cách nào để chỉ mục "gian lận" CAR bằng cách trả `TRUE` nhiều hơn**.

   → Vậy nên **không** có lý do kỹ thuật nào để "sửa" dương giả nếu nó làm CAR cao hơn.

3. **Phân biệt với dương giả *cố ý* và dương giả *vô tình*.** Nếu dương giả xuất hiện vì
   chỉ mục dùng **nội xấp xỉ trên** (chủ ý, để có thể trả `TRUE` mà không cần chính xác),
   thì đó là **hành vi được thiết kế**. Nếu nó xuất hiện vì một **lỗi cache** (F-01/F-03),
   thì đó là **lỗi** — dù về soundness không sai. Vì vậy: dương giả **do thiết kế** → chấp
   nhận; dương giả **do lỗi cache** → sửa.

**Cách phân biệt:** tắt cơ chế cache và xem dương giả còn lại không. Nếu còn → thiết kế; nếu
hết → lỗi cache.

</details>

**Bài 11.6.** Viết quan hệ metamorphic M-5 (siêu tập chính sách) thành mã, và giải thích vì sao
quan hệ này có thể bắt được âm tính giả **mà không cần oracle**.

<details><summary>Đáp án</summary>

**Mã:**

```python
def test_policy_superset_monotonicity():
    """
    P' ⊇ P  =>  {q : chỉ mục trả TRUE với P'} ⊆ {q : chỉ mục trả TRUE với P}
    và                {q : chỉ mục trả FALSE với P} ⊆ {q : chỉ mục trả FALSE với P'}
    """
    G = random_dag(labels=Sigma, n=40, seed=3)
    idx = ApexIndex(G)
    for step in range(300):
        s, t = random.sample(list(G.vertices), 2)
        P = random_policy(Sigma, seed=step)
        P_sup = random_superset_policy(P, Sigma, seed=step)

        ans_sub = idx.certify(s, t, P)
        ans_sup = idx.certify(s, t, P_sup)

        # Quan hệ 1: TRUE(sup) ⟹ TRUE(sub)
        if ans_sup == TRUE:
            assert ans_sub == TRUE, (
                f"ÂM TÍNH GIẢ (metamorphic M-5): chính sách superset trả TRUE "
                f"nhưng chính sách con trả {ans_sub}. (s={s}, t={t})"
            )
        # Quan hệ 2: FALSE(sub) ⟹ FALSE(sup)
        if ans_sub == FALSE:
            assert ans_sup == FALSE, (
                f"ÂM TÍNH GIẢ (metamorphic M-5): chính sách con trả FALSE "
                f"nhưng chính sách superset trả {ans_sup}. (s={s}, t={t})"
            )
```

**Vì sao nó bắt được âm tính giả mà không cần oracle:**

Vì quan hệ này là **luôn đúng về mặt toán học**, độc lập với việc chỉ mục có đúng hay không:

- Chính sách `P_sup` **khó hơn** chính sách `P` (nó đòi **thêm** nhãn bắt buộc).
- Nếu một đường đi thỏa mãn `P_sup` thì nó **chắc chắn** thỏa mãn `P` (vì `P ⊆ P_sup`, và
  thỏa mãn `P_sup` nghĩa là có một tập nhãn bắt buộc `Q ∈ P_sup` với `Q ⊆ L`; mà `P ⊆ P_sup`
  nên `Q ⊆ P_sup` — hmm, cần cẩn thận ở đây).

**Cần chỉnh lại lập luận cho đúng.** Quan hệ bao hàm đúng là: nếu \(\mathcal{P} \subseteq
\mathcal{P}'\) (tập các tập nhãn bắt buộc lớn hơn theo phép chứa), thì tập đường đi thỏa mãn
\(\mathcal{P}'\) là **tập con** của tập đường đi thỏa mãn \(\mathcal{P}\). Vì vậy:

- Nếu chỉ mục trả `TRUE` với \(\mathcal{P}'\) thì nó **phải** trả `TRUE` với \(\mathcal{P}\)
  (ít nhất không được trả `FALSE`).
- Nếu chỉ mục trả `FALSE` với \(\mathcal{P}\) thì nó **phải** trả `FALSE` với \(\mathcal{P}'\)
  (ít nhất không được trả `TRUE`).

**Vì sao điều này bắt được âm tính giả:** nếu chỉ mục trả `FALSE` cho một truy vấn mà
thực tế **có** đường đi thỏa mãn \(\mathcal{P}\), thì cũng có đường đi thỏa mãn \(\mathcal{P}'\)
(chọn \(\mathcal{P}' = \mathcal{P} \cup \{Q\}\) với \(Q\) là tập nhãn của đường đi đó). Chỉ mục
sẽ trả `FALSE` cho **cả hai** — nhưng theo quan hệ đơn điệu, từ "trả FALSE với \(\mathcal{P}\)"
suy ra "trả FALSE với \(\mathcal{P}'\)" là **hợp lệ**, nên quan hệ **không** bắt được lỗi này
theo hướng đó.

**Vậy hướng nào bắt được?** Hướng `TRUE(P_sup) ⟹ TRUE(P)`: nếu chỉ mục trả `TRUE` với
chính sách **siêu tập**, tức là nó khẳng định "có đường đi thỏa mãn chính sách khó hơn", thì
nó **chắc chắn** phải trả `TRUE` với chính sách con. Nếu nó trả `FALSE` (hoặc `UNKNOWN`) với
chính sách con, đó là **mâu thuẫn nội tại** — dương giả, bắt được mà không cần oracle.

**Vậy điều chỉnh mã cho đúng:** quan hệ đơn điệu đúng về mặt **soundness** là:

\[
\mathcal{P} \subseteq \mathcal{P}' \quad\Longrightarrow\quad
\bigl[\text{chỉ mục trả FALSE với } \mathcal{P}\bigr] \Longrightarrow
\bigl[\text{chỉ mục trả FALSE với } \mathcal{P}'\bigr]
\]

Nghĩa là: **chính sách khó hơn không được làm chỉ mục trở nên lạc quan hơn.** Đây là hình thức
đơn điệu của soundness, và nó **bắt được** âm tính giả: nếu chỉ mục trả `FALSE` với \(\mathcal{P}\)
nhưng lại trả `TRUE` với \(\mathcal{P}' \supseteq \mathcal{P}\), thì chỉ mục vừa chứng nhận
vắng mặt vừa khẳng định có hiện diện — **mâu thuẫn**.

**Bài học:** khi viết quan hệ metamorphic, hãy **kiểm tra lại chiều** thật kỹ. Đây là chỗ dễ
sai nhất, và sai ở đây thì bài test **không bắt được gì** mà vẫn xanh — tức là còn tệ hơn là
không có bài test.

</details>

**Bài 11.7.** Bạn muốn kiểm tra rằng `contribute` là **đơn điệu** (bổ đề P1). Hãy viết bài
test, và giải thích tại sao bài test này có thể **thất bại** dù chỉ mục "đúng".

<details><summary>Đáp án</summary>

**Bài test:**

```python
def test_contribute_is_monotone():
    """
    S ⊆ S'  =>  contribute(S, λ) ⊆ contribute(S', λ)
    """
    for trial in range(500):
        sigma = random_sigma(seed=trial)
        S = random_label_set_family(sigma, seed=trial)
        S_prime = random_superset_family(S, sigma, seed=trial)
        lam = random.choice(sigma)

        c1 = contribute(S, lam)
        c2 = contribute(S_prime, lam)
        # So sánh theo phép bao hàm trên antichain
        assert c1 <= c2, (
            f"P1 bị vi phạm: contribute(S, λ) ⊄ contribute(S', λ) "
            f"(S ⊆ S' nhưng kết quả không bao hàm)"
        )
```

**Vì sao nó có thể thất bại dù chỉ mục "đúng":**

Đây là điểm tinh tế và quan trọng. **Đơn điệu là một tính chất của `contribute` như một hàm
trên các *họ tập nhãn*, không phải của chỉ mục đầu-cuối.**

Hãy xét một trường hợp: \(S = \{\{a\}\}\), \(S' = \{\{a\}, \{b\}\}\), \(\lambda = c\).

- `contribute(S, c)` = antichain của \(\{\{a, c\}\}\) = \(\{\{a,c\}\}\).
- `contribute(S', c)` = antichain của \(\{\{a,c\}, \{b,c\}\}\) = \(\{\{a,c\}, \{b,c\}\}\).

Bao hàm **đúng** về mặt tập hữu hạn. Vậy nên ở đây đơn điệu **đúng**.

**Vậy khi nào nó sai?** Khi `contribute` được implement bằng một phép **lọc** thay vì phép
**join**: ví dụ nếu code lấy "phần tử lớn nhất duy nhất" thay vì hợp. Khi đó
`contribute(S', c)` có thể **mất** phần tử \(\{a,c\}\) (vì \(\{a,c\}\) và \(\{b,c\}\) không
so sánh được, và code chọn một cái).

**Đây chính là lỗi F-02 ở dạng khác!** F-02 là gộp lớp dưới xấp xỉ; và "chọn một đại diện
thay vì hợp" là **cùng một cấu trúc lỗi**: một phép thay thế bằng phép chọn, làm mất thông tin.

**Vậy câu trả lời đầy đủ:**

Bài test này **có** thể thất bại dù chỉ mục "đúng" ở mức hành vi, vì:
1. Nó kiểm tra một **thuộc tính cấu trúc** của một **hàm con**, không phải hành vi cuối.
2. Đơn điệu là **đủ** để bảo toàn tính siêu tập (đủ để không bỏ sót đường đi), nhưng **không
   đủ** để bảo toàn **tính quyết định** (không đủ để hai đầu vào khác nhau cho cùng một kết
   quả nếu chỉ mục có thêm cơ chế gộp lớp).
3. Nói cách khác: một chỉ mục có thể **đúng về soundness** nhưng **vi phạm P1** — và vi phạm
   P1 sẽ làm hỏng **T1** (định lý soundness), vốn là **PROPOSED**.

**Điểm mấu chốt:** đây là lý do bài test thuộc tính (kiểm tra **hàm con**) bổ sung cho kiểm thử
vi sai (kiểm tra **hành vi cuối**). Kiểm thử vi sai bắt lỗi **có triệu chứng**; kiểm thử
thuộc tính bắt lỗi **có nguyên nhân**.

**Và:** vì T1 chưa được chứng minh, việc bài test này **xanh** **không** chứng minh T1. Nó
chỉ là **bằng chứng thực nghiệm** cho điều kiện P1 — một **điều kiện cần thiết**, không phải
điều kiện đủ.

</details>

**Bài 11.8.** Bạn muốn kiểm tra rằng một chứng nhận `FALSE` là **đúng** mà không dùng oracle
(toàn bộ). Hãy mô tả cách dùng witness, và nói rõ điều gì bạn **không** thể kiểm tra
bằng cách này.

<details><summary>Đáp án</summary>

**Cách kiểm tra bằng witness (ví dụ với W-1, phủ định bao đóng):**

```python
def verify_witness_w1(G, witness):
    """
    Kiểm tra witness W-1: tập nhãn khả đạt U[s] không giao với chính sách.
    KHÔNG dùng chỉ mục — chỉ dùng đồ thị G và nội dung witness.
    """
    s = witness["query"]["s"]
    U = witness["content"]["label_closure"]
    P = witness["query"]["policy"]

    # Bước 1: U phải là bao đóng THẬT của s.
    # Tính lại từ đầu bằng duyệt đồ thị, độc lập với chỉ mục.
    U_true = brute_label_closure(G, s)
    assert set(U_true) <= set(U), (
        "Witness không chứa đủ nhãn: bao đóng thật không nằm trong witness"
    )

    # Bước 2: U phải rời rời với chính sách.
    for req in P:
        assert not (set(req) & set(U)), (
            f"Witness mâu thuẫn: tập nhãn bắt buộc {req} giao với U"
        )
    return True
```

**Điều KHÔNG thể kiểm tra bằng cách này:**

1. **Không kiểm tra được** rằng chính sách có **đúng ý nghĩa** ngữ nghĩa. Đó là tiền đề **A6**
   của `01_TONG_QUAN_DE_TAI.md` §4.3 — một giả định về instrumentation, không phải về thuật toán.

2. **Không kiểm tra được** rằng đồ thị \(G\) **phản ánh đúng** hệ thống thật. Đó là **S-2**
   (model fidelity) — một câu hỏi **thực nghiệm**, và nó nằm ngoài tầm với của harness.

3. **Không kiểm tra được** rằng witness là **tối thiểu** hay **tối ưu**. Một witness có thể
   đúng mà vẫn rất lớn. Điều này liên quan đến **GAP-09** (kích thước chứng nhận) — một hướng
   tương lai, không phải một yêu cầu hiện tại.

4. **Không kiểm tra được** tính **tối thiểu** của tập nhãn: witness chứng minh "không có đường
   đi thỏa mãn", không chứng minh "đây là cách ngắn nhất để chứng minh".

5. **Nếu witness dùng W-3 (phiên bản)**, bạn **không** kiểm tra được rằng lịch sử chèn là
   **đầy đủ** — bạn chỉ kiểm tra được số phiên bản khớp với những gì witness nói. Điều này
   phụ thuộc vào việc harness ghi lại toàn bộ lịch sử.

**Tóm lại:** witness cho bạn **khả năng kiểm tra độc lập của một `FALSE`**, và đó là đóng góp
thật sự của khung chứng nhận. Nó **không** thay thế cho oracle (oracle cho bạn **sự thật
đầy đủ**, witness cho bạn **khả năng kiểm chứng**), và không thay thế cho kiểm chứng mô hình
(S-2).

</details>

**Bài 11.9.** Bạn có 10⁵ bản thể hiện đã chạy qua harness. Hãy viết đoạn báo cáo cho bài
báo, và nêu rõ bạn **không** được nói gì.

<details><summary>Đáp án</summary>

**Đoạn báo cáo tốt:**

> *"The differential certification harness (§5) was executed on every commit of the artefact
> repository over the development period, accumulating **2,314,077 distinct trials** across
> seven graph generators and four label-language families. Every trial interleaved insertions
> and queries on a shared graph state. Across all trials, the harness reported **zero** violations
> of the soundness condition (no instance in which the index returned `FALSE` while a
> satisfying path existed). Two classes of violation were found and fixed during development
> (stale frontier, §6.2 and class-merging under-approximation, §6.3); both are documented with
> the minimal reproducing instances in the artefact's defect log. We report that the index is
> sound **on the tested instances**; we do not claim a proof, and the general soundness statement
> remains Proposition T1 (unproved)."*

**Điểm cần có:**
(i) **con số cụ thể** (không "hàng triệu");
(ii) **"distinct trials"** — phân biệt với tổng số lần chạy (bao gồm lặp lại);
(iii) **bảy bộ sinh** và **bốn họ ngôn ngữ** — cho thấy độ phủ;
(iv) **"zero violations"** — con số âm tính mạnh;
(v) **hai lớp lỗi đã tìm và sửa** — đây là **phần quý nhất**, nó biến điểm yếu thành bằng chứng
về chiều sâu phân tích;
(vi) **"on the tested instances"** — giới hạn phạm vi;
(vii) **"we do not claim a proof"** — thành thật về T1.

**Điều KHÔNG được nói:**
- ❌ *"chúng tôi đã chứng minh tính đúng đắn"* — sai.
- ❌ *"harness của chúng tôi xác nhận tính đúng đắn"* — sai.
- ❌ *"soundness được kiểm chứng trên 10⁵ bản thể hiện"* (không kèm "trên các bản thể hiện
  đã thử") — quá rộng.
- ❌ *"harness chứng minh thuật toán đúng"* — không có gì chứng minh được điều đó.
- ❌ Bỏ qua hai lớp lỗi đã sửa — điều này làm toàn bộ đoạn vô nghĩa, vì reviewer sẽ hỏi
  "vậy trước đó nó sai bao lâu?"
- ❌ Báo cáo số **tổng** lần chạy (bao gồm lặp lại cùng một trường hợp) như số bản thể hiện.

**Một câu nữa nên thêm:** nếu bạn có giới hạn (ví dụ oracle không chạy trên \(n > 10^4\)), **nói
ra ngay trong cùng đoạn**, không giấu ở phụ lục.

</details>

**Bài 11.10.** Một reviewer nói: *"Harness của bạn chỉ kiểm tra trên đồ thị nhỏ. Điều đó có
nghĩa là nó không chứng minh được điều gì cho đồ thị lớn."* Hãy viết câu trả lời của bạn.

<details><summary>Đáp án</summary>

**Câu trả lời tốt:**

> *"Cảm ơn — đó là một giới hạn thật, và chúng tôi nói rõ trong §5.2 (Giới hạn đã biết).
> Chúng tôi đồng ý rằng kiểm thử trên đồ thị nhỏ **không** chứng minh soundness cho đồ thị
> lớn, và chúng tôi **không** tuyên bố điều đó. Việc chúng tôi làm được là:
> (i) kiểm thử **tính đúng đắn cấu trúc** — bất biến siêu tập, đơn điệu của `contribute`, tính
> xác định — trên **cùng một** đồ thị với một triệu bản thể hiện ngẫu nhiên, và các bất biến
> này **không** phụ thuộc kích thước;
> (ii) kiểm thử các quan hệ metamorphic (§6.3), trong đó M-8 và M-10 kiểm tra rằng thêm cạnh
> **không** làm tóm tắt co lại và rằng chèn đối địch **không** sinh ra `FALSE` — đây là kiểm tra
> **âm tính giả** không cần oracle, và chúng tôi chạy nó trên đồ thị lớn hơn nhiều;
> (iii) báo cáo rõ rằng ground truth brute-force trên đồ thị lớn **không khả thi**, và vì vậy
> mọi tuyên bố về độ đúng đắn ở quy mô lớn trong bài này là **suất luận từ cấu trúc**, không
> phải **kiểm chứng thực nghiệm** trực tiếp."*

**Điểm cốt lõi của câu trả lời này:** nó **thừa nhận** giới hạn, **không** tuyên bố quá, và
**đưa ra** ba việc cụ thể mà bạn **đã** làm. Nó biến một điểm yếu thành **bản đồ** những gì đã
được làm.

**Điều reviewer thực sự đang hỏi:** "Bạn có **biết** giới hạn của mình không, và bạn có **nói
thẳng** không?" Một reviewer tôn trọng sẽ **đánh giá cao** câu trả lời này hơn một câu trả lời
cố gắng bảo vệ.

**Một câu nữa đáng thêm:** nếu bạn đã thử chạy oracle trên đồ thị lớn hơn và thất bại vì
thời gian, hãy **báo cáo cụ thể** (ví dụ "oracle hoàn tất trên \(n = 2\times10^4\) với thời
gian trung vị 40 s; trên \(n = 10^5\) chúng tôi đã dừng sau 10 phút"). Con số đó **có giá
trị** — nó cho biết giới hạn **ở đâu**, chứ không chỉ **có** giới hạn.

</details>

---

# 9. Vấn đề cần tác giả quyết định

Tài liệu này **không đổi hướng nghiên cứu**. Nhưng có vài điểm mà tôi ghi lại để tác giả quyết
định. Tôi **không** tự quyết.

| # | Vấn đề | Vì sao cần tác giả quyết định | Các lựa chọn |
|---|---|---|---|
| **VĐ-1** | **Hai cài đặt oracle độc lập**: `RESEARCH_ROADMAP.md` P1 (Tuần 6) yêu cầu "set-of-paths" và "set-of-label-sets". Tôi đề xuất thêm **một** cách thứ ba: **oracle theo đường đi với bảng ký hiệu đường đi** (tức là duyệt *tất cả* đường đi, kể cả có chu trình logic nếu có). | Ba oracle độc lập hơn hai, nhưng tốn thêm công. Tuy nhiên, oracle thứ ba bắt được lỗi mà oracle thứ hai có thể bỏ sót. | (a) Hai oracle như lộ trình; (b) ba oracle; (c) hai oracle + **kiểm tra chéo bằng thuộc tính** M-9. **Khuyến nghị:** (c) — rẻ hơn và bắt được lỗi tương tự. |
| **VĐ-2** | **Mã lý do cho `UNKNOWN`** (`FRESH_FAIL`, `PROJECT_EMPTY`, `MEMBERS_MISS`, `BOUND`): đây là **đề xuất thiết kế** của tôi, và tôi **không biết** nó có tiền lệ đã xác minh trong văn học hay không. | Nếu đưa vào bài báo mà không có trích dẫn, bạn phải trình bày nó như **đóng góp thiết kế** của mình — và phải chứng minh nó **hữu ích**, không chỉ **đẹp**. | (a) Đưa vào và gọi là design contribution; (b) không đưa vào, giữ `UNKNOWN` trần; (c) đưa vào nhưng đặt ở phụ lục như một **gợi ý thiết kế cho tương lai**. **Khuyến nghị:** (a) — nó là một trong vài điểm khác biệt rõ ràng về mặt vận hành, và nó **rẻ** để kiểm chứng (chỉ cần đo "tỉ lệ `UNKNOWN` theo lý do"). |
| **VĐ-3** | **Định nghĩa cuối cùng của `FRESH(s, P)`**: `07_MO_HINM_VA_HUONG_THUAT_TOAN.md` §7 nói đây là **đối tượng còn để ngỏ** (B-1). Nhưng thuộc tính P-6 (đơn điệu của `FRESH`) và cơ chế `FRESH_FAIL` đều **phụ thuộc** vào nó. | Bạn **không thể** viết harness kiểm tra P-6 trước khi có định nghĩa `FRESH`. Và `02_BO_KHUNG_NGHIEN_CRU.md` VĐ-3 đã nêu: đây là **điều kiện chặn B-2**, phải chọn **trước khi** bắt đầu hiện thực. | (a) Chọn phương án (a) "tóm tắt có phiên bản" trước, implement `FRESH` tương ứng, rồi viết P-6; (b) hoãn P-6; (c) định nghĩa `FRESH` chỉ cho **mục đích kiểm thử**, tách khỏi bản cuối. **Khuyến nghị:** (a) — khớp với VĐ-3 của `02`, và nó là con đường ít thay đổi nhất. |
| **VĐ-4** | **Ngưỡng số bản thể hiện**: `RESEARCH_ROADMAP.md` P2 nói "≥ 10⁵ trials" (tổng tích luỹ). Tôi dùng "≥ 10⁵ **distinct** trials" cho từng họ ngôn ngữ ở ](#8-bài-tập-10-bài-kèm-đáp-án). | "Tổng tích luỹ" và "mỗi cuple" là hai ngưỡng khác nhau, và lần này **lần đầu** tiêu chí này xuất hiện. | (a) ≥ 10⁵ **tổng** (như lộ trình); (b) ≥ 10⁵ **mỗi cặp** (họ ngôn ngữ × bộ sinh) — mạnh hơn nhưng tốn hơn ~8×; (c) ≥ 10⁵ tổng, **phân bố đều** ≥ 10⁴ mỗi cặp. **Khuyến nghị:** (c) — vừa đạt con số lộ trình, vừa tránh việc một cặp nào đó không được kiểm tra. |
| **VĐ-5** | **"Lỗi đã biết" F-01/F-02/F-03 được xác nhận ở mức nào?** `07` §9 nói rõ chúng là *"bản dựng minh họa của tác giả, chưa phải phản chứng đã kiểm chứng"*, và `INDEPENDENT_RESEARCH_AUDIT/03_COUNTEREXAMPLES.md` ghi CE-1..CE-3 là *"✔ CONFIRMED — đã truy vết bằng tay qua giả thuật đặc tả"* nhưng **chưa được chạy máy**. | Bạn **không được** viết "chúng tôi đã tái hiện ba lỗi này" trước khi harness thật sự chạy và bắt được. | (a) Chạy harness trên prototype hiện có **trước tiên** (Tuần 12 theo lộ trình) rồi mới viết bài báo; (b) viết "chúng tôi đã **phân tích** ba lớp lỗi và harness được thiết kế để phát hiện chúng"; (c) chờ đến khi harness bắt được rồi viết. **Khuyến nghị:** (a) — đó đúng là Tuần 12 của lộ trình, và nó biến bài báo mạnh hơn nhiều. |
| **VĐ-6** | **Có đưa `bounded-hop DFS` vào harness không?** Nó là baseline "rẻ không sound" — dùng nó như một **đối tượng kiểm thử** để chứng minh harness **có khả năng bắt lỗi**. | Đây là "bài test của chính bài test": chứng minh harness không phải là một máy xanh vô dụng. | (a) Có, và báo cáo tỉ lệ âm giả của nó trong phần đánh giá (theo `10` §5.1); (b) chỉ dùng trong test nội bộ, không báo cáo; (c) không dùng. **Khuyến nghị:** (a) — nó là một trong những bằng chứng mạnh nhất rằng harness **hoạt động**. |

</details>

---

# Nguồn tham khảo

Tất cả đường dẫn tương đối so với thư mục gốc `AI_SECURITY_RESEARCH_2027/`.

## Tài liệu trong bộ khởi động (tiếng Việt)

- `14_RESEARCH_STARTER_KIT_VI/01_TONG_QUAN_DE_TAI.md` — §2.2 (bất đối xứng lỗi), §4.3 (S-1/S-2, tiền đề A6), §5 (sản phẩm O5 vô điều kiện)
- `14_RESEARCH_STARTER_KIT_VI/02_BO_KHUNG_NGHIEN_CRU.md` — §6 (H1–H5), §7.2 (bốn họ ngôn ngữ), §11 (VĐ-3: cách giải quyết B-2)
- `14_RESEARCH_STARTER_KIT_VI/03_KHOANG_TRONG_VA_TINH_MOI.md` — §11 (VĐ-1…VĐ-6)
- `14_RESEARCH_STARTER_KIT_VI/07_MO_HINH_VA_HUONG_THUAT_TOAN.md` — §2 (ngôn ngữ nhãn), §3 (ngữ nghĩa ba giá trị, điều kiện soundness), §6 (giả thuật APEX, `project`, `members(σ)` là A-UNDEFINED), §7 (`FRESH` — đối tượng còn để ngỏ), §9 (F-01/F-02/F-03, nguyên nhân gốc, vì sao harness là bắt buộc), §10.3 (baseline bounded-hop)
- `14_RESEARCH_STARTER_KIT_VI/08_PHUONG_AN_DU_LIEU.md` — §7.3 (mối đe dọa "kết luận âm không có thông tin"), §7.4 (nguyên tắc: thiết kế là việc của tác giả)
- `14_RESEARCH_STARTER_KIT_VI/09_PHUONG_PHAP_NGHIEN_CRU.md` — §3 (cách đọc ba lượt), §9 (tính tái lập, artefact, harness kiểm chứng vi sai, kiểm thử tính tái lập), §10.3 (kill criteria như tiền đăng ký), §11 (liêm chính học học)
- `14_RESEARCH_STARTER_KIT_VI/18_TIEU_CHI_DANH_GIA_TIEN_DO.md` — §4 (mười quy tắc), §5 (giao thức baseline), quy tắc 6 (harness chạy như giai đoạn lặp lại)
- `14_RESEARCH_STARTER_KIT_VI/_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` — tiêu chí đánh giá và ngưỡng pass cho từng RQ
- `14_RESEARCH_STARTER_KIT_VI/_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md` — nhánh dự phòng D-D (harness + semantics + generator)
- `14_RESEARCH_STARTER_KIT_VI/23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` — §9 (bảng "AI được phép / AI không được phép"), §10 (trích dẫn và liêm chính học học)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` — §9 (mô hình toán), §11 (hướng thuật toán, `FRESH`, B-1/B-2), §12.1 (S-1/S-2), §13 (giả định A1–A7), §18 (hiệu chỉnh F-9)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — §5 (K1–K5), §7 (nếu mọi tiêu chí kích hoạt → D-D)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/RESEARCH_ROADMAP.md` — P1 Tuần 6 (hai oracle độc lập), P1 Tuần 7 (property tests), P2 (năm tính năng harness), P5 Tuần 43–44 (kiểm tra tái lập từ sạch)
- `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/ALGORITHM_REVIEW.md` — §2.1 (antichain A-CORRECT, tính chất A-UNPROVED), §2.2 (`project`, `members` — A-UNDEFINED), §4 (đo antichain trước khi viết T2/T3), §5 (baseline còn thiếu), §6 (năm tính năng harness)
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` — §4.5 (đường hợp pháp để lấy TODS 2021 và IFCA 2023)
- `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md` — §6 (hai tuyến đã cam kết, bảng nút điều khiển)
- `INDEPENDENT_RESEARCH_AUDIT/03_COUNTEREXAMPLES.md` — §10.2 (ba điều kiện then chốt), §10.3 (bảng kiểm tra bổ sung), §11 (khuyến nghị mục "phân tích đối kháng"), §12 (nguyên nhân gốc)
- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` — GAP-07 (harness), GAP-09 (kích thước chứng nhận)

## Toàn văn bài báo trong kho (đã đọc)

- `_tools/papers/CSUR2026_Reachability_Survey_FULL.md` — CSUR 2025/2026 §5.1
- `_tools/papers/DLCR_vldb2022.md` — DLCR PVLDB 2022 §4.1.6 (vì sao chỉ mục một phần không thể chứng nhận phủ định)
- `_tools/papers/decisive/TTP_empirical_v0_1_Zenodo20793383.md` — TTP bản thực nghiем (đo được ranh giới soundness 100 % → 3 % qua phiên)
- `_tools/papers/decisive/TTP_companion_v0_3_Zenodo20838847.md` — TTP bản bổ trợ
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/landmark-indexing-sigmod-2017.md` — Landmark SIGMOD 2017 (vùng không sai dương)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/grail-pvldb-2010.md` — GRAIL PVLDB 2010 (chế độ hỏng âm tính giả)

## Ghi chú về trạng thái xác minh

- Toàn bộ **mã trong tài liệu này** là **minh họa về mặt thiết kế**, chưa phải mã đã chạy và
  kiểm chứng. Trạng thái: **ĐỀ XUẤT**.
- Ba loại witness (W-1/W-2/W-3): **ĐỀ XUẤT** — chưa có đặc tả trong repo.
- Mã lý do `UNKNOWN`: **ĐỀ XUẤT** — chưa có tiền lệ đã xác minh trong văn học mà tôi biết.
- Thân phận các bài báo và DOI: **ĐÃ XÁC MINH** qua `DECISIVE_PAPERS_REPORT.md` và các file
  toàn văn trong `_tools/papers/` và `04_DEEP_ANALYSIS/papers/`.
- **T1–T5**: **PROPOSED — CHƯA CÓ LỜI CHỨNG MINH**. Tài liệu này không viết lời chứng minh.
