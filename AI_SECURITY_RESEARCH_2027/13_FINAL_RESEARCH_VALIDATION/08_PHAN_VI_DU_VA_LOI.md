# 08 — Phản ví dụ và lỗi thuật toán

**Ngày:** 2026-12-04 · **Trạng thái:** Kiểm tra độc lập lần 2, xác nhận bằng máy
**Phạm vi:** Mọi lỗi đã biết (F-01…F-14, CE-1…CE-9) **cộng** một lỗi mới: **CE-10**.

> **Nguyên tắc trình bày.** Mỗi phản ví dụ ở đây đều có:
> (i) cấu hình cụ thể, (ii) bảng sự thật so với thuật toán, (iii) **mã máy kiểm tra được**,
> (iv) chứng minh vì sao lỗi xảy ra, (v) phương án sửa.
>
> **Phân biệt bắt buộc:** *đặc tả sai* (pseudocode sai) ≠ *chứng minh sai* (lập luận sai).
> Khi phát hiện lỗi, phải xác định chính xác tầng nào sai.

---

## 0. Bảng tổng hợp

| Mã | Mô tả | Tầng lỗi | Mức độ | Trạng thái |
|---|---|---|---|---|
| CE-1 | Frontier cũ được dùng sau khi chèn cạnh | Đặc tả | CRITICAL | Đã sửa (v2.0) |
| CE-2 | Gộp lớp (class merging) thiếu điều kiện bao hàm | Đặc tả | CRITICAL | Đã sửa (loại bỏ) |
| CE-3 | Closure cũ được dùng bởi đường nhanh | Đặc tả | HIGH | Đã sửa (bảo trì tăng dần) |
| CE-4 | Quy tắc gieo lớp chưa được định nghĩa | Đặc tả | HIGH | Đã sửa (loại bỏ) |
| CE-5 | `QueryBatch` dùng biến chưa định nghĩa | Đặc tả | MEDIUM | Đã sửa |
| CE-6 | `AdvancePolicy` xóa sai frontier | Đặc tả | LOW | Đã sửa |
| CE-7 | "Không bao giờ chậm hơn brute force" sai | Tuyên bố | HIGH | Đã sửa (điều kiện hòa vốn) |
| CE-8 | Worklist `dirty` chỉ ghi không đọc | Đặc tả | HIGH | Đã sửa (thay bằng version gate) |
| CE-9 | Không phát hiện chu trình khi chèn | Đặc tả | MEDIUM | Đã sửa (kiểm tra chu trình) |
| **CE-10** | **Frontier cũ không quét lại cạnh mới** | **Đặc tả + lỗ hổng chứng minh** | **CRITICAL** | **CHƯA SỬA** |
| **CE-11** | **V1 (closure bao phủ) chỉ đúng sau khi giao dịch kết thúc** | **Tuyên bố** | **MEDIUM** | **Chưa đánh giá đủ** |
| **CE-12** | **`InsertEdge` đánh dấu stale dựa trên frontier đã stale** | **Đặc tả** | **MEDIUM** | **Mới phát hiện** |

---

## 1. CE-10 — Frontier cũ không quét lại cạnh mới (CRITICAL)

### 1.1 Cấu hình phản ví dụ

Theo đề xuất của người nghiên cứu:

| Bước | Hành động | Đồ thị | Chính sách |
|---|---|---|---|
| 1 | Chèn cạnh `s --a--> x` | `s → x` | \(\Psi=\{a\}\) |
| 2 | `GrowFrontier(s, Ψ)` (lần đầu, dựng từ đầu) | frontier \(F=\{x\}\) | |
| 3 | Chèn cạnh `x --a--> t` | `s → x → t` | |
| 4 | `GrowFrontier(s, Ψ)` (**resume** từ \(F=\{x\}\)) | frontier \(F=\{x\}\) | |

Truy vấn: `Certify(s, t, Ψ)`.

### 1.2 Bảng sự thật so với thuật toán

| Đối tượng | Giá trị | Đúng? |
|---|---|---|
| Sự thật \(Q(s,t,\Psi)\) (oracle BFS) | **TRUE** — đường đi `s → x → t`, nhãn \(\{a\}\subseteq\Psi\) | — |
| Frontier sau khi resume | \(\{x\}\) — **không chứa \(t\)** | ❌ thiếu |
| Thuật toán kết luận (`t ∉ F` ⇒ FALSE) | **FALSE** | ❌ **SAI** |
| Kết quả mong muốn (an toàn) | UNKNOWN (rồi fallback duyệt) | — |

**Đây là vi phạm tính đúng đắn (Soundness – "không có âm tính giả") theo hướng nguy hiểm:**
thuật toán **khẳng định không có luồng** trong khi luồng **có thật**. Hậu quả trong bối cảnh
AI-agent: monitor **bỏ qua** phân tích mà lẽ ra phải chạy — tức là bỏ qua một vi phạm
bảo mật.

### 1.3 Vì sao lỗi xảy ra — truy vết chính xác mã giả

Đặc tả `05_CORRECTED_APEX_ALGORITHM.md` §3.3:

```text
PROCEDURE GrowFrontier(s, Ψ):
    IF frontier[s,Ψ] EXISTS:
        F = frontier[s,Ψ]
        work = []            <-- (1) worklist RỖNG khi resume
    ELSE:
        F = ∅
        work = []

    FOR EACH (w, ℓ') IN adj[s]:
        IF ℓ' ∈ Ψ AND w ∉ F:        <-- (2) w = x ĐÃ có trong F ⇒ KHÔNG vào work
            F[w] = 1; work.push(w)

    WHILE work ≠ []:                <-- (3) work rỗng ⇒ vòng lặp KHÔNG chạy
        v = work.pop()
        FOR EACH (w, ℓ') IN adj[v]:
            IF ℓ' ∈ Ψ AND w ∉ F:
                F[w] = 1; work.push(w)
```

Bước (1): khi resume, `work` khởi tạo rỗng.
Bước (2): vòng seed chỉ thêm vào `work` các đỉnh **chưa có** trong \(F\). Vì `x ∈ F`,
`x` **không** được thêm vào `work`.
Bước (3): `work` rỗng ⇒ vòng lặp bão hòa **không chạy lần nào** ⇒ cạnh `x --a--> t`
**không bao giờ được đọc**.

**Kết luận:** cơ chế "resume" **loại bỏ chính xác** phần việc phát hiện cạnh mới. Điều này
đảo ngược mục đích của việc resume.

### 1.4 Bằng chứng máy

Tệp: `_tools/ce10_stale_frontier_resume.py` (tự viết lại độc lập, chỉ dùng thư viện chuẩn).

```
Kịch bản phản ví dụ:
  Trước : s --a--> x
  Sau   : s --a--> x --a--> t
  Frontier trước khi chèn cạnh thứ hai : ['x']
  Frontier sau khi resume               : ['x']
  't' có trong frontier sau không?      : False
  Sự thật (oracle BFS): t reachable = True
  Thuật toán trả lời FALSE?            : True
  ==> KẾT LUẬN: PHẢN VÍ DỤ HỢP LỆ. Thuật toán CHỨNG NHẬN FALSE SAI.
```

### 1.5 Các biến thể — xác nhận đây là lỗi hệ thống, không phải sự cố của một ví dụ

| Biến thể | Sự thật | Thuật toán nói FALSE? | Kết luận |
|---|---|---|---|
| (a) đường đi dài 3 (`s→x→y→t`) | TRUE | **TRUE** | Lỗi lan theo độ dài đường đi |
| (b) nhãn khác trong cùng chính sách (`x --b--> t`, \(\Psi=\{a,b\}\)) | TRUE | **TRUE** | Không phụ thuộc nhãn cụ thể |
| (c) nhiều nguồn | `s1`: TRUE; `s2`: FALSE | `s1`: **TRUE**; `s2`: TRUE | Chỉ nguồn bị ảnh hưởng bị sai — lỗi **cục bộ theo nguồn** |
| (d) **đối chứng: dựng lại từ đầu, KHÔNG resume** | TRUE | **FALSE** (đúng) | **Phân định đúng thủ phạm** |

> **Biến thể (d) là mấu chốt.** Cùng một đồ thị, cùng một chính sách, cùng một oracle — nếu
> `GrowFrontier` dựng lại từ đầu thì **đúng**; chỉ khi **resume** thì **sai**. Điều này
> cô lập chính xác cơ chế gây lỗi và loại trừ mọi giải thích khác (sai oracle, sai định
> nghĩa, sai mô hình nhãn).

### 1.6 Lỗ hổng giữa chứng minh và đặc tả — điểm nghiêm trọng nhất

`04_FORMAL_SOUNDNESS_PROOF.md`, Lemma 2, khoảng dòng 325:

> *"The worklist re-scans the **newly affected region** and adds everything reachable."*

**Mã giả KHÔNG có cơ chế này.** Không có `newly affected region`, không có danh sách cạnh
mới, không có bất kỳ thứ gì quét lại các đỉnh đã có trong frontier.

Đây là một **lỗ hổng cấu trúc**, không phải lỗi sơ cấp:

* Chứng minh Lemma 2 dựa trên một cơ chế **không tồn tại trong đặc tả**.
* Vì vậy **V2′-a (coverage)** — bất biến "frontier chứa toàn bộ tập Ψ-reachable thật" — **không
  được chứng minh**. Và chính V2′-a là tiền đề của **V4-b**, là tiền đề của `Certify` trả
  FALSE, là tiền đề của **Theorem S** (tính đúng đắn toàn cục), là tiền đề của
  **Corollary S4**, và là tiền đề của **Proposition 6.3** (ứng dụng bảo mật).

> **Hệ quả nghiêm trọng:** Bằng chứng cho tính đúng đắn của toàn bộ thuật toán **đang bị
> một lỗ hổng không được vá**. Đây không phải "thiếu kiểm thử" — đây là **một mệnh đề
> được tuyên bố là ĐÃ CHỨNG MINH nhưng thực ra chưa được chứng minh**.

### 1.7 Phương pháp sửa

#### Sửa tối thiểu — "tái lập bão hòa" (re-establish saturation)

Giữ nguyên cấu trúc resume nhưng **ép bão hòa lại toàn bộ frontier** khi phát hiện stale:

```text
PROCEDURE GrowFrontier(s, Ψ):
    IF frontier[s,Ψ] EXISTS:
        F = frontier[s,Ψ]
        work = ALL VERTICES IN F          // <-- SỬA: nạp lại toàn bộ F
    ELSE:
        F = ∅
        work = []

    FOR EACH (w, ℓ') IN adj[s]:
        IF ℓ' ∈ Ψ AND w ∉ F:
            F[w] = 1; work.push(w)

    WHILE work ≠ []:
        v = work.pop()
        FOR EACH (w, ℓ') IN adj[v]:
            IF ℓ' ∈ Ψ AND w ∉ F:
                F[w] = 1; work.push(w)
    ...
```

* **Đúng.** Bão hòa được tái lập trên toàn bộ \(F\), nên mọi cạnh Ψ-ra của mọi đỉnh trong
  \(F\) đều được đọc — bao gồm cạnh mới.
* **Hậu quả.** Mất **toàn bộ** lợi ích khấu hao của resume: mỗi lần chèn cạnh đều quét
  lại \(|F|\) đỉnh. Chi phí trở thành \(O(|F|)\) mỗi lần thay vì \(O(\text{vùng mới})\).
  Lập luận "mỗi đỉnh vào \(F\) **một lần** mỗi epoch" trong §8 **mất hiệu lực**.
* **Đánh giá:** sửa được an toàn nhưng **phá hỏng hiệu năng** — không chấp nhận được như
  bản cuối.

#### Sửa hiệu quả — theo dõi cạnh mới ("dirty frontier" có kiểm soát)

Giữ lợi ích resume, nhưng theo dõi chính xác những cạnh đã chèn mà có thể mở rộng frontier:

```text
GLOBAL
  new_edges      // danh sách cạnh đã chèn kể từ lần GrowFrontier cuối cùng
  ver[s,Ψ]      // version mà frontier được làm mới

PROCEDURE InsertEdge(u, v, ℓ):
    ...
    adj[u].append((v, ℓ)); rev[v].append((u, ℓ))
    G.version += 1
    new_edges.append((u, v, ℓ))        // <-- ghi nhận

PROCEDURE GrowFrontier(s, Ψ):
    IF frontier[s,Ψ] EXISTS:
        F = frontier[s,Ψ]
        work = []
        // Quét LẠI chỉ những cạnh mới có thể mở rộng F
        FOR EACH (u, v, ℓ) IN new_edges:
            IF ℓ ∈ Ψ AND (u ∈ F):      // đuôi cạnh nằm trong F => có thể mở rộng
                IF v ∉ F:
                    F[v] = 1; work.push(v)
        new_edges.clear()                // đã xử lý (chỉ dùng khi frontier hiện hành)
    ELSE:
        F = ∅; work = []
        FOR EACH (w, ℓ') IN adj[s]:
            IF ℓ' ∈ Ψ AND w ∉ F:
                F[w] = 1; work.push(w)

    WHILE work ≠ []:
        v = work.pop()
        FOR EACH (w, ℓ') IN adj[v]:
            IF ℓ' ∈ Ψ AND w ∉ F:
                F[w] = 1; work.push(w)
    ...
```

* **Đúng.** Mọi cạnh mới có đuôi \(u\in F\) đều được xét, nên frontier được bão hòa lại
  đúng.
* **Cần cẩn thận:** `new_edges` là **toàn cục**, không theo nguồn. Nếu nhiều nguồn cùng
  dùng, phải **không** `clear()` cho tới khi *mọi* frontier đã được làm mới — nếu không,
  nguồn thứ hai sẽ bỏ sót cạnh mới. Cách an toàn: giữ `new_edges` theo **version** và để
  mỗi nguồn tự quét lại từ version của nó:

```text
        // an toàn: mỗi nguồn duyệt lại các cạnh đã chèn kể từ version cuối cùng của nó
        FOR EACH (u, v, ℓ) IN edges_inserted_since(ver[s,Ψ]):
            IF ℓ ∈ Ψ AND u ∈ F AND v ∉ F:
                F[v] = 1; work.push(v)
```

  Dùng `edges_inserted_since(v)` trả về các cạnh có version > `v`. Đây là cách **đúng**
  và vẫn giữ được tính chất "chỉ quét vùng mới".
* **Hậu quả:** chi phí \(O(\#\text{cạnh mới} + \text{vùng mới})\), giữ được lập luận khấu
  hao "mỗi đỉnh vào \(F\) một lần mỗi epoch" **với điều kiện bổ sung**: tổng số cạnh được
  quét lại bị giới hạn bởi số lần chèn × số nguồn đang cache.

#### Sửa tốt nhất — dùng "cạnh đã ghi" (dirty-edge) theo tập đỉnh

Thay vì lưu danh sách cạnh, lưu **tập đỉnh đuôi** của các cạnh mới:

```text
GLOBAL
  dirty_tails   // tập các đỉnh v có cạnh Ψ-mới xuất phát (theo version)

PROCEDURE GrowFrontier(s, Ψ):
    ...
    FOR EACH u IN dirty_tails_since(ver[s,Ψ]):
        IF u ∈ F:
            FOR EACH (w, ℓ') IN adj[u] WHERE ℓ' ∈ Ψ AND w ∉ F:
                F[w] = 1; work.push(w)
```

* Chi phí \(O(\#\text{đỉnh đuôi mới} \cdot \deg^+)\), nhỏ hơn nếu nhiều cạnh mới có cùng đuôi.
* Vẫn cần giải quyết vấn đề **nhiều nguồn** như trên.

#### Đánh giá tổng hợp

| Phương án | Đúng? | Giữ được khấu hao? | Độ phức tạp | Khuyến nghị |
|---|---|---|---|---|
| Sửa tối thiểu (nạp lại toàn bộ \(F\)) | ✔ | ✘ **mất** | \(O(\text{vùng mới} + \kappa)\) | Chỉ dùng để **vá khẩn cấp** và làm mốc đối chiếu |
| Theo dõi cạnh mới (theo version) | ✔ | ✔ | \(O(\#\text{cạnh mới})\) | **Ứng viên chính** |
| Theo dõi đuôi cạnh (dirty tails) | ✔ | ✔ | \(O(\#\text{đuôi mới}\cdot\deg^+)\) | Tốt nhất nếu triển khai được |
| Bỏ resume, dựng lại từ đầu | ✔ | ✘ **mất** | \(O(\kappa)\) mỗi lần | Chỉ để **đối chứng** (biến thể (d)) |

### 1.8 Kiểm thử hồi quy bắt buộc

Bộ kiểm thử hồi quy phải chứa (tối thiểu):

| # | Kiểm thử | Kỳ vọng |
|---|---|---|
| R-10.1 | Kịch bản CE-10 cơ bản | `Certify(s,t,Ψ)` **không** trả FALSE |
| R-10.2 | Biến thể (a): đường đi dài 3 | không trả FALSE |
| R-10.3 | Biến thể (b): nhãn khác trong cùng chính sách | không trả FALSE |
| R-10.4 | Biến thể (c): nhiều nguồn | nguồn bị ảnh hưởng không trả FALSE; nguồn khác không đổi |
| R-10.5 | **Hội tụ oracle**: sau **mọi** lần chèn, `Certify` khớp oracle | 0 vi phạm |
| R-10.6 | **Bất biến V2′-a**: \(F_\Psi(s)\subseteq F_{s,\Psi}\) sau mỗi lần grow | 0 vi phạm |
| R-10.7 | **Bất biến V2′-b**: \(\mathrm{out}_\Psi(F)\subseteq F\) | 0 vi phạm |
| R-10.8 | Chuỗi chèn **interleaved**: chèn – truy vấn – chèn – truy vấn (đan xen) | 0 chứng nhận FALSE sai |
| R-10.9 | Chuỗi chèn chỉ gồm cạnh **ra khỏi đỉnh đã có trong frontier** (kẻ thù) | 0 chứng nhận FALSE sai |
| R-10.10 | Chuỗi chèn hỗn loạn ngẫu nhiên, 10 000 seed | 0 chứng nhận FALSE sai |

> **R-10.9 và R-10.10 là những kiểm thử quan trọng nhất.** R-10.9 nhắm thẳng vào cơ chế
> gây lỗi: mọi cạnh chèn đều xuất phát từ một đỉnh **đã nằm trong frontier**, đây đúng là
> loại chèn mà CE-10 bỏ sót. R-10.10 là kiểm thử thuộc tính chung, và sẽ bắt được cả
> những biến thể chưa nghĩ ra.

### 1.9 Ảnh hưởng tới các tuyên bố đã có

| Tuyên bố | Trạng thái trước | Trạng thái sau |
|---|---|---|
| **Theorem S** (tính đúng đắn toàn cục) | ĐÃ CHỨNG MINH | **CHƯA CHỨNG MINH** — lỗ hổng ở Lemma 2 |
| **Lemma 2** (V2′) | PROVED | **CHƯA CHỨNG MINH** — chứng minh dựa trên cơ chế không tồn tại |
| **Corollary S4** | PROVED | **CHƯA CHỨNG MINH** (phụ thuộc Lemma 2) |
| **Proposition 6.3** (skip an toàn) | PROVED | **CHƯA CHỨNG MINH** (phụ thuộc Corollary S4) |
| **V2′-a, V2′-b** | PROVED | **CHƯA CHỨNG MINH** |
| **§8 của đặc tả** ("mỗi đỉnh vào \(F\) một lần mỗi epoch") | ĐÃ CHỨNG MINH | **SAI** — resume hiện tại không hề thêm đỉnh nào |
| **Mức CRITICAL của CE-1** | ĐÃ SỬA | Vẫn CRITICAL, nhưng **chưa được sửa thật** |

---

## 2. CE-11 — V1 chỉ đúng *sau khi* giao dịch cập nhật kết thúc (MEDIUM)

### 2.1 Vấn đề

`IncrementalClosureUpdate` (§3.2) được gọi **bên trong** `InsertEdge`, và nó chỉ duy trì
\(U[x]\supseteq U_{\text{true}}(x)\) **tại thời điểm kết thúc**. Trong lúc nó đang chạy:

* \(U[u]\) có thể **chưa** chứa nhãn \(\ell\) của cạnh mới;
* nhưng `adj[u]` **đã** chứa cạnh mới (vì `InsertEdge` đã chèn vào `adj` **trước** khi gọi
  `IncrementalClosureUpdate`).

### 2.2 Hậu quả — có thật hay chỉ là vấn đề trình bày?

Nếu có một truy vấn **đọc** \(U[s]\) *giữa chừng* quá trình cập nhật, nó có thể thấy
\(U[s]\) chưa bao phủ → chứng nhận FALSE sai.

**Tuy nhiên:** theo mô hình thực thi của đặc tả, `InsertEdge` là **thao tác nguyên tử**
(§6 `MonitorStep` chèn xong rồi mới truy vấn). Vậy nên **giữa hai lần truy vấn, \(U\) luôn
đúng**.

> **Phán quyết:** Đây là **vấn đề về tính đúng đắn của tuyên bố**, không phải lỗi hành vi.
> Bản sửa: sửa lời tuyên bố trong `05_CORRECTED_APEX_ALGORITHM.md` §3.2 từ
> *"The superset property holds at every instant during the propagation"* thành
> *"The superset property holds **after the insertion transaction completes**; it is not
> guaranteed **during** the propagation. This is sound because no query may observe an
> intermediate state (the update is atomic with respect to queries)."*
>
> Đồng thời bổ sung một **hợp đồng (contract) rõ ràng**: `InsertEdge` phải là nguyên tử
> đối với truy vấn, và phải được kiểm thử bằng một assertion.

### 2.3 Kiểm thử bắt buộc

| # | Kiểm thử | Kỳ vọng |
|---|---|---|
| R-11.1 | Sau **mọi** lần `InsertEdge` hoàn tất: \(U[v]\supseteq U_{\text{true}}(v)\) (tính lại từ đầu) | 0 vi phạm |
| R-11.2 | Truy vấn **không** được thấy trạng thái trung gian | assertion bật |

---

## 3. CE-12 — `InsertEdge` đánh dấu stale dựa trên frontier đã stale (MEDIUM, mới)

### 3.1 Vấn đề

Trong §3.1:

```text
    FOR EACH policy Ψ WITH ℓ ∈ Ψ:
        FOR EACH cached frontier (s, Ψ'):
            IF s == u OR u ∈ frontier[s,Ψ']:
                mark_stale(s, Ψ')
```

Điều kiện `u ∈ frontier[s,Ψ']` kiểm tra membership trong **frontier đã có thể đã cũ**. Nếu
frontier đã cũ và **thiếu** \(u\), thì cạnh mới không được đánh dấu stale.

### 3.2 Phân tích: có gây ra chứng nhận FALSE sai không?

**Trực tiếp: không.** Vì `Certify` có **currency gate** (§3.4): trước khi dùng \(F\), nó kiểm
tra `ver[s,Ψ] ≠ G.version` và gọi lại `GrowFrontier`. Vì `G.version` tăng ở **mọi** lần
chèn cạnh, bất kỳ frontier nào cũ đều bị phát hiện là cũ **bất kể** có được đánh dấu
stale hay không.

**Về mặt hiệu năng: có.** Đánh dấu stale quá ít ⇒ nhiều frontier bị coi là "current" một
lúc lâu ⇒ cơ hội gộp nhóm (grouping) bị bỏ lỡ. Đây là lỗi **hiệu năng**, không phải lỗi
**đúng đắn**.

### 3.3 Đề xuất

Ghi rõ trong đặc tả rằng cơ chế đánh dấu stale là **tối ưu hiệu năng**, **không** mang
tính đúng đắn; tính đúng đắn đến từ **currency gate**. Và thay điều kiện membership bằng
truy vấn **đảo ngược** (inverted index) để tránh phụ thuộc vào trạng thái cũ.

---

## 4. Bảng kiểm tra các lỗi đã biết — xác minh lại lần 2

Tôi đã đọc lại toàn bộ `INDEPENDENT_RESEARCH_AUDIT/` và tự kiểm tra từng lỗi. Kết quả:

| Mã | Đặc tả đã sửa có thực sự sửa? | Ghi chú |
|---|---|---|
| F-01 / CE-1 | **Chưa sửa trọn vẹn** | Currency gate đã có, nhưng resume hỏng ⇒ xem CE-10 |
| F-02 / CE-2 | ✔ Đã sửa | Class merging bị loại bỏ hoàn toàn; giải thích không còn lỗ hổng bao hàm |
| F-03 / CE-3 | ✔ Đã sửa | `IncrementalClosureUpdate` làm closure superset; xem CE-11 về tuyên bố |
| F-04 / CE-4 | ✔ Đã sửa | Quy tắc gieo lớp bị loại bỏ cùng class merging |
| F-05 / CE-7 | ✔ Đã sửa | Điều kiện hòa vốn \(g\ge 2\) thay cho "never costs more" |
| F-06 | ✔ Đã sửa một phần | Worklist nay duy trì bão hòa — **nhưng** xem CE-10: resume làm hỏng điều này |
| F-07 | ✔ Đã sửa | `rev[]` thay cho truy vấn truy vết; vẫn còn vấn đề hiệu năng ở §3.2 của audit |
| F-08 / CE-5 | ✔ Đã sửa | `t = t_s` → `t = s` |
| CE-6 | ✔ Đã sửa | Xóa frontier của **các chính sách thay đổi**, không phải `Ψ_new` |
| CE-8 | ✔ Đã sửa | `dirty` không còn là cơ chế đúng đắn; version gate thay thế |
| CE-9 | ✔ Đã sửa | Kiểm tra chu trình khi chèn; từ chối chèn nếu tạo chu trình |
| **F-09** (bibliography) | ⚠ **Một phần** | Ba tiêu đề bịa đặt đã được **ghi nhận** trong audit; `REFERENCES.bib` **chưa sửa** |

---

## 5. Kết luận

> **Phát hiện quan trọng nhất của lần kiểm tra độc lập này:**
>
> **Bản "đã hiệu chỉnh" của APEX vẫn chưa đúng.** Một lỗi CRITICAL (CE-10) tồn tại trong
> chính cơ chế trung tâm mà audit tuyên bố đã sửa, và lỗi này **làm hỏng bằng chứng cho
> tính đúng đắn** chứ không chỉ hỏng hành vi.
>
> **Điều này không phủ nhận công trí của audit.** Audit phát hiện đúng ba lỗi nghiêm trọng
> và đặt nền tảng đúng (Principle O, version gate, bỏ class merging, điều kiện hòa vốn).
> Nhưng nó **không kiểm thử được mã giả của chính nó**, vì vậy nó tin vào một mệnh đề về
> cơ chế (*"the worklist re-scans the newly affected region"*) mà mã giả không có.
>
> **Bài học phương pháp luận:** *một tài liệu kiểm toán không có mã chạy được thì chỉ là
> một bài luận văn.* Bước 4 của thứ tự triển khai (`05_CORRECTED_APEX_ALGORITHM.md` §11) —
> "the interleaved dynamic fuzz harness" — là thứ **bắt được** lỗi này, và nó **phải** được
> viết **trước** mọi công việc hiệu năng.

---

*Tệp kiểm chứng: `_tools/ce10_stale_frontier_resume.py` (tự chứa, chỉ dùng thư viện chuẩn,
không import mã nghiên cứu nào khác).*
