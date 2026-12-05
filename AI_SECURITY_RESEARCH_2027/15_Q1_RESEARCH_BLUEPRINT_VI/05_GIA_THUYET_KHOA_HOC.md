# GIẢ THUYẾT KHOA HỌC — Phase 35

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức, mã định danh giữ nguyên tiếng Anh.
>
> ## ⚠ KHÔNG GIẢ THUYẾT NÀO ĐÃ ĐƯỢC KIỂM CHỨNG
>
> Tất cả giả thuyết dưới đây ở trạng thái **RESEARCH HYPOTHESIS**. Không giả thuyết nào có bằng
> chứng ủng hộ hay bác bỏ tại thời điểm này. Tài liệu này **thiết kế** cách kiểm chứng, không
> **kiểm chứng**.
>
> Nguồn: `04_CAU_HOI_NGHIEN_CUU.md` §1.5, §2.5, §3.5. Tài liệu này gom, chuẩn hoá định dạng và bổ
> sung **cơ chế bác bỏ** cụ thể cho từng giả thuyết.

---

## 0. Nguyên tắc

| # | Nguyên tắc | Vì sao |
|---|---|---|
| 1 | Mỗi giả thuyết phải **kiểm chứng được** — tức có một phép thực nghiệm hoặc một phép chứng minh quyết định | Nếu không, nó là niềm tin |
| 2 | Mỗi giả thuyết phải có **điều kiện bác bỏ** cụ thể | Để việc bác bỏ là kết quả khoa học, không phải thất bại |
| 3 | **Giả thuyết bị bác bỏ vẫn là kết quả** — miễn là bác bỏ được ghi rõ | Đây là điều kiện để nghiên cứu không vô hạn |
| 4 | Không giả thuyết nào được coi là "chắc chắn đúng" | Không có bằng chứng |
| 5 | Giả thuyết **phụ thuộc** giả thuyết khác phải được ghi rõ | Để truy vết được khi giả thuyết cha đổ |

### 0.1. Ba loại giả thuyết trong bộ khung này

| Loại | Đặc điểm | Ví dụ | Điều kiện thành công |
|---|---|---|---|
| **Hình thức** (formal) | Có thể chứng minh hoặc bác bỏ bằng lập luận | H1-a, H1-b, H3-a | Chứng minh thành công → định lý |
| **Thực nghiệm** (empirical) | Chỉ quyết định được bằng đo | H2-a, H2-c | Đo ra + giải thích |
| **Trộn** (hybrid) | Có phần chứng minh được, có phần phải đo | H2-b, H3-b | Cả hai |

---

## 1. Bảng tổng hợp — 11 giả thuyết

| ID | RQ | Phát biểu ngắn | Loại | Phụ thuộc | Trạng thái |
|---|---|---|---|---|---|
| **H1-a** | RQ1 | Tồn tại cấu trúc tóm tắt một phần đóng dưới join antichain, với **một** biến tóm tắt **tối thiểu** \(S[v]=\operatorname{amin}(\mathcal{F}[v])\), bảo toàn **tính đúng đắn ở cả hai chiều** (dương tính + âm tính sound) trên U1 | Hình thức | — | **RESEARCH HYPOTHESIS** |
| **H1-b** | RQ1 | Tồn tại vị từ `FRESH` có tên, kiểm tra được, chi phí \(O(\mathrm{polylog}\,n)\) hoặc \(O(1)\), thỏa sound | Hình thức | — | **RESEARCH HYPOTHESIS** |
| **H1-c** | RQ1 | Kết hợp H1-a + H1-b → tồn tại chỉ mục sound trên U1 | Hình thức | H1-a, H1-b | **RESEARCH HYPOTHESIS** |
| **H1-d** | RQ1 | Với ngân sách hữu hạn, \(\mathrm{CR}^{+}\) **không** bằng 1 trong trường hợp xấu nhất | Hình thức / Thực nghiệm | — | **RESEARCH HYPOTHESIS** |
| **H2-a** | RQ2 | Tồn tại \(\theta\) để \(\mathrm{CR}^{+}\) tăng **đơn điệu** theo \(\theta\), và đạt giá trị bão hoà | Thực nghiệm | — | **RESEARCH HYPOTHESIS** |
| **H2-b** | RQ2 | Đường biên \(\mathcal{F}(B)\) có dạng đặc trưng được, ví dụ lớp \(\Theta(B^\alpha)\), \(\alpha<1\) | Trộn | — | **RESEARCH HYPOTHESIS** |
| **H2-c** | RQ2 | Độ dốc của \(\mathcal{F}\) phụ thuộc vào \(\sigma\) và họ chính sách theo cách **định lượng được** | Trộn | H2-b | **RESEARCH HYPOTHESIS** |
| **H2-d** | RQ2 | Tồn tại lớp workload mà **mọi** chỉ mục sound-partial đều có \(\mathrm{CR}^{+}\) bị chặn trên bởi hằng số < 1 | Hình thức | — | **RESEARCH HYPOTHESIS** |
| **H3-a** | RQ3 | Tồn tại hàm tiềm năng \(\Phi\) sao cho tổng chi phí cập nhật bị chặn trên bởi \(\alpha\Phi(I_n) + \beta|V_n|\) | Hình thức | — | **RESEARCH HYPOTHESIS** |
| **H3-b** | RQ3 | Tồn tại quy trình vô hiệu hoá chứng nhận để nhận diện chứng nhận bị ảnh hưởng mà không quét lại đồ thị | Hình thức / Thực nghiệm | H1-b | **RESEARCH HYPOTHESIS** |
| **H3-c** | RQ3 | Chi phí cập nhật khấu hao **không phụ thuộc** số truy vấn đã phát sinh | Hình thức | H3-a | **RESEARCH HYPOTHESIS** |

---

## 2. RQ1 — Giả thuyết chứng nhận âm tính sound

### H1-a — Bảo toàn tính đúng đắn hai chiều trên **một** biến tóm tắt tối thiểu

> **⚠ Đính chính Phase 51 (vòng 3) — H1-a đã được viết lại.**
> Bản nháp trước đây phát biểu H1-a với **hai** biến tóm tắt: \(S^{+}[v]\) (tối đa, cho dương
> tính) và \(S^{-}[v]\) (tối thiểu, cho âm tính), và đòi hỏi bảo toàn **cả hai** chiều.
> Kiểm chứng lại bằng oracle đầy đủ trên DAG ngẫu nhiên cho thấy cách tách đó là **thừa**:
> **một** antichain **tối thiểu** đã đúng ở **cả hai** chiều.

> **Phát biểu (bản hiện hành).** Với bảng chữ cái nhãn hữu hạn \(\mathcal{L}\), với đồ thị chương
> trình \(G_t\), đặt
>
> \[
> \mathcal{F}[v] = \{\Lambda(\pi) : \pi \text{ là đường đi \emph{không rỗng} từ } v\}
> \]
>
> \[
> S[v] \;=\; \operatorname{amin}\bigl(\mathcal{F}[v]\bigr)
> \qquad\text{(antichain \emph{tối thiểu} theo quan hệ } \subseteq\text{)}
> \]
>
> và định nghĩa phép truy vấn
>
> \[
> \operatorname{Reach}_A(s,t,S)
> \;\Longleftrightarrow\;
> \exists\,x\in S[s] \text{ với } x\subseteq S
> \]
>
> thì tồn tại một phép join \(\sqcup\) trên antichain tối thiểu, đóng dưới mô hình cập nhật
> **U1** (chèn nút mới theo thứ tự tôpô, không xóa, không sửa cạnh cũ), sao cho sau mỗi lần cập
> nhật, với mọi \(S\subseteq\mathcal{L}\):
>
> \[
> I(Q)=\mathsf{TRUE}\;\Longleftrightarrow\;\operatorname{Reach}_A(s,t,S)
> \qquad\text{(chiều dương tính — không có false positive)}
> \]
>
> \[
> I(Q)=\mathsf{FALSE}\;\Longrightarrow\;\neg\operatorname{Reach}_A(s,t,S)
> \qquad\text{(chiều âm tính — âm tính sound)}
> \]

> **Vì sao MỘT biến tối thiểu đủ cho CẢ HAI chiều.** Hai vế sau là **đẳng ẩu**:
>
> - \((\Rightarrow)\) Nếu \(\exists\,p\in\mathcal{F}[s]\) với \(p\subseteq S\), thì \(p\) chứa một
>   phần tử **tối thiểu** \(x\) của \(\mathcal{F}[s]\) với \(x\subseteq p\subseteq S\), và
>   \(x\in\operatorname{amin}(\mathcal{F}[s])=S[s]\).
> - \((\Leftarrow)\) Nếu \(x\in S[s]\) và \(x\subseteq S\), thì \(x\in\mathcal{F}[s]\), tức
>   \(x=\Lambda(\pi)\) cho một đường đi \(\pi\) nào đó, và \(\Lambda(\pi)\subseteq S\).
>
> Vậy **một** antichain tối thiểu với **một** phép kiểm tra bao hàm ngược là **chính xác tuyệt đối**
> cho Model A — ở cả hai chiều.

> **Quy ước đường đi không rỗng (bắt buộc).** \(\mathcal{F}[v]\) chỉ gồm tập nhãn của các đường đi
> **có ít nhất một cạnh**. Lý do: đường đi rỗng có \(\Lambda(\pi)=\emptyset\), và
> \(\emptyset\subseteq S\) cho **mọi** \(S\) — nếu tính đường đi rỗng thì **không tồn tại** truy vấn
> âm nào, và âm tính sound trở nên **vô nghĩa**. Kiểm chứng máy: ở chế độ bao gồm đường đi rỗng,
> số trường hợp âm là **0/6 000**.

> **Chi phí.** Phép kiểm tra là \(O(|S[s]|)\) — không phải \(O(1)\). Đây là cái giá của việc dùng
> antichain rút gọn thay vì tập upward-closed (tra cứu \(O(1)\) nhưng không rút gọn,
> \(|S^{\uparrow}[v]|\le 2^\sigma\)).

| Mục | Nội dung |
|---|---|
| **Cách kiểm chứng** | (a) Chứng minh bằng quy nạp theo thứ tự tôpô; (b) **Differential test với oracle** trên đồ thị ngẫu nhiên; (c) Kiểm tra bao hàm trực tiếp: với mọi đường đi \(\pi\) mà oracle tìm được, kiểm tra \(\Lambda(\pi)\subseteq S[v]\) cho **mọi** \(v\) trên đường đi; (d) **kiểm tra âm tính**: với mọi tập nhãn được phép \(S\) mà oracle trả FALSE, kiểm tra \(\nexists\,x\in S[v]\) với \(x\subseteq S\) |
| **Phép thử bác bỏ** | Tồn tại một đồ thị \(G\), một lịch sử chèn U1, một đường đi \(\pi\) và một tập \(S\) sao cho oracle trả TRUE nhưng \(\nexists\,x\in S[v]\) với \(x\subseteq S\) (lỗi **F-02**), **hoặc** oracle trả FALSE nhưng \(\exists\,x\in S[v]\) với \(x\subseteq S\) (vi phạm âm tính sound) |
| **Kết quả kiểm chứng máy** | `_tools/audit/phase51_verify_v2.py`, oracle đầy đủ trên DAG ngẫu nhiên, đường đi không rỗng, 6 000 mẫu: dương tính **0 / 3 412 sai**; âm tính **0 / 2 224 sai**. Join trên antichain tối thiểu qua U1: vi phạm âm tính sound **0 / 20 000** |
| **Phụ thuộc** | Bổ đề P2 (join giữ tính đúng đắn hai chiều trên antichain tối thiểu), P4 (bất biến theo U1), P1, P3, P8 — xem `07_KHUNG_DINH_LY_VA_BO_DE.md` |

> **Ghi chú quan trọng:** H1-a là **không** phát minh nguyên lý siêu xấp xỉ — đó là abstract
> interpretation tiêu chuẩn. Đóng góp của đề tài (nếu có) là ở **tổ hợp** các thành phần, không
> ở riêng kỹ thuật antichain. Xem `10_KIEM_TOAN_TINH_MOI.md`.

### H1-b — `FRESH` có tên, kiểm tra được, có chi phí

> **Phát biểu.** Tồn tại một vị từ \(\mathrm{FRESH}(s,\mathcal{P},t,\log)\) thỏa ba yêu cầu:
>
> 1. **Sound:** \(\mathrm{FRESH}(s,\mathcal{P},t) \Rightarrow\) không có đường đi thỏa \(s\leadsto t\)
>    nào được tạo ra trong \(G_t \setminus G_{\tau(s)}\);
> 2. **Checkable:** tính được trong thời gian \(O(|\mathrm{tail}(s,t)|\cdot\mathrm{polylog}\,n)\)
>    hoặc \(O(1)\) với một cấu trúc phụ trợ;
> 3. **Policy-relative:** là hàm của \((s,\mathcal{P},\log)\), không chỉ của đồ thị.

**Trạng thái:** **RESEARCH HYPOTHESIS** — tương đương bổ đề P5.

| Mục | Nội dung |
|---|---|
| **Cách kiểm chứng** | (a) Chứng minh tính sound bằng bổ đề P6/P7; (b) **Đo chi phí thực tế** của `FRESH` trên ≥3 kích thước đồ thị; (c) Kiểm tra policy-relativity bằng phép thử: cùng một đồ thị, hai chính sách khác nhau → `FRESH` phải cho kết quả khác nhau |
| **Phép thử bác bỏ** | (a) Tồn tại đồ thị + chính sách + log chèn mà `FRESH` trả TRUE nhưng có đường đi thỏa mới → âm tính giả (lỗi F-01/F-03); (b) Chi phí đo được ≥ chi phí fallback → `CR^+` mất ý nghĩa |
| **Nếu bác bỏ** | Nhánh RB-1.3: phải từ bỏ chứng nhận âm tính, hoặc chuyển sang "bảo đảm giảm chặn" (weaker guarantee) và **phải nêu rõ** trong bài báo |
| **Nếu xác nhận** | Là **đóng góp định nghĩa** — vật thể mà ngành đang thiếu (GAP-09, CE-6) |
| **Rủi ro** | **Cao nhất trong toàn bộ đề tài** |
| **Ưu tiên** | **Rất cao** — song song với H1-a |

#### 2.2.1. Ba cơ chế `FRESH` đã đề xuất — và đánh giá

| Cơ chế | Mô tả | Chi phí | Đánh giá trong phạm vi mới |
|---|---|---|---|
| **(a) Tóm tắt có phiên bản** | Giữ \(S[s]\) cùng **đuôi chèn** từ \(\tau(s)\) | Bộ nhớ cho đuôi | **Được ưu tiên** — nhưng đuôi phải được định nghĩa sao cho `FRESH` kiểm tra được trong thời gian con |
| **(b) Kiểm chứng lười** | Đánh dấu bẩn, tính lại khi cần | Cập nhật phụ thuộc chính sách | **Không phù hợp** với RQ1: làm \(\mathrm{CR}^{+}\) phụ thuộc lịch sử truy vấn |
| **(c) Làm yếu bảo đảm** | `FALSE` nghĩa là "không có đường đi thỏa **tại epoch** \(\tau(s)\)" | — | **Loại bỏ.** Phá vỡ bảo đảm an ninh |

> **Cơ chế (b) bị loại vì lý do cấu trúc**, không phải vì khó hiện thực: nếu \(\mathrm{CR}^{+}\)
> phụ thuộc lịch sử truy vấn, thì nó phụ thuộc workload — tức tối ưu trên dữ liệu kiểm thử (dạng
> D-6), mà `08_MO_HINH_TOI_UU_HOA.md` §3.1 đã cấm.

#### 2.2.2. Ba yêu cầu cốt lõi — kiểm tra nhanh

Tác giả có thể tự kiểm tra một đề xuất `FRESH` trong vòng 15 phút bằng ba câu hỏi:

| # | Câu hỏi | Nếu "không" |
|---|---|---|
| 1 | Nếu tôi thêm một đỉnh mới vào log, `FRESH` có **thay đổi** giá trị không? | Không policy-relative → thay đổi chính sách sẽ cho kết quả sai |
| 2 | `FRESH` có phụ thuộc vào **chính sách** không? | Không → điều kiện 3 thất bại |
| 3 | Chi phí của `FRESH` có **nhỏ hơn** chi phí fallback (quét đồ thị) không? | Không → \(\mathrm{CR}^{+}\) mất ý nghĩa |

---

### H1-c — Tồn tại chỉ mục sound

> **Phát biểu.** Kết hợp H1-a và H1-b, tồn tại một chỉ mục một phần \(I\) trên U1 thỏa:
> \[
> I(Q)=\mathsf{FALSE} \;\Longrightarrow\; \mathrm{FRESH}(s,\mathcal{P},t) \wedge \neg\exists\,\pi : s\leadsto t \text{ thỏa } \mathcal{P}
> \]
> và \(\operatorname{mem}(I) \le B\).

**Trạng thái:** **RESEARCH HYPOTHESIS** — là nội dung của **T1** (xem `07_KHUNG_DINH_LY_VA_BO_DE.md` §3).

| Mục | Nội dung |
|---|---|
| **Phụ thuộc** | H1-a, H1-b (và bổ đề P6, P7 chưa tồn tại — tác giả phải phát hiện) |
| **Cách kiểm chứng** | Chứng minh đầy đủ T1, **và** đối chiếu với định lý đã biết (KC-1: họ BFL) |
| **Phép thử bác bỏ** | Tồn tại một đồ thị, một chính sách và một lịch sử chèn mà chỉ mục trả `FALSE` cho một truy vấn thực sự thỏa (CE-3) |
| **Nếu bác bỏ** | RB-1.4: hạ xuống đóng góp **thực nghiệm + công cụ** (nhánh D-D) — có giá trị độc lập |
| **Nếu xác nhận** | **Đóng góp chính** của đề tài |

> **Cảnh báo KC-2 (nguy hiểm nhất):** nếu `FALSE` được định nghĩa là "không có đường đi", thì H1-c
> là **mệnh đề định nghĩa** và không thể là đóng góp. H1-c chỉ có ý nghĩa khi nó nói: *từ một cấu
> trúc dữ liệu hạn chế và một vị từ freshness kiểm tra được, suy ra được kết luận đó*.
>
> Vì vậy **phải** đối chiếu họ BFL trước khi viết chứng minh. Xem `10_KIEM_TOAN_TINH_MOI.md` §9 (A-1).

---

### H1-d — \(\mathrm{CR}^{+}\) không bằng 1 trong trường hợp xấu nhất

> **Phát biểu.** Với ngân sách bộ nhớ hữu hạn \(B\), tồn tại một lớp đồ thị \(\mathcal{G}\) và một họ
> chính sách \(\mathscr{P}\) sao cho với mọi chỉ mục sound \(I\) với \(\operatorname{mem}(I)\le B\):
> \[
> \mathrm{CR}^{+}(I) \;<\; 1
> \]

**Trạng thái:** **RESEARCH HYPOTHESIS**.

| Mục | Nội dung |
|---|---|
| **Cách kiểm chứng** | (a) Chứng minh phản chứng bằng một lập luận counting; (b) Hoặc đo trên một lớp workload đặc biệt (ví dụ: chuỗi dài với một nhãn hiếm ở cuối) |
| **Phép thử bác bỏ** | Tồn tại một lớp đồ thị mà với \(B=O(n)\), mọi chỉ mục sound đều đạt \(\mathrm{CR}^{+}=1\) |
| **Nếu xác nhận** | **Kết quả có giá trị** — nó nói chính xác cái giá của bảo đảm soundness. Là một trong những phát hiện **thú vị nhất** có thể có |
| **Nếu bác bỏ** | Nghĩa là âm tính sound gần như **miễn phí** về khả năng chứng nhận → đóng góp mạnh hơn, nhưng cũng làm tăng sức ép phải so sánh với DLCR |
| **Ghi chú** | **H1-d thường bị bỏ qua** — nhưng một chỉ mục có thể sound **và** vô dụng. Đây là phòng thủ trước câu hỏi "chứng nhận âm sound có thực sự dùng được không?" |

---

## 3. RQ2 — Giả thuyết trade-off bộ nhớ – khả năng chứng nhận

### H2-a — Đơn điệu theo tham số cấu hình

> **Phát biểu.** Tồn tại một tham số cấu hình \(\theta\) (ví dụ: số phần tử tối đa mỗi antichain, hoặc
> ngân sách bit cho mỗi đỉnh) sao cho:
> 1. \(\mathrm{CR}^{+}(I_\theta)\) tăng **đơn điệu không giảm** theo \(\theta\);
> 2. \(\mathrm{CR}^{+}(I_\theta)\) đạt một **giá trị bão hoà** \(\theta^*\) khi \(\theta\) đủ lớn.

**Trạng thái:** **RESEARCH HYPOTHESIS** — tương đương điều kiện M-2 của `08_MO_HINH_TOI_UU_HOA.md` §6.1.

| Mục | Nội dung |
|---|---|
| **Cách kiểm chứng** | Quét \(\theta\) trên ≥8 giá trị, ≥5 instance/cấu hình; dựng đường cong \(\mathrm{CR}^{+}(\theta)\); kiểm tra đơn điệu bằng kiểm thử thống kê (Spearman) |
| **Phép thử bác bỏ** | Tồn tại hai giá trị \(\theta_1 < \theta_2\) với \(\mathrm{CR}^{+}(I_{\theta_1}) > \mathrm{CR}^{+}(I_{\theta_2})\) |
| **Nếu bác bỏ** | RB-2.2. **Đây là một phát hiện**, không phải thất bại: phải giải thích cơ chế (ví dụ: \(\theta\) điều khiển chiều sâu cây chứng nhận → tăng bộ nhớ mà không tăng khả năng chứng nhận) |
| **Rủi ro** | Trung bình — phụ thuộc vào cách định nghĩa \(\theta\), và tác giả có thể chọn \(\theta\) sao cho H2-a hiển nhiên đúng. **Phải công bố** cách định nghĩa \(\theta\) và lý do chọn |

> **Cảnh báo thiên lệch:** H2-a có thể trở thành "đúng" một cách **hiển nhiên** nếu \(\theta\) được
> định nghĩa là "càng nhiều bộ nhớ thì càng tốt". Vì vậy phải có ít nhất **hai** tham số cấu hình
> khác kiểu (ví dụ: số phần tử antichain **và** chiều sâu cây chứng nhận) và báo cáo cả hai.

---

### H2-b — Đường biên có dạng đặc trưng được

> **Phát biểu.** Với một lớp đồ thị \(\mathcal{G}_{\sigma,\mathscr{P}}\) cụ thể, đường biên
> \(\mathcal{F}(B) = \mathrm{CR}^{+}(B)\) có dạng lớp \(\Theta(B^\alpha)\) với \(\alpha < 1\), hoặc dạng
> khác đặc trưng được.

**Trạng thái:** **RESEARCH HYPOTHESIS** — đây là **kết quả lý thuyết mạnh nhất** nếu chứng minh được.

| Mục | Nội dung |
|---|---|
| **Cách kiểm chứng** | (a) Chứng minh trần trên bằng counting → phần "trần trên" của T4; (b) Chứng minh cận dưới khả thi → phần "cận dưới" của T4; (c) Nếu không chứng minh được, ít nhất **đo** dạng thực nghiệm và kiểm tra có phải artefact của một cấu trúc không |
| **Phép thử bác bỏ** | Đường biên đo được không khớp với bất kỳ dạng đơn giản nào; hoặc phụ thuộc hoàn toàn vào lựa chọn cấu trúc |
| **Nếu bác bỏ** | RB-2.1 (đường biên là artefact của cấu trúc) → **đặc trưng theo cấu trúc**: "mỗi cấu trúc có đường biên riêng" — đây là một kết quả vẫn thú vị và hữu ích. RB-2.3 → hạ xuống đóng góp thực nghiệm |
| **Cảnh báo** | **KC-7**: nếu \(\varphi\) chỉ là hằng số (tức \(\mathrm{CR}^{+}\) không đổi theo \(B\)), thì T4 suy yếu thành một tuyên bố đơn giản. **Phải đo trước xem có phải không** |
| **Phụ thuộc** | Định nghĩa lớp đồ thị \(\mathcal{G}\) phải **cụ thể và công bố** |

> **Đánh giá khả thi (tự thực tế):** theo `07_KHUNG_DINH_LY_VA_BO_DE.md` §6.9, H2-b ở dạng định
> lượng đầy đủ có khả năng thấp. **Khuyến nghị:** nhắm **H2-b định tính** (chỉ cần hằng số
> \(\alpha>0\), không cần định lượng \(\varphi\)) làm mục tiêu; coi dạng định lượng là **stretch**.

---

### H2-c — Độ dốc phụ thuộc định lượng vào \(\sigma\) và họ chính sách

> **Phát biểu.** Độ dốc của \(\mathcal{F}\) phụ thuộc vào \(\sigma = |\mathcal{L}|\) và họ chính sách
> \(\mathscr{P}\) theo cách **định lượng được** — ví dụ \(\alpha = \alpha(\sigma, \mathscr{P})\) với
> \(\alpha\) giảm theo \(\sigma\).

**Trạng thái:** **RESEARCH HYPOTHESIS** — phụ thuộc H2-b.

| Mục | Nội dung |
|---|---|
| **Cách kiểm chứng** | Dựng \(\mathcal{F}(B)\) cho ≥3 giá trị \(\sigma\) (ví dụ 3, 6, 10) và ≥2 họ chính sách; phân tích hồi quy độ dốc theo \(\sigma\) |
| **Phép thử bác bỏ** | Độ dốc không đổi theo \(\sigma\) → phụ thuộc \(\sigma\) chỉ là hiện tượng hằng số nhân |
| **Nếu xác nhận** | Là phần "định lượng được" của T4 (TQSC-2) |
| **Rủi ro** | Cao — đòi hỏi nhiều điểm dữ liệu theo nhiều \(\sigma\), tức nhiều thí nghiệm |
| **Ưu tiên** | Thấp hơn H2-b — chỉ làm sau khi H2-b có kết quả |

---

### H2-d — Trần trên cứng cho một lớp workload

> **Phát biểu.** Tồn tại một lớp workload \(\mathcal{W}\) mà **mọi** chỉ mục sound-partial đều có
> \(\mathrm{CR}^{+}\) bị chặn trên bởi một hằng số \(c < 1\), bất kể ngân sách bộ nhớ.

**Trạng thái:** **RESEARCH HYPOTHESIS**.

| Mục | Nội dung |
|---|---|
| **Cách kiểm chứng** | Xây dựng workload đặc biệt; chứng minh bằng counting rằng một tỉ lệ cố định các truy vấn không thể được chứng nhận |
| **Ví dụ ứng viên** | Đồ thị "rẻo": một nhãn hiếm nằm ở cuối một đường đi dài, còn các truy vấn âm đặt nhãn hiếm đó → phần lớn phải trả `UNKNOWN` |
| **Nếu xác nhận** | **Kết quả âm có giá trị** — nói rõ giới hạn thực tế của bài toán |
| **Nếu bác bỏ** | Nghĩa là không có trần trên cứng → củng cố T4 |
| **Ghi chú** | Cần cẩn thận: một trần trên trên **một** workload yếu có thể chỉ là artefact của cách sinh workload. Phải kiểm tra với ≥2 cách sinh khác nhau |

---

## 4. RQ3 — Giả thuyết bảo trì tăng dần

### H3-a — Phân tích khấu hao

> **Phát biểu.** Tồn tại một hàm tiềm năng \(\Phi\) trên trạng thái chỉ mục và các hằng số
> \(\alpha, \beta > 0\) sao cho với **mọi** lịch sử chèn U1:
> \[
> \sum_{i=1}^{n} T_{\text{ins}}(v_i) \;\le\; \alpha\cdot\Phi(I_n) - \Phi(I_0) + \beta\cdot n
> \]
> với \(\beta\) **phụ thuộc có kiểm soát** vào \(\sigma\) và họ chính sách.

**Trạng thái:** **RESEARCH HYPOTHESIS** — là nội dung của **T3** (`07_...` §5).

| Mục | Nội dung |
|---|---|
| **Cách kiểm chứng** | (a) Chứng minh bằng hàm tiềm năng; (b) Kiểm tra thực nghiệm: đo tổng chi phí cập nhật trên nhiều lịch sử chèn khác nhau và so với biểu thức dự đoán |
| **Phép thử bác bỏ** | Tồn tại một lịch sình chèn mà tổng chi phí vượt quá mọi hằng số \(\beta\) cố định (tức không khấu hao được) — tương đương RB-3.2 |
| **Nếu bác bỏ** | Chấp nhận dạng \(\beta|V_n|\) trong phát biểu; hoặc RB-3.2 → chuyển sang chỉ mục theo chính sách |
| **Rủi ro** | **Cao** — xem `07_...` §5.7: kỹ thuật phân tích của **SEA 2025** có thể chuyển được nguyên vẹn sang trường hợp có nhãn → T3 là kết quả đã biết với nhãn dán mới |
| **Ưu tiên** | Cao — nhưng **sau** H1-a/H1-b |

> **Vì sao không phải "O(1) mỗi lần chèn":** dạng đó gần như chắc chắn sai. Khung Phase 14 đã sửa
> H4 theo đúng lý do này. Dạng khấu hao với hàm tiềm năng là dạng chuẩn và **có thể bị bác bỏ** một
> cách trung thực.

---

### H3-b — Vô hiệu hoá chứng nhận

> **Phát biểu.** Tồn tại một quy trình **vô hiệu hoá chứng nhận** (certificate invalidation) để khi
> thêm một đỉnh, các chứng nhận âm bị ảnh hưởng được **nhận diện** (không nhất thiết vô hiệu hoá
> toàn bộ) mà không quét lại toàn bộ đồ thị.

**Trạng thái:** **RESEARCH HYPOTHESIS** — ứng viên mạnh nhất cho RQ3.

| Mục | Nội dung |
|---|---|
| **Cách kiểm chứng** | (a) Chứng minh tính đầy đủ của việc nhận diện (mọi chứng nhận bị ảnh hưởng đều bị phát hiện); (b) Đo chi phí vô hiệu hoá và so với chi phí tính lại toàn bộ |
| **Phép thử bác bỏ** | Tồn tại một chuỗi chèn tạo đường đi thỏa mới mà quy trình **không** nhận diện → âm tính giả (CEF-1) |
| **Nếu bác bỏ** | Quay về cơ chế (a) (đuôi epoch + `FRESH`) |
| **Rủi ro** | Trung bình — cơ chế có thể quá đắt nếu phải theo dõi nhiều chứng nhận |
| **Tiền lệ** | **TTP §5.2** (Byrd 2026) tự gọi tên *"lazy evaluation"*, *"provenance summaries"*, *"frontier checkpointing"* — nhưng **chưa xây**. Hướng F là một trong số đó |

> **Khác biệt then chốt:** cơ chế (a) giả định `FRESH` **kiểm tra** tại thời điểm truy vấn; Hướng F
> giả định `FRESH` **được thay thế** bằng theo dõi vòng đời chứng nhận. Hướng F có thể rẻ hơn nếu
> chứng nhận ít, nhưng đắt nếu chứng nhận nhiều — cần đo.

---

### H3-c — Chi phí cập nhật không phụ thuộc lịch sử truy vấn

> **Phát biểu.** Chi phí cập nhật khấu hao **không phụ thuộc** vào số truy vấn đã phát sinh — tức
> không phụ thuộc chính sách đã dùng.

**Trạng thái:** **RESEARCH HYPOTHESIS** — phụ thuộc H3-a.

| Mục | Nội dung |
|---|---|
| **Cách kiểm chứng** | Đo chi phí cập nhật trên hai workload giống nhau về đồ thị và chuỗi chèn, nhưng **khác nhau về số truy vấn và chính sách**; so sánh |
| **Phép thử bác bỏ** | Chi phí cập nhật tăng đáng kể khi số truy vấn tăng |
| **Nếu bác bỏ** | RB-3.3 → phải nói rõ giới hạn trong bài báo; đóng góp RQ3 thu hẹp thành "bảo trì sound với chi phí phụ thuộc chính sách" |
| **Vì sao quan trọng** | Cơ chế (b) "kiểm chứng lười" của khung cũ làm chi phí cập nhật **phụ thuộc chính sách** → \(\mathrm{CR}^{+}\) phụ thuộc workload → dạng D-6 (tối ưu trên dữ liệu kiểm thử) |

> **H3-c là giả thuyết về tính thực tế, không chỉ về toán học.** Một runtime monitor mà chi phí cập
> nhật phụ thuộc số truy vấn đã phát sinh sẽ **không dùng được** trong hệ thống thật.

---

## 5. Ma trận truy vết — giả thuyết ↔ định lý ↔ phép đo

| Giả thuyết | Định lý liên quan | Bổ đề | Phép đo quyết định | Bảng kết quả |
|---|---|---|---|---|
| **H1-a** | T1 | P1, P2, P3, P4, P8 | Bao hàm \(\Lambda(\pi)\subseteq S[v]\) trên mọi đường đi oracle tìm được **và** không có false negative trên phép bao hàm ngược | T-E (bảng kiểm tra bao hàm) + T-N (bảng kiểm tra âm tính) |
| **H1-b** | T1 | P5, P6, P7 | Chi phí `FRESH`; tỉ lệ `FRESH` trả TRUE sai | T-F (chi phí freshness) |
| **H1-c** | **T1** | P1–P8 | \(\mathrm{FNR}=0\) trên ≥\(10^5\) truy vấn | T-B, T-D |
| **H1-d** | T2, T4 | P9, P17 | \(\sup \mathrm{CR}^{+}\) trên lớp đồ thị đặc biệt | T-A (đường biên) |
| **H2-a** | T4 | P16 | Đường cong \(\mathrm{CR}^{+}(\theta)\); hệ số Spearman | T-G (đơn điệu) |
| **H2-b** | **T4** | P17 | Dạng của \(\mathcal{F}(B)\) qua ≥8 điểm | T-A |
| **H2-c** | T4 | — | Hệ số dốc theo \(\sigma\) | T-H (phụ thuộc nhãn) |
| **H2-d** | T4 | — | \(\mathrm{CR}^{+}\) trên workload đặc biệt | T-I (lớp chặn trên) |
| **H3-a** | **T3** | P12, P13 | Tổng \(T_{\text{ins}}\) theo lịch sử chèn; khớp dự đoán | T-C |
| **H3-b** | T3 | P14 | Số chứng nhận bị vô hiệu hoá; tỉ lệ bỏ sót | T-J (vô hiệu hoá) |
| **H3-c** | T3 | P12 | So sánh chi phí cập nhật giữa hai workload khác số truy vấn | T-K (tính độc lập workload) |

> **Các bảng T-E..T-K** là bảng **kết quả tương lai** — tác giả phải tạo. Chúng được đặt tên ở đây để
> có tham chiếu thống nhất trong bài báo.

---

## 6. Giả thuyết nào **không** cần kiểm chứng

| # | Điều | Vì sao không cần |
|---|---|---|
| 1 | Tính đơn điệu của phép góp theo tập chứa | Đã là tính chất của tập hợp — **VERIFIED FACT**, chỉ cần trích dẫn |
| 2 | Tính bất biến của antichain dưới chuẩn hoá | Kiến thức chuẩn |
| 3 | Giới hạn Sperner | **Định lý đã biết** — P9 gần như có sẵn, chỉ cần trích dẫn |
| 4 | "Bảo đảm soundness là tương đối với tính đầy đủ quan sát" | **VERIFIED FACT** — TTP §4 (P1) trích nguyên văn |
| 5 | Tỉ lệ khả đạt thấp → phần lớn truy vấn âm | **VERIFIED FACT** — CSUR §5.1 |

> **Cảnh báo:** H1-a **không** được hợp nhất với mục 1. Mục 1 là đơn điệu của `contribute` (một hàm
> cụ thể); H1-a là bảo toàn tính siêu xấp xỉ của cả cấu trúc dưới join. Khác nhau.

---

## 7. Thứ tự kiểm chứng đề xuất

> Đây là thứ tự **kiểm chứng giả thuyết**, không phải lộ trình 15 tháng.

| Bước | Kiểm chứng | Phụ thuộc | Nếu thất bại thì chuyển sang |
|---|---|---|---|
| **1** | **H1-a** (bảo toàn siêu xấp xỉ) | — | Nhánh D-C — đặc trưng cái giá của bảo đảm |
| **2** | **H1-b** (`FRESH`) | — | Nhánh RB-1.3 — bỏ chứng nhận âm, hoặc bảo đảm yếu hơn |
| **3** | **H1-c** (T1) | H1-a, H1-b | Nhánh D-D — công cụ + đặc tả + harness |
| **4** | **H2-a** (đơn điệu) | — | Báo cáo hiện tượng + giải thích |
| **5** | **H3-a** (khấu hao) | — | Chấp nhận \(\beta|V_n|\); hoặc RB-3.2 |
| **6** | **H1-d**, **H2-d** (kết quả âm) | — | Báo cáo như phát hiện |
| **7** | **H2-b** (dạng đường biên) | H2-a | Hạ xuống thực nghiệm |
| **8** | **H3-b**, **H3-c** | H3-a | Quay về cơ chế (a) |
| **9** | **H2-c** | H2-b | Báo cáo như quan sát |

> **Bước 1 và 2 là hai "cổng chặn".** Nếu một trong hai thất bại, phần lớn công việc phía sau phải
> đổi hướng — vì vậy chúng phải ở **tháng đầu tiên**.

---

## 8. Giới hạn của việc kiểm chứng

| # | Giới hạn | Xử lý |
|---|---|---|
| 1 | Kiểm chứng thực nghiệm chỉ cho kết luận trên lớp đồ thị đã đo | **Phải nêu lớp đồ thị** ở mọi kết luận |
| 2 | Oracle chỉ đúng nếu ngữ nghĩa được hiện thực đúng | **Hai oracle độc lập** phải khớp |
| 3 | Harness bỏ sót lỗi không chứng minh tính đúng đắn | **Phải nói rõ** — không ghi "chứng minh đúng" |
| 4 | Đo trên workload đánh giá dễ bị tối ưu theo workload | Bộ **tinh chỉnh** tách biệt; công bố cả hai |
| 5 | Một điểm \(\sigma\) không nói lên xu hướng | ≥3 giá trị \(\sigma\) |
| 6 | Một chuỗi chèn không đại diện | ≥2 thứ tự chèn (tôpô + đối nghịch) |
| 7 | Số liệu đo phụ thuộc phần cứng | Công bố phần cứng; ≥5 instance/cấu hình; CI |

---

## 9. Những gì tài liệu này **không** làm

- **Không** chứng minh hoặc bác bỏ bất kỳ giả thuyết nào.
- **Không** tạo số liệu, biểu đồ hay kết quả giả.
- **Không** tuyên bố giả thuyết nào "chắc chắn đúng".
- **Không** chọn thuật toán — xem `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md`.
- **Không** thiết kế workload cụ thể — xem `12_PHUONG_PHAP_THUC_NGHIEM.md`.

---

## 10. Nguồn tham khảo

**Nguồn nội bộ:**
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/04_CAU_HOI_NGHIEN_CUU.md` §1.5, §2.5, §3.5, §2.1
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/06_DONG_GOP_KHOA_HOC_COT_LOI.md` §2
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/07_KHUNG_DINH_LY_VA_BO_DE.md` §2–§6
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/08_MO_HINH_TOI_UU_HOA.md` §6.1
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/10_KIEM_TOAN_TINH_MOI.md` §3, §9

**Tài liệu tham khảo đã xác minh:**
- CSUR 2025/2026 Reachability Indexing Survey — DOI `10.1145/3776737` — §5.1 — **FULL_TEXT (archived)**
- Bulteau, L., David, P.-Y., Horn, F., Tran-Girard, E. SEA 2025 — DOI `10.4230/LIPIcs.SEA.2025.9` — **FULL_TEXT_READ**
- Byrd, A. Zenodo preprint 2026 — DOI `10.5281/zenodo.20793383` — **FULL_TEXT_READ** (§4 P1, §5.2)
- Zhang, C., et al. ICDE 2023, pp. 67–81 — DOI `10.1109/icde55515.2023.00013` — **FULL_TEXT_READ**
- DLCR, PVLDB 15(8):1645–1657, 2022 — DOI `10.14778/3529337.3529348` — **FULL_TEXT_READ**
- Chen, Y., Singh, G. ACM TODS 46(2):1–50, 2021 — DOI `10.1145/3451159` — **ABSTRACT_ONLY**
