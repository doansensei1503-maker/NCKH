# CÂU HỎI KHOA HỌC CHƯA CÓ LỜI GIẢI — Phase 48

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức giữ nguyên tiếng Anh.
>
> ## ⚠ PHÂN LOẠI BẮT BUỘC
>
> Mỗi câu hỏi dưới đây mang **một** nhãn trạng thái. Không câu nào được để trống, và không
> câu nào được dùng nhãn không đúng.
>
> | Nhãn | Nghĩa |
> |---|---|
> | **VERIFIED FACT** | Đã xác minh từ tài liệu gốc, có thể trích dẫn |
> | **ESTABLISHED PRIOR ART** | Đã có công trình công bố giải quyết |
> | **RESEARCH HYPOTHESIS** | Giả thuyết của đề tài — **chưa** kiểm chứng |
> | **PROPOSED DESIGN** | Thiết kế đề xuất — **chưa** hiện thực |
> | **OPEN QUESTION** | Câu hỏi còn bỏ ngỏ trong lĩnh vực |
> | **UNVERIFIED CLAIM** | Được tuyên bố nhưng **chưa** xác minh |
> | **REFUTED CLAIM** | Đã bị bác bỏ bằng bằng chứng |

---

# PHẦN A — CÂU HỎI CỐT LÕI CỦA ĐỀ TÀI (OPEN QUESTION)

Đây là những câu hỏi mà nếu trả lời được, **đề tài hoàn thành**.

## Q-01 — Chế độ sound-partial có tồn tại dưới ràng buộc nhãn Mô hình A?

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **OPEN QUESTION** |
| 2 | **Bằng chứng hiện có** | CSUR §5.1 (ACM Computing Surveys 2025/2026): *"Designing partial indexes without false negatives for dynamic graphs remains an open challenge"* — **AUTHOR_CONFIRMED** |
| 3 | **Khoảng trống** | GAP-01 trong `OPEN_PROBLEMS.md` |
| 4 | **Rủi ro** | TODS 2021 có thể đã trả lời → K1/K6 |
| 5 | **Cách trả lời** | Chứng minh T1 + hiện thực + đo FNR = 0 |
| 6 | **Nếu câu trả lời là "không"** | Đó là **kết quả âm có giá trị** (nhánh D-C) |

## Q-02 — Đặc trưng biên bộ nhớ–khả năng chứng nhận \(\mathcal{F}(B)\) trông như thế nào?

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **OPEN QUESTION** |
| 2 | **Khoảng trống** | GAP-02 |
| 3 | **Vì sao khó** | Cần định nghĩa "tóm tắt tối thiểu" — tức chứng minh tính **duy nhất** của antichain trong một lớp |
| 4 | **Cách trả lời** | Định nghĩa \(\mathcal{F}(B)\) + quét ngân sách + so sánh cấu trúc |
| 5 | **Rủi ro** | K7 — đường cong không ổn định |

## Q-03 — Điều kiện chứng nhận nào vừa **có nghĩa** vừa **kiểm tra được**?

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **OPEN QUESTION** |
| 2 | **Ứng viên** | `FRESH(s, P, t, log)` — điều kiện trong `03_...` §5 |
| 3 | **Khoảng trống** | GAP-09 — chưa có hình thức hóa "absence certificate" với độ rộng bất biến |
| 4 | **Cách trả lời** | Chứng minh tính đầy đủ (completeness) của điều kiện + tính hiệu quả |
| 5 | **Rủi ro** | Điều kiện hoặc quá yếu (không chứng nhận được gì) hoặc quá mạnh (không kiểm tra được) |

## Q-04 — Chi phí cập nhật có thể là **amortised** dưới ràng buộc soundness không?

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **OPEN QUESTION** |
| 2 | **Khoảng trống** | GAP-03 |
| 3 | **Gợi ý từ công trình** | SEA 2025: dữ liệu gắn với đỉnh là **bất biến** → *"guaranteeing that queries are answered properly even if new nodes are inserted while the query is processed"* — đây là **gợi ý** mạnh rằng soundness dưới append-only là khả thi |
| 4 | **Cách trả lời** | Phân tích khấu hao + đo |
| 5 | **Rủi ro** | R-N-02 — nếu U1 quá dễ thì không có gì để phân tích |

## Q-05 — Mô hình cập nhật U2 (chèn cạnh giữa đỉnh đã tồn tại) có giữ được soundness không?

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **OPEN QUESTION** (mở rộng tùy chọn) |
| 2 | **Vì sao đáng hỏi** | U1 là **append-only theo đỉnh** — chèn cạnh giữa hai đỉnh cũ phá vỡ tính bất biến của tóm tắt |
| 3 | **Cách trả lời** | Cơ chế vô hiệu hoá chứng nhận theo "đuôi chèn" + phân tích chi phí vô hiệu hoá |
| 4 | **Phạm vi** | **Ngoài phạm vi chính** của đề tài — nhưng là **kết quả mở rộng tự nhiên** |

---

# PHẦN B — CÂU HỎI MỞ TRONG AI AGENT SECURITY

## Q-06 — Có thể chứng nhận "không có luồng dữ liệu nhạy cảm" một cách **chính xác** trong runtime agent không?

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **OPEN QUESTION** |
| 2 | **Khoảng trống** | GAP-04 — HYBRID (4 thuộc tính đã xác minh; **liên kết** là suy luận) |
| 3 | **Đối thủ trực tiếp** | NeuroTaint (LLM judge nhị phân), TTP (tracker dựa recall), PACE (enforcement nhị phân) |
| 4 | **Điểm khác biệt cốt lõi** | Trả lời **ba giá trị**, có thể **chứng nhận** âm, và **FNR = 0** |
| 5 | **Rủi ro** | TTP chưa đọc toàn văn → K2 |
| 6 | **Giới hạn** | Chỉ chứng minh **graph-level soundness** — không phải an toàn hệ thống |

## Q-07 — Bao nhiêu thông tin provenance là **đủ** để dựng đồ thị nhân quả đáng tin?

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **OPEN QUESTION** |
| 2 | **Khoảng trống** | GAP-05 |
| 3 | **Cơ sở** | R7 (phụ thuộc nhân quả đáng tin) — *trajectory ghi thứ tự thời gian, không phải luồng dữ liệu* |
| 4 | **Hệ quả** | Không thể suy ra nhân quả từ trajectory → phải thu ở **thời điểm thực thi** |
| 5 | **Rủi ro** | K5, U3 |
| 6 | **Phương án** | Generator tổng hợp + instrumentation có kiểm soát (cap 2 tuần) |

## Q-08 — Metric nào đo được **chất lượng chứng nhận** của một runtime guard?

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **OPEN QUESTION** |
| 2 | **Khoảng trống** | GAP-06 |
| 3 | **Điểm phải nói thẳng** | **KHÔNG** phải khái niệm mới — là sự **tổng quát hoá** của traversal-avoidance ratio (CSUR §5.1). Đóng góp là **hiện thực hoá + chuẩn hoá** |
| 4 | **Điều kiện thành công** | Metric phải **đo đúng** cái nó tuyên bố, và phải có **quy ước kế toán bộ nhớ** cụ thể |

---

# PHẦN C — CÂU HỎI LÝ THUYẾT NỀN (không phụ thuộc đề tài)

Đây là những câu hỏi mà bài báo của đề tài phải **trả lời một phần** — và việc không trả lời sẽ bị reviewer chỉ ra.

## Q-09 — Chi phí của chứng nhận âm sound tăng như thế nào theo độ phức tạp nhãn?

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **OPEN QUESTION** |
| 2 | **Khoảng trống** | GAP-08 |
| 3 | **Công trình liên quan** | DLCR (alternation), Landmark (label filter), ICDE 2023 (recursive label concatenation) |
| 4 | **Câu hỏi cụ thể** | *Cần ngôn ngữ nhãn phức tạp đến đâu để một chỉ mục sound-partial tồn tại?* |
| 5 | **Rủi ro** | **Trùng lặp với lĩnh vực ngôn ngữ đường đi** — xem R2-4 |

## Q-10 — Có tồn tại một chỉ mục sound-partial **dưới bậc hai** cho reachability có nhãn trên DAG?

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **OPEN QUESTION** |
| 2 | **Khoảng trống** | GAP-02 |
| 3 | **Bằng chứng hiện có** | Mọi chỉ mục sound trong corpus đều **đầy đủ** hoặc \(O(|V||E|)\) không gian (DLCR, SEA 2025, họ BFL) |
| 4 | **Phân biệt** | BFL đã có lập luận "tập reachable mỗi nút nhỏ trong thực tế" cho reachability thuần — **lập luận đó không tự động chuyển** sang trường hợp có nhãn |
| 5 | **Câu hỏi con** | *Nếu có, thì bao nhiêu? Nếu không, tại sao?* |

## Q-11 — Vì sao các chỉ mục partial hiện có đều hướng về **false positive** thay vì **false negative**?

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **OPEN QUESTION** |
| 2 | **Bằng chứng hiện có** | CSUR §5.1 nêu rõ sở thích thiết kế này — **ESTABLISHED PRIOR ART** (về *mô tả*), **OPEN QUESTION** (về *lý do*) |
| 3 | **Câu hỏi** | *Là do đánh đổi không gian, hay do khó bảo trì dưới cập nhật?* |
| 4 | **Vì sao quan trọng** | Trả lời câu này giúp đóng góp của đề tài **có bối cảnh** thay vì trông như ngẫu nhiên |

## Q-12 — Có tồn tại cách đo **duy nhất** "tóm tắt nhỏ nhất" cho reachability có nhãn không?

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **OPEN QUESTION** |
| 2 | **Vì sao quan trọng** | Nếu **không** có, thì \(\mathcal{F}(B)\) không định nghĩa được → K7 |
| 3 | **Cách trả lời** | Chứng minh tính duy nhất của antichain trong một lớp cụ thể |
| 4 | **Ghi chú** | Đây là câu hỏi **kỹ thuật nhất** của đề tài và là nơi mà một tác giả đơn độc có thể đóng góp thật sự |

---

# PHẦN D — CÂU HỎI PHƯƠNG PHÁP VÀ HẠ TẦNG

## Q-13 — Làm sao kiểm chứng soundness của một chỉ mục **một phần** mà không đánh đổi tính độc lập?

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **OPEN QUESTION** |
| 2 | **Khoảng trống** | GAP-07 |
| 3 | **Hiện trạng** | Mỗi bài tự kiểm tra ad-hoc; **không** có harness tái sử dụng |
| 4 | **Cách trả lời** | Oracle độc lập + harness kiểm tra bất biến + thư viện lỗi cố ý |
| 5 | **Ghi chú** | Workspace đã phát hiện F-01/F-02/F-03 → bằng chứng harness **có giá trị** |

## Q-14 — Thế nào là so sánh **công bằng** khi baseline do tác giả tự cài?

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **OPEN QUESTION** (phương pháp luận) |
| 2 | **Tình huống** | Tác giả của bài mới không có mã gốc của DLCR/SEA 2025/Landmark |
| 3 | **Rủi ro** | R-T-07, R3-2 |
| 4 | **Hướng** | (a) Công bố mã nguồn baseline; (b) Báo cáo nỗ lực cài đặt; (c) **Thu hẹp** tuyên bố so sánh; (d) Chạy ≥1 bản gốc nếu có |

## Q-15 — Có thể đo **độ nhạy** của một kết quả thực nghiệm về đồ thị chỉ với dữ liệu tổng hợp?

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **OPEN QUESTION** |
| 2 | **Cơ sở** | R-D-03, R-V-06 |
| 3 | **Cách trả lời** | Chỉ số **fidelity** giữa đồ thị tổng hợp và đồ thị tác tử thật; hoặc **đe dọa độ tin cậy** (threat to validity) |
| 4 | **Chuẩn bị** | `13_...` §8 (AL-1..AL-8) đã ghi sẵn |

---

# PHẦN E — TUYÊN BỐ ĐÃ BỊ BÁC BỎ (REFUTED CLAIM)

> **Phần này tồn tại để chống lặp lại sai lầm.** Mỗi mục là một tuyên bố **đã bị bác bỏ** —
> và vì sao.

## R-01 — "Model A và Model B tương đương"

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **REFUTED CLAIM** |
| 2 | **Tuyên bố gốc** | Hai cách định nghĩa ràng buộc nhãn được coi là tương đương |
| 3 | **Bác bỏ** | Mâu thuẫn C-1 trong `01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md` |
| 4 | **Phân biệt** | Model A: mọi nhãn trên đường đi ∈ tập cho phép. Model B: đường đi phải chứa **đủ** tập nhãn bắt buộc |
| 5 | **Hệ quả** | Model B yêu cầu theo dõi *tập* nhãn đã đi qua — khó hơn nhiều; phải ghi rõ trong bài |

## R-02 — "Chèn đỉnh theo tôpô và chèn cạnh giữa đỉnh cũ là tương đương"

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **REFUTED CLAIM** |
| 2 | **Tuyên bố gốc** | Hai mô hình cập nhật được đánh đồng |
| 3 | **Bác bỏ** | Mâu thuẫn C-2 trong `01_...` |
| 4 | **Hệ quả** | U1 giữ được tính bất biến của tóm tắt; U2 phá vỡ nó → cơ chế vô hiệu hoá chứng nhận phức tạp hơn nhiều |

## R-03 — "Bộ chỉ số thống kê đã đủ để bảo vệ tính đúng đắn"

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **REFUTED CLAIM** |
| 2 | **Bác bỏ** | R-T-02: **một** âm tính giả làm mất hiệu lực của mọi metric khác |
| 3 | **Bài học** | \(\mathrm{FNR} = 0\) là **điều kiện tiên quyết**, không phải một metric trong số nhiều |

## R-04 — "Traversal-avoidance ratio là metric mới"

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **REFUTED CLAIM** |
| 2 | **Bác bỏ** | GAP-06 ghi rõ: đây là khái niệm **đã có** (CSUR §5.1) |
| 3 | **Hệ quả** | Bài báo **phải nói thẳng** điều này — đóng góp là hiện thực hoá + chuẩn hoá |

## R-05 — "Không có chỉ mục partial nào động với nhãn và chứng nhận âm"

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **UNVERIFIED CLAIM** (không phải REFUTED — chưa biết) |
| 2 | **Vì sao** | Có nguồn AUTHOR_CONFIRMED (CSUR §5.1) nhưng **5** bài quyết định chưa đọc toàn văn |
| 3 | **Cách nâng lên VERIFIED** | Đọc TODS 2021 + ICDE 2023 + TTP + M2HL; nếu không bài nào khớp → VERIFIED (với phạm vi) |
| 4 | **Cách hạ** | Nếu một bài khớp → tuyên bố bị bác bỏ → pivot |

## R-06 — "APEX nhanh hơn DLCR"

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **REFUTED CLAIM** (chưa đo) |
| 2 | **Bác bỏ** | R-I-04, R-V-01, R-V-03, R-V-06 — tuyên bố chưa đo, chưa có phạm vi, chưa có CI, chưa có trường hợp thua |
| 3 | **Cách viết đúng** | Xem `14_.../16_...` §C, bài tập 13.3 |

---

# PHẦN F — TUYÊN BỐ CHƯA XÁC MINH (UNVERIFIED CLAIM)

| # | Mã | Tuyên bố | Nguồn | Cách xác minh |
|---|---|---|---|---|
| 1 | UV-01 | "Chưa có chỉ mục partial + dynamic + label-constrained + sound-negative" | GAP-01 | Đọc 4 bài quyết định + rà 2025–2026 |
| 2 | UV-02 | "Chưa có cận dưới \(\Omega(n^2)\) cho sound partial index" | GAP-02 | Suy luận — **không** có tác giả nào nói; phải trích dẫn là **suy luận** |
| 3 | UV-03 | "TODS 2021 không cho partial dynamic label-constrained" | Bảng phán đoét | Đọc toàn văn |
| 4 | UV-04 | "ICDE 2023 không cho soundness với nhãn" | Bảng phán đoét | Đọc toàn văn |
| 5 | UV-05 | "TTP không cho certified absence cho agent" | Bảng phán đoét | Đọc toàn văn |
| 6 | UV-06 | "M2HL đã giải quyết tính đúng đắn của incremental maintenance" | GAP-03 §4 | Đọc toàn văn |
| 7 | UV-07 | "TaintBench có cạnh nhân quả có nhãn" | GAP-05 (LIKELY, LOW confidence) | Đọc tài liệu NeuroTaint/TaintBench |
| 8 | UV-08 | "Fides chứng minh dependency complexity không scale" | `OPEN_PROBLEMS.md` §6 | Đọc `arXiv 2505.23643` |
| 9 | UV-09 | "SEA 2025 cho truy vấn \(O(1)\) trên append-only DAG" | Đã đọc toàn văn | **VERIFIED** trong audit |
| 10 | UV-10 | "DLCR là chỉ mục hoàn chỉnh với \(O(\|V\|\|E\|)\) không gian" | CSUR §5.1 trích dẫn | **VERIFIED** (trích dẫn nguyên văn) |

> **Quy tắc:** mỗi mục trong bảng này phải được nâng lên VERIFIED hoặc hạ xuống REFUTED
> **trước khi** bài báo nộp. Mục nào còn UNVERIFIED ở thời điểm nộp → **xoá** hoặc
> **hạ thành "chúng tôi chưa kiểm chứng"**.

---

# PHẦN G — CÂU HỎI MỞ CỦA CHÍNH ĐỀ TÀI VÀ TÍNH HƠI ĐẶC

## G-01 — Tên bài và tên thuật toán

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Tên đề tài đề xuất** | *Memory-Bounded Sound Partial Indexing for Incremental Label-Constrained Reachability on Directed Acyclic Graphs* |
| 2 | **Tên tiếng Việt** | *Nghiên cứu chỉ mục một phần với bộ nhớ giới hạn và bảo đảm tính đúng đắn cho bài toán khả đạt ràng buộc nhãn trên đồ thị có hướng không chu trình được cập nhật tăng dần* |
| 3 | **Tên thuật toán** | **APEX** — làm việc tạm thời. Xem `16_...` R2-8 về khả năng xung đột tên |
| 4 | **Trạng thái** | **PROPOSED DESIGN** — tên cuối cùng là quyết định của tác giả |
| 5 | **Ứng dụng** | *Runtime Information Flow Monitoring for AI Agents* — **instantiation**, không phải phần chính của tuyên bố |

## G-02 — Đóng góp cốt lõi đề xuất

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Trạng thái** | **PROPOSED DESIGN** — cần tác giả chốt |
| 2 | **Đóng góp chính (C)** | Một **điều kiện chứng nhận** có nghĩa và kiểm tra được (`FRESH`), trên nền ngữ nghĩa ba giá trị với \(\mathrm{FNR} = 0\) |
| 3 | **Đóng góp hỗ trợ (F)** | Một **đặc trưng biên** bộ nhớ–khả năng chứng nhận \(\mathcal{F}(B)\), có định nghĩa toán học và đo được |
| 4 | **Công cụ hỗ trợ** | Oracle độc lập + harness + generator + metric chuẩn hoá — **không** tính là đóng góp chính |
| 5 | **Câu tuyên bố (bản nháp)** | *"APEX is a memory-bounded partial index for incremental label-constrained reachability on DAGs that certifies absence without false negatives, characterised by a frontier \(\mathcal{F}(B)\) relating memory budget to certification power."* |

## G-03 — Điều kiện để tuyên bố "đóng góp khoa học"

| # | Điều kiện | Kiểm chứng |
|---|---|---|
| 1 | T1 **đã chứng minh** (không phải PROPOSED) | Bản nháp lời chứng minh |
| 2 | \(\mathcal{F}(B)\) **có định nghĩa toán học** | Văn bản định nghĩa |
| 3 | \(\mathcal{F}(B)\) **đo được** trên ≥3 họ đồ thị | Bảng kết quả |
| 4 | \(\mathrm{FNR} = 0\) **đo được** với oracle độc lập | Báo cáo harness |
| 5 | Không còn **tuyên bố cấm** N-1..N-16 vi phạm | Quét tự động + rà thủ công |
| 6 | Mọi **DOI** đã đối chiếu | Danh mục tài liệu |
| 7 | **Cấu trúc chỉ mục** đã hiện thực và kiểm chứng | Mã + test |

---

# PHẦN H — BẢNG TỔNG HỢP TRẠNG THÁI

| # | Mã | Câu hỏi / tuyên bố | Trạng thái | Cổng giải quyết |
|---|---|---|---|---|
| 1 | Q-01 | Chế độ sound-partial tồn tại dưới Mô hình A? | OPEN QUESTION | G5, G7 |
| 2 | Q-02 | \(\mathcal{F}(B)\) trông như thế nào? | OPEN QUESTION | G7 |
| 3 | Q-03 | Điều kiện chứng nhận nào có nghĩa + kiểm tra được? | OPEN QUESTION | G5 |
| 4 | Q-04 | Chi phí cập nhật có amortised được? | OPEN QUESTION | G7 |
| 5 | Q-05 | U2 có giữ được soundness? | OPEN QUESTION (ngoài phạm vi chính) | — |
| 6 | Q-06 | Chứng nhận âm chính xác trong runtime agent? | OPEN QUESTION | G4, G7 |
| 7 | Q-07 | Bao nhiêu provenance là đủ? | OPEN QUESTION | G4 |
| 8 | Q-08 | Metric đo được chất lượng chứng nhận? | OPEN QUESTION | G7 |
| 9 | Q-09 | Chi phí theo độ phức tạp nhãn? | OPEN QUESTION | G7 |
| 10 | Q-10 | Có chỉ mục sound-partial dưới bậc hai? | OPEN QUESTION | G7 |
| 11 | Q-11 | Vì sao nghiêng về false positive? | OPEN QUESTION | G7 |
| 12 | Q-12 | Tóm tắt tối thiểu có duy nhất? | OPEN QUESTION | G5, G7 |
| 13 | Q-13 | Kiểm chứng soundness một phần? | OPEN QUESTION | G3 |
| 14 | Q-14 | So sánh công bằng với baseline tự cài? | OPEN QUESTION | G7 |
| 15 | Q-15 | Đo độ nhạy chỉ với dữ liệu tổng hợp? | OPEN QUESTION | G7 |
| 16 | R-01 | Model A ≡ Model B | **REFUTED CLAIM** | — |
| 17 | R-02 | U1 ≡ U2 | **REFUTED CLAIM** | — |
| 18 | R-03 | Thống kê đủ bảo vệ đúng đắn | **REFUTED CLAIM** | — |
| 19 | R-04 | Traversal-avoidance là metric mới | **REFUTED CLAIM** | — |
| 20 | R-05 | Chưa có chỉ mục như vậy | **UNVERIFIED CLAIM** | G2 |
| 21 | R-06 | APEX nhanh hơn DLCR | **REFUTED CLAIM** | G7 |
| 22 | UV-01…UV-10 | 10 tuyên bố chưa xác minh | **UNVERIFIED CLAIM** | G2, G8 |
| 23 | G-01 | Tên đề tài | **PROPOSED DESIGN** | G8 |
| 24 | G-02 | Đóng góp cốt lõi | **PROPOSED DESIGN** | G2 |
| 25 | G-03 | Điều kiện tuyên bố đóng góp | **PROPOSED DESIGN** | G8 |

**Tổng: 25 mục.** 15 OPEN QUESTION · 4 REFUTED CLAIM · 11 UNVERIFIED CLAIM (R-05 + UV-01…UV-10) · 3 PROPOSED DESIGN.

> **Điểm quan trọng:** **mọi** tuyên bố về hiệu năng, hiệu quả, và tính mới trong bộ khung này đều
> là **UNVERIFIED** hoặc **REFUTED**. Không có tuyên bố nào ở trạng thái "VERIFIED" về kết quả
> của đề tài — vì đề tài **chưa** chạy thực nghiệm nào. Đó là **đúng** và **phải giữ nguyên**.

---

# PHẦN I — NGUỒN THAM KHẢO

- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` — GAP-01…GAP-09
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/RESOLVED_PROBLEMS.md`
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md` — mâu thuẫn C-1, C-2
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` — điều kiện `FRESH`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/05_GIA_THUYET_KHOA_HOC.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/06_DONG_GOP_KHOA_HOC_COT_LOI.md` — N-1..N-16
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/13_UNG_DUNG_AI_AGENT_SECURITY.md` — AL-1..AL-8
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/16_PHAN_BIEN_KHOA_HOC_GIA_LAP.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/17_RUI_RO_VA_GO_NO_GO.md`
- `AI_SECURITY_RESEARCH_2027/14_RESEARCH_STARTER_KIT_VI/16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` — bài tập 13.3
