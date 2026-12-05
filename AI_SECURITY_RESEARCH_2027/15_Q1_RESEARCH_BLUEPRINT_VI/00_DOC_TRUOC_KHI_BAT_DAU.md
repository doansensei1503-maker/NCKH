# TÀI LIỆU ĐỌC TRƯỚC KHI BẮT ĐẦU — Phase 33 (phần mở đầu)

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức, mã định danh giữ nguyên tiếng Anh.
>
> **Đọc file này trước khi bắt đầu bất kỳ công việc nghiên cứu nào.** Nó nói rõ:
> (i) đề tài đang nghiên cứu cái gì, (ii) điều gì **không** được tuyên bố, (iii) tác giả cần đọc
> gì trước, (iv) khi nào thì nên bỏ cuộc.
>
> **Thời gian bắt đầu:** 07/12/2026. **Ngân sách:** 65 tuần × 30 giờ = 1.950 giờ (gồm 195 giờ dự phòng).

---

## 0. Tóm tắt một trang

| Mục | Nội dung |
|---|---|
| **Bài toán** | Chỉ mục khả đạt **một phần**, **có giới hạn bộ nhớ**, **cập nhật tăng dần**, trên **DAG có nhãn cạnh**, có **chứng nhận âm tính sound** cho truy vấn ràng buộc tập nhãn |
| **Ngữ nghĩa truy vấn** | **Mô hình A**: \(\Lambda(\pi) \subseteq S\) — mọi nhãn trên đường đi phải thuộc tập được phép |
| **Mô hình cập nhật** | **U1**: chèn **đỉnh mới** theo thứ tự tôpô, kèm cạnh đi vào đỉnh mới. Không xóa, không đổi nhãn |
| **Ba câu hỏi** | RQ1 chứng nhận âm sound · RQ2 trade-off bộ nhớ–chứng nhận · RQ3 bảo trì tăng dần |
| **Bốn định lý ứng viên** | T1 Soundness · T2 Memory Bound · T3 Incremental Soundness & Complexity · T4 Memory–Certification Trade-off |
| **Đóng góp cốt lõi** | **Điều kiện chứng nhận (`FRESH`)** + bằng chứng tồn tại + đặc trưng trade-off |
| **Ứng dụng** | Runtime Information Flow Monitoring for AI Agents — là **instantiation**, **không** phải trụ cột đóng góp |
| **Trạng thái hiện tại** | Tất cả định lý **PROPOSED / UNPROVEN**. Chưa có kết quả thực nghiệm. Chưa có kết luận Q1 |
| **Việc còn để mở** | 17 file khung + toàn bộ chứng minh + toàn bộ thí nghiệm — **tác giả tự làm** |

> **Cảnh báo quan trọng nhất của toàn bộ bộ khung:**
> **Khoảng trống nghiên cứu đã được kiểm toán ở mức corpus, chưa được kiểm toán ở mức toàn văn
> cho họ BFL.** Việc đọc họ BFL là ưu tiên số một của tháng đầu tiên. Nếu điều kiện soundness
> của họ BFL tương đương điều kiện `FRESH` của đề tài, thì **T1 là kết quả đã biết** và toàn bộ
> kế hoạch chứng minh phải đổi. Xem `07_KHUNG_DINH_LY_VA_BO_DE.md` §3.7 (KC-1) và
> `10_KIEM_TOAN_TINH_MOI.md` §9 (A-1).

---

## 1. Tên đề tài

### 1.1. Tên tiếng Anh (ứng viên, chưa phải tên chính thức)

> **Memory-Bounded Sound Partial Indexing for Incremental Label-Constrained Reachability on Directed
> Acyclic Graphs**

### 1.2. Tên tiếng Việt

> **Nghiên cứu chỉ mục một phần với bộ nhớ giới hạn và bảo đảm tính đúng đắn cho bài toán khả đạt
> ràng buộc nhãn trên đồ thị có hướng không chu trình được cập nhật tăng dần**

### 1.3. Điều kiện để tên trở thành **chính thức**

Tên chỉ được chốt sau khi:

| # | Điều kiện | Mốc kiểm tra |
|---|---|---|
| 1 | Đọc toàn văn họ **BFL** và xác nhận KC-1 (T1 không phải kết quả đã biết) | Tuần 1–3 |
| 2 | Mô hình truy vấn A **vẫn** còn khoảng trống sau Phase 39 | Đã kiểm tra 05/12/2026 — **cần xác nhận lại** trước khi nộp |
| 3 | Có **kết quả thực nghiệm** cho thấy phương pháp vượt D-1 và có lợi thế thực tế | Giữa kỳ |
| 4 | Tác giả chọn được **thuật toán cuối cùng** sau Decision Matrix | Xem `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md` §2 |

> **Không dùng tên "APEX" trong tiêu đề bài báo cho đến khi** có kết quả cụ thể. Tên dự án nội bộ
> (SARC/APEX) có thể giữ để thuận tiện trao đổi.

---

## 2. Những gì đề tài **KHÔNG** là

Đọc mục này trước khi viết bất kỳ đoạn nào. Mỗi dòng là một lỗi đã được ghi nhận trong khung
Phase 1–32 và **không được lặp lại**.

| # | Không phải | Vì sao |
|---|---|---|
| 1 | **Không phải** một hệ thống bảo mật AI toàn diện | Phạm vi đã thu hẹp; ứng dụng chỉ là instantiation |
| 2 | **Không phải** nghiên cứu về tất cả loại prompt injection | Không liên quan bài toán toán học |
| 3 | **Không phải** về huấn luyện LLM hay multi-agent security | Ngoài phạm vi |
| 4 | **Không phải** về fully dynamic graph (có xóa) | Mô hình U1 chỉ append-only |
| 5 | **Không phải** về đồ thị có chu trình tổng quát | DAG là giả định cấu trúc |
| 6 | **Không phải** về mọi ngôn ngữ chính sách nhãn | Chỉ họ chính sách đơn điệu (§3) |
| 7 | **Không phải** nghiên cứu về adaptive indexing tổng quát | Chỉ chọn cấu trúc theo ngân sách cố định |
| 8 | **Không phải** cận dưới cho **toàn bộ** lớp thuật toán đồ thị | Ngoài tầm 1.950 giờ |
| 9 | **Không phải** nghiên cứu dataset độc lập | Dữ liệu là phương án C: lý thuyết + synthetic |
| 10 | **Không phải** "nguyên lý chứng nhận âm tính" mới | Họ BFL đã có — phải trích dẫn |
| 11 | **Không phải** "nguyên lý siêu xấp xỉ bảo toàn" mới | Đó là abstract interpretation — phải trích dẫn |
| 12 | **Không phải** "nghiên cứu đầu tiên về LCR động" | DLCR (2022) đã làm |
| 13 | **Không phải** "nghiên cứu đầu tiên về chỉ mục một phần" | GRAIL (2010) đã làm |
| 14 | **Không phải** "nghiên cứu đầu tiên áp dụng cho AI Agent" | NeuroTaint, PACE, TTP đã làm |
| 15 | **Không phải** nghiên cứu về tất cả loại policy | Chính sách là tham số, không phải đối tượng nghiên cứu |

Danh sách đầy đủ 16 mục: `06_DONG_GOP_KHOA_HOC_COT_LOI.md` §3.

---

## 3. Bối cảnh khoa học — điều mà tác giả phải hiểu trước

### 3.1. Ba sự thật nền

| # | Sự thật | Nguồn | Hệ quả cho đề tài |
|---|---|---|---|
| **F1** | Tỉ lệ khả đạt trong đồ thị thực rất thấp → *"most queries are likely to return False"* | CSUR 2025/2026 §5.1 — **nguyên văn, phát biểu hai lần** | Chứng nhận âm tính là **trường hợp thú vị**, không phải trường hợp hiếm |
| **F2** | Ngành đã tự nói: *"Designing partial indexes without false negatives for dynamic graphs remains an open challenge"* | CSUR §5.1 — **nguyên văn** | Khoảng trống **không** do đề tài tuyên bố; do ngành phát biểu |
| **F3** | SEA 2025 tự nhận chỉ mục của họ *"not competitive with recent indexing algorithms"*, phụ thuộc mạnh vào độ rộng đồ thị | Toàn văn SEA 2025, abstract — **nguyên văn** | Ngân sách bộ nhớ là **hướng đúng**, không phải lựa chọn tùy tiện |

### 3.2. Bảng định vị — đọc để hiểu vì sao đề tài tồn tại

| Công trình | Nhãn | Động | Một phần | Âm tính sound | Ngân sách bộ nhớ là tham số |
|---|---|---|---|---|---|
| Chen & Singh, TODS 2021 | ✓ | ✗ | ✗ | n/a (đầy đủ) | ✗ |
| RLC, ICDE 2023 | ✓ (nối chuỗi) | ✗ | ✗ | n/a (đầy đủ) | ✗ |
| DLCR, PVLDB 2022 | ✓ | ✓ | ✗ | n/a (đầy đủ) | ✗ |
| Landmark, SIGMOD 2017 | ✓ | ✗ | ✓ | ✗ (dương tính giả) | một phần |
| GRAIL, PVLDB 2010 | ✗ | ✗ | ✓ | ✗ | ✗ |
| IFCA, ICDE 2023 | ✗ | ✓ | n/a | n/a | ✗ |
| SEA 2025 | ✗ | ✓ | ✗ | n/a (đầy đủ) | ✓ |
| TTP, Zenodo 2026 | ✗ | ✓ | ✗ | ✗ | ✓ (nhưng dương tính giả) |
| **ĐỀ TÀI NÀY** | **✓** | **✓** | **✓** | **✓** | **✓** |

**Đọc cột "Âm tính sound" và "Ngân sách bộ nhớ là tham số".** Đó là hai ô trống mà đề tài nhắm tới.
Nhưng đồng thời: hai ô trống **không tự động** là đóng góp — xem `06_DONG_GOP_KHOA_HOC_COT_LOI.md` §1.

### 3.3. Sự thật phải nói thẳng về DLCR

DLCR (2022) đã cho thấy chỉ mục **đầy đủ** thắng chỉ mục **một phần** (Landmark) trên cùng bài
toán LCR — *"P2H+ has smaller index and better query performance"*. Vì vậy:

> **Lập luận của đề tài KHÔNG PHẢI là "một phần tốt hơn đầy đủ".**
> Lập luận là: **một phần sound đủ dùng dưới ngân sách bộ nhớ mà DLCR không vượt được.**

Đây là lập luận **hẹp hơn nhiều** và **khó hơn nhiều**, nhưng là lập luận **đúng**.

### 3.4. Sự thật phải nói thẳng về TTP

TTP (Byrd 2026) — công trình gần nhất trong cộng đồng AI-agent security — dùng Bloom filter cho
provenance summary: *"trading exactness for bounded space"*. Tức là **chấp nhận dương tính giả**.

> **Đây là cơ hội định vị mạnh nhất của đề tài:** các giải pháp taint-tracking thực hành chấp nhận
> dương tính giả để giữ bộ nhớ có giới hạn; đề tài cho thấy trong lớp bài toán reachability trên DAG,
> có thể đạt **âm tính sound** với bộ nhớ có giới hạn — **đảo chiều ưu tiên bảo đảm**.
>
> **Điều kiện:** lập luận này chỉ đứng vững **sau khi T1 được chứng minh**. Nếu không, TTP đúng và
> đề tài sai.

---

## 4. Kiến thức nền tảng cần có trước khi nghiên cứu

| # | Kiến thức | Mức cần | Nơi học |
|---|---|---|---|
| K1 | Đồ thị có hướng, thứ tự tôpô, bao đóng bắc cầu | Thành thạo | `14_RESEARCH_STARTER_KIT_VI/05_NEN_TANG_TOAN_HOC.md` |
| K2 | **Lattice, antichain, join, tính đơn điệu** | Thành thạo | `05_NEN_TANG_TOAN_HOC.md` + giáo trình tự học |
| K3 | **Định lý Sperner** (giới hạn kích thước antichain) | Biết + biết chứng minh | Sẽ cần cho P9 |
| K4 | **Abstract interpretation / conservative data-flow** | Biết khái niệm + đọc được chứng minh | Bắt buộc trích dẫn |
| K5 | Phân tích độ phức tạp **amortised** với hàm tiềm năng | Có | Sẽ cần cho T3 |
| K6 | Cấu trúc dữ liệu: bitset, trie, cây bao phủ, 2-hop labeling | Biết | `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` |
| K7 | **Quy trình đọc toàn văn khoa học** + trích dẫn chính xác | Thành thạo | `16_HUONG_DAN_TU_NGHIEN_CUU.md` |
| K8 | Thiết kế thí nghiệm: workload, baseline, CI, tái lập | Có | `12_PHUONG_PHAP_THUC_NGHIEM.md` |
| K9 | Provenance, taint tracking, AI agent threat model | Biết | `14_.../06_NEN_TANG_AI_SECURITY.md` |

> **Ưu tiên tháng 1 không phải học K2–K6, mà là đọc BFL (xem §5).** Kiến thức nền tảng có thể học
> song song và đều có trong bộ starter kit.

---

## 5. Những gì phải đọc TRƯỚC khi viết bất kỳ thứ gì

### 5.1. Ưu tiên tuyệt đối — tháng 1

| # | Đọc | Giờ | Câu hỏi phải trả lời | Nếu trả lời bất lợi |
|---|---|---|---|---|
| **1** | **Họ BFL** — điều kiện soundness | **4–6** | Điều kiện soundness của BFL có **tương đương** `FRESH` không? (KC-1) | T1 có thể là kết quả đã biết → **đổi hướng** |
| **2** | **SEA 2025** — phân tích chi phí cập nhật | **3–4** | Kỹ thuật phân tích của họ chuyển được nguyên vẹn sang trường hợp có nhãn? | T3 là kết quả đã biết → **giảm mục tiêu** |
| **3** | **DLCR §4.1.6** | **2–3** | Vì sao Landmark không thể âm tính sound? | Nhu cầu làm rõ hơn về ranh giới bài toán |
| **4** | **Landmark** (SIGMOD 2017) | **2** | Cơ chế một phần + nhãn | Cần cho Hướng A |
| **5** | **CSUR §5.1** — đọc lại | **0.5** | Xác nhận phát biểu khoảng trống | — |
| **6** | **IFCA** (ICDE 2023) | **2** | Vì sao động + thuần không lấp được khoảng trống? | — |
| | | **≈14–16** | | |

> **Đọc BFL TRƯỚC khi viết oracle.** Nếu KC-1 cho thấy T1 là kết quả đã biết, kế hoạch chứng minh
> phải đổi và viết oracle trước sẽ lãng phí thời gian.

### 5.2. Ưu tiên thứ hai — tháng 2–3

| # | Đọc | Giờ | Mục đích |
|---|---|---|---|
| 7 | Chen & Singh (TODS 2021) qua ACM DL institutional access | 3–4 | Đóng UNVERIFIED #1; hiểu nén closure thành interval |
| 8 | IFCA qua IEEE Xplore | 2 | Đóng UNVERIFIED #2 |
| 9 | **Họ GRAIL** — cây bao phủ + antichain | 2–3 | Nền cho Hướng D; hiểu âm tính giả |
| 10 | RLC (ICDE 2023) — minimum repeat / kernel | 2–3 | Tiền lệ nén cho Hướng C |
| 11 | P2H+ (PVLDB 2020) | 2 | Baseline 2-hop đầy đủ |
| 12 | **TTP §5.2** — bốn đòn bẵy | 1.5 | Định vị cạnh tranh |

### 5.3. Ưu tiên thứ ba — trước khi nộp bài

| # | Đọc/việc | Giờ | Mục đích |
|---|---|---|---|
| 13 | **Vòng snowballing mới** (backward + forward) trên corpus 900 bài | 6–8 | Bắt bài 2026 mà corpus cũ bỏ sót |
| 14 | Semantic Scholar / OpenAlex — "sound negative reachability" 2026 | 2 | Bắt bài mới nhất |
| 15 | Xác minh mã nguồn các baseline | 3 | Quyết định khả thi phần đánh giá |

---

## 6. Bản đồ bộ khung

```
15_Q1_RESEARCH_BLUEPRINT_VI/
├── 00_DOC_TRUOC_KHI_BAT_DAU.md        ← BẠN ĐANG ĐỌC
├── 01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md   Phase 33 — kiểm toán & phân loại
├── 02_PHAM_VI_VA_GIOI_HAN.md         Phase 33/34 — phạm vi & giới hạn
├── 03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md  Phase 34 — phát biểu bài toán
├── 04_CAU_HOI_NGHIEN_CUU.md           Phase 35 — RQ1/RQ2/RQ3
├── 05_GIA_THUYET_KHOA_HOC.md          Phase 35 — H1-*/H2-*/H3-*
├── 06_DONG_GOP_KHOA_HOC_COT_LOI.md    Phase 36 — 3 mức đóng góp + 16 tuyên bố cấm
├── 07_KHUNG_DINH_LY_VA_BO_DE.md       Phase 37 — T1–T4 + P1–P17
├── 08_MO_HINH_TOI_UU_HOA.md           Phase 38 — bộ nhớ, chi phí, đường biên
├── 09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md Phase 40 — 6 hướng + Decision Matrix
├── 10_KIEM_TOAN_TINH_MOI.md           Phase 39 — kiểm toán novelty
├── 11_MA_TRAN_SO_SANH_CONG_TRINH_TRUOC.csv
├── 12_PHUONG_PHAP_THUC_NGHIEM.md      Phase 42 — protocol
├── 13_UNG_DUNG_AI_AGENT_SECURITY.md   Phase 43 — instantiation
├── 14_SAN_PHAM_DONG_GOP_CONG_DONG.md  Phase 44 — 8 sản phẩm
├── 15_CHIEN_LUOC_CONG_BO_Q1.md        Phase 45 — venue + quartile
├── 16_PHAN_BIEN_KHOA_HOC_GIA_LAP.md   Phase 45 — 3 reviewer
├── 17_RUI_RO_VA_GO_NO_GO.md           Phase 46 — tiêu chí + dự phòng
├── 18_LIEN_KET_VOI_ROADMAP_1950_GIO.md Phase 47 — đồng bộ lộ trình
├── 19_CONG_VIEC_TAC_GIA_PHAI_TU_NGHIEN_CUU.md
├── 20_CAU_HOI_KHOA_HOC_CHUA_CO_LOI_GIAI.md
├── 21_DANH_MUC_TAI_LIEU_DA_XAC_MINH.md
├── FINAL_Q1_RESEARCH_BLUEPRINT_VI.md
├── EXECUTION_STATUS_VI.md
└── README.md
```

---

## 7. Nguyên tắc làm việc

| # | Nguyên tắc | Lý do |
|---|---|---|
| 1 | **Không tuyên bố điều chưa kiểm chứng** | Mỗi tuyên bố phải gắn nhãn: VERIFIED FACT / ESTABLISHED PRIOR ART / RESEARCH HYPOTHESIS / PROPOSED DESIGN / OPEN QUESTION / UNVERIFIED CLAIM / REFUTED CLAIM |
| 2 | **Không viết bằng chứng thay tác giả** | Chứng minh định lý là công việc của tác giả |
| 3 | **Không chạy thực nghiệm khoa học thay tác giả** | Tài liệu này **thiết kế** phương pháp, không **thực hiện** |
| 4 | **Không tạo số liệu, biểu đồ hay kết quả giả** | Vi phạm liêm chính học thuật |
| 5 | **Mọi phát biểu định lý phải kèm "điều kiện để có ý nghĩa khoa học"** | Tránh chứng minh lại điều đã biết |
| 6 | **Mọi bảng kết quả tương lai phải có dòng D-1** | Chỉ mục trả `UNKNOWN` luôn — mốc so sánh bắt buộc |
| 7 | **Ghi rõ giới hạn bằng chứng** | "ABSTRACT_ONLY" phải được ghi ở mọi nơi liên quan |
| 8 | **Không dùng kết quả tìm kiếm rỗng làm bằng chứng tuyệt đối** | CE-9: 7 bài bị bỏ sót bởi tra cứu theo tên |

---

## 8. Khi nào nên bỏ cuộc hoặc đổi hướng

**Không để dự án tiếp tục vô hạn chỉ vì đã đầu tư thời gian.** Tiêu chí cụ thể ở
`17_RUI_RO_VA_GO_NO_GO.md`. Tóm tắt:

| Tình huống | Hành động |
|---|---|
| Đọc BFL cho thấy T1 tương đương điều kiện đã biết | **Đổi đóng góp lõi** sang đặc trưng trade-off + điều kiện chứng nhận như một *đặc tả* (nhánh D-D) |
| Không tồn tại chỉ mục sound dưới ngân sách B (RB-1.1) | **Kết quả âm có giá trị** — đặc trưng cái giá của bảo đảm soundness (nhánh D-C) |
| Đường biên phụ thuộc hoàn toàn artefact của một cấu trúc (RB-2.1) | Chuyển sang **đặc trưng theo cấu trúc** — một bài khác, vẫn có chiều sâu |
| Chi phí cập nhật bất khả chấp nhận (RB-3.2) | Chuyển sang **chỉ mục theo chính sách** — thu hẹp mô hình workload |
| Phase 39 phát hiện công trình lấp khoảng trống (RB-1.2) | **Thu hẹp mô hình truy vấn sang B** (chứa nhãn bắt buộc) — ghi lý do khoa học |

> **Điều duy nhất không chấp nhận được là "không xác định"** — tức là không trả lời câu hỏi.

---

## 9. Checklist 30 ngày đầu

| # | Việc | Giờ | Sản phẩm |
|---|---|---|---|
| 1 | Đọc **họ BFL** (điều kiện soundness) | 4–6 | Ghi chú KC-1 trong `07_...` §3.7 |
| 2 | Đọc **SEA 2025** đầy đủ | 3–4 | Ghi chú đối chiếu T3 trong `07_...` §5.7 |
| 3 | Đọc DLCR §4.1.6 | 2–3 | Ghi chú ranh giới bài toán |
| 4 | Đọc Landmark | 2 | Ghi chú Hướng A |
| 5 | Đọc lại CSUR §5.1 | 0.5 | Xác nhận khoảng trống |
| 6 | Đọc IFCA | 2 | Ghi chú Hướng E |
| 7 | **Quyết định Go/No-Go sơ bộ** | 1 | Bản ghi trong `EXECUTION_STATUS_VI.md` |
| 8 | Viết **oracle** (DFS lọc nhãn) — bản đơn giản nhất | 6–8 | Mã + kiểm thử đơn vị |
| 9 | Viết **oracle thứ hai** (độc lập) để đối chiếu | 4–6 | Hai oracle cho cùng kết quả |
| 10 | Viết **harness vi phạm** (3 chiều) | 6–8 | Harness bắt được lỗi cố ý |
| 11 | Học **lattice / antichain** đủ dùng | 6–8 | Ghi chú P1/P2/P3 |
| 12 | Viết **bản nháp phát biểu bài toán** | 3–4 | 1 trang, đọc được bởi người ngoài |
| 13 | Dựng **generator đồ thị** tối thiểu | 5–7 | Đồ thị ngẫu nhiên có nhãn |
| 14 | Đọc Chen & Singh (ACM DL) | 3–4 | Đóng UNVERIFIED #1 |
| 15 | Đọc GRAIL | 2–3 | Nền Hướng D |
| 16 | Chốt **ngân sách bộ nhớ** cho thí nghiệm đầu tiên | 1 | Bảng tham số |
| 17 | Viết **bản nháp `FRESH`** (định nghĩa + kiểm tra được) | 6–8 | Định nghĩa hình thức |
| 18 | Kiểm tra `FRESH` có đạt ba yêu cầu §1.4 của RQ1 không | 2 | Ghi chú P5 |
| 19 | Thử **chứng minh P2** (hoặc tìm phản ví dụ) | 8–12 | Bản nháp chứng minh |
| 20 | Viết **harness kiểm tra P3** (hoán vị thứ tự cha) | 2–3 | Test |
| 21 | **Cập nhật** `EXECUTION_STATUS_VI.md` | 0.5 | Checkpoint |
| 22 | Đọc RLC §nén | 2–3 | Nền Hướng C |
| 23 | Đọc P2H+ | 2 | Baseline 2-hop |
| 24 | Đọc TTP §5.2 | 1.5 | Định vị |
| 25 | Thiết kế **workload** thử nghiệm đầu tiên | 4–6 | Đặc tả workload |
| 26 | Viết **đặc tả metric** cuối cùng (16 cột) | 1 | Bảng §7.1 của `08_...` |
| 27 | Thiết kế **phản ví dụ CE-1..CE-3** | 4–6 | Đồ thị phản ví dụ |
| 28 | Cài **bitset baseline** + **topological filter** | 4–6 | Mã |
| 29 | Chốt **hướng ứng viên chính** sau Decision Matrix | 2 | Ghi chú §2.3 của `09_...` |
| 30 | **Cập nhật** roadmap với ước lượng thực tế | 1 | `18_...` cập nhật |
| | | **≈105–125** | |

> Con số trên là **ước lượng**, không phải cam kết. Nếu vượt 125 giờ trong tháng đầu mà chưa có
> oracle chạy được, hãy cắt phần đọc tuỳ chọn — nhưng **không** cắt mục 1–2 và 8–10.

---

## 10. Mười câu hỏi tác giả phải trả lời trong 30 ngày đầu

| # | Câu hỏi | Nếu trả lời "không" |
|---|---|---|
| 1 | Điều kiện soundness của BFL có tương đương `FRESH` không? | → Đổi đóng góp lõi |
| 2 | Có thể viết một `FRESH` kiểm tra được trong thời gian con không? | → RQ1 chỉ đạt một phần |
| 3 | Join trên antichain có bảo toàn tính siêu xấp xỉ không (P2)? | → T1 không chứng minh được |
| 4 | Bổ đề P2 có đúng với chính sách không đóng dưới hợp không? | → Phải giới hạn họ chính sách |
| 5 | Hai oracle độc lập có cho cùng kết quả không? | → Không thể tin đo được |
| 6 | Harness có bắt được lỗi cố ý không? | → Không có bằng chứng |
| 7 | Chi phí `FRESH` có nhỏ hơn chi phí fallback không? | → `CR^+` mất ý nghĩa |
| 8 | Có tồn tại lớp đồ thị mà trade-off bộ nhớ–chứng nhận **thú vị** không? | → RQ2 rỗng |
| 9 | Mã nguồn baseline nào cài được trong ngân sách? | → Phải giảm phạm vi so sánh |
| 10 | Có còn giữ được 1.950 giờ cho lý thuyết sau phần đọc + hạ tầng không? | → Điều chỉnh roadmap |

---

## 11. Nguồn tham khảo

**Nguồn nội bộ:**
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` §6–§18
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md`
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` §7 (tuyên bố cấm)
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/06_DONG_GOP_KHOA_HOC_COT_LOI.md`

**Tài liệu tham khảo đã xác minh:**
- CSUR 2025/2026 Reachability Indexing Survey — DOI `10.1145/3776737` — §5.1 — **FULL_TEXT (archived)**
- Chen, Y., Singh, G. ACM TODS 46(2):1–50, 2021 — DOI `10.1145/3451159` — **ABSTRACT_ONLY**
- Zhang, C., Bonifati, A., Kapp, H., Haprian, V. I., Lozi, J.-P. ICDE 2023, pp. 67–81 — DOI `10.1109/icde55515.2023.00013` — **FULL_TEXT_READ**
- Byrd, A. Zenodo preprint 2026 — DOI `10.5281/zenodo.20793383` — **FULL_TEXT_READ**
- DLCR, PVLDB 15(8):1645–1657, 2022 — DOI `10.14778/3529337.3529348` — **FULL_TEXT_READ**
- Bulteau, L., David, P.-Y., Horn, F., Tran-Girard, E. SEA 2025 — DOI `10.4230/LIPIcs.SEA.2025.9` — **FULL_TEXT_READ**
- Landmark Indexing, SIGMOD:345–358, 2017 — DOI `10.1145/3035918.3035955` — **METADATA_ONLY**
- GRAIL, PVLDB 3(1–2):32–41, 2010 — DOI `10.14778/1920841.1920879`
