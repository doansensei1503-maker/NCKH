# PHƯƠNG PHÁP THỰC NGHIỆM — Phase 42

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức, mã định danh giữ nguyên tiếng Anh.
>
> ## ⚠ CHỈ THIẾT KẾ — KHÔNG THỰC HIỆN
>
> Tài liệu này **thiết kế** phương pháp thực nghiệm. Nó **không** chạy thí nghiệm, **không** tạo số
> liệu, **không** tạo biểu đồ. Mọi bảng kết quả trong tài liệu này là **mẫu với ô trống** và
> đánh dấu `—`.
>
> **Không có con số nào trong tài liệu này là số đo thật.**

---

## 0. Mục đích và nguyên tắc

### 0.1. Mục đích

Phương pháp này phải trả lời ba câu hỏi, bằng thực nghiệm:

| # | Câu hỏi | Qua RQ |
|---|---|---|
| Q-Đ1 | Chỉ mục có **thực sự sound** không — tức \(\mathrm{FNR}=0\)? | RQ1, T1 |
| Q-Đ2 | Dưới ngân sách bộ nhớ, **chứng nhận được bao nhiêu**? | RQ2, T4 |
| Q-Đ3 | **Duy trì** được soundness và hiệu quả khi đồ thị lớn lên? | RQ3, T3 |

### 0.2. Bảy nguyên tắc bắt buộc

| # | Nguyên tắc | Lý do |
|---|---|---|
| **PE-1** | **Oracle trước, thuật toán sau** | Không có oracle đúng thì mọi phép đo là vô nghĩa |
| **PE-2** | **Differential testing bắt buộc** — ba chiều: chỉ mục × oracle × oracle thứ hai | Đây là bằng chứng, không phải kiểm tra |
| **PE-3** | **D-1 trong mọi bảng** | Chống thiết kế tầm thường |
| **PE-4** | **Chi phí đầy đủ**: build + update + query + fallback | Bỏ fallback là tự bóp méo kết quả |
| **PE-5** | **Bộ tinh chỉnh tách biệt** khỏi bộ đánh giá | Chống D-6 (tối ưu trên dữ liệu kiểm thử) |
| **PE-6** | **≥5 instance/cấu hình**, báo cáo CI | Một lần chạy không đủ |
| **PE-7** | **Cùng phần cứng, cùng workload, cùng ngữ nghĩa, cùng mô hình cập nhật** cho mọi baseline | Chống so sánh thiên lệch |

---

## 1. Ground-truth oracle

### 1.1. Yêu cầu

Oracle là **nguồn sự thật** về ngữ nghĩa truy vấn. Mọi phép đo khác đều so với oracle.

| # | Yêu cầu | Kiểm tra |
|---|---|---|
| O-1 | Trả về **đúng** boolean cho mọi truy vấn theo Mô hình A | — |
| O-2 | **Độc lập** với chỉ mục đang đánh giá — không dùng chung mã | Xem §1.2 |
| O-3 | Tối ưu cho **độ đúng**, không cho tốc độ | — |
| O-4 | Có **hai hiện thực độc lập** cho cùng một ngữ nghĩa | Xem §1.3 |

### 1.2. Oracle A — DFS/BFS có bộ lọc nhãn

> **⚠ Đính chính Phase 51 — ký hiệu "Oracle A" / "Oracle B" ở đây KHÔNG phải "Mô hình A" /
> "Mô hình B".**
> "Oracle A" và "Oracle B" là **hai hiện thực độc lập của cùng một ngữ nghĩa — Mô hình A**
> (\(\Lambda(\pi)\subseteq P\)). Mô hình B (\(P\subseteq\Lambda(\pi)\)) **không** nằm trong phạm vi
> thực nghiệm và **không** được hiện thực ở đây.
>
> Vì ký hiệu trùng tên có thể gây hiểu nhầm trong bài báo, tác giả **nên** đổi tên trong bản thảo
> sang `oracle_forward` (lọc trước, duyệt xuôi từ \(s\)) và `oracle_backward` (lọc sau, duyệt ngược từ
> \(t\)). Trong tài liệu nội bộ này giữ nguyên tên cũ để **không phá vỡ** lịch sử tham chiếu chéo.
> Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §2.5 (M-5) — oracle A được sửa để tuân quy ước đường đi
> **không rỗng**.

```
oracle_A(G, s, t, P):
    # P là tập nhãn được phép (Mô hình A)
    visited ← ∅
    stack ← [(s, ∅, 0)]         # (đỉnh, tập nhãn đã đi qua, số cạnh đã đi)
    while stack not empty:
        (v, Λ, k) ← stack.pop()
        if v ∈ visited: continue
        visited ← visited ∪ {v}
        if v == t and k ≥ 1: return TRUE   # chỉ đường đi KHÔNG rỗng mới thỏa
        for (v, w, λ) ∈ out_edges(G):
            if λ ∈ P:             # lọc nhãn
                stack.push((w, Λ ∪ {λ}, k + 1))
    return FALSE
```

**Đặc tính:**
- Đúng theo Mô hình A: một đường đi thỏa phải có mọi nhãn thuộc \(P\).
- Chi phí: \(O(|V|+|E|)\) mỗi truy vấn.
- **Chú ý:** nếu không lọc nhãn, nó là oracle cho reachability thuần — **không** phải oracle cho bài toán này.

### 1.3. Oracle B — DFS ngược có đảo chính sách

Một hiện thực **độc lập về cấu trúc**: duyệt **ngược** từ \(t\), tích luỹ nhãn theo hướng ngược.

```
oracle_B(G, s, t, P):
    # Tích luỹ tập nhãn của đường đi; kiểm tra tất cả nhãn đều ∈ P
    visited ← ∅
    stack ← [(t, ∅)]
    while stack not empty:
        (v, Λ) ← stack.pop()
        if v ∈ visited: continue
        visited ← visited ∪ {v}
        for (u, v, λ) ∈ in_edges(G):
            Λ' ← Λ ∪ {λ}
            if Λ' ⊆ P:               # điều kiện khác vị trí so với oracle_A
                if u == s: return TRUE
                stack.push((u, Λ'))
    return FALSE
```

**Vì sao hai oracle này độc lập:**
- Oracle A lọc nhãn **trước khi** đi; oracle B lọc **sau khi** tích luỹ.
- Oracle A duyệt xuôi từ \(s\); oracle B duyệt ngược từ \(t\).
- Chúng sẽ **lệch nhau** nếu một trong hai có lỗi lập luận.

### 1.4. Kiểm tra oracle

| # | Kiểm tra | Tiêu chí |
|---|---|---|
| OC-1 | Oracle A và Oracle B cho **cùng** kết quả trên ≥\(10^5\) truy vấn ngẫu nhiên | Khác nhau ở **bất kỳ** truy vấn nào → phải tìm nguyên nhân trước khi đi tiếp |
| OC-2 | Trên đồ thị rỗng / không có đường đi | Cả hai trả FALSE |
| OC-3 | \(s = t\) | Cả hai trả FALSE — quy ước đường đi **không rỗng** (\(\ge 1\) cạnh): không có đường đi rỗng hợp lệ, nên không tồn tại \(\pi: s \rightsquigarrow t\) |
| OC-3b | \(s = t\) **và** tồn tại chu trình đi qua \(s\) với mọi nhãn thuộc \(P\) | Cả hai trả TRUE — chu trình là đường đi **không rỗng** hợp lệ |
| OC-4 | \(\mathcal{P} = \emptyset\) | Cả hai trả FALSE (không nhãn nào được phép) |
| OC-5 | So sánh với một hiện thực **bất kỳ** khác (ví dụ Python brute-force trên đồ thị nhỏ) | Khớp trên đồ thị ≤100 đỉnh |
| OC-6 | Trên đồ thị có chu trình ngẫu nhiên (dù ngoài phạm vi) | Kiểm tra oracle vẫn đúng — đây là kiểm tra **độc lập** của oracle, không phải của chỉ mục |

> **OC-6 là kiểm tra tốt:** nếu oracle sai ở trường hợp có chu trình, ta sẽ biết trước khi dùng nó
> để kết luận về chỉ mục.

---

## 2. Differential testing harness

### 2.1. Ba chiều

```
                 ┌──────────────┐
                 │  ORACLE A    │
                 └──────┬───────┘
                        │
        ┌───────────────┼───────────────┐
        │               │               │
   ┌────▼────┐     ┌────▼────┐     ┌────▼────┐
   │  CHỈ MỤC │     │ ORACLE B│     │  D-1    │
   │  (APEX)  │     │         │     │ UNKNOWN │
   └────┬────┘     └────┬────┘     └────┬────┘
        │               │               │
        └───────────────┼───────────────┘
                        │
              ┌─────────▼─────────┐
              │  BÁO CÁO VI PHẠM │
              └───────────────────┘
```

### 2.2. Bốn kiểm tra bắt buộc

| # | Kiểm tra | Điều kiện vi phạm | Bắt lỗi nào |
|---|---|---|---|
| **DT-1** | **Soundness** | Chỉ mục trả `FALSE` mà oracle trả TRUE | **F-01, F-02, F-03** — lỗi nghiêm trọng nhất |
| **DT-2** | **Tính đầy đủ một phần** | Chỉ mục trả `UNKNOWN` mà oracle trả TRUE, **trong khi** đã trả `TRUE` cho truy vấn cùng cặp \((s,t)\) trước đó | Mất thông tin tăng dần |
| **DT-3** | **Tương thích oracle A/B** | A ≠ B | Lỗi oracle |
| **DT-4** | **Bất biến tính đơn điệu** | \(\mathrm{CR}^{+}\) giảm khi tăng ngân sách | Lỗi thiết kế cấu hình |

### 2.3. Bốn kiểm tra bổ sung (khuyến nghị)

| # | Kiểm tra | Mục đích |
|---|---|---|
| DT-5 | **Hoán vị thứ tự cha** | Xác nhận bổ đề P3 (join kết hợp & giao hoán) — bổ đề và phép kiểm thử cùng lúc |
| DT-6 | **Hoán vị thứ tự chèn** | Đo ảnh hưởng của thứ tự chèn — bắt F-01/F-03 |
| DT-7 | **Bất biến chuẩn hoá antichain** | Xác nhận P15 |
| DT-8 | **Tương tác chính sách** | Cùng đồ thị, hai chính sách → kết quả phải khác nhau nếu chính sách khác |

### 2.4. Yêu cầu "harness phải bắt được lỗi cố ý"

> **Bắt buộc:** tác giả phải **cố ý** cài lỗi vào chỉ mục và xác nhận harness bắt được. Không có
> bước này, kết quả "0 vi phạm" không có giá trị bằng chứng.

| Lỗi cố ý | Kỳ vọng harness bắt |
|---|---|
| Bỏ qua điều kiện `FRESH` | DT-1 bắt được trên đồ thị có đường đi mới sinh sau epoch |
| Gộp lớp nhãn quá mức (F-02) | DT-1 bắt được |
| Dùng `contribute` sai (thêm nhãn không thuộc đường đi) | DT-1 bắt được — và đây là lỗi **dương tính giả**, đáng chú ý |
| Không chuẩn hoá antichain | DT-1 hoặc DT-2 bắt được |
| Trả `FALSE` khi không chắc | DT-1 bắt được ngay |

> **Bảng này phải được đưa vào bài báo** — nó biến "harness không tìm thấy lỗi" từ một tuyên bố
> vô nghĩa thành một **tuyên bố có bằng chứng**.

### 2.5. Báo cáo khi không tìm thấy vi phạm

Bài báo **phải** nói rõ:

> *"Trên \(N\) truy vấn ngẫu nhiên và \(M\) trường hợp cố ý, harness không phát hiện vi phạm
> soundness. **Điều này không chứng minh** chỉ mục đúng — nó chỉ chứng minh rằng harness không tìm
> thấy lỗi trong phạm vi đã kiểm thử."*

Xem thêm `07_KHUNG_DINH_LY_VA_BO_DE.md` §3.6 (CE-3): nếu tác giả **không** tìm được phản ví dụ
nào, đó **không** phải bằng chứng T1 đúng.

---

## 3. Bộ sinh đồ thị

### 3.1. Các họ đồ thị cần thiết

| # | Họ đồ thị | Tham số | Mục đích |
|---|---|---|---|
| **G-1** | **Chuỗi** (path) | \(n\) | Biên dưới; \(\mathrm{CR}^{+}\) rất cao; `FRESH` rẻ |
| **G-2** | **Chuỗi cấp số mũ** | \(n, d\) | Có nhiều đường đi; độ rộng nhỏ |
| **G-3** | **Lưới 2 chiều** | \(r, c\) | Độ rộng lớn; bộ nhớ phụ thuộc độ rộng (như SEA 2025) |
| **G-4** | **Cây ngẫu nhiên có hướng** | \(n\), độ sâu | Đường đi đơn giản |
| **G-5** | **DAG ngẫu nhiên theo thứ tự tôpô** | \(n, m, \sigma\) | **Lớp chính** — dùng cho đường biên \(\mathcal{F}(B)\) |
| **G-6** | **DAG theo mô hình thực tế** (dependency graph phần mềm) | — | Hiệu thực |
| **G-7** | **DAG "rẻo"** (adversarial) | — | Bắt trường hợp xấu nhất — phục vụ H1-d, H2-d |
| **G-8** | **G-5 với tỉ lệ khả đạt cố định** | \(p\) | Kiểm soát biến chi phối nhất (CSUR §5.1) |
| **G-9** | **Bậc vào bị hạn chế** | \(k\) | Kiểm tra ảnh hưởng của số cha lên chi phí cập nhật |
| **G-10** | **Lưới ngẫu nhiên theo mô hình Erdős–Rényi có hướng** | \(n, p\) | So sánh với lý thuyết đồ thị ngẫu nhiên |

### 3.2. Cấu trúc G-7 (DAG "rẻo") — thiết kế

Mục tiêu: phủ định H1-d hoặc H2-d, và là trường hợp xấu nhất cho `FRESH`.

```
Cấu trúc:  s → ... → (đường dài N) → v_có_nhãn_hiếm → t
           cùng thời:   nhiều nhánh "chết" dẫn tới đích không khả đạt

Truy vấn âm:  (s, t, P) với P chứa nhãn hiếm chỉ xuất hiện ở cuối
→ để chứng nhận FALSE, chỉ mục phải biết rằng đường đi duy nhất chứa nhãn hiếm
   đã được theo dõi đủ sâu. Nếu tóm tắt bị cắt → UNKNOWN.
```

Biến thể cần dựng: (i) đường dài không có nhãn; (ii) đường dài có nhãn hiếm ở giữa; (iii) nhiều
đường đi song song, mỗi đường một nhãn.

### 3.3. Phân bố nhãn

| # | Phân bố | Mục đích |
|---|---|---|
| L-1 | **Đồng nhất** trên \(\sigma\) nhãn | Trường hợp cơ sở |
| L-2 | **Zipf** — nhãn phổ biến hiếm | Thực tế |
| L-3 | **Tập trung** — 90% cạnh mang 1 nhãn | Tóm tắt nhỏ → \(\mathrm{CR}^{+}\) cao |
| L-4 | **Rời rạc** — mỗi cạnh một nhãn ngẫu nhiên | Tóm tắt lớn → \(\mathrm{CR}^{+}\) thấp |
| L-5 | **Theo chuỗi** — nhãn thay đổi có quy luật | Kiểm tra ảnh hưởng của **tính chọn lọc** |

> **L-5 rất quan trọng:** "tính chọn lọc của chính sách" là biến quyết định \(\mathrm{CR}^{+}\) theo
> `08_MO_HINH_TOI_UU_HOA.md` §7.3. Nếu mọi truy vấn dùng chính sách ngẫu nhiên, kết quả sẽ không
> nói lên điều gì.

### 3.4. Yêu cầu về generator

| # | Yêu cầu |
|---|---|
| GEN-1 | **Tái lập được** — cùng seed → cùng đồ thị |
| GEN-2 | **Đóng gói** — có tài liệu, có test, có license |
| GEN-3 | **Kiểm tra DAG** — assert không chu trình, assert thứ tự tôpô hợp lệ |
| GEN-4 | **Kiểm tra tỉ lệ khả đạt** — đo và in ra, để xác nhận đúng lớp đồ thị |
| GEN-5 | **Tốc độ** — sinh đồ thị \(10^6\) đỉnh trong < 60 giây |

---

## 4. Workload

### 4.1. Bốn thành phần

| # | Thành phần | Mô tả |
|---|---|---|
| W-1 | **Tập truy vấn** | Cặp \((s,t)\) + chính sách |
| W-2 | **Chính sách** | Tập \(\mathcal{P}\) dùng trong workload |
| W-3 | **Chuỗi chèn** | Thứ tự chèn các đỉnh |
| W-4 | **Lịch trình xen kẽ** | Truy vấn và chèn xen kẽ nhau thế nào |

### 4.2. Sáu loại workload bắt buộc

| # | Loại | Đặc trưng | Phục vụ |
|---|---|---|---|
| **WL-1** | **Âm tính chiếm ưu thế** | ≥90% truy vấn không thỏa | CSUR §5.1 — trường hợp thú vị nhất |
| **WL-2** | **Dương tính chiếm ưu thế** | ≥90% truy vấn thỏa | Chống "tối ưu cho workload âm" |
| **WL-3** | **Cân bằng** | 50/50 | Trung tính |
| **WL-4** | **Truy vấn tập trung** | Truy vấn lặp lại nhiều lần trên cùng cặp | Đo tái sử dụng |
| **WL-5** | **Chính sách thay đổi** | Chính sách đổi giữa các truy vấn | Phục vụ H3-c |
| **WL-6** | **Truy vấn đều** | Phân bố \((s,t)\) đều | So sánh với workload có thiên lệch |

### 4.3. Thứ tự chèn — bốn biến thể bắt buộc

| # | Thứ tự | Ý nghĩa |
|---|---|---|
| **O-T** | **Tôpô** | Thuận lợi — trường hợp tốt |
| **O-R** | **Đối nghịch tôpô** | Xấu nhất — bắt F-01/F-03 |
| **O-Rand** | **Ngẫu nhiên** | Trung bình |
| **O-Batch** | **Theo lô** (chèn hết một tầng rồi tầng sau) | Gần với thực tế provenance |

> **Bắt buộc** báo cáo kết quả **theo thứ tự chèn**, vì toàn bộ vấn đề freshness nằm ở đây. Đánh
> giá một thứ tự duy nhất sẽ bỏ sót đúng lớp lỗi mà đề tài nghiên cứu.

### 4.4. Công bố workload

Bài báo **phải** công bố:

| # | Mục | Ví dụ |
|---|---|---|
| 1 | Tổng số truy vấn \(m\) | 100 000 |
| 2 | Tỉ lệ truy vấn âm | 92 % |
| 3 | Số chính sách \(|\mathcal{P}|\) | 8 |
| 4 | Chính sách có đổi giữa chừng không | Không (thay đổi ở mốc 40 %) |
| 5 | Phân bố \(s\) | Đều trên \(V\) |
| 6 | Phân bố \(t\) | Đều trên \(V\), có giới hạn độ dài đường đi kỳ vọng |
| 7 | Tỉ lệ truy vấn có thỏa **thực sự** (không phải theo oracle) | 8 % |

> **Mục 7 rất quan trọng:** \(\mathrm{CR}^{+}\) được đo trên các truy vấn **thực sự không thỏa**. Tỉ lệ
> này phải được đo bằng oracle, không ước lượng.

---

## 5. Baseline

### 5.1. Nhóm 1 — có hỗ trợ nhãn, so sánh trực tiếp

| # | Baseline | Nguồn | Đặc tính | Trạng thái cài đặt |
|---|---|---|---|---|
| B-1 | **DLCR** | PVLDB 15(8):1645–1657, 2022 | Động, đầy đủ, nhãn | **Cần cài lại** |
| B-2 | **Landmark** | SIGMOD 2017 | Tĩnh, một phần, nhãn, dương tính giả | **Cần cài lại** |
| B-3 | **SEA 2025** | LIPIcs SEA 2025 | Append-only, chính xác, **không nhãn** | **Cần cài lại** |
| B-4 | **Chen & Singh** | TODS 46(2), 2021 | Tĩnh, đầy đủ, nhãn | Cần cài lại |
| B-5 | **P2H+** | PVLDB 13(12), 2020 | 2-hop đầy đủ | Cần cài lại |

### 5.2. Nhóm 2 — baseline thích nghi do tác giả tự hiện thực

| # | Baseline | Mô tả | Đo cái gì |
|---|---|---|---|
| B-6 | **DFS có bộ lọc nhãn** | Oracle A | **Chi phí fallback** — mốc so sánh bắt buộc |
| B-7 | **BFS giới hạn số bước** | Giới hạn chiều sâu \(k\) | **Cái giá** của việc không bảo đảm soundness (âm tính giả) |
| B-8 | **Cache kết quả truy vấn** | Bảng \((s,t,\mathcal{P}) \to\) đáp án | **Cái giá** của bộ nhớ đầy đủ |
| B-9 | **Bitset reachability** | Một bit cho mỗi cặp đỉnh | **Trần bộ nhớ** của cách tiếp cận dày đặc |
| B-10 | **Lọc tôpô** | Loại cạnh vi phạm thứ tự tôpô | **Tối ưu rẻ** áp dụng cho mọi baseline |
| B-11 | **Chỉ mục theo chính sách** | Một chỉ mục cho mỗi chính sách | **Đối thủ trực tiếp** với thiết kế theo chính sách |
| B-12 | **Partial transitive closure** | Materialise closure cho tập nguồn chọn | Biến thể của Landmark |
| B-13 | **Reachability filter bỏ qua nhãn** | Lọc thuần, kiểm tra nhãn sau | **Chi phí** của việc bỏ qua ràng buộc nhãn |

### 5.3. Baseline bắt buộc

> **Bắt buộc** phải có trong mọi bảng so sánh: **B-6** (DFS-lọc-nhãn, là oracle + chi phí fallback),
> **D-1** (chỉ mục trả `UNKNOWN` luôn), và **B-1** (DLCR — đối thủ chính).

### 5.4. Bắt buộc công bố về baseline tự hiện thực

| # | Yêu cầu |
|---|---|
| BL-1 | Ghi rõ **"bản thích nghi do tác giả cài đặt"** |
| BL-2 | Ghi rõ **điều gì đã bị giản lược** so với bản gốc |
| BL-3 | Đo baseline bằng **cùng công thức tổng chi phí** \(\operatorname{TC}\) |
| BL-4 | Cùng phần cứng, cùng workload, cùng ngữ nghĩa, cùng mô hình cập nhật |

---

## 6. Bảng kết quả bắt buộc

### 6.1. Bốn bảng chính

| # | Bảng | Nội dung | Ràng buộc |
|---|---|---|---|
| **T-A** | **Đường biên \(\mathcal{F}(B)\)** | \(\mathrm{CR}^{+}\) theo ngân sách | ≥8 điểm ngân sách · ≥3 cấu trúc thay thế · có CI · **có dòng D-1** |
| **T-B** | **So sánh baseline** | Mọi baseline, cùng workload, cùng ngân sách | Đủ 16 cột §6.2 · **có dòng D-1** |
| **T-C** | **Chi phí cập nhật** | Theo thứ tự chèn (4 biến thể) | p50/p95/p99 · **có cột "rebuild from scratch"** |
| **T-D** | **Dòng D-1** | Chỉ mục trả `UNKNOWN` luôn | Đưa vào T-A và T-B |

### 6.2. Mẫu bảng so sánh (16 cột bắt buộc)

| Cột | Đơn vị | Ghi chú |
|---|---|---|
| Phương pháp | — | Tên |
| \(\theta\) | — | Tham số cấu hình |
| \(M_I\) | bit | Chỉ mục chính |
| \(M_A\) | bit | Dữ liệu phụ trợ |
| \(M_G\) | bit | Đồ thị — **cột riêng, không gộp** |
| \(M_W\) | bit | Bộ nhớ làm việc |
| \(T_{\text{build}}\) | ms | |
| \(T_{\text{ins}}\) p50/p95/p99 | µs | |
| \(T_{\text{q}}\) p50/p95/**p99** | µs | **p99 bắt buộc** |
| \(T_{\text{fb}}\) | ms | |
| \(\operatorname{TC}\) | s | **Chỉ số sơ cấp** |
| \(\mathrm{CR}^{+}\) | % | **Mục tiêu** |
| \(\mathrm{CR}^{-}\) | % | |
| \(\mathrm{UR}\) | % | |
| \(\mathrm{FNR}\) | % | **= 0** |
| \(\mathrm{TPR}\) | % | |

### 6.3. Mẫu bảng — điền sau

| Phương pháp | \(\theta\) | \(M_I\) | \(M_A\) | \(M_G\) | \(M_W\) | \(T_{\text{build}}\) | \(T_{\text{ins}}\) | \(T_{\text{q}}\) | \(T_{\text{fb}}\) | \(\operatorname{TC}\) | \(\mathrm{CR}^{+}\) | \(\mathrm{CR}^{-}\) | \(\mathrm{UR}\) | \(\mathrm{FNR}\) | \(\mathrm{TPR}\) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **D-1** | — | 0 | 0 | — | — | 0 | 0 | 0 | — | — | **0.0** | **0.0** | **100.0** | 0.0 | 0.0 |
| B-6 DFS-lọc-nhãn | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| B-1 DLCR | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| B-2 Landmark | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| B-9 Bitset | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| **APEX** | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

> **Dòng D-1 là dòng cơ sở bắt buộc trong mọi bảng.** Nếu thuật toán không vượt D-1 trên một phép
> đo, bài báo phải nói thẳng.

---

## 7. Quy trình so sánh công bằng

### 7.1. Bảy điều kiện bắt buộc

| # | Điều kiện | Cách bảo đảm |
|---|---|---|
| 1 | **Cùng ngân sách bộ nhớ** khi phù hợp | Dựng đường biên ở cùng \(B\) cho mọi phương pháp |
| 2 | **Cùng workload** | Cùng một file workload, cùng seed |
| 3 | **Cùng phần cứng** | Cùng máy, không chạy song song, cùng trạng thái nhiệt |
| 4 | **Cùng ngữ nghĩa truy vấn** | Tất cả dùng Mô hình A |
| 5 | **Cùng mô hình cập nhật** | Tất cả dùng U1 (hoặc tất cả dùng đầy đủ nếu baseline không hỗ trợ U1 — **phải ghi rõ**) |
| 6 | **Tính đầy đủ preprocessing và update cost** | \(\operatorname{TC}\) theo §6.1 |
| 7 | **Không tinh chỉnh trên bộ đánh giá** | Bộ tinh chỉnh tách biệt |

### 7.2. Xử lý khi baseline không hỗ trợ cùng mô hình cập nhật

| Tình huống | Xử lý |
|---|---|
| Baseline là tĩnh (Landmark, Chen & Singh) | Chạy trên **snapshot** tại một mốc, và ghi rõ: *"baseline này tĩnh; để so sánh công bằng, nó được dựng lại ở mỗi mốc chèn — chi phí xây dựng lại được tính vào \(\operatorname{TC}\)"* |
| Baseline không có nhãn (SEA 2025, IFCA) | Chạy trên **đồ thị đã lọc nhãn** theo chính sách của truy vấn; ghi rõ đây là thích nghi |
| Baseline trả âm tính giả (Landmark) | Báo cáo **cả** FPR của nó; **không** so sánh \(\mathrm{CR}^{+}\) với nó một cách không công bằng |

> **Điểm mấu chốt:** Landmark hướng **dương** tính giả. Nó không thể cạnh tranh về \(\mathrm{CR}^{+}\) —
> nó trả `FALSE` (hoặc "không tìm thấy") mà có thể sai. Vì vậy so sánh phải dựa trên **tổng chi
> phí** và **tỉ lệ đúng**, không chỉ \(\mathrm{CR}^{+}\).

---

## 8. Phân tích thống kê

### 8.1. Bốn yêu cầu

| # | Yêu cầu | Chi tiết |
|---|---|---|
| ST-1 | **≥5 instance/cấu hình** cho mỗi điểm dữ liệu | Không được báo cáo một lần chạy |
| ST-2 | **Bootstrap CI 95%** cho \(\mathrm{CR}^{+}\) và \(\operatorname{TC}\) | ≥1000 lần lấy mẫu lại |
| ST-3 | **Kiểm định Wilcoxon signed-rank** khi so sánh hai phương pháp trên cùng instance | Báo cáo giá trị p |
| ST-4 | **Báo cáo sai số** cho mọi phép đo thời gian | p50/p95/p99, không chỉ trung bình |

### 8.2. Điều kiện kết luận

Một kết luận so sánh chỉ được nêu nếu:

| # | Điều kiện |
|---|---|
| 1 | Khoảng CI **không chồng lấn** với khoảng CI của đối thủ, **hoặc** kiểm định cho thấy khác biệt có ý nghĩa (p < 0.05) |
| 2 | Số instance ≥ 5 |
| 3 | Cùng workload, cùng phần cứng |

> **Nếu không đạt** → viết: *"không quan sát được khác biệt có ý nghĩa thống kê"*, **không** viết
> *"nhanh hơn"*.

### 8.3. Cảnh báo về p-value

> Với \(n = 5\) instance, p-value có độ lực rất thấp. Vì vậy báo cáo **kích thước hiệu ứng**
> (effect size) bên cạnh p-value, và **không** dựa vào p-value để khẳng định. Đây là thực hành
> chuẩn mà reviewer thống kê sẽ đánh giá cao.

---

## 9. Nghiên cứu ablations

| # | Ablation | Biến thay đổi | Câu hỏi trả lời |
|---|---|---|---|
| AB-1 | Bỏ `FRESH` | Không kiểm tra freshness | **Đo** mức độ F-01/F-03 thực tế — và xác nhận harness bắt được |
| AB-2 | Bỏ chuẩn hoá antichain | Giữ phần tử bị chứa | Tác động lên bộ nhớ và \(\mathrm{CR}^{+}\) |
| AB-3 | Tắt nén (Hướng C) | Dùng danh sách tường minh | Tác động của nén lên bộ nhớ |
| AB-4 | Bật/tắt vô hiệu hoá chứng nhận (Hướng F) | — | Tác động lên chi phí cập nhật và \(\mathrm{CR}^{+}\) |
| AB-5 | Bật/tắt lọc tôpô | — | Tác động của tối ưu tôpô |
| AB-6 | Tham số \(\theta\) | Quét giá trị | Đơn điệu của \(\mathrm{CR}^{+}\) — kiểm chứng H2-a |

> **AB-1 là quan trọng nhất:** nó biến "chúng tôi kiểm tra freshness" thành **phép đo định lượng**
> về tầm quan trọng của `FRESH`. Đây là bằng chứng trực tiếp cho C-1 (đóng góp cốt lõi).

---

## 10. Khả năng mở rộng (scalability)

| # | Phép đo | Phạm vi | Mục tiêu |
|---|---|---|---|
| SC-1 | \(\mathrm{CR}^{+}\) theo \(n\) | \(10^3 \to 10^6\) | Đường ổn định |
| SC-2 | \(M_I\) theo \(n\) | Như trên | Kiểm tra T2 |
| SC-3 | \(T_{\text{ins}}\) theo vị trí chèn | Theo thứ tự tôpô vs đối nghịch | Kiểm tra H3-a |
| SC-4 | \(T_{\text{q}}\) theo \(|S[s]|\) | — | Kiểm tra chi phí truy vấn phụ thuộc tóm tắt |
| SC-5 | \(\operatorname{TC}\) theo \(n\) | — | Tổng quan |
| SC-6 | Số chứng nhận còn sống (nếu Hướng F) | Theo số chèn | Kiểm tra chi phí vô hiệu hoá |

### 10.1. Điểm dừng an toàn

| # | Điều kiện | Hành động |
|---|---|---|
| 1 | Bộ nhớ vượt **8 GB** | Dừng, ghi nhận |
| 2 | Thời gian một lần chạy vượt **4 giờ** | Dừng, giảm quy mô, ghi rõ |
| 3 | \(\mathrm{FNR} > 0\) | **Dừng ngay** — đây là lỗi soundness |

> **Điều kiện 3 là quan trọng nhất:** nếu \(\mathrm{FNR}>0\), mọi phép đo hiệu năng đều vô nghĩa.
> Phải dừng và sửa trước.

---

## 11. Tái lập thực nghiệm

| # | Yêu cầu | Cụ thể |
|---|---|---|
| RP-1 | **Mã nguồn** | Apache-2.0 hoặc MIT |
| RP-2 | **Môi trường** | Ngôn ngữ, phiên bản, hệ điều hành, thư viện, phiên bản chính xác |
| RP-3 | **Phần cứng** | CPU, RAM, SSD, hệ điều hành, kernel |
| RP-4 | **Lệnh chạy** | Một lệnh tái lập toàn bộ bảng kết quả |
| RP-5 | **Seed** | Mọi generator có seed cố định, công bố seed |
| RP-6 | **Dữ liệu** | Vùng sinh đồ thị dùng chung, có checksum |
| RP-7 | **Log thô** | Kết quả thô của mọi lần chạy — không chỉ bảng tổng hợp |

### 11.1. Tối thiểu phải công bố

```yaml
# Thông tin phiên bản thí nghiệm (mẫu)
experiment_version: "v0.1.0"
date: "YYYY-MM-DD"
hardware:
  cpu: "<model>"
  ram_gb: <N>
  storage: "SSD/NVMe"
  os: "<name+version>"
software:
  language: "<lang> <version>"
  deps: "<exact versions>"
seed: <integer>
datasets:
  - name: "<name>"
    checksum_sha256: "<hash>"
    generator_seed: <integer>
```

---

## 12. Mốc thời gian thực nghiệm (ước lượng)

| # | Công việc | Giờ ước tính |
|---|---|---|
| 1 | Oracle A + Oracle B + kiểm tra | 12–18 |
| 2 | Generator đồ thị (10 họ) + kiểm thử | 15–22 |
| 3 | Harness differential (8 kiểm tra) | 12–18 |
| 4 | Chỉ mục tối thiểu (Hướng B) | 15–25 |
| 5 | Baseline nhóm 2 (B-6..B-13) | 20–30 |
| 6 | Cài baseline nhóm 1 | 25–45 |
| 7 | Workload generator + 6 loại workload | 8–12 |
| 8 | Chạy thí nghiệm chính | 15–25 |
| 9 | Ablations (6) | 10–15 |
| 10 | Scalability | 8–12 |
| 11 | Phân tích thống kê + bảng | 12–18 |
| 12 | Tài liệu tái lập | 6–10 |
| | **Tổng** | **≈158–250** |

> **Ghi chú:** con số này **chưa** bao gồm thời gian sửa lỗi. Kinh nghiệm thực tế: thêm **30–50 %**.
> Tổng ước tính thực tế: **≈205–375 giờ**. Con số này **phải** được đưa vào roadmap ở
> `18_LIEN_KET_VOI_ROADMAP_1950_GIO.md`.

---

## 13. Những gì tài liệu này **không** làm

- **Không** chạy thí nghiệm nào.
- **Không** tạo số liệu, biểu đồ hay kết quả giả.
- **Không** tuyên bố phương pháp nào vượt trội.
- **Không** thay thế việc đọc tài liệu để hiểu ngữ nghĩa baseline.
- **Không** chốt workload cuối cùng — tác giả phải công bố và **tạo** workload.

---

## 14. Nguồn tham khảo

**Nguồn nội bộ:**
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` §6, §7
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/04_CAU_HOI_NGHIEN_CUU.md` §1.7, §2.7, §3.7
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/05_GIA_THUYET_KHOA_HOC.md` §5 (bảng T-E..T-K)
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/07_KHUNG_DINH_LY_VA_BO_DE.md` §3.6, §5.7
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/08_MO_HINH_TOI_UU_HOA.md` §5, §6, §7
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md` §1.2
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/10_KIEM_TOAN_TINH_MOI.md` §6
- `AI_SECURITY_RESEARCH_2027/14_RESEARCH_STARTER_KIT_VI/12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md`

**Tài liệu tham khảo đã xác minh:**
- CSUR 2025/2026 Reachability Indexing Survey — DOI `10.1145/3776737` — §5.1 — **FULL_TEXT (archived)**
- DLCR, PVLDB 15(8):1645–1657, 2022 — DOI `10.14778/3529337.3529348` — **FULL_TEXT_READ**
- Bulteau, L., David, P.-Y., Horn, F., Tran-Girard, E. SEA 2025 — DOI `10.4230/LIPIcs.SEA.2025.9` — **FULL_TEXT_READ**
- Landmark Indexing, SIGMOD:345–358, 2017 — DOI `10.1145/3035918.3035955` — **METADATA_ONLY**
- Chen, Y., Singh, G. ACM TODS 46(2):1–50, 2021 — DOI `10.1145/3451159` — **ABSTRACT_ONLY**
- P2H+, PVLDB 13(12):3455–3467, 2020 — DOI `10.14778/3380750.3380753`
- GRAIL, PVLDB 3(1–2):32–41, 2010 — DOI `10.14778/1920841.1920879`
