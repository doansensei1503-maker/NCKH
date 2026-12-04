# 03 — Báo cáo trùng lặp nghiên cứu khoa học

**Ngày:** 2026-12-04 · **Mức độ:** Kiểm tra độc lập lần 2
**Công cụ:** `_tools/lit_search.py` (36 truy vấn × 3 nguồn) → `_tools/lit_search_results.json`
(1 945 công trình) → `_tools/select_related.py` → `_tools/verify_overlap_metadata.py`

> **Phát biểu trung thực về phạm vi khảo sát.** Tìm kiếm tự động chỉ bao phủ **OpenAlex**,
> **Crossref**, **arXiv**. **DBLP** bị chặn bởi Anubis bot-protection; **Semantic Scholar** trả
> HTTP 429; **Google Scholar**, **IEEE Xplore**, **SpringerLink**, **ScienceDirect**, **USENIX**,
> **ACM DL**, **PVLDB** cần đăng nhập. Vì vậy mọi phát biểu "không tìm thấy" dưới đây phải
> được đọc với giới hạn này. **Không tuyên bố khảo sát là đầy đủ.**

---

## 0. Kết luận điều hành

> **APEX KHÔNG phải là một thuật toán mới về mặt cơ chế, và tuyên bố hiện tại của dự án là
> QUÁ MẠNH.**
>
> Cụ thể:
> 1. **Cơ chế lõi** — cache một tập \(\Psi\)-reachable **đóng dưới \(\mathrm{out}_\Psi\)** và
>    dùng loại trừ để chứng nhận vắng mặt — **đã có tiền lệ gần như trùng khớp** trong
>    tài liệu của Seufert, Anand, Bedathur & Weikum (ICDE 2012), dưới dạng **interval
>    labeling có giới hạn kích thước**, dù họ dùng cơ chế khác (xấp xỉ theo interval thay vì
>    bão hòa tập).
> 2. **Bài toán "LCR trên đồ thị động"** đã có **DLQ** (CIKM 2021) và **DLCR** (PVLDB 2022),
>    cả hai đều **không** có trong `REFERENCES.bib`.
> 3. **Tuyên bố "đánh đổi space/coverage với cận dưới"** của **R2** phải được giới hạn lại
>    thành *"cho LCR động"*, vì đánh đổi đó đã có công trình 2012 làm.
> 4. **Phần độc đáo còn lại** và **có thể giữ được** là sự **kết hợp** ba yếu tố:
>    (a) hướng âm tính giả **có chứng nhận** (sound-negative),
>    (b) **động append-only** + **ràng buộc nhãn** đồng thời,
>    (c) **chứng nhận như điều kiện bỏ qua có thể chứng minh** cho giám sát IFC runtime của
>    AI agent — điểm (c) là ứng dụng mà tôi **không** tìm thấy công trình cạnh tranh nào.

---

## 1. Phương pháp khảo sát

### 1.1 Nguồn và tình trạng truy cập (đo thực tế 2026-12-04)

| Nguồn | Trạng thái | Ghi chú |
|---|---|---|
| **OpenAlex** | ✔ Hoạt động | Không cần khóa API; 822 tác trình |
| **Crossref** | ✔ Hoạt động | 609 tác trình |
| **arXiv** | ✔ Hoạt động | 514 tác trình |
| **DBLP** | ✘ HTTP 202 | Trả trang Anubis "Making sure you're not a bot!" |
| **Semantic Scholar** | ✘ HTTP 429 | Bị giới hạn tần suất |
| **Google Scholar** | ✘ | Chặn bot |
| **IEEE Xplore / SpringerLink / ScienceDirect / USENIX / ACM DL / PVLDB** | ✘ | Cần đăng nhập hoặc bot-protection |

### 1.2 Nhóm từ khóa đã dùng (theo Mục VI §2)

10 nhóm, 36 truy vấn cụ thể, bao phủ **toàn bộ** các nhóm bắt buộc:

| Nhóm | Truy vấn chính |
|---|---|
| `dynamic_label_constrained` | dynamic label-constrained reachability; incremental label-constrained reachability; dynamic transitive closure label constraint |
| `partial_reachability_index` | partial reachability index; reachability index without false negatives; sound negative reachability certificate; reachability index false negatives |
| `dynamic_graph_reachability` | dynamic graph reachability memory constraint; incremental transitive closure; incremental graph reachability caching; bounded-memory reachability index; exact reachability cache |
| `policy_filtered_reachability` | policy-filtered graph reachability; access control reachability index; provenance reachability security index |
| `regular_path_queries` | regular path query indexing; dynamic regular path queries; path-constrained reachability index |
| `incremental_maintenance` | incremental view maintenance; incremental datalog; differential dataflow; monotone fixed-point incremental evaluation |
| `information_flow_control` | graph-based information-flow control; taint tracking provenance graph; information flow control agent provenance |
| `ai_agent_provenance` | AI agent provenance; LLM agent taint tracking; provenance-based security enforcement agent; prompt injection provenance graph |
| `formal_verification_agents` | abstract interpretation security analysis; runtime verification AI agents; formal verification LLM agent |
| `agent_guardrails` | agent guardrail runtime enforcement; tool invocation policy enforcement LLM agent; privilege control LLM agent |

**Quan trọng:** tìm kiếm **KHÔNG** chỉ dựa vào từ khóa "APEX". Mục tiêu là tìm các cơ chế
**tương đương toán học** dù được đặt tên khác — ví dụ "interval labeling with size budget",
"tunable index", "approximate reachability with budget" — vì đó là cách tìm trùng lặp thật.

### 1.3 Quy trình chọn công trình để đối chiếu

1. Lọc 1 945 công trình theo từ khóa lõi trong **tiêu đề** (570 công trình).
2. Xếp hạng theo: số từ khóa lõi + điểm liên quan + ưu tiên công trình mới.
3. Loại trùng tiêu đề.
4. Với 16 công trình rủi ro cao, tra cứu **metadata đầy đủ** qua OpenAlex (tác giả, venue,
   năm, DOI, trích tắt).

---

## 2. Ma trận so sánh — 24 công trình

Ký hiệu: **✔** = có; **✘** = không; **~** = một phần; **?** = không đủ thông tin.

| # | Công trình | Bài toán | Mô hình | Động? | Ràng buộc nhãn | Hướng âm tính giả | Ngân sách bộ nhớ | Tính đúng đắn | Mức trùng lặp |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **CSUR-2025** (Zhang, Bonifati, Özsu) | Khảo sát | — | ✘ | ✘ | phân loại | ✘ | phân loại | **Trùng lặp một phần** (đặt vấn đề) |
| 2 | **DLCR** (Chen, Peng, Wang, Yu; PVLDB 2022) | LCR | đồ thị có nhãn, động | ✔ | ✔ | không (đầy đủ) | ✘ | chính xác | **Trùng lặp cao về cơ chế** |
| 3 | **DLQ** (Peng, Zhao, Zhang, Lin, Zhang; CIKM 2021) | LCR động | đồ thị có nhãn | ✔ | ✔ | không | ✘ | chính xác | **Trùng lặp cao về cơ chế** |
| 4 | **I/O Efficient LCR** (Yuan, Li, Chen, Lin, Zhao, Zhang; PVLDB 2024) | LCR | đồ thị có nhãn | ✘ | ✔ | không | ~ | chính xác | **Trùng lặp một phần** |
| 5 | **Graph Indexing for LCR** (Chen, Singh; ACM TODS 2021) | LCR | đồ thị có nhãn | ✘ | ✔ | không | ~ | chính xác | **Trùng lặp một phần** |
| 6 | **Landmark Index** (Valstar, Fletcher, Yoshida; SIGMOD 2017) | LCR | đồ thị có nhãn | ✘ | ✔ | **có âm tính giả** | ✘ | **âm tính giả** | **Chỉ giống hướng** |
| 7 | **Approximate LCR** (Dumbrava, Bonifati, Ruiz Diaz, Vuillemot) | đếm LCR xấp xỉ | đồ thị có nhãn | ✘ | ✔ | không | ✘ | xấp xỉ | **Chỉ giống lĩnh vực** |
| 8 | **RLC Index** (Zhang, Bonifati, Kapp, Haprian, Lozi; ICDE 2023) | nhãn nối tiếp | đồ thị có nhãn | ✘ | ~ (khác) | không | ✘ | chính xác | **Chỉ giống lĩnh vực** |
| 9 | **Seufert, Anand, Bedathur, Weikum (ICDE 2012)** | reachability | đồ thị phẳng | ✘ | ✘ | **xấp xỉ** | **✔ có** | **có âm tính giả** | **TƯƠNG ĐƯƠNG VỀ MẶT TOÁN HỌC (cơ chế khác)** |
| 10 | **Incremental Reachability Index** (Bulteau, David, Horn, Tran-Girard; SEA 2025) | reachability | DAG append-only | ✔ | ✘ | không (đầy đủ) | ✘ | chính xác | **Trùng lặp cao về cơ chế** |
| 11 | **DAGGER** (Yıldırım, Chaoji, Zaki; VLDB 2013) | reachability | đồ thị động | ✔ | ✘ | không | ✘ | chính xác | **Trùng lặp cao về cơ chế** |
| 12 | **BitPath** (Atre, Chaoji, Zaki; 2012) | reachability ràng buộc thứ tự nhãn | đồ thị có nhãn | ✘ | ~ (khác) | không | ✘ | chính xác | **Chỉ giống lĩnh vực** |
| 13 | **TDLCR** (Wang, Chu, Yuan, Gu, Ji, Zhang; ICDE 2024) | LCR phụ thuộc thời gian | đồ thị có nhãn, thời gian | ~ | ✔ (+thời gian) | không | ✘ | chính xác | **Chỉ giống lĩnh vực** |
| 14 | **Hybrid Indexing LCR Temporal Property Graphs** (Chen, Yang, Yang; CCIS 2025) | LCR | property graph thời gian | ✔ | ✔ | không | ~ | chính xác | **Trùng lặp một phần** |
| 15 | **PCR / TDR** (Yang, Yuan; 2025) | reachability ràng buộc mẫu | đồ thị có nhãn | ✘ | ~ (mẫu) | không | ~ | chính xác | **Chỉ giống lĩnh vục** |
| 16 | **Subcubic certificates for CFL reachability** (Chistikov, Majumdar, Schepper; POPL 2022) | chứng nhận CFL reachability | đồ thị + ngữ pháp | ✘ | ~ (ngữ pháp) | **có (phi-hợp lệ)** | ✘ | ✔ (có chứng nhận) | **Trùng lặp một phần** |
| 17 | **NeuroTaint** (Cai, Wen, et al.) | taint tracking | DCPG động | ✔ | ✔ (cơ chế) | không (heuristic) | ✘ | không | **Chỉ giống lĩnh vực ứng dụng** |
| 18 | **PACE** (Li, et al.) | provenance + capability | đồ thị bằng chứng append-only | ✔ | ✔ (cơ chế) | không | ✘ | không | **Chỉ giống lĩnh vực ứng dụng** |
| 19 | **Fides** | IFC chính thức | luồng dữ liệu | ✘ | ✘ | không (thận trọng) | ✘ | ✔ (bảo thủ) | **Chỉ giống lĩnh vực ứng dụng** |
| 20 | **ActGov / VEPA / Progent** | chính sách thay đổi | đồ thị | ~ | ✘ | không | ✘ | ? | **Chỉ giống lĩnh vực ứng dụng** |
| 21 | **AgentArmor / AgentGuard / VeriGuard** | guardrail runtime | agent trace | ~ | ✘ | không | ✘ | ~ | **Chỉ giống lĩnh vực ứng dụng** |
| 22 | **RoMA** | giám sát thống kê | mô hình NN | ✘ | ✘ | không | ✘ | xác suất | **Chỉ giống lĩnh vực ứng dụng** |
| 23 | **Datalog / IVM / Differential Dataflow** | duy trì view tăng dần | quan hệ | ✔ | ✘ | không | ✘ | ✔ | **Tương đương về cơ chế, khác miền** |
| 24 | **Abstract Interpretation (Cousot & Cousot)** | phân tích tĩnh | chương trình | ✘ | ✘ | không | ✘ | bảo thủ | **Tương đương về cơ chế, khác miền** |

> **Ghi chú về mức trùng lặp.** Không mục nào ở trên được xếp "trùng lặp hoàn toàn" — vì
> APEX có hợp thành ứng dụng (chứng nhận vắng mặt cho giám sát agent) mà không công trình
> nào khác có. Nhưng **mục 9 (Seufert et al. 2012)** và **mục 2/3 (DLCR, DLQ)** là các
> đối thủ trực tiếp **mà tuyên bố hiện tại của dự án chưa xử lý**.

---

## 3. Phân tích rủi ro #1 — "APEX chỉ là cache truyền thống"

### 3.1 Giả thuyết cần kiểm chứng

> *"APEX thực chất chỉ là một phiên bản incremental reachability cache kết hợp LRU, giới hạn
> bộ nhớ và BFS fallback."*

### 3.2 Phân rã giả thuyết thành các khía cạnh phân biệt được

| # | Khía cạnh | Câu hỏi | Kết luận |
|---|---|---|---|
| 1 | **Khác biệt do đổi tên** | "frontier" khác "cache" không? | **Không có khác biệt.** Đây là đổi tên thuần tuý. |
| 2 | **Khác biệt do triển khai** | bitset, CSR có nhanh hơn không? | **Không phải khác biệt khoa học.** Chỉ là kỹ thuật. |
| 3 | **Khác biệt do cấu hình** | LRU + giới hạn bộ nhớ khác gì? | **Không phải khác biệt khoa học.** |
| 4 | **Khác biệt về mô hình toán học** | ba giá trị TRUE/FALSE/UNKNOWN + bảo đảm sound-negative khác gì? | **CÓ.** Đây là khác biệt thật. |
| 5 | **Khác biệt thực sự về thuật toán** | cơ chế bão hòa khác gì so với interval labeling? | **CÓ, nhưng cần chứng minh bằng phép đo.** |
| 6 | **Khác biệt về định lý và giới hạn hiệu năng** | có định lý space/CAR không? | **CHƯA CÓ.** R1/R2/R3 đều OPEN. |

### 3.3 Đối chiếu từng baseline bắt buộc

| Baseline | Cùng chiến lược cache? | Cùng giới hạn bộ nhớ? | Kết quả so với APEX |
|---|---|---|---|
| **RCACHE** (exact cache) | ✔ | ✘ (không giới hạn) | RCACHE **chính xác hơn** (CAR 100 %) và **không cần bão hòa**. APEX thua ở CAR, thắng ở bộ nhớ. |
| **RCACHE-INC** (incremental) | ✔ | ✘ (không giới hạn) | Tương tự: RCACHE-INC thắng về CAR, thua về bộ nhớ. |
| **RCACHE-INC + cùng giới hạn bộ nhớ** | ✔ | ✔ | **ĐÂY LÀ SO SÁNH THEN CHỐT** — xem §3.4. |
| **RCACHE-INC + LRU** | ✔ | ✔ | Xem §3.4. |
| **RCACHE-INC + lazy update** | ✔ | ✔ | Xem §3.4. |
| **Exact policy-filtered reachability cache** | ✔ | ✘ | Tương tự RCACHE. |
| **Incremental transitive closure** (DAGGER, SEA 2025) | ✔ | ✘ | Cùng mô hình append-only, **không nhãn**, đầy đủ. |
| **Monotone fixed-point / IVM** | ✔ (mô hình) | ✘ | **Tương đương về cơ chế ở tầng khái niệm** — bảo trì điểm bất động tăng dần. Đây là gốc rễ toán học của APEX, và **phải được thừa nhận**. |

### 3.4 So sánh then chốt: `RCACHE-INC` với CÙNG giới hạn bộ nhớ

**Đây là phép so sánh mà tuyên bố hiện tại của dự án THIẾU.** `09_BASELINE_COMPARISON.md`
so sánh APEX với RCACHE-INC **không giới hạn bộ nhớ**, và dựng lập luận trên việc RCACHE-INC
dùng \(O(n^2p)\) bit. Đó là lập luận **hợp lệ về mặt thực tiễn** nhưng **không đủ** về mặt
khoa học.

**Câu hỏi phải trả lời trong bài báo:**

> Nếu `RCACHE-INC` được cấp **cùng ngân sách bộ nhớ** \(B\) và **cùng chính sách LRU** như
> APEX, liệu nó có cho CAR tương đương?

**Phân tích (lý thuyết, trước khi đo):**

| Yếu tố | `RCACHE-INC` cùng ngân sách | `APEX-v3` |
|---|---|---|
| Có thể trả FALSE **có chứng nhận** không? | ✔ (nếu cache được đúng tập) | ✔ |
| Khi ngân sách **không đủ** để lưu tập đầy đủ của một nguồn | **không thể trả FALSE cho nguồn đó** — phải trả UNKNOWN | **vẫn có thể trả FALSE** nếu frontier vừa giới hạn `kappa_cap` |
| Cơ chế khi vượt giới hạn | rebuild toàn bộ hoặc bỏ | **`kappa_cap` → bỏ frontier → UNKNOWN** |
| Chất lượng "từng phần" | **phụ thuộc cách cắt ngẫu nhiên** — một tập con **không đóng** không thể chứng nhận vắng mặt! | tập con **đóng dưới \(\mathrm{out}_\Psi\)** ⇒ vẫn chứng nhận được |

> **Đây là điểm khác biệt TOÁN HỌC thật sự, và nó tinh tế.**
>
> Nếu `RCACHE-INC` phải cắt bớt tập reachable để vừa ngân sách, tập con thu được **không
> còn đóng dưới \(\mathrm{out}_\Psi\)** ⇒ **không thể dùng để chứng nhận vắng mặt** ⇒ mọi
> truy vấn vượt ngân sách phải trả UNKNOWN.
>
> APEX-v3 vẫn chứng nhận được vắng mặt **trong trường hợp đó** vì frontier của nó **đóng
> dưới \(\mathrm{out}_\Psi\)** theo bản chất.
>
> **NHƯNG** — và đây là điểm trung thực — **điều này chỉ đúng nếu `RCACHE-INC` được cài đặt
> theo cách cắt bớt đó**. Một `RCACHE-INC` được cài đặt khác (ví dụ cache **toàn bộ** tập
> reachable cho một tập nguồn được chọn, và bỏ nhóm nguồn khác) sẽ cho CAR **thấp hơn** ở
> CAR trung bình — tức APEX thắng. Ngược lại, nếu workload tập trung vào ít nguồn, RCACHE-INC
> có thể thắng.
>
> **⇒ Cần đo. Không được khẳng định bằng lập luận.**

### 3.5 Khả năng trùng lặp với Seufert et al. 2012 — phân tích sâu

**Cơ chế của Seufert et al.:**
* Dùng **node interval labeling** (tập reachable được nén thành các đoạn định danh đỉnh).
* **Áp đặt giới hạn rõ ràng** lên kích thước chỉ mục.
* "Flexibly assign **approximate** reachability ranges" ⇒ **có thể âm tính giả**.
* "Tunable" ⇒ đánh đổi kích thước chỉ mục ↔ hiệu năng truy vấn.

**Cơ chế của APEX:**
* Cache **tập đóng dưới \(\mathrm{out}_\Psi\)** (frontier).
* **Không** xấp xỉ ⇒ **không** âm tính giả.
* Ràng buộc nhãn \(\Psi\).

**Bảng đối chiếu:**

| Tiêu chí | Seufert et al. 2012 | **APEX-v3** |
|---|---|---|
| Bài toán | reachability (phẳng) | **LCR** (ràng buộc nhãn) |
| Động | ✘ (tĩnh) | ✔ (append-only) |
| Đại lượng xấp xỉ | ✔ (interval xấp xỉ) | **✘ — chính xác theo nghĩa sound** |
| Hướng âm tính giả | **có âm tính giả** | **không** |
| Ngân sách bộ những rõ ràng | ✔ | ✔ (`c_max`, `kappa_cap`) |
| Hàm mục tiêu đánh đổi | **số probe** (hiệu năng truy vấn) | **CAR** (tỉ lệ chứng nhận vắng mặt) |
| Bổ sung ràng buộc nhãn | ✘ | ✔ |
| Chứng minh định lý đánh đổi | ✘ (thực nghiệm) | **R2 — CHƯA CHỨNG MINH** |

> **Kết luận phân định:** **KHÔNG tương đương toán học**, nhưng **trùng lặp cao về ý tưởng
> đánh đổi**, và **cùng thiếu vắng định lý**. Bài báo **phải** trích dẫn và **phải** nói rõ
> khác biệt: (i) ràng buộc nhãn, (ii) động, (iii) hướng âm tính giả, (iv) hàm mục tiêu CAR.

---

## 4. Phân tích rủi ro #2 — "LCR động đã có người làm rồi"

### 4.1 DLCR (PVLDB 2022) — Chen, Peng, Wang, Yu

Trích tắt: *"Existing indexing schemes for LCR queries still focus on static graphs... We present
a study on how to effectively maintain the indexing scheme on dynamic graphs."*

**Đánh giá trùng lặp:**

| Tiêu chí | DLCR | APEX-v3 |
|---|---|---|
| LCR trên đồ thị động | ✔ | ✔ |
| Ràng buộc nhãn | ✔ | ✔ |
| Loại chỉ mục | **đầy đủ** | **một phần** |
| Hướng âm tính giả | không (chính xác) | **có chứng nhận** |
| Chế độ cập nhật | cập nhật chỉ mục đầy đủ | tăng dần |
| Chi phí không gian | \(O(\|V\|\cdot\|E\|)\) | \(O(c_{\max}\|V\|p)\) — có giới hạn |
| Ứng dụng | truy vấn cơ sở dữ liệu đồ thị | giám sát agent runtime |

**Kết luận:** DLCR là **đối thủ trực tiếp** mà dự án **đã biết** (CSUR §5.1 nhắc tới "Although
DLCR [23] can support dynamic graphs, it is a complete index"), nhưng bảng tham khảo ghi sai
metadata (tiêu đề, tác giả). Phải sửa.

### 4.2 DLQ (CIKM 2021) — Peng, Zhao, Zhang, Lin, Zhang

Trích tắt: *"Our Dynamic LCR Query (DLQ) system also supports dynamic updates with the 2-hop
labeling method."*

**Đánh giá:** DLQ là **hệ thống**, dùng **2-hop labeling** (chỉ mục đầy đủ), hỗ trợ cập nhật
động. **Không** hướng âm tính giả có chứng nhận. **Không** có trong `REFERENCES.bib`.

**Kết luận:** DLQ **không** làm mất tính mới của APEX (vì không có chứng nhận âm tính giả, và
không phải chỉ mục một phần), **nhưng** nó chứng minh rằng "LCR động" là **một lĩnh vực có
người theo đuổi**, và bài báo **phải** thảo luận.

### 4.3 I/O Efficient LCR (PVLDB 2024) — Yuan, Li, Chen, Lin, Zhao, Zhang

Trích tắt (trích đoạn đầu): *"we study the label-constrained reachability (LCR) queries... All
these methods take the assumption that the graph is resi[dent]..."*

**Đánh giá:** Tĩnh, tập trung vào **hiệu quả I/O**. Không có chứng nhận âm tính giả.

**Kết luận:** Bổ sung vào related work. Không làm mất tính mới.

### 4.4 Tác giả trùng lặp — cảnh báo quan trọng

Nhiều công trình label-constrained gần đây có **cùng nhóm tác giả** (Peng, Lin, Zhang, Zhao,
Yuan, Li). Điều này có hai hệ quả:

1. **Không được trích dẫn chỉ một công trình** của nhóm này — phải trích dẫn đầy đủ chuỗi
   DLQ (2021) → Answering billion-scale LCR (VLDB 2020) → DLCR (2022) → I/O Efficient LCR (2024).
2. **Nhóm này có khả năng** tiếp tục công bố trong lĩnh vực **LCR động**. Vì vậy khoảng trống
   "partial index without false negatives **for dynamic** LCR" **có thể bị thu hẹp** bất cứ lúc
   nào. Đây là lý do **phải theo dõi** và **phải công bố sớm**.

---

## 5. Phân tích rủi ro #3 — "chứng nhận vắng mặt" đã có tiền lệ?

### 5.1 Subcubic certificates for CFL reachability (POPL 2022)

Trích tắt: *"given an instance of CFL reachability, are there small and efficiently checkable
certificates for the existence and for the non-existence of a path? We show that, in both
scenarios, there exist succinct certificates (O(n²) in the size of the problem) and these
certificates can be checked in subcubic (matrix multiplication) time. The certificates are based
on grammar-based compression of paths (for reachability) and on invariants represented as matrix
inequalities (for non-reachability)."*

**Đây là phản ví dụ nguy hiểm nhất đối với tuyên bố "chứng nhận vắng mặt là mới".**

| Tiêu chí | Chistikov et al. 2022 | APEX-v3 |
|---|---|---|
| Có chứng nhận cho **phi-hợp lệ** | ✔ | ✔ |
| Có chứng nhận cho **hợp lệ** | ✔ | ✔ |
| Loại ràng buộc | ngữ pháp (CFL) | tập nhãn |
| Động | ✘ | ✔ |
| Kích thước chứng nhận | \(O(n^2)\) | \(O(|F|)\) — tuyến tính |
| Kiểm tra chứng nhận | subcubic (nhân ma trận) | \(O(1)\) (bitset) + \(O(\text{vùng mới})\) |
| Ứng dụng | phân tích chương trình | giám sát agent runtime |

**Kết luận:** Không tương đương, nhưng **"chứng nhận vắng mặt có thể kiểm tra"** là **ý tưởng
đã có tiền lệ** ở dạng tổng quát hơn. **Tuyên bố của dự án phải được giới hạn**: đóng góp
không phải "ý tưởng chứng nhận" mà là **cơ chế cụ thể** (bão hòa \(\Psi\)-frontier) trong
**mô hình LCR động**, cùng **ứng dụng** cụ thể.

### 5.2 Abstract Interpretation và Datalog/IVM

| Công trình | Tương đồng | Khác biệt |
|---|---|---|
| **Abstract Interpretation** (Cousot & Cousot) | Chứng minh **tính bảo thủ** của phân tích tĩnh; bất biến bão hòa điểm bất động | Chạy trên **chương trình**, không phải đồ thị nhãn; không có truy vấn theo yêu cầu |
| **Incremental Datalog / Differential Dataflow / IVM** | Duy trì **điểm bất động tăng dần** dưới chèn; đây là **gốc rễ toán học** của cơ chế resume | Bảo trì **quan hệ**, không phải tập reachable có ràng buộc nhãn; không có khái niệm "chứng nhận vắng mặt" |

**Kết luận:** Cơ chế của APEX **là một trường hợp riêng** của duy trì điểm bất động tăng dần.
Đây là **điểm yếu về "tính mới cơ chế"** nhưng là **điểm mạnh về "tính mới ứng dụng"** — và
đây là lý do bài báo **phải** trích dẫn cả hai lĩnh vực, vì reviewer chắc chắn sẽ hỏi.

---

## 6. Khoảng trống còn lại sau kiểm tra

| Khoảng trống | Còn nguyên? | Bằng chứng |
|---|---|---|
| Chỉ mục một phần **có chứng nhận** cho **LCR** (có ràng buộc nhãn) trên đồ thị **động** | **✔ CÒN** | Không tìm thấy trong 1 945 công trình; DLCR/DLQ là **đầy đủ**; landmark là **tĩnh** và **có âm tính giả** |
| **Ứng dụng**: chứng nhận vắng mặt như **điều kiện bỏ qua có thể chứng minh** cho giám sát IFC runtime của AI agent | **✔ CÒN** | Không tìm thấy. NeuroTaint dùng **heuristic**; PACE tìm đường **không có chỉ mục**; Fides bảo thủ |
| Định lý **đánh đổi space/CAR** có cận dưới khớp | **✘ ĐÃ CÓ TIỀN LỆ** (Seufert 2012, không có cận dưới, không có nhãn, không động) | Phải giới hạn tuyên bố |
| "Chứng nhận vắng mặt" như một khái niệm | **✘ KHÔNG MỚI** (Chistikov et al. 2022) | Phải giới hạn tuyên bố |
| Cơ chế resume dựa trên frontier | **✘ KHÔNG MỚI** (Datalog/IVM) | Phải thừa nhận |

---

## 7. Tuyên bố tính mới đề xuất (thay thế tuyên bố hiện tại)

### 7.1 Tuyên bố HIỆN TẠI (không dùng được)

> *"…we are the first to study **sound certified absence** for label-constrained reachability
> queries on append-only provenance graphs; to give a **partial-index construction** whose
> negative answers are provably true while retaining O(1) certified queries and amortised O(1)
> per-insertion maintenance; to give a **space-versus-coverage trade-off characterisation with
> a matching lower bound**…"*

**Vấn đề:** (i) "first to study sound certified absence" — bị bác bởi Chistikov et al. 2022;
(ii) "space-versus-coverage trade-off characterisation with a matching lower bound" — bị bác bởi
Seufert et al. 2012; (iii) "amortised O(1) per-insertion maintenance" — **đã sai** do CE-10 và
do phân tích độ phức tạp đã sửa.

### 7.2 Tuyên bố ĐỀ XUẤT

> *"To the best of our knowledge, based on the literature reviewed, we provide the **first
> bounded-space partial index for label-constrained reachability on append-only graphs whose
> negative answers are provably sound**, and we instantiate it as a **provable, checkable skip
> condition** for runtime information-flow monitoring of LLM agents, where prior agent-provenance
> systems rely on **heuristic** cost heuristics (NeuroTaint), **unindexed** path search (PACE), or
> **conservative** whole-program analysis (Fides). Our contribution is the **mechanism** — a
> \(\Psi\)-saturated frontier certificate maintained incrementally under append-only insertion —
> together with its correctness proof and an executable verification harness."*

### 7.3 Những gì phải **không** tuyên bố

| Không được tuyên bố | Lý do |
|---|---|
| "amortised \(O(1)\) per insertion" | Sai (đã sửa trong `10_THUAT_TOAN_DA_SUA.md` §5) |
| "never costs more than brute force" | Sai (F-05 / CE-7) |
| "first to study sound certified absence" | Đã có tiền lệ (Chistikov et al. 2022) |
| "first space/coverage trade-off characterisation" | Đã có tiền lệ (Seufert et al. 2012) |
| "the only partial index for dynamic LCR" | Phải nói "the first **we are aware of**", và phải dẫn DLCR/DLQ |
| Bất kỳ tuyên bố nào về kết quả thực nghiệm | **Chưa có kết quả thực nghiệm nào được chạy** |

---

## 8. Việc phải làm tiếp theo về tài liệu tham khảo

| # | Việc | Mức độ |
|---|---|---|
| 1 | Sửa `REFERENCES.bib`: 11 tiêu đề sai + 21 tác giả placeholder + thêm 13 công trình mới | **BẮT BUỘC** |
| 2 | Đọc **toàn văn** DLQ, I/O Efficient LCR, Seufert 2012, Chistikov 2022 | **BẮT BUỘC** |
| 3 | Bổ sung các công trình mới vào `OVERLAP_MATRIX.csv` | Bắt buộc |
| 4 | Thêm `DLQ (CIKM 2021)`, `I/O-Efficient-LCR (PVLDB 2024)`, `Seufert2012`, `Chistikov2022`, `DAGGER (VLDB 2013)` vào `REFERENCES.bib` | Bắt buộc |
| 5 | Thiết lập **cảnh báo tự động** khi có công trình mới trong lĩnh vực này (theo dõi arXiv cs.DB) | Khuyến nghị |

---

*Tài liệu liên quan: `04_MA_TRAN_TINH_MOI.csv`, `05_XAC_MINH_NGUON_THAM_KHAO.md`,
`06_KHOANG_TRONG_NGHIEN_CUU.md`, `07_PHAN_BIEN_APEX.md`.*
