# KIỂM TOÁN VÀ PHÂN LOẠI NỘI DUNG HIỆN TẠI — Phase 33

> **Ngày kiểm toán:** 05/12/2026
> **Phạm vi:** toàn bộ tài liệu Phase 1–32 trong `11_RESEARCH_FOUNDATION_AUDIT/` cùng bộ
> `14_RESEARCH_STARTER_KIT_VI/`.
> **Nguyên tắc:** không xóa tài liệu lịch sử. Phân loại chỉ quyết định **đóng góp vào bộ khung mới
> ở đâu**, không quyết định xóa gì.
>
> **Ngôn ngữ:** tiếng Việt. Tên bài báo, thuật ngữ kỹ thuật, DOI, công thức, mã định danh giữ nguyên.

---

## 0. Cách đọc nhãn phân loại

| Nhãn | Ý nghĩa | Hành động đã thực hiện |
|---|---|---|
| **KEEP** | Nội dung đúng, còn hiệu lực, thuộc phạm vi mới | Tái sử dụng nguyên vẹn trong bộ khung mới |
| **REVISE** | Nội dung đúng nhưng cần sửa để khớp phạm vi mới | Sửa trong bộ khung mới; bản gốc giữ nguyên trong Phase 1–32 |
| **REMOVE_FROM_SCOPE** | Nội dung đúng nhưng thuộc ngoài phạm vi nghiên cứu chính | Không đưa vào bộ khung mới; vẫn giữ trong lịch sử |
| **UNVERIFIED** | Chưa được xác minh bằng bằng chứng | Giữ nhãn trạng thái; không dùng làm nền cho luận điểm |
| **CONTRADICTION** | Mâu thuẫn giữa các tài liệu hoặc với bằng chứng mới | Ghi rõ và xử lý trong `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` |

---

## 1. Bối cảnh: tại sao cần kiểm toán lại

Khung `FINAL_RESEARCH_FRAMEWORK.md` (Phase 14) định nghĩa SARC theo hướng rộng: *"Sound Absence
Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs"* — một chỉ mục
một phần, động, có ràng buộc nhãn, có bảo đảm soundness, **kèm ứng dụng AI Agent**.

Chiến lược mới là **NARROW SCOPE — DEEP THEORY — STRONG CONTRIBUTION — Q1 TARGET**. Điều này đòi hỏi:

1. **Đặt tâm vào bài toán toán học**, không phải vào ứng dụng. Ứng dụng AI Agent trở thành **một
   instantiation** chứ không phải một trụ cột đóng góp.
2. **Tách bạch hai họ ngữ nghĩa truy vấn** mà khung hiện tại gộp làm một (mục §3).
3. **Tách bạch hai mô hình cập nhật** mà khung hiện tại dùng chung một tên (mục §4).
4. **Đưa ngân sách bộ nhớ vào tiêu chí** — đây là tham số trung tâm của bài toán mới, nhưng khung cũ
   chỉ nói "sub-quadratic" một cách mơ hồ.
5. **Rút gọn về ba câu hỏi nghiên cứu** thay vì năm RQ (RQ5 của khung cũ đã bị hạ cấp thành phép
   đo phụ của RQ1).

---

## 2. Kiểm toán theo từng tài liệu nguồn

### 2.1 `09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` (Phase 14) — 43 KB

| Mục | Nhãn | Ghi chú |
|---|---|---|
| §9.1 Mô hình đồ thị `G_t = (V_t, E_t, λ_t)` | **KEEP** | Mô hình append-only là đúng phạm vi mới. Giữ nguyên ký hiệu |
| §9.2 Họ ngôn ngữ nhãn (Singletons ⊂ Conjunctive ⊂ Monotone; Regular tách riêng) | **REVISE** | Phải **tách bạch mô hình A (⊆) và mô hình B (⊇)**. Xem §3 dưới |
| §9.2 Tính đơn điệu theo tập nhãn | **KEEP** | Là nền của nguyên tắc siêu xấp xỉ. Giữ |
| §9.3 Ngữ nghĩa ba giá trị TRUE/FALSE/UNKNOWN | **KEEP** | Trung tâm của đóng góp lý thuyết |
| §9.3 Điều kiện soundness | **REVISE** | Phải ghi rõ: soundness **tương đối với** tính đầy đủ của cạnh quan sát được |
| §9.4 Nguyên tắc thiết kế (siêu xấp xỉ bảo toàn) | **KEEP** | Đây là *cơ chế*, không phải phát minh. Phải trích dẫn dòng abstract interpretation |
| §9.4 Cảnh báo B-4 (siêu xấp xỉ ≠ tồn tại chỉ mục một phần) | **KEEP — rất quan trọng** | Chính là ranh giới giữa "hợp thức hóa" và "tồn tại". Không được xóa |
| §9.5 Mô hình cập nhật | **REVISE** | Phải tách hai mô hình chèn (mục §4 dưới) |
| §10 T1–T5 | **REVISE** | Phải ánh xạ sang T1–T4 của khung mới (bỏ T3 can duoi tổng quát, T5 maximality) |
| §11 Sketch thuật toán (`INDEX_INSERT`/`QUERY`, `FRESH`) | **REVISE** | `FRESH(s,P)` vẫn là vật thể mở trung tâm — giữ, nhưng gắn với mô hình cập nhật đã chọn |
| §12 Khung bảo mật (S-1/S-2, tiền đề gán nhãn A6/A7) | **KEEP** | Vẫn đúng, nhưng **hạ vai trò**: ứng dụng là instantiation, không phải đóng góp chính |
| §13 Giả định A1–A7 | **REVISE** | A3 (tập khả đạt nhỏ) trở thành **đối tượng đo** của RQ2, không phải giả định |
| §14 Phạm vi | **REVISE** | Phải khớp `02_PHAM_VI_VA_GIOI_HAN.md` mới |
| §17 Phương pháp | **REVISE** | Phải khớp roadmap 1.950 giờ hiện hành |
| §18 Khung đánh giá (metric) | **KEEP** | Định nghĩa metric là một phần đóng góp — giữ. Nhưng thêm chỉ số bộ nhớ |
| §19 Baseline | **REVISE** | Thêm baseline thích nghi mô hình hẹp (mục §5) |
| §23 Rủi ro | **KEEP** | Vẫn đúng; sẽ được ánh xạ sang `17_RUI_RO_VA_GO_NO_GO.md` |
| §27 Chiến lược công bố (4 nhánh D-A..D-D) | **REMOVE_FROM_SCOPE** | Bốn nhánh venue theo hướng rộng không còn phù hợp. Thay bằng chiến lược venue của khung hẹp |

### 2.2 `05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` (Phase 10) — 15.6 KB

| Mục | Nhãn | Ghi chú |
|---|---|---|
| §1 Phân rã thành phần C1–C5 | **KEEP** | Bảng này là nền của ma trận đối chiếu mới |
| §3.1 Bảng "bốn chân" (partial/dynamic/label/sound-negative) | **KEEP** | Bảng so sánh cốt lõi |
| §3.2 Trích dẫn CSUR §5.1 | **KEEP** | Nguồn sơ cấp, nguyên văn, hai lần. **Bằng chứng mạnh nhất về khoảng trống** |
| §3.3 Biên giới xác minh | **KEEP** | Bảng VERIFIED/UNVERIFIED phải được mang sang |
| §4.3 Bốn HIGH-OVERLAP | **KEEP** | Đặc biệt dòng "abstract interpretation" — **cơ chế không phải phát minh** |
| §6 Bảng tuyên bố bị vượt mức | **KEEP** | Bảng cấm: "đầu tiên...", "không có công trình nào..." |
| §7 Phát biểu novelty đã sửa | **REVISE** | Phải thu hẹp theo hướng mới (bộ nhớ + trade-off) |
| §9 Bảng rủi ro còn lại (30 %/25 %/35 %) | **REVISE** | **Đã lỗi thời** — ba bài quyết định đã đọc toàn văn. Phải cập nhật |

### 2.3 `03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` (Phase 21) — bằng chứng mạnh nhất

| Mục | Nhãn | Ghi chú |
|---|---|---|
| §1 Chen & Singh TODS 2021 — `ABSTRACT_ONLY` | **KEEP** | Tĩnh + **đầy đủ** + ràng buộc tập nhãn. **Không bác bỏ** |
| §2 RLC (Zhang et al. ICDE 2023) — `FULL_TEXT_READ` | **KEEP** | Tĩnh + đầy đủ + ràng buộc **nối chuỗi**. `O(\|V\|²·\|L\|^k)` không gian. **Củng cố** |
| §3 TTP (Byrd, Zenodo 2026) — `FULL_TEXT_READ` | **KEEP** | Đo recall chéo phiên 100 % → 3 %. **Củng cố** — nhưng cảnh báo phạm vi |
| §4.2 Bảng 10 lỗi thư mục E1–E10 | **KEEP** | Đã sửa trong báo cáo. Phải giữ để không tái phát lỗi |
| §4.5 5 việc còn lại | **KEEP** | TODS 2021 full text; IFCA full text; sửa thư mục; đánh giá lại rủi ro; thuật toán thay thế |

### 2.4 `05_NOVELTY_AUDIT/COUNTER_EVIDENCE.md` — 10 mục CE-1..CE-10

| Mục | Nhãn | Ghi chú |
|---|---|---|
| CE-1 Nguyên tắc thiết kế đã công bố năm 2025 | **KEEP** | Bắt buộc phải trích dẫn CSUR khi nói về sound-partial |
| CE-3 Chân tranh gần nhất trong mô hình cập nhật là *plain* | **KEEP** | Reviewer chắc chắn sẽ nói. Phải đối phó |
| CE-4 Có thể không tồn tại chỉ mục partial-sound dưới ràng buộc nhãn | **KEEP** | **Đây là nội dung của RQ1.** Kết quả âm vẫn là đóng góp |
| CE-5 Prototype đã biết là hỏng soundness | **KEEP** | F-01/F-02/F-03 — mục §6 |
| CE-6 Metric chưa định nghĩa được | **KEEP** | Đã định nghĩa ở Phase 18. Giữ định nghĩa |
| CE-7 Framing AI-security có thể thừa | **KEEP** | Củng cố cho quyết định thu hẹp phạm vi |
| CE-9 Bảy bài bài quan trọng bị bỏ sót | **KEEP** | Bằng chứng rằng tra cứu theo tên không đáng tin |

### 2.5 `07_RESEARCH_GAPS/OPEN_PROBLEMS.md` — GAP-01..GAP-09

| Mục | Nhãn | Ghi chú |
|---|---|---|
| GAP-01 (partial + dynamic + label + sound-negative) | **KEEP — lõi** | Là khoảng trống mà khung mới nhắm tới |
| GAP-02 (cận dưới không gian) | **REVISE** | Khung mới **không** yêu cầu cận dưới tổng quát. Chuyển thành: đặc trưng theo ngân sách bộ nhớ |
| GAP-03 (bảo trì khấu hao) | **KEEP** | Thành RQ3 |
| GAP-04 (runtime guard đủ 4 tính chất) | **REMOVE_FROM_SCOPE** | Ứng dụng không còn là trụ cột. Giữ lại làm instantiation |
| GAP-05 (không có benchmark) | **KEEP** | Vẫn là ràng buộc thực tế lớn nhất |
| GAP-06 (không có metric dùng chung) | **KEEP** | Định nghĩa metric vẫn là đóng góp |
| GAP-07 (không có differential harness) | **KEEP** | Là **sản phẩm cộng đồng** (mục §4) |
| GAP-08 (đặc trưng không gian theo độ phức tạp nhãn) | **KEEP — trở thành RQ2** | Đây là lý do tham số bộ nhớ vào bài toán |
| GAP-09 (phân biệt âm tính giả / dương tính giả) | **KEEP** | Nền cho ngữ nghĩa ba giá trị |

### 2.6 `06_DATASET_AUDIT/DATASET_FEASIBILITY.md` — 20 ứng viên, 7 truy cập được, 0 thỏa

| Mục | Nhãn | Ghi chú |
|---|---|---|
| Kết luận "không dataset nào thỏa cả 7 yêu cầu" | **KEEP** | Vẫn đúng sau kiểm toán Phase 20. Ràng buộc lớn nhất |
| Bảng 7 yêu cầu cấu trúc | **KEEP** | Dùng làm cổng vào cho phương án dữ liệu |
| Phương án A/B/C | **KEEP** | Nhưng phải sắp xếp lại theo phạm vi mới: **Phương án C (lý thuyết + synthetic) là mặc định**, không phải dự phòng |

### 2.7 `10_INDEPENDENT_REVIEW/` — 5 phản biện + `FINAL_REVIEW.md`

| Mục | Nhãn | Ghi chú |
|---|---|---|
| `MATHEMATICS_REVIEW.md` — H2 là giả thuyết "đặt được" nhất | **KEEP** | Khung mới giữ tính đơn điệu ở vị trí trung tâm |
| `ALGORITHM_REVIEW.md` §2.3, §3 — nhánh FALSE chưa định nghĩa | **KEEP** | `FRESH(s,P)` vẫn là vật thể mở |
| `ALGORITHM_REVIEW.md` §2.1 — Lemmata P1–P5 phải đứng trước định lý | **KEEP** | Bắt buộc giữ trong `07_KHUNG_DINH_LY_VA_BO_DE.md` |
| `AI_SECURITY_REVIEW.md` — khuyến nghị tách bài đồ thị / bài bảo mật | **KEEP** | Ứng dụng chỉ là instantiation. **Đây là lý do chính cho việc thu hẹp** |
| `NOVELTY_REVIEW.md` §5 — ba câu hỏi referee | **KEEP** | Câu trả lời đã có trong DECISIVE_PAPERS_REPORT §4.3 |
| `DATASET_REVIEW.md` | **KEEP** | Ràng buộc dữ liệu |
| `FINAL_REVIEW.md` — 31 chỉnh sửa, 9 chặn | **KEEP** | Phải truy vết được chỉnh sửa nào đã áp dụng |

### 2.8 Bộ `14_RESEARCH_STARTER_KIT_VI/` — giáo trình học

| Mục | Nhãn | Ghi chú |
|---|---|---|
| `05_NEN_TANG_TOAN_HOC.md` (1 345 dòng) | **KEEP** | Nền tảng toán học. Không phải bộ khung mới |
| `06_NEN_TANG_AI_SECURITY.md` (1 475 dòng) | **KEEP** | Nền tảng AI Security. Vẫn cần cho instantiation |
| `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` | **KEEP** | Phải khớp với bài toán mới → sẽ có tài liệu tương ứng trong bộ mới |
| `12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md` | **KEEP** | Oracle + harness — thành sản phẩm cộng đồng |
| `16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` | **KEEP** | K1–K5, D-A..D-D |
| `23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` | **KEEP** | Ranh giới AI/tác giả |

---

## 3. CONTRADICTION C-1 — Hai mô hình ngữ nghĩa truy vấn bị gộp làm một

**Mâu thuẫn.** Khung Phase 14 §9.2 định nghĩa thỏa mãn chính sách bằng:

> "a path with label set \(L\) **satisfies** \(\mathcal{P}\) iff \(\exists P \in \mathcal{P}\) with \(P \subseteq L\)"

Đây là **mô hình A**: *mọi nhãn trên đường đi phải thuộc tập nhãn được phép*.

Nhưng khung cũ cũng nói các chính sách kiểu *"flow must carry both `pii` and `credential`"* —
đó là **mô hình B**: *đường đi phải **chứa đầy đủ** những nhãn bắt buộc*.

**Hai mô hình này KHÔNG tương đương:**

| | Mô hình A (⊆ — trên đường đi) | Mô hình B (⊇ — trên đường đi) |
|---|---|---|
| Phát biểu | \(\exists P\in\mathcal{P},\; P \subseteq L(\pi)\) | \(\exists P\in\mathcal{P},\; P \subseteq L(\pi)\) với \(L(\pi)\) phải **chứa** hết nhãn của \(P\) — nghĩa là \(L(\pi) \supseteq P\) và **ngược lại** đường đi bị cấm nếu mang nhãn ngoài tập cho phép |
| Vị dụ | Chính sách: "chỉ được dùng nhãn `public`" → đường đi có nhãn `pii` là **không thỏa** | Chính sách: "phải có nhãn `pii`" → đường đi chỉ có `public` là **không thỏa** |
| Cơ sở tương đương | DLCR (PVLDB 2022), Chen & Singh (TODS 2021), Landmark (SIGMOD 2017) — tất cả dùng `labels(π) ⊆ S` | Là **"path contains"** / path-constrained reachability, là họ khác |
| Tính đơn điệu | Đơn điệu theo **tập nhãn của đường đi**: nếu `L` thỏa thì tập nhãn nhỏ hơn cũng thỏa | **KHÔNG đơn điệu** theo cùng cách — phải định nghĩa lại |

**Vì sao điều này quan trọng đến mức thay đổi bài toán:**

1. Mô hình A là **đơn điệu** theo tập nhãn **được phép**: nếu một đường đi thỏa tập nhãn được phép
   \(P\), thì mọi tập nhãn được phép \(P' \supseteq P\) cũng thỏa. Điều này cho phép dùng
   **antichain** (tập phần tử tối đa) làm biểu diễn ngắn gọn.
2. TTP (Byrd 2026) và các công trình taint-tracking dùng **ngữ nghĩa kiểu B** (một đường đi có
   mang nhãn `tainted` hay không), vì "taint" là một *sự kiện hiện diện*, không phải một *loại trừ*.

> **⚠ Đính chính Phase 51 — mục (2) của bản nháp trước đây đã bị gỡ.**
> Bản nháp ghi: *"Mô hình B **không cho phép** biểu diễn bằng antichain một cách trực tiếp, vì
> 'chứa đủ nhãn' không đóng thành một hình thức đơn điệu theo tập nhãn của đường đi."*
>
> **Điều này sai.** Kiểm chứng trực tiếp bằng máy cho thấy Mô hình B **cũng** biểu diễn được
> bằng antichain, theo chiều **tối thiểu** (đảo của chiều tối đa):
>
> | Phép kiểm tra trên Mô hình B | Kết quả trên 5000 mẫu ngẫu nhiên |
> |---|---|
> | Tóm tắt \(=\operatorname{amax}\{\Lambda(\pi):P\subseteq\Lambda(\pi)\}\), kiểm tra "\(P\subseteq A\)" | **0 sai** |
> | Tóm tắt \(=\operatorname{amin}\{\Lambda(\pi):P\subseteq\Lambda(\pi)\}\), suy ra âm tính | **0 sai** |
> | Kiểm tra với **hai** tập \(P_1,P_2\) khác nhau trên cùng tóm tắt | **0 sai** |
>
> Mối liên hệ giữa hai mô hình là **đối xứng theo phép đảo tập nhãn**: Mô hình B với tập bắt buộc
> \(P\) và tập cấm \(\mathcal{F}\) tương đương Mô hình A trên bảng chữ cái
> \(\mathcal{L}'=\mathcal{L}\setminus\mathcal{F}\) với tập được phép \(S=\mathcal{L}'\setminus P\).
> Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §4.3.

**Xử lý.** Xem `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` §2. Ở đây chỉ ghi nhận mâu thuẫn và hướng xử lý:

> **Mô hình A được chọn làm mô hình chính** — vì (i) nó có tiền lệ mạnh (DLCR, Chen & Singh,
> Landmark) nên phản hồi reviewer sẽ quen thuộc; (ii) **Mô hình B (không rút gọn) là NP-complete
> trên DAG** — bản rút gọn của nó thì **trùng** Mô hình A, nên không tồn tại phiên bản nào vừa
> khác vừa dễ hơn; (iii) **Mô hình A giữ được tính độc lập chính sách (P10)** — tóm tắt của Mô
> hình B buộc phải lưu tập nhãn **đã qua** nên phụ thuộc \(P\), phá vỡ P10 và làm mất câu trả lời
> cho "policy drift"; (iv) mô hình B phải được phân tích riêng và không nằm trong phạm vi
> nghiên cứu chính.
>
> **Điều kiện:** lựa chọn này chỉ được giữ nếu tính mới được xác nhận ở Phase 39. Nếu mô hình A
> đã có chỉ mục partial sound-negative trong tài liệu chưa đọc, phải chuyển sang mô hình B **với
> lý do khoa học được ghi lại**, không phải vì tiện triển khai.
>
> **Điều kiện bổ sung do Phase 51 đặt ra:** Mô hình A chỉ được giữ **với điều kiện** âm tính
> sound được chứng minh trên **biến tóm tắt tối thiểu** \(S[v]=\operatorname{amin}(\mathcal{F}[v])\)
> (biến **duy nhất**, dùng cho **cả hai** chiều), chứ không phải trên tóm tắt
> siêu xấp xỉ. Bản nháp trước đây lấy tóm tắt siêu xấp xỉ làm cơ sở của T1 — điều đó **sai
> chiều**. Kiểm chứng trên DAG ngẫu nhiên (6 000 mẫu, đường đi không rỗng) cho thấy tóm tắt
> **tối đa** vi phạm phép **dương tính** ở **1 809/3 412** trường hợp (53,02 %). Tóm tắt
> **tối thiểu** vi phạm **0** ở cả hai chiều. Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3.

---

## 4. CONTRADICTION C-2 — Hai mô hình cập nhật bị dùng chung một tên

**Mâu thuẫn.** Khung Phase 14 §9.5 nói:

> "Append-only insertion in topological order (the provenance-natural order). Each node's summary is
> computed once at insertion and thereafter immutable."

Nhưng §9.1 lại viết \(V_t \subseteq V_{t+1}\) và \(E_t \subseteq E_{t+1}\), tức cho phép **cả cạnh
mới giữa các đỉnh cũ**.

**Đây là hai mô hình khác nhau về mặt toán học:**

| | **Mô hình U1 — Vertex-append** | **Mô hình U2 — Edge-insert** |
|---|---|---|
| Phép toán | Thêm đỉnh mới \(v\) kèm cạnh vào \(v\) từ các đỉnh đã có | Thêm cạnh \((u,v)\) giữa hai đỉnh đã tồn tại |
| Bảo toàn DAG | Tự động nếu chèn theo thứ tự tôpô | **Không tự động** — phải ràng buộc \(u\) và \(v\): hoặc \(u\) đến được \(v\) theo một đường đi khác, hoặc đường đi mới tạo chu trình |
| Thứ tự chèn | Bắt buộc tôpô | Không bắt buộc |
| Bản chất "append-only" | Đúng nghĩa | Chỉ đúng nghĩa *một phần* — lịch sử cạnh bị sửa |
| Kỹ thuật chuẩn bị | Tóm tắt từ trên xuống dưới, mỗi đỉnh tính một lần | Bảo trì điểm cố định toàn cục; cần xử lý thêm cạnh |

**Vì sao không được đánh đồng:**

- Với **U1**, mọi bổ đề về tính bất biến của tóm tắt theo đỉnh đều dễ hơn, vì tóm tắt của một đỉnh
  chỉ phụ thuộc vào tóm tắt của các đỉnh cha — tức là một hệ thống **chuẩn hóa topologically**, có
  thể quy về một hệ thống điểm cố định trên thứ tự tôpô.
- Với **U2**, điều kiện "tóm tắt bất biến" **không còn đúng** về nguyên tắc: cạnh mới giữa hai
  đỉnh cũ có thể tạo đường đi mới mà tóm tắt của cả hai đỉnh đều đã đóng băng. Đây chính là lớp lỗi
  F-01/F-03 ở dạng tổng quát hơn.
- Công trình gần nhất trong mô hình cập nhật — **SEA 2025** (Bulteau et al., *Incremental Reachability
  Index*) — là **append-only theo nghĩa U1** và làm việc trên **reachability thuần**, không có nhãn.
  Đây là kỳ vọng ban đầu của reviewer (CE-3).

**Xử lý.** Xem `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` §3.

> **U1 (vertex-append theo thứ tự tôpô) được chọn làm mô hình chính.** Lý do: nó khớp với mô hình
> provenance của AI Agent (mỗi bước thực thi là một đỉnh mới), nó khớp với SEA 2025 nên so sánh
> được, và nó giữ được tính bất biến của tóm tắt — điều kiện cần cho T1.
>
> **U2 được giữ như một mô hình mở rộng** và được phát biểu tường minh trong `07_KHUNG_DINH_LY_VA_BO_DE.md`
> (giả định) — không vì dễ�, mà vì một reviewer sẽ hỏi "còn chèn cạnh giữa các đỉnh cũ thì sao?",
> và câu trả lời "chưa xét" là câu trả lời yếu.

---

## 5. REVISE — Baseline phải được điều chỉnh cho mô hình hẹp

Khung Phase 14 §19 liệt kê 6 baseline, trong đó nhiều cái **không hỗ trợ nhãn** và vì vậy không so
sánh được trên cùng ngữ nghĩa truy vấn. Với bài toán hẹp, baseline phải chia thành hai nhóm:

**Nhóm 1 — có hỗ trợ nhãn (so sánh trực tiếp):**

| Baseline | Nguồn | Đặc tính | Có thể chứng nhận âm tính? |
|---|---|---|---|
| DLCR | PVLDB 15(8):1645–1657, 2022 | Động, **đầy đủ**, ràng buộc tập nhãn | Không cần — trả lời chính xác |
| Chen & Singh | ACM TODS 46(2):1–50, 2021 | Tĩnh, **đầy đủ**, ràng buộc tập nhãn | Không cần |
| Landmark | SIGMOD:345–358, 2017 | Tĩnh, một phần, ràng buộc tập nhãn | **Không** — hướng dương tính giả |
| RLC | ICDE 2023, pp. 67–81 | Tĩnh, **đầy đủ**, ràng buộc **nối chuỗi** | Không cần |

**Nhóm 2 — phải điều chỉnh để hỗ trợ nhãn (baseline thích nghi):**

| Baseline gốc | Bản thích nghi cần dựng | Vì sao cần |
|---|---|---|
| DFS/DFS có bộ lọc nhãn | Lọc cạnh theo tập nhãn cho phép, rồi duyệt DFS | Oracle + đường chạy "chính xác nhưng chậm" |
| BFS có giới hạn số bước | Giới hạn chiều sâu \(k\), dừng khi vượt | Baseline rẻ, **âm tính giả** — đo cái giá của việc không bảo đảm soundness |
| Cache kết quả truy vấn | Bảng bộ nhớ `(s,t,P) → đáp án` | Baseline có bộ nhớ, đo được cái giá của bộ nhớ đầy đủ |
| Bộ lọc transitive closure một phần | Chỉ materialise closure cho tập nguồn được chọn | Biến thể của Landmark, tham số bộ nhớ rõ ràng |
| Bitset-based reachability | Chỉ mục dựa trên bitset, ngân sách bộ nhớ theo bit | Đo trần bộ nhớ |
| Lọc tôpô | Loại bỏ cạnh vi phạm thứ tự tôpô trước khi truy vấn | Tối ưu rẻ, áp dụng được cho mọi baseline |
| Chỉ mục riêng cho tập nhãn / chính sách | Một chỉ mục cho mỗi chính sách, dùng lại giữa các truy vấn cùng chính sách | Baseline **trực tiếp cạnh tranh** với thiết kế "chỉ mục theo chính sách" |
| Reachability filter bỏ qua nhãn | Bộ lọc reachability thuần, rồi kiểm tra nhãn sau | Cho thấy chi phí của việc bỏ qua ràng buộc nhãn |

> **Yêu cầu bắt buộc:** mọi baseline nhóm 2 phải được ghi rõ trong báo cáo là **"bản thích nghi do
> chính tác giả cài đặt"**, và phải nêu rõ điều gì đã bị giản lược. Nếu không, so sánh là không
> công bằng và reviewer sẽ chặn.

---

## 6. F-01, F-02, F-03 — Phân loại theo phạm vi mới

| Mã | Mô tả | Còn áp dụng? | Vì sao | Điều kiện tác giả phải giải quyết |
|---|---|---|---|---|
| **F-01** | **Stale frontier** — biên của đồ thị đã biết là cũ, nên truy vấn trả FALSE khi thực ra đã có đường đi mới | **CÒN ÁP DỤNG — nguyên nhân gốc** | Là hệ quả trực tiếp của việc tóm tắt đóng băng khi chèn | Phải chứng minh: mọi đường đi thỏa chính sách sinh ra sau epoch \(\tau(s)\) đều bị phát hiện |
| **F-02** | **Class-merging under-approximation** — gộp lớp nhãn làm thiếu xấp xỉ, tức tóm tắt **không còn là siêu tập** | **CÒN ÁP DỤNG — chí mạng** | Đây là lỗi làm **mất tính soundness**, không chỉ mất độ chính xác. Nếu tóm tắt là *dưới xấp xỉ* thì "không thuộc tóm tắt" **không còn là chứng nhận vắng mặt** | Phải chứng minh: phép join trên antichain giữ được tính siêu xấp xỉ (bổ đề P2/P3) |
| **F-03** | **Stale closure** — bao đóng đã đóng băng không được làm mới | **CÒN ÁP DỤNG — trùng lặp một phần với F-01** | Là biến thể của F-01 ở cấp độ bao đóng thay vì biên | Cần phân biệt rõ với F-01 trong `07_KHUNG_DINH_LY_VA_BO_DE.md` |
| **F-05** | **Tuyên bố hiệu năng không chứng minh được** (P8 "never costs more than brute force") | **CÒN ÁP DỤNG** | Điều kiện P8 sai về mặt toán học | Đã thay bằng điều kiện hòa vốn (break-even) ở Phase 18. Giữ nguyên cách sửa |
| **Semantic dominance** | Quan hệ "chi phối" giữa các đường đi — một đường đi chi phối đường đi khác nếu tập nhãn của nó chứa tập nhãn của kia | **CÒN ÁP DỤNG — và là xương sống** | Chính là quan hệ dùng để dựng antichain. Nếu bỏ nó thì mất cơ chế | Phải chứng minh: hệ quả của nó là tập các đường đi thỏa là **đơn điệu**, và antichain biểu diễn đúng |
| **A3 — tập khả đạt nhỏ** | Giả định tập khả đạt đủ nhỏ để antichain là sub-quadratic | **CHUYỂN ĐỔI — từ giả định thành đối tượng đo** | Với bài toán có ngân sách bộ nhớ, "nhỏ" phải được **đo và tối ưu**, không giả định | Thành **RQ2**: tối ưu tỉ lệ chứng nhận dưới ngân sách bộ nhớ |
| **A6 — gán nhãn sound** | Nhãn cạnh được gán đúng với ngữ nghĩa chính sách | **CÒN ÁP DỤNG — nhưng hạ vai trò** | Với bài toán thuần đồ thị, đây là giả định bên ngoài, không phải thành phần của định lý | T1 phải được phát biểu **tương đối với** tính đầy đủ và tính đúng đắn của nhãn. Tuyên bố phạm vi rõ ràng |
| **A7 — độ trung thực mô hình** | Đồ thị đồ thật với phụ thuộc thật | **CÒN ÁP DỤNG — nhưng chỉ cho instantiation** | Bài toán mới là bài toán đồ thị; độ trung thực chỉ liên quan đến ứng dụng | Nêu ở `13_UNG_DUNG_AI_AGENT_SECURITY.md`, không đưa vào định lý |
| **"Freshness" (`FRESH(s,P)`)** | Vật thể chưa định nghĩa — điều kiện để một kết luận FALSE là hợp lệ | **CÒN ÁP DỤNG — trở thành trung tâm** | Là nơi F-01 và F-03 giao nhau | **Phải được định nghĩa như một vị từ có tên, kiểm tra được, có chi phí nêu rõ** |
| **B-4 — siêu xấp xỉ ≠ tồn tại chỉ mục một phần** | Cảnh báo rằng nguyên tắc thiết kế không đảm bảo sự tồn tại | **CÒN ÁP DỤNG — là ranh giới của toàn bộ đề tài** | Phân biệt "hợp thức hóa" với "tồn tại" là điều kiện để tuyên bố trung thực | Giữ nguyên trong `01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md` |

---

## 7. UNVERIFIED — Những gì chưa được xác minh và không được dùng làm nền

| # | Nội dung | Trạng thái | Hành động |
|---|---|---|---|
| U1 | **Toàn văn Chen & Singh (TODS 2021)** | `ABSTRACT_ONLY` | Tác giả phải đọc qua ACM DL institutional access, hoặc xin luận văn SNU của Najafi qua kênh bình thường của SNU Library. **Không vượt rào JS-gate.** |
| U2 | **Toàn văn IFCA (ICDE 2023)** | `METADATA_ONLY` | Tác giả phải đọc qua IEEE Xplore institutional access (doi `10.1109/icde55515.2023.00172`) |
| U3 | **38 DOI chưa xử lý** trong lượt xác minh lại (359/397) | Chưa hoàn tất | Chạy nốt; **không ghi nhận 397/397** |
| U4 | **2 tạp chí** không đối chiếu được trong SCImago 2025 | `NOT_FOUND_IN_SCIMAGO_2025` | `ACM Transactions on Graph Theory and Applications`; `Journal of Information Security and Cyber Applications` — tra JCR hoặc trang nhà xuất bản |
| U5 | **21 tạp chí Q3/Q4 theo SJR 2025** | SJR đã xác minh; **JCR chưa** | JCR và SJR có thể khác nhau. Cần xác nhận JCR nếu dùng để tuyên bố Q1/Q2 |
| U6 | **Phạm vi bao phủ Q1/Q2** | Chỉ 94/117 tạp chí trong corpus | **Không** tuyên bố khảo sát toàn bộ tạp chí Q1/Q2 |
| U7 | **Hai mô hình truy vấn A/B** | Chưa được phân tích so sánh trong tài liệu cũ | Xử lý ở Phase 34 |
| U8 | **Chi phí bộ nhớ cụ thể** của các cấu trúc ứng viên | Chưa có | Là nội dung của `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md` |
| U9 | **Tính mới sau 06/12/2026** | Chưa có vòng snowballing hệ thống mới | Bắt buộc chạy lại trước khi nộp bài |

---

## 8. Kết luận kiểm toán

| Nhóm | Số mục | Nơi đưa vào bộ khình mới |
|---|---|---|
| **KEEP** | 22 mục | Tái sử dụng nguyên vẹn |
| **REVISE** | 9 mục | Sửa trong bộ khung mới; bản gốc vẫn còn trong Phase 1–32 |
| **REMOVE_FROM_SCOPE** | 2 mục (GAP-04, chiến lược venue 4 nhánh) | Không đưa vào bộ khung mới |
| **UNVERIFIED** | 9 mục | Ghi nhãn trạng thái; không dùng làm nền luận điểm |
| **CONTRADICTION** | 2 mục (C-1 ngữ nghĩa truy vấn, C-2 mô hình cập nhật) | Xử lý tường minh trong `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` |

**Ba kết luận quan trọng nhất của kiểm toán này:**

1. **Khoảng trống nghiên cứu vẫn đứng vững** sau khi ba bài báo quyết định được đọc toàn văn. Bảng
   "bốn chân" của `NOVELTY_VERIFICATION_REPORT.md` §3.1 giữ nguyên: cột "partial" và "sound-negative"
   chỉ đầy ở hàng SARC/APEX.
2. **Hai mâu thuẫn nội bộ (C-1, C-2) phải được giải quyết tường minh trước khi viết bất kỳ định lý
   nào.** Không giải quyết chúng thì mọi định lý về T1 đều mơ hồ.
3. **Phạm vi thu hẹp có chi phí và có lợi ích.** Cái giá: ứng dụng AI Agent không còn là trụ cột
   đóng góp, và phải chứng minh soundness **tương đối**. Lợi ích: bài toán có thể được chứng minh
   sâu, và đây là điều kiện để nhắm Q1.

---

## 9. Nguồn tham khảo nội bộ

- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md`
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md`
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md`
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/COUNTER_EVIDENCE.md`
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/MATHEMATICAL_EQUIVALENCE_MATRIX.csv`
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/ALGORITHM_OVERLAP_MATRIX.csv`
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md`
- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md`
- `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md`
- `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/FINAL_REVIEW.md`
- `14_RESEARCH_STARTER_KIT_VI/` (bộ giáo trình học)
