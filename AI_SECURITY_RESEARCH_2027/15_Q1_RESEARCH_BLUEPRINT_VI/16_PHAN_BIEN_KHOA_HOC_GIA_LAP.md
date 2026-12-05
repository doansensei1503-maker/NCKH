# PHẢN BIỆN KHOA HỌC GIẢ LẬP — Phase 45 (Reviewer 1 / 2 / 3)

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức giữ nguyên tiếng Anh.
>
> ## ⚠ ĐÂY LÀ MÔ PHỎNG, KHÔNG PHẢI PHẢN HỒI THẬT
>
> Nội dung dưới đây là **bản mô phỏng** ba phiếu phản biện, viết theo giọng reviewer khó tính.
> Mục đích: **chuẩn bị** tác giả trước khi viết bài, không phải dự đoán kết quả thực tế.
>
> Mỗi phản biện có:
> 1. **Bản tóm tắt** — reviewer đọc bài thấy gì.
> 2. **Điểm mạnh** — thứ reviewer công nhận.
> 3. **Lý do từ chối** — xếp theo mức độ nghiêm trọng.
> 4. **Điều kiện khắc phục** — cụ thể, kiểm chứng được.
> 5. **Phản hồi dự kiến của tác giả** — bản nháp, để tác giả tự chỉnh.
>
> **Quy tắc:** không phản biện "đồng ý" — một phản biện không có lý do từ chối nào là vô dụng.

---

# PHẦN A — REVIEWER 1: LÝ THUYẾT VÀ THUẬT TOÁN

## A.1. Tóm tắt reviewer

> *"Bài này đặt câu hỏi: trên đồ thị có hướng không chu trình với nhãn cạnh, có thể xây một chỉ mục một phần với bộ nhớ giới hạn mà vẫn **chứng nhận được** sự vắng mặt của một đường đi thỏa mãn ràng buộc nhãn — và duy trì được tính đúng đắn đó khi đồ thị được bổ sung dần — không? Tác giả đặt câu hỏi này ở chế độ ba giá trị (TRUE/FALSE/UNKNOWN), đề xuất cơ chế `FRESH`, và phát biểu bốn định lý (T1–T4), trong đó T4 là đặc trưng biên bộ nhớ–khả năng chứng nhận \(\mathcal{F}(B)\). Kết quả thực nghiệm dùng bộ generator đồ thị tổng hợp và một harness kiểm chứng vi sai ba chiều."*

## A.2. Điểm mạnh reviewer 1 công nhận

| # | Điểm mạnh | Vì sao có giá trị |
|---|---|---|
| 1 | **Chế độ ba giá trị** với soundness một chiều | Đúng vấn đề cốt lõi của partial indexing; tác giả phân biệt rõ "chứng nhận âm" với "trả lời âm" |
| 2 | **Cơ chế `FRESH`** | Có cấu trúc, kiểm tra được, không phải mô tả định tính |
| 3 | **Ngân sách bộ nhớ được kế toán rõ** | Nhiều bài cấu trúc "partial" nhưng đếm bộ nhớ thiếu |
| 4 | **Tác giả không tuyên bố đã chứng minh** | Tôi tin phần lý thuyết sẽ được viết lại bởi tác giả; điều này hiếm |
| 5 | **Có phản ví dụ CE-1..CE-9** | Cho thấy ranh giới đã được dò |
| 6 | **Harness kiểm chứng vi sai** | Bổ sung cho bằng chứng hình thức |

## A.3. Lý do từ chối — theo mức độ nghiêm trọng

### 🔴 R1-1 (BLOCKER) — "Đóng góp có phải chỉ là sự kết hợp?"

**Reviewer nói:**
> *"Tác giả kết hợp: (i) partial indexing, (ii) soundness một chiều, (iii) ngân sách bộ nhớ, (iv) cập nhật tăng dần. Tất cả bốn đều đã có trong tài liệu, mỗi cái ở một bài khác nhau. Tác giả không đưa ra cấu trúc dữ liệu mới, không đưa ra biểu diễn nén mới, không đưa ra điều kiện chứng nhận mới, không đưa ra cơ chế cập nhật mới, và cũng không đưa ra kết quả toán học mới. T4 được mô tả là 'đặc trưng' nhưng trong bài chưa có định nghĩa hàm. Đây là một bài 'survey-with-implementation', không phải một bài đóng góp."*

**Phân tích:** Đây là lý do từ chối **phổ biến nhất** với loại bài này. Nó chính là lý do `06_DONG_GOP_KHOA_HOC_COT_LOI.md` yêu cầu tác giả **chọn một đóng góp cốt lõi mạnh nhất**.

**Điều kiện khắc phục — tác giả phải chọn MỘT trong sáu, và cam kết bằng văn bản:**

| # | Hướng | Phát biểu cần có | Mức khả thi 1 tác giả / 15 tháng |
|---|---|---|---|
| **A** | Cấu trúc dữ liệu mới | Biểu diễn antichain chuẩn hoá có tham số \(\theta\) tối ưu **có bằng chứng** | Cao |
| **B** | Biểu diễn nén | Một hàm nén có **tỉ lệ nén đo được** so với naive | Trung bình |
| **C** | **Điều kiện chứng nhận mới** | Một điều kiện \(\Phi\) sao cho: (i) không suy ra từ định nghĩa, (ii) kiểm tra được trong \(O(\text{poly})\) | **Cao — khuyến nghị** |
| **D** | Cơ chế cập nhật mới | Cơ chế **không cần** tính lại closure, có phí dưới bất biến | Trung bình–Cao |
| **E** | Kết quả toán học mới | Một định lý có **cấu trúc** (ví dụ: phân tầng theo số nhãn, hoặc điều kiện tồn tại) | Trung bình |
| **F** | Quan hệ đánh đổi | \(\mathcal{F}(B)\) có **định nghĩa toán học** và **đo được** | Trung bình |

**Phản hồi dự kiến của tác giả (bản nháp):**
> *"Tài liệu này thống nhất rằng đóng góp cốt lõi là (C)+(F): một điều kiện chứng nhận `FRESH` có nghĩa, và một đặc trưng biên bộ nhớ–khả năng chứng nhận \(\mathcal{F}(B)\) được định nghĩa như hàm trên một lớp đồ thị và chính sách cố định, đo được bằng quét ngân sách."*

> **Hành động bắt buộc cho tác giả:** chọn **(C)** làm đóng góp cốt lõi, **(F)** làm đóng góp hỗ trợ, và **viết lại phần đóng góp trong bài theo đúng hai dòng này**. Mọi tính mới khác (agent, harness, generator) phải được hạ xuống thành *công cụ hỗ trợ*, không phải *đóng góp chính*.

---

### 🔴 R1-2 (BLOCKER) — "T4 không định lượng được"

**Reviewer nói:**
> *"Tác giả gọi T4 là 'Memory–Certification Trade-off' và nói sẽ 'đặc trưng quan hệ giữa ngân sách bộ nhớ và khả năng chứng nhận trong một lớp đồ thị, chính sách hoặc workload cụ thể'. Nhưng bài không định nghĩa \(\mathcal{F}\) là gì. Nó là hàm? Đường cong trung bình? Biên trên? Biên dưới? Đường này được đo trên workload nào, với bao nhiêu seed, và sai số bao nhiêu? 'Trade-off' mà không có định nghĩa là một nhãn dán, không phải kết quả."*

**Điều kiện khắc phục:**

| # | Yêu cầu | Cụ thể |
|---|---|---|
| 1 | **Định nghĩa hàm** | \(\mathcal{F}_{\mathcal{C},\mathcal{P}}(B) = \sup \{ \mathrm{CR}^{+}(I) : I \text{ sound, } \operatorname{mem}(I) \le B \}\) trên lớp \(\mathcal{C}\) và họ chính sách \(\mathcal{P}\) — hoặc một biến thể đo được |
| 2 | **Định nghĩa trước khi đo** | Ghi vào bài bản nháp **trước** khi chạy thực nghiệm |
| 3 | **Nhiều điểm** | Ít nhất 6 giá trị \(B\) trên **thang log** |
| 4 | **Nhiều seed** | ≥ 10 seed mỗi điểm; báo cáo **độ lệch chuẩn** và CI 95% |
| 5 | **Nhiều lớp** | ≥ 3 họ đồ thị; so sánh hình dạng đường cong |
| 6 | **So sánh cấu trúc** | Ít nhất 2 cấu trúc chỉ mục (VD: antichain thô vs. antichain chuẩn hoá) → so sánh \(\mathcal{F}\) |
| 7 | **Chống overfitting** | Không chọn \(\theta\) tối ưu trên cùng bộ đo mà báo cáo |

**Phản hồi dự kiến:**
> *"T4 được phát biểu như một đặc trưng: \(\mathcal{F}_{\mathcal{C},\mathcal{P}}(B)\) là tối đa tỉ lệ chứng nhận trên các âm thực sự, trong số các chỉ mục sound thỏa ngân sách \(B\), trên lớp đồ thị \(\mathcal{C}\) và họ chính sách \(\mathcal{P}\). Bài báo cáo \(\mathcal{F}\) cho ba họ đồ thị và hai cấu trúc chỉ mục, mỗi điểm với 10 seed và CI 95%."*

> **Hành động bắt buộc:** chốt định nghĩa \(\mathcal{F}\) **ngay bây giờ**, ghi vào `08_MO_HINH_TOI_UU_HOA.md`, trước khi có bất kỳ dữ liệu thực nghiệm nào.

---

### 🟠 R1-3 (MAJOR) — "Model A làm bài toán quá dễ"

**Reviewer nói:**
> *"Ràng buộc nhãn theo Mô hình A — mọi nhãn trên đường đi phải thuộc tập được phép — về bản chất là điều kiện lọc cạnh. Với chính sách singleton, bài toán trở thành reachability trên đồ thị đã lọc cạnh theo một màu. Tác giả nói mô hình này 'phạm vi rõ ràng' — nhưng phạm vi rõ ràng có nguy cơ trở thành bài toán con. Điều gì ở đây còn khó?"*

**Điều kiện khắc phục:**

| # | Hành động | Lý do |
|---|---|---|
| 1 | **Phân tích độ khó theo số nhãn** | Cho thấy bài toán **không** phải hằng số khi \(|L|\) tăng |
| 2 | **Chỉ ra lớp chính sách đủ rộng** | Conjunctive + nhiều nhãn → đường đi phải chứa **đủ** tập nhãn bắt buộc; đây mới là chỗ khó |
| 3 | **Minh hoạ bằng ví dụ cụ thể** | Ví dụ: chính sách "phải đi qua ít nhất một cạnh loại R và một cạnh loại U" — bắt buộc phải theo dõi *tập* nhãn đã đi qua, không chỉ nhãn hiện tại |
| 4 | **Trích dẫn** DLCR/SEA 2025 | Cho thấy ngay cả Mô hình A cũng chưa được giải quyết *một phần + âm sound* |

**Phản hồi dự kiến:**
> *"Mô hình A với chính sách singleton thực sự suy biến. Vì vậy khung của đề tài định nghĩa chính sách theo họ (Singleton / Conjunctive / Monotone) và **giả định nghiên cứu chính là họ Conjunctive**, nơi truy vấn đòi hỏi đường đi chứa đủ một tập nhãn bắt buộc. Đây là lý do truy vấn trở thành bài toán *set-annotated reachability*, và chỉ ở đó phân biệt nhãn mới tạo ra cấu trúc thật."*

---

### 🟠 R1-4 (MAJOR) — "T1 là kỹ thuật quen thuộc"

**Reviewer nói:**
> *"T1 phát biểu: nếu chỉ mục trả FALSE thì không có đường đi thỏa. Chứng minh bằng cách: bảo toàn bất biến qua cập nhật và kiểm tra điều kiện đầu ra. Đây là mẫu hình quen thuộc của bài toán incremental với bất biến tô. Tại sao nó là một định lý đáng trích dẫn?"*

**Điều kiện khắc phục:** T1 chỉ có giá trị **nếu** nó được ghép với điều kiện cụ thể mà chỉ APEX có:

| # | Yêu cầu |
|---|---|
| 1 | Chứng minh phải đi qua **bất biến cụ thể** của APEX (ví dụ: mọi tóm tắt được lưu đều gắn **epoch** và mọi kết luận âm đều kèm **bằng chứng** về việc không có đuôi chèn mới) |
| 2 | Phải có **bổ đề** chứng minh tính bất biến đó được bảo trì qua chèn |
| 3 | Phải chỉ ra **chính xác** điều kiện nào giữ đúng đắn và điều kiện nào chỉ là "chặn sai" — và báo cáo **tỉ lệ chặn sai** |
| 4 | Nếu T1 chỉ là mẫu hình chung → **hạ xuống** thành bổ đề kỹ thuật, và đẩy T4 lên làm đóng góp chính |

> **Phản hồi dự kiến:**
> *"T1 được phát biểu kèm bổ đề về bất biến epoch: mọi kết luận âm đều được cấp chứng nhận chứa thông tin về thời điểm tin cậy. Điều này cho phép một phát biểu mạnh hơn mẫu hình chung: chứng nhận âm **tự chứng minh** được tính đúng đắn mà không cần truy cập lại lịch sử cập nhật."*

---

### 🟡 R1-5 (MINOR→MAJOR) — "Ngân sách bộ nhớ không rõ"

**Reviewer nói:**
> *"Tác giả nói 'bộ nhớ giới hạn' nhưng không nói tính cái gì. Có tính bộ nhớ của cấu trúc chỉ mục không? Có tính bộ nhớ làm việc không? Có tính cả bộ nhớ đồ thị không? Khi so sánh với DLCR (dùng \(O(|V||E|)\) không gian) thì ngân sách của tác giả có cùng đơn vị đo không?"*

**Điều kiện khắc phục:**
- Bảng kế toán bộ nhớ (đã có trong `08_MO_HINH_TOI_UU_HOA.md`) phải **in ra trong bài**.
- Phải có **hai** chế độ báo cáo: (i) chỉ bộ nhớ chỉ mục; (ii) tổng (chỉ mục + phụ trợ + làm việc).
- Phải nói rõ bộ nhớ đồ thị **không** tính vào ngân sách (nói rõ để tránh hiểu nhầm).

---

### 🟡 R1-6 (MINOR) — "Phạm vi hẹp → bài toán biến thành hằng số"

**Điều kiện khắc phục:** Chọn **một lớp đồ thị–chính sách cụ thể** mà kết quả có ý nghĩa dù hẹp (VD: DAG "pipeline" nhiều tầng + chính sách conjunctive 2–3 nhãn) và trình bày kết quả trên lớp đó.

---

### 🟡 R1-7 (MINOR) — "Không nói rõ mô hình chi phí"

**Reviewer nói:** *"Tác giả nói 'amortised' nhưng không nói trên cái gì. Amortised theo số cạnh chèn, hay theo số đỉnh? Trong mô hình U1 hay U2? Chi phí tính bằng phép toán gì trên RAM?"*

**Điều kiện khắc phục:** Bảng mô hình chi phí cụ thể — đơn vị đo (số phép toán trên mô hình RAM), tham số amortisation, và áp dụng cho từng mô hình cập nhật.

---

### 🟡 R1-8 (MINOR) — "Định lý nào là của bài?"

**Reviewer nói:** *"Bốn định lý T1–T4. Hai (T1, T3) có vẻ là thuộc về thiết kế; hai (T2, T4) thuộc về phân tích. Bốn định lý trong một bài 15 tháng của một tác giả là nhiều. Đề xuất: giữ T1 và T4, T2 thành định nghĩa, T3 thành bổ đề."*

**Điều kiện khắc phục:** Tác giả **nên** theo gợi ý này. Xem `07_KHUNG_DINH_LY_VA_BO_DE.md` — hạ T2 và T3 xuống cấp bổ đề.

---

## A.4. Điểm reviewer 1 sẽ hài lòng nếu

| # | Điều kiện |
|---|---|
| 1 | Đóng góp được phát biểu trong **một câu** và câu đó **chứa tên của một đối tượng toán học cụ thể** |
| 2 | Có **một định nghĩa hàm** mới mà người khác có thể dùng lại |
| 3 | Chứng minh đúng đắn **không** giả định điều chưa biết |
| 4 | Có **phản ví dụ** chứng minh ranh giới là thật |
| 5 | Chi phí được đo **đầy đủ**, gồm fallback |

---

# PHẦN B — REVIEWER 2: TÍNH MỚI VÀ TÀI LIỆU LIÊN QUAN

## B.1. Tóm tắt reviewer

> *"Bài tuyên bố chưa có chỉ mục nào vừa partial, vừa dynamic, vừa label-constrained, vừa có thể chứng nhận âm. Tác giả dựa chủ yếu vào một câu trích trong survey ACM Computing Surveys 2025/2026 và khẳng định đã sàng lọc 900 bài. Tác giả cũng thừa nhận một số bài chưa đọc toàn văn — TODS 2021, ICDE 2023, TTP 2025."*

## B.2. Điểm mạnh reviewer 2 công nhận

| # | Điểm mạnh |
|---|---|
| 1 | **Phân loại bằng chứng** (AUTHOR_CONFIRMED / INFERRED / INSUFFICIENT_EVIDENCE) — hiếm và đáng quý |
| 2 | **Tự thừa nhận** bài chưa đọc toàn văn, thay vì giấu |
| 3 | Dựa trên **survey của chính lĩnh vực** (CSUR) chứ không chỉ tìm kiếm Google Scholar |
| 4 | Nhận ra metric của bài là **generalization** của traversal-avoidance ratio đã có |

## B.3. Lý do từ chối

### 🔴 R2-1 (BLOCKER) — "TODS 2021 có thể đã làm đúng việc này"

**Reviewer nói:**
> *"Chen & Singh, ACM TODS 2021, DOI 10.1145/3451159. Tác giả tự ghi là chưa đọc. Nếu bài đó đã cho sound-partial indexing động với nhãn, thì toàn bộ tiền đề của bài này sập. Việc gửi bài khi chưa đọc một bài có thể chứng minh mình trùng lặp là không chấp nhận được."*

**Điều kiện khắc phục:**
1. Đọc toàn văn TODS 2021 **trong Tuần 1–4** (đã có trong kế hoạch).
2. Viết một mục riêng trong bài: *"Relationship to Chen & Singh (2021)"*, nêu rõ:
   - Điểm giống
   - Điểm khác (mô hình cập nhật? nhãn? ngân sách? âm sound?)
   - Tại sao vẫn còn khoảng trống
3. **Nếu** TODS 2021 đã giải quyết GAP-01 → **dừng**, pivot theo `17_RUI_RO_VA_GO_NO_GO.md` §3.

**Phản hồi dự kiến (chỉ dùng sau khi đọc):**
> *"Chen & Singh (2021) xây dựng chỉ mục [mô tả chính xác]. Khác biệt: [nêu rõ]. Cụ thể, bài của chúng tôi khác ở [ba điểm]."*

---

### 🔴 R2-2 (BLOCKER) — "ICDE 2023 với nhãn đệ quy"

**Reviewer nói:**
> *"ICDE 2023 (DOI 10.1109/icde55515.2023.00013) xử lý recursive label-concatenated paths. Nếu nó cho một partial index có nhãn với soundness, thì phần 'label-aware partial indexing' của bài bị đụng. Nếu không, tác giả phải nói rõ vì sao nhãn đệ quy không phải là nhãn phẳng."*

**Điều kiện khắc phục:** Đọc toàn văn; nếu có soundness → thu hẹp claim; nếu không → đối chiếu ngữ nghĩa chính xác (đệ quy vs phẳng) trong bài.

---

### 🟠 R2-3 (MAJOR) — "'Chưa ai làm' không phải bằng chứng"

**Reviewer nói:**
> *"Khảo sát 900 bài là tốt, nhưng khoảng trống được tuyên bố từ một khảo sát chưa có thời điểm chặn rõ. Tác giả nói 'đã kiểm tra bài xuất bản sau thời điểm khảo sát' — thời điểm nào? Bài nào? Nêu tên. Và nếu có công trình 2025–2026 làm đúng việc này thì sao?"*

**Điều kiện khắc phục:**
- Tuyên bố khảo sát **có** mốc thời gian (ví dụ: "tính đến 12/2025").
- Dẫn chiếu ít nhất 3–5 công trình 2025–2026 **gần nhất** trong lĩnh vực.
- Có mục **"Các công trình đã xuất bản sau khảo sát"** trong bài.

---

### 🟠 R2-4 (MAJOR) — "Bỏ qua lĩnh vực ngôn ngữ đường đi"

**Reviewer nói:**
> *"Reachability với ngôn ngữ đường đi (context-free, regular, RECON) là một lĩnh vực lớn và có nhiều kết quả partial-index với bảo đảm. Tác giả không trích dẫn. Reviewer có thể nói: đây chỉ là lĩnh vực đó với từ vựng khác."*

**Điều kiện khắc phục — bắt buộc trích dẫn và giải thích khác biệt tham số:**

| # | Lĩnh vực | Điểm khác biệt tham số cần nêu |
|---|---|---|
| 1 | Context-free reachability | Tham số của đề tài là **ngân sách bộ nhớ**, không phải độ phức tạp ngôn ngữ |
| 2 | RECON (path queries) | RECON dùng **hội tụ nhãn** (join) theo ngữ nghĩa automaton; đề tài dùng **tập nhãn phẳng** + ràng buộc tập |
| 3 | Regular path queries | Tương tự |
| 4 | **Monotone framework** (Gallo et al.) | Tác giả **phải** thừa nhận dòng dõi này là tiền thân gần nhất và giải thích vì sao bài đặt tham số khác |

---

### 🟠 R2-5 (MAJOR) — "SEA 2025 đã cho O(1) query — bài này tệ hơn?"

**Reviewer nói:**
> *"Bulteau et al. (SEA 2025) cho append-only DAG với truy vấn O(1) bằng chain decomposition. Bài của tác giả chậm hơn và phức tạp hơn. Lý do gì để dùng?"*

**Điều kiện khắc phục — trả lời thẳng ba điểm:**

| # | Điểm | Nội dung |
|---|---|---|
| 1 | SEA 2025 **hoàn chỉnh** | Nó **không** phải partial index; không có khái niệm "chứng nhận âm"; không có ngân sách bộ nhớ |
| 2 | SEA 2025 **không có nhãn** | Chuỗi chain của nó không mang ngữ nghĩa ràng buộc nhãn |
| 3 | Bài này **đánh đổi** | Đánh đổi độ hoàn chỉnh + O(1) query lấy **chứng nhận âm sound** dưới **ngân sách bộ nhớ** |

> **Bài báo phải có một bảng so sánh 4 dòng nêu rõ điều này.** Hiện bảng so sánh ở
> `11_MA_TRAN_SO_SANH_CONG_TRINH_TRUOC.csv` đã có những cột này — cần trích ra bảng trong bài.

---

### 🟡 R2-6 (MINOR→MAJOR) — "Metric của bạn là generalization"

**Reviewer nói:**
> *"Certification rate là mở rộng của traversal-avoidance ratio đã có trong tài liệu. Đừng đóng góp cái đã có."*

**Điều kiện khắc phục:** **Phải nói thẳng trong bài:**
> *"Metric certification rate tổng quát hoá khái niệm traversal-avoidance ratio đã có (CSUR §5.1) sang bối cảnh chứng nhận âm sound với FNR = 0, và đi kèm một bộ quy ước kế toán bộ nhớ cụ thể. Đóng góp của bài là **hiện thực hoá và chuẩn hoá**, không phải phát minh khái niệm."*

> **Nói thẳng hơn là tốt** — reviewer 2 sẽ đánh giá cao sự trung thực này. GAP-06 trong `OPEN_PROBLEMS.md` đã cảnh báo điều này.

---

### 🟡 R2-7 (MINOR) — "So sánh với DLCR phải công bằng"

**Reviewer nói:** *"DLCR là bài PVLDB 2022, xử lý insert **và** delete, đầy đủ. Tác giả so sánh thuật toán của mình (append-only, partial) với DLCR (fully dynamic, complete) là so sánh không cùng điều kiện."*

**Điều kiện khắc phục:** Tách rõ **hai** bảng: (i) so sánh **chức năng** (bảng ma trận), (ii) so sánh **hiệu năng** (chỉ trên cùng workload + cùng mô hình cập nhật + cùng ngân sách).

---

### 🟡 R2-8 (MINOR) — "Tại sao tên 'APEX'?"

**Reviewer nói:** *"APEX là tên thuật toán. Trong bài toán đồ thị, APEX thường gợi ý 'articulation points'. Tác giả nên chọn tên không xung đột."*

**Điều kiện khắc phục:** Cân nhắc đổi tên, hoặc giải thích ngắn gốc tên trong bài. Không bắt buộc.

---

# PHẦN C — REVIEWER 3: THỰC NGHIỆM VÀ AI SECURITY

## C.1. Tóm tắt reviewer

> *"Bài đánh giá một chỉ mục partial trên đồ thị tổng hợp, có budget bộ nhớ, so sánh 13 baseline, và minh hoạ một trường hợp ứng dụng giám sát luồng thông tin runtime cho AI agent. Tác giả nói có harness kiểm chứng vi sai và không tạo dữ liệu thật."*

## C.2. Điểm mạnh reviewer 3 công nhận

| # | Điểm mạnh |
|---|---|
| 1 | **Harness ba chiều** (oracle tiến, oracle lùi, brute-force) — hiếm |
| 2 | **Bộ generator có tài liệu** — tái lập được |
| 3 | **13 baseline** bao gồm baseline bắt buộc D-1 (luôn UNKNOWN) |
| 4 | **Thừa nhận** baseline do tác giả cài |
| 5 | **Không dùng dữ liệu kiểm thử để tinh chỉnh** — tuyên bố rõ |

## C.3. Lý do từ chối

### 🔴 R3-1 (BLOCKER) — "Soundness thế nào được kiểm chứng nếu oracle chỉ là heuristic?"

**Reviewer nói:**
> *"Tác giả nói FNR = 0 trên workload. Nhưng 'workload' là workload tác giả tự sinh. Nếu oracle và index cùng chia sẻ một cách hiểu sai về ngữ nghĩa nhãn, thì cả hai cùng sai và FNR = 0 không có nghĩa. Trên đồ thị nhỏ, brute-force là chuẩn vàng — nhưng tác giả có chạy brute-force trên đồ thị **lớn** không? Nếu không, soundness chỉ được kiểm chứng trên đồ thị nhỏ."*

**Điều kiện khắc phục:**

| # | Yêu cầu | Cụ thể |
|---|---|---|
| 1 | **Brute-force trên đồ thị vừa** | Ít nhất 1.000 đồ thị nhỏ (≤ 200 đỉnh) với brute-force **đầy đủ**; FNR = 0 bắt buộc |
| 2 | **Oracle tiến vs lùy** | Trên đồ thị lớn, hai oracle phải **khớp** → bằng chứng gián tiếp cho oracle |
| 3 | **Báo cáo tỉ lệ khớp** oracle, không chỉ FNR | — |
| 4 | **Kiểm tra tính đặc biệt** | Kiểm tra nhãn ở **biên** (đường đi một cạnh, đường đi tối đa, đường đi rỗng) |
| 5 | **Tài liệu mô hình toán học đủ để độc lập tái lập** | Để người khác viết lại oracle và đối chiếu |

---

### 🔴 R3-2 (BLOCKER) — "Baseline tự cài → không công bằng"

**Reviewer nói:**
> *"13 baseline, nhưng phần lớn do tác giả tự cài. Nếu tác giả cài DLCR sai, kết luận 'APEX tốt hơn DLCR' là vô nghĩa. Tác giả có chạy bản gốc không?"*

**Điều kiện khắc phục:**

| # | Yêu cầu |
|---|---|
| 1 | **Tối thiểu 1–2 baseline gốc** phải chạy bản chính thức (nếu mã công khai) |
| 2 | **Nếu không được** → bài phải nói rõ: *"kết quả so sánh với DLCR/SEA 2025 là so sánh với bản thích nghi, không phải bản gốc"* |
| 3 | **Công bố mã** nguồn baseline để người khác kiểm chứng |
| 4 | **Không** dùng kết luận "nhanh hơn DLCR" nếu chỉ so với bản thích nghi | 
| 5 | Báo cáo **chi phí cài đặt baseline** (số dòng, nỗ lực) để reviewer đánh giá độ tin cậy |

---

### 🟠 R3-3 (MAJOR) — "Không có workload thực"

**Reviewer nói:**
> *"Toàn bộ đồ thị là tổng hợp. Bài tuyên bố ứng dụng cho AI agent nhưng không có log agent nào. Đây là bài đồ thị với một ví dụ vẽ."*

**Điều kiện khắc phục:**

| # | Yêu cầu | Lưu ý |
|---|---|---|
| 1 | Bộ generator phải **tạo ra** hình dạng gần workload thật | VD: độ sâu DAG, độ rộng đầu vào, phân bố nhãn |
| 2 | **Một** workload từ log provenance thật nếu thu được | Ẩn danh hoá; cần consent |
| 3 | **Nếu không thu được** → nói rõ trong bài và ghi rõ đây là hạn chế | Không giấu |
| 4 | **Không** biến việc thu thập dữ liệu thành một nghiên cứu riêng | Cap 2 tuần |

> **Xem `13_UNG_DUNG_AI_AGENT_SECURITY.md` §8 — giới hạn AL-1..AL-8 đã ghi nhận điều này.**

---

### 🟠 R3-4 (MAJOR) — "Ứng dụng agent chỉ là ví dụ vẽ"

**Reviewer nói:**
> *"Không có đánh giá định lượng nào cho phần agent. Bao nhiêu truy vấn được chứng nhận? Trên mô hình agent nào? So với cái gì? Đây là phần mà bài hứa là 'applied significance'."*

**Điều kiện khắc phục — bắt buộc có bảng:**

| # | Bảng | Nội dung |
|---|---|---|
| 1 | **Bảng ứng dụng agent** | Số truy vấn, số chứng nhận âm, tỉ lệ chứng nhận, FNR = 0, thời gian truy vấn |
| 2 | **So sánh hành vi** | So với phương pháp nhị phân (allow/deny) và phương pháp dựa trên heuristic: tỉ lệ cảnh báo, tỉ lệ bỏ sót, chi phí |
| 3 | **Mô hình agent** | Nêu rõ: mô hình nào, bao nhiêu bước, nguồn tin cậy/không tin cậy nào |
| 4 | **Chỉ ra giá trị của UNKNOWN** | Trong giám sát runtime, `UNKNOWN` cho phép **fallback chính xác** — đây là lợi thế *có thể đo* |

---

### 🟠 R3-5 (MAJOR) — "So sánh với hệ thống agent hiện có"

**Reviewer nói:**
> *"NeuroTaint, TTP, PACE đều tồn tại. Tác giả không so sánh với cái nào. 'Ứng dụng trọng điểm' mà không so sánh là không có nghĩa."*

**Điều kiện khắc phục:** So sánh ở **mức hành vi quan sát được** — không cần cài lại toàn bộ hệ thống:

| # | Chiều so sánh | Cách đo |
|---|---|---|
| 1 | Tỉ lệ phát hiện vi phạm | Cùng workload agent, cùng chính sách |
| 2 | Tỉ lệ báo động giả | Cùng workload sạch |
| 3 | Tỉ lệ bỏ sót | Đặc biệt quan trọng: phương pháp binary có thể bỏ sót |
| 4 | Chi phí truy vấn | |
| 5 | Hành vi khi **không chắc chắn** | Phương pháp của bài: `UNKNOWN` → fallback; phương pháp khác: quyết định nhị phân |

---

### 🟡 R3-6 (MINOR→MAJOR) — "Không thống kê"

**Điều kiện khắc phục:** Bootstrap CI, kiểm định Wilcoxon signed-rank cho cặp, báo cáo **hiệu ứng** (effect size), và nêu rõ số lần lặp.

---

### 🟡 R3-7 (MINOR) — "Không tái lập được"

**Điều kiện khắc phục:** Artifact + một lệnh + kiểm tra môi trường. Xem `14_SAN_PHAM_DONG_GOP_CONG_DONG.md` §7 (P6).

---

### 🟡 R3-8 (MINOR) — "Chi phí thực nghiệm có quá lớn không?"

**Reviewer nói:** *"Bài hứa giảm chi phí truy vấn nhưng tổng chi phí bao gồm build + update + fallback có thể lớn hơn DFS thuần trên workload nhỏ. Bài có báo cáo tổng chi phí không, hay chỉ chi phí truy vấn?"*

**Điều kiện khắc phục:** Bảng bắt buộc báo cáo **\(\operatorname{TC}(I,\mathcal{W})\)** đầy đủ, không chỉ chi phí truy vấn. Đây là điểm `08_MO_HINH_TOI_UU_HOA.md` đã nhấn mạnh.

---

## C.4. Điểm reviewer 3 sẽ hài lòng nếu

| # | Điều kiện |
|---|---|
| 1 | **FNR = 0** trên workload với **oracle độc lập** |
| 2 | Báo cáo **tổng** chi phí, không chỉ chi phí truy vấn |
| 3 | **Thừa nhận** rõ giới hạn của baseline tự cài |
| 4 | Artifact **chạy được** bằng một lệnh |
| 5 | Có **ít nhất một** so sánh với hệ thống agent hiện có |
| 6 | CI thống kê ở mọi bảng so sánh |

---

# PHẦN D — TỔNG HỢP: BẢNG ĐIỀU KIỆN KHẮC PHỤC

| # | Mã | Mức | Điều kiện khắc phục | Hạn chót | Người thực hiện |
|---|---|---|---|---|---|
| 1 | R1-1 | 🔴 | Chọn **một** đóng góp cốt lõi; viết lại phần đóng góp theo hai dòng | Tuần 6 | Tác giả |
| 2 | R1-2 | 🔴 | Định nghĩa \(\mathcal{F}\) **trước khi đo** | Tuần 8 | Tác giả |
| 3 | R2-1 | 🔴 | Đọc toàn văn TODS 2021; viết mục "Relationship to" | Tuần 4 | Tác giả |
| 4 | R2-2 | 🔴 | Đọc toàn văn ICDE 2023; đối chiếu ngữ nghĩa nhãn | Tuần 4 | Tác giả |
| 5 | R3-1 | 🔴 | Brute-force trên ≥1.000 đồ thị nhỏ; báo cáo tỉ lệ khớp oracle | Tuần 22 | Tác giả |
| 6 | R3-2 | 🔴 | Chạy ≥1 bản gốc; nếu không → nói rõ | Tuần 30 | Tác giả |
| 7 | R1-3 | 🟠 | Phân tích độ khó theo \(|L|\); giới thiệu họ Conjunctive | Tuần 10 | Tác giả |
| 8 | R1-4 | 🟠 | T1 gắn với bất biến epoch; có bổ đề | Tuần 16 | Tác giả |
| 9 | R2-3 | 🟠 | Mốc thời gian khảo sát + danh sách 2025–2026 | Tuần 12 | Tác giả |
| 10 | R2-4 | 🟠 | Trích dẫn CF/regular/RECON/monotone framework; giải thích khác biệt tham số | Tuần 10 | Tác giả |
| 11 | R2-5 | 🟠 | Bảng 4 dòng so sánh SEA 2025 (hoàn chỉnh/không nhãn/không ngân sách) | Tuần 12 | Tác giả |
| 12 | R2-6 | 🟡 | Nói thẳng metric là generalization | Tuần 14 | Tác giả |
| 13 | R3-3 | 🟠 | Đánh giá workload tổng hợp có hình dạng gần thật; log thật nếu có | Tuần 26 | Tác giả |
| 14 | R3-4 | 🟠 | Bảng ứng dụng agent định lượng | Tuần 34 | Tác giả |
| 15 | R3-5 | 🟠 | So sánh hành vi với ≥1 hệ thống agent hiện có | Tuần 36 | Tác giả |
| 16 | R1-5 | 🟡 | Bảng kế toán bộ nhớ trong bài; hai chế độ báo cáo | Tuần 14 | Tác giả |
| 17 | R1-6 | 🟡 | Chọn một lớp đồ thị–chính sách cụ thể | Tuần 18 | Tác giả |
| 18 | R1-7 | 🟡 | Bảng mô hình chi phí cụ thể | Tuần 14 | Tác giả |
| 19 | R1-8 | 🟡 | Hạ T2, T3 xuống cấp bổ đề | Tuần 16 | Tác giả |
| 20 | R3-6 | 🟡 | Bootstrap CI + Wilcoxon + effect size | Tuần 32 | Tác giả |
| 21 | R3-7 | 🟡 | Artifact + một lệnh | Tuần 40 | Tác giả |
| 22 | R3-8 | 🟡 | Báo cáo \(\operatorname{TC}\) đầy đủ | Tuần 30 | Tác giả |
| 23 | R2-7 | 🟡 | Tách bảng so sánh chức năng / hiệu năng | Tuần 12 | Tác giả |
| 24 | R2-8 | 🟡 | Cân nhắc đổi tên APEX | Tuần 10 | Tác giả |

---

# PHẦN E — KẾT LUẬN

## E.1. Đánh giá tổng thể

| # | Kết luận |
|---|---|
| 1 | **Không có lý do từ chối nào mang tính "chết người"** — tất cả đều xử lý được bằng công sức trong phạm vi |
| 2 | **24 điều kiện khắc phục**, trong đó 6 là 🔴 **bắt buộc** |
| 3 | 6 điều kiện 🔴 tập trung ở **hai** điểm: **cắt giảm claim cho đúng** và **kiểm chứng soundness** |
| 4 | **Ưu tiên số 1** của tác giả: đọc TODS 2021 + ICDE 2023 (Tuần 1–4). Mọi thứ khác phụ thuộc kết quả này |
| 5 | **Ưu tiên số 2**: chốt định nghĩa \(\mathcal{F}(B)\) trước khi có dữ liệu |
| 6 | **Ưu tiên số 3**: xây oracle + harness **trước** khi xây thuật toán — vì nó bảo vệ tác giả khỏi F-01/F-02/F-03 tái diễn |

## E.2. Nguyên tắc chung

> **Phản biện tốt không phải phản biện để phá — mà là phản biện để tác giả vô hiệu hoá trước khi reviewer thật đến.**
>
> Mỗi lý do từ chối ở trên đều có thể được "vô hiệu hoá" bằng tài liệu, bằng phép đo, hoặc bằng
> **thu hẹp claim một cách trung thực**. Trong ba cách đó, cách thứ ba — thu hẹp claim — là cách
> **rẻ nhất và thường bị bỏ qua nhất**.

---

## E.3. Nguồn tham khảo

- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/06_DONG_GOP_KHOA_HOC_COT_LOI.md` §4 (16 tuyên bố cấm N-1..N-16)
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/07_KHUNG_DINH_LY_VA_BO_DE.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/08_MO_HINH_TOI_UU_HOA.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/11_MA_TRAN_SO_SANH_CONG_TRINH_TRUOC.csv`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/12_PHUONG_PHAP_THUC_NGHIEM.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/13_UNG_DUNG_AI_AGENT_SECURITY.md` §8 (AL-1..AL-8)
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/14_SAN_PHAM_DONG_GOP_CONG_DONG.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/15_CHIEN_LUOC_CONG_BO_Q1.md`
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md`
- Chen & Singh. ACM TODS 2021. DOI `10.1145/3451159` — **chưa đọc toàn văn**
- ICDE 2023, recursive label-concatenated paths. DOI `10.1109/icde55515.2023.00013` — **chưa đọc toàn văn**
- TTP, VLDB 2025 — **chưa đọc toàn văn**
- Bulteau et al., SEA 2025 (append-only DAG, chain decomposition, \(O(1)\) query)
- DLCR, PVLDB 2022
- ACM Computing Surveys 2025/2026, reachability survey — `_tools/papers/CSUR2026_Reachability_Survey_FULL.md`
