# 03 — KHOẢNG TRỐNG NGHIÊN CỨU VÀ TÍNH MỚI

> **Tài liệu tự học (teaching document)** cho tác giả của đề tài SARC / APEX.
>
> **SARC**: *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs*
> và thuật toán **APEX**.
>
> **Mục đích của tài liệu này** là trình bày khoảng trống nghiên cứu (research gap) và tính
> mới (novelty) của đề tài **một cách trung thực** — tức là kèm theo mức độ bằng chứng, mức độ
> chắc chắn, và những gì **chưa** được xác minh. Tài liệu này **không** phải là bản tuyên bố
> quảng cáo; nó là bản **đối chiếu trước khi viết bài báo**.
>
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật ghi song ngữ ở lần xuất hiện đầu tiên.
> Tên bài báo, tên tác giả, DOI, công thức, tên biến và mã định danh giữ nguyên tiếng Anh.
>
> **Đối tượng:** biết Python cơ bản, yếu toán học, chưa có kinh nghiệm nghiên cứu.

---

## Mục lục (Table of Contents)

- [0. Cách đọc tài liệu này — bốn cảnh báo](#0-cách-đọc-tài-liệu-này--bốn-cảnh-báo)
- [1. Bốn lớp bằng chứng](#1-bốn-lớp-bằng-chứng)
- [2. Kiểm kê GAP-01…GAP-09](#2-kiểm-kê-gap-01gap-09)
- [3. Cấu trúc phụ thuộc giữa các khoảng trống](#3-cấu-trúc-phụ-thuộc-giữa-các-khoảng-trống)
- [4. Phân rã tính mới thành năm thành phần C1–C5](#4-phân-rã-tính-mới-thành-năm-thành-phần-c1c5)
- [5. Bảng so sánh gộp với bốn đối chiếu](#5-bảng-so-sánh-gộp-với-bốn-đối-chiếu)
- [6. Ba bài quyết định — thân phận đã xác minh và phán quyết](#6-ba-bài-quyết-định--thân-phận-đã-xác-minh-và-phán-quyết)
- [7. Bản ghi thư mục đã sửa và mười lỗi E1–E10](#7-bản-ghi-thư-mục-đã-sửa-và-mười-lỗi-e1e10)
- [8. Những gì vẫn CHƯA XÁC MINH](#8-những-gì-vẫn-chưa-xác-minh)
- [9. Rủi ro tàn dư — điều gì vẫn có thể bác bỏ đề tài](#9-rủi-ro-tàn-dư--điều-gì-vẫn-có-thể-bác-bỏ-đề-tài)
- [10. Điều gì KHÔNG được tuyên bố](#10-điều-gì-không-được-tuyên-bố)
- [11. Vấn đề cần tác giả quyết định](#11-vấn-đề-cần-tác-giả-quyết-định)
- [Nguồn tham khảo](#nguồn-tham-khảo)

---

# 0. Cách đọc tài liệu này — bốn cảnh báo

## 0.1. Cảnh báo 1: đây là một BẢN ĐỒ RỦI RO, không phải một bản tuyên bố

Mỗi khoảng trống dưới đây có mức bằng chứng khác nhau. Một số được tác giả của ngành **tự xác
nhận** là còn mở; số khác là **suy luận** của chính bộ audit này. Sự phân biệt này là thứ quyết
định bài báo có sống hay không — và nó phải được giữ nguyên khi viết.

## 0.2. Cảnh báo 2: tồn tại khoảng trống ≠ đề tài là mới

Một khoảng trống nghiên cứu (research gap) là **không ai đã giải**. Nó **không** có nghĩa là
đề tài này sẽ giải được, và nó **không** có nghĩa là đề tài này mới ở bất kỳ khía cạnh nào.
Bộ audit này đã kiểm tra lại **chính các tuyên bố mới** của workspace và phát hiện ba cái sai.
Chi tiết ở §4.3.

## 0.3. Cảnh báo 3: ba bài "quyết định" đã được đọc và phán quyết

Ban đầu, ba bài báo chưa đọc có thể bác bỏ đề tài. **Cả ba đã được đọc** (hai bài đọc toàn văn,
một bài ở mức abstract + hai nguồn thứ cấp độc lập). **Không bài nào bác bỏ đề tài.** Ngược lại,
hai bài còn **củng cố** lập luận mở khoảng trống. Chi tiết ở §6.

> **Điểm quan trọng về hình thức:** bản ghi thư mục của cả ba bài này **trong workspace đã sai** —
> sai tên bài, sai tác giả, sai năm, sai hội nghị. Mười lỗi E1–E10 ở §7 liệt kê và đánh
> giá mức độ. **Sửa hết trước khi viết bài báo.**

## 0.4. Cảnh báo 4: ba tuyên bố trong workspace hiện tại bị bác bỏ

| Tuyên bố cũ trong workspace | Phán quyết sau audit |
|---|---|
| *"Khả đạt có ràng buộc nhãn động là mới"* | ❌ **SAI** — DLCR (2022), SEA 2025 đã có. |
| *"Chứng nhận vắng mặt cho khả đạt là mới"* | ❌ **SAI** — họ BFL đã có chỉ mục âm-đúng-đắn cho đồ thị tĩnh thuần. |
| *"Chỉ mục một phần không có âm tính giả là mới"* | ❌ **SAI** — nguyên lý thiết kế này đã được khảo sát CSUR §5.1 xác lập. |
| *"Sự kết hợp còn mở"* | ✅ **ĐƯỢC XÁC MINH** — CSUR §5.1 nói hai lần, nguyên văn. |
| *"APEX không bao giờ chậm hơn brute force"* | ❌ **SAI** — F-05: mọi chỉ mục có chi phí xây dựng. Thay bằng điều kiện hòa vốn. |
| *"Prototype là sound"* | ⚠️ **CHƯA XÁC MINH / nhiều khả năng sai** — F-01, F-02, F-03 là lỗi soundness. |
| *"Thể hiện AI-agent là đóng góp"* | ⚠️ **KHÔNG ĐƯỢC HỖ TRỢ** — NeuroTaint/PACE/Fides là *ứng dụng*, không phải tính mới. |

---

# 1. Bốn lớp bằng chứng

Bộ audit gán cho mỗi khoảng trống một lớp bằng chứng, và **không nâng cấp lớp khi chưa có bằng
chứng mới**:

| Lớp | Nghĩa | Ví dụ |
|---|---|---|
| **AUTHOR_CONFIRMED** | Tác giả của một công trình liên quan **tự nói** vấn đề còn mở, trong chính công trình đó, và audit đã kiểm chứng cả lời tuyên bố **lẫn** việc chưa ai đóng lại khoảng trống | GAP-01: CSUR §5.1 |
| **INFERRED** | Khoảng trống **suy ra** từ *thuộc tính* của hai hay nhiều công trình đã xác minh — ví dụ "công trình A xử lý nhãn nhưng đầy đủ; công trình B một phần nhưng không nhãn; vậy phép hợp chưa ai chiếm" | GAP-02, GAP-03, GAP-06, GAP-07, GAP-08 |
| **INSUFFICIENT_EVIDENCE** | Bằng chứng **không** đủ để khẳng định; vẫn ghi lại như khoảng trống chỉ vì chưa xác minh được | (đã được nâng cấp sau khi đọc bài) |
| **RESOLVED** | Công trình trước đã giải → xem `RESOLVED_PROBLEMS.md` | — |

**Tổng kết:** 9 khoảng trống — **4** đạt AUTHOR_CONFIRMED, **2** INFERRED, **2** hybrid, **1** có
khoảng trống dữ liệu đã được audit xác minh bằng chứng vắng mặt.

> **Nguyên tắc bất di bất dịch:** một bài báo năm 2020 nói *"chúng tôi để ngỏ X"* **không** thiết
> lập X còn mở vào năm 2026. Đây là lý do mỗi khoảng trống có một lớp bằng chứng thay vì một
> tuyên bố phẳng.

---

# 2. Kiểm kê GAP-01…GAP-09

## 2.1. Bảng tóm tắt

| # | Khoảng trống | Lớp bằng chứng | Độ khó | Trạng thái sau khi đọc 3 bài quyết định |
|---|---|---|---|---|
| **GAP-01** | Không có chỉ mục một phần với âm đúng đắn cho khả đạt có ràng buộc đường đi trên đồ thị động | **AUTHOR_CONFIRMED** | CAO | **VẪN MỞ** — không bị thu hẹp |
| **GAP-02** | Không có cận dưới không gian cho chỉ mục một phần âm-đúng-đắn | **INFERRED** | **CAO NHẤT** | VẪN MỞ |
| **GAP-03** | Không có cơ chế bảo trì khấu hao cho chỉ mục âm-đúng-đắn một phần trên đồ thị chỉ-chèn | **INFERRED** | TRUNG BÌNH–CAO | VẪN MỞ |
| **GAP-04** | Không có bộ bảo vệ runtime cho tác tử AI có đủ cả bốn thuộc tính | **HYBRID** | TRUNG BÌNH | **VẪN MỞ** — TTP không đóng, mà củng cố |
| **GAP-05** | Không có benchmark công khai thỏa cả ba yêu cầu cấu trúc | **AUTHOR_CONFIRMED + audit xác minh vắng mặt** | THẤP–TRUNG BÌNH | VẪN MỞ |
| **GAP-06** | Không có chỉ số đánh giá dùng chung cho tỉ lệ chứng nhận vắng mặt | **INFERRED** | THẤP | VẪN MỞ |
| **GAP-07** | Không có harness chứng nhận vi sai cho bộ bảo vệ runtime | **INFERRED** | THẤP | VẪN MỞ |
| **GAP-08** | Độ phức tạp không gian của chỉ mục một phần âm-đúng-đắn chưa được đặc trưng theo độ phức tạp nhãn | **INFERRED** | CAO | VẪN MỞ |
| **GAP-09** | Chưa có hình thức hóa "chứng nhận vắng mặt" với bề rộng bất biến | **HYBRID** | TRUNG BÌNH | VẪN MỞ (hẹp) |

## 2.2. GAP-01 — khoảng trống chủ lực

> **Mô tả.** Không tồn tại chỉ mục nào đồng thời (i) **một phần** (partial), (ii) **động**
> (dynamic), (iii) **có ràng buộc nhãn/đường đi** (label/path-constrained), và (iv) **có thể
> chứng nhận một câu trả lời âm** (không có âm tính giả — no false negatives).

**Lớp bằng chứng: AUTHOR_CONFIRMED** — mạnh nhất trong toàn bộ audit.

**Bằng chứng — nguyên văn, từ khảo sát ACM Computing Surveys 2025/2026 §5.1** (đã đọc toàn
văn, lưu tại `_tools/papers/CSUR2026_Reachability_Survey_FULL.md`):

> *"Designing partial indexes without false negatives for dynamic graphs remains an open challenge."*
>
> *(Dịch nghĩa: Thiết kế chỉ mục một phần không có âm tính giả cho đồ thị động vẫn là một thách thức mở.)*

> *"For path-constrained reachability queries, designing partial indexes without false negatives for dynamic graphs remains an open challenge."*
>
> *(Dịch nghĩa: Đối với các truy vấn khả đạt có ràng buộc đường đi, thiết kế chỉ mục một phần không có âm tính giả cho đồ thị động vẫn là một thách thức mở.)*

**Vì sao là AUTHOR_CONFIRMED chứ không chỉ là INFERRED.** Câu tuyên bố (a) do **tác giả của
chính khảo sát toàn diện về ngành** đưa ra, (b) dùng **đúng thuật ngữ của ngành**, (c) nói về
**đúng phép hợp** mà GAP-01 mô tả — một phần + không âm tính giả + động + có ràng buộc đường
đi — và (d) audit **độc lập** xác nhận bằng cách sàng lọc 900 bài rằng không công trình nào
chiếm ô đó.

**Cấu trúc tương ứng trong kho 900 bài.** Mỗi công trình gần nhất nhất thiếu **đúng một**
chân:

| Công trình | Thiếu | Bằng chứng |
|---|---|---|
| DLCR (PVLDB 2022) | *một phần* — nó **đầy đủ**, không gian \(O(\lvert V\rvert\lvert E\rvert)\) | CSUR §5.1: *"it is a complete index, and the indexing cost can be high on large graphs"* |
| SEA 2025 (Bulteau et al.) | *một phần* + *nhãn* — nó **đầy đủ** và **không nhãn** | Đã đọc toàn văn: *"append-only DAGs"*; phân rã chuỗi; truy vấn \(O(1)\) |
| Landmark Indexing (SIGMOD 2017) | *âm đúng đắn* — nó hướng **dương tính giả** | DLCR §4.1.6 |
| DAGGER (2013) / DBL (2021) | *nhãn* — khả đạt thuần | Kho |

**Bằng chứng trái chiều:** không có.

> **Độ khó.** Khó khăn **không** nằm ở bài toán; nó nằm ở **lời giải**. Các thành phần đều có
> sẵn; cái chưa có là sự kết hợp. Đây là lập luận trung tâm của toàn bộ `GO_NO_GO_DECISION.md`.

## 2.3. GAP-02 — cận dưới không gian

> **Mô tả.** Chưa có kết quả nào chứng minh một chỉ mục âm-đúng-đắn *phải* chiếm
> \(\Omega(n^2)\) bit, và cũng chưa có đặc trưng nào cho vùng dưới bậc hai.

**Lớp bằng chứng: INFERRED** — không tác giả nào nói đây là khoảng trống; đây là suy luận của
audit.

**Lập luận suy luận.** Mọi chỉ mục khả đạt **âm-đúng-đắn** đã biết trong kho đều **đầy đủ**
hoặc có không gian \(O(\lvert V\rvert\lvert E\rvert)\) (DLCR, SEA 2025, tính đầy đủ của họ BFL
trong trường hợp thuần). Các chỉ mục **một phần** duy nhất (GRAIL, Landmark, P2H+) đều hỏng
soundness theo một hướng. Suy luận: *nếu một chỉ mục âm-đúng-đắn một phần tồn tại trong vùng
dưới bậc hai, nó sẽ là cái đầu tiên* — và đó **chính là** nội dung GAP-01. GAP-02 là **bóng
định lượng** của GAP-01.

**Bằng chứng trái chiều.** Văn học khả đạt thuần **có** cận dưới không gian cho chỉ mục một phần
— gồm lập luận của BFL rằng tập khả đạt mỗi đỉnh nhỏ trong thực tế. **Lập luận đó không tự động
chuyển sang** trường hợp có ràng buộc nhãn (xem GAP-04 và §3), và đó là lý do GAP-02 không
chỉ là phát lại kết quả đã biết.

**Vì sao khó nhất.** Một cận dưới trong thuật toán đồ thị là khó, và ngân sách 52 tuần của một
tác giả đơn là ràng buộc thật. Đây là lập luận mạnh nhất ủng hộ **pivot D-C** (đặc trưng hóa)
thay vì D-A (xây dựng).

## 2.4. GAP-03 — bảo trì khấu hao

> **Mô tả.** Không có cơ chế nào được biết bảo trì một chỉ mục **âm-đúng-đắn** **một phần**
> dưới thao tác chèn với chi phí mỗi lần cập nhật được chứng minh là khấu hao.

**Lớp bằng chứng: INFERRED.**

| Công trình | Bảo trì | Động | Một phần | Âm đúng đắn | Chứng minh khấu hao |
|---|---|---|---|---|---|
| SEA 2025 | ✓ | ✓ (chỉ-chèn) | ✗ | ✓ | ✓ |
| DLCR | ✓ | ✓ (chèn + xóa) | ✗ | ✓ | ✓ |
| DAGGER | ✓ | ✓ (đầy đủ) | ✗ | ✓ | ✓ |
| DBL | ✓ | ✓ (chèn) | ✗ | ✓ | ✓ |
| Landmark | ✓ | ✗ | ✓ | ✗ | ✗ |
| **Mục tiêu** | ✓ | ✓ | ✓ | ✓ | **?** |

**Bằng chứng trái chiều — và đây là điểm đáng chú ý.** Kỷ luật **bất biến (immutability)** của
SEA 2025 — *"data associated with a node is immutable, guaranteeing that queries are answered
properly even if new nodes are inserted while the query is processed"* (đã đọc toàn văn) — là một
**dấu hiệu mạnh** rằng soundness dưới chèn chỉ-chèn là **đạt được**. Điều này tốt cho đề tài
nhưng **không đóng** khoảng trống: chỉ mục của SEA 2025 là **đầy đủ**.

## 2.5. GAP-04 — bộ bảo vệ runtime cho tác tử AI

> **Mô tả.** Không có bộ bảo vệ runtime cho tác tử AI nào đồng thời (i) hoạt động trên **đồ thị
> phụ thuộc nhân quả**, (ii) trả kết quả **ba giá trị** (TRUE/FALSE/UNKNOWN), (iii) có thể
> **chứng nhận** một câu trả lời FALSE, và (iv) bảo đảm **không có âm tính giả**.

**Lớp bằng chứng: HYBRID** — AUTHOR_CONFIRMED cho *từng thuộc tính*, INFERRED cho *phép hợp*.

| Thuộc tính | Bằng chứng | Trạng thái |
|---|---|---|
| (i) đồ thị phụ thuộc nhân quả | NeuroTaint dựng đồ thị nguồn gốc dữ liệu; PACE dựng đồ thị nguồn gốc chỉ-chèn (cả hai đã đọc toàn văn) | ✓ **ĐÃ XÁC MINH** |
| (ii) ba giá trị | Không hệ thống bảo mật tác tử nào được rà soát trả UNKNOWN. Thẩm phán LLM của NeuroTaint là nhị phân; tracker của TTP dựa trên recall; cơ chế cấm của PACE là nhị phân cho/phép | ✓ **ĐÃ XÁC MINH** (như một khoảng trống) |
| (iii)+(iv) FALSE có chứng nhận, không âm tính giả | Các monitor của văn học bảo mật là **heuristic**, không chứng nhận. Thẩm phán của NeuroTaint có thể sai theo cả hai hướng và bài báo **không** tuyên bố soundness | ✓ **ĐÃ XÁC MINH** |
| **phép hợp của cả bốn** | Bốn thuộc tính được xác minh **riêng lẻ**; **phép hợp** là suy luận | **GIẢ THUYẾT (suy luận)** |

**Cập nhật sau khi đọc TTP toàn văn.** Đây là phần quan trọng nhất của §6: **TTP không đóng
GAP-04** — nó **làm GAP-04 sắc hơn**. TTP đo được rằng soundness chứng nhận **sụp** qua ranh giới
phiên khi phụ thuộc được mang sang bằng kênh không được theo dõi, và **đo** được rằng cách
sửa (instrument kênh mang) khôi phục recall về 100 %. Đây là **thuộc tính độ phủ
instrumentation**, không phải bất khả thi thuật toán.

## 2.6. GAP-05 — benchmark

> **Mô tả.** Không có tập dữ liệu công khai nào thỏa **đồng thời** ba yêu cầu cấu trúc:
> đồ thị nguồn gốc chỉ-chèn + nhãn cạnh + khả đạt có ground-truth.

**Lớp bằng chứng: AUTHOR_CONFIRMED + audit đã xác minh vắng mặt.** Audit đã thăm dò **20** ứng
viên; **7** kho lưu trữ được xác nhận truy cập được; **0** thỏa bộ yêu cầu.

**Lý do cấu trúc (đây mới là điều làm nó thành khoảng trống chứ không phải thất bại tìm kiếm).**
Các tập dữ liệu sẵn có là **benchmark tác tử**, được thiết kế để đo tỉ lệ thành công tấn công và
hoàn thành nhiệm vụ — chúng **chưa bao giờ** được xây để ghi lại phụ thuộc dữ liệu. Hai thuộc
tính là **không thể thu được** từ chúng:

- **R7 (phụ thuộc nhân quả đáng tin)** — một trajectory ghi *thứ tự thời gian*, không phải *luồng
  dữ liệu*. "Lời gọi công cụ sau xảy ra sau" không có nghĩa "lời gọi sau đã tiêu thụ đầu ra của
  lời gọi trước". **Khôi phục nhân quả từ một trajectory là bất khả thi**; nó phải được **ghi lại
  tại thời điểm thực thi**.
- **R3 (nhãn cạnh)** — benchmark mang nhãn trên **đỉnh** (tên công cụ, vai trò), không phải trên
  **cạnh** (loại phụ thuộc).

**Ứng viên gần nhất.** TaintBench (của NeuroTaint) được đánh dấu `LIKELY` ở năm thuộc tính —
**tất cả ở mức THẤP**, và chỉ từ **mô tả đã công bố**, chưa kiểm chứng. Nếu hóa ra nó có cạnh
nhân quả có nhãn, GAP-05 thu hẹp còn "không có benchmark **tiêu chuẩn hóa**" — khoảng trống yếu
hơn nhưng vẫn thật.

## 2.7. GAP-06 — chỉ số đánh giá

> **Mô tả.** Không có chỉ số chuẩn nào đo *tần suất một bộ bảo vệ runtime có thể trả lời "chắc
> chắn là không" mà không phải duyệt*, cũng không đo *soundness* của một bộ bảo vệ như vậy —
> kể cả trên chính các benchmark tác tử đang dùng.

**Lớp bằng chứng: INFERRED.**

**Bằng chứng.** Các benchmark tác tử hiện có (AgentDojo, τ-bench, SWE-bench, MCP-Universe) đo
*tỉ lệ tấn công thành công*, *tỉ lệ hoàn thành nhiệm vụ*, và *tỉ lệ lách được phòng thủ*. Không
bài nào đo *chứng nhận*, vì không bài nào hỗ trợ câu trả lời có chứng nhận.

**Bằng chứng trái chiều — cần nói thẳng.** Văn học chỉ mục đồ thị **có** chỉ số *một phần*: tỉ
lệ khả đạt và tỉ lệ tránh duyệt mà CSUR §5.1 hàm ý. Đây là những **tiền thân trực tiếp** của
chỉ số CAR được đề xuất, nên CAR là một **sự tổng quát hóa** của một ý tưởng có sẵn sang bối
cảnh có ràng buộc nhãn động — **không phải một khái niệm hoàn toàn mới**. Bài báo **phải nói
điều này**.

## 2.8. GAP-07 — harness chứng nhận vi sai

> **Mô tả.** Không có harness nào **luân phiên** thao tác chèn và truy vấn rồi kiểm tra bất biến
> `FALSE ⟹ brute-force nói false`.

**Lớp bằng chứng: INFERRED.**

**Bằng chứng.** Audit không tìm thấy harness như vậy trong kho 900 bài. Hạ tầng tương đương
trong văn học chỉ mục đồ thị là **kiểm tra tính đúng đắn ad-hoc theo từng bài** — không phải
một harness tái sử dụng, đã công bố.

**Vì sao đây là khoảng trống thật chứ không phải điều hiển nhiên.** Một harness vi sai rất dễ
mô tả và rất dễ xây, nhưng việc phát hiện nó **vắng mặt** là có chất lượng: nó có nghĩa các tuyên
bố soundness được công bố của ngành dựa trên **chứng minh ở cấp bài báo** và **kiểm thử
tình huống cụ thể**, chứ không phải trên một kiểm tra vi sai độc lập.

**Bằng chứng nội bộ mạnh nhất.** Prototype của chính workspace này — vốn có **ba** lỗi
soundness (F-01, F-02, F-03) — minh họa đúng cái giá đó.

## 2.9. GAP-08 — đặc trưng theo độ phức tạp nhãn

> **Mô tả.** Chưa biết **mức độ phức tạp ngôn ngữ nhãn** cần thiết để một chỉ mục âm-đúng-đắn
> một phần **tồn tại**, và ở mức không gian nào.

**Lớp bằng chứng: INFERRED.**

**Bằng chứng.** Kho chứa các chỉ mục cho ngôn ngữ nhãn khác nhau — DLCR (alternation), Landmark
(bộ lọc nhãn), ICDE 2023 (nối nhãn đệ quy) — nhưng **không công trình nào lập chỉ mục theo độ
phức tạp của ngôn ngữ nhãn**. Văn học khả đạt tham số hóa có tồn tại (ngữ ngữ không ngữ cảnh,
truy vấn đường đi chính quy) nhưng coi *ngôn ngữ đường đi* là **đối tượng**, không phải là
**tham số** chi phối sự tồn tại của chỉ mục.

**Bằng chứng trái chiều.** Không tìm thấy.

> **Rủi ro đặc biệt của GAP-08.** Đây là một khoảng trống **định khung** hơn là **sự thật** —
> các kết quả gốc có thể đã tồn tại dưới thuật ngữ khác. Một reviewer có thể nói *"đây chỉ là
> văn học khả đạt ngữ ngữ không ngữ cảnh với từ vựng khác"*. **Bài báo phải trích dẫn văn học
> đó.** Đây là nội dung lõi của nhánh D-C.

## 2.10. GAP-09 — hình thức hóa chứng nhận vắng mặt

> **Mô tả.** Văn học chỉ mục một phần dùng "âm tính giả" và "dương tính giả" mà **không có
> phân biệt chuẩn hóa**, và **không có** hình thức hóa nào cho một đối tượng "chứng nhận vắng
> mặt" (absence certificate) mà bề rộng (width) bất biến trên toàn chỉ mục.

**Lớp bằng chứng: HYBRID** — khoảng trống *thuật ngữ* là AUTHOR_CONFIRMED; hình thức hóa *chứng
nhận* là INFERRED.

**Bằng chứng.** CSUR §5.1 thảo luận **cả hai** loại chỉ mục một phần một cách tường minh và
**phân biệt** chúng — *"partial indexes without false negatives"* vs *"partial indexes without
false positives"* — và ghi nhận sở thích thiết kế giữa chúng. Vậy thuật ngữ **có** được phân
biệt trong cách framing của khảo sát, nhưng **không** được vận hành nhất quán trong từng công
trình mà khảo sát rà soát.

**Bằng chứng trái chiều.** Khảo sát **có** phân biệt rõ ràng, điều này làm suy yếu đáng kể cách
diễn đạt "không có phân biệt nào tồn tại".

> **Cách phát biểu trung thực** (dùng cách này trong bài báo): *"Sự phân biệt được đưa ra trong
> framing của khảo sát nhưng không được vận hành nhất quán trong các công trình riêng lẻ; và
> không tồn tại hình thức hóa nào cho một đối tượng chứng nhận."*

---

# 3. Cấu trúc phụ thuộc giữa các khoảng trống

Chín khoảng trống không phải chín vấn đề độc lập. Chúng tạo thành **một chuỗi phụ thuộc**:

```text
GAP-08  (cần độ phức tạp nhãn nào?)
   │
   ├──► GAP-01  (chỉ mục như vậy có tồn tại không?)
   │        │
   │        ├──► GAP-03  (bảo trì được không?)
   │        │
   │        └──► GAP-04  (chuyển sang tác tử được không?)
   │
   └──► GAP-02  (nếu tồn tại, phải chiếm bao nhiêu không gian?)

Hạ tầng hỗ trợ:
   GAP-05 (dữ liệu)  →  GAP-06 (chỉ số)  →  GAP-07 (harness)

Xuyên suốt:
   GAP-09  (ngữ nghĩa: "chứng nhận vắng mặt" nghĩa là gì?)
```

**Hệ quả bốn điểm.**

1. **GAP-08 và GAP-01 là hai khoảng trống lý thuyết gánh vác.** Chúng khó nhất và cũng có giá trị
   nhất.
2. **GAP-03 là khả thi nhất** và là mục tiêu đầu tiên hợp lý sau khi chốt ngữ nghĩa.
3. **GAP-04 là khoảng trống ứng dụng có giá trị nhất** và dễ **diễn đạt** nhất.
4. **GAP-05/06/07 là hạ tầng** và là các đóng góp dự phòng.
5. **GAP-09 là framing**, và **ít mới nhất** trong chín khoảng trống.

> **Một bài báo chỉ có thể một cách hợp lệ tuyên bố **một hoặc hai** trong các khoảng trống này,
> không phải chín.** Các bộ đóng góp thực tế:

| Nhánh | Khoảng trống tuyên bố | Hình dạng đóng góp |
|---|---|---|
| **D-A** (xây dựng bảo mật) | GAP-01 + GAP-04 (+GAP-03) | Một chỉ mục + thể hiện tác tử của nó |
| **D-B** (thuần đồ thị) | GAP-01 + GAP-03 (+GAP-02) | Một chỉ mục + lập luận khấu hao của nó |
| **D-C** (đặc trưng hóa) | GAP-02 + GAP-08 | Một định lý biên (có thể là kết quả âm) |
| **D-D** (công cụ) | GAP-06 + GAP-07 (+GAP-05) | Một harness + một generator + một chỉ số |

---

# 4. Phân rã tính mới thành năm thành phần C1–C5

## 4.1. Bảng phân rã

Bộ audit **không chấp nhận** câu *"Sound Absence Certificates for Label-Constrained Reachability
in Dynamic AI-Agent Provenance Graphs"* là một tuyên bố tính mới. Nó tách câu đó thành **năm
thành phần kiểm chứng độc lập**:

| # | Thành phần | Mới? | Phán quyết |
|---|---|---|---|
| **C1** | Chứng nhận vắng mặt cho khả đạt | Một phần | **ĐƯỢC XÁC MINH MỘT PHẦN** — tồn tại cho khả đạt tĩnh thuần (họ BFL) |
| **C2** | Khả đạt có ràng buộc nhãn | Không | **BỊ BÁC BỎ làm mới** — DLCR (2022), Landmark (2017), P2H+ (2020), TODS (2021) |
| **C3** | Khả đạt động / chỉ-chèn | Không | **BỊ BÁC BỎ làm mới** — SEA 2025, DLCR, DAGGER (2013), DBL (2021) |
| **C4** | **Chỉ mục một phần với âm đúng đắn** | Được tuyên bố | **CHƯA XÁC MINH** — không tìm thấy trong kho 900 bài; nay đã đọc xong 3 bài, kết luận vẫn là **vẫn mở** |
| **C5** | Thể hiện nguồn gốc cho tác tử AI | Được tuyên bố | **ĐƯỢC XÁC MINH MỘT PHẦN** — NeuroTaint/PACE dựng đồ thị nguồn gốc; không cái nào dựng chỉ mục hay chứng nhận |

> **Chỉ C4 và C5 có thể mang một tuyên bố tính mới ở cấp hội nghị hàng đầu. C2 và C3 là
> công trình trước và không bao giờ được tuyên bố là mới.**

## 4.2. Tìm kiếm bốn chân — kiểm tra trực tiếp

```text
        partial?  dynamic?  label-constrained?  sound-negative?
             |         |            |                   |
  DLCR        ✗         ✓              ✓                   ✓
  SEA 2025    ✗         ✓              ✗                   ✓
  Landmark    ✓         ✗              ✓                   ✗   (hướng dương tính giả)
  GRAIL       ✓         ✗              ✗                   ✗
  DAGGER      ✗         ✓              ✗                   ✓
  DBL         ✗         ✓              ✗                   ✓
  BFL family  ✓         ✗              ✗                   ✓
  ----------------------------------------------------------------
  SARC/APEX   ✓         ✓              ✓                   ✓   ← phép hợp được tuyên bố
```

**Kết quả: không có kết quả nào khớp.** Kho không chứa chỉ mục nào chiếm ô đó.

## 4.3. Đối chiếu với bốn mức độ chồng lấn toán học

Bộ audit đã thử **17** phép tương đương toán học (dynamic transitive closure, incremental
single-source reachability, memoization, cached graph traversal, partial materialization,
incremental view maintenance, regular path query indexing, label-filtered reachability, abstract
interpretation, conservative data-flow analysis, monotone data-flow frameworks, fixpoint caching,
Datalog evaluation, negative reachability filtering, existing IFC enforcement…).

| Mức | Số | Nội dung đáng chú ý |
|---|---|---|
| **TRÙNG KHỚP CHÍNH XÁC** | **0** | Không công trình nào thực hiện đúng hàm mục tiêu với đúng bảo đảm trên đúng mô hình đồ thị |
| **TƯƠNG ĐƯƠNG TOÁN HỌC** | **0** | Không tìm thấy hình thức nào cho đầu ra không phân biệt được với đầu ra đề xuất trên cùng đầu vào |
| **CHỒNG LẤN CAO** | 4 | Họ BFL; trừu tượng hóa (abstract interpretation); FMR / ngữ nghĩa bounded-visit; DLCR |
| **CHỒNG LẤN TRUNG BÌNH** | 6 | Khung dữ liệu luồng đơn điệu; thuật toán worklist; vật chất hóa một phần; bảo trì view tăng dần; cache điểm cố định; chỉ mục truy vấn đường đi chính quy |
| **LIÊN QUAN NHƯNG KHÁC BIỆT** | 5 | Vật chất hóa một phần; bảo trì view; cache điểm cố định; đánh giá Datalog; lọc khả đạt âm |
| **CHƯA XÁC MINH** | 3 | TODS 2021; ICDE 2023; TTP — **cả ba đều chưa đọc** *(nay đã đọc xong — xem §6)* |

**Bốn mục chồng lấn cao — điểm khác biệt thật sự:**

| Ứng viên | Chiều chồng lấn | Khác biệt thật sự |
|---|---|---|
| **Họ BFL** (âm đúng đắn một phần) | *ý tưởng cốt lõi* và *động lực* | Tĩnh, khả đạt thuần; không nhãn; không động. Chính khảo sát nói phép hợp còn mở |
| **Trừu tượng hóa / phân tích dữ liệu luồng bảo thủ** | *cơ chế* (lưu siêu tập ⟹ chứng nhận vắng mặt) | Một khung chung, không phải một chỉ mục; không tìm thấy thể hiện nào với LCR động |
| **FMR / ngữ nghĩa bounded-visit** | *ngữ nghĩa ba giá trị* | Trên khả đạt thuần; không ràng buộc nhãn; không phải chỉ mục |
| **DLCR** | *thể hiện bài toán* (khả đạt có ràng buộc nhãn động) | Đầy đủ: không gian \(O(\lvert V\rvert\lvert E\rvert)\). Khác biệt là **không gian**, không phải hàm |

> **Ghi chú quan trọng về cơ chế chồng lấn.** Chồng lấn với *trừu tượng hóa* là phát hiện trí tuệ
> thú vị nhất của audit, và nó **không phải mối đe dọa** — nó **chính là nguyên lý thiết kế**. Nó
> cũng có nghĩa bài báo **không nên** trình bày cơ chế như một phát minh; nên trình bày nó là
> **lý do** việc xây dựng là khả thi, và trích dẫn đúng dòng dõi nội xấp xỉ.

## 4.4. Bốn tuyên bố bị bác bỏ — sửa trước khi viết

Ba tuyên bố đầu tiên ở §0.4 là **phát hiện chồng lấp tính mới (novelty-overclaim)** và là
**kết quả quan trọng nhất** của báo cáo này dành cho tác giả đang viết.

## 4.5. Công thức tuyên bố được khuyến nghị

> *Chúng tôi nghiên cứu chỉ mục một phần âm-đúng-đắn cho khả đạt có ràng buộc nhãn động trên các
> DAG nguồn gốc có nhãn chỉ-chèn. Phép hợp này được ACM Computing Surveys 2025 (§5.1) nhận
> diện là một thách thức mở. Chúng tôi đặc trưng hóa vùng trong đó một chỉ mục như vậy có thể
> tồn tại, đưa ra một cách xây dựng dưới một hạn chế về ngôn ngữ nhãn đã nêu, và chứng minh tính
> đúng đắn của nó.*

**Nguyên tắc:** dùng công thức này **nguyên văn**, đừng mạnh hơn. Đây là mức mà bằng chứng
**thực sự** hỗ trợ.

---

# 5. Bảng so sánh gộp với bốn đối chiếu

## 5.1. Bốn đối chiếu — mỗi cái thiếu đúng một chân

```text
Work        | Labels        | Dynamic | Update model | Partial | Compl. | Sound-neg | Query         | Space
------------|---------------|---------|--------------|---------|--------|-----------|---------------|-------------------------
DLCR        | yes (SET/alt) | YES     | insert+delete | NO      | YES    | n/a (com.) | ?            | O(|V||E|) complete
  PVLDB 2022|               |         |              |         |        |           |               |
SEA 2025    | NO            | YES     | append-only  | NO      | YES    | YES       | O(1)         | complete
  Bulteau+  |               |         |              |         |        |           |               |
Landmark    | yes (filters) | NO      | static       | YES     | NO     | NO (FP)   | ?            | sub-quadratic
  SIGMOD2017 |               |         |              |         |        |           |               |
DAGGER/DBL  | NO            | YES     | insert(+del) | NO      | YES    | YES       | ?            | O(n^2)
  2013/2021 |               |         |              |         |        |           |               |
------------|---------------|---------|--------------|---------|--------|-----------|---------------|-------------------------
THIS WORK   | yes (SET)     | YES     | append-only  | YES     | NO     | YES       | sub-linear   | sub-quadratic
  (SARC)    |               |         |              |         |        | (proved)   |               |
```

> **Đọc hai cột cuối.** "Partial" và "Sound-negative" được điền vào **đúng một hàng** — hàng
> cuối cùng. Điều đó vẫn đúng **sau khi** cả ba bài quyết định được đọc. **Tuyên bố khoảng trống
> trung tâm của audit vẫn sống.**

## 5.2. Đối chiếu với ba bài quyết định đã đọc

```text
Work        | Labels        | Dynamic | Update model | Partial | Compl. | Sound-neg | Query         | Space
------------|---------------|---------|--------------|---------|--------|-----------|---------------|-------------------------
Chen&Singh  | yes (SET/alt) | NO      | static       | NO      | YES    | n/a (com.) | intervals    | compressed TC (complete)
  TODS 2021 |               |         |              |         |        |           |               |
RLC         | yes (CONCAT)  | NO      | static+centr.| NO      | YES    | n/a (com.) | O(|Lout|+|Lin|)| O(|V|^2|L|^k) worst
  ICDE 2023 |               |         |              |         |        |           |               |
TTP         | NO            | YES     | append-only  | NO      | YES    | NO        | BFS per      | O(n^2) edges/session
  Zenodo 26 |               |         |              |         |        | (no cert.) | detection    |
```

## 5.3. Chi tiết từng đối chiếu

### DLCR (PVLDB 2022) — `10.14778/3529337.3529348` · **ĐÃ ĐỌC TOÀN VĂN**

| Trục | Giá trị | Bằng chứng |
|---|---|---|
| Nhãn | ✓ (theo **tập** nhãn) | Đã đọc toàn văn |
| Động | ✓ (chèn **và** xóa) | Đã đọc toàn văn |
| Một phần | ✗ — **đầy đủ**, không gian \(O(\lvert V\rvert\lvert E\rvert)\) | CSUR §5.1 |
| Âm đúng đắn | không áp dụng (đầy đủ) | DLCR §4.1.6 phân biệt rõ hai chế độ lỗi |
| Thiếu chân của SARC | **một phần** | |

> §4.1.6 của DLCR là nguồn cho phát biểu quan trọng nhất về hướng lỗi: một chỉ mục kiểu
> landmark (hướng sai dương) **không thể** có thuộc tính âm đúng đắn của SARC.

### SEA 2025 (Bulteau et al.) — `10.4230/LIPIcs.SEA.2025.9` · **ĐÃ ĐỌC TOÀN VĂN**

| Trục | Giá trị | Bằng chứng |
|---|---|---|
| Nhãn | ✗ — **không nhãn** | Đã đọc toàn văn |
| Động | ✓ (chỉ-chèn DAG) | Đã đọc toàn văn |
| Một phần | ✗ — **đầy đủ** | Đã đọc toàn văn |
| Âm đúng đắn | ✓ (nhưng trên chỉ mục đầy đủ) | — |
| Truy vấn | \(O(1)\) | Đã đọc toàn văn |
| Thiếu chân của SARC | **một phần** + **nhãn** | |

> **Hai điều cần nói rõ khi so sánh.** (1) Định lý 3 của SEA 2025 (Dilworth) đặt cận chuỗi bằng
> **bề rộng đồ thị** \(w(G)\) — vì vậy **bất kỳ** so sánh công bằng với SEA 2025 **phải** báo cáo
> \(w(G)\). (2) Kỷ luật **bất biến** của nó (*"data associated with a node is immutable,
> guaranteeing that queries are answered properly even if new nodes are inserted while the query
> is processed"*) là **dấu hiệu mạnh** rằng soundness dưới chèn chỉ-chèn là khả thi — nhưng
> chỉ mục của nó vẫn **đầy đủ**.

### Landmark Indexing (SIGMOD 2017) — `10.1145/3035918.3035955` · **ĐÃ ĐỌC TOÀN VĂN**

| Trục | Giá trị | Bằng chứng |
|---|---|---|
| Nhãn | ✓ (bộ lọc nhãn) | Đã đọc toàn văn |
| Động | ✗ — tĩnh | Đã đọc toàn văn |
| Một phần | ✓ | Đã đọc toàn văn |
| Âm đúng đắn | ✗ — **hướng dương tính giả** | DLCR §4.1.6 |
| Thiếu chân của SARC | **âm đúng đắn** + **động** | |

> **Hai chế độ lỗi là bù trừ, không phải thay thế.** Một index hướng dương tính giả không thể
> đồng thời hướng âm tính giả mà không mất tính đầy đủ — đây là lý do Landmark là **đối chiếu**
> chứ không phải **tiền thân trực tiếp**.

### DAGGER (2013) / DBL (2021) — `10.48550/arXiv.1301.0977` (DAGGER) · **CHƯA ĐỌC TOÀN VĂN**

| Trục | Giá trị | Bằng chứng |
|---|---|---|
| Nhãn | ✗ — khả đạt thuần | Kho |
| Động | ✓ — DAGGER đầy đủ; DBL chèn-**chỉ** | Kho |
| Một phần | ✗ | Kho |
| Âm đúng đắn | ✓ | Kho |
| Thiếu chân của SARC | **nhãn** | |

> ⚠️ **Lưu ý xác minh DOI.** DOI `10.48550/arXiv.1301.0977` của DAGGER được đánh dấu
> `DOI_INVALID_404` trong `DOI_VERIFICATION_RECONCILED.csv` của chính repo, và truy vấn trực tiếp
> `https://api.crossref.org/works/10.48550/arxiv.1301.0977` **không** trả về bản ghi Crossref
> (HTTP 404). DOI này là DOI kiểu arXiv của DataCite, không phải DOI Crossref. **Định danh
> arXiv `1301.0977` là đáng tin** (`https://arxiv.org/abs/1301.0977`); xem §11 VĐ-6.

---

# 6. Ba bài quyết định — thân phận đã xác minh và phán quyết

## 6.1. Bảng tổng hợp

| # | Cách gọi trong audit cũ | **Thân phận chính xác đã xác minh** | **Trạng thái** | **Đe dọa tính mới** |
|---|---|---|---|---|
| 1 | *"Chen & Singh — ACM TODS 2021"* | **Yangjun Chen, Gagandeep Singh. *Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries.* ACM TODS 46(2):1–50, 2021. DOI `10.1145/3451159`** | **ABSTRACT_ONLY** (bị paywall; đã đọc 3 nguồn thứ cấp độc lập) | **KHÔNG BÁC BỎ.** Tĩnh, đầy đủ, ràng buộc theo **TẬP** nhãn, không động, không chứng nhận vắng mặt. |
| 2 | *"ICDE 2023" (recursive label-concatenated)* | **Chao Zhang, Angela Bonifati, Hugo Kapp, Vlad Ioan Haprian, Jean-Pierre Lozi. *A Reachability Index for Recursive Label-Concatenated Graph Queries.* ICDE 2023, pp. 67–81. DOI `10.1109/icde55515.2023.00013`, arXiv `2203.08606`** | **ĐÃ ĐỌC TOÀN VĂN** (arXiv 2203.08606v5, 159 390 ký tự) | **KHÔNG BÁC BỎ.** Tĩnh + tập trung tâm theo thiết kế; ràng buộc theo **NỐI** nhãn, không phải tập; đầy đủ, không một phần. |
| 3 | *"TTP — VLDB 2025"* | **Andre Byrd (tác giả duy nhất). *Transitive Taint Propagation for Shared Agent State.* Chuỗi preprint Zenodo, 2026 (`10.5281/zenodo.20786402` / `20793383` / `20838847`; SSRN `10.2139/ssrn.6973658`)** | **ĐÃ ĐỌC TOÀN VĂN** (cả 3 tài liệu, CC-BY-4.0) | **KHÔNG BÁC BỎ — và CỦNG CỐ một cách có chất lượng.** TTP **đo** rằng soundness chứng nhận vắng mặt **sụp từ 100 % xuống 3 %** qua ranh giới phiên. Nó cho thấy chứng nhận vắng mặt **nhạy cảm qua phiên**, không phải là bất khả thi. |

> **Phát hiện chính.** *Không* bài nào trong ba bài bác bỏ SARC/APEX. Quan trọng hơn, **cách framing
> của chính audit về cả ba bài đều sai về mặt thư mục, theo cách làm thay đổi đáng kể đánh giá
> rủi ro*. Nghiêm trọng nhất: *"TTP — VLDB 2025 bởi Zou et al."* **không tồn tại** như mô tả. Bài
> mà audit sợ (*"TTP chứng minh chứng nhận vắng mặt là bất khả thi"*) **nói ngược lại**.

## 6.2. Bài 1 — Chen & Singh, ACM TODS 2021

**Thân phận (đã xác minh toàn bộ):**

| Trường | Giá trị |
|---|---|
| **Tên đầy đủ** | *Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries* |
| **Tác giả** | **Yangjun Chen**, **Gagandeep Singh** |
| **Đầu báo** | *ACM Transactions on Database Systems* (TODS) |
| **Số / tập / trang** | **46 (2), 1–50** |
| **Năm** | 2021 (online 2021-05-29; in 2021-06-30) |
| **DOI** | **`10.1145/3451159`** — ✅ **RESOLVES** (HTTP 200, bản ghi Crossref đầy đủ) |
| **ISSN** | 0362-5915 (in), 1557-4644 (online) |
| **OA** | ❌ `is_oa: false`, `oa_status: "closed"`, không có bản sao kho nào |
| **arXiv** | **Không tồn tại** |
| **DBLP key** | `journals/tods/ChenS21` |

**Trạng thái: ABSTRACT_ONLY.** Nhà xuất bản (ACM DL) đặt sau thử thách bot Cloudflare; Unpaywall,
OpenAlex và Semantic Scholar đều báo **closed**; không có bản OA hợp pháp nào được tìm thấy.
Một tuyến toàn văn duy nhất (luận văn thạc sĩ của **Mohammadsadegh Najafi** tại SNU — *cùng
chương trình nghiên cứu*) nằm sau một cổng JavaScript; việc vượt cổng bị **từ chối có chủ đích**
và bản tải đã **bị bỏ**, không phải bị lách.

**Nguồn thay thế hợp pháp đã đọc:** (1) abstract chính thức từ Crossref; (2)
**Chakraborty, Najafi & Satti (2021)**, *Improved Graph Indexing Algorithms for Label-Constrained
Reachability Queries*, NTNU Open Journal — **đã đọc toàn văn**, lưu tại
`_tools/papers/decisive/Chakraborty_Najafi_Satti_2021_NTNU_LCR_Indexing.md`; (3) mô tả độc lập
của Zhang et al. ICDE 2023 §II.

**Phân tích ở mức abstract:**

| Trục | Giá trị | Căn cứ |
|---|---|---|
| Bài toán | LCR: có đường đi \(u \to v\) mới tập nhãn **⊆** \(S\) không? | Abstract, câu 1 |
| Mô hình đồ thị | Đồ thị có hướng có nhãn cạnh \(G\) | Abstract, câu 1 |
| Cấu trúc dữ liệu | **Bao phủ chuyển tiếp nén** lưu dưới dạng **khoảng trên các cây bao phủ**; mỗi đỉnh có hai dãy đỉnh (một đi ra qua khoảng, một đi vào) | Abstract, câu 3–5 |
| **Đầy đủ / sound** | Lưu **bao phủ chuyển tiếp nén** — tức **toàn bộ** tập đáp án, đã nén. Trả lời **chính xác** mọi truy vấn LCR. Vì vậy **đầy đủ**, **không có âm tính giả** | Abstract, câu 3 |
| **Có ràng buộc nhãn?** | ✅ **CÓ** — nhưng theo **TẬP** nhãn (alternation), không phải nối | Abstract, câu 1 |
| **Động?** | ❌ **KHÔNG.** Không có cơ chế chèn/xóa/cập nhật nào được nhắc đến; xây dựng là một lần | Abstract (vắng mặt mọi khái niệm cập nhật); Zhang et al. §II |
| **Một phần?** | ❌ **KHÔNG — ĐẦY ĐỦ.** "Nén" ≠ "một phần": bao phủ chuyển tiếp nén là **không mất thông tin** | Abstract, câu 3 |
| **Chứng nhận vắng mặt?** | ❌ **KHÔNG.** Chỉ là một chỉ mục truy vấn trên bao phủ đầy đủ. Không đối tượng chứng nhận, không ngữ nghĩa ba giá trị | Abstract (toàn bộ) |

**Phán quyết đe dọa: KHÔNG BÁC BỎ.** Mọi chân của phép hợp SARC đều vắng:

| Chân của SARC/APEX | Chen & Singh (TODS 2021) | Phán quyết |
|---|---|---|
| Có ràng buộc nhãn | ✅ LCR theo tập nhãn | **Chung** — đây là công trình trước, audit đã thừa nhận cho C2 |
| Động | ❌ xây dựng tĩnh | **Chân của SARC** |
| Một phần | ❌ bao phủ chuyển tiếp nén đầy đủ | **Chân của SARC** |
| Âm đúng đắn / chứng nhận vắng mặt | ❌ không chứng nhận; chỉ trả lời chính xác | **Chân của SARC** |

**Bằng chứng tương ứng độc lập từ một nguồn OA đồng thời** (Chakraborty–Najafi–Satti 2021,
§5 "Conclusion and Future Work"):

> *"With Landmark Indexing, the space usage of our index structures is also exponential in terms of the alphabet size. It would be an interesting open problem to design an indexing structure that is scalable with the alphabet size. Another challenging problem is to support LCR queries for graphs changing dynamically, where either the edges are inserted/deleted dynamically or the labels are modified dynamically."*
>
> *(Dịch nghĩa: Với Landmark Indexing, không gian sử dụng của các cấu trúc chỉ mục của chúng tôi cũng theo cấp số nhân của kích thước bảng chữ cái. Sẽ là một bài toán mở thú vị nếu thiết kế một cấu trúc chỉ mục **mở rộng được** theo kích thước bảng chữ cái. Một bài toán khác đầy thách thức là hỗ trợ truy vấn LCR cho các đồ thị thay đổi động, khi cả cạnh được chèn/xóa động lẫn nhãn được sửa đổi động.)*

Đây là một **tuyên bố trực tiếp, đồng thời, mở-access** của một tác giả thuộc nhóm SNU rằng **LCR
động là bài toán mở vào năm 2021** — đúng năm của bài TODS. Nó **xác nhận chéo** tuyên bố
CSUR §5.1 từ một nguồn độc lập, và **mạnh hơn** khảo sát vì nó **gọi tên chính xác** trục động.

**Mô tả độc lập về phương pháp** (Zhang et al. ICDE 2023 §II):

> *"Chen et al. [26] proposed a recursive method to handle LCR queries, where an input graph is recursively decomposed into spanning trees and graph summaries."*

**Ghi chú về quy mô.** Audit từng gọi TODS 2021 là *"bài 50 trang"* và dùng đó để định giá thời
gian đọc. Số trang 1–50 có thật, nhưng **số trang không phải thước đo độ sâu kỹ thuật** — một
phần lớn bài TODS là phần đầu, tham khảo và phụ lục. Rủi ro kỹ thuật nay đã được giới hạn.

## 6.3. Bài 2 — Zhang et al., ICDE 2023 (RLC)

**Thân phận (đã xác minh toàn bộ):**

| Trường | Giá trị |
|---|---|
| **Tên đầy đủ** | *A Reachability Index for Recursive Label-Concatenated Graph Queries* |
| **Tác giả** | **Chao Zhang**, **Angela Bonifati**, **Hugo Kapp**, **Vlad Ioan Haprian**, **Jean-Pierre Lozi** |
| **Đơn vị** | Lyon 1 University, Lyon, Pháp (Zhang, Bonifati); Oracle Labs, Zürich, Thụy Sĩ (Kapp, Haprian, Lozi) |
| **Đầu báo** | 2023 IEEE 39th International Conference on Data Engineering (ICDE) |
| **Trang** | **67–81** |
| **Năm** | 2023 (tháng 4) |
| **DOI** | **`10.1109/icde55515.2023.00013`** — ✅ **RESOLVES** (HTTP 200) |
| **arXiv** | **`2203.08606`** (v5, 2022-07-20) |
| **OA** | ✅ `is_oa: true`, `oa_status: green` |
| **Toàn văn OA** | `https://arxiv.org/pdf/2203.08606` — và bản HAL `https://hal.science/hal-03905483v1/file/2203.08606.pdf` |
| **Mã nguồn mở** | `https://github.com/g-rpqs/rlc-index` (Java, CC0-1.0) |
| **Bản cục bộ** | `_tools/papers/decisive/RLC_ICDE2023_2203.08606v5.md` (159 390 ký tự) |

**Trạng thái: ĐÃ ĐỌC TOÀN VĂN.**

**Trích xuất chính.**

- **Mô hình đồ thị:** đồ thị có nhãn cạnh \(G = (V, E, L)\), \(L\) hữu hạn, \(E \subseteq V \times L \times V\).
- **Ngữ nghĩa:** **đường đi tùy ý** — đỉnh/cạnh có thể lặp. Dưới ngữ nghĩa đường đi đơn giản,
  RLC là **NP-đầy đủ** → ngoài phạm vi.
- **Truy vấn:** bộ ba \((s, t, L^+)\), \(L^+ = (l_1,\dots,l_k)^+\) là Kleene-plus của một dãy nhãn
  dài \(\le k\); đúng nếu ∃ đường đi \(p(s,t)\) với \(MR(\Lambda(p)) = L\).
- **Thiết bị cốt lõi — minimum repeat:** \(MR(L)\) = lặp ngắn nhất của dãy nhãn \(L\)
  (**Bổ đề 1**: \(MR\) là duy nhất). **Kernel** = phần lặp của một dãy nhãn.
- **Cấu trúc:** mỗi đỉnh \(v\) mang hai tập: \(Lin(v) = \{(u, L') \mid u \leadsto v,\ L' \in S^k(u,v)\}\)
  và \(Lout(v) = \{(w, L') \mid v \leadsto w,\ L' \in S^k(v,w)\}\); mỗi mục chỉ mục có lược đồ
  **(vid, mr)**.
- **Thuật toán:** truy vấn là một **merge-join** giữa `Lout(s)` và `Lin(t)` → \(O(\lvert Lout(s)\rvert
  + \lvert Lin(t)\rvert)\). Lập chỉ mục dùng **kernel-based search (KBS)** (tìm kiếm kernel theo độ
  sâu \(k\) + BFS có dẫn hướng).
- **Bảo đảm:** **Định lý 3** là một **đẳng thức** — chỉ mục trả TRUE **⟺** tồn tại đường đi
  chứng cứ. Do đó **không âm tính giả** (không bỏ sót TRUE) và **không dương tính giả**.

**Bốn kết luận then chốt:**

1. **Ràng buộc là NỐI, không phải TẬP.** Nguyên văn từ §II:
   > *"The compression in LCR queries is an alternation of edge labels, while the one in RLC queries is a concatenation of edge labels. The completely different path constraint makes LCR indexes inapplicable for processing RLC queries."*
   >
   > *"for an LCR indexing algorithm, it is sufficient to traverse any cycle in a graph only once. Conversely, in the case of RLC queries, a cycle, especially a self loop, might need to be traversed multiple times depending on label sequences along paths. Therefore, indexing approaches for LCR queries are not applicable for indexing RLC queries."*

2. **Tĩnh và tập trung tâm — theo tuyên bố của chính bài báo.** Nguyên văn từ §II:
   > *"we focus on designing an index-based solution to handle reachability queries with path constraints of recursive concatenation over a **static and centralized graph** under the arbitrary path semantics, which is an open challenge in the design of reachability indexes."*

3. **ĐẦY ĐỦ, không một phần.** Nó vật chất hóa bao phủ chuyển tiếp **mở rộng** với dãy nhãn; nó
   *nén* và *cô đọng* (loại mục thừa) nhưng **không mất thông tin** — Định lý 3 là đẳng thức trên
   quan hệ đầy đủ. §VI báo cáo "extended transitive closure (ETC)" như **baseline**, và ưu thế
   của RLC được đo ở **không gian và thời gian lập chỉ mục**, không bao giờ ở tính đúng đắn.

4. **Có một va chạm thuật ngữ phải xử lý tường minh.** Bài báo dùng "sound" theo nghĩa
   **"cả đúng và đầy đủ"** (đẳng thức), **KHÔNG** theo nghĩa "âm đúng đắn" của SARC. Một
   reviewer đọc abstract RLC có thể nghĩ *"sound and complete index ⟹ thuộc tính âm đúng đắn
   của SARC đã tồn tại"*. **Điều đó sai**: đầy đủ là **đối lập** của một phần.

**Phán quyết đe dọa: KHÔNG BÁC BỎ.** Để bác bỏ, RLC sẽ phải có ít nhất: cập nhật động (không có),
một cấu trúc một phần có âm đúng đắn (nó đầy đủ), hoặc ngữ nghĩa chứng nhận vắng mặt (nó chỉ có
câu trả lời chính xác). **Nó không có cái nào trong ba cái.**

**Thu hẹp duy nhất mà RLC áp đặt** là về *cách SARC framing trục nhãn* — và nó **có lợi** cho
SARC. RLC là minh chứng tốt nhất hiện có rằng một chỉ mục **đầy đủ** có ràng buộc nhãn chỉ có thể
được xây bằng cách vật chất hóa tích lũy nhãn — \(O(\lvert V\rvert^2\lvert L\rvert^k)\) không gian —
và **không bao giờ thoát ra** khỏi điều đó, vì nó **phải** giữ đầy đủ để giữ đúng. Tuyên bố của
SARC — *một phần* + *âm đúng đắn* + *động* — vì thế là **bước đi tiếp theo tự nhiên**.

## 6.4. Bài 3 — TTP (Andre Byrd, 2026)

**Thân phận (đã xác minh toàn bộ — và khác đáng kể so với bản ghi của audit):**

Audit ghi THREAT-10 là *"TTP, VLDB 2025"*, *"bởi Zou et al."*. **Mỗi thành phần đều sai.**

| Trường | Giá trị đúng |
|---|---|
| **Tên (bài lý thuyết)** | *Transitive Taint Propagation for Shared Agent State: A Trust Primitive for the Verified Field* |
| **Tên (bài thực nghiệm)** | *Transitive Taint Propagation for Shared Agent State: An Empirical Evaluation — Measured Accuracy, the Soundness Boundary, and Performance of a Reference Implementation* |
| **Tên (bài đồng hành)** | *Transitive Taint Propagation for Shared Agent State: Measured Generalization Across Models and Topologies — An Empirical Companion (v0.3)* |
| **Tác giả** | **Andre Byrd — TÁC GIẢ DUY NHẤT.** Đơn vị: *Six Sense Enterprise Services LLC (Odingard Security)*, ORCID `0009-0002-2878-732X`. **Không có "Zou et al." — không có đồng tác giả nào.** |
| **Đầu báo** | **KHÔNG CÓ.** Zenodo *Preprint* (`resource_type.subtype = "preprint"`). **Không phải VLDB**, không phải hội nghị bình duyệt nào. |
| **Năm** | **2026** (2026-06-21 lý thuyết; 2026-06-22 thực nghiệm; 2026-06-25 đồng hành). **KHÔNG phải 2025.** |
| **DOIs** | Lý thuyết **`10.5281/zenodo.20786402`** (cũng **SSRN `10.2139/ssrn.6973658`** — đã xác minh qua Crossref, tiêu đề khớp) · Thực nghiệm **`10.5281/zenodo.20793383`** (SSRN `10.2139/ssrn.6976282`) · Đồng hành **`10.5281/zenodo.20838847`** |
| **Zenodo resolution** | ⚠️ **`https://api.crossref.org/works/10.5281/zenodo.20793383` → HTTP 404.** DOI **có** phân giải qua `https://zenodo.org/api/records/20793383` và `https://doi.org/10.5281/zenodo.20793383`. 404 là **hiện tượng Crossref không lập chỉ mục DOI do DataCite đăng ký**, **không phải DOI hỏng**. |
| **arXiv** | **Không có** |
| **Giấy phép** | CC-BY-4.0, `access_right = open` — cả ba bản |
| **Bản cục bộ** | `_tools/papers/decisive/TTP_primitive_v0_1_Zenodo20786402.md` (17 368 ký tự) · `TTP_empirical_v0_1_Zenodo20793383.md` (19 300) · `TTP_companion_v0_3_Zenodo20838847.md` (25 882) |

**Trạng thái: ĐÃ ĐỌC TOÀN VĂN** (cả ba tài liệu, CC-BY-4.0).

**Mô hình đồ thị.** Trường chia sẻ \(F\) các lần ghi; một lần ghi \(w = (id, author, content,
deps, t)\), \(deps \subseteq F\). Đồ thị phụ thuộc \(G = (V, E)\) — **DAG theo thứ tự dấu thời
gian**, mỗi đỉnh là một lần ghi, cạnh \(u \to v\) ⟺ \(u \in v.deps\). Nguyên văn: *"It is
append-only and grows monotonically."*

**Ba thao tác của primitive.** (1) **Ghi nguồn gốc tại thời điểm ghi** — \(w.deps\) được ghi như
cạnh vào; \(w.deps\) và \(w.content\) **phải** được ràng buộc dưới chữ ký và một cam kết mậm mã.
(2) **Lan truyền taint khi phát hiện** — với lần ghi nhiễm \(p\):
\(B(p) = \{ v \in V : \text{có đường đi có hướng } p \leadsto v \text{ trong } G \}\); tính bằng
**duyệt tiến**. (3) **Cô lập** — đánh dấu \(B(p)\); các biện pháp theo chi phí tăng dần: **Cách ly**
(rẻ nhất, đảo ngược) · **Xác minh lại** · **Hoàn tác**.

**Bốn thuộc tính — lập luận trực quan, chứng minh được trì hoãn.** Bài báo nói thẳng trong §8
*"What Is Deferred (the Honest Ledger)"*:

> *"This paper defines and argues; **it does not prove or measure**."*

- **P1 — Soundness của cô lập (không bỏ sót hậu duệ):** *"Every write that transitively depended on p
  is in B(p)."* Lưu ý then chốt **trong chính bài báo**: *"Soundness rests entirely on the
  completeness and integrity of the recorded edges: a write that hides a true dependency (omits
  it from deps) can escape B(p). This is the central adversarial assumption to be discharged."*
- **P2 — Bao hàm quá mức có kiểm soát:** over-containment *"can arise only from spurious recorded
  edges, not from the propagation rule itself. The risk is therefore an input-integrity risk, not
  an algorithmic one."*
- **P3 — Khả thi dưới ràng buộc quy mô:** *"this property does not hold for the naive realization …
  we claim it only for the bounded/lazy variants described there, and only as a target to be measured,
  **not yet as an achieved result**."*
- **P4 — Bảo toàn khả năng kiểm toán:** cô lập không bao giờ xóa hay viết lại một lần ghi.

**§5 — ràng buộc quy mô: đoạn quan trọng nhất đối với SARC.**

- **§5.1 Chi phí ngây thơ:** *"per-write provenance storage grows without bound, and a single
  detection can, in the worst case, require traversal proportional to the size of the field."*
- **§5.2 Bốn đòn bẩy — được nêu như *không gian thiết kế*, chưa đo:**
  - **Bounded-depth taint** — *"trace only N hops from p, accepting a precision/cost trade and
    reporting the bound explicitly."*
  - **Lazy evaluation** — *"compute B(p) only upon an actual detection event, never on the write path."*
  - **Provenance summaries** — *"probabilistic structures (e.g., Bloom-filter ancestry sets) or
    cryptographic accumulators that answer 'did v depend on p?' without materializing the full
    graph, **trading exactness for bounded space**."*
  - **Frontier checkpointing** — *"periodically attest a trusted frontier of the field so traversal
    need not pass beyond the last checkpoint."*
- **§5.3 Kẻ tấn công chưa giải quyết:** (a) *giấu phụ thuộc* để đánh bại P1; (b) *tối đa hóa bán
  kính* để vũ khí hóa cô lập thành DoS. *"Defending P1 against (a) requires binding deps to
  content so tightly that producing a useful derived write without recording its true dependency is
  infeasible — **an open problem we name but do not solve here**."*

**Bài thực nghiệm — §5, phép đo quyết định.**

> *"The within-session 100 % recall does not establish cross-session soundness. We tested the
> boundary directly. … Therefore a dependency that crosses a session boundary is recovered only
> if it is re-read in the later session. A dependency carried across the boundary by other means
> — carried context, a summary injected into the new session, or an orchestrator passing state —
> is **never observed as a read, records no edge, and is missed**."*

| Tỉ lệ phụ thuộc qua phiên được mang **không** đọc lại | 0.00 | 0.25 | 0.50 | 0.75 | 1.00 |
|---|---|---|---|---|---|
| **Recall chéo phiên trung bình** | **100 %** | **83 %** | **65 %** | **35 %** | **3 %** |

> *"Cross-session containment soundness holds only for dependencies re-read through the tracked read
> path; it does not hold for dependencies carried via untracked channels."*
>
> *"This is a property of **instrumentation coverage**, not a fundamental flaw: **the untracked
> surface shrinks as more carry channels are instrumented as tracked reads.** That extension is
> future work; here we report the boundary as it stands."*

**Bài đồng hành v0.3 — đo lại cách sửa.** §5 **đóng** ranh giới mang bằng instrumentation: với
kênh mang **TẮT**, recall cạnh phiên = 33.3 % (3/9); với **bàn giao có instrumentation BẬT**,
recall = **100 % (9/9)**, precision 60 % → 75 %.

> *"the carry-soundness gap (a missing edge across a reset) **is closed by the instrumented channel**;
> the paraphrase floor … is a separate limit that the carry channel does not touch and does not claim to."*

**Phán quyết đe dọa: KHÔNG BÁC BỎ — và CỦNG CỐ một cách có chất lượng.**

| Điều audit sợ | TTP thực sự nói | Phán quyết |
|---|---|---|
| *"TTP chứng minh chứng nhận vắng mặt là bất khả thi"* | Recall trong phiên **100 %**; recall chéo phiên là *hàm đo được* của độ phủ instrumentation, giảm 100 % → 3 % khi tỉ lệ mang-không-đọc-lại tăng 0 → 1 | **BÁC BỎ.** Không tuyên bố bất khả thi. |
| *"TTP cho thấy chứng nhận vắng mặt không sound qua các phiên"* | Soundness *"holds only for dependencies re-read through the tracked read path"* — thuộc tính **độ phủ instrumentation**, không phải bất khả thi thuật toán | **BÁC BỎ như tuyên bố bất khả thi; XÁC NHẬN như caveat.** |
| *"TTP đã cung cấp chứng nhận vắng mặt cho tác tử"* | Nó cung cấp một **reference implementation và phép đo**, không phải một framework chứng nhận. Không đối tượng chứng nhận, không ngữ nghĩa ba giá trị, **không chứng minh soundness** (bài lý thuyết nói nó *"does not prove or measure"*), không chỉ mục | **BÁC BỎ.** |
| *"TTP sẽ làm sập framing bảo mật"* | §5.2 của chính TTP liệt kê **bốn đòn bẩy** SARC cần — bounded-depth taint, lazy evaluation, provenance summaries, frontier checkpointing — và **để ngỏ không xây** | **BÁC BỎ. TTP là một đặc tả công việc cho SARC/APEX.** |

**Các điểm chồng lấn thật sự với SARC/APEX.**

1. **Cùng họ mô hình đồ thị** — DAG nguồn gốc chỉ-chèn các lần ghi với cạnh phụ thuộc.
2. **Cùng đối tượng đích** — khả đạt tiến từ một lần ghi nhiễm (\(B(p)\)).
3. **Cùng căng thẳng soundness-vs-độ chính xác** — \(B(p)\) của TTP là một **siêu xấp xỉ** (cận
   trên) với recall 100 % / precision 38.7 % trong phiên; mục tiêu của SARC là câu trả lời âm có
   chứng nhận (chứng nhận **vắng mặt**), là hướng **bù trừ** nhưng dùng chung cơ chế nội xấp xỉ.
4. **Cùng bức tường chi phí** — tích lũy cạnh \(O(n^2)\) ở phía ghi và duyệt tuyến tính mỗi đỉnh
   của TTP đúng là những chi phí mà một chỉ mục sẽ **khấu hao**.

**Các điểm có thể BÁC BỎ tính mới của SARC:** **không có.** Cụ thể, TTP thiếu mọi thành phần SARC
tuyên bố: **không chỉ mục** (duyệt DAG theo yêu cầu; \(B(p)\) bằng BFS tiến tại thời điểm cô lập);
**không chứng nhận**; **không ngữ nghĩa ba giá trị** (nhị phân); **không chứng minh soundness hình
thức**; **không ràng buộc nhãn/đường đi** (cạnh là cạnh nguồn gốc không nhãn); **không chỉ mục âm
đúng đắn**. Đáng chú ý: đòn bẩy "provenance summaries" của chính TTP được gọi tên là
**tập tổ tiên Bloom** — tức TTP tự gọi tên một cấu trúc **xác suất**, vốn theo cấu trúc **có dương
tính giả**, không phải âm đúng đắn.

**Caveat mà bài SARC BẮT BUỘC xử lý.** Caveat P1 của TTP — *"a write that hides a true dependency
(omits it from deps) can escape B(p)"* — áp dụng **nguyên văn** cho định lý soundness của SARC.
**Một chỉ mục âm đúng đắn trên một quan hệ phụ thuộc quan sát *một phần* là không sound.** Chứng
nhận vắng mặt của SARC là chứng nhận vắng mặt **trong đồ thị quan sát**, không phải trong hành vi
thật của tác tử. TTP cũng nêu tên đòn tấn công (dependency-hining) phá vỡ điều đó, cùng hình thức
containment-DoS (92 % over-containment) mà một chỉ mục âm đúng đắn cũng có thể mắc kẹt ở phía dương.

**Điều TTP cho SARC miễn phí — một nâng cấp ba chiều.**

1. **Một phát biểu chính xác, có thể trích dẫn về chế độ hỏng**: SARC có thể nói, kèm một con số
   đo được: *"chứng nhận vắng mặt qua ranh giới phiên suy giảm còn 3 % recall khi phụ thuộc được
   mang sang mà không đọc lại"* — và trích dẫn một nguồn mở CC-BY-4.0. Đây là động lực **mạnh hơn
   nhiều** so với một tuyên bố khẳng định "cross-session soundness là khó".
2. **Một tuyên bố phạm vi bắt buộc**: SARC phải nêu giả định instrumentation của mình chính xác,
   bằng từ vựng của TTP: soundness giữ *"for dependencies flowing through the tracked read path"*.
3. **Một danh sách công việc định hướng trước, đã được kiểm chứng**: TTP §5.2 + §8 cho SARC một bộ
   đòn bẩy mở đã **tiền kiểm chứng** cùng hai bài toán đối kháng mở. SARC có thể định vị mình là
   *"cái chỉ mục làm cho các đòn bẩy §5.2 của TTP trở nên khả thi"*.

---

# 7. Bản ghi thư mục đã sửa và mười lỗi E1–E10

## 7.1. Bản ghi thư mục đã xác minh

| Bài | Bản ghi đã xác minh |
|---|---|
| **Chen & Singh** | Yangjun Chen; Gagandeep Singh. *Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries.* ACM Transactions on Database Systems (TODS), 46(2), 1–50, 2021. DOI `10.1145/3451159`. ISSN 0362-5915 / 1557-4644. |
| **Zhang et al. (RLC)** | Chao Zhang; Angela Bonifati; Hugo Kapp; Vlad Ioan Haprian; Jean-Pierre Lozi. *A Reachability Index for Recursive Label-Concatenated Graph Queries.* 2023 IEEE 39th International Conference on Data Engineering (ICDE), pp. 67–81, 2023. DOI `10.1109/icde55515.2023.00013`. arXiv `2203.08606` (v5). |
| **IFCA** | Yue Pang; Lei Zou; Yu Liu. *IFCA: Index-Free Community-Aware Reachability Processing Over Large Dynamic Graphs.* 2023 IEEE 39th International Conference on Data Engineering (ICDE), pp. 2220–2234, 2023. DOI `10.1109/icde55515.2023.00172`. |
| **TTP (Byrd)** | Andre Byrd. *Transitive Taint Propagation for Shared Agent State: A Trust Primitive for the Verified Field.* Zenodo preprint, 2026-06-21. DOI `10.5281/zenodo.20786402`; SSRN `10.2139/ssrn.6973658`. |
| **TTP (Byrd) — thực nghiệm** | Andre Byrd. *Transitive Taint Propagation for Shared Agent State: An Empirical Evaluation — Measured Accuracy, the Soundness Boundary, and Performance of a Reference Implementation.* Zenodo preprint, 2026-06-22. DOI `10.5281/zenodo.20793383`; SSRN `10.2139/ssrn.6976282`. |
| **TTP (Byrd) — đồng hành** | Andre Byrd. *Transitive Tanh Propagation for Shared Agent State: Measured Generalization Across Models and Topologies — An Empirical Companion (v0.3).* Zenodo preprint, 2026-06-25. DOI `10.5281/zenodo.20838847`. |

## 7.2. Bảng mười lỗi thư mục E1–E10

| # | File bị ảnh hưởng | Lỗi | Giá trị đúng | Mức độ |
|---|---|---|---|---|
| **E1** | `05_NOVELTY_AUDIT/NOVELTY_THREATS.md` (THREAT-10); `NOVELTY_VERIFICATION_REPORT.md` §5; `10_INDEPENDENT_REVIEW/NOVELTY_REVIEW.md` §5.3; `FINAL_EXECUTIVE_SUMMARY.md`; `AUDIT_PROGRESS.json`; `07_RESEARCH_GAPS/*`; `_tools/audit/build_gap_database.py` | **"TTP, VLDB 2025"**, *"bởi Zou et al."*, mô tả là *"tracker taint cấp đỉnh, xuyên phiên cho tác tử"* | **Andre Byrd (tác giả duy nhất), chuỗi preprint Zenodo, 2026**, tiêu đề *"Transitive Taint Propagation for Shared Agent State: A Trust Primitive for the Verified Field"* + 2 tài liệu đồng hành. **Không VLDB. Không Zou. Không 2025.** | **CAO** — sai đầu báo, sai năm, sai tác giả, sai tiêu đề. Reviewer hoặc người tìm mua tài liệu tìm "TTP VLDB 2025 Zou" sẽ **không thấy gì** và có thể kết luận audit bịa trích dẫn. |
| **E2** | `05_NOVELTY_AUDIT/NOVELTY_THREATS.md` (THREAT-7); `NOVELTY_VERIFICATION_REPORT.md` §5; `NOVELTY_REVIEW.md` §5.2; `GAP_EVIDENCE_MATRIX.csv`; `RESEARCH_GAP_DATABASE.csv`; `build_gap_database.py`; `FINAL_EXECUTIVE_SUMMARY.md` | Tiêu đề ghi là ***"A Reachability Index for Recursive Label-Concatenated **Graphs**"*** | Tiêu đề thật: ***"A Reachability Index for Recursive Label-Concatenated **Graph Queries**"*** | **TRUNG BÌNH** — sai tiêu đề trong danh mục tham khảo là lỗi trích dẫn nghiêm trọng. |
| **E3** | `04_DEEP_ANALYSIS/papers/ifca-icde-2023.md` vs `05_NOVELTY_AUDIT/` + `07_RESEARCH_GAPS/` | **Hai bài ICDE 2023 khác nhau bị gộp nhầm.** File deep-analysis mô tả **IFCA** (`10.1109/icde55515.2023.00172`, Pang–Zou–Liu, pp. 2220–2234); các file đe dọa thảo luận chỉ mục **nối nhãn đệ quy** (`10.1109/icde55515.2023.00013`, Zhang–Bonifati–Kapp–Haprian–Lozi, pp. 67–81) | **Hai hàng riêng biệt.** IFCA là **một công trình khác, của tác giả khác**. Nó **không có ràng buộc nhãn nào cả**. | **CAO** — hàng "ICDE 2023" trong bảng so sánh của reviewer sẽ gộp nhầm một bài khả đạt động không chỉ mục với một chỉ mục nối nhãn tĩnh. |
| **E4** | `04_DEEP_ANALYSIS/papers/ifca-icde-2023.md` | Tiêu đề IFCA ghi là *"Index-Free Community-Aware Reachability Processing"* (thiếu *"Over Large Dynamic Graphs"*); thân bài nói *"competitor: index-free, O(1) cho dynamic reachability"* | Tiêu đề chính xác: *"IFCA: Index-Free Community-Aware Reachability Processing Over Large **Dynamic Graphs**."* Tuyên bố **"O(1)"** là **CHƯA XÁC MINH** — abstract của IFCA mô tả *"community contraction"* và *"cost-based strategy selection"*, **không** có cận \(O(1)\). | **TRUNG BÌNH** — một tuyên bố phức tạp không có căn cứ về một đối thủ. |
| **E5** | `11_RESEARCH_FOUNDATION_AUDIT/README.md`; `FINAL_EXECUTIVE_SUMMARY.md` | *"TTP, **VLDB 2025**"* được xếp cùng hàng với hai bài IEEE/ACM trong "ba bài quyết định" | TTP là **preprint Zenodo, không phải bài hội nghị bình duyệt**. Nó không bao giờ nên được xếp ngang hàng với TODS/ICDE như một mối đe dọa. | **CAO** — nó làm phồng lên vẻ nghiêm túc của bộ đe dọa và sai lệch kế hoạch thu thập (bài VLDB phải mua qua quyền truy cập hội nghị; preprint Zenodo thì miễn phí). |
| **E6** | `NOVELTY_THREATS.md` THREAT-10; `RESEARCH_GAP_DATABASE.csv` GAP-04 | Nhận định rằng sụt *"cross-session soundness degrades from 100 % to 3 % recall"* của TTP có thể nghĩa là *"chứng nhận vắng mặt là bất khả thi"* | Framing của chính bài báo: sự suy giảm là thuộc tính **độ phủ instrumentation**, và *"the untracked surface shrinks as more carry channels are instrumented as tracked reads."* Bản đồng hành v0.3 **đo** cách sửa khôi phục recall về 100 %. | **CAO** — audit ghi lại cách đọc bi quan và **bỏ sót** chính cách sửa của bài báo cùng phép đo đồng hành. |
| **E7** | `NOVELTY_THREATS.md` THREAT-6; `NOVELTY_REVIEW.md` §5.1; `FINAL_EXECUTIVE_SUMMARY.md` | TODS 2021 mô tả là *"50 trang"* — dùng để định giá thời gian đọc và gắn nhãn *"unknown lớn nhất của audit"* | Số trang 1–50 xác nhận, nhưng số trang ≠ độ sâu kỹ thuật. Phương pháp nay đã được mô tả độc lập (Zhang et al. §II) và bởi bài OA của chính nhóm SNU, bài nào nêu **LCR động là bài toán mở vào năm 2021**. | **THẤP–TRUNG BÌNH** — rủi ro nay đã được giới hạn; nên sửa lại ước lượng. |
| **E8** | `05_NOVELTY_AUDIT/` | IFCA được liệt kê trong `RESEARCH_GAP_DATABASE.csv` GAP-03 như một prior-art escape ("IFCA (index-free)") cùng DAGGER và DBL, nhưng IFCA **chưa bao giờ** được đọc hay trích dẫn trong các ma trận tính mới | IFCA **động** nhưng là **khả đạt thuần** (không nhãn) và **không chỉ mục** (không có chỉ mục nào) | **THẤP** — cách dùng là chấp nhận được, nhưng file `ifca-icde-2023.md` **không có abstract** và chỉ có một dòng chú giải, nên việc dựa vào nó là dựa vào một bài chưa đọc. |
| **E9** | `NOVELTY_VERIFICATION_REPORT.md` §5 (hàng THREAT-6) | DOI `10.1145/3451159` — đúng ✅ | — | **Không có lỗi** — ghi DOI TODS là *đúng* |
| **E10** | `07_RESEARCH_GAPS/GAP_EVIDENCE_MATRIX.csv` | *"TTP (Zenodo 10.5281/zenodo.20793383)"* — DOI **đúng** ✅ nhưng không có tiêu đề/tác giả/ngày | Nay là: *Transitive Taint Propagation for Shared Agent State: An Empirical Evaluation*, Andre Byrd, 2026-06-22 | **THẤP** — DOI đúng; siêu dữ liệu xung quanh bị thiếu. |

## 7.3. Ba dòng bằng chứng cho thấy "IFCA" và "Zou et al." là ba thứ khác nhau

1. **Lei Zou** là đồng tác giả của **IFCA** (`10.1109/icde55515.2023.00172`, ICDE 2023, pp. 2220–2234)
   cùng Yue Pang và Yu Liu.
2. **L. Zou** là tác giả đầu tiên của một bài LCR **khác**: *"Efficient processing of
   label-constraint reachability queries in large graphs"*, **Information Systems 40:47–66 (2014)** —
   một chỉ mục LCR **tĩnh** (thay thế SCC-bipartite), **không phải** tracker taint tác tử.
3. **TTP** **không có Zou** nào trong số tác giả — nó do **Andre Byrd** viết một mình.

---

# 8. Những gì vẫn CHƯA XÁC MINH

Đây là danh sách trung thực — những gì đề tài **không được** dựa vào.

| # | Mục | Trạng thái | Lý do | Hành động |
|---|---|---|---|---|
| **U-1** | **Toàn văn TODS 2021** | **CHƯA XÁC MINH** | Bị paywall; Unpaywall/OpenAlex/S2 đều báo closed; không có bản OA hợp pháp; tuyến S-Space của SNU bị chặn bởi cổng JS và **không** bị lách | Mua qua quyền truy cập ACM của thư viện, **hoặc** xin luận văn SNU của Najafi qua kênh bình thường. **Cho tới lúc đó, phải trích dẫn TODS 2021 là tĩnh + đầy đủ + ràng buộc theo tập nhãn, và ghi rõ phân tích ở mức abstract.** |
| **U-2** | **Toàn văn IFCA** | **CHƯA XÁC MINH** (chỉ có siêu dữ liệu + abstract) | Unpaywall closed; OpenAlex không có `pdf_url`; IEEE Xplore và S2 chặn truy cập tự động; bản PDF duy nhất tìm thấy không truy cập được | Đủ để đặt đúng trong bảng so sánh. **Nên viết lại** `ifca-icde-2023.md` với thân phận đã xác minh và ghi chú "không nhãn" |
| **U-3** | **Trạng thái đọc của 893 bài T3** | **CHƯA XÁC MINH** — chỉ có siêu dữ liệu | Đây là điểm yếu cấu trúc của audit | Không tuyên bố dựa trên chúng. **Chạy lại tìm kiếm ở Tuần 40 trước khi nộp bài.** |
| **U-4** | **Sự tồn tại của một chỉ mục âm-đúng-đắn một phần trong vùng dưới bậc hai** | **CHƯA XÁC MINH** | Đây **là** câu hỏi nghiên cứu (RQ5 / H1 / A3), không phải kết quả | Đo (K4, hạn 2027-03-19) |
| **U-5** | **Tính hợp thức của lập luận soundness** | **CHƯA XÁC MINH** | Chưa có lời chứng minh nào | Cố gắng chứng minh (K3) |
| **U-6** | **TaintBench có cạnh nhân quả có nhãn không** | **CHƯA XÁC MINH** (đánh dấu `LIKELY`, mọi thuộc tính đều ở mức THẤP, chỉ từ mô tả đã công bố) | Chưa kiểm chứng | Xác minh (K5, hạn 2027-03-05). Nếu có, GAP-05 thu hẹp thành "không có benchmark **tiêu chuẩn hóa**" |
| **U-7** | **Tính đúng đắn của bước gán nhãn** (giả định A6) | **CHƯA XÁC MINH** | Là giả định về instrumentation, không phải thuật toán | Kiểm chứng như một phần của phương pháp; **không được coi là đã cho** |
| **U-8** | **Độ trung thành mô hình** (giả định A7) | **CHƯA XÁC MINH** | Là thuộc tính **thực nghiệm** | Đo trên dữ liệu có instrumentation |
| **U-9** | **Mức độ bao phủ của các tạp chí Q1/Q2** | **CHƯA XÁC MINH** — Scopus và Web of Science không truy cập được từ môi trường này | Giới hạn còn lại được tuyên bố | Được tuyên bố như một giới hạn còn lại **công khai** trong bài báo |
| **U-10** | **Trạng thái rút lui / đính chính** của từng bài trong kho | **CHƯA XÁC MINH** — chưa kiểm chứng cá nhân cho từng bản ghi | — | Kiểm tra trước khi nộp |

---

# 9. Rủi ro tàn dư — điều gì vẫn có thể bác bỏ đề tài

## 9.1. Sổ rủi ro sau khi đã đọc ba bài quyết định

| Rủi ro | Khả năng | Tác động | Giảm thiểu |
|---|---|---|---|
| ~~TODS 2021 đã đóng khoảng trống lý thuyết~~ | ~~30 %~~ → **~8 %** | Chết D-A/D-C về lý thuyết | K1 (Tuần 4) → D-B/D-D. **Đã giảm mạnh nhờ hai mô tả độc lập.** |
| ~~ICDE 2023 đã đóng khoảng trống nhãn có cấu trúc~~ | ~~25 %~~ → **~2 %** | Chết chân "nhãn" | **ĐÃ ĐÓNG — RLC là chỉ mục ĐẦY ĐỦ, không phải một phần. GAP-01 KHÔNG thu hẹp.** |
| ~~TTP đã cung cấp chứng nhận vắng mặt cho tác tử~~ | ~~35 %~~ → **~3 %** | Chết framing bảo mật D-A | **ĐÃ ĐÓNG — TTP củng cố, không phủ nhận.** |
| **Tích lũy nhãn phá hủy sound-partiality (H3)** | **40 %** | Chết kết quả kiến tạo | K4 → D-C (kết quả âm) |
| **Reviewer tìm thêm một đối chiếu chưa đọc** | **20 %** | Cần baseline mới; có thể mất tính mới | Kho là 900 bài, đã sàng lọc bằng máy; chạy lại tìm kiếm ở Tuần 40 trước khi nộp |
| **Giao thức audit tự nó bỏ sót một cụm liên quan** | **15 %** | Như trên | Tìm bánh xe hai chiều đã tìm ra 7 bài bị bỏ sót; chạy lại ở Tuần 32–36 |
| **Một người review đồ thị nói: "đây chỉ là BFL + nhãn"** | **25 %** | Yêu cầu định khung lại đóng góp | Phải chứng minh **tích lũy nhãn** phá vỡ lập luận BFL — đây **chính là** nội dung của D-C. Đây là rủi ro **thật** và cần được xử lý bằng lập luận, không bằng văn phong. |
| **Một người review bảo mật nói: "chỉ là một chỉ mục đồ thị"** | **30 %** | Yêu cầu framing khác | Tách bài (VĐ-4), hoặc dẫn nhập bằng TTP |

> **Ghi chú.** Các xác suất 30 % / 25 % / 35 % của bản ghi rủi ro gốc **hiện đã bị đánh giá quá mức**
> sau khi đọc ba bài quyết định. Con số 40 % cho H3 (tích lũy nhãn) **không thay đổi** — và đó là
> rủi ro **thật** còn lại.

## 9.2. Năm điều vẫn có thể bác bỏ đề tài — thẳng thắn

1. **Một chỉ mục âm-đúng-đắn một phần trong vùng dưới bậc hai với ràng buộc nhãn có thể **không
   tồn tại**.** Đây là rủi ro lớn nhất, và nó **đã được biết** — đó là H3/RQ5/K4. Đề tài đã
   chuẩn bị cho nó bằng nhánh D-C và bằng cách coi một kết quả âm là **một đóng góp xuất bản
   được**.
2. **Một reviewer đọc được một bài chưa đọc** mà chúng tôi chưa thấy, và bài đó đã giải quyết
   tổ hợp. Rủi ro cấu trúc của mọi rà soát tự động. Giảm thiểu: chạy lại tìm kiếm trước khi
   nộp, và trích dẫn **rõ ràng** phạm vi khảo sát.
3. **Lập luận soundness hóa ra không thể làm nghiêm ngặt** trong ngữ nghĩa ba giá trị mà không
   hy sinh tính một phần. K3.
4. **Căng thẳng B-2** (bất biến của tóm tắt ↔ soundness) không giải quyết được với một chi phí
   chấp nhận được. VĐ-3.
5. **Chỉ số CAR thấp trên dữ liệu thực tế**, khiến đóng góp thực nghiệm trông như thất bại dù
   thuật toán tốt. Đó là lý do **tổng chi phí dưới tải cố định** phải là chỉ số chính.

---

# 10. Điều gì KHÔNG được tuyên bố

Đây là danh sách **cấm**. Mỗi mục đã bị audit **bác bỏ** bằng bằng chứng cụ thể. Viết bất kỳ mục
nào vào bài báo là một lỗi nghiêm trọng, không phải lỗi văn phong.

## 10.1. Tuyên bố về tính mới — **CẤM TUYỆT ĐỐI**

| ❌ Không được nói | Vì sao |
|---|---|
| *"Chỉ mục khả đạt có ràng buộc nhãn động đầu tiên"* | DLCR (2022), SEA 2025, DAGGER (2013), DBL (2021) đã có |
| *"Chứng nhận vắng mặt đầu tiên cho khả đạt"* | Họ BFL đã có chỉ mục âm-đúng-đắn một phần cho đồ thị tĩnh thuần |
| *"Chỉ mục khả đạt một phần đầu tiên"* | GRAIL, Landmark, P2H+ — từ 2010 |
| *"Cách tiếp cận đầu tiên kết hợp soundness và dynamism"* | BFL + DBL đã phủ cả hai chiều (khác họ) |
| *"Chưa có công trình nào tồn tại"* | Tìm kiếm theo tên đơn độc **chứng minh không đáng tin** — 7 bài liên quan bị bỏ sót (DAGGER, IFCA, Chen & Singh, DLQ, Dyck-CFL, Bulteau et al., M2HL), tất cả chỉ lộ ra qua tìm kiếm có hệ thống |
| *"Nguyên lý thiết kế chỉ mục âm-đúng-đắn là mới"* | CSUR §5.1 đã xác lập nguyên lý này, và cả lý giải cơ sở của nó |
| *"Động lực (phần lớn truy vấn trả False) là mới"* | CSUR §5.1 đã nói rõ, nguyên văn |
| *"Ngữ nghĩa ba giá trị là mới"* | Có tiền thân (FMR / ngữ nghĩa bounded-visit); và CSUR đã phân biệt hai chế độ lỗi. Hãy trình bày là **góp phần gia tăng**, không phải khám phá |
| *"Chỉ số CAR là khái niệm mới"* | Nó là một **sự tổng quát hóa** của tỉ lệ khả đạt và tỉ lệ tránh duyệt đã có. **Bài báo phải nói điều này.** |
| *"Cơ chế nội xấp xỉ là phát minh của chúng tôi"* | Nó là nguyên lý đã biết (abstract interpretation, data-flow bảo thủ). Nên trình bày nó là **lý do** việc xây dựng khả thi, và trích dẫn đúng dòng dõi |

## 10.2. Tuyên bố về kết quả — **CẤM TUYỆT ĐỐI**

| ❌ Không được nói | Vì sao |
|---|---|
| *"Chúng tôi chứng minh rằng APEX là sound"* | **Chưa có lời chứng minh nào.** T1 là PROPOSED. |
| *"APEX không bao giờ chậm hơn brute force"* | **SAI (F-05).** Mọi chỉ mục có chi phí xây dựng. Thay bằng điều kiện **hòa vốn**. |
| *"Prototype của chúng tôi là sound"* | **SAI.** F-01, F-02, F-03 là ba lỗi soundness đã biết. |
| *"Chúng tôi đã chứng minh rằng một chỉ mục như vậy tồn tại"* | Chưa chứng minh. **RQ5 chưa được trả lời.** |
| *"Kết quả thực nghiệm chứng minh…"* | Chưa có thí nghiệm nào được chạy. |
| *"Tỉ lệ chứng nhận vắng mặt của chúng tôi là X%"* | Chưa có số liệu. |
| *"Chúng tôi cải thiện so với DLCR/SEA 2025…"* | Chưa đo. |

## 10.3. Tuyên bố về bảo mật — **CẤM TUYỆT ĐỐI**

| ❌ Không được nói | Vì sao |
|---|---|
| *"APEX ngăn chặn được tấn công"* | Đề tài **không phải** cơ chế thực thi. Nó **không chặn** gì. Nó **chứng nhận** rằng một luồng không tồn tại. |
| *"Chứng nhận FALSE đảm bảo không có hành vi nguy hiểm"* | Chỉ đúng **nếu** nhãn sound (A6) **và** đồ thị trung thành (A7). Đây là giả định, không phải kết quả. |
| *"APEX phát hiện được ảnh hưởng điều khiển tiềm ẩn"* | **Ngoài phạm vi.** NeuroTaint chỉ ra giới hạn bao trùm mọi cách tiếp cận dựa trên đồ thị. |
| *"APEXEC bảo vệ chống lật đổi instrumentation"* | **Ngoài phạm vi** (T-C). |
| *"APEXEC xử lý tương tác đa tác tử"* | **Ngoài phạm vi** (T-F). |
| *"APEX cho soundness qua các phiên"* | **SAI.** TTP đã đo: recall chéo phiên giảm xuống **3 %** khi phụ thuộc được mang bằng kênh không theo dõi. Soundness của SARC chỉ giữ **qua đường đọc được theo dõi**. |
| *"Lý thuyết IFC cho tác tử AI là mới"* | Fides đã có (2025). |

## 10.4. Tuyên bố về phạm vi tài liệu — **CẤM TUYỆT ĐỐI**

| ❌ Không được nói | Vì sao |
|---|---|
| *"Chúng tôi đã rà soát toàn bộ văn học"* | Scopus và Web of Science **không truy cập được**. Đây là giới hạn còn lại **đã tuyên bố**. |
| *"Không có công trình nào trong lĩnh vực…"* | Hãy nói *"trong kho 900 bài đã sàng lọc theo PRISMA 2020, không có…"* |
| *"Chúng tôi đã chứng minh đây là vấn đề chưa được giải quyết"* | Hãy trích dẫn **nguyên văn** CSUR §5.1 và nói *"được khảo sát ACM Computing Surveys 2025 §5.1 nhận diện là thách thức mở"*. **Đừng tự tuyên bố.** |
| *"Đây là nghiên cứu có tính đến mới đầu tiên"* | Dùng công thức ở §4.5 |

## 10.5. Tuyên bố về địa vị — **CẤM TUYỆT ĐỐI**

| ❌ Không được nói | Vì sao |
|---|---|
| *"TTP chứng minh chứng nhận vắng mặt là bất khả thi"* | **Sai** — và audit từng ghi nhầm như vậy (E6). TTP nói ngược lại và đo được cách sửa. |
| *"TTP là bài VLDB 2025 của Zou et al."* | **Sai** (E1). Là preprint Zenodo 2026 của Andre Byrd một mình. |
| *"ICDE 2023 (Pang et al.) đã đóng khoảng trống"* | **Sai** — IFCA là bài **khác**, không nhãn, không chỉ mục (E3). |
| *"Chen & Singh đã cung cấp chỉ mục một phần âm đúng đắn"* | **Sai** — họ cung cấp chỉ mục **đầy đủ**, tĩnh, theo tập nhãn. |
| *"Họ BFL đã giải quyết vấn đề của chúng tôi"* | Không — tĩnh, không nhãn. Nhưng **đừng nói "chúng tôi là họ đầu tiên dùng âm đúng đắn"**. |

---

# 11. Vấn đề cần tác giả quyết định

| # | Vấn đề | Vì sao cần tác giả quyết | Lựa chọn |
|---|---|---|---|
| **VĐ-1** | **Mua / xin toàn văn TODS 2021** hay chấp nhận phân tích ở mức abstract? | Đây là **khoảng trống lớn nhất còn lại** trong hồ sơ bằng chứng. Nó ảnh hưởng cách diễn đạt mọi so sánh với prior art. | (a) Mua qua ACM institutional access; (b) xin luận văn SNU của Najafi qua kênh bình thường; (c) **chấp nhận mức abstract và ghi rõ** trong bài báo. **(c) là chấp nhận được** — hai nguồn độc lập đã mô tả phương pháp. |
| **VĐ-2** | **Đóng lại các lỗi E1–E10 trong repo** trước khi viết bài báo? | Chúng nằm trong các file mà người khác đọc. Một trích dẫn sai còn tệ hơn một trích dẫn thiếu. | **Khuyến nghị: có.** Đây là việc cơ học ~2 giờ, và nó còn sửa luôn `build_gap_database.py`. |
| **VĐ-3** | **Ghi rõ phạm vi "900 bài"** trong bài báo, hay mở rộng tìm kiếm? | "Trong kho 900 bài" là một tuyên bố **có thể bảo vệ được**; "chúng tôi đã rà soát toàn bộ văn học" thì không. | **Khuyến nghị: ghi rõ** phạm vi + tuyên bố giới hạn Scopus/WoS. Mở rộng tìm kiếm nếu có thời gian, nhưng **không** tuyên bố không có giới hạn. |
| **VĐ-4** | **Chạy lại tìm kiếm trước khi nộp**? | Rủi ro cấu trúc duy nhất không thể loại bỏ. | **Khuyến nghị: có**, ở Tuần 32–40. Nếu có thêm bài, đánh giá lại bảng so sánh. |
| **VĐ-5** | **Chọn cách diễn đạt tính mới nào?** | Có bốn cách (C4 trung tâm; C4+C5; đặc trưng hóa; thuần đồ thị). Chọn sai thì bài báo bị bác vì **overclaim**, không phải vì thiếu. | **Khuyến nghị:** dùng nguyên văn công thức ở §4.5. |
| **VĐ-6** | **DOI của DAGGER** (`10.48550/arXiv.1301.0977`) **không phân giải trên Crossref** — xử lý thế nào? | Nó xuất hiện trong `DOI_VERIFICATION_RECONCILED.csv` với trạng thái `DOI_INVALID_404`, và truy vấn trực tiếp cũng 404. Đây là DOI kiểu arXiv (DataCite), không phải DOI Crossref. | **Khuyến nghị:** trong danh mục tham khảo, dùng **định danh arXiv `arXiv:1301.0977`** (đã xác minh qua `FULL_TEXT_MANIFEST.csv` với trạng thái `PREPRINT_VERIFIED`) **và** ghi chú rằng DOI không phân giải trên Crossref. **Không** bịa một DOI khác. |

---

# Nguồn tham khảo

Tất cả đường dẫn tương đối so với thư mục gốc `AI_SECURITY_RESEARCH_2027/`.

## Nguồn trọng tâm

- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` — **kiểm kê GAP-01…GAP-09**, lớp bằng chứng, §3 (cấu trúc phụ thuộc), §5 (ba ẩn số ở cấp dự án), §6 (những gì văn học **đã** trả lời)
- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/RESOLVED_PROBLEMS.md` — RP-01…RP-14, §5 (bảng được phép / không được phép tuyên bố), §6 (tám hiệu chỉnh)
- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/RESEARCH_GAP_DATABASE.csv` — bản ghi cấu trúc cho GAP-01…GAP-09
- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/GAP_EVIDENCE_MATRIX.csv` — ma trận bằng chứng, lớp bằng chứng theo từng khoảng trống
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` — §1 (phân rã C1–C5), §2 (phương pháp), §3 (tìm bốn chân), §4 (ma trận tương đương toán học), §6 (tuyên bố cũ đã kiểm chứng lại), §7 (công thức tuyên bố), §9 (sổ rủi ro)
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_THREATS.md` — THREAT-1…THREAT-13 (các THREAT-6/7/10 nay đã đóng)
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/COUNTER_EVIDENCE.md` — CE-1…CE-10, bảng tổng hợp phán đoán
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` — **nguồn thẩm quyền** cho ba bài quyết định; §1 (Chen & Singh), §2 (RLC), §3 (TTP), §4.1 (bảng phán quyết), §4.2 (10 lỗi E1–E10), §4.4 (trạng thái đọc), §4.5 (mục chưa giải quyết), Phụ lục A–C
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — §2 (bằng chứng ủng hộ), §3 (phản chứng), §5 (K1–K5), §6 (trạng thái 7 cổng), §7 (nếu mọi tiêu chí kích hoạt)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` — §12 (khung bảo mật S-1/S-2), §13 (giả định A1–A7), §29 (tiêu chí giết)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/RESEARCH_EVOLUTION.md` — lịch sử 40 năm, §2 (khoảng trống do khảo sát phát biểu), §3 (SARC phải vượt qua gì), §5 (dòng thời gian)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/PAPER_ANALYSIS_INDEX.md` — phân tầng truy cập T1/T2/T3, hàng đợi đọc toàn văn
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DOI_VERIFICATION_RECONCILED.csv` — 9 520 DOI đã đối chiếu, cột `doi_status`, `is_oa`, `oa_status`
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/FULL_TEXT_MANIFEST.csv` — ảnh chụp trạng thái truy cập toàn văn (bao gồm DAGGER `PREPRINT_VERIFIED`)
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/UNAVAILABLE_PAPERS.csv` — các bài không lấy được toàn văn
- `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/NOVELTY_REVIEW.md` — §5 (ba câu hỏi của reviewer), §5.1–§5.3
- `11_RESEARCH_FOUNDATION_AUDIT/08_RESEARCH_DIRECTIONS/RECOMMENDED_DIRECTION.md` — §2 (công thức tuyên bố), §3 (cấu trúc quyết định), §4 (tiêu chí giết)

## Toàn văn bài báo trong kho

- `_tools/papers/CSUR2026_Reachability_Survey_FULL.md` — khảo sát ACM Computing Surveys 2025/2026, §5.1 (nguồn của hai câu trích dẫn nguyên văn)
- `_tools/papers/decisive/RLC_ICDE2023_2203.08606v5.md` — Zhang et al., ICDE 2023 (đã đọc toàn văn)
- `_tools/papers/decisive/TTP_primitive_v0_1_Zenodo20786402.md` — TTP bản lý thuyết (đã đọc toàn văn)
- `_tools/papers/decisive/TTP_empirical_v0_1_Zenodo20793383.md` — TTP bản thực nghiệm (đã đọc toàn văn)
- `_tools/papers/decisive/TTP_companion_v0_3_Zenodo20838847.md` — TTP bản đồng hành (đã đọc toàn văn)
- `_tools/papers/decisive/Chakraborty_Najafi_Satti_2021_NTNU_LCR_Indexing.md` — nguồn OA thay thế hợp pháp cho nội dung TODS 2021 (đã đọc toàn văn)
- `_tools/papers/DLCR_vldb2022.md` — DLCR, PVLDB 2022 (đã đọc toàn văn; §4.1.6 phân biệt hai chế độ lỗi)
- `_tools/papers/IncrementalReachabilityIndex_SEA2025.md` — SEA 2025 (đã đọc toàn văn)
- `_tools/papers/NeuroTaint_2604.23374.md` — NeuroTaint (đã đọc toàn văn)
- `_tools/papers/PACE_2610.01349.md` — PACE (đã đọc toàn văn)
- `_tools/papers/Fides_IFC_2505.23643.md` — Fides (đã đọc toàn văn)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/grail-pvldb-2010.md` — GRAIL (đã đọc toàn văn)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/landmark-indexing-sigmod-2017.md` — Landmark (đã đọc toàn văn)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/p2h-pvldb-2020.md` — P2H+ (đã đọc toàn văn)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/dlcr-pvldb-2022.md` — DLCR (ghi chú phân tích)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/sea-2025-incremental-reachability-index.md` — SEA 2025 (ghi chú phân tích)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/m2hl-pvldb-2025.md` — M2HL (ghi chú phân tích)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/ifca-icde-2023.md` — IFCA (ghi chú phân tích; **cần viết lại** theo VĐ-2)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/dyck-cfl-pacmpl-2022.md` — Dyck-CFL (ghi chú phân tích)

## Công cụ đã dùng để xác minh

- `_tools/audit/_crossref_verify_vi_final.py` → `_tools/audit/_cache/crossref_vi_final.json` — truy vấn trực tiếp `https://api.crossref.org/works/{doi}` cho 30 DOI
- `_tools/audit/_crossref_verify_vi_round2.py` → `_tools/audit/_cache/crossref_vi_round2.json` — vòng hai, 20 DOI ứng viên
- `_tools/audit/_crossref_verify_vi_round3.py` → `_tools/audit/_cache/crossref_vi_round3.json` — vòng ba, 15 DOI ứng viên
- `_tools/audit/_reconcile_query_count.py` — đối chiếu số truy vấn 404/312 trong `SEARCH_QUERIES.csv`
- `_tools/audit/_grep_key_papers.py` — trích các bài chủ chốt từ `DOI_VERIFICATION_RECONCILED.csv`
