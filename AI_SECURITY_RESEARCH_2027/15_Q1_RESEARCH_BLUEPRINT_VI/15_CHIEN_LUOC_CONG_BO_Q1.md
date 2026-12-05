# CHIẾN LƯỢC CÔNG BỐ Q1 — Phase 45

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên tạp chí, DOI, công thức giữ nguyên tiếng Anh.
>
> ## ⚠ CẢNH BÁO VỀ HỆ THỐNG XẾP HẠNG
>
> Toàn bộ số liệu quartile trong tài liệu này lấy từ **SCImago Journal Rank 2025**
> (file `scimagojr 2025.csv`, nguồn `https://www.scimagojr.com/journalrank.php`, truy cập 05/12/2026).
>
> **SJR ≠ JCR ≠ CiteScore.** Ba hệ thống xếp hạng khác nhau:
>
> | Hệ thống | Nguồn | Kỳ | Tính chất |
> |---|---|---|---|
> | **SCImago (SJR)** | Scopus | năm báo cáo | **Dùng ở đây** |
> | **JCR (Clarivate)** | Web of Science | theo năm xuất bản | **Khác** |
> | **CiteScore (Elsevier)** | Scopus | theo năm xuất bản | **Khác** |
>
> Một tạp chí có thể Q1 theo SJR nhưng Q2 theo JCR. Vì vậy:
>
> - **Không** được nói "tạp chí Q1" mà không nói theo hệ thống nào.
> - **Không** được dùng SJR làm bằng chứng cho Q1 theo JCR.
> - Trước khi nộp, tác giả **phải** kiểm tra JCR của tạp chí đích cho **năm xuất bản dự kiến**.
>
> Đây là điểm mà nhiều bài báo mắc lỗi và reviewer cũng sẽ phản biện.

---

## 1. Đánh giá tổng thể theo 9 tiêu chí

### 1.1. Bảng chấm điểm (thang 0–5, do AI chấm **tiền năng cấu trúc**, không phải kết quả)

| # | Tiêu chí | Điểm hiện tại | Điểm mục tiêu | Điều kiện nâng điểm |
|---|---|---|---|---|
| 1 | **Originality** | 3,0 | 4,0 | Chứng minh GAP-01 còn mở (đọc TODS 2021 + ICDE 2023); thêm đối chiếu cụ thể |
| 2 | **Significance** | 3,5 | 4,5 | Chứng minh có **một** lớp bài toán mà giải pháp tốn kém; không chỉ "thêm một chỉ mục nữa" |
| 3 | **Technical depth** | 2,5 | 4,0 | T1–T4 có ít nhất T1 + T2 chứng minh được; ít nhất một bổ đề mới |
| 4 | **Mathematical rigor** | 2,5 | 4,0 | Định nghĩa không mơ hồ; đếm bộ nhớ cụ thể; mọi phát biểu có giả định tường minh |
| 5 | **Practical relevance** | 3,5 | 4,0 | Instancing AI Agent có **đánh giá định lượng**, không chỉ minh hoạ |
| 6 | **Experimental rigor** | 2,0 | 4,0 | Oracle độc lập + harness + 10 họ đồ thị + 13 baseline + CI thống kê |
| 7 | **Reproducibility** | 3,0 | 4,5 | Artifact đầy đủ; một lệnh tái lập |
| 8 | **Generalizability** | 2,5 | 4,0 | \(\mathcal{F}(B)\) **đo được** trên ≥3 lớp đồ thị khác nhau, không chỉ một |
| 9 | **Clarity of contribution** | 3,5 | 4,5 | Tuyên bố đóng góp một câu, kiểm tra được, không "chúng tôi giải quyết mọi thứ" |

**Điểm hiện tại: ≈ 25,5 / 45 (56,7%).** Điểm mục tiêu: ≈ 37,5 / 45 (83%).

> **Nhận xét thẳng:** điểm hiện tại **chưa đủ** cho Q1. Điểm yếu nằm ở cột 3, 4, 6, 8 — tức **bằng chứng thực nghiệm và chiều sâu lý thuyết**. Đây đúng là hai nơi tác giả phải dồn 1.950 giờ.

### 1.2. Ngưỡng quyết định

| # | Tổng điểm | Kết luận |
|---|---|---|
| 1 | < 30/45 | **NO-GO** — chưa đủ cơ sở |
| 2 | 30–34/45 | **REVISE** — cần một vòng cải thiện lớn |
| 3 | 35–39/45 | **CONDITIONAL GO** — nộp được, rủi ro trung bình |
| 4 | ≥ 40/45 | **GO** — cạnh tranh được |

---

## 2. Ma trận đối chiếu đóng góp ↔ phạm vi tạp chí

### 2.1. Bảng đánh giá

Ký hiệu: ●●● = điểm mạnh; ●● = phù hợp; ● = yếu; ○ = không phải trọng tâm.

| Tạp chí (SJR 2025) | Q (SJR) | SJR | Originality | Depth | Rigor | Exper. | AI-Sec | Practical | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| **IEEE TKDE** | Q1 | 3,025 | ●●● | ●●● | ●●● | ●●● | ● | ●● | **Mục tiêu chính #1** |
| **PVLDB** | Q1 | 1,767 | ●●● | ●●● | ●●● | ●●● | ○ | ● | **Mục tiêu chính #2** |
| **Information Systems** | Q1 | 0,981 | ●● | ●●● | ●● | ●●● | ● | ●●● | **Mục tiêu chính #3** |
| **Information Fusion** | Q1 | 4,197 | ●● | ●●● | ●● | ●●● | ●● | ●●● | Dự phòng mạnh |
| **Data Mining and Knowledge Discovery** | Q1 | 1,200 | ●● | ●● | ●●● | ●●● | ○ | ●● | Dự phòng |
| **Journal of Big Data** | Q1 | 1,964 | ●● | ●● | ●● | ●●● | ● | ●● | Dự phòng |
| **Future Generation Computer Systems** | Q1 | 1,484 | ●● | ●● | ●● | ●●● | ●● | ●● | Dự phòng |
| **Computers and Security** | Q1 | 1,598 | ● | ● | ●● | ●● | ●●● | ●●● | **Nhánh AI-Sec** |
| **IEEE TIFS** | Q1 | 2,193 | ● | ● | ●●● | ●● | ●●● | ●●● | **Nhánh AI-Sec** |
| **IEEE TDSC** | Q1 | 1,758 | ●● | ●●● | ●●● | ●● | ●● | ●●● | **Nhánh AI-Sec** |
| **Journal of Information Security and Applications** | Q1 | 0,905 | ● | ● | ●● | ●● | ●●● | ●●● | **Nhánh AI-Sec** |
| **International Journal of Information Security** | Q1 | 1,019 | ● | ● | ●● | ●● | ●●● | ●●● | **Nhánh AI-Sec** |
| **Knowledge and Information Systems** | Q1 | 0,869 | ●● | ●● | ●● | ●●● | ● | ●● | Dự phòng |
| **Big Data Research** | Q1 | 0,843 | ● | ● | ●● | ●●● | ● | ●● | Dự phòng |
| **Expert Systems with Applications** | Q1 | 1,939 | ● | ● | ●● | ●●● | ●● | ●●● | Dự phòng (rủi ro desk-reject) |
| **Neurocomputing** | Q1 | 1,465 | ● | ● | ●● | ●●● | ●● | ●● | Dự phòng (rủi ro scope) |
| **ACM TOIS** | Q1 | 1,932 | ●● | ●● | ●● | ●●● | ● | ●● | Dự phòng |
| **JSS** | Q1 | 0,950 | ● | ● | ●● | ●●● | ● | ●●● | Dự phòng |
| **Journal of Systems… (ACM TODS)** | Q2 | 0,719 | ●●● | ●●● | ●●● | ●● | ○ | ● | *Không Q1 theo SJR — xem §2.3* |
| **Discrete Applied Mathematics** | Q2 | 0,656 | ●●● | ●●● | ●●● | ●● | ○ | ● | *Không Q1 theo SJR* |
| **Theoretical Computer Science** | Q2 | 0,440 | ●●● | ●●● | ●●● | ● | ○ | ● | *Không Q1 theo SJR* |
| **Information Processing Letters** | Q3 | 0,348 | ●● | ●●● | ●●● | ●● | ○ | ● | *Không Q1 theo SJR* |
| **Journal of Combinatorial Optimization** | Q3 | 0,360 | ●●● | ●●● | ●●● | ● | ○ | ● | *Không Q1 theo SJR* |

### 2.2. Chiến lược nộp bài theo nhánh

> **Nguyên tắc:** chọn tạp chí **sau khi** biết đóng góp thực tế, không chọn trước rồi viết theo.

| # | Nhánh đóng góp | Tạp chí đích | Điều kiện chuyển nhánh |
|---|---|---|---|
| 1 | **D-B** (thuật toán + amortisation) | TKDE hoặc PVLDB | T1, T2, T3 chứng minh được + đường biên \(\mathcal{F}(B)\) đo được |
| 2 | **D-A** (thuật toán + agent) | TKDE / Information Systems / Information Fusion | Nhánh 1 đạt **+** instancing có đánh giá định lượng |
| 3 | **D-C** (đặc trưng toán học) | Discrete Applied Mathematics / TCS / IPL (Q2–Q3) — **chấp nhận Q2** | T4 có phát biểu cận dưới/trên |
| 4 | **D-D** (công cụ + metric) | Information Systems / TKDE / FGCS | Harness + metric + generator được công bố |
| 5 | **AI-Sec** (agent-centric) | IEEE TIFS / TDSC / Computers and Security / JISA / IJIS | Instancing đủ mạnh + đánh giá agent thực |

> **Ghi chú chiến lược quan trọng:** nhánh 3 (D-C) dù tạp chí **không Q1 theo SJR**, nhưng nếu
> đặc trưng toán học là kết quả **âm có giá trị** (ví dụ: chứng minh rằng sound-partial bắt buộc
> cần \(\Omega(n^2)\) bit trong một lớp đồ thị cụ thể), đó là một kết quả khoa học thực sự — và
> **được đánh giá cao hơn** một bài "một chỉ mục nữa" trên tạp chí Q1.

### 2.3. Rủi ro quartile — nói thẳng

| # | Rủi ro | Chi tiết | Xử lý |
|---|---|---|---|
| 1 | **Quartile khác nhau giữa SJR và JCR** | ACM TODS: SJR Q2 (Information Systems Q2); một số năm JCR có thể Q1 ở nhóm khác | **Bắt buộc** kiểm tra JCR theo năm trước khi nộp |
| 2 | **"Best Quartile" là quartile tốt nhất** | SCImago ghi "SJR Best Quartile" = quartile tốt nhất trong các category; không phải quartile của category cụ thể | Phải đọc cột `Categories` để biết quartile theo từng category |
| 3 | **Năm 2025 chưa phải năm cuối** | Bản 2025 là ảnh chụp; sẽ có bản 2026 trước khi tác giả nộp | Phải **cập nhật** bảng này ngay trước khi nộp |
| 4 | **Tạp chí đổi publisher / scope** | VD "Database Systems" không có trong file này — có thể đã đổi tên/ngừng xuất bản | Kiểm tra tại trang nhà xuất bản |
| 5 | **Desk-reject theo scope** | ESWA, Neurocomputing chấp nhận rộng nhưng reviewer có thể cho rằng bài không đủ "AI" | Chỉ chọn nếu thực sự có thành phần AI rõ ràng |

---

## 3. Phản biện mô phỏng — ba góc nhìn reviewer

> Mỗi phản biện dưới đây được viết theo giọng reviewer thật, và **mỗi** lý do từ chối đều kèm
> **điều kiện khắc phục cụ thể**. Xem thêm `16_PHAN_BIEN_KHOA_HOC_GIA_LAP.md` cho bản đầy đủ.

### 3.1. Reviewer 1 — Lý thuyết và thuật toán

| # | Lý do từ chối | Điều kiện khắc phục |
|---|---|---|
| R1-1 | *"Đóng góp là sự kết hợp của các đặc tính đã có, không có ý tưởng toán học mới."* | Phải có **một** trong: (a) điều kiện chứng nhận mới không thể suy ra từ định nghĩa, (b) cơ chế cập nhật có phí dưới bất biến mới, (c) đặc trưng \(\mathcal{F}(B)\) dạng hàm/độ dối |
| R1-2 | *"T4 mang tên 'trade-off' nhưng không định lượng được."* | \(\mathcal{F}(B)\) phải có **định nghĩa toán học** + **đo được** + **so sánh** giữa ≥2 cấu trúc chỉ mục |
| R1-3 | *"Giả định Model A làm bài toán quá dễ — đây chỉ là reachability với điều kiện trên cạnh."* | Phải **chứng minh** rằng Model A **không** thuộc lớp đã giải quyết; nếu không thì thừa nhận và tăng cường lập luận về độ khó |
| R1-4 | *"Chứng minh soundness trong bài toán động là kỹ thuật quen thuộc; không đáng là một định lý."* | T1 phải đi kèm điều kiện **FRESH** có nghĩa và **chứng minh được** — đó mới là nội dung mới |
| R1-5 | *"Không có định nghĩa cụ thể cho 'ngân sách bộ nhớ' — so sánh với baseline vô nghĩa."* | Quy ước kế toán bộ nhớ phải **công khai**, tính **cả** bộ nhớ phụ trợ và working memory |
| R1-6 | *"Phạm vi hẹp đến mức bài toán biến thành một bài toán với hằng số."* | Phải đưa ra **ví dụ** lớp đồ thị + chính sách mà kết quả có ý nghĩa dù hẹp |

### 3.2. Reviewer 2 — Tính mới và tài liệu liên quan

| # | Lý do từ chối | Điều kiện khắc phục |
|---|---|---|
| R2-1 | *"TODS 2021 (Chen & Singh) đã làm đúng việc này."* | **Đọc toàn văn** và trích dẫn chính xác; phân biệt rõ: nếu TODS 2021 có sound-partial động thì GAP-01 **đóng** và phải pivot sang đặc trưng |
| R2-2 | *"ICDE 2023 với recursive label concatenation đã cho partial index có nhãn."* | Đọc toàn văn; nếu có soundness thì phải phân biệt nhãn **đệ quy** vs nhãn **phẳng** — và nói rõ giới hạn |
| R2-3 | *"‘Chưa ai làm' không phải bằng chứng."* | Chỉ dùng **AUTHOR_CONFIRMED** (CSUR §5.1) + khẳng định **đã kiểm tra** các bài sau thời điểm khảo sát |
| R2-4 | *"Bạn bỏ qua toàn bộ lĩnh vực reachability với ngôn ngữ đường đi (context-free, regular)."* | Phải trích dẫn và giải thích vì sao hướng nghiên cứu của bài **khác biệt** (tham số là *ngân sách bộ nhớ*, không phải *độ phức tạp ngôn ngữ*) |
| R2-5 | *"SEA 2025 đã cho O(1) query trên append-only DAG — bài của bạn tệ hơn?"* | Phải trả lời trực tiếp: SEA 2025 **hoàn chỉnh** và **không có nhãn**; bài này đánh đổi độ hoàn chỉnh lấy chứng nhận âm dưới ngân sách |
| R2-6 | *"Metric certification rate là generalization của traversal-avoidance rate đã có."* | **Phải nói thẳng** điều này — xem GAP-06 trong `OPEN_PROBLEMS.md`. Đóng góp là *hiện thực hoá* + *chuẩn hoá*, không phải phát minh |

### 3.3. Reviewer 3 — Thực nghiệm và AI Security

| # | Lý do từ chối | Điều kiện khắc phục |
|---|---|---|
| R3-1 | *"Không có oracle độc lập — làm sao tin soundness?"* | Oracle A + B + brute-force ba chiều, kiểm tra chéo; báo cáo **tỉ lệ khớp** |
| R3-2 | *"Baseline do chính tác giả cài — không công bằng."* | Nói rõ đây là bản thích nghi; công bố mã; nếu được, chạy bản gốc của tác giả gốc |
| R3-3 | *"Không có workload thực."* | Bộ generator **có tài liệu** + **tối thiểu một** workload từ log provenance ẩn danh hoá nếu thu được |
| R3-4 | *"Agent security chỉ là ví dụ vẽ."* | Phải có **đánh giá định lượng**: số truy vấn đủ chứng nhận, tỉ lệ âm tính giả bằng 0, và so sánh với phương pháp thực thi nhị phân (NeuroTaint/TTP-style) |
| R3-5 | *"Không so sánh với phương pháp agent hiện có."* | So sánh ở mức **hành vi quan sát được**: tỉ lệ cảnh báo, tỉ lệ bỏ sót, chi phí truy vấn — không cần cài lại toàn bộ hệ thống |
| R3-6 | *"Không thống kê."* | Bootstrap CI, kiểm định Wilcoxon, báo cáo **hiệu ứng** chứ không chỉ p-value |
| R3-7 | *"Không tái lập được."* | Artifact + một lệnh + kiểm tra môi trường |

---

## 4. Ma trận rủi ro → biện pháp

| # | Rủi ro | Khả năng | Tác động | Biện pháp | Người chịu trách nhiệm |
|---|---|---|---|---|---|
| 1 | TODS 2021 đã giải quyết GAP-01 | Trung bình | **Rất cao** | Đọc trong Tuần 1–4 (13 giờ) — kill criterion K-T1 | Tác giả |
| 2 | Định lý T1 không chứng minh được | Trung bình | Cao | Harness kiểm độc lập; điều kiện "kết quả âm có nghĩa" | Tác giả |
| 3 | \(\mathcal{F}(B)\) đo không ổn định | Trung bình | Cao | Quét nhiều seed; báo cáo phương sai; định nghĩa trước khi đo | Tác giả |
| 4 | Label product phá sound-partial (U1) | Trung bình | Cao | Đo antichain size sớm (knob #1 của generator) | Tác giả |
| 5 | Bài bị desk-reject scope | Trung bình | Trung bình | Chọn tạp chí **sau** khi có kết quả; giữ cấu trúc song nhánh | Tác giả |
| 6 | Thời gian bị đội | Cao | Trung bình | 195 giờ dự phòng; MVSC/TQSC/SC; bỏ P1/P8 trước | Tác giả |
| 7 | Không có dữ liệu agent thực (U3) | Trung bình | Trung bình | Generator tổng hợp; cap instrumentation 2 tuần | Tác giả |
| 8 | Cải tiến quá nhỏ so với DLCR | Trung bình | Cao | Đóng góp phải là **đặc trưng**, không phải **tốc độ** | Tác giả |
| 9 | Reviewer đòi đọc ngôn ngữ đường đi | Cao | Thấp | Chủ động trích dẫn + giải thích khác biệt tham số | Tác giả |
| 10 | Số liệu quartile sai vào bài báo | Trung bình | Trung bình | Ghi rõ hệ thống + năm; kiểm tra JCR lúc nộp | Tác giả |

---

## 5. Kế hoạch nộp bài — timeline 15 tháng

| Mốc | Thời điểm | Việc | Điều kiện |
|---|---|---|---|
| M0 | 07/12/2026 | Bắt đầu | — |
| M1 | ~Tháng 2/2027 | Đọc 5 bài quyết định; **kết luận novelty** | **GO/NO-GO #1** |
| M2 | ~Tháng 4/2027 | Prototype + định nghĩa chính thức + T1 | **GO/NO-GO #2** |
| M3 | ~Tháng 6/2027 | Thuật toán v1 + bộ workload + oracle | **GO/NO-GO #3** |
| M4 | ~Tháng 9/2027 | Thực nghiệm đầy đủ + \(\mathcal{F}(B)\) | **GO/NO-GO #4** |
| M5 | ~Tháng 11/2027 | Bản nháp đầy đủ + artifact | **GO/NO-GO #5** |
| M6 | 07/2027→12/2028 | Rà soát, sửa, nộp | — |
| M7 | 06/2028 | Nộp tạp chí đích | Quyết định tạp chí tại M5 |
| M8 | ~12/2028 | Trả lời phản biện (vòng 1) | — |

> **Lưu ý:** ngày bắt đầu 07/12/2026 + 15 tháng = **07/03/2028**. Mốc M8 ở trên là **ước tính**
> vì thời gian phản biện vòng 1 không do tác giả kiểm soát. Xem `18_LIEN_KET_VOI_ROADMAP_1950_GIO.md`
> cho bảng đầy đủ.

---

## 6. Những điều KHÔNG được viết trong bài báo

| # | Không được | Vì sao |
|---|---|---|
| 1 | "Chúng tôi giải quyết vấn đề mở" | Quá mức — dùng "AUTHOR_CONFIRMED" |
| 2 | "Lần đầu tiên" | Cần bằng chứng tuyệt đối mà audit không có |
| 3 | "Đột phá" / "revolutionary" | Vô nghĩa với reviewer |
| 4 | "Chắc chắn được accept Q1" | Không thể cam kết |
| 5 | Con số thực nghiệm chưa đo | Bị phát hiện ngay |
| 6 | "Tương đương DLCR nhưng nhanh hơn" khi chưa đo | Vi phạm N-3, N-5 |
| 7 | Bỏ qua TODS 2021 / ICDE 2023 | Reviewer 2 sẽ tìm ra — mất uy tín |
| 8 | Gọi SJR là "JCR quartile" | Sai hệ thống xếp hạng |

---

## 7. Kết luận Phase 45

| # | Nội dung |
|---|---|
| 1 | Hướng hiện tại **có tiềm năng Q1** nhưng **chưa đủ** — điểm 25,5/45 |
| 2 | Điểm yếu tập trung ở **chiều sâu lý thuyết** và **bằng chứng thực nghiệm** — không phải ở ý tưởng |
| 3 | Đích nộp **có thể chọn sau**, theo nhánh đóng góp: TKDE/PVLDB (D-B), TKDE/IS/Fusion (D-A), TIFS/TDSC (AI-Sec), DAM/TCS/IPL (D-C) |
| 4 | Ba reviewer đều có **ít nhất một** lý do từ chối có thể xử lý được — **không** có lý do nào mang tính "chết người" |
| 5 | Nhánh D-C (đặc trưng toán học) là **kết quả âm có giá trị** — và phải được giữ như phương án dự phòng, không phải thất bại |
| 6 | **Không** có xác suất công bố Q1 được ấn định ở đây — và không nên đưa ra |

---

## 8. Nguồn tham khảo

**Quartile:**
- SCImago Journal Rank 2025 — `scimagojr 2025.csv`, `https://www.scimagojr.com/journalrank.php` (truy cập 05/12/2026)

**Nguồn nội bộ:**
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/06_DONG_GOP_KHOA_HOC_COT_LOI.md` (16 tuyên bố cấm)
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/07_KHUNG_DINH_LY_VA_BO_DE.md` (T1–T4, CE-1..CE-9)
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/10_KIEM_TOAN_TINH_MOI.md` (OP-1..OP-5)
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/12_PHUONG_PHAP_THUC_NGHIEM.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/13_UNG_DUNG_AI_AGENT_SECURITY.md`
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` (GAP-01..GAP-09)
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/RESOLVED_PROBLEMS.md`
