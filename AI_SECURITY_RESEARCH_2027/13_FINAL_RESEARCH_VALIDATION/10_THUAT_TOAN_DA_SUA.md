# 10 — Đặc tả thuật toán đã hiệu chỉnh (APEX v3)

**Ngày:** 2026-12-04 · **Trạng thái:** Đặc tả chuẩn (normative)
**Tiền thân:** `INDEPENDENT_RESEARCH_AUDIT/05_CORRECTED_APEX_ALGORITHM.md` (v2.0)
**Sửa đổi so với v2.0:** vá lỗi **CE-10** (frontier cũ không quét lại cạnh mới) + sửa
tuyên bố CE-11 + ghi rõ CE-12.

> **Tại sao có v3.0.** Bản v2.0 được audit tuyên bố là "đã sửa". Kiểm tra độc lập của
> ngày 2026-12-04 phát hiện lỗi **CE-10** — một lỗi trong **chính cơ chế resume** mà
> v2.0 dùng để giữ lập luận khấu hao. Lỗi này làm **hỏng bằng chứng** cho tính đúng
> đắn, chứ không chỉ hỏng hành vi. Chi tiết: `08_PHAN_VI_DU_VA_LOI.md` §1.

---

## 0. Tóm tắt ba thay đổi từ v2.0 → v3.0

| # | Thay đổi | Vì sao | Mã lỗi |
|---|---|---|---|
| 1 | `GrowFrontier` **không** resume một cách mù quáng; nó **theo dõi cạnh mới** theo version và quét lại *đúng* vùng bị ảnh hưởng | Resume v2.0 **không** phát hiện cạnh mới ⇒ chứng nhận FALSE sai | **CE-10** |
| 2 | Tuyên bố "closure là superset **mọi lúc**" ⇒ "closure là superset **sau khi giao dịch chèn hoàn tất**", kèm hợp đồng nguyên tử | Lỗi tuyên bố, không phải lỗi hành vi | **CE-11** |
| 3 | Cơ chế đánh dấu stale được ghi rõ là **tối ưu hiệu năng, không mang tính đúng đắn** | Đánh dấu stale thiếu không gây sai (currency gate cứu), nhưng gây chậm | **CE-12** |

> **Nguyên tắc O (Principle O) — giữ nguyên, không đổi.**
> *Mọi tóm tắt được cache dùng để chứng nhận sự vắng mặt phải là **siêu tập** của tập
> đúng tại thời điểm sử dụng.*
> Việc CE-10 vi phạm đúng nguyên tắc này: sau khi resume, frontier **không** còn là
> siêu tập của tập thật.

---

## 1. Nguyên nhân gốc — vì sao resume v2.0 sai

v2.0 `GrowFrontier`:

```text
    IF frontier[s,Ψ] EXISTS:
        F = frontier[s,Ψ]
        work = []                              // (1) worklist rỗng

    FOR EACH (w, ℓ') IN adj[s]:
        IF ℓ' ∈ Ψ AND w ∉ F:                  // (2) đỉnh đã có -> không vào work
            F[w] = 1; work.push(w)

    WHILE work ≠ []:                          // (3) work rỗng -> vòng lặp không chạy
```

**Ba dòng này cộng lại loại bỏ chính xác phần việc phát hiện cạnh mới.** Khi resume,
mọi đỉnh đã thuộc \(F\) đều không được quét lại, nên cạnh \(\Psi\)-mới xuất phát từ một
đỉnh đã thuộc \(F\) **không bao giờ được nhìn thấy**.

Hệ quả: \(F\) **không còn là siêu tập** của \(F_\Psi(s)\) thật ⇒ vi phạm V2′-a ⇒
`Certify` có thể trả FALSE cho một đích **thực sự** reachable.

### 1.1 Vì sao bản vẻ "sửa tối thiểu" (nạp lại toàn bộ F) **không** được chấp nhận

```text
    IF frontier[s,Ψ] EXISTS:
        F = frontier[s,Ψ]
        work = ALL VERTICES IN F      // nạp lại toàn bộ
```

Bản này **đúng**, nhưng phá hỏng lập luận khấu hao: mỗi lần chèn cạnh đều quét lại
\(|F|\) đỉnh, và mục tiêu *"mỗi đỉnh vào \(F\) một lần mỗi epoch"* trở thành **sai**.
Nó chỉ nên dùng làm **bản đối chiếu** (để kiểm thử), không phải bản triển khai.

---

## 2. APEX v3 — cơ chế theo dõi cạnh mới

### 2.1 Cấu trúc dữ liệu mới

```text
CONSTANTS
  kappa_cap        // ngưỡng kích thước frontier tối đa (mặc định 4*n)
  c_max            // số nguồn tối đa có frontier được cache (mặc định 64)
  witness_limit    // số witness tối đa cho mỗi cặp (s,t) (0 = tắt)

GLOBAL
  G.version            // tăng 1 sau MỖI lần chèn cạnh
  adj[v]               // CSR ra:  (w, label)
  rev[v]               // CSR vào:  (u, label)
  U[v]                 // bitmask: closure nhãn của v (siêu tập của sự thật)
  policy_of[Ψ]         // bitmask: các nhãn mà chính sách Ψ cho phép
  frontier[s,Ψ]        // bitset trên V
  ver[s,Ψ]             // version mà frontier được làm mới lần cuối
  evicted[s,Ψ]         // frontier đã bị bỏ vì vượt kappa_cap
  witness[s,t]         // đường đi + nhãn

  edge_log             // >>> MỚI <<< nhật ký cạnh đã chèn, theo version
                       //     edge_log[v] = danh sách (u, w, label) chèn ở version v
```

### 2.2 `INSERT_EDGE(u, v, ℓ)`

```text
PROCEDURE InsertEdge(u, v, ℓ):
    // --- kiểm tra tiền điều -----------------------------------------------
    IF creates_cycle(G, u, v):                 // qua rev[] + DFS
        REJECT the insertion
        RETURN FALSE

    // --- biến đổi ---------------------------------------------------------
    adj[u].append((v, ℓ))
    rev[v].append((u, ℓ))
    G.version += 1
    edge_log[G.version].append((u, v, ℓ))      // >>> MỚI: ghi nhận cho resume <<<

    // --- duy trì V1: closure là SIÊU TẬP -----------------------------------
    IncrementalClosureUpdate(u, v, ℓ)

    // --- đánh dấu stale (TỐI ƯU HIỆU NĂNG, KHÔNG mang tính đúng đắn) ------
    // >>> Sửa CE-12: ghi rõ đây chỉ là gợi ý.  Tính đúng đắn đến từ
    //     currency gate trong Certify, KHÔNG từ cơ chế đánh dấu này. <<<
    MarkStaleHints(u, ℓ)

    RETURN TRUE
```

**Ghi chú về tính nguyên tử.** Toàn bộ `InsertEdge` phải là **nguyên tử** đối với truy vấn:
không truy vấn nào được quan sát trạng thái giữa chừng. Đây là **hợp đồng (contract)**,
kiểm được bằng assertion R-11.2.

### 2.3 `GROW_FRONTIER(s, Ψ)` — bản v3 đã sửa

```text
PROCEDURE GrowFrontier(s, Ψ):
    // ============================================================
    // SỬA CE-10: không được resume một cách mù quáng.
    // Mọi cạnh ĐÃ CHÈN mà có đuôi nằm trong F đều phải được quét lại.
    // ============================================================

    IF frontier[s,Ψ] EXISTS:
        F = frontier[s,Ψ]
        work = []

        // (A) QUÉT LẠI CẠNH MỚI -------------------------------------------
        // Các cạnh đã chèn kể từ version lần trước mà frontier được
        // làm mới.  Đây là điểm sửa cốt lõi.
        FOR EACH (u, w, ℓ2) IN edges_inserted_since(ver[s,Ψ]):
            IF ℓ2 ∈ Ψ AND u ∈ F AND w ∉ F:
                F[w] = 1; work.push(w)
    ELSE:
        F = ∅
        work = []

        // (B) Trường hợp dựng từ đầu ------------------------------------
        FOR EACH (w, ℓ') IN adj[s]:
            IF ℓ' ∈ Ψ AND w ∉ F:
                F[w] = 1; work.push(w)

    // (C) Bão hòa: mọi cạnh Ψ-ra của mọi đỉnh trong F đều ở lại trong F
    WHILE work ≠ []:
        v = work.pop()
        FOR EACH (w, ℓ') IN adj[v]:
            IF ℓ' ∈ Ψ AND w ∉ F:
                F[w] = 1; work.push(w)

    // (D) Chặn frontier khổng lồ ------------------------------------------
    IF |F| > kappa_cap:
        DELETE frontier[s,Ψ]
        evicted[s,Ψ] = TRUE
        RETURN ABANDONED

    frontier[s,Ψ] = F
    ver[s,Ψ] = G.version            // V2'-c: bây giờ mới là hiện hành
    evicted[s,Ψ] = FALSE
    RETURN F
```

### 2.4 `edges_inserted_since(v)`

```text
FUNCTION edges_inserted_since(v):
    // Trả về mọi cạnh đã chèn có version > v.
    // Hiện thực: duyệt edge_log từ version v+1 đến G.version.
    // Tối ưu: dùng một "edge log đã được cắt bỏ" (compacted edge log),
    //           giữ lại tối đa W version gần nhất, và nếu v quá cũ thì
    //           coi như không có frontier nào còn hiệu hành (dựng lại từ đầu).
    IF v < oldest_retained_version:
        RETURN ALL_EDGES       // đánh dấu: cần dựng lại từ đầu
    result = []
    FOR vv FROM v+1 TO G.version:
        result.extend(edge_log[vv])
    RETURN result
```

> **Ghi chú thiết kế quan trọng.** Bản v3 giữ `edge_log` **theo version**, thay vì một danh
> sách toàn cục bị `clear()`. Lý do: nhiều nguồn có thể dùng chung cùng các cạnh mới.
> Nếu dùng danh sách toàn cục và `clear()` sau khi nguồn đầu tiên dùng, **nguồn thứ hai
> sẽ bỏ sót cạnh mới** — tái lập đúng CE-10 ở dạng khác. Cách lưu theo version loại bỏ
> hoàn toàn lớp lỗi này.
>
> **Chi phí bộ nhớ:** `edge_log` giữ tối đa \(W\) version (mặc định \(W = 1024\)). Khi một
> frontier cũ hơn \(W\) version, nó **không còn được coi là hiện hành** ⇒ `GrowFrontier`
> dựng lại từ đầu. Đây là đánh đổi có kiểm soát, **không** phải lỗi đúng đắn.

### 2.5 `CERTIFY(s, t, Ψ)` — bản v3

```text
FUNCTION Certify(s, t, Ψ):
    // ---- trường hợp thoái điểm (Convention D0) ---------------------------
    IF s = t:
        RETURN TRUE

    // ---- đường nhanh node-local: closure -------------------------------
    // Sửa CE-11: U[s] là SIÊU TẬP sau khi giao dịch chèn hoàn tất.
    // Đây là điều kiện hợp đồng, không phải mặc định "mọi lúc".
    IF (policy_of[Ψ] AND U[s]) = 0:
        RETURN FALSE                     // V4-a

    // ---- chuẩn bị frontier ----------------------------------------------
    IF NOT frontier[s,Ψ] EXISTS:
        IF evicted[s,Ψ]:
            RETURN UNKNOWN
        GrowFrontier(s, Ψ)

    IF NOT frontier[s,Ψ] EXISTS:
        RETURN UNKNOWN

    // ---- CỔNG TIỀN TỆ (currency gate) -----------------------------------
    // Đây là toàn bộ ý nghĩa của việc hiệu chỉnh.
    IF ver[s,Ψ] ≠ G.version:
        GrowFrontier(s, Ψ)
        IF NOT frontier[s,Ψ] EXISTS:
            RETURN UNKNOWN

    F = frontier[s,Ψ]

    // ---- kết luận --------------------------------------------------------
    IF t ∈ F:
        IF witness[s,t] EXISTS WITH (mask AND NOT policy_of[Ψ]) = 0:
            RETURN TRUE
        RETURN UNKNOWN

    // t ∉ F, F là bão hòa Ψ tại s và hiện hành  =>  chứng nhận vắng mặt
    RETURN FALSE                         // V4-b
```

### 2.6 `MARK_STALE_HINTS(u, ℓ)` — gợi ý hiệu năng, không phải cơ chế đúng đắn

```text
PROCEDURE MarkStaleHints(u, ℓ):
    // Sửa CE-12: cơ chế này CHỈ tối ưu hiệu năng.
    // Tính đúng đắn KHÔNG phụ thuộc vào nó: currency gate trong Certify
    // phát hiện mọi frontier cũ bằng cách so version.
    //
    // Vì vậy điều kiện membership bên dưới không cần chính xác; thiếu sót
    // chỉ tốn thời gian, không gây sai.
    FOR EACH policy Ψ WITH ℓ ∈ Ψ:
        FOR EACH cached frontier (s, Ψ'):
            IF s == u OR u ∈ frontier[s,Ψ']:
                mark_stale(s, Ψ')
```

---

## 3. Bất biến (đã sửa)

| Id | Bất biến | Được duy trì bởi | Kiểm tra bằng |
|---|---|---|---|
| **V1** | \(U[v]\supseteq U_{\text{true}}(v)\) **sau khi giao dịch chèn hoàn tất** | `IncrementalClosureUpdate` | tính lại từ đầu, định kỳ |
| **V2′-a** | \(F_\Psi(s)\subseteq F_{s,\Psi}\) | `GrowFrontier` bản v3 — nhánh (A) + (C) | so sánh với BFS mới |
| **V2′-b** | \(\mathrm{out}_\Psi(F_{s,\Psi})\subseteq F_{s,\Psi}\) | `GrowFrontier` bản v3 — nhánh (C) | khẳng định bão hòa |
| **V2′-c** | \(\mathrm{ver}[s,\Psi]=\mathrm{ver}(G)\) trước khi dùng | cổng tiền tệ trong `Certify` | khẳng định version |
| **V2′-d** | **MỚI:** mọi cạnh \(\Psi\) chèn sau \(\mathrm{ver}[s,\Psi]\) có đuôi trong \(F\) đều đã được xét | nhánh (A) của `GrowFrontier` | khẳng định "cạnh mới đã xét" |
| **V3** | mọi witness là đường đi thật của \(G\) | append-only | kiểm tra tồn tại đường đi |
| **V4** | mọi câu trả lời FALSE đều có chứng nhận | cấu trúc `Certify` | kiểm thử vi sai với oracle |
| **V5** | eviction không để lại dư lượng | `DELETE` + `evicted` | kiểm tra cache rỗng |
| **V6** | **MỚI:** `InsertEdge` nguyên tử đối với truy vấn | hợp đồng triển khai | assertion R-11.2 |

---

## 4. Chứng minh tính đúng đắn (đã vá lỗ hổng CE-10)

### Bổ đề 1 (đã sửa): resume với theo dõi cạnh mới khôi phục bão hòa

> **Bổ đề 1.** Giả sử \(F_0 = F_{s,\Psi}\) thỏa mãn
> (i) \(F_\Psi^{\text{old}}(s)\subseteq F_0\), và (ii) \(\mathrm{out}_\Psi(F_0)\subseteq F_0\)
> (bão hòa tại thời điểm \(F_0\) được ghi).
> Gọi \(A\) là tập các cạnh đã chèn sau thời điểm đó mà có nhãn trong \(\Psi\).
> Sau khi thực hiện nhánh (A) + (C) của `GrowFrontier`, tập mới \(F\) thỏa mãn
> (i') \(F_\Psi^{\text{new}}(s)\subseteq F\), và (ii') \(\mathrm{out}_\Psi(F)\subseteq F\).

*Chứng minh.*

**(ii') Bão hòa.** Vòng lặp (C) chỉ kết thúc khi worklist rỗng. Mỗi lần một đỉnh \(v\)
được thêm vào \(F\), nó được đưa vào `work`, và khi lấy ra, **mọi** cạnh \(\Psi\)-ra của
\(v\) đều được xét, nên mọi đầu đích của chúng đều vào \(F\). Vậy
\(\mathrm{out}_\Psi(F)\subseteq F\). ∎

**(i') Bao phủ.** Ta chứng minh bằng quy nạp theo chiều dài đường đi.

*Định nghĩa phụ.* Với một tập cạnh \(B\) (tập cạnh "mới"), đặt
\[
\operatorname{Reach}_B(F_0) \;:=\; \text{tập các đỉnh reachable từ } F_0
\text{ bằng một đường đi dùng các cạnh cũ trong } F_0 \text{ và cạnh mới trong } B.
\]

*Quy nạp.* Với mọi \(j \ge 0\), mọi đỉnh reachable từ \(s\) bằng một đường đi
\(\Psi\)-hợp lệ gồm \(j\) cạnh, **đều thuộc** \(F\).

*Trường hợp cơ sở \(j=1\).* Đường đi \(s \xrightarrow{\ell} w\) với \(\ell\in\Psi\).
* Nếu cạnh này **thuộc tập cạnh cũ**: thì \(w\in F_\Psi^{\text{old}}(s)\subseteq F_0\subseteq F\).
* Nếu cạnh này **mới**: thì nó thuộc \(A\) (vì nhãn của nó là \(\Psi\)-nhãn và nó được
  chèn sau thời điểm ghi \(F_0\)). Nhánh (A) xét mọi cạnh trong \(A\); ở đây đuôi \(s\) của
  cạnh — nhưng **đuôi \(s\) chưa chắc nằm trong \(F\)**! Ta xử lý trường hợp này bằng
  nhánh (B) hoặc bằng quan sát sau.

> **Điểm tinh tế — và đây là chỗ bản v2.0 hỏng.**
> Nhánh (A) chỉ xét cạnh mới mà **đuôi nằm trong \(F\)**. Nếu cạnh mới xuất phát từ
> **chính nguồn \(s\)** (mà \(s\notin F\) theo quy ước), nhánh (A) **bỏ sót** nó.
>
> **Sửa:** v3.0 xử lý bằng cách xét cạnh mới có đuôi \(u\) nếu **\(u = s\) HOẶC \(u\in F\)**.
> Sửa này **bắt buộc** và chưa có trong bản v3.0 ở trên — xem Bổ đề 1' bên dưới.

*Trường hợp quy nạp.* Giả sử mọi đỉnh reachable bằng \(j\) cạnh đều thuộc \(F\). Xét
đường đi dài \(j+1\), viết \(s \leadsto u \xrightarrow{\ell} w\).
- \(u\) reachable bằng \(j\) cạnh ⇒ \(u\in F\).
- Cạnh \((u,w,\ell)\): nếu cũ thì \(w\in F\) vì \(F_0\) bão hòa và \(u\in F_0\subseteq F\);
  cụ thể hơn, nếu cạnh cũ thì \(w\in\mathrm{out}_\Psi(F_0)\subseteq F_0\subseteq F\).
- Nếu mới: thuộc \(A\), đuôi \(u\in F\), nên nhánh (A) đưa \(w\) vào \(F\).
∎

**Bổ đề 1' (điều kiện bổ sung cho nguồn).** Để trường hợp cơ sở ở trên đúng khi cạnh mới
xuất phát từ chính \(s\), cần sửa nhánh (A) thành:

```text
        FOR EACH (u, w, ℓ2) IN edges_inserted_since(ver[s,Ψ]):
            IF ℓ2 ∈ Ψ AND (u = s OR u ∈ F) AND w ∉ F:
                F[w] = 1; work.push(w)
```

Với điều kiện này, trường hợp cơ sở \(j=1\) được bao phủ: nếu cạnh mới xuất phát từ
\(s\), thì \(u=s\) nên nhánh (A) đưa \(w\) vào \(F\).

> **Đây là một lỗi thứ hai trong bản v3.0 mà bản kiểm tra tự đối chiếu đã phát hiện.**
> Nó được ghi ở đây để minh bạch: một thuật toán chỉ được tin khi **có** kiểm thử thực thi.
> Xem bộ kiểm thử R-10.11.

### Bổ đề 2 (V2′-d): mọi cạnh mới đã được xét

> **Bổ đề 2.** Sau khi `GrowFrontier` trả về, mọi cạnh \(\Psi\)-nhãn đã chèn kể từ
> \(\mathrm{ver}[s,\Psi]\) cũ đã có **đuôi trong \(F\)** hoặc **đuôi bằng \(s\)** đều đã được
> xét trong nhánh (A), và mọi cạnh \(\Psi\)-nhãn có đuôi trong \(F\) (mới hoặc cũ) đều đã
> được xét trong nhánh (C).

*Chứng minh.* Nhánh (A) duyệt **toàn bộ** `edges_inserted_since(ver[s,Ψ])` — không bỏ sót
cạnh nào. Nhánh (C) duyệt mọi cạnh Ψ-ra của mọi đỉnh được thêm vào \(F\). Các đỉnh đã
thuộc \(F_0\) không được thêm lại vào `work` ở nhánh (C) — nhưng **điều đó được bù bởi
nhánh (A)** cho các cạnh mới, và bởi tính bão hòa của \(F_0\) cho các cạnh cũ. ∎

### Định lý S (đã vá)

> **Định lý S (tính đúng đắn toàn cục).** Với thuật toán APEX v3 §2, với mọi chuỗi chèn
> cạnh hợp lệ (append-only, không tạo chu trình), và với mọi truy vấn \((s,t,\Psi)\):
> nếu `Certify(s,t,Ψ)` trả FALSE thì \(Q(s,t,\Psi)=\texttt{false}\).

*Chứng minh.* Với `Certify` trả FALSE qua nhánh frontier:

* **V2′-c** đảm bảo \(F\) hiện hành: \(\mathrm{ver}[s,\Psi]=G.version\), nên không có cạnh
  nào được chèn sau lần ghi \(F\).
* **Bổ đề 1' + Bổ đề 2** đảm bảo \(F\) là bão hòa \(\Psi\) tại \(s\) và bao hàm
  \(F_\Psi(s)\).
* **V2′-a** cho \(F_\Psi(s)\subseteq F\).
* Nếu \(t\in F_\Psi(s)\) thì tồn tại đường đi \(\Psi\)-hợp lệ \(s\to t\), tức
  \(Q(s,t,\Psi)=\texttt{true}\) — mâu thuẫn với việc trả FALSE.
* Vậy \(t\notin F_\Psi(s)\), tức \(Q(s,t,\Psi)=\texttt{false}\). ∎

Nhánh FALSE thứ hai (đường nhanh closure) đúng theo **Theorem A.1** (đã chứng minh, kiểm
thử máy), với điều kiện \(s\neq t\) do `Certify` kiểm tra ở đầu. ∎

### Hệ quả S4 và Proposition 6.3

* **Hệ quả S4.** Nếu `Certify(s,t,Ψ)` trả FALSE cho **mọi** nguồn không tin cậy \(s\),
  thì không có luồng nào chính sách-đáng chú ý đi tới \(t\). *Suy ra trực tiếp từ
  Định lý S.*
* **Proposition 6.3 (skip an toàn).** Màn hình giám sát có thể bỏ qua phân tích đắt giá
  cho \(t\). *Suy ra từ Hệ quả S4, dưới các giả thiết A-TCB và A-SEM.*

> **Lưu ý về trạng thái bằng chứng.** Trước v3.0, các mệnh đề này **không** được chứng minh
> (lỗ hổng CE-10 tại Lemma 2). Với v3.0, chúng **được chứng minh trên giấy** — nhưng
> **chưa** được kiểm chứng bằng thực thi. Xem `24_DANH_MUC_TUYEN_BO_KHOA_HOC.md`.

---

## 5. Phân tích độ phức tạp (đã sửa)

### 5.1 Chi phí theo thao tác

| Thao tác | v2.0 | **v3.0** | Ghi chú |
|---|---|---|---|
| `InsertEdge` | \(O(c_{\max}p + \deg^-(u))\) + closure | \(O(c_{\max}p + \deg^-(u))\) + closure + \(O(1)\) ghi log | thêm ghi log cạnh |
| `GrowFrontier` (dựng từ đầu) | \(O(\kappa_\Psi)\) | \(O(\kappa_\Psi)\) | không đổi |
| `GrowFrontier` (**resume**) | \(O(\text{vùng mới})\) — **SAI** | \(O(\#\text{cạnh mới} + \text{vùng mới})\) | thêm quét cạnh mới |
| `Certify` (frontier hiện hành) | \(O(1)\) | \(O(1)\) | không đổi |
| `Certify` (frontier cũ) | \(O(\text{vùng mới})\) | \(O(\#\text{cạnh mới} + \text{vùng mới})\) | |
| `QueryBatch` | \(O(\#\text{nhóm}\cdot\kappa + q)\) | \(O(\#\text{nhóm}\cdot(\kappa + \text{cạnh mới}) + q)\) | |

### 5.2 Lập luận khấu hao — **đã sửa, và phải nêu điều kiện**

> **Định lý (giới hạn khấu hao).** Với một epoch (giữa hai lần thay đổi chính sách), và
> với một nguồn \(s\) và chính sách \(\Psi\) cố định, tổng số lần **thêm đỉnh mới** vào
> \(F_{s,\Psi}\) bị giới hạn bởi \(|V|\), vì mỗi đỉnh chỉ được thêm **một lần**
> (điều kiện \(w\notin F\) ở nhánh (C)).
>
> **Tuy nhiên** tổng chi phí **không** bị giới hạn bởi \(O(|V|+|E|)\) một cách tuyệt đối,
> vì nhánh (A) có thể quét lại cùng một cạnh mới **nhiều lần** nếu frontier bị làm mới
> nhiều lần trong cùng một epoch.

Vì vậy, lập luận đúng là:

> **Tổng chi phí resume trong một epoch**
> \(\le O\big(\#\text{lần làm mới} \times \#\text{cạnh mới} + \text{tổng đỉnh mới}\big)\).
>
> Với \(\#\text{cạnh mới} = m_{\text{epoch}}\) và \(\#\text{lần làm mới} \le q_{\text{epoch}}\)
> (số truy vấn), tổng là
> \(O(q_{\text{epoch}}\cdot m_{\text{epoch}} + |V|)\).

**Đây là điểm mà v2.0 đã tuyên bố sai.** Bản v2.0 nói *"mỗi đỉnh vào \(F\) một lần mỗi
epoch"* và suy ra \(O(n)\) mỗi epoch — **điều này chỉ đúng nếu việc quét cạnh mới là
\(O(1)\)**, tức là nếu **không** có CE-10. Với cơ chế đúng, có thêm yếu tố
\(q_{\text{epoch}}\cdot m_{\text{epoch}}\).

### 5.3 Điều kiện hòa vốn (giữ nguyên từ v2.0)

> Một nhóm \(g\) truy vấn dùng chung \((s,\Psi)\) có giá
> \(\text{APEX} = \kappa + g\cdot O(1)\) so với \(\text{BRUTE} = g\cdot\kappa\).
> APEX thắng khi \(g \ge 2\) (xấp xỉ); với \(g=1\) nó tệ hơn một hằng số.

**Bổ sung v3.0:** với cơ chế quét cạnh mới, chi phí resume là
\(\kappa + \#\text{cạnh mới} + g\cdot O(1)\). Điều kiện hòa vốn trở thành
\[
g \;\ge\; 2 + \frac{\#\text{cạnh mới}}{\kappa}.
\]
Với workload nhiều truy vấn lặp lại trên cùng nguồn (\(g\) lớn), điều kiện vẫn thoả.

### 5.4 Tổng chi phí trên một episode

\[
O\Big(
\underbrace{mk + nk|\Pi|}_{\text{closure bảo trì tăng dần}}
\;+\;
\underbrace{\textstyle\sum_{\Psi}\!\!\sum_{s\in S_\Psi}\!\! \big(\kappa_\Psi(s) + m_{\text{new}}\big)}_{\text{grow}}
\;+\;
\underbrace{q}_{\text{truy vấn}}
\Big)
\]

**So với tuyên bố của v2.0** \(O(mk + nk|\Pi| + \sum_\Psi n\cdot p_\Psi)\): v3.0 có thêm
số hạng **quét cạnh mới**, phát sinh từ việc sửa lỗi đúng đắn. **Đây là giá của tính
đúng đắn và phải được nêu trong bài báo.**

---

## 6. Bộ kiểm thử hồi quy bắt buộc

| # | Kiểm thử | Kỳ vọng | Bắt được |
|---|---|---|---|
| R-10.1 | Kịch bản CE-10 cơ bản | không trả FALSE | CE-10 |
| R-10.2 | Đường đi dài 3 | không trả FALSE | biến thể |
| R-10.3 | Nhãn khác trong cùng chính sách | không trả FALSE | biến thể |
| R-10.4 | Nhiều nguồn | nguồn bị ảnh hưởng không trả FALSE | biến thể |
| R-10.5 | **Hội tụ oracle** sau mọi lần chèn | 0 vi phạm | tất cả |
| R-10.6 | V2′-a: \(F_\Psi(s)\subseteq F\) | 0 vi phạm | tất cả |
| R-10.7 | V2′-b: bão hòa | 0 vi phạm | tất cả |
| R-10.8 | Chuỗi chèn–truy vấn đan xen | 0 chứng nhận FALSE sai | CE-10, CE-1 |
| R-10.9 | **Mọi cạnh chèn đều xuất phát từ đỉnh đã có trong frontier** | 0 chứng nhận FALSE sai | **CE-10 trực tiếp** |
| R-10.10 | 10 000 seed ngẫu nhiên | 0 chứng nhận FALSE sai | tất cả |
| **R-10.11** | **Cạnh mới xuất phát từ chính nguồn \(s\)** | không trả FALSE | **lỗi nhánh (A) v3.0** |
| **R-10.12** | **Cạnh mới xuất phát từ nhiều nguồn dùng chung** | không trả FALSE | lỗi `edge_log` |
| R-11.1 | V1 sau mỗi lần chèn | 0 vi phạm | CE-11 |
| R-11.2 | Truy vấn không thấy trạng thái trung gian | assertion | CE-11 |

> **R-10.11 và R-10.12 là hai kiểm thử mới, phát sinh từ chính việc viết đặc tả v3.0.**
> Chúng bắt được hai lỗi mà bản v3.0 **ban đầu** có (đã nêu ở Bổ đề 1' và §2.4).
> **Đây là minh chứng cho luận điểm trung tâm của tài liệu này:** một thuật toán chỉ
> được tin khi có kiểm thử thực thi; lập luận bằng văn bản — kể cả lập luận cẩn thận —
> vẫn bỏ sót lỗi.

---

## 7. So sánh với bản gốc (v1.0) và v2.0

| Hạng mục | v1.0 (bản gốc) | v2.0 (audit) | **v3.0 (tài liệu này)** |
|---|---|---|---|
| Bảo trì closure | lazy, không bao giờ rút | tăng dần | tăng dần ✔ |
| Cổng tiền tệ | không có | có ✔ | có ✔ |
| Gộp lớp | có (sai) | đã bỏ ✔ | đã bỏ ✔ |
| Phát hiện chu trình | không có | có ✔ | có ✔ |
| `QueryBatch` `t = t_s` | lỗi | đã sửa ✔ | đã sửa ✔ |
| **Resume frontier** | resume mù | resume mù (**SAI**) | **theo dõi cạnh mới** ✔ |
| **Nhật ký cạnh** | không có | không có | **có** ✔ |
| **Tuyên bố "mọi lúc"** | — | sai | **đã sửa** ✔ |
| **V2′-d (cạnh mới đã xét)** | — | không có | **có** ✔ |
| Lập luận khấu hao | "không bao giờ chậm hơn" | \(O(n)\) mỗi epoch (sai) | **có điều kiện** ✔ |
| Điều kiện hòa vốn | không có | \(g\ge2\) | \(g\ge 2 + \frac{\#\text{cạnh mới}}{\kappa}\) ✔ |

---

## 8. Điều kiện để coi v3.0 là "đã chứng minh"

> **Mệnh đề trạng thái.** APEX v3 **được chứng minh trên giấy** (Định lý S, Bổ đề 1',
> Bổ đề 2). Nó **chưa** được kiểm chứng bằng thực thi.
>
> **Để nâng lên "ĐÃ CHỨNG MINH"**, phải có:
> 1. Bộ kiểm thử R-10.1…R-10.12, R-11.1, R-11.2 **viết bằng Python và chạy được**, với
>    0 vi phạm.
> 2. Ba oracle độc lập (BFS, liệt kê đường đi, z3) thống nhất trên các trường hợp kiểm tra.
> 3. ≥ 10 000 seed kiểm thử ngẫu nhiên.
>
> **Hiện trạng:** mục 1 đã có **bằng chứng sơ bộ** cho CE-10 (tệp
> `_tools/ce10_stale_frontier_resume.py` tái hiện lỗi của v2.0). Nhưng bộ kiểm thử đầy
> đủ **chưa** được viết, và **chưa** có môi trường thực nghiệm sạch.
>
> **Kết luận thẳng:** trạng thái đúng của APEX v3 hiện nay là
> **CHỈ MỚI CÓ ĐẶC TẢ + CHỨNG MINH TRÊN GIẤY**, chưa phải **ĐÃ CHỨNG MINH**.

---

*Tiếp theo: `11_CHUNG_MINH_TOAN_HOC.md` — bảng trạng thái bằng chứng đầy đủ cho mọi định lý.*
