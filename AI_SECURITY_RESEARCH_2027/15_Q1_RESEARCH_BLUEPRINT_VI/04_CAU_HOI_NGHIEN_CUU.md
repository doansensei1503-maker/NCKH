# CÂU HỎI NGHIÊN CỨU — Phase 35

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức giữ nguyên tiếng Anh.
>
> **Ba câu hỏi nghiên cứu, không thêm.** Mỗi câu hỏi có đủ mười mục bắt buộc:
> động cơ khoa học · khoảng trống · công trình liên quan · định nghĩa toán học · giả thuyết kiểm
> chứng được · đóng góp kỳ vọng · tiêu chí đánh giá · điều kiện bác bỏ · rủi ro thất bại · phương án
> dự phòng.

---

## 0. Vì sao ba câu hỏi, và vì sao không năm

Khung Phase 14 có năm RQ. Khi định hướng được thu hẹp, năm RQ trở thành nhiều quá:

| RQ cũ | Khu vực | Sự sống còn |
|---|---|---|
| RQ1 — Ngữ nghĩa nào cho phép chứng nhận âm tính? | Lý thuyết | **Gộp vào RQ1 mới** (và đã có sẵn: mô hình A đã chọn) |
| RQ2 — Chỉ mục đó phải lớn cỡ nào? (cận dưới) | Lý thuyết | **Chuyển thành RQ2 mới** (đặc trưng theo ngân sách, không cận dưới tổng quát) |
| RQ3 — Bảo trì với chi phí khấu hao? | Thuật toán | **→ RQ3 mới** |
| RQ4 — Tỉ lệ chứng nhận và tổng chi phí? | Thực nghiệm | **Trở thành phép đo của RQ2**, không phải RQ riêng |
| RQ5 — Soundness có sống sót qua tích sản nhãn? | Lý thuyết | **Trở thành phép đo của RQ1** — chính là điều kiện bác bỏ của RQ1 |

**Nguyên tắc:** một RQ chỉ tồn tại nếu nó **không thể được suy ra** từ RQ khác. Với ba RQ mới, không
câu nào là hệ quả của câu nào.

---

## RQ1 — CHỨNG NHẬN ÂM TÍNH SOUND VỚI CHỈ MỤC MỘT PHẦN

> **Làm thế nào xây dựng một chỉ mục một phần có thể chứng nhận chính xác sự không tồn tại của đường đi
> có ràng buộc nhãn?**

### 1.1 Động cơ khoa học

Tỉ lệ khả đạt trong đồ thị thực rất thấp — **VERIFIED FACT** (CSUR 2025/2026 §5.1, trích nguyên
văn: *"most queries are likely to return False"*). Hệ quả trực tiếp: phần lớn truy vấn nên được
trả lời `FALSE`. Nhưng với chỉ mục **đầy đủ** (DLCR, Chen & Singh, RLC), việc trả `FALSE` đòi
hỏi vật liệu hoá **bao đóng đầy đủ** — với DLCR là \(O(|V|\cdot|E|)\), với RLC là
\(O(|V|^2\cdot|\mathcal{L}|^k)\) không gian.

Chỉ mục **một phần** có thể trả `FALSE` nhanh hơn — **nhưng** chỉ nếu nó chứng nhận âm tính
**sound**. Chỉ mục một phần kiểu GRAIL có **âm tính giả**; chỉ mục một phần kiểu Landmark hướng
**dương tính giả**. Cả hai đều không chứng nhận được gì có ích cho một runtime monitor.

Đây là **khoảng trống mà chính ngành đã nói ra**: CSUR §5.1 phát biểu hai lần — *"Designing
partial indexes without false negatives for dynamic graphs remains an open challenge"* và *"For
path-constrained reachability queries, designing partial indexes without false negatives for dynamic
graphs remains an open challenge."*

### 1.2 Khoảng trống nghiên cứu

| # | Khoảng trống | Nguồn |
|---|---|---|
| G-1 | Không có chỉ mục **một phần** với **âm tính sound** cho truy vấn khả đạt ràng buộc nhãn trên đồ thị động | CSUR §5.1 (nguyên văn, hai lần) + `NOVELTY_VERIFICATION_REPORT.md` §3.1 (bốn chân, không dòng nào khớp) |
| G-2 | Không có điều kiện chứng nhận **được phát biểu và kiểm tra được** cho bài toán này | `COUNTER_EVIDENCE.md` CE-6 |
| G-3 | Không có phân biệt hình thức giữa âm tính giả và dương tính giả trong chỉ mục một phần | GAP-09 |
| G-4 | Nguyên tắc "siêu xấp xỉ bảo toàn" đã biết, nhưng việc nó **sống sót** qua tích sản nhãn là chưa biết | `FINAL_RESEARCH_FRAMEWORK.md` §9.4 (cảnh báo B-4) |

### 1.3 Công trình liên quan

| Công trình | Đóng góp | Mức độ liên quan | Còn lại gì |
|---|---|---|---|
| **GRAIL** (PVLDB 2010) | Chỉ mục một phần, âm tính giả | Cao (cơ chế) | Không âm tính sound |
| **BFL family** | Âm tính sound cho reachability tĩnh thuần | **Cao nhất** | Tĩnh, không nhãn |
| **Landmark** (SIGMOD 2017) | Một phần + ràng buộc tập nhãn, dương tính giả | Cao | Không âm tính sound |
| **DLCR** (PVLDB 2022) | Động + nhãn + đầy đủ | Cao | Không một phần |
| **Chen & Singh** (TODS 2021) | Tĩnh + nhãn + đầy đủ | Trung bình | Không động, không một phần |
| **RLC** (ICDE 2023) | Tĩnh + nối chuỗi + đầy đủ | Thấp (khác ngữ nghĩa) | Khác hẳn ngữ nghĩa |
| **Abstract interpretation** | Nguyên tắc siêu xấp xỉ bảo toàn | Cao (cơ chế) | Không phải chỉ mục; không có hiện thực nhãn động |
| **FMR / bounded-visit semantics** | Ngữ nghĩa ba giá trị | Trung bình | Không nhãn, không chỉ mục |
| **TTP** (Byrd 2026) | Đo biên soundness của taint trên provenance DAG | Cao (ứng dụng) | Không chỉ mục, không chứng nhận, không nhãn |

> **Lưu ý bắt buộc:** họ **BFL** là công trình liên quan **mạnh nhất** — nó đã cung cấp âm tính
> sound cho reachability tĩnh thuần. Bài báo **phải** trích dẫn nó, **không được** tuyên bố "chưa ai
> chứng nhận âm tính sound cho reachability". Đóng góp là **sự kết hợp** với động + ràng buộc nhãn
> + ngân sách bộ nhớ, **không phải** khái niệm chứng nhận âm tính.

### 1.4 Định nghĩa toán học

Trạng thái của RQ1: **PROPOSED DESIGN**. Cụ thể:

> Cho lịch sử chèn \(U1\) trên đồ thị có nhãn \(G_t\), và ngân sách bộ nhớ \(B\), tồn tại một chỉ
> mục một phần \(I\) với \(\operatorname{mem}(I)\le B\), sao cho với mọi truy vấn \(Q=(s,t,\mathcal{P})\):
> \[
> I(Q)=\mathsf{FALSE} \;\Longrightarrow\; \neg\exists\,\pi: s\leadsto t \text{ thỏa } \mathcal{P}
> \]

và tồn tại một **vị từ freshness** \(\mathrm{FRESH}(s,\mathcal{P}, t)\) — có tên, kiểm tra được,
có chi phí nêu rõ — sao cho:

\[
I(Q)=\mathsf{FALSE} \;\Longrightarrow\; \mathrm{FRESH}(s,\mathcal{P},t) \wedge \neg\exists\,\pi
\]

**FRESH là vật thể mở trung tâm.** Khung Phase 14 §11 (sửa đổi B-1) đã chỉ ra nó là đối tượng
chưa định nghĩa lớn nhất trong thiết kế. Ba yêu cầu bắt buộc cho một định nghĩa có ích:

1. **Tương đối chính sách** — `FRESH` phải là hàm của \((s, \mathcal{P}, \log\text{-insertions})\),
   không chỉ của đồ thị. Lý do: một nút chèn sau khi \(S[s]\) được tính có thể tạo đường đi thỏa mới
   **mà không tạo cặp khả đạt mới**.
2. **Sound** — `FRESH(s,P)` ⟹ không có đường đi thỏa \(s\leadsto t\) nào được tạo ra sau khi \(S[s]\)
   được tính.
3. **Kiểm tra được với chi phí nêu rõ** — nếu nó phải quét log chèn thì nhánh `FALSE` không rẻ,
   và ý nghĩa của \(\mathrm{CR}^+\) thay đổi.

> **Đính chính Phase 51 — định nghĩa toán học của RQ1 phải nêu đúng biến tóm tắt.**
> Vì truy vấn âm tính sound là **chiều ngược** của chiều bảo hàm, tóm tắt **siêu xấp xỉ** (tối đa)
> **không** suy ra được nhánh \(\mathsf{FALSE}\). Kiểm chứng trực tiếp trên DAG ngẫu nhiên
> (6 000 mẫu, đường đi không rỗng; script `_tools/audit/phase51_verify_v2.py`): tóm tắt **tối đa**
> vi phạm âm tính sound **0** lần **nhưng** vi phạm phép dương tính **1 809 / 3 412 (53,02 %)**;
> tóm tắt **tối thiểu** \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) vi phạm **0** lần ở **cả hai**
> chiều.
>
> Vì vậy định nghĩa đúng của RQ1 chỉ cần yêu cầu chỉ mục có **một** biến tóm tắt **tối thiểu**,
> dùng cho **cả** dương tính và âm tính:
>
> \[
> I(Q)=\mathsf{FALSE} \;\Longrightarrow\;
> \Bigl[\nexists\,\pi : s\leadsto t \text{ thỏa } \mathcal{P}\Bigr]
> \;\wedge\;
> \Bigl[\nexists\, x\in S[s] \text{ với } x\subseteq P \text{ cho } P\in\mathcal{P}\Bigr]
> \]
>
> Tóm tắt **tối đa** **không** được dùng để suy ra \(\mathsf{FALSE}\) (và cũng không dùng
> được để suy ra \(\mathsf{TRUE}\)). Xem `07_KHUNG_DINH_LY_VA_BO_DE.md` D-4 và
> `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3, §4.

> **Ba cơ chế đã được đề xuất trong khung cũ** — và đánh giá của chúng **thay đổi** dưới phạm vi
> mới:
>
> | Cơ chế | Chi phí | Đánh giá mới |
> |---|---|---|
> | **(a) Tóm tắt có phiên bản** — giữ \(S[s]\) cùng đuôi chèn từ \(\tau(s)\) | Bộ nhớ cho đuôi | **Được ưu tiên.** Nhưng "đuôi" phải được định nghĩa sao cho FRESH kiểm tra được trong thời gian con |
> | **(b) Kiểm chứng lười** — đánh dấu bẩn, tính lại khi cần | Chi phí cập nhật phụ thuộc chính sách | **Không phù hợp** với RQ1: nó làm \(\mathrm{CR}^+\) phụ thuộc lịch sử truy vấn |
> | **(c) Làm yếu bảo đảm** — `FALSE` nghĩa là "không có đường đi thỏa **tại epoch** \(\tau(s)\)" | — | **Loại bỏ.** Phá vỡ bảo đảm an ninh. Không được dùng |

### 1.5 Giả thuyết kiểm chứng được

| ID | Giả thuyết | Trạng thái | Cách kiểm chứng |
|---|---|---|---|
| **H1-a** | Tồn tại một cấu trúc tóm tắt một phần, đóng dưới phép join trên antichain, với **một** biến tóm tắt \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) (phần tử **tối thiểu**), **bảo toàn tính đúng đắn ở cả hai chiều** (dương tính *và* âm tính sound) khi áp dụng mô hình U1 | **RESEARCH HYPOTHESIS** | Chứng minh bổ đề (P2 + P4 trên \(\operatorname{amin}\)); **và** differential test với oracle |
| **H1-b** | Tồn tại một vị từ `FRESH` có tên, kiểm tra được, chi phí \(O(\mathrm{polylog}\,n)\) hoặc \(O(1)\), thỏa mãn yêu cầu sound ở §1.4 | **RESEARCH HYPOTHESIS** | Chứng minh; đo chi phí thực tế |
| **H1-c** | Kết hợp H1-a và H1-b, tồn tại một chỉ mục sound trên U1 | **RESEARCH HYPOTHESIS** | **Định lý T1** — xem `07_KHUNG_DINH_LY_VA_BO_DE.md` |
| **H1-d** | Với ngân sách bộ nhớ hữu hạn, \(\mathrm{CR}^{+}\) **không** bằng 1 trong trường hợp xấu nhất | **RESEARCH HYPOTHESIS** | Chứng minh phản chứng, hoặc đo trên workload đặc biệt |

> **H1-d là giả thuyết quan trọng và thường bị bỏ qua.** Một chỉ mục có thể sound **và** vô dụng
> (không bao giờ chứng nhận gì). Nếu H1-d đúng, nó **vẫn là một kết quả có giá trị** — nó nói
> chính xác cái giá của bảo đảm soundness. Xem `07_KHUNG_DINH_LY_VA_BO_DE.md` (T2, T4).

### 1.6 Đóng góp kỳ vọng

| Mức | Nội dung |
|---|---|
| **Tối thiểu** | Phát biểu chính xác điều kiện chứng nhận (FRESH) + chứng minh soundness của một cấu trúc tóm tắt cụ thể trên U1 + differential harness xác nhận \(\mathrm{FNR}=0\) |
| **Mục tiêu Q1** | Thêm: đặc trưng trade-off bộ nhớ–chứng nhận (T4) + so sánh với 8 baseline trên cùng workload + kết luận rõ về ranh giới hiện thực |
| **Kéo dài (stretch)** | Thêm: phân tích phân bố nhãn mà khiến cơ chế thất bại + mở rộng lên U2 |

### 1.7 Tiêu chí đánh giá

| Tiêu chí | Mức tối thiểu | Mức mục tiêu Q1 |
|---|---|---|
| \(\mathrm{FNR}\) | **= 0** trên ≥ \(10^5\) truy vấn ngẫu nhiên + nguyên nhân cố ý | = 0 trên ≥ \(10^6\), kèm báo cáo độ bao phủ |
| \(\mathrm{CR}^{+}\) | Đo được, > D-1 | Vượt D-1 đáng kể trên ít nhất một lớp workload |
| Tổng chi phí | Đo được | **Nhỏ hơn DFS có bộ lọc nhãn** trên ít nhất một lớp workload |
| Độ bao phủ phép đo | Có báo cáo sai số (≥5 instance/cấu hình) | Có CI bootstrap |
| \(\mathrm{mem}(I)\) | Đo bằng byte, nêu rõ có tính đồ thị không | + đường biên so sánh các cấu trúc |

### 1.8 Điều kiện bác bỏ

> **RQ1 bị bác bỏ khi và chỉ khi** một trong các điều sau xảy ra:
>
> | # | Điều kiện bác bỏ | Hệ quả |
> |---|---|---|
> | **RB-1.1** | Chứng minh được rằng **không tồn tại** chỉ mục một phần sound-negative với bộ nhớ dưới ngân sách \(B\) cho bất kỳ cấu trúc nào trên lớp đồ thị đích | **Kết quả âm có giá trị** → nhánh D-C (đặc trưng hóa). Đây là kết quả âm **có thể công bố** |
> | **RB-1.2** | Phase 39 phát hiện một chỉ mục partial sound-negative cho LCR động đã tồn tại | **Đóng góp lý thuyết sụp** → thu hẹp hoặc đổi mô hình truy vấn sang B |
> | **RB-1.3** | Không tồn tại một vị từ FRESH đạt cả ba yêu cầu §1.4 | Thuật toán phải chuyển sang phương án "bản ghi đầy đủ" → mất tính một phần |
> | **RB-1.4** | Tác giả không chứng minh được T1 trong ngân sách thời gian | Hạ xuống đóng góp **thực nghiệm + công cụ** (nhánh D-D) |

> **Lưu ý quan trọng:** RB-1.1 **không phải** là thất bại. Kết quả âm "sound-partial là bất khả thi
> dưới ngân sách X" **là một đóng góp khoa học**, và khung Phase 14 đã chuẩn bị cho nhánh này. Điều
> duy nhất không chấp nhận được là **không xác định** — tức là không trả lời câu hỏi.

### 1.9 Rủi ro thất bại

| Rủi ro | Khả năng | Tác động | Giảm thiểu |
|---|---|---|---|
| Cơ chế antichain **không** bảo toàn siêu xấp xỉ khi có nhãn | Trung bình | Rất cao — mất T1 | Bổ đề siêu xấp xỉ là việc đầu tiên; harness bắt sớm (F-02) |
| FRESH không kiểm tra được trong thời gian con | Trung bình | Cao — \(\mathrm{CR}^+\) mất ý nghĩa | Xét cơ chế (a) trước; đo chi phí sớm |
| Nhãn trên đường đi tăng chi phí bộ nhớ theo cấp số mũ | Trung bình | Cao | Ràng buộc \(\sigma\) và họ chính sách; đây là nội dung của RQ2 |
| Reviewer coi đóng góp là "chỉ là siêu xấp xỉ" | Trung bình | Trung bình | Trích dẫn đúng dòng abstract interpretation; đóng góp là **tổ hợp** + điều kiện chứng nhận + trade-off |
| Prototype hiện có sai soundness (F-01/F-02/F-03) làm mất uy tín sớm | **Cao** | Cao | Viết lại oracle + harness **trước**, không dùng lại prototype |

### 1.10 Phương án dự phòng

| Nếu | Chuyển sang |
|---|---|
| RB-1.2 (đã có công trình) | **Thu hẹp mô hình truy vận sang B**; giữ lại khung lý thuyết; xây lại cơ chế tóm tắt |
| RB-1.1 (không tồn tại) | **Nhánh D-C**: đặc trưng hóa — "với ngân sách \(B\), \(\mathrm{CR}^{+}\) bị chặn trên trên bởi cấu trúc nào?" Đây là **kết quả âm có giá trị** |
| RB-1.3 (không có FRESH) | **Từ bỏ chứng nhận âm tính**; chuyển sang "chỉ mục một phần với đảm bảo giảm chặn" (weaker guarantee, phải nêu rõ) → đánh giá lại mức đóng góp |
| RB-1.4 (không chứng minh được T1) | **Nhánh D-D**: công cụ + định nghĩa + harness + phép đo. Đây là nhánh **có giá trị độc lập** (xem `14_SAN_PHAM_DONG_GOP_CONG_DONG.md`) |

---

## RQ2 — ĐÁNH ĐỔI BỘ NHỚ – KHẢ NĂNG CHỨNG NHẬN

> **Làm thế nào tối ưu hoá khả năng chứng nhận không khả đạt dưới ngân sách bộ nhớ giới hạn?**

### 2.1 Động cơ khoa học

Khung cũ nói "sub-quadratic space" — một **thuộc tính định tính** của một cấu trúc cụ thể. Điều đó
không trả lời câu hỏi thực tế: **với một ngân sách bộ nhớ cụ thể, ta chứng nhận được bao nhiêu?**
và **chi phí đổi một đơn vị bộ nhớ lấy một đơn vị khả năng chứng nhận là bao nhiêu?**

Đây là câu hỏi mà một người thiết kế runtime monitor thực sự cần: họ có 512 MB cho chỉ mục, và
muốn biết có nên dùng 64 MB hay 256 MB.

### 2.2 Khoảng trống nghiên cứu

| # | Khoảng trống | Nguồn |
|---|---|---|
| G-5 | Không có đặc trưng không gian của chỉ mục sound-partial **theo độ phức tạp nhãn** | GAP-08 |
| G-6 | Không có đặc trưng theo **chính sách** | `OPEN_PROBLEMS.md` GAP-08 |
| G-7 | Không có đặc trưng theo **tỉ lệ khả đạt** | CSUR §5.1 nêu đây là biến chi phối nhưng không ai đặc trưng |
| G-8 | Metric đánh giá chưa thống nhất | GAP-06 |

### 2.3 Công trình liên quan

| Công trình | Đóng góp | Còn lại gì |
|---|---|---|
| **Landmark** (SIGMOD 2017) | Trade-off không gian/độ chính xác với ngân sách nhãn | Âm tính **không** sound; tĩnh |
| **BFL family** | Cấu trúc âm tính sound cho tĩnh | Không có phân tích trade-off dưới ngân sách |
| **RLC** (ICDE 2023) | Đặc trưng không gian \(O(|V|^2|\mathcal{L}|^k)\) | Là **đầy đủ**; đặc trưng của cái giá phải trả |
| **DLCR** (PVLDB 2022) | \(O(|V|\cdot|E|)\) | Đầy đủ |
| **CSUR 2025 §5.1** | Nêu tỉ lệ khả đạt là biến chi phối | Không đặc trưng trade-off |

### 2.4 Định nghĩa toán học

> Cho một lớp đồ thị \(\mathcal{G}\), một họ chính sách \(\mathscr{P}\), một workload \(\mathcal{W}\),
> và một tham số ngân sách \(B\), định nghĩa:
>
> \[
> \mathrm{CR}^+(B) \;=\; \max_{\substack{I : \operatorname{mem}(I)\le B\\ I \text{ sound trên } \mathcal{G}(\mathscr{P},\mathcal{W})}} \;\mathrm{CR}^+(I)
> \]
>
> và **đường biên** \(\mathcal{F}(B) = \mathrm{CR}^+(B)\) là đối tượng nghiên cứu.

**Ba tham số phải được nêu trong mọi phát biểu:** \(\sigma = |\mathcal{L}|\), lớp đồ thị, và họ chính
sách. Một tuyên bố đặc trưng không nêu ba tham số này là **vô nghĩa**.

### 2.5 Giả thuyết kiểm chứng được

| ID | Giả thuyết | Trạng thái |
|---|---|---|
| **H2-a** | Tồn tại một tham số cấu hình \(\theta\) (ví dụ: số mức antichain tối đa, ngân sách bit cho mỗi đỉnh) để \(\mathrm{CR}^+\) tăng **đơn điệu** theo \(\theta\), và \(\mathrm{CR}^+\) đạt một **giá trị bão hoà** khi \(\theta\) đủ lớn | **RESEARCH HYPOTHESIS** |
| **H2-b** | Đường biên \(\mathcal{F}(B)\) có dạng đặc trưng được, ví dụ lớp \(\Theta(B^\alpha)\) với \(\alpha < 1\), cho một lớp đồ thị cụ thể | **RESEARCH HYPOTHESIS** — đây là kết quả lý thuyết mạnh nhất nếu chứng minh được |
| **H2-c** | Độ dốc của \(\mathcal{F}\) phụ thuộc vào \(\sigma\) và họ chính sách theo cách **định lượng được** | **RESEARCH HYPOTHESIS** |
| **H2-d** | Tồn tại một lớp workload mà **mọi** chỉ mục sound-partial đều có \(\mathrm{CR}^{+}\) bị chặn trên bởi một hằng số < 1 | **RESEARCH HYPOTHESIS** — kết quả âm có giá trị |

### 2.6 Đóng góp kỳ vọng

| Mức | Nội dung |
|---|---|
| **Tối thiểu** | Đường biên thực nghiệm \(\mathcal{F}(B)\) trên một lớp đồ thị + một họ chính sách, đo bằng một thuật toán cụ thể, **kèm** một lập luận rằng nó không phải artefact của thuật toán |
| **Mục tiêu Q1** | Đặc trưng lý thuyết của \(\mathcal{F}(B)\) cho một lớp đồ thị + chứng minh H2-b hoặc H2-c + so sánh đường biên với các cấu trúc thay thế |
| **Kéo dài (stretch)** | Đặc trưng cho **hai** lớp chính sách + đặc trưng sự phụ thuộc vào thứ tự chèn |

### 2.7 Tiêu chí đánh giá

| Tiêu chí | Mức tối thiểu | Mức mục tiêu Q1 |
|---|---|---|
| Đường biên đo được | ≥ 5 điểm ngân sách, ≥5 instance/cấu hình, có sai số | ≥ 8 điểm, có CI |
| Độc lập với thuật toán | Bằng chứng rằng đường biên không chỉ là artefact của **một** cấu trúc | So sánh ≥3 cấu trúc thay thế (antichain, bitset, lọc tôpô, chỉ mục theo chính sách) |
| Ba tham số nêu rõ | \(\sigma\), lớp đồ thị, họ chính sách | + phụ thuộc định lượng |
| Không tối ưu trên dữ liệu đánh giá | Cấu hình chọn trên bộ tinh chỉnh riêng | Công bố cả hai bộ |

### 2.8 Điều kiện bác bỏ

| # | Điều kiện | Hệ quả |
|---|---|---|
| **RB-2.1** | Đường biên phụ thuộc hoàn toàn vào lựa chọn cấu trúc, và một cấu trúc đơn giản (ví dụ: bitset) vượt trội | Đóng góp lý thuyết rỗng → phải đổi sang **đặc trưng theo cấu trúc** (một bài khác) |
| **RB-2.2** | \(\mathrm{CR}^{+}\) không tăng đơn điệu theo ngân sách — có điểm giảm | Vấn đề thiết kế tham số cấu hình → phải giải thích hiện tượng, không được giấu |
| **RB-2.3** | Không thể đặc trưng lý thuyết nào trong thời gian cho phép | Hạ xuống đóng góp **thực nghiệm** về trade-off |

### 2.9 Rủi ro thất bại

| Rủi ro | Khả năng | Tác động | Giảm thiểu |
|---|---|---|---|
| Đường biên phụ thuộc artefact của thuật toán | **Cao** | Cao | Bắt buộc so sánh ≥3 cấu trúc; đây là điểm reviewer graph-algorithm sẽ đánh |
| Không có lớp đồ thị "tự nhiên" nào tạo ra trade-off thú vị | Trung bình | Cao | Chọn lớp đồ thị theo **tỉ lệ khả đạt** và **độ rộng**, không theo benchmark có sẵn |
| Cấu hình tốn thời gian tinh chỉnh quá nhiều | Trung bình | Trung bình | Cấu hình đơn giản, tinh chỉnh trên bộ nhỏ tách biệt |
| H2-b quá khó chứng minh | **Cao** | Trung bình | Chấp nhận kết quả thực nghiệm + đặc trưng định tính; H2-b là **stretch** |

### 2.10 Phương án dự phòng

| Nếu | Chuyển sang |
|---|---|
| RB-2.1 | **Đặc trưng theo cấu trúc**: "mỗi cấu trúc có đường biên riêng; không có cấu trúc trội lận" — đây là một kết quả thú vị và hữu ích cho cộng đồng |
| RB-2.2 | Báo cáo hiện tượng + giải thích; đây là một phát hiện, không phải thất bại |
| RB-2.3 | Chuyển RQ2 thành **phụ** của RQ1; đóng góp chính là T1 + T4 định tính |

---

## RQ3 — BẢO TRÌ TĂNG DẦN

> **Làm thế nào duy trì tính đúng đắn và hiệu quả của chỉ mục khi đồ thị liên tục được bổ sung mà
> không cần xây dựng lại toàn bộ?**

### 3.1 Động cơ khoa học

Một runtime monitor phải trả lời truy vấn **trong khi** đồ thị đang lớn lên. Xây lại chỉ mục từ
đầu sau mỗi lần chèn là không chấp nhận được.

Nhưng có một xung đột thật: **tính bất biến của tóm tắt** (tóm tắt đỉnh \(v\) được tính một lần
khi \(v\) được chèn) là điều kiện cho soundness dưới mô hình U1 — và nó **mâu thuẫn** với việc
duy trì một chứng nhận âm tính sau khi có đường đi mới.

Đây chính là lớp lỗi F-01/F-03. Và nó **không chỉ là lỗi implementation** — nó là hệ quả của
một quyết định thiết kế. Khung Phase 14 §9.5 nói thẳng:

> "This is exactly the workspace's F-01/F-03 defect class, and it is why soundness cannot be
> asserted from the design sketch — it must be proved and then verified by the harness."

### 3.2 Khoảng trống nghiên cứu

| # | Khoảng trống | Nguồn |
|---|---|---|
| G-9 | Không có cơ chế bảo trì **khấu hao** cho chỉ mục sound-partial trên đồ thị append-only | GAP-03 |
| G-10 | Không có cơ chế **vô hiệu hoá chứng nhận** (certificate invalidation) cho bài toán nhãn-động | `OPEN_PROBLEMS.md` GAP-03 |
| G-11 | Chi phí cập nhật của chỉ mục one-label-đầy đủ đã biết, nhưng của chỉ mục **một phần** chưa | — |

### 3.3 Công trình liên quan

| Công trình | Cơ chế cập nhật | Mức độ liên quan | Còn lại gì |
|---|---|---|---|
| **SEA 2025** (Bulteau et al.) | Append-only, **chính xác**, truy vấn \(O(1)\) | **Cao nhất** | **Không có nhãn.** Đây là đối thủ gần nhất |
| **DLCR** (PVLDB 2022) | Chèn + xóa, đầy đủ | Cao | Không một phần; không âm tính sound |
| **DBL** (2021) | Chèn, đầy đủ | Thấp | Không nhãn |
| **DAGGER** (2013) | Động đầy đủ | Thấp | Không nhãn |
| **M2HL** (PVLDB 2025) | Bảo trì 2-hop labeling song song | Thấp | Không một phần |

> **Kỳ vọng ban đầu của reviewer (CE-3):** "chân tranh gần nhất trong mô hình cập nhật là *plain*".
> SEA 2025 làm việc trên reachability thuần, append-only, chính xác, truy vấn \(O(1)\) — **không có
> nhãn**. Vì vậy nó **không** cung cấp chứng nhận âm tính có ràng buộc nhãn, và không lấp được khoảng
> trống. Nhưng nó làm đặt mức chuẩn cho **chi phí cập nhật**, và bài báo phải đo được ở cùng mức.

### 3.4 Định nghĩa toán học

Trạng thái: **PROPOSED DESIGN**.

> Với một lịch sử chèn \(U1\), tồn tại một quy trình cập nhật \(\mathsf{Upd}\) sao cho sau mỗi phép
> chèn \(v\), chỉ mục \(I_t\) trên \(G_t\) thỏa:
> 1. **Bảo toàn soundness:** \(\operatorname{Sound}(I_t)\) theo nghĩa §1.4;
> 2. **Bảo toàn tính đầy đủ một phần:** các truy vấn trả `TRUE` trước đó vẫn trả `TRUE`;
> 3. **Chi phí khấu hao:** với một hàm tiềm năng \(\Phi\) định nghĩa trên trạng thái chỉ mục,
>    \(\sum_{\text{insert}} T_{\text{ins}} \le \alpha \cdot \Phi(I_n) - \Phi(I_0) + \beta |V_n|\).

**Vì sao dạng này và không phải "O(1) mỗi lần chèn":** khung Phase 14 đã sửa H4 theo đúng lý do
này (sửa M-2): dạng \(O(1)\) trên mỗi lần chèn "gần như chắc chắn sai". Dạng khấu hao với hàm tiềm
năng là dạng chuẩn và có thể chứng minh được.

### 3.5 Giả thuyết kiểm chứng được

| ID | Giả thuyết | Trạng thái |
|---|---|---|
| **H3-a** | Tồn tại một hàm tiềm năng \(\Phi\) sao cho tổng chi phí cập nhật trên một lịch sình chèn bất kỳ bị chặn trên bởi \(\alpha\Phi(I_n) + \beta|V_n|\), với \(\beta\) **phụ thuộc có kiểm soát** vào \(\sigma\) và họ chính sách | **RESEARCH HYPOTHESIS** |
| **H3-b** | Tồn tại một quy trình **vô hiệu hoá chứng nhận** (certificate invalidation) để khi thêm một cạnh, các chứng nhận âm bị ảnh hưởng được **nhận diện** (không nhất thiết vô hiệu hoá toàn bộ) mà không quét lại đồ thị | **RESEARCH HYPOTHESIS** |
| **H3-c** | Chi phí cập nhật khấu hao **không phụ thuộc** vào số truy vấn đã phát sinh (tức không phụ thuộc chính sách đã dùng) | **RESEARCH HYPOTHESIS** |

> **H3-c là giả thuyết quan trọng về mặt thực tế.** Cơ chế (b) "kiểm chứng lười" của khung cũ làm
> chi phí cập nhật **phụ thuộc chính sách** — tức phụ thuộc lịch sử truy vấn. Điều đó có thể chấp
> nhận được trong một số ứng dụng, nhưng nó làm \(\mathrm{CR}^{+}\) phụ thuộc workload, và như §6.1
> của `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` đã nêu, đó là một dạng tối ưu hoá trên workload.

### 3.6 Đóng góp kỳ vọng

| Mức | Nội dung |
|---|---|
| **Tối thiểu** | Một quy trình cập nhật **sound** trên U1 (dù cho chi phí khấu hao kém) + đo chi phí cập nhật thực nghiệm + bằng chứng soundness sau nhiều lần chèn |
| **Mục tiêu Q1** | Chứng minh khấu hao với hàm tiềm năng cụ thể (H3-a) + cơ chế vô hiệu hoá chứng nhận (H3-b) + so sánh chi phí cập nhật với SEA 2025 (cùng mô hình append-only) |
| **Kéo dài (stretch)** | Mở rộng lên U2 (edge-insert) + phân tích phụ thuộc thứ tự chèn |

### 3.7 Tiêu chí đánh giá

| Tiêu chí | Mức tối thiểu | Mức mục tiêu Q1 |
|---|---|---|
| Soundness sau cập nhật | \(\mathrm{FNR}=0\) sau ≥1000 lần chèn xen kẽ truy vấn | ≥\(10^5\), với các thứ tự chèn khác nhau |
| Chi phí cập nhật | Đo được, báo cáo p50/p95/p99 | + khấu hao khớp lý thuyết trong sai số đo |
| So sánh SEA 2025 | Cùng mô hình append-only, cùng workload | + cùng ngân sách bộ nhớ |
| Phụ thuộc thứ tự chèn | Báo cáo cho ≥2 thứ tự (tôpô và đối nghịch) | + phân tích ảnh hưởng |

> **Bắt buộc:** khung Phase 14 §18 đã yêu cầu báo cáo kết quả **theo thứ tự chèn** (tôpô vs đối
> nghịch) — vì toàn bộ vấn đề freshness là về thứ tự chèn, và đánh giá một thứ tự duy nhất sẽ bỏ sót
> đúng lớp lỗi mà đề tài nghiên cứu.

### 3.8 Điều kiện bác bỏ

| # | Điều kiện | Hệ quả |
|---|---|---|
| **RB-3.1** | Không tồn tại cơ chế bảo trì sound với chi phí **bất kỳ** trên U1 | Phải xem lại cả bài toán — có thể phải nới mô hình (ví dụ: cho phép cập nhật nhãn) |
| **RB-3.2** | Chi phí cập nhật bất khả chấp nhận (lớn hơn quét lại) | Phải chuyển sang **chỉ mục theo chính sách** (xây lại khi chính sách đổi) → thu hẹp mô hình workload |
| **RB-3.3** | Chi phí cập nhật phụ thuộc chính sách một cách không kiểm soát | Bỏ H3-c; bài báo phải nói rõ giới hạn |

### 3.9 Rủi ro thất bại

| Rủi ro | Khả năng | Tác động | Giảm thiểu |
|---|---|---|---|
| Xung đột bất biến–soundness không giải quyết được | **Trung bình-cao** | Rất cao | Đây là lý do `FRESH` là đối tượng trung tâm; bắt đầu sớm |
| Cơ chế vô hiệu hoá chứng nhận quá đắt | Trung bình | Cao | Xét cơ chế (a) trước; đo chi phí sớm |
| Chi phí cập nhật tăng theo \(|V|\) (không khấu hao được) | Trung bình | Trung bình | Chấp nhận \(\beta|V|\) trong phát biểu; đó vẫn là kết quả |
| Reviewer hỏi "so với xây lại thì sao?" | **Cao** | Trung bình | **Phải** có cột "rebuild from scratch" trong bảng chi phí cập nhật |

### 3.10 Phương án dự phòng

| Nếu | Chuyển sang |
|---|---|
| RB-3.1 | Xem lại mô hình cập nhật: cho phép **thay đổi nhãn** với theo dõi chứng nhận đã dùng → đây là một bài toán thú vị hơn nhiều, và là **OPEN QUESTION** đã ghi ở §1.2 |
| RB-3.2 | **Chỉ mục theo chính sách**: xây lại khi chính sách đổi, giữ nguyên giữa các truy vấn cùng chính sách. Đây là một trong các hướng ứng viên trong `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md` |
| RB-3.3 | Báo cáo giới hạn; đóng góp RQ3 thu hẹp thành "bảo trì sound với chi phí phụ thuộc chính sách" |

---

## 2.1. Bảng tổng hợp ba RQ

| | **RQ1** — Chứng nhận âm sound | **RQ2** — Trade-off bộ nhớ | **RQ3** — Bảo trì tăng dần |
|---|---|---|---|
| Loại | Lý thuyết + thuật toán | Lý thuyết + thực nghiệm | Lý thuyết + thuật toán |
| Định lý liên quan | T1, T2 | T4 | T3 |
| Giả thuyết chính | H1-a..d | H2-a..d | H3-a..c |
| Phép đo chính | \(\mathrm{FNR}=0\), \(\mathrm{CR}^+\) | Đường biên \(\mathcal{F}(B)\) | Chi phí cập nhật khấu hao |
| Điều kiện bác bỏ | RB-1.1..1.4 | RB-2.1..2.3 | RB-3.1..3.3 |
| Kết quả âm còn giá trị? | **Có** (RB-1.1) | **Có** (RB-2.2, RB-2.3) | **Có** (RB-3.3) |
| Baseline chính | Landmark, BFL, DLCR | Bitset, lọc tôpô, chỉ mục theo chính sách | **SEA 2025**, DLCR |

---

## 2.2. Vì sao RQ5 cũ biến thành phép đo của RQ1

RQ5 cũ hỏi: *"Does soundness survive the label product?"*. Đây **không phải** một RQ độc lập, vì:

- Nếu câu trả lời là "không" → RQ1 bị bác bỏ (RB-1.1). Kết luận về RQ5 **là** kết luận về RQ1.
- Nếu câu trả lời là "có" → RQ1 được xác nhận, và RQ5 trở thành **điều kiện** của T1.

Vì vậy RQ5 được **hạ thành phép đo**: nó là **điều kiện bác bỏ** của RQ1, không phải một câu hỏi riêng.

> **Tên gọi lại để tránh hiểu nhầm:** trong bộ khung này, "soundness survives the label product" được
> gọi là **điều kiện bác bỏ RB-1.1** của RQ1, và được đo bằng **phép đo A3**: tỉ lệ chứng nhận trên
> lớp đồ thị có nhãn so với lớp không nhãn, cùng cấu trúc, cùng ngân sách.

---

## 3. Những gì tài liệu này **không** làm

- **Không** chứng minh H1-*, H2-*, H3-*. Đó là việc của tác giả.
- **Không** chọn thuật toán. Xem `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md`.
- **Không** tuyên bố khoảng trống tồn tại sau Phase 39 — đó là điều kiện tiên quyết của RB-1.2.
- **Không** đề xuất RQ thứ tư. Ba RQ là đủ; thêm RQ là thêm việc mà 1.950 giờ không chở được.

---

## 4. Nguồn tham khảo

**Nguồn nội bộ:**
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` §6–§8, §10, §11
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/COUNTER_EVIDENCE.md` CE-3, CE-4, CE-6
- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` GAP-02, GAP-03, GAP-06, GAP-08, GAP-09
- `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/ALGORITHM_REVIEW.md` §2.1, §3
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md` §3, §4, §6
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md`

**Tài liệu tham khảo đã xác minh:**
- CSUR 2025/2026 Reachability Indexing Survey — DOI `10.1145/3776737`, §5.1
- Chen & Singh, ACM TODS 46(2):1–50, 2021 — DOI `10.1145/3451159` — **ABSTRACT_ONLY**
- Zhang et al., ICDE 2023, pp. 67–81 — DOI `10.1109/icde55515.2023.00013` — **FULL_TEXT_READ**
- Byrd, A., Zenodo preprint 2026 — DOI `10.5281/zenodo.20793383` — **FULL_TEXT_READ**
- DLCR, PVLDB 15(8):1645–1657, 2022 — DOI `10.14778/3529337.3529348`
- Landmark Indexing, SIGMOD:345–358, 2017 — DOI `10.1145/3035918.3035955`
- Bulteau et al., *Incremental Reachability Index*, SEA 2025 — DOI `10.4230/LIPIcs.SEA.2025.9`
- GRAIL, PVLDB 3(1–2):32–41, 2010 — DOI `10.14778/1920841.1920879`
- DAGGER, arXiv 1301.0977 — DOI `10.48550/arxiv.1301.0977`
- DBL — DOI `10.14778/3467861.3467873`
