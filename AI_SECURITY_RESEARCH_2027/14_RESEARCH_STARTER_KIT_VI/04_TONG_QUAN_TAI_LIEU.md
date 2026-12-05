# 04 — TỔNG QUAN TÀI LIỆU

> **Tài liệu tự học (teaching document)** cho tác giả của đề tài SARC / APEX.
>
> **SARC**: *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs*
> và thuật toán **APEX**.
>
> **Đây không phải là một danh sách tham khảo.** Đây là một **câu chuyện dạy học** về cách lĩnh vực
> này hình thành, ai đã làm gì, và **SARC nằm ở chỗ nào** trong bức tranh đó. Đọc tài liệu này
> bạn sẽ hiểu *tại sao* đề tài tồn tại — thay vì chỉ biết *nó nói gì*.
>
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật ghi song ngữ ở lần xuất hiện đầu tiên.
> Tên bài báo, tên tác giả, DOI, công thức, tên biến và mã định danh giữ nguyên tiếng Anh.
>
> **Đối tượng:** biết Python cơ bản, yếu toán học, chưa có kinh nghiệm nghiên cứu.

---

## Mục lục (Table of Contents)

- [0. Hướng dẫn đọc](#0-hướng-dẫn-đọc)
- [1. Cách tìm kiếm được thực hiện](#1-cách-tìm-kiếm-được-thực-hiện)
- [2. Bốn mươi năm của lĩnh vực](#2-bốn-mươi-năm-của-lĩnh-vực)
- [3. Nhánh thứ hai: bảo mật tác tử AI](#3-nhánh-thứ-hai-bảo-mật-tác-tử-ai)
- [4. Vị trí chính xác của SARC](#4-vị-trí-chính-xác-của-sarc)
- [5. Mỗi kỹ thuật cho gì và tốn gì](#5-mỗi-kỹ-thuật-cho-gì-và-tốn-gì)
- [6. Mười lăm bài bắt buộc đọc](#6-mười-lăm-bài-bắt-buộc-đọc)
- [7. Vấn đề cần tác giả quyết định](#7-vấn-đề-cần-tác-giả-quyết-định)
- [Nguồn tham khảo](#nguồn-tham-khảo)

---

# 0. Hướng dẫn đọc

## 0.1. Ba cách đọc

| Nếu bạn là… | Đọc theo thứ tự |
|---|---|
| **Người mới hoàn toàn** | §2 (lịch sử lĩnh vực) → §4 (SARC ở đâu) → §6 (15 bài bắt buộc) → `01_TONG_QUAN_DE_TAI.md` |
| **Người biết đồ thị nhưng chưa biết chỉ mục** | §1 (tìm kiếm) → §2 → §5 (đánh đổi) → §6 |
| **Người sắp viết related-work** | §2 → §3 → §4 → §5 → §6 → `15_DANH_MUC_BAI_BAO_QUAN_TRONG.md` → `22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` |

## 0.2. Ba cảnh báo về các con số trong tài liệu này

**Cảnh báo A — số truy vấn tìm kiếm.** Sẽ thấy hai con số: **404** và **312**. Cả hai đều đúng,
nhưng nói hai việc khác nhau. Xem §1.1.

**Cảnh báo B — "900 bài" không phải "toàn bộ văn học".** Kho 900 bài là kết quả của một quy
trình PRISMA cụ thể với các giới hạn cụ thể. Xem §1.6.

**Cảnh báo C — các bài chưa đọc.** Bảng ở §6 phân biệt rõ bài nào **đã đọc toàn văn** và bài nào
**chỉ đọc abstract**. Một phân tích ở mức abstract và một phân tích toàn văn **không có cùng
giá trị bằng chứng**, và sự khác biệt này phải được nói rõ trong bài báo.

---

# 1. Cách tìm kiếm được thực hiện

## 1.1. Quy trình tìm kiếm — bốn con số

| Con số | Ý nghĩa | Nguồn |
|---|---|---|
| **404** | **Tổng số truy vấn** được lập trong `SEARCH_QUERIES.csv` (7 nhóm chủ đề + 36 Boolean + 24 dataset sweep) | `01_SEARCH_PROTOCOL/SEARCH_QUERIES.csv` |
| **312** | Số truy vấn **thực sự được chạy** (`executed = YES`); 92 truy vấn được lập nhưng **không chạy** | cột `executed` của `SEARCH_QUERIES.csv` |
| **18 071** | Số bản ghi thô từ các API có cấu trúc | `01_SEARCH_PROTOCOL/PRISMA_FLOW.md` |
| **900** | Số bài **cuối cùng được đưa vào** kho | `PRISMA_FLOW.md` |

> **Vì sao 92 truy vấn không chạy?** Cột `records_returned` cho thấy 92 truy vấn trả về **0 bản
> ghi** — chúng đã được thử và không có kết quả. Số 404 là **quy mô thiết kế truy vấn**; số 312 là
> **số lần gọi API thực sự diễn ra**. Trong bài báo, hãy viết: *"404 truy vấn được lập trên 7 nhóm
> chủ đề; 312 truy vấn được thực thi"* — hoặc đơn giản chỉ dùng **18 071 → 900**, vì đó là con số
> mà reviewer quan tâm.

## 1.2. Nguồn và nhóm truy vấn

**Tám nguồn** có cấu trúc: arXiv (5 521 bản ghi), Crossref (6 240), OpenAlex (4 260), GitHub
(1 132), Europe PMC (906), HuggingFace (12), Zenodo, zbMATH. **38 nguồn được thăm dò**; 17 dùng
được trực tiếp.

**Bảy nhóm chủ đề:**

| Nhóm | Chủ đề | Số truy vấn | Số bản ghi |
|---|---|---:|---:|
| **A** | Reachability (khả đạt) | 49 | 2 340 |
| **B** | Label-constrained graphs (đồ thị có ràng buộc nhãn) | 36 | 2 160 |
| **C** | Partial indexing (chỉ mục một phần) | 42 | 2 520 |
| **D** | Incremental algorithms (thuật toán tăng dần) | 60 | 2 516 |
| **E** | AI Security (bảo mật AI) | 69 | 3 518 |
| **F** | Provenance (nguồn gốc) | 60 | 2 616 |
| **G** | Mathematical foundations (nền tảng toán học) | 52 | 1 680 |

Cộng thêm **36 truy vấn Boolean** tổ hợp (12 biểu thức × 3 nguồn) và **24 lượt quét dataset /
artifact**.

## 1.3. Quy trình PRISMA 2020 — dòng chảy

```text
  Nhận diện (Identification)
  ├─ Truy vấn có cấu trúc ................................. 18 071 bản ghi
  ├─ Thêm tay qua tìm bánh xe ............................  (cùng kho)
  │
  ▼  Loại trùng (DOI + tiêu đề chuẩn hóa + Jaccard ≥ 0.92)   −5 794
  12 277 bản ghi
  │
  ▼  Sàng lọc tiêu đề + abstract (bộ phân loại 6 trục)        −0
  12 277 bản ghi
  │
  ▼  Đánh giá điều kiện (PICOC)                        −11 377
     │  NO_RELEVANCE_TERMS ............ 7 839
     │  SECURITY_ONLY_NO_ALGORITHM .... 2 277
     │  ALGORITHM_ONLY_NO_INDEX ....... 1 122
     │  SURVEY_OR_POSITION ............ 114
     │  OUT_OF_DOMAIN_MARKER ..........   25
  ▼
     900 bài ĐƯỢC ĐƯA VÀO  (4,98 %)
```

## 1.4. Quy tắc dừng của tìm bánh xe — BẢN ĐÃ SỬA

Tìm bánh xe (snowballing) được chạy **hai chiều** từ các bài neo: CSUR 2025, DLCR, Landmark,
GRAIL, P2H+, SEA 2025, NeuroTaint, PACE, Fides, TTP, cộng với các bài mới lộ ra (DAGGER, IFCA,
Dyck-CFL indexing).

> **Quy tắc dừng (đã hiệu chỉnh):** dừng khi có **HAI VÒNG LIÊN TIẾP** cho ra **0 bài** liên quan
> trực tiếp mới.

**Vì sao "hai vòng liên tiếp" mới đúng, và tại sao điều này quan trọng.** Quy tắc gốc chỉ yêu
cầu "một vòng không có gì mới". Điều đó **dừng quá sớm**: một vòng rỗng có thể chỉ là do đường dẫn
trích dẫn bị cắt. Hai vòng liên tiếp rỗng là bằng chứng mạnh hơn nhiều rằng đã tới điểm bão
hòa. **Tài liệu này dùng quy tắc đã sửa, và bài báo của bạn cũng nên dùng nó.**

**Điều này quan trọng vì một vòng tìm bánh xe đơn lẻ đã thay đổi kết luận của audit.** Bảy bài bị
bỏ sót — DAGGER, IFCA, Chen & Singh, DLQ, Dyck-CFL, Bulteau et al., M2HL — **không xuất hiện**
trong danh sách 47 trích dẫn ban đầu của workspace. Chúng chỉ lộ ra qua tìm kiếm có hệ thống.
Đây là lập luận mạnh nhất ủng hộ **sự tồn tại của cuộc rà soát**: nó chứng minh rằng kiểm tra tính
mới dựa trên **tên** trong workspace này là **không đáng tin**, và tuyên bố khoảng trống đã dựa
trên một bộ tham khảo **không đầy đủ**.

## 1.5. Sàng lọc — tám giai đoạn

| # | Giai đoạn | Quy tắc |
|---|---|---|
| 1 | Nhận diện | Mọi bản ghi từ mọi nguồn, giữ nguyên **dấu vết truy vấn** cho từng bản ghi |
| 2 | Loại trùng | (a) khoá DOI chuẩn hóa; (b) tiêu đề chuẩn hóa trùng tuyệt đối; (c) tiêu đề gần trùng (Jaccard token ≥ 0,92). Bản ghi chuẩn = bản ghi thấy trước |
| 3 | Sàng lọc tiêu đề | Bộ phân loại từ khóa trên **6 trục** liên quan + **27 dấu hiệu ngoài miền** |
| 4 | Sàng lọc abstract | Cùng bộ phân loại, trên tiêu đề + abstract |
| 5 | Điều kiện | Sàng lọc PICOC (đủ cả 5 thành phần) |
| 6 | Đưa vào cuối | Các bản ghi đạt điều kiện |
| 7 | Đánh giá chất lượng | Điểm liên quan 0–19 (mật độ từ khóa có trọng số) + bậc loại nguồn |
| 8 | Phân loại truy cập | `FULL_TEXT_VERIFIED` / `ACCEPTED_MANUSCRIPT` / `PREPRINT_VERIFIED` / `ABSTRACT_ONLY` / `METADATA_ONLY` / `ACCESS_BLOCKED` |

> **Bộ phân loại là từ khóa, không phải phán đoán của con người.** Nó **minh bạch và tất định**
> — thuận lợi cho tái lập — nhưng có **độ bao phủ thấp hơn** hai người sàng lọc thủ công. Mỗi bản
> ghi trong `FINAL_LITERATURE_SET.csv` mang `relevance_score` và nhóm truy vấn đã làm lộ nó, nên
> việc chọn lọc **có thể kiểm toán và chạy lại bằng tay**.

## 1.6. Giới hạn đã tuyên bố — bốn điều không thể che

Đây là những điều **phải** nói trong bài báo. Không nói thì một reviewer sẽ nói thay.

| Giới hạn | Chi tiết |
|---|---|
| **Scopus và Web of Science không được tìm** | Không có quyền truy cập từ môi trường này (Elsevier API 401; subscription của Clarivate). Các tạp chí WoS-indexed được bao phủ thay thế qua **SCImago/JCR mirrors** thông qua `WebSearch` |
| **Semantic Scholar và DBLP không được tìm trực tiếp** | 429 ở cấp IP (S2) và Anubis anti-bot (DBLP). Hai kho này về cơ bản được Crossref + OpenAlex bao phủ |
| **Các kỷ yếu không tìm trực tiếp** | ACM DL, IEEE Xplore, ScienceDirect, Wiley, T&F, Oxford, SIAM, OpenReview → HTTP 403/420. Kỷ yếu hội nghị được bao phủ qua **siêu dữ liệu Crossref/OpenAlex** (vốn lập chỉ mục kỷ yếu ACM/IEEE) |
| **Không truy cập toàn văn bài trả phí** | Ràng buộc pháp lý. Thay vào đó, siêu dữ liệu + vị trí OA đã xác minh được ghi lại |

**Hai giới hạn nữa về phương pháp:**

- **Chỉ một người sàng lọc.** Không được loại bỏ. *Giảm thiểu*: mọi bản ghi bị loại đều giữ quyết
  định, lý do và điểm liên quan — nên sàng lọc **hoàn toàn có thể kiểm toán** và chạy lại bởi một
  người sàng lọc thứ hai.
- **Chỉ tiếng Anh và tiếng Việt.** Không thể tìm kiếm phiên bản không phải hai ngôn ngữ đó từ môi
  trường này.

## 1.7. Phân tầng truy cập của kho 900 bài

| Tầng | Nghĩa | Số |
|---|---|---|
| **T1** | **Đã đọc toàn văn**; trích dẫn được kèm neo mục/định lý | **4** |
| **T2** | Có toàn văn hoặc preprint nhưng **chưa đọc**; hoặc chỉ có abstract | **3** |
| **T3** | **Chỉ có siêu dữ liệu** | **893** |

> **Lưu ý trung thực.** Không file phân tích nào trong audit khẳng định điều mà chưa đọc. T2/T3 được
> lập chỉ mục cho **việc tồn đọng**; chúng **không** được coi là bằng chứng. Sau khi đọc thêm ba
> bài quyết định (§6), con số T1 thực tế đã tăng lên, nhưng **893 bài T3 vẫn là điểm yếu cấu trúc
> của audit** — và là lý do phải **chạy lại tìm kiếm trước khi nộp bài**.

---

# 2. Bốn mươi năm của lĩnh vực

## 2.1. Câu hỏi dẫn dắt

Toàn bộ lịch sử dưới đây được lọc qua **một câu hỏi duy nhất**:

> *Đã ai từng xây một chỉ mục khả đạt **một phần** trả lời **âm có chứng nhận** (không âm tính
> giả) trên **đồ thị động** chưa?*

## 2.2. Cung A (1989–2005) — chỉ mục đầy đủ, không gian tàn khố

Bài toán bắt đầu với **vật chất hóa bao phủ chuyển tiếp đầy đủ**. Agrawal, Borgida, Hosaghar,
Jagadish & Vijayshankar (SIGMOD Record 1989) đưa ra biểu diễn "tổ tiên–hậu duệ dựa trên chuỗi";
**phân rã chuỗi (chain decomposition)** đó vẫn là trụ cột của công trình hôm nay — SEA 2025 xây
trên nền đó.

Mọi thứ ở thời kỳ này đều **chính xác**: chỉ mục trả lời mọi truy vấn, đúng, không cần duyệt. Cái
giá là không gian tỷ lệ với bao phủ chuyển tiếp, tức \(O(\lvert V\rvert^2)\) trong trường hợp xấu
nhất. **Đây là cuộc đánh đổi mà bốn mươi năm văn học sau đó cố nới lỏng.**

## 2.3. Cung B (2005–2013) — cây phủ và 2-hop: cấu trúc thay cho bao phủ

**Cây phủ với gán nhãn khoảng (interval labeling)** (Aggarwal & Vitter 1989; BARÁNY et al.;
**GRAIL**, PVLDB 2010) thay bao phủ bằng một *cây tìm kiếm* trên đồ thị: một đường đi \(s \to t\)
tồn tại **khi và chỉ khi** các đường đi của cây phủ giao nhau đúng cách. Chỉ mục lưu các khoảng,
nên không gian giảm xuống \(O(\lvert V\rvert \cdot L)\) cho \(L\) cây — nhưng câu trả lời trở thành
**xác suất**: GRAIL có thể báo **âm tính giả**, nên một câu trả lời âm **không phải bằng chứng về
sự vắng mặt**.

> **Đây là mốc quan trọng nhất của toàn bộ lịch sử.** Hãy ghi nhớ nó: *chỉ mục một phần kiểu
> GRAIL trả lời âm **không có giá trị chứng minh**.* Chính vì vậy mà bài toán của SARC là khó.

**Gán nhãn 2-hop (2-hop labeling)** (DAGGER 2013; dòng M2HL, PVLDB 2025) lưu cho mỗi đỉnh \(v\)
một tập đỉnh "trục" (hub) và số hop tới chúng. 2-hop **nhỏ gọn hơn** cây phủ nhiều và hỗ trợ
**ràng buộc đường đi một cách tự nhiên**, vì tập nhãn có thể mang trạng thái ô-tô-mát.

Cả hai họ đều "một phần" theo nghĩa có thể **xấp xỉ dưới** khả đạt — nhưng chế độ hỏng là **âm
tính giả**. **Đây là dữ kiện mà phần còn lại của cung lịch sử xoay quanh.**

## 2.4. Cung C (2013–2022) — khả đạt có ràng buộc nhãn trở thành một lĩnh vực riêng

**Landmark Indexing** (SIGMOD 2017) là chỉ mục đầu tiên nhắm thẳng vào khả đạt **có ràng buộc
nhãn**. Nó chọn một tập nhỏ đỉnh "landmark", tính tập tổ tiên có ràng buộc nhãn của chúng, và trả
lời truy vấn bằng cách **giao**. Nó là một chỉ mục **một phần không có dương tính giả** — có thể
tuyên bố có đường đi khi thực ra không, nhưng một câu trả lời âm chỉ sound khi truy vấn được giải
quyết trọn vẹn. **Đây chính xác là chế độ hỏng đối xứng với GRAIL**, và hai cái không thể kết
hợp tùy tiện.

**P2H+** (PVLDB 2020, *"Answering billion-scale label-constrained reachability queries"*) đẩy
con đường **đầy đủ** lên quy mô tỉ đồng cạnh bằng phân rã hub-and-spoke cộng một oracle khả
đạt, đạt truy vấn **mức micro-giây**. Bản demo hệ thống đi kèm là **DLQ** (CIKM 2021).

**DLCR** (PVLDB 2022) làm cho khả đạt có ràng buộc nhãn trở thành **động**. Nó kết hợp một thiết
kế oracle khả đạt với việc **chứa nhãn theo tập**. DLCR là chỉ mục **đầy đủ**: trả lời chính
xác mọi truy vấn, hỗ trợ **cả chèn và xóa**. Cái giá cao — không gian \(O(\lvert V\rvert\lvert
E\rvert)\) — chính là lý do nó không giải quyết được bài toán thực tiễn.

Nhánh **khả đạt thuần** song song cũng quan trọng, vì kỹ thuật của nó chuyển sang được: **BFL**
(chỉ mục một phần *không có âm tính giả*), **GRIPP** (một phần *không có dương tính giả*), và
**DBL** (khả đạt động qua phân rã khối, chỉ-chèn).

## 2.5. Cung D (2022–2025) — bước ngoặt "một phần không âm tính giả"

Đây là nơi **trọng tâm của lĩnh vực dịch chuyển**, và nó là **một quan sát quan trọng nhất** của
toàn bộ audit.

Khảo sát CSUR mô tả sự dịch chuyển đó một cách chính xác (nguyên văn):

> *"Early plain reachability indexes were complete, such as tree cover and 2-hop labeling. These were followed by partial indexes without false positives, such as GRIPP, and more recently by partial indexes without false negatives, such as BFL. Although both types of partial indexes may require graph traversal, the design of partial indexes without false negatives is generally preferable to those without false positives. This is because the reachability ratio in real-world graphs … is typically very low. As a result, most queries are likely to return False. Thus, partial indexes without false negatives can return the correct result without traversal in most cases."*
>
> *(Dịch nghĩa: Các chỉ mục khả đạt thuần ban đầu là đầy đủ, ví dụ cây phủ và gán nhãn 2-hop. Sau đó có các chỉ mục một phần không có dương tính giả, như GRIPP, và gần đây hơn là các chỉ mục một phần không có âm tính giả, như BFL. Tuy cả hai loại chỉ mục một phần đều có thể đòi hỏi duyệt đồ thị, thiết kế chỉ mục một phần không có âm tính giả nói chung được ưu tiên hơn so với những cái không có dương tính giả. Lý do là tỉ lệ khả đạt trong các đồ thị thực tế … thường rất thấp. Hệ quả là phần lớn truy vấn nhiều khả năng trả về False. Vì thế, chỉ mục một phần không có âm tính giả có thể trả về kết quả đúng mà không cần duyệt trong phần lớn các trường hợp.)*

**Lý do là cấu trúc, không phải thẩm mỹ: phần lớn truy vấn khả đạt trả False**, nên trường hợp
phổ biến là trường hợp **âm**. Một chỉ mục có thể chứng nhận một câu trả lời âm mà không cần duyệt
**đáng giá hơn nhiều** so với một chỉ mục chỉ tránh được cảnh báo giả.

> **Đây là cùng trực giác với SARC/APEX — nhưng ngành đã nói rõ nó bốn năm trước, trong một
> khảo sát hàng đầu.** Bài báo của bạn **phải** trích dẫn điều này. Tuyên bố động lực là mới sẽ
> bị bác.

## 2.6. Cung E (2022–2025) — động xuất hiện, nhưng chưa đầy đủ

Ba nỗ lực tấn công tính động:

**1. DAGGER (2013)** — khả đạt **đầy đủ động** với nhãn kiểu 2-hop. Xuất bản bởi **chính nhóm
tác giả của GRAIL**. Có **mã nguồn công khai**. **Phải là baseline.**

**2. DBL (2021)** — khả đạt động qua phân rã khối; **chỉ-chèn**.

**3. SEA 2025, *Incremental Reachability Index*** — trên DAG **chỉ-chèn**, kết hợp chỉ mục tĩnh
của Jagadish với **phân rã chuỗi trực tuyến** của Felsner. Dữ liệu của một đỉnh là **bất biến**,
nên *"queries are answered properly even if new nodes are inserted while the query is processed"*.
Thời gian truy vấn là **hằng**. **Định lý 3 (Dilworth)** đặt cận số chuỗi bằng **bề rộng đồ thị**
\(w(G)\).

> **SEA 2025 là công trình trước gần nhất trong bối cảnh đồ thị thuần động.** Nó là chỉ-chèn,
> chính xác, và \(O(1)\) mỗi truy vấn. Cái nó **không** có là **nhãn cạnh**. **Đây là dữ kiện
> quan trọng nhất cho đánh giá tính mới.**

## 2.7. Ba bài quyết định — trạng thái sau khi đọc

Ban đầu, ba bài này chưa đọc có thể bác bỏ đề tài. **Cả ba đã được đọc.** Phán quyết đầy đủ ở
`03_KHOANG_TRONG_VA_TINH_MOI.md` §6; tóm tắt:

| Bài | Thân phận đã xác minh | Trạng thái đọc | Phán quyết |
|---|---|---|---|
| **Chen & Singh** | *Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries.* ACM TODS 46(2):1–50, 2021. DOI `10.1145/3451159` | **ABSTRACT_ONLY** | **KHÔNG BÁC BỎ** — tĩnh, **đầy đủ**, ràng buộc theo **tập** nhãn |
| **Zhang et al. (RLC)** | *A Reachability Index for Recursive Label-Concatenated Graph Queries.* ICDE 2023, pp. 67–81. DOI `10.1109/icde55515.2023.00013` | **ĐÃ ĐỌC TOÀN VĂN** | **KHÔNG BÁC BỎ** — tĩnh, **đầy đủ**, ràng buộc theo **nối** nhãn |
| **TTP (Byrd)** | *Transitive Taint Propagation for Shared Agent State.* Zenodo preprint 2026, Andre Byrd (tác giả duy nhất) | **ĐÃ ĐỌC TOÀN VĂN** (3 tài liệu) | **KHÔNG BÁC BỎ — và CỦNG CỐ** |

## 2.8. Khoảng trống, do chính khảo sát của ngành phát biểu

Khảo sát CSUR §5.1 nói khoảng trống bằng **hai câu liên tiếp**, và cả hai đáng trích nguyên văn:

> *"The main challenge for plain reachability indexes is that partial indexes without false negatives are mainly designed for static graphs, and a recent work, i.e., DBL [62], can only support insertion-only graphs. **Designing partial indexes without false negatives for dynamic graphs remains an open challenge.**"*
>
> *"For path-constrained reachability queries, designing partial indexes without false negatives for dynamic graphs remains an open challenge."*
>
> *(Dịch nghĩa: Thách thức chính đối với các chỉ mục khả đạt thuần là các chỉ mục một phần không có âm tính giả chủ yếu được thiết kế cho đồ thị tĩnh, và một công trình gần đây, tức DBL [62], chỉ hỗ trợ đồ thị chỉ-chèn. **Thiết kế chỉ mục một phần không có âm tính giả cho đồ thị động vẫn là một thách thức mở.** / **Đối với các truy vấn khả đạt có ràng buộc đường đi, thiết kế chỉ mục một phần không có âm tính giả cho đồ thị động vẫn là một thách thức mở.**)*

Câu thứ hai **chính là** khoảng trống của SARC/APEX, do một bài **ACM Computing Surveys** năm
2025 nói ra, và được xác nhận trước đó, **độc lập**, bởi ICDE 2022:

> *"the existing techniques for LCR queries only construct partial index for better scalability, and their worst query time is not guaranteed and could be the same as an online BFS"*
> — Yang, Xiao, Gao & Zhou, ICDE 2022 (`10.1109/icde65706.2022.00225`)

> **Đánh giá.** Khoảng trống **có thật**, được ba nguồn xác nhận độc lập (CSUR §5.1; abstract
> ICDE 2022; chính bài đọc §4.1.6 của DLCR), và **không phải** sản phẩm của việc tìm kiếm kém.
> Tuyên bố tính mới của SARC/APEX vì thế **lập luận được về cơ sở** — với điều kiện nó được
> phát biểu là *"chỉ mục một phần, động, có ràng buộc nhãn, có âm đúng đắn"* chứ không phải *"chỉ
> mục khả đạt động đầu tiên"* hay *"chứng nhận vắng mặt đầu tiên"*.

## 2.9. Nhánh song song: bảo mật tác tử AI (2019 → 2026)

Xem §3.

## 2.10. Dòng thời gian

```text
1989  Agrawal et al. (SIGMOD Rec.)   chuỗi tổ tiên–hậu duệ          [ĐẦY ĐỦ]
1989  Aggarwal & Vitter               cây phủ, gán nhãn khoảng          [ĐẦY ĐỦ]
1999  Bender et al.                   gán nhãn theo mức / BFS          [ĐẦY ĐỦ]
2005  Bernstein, Goodman, Porat       backward search labels
2010  GRAIL (PVLDB)                   cây phủ, xác suất                [ÂM TÍNH GIẢ]
2013  DAGGER                          2-hop, động đầy đủ, mã nguồn mở
2013  Akiba et al. (SIGMOD)           pruned landmark labeling (khoảng cách)
2017  Landmark Indexing (SIGMOD)      có ràng buộc nhãn, một phần       [DƯƠNG TÍNH GIẢ]
2020  P2H+ (PVLDB)                    LCR ở thang tỉ đồng cạnh        [ĐẦY ĐỦ]
2021  DBL                             khả đạt động, chỉ-chèn
2021  DLQ (CIKM demo)                 demo hệ thống của P2H+
2021  Chen & Singh (TODS, 50 trang)  ★ tĩnh, đầy đủ, theo tập nhãn
2022  DLCR (PVLDB)                    LCR + động                       [ĐẦY ĐỦ]
2022  Dyck-CFL (PACMPL)               khả đạt nhạy cảm ngữ cảnh
2023  IFCA (ICDE)                     không chỉ mục, động, khả đạt thuần
2023  ICDE nối nhãn đệ quy (RLC)      ★ tĩnh, đầy đủ, theo nối nhãn
2025  CSUR survey                     ★ nêu khoảng trống một cách rõ ràng
2025  SEA 2025                        chỉ-chèn, chính xác, O(1)       [THUẦN]
2025  M2HL (PVLDB)                    bảo trì 2-hop, đồ thị small-world
2025  BFL                             một phần, không âm tính giả, tĩnh
2026  NeuroTaint / PACE / Fides       nguồn gốc tác tử + giám sát runtime
```

## 2.11. SARC/APEX phải vượt qua cái gì

| Công trình trước | Đã đạt được | SARC/APEX phải **thêm** |
|---|---|---|
| **SEA 2025** (thuần) | chỉ-chèn, chính xác, truy vấn \(O(1)\), dữ liệu đỉnh bất biến, phân rã chuỗi khấu hao | **nhãn cạnh + ràng buộc chính sách**; một đường âm *sound* tránh được duyệt |
| **DLCR** (PVLDB 2022) | có ràng buộc nhãn, động (chèn + xóa), đầy đủ, chính xác | **một phần** (không gian) + **âm đúng đắn** (tránh duyệt) |
| **Landmark** (SIGMOD 2017) | có ràng buộc nhãn, một phần, *không dương tính giả*, tĩnh | **động** + *không âm tính giả* (hai chế độ lỗi **bù trừ, không thay thế**) |
| **BFL / DBL** (thuần) | một phần *không âm tính giả*; DBL chỉ-chèn | **ràng buộc nhãn** |
| **DAGGER** (2013) | 2-hop đầy đủ động, mã nguồn mở | **ràng buộc nhãn** + **bảo đảm soundness** |

**Giao điểm còn mở chính xác là:**
**động** ∧ **có ràng buộc nhãn** ∧ **một phần** ∧ **âm đúng đắn**.

---

# 3. Nhánh thứ hai: bảo mật tác tử AI

## 3.1. Bốn công trình cốt lõi

| Công trình | Định danh | Đóng góp | Chế độ bảo đảm |
|---|---|---|---|
| **NeuroTaint** | `arXiv:2604.23374` | Dựng **đồ thị nguồn gốc dữ liệu** (data-centric provenance graph, DCPG) trên dấu vết tác tử; dùng **thẩm phán LLM** để phân loại luồng | **Heuristic** — thẩm phán có thể sai, nên phán quyết "sạch" **không phải bằng chứng** |
| **Fides** | `arXiv:2505.23643` | **IFC hình thức** cho tác tử; giới hạn do bài tự nêu: *"dependency complexity does not scale"* | Có lý thuyết, **không mở rộng** |
| **PACE** | `arXiv:2610.01349` | Đồ thị nguồn gốc **chỉ-chèn** cho tác tử — **khớp đúng** mô hình cập nhật của SARC/APEX | Cơ chế cấm nhị phân (allow/deny) |
| **TTP (Byrd)** | `10.5281/zenodo.20793383` | **Lan truyền taint** qua DAG nguồn gốc chỉ-chèn; đo được ranh giới soundness **100 % → 3 %** qua phiên | **Không có chứng nhận**, không có chỉ mục, không có chứng minh hình thức; **nhị phân**; cạnh **không nhãn** |

## 3.2. Vì sao NeuroTaint không nằm trong phạm vi của SARC

NeuroTaint chỉ ra giới hạn bao trùm mọi cách tiếp cận dựa trên đồ thị:

> *"The core problem is not payload copying but decision hijacking: the malicious source changes which sink is invoked. Rigid variable- and path-based IFC does not reveal that causal dependence inside the LLM's reasoning process."*
>
> *(Dịch nghĩa: Vấn đề cốt lõi không phải sao chép payload mà là **chiếm quyền điều khiển quyết định**: nguồn độc hại thay đổi sink nào được gọi. IFC cứng nhắc dựa trên biến và đường đi không lộ ra sự phụ thuộc nhân quả bên trong quá trình suy luận của LLM.)*

NeuroTaint xử lý bằng **thăm dò phản đối (counterfactual probing)** — chạy lại tác tử với nội dung bị
thay thế và quan sát thay đổi hành vi. Đó là tín hiệu **hành vi**, không phải cạnh đồ thị.

**Do đó bảo đảm của SARC chỉ bao phủ luồng dữ liệu tường minh.** Hai cơ chế **bổ sung cho nhau,
không cạnh tranh**: chứng nhận đồ thị trả lời *"có đường đi không?"*; thăm dò phản đối trả lời
*"nội dung có làm thay đổi quyết định không?"*.

## 3.3. TTP đo được gì — và điều đó có nghĩa là gì với SARC

Bài thực nghiệm của TTP đo trực tiếp ranh giới soundness:

| Tỉ lệ phụ thuộc qua phiên mang **không** đọc lại | 0.00 | 0.25 | 0.50 | 0.75 | 1.00 |
|---|---|---|---|---|---|
| **Recall chéo phiên trung bình** | **100 %** | **83 %** | **65 %** | **35 %** | **3 %** |

> *"This is a property of **instrumentation coverage**, not a fundamental flaw: **the untracked surface
> shrinks as more carry channels are instrumented as tracked reads.**"*
>
> *(Dịch nghĩa: Đây là một thuộc tính của **độ phủ instrumentation**, không phải một khiếm khuyết
> cơ bản: **bề mặt không được theo dõi thu hẹp lại khi nhiều kênh mang hơn được instrumentation như
> các lần đọc được theo dõi.**)*

Bản đồng hành v0.3 **đo** cách sửa: với kênh mang **TẮT**, recall cạnh phiên = 33,3 % (3/9); với
**bàn giao có instrumentation BẬT**, recall = **100 % (9/9)**.

**Điều này có nghĩa là gì với SARC — ba điều.**

1. **SARC phải nêu giả định instrumentation của mình**, bằng từ vựng của TTP: soundness giữ
   *"for dependencies flowing through the tracked read path"*. Đây là **ràng buộc phạm vi bắt buộc**,
   không phải chi tiết đệm.
2. **Một chỉ mục âm đúng đắn trên quan hệ phụ thuộc quan sát *một phần* là không sound.** Caveat P1
   của TTP áp dụng **nguyên văn** cho định lý soundness của SARC.
3. **TTP §5.2 là một danh sách đòn bẩy đã được tiền kiểm chứng** mà SARC có thể định vị mình:
   *"cái chỉ mục làm cho các đòn bẩy §5.2 của TTP trở nên khả thi"*.

## 3.4. Họ thiết kế và kiểm chứng — phe đối lập

**CaMeL** (`arXiv:2503.18813`), **Progent**, **VEPA**, **ActGov**, **AgentArmor**, **VeriGuard**,
**RoMA** — họ **thiết kế mẫu** và **kiểm chứng**: **thực thi năng lực (capability)** thay vì **giám
sát luồng sau khi đã xảy ra**.

Đây là một họ đáng chú ý cho bài báo của bạn vì nó cho thấy **đề tài của bạn không phải là cách
duy nhất** để bảo vệ tác tử. Và vì thế, framing của SARC phải là **giám sát hậu kỳ, pháp y
(forensic)** — giám sát để **chứng nhận**, không phải để **chặn**.

## 3.5. Quan sát cấu trúc — và rủi ro nó tạo ra

> Văn học bảo mật AI có **giám sát runtime bằng heuristic**; văn học chỉ mục đồ thị có **chỉ mục
> chính xác không nhãn hoặc không động**. **Không ai kết hợp chúng.**

**Rủi ro mà điều này tạo ra.** Reviewer bảo mật sẽ nói: *"bạn chỉ xây một chỉ mục đồ thị; đóng góp
bảo mật ở đâu?"*. Reviewer thuật toán sẽ nói: *"DLCR và SEA 2025 đã có mô hình cập nhật của bạn;
đóng góp thuật toán ở đâu?"*. **Cả hai phản biện đều trả lời được** — nhưng chỉ khi bài báo **dẫn
nhập bằng sự kết hợp** và **nói rõ** thành phần nào là mới.

---

# 4. Vị trí chính xác của SARC

## 4.1. Bốn trục

| Trục | Câu hỏi | Giá trị của SARC |
|---|---|---|
| **partial** (một phần) | Chỉ mục có **ít hơn** \(O(\lvert V\rvert^2)\) không? | ✅ Có |
| **dynamic** (động) | Có cập nhật dưới chèn không? | ✅ Có — chỉ-chèn |
| **label-constrained** (ràng buộc nhãn) | Có ràng buộc chính sách trên nhãn cạnh không? | ✅ Có — \(\mathcal{P} \subseteq 2^{\mathcal{L}}\) |
| **sound-negative** (âm đúng đắn) | Câu trả lời âm có **chứng minh được** không? | ✅ Có — đây là điểm khác biệt |

## 4.2. Tất cả bốn trục đều trống trong kho

```text
        partial?  dynamic?  label-constrained?  sound-negative?
             |         |            |                   |
  DLCR        ✗         ✓              ✓                   ✓
  SEA 2025    ✗         ✓              ✗                   ✓
  Landmark    ✓         ✗              ✓                   ✗
  GRAIL       ✓         ✗              ✗                   ✗
  DAGGER      ✗         ✓              ✗                   ✓
  DBL         ✗         ✓              ✗                   ✓
  BFL family  ✓         ✗              ✗                   ✓
  Chen&Singh  ✗         ✗              ✓                   ✓
  RLC         ✗         ✗              ✓                   ✓
  TTP         ✗         ✓              ✗                   ✗
  ----------------------------------------------------------------
  SARC/APEX   ✓         ✓              ✓                   ✓   ← phép hợp
```

> **Đây là lập luận trung tâm của đề tài, và nó đã được kiểm tra lại sau khi đọc đủ ba bài quyết
> định.** Tuyên bố khoảng trống trung tâm của audit **vẫn sống**.

## 4.3. Nhưng **đừng** nói "mới ở cả bốn trục"

Đây là điểm tinh tế và quan trọng. Ba trong bốn trục **không mới**:
khả đạt có ràng buộc nhãn **có** (DLCR, Landmark, TODS, RLC); khả đạt động **có** (DLCR, SEA
2025, DAGGER, DBL); chỉ mục một phần **có** (GRAIL, Landmark, P2H+); chỉ mục âm đúng đắn **có**
(họ BFL, trên đồ thị tĩnh thuần).

**Điều mới là phép hợp**, và đó là điều CSUR §5.1 xác nhận.

## 4.4. Bốn họ kỹ thuật — cái nào cho cái gì

| Họ | Ví dụ | Nguồn sự thật | Độ chính xác âm | Một phần? | Động? | Nhãn? |
|---|---|---|---|---|---|---|
| **Đầy đủ (exact)** | DLCR, P2H+, Chen & Singh, RLC | bao phủ chuyển tiếp (nén) | ✅ chính xác | ❌ | tùy | ✅ |
| **Một phần hướng dương tính giả** | GRAIL, DAGGER, BFL | cây phủ / 2-hop | ✅ (âm đúng đắn) | ✅ | tùy | ❌ |
| **Một phần hướng âm tính giả** | Landmark | landmark + giao | ❌ có dương tính giả | ✅ | ❌ | ✅ |
| **Động thuần** | SEA 2025, DBL, DAGGER | chuỗi / khối | ✅ chính xác | ❌ | ✅ | ❌ |

> **Điểm then chốt:** **không họ nào** có đủ bốn trục. Và **không thể** lấy "âm đúng đắn" của BFL
> và "động" của SEA 2025 rồi cộng lại — vì âm đúng đắn đòi hỏi **lưu siêu tập**, còn động đòi
> hỏi **bất biến**, và hai điều đó **xung đột** (đây chính là mâu thuẫn B-2 trong `02_BO_KHUNG_NGHIEN_CRU.md`
> §8.2). **Đó là lý do bài toán khó.**

## 4.5. So sánh với bốn đối chiếu — bảng gộp

| | DLCR (2022) | SEA 2025 | Landmark (2017) | DAGGER/DBL | **SARC** |
|---|---|---|---|---|---|
| Nhãn | ✅ tập | ❌ | ✅ lọc | ❌ | ✅ tập |
| Động | ✅ chèn+xóa | ✅ chỉ-chèn | ❌ | ✅ | ✅ chỉ-chèn |
| Một phần | ❌ | ❌ | ✅ | ❌ | ✅ |
| Âm đúng đắn | n/a (đầy đủ) | ✅ | ❌ | ✅ | ✅ (chứng minh) |
| Truy vấn | — | \(O(1)\) | — | — | dưới tuyến tính |
| Không gian | \(O(\lvert V\rvert\lvert E\rvert)\) | đầy đủ | dưới bậc hai | \(O(n^2)\) | dưới bậc hai |
| **Chân bị thiếu** | **một phần** | **một phần + nhãn** | **âm đúng đắn + động** | **nhãn** | — |

---

# 5. Mỗi kỹ thuật cho gì và tốn gì

## 5.1. Bống đánh đổi tổng quát

| Kỹ thuật | Cho bạn | Tốn gì | Khi nào nên dùng |
|---|---|---|---|
| **Bao phủ chuyển tiếp đầy đủ** | Câu trả lời chính xác tuyệt đối, không cần duyệt | \(O(\lvert V\rvert^2)\) bit; \(O(\lvert V\rvert\lvert E\rvert)\) với nhãn | Đồ thị nhỏ; hoặc khi **độ trễ tuyệt đối** quan trọng hơn không gian |
| **Cây phủ (GRAIL)** | Không gian nhỏ; phân phối cây tốt | **Âm tính giả** → câu trả lời âm **không có giá trị chứng minh** | Khi bạn chỉ cần **kết quả có xác suất cao**, và dương tính giả rẻ |
| **2-hop (DAGGER)** | Nhỏ gọn; hỗ trợ ràng buộc đường đi tự nhiên | **Âm tính giả**; cập nhật phức tạp | Đồ thị động lớn, chấp nhận heuristic |
| **Landmark** | Một phần + có nhãn | **Dương tính giả** → **không** chứng nhận được âm | Truy vấn thường **có** đáp án dương |
| **Đầy đủ + động (DLCR)** | Nhãn + động + chính xác | \(O(\lvert V\rvert\lvert E\rvert)\); xây dựng đắt | Khi không gian cho phép |
| **Chỉ-chèn + \(O(1)\) (SEA 2025)** | Truy vấn nhanh nhất có thể | **Không nhãn**; đầy đủ | Khả đạt thuần, đồ thị chỉ-chèn |
| **BFL (âm đúng đắn, tĩnh)** | **Âm đúng đắn** — âm có giá trị chứng minh | Tĩnh; không nhãn; dựa trên "tập khả đạt đủ nhỏ" | Khả đạt thuần tĩnh — **và đây là tiền thân trực tiếp của SARC** |

## 5.2. Bốn điều kỹ thuật nên nhớ

**Điều 1 — Tại sao âm đúng đắn là hướng "đúng".** Vì tỉ lệ khả đạt trong đồ thị thật rất thấp,
**phần lớn truy vấn trả False**. Chỉ mục chỉ chứng nhận dương thì **không làm được gì** trong
trường hợp phổ biến nhất.

**Điều 2 — Tại sao "một phần" không cắm vào chỗ.** Nếu một chỉ mục âm đúng đắn phải lưu **mọi**
tập khả đạt (hoặc một siêu tập gần bằng nó), thì nó **không còn là một phần** — nó là chỉ mục
đầy đủ được giấu tên. Đây là lý do **RQ5** là câu hỏi quyết định.

**Điều 3 — Tại sao nhãn làm khó.** Với ràng buộc nhãn, thứ phải biểu diễn không còn là **một tập
khả đạt** mà là **một họ các tập khả đạt**, mỗi phần tử ứng với một tập nhãn được phép. Số tập
nhãn được phép có thể **cấp số nhân** — và lập luận tiết kiệm không gian của BFL **không tự động**
sống sót.

**Điều 4 — Tại sao động làm khó.** Một tóm tắt được tính tại thời điểm \(\tau\) có thể **không biết**
đường đi mở ra sau đó. Để phán đoán âm vẫn sound, chỉ mục phải theo dõi **epoch** — và đó là
đối tượng trung tâm `FRESH(s,P)` chưa được định nghĩa.

---

# 6. Mười lăm bài bắt buộc đọc

> **Quy ước trạng thái:**
> **ĐÃ ĐỌC TOÀN VĂN** · **MỚI ĐỌC TÓM TẮT** (abstract/metadata đã xác minh) ·
> **CHƯA ĐỌC** (chưa đọc) · **CHƯA XÁC MINH** (chưa xác minh được)

## 6.1. Nhóm 1 — Nền tảng và khảo sát

| # | Bài | Vì sao quan trọng với SARC | Đọc ở đâu | Trạng thái |
|---|---|---|---|---|
| 1 | **Zhang, Chao; Bonifati, Angela; Özsu, M. Tamer.** *Indexing Techniques for Graph Reachability Queries.* ACM Computing Surveys, 2026. DOI `10.1145/3776737` | **Nguồn quan trọng nhất của đề tài.** §5.1 phát biểu khoảng trống **hai lần, nguyên văn**; cung cấp lịch sử 40 năm, hệ phân tầng chi phí, và phân biệt hai chế độ lỗi | `_tools/papers/CSUR2026_Reachability_Survey_FULL.md` | **ĐÃ ĐỌC TOÀN VĂN** |
| 2 | **Yildirim, Hilmi; Chaoji, Vineet; Zaki, Mohammed J.** *GRAIL.* PVLDB, 2010. DOI `10.14778/1920841.1920879` | Chỉ mục một phần đầu tiên ở quy mô lớn; **chế độ hỏng âm tính giả** là cảnh báo kinh điển. **Cũng là nhóm tác giả của DAGGER** | `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/grail-pvldb-2010.md` | **ĐÃ ĐỌC TOÀN VĂN** |

## 6.2. Nhóm 2 — Chỉ mục một phần

| # | Bài | Vì sao quan trọng với SARC | Đọc ở đâu | Trạng thái |
|---|---|---|---|---|
| 3 | **Valstar, Lucien D.J.; Fletcher, George H.L.; Yoshida, Yuichi.** *Landmark Indexing for Evaluation of Label-Constrained Reachability Queries.* SIGMOD 2017. DOI `10.1145/3035918.3035955` | Chỉ mục một phần **có nhãn** đầu tiên; **hướng dương tính giả** — đối chiếu trực tiếp với SARC | `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/landmark-indexing-sigmod-2017.md` | **ĐÃ ĐỌC TOÀN VĂN** |
| 4 | **Peng, You; Zhang, Ying; Lin, Xuemin; Qin, Lu; Zhang, Wenjie.** *Answering billion-scale label-constrained reachability queries within microsecond.* PVLDB 2020. DOI `10.14778/3380750.3380753` | Đường **đầy đủ** đạt quy mô tỉ đồng cạnh; là **đối chiếu** cho tuyên bố "một phần là cần thiết" | `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/p2h-pvldb-2020.md` | **ĐÃ ĐỌC TOÀN VĂN** |

## 6.3. Nhóm 3 — Chính xác và động

| # | Bài | Vì sao quan trọng với SARC | Đọc ở đâu | Trạng thái |
|---|---|---|---|---|
| 5 | **Chen, Xin; Peng, You; Wang, Sibo; Yu, Jeffrey Xu.** *DLCR.* PVLDB 2022. DOI `10.14778/3529337.3529348` | **Đối chiếu chính** (động + có nhãn + đầy đủ). §4.1.6 phân biệt rõ **âm tính giả** và **dương tính giả** — nền tảng cho thuật ngữ của SARC | `_tools/papers/DLCR_vldb2022.md` | **ĐÃ ĐỌC TOÀN VĂN** |
| 6 | **Bulteau et al.** *Incremental Reachability Index.* SEA 2025. DOI `10.4230/LIPIcs.SEA.2025.9` | **Đối chiếu nguy hiểm nhất.** Chỉ-chèn + truy vấn \(O(1)\); **kỷ luật bất biến** là dấu hiệu mạnh rằng soundness dưới chèn là khả thi; nhưng **không nhãn** | `_tools/papers/IncrementalReachabilityIndex_SEA2025.md` | **ĐÃ ĐỌC TOÀN VĂN** |
| 7 | **Yildirim, Hilmi; et al.** *DAGGER: A Scalable Index for Reachability Queries in Large Dynamic Graphs.* 2013. Định danh arXiv `arXiv:1301.0977` | Đối chiếu động thuần; **mã nguồn công khai** → có thể chạy thật | `http://arxiv.org/abs/1301.0977` | **MỚI ĐỌC TÓM TẮT** — ⚠️ DOI `10.48550/arxiv.1301.0977` **không phân giải trên Crossref** (404) |
| 8 | **Zeng, Yuanyuan; Fang, Yixiang; Chen, Kun; Li, Yangfan; Ma, Chenhao.** *Efficient Maintenance of 2-Hop Labeling Index on Dynamic Small-World Graphs.* PVLDB 2025. DOI `10.14778/3734839.3734840` | M2HL — **đe dọa phương pháp**: nếu tính đúng đắn của bảo trì chỉ mục trên đồ thị động đã được biết, GAP-03 phải viết lại | `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/m2hl-pvldb-2025.md` | **MỚI ĐỌC TÓM TẮT** |
| 9 | **Pang, Yue; Zou, Lei; Liu, Yu.** *IFCA: Index-Free Community-Aware Reachability Processing Over Large Dynamic Graphs.* ICDE 2023, pp. 2220–2234. DOI `10.1109/icde55515.2023.00172` | Động + khả đạt thuần + **không chỉ mục**; là prior-art escape cho GAP-03. ⚠️ **Không có nhãn** | `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/ifca-icde-2023.md` | **MỚI ĐỌC TÓM TẮT** — file ghi chú hiện **thiếu abstract**, nên viết lại |

## 6.4. Nhóm 4 — Ràng buộc nhãn và đường đi

| # | Bài | Vì sao quan trọng với SARC | Đọc ở đâu | Trạng thái |
|---|---|---|---|---|
| 10 | **Chen, Yangjun; Singh, Gagandeep.** *Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries.* ACM TODS 46(2):1–50, 2021. DOI `10.1145/3451159` | **Bài quyết định #1.** Chỉ mục LCR đầy đủ, tĩnh, theo **tập** nhãn — **tiền thân trực tiếp** cho trục "nhãn". **Đã được xác minh là KHÔNG bác bỏ** | `_tools/papers/decisive/Chakraborty_Najafi_Satti_2021_NTNU_LCR_Indexing.md` (bản OA thay thế hợp pháp, cùng nhóm tác giả) | **MỚI ĐỌC TÓM TẮT** — bản toàn văn bị paywall, **không** có bản OA hợp pháp |
| 11 | **Zhang, Chao; Bonifati, Angela; Kapp, Hugo; Haprian, Vlad Ioan; Lozi, Jean-Pierre.** *A Reachability Index for Recursive Label-Concatenated Graph Queries.* ICDE 2023, pp. 67–81. DOI `10.1109/icde55515.2023.00013`; arXiv `2203.08606` | **Bài quyết định #2.** Ràng buộc **nối** nhãn (khác **tập**); chứng minh chỉ mục đầy đủ phải trả \(O(\lvert V\rvert^2\lvert L\rvert^k)\) — **lập luận thúc đẩy** cho chỉ mục một phần | `_tools/papers/decisive/RLC_ICDE2023_2203.08606v5.md` | **ĐÃ ĐỌC TOÀN VĂN** |
| 12 | **Chakraborty, Supriyo; Najafi, Mohammadsadegh; Satti, Yasin.** *Improved Graph Indexing Algorithms for Label-Constrained Reachability Queries.* Norsk IKT-konferanse (NTNU Open Journal), 2021. **Không có DOI phân giải được** — URL: `https://ojs.bibsys.no/index.php/NIK/article/view/913` ⚠️ xem `22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` §10 V-3 | **Nguồn OA độc lập** xác nhận LCR động là bài toán mở **vào năm 2021**; nêu *"space usage … is also exponential in terms of the alphabet size"* — **tiền thân trực tiếp** của RQ5 | `_tools/papers/decisive/Chakraborty_Najafi_Satti_2021_NTNU_LCR_Indexing.md` | **ĐÃ ĐỌC TOÀN VĂN** |

## 6.5. Nhóm 5 — Bảo mật tác tử AI và nguồn gốc

| # | Bài | Vì sao quan trọng với SARC | Đọc ở đâu | Trạng thái |
|---|---|---|---|---|
| 13 | **Byrd, Andre.** *Transitive Taint Propagation for Shared Agent State: An Empirical Evaluation — Measured Accuracy, the Soundness Boundary, and Performance of a Reference Implementation.* Zenodo preprint, 2026. DOI `10.5281/zenodo.20793383`; SSRN `10.2139/ssrn.6976282` | **Bài quyết định #3.** Đo được ranh giới soundness **100 % → 3 %** qua phiên; **củng cố** SARC; **bắt buộc** SARC nêu giả định instrumentation | `_tools/papers/decisive/TTP_empirical_v0_1_Zenodo20793383.md` | **ĐÃ ĐỌC TOÀN VĂN** |
| 14 | **NeuroTaint.** *arXiv:2604.23374* | DCPG + thẩm phán LLM; **giới hạn bao trùm mọi cách tiếp cận dựa trên đồ thị** (decision hijacking); bộ chứng minh tương phản cho phạm vi | `_tools/papers/NeuroTaint_2604.23374.md` | **ĐÃ ĐỌC TOÀN VĂN** |
| 15 | **Fides.** *arXiv:2505.23643* | IFC hình thức cho tác tử; giới hạn tự nêu *"dependency complexity does not scale"*; cho thấy **đã có** IFC hình thức → C5 **không** là đóng góp lý thuyết | `_tools/papers/Fides_IFC_2505.23643.md` | **ĐÃ ĐỌC TOÀN VĂN** |

## 6.6. Bốn bài bổ sung nên biết

| Bài | Vì sao | Đọc ở đâu | Trạng thái |
|---|---|---|---|
| **PACE.** *arXiv:2610.01349* | Đồ thị nguồn gốc **chỉ-chèn** — **khớp đúng** mô hình cập nhật của SARC | `_tools/papers/PACE_2610.01349.md` | **ĐÃ ĐỌC TOÀN VĂN** |
| **Shi, Qingkai; Wang, Yongchao; Yao, Peisen; Zhang, Charles.** *Indexing the extended Dyck-CFL reachability for context-sensitive program analysis.* PACMPL 2022. DOI `10.1145/3563339` | Khả đạt nhạy cảm ngữ cảnh; một trong các bài bị bỏ sót → **bằng chứng** rằng tìm theo tên không đủ | `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/dyck-cfl-pacmpl-2022.md` | **MỚI ĐỌC TÓM TẮT** |
| **Yang, Xiao; Gao, Gao; Zhou, Jing.** ICDE 2022. DOI `10.1109/icde65706.2022.00225` | Trích dẫn xác nhận thứ hai về khoảng trống: *"their worst query time is not guaranteed and could be the same as an online BFS"* | — | **MỚI ĐỌC TÓM TẮT** — ⚠️ DOI **không phân giải trên Crossref** (404) |
| **CaMeL.** *arXiv:2503.18813* | Phe đối lập: thực thi năng lực thay vì giám sát luồng | `_tools/papers/CaMeL_2503.18813.md` | **ĐÃ ĐỌC TOÀN VĂN** |

## 6.7. Đường dẫn — lưu ý kiểm chứng

Tất cả các đường dẫn trong §6.1–§6.6 **đã được kiểm tra tồn tại** tại thời điểm viết tài liệu
này. Riêng các bản sau **không** nằm trong kho vì đã bị loại trừ bởi quy tắc `*.pdf` của repo —
bản `.md` trích xuất **đã** được commit:

| Bản | Vị trí |
|---|---|
| `RLCG_2203.08606v5.pdf` | `_tools/papers/decisive/` (bị `.gitignore` loại) |
| `TTP_primitive_v0_1.pdf`, `TTP_empirical_v0_1.pdf`, `TTP_companion_v0_3.pdf` | `_tools/papers/decisive/` (bị loại) |
| `Chakraborty_2021_Improved_LCR_Indexing.pdf` | `_tools/papers/decisive/` (bị loại) |

Mỗi PDF **tải lại được** từ URL ghi trong `DECISIVE_PAPERS_REPORT.md` §3.1 / Phụ lục B.

---

# 7. Vấn đề cần tác giả quyết định

| # | Vấn đề | Vì sao cần tác giả quyết | Lựa chọn |
|---|---|---|---|
| **VĐ-1** | **Bổ sung ba bài bị bỏ sót** (DAGGER, IFCA, Chen & Singh, DLQ, Dyck-CFL, Bulteau et al., M2HL) vào related-work của bài báo? | Chúng **đã** có trong kho 900 bài, nhưng bài báo phải trích dẫn chúng — đặc biệt IFCA và M2HL, là **đe dọa phương pháp**. | **Bắt buộc trích dẫn.** Bỏ qua chúng là để reviewer tự phát hiện — tệ hơn nhiều. |
| **VĐ-2** | **Trích dẫn TODS 2021 ở mức nào?** | Bản toàn văn bị paywall; phân tích hiện ở mức abstract + hai nguồn thứ cấp độc lập. | Nêu rõ trong bài: *"chúng tôi phân tích ở mức abstract do ràng buộc truy cập"*. Đây là **thành thật** và được chấp nhận. |
| **VĐ-3** | **Mô tả phạm vi tìm kiếm thế nào trong bài báo?** | "Trong kho 900 bài đã sàng lọc theo PRISMA 2020" là **bảo vệ được**; "chúng tôi đã rà soát toàn bộ văn học" thì không (Scopus/WoS không truy cập được). | **Khuyến nghị:** nêu rõ phạm vi + giới hạn + dấu vết PRISMA. Xem `22_DANH_MUC_TAI_LIEU_THAM_KHAO.md`. |
| **VĐ-4** | **Có trích dẫn họ BFL / GRIPP không?** | Chúng là **tiền thân trực tiếp** của SARC. Không trích dẫn sẽ bị coi là thiếu sót nghiêm trọng. | **Bắt buộc.** Họ BFL là nơi "âm đúng đắn một phần" đến từ — và là nơi lập luận của SARC **phải vượt qua**. |
| **VĐ-5** | **Chạy lại tìm kiếm trước khi nộp?** | Rủi ro cấu trúc duy nhất không loại bỏ được. | **Khuyến nghị: có**, Tuần 32–40. |
| **VĐ-6** | **DOI của bài Chakraborty–Najafi–Satti** | DOI `10.23919/niikt.2021.0` **đã được kiểm chứng là trả HTTP 404 trên Crossref**. Bài này là **bằng chứng** cho GAP-01, nên không được trích dẫn với một DOI không phân giải. | **Khuyến nghị:** trích dẫn **không kèm DOI**, dùng URL bài đầy đủ `https://ojs.bibsys.no/index.php/NIK/article/view/913`; hoặc tra cứu DataCite/trang NTNU Open Journal để tìm DOI đúng. Xem `22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` §10 V-3. |
| **VĐ-7** | **Năm xuất bản của khảo sát CSUR** | Crossref ghi `issued = [2025, 12, 8]`, tập 58, số 6 — nhưng tài liệu này và tệp trong kho gọi nó là "CSUR 2026". Trích dẫn sai năm ở một khảo sát là lỗi reviewer bắt ngay. | **Khuyến nghị:** dùng **2025** theo Crossref, và đổi tên tệp trong kho cho khớp. Xem `22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` §10 V-2. |
| **VĐ-8** | **Tên bài báo thật của ba hệ thống AI-agent** | "NeuroTaint" là tên framework trong bài ***Ghost in the Agent: Redefining Information Flow Tracking for LLM Agents*** (Cai, Tang, Wen, Qin; `10.48550/arXiv.2604.23374`); "Fides" là tên bộ kế hoạch trong bài ***Securing AI Agents with Information-Flow Control*** (Costa et al.; `10.48550/arXiv.2505.23643`); "PACE" là viết tắt của ***Provenance-Aware Capability Enforcement*** (Li et al.; `10.48550/arXiv.2610.01349`). Cả ba DOI đã xác minh qua DataCite. | **Khuyến nghị:** dùng **tên bài báo đầy đủ + tác giả** trong phần thư mục; giữ tên hệ thống trong phần thảo luận nếu rõ ràng. Xem `22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` §0.7. |

---

# Nguồn tham khảo

Tất cả đường dẫn tương đối so với thư mục gốc `AI_SECURITY_RESEARCH_2027/`.

## Quy trình tìm kiếm

- `11_RESEARCH_FOUNDATION_AUDIT/01_SEARCH_PROTOCOL/SLR_PROTOCOL.md` — §1 (câu hỏi rà soát), §2 (phạm vi PICOC), §3 (RQ của rà soát), §4.1 (nguồn), §4.2 (xây truy vấn), §4.3 (**quy tắc dừng tìm bánh xe**), §4.4 (quét dataset), §5 (tám giai đoạn sàng lọc), §7 (đánh giá rủi ro thiên lệch), §8 (tiêu chí dừng), §9 (**sai lệch so với giao thức**), §10 (tái lập)
- `11_RESEARCH_FOUNDATION_AUDIT/01_SEARCH_PROTOCOL/PRISMA_FLOW.md` — lưu đồ PRISMA 2020, 18 071 → 12 277 → 900, phân rã nguồn và nhóm, lý do loại trừ, **ghi chú giới hạn**
- `11_RESEARCH_FOUNDATION_AUDIT/01_SEARCH_PROTOCOL/SEARCH_QUERIES.csv` — 404 truy vấn, cột `executed` phân biệt 312 đã chạy / 92 chưa chạy
- `11_RESEARCH_FOUNDATION_AUDIT/01_SEARCH_PROTOCOL/SCREENING_CRITERIA.md` — bộ phân loại 6 trục, quy tắc bao hồm, quy tắc loại trừ
- `11_RESEARCH_FOUNDATION_AUDIT/01_SEARCH_PROTOCOL/DATABASE_COVERAGE.csv` — 38 nguồn được thăm dò, 17 dùng được
- `11_RESEARCH_FOUNDATION_AUDIT/01_SEARCH_PROTOCOL/SEARCH_LOG.csv` — 85 lần gọi, lỗi HTTP 429/400/timeouts

## Lịch sử lĩnh vực

- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/RESEARCH_EVOLUTION.md` — §1 (năm cung), §2 (khoảng trống do khảo sát phát biểu, **nguyên văn**), §3 (SARC phải vượt qua gì), §4 (vòng cung bảo mật AI), §5 (dòng thời gian), §6 (ghi chú phương pháp)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/KNOWLEDGE_MAP.md` — sơ đồ phụ thuộc kiến thức D1–D7; ba thành phần phải có
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/PAPER_ANALYSIS_INDEX.md` — phân tầng T1/T2/T3, hàng đợi đọc toàn văn theo tác động quyết định
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/READING_LIST.md` — danh sách đọc gốc của khung nghiên cứu

## Bài báo quyết định

- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` — **nguồn thẩm quyền**; §1 (Chen & Singh), §2 (RLC), §3 (TTP), §4.1 (bảng phán quyết), §4.2 (E1–E10), §4.4 (trạng thái đọc), §4.5 (mục chưa giải quyết), Phụ lục A–C

## Toàn văn trong kho

- `_tools/papers/CSUR2026_Reachability_Survey_FULL.md` — CSUR 2025/2026, §5.1
- `_tools/papers/DLCR_vldb2022.md` — DLCR, §4.1.6
- `_tools/papers/IncrementalReachabilityIndex_SEA2025.md` — SEA 2025
- `_tools/papers/NeuroTaint_2604.23374.md` — NeuroTaint
- `_tools/papers/PACE_2610.01349.md` — PACE
- `_tools/papers/Fides_IFC_2505.23643.md` — Fides
- `_tools/papers/CaMeL_2503.18813.md` — CaMeL
- `_tools/papers/decisive/RLC_ICDE2023_2203.08606v5.md` — Zhang et al., ICDE 2023
- `_tools/papers/decisive/TTP_primitive_v0_1_Zenodo20786402.md` — TTP bản lý thuyết
- `_tools/papers/decisive/TTP_empirical_v0_1_Zenodo20793383.md` — TTP bản thực nghiệm
- `_tools/papers/decisive/TTP_companion_v0_3_Zenodo20838847.md` — TTP bản đồng hành
- `_tools/papers/decisive/Chakraborty_Najafi_Satti_2021_NTNU_LCR_Indexing.md` — Chakraborty–Najafi–Satti 2021
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/grail-pvldb-2010.md` — GRAIL
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/landmark-indexing-sigmod-2017.md` — Landmark
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/p2h-pvldb-2020.md` — P2H+
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/dlcr-pvldb-2022.md` — DLCR (ghi chú)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/sea-2025-incremental-reachability-index.md` — SEA 2025 (ghi chú)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/m2hl-pvldb-2025.md` — M2HL (ghi chú)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/ifca-icde-2023.md` — IFCA (ghi chú; **cần viết lại**)
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/dyck-cfl-pacmpl-2022.md` — Dyck-CFL (ghi chú)

## Thư viện và kiểm chứng

- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/REFERENCES.bib` — 900 mục
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DOI_VERIFICATION_RECONCILED.csv` — 9 520 DOI đã đối chiếu
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/FULL_TEXT_MANIFEST.csv` — ảnh chụp trạng thái truy cập toàn văn
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/UNAVAILABLE_PAPERS.csv` — các bài không lấy được toàn văn
- `11_RESEARCH_FOUNDATION_AUDIT/02_Q1_Q2_COVERAGE/JOURNAL_COVERAGE_MATRIX.csv` — 117 tạp chí, 90 Q1/Q2
- `11_RESEARCH_FOUNDATION_AUDIT/02_Q1_Q2_COVERAGE/ACCESS_LIMITATIONS.md` — giới hạn truy cập cơ sở dữ liệu

## Công cụ

- `_tools/audit/_crossref_verify_vi_final.py` → `_tools/audit/_cache/crossref_vi_final.json`
- `_tools/audit/_crossref_verify_vi_round2.py` → `_tools/audit/_cache/crossref_vi_round2.json`
- `_tools/audit/_crossref_verify_vi_round3.py` → `_tools/audit/_cache/crossref_vi_round3.json`
- `_tools/audit/_summarize_crossref_vi.py` — bảng tổng hợp 52 DOI đã truy vấn
- `_tools/audit/_reconcile_query_count.py` — đối chiếu 404/312
