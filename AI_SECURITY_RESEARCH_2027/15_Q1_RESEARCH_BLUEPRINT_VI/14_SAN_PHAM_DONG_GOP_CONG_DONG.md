# SẢN PHẨM ĐÓNG GÓP CHO CỘNG ĐỒNG — Phase 44

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức, mã định danh giữ nguyên tiếng Anh.
>
> ## ⚠ THIẾT KẾ SẢN PHẨM — KHÔNG PHẢI YÊU CẦU HOÀN THÀNH NGAY
>
> Tài liệu này **thiết kế** tám sản phẩm đầu ra cuối kỳ. Đây là **bản thiết kế**, không phải
> danh sách việc phải xong trước khi nộp bài.
>
> Tài liệu này cũng phân biệt rõ: **sản phẩm nào có giá trị độc lập với cộng đồng** và **sản phẩm nào
> chỉ phục vụ thực nghiệm của đề tài**.

---

## 0. Nguyên tắc

| # | Nguyên tắc | Lý do |
|---|---|---|
| 1 | Sản phẩm phải **tái lập được** — một người khác chạy được và nhận cùng kết quả | Điều kiện tối thiểu của giá trị cộng đồng |
| 2 | Sản phẩm phải **có tài liệu** — không chỉ mã | Không có tài liệu thì không ai dùng |
| 3 | Sản phẩm phải **có license** cho phép dùng lại | Không có license thì không có tái sử dụng |
| 4 | Sản phẩm phải **tách được** khỏi đề tài — không đòi người khác chạy lại toàn bộ thí nghiệm | Tái sử dụng thực tế |
| 5 | **Không phát minh sản phẩm mới** chỉ để trông nhiều | Mỗi sản phẩm phải trả lời một nhu cầu thật |

---

## 1. Bảng tổng quan tám sản phẩm

| # | Sản phẩm | Giá trị độc lập? | Chỉ phục vụ thực nghiệm? | Mức ưu tiên |
|---|---|---|---|---|
| **P1** | Thư viện thuật toán APEX | **Có** (nếu thuật toán có giá trị) | Không | Cao |
| **P2** | Exact oracle + differential testing harness | **Có — cao nhất** | Không | **Rất cao** |
| **P3** | Bộ workload + graph generator | **Có** | Không | Cao |
| **P4** | Bộ cấu hình baseline | Trung bình | **Có** | Trung bình |
| **P5** | Quy trình benchmark | Trung bình | **Có** | Trung bình |
| **P6** | Hướng dẫn tái lập thực nghiệm | **Có** | Không | Cao |
| **P7** | Tài liệu mô hình toán học | **Có** | Không | Trung bình |
| **P8** | Ví dụ tích hợp giám sát AI Agent | Trung bình | Không | Thấp (stretch) |

> **Điểm quan trọng:** **P2** — oracle + harness — là sản phẩm có **giá trị độc lập cao nhất**, và
> nó tồn tại **ngay cả khi toàn bộ lý thuyết thất bại**. Đây là lý do khung Phase 14 đã xếp nó vào
> nhánh D-D. Xem `06_DONG_GOP_KHOA_HOC_COT_LOI.md` §2.1.

---

## 2. P1 — Thư viện thuật toán APEX

### 2.1. Nội dung

| # | Thành phần | Mô tả | Phụ thuộc |
|---|---|---|---|
| 1 | `apex.index` | Cấu trúc chỉ mục, `insert`, `query` | — |
| 2 | `apex.summary` | Biểu diễn antichain: chuẩn hoá, join, project | — |
| 3 | `apex.freshness` | Cơ chế `FRESH` và cấu trúc đuôi epoch | — |
| 4 | `apex.config` | Tham số \(\theta\), quy ước kế toán bộ nhớ | — |
| 5 | `apex.oracle` | Oracle độc lập (xem P2) | — |
| 6 | `apex.baselines` | Baseline thích nghi | P4 |
| 7 | `apex.workload` | Bộ workload | P3 |

### 2.2. API công khai tối thiểu

```python
from apex import Index, Query

# Khởi tạo theo ngân sách bộ nhớ
idx = Index(
    label_alphabet_size=sigma,       # |L|
    policy_family="conjunctive",     # họ chính sách
    memory_budget_bits=B,            # ngân sách (None = không giới hạn)
    config_theta=theta,              # tham số cấu hình
)

# Chèn đỉnh mới theo thứ tự tôpô
idx.insert_vertex(v, in_edges=[(u, label), ...])

# Truy vấn
result = idx.query(s, t, policy)
# result.value  ∈ {TRUE, FALSE, UNKNOWN}
# result.path   (nếu TRUE) — đường đi làm chứng cứ
# result.certificate (nếu FALSE và bật) — đối tượng chứng nhận

# Thống kê
stats = idx.stats()
# stats.mem_index_bits, stats.mem_aux_bits, stats.mem_working_bits
# stats.updates, stats.queries, stats.true, stats.false, stats.unknown
```

### 2.3. Yêu cầu bắt buộc

| # | Yêu cầu | Lý do |
|---|---|---|
| 1 | **Ngôn ngữ**: Python (bản chính) + giao diện C++ tùy chọn | Tiếp cận rộng nhất |
| 2 | **License**: Apache-2.0 | Cho phép dùng trong nghiên cứu và công nghiệp |
| 3 | **Type hints** + docstring | Tự tài liệu hoá |
| 4 | **Versioning**: `semver` | Ổn định API |
| 5 | **Test coverage** ≥ 80% | Đáng tin |
| 6 | **Không phụ thuộc** framework ML/agent | Là thư viện đồ thị, không phải thư viện agent |
| 7 | **Ví dụ chạy được** trong README | Người dùng thấy giá trị trong 60 giây |

### 2.4. Điều kiện thành công

| # | Điều kiện |
|---|---|
| 1 | Một người bên ngoài cài và chạy được ví dụ trong ≤10 phút |
| 2 | API cho phép tái tạo **mọi** bảng kết quả trong bài báo |
| 3 | Có **một** ví dụ ngoài bài báo (ví dụ từ cộng đồng) — chứng minh khả tái sử dụng |

### 2.5. Rủi ro

| # | Rủi ro | Giảm thiểu |
|---|---|---|
| 1 | Thư viện phản ánh **một** cấu trúc cụ thể → giá trị cộng đồng thấp nếu thuật toán thất bại | Thiết kế API tách **giao diện** khỏi **hiện thực** |
| 2 | Bảo trì nhiều hơn dự kiến | Phát hành **sớm**, ở dạng `0.x` |
| 3 | Không ai dùng | Phát hành cùng bài báo; nêu rõ vì sao hữu ích |

---

## 3. P2 — Exact oracle + differential testing harness

> **Sản phẩm có giá trị độc lập cao nhất. Ưu tiên số một trong tám sản phẩm.**

### 3.1. Vì sao có giá trị độc lập

| # | Lý do |
|---|---|
| 1 | **Chưa tồn tại** bộ harness công khai cho LCR trên DAG động — GAP-07 |
| 2 | Dùng được **ngay** bởi người nghiên cứu LCR khác, **không cần** đọc bài báo của đề tài |
| 3 | Cho phép tái lập các phát hiện về **âm tính giả** — một vấn đề đã biết nhưng chưa được đo rộng |
| 4 | Tồn tại **ngay cả khi T1 không chứng minh được** |

### 3.2. Nội dung

| # | Thành phần | Mô tả |
|---|---|---|
| 1 | `oracle_dfs` | DFS có lọc nhãn (Mô hình A) — độc lập |
| 2 | `oracle_reverse` | DFS ngược, tích luỹ nhãn — độc lập |
| 3 | `oracle_bruteforce` | Brute-force liệt kê mọi đường đi (chỉ đồ thị nhỏ) — độc lập thứ ba |
| 4 | `harness.diff` | So sánh ba chiều; phát hiện vi phạm; xuất báo cáo |
| 5 | `harness.invariants` | Tám kiểm tra DT-1..DT-8 |
| 6 | `harness.faults` | Thư viện lỗi cố ý (để kiểm chứng harness) |
| 7 | `harness.report` | Báo cáo JSON/Markdown + CI-friendly output |

### 3.3. Giao diện

```python
from apex.harness import Harness, Violation

h = Harness(graph, label_alphabet=sigma)
h.add_index("apex", apex_index)
h.add_index("landmark", landmark_index)     # tùy chọn

report = h.run(workload, checks=["DT-1","DT-2","DT-3","DT-4",
                                  "DT-5","DT-6","DT-7","DT-8"])

report.violations      # list[Violation]
report.false_negatives # count — MUST be 0
report.oracle_agreement # rate giữa oracle A và B
report.to_markdown()   # dùng trong bài báo / CI
```

### 3.4. Kiểm chứng harness

| # | Yêu cầu |
|---|---|
| 1 | Thư viện lỗi cố ý: **mỗi** lỗi trong bảng §2.4 của `12_PHUONG_PHAP_THUC_NGHIEM.md` phải bị bắt |
| 2 | Kiểm tra **harness bắt lỗi** phải nằm trong test suite, chạy trong CI |
| 3 | Báo cáo phải ghi rõ **phạm vi** kiểm thử — không nói "chứng minh đúng" |

### 3.5. Yêu cầu bắt buộc

| # | Yêu cầu |
|---|---|
| 1 | Python 3.10+; không phụ thuộc nặng |
| 2 | License Apache-2.0 |
| 3 | CLI: `python -m apex.harness --graph X --workload Y --index Z` |
| 4 | Output JSON để tích hợp CI |
| 5 | Tài liệu: cách thêm một chỉ mục mới (plugin API) |

---

## 4. P3 — Bộ workload + graph generator

### 4.1. Nội dung

| # | Thành phần | Mô tả |
|---|---|---|
| 1 | `graph_gen` | 10 họ đồ thị (G-1..G-10 của `12_...` §3.1) |
| 2 | `label_gen` | 5 phân bố nhãn (L-1..L-5) |
| 3 | `workload_gen` | 6 loại workload (WL-1..WL-6) + 4 thứ tự chèn |
| 4 | `policy_gen` | Sinh chính sách theo họ Singleton/Conjunctive/Monotone |
| 5 | `verify_graph` | Kiểm tra DAG, thứ tự tôpô, đo tỉ lệ khả đạt |
| 6 | Tài liệu | Mô tả từng họ, tham số, đặc tính đo được |

### 4.2. Yêu cầu đặc biệt

| # | Yêu cầu | Lý do |
|---|---|---|
| 1 | **Tái lập được** bằng seed | Điều kiện tái lập |
| 2 | **In ra thống kê đặc trưng** của mỗi đồ thị sinh ra (tỉ lệ khả đạt, độ rộng, số nhãn) | Người dùng cần biết mình đang test cái gì |
| 3 | **Ghi kết quả vào file** kèm checksum | Kiểm chứng toàn vẹn |
| 4 | **Không phụ thuộc** vào thư viện đồ thị nặng | Tái lập mọi nơi |

### 4.3. Ví dụ sử dụng

```python
from apex.workload import GraphGen, WorkloadGen

g = GraphGen.family("G-5", n=100_000, m=500_000, sigma=12, seed=42)
g.describe()          # in thống kê đặc trưng
g.verify()            # assert DAG, assert thứ tự tôpô

w = WorkloadGen.type("WL-1", graph=g, n_queries=50_000,
                     policies="conjunctive", seed=7)
w.write("workload-wl1.json")
```

---

## 5. P4 — Bộ cấu hình baseline

### 5.1. Nội dung

| # | Thành phần | Mô tả |
|---|---|---|
| 1 | `baseline.dfs_labeled` | B-6 — DFS có lọc nhãn (bắt buộc) |
| 2 | `baseline.bfs_bounded` | B-7 — BFS giới hạn số bước |
| 3 | `baseline.query_cache` | B-8 — cache kết quả truy vấn |
| 4 | `baseline.bitset` | B-9 — bitset reachability |
| 5 | `baseline.topo_filter` | B-10 — lọc tôpô |
| 6 | `baseline.policy_index` | B-11 — chỉ mục theo chính sách |
| 7 | `baseline.partial_closure` | B-12 — partial transitive closure |
| 8 | `baseline.label_agnostic` | B-13 — reachability filter bỏ qua nhãn |
| 9 | Cấu hình cho DLCR, Landmark, SEA 2025 | B-1..B-3 — kèm hướng dẫn cài |

### 5.2. Đặc tính: giá trị **có điều kiện**

| # | Điều kiện | Hệ quả |
|---|---|---|
| 1 | Đây là **bản thích nghi do tác giả cài đặt** | Phải ghi rõ trong bài báo và README |
| 2 | Không phải hiện thực **chuẩn** của các công trình gốc | So sánh có thể bất lợi |
| 3 | Vì vậy phải **công khai mã nguồn** để người khác kiểm chứng | Bắt buộc |

> **Đây là điểm phải trung thực:** baseline do tác giả tự cài **không** thay thế được bản gốc của
> tác giả gốc. Bài báo phải nói rõ điều này — và đó là điều mà reviewer sẽ đánh giá cao.

---

## 6. P5 — Quy trình benchmark

### 6.1. Nội dung

| # | Thành phần | Mô tả |
|---|---|---|
| 1 | `bench.run` | Chạy một cấu hình; trả về bảng kết quả 16 cột |
| 2 | `bench.sweep` | Quét ngân sách \(B\) → dựng đường biên \(\mathcal{F}(B)\) |
| 3 | `bench.stats` | Bootstrap CI, kiểm định Wilcoxon |
| 4 | `bench.report` | Sinh bảng Markdown/LaTeX từ kết quả |
| 5 | `bench.reproduce` | Sinh script tái lập từ một file cấu hình |

### 6.2. Đặc tính

> **P5 là sản phẩm chỉ phục vụ thực nghiệm của đề tài** — giá trị cộng đồng ở mức trung bình.
> Nó hữu ích nếu nó **tạo ra bảng LaTeX sẵn dùng** cho các bài về chỉ mục đồ thị — và đó là điều
> nên nhắm tới.

---

## 7. P6 — Hướng dẫn tái lập thực nghiệm

### 7.1. Nội dung

| # | Tài liệu | Mô tả |
|---|---|---|
| 1 | `REPRODUCE.md` | Cách chạy lại toàn bộ bài báo từ đầu |
| 2 | `ENVIRONMENT.md` | Phiên bản phần mềm, phần cứng, cách dựng môi trường |
| 3 | `DATASETS.md` | Mô tả từng bộ workload, checksum, cách sinh lại |
| 4 | `FAQ.md` | Câu hỏi thường gặp và lỗi thường gặp |
| 5 | `KNOWN_ISSUES.md` | Hạn chế đã biết, phần mềm chưa hỗ trợ |

### 7.2. Yêu cầu bắt buộc

| # | Yêu cầu |
|---|---|
| 1 | **Một lệnh** tái lập toàn bộ bảng kết quả chính |
| 2 | **Tổng thời gian ước tính** của lệnh đó |
| 3 | **Kích thước tải về** và **yêu cầu tài nguyên** |
| 4 | Có **script kiểm tra** môi trường trước khi chạy |

### 7.3. Vì sao có giá trị độc lập

Khảo sát tinh thần khoa học hiện đại đang đòi hỏi artifact review. Một bộ hướng dẫn tái lập **hoàn
chỉnh** là thứ giúp một bài báo về đồ thị vượt qua bước "artifact evaluation" của hội nghị Q1 —
và nó là thứ **hiếm** trong lĩnh vực này.

---

## 8. P7 — Tài liệu mô hình toán học

### 8.1. Nội dung

| # | Tài liệu | Mô tả |
|---|---|---|
| 1 | `MODEL.md` | Định nghĩa đầy đủ: đồ thị, nhãn, chính sách, truy vấn, cập nhật, ngân sách |
| 2 | `SOUNDNESS.md` | Điều kiện soundness — **kèm giải thích trực giác và phản ví dụ** |
| 3 | `METRICS.md` | Mọi metric và công thức tính — **kèm quy ước kế toán bộ nhớ** |
| 4 | `GLOSSARY.md` | Thuật ngữ Anh ↔ Việt, tên gọi thay thế | 
| 5 | `READINGS.md` | Danh sách đọc, phân loại theo chủ đề, ghi chú "đọc vì sao" |

### 8.2. Đặc điểm quan trọng

> **`MODEL.md` và `METRICS.md` phải đủ để một người viết lại hiện thực mà không cần đọc bài báo.**

Đây là tiêu chuẩn thực tế. Nếu cần đọc bài báo để hiểu metric → tài liệu chưa đủ.

### 8.3. `SOUNDNESS.md` — nội dung bắt buộc

| # | Mục | Vì sao |
|---|---|---|
| 1 | Phát biểu chính xác | — |
| 2 | **Giải thích trực giác** — tại sao âm tính sound là khó | Giá trị lớn nhất của tài liệu này |
| 3 | **Phản ví dụ** CE-1..CE-9 | Cho thấy ranh giới |
| 4 | **Bốn tầng bảo đảm** (T1-ĐG..T4-HS) | Ngăn hiểu nhầm |
| 5 | So sánh với BFL, Landmark, DLCR | Định vị |
| 6 | **Điều kiện bảo đảm bên ngoài** (quan sát đầy đủ, nhãn đúng) | — |

---

## 9. P8 — Ví dụ tích hợp giám sát AI Agent

### 9.1. Nội dung

| # | Thành phần | Mô tả |
|---|---|---|
| 1 | `examples/agent_monitor/` | Ví dụ end-to-end: ghi log provenance → dựng DAG → truy vấn → hành động |
| 2 | `examples/instrumentation.py` | Mẫu instrumentation ghi log (ẩn danh hoá) |
| 3 | `examples/labeling.py` | Mẫu gán nhãn theo LG-1..LG-4 |
| 4 | `examples/README.md` | Giải thích từng bước |

### 9.2. Đặc điểm

> **P8 là stretch (SC).** Nó chỉ nên được làm nếu còn thời gian. Giá trị của nó là **minh hoạ**, không
> phải đóng góp khoa học — vì vậy nó **không** được tính vào điều kiện hoàn thành.

---

## 10. Bảng phân bổ ưu tiên

> Đây là **gợi ý phân bổ thời gian**, không phải cam kết.

| # | Sản phẩm | Giờ ước tính | Mức bắt buộc |
|---|---|---|---|
| **P2** | Oracle + harness | 25–40 | **Bắt buộc** (MVSC-3, MVSC-4) |
| **P3** | Workload + generator | 20–32 | **Bắt buộc** (MVSC-3) |
| **P6** | Hướng dẫn tái lập | 6–10 | **Bắt buộc** |
| **P7** | Tài liệu mô hình toán học | 8–14 | **Bắt buộc** |
| **P4** | Bộ cấu hình baseline | 20–30 | Bắt buộc cho phần đánh giá |
| **P5** | Quy trình benchmark | 12–18 | Nên có |
| **P1** | Thư viện APEX | 15–25 | Nếu có thuật toán |
| **P8** | Ví dụ tích hợp AI Agent | 8–14 | Stretch |
| | **Tổng** | **≈114–183** | |

> **Ghi chú:** con số này **cộng** vào phần thực nghiệm (≈205–375 giờ ở `12_...` §12). Tổng phần
> "công cụ + sản phẩm" ước tính **≈320–560 giờ**. Con số này **phải** phản ánh vào
> `18_LIEN_KET_VOI_ROADMAP_1950_GIO.md`.

> **Nhận xét chiến lược:** phần lớn giá trị cộng đồng nằm ở **P2 + P3 + P6 + P7** — tức những thứ
> **không phụ thuộc** vào việc thuật toán có thành công hay không. Vì vậy nếu thời gian bị ép,
> hãy **giữ** bốn sản phẩm này và **bỏ** P1/P8 trước.

---

## 11. Quy trình phát hành

| # | Mốc | Việc |
|---|---|---|
| 1 | Khi có oracle + harness ổn định | Phát hành **P2** sớm (dạng `0.1`) — không đợi bài báo |
| 2 | Khi có bộ workload | Phát hành **P3** |
| 3 | Khi có kết quả thực nghiệm ổn định | Phát hành **P6**, **P7** |
| 4 | Khi có thuật toán | Phát hành **P1** |
| 5 | Cùng bài báo | Phát hành **P4**, **P5** |
| 6 | Nếu còn thời gian | Phát hành **P8** |

> **Phát hành sớm P2 là chiến lược quan trọng.** Một harness kiểm chứng có thể được dùng bởi người
> khác **trước khi** bài báo của đề tài được chấp nhận — và điều đó tạo citation cho bài báo.

---

## 12. Vấn đề bản quyền và phân phối

| # | Vấn đề | Xử lý |
|---|---|---|
| 1 | **Không** đưa toàn văn bài báo có bản quyền lên GitHub | Chỉ trích dẫn + DOI |
| 2 | **Không** đưa log provenance thật có dữ liệu nhạy cảm | Chỉ dữ liệu tổng hợp hoặc ẩn danh hoá |
| 3 | **Không** đưa mã nguồn của baseline gốc nếu license không cho phép | Dùng bản thích nghi do tác giả viết |
| 4 | Mã của đề tài | Apache-2.0 hoặc MIT |
| 5 | Dữ liệu tổng hợp | CC0 / CC-BY-4.0 |
| 6 | Log thật (nếu có) | **Phải** có consent; hoặc chỉ công bố đặc trưng tổng hợp |
| 7 | Trích dẫn nguyên văn | Trích với attribution, không vượt quá mức cho phép |

> **Quy tắc của workspace:** quét secret bắt buộc trước mỗi lần push. Xem
> `.cursor/rules/github-auto-sync.mdc`.

---

## 13. Những gì tài liệu này **không** làm

- **Không** xây dựng bất kỳ sản phẩm nào — chỉ thiết kế.
- **Không** cam kết thời gian — các con số là ước lượng.
- **Không** khẳng định sản phẩm nào "sẽ được cộng đồng sử dụng".
- **Không** phát triển thêm dataset độc lập.
- **Không** quyết định ngôn ngữ lập trình cuối cùng của P1.

---

## 14. Nguồn tham khảo

**Nguồn nội bộ:**
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/05_GIA_THUYET_KHOA_HOC.md` §5 (các bảng kết quả cần sinh)
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/06_DONG_GOP_KHOA_HOC_COT_LOI.md` §2.1, §2.2
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/12_PHUONG_PHAP_THUC_NGHIEM.md` §1–§6, §12
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/13_UNG_DUNG_AI_AGENT_SECURITY.md`
- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` GAP-05, GAP-07
- `AI_SECURITY_RESEARCH_2027/14_RESEARCH_STARTER_KIT_VI/12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md`
- `.cursor/rules/github-auto-sync.mdc` — quy tắc đồng bộ GitHub
