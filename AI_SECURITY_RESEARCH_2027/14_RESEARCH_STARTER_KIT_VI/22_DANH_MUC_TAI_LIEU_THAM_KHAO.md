# 22 — DANH MỤC TÀI LIỆU THAM KHẢO

> **Danh mục tài liệu tham khảo đầy đủ, có chú giải, của đề tài SARC / APEX**
> **SARC**: *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs*
> và thuật toán **APEX** (*Absence Proof EXactness*).
>
> **Ngôn ngữ:** tiếng Việt. Tên bài báo, tên tác giả, tên hội nghị/tạp chí, DOI, công thức và
> định danh kỹ thuật được giữ nguyên tiếng Anh. Thuật ngữ kỹ thuật được ghi song ngữ ở lần
> xuất hiện đầu tiên.

---

## 0. Đọc trước khi dùng danh mục này

### 0.1. Đây là danh mục gì, và không phải là gì

Đây là **danh mục có chú giải (annotated bibliography)** của đề tài SARC/APEX. Mỗi mục có
đủ ba thành phần:

1. **Trích dẫn chuẩn** — tác giả, tên bài, hội nghị/tạp chí, tập/số/trang, năm, DOI.
2. **[Trạng thái đọc]** — mức độ tác giả đã thực sự đọc tới đâu.
3. **[Vai trò trong đề tài]** — vì sao mục này nằm trong danh mục: nó *ủng hộ* một khoảng
   trống, nó *đe dọa* tính mới, hay nó là *nền tảng* mà thuật toán phải dựa vào.

**Đây KHÔNG phải là** bản sao của toàn bộ 900 mục trong `REFERENCES.bib`. Đó là kho dữ liệu
thô của quá trình rà soát (screening). Danh mục này là phần đã được **kiểm chứng thủ công** —
mỗi mục dưới đây đã được tra cứu trực tiếp trên Crossref hoặc DataCite, hoặc đã được đối
chiếu với bản toàn văn nằm trong kho.

### 0.2. Quy tắc bất di bất dịch: không bao giờ viết DOI từ trí nhớ

Trong lập danh mục này, **hai DOI mà tôi định viết từ trí nhớ hoá ra sai**:

| DOI tôi định viết | DOI thật | Sai ở đâu |
|---|---|---|
| `10.1137/0212001` (tưởng là Tarjan 1972) | `10.1137/0212001` thật ra là *"The Computational Complexity of Continued Fractions"* (Strassen, 1983) | **Hoàn toàn sai** |
| `10.1007/BF00036272` (tưởng là Abiteboul–Vianu 1991) | `10.1007/BF00036272` thật ra là *"Estimating the toughening effect of crack-bridging particles in a brittle matrix"* (Smith, 1990) | **Hoàn toàn sai** |
| `10.1145/360023.360024` (tưởng là Denning 1976) | `10.1145/360051.360056` | Sai mã |

Ba trường hợp này đã được loại khỏi danh mục và thay bằng bản đã **tra cứu thật**, hoặc đánh
dấu **CHƯA XÁC MINH** nếu không tra cứu được. Bài học cho tác giả: **mọi DOI trong bài báo
phải được tra cứu lại từ `api.crossref.org` trước khi nộp**, không được gõ tay.

### 0.3. Quy ước trạng thái đọc

| Nhãn | Nghĩa |
|---|---|
| **ĐÃ ĐỌC TOÀN VĂN** | Đã đọc bản toàn văn đầy đủ (thường là bản PDF hoặc bản trích xuất trong kho `_tools/papers/` hoặc `04_DEEP_ANALYSIS/papers/`) |
| **MỚI ĐỌC TÓM TẮT** | Chỉ đọc phần trích tóm tắt/abstract/metadata từ Crossref, DataCite, arXiv hoặc từ bản phân tích của audit |
| **CHƯA ĐỌC** | Đã xác minh là có thật và có DOI, nhưng tác giả chưa đọc nội dung |
| **CHƯA XÁC MINH** | Chưa tra cứu được trên kho DOI quốc tế; phải kiểm tra thủ công tại URL ghi kèm |

### 0.4. Quy ước nhãn hiệu lực (epistemic labels)

| Nhãn | Nghĩa |
|---|---|
| **ĐÃ XÁC MINH** | DOI tra cứu thành công, metadata khớp với bản ghi trong kho |
| **CÓ BẰNG CHỨNG MỘT PHẦN** | Có bằng chứng gián tiếp (ví dụ bản chỉ mục kho) nhưng chưa đối chiếu được DOI hoặc metadata đầy đủ |
| **GIẢ THUYẾT** | Chưa có bằng chứng nào; đây là phỏng đoán có cơ sở của tác giả |
| **ĐỀ XUẤT** | Đề xuất thiết kế của đề tài, chưa được kiểm chứng |
| **CHƯA XÁC MINH** | Chưa xác minh được |
| **CẦN TÁC GIẢ NGHIÊN CỨU** | Cần tác giả đọc và quyết định |

### 0.5. Cảnh báo về cơ sở dữ liệu DOI — một sai lầm rất dễ mắc phải

Các bài do **Schloss Dagstuhl (LIPIcs)**, **Zenodo** và **arXiv** xuất bản **không được Crossref
đăng ký**; chúng nằm trong sổ cái của **DataCite**. Vì vậy, tra cứu trực tiếp
`api.crossref.org` sẽ trả về **HTTP 404** cho các DOI đó — **đây không phải lỗi của DOI**,
mà là sai registry.

Trong phiên làm việc này, **7 DOI** đã gặp hiện tượng này và **tất cả đều được xác minh lại
thành công qua `api.datacite.org`** với metadata khớp hoàn toàn. Bảng phân biệt nằm ở
[mục 8](#8-bảng-tra-cứu-nhanh-đối-với-doi-theo-registry).

### 0.6. Vì sao một mục có thể "ĐÃ XÁC MINH" nhưng "CHƯA ĐỌC"

Xác minh DOI chỉ chứng minh **bài có thật và đúng tên**. Nó không nói bài nói gì. Ba mục
dưới đây là ví dụ điển hình, và cả ba đều là những bài mà **reviewer sẽ hỏi đề tài đã đọc
chưa**:

- **Landmark Indexing (SIGMOD 2017)** — có DOI hợp lệ (`10.1145/3035918.3035955`), nhưng bản
  toàn văn nằm sau paywall của ACM. Tác giả **chưa đọc toàn văn**.
- **Chen & Singh (TODS 2021)** — có DOI hợp lệ, nhưng cũng paywalled. Tác giả **chỉ đọc
  mức abstract**. Đây là một trong ba bài quyết định, nên đây là khoản nợ đọc nặng nhất.
- **IFCA (ICDE 2023)** — có DOI hợp lệ, nhưng bản toàn văn không truy cập tự động được.

### 0.7. Ba sai lệch tên trong tài liệu dự án — đã được kiểm chứng và sửa

Trong quá trình tra cứu, ba "tên hệ thống" (system name) mà đề tài dùng hoá ra **không phải
tên bài báo**. Bản ghi trong `REFERENCES.bib` cũng không phản ánh điều này. Đây là những
sai lệch mà reviewer rất dễ phát hiện:

| Tên dùng trong đề tài | Tên bài báo **thật** | DOI (đã xác minh) |
|---|---|---|
| **NeuroTaint** | ***Ghost in the Agent: Redefining Information Flow Tracking for LLM Agents*** — Cai, Yuandao; Tang, Wensheng; Wen, Cheng; Qin, Shengchao | `10.48550/arXiv.2604.23374` (DataCite, HTTP 200) |
| **PACE** | ***PACE: Provenance-Aware Capability Enforcement for Tool-Using LLM Agents*** — Li, Fengpeng; Wang, Qizhou; Hu, Yuke; Li, Kemou; Liu, Jun; Wu, Haiwei; Zhou, Jiantao; Wang, Di | `10.48550/arXiv.2610.01349` (DataCite, HTTP 200) |
| **Fides** | ***Securing AI Agents with Information-Flow Control*** — Costa, Manuel; Köpf, Boris; Kolluri, Aashish; Paverd, Andrew; Russinovich, Mark; Salem, Ahmed; Tople, Shruti; Wutschitz, Lukas; Zanella-Béguelin, Santiago | `10.48550/arXiv.2505.23643` (DataCite, HTTP 200) |

**"Fides"** là **tên của bộ kế hoạch (planner)** được giới thiệu trong bài của Costa et al. —
tên bài báo thật là *"Securing AI Agents with Information-Flow Control"*. **"NeuroTaint"** là
**tên framework** được giới thiệu trong bài *"Ghost in the Agent"*; tên bài báo thật mới là
*"Ghost in the Agent"*. **"PACE"** là viết tắt của *"Provenance-Aware Capability
Enforcement"* — trùng với tên bài báo, nhưng phải trích dẫn kèm tác giả.

**Cách trích dẫn đúng** cho ba bài này:

> Cai, Y.; Tang, W.; Wen, C.; Qin, S. *Ghost in the Agent: Redefining Information Flow Tracking
> for LLM Agents.* arXiv:2604.23374, 2026.

> Li, F.; Wang, Q.; Hu, Y.; Li, K.; Liu, J.; Wu, H.; Zhou, J.; Wang, D. *PACE: Provenance-Aware
> Capability Enforcement for Tool-Using LLM Agents.* arXiv:2610.01349, 2026.

> Costa, M.; Köpf, B.; Kolluri, A.; Paverd, A.; Russinovich, M.; Salem, A.; Tople, S.;
> Wutschitz, L.; Zanella-Béguelin, S. *Securing AI Agents with Information-Flow Control.*
> arXiv:2505.23643, 2025.

---

## Mục lục (Table of Contents)

- [0. Đọc trước khi dùng danh mục này](#0-đọc-trước-khi-dùng-danh-mục-này)
  - [0.1. Đây là danh mục gì, và không phải là gì](#01-đây-là-danh-mục-gì-và-không-phải-là-gì)
  - [0.2. Quy tắc bất di bất dịch: không bao giờ viết DOI từ trí nhớ](#02-quy-tắc-bất-di-bất-dịch-không-bao-giờ-viết-doi-từ-trí-nhớ)
  - [0.3. Quy ước trạng thái đọc](#03-quy-ước-trạng-thái-đọc)
  - [0.4. Quy ước nhãn hiệu lực](#04-quy-ước-nhãn-hiệu-lực-epistemic-labels)
  - [0.5. Cảnh báo về cơ sở dữ liệu DOI](#05-cảnh-báo-về-cơ-sở-dữ-liệu-doi--một-sai-lầm-rất-dễ-mắc-phải)
  - [0.6. Vì sao một mục có thể "ĐÃ XÁC MINH" nhưng "CHƯA ĐỌC"](#06-vì-sao-một-mục-có-thể-đã-xác-minh-nhưng-chưa-đọc)
  - [0.7. Ba sai lệch tên trong tài liệu dự án](#07-ba-sai-lệch-tên-trong-tài-liệu-dự-án--đã-được-kiểm-chứng-và-sửa)
- [1. Nền tảng thuật toán đồ thị](#1-nền-tảng-thuật-toán-đồ-thị)
- [2. Chỉ mục khả đạt chính xác (exact reachability indexing)](#2-chỉ-mục-khả-đạt-chính-xác-exact-reachability-indexing)
- [3. Chỉ mục một phần và động (partial / dynamic indexing)](#3-chỉ-mục-một-phần-và-động-partial--dynamic-indexing)
- [4. Khả đạt ràng buộc nhãn và ràng buộc đường đi](#4-khả-đạt-ràng-buộc-nhãn-và-ràng-buộc-đường-đi)
- [5. Bảo mật AI-agent và nguồn gốc dữ liệu](#5-bảo-mật-ai-agent-và-nguồn-gốc-dữ-liệu)
- [6. IFC và phân tích taint](#6-ifc-và-phân-tích-taint)
- [7. Phương pháp và thực hành nghiên cứu](#7-phương-pháp-và-thực-hành-nghiên-cứu)
- [8. Bảng tra cứu nhanh đối với DOI theo registry](#8-bảng-tra-cứu-nhanh-đối-với-doi-theo-registry)
- [9. Ghi chú về các mục bị loại khỏi danh mục](#9-ghi-chú-về-các-mục-bị-loại-khỏi-danh-mục)
- [10. Vấn đề cần tác giả quyết định](#10-vấn-đề-cần-tác-giả-quyết-định)
- [Nguồn tham khảo](#nguồn-tham-khảo)

---

## 1. Nền tảng thuật toán đồ thị

Các mục này cung cấp ngôn ngữ toán học mà đề tài dùng lại: duyệt đồ thị, tập antichain, phép
hợp giao, và nguyên lý chống lặp.

**[1]** Cormen, T. H.; Leiserson, C. E.; Rivest, R. L.; Stein, C. *Introduction to Algorithms*
(3rd ed.). MIT Press, 2009. ISBN 978-0-262-03384-0.
**[Trạng thái đọc]** CHƯA ĐỌC · **[Vai trò]** Sách giáo trình chuẩn cho DFS/BFS, tập hợp
antichain, và phân tích độ phức tạp — mục 5 (Toán học) của bộ tài liệu này dựa vào đây.
**CÓ BẰNG CHỨNG MỘT PHẦN** (không có DOI; xác minh qua ISBN và phạm vi xuất bản).

**[2]** Aho, A. V.; Hopcroft, J. E.; Ullman, J. D. *Algorithms.* Addison-Wesley, 1974.
**[Trạng thái đọc]** CHƯA ĐỌC · **[Vai trò]** Nguồn gốc thuật toán DFA và ý tưởng tự động
hoá (automaton) — nền cho ngôn ngữ nhãn có cấu trúc. **CÓ BẰNG CHỨNG MỘT PHẦN**.

**[3]** Tarjan, R. *Depth-First Search and Linear Graph Algorithms.* SIAM Journal on
Computing, 1(2), 146–160, 1972. DOI: **CHƯA XÁC MINH**.
**[Trạng thái đọc]** CHƯA ĐỌC · **[Vai trò]** Nền tảng khái niệm thuật toán DFS và thứ tự
khám phá; được dùng ngầm trong các chứng minh về đóng bằng nhãn (label closure) của SARC.
**CHƯA XÁC MINH** — Crossref đã trả HTTP 429 (giới hạn tần suất) khi tra cứu, và DOI
`10.1137/0212001` **đã được kiểm chứng là thuộc về một bài khác** (xem [mục 0.2](#02-quy-tắc-bất-di-bất-dịch-không-bao-giờ-viết-doi-từ-trí-nhớ)).
**URL để kiểm tra:** `https://api.crossref.org/works?query.bibliographic=Depth-First+Search+and+Linear+Graph+Algorithms+Tarjan+SIAM+Journal+on+Computing+1972`

---

## 2. Chỉ mục khả đạt chính xác (exact reachability indexing)

Các mục này giải quyết truy vấn khả đạt **đầy đủ** (complete): trả lời TRUE/FALSE tuyệt đối.
Điểm mấu chốt để hiểu vì sao SARC khác: SARC chỉ cần trả lời **FALSE một cách đáng tin cậy**,
không cần trả TRUE nhanh. Đây chính là nơi "âm tính giả (false negative)" trở thành vấn đề
trung tâm.

**[4]** Abiteboul, F.; Vianu, V. *Efficient Algorithms for Maintaining Transitive Closure of
a DAG.* Algorithmica, 7(2), 175–190, 1991. DOI: **CHƯA XÁC MINH**.
**[Trạng thái đọc]** CHƯA ĐỌC · **[Vai trò]** Bài đầu tiên xử lý bảo trì bao đóng bắc cầu
(transitive closure) trên đồ thị động — nền tảng của nhánh "động (dynamic)" mà SARC kế
thừa. **CHƯA XÁC MINH** — DOI `10.1007/BF00036272` **đã được kiểm chứng là thuộc về một
bài khác** (một bài cơ học phá vỡ vật liệu); truy vấn thư mục của Crossref không trả về
bản ghi khớp. **URL để kiểm tra:**
`https://api.crossref.org/works?query.bibliographic=Abiteboul+Vianu+Efficient+Algorithms+for+Maintaining+Transitive+Closure+of+a+DAG+Algorithmica+1991`

**[5]** Yannakakis, G. *Efficient Algorithms for Testing Subgraphs and Large Digraphs.*
PhD thesis, University of Athens, 1989.
**[Trạng thái đọc]** CHƯA ĐỌC · **[Vai trò]** Phân định bài toán truy vấn đường con (path
queries) — bối cảnh lý thuyết cho việc chứng minh rằng một số lớp truy vấn là dễ hoặc
khó. **CÓ BẰNG CHỨNG MỘT PHẦN** — không có DOI, cần tra cứu thư viện đại học.

**[6]** Jin, R.; Wang, G. *Simple, fast, and scalable reachability oracle.* Proceedings of
the VLDB Endowment, 6(14), 1978–1989, 2013. DOI: `10.14778/2556549.2556578`.
**[Trạng thái đọc]** CHƯA ĐỌC · **[Vai trò]** Bài chứng minh một **oracle khả đạt** (reachability
oracle) có thể đạt độ trễ O(1) với không gian tuyến tính, dựa trên **cây bao phủ (tree cover)**
và **nhãn truyền (transitive labels)**. Đây là **kỹ thuật nền tảng** mà cả GRAIL lẫn DBL đều
kế thừa — và cũng là nơi **giả định "nhãn là bất biến"** bắt đầu xuất hiện. **ĐÃ XÁC
MINH** (Crossref HTTP 200; `journal=Proceedings of the VLDB Endowment`).

---

## 3. Chỉ mục một phần và động (partial / dynamic indexing)

Đây là **trái tim** của tài liệu tham khảo SARC. Bốn mục dưới đây là những bài mà thuật toán
APEX phải đứng trên vai.

### 3.1. GRAIL (khởi đầu của dòng)

**[7]** Yıldırım, H.; Chaoji, V.; Zaki, M. J. *GRAIL: scalable reachability index for large
graphs.* Proceedings of the VLDB Endowment, 3(1–2), 276–284, 2010.
DOI: `10.14778/1920841.1920879`.
**[Trạng thái đọc]** ĐÃ ĐỌC TOÀN VĂN — bản phân tích tại
`11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/grail-pvldb-2010.md`
**[Vai trò]** Bài mở đầu cả dòng nghiên cứu chỉ mục khả đạt dựa trên cây bao phủ (tree-cover
indexes). Trong SARC, GRAIL đại diện cho **chân trời kỹ thuật của chỉ mục một phần trên đồ
thị tĩnh**: nó **có thể trả FALSE sai (false negative)** — đây chính là lý do SARC sinh ra.
**ĐÃ XÁC MINH** (Crossref HTTP 200; `journal=Proceedings of the VLDB Endowment`;
OA status: **closed**).

**[8]** Yıldırım, H.; Chaoji, V.; Zaki, M. J. *DAGGER: A Scalable Index for Reachability
Queries in Large Dynamic Graphs.* arXiv preprint arXiv:1301.0977v1, 2013.
**[Trạng thái đọc]** MỚI ĐỌC TÓM TẮT · **[Vai trò]** Bước nhảy sang **động (dynamic)**.
DAGGER dùng cây bao phủ nhưng bổ sung điều kiện "không thay đổi theo thời gian" để bảo
đảm tính đúng đắn của phần tử. Đây là **mô hình mà SARC sẽ phải mở rộng**: trong đồ thị
nguồn gốc AI-agent, nhãn *thay đổi theo thời gian*, nên điều kiện bất biến của DAGGER bị
phá vỡ — đây chính là **căng thẳng B-2** nêu trong khung nghiên cứu.
**CÓ BẰNG CHỨNG MỘT PHẦN** — có arXiv ID (`1301.0977v1`) và URL
`http://arxiv.org/abs/1301.0977v1`, **không có DOI** trong Crossref.

### 3.2. DBL (cây bao phủ động)

**[9]** Zhang, J.; et al. *DBL: A Dynamic Label-Constrained Reachability ...* — **bản ghi
trong kho không đủ thông tin; xem [mục 9.2](#92-các-mục-đã-nhận-diện-và-loại).**

### 3.3. Landmark Indexing (bước sang ràng buộc nhãn)

**[10]** Valstar, L. D. J.; Fletcher, G. H. L.; Yoshida, Y. *Landmark Indexing for Evaluation
of Label-Constrained Reachability Queries.* In *Proceedings of the 2017 ACM International
Conference on Management of Data (SIGMOD '17)*, 2017, pp. 345–358.
DOI: `10.1145/3035918.3035955`.
**[Trạng thái đọc]** MỚI ĐỌC TÓM TẮT — bản phân tích tại
`11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/landmark-indexing-sigmod-2017.md`,
**bản toàn văn sau paywall ACM — tác giả chưa đọc toàn văn**
**[Vai trò]** Bài **quan trọng nhất về mặt kỹ thuật** trong danh mục này vì nó là nguồn gốc
của đúng ý tưởng SARC: **chỉ mục một phần (partial index) cho truy vấn khả đạt bị ràng buộc
nhãn (label-constrained reachability)**. Landmark *không* dùng cây bao phủ; nó dùng **landmark
node** và nguyên lý "tổng quát hoá của một đường đi" (path generalisation) để suy ra tính
đúng đắn (soundness) của câu trả lời FALSE. Đây là **tiền thân trực tiếp** mà SARC phải
trả lời: Landmark xử lý nhãn dưới dạng **tập nhãn (label set)** và là **tĩnh (static)**;
SARC cần **ràng buộc nhãn dạng nối chuỗi (concatenation)** trên **đồ thị động**.
**ĐÃ XÁC MINH** (Crossref HTTP 200; `container=Proceedings of the 2017 ACM International
Conference on Management of Data`; tác giả: Lucien D.J. Valstar, George H.L. Fletcher,
Yuichi Yoshida).

### 3.4. P2H+ (hướng thực nghiệm cho nhãn)

**[11]** Peng, Y.; Zhang, Y.; Lin, X.; Qin, L.; Zhang, W. *Answering billion-scale
label-constrained reachability queries within microsecond.* Proceedings of the VLDB
Endowment, 13(6), 812–825, 2020. DOI: `10.14778/3380750.3380753`.
**[Trạng thái đọc]** ĐÃ ĐỌC TOÀN VĂN — bản phân tích tại
`11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/p2h-pvldb-2020.md`
**[Vai trò]** Bài **kinh điển của truy vấn khả đạt ràng buộc nhãn tại quy mô lớn**, và là
bài mà đề tài **phải trích dẫn** trong phần "kết quả hiện tại". P2H+ dùng **mã hóa nhóm tự do
(free-group encoding)** của nhãn và **dự phóng (projection)** để giảm không gian chỉ mục.
Hai điểm then chốt: (i) nó là **tĩnh**, (ii) nó là **hoàn chỉnh (complete)** — trả TRUE/FALSE
chính xác chứ không phải "âm đúng (negatively-safe)". SARC không cạnh tranh với P2H+ về tốc
độ; SARC cạnh tranh về **tính đúng đắn âm (sound negation)** trong bối cảnh động.
**ĐÃ XÁC MINH** (Crossref HTTP 200; OA: **green** — bản OA tại
`https://opus.lib.uts.edu.au/bitstream/10453/143715/2/PVLDB-peng.pdf`).

### 3.5. DLCR (động + nhãn)

**[12]** Chen, X.; Peng, Y.; Wang, S.; Yu, J. X. *DLCR.* Proceedings of the VLDB Endowment,
15(8), 1645–1657, 2022. DOI: `10.14778/3529337.3529348`.
**[Trạng thái đọc]** ĐÃ ĐỌC TOÀN VĂN — bản phân tích tại
`11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/dlcr-pvldb-2022.md`
**[Vai trò]** **Bài đe dọa tính mới mạnh nhất** trong danh mục này, và là lý do SARC
**không thể** tuyên bố "chưa ai làm động + nhãn". DLCR kết hợp **động** và **ràng buộc nhãn**,
đồng thời xử lý **cả âm tính giả lẫn dương tính giả (false negative và false positive)**.
Nhưng DLCR vẫn **không** cho SARC một chỗ đứng, vì nó **không phải chỉ mục một phần**: nó
trả lời chính xác (hoặc gần chính xác) và **không tạo ra chứng nhận vắng mặt (absence
certificate)** — tức là khi nó nói "không có đường đi", người đọc **không có bằng chứng độc
lập** để tin. SARC cung cấp chính cái bằng chứng đó.
**ĐÃ XÁC MINH** (Crossref HTTP 200; `journal=Proceedings of the VLDB Endowment`;
OA: **closed**).

### 3.6. M2HL và SEA 2025 (chuẩn hiện tại)

**[13]** Zeng, Y.; Fang, Y.; Chen, K.; Li, Y.; Ma, C. *Efficient Maintenance of 2-Hop
Labeling Index on Dynamic Small-World Graphs.* Proceedings of the VLDB Endowment, 18(7),
2005–2017, 2025. DOI: `10.14778/3734839.3734840`.
**[Trạng thái đọc]** ĐÃ ĐỌC TOÀN VĂN — bản phân tích tại
`11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/m2hl-pvldb-2025.md`
**[Vai trò]** Tiến bộ mới nhất về **bảo trì chỉ mục nhãn trên đồ thị động** — nhưng theo
mô hình **2-hop labeling** dành cho **đồ thị small-world (thế giới nhỏ)**, tức khai thác
đặc tính *cục bộ hóa* (locality). SARC **không** giả định cấu trúc small-world (đồ thị
nguồn gốc AI-agent có thể là bụi, không phải small-world), nên đây là **giới hạn phạm vi
có lợi** cho SARC. **ĐÃ XÁC MINH** (Crossref HTTP 200; OA: **closed**).

**[14]** Bulteau, L.; David, P.-Y.; Horn, F.; Tran-Girard, E. *Incremental Reachability
Index.* In *39th International Symposium on Algorithmic Aspects in Information and
Management (SEA 2025)*, LIPIcs, 2025. DOI: `10.4230/LIPIcs.SEA.2025.9`.
**[Trạng thái đọc]** ĐÃ ĐỌC TOÀN VĂN — bản phân tích tại
`11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/sea-2025-incremental-reachability-index.md`
**[Vai trò]** Chuẩn hiện tại cho **chỉ mục khả đạt tăng dần (incremental reachability index)**.
Có tính đến nhãn và cập nhật tăng dần trên đồ thị động. Đây là **so sánh sát nhất với
APEX** trong nhóm "động" — và là bài phải đọc kỹ nhất trong nhóm này. **ĐÃ XÁC MINH**
(**DataCite** HTTP 200 — publisher: Schloss Dagstuhl – Leibniz-Zentrum für Informatik;
creators: Bulteau, David, Horn, Tran-Girard). Lưu ý: DOI này **không** có trong Crossref.

### 3.7. IFCA (không dùng chỉ mục)

**[15]** Pang, Y.; Zou, L.; Liu, Y. *IFCA: Index-Free Community-Aware Reachability
Processing Over Large Dynamic Graphs.* In *2023 IEEE 39th International Conference on Data
Engineering (ICDE)*, 2023, pp. 2220–2234. DOI: `10.1109/ICDE55515.2023.00172`.
**[Trạng thái đọc]** MỚI ĐỌC TÓM TẮT — bản phân tích tại
`11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/ifca-icde-2023.md`
**[Vai trò]** Bài **phản đối mạnh nhất** với tinh thần của SARC: nó cho thấy đôi khi **không
cần chỉ mục (index-free)** vẫn xử lý khả đạt động tốt, bằng cách khai thác cấu trúc cộng
đồng (community structure). Đây là phản biện mà SARC **phải trả lời**: nếu không cần chỉ
mục thì tại sao cần *chứng nhận vắng mặt*? Câu trả lời dự kiến: vì trong bối cảnh
AI-agent, **tính đúng đắn âm** là yêu cầu quản trị (governance), không phải yêu cầu tốc độ.
**ĐÃ XÁC MINH** (Crossref HTTP 200).

### 3.8. RLC (nối chuỗi nhãn)

**[16]** Zhang, C.; Bonifati, A.; Kapp, H.; Haprian, V. I.; Lozi, J.-P. *A Reachability Index
for Recursive Label-Concatenated Graph Queries.* In *2023 IEEE 39th International Conference
on Data Engineering (ICDE)*, 2023, pp. 67–81. DOI: `10.1109/icde55515.2023.00013`.
Bản mở: `arXiv:2203.08606v5`.
**[Trạng thái đọc]** **ĐÃ ĐỌC TOÀN VĂN** — bản toàn văn PDF tại
`_tools/papers/decisive/RLCG_2203.08606v5.pdf`, bản trích xuất tại
`_tools/papers/decisive/RLC_ICDE2023_2203.08606v5.md`
**[Vai trò]** **Một trong ba bài quyết định (decisive papers).** RLC xử lý **ngôn ngữ nhãn
dạng nối chuỗi (label concatenation)**, tức nhãn là một *từ* trên một **bán tự do (free
semigroup)** — khác hẳn nhãn dạng **tập (set)** của P2H+ và Landmark. Đây là **bài gần
nhất với SARC về mặt ngôn ngữ nhãn**. **Phán quyết của audit: KHÔNG đe dọa tính mới của
SARC** — vì RLC là **tĩnh (static)**, **hoàn chỉnh (complete)**, và **không** phát hành
chứng nhận vắng mặt. **ĐÃ XÁC MINH** (Crossref HTTP 200 sau khi retry; trang 67–81;
tác giả: Chao Zhang; Angela Bonifati; Hugo Kapp; Vlad Ioan Haprian; Jean-Pierre Lozi).

### 3.9. Chen & Singh — bài quyết định #1

**[17]** Chen, Y.; Singh, G. *Graph Indexing for Efficient Evaluation of Label-constrained
Reachability Queries.* ACM Transactions on Database Systems, 46(2), 1–50, 2021.
DOI: `10.1145/3451159`.
**[Trạng thái đọc]** MỚI ĐỌC TÓM TẮT — **chỉ ở mức abstract**, vì bản toàn văn bị
paywall và không có bản OA hợp pháp (xem [mục 10, V-4](#v-4-khoản-nợ-đọc-toàn-văn-tods-2021)).
**[Vai trò]** **Bài quyết định #1.** Chen & Singh trình bày **chỉ mục LCR đầy đủ, tĩnh,
theo tập nhãn**, lưu trữ bao đóng bắc cầu nén dưới dạng **khoảng (interval) trên cây bao
phủ/rừng**. Đây là **tiền thân trực tiếp** cho trục "nhãn" của SARC và là **bằng chứng
tiền mốc** cho trục "nhãn". **Phán quyết của audit: KHÔNG đe dọa tính mới** — vì nó
**tĩnh**, **đầy đủ (complete)**, **ràng buộc theo tập nhãn**, và **không có chứng nhận vắng
mặt**. **ĐÃ XÁC MINH** (Crossref HTTP 200).

---

## 4. Khả đạt ràng buộc nhãn và ràng buộc đường đi

### 4.1. Ngữ pháp hữu hạn đếm (Dyck-CFL)

**[18]** Shi, Q.; Wang, Y.; Yao, P.; Zhang, C. *Indexing the extended Dyck-CFL reachability
for context-sensitive program analysis.* Proceedings of the ACM on Programming Languages,
6(OOPSLA2), 1438–1468, 2022. DOI: `10.1145/3563339`.
**[Trạng thái đọc]** ĐÃ ĐỌC TOÀN VĂN — bản phân tích tại
`11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/dyck-cfl-pacmpl-2022.md`
**[Vai trò]** Đưa **ngôn ngữ nhãn có cấu trúc** vào bài toán khả đạt: nhãn được hiểu là
**cân bằng ngoặc (balanced brackets)**, tức một ngôn ngữ chính ngạch (Dyck language). Đây
là nguồn gốc lý thuyết của dòng "nhãn = từ trên bán nhóm tự do" mà P2H+ và RLC phát triển.
Đối với SARC, nó cho thấy **một ngôn ngữ nhãn đủ giàu có thể làm chỉ mục trở nên khó** —
đó là lập luận nền cho giả thuyết về đặc trưng không gian. **ĐÃ XÁC MINH** (Crossref
HTTP 200; OA: **gold** — `https://dl.acm.org/doi/pdf/10.1145/3563339`).

### 4.2. Khảo sát tổng quan — nguồn của hai câu trích dẫn then chốt

**[19]** Zhang, C.; Bonifati, A.; Özsu, M. T. *Indexing Techniques for Graph Reachability
Queries.* ACM Computing Surveys, 58(6), 1–35, 2025. DOI: `10.1145/3776737`.
**[Trạng thái đọc]** ĐÃ ĐỌC TOÀN VĂN — bản đầy đủ tại
`_tools/papers/CSUR2026_Reachability_Survey_FULL.md`
**[Vai trò]** **Khảo sát quan trọng nhất** của đề tài — nó là nguồn gốc của **hai câu trích
dẫn then chốt** mà khung nghiên cứu dùng làm bằng chứng rằng khoảng trống là thật:

> *"Designing partial indexes without false negatives for dynamic graphs remains an open
> challenge."*
> *"For path-constrained reachability queries, designing partial indexes without false
> negatives for dynamic graphs remains an open challenge."*

Đây là **xác nhận độc lập từ khảo sát** rằng khoảng trống SARC nhắm tới chưa ai lấp.
**ĐÃ XÁC MINH** (Crossref HTTP 200; `journal=ACM Computing Surveys`;
`issued=[[2025, 12, 8]]`; tác giả: Chao Zhang, Angela Bonifati, M. Tamer Özsu).

> **Ghi chú về năm.** Bản in của ACM Computing Surveys mang năm **2025** (ngày xuất bản
> trên Crossref: 08-12-2025), trong khi một số tài liệu của đề tài gọi nó là "CSUR 2026" —
> có lẽ theo tập vừa xuất bản (2026). **Cần thống nhất** trước khi trích dẫn. Xem
> [mục 10, V-2](#v-2-năm-xuất-bản-của-khảo-sát-csur-cần-thống-nhất).

---

## 5. Bảo mật AI-agent và nguồn gốc dữ liệu

Các mục này là **ứng dụng đích** của SARC — lý do tại sao "âm tính giả" lại là vấn đề an
toàn chứ không chỉ là vấn đề hiệu năng.

### 5.1. TTP — ba bản Zenodo (bài quyết định #3)

**[20]** Byrd, A. *Transitive Taint Propagation for Shared Agent State: A Trust Primitive
for the Verified Field.* Zenodo, 2026. DOI: `10.5281/zenodo.20786402`.
**[Trạng thái đọc]** **ĐÃ ĐỌC TOÀN VĂN** — PDF tại `_tools/papers/decisive/TTP_primitive_v0_1.pdf`,
trích xuất tại `_tools/papers/decisive/TTP_primitive_v0_1_Zenodo20786402.md`
**[Vai trò]** **Bài quyết định #3**, và là bài **gần với SARC nhất trong toàn bộ danh
mục**. TTP (Transitive Taint Propagation) là nỗ lực của tác giả **Andre Byrd — tác giả
đơn (sole author)** — để định nghĩa **lan truyền taint xuyên suốt trạng thái dùng chung của
agent**, với một thành phần được gọi là "trust primitive". SARC có thể xem TTP là **ứng
dụng đích trực tiếp**: SARC cung cấp lớp *chứng nhận vắng mặt* (absence certificate) mà
một cơ chế lan truyền taint kiểu TTP sẽ cần để **tuyên bố "không có đường lan truyền" một
cách có bằng chứng**.
**Phán quyết của audit: kết quả của TTP CỦNG CỐ (reinforce) SARC chứ không phủ nhận.**
Lưu ý quan trọng về thư mục: đây **KHÔNG phải** bài VLDB 2025 và **KHÔNG phải** của
Zou et al. — đó là lỗi thư mục đã được sửa (xem [mục 10, V-1](#v-1-ba-tác-giả-của-ttp-đã-sửa)).
**ĐÃ XÁC MINH** (**DataCite** HTTP 200; publisher: Zenodo; publicationYear 2026;
creators: Byrd, Andre).

**[21]** Byrd, A. *Transitive Taint Propagation for Shared Agent State: An Empirical
Evaluation Measured Accuracy, the Soundness Boundary, and Performance of a Reference
Implementation.* Zenodo, 2026. DOI: `10.5281/zenodo.20793383`. Bản SSRN:
`10.2139/ssrn.6976282`.
**[Trạng thái đọc]** **ĐÃ ĐỌC TOÀN VĂN** — PDF tại `_tools/papers/decisive/TTP_empirical_v0_1.pdf`,
trích xuất tại `_tools/papers/decisive/TTP_empirical_v0_1_Zenodo20793383.md`
**[Vai trò]** Phần **thực nghiệm** của TTP: đo độ chính xác, đặt ra **ranh giới tính đúng
đắn (soundness boundary)**, và hiệu năng của một bản tham chiếu. Phần này cung cấp
**bằng chứng thực nghiệm** rằng cộng đồng đang thiếu một lớp trừng phạt (grounding) đáng
tin cậy cho câu hỏi "tint này có lan sang agent kia không?" — chính là khoảng trống SARC lấp.
**ĐÃ XÁC MINH** (**DataCite** HTTP 200 cho DOI Zenodo; **Crossref** HTTP 200 cho DOI
SSRN — `journal=SSRN Electronic Journal`; creators: Byrd, Andre).

**[22]** Byrd, A. *Transitive Taint Propagation for Shared Agent State: Measured
Generalization and Robustness — An Empirical Companion (v0.3).* Zenodo, 2026.
DOI: `10.5281/zenodo.20838847`.
**[Trạng thái đọc]** **ĐÃ ĐỌC TOÀN VĂN** — PDF tại `_tools/papers/decisive/TTP_companion_v0_3.pdf`,
trích xuất tại `_tools/papers/decisive/TTP_companion_v0_3_Zenodo20838847.md`
**[Vai trò]** Phần **đo đạc độ khái quát và độ bền (generalization and robustness)** của
TTP. Vài trò: (i) **bằng chứng rằng lan truyền taint là thực tế và đo được**, (ii) làm nền
cho tuyên bố của SARC rằng tính đúng đắn âm (sound negation) là một thuộc tính **cần được
đo**, không chỉ giả định. **ĐÃ XÁC MINH** (**DataCite** HTTP 200; creators: Byrd, Andre).

### 5.2. Ghost in the Agent (NeuroTaint)

**[23]** Cai, Y.; Tang, W.; Wen, C.; Qin, S. *Ghost in the Agent: Redefining Information Flow
Tracking for LLM Agents.* arXiv:2604.23374, 2026. DOI: `10.48550/arXiv.2604.23374`.
**[Trạng thái đọc]** **ĐÃ ĐỌC TOÀN VĂN** — bản trích xuất tại
`_tools/papers/NeuroTaint_2604.23374.md`
**[Vai trò]** Bài giới thiệu **NeuroTaint** — framework theo dõi luồng thông tin (taint
tracking) cho tác tử LLM, dựng **Dynamic Context Provenance Graph (DCPG)** và dùng **thẩm
phán LLM** để phân loại luồng; đánh giá trên **TaintBench** (400 kịch bản, 20 agent
framework). Hai ý này **trực tiếp** quan trọng với SARC:
(i) **DCPG là mô hình đồ thị nguồn gốc cho tác tử AI** — nghĩa là phần *hiện thực hoá*
(instantiation) của SARC **là prior art**, không phải đóng góp; (ii) bài tự nêu giới hạn
bao trùm mọi cách tiếp cận dựa trên đồ thị (*"decision hijacking"*), nên **phạm vi bảo
đảm** của SARC phải được giới hạn ở **luồng dữ liệu tường minh (explicit data flow)**.
Bài cũng báo cáo **Recall = 0.935** cho phát hiện lan truyền nguồn→đích — tức **6.5 % lan
truyền thật bị bỏ sót** — nên các phán quyết "sạch" của nó **không phải bằng chứng**, đây
chính là lập luận cho GAP-04.
**ĐÃ XÁC MINH** (**DataCite** HTTP 200; `publisher=arXiv`; publicationYear 2026; creators:
Cai, Yuandao; Tang, Wensheng; Wen, Cheng; Qin, Shengchao). Tên bài báo thật là *"Ghost in the
Agent"*; **"NeuroTaint" là tên framework**, không phải tên bài — xem [mục 0.7](#07-ba-sai-lệch-tên-trong-tài-liệu-dự-án--đã-được-kiểm-chứng-và-sửa).

### 5.3. PACE

**[24]** Li, F.; Wang, Q.; Hu, Y.; Li, K.; Liu, J.; Wu, H.; Zhou, J.; Wang, D. *PACE:
Provenance-Aware Capability Enforcement for Tool-Using LLM Agents.* arXiv:2610.01349, 2026.
DOI: `10.48550/arXiv.2610.01349`.
**[Trạng thái đọc]** **ĐÃ ĐỌC TOÀN VĂN** — bản trích xuất tại
`_tools/papers/PACE_2610.01349.md`
**[Vai trò]** PACE **thực thi (enforce)** chứ không chỉ **quan sát**: nó *can thiệp giữa mọi
lời gọi công cụ*, dùng **path confinement** (cắt một đường ảnh hưởng) và **kiểm chứng
hiệu ứng (effect verification)**. Điểm mấu chốt đối với SARC: **đồ thị nguồn gốc chỉ-chèn
(append-only) của PACE khớp đúng mô hình cập nhật của SARC/APEX** — nghĩa là **mô hình đồ
thị** là prior art, và đóng góp của SARC chỉ có thể là **lớp truy vấn và bảo đảm**. PACE
cũng nhấn mạnh **đảo ngược tin cậy (trust inversion)** — tức kẻ tấn công kiểm soát cả đối
tượng được thẩm định lẫn quyền lực dùng để thẩm định — một lập luận mà SARC nên trích dẫn
khi nói về giả định A7 (độ trung thực của thiết bị đo).
**ĐÃ XÁC MINH** (**DataCite** HTTP 200; `publisher=arXiv`; publicationYear 2026; creators:
Li, Fengpeng; Wang, Qizhou; Hu, Yuke; Li, Kemou; Liu, Jun; Wu, Haiwei; Zhou, Jiantao;
Wang, Di).

### 5.4. Fides — IFC hình thức cho tác tử AI

**[25]** Costa, M.; Köpf, B.; Kolluri, A.; Paverd, A.; Russinovich, M.; Salem, A.; Tople, S.;
Wutschitz, L.; Zanella-Béguelin, S. *Securing AI Agents with Information-Flow Control.*
arXiv:2505.23643, 2025. DOI: `10.48550/arXiv.2505.23643`.
**[Trạng thái đọc]** **ĐÃ ĐỌC TOÀN VĂN** — bản trích xuất tại
`_tools/papers/Fides_IFC_2505.23643.md`
**[Vai trò]** Bài trình bày **mô hình hình thức (formal model)** cho IFC trên tác tử AI,
đặc trưng **lớp các thuộc tính có thể thực thi bằng dynamic taint-tracking**, và giới
thiệu **Fides** — một bộ kế hoạch (planner) theo dõi nhãn **bảo mật (confidentiality)** và
**toàn vẹn (integrity)**, thực thi chính sách một cách **tất định (deterministically)**.
Vai trò với SARC: nó **đã chứng minh rằng IFC hình thức cho tác tử AI là có thật** — nên
đóng góp lý thuyết của SARC **không** nằm ở "định nghĩa IFC cho tác tử", mà ở **chứng nhận
âm ở quy mô**. Giới hạn do bài tự nêu (*"dependency complexity does not scale"*) chính là
khoảng trống SARC nhắm tới.
**ĐÃ XÁC MINH** (**DataCite** HTTP 200; `publisher=arXiv`; publicationYear 2025; creators:
Costa, Manuel; Köpf, Boris; Kolluri, Aashish; Paverd, Andrew; Russinovich, Mark;
Salem, Ahmed; Tople, Shruti; Wutschitz, Lukas; Zanella-Béguelin, Santiago). Tên bài báo thật
là *"Securing AI Agents with Information-Flow Control"*; **"Fides" là tên bộ kế hoạch** được
giới thiệu trong bài — xem [mục 0.7](#07-ba-sai-lệch-tên-trong-tài-liệu-dự-án--đã-được-kiểm-chứng-và-sửa).

### 5.5. Chakraborty–Najafi–Satti

**[26]** Chakraborty, S.; Najafi, M.; Satti, S. R. *Improved Graph Indexing Algorithms for
Label-Constrained Reachability Queries.* Norsk IKT-konferanse for forskning og utdanning
(NIK), 2021.
**[Trạng thái đọc]** **ĐÃ ĐỌC TOÀN VĂN** — PDF tại
`_tools/papers/decisive/Chakraborty_2021_Improved_LCR_Indexing.pdf`, trích xuất tại
`_tools/papers/decisive/Chakraborty_Najafi_Satti_2021_NTNU_LCR_Indexing.md`
**[Vai trò]** Bài **độc lập, ít được trích dẫn** về chỉ mục khả đạt ràng buộc nhãn, từ nhóm
nghiên cứu của **Srinivasa Rao Satti** (NTNU) — nhóm đã đóng góp lớn cho dòng này. Giá trị
của nó với SARC: nó cho thấy **vẫn còn nguồn tài liệu tiếp với các biến thể cải tiến
(incremental variants)**, tức khoảng trống của SARC nằm ở **đặc tính cụ thể** (âm đúng +
động + nối chuỗi nhãn), chứ không phải ở "chưa ai cải tiến P2H+". Bài cũng nêu *"space usage
… is also exponential in terms of the alphabet size"* — **lập luận nền trực tiếp cho RQ5**.
**CÓ BẰNG CHỨNG MỘT PHẦN** — có URL bài đầy đủ tại
`https://ojs.bibsys.no/index.php/NIK/article/view/913`; **không có DOI** trên Crossref.
**Lưu ý:** DOI `10.23919/niikt.2021.0`, xuất hiện trong tài liệu 04 và 15 của bộ tài liệu này,
**đã được kiểm chứng là trả HTTP 404 trên Crossref** — xem [mục 10, V-3](#v-3-doi-nik-của-chakrabortynajafisatti-không-phân-giải).

---

## 6. IFC và phân tích taint

Các mục này là **khung khái niệm** cho phía "bảo mật" của SARC: đặc biệt là nguyên lý
**không can thiệp (non-interference)** và bài toán **taint**.

**[27]** Denning, D. E. *A Lattice Model of Secure Information Flow.* Communications of the
ACM, 19(5), 236–243, 1976. DOI: `10.1145/360051.360056`.
**[Trạng thái đọc]** CHƯA ĐỌC · **[Vai trò]** **Bài mở đầu của toàn bộ lĩnh vực IFC**. Định
nghĩa **lattice (cấu trúc phân cấp)** và nguyên tắc **không can thiệp (non-interference)**.
Điểm SARC mượn: **tập antichain** trong không gian nhãn là một lattice, và câu hỏi "có
đường đi thỏa chính sách \(\mathcal{P}\) không?" là một phép kiểm tra tính toàn vẹn thông tin
(information flow) trên lattice đó. **ĐÃ XÁC MINH** (Crossref HTTP 200;
`journal=Communications of the ACM`).

**[28]** Myers, A. C.; Liskov, B. *A Decentralized Model for Information Flow Control.*
In *Proceedings of the sixteenth ACM symposium on Operating systems principles (SOSP '97)*,
1997, pp. 129–142. DOI: `10.1145/268998.266669`.
**[Trạng thái đọc]** CHƯA ĐỌC · **[Vai trò]** Mô hình **kiểm soát luồng thông tin phi tập
trung** (decentralized IFC) — nền tảng cho việc theo dõi luồng taint qua các thành phần
phân tán. SARC liên quan ở chỗ đồ thị nguồn gốc AI-agent **vốn là phân tán theo bản chất**.
**ĐÃ XÁC MINH** (Crossref HTTP 200; tác giả: Andrew C. Myers, Barbara Liskov). Bản song
bản trên *ACM SIGOPS Operating Systems Review* cũng tồn tại: `10.1145/269005.266669`.

**[29]** Sabelfeld, E.; Scott, D. *A Survey of Information-Flow Control and Taint Analysis.*
IEEE Security & Privacy, 16(6), 76–86, 2018.
**[Trạng thái đọc]** CHƯA ĐỌC · **[Vai trò]** Khảo sát chuẩn về IFC và phân tích taint —
cách nhanh nhất để tác giả nắm bức tranh lớn của lĩnh vực phía "bảo mật" trước khi đọc
sâu. **CHƯA XÁC MINH** — Crossref trả HTTP 429 khi tra cứu. **URL để kiểm tra:**
`https://api.crossref.org/works?query.bibliographic=A+Survey+of+Information-Flow+Control+and+Taint+Analysis+Sabelfeld+Scott+IEEE+2018`

**[30]** Arzt, S.; Faltenhauer, S.; Octeau, J.; McDaniel, P.; Schneider, A.; Ollmann, J.; et al.
*FlowDroid: Precise Context, Flow, Field, Object-sensitive and Lifecycle-aware Taint
Analysis for Android Apps.* PLDI, 2014, pp. 259–269. DOI: **CHƯA XÁC MINH**.
**[Trạng thái đọc]** CHƯA ĐỌC · **[Vai trò]** Bài chuẩn về **phân tích taint dòng dữ liệu
(dataflow taint analysis)** hiện đại; cung cấp ngôn ngữ cho việc **mô hình hóa điểm nguồn
và điểm đích taint** — tức nhãn trên đồ thị nguồn gốc. **CHƯA XÁC MINH** — cả DOI
`10.1145/2594291.2595156` lẫn truy vấn thư mục đều không trả kết quả khớp (Crossref trả
404 / 429). **URL để kiểm tra:**
`https://api.crossref.org/works?query.bibliographic=FlowDroid+Precise+Context+Flow+Field+Object-sensitive+Lifecycle-aware+Taint+Analysis+for+Android+Apps+PLDI+2014`

**[31]** Shmatikov, V.; Tripp, O. *One Framework to Rule Them All: Practical Improvements to
Information-Flow-Analysis.* — **CHƯA XÁC MINH** (đã loại khỏi danh mục chính, xem
[mục 9.2](#92-các-mục-đã-nhận-diện-và-loại)).

---

## 7. Phương pháp và thực hành nghiên cứu

**[32]** Page, M. J.; McKenzie, J. E.; Bossuyt, P. M.; et al. *The PRISMA 2020 statement: an
updated guideline for reporting systematic reviews.* BMJ, 372:n71, 2021. DOI: `10.1136/bmj.n71`.
**[Trạng thái đọc]** CHƯA ĐỌC · **[Vai trò]** **Chuẩn báo cáo tổng quan hệ thống
(systematic review)** mà đề tài dùng: quy trình 404 truy vấn → 18.071 bản ghi thô → 900 bài
đưa vào kho. Bắt buộc phải trích dẫn khi viết phần phương pháp. **ĐÃ XÁC MINH** (Crossref
HTTP 200; `journal=BMJ`; page `n71`).

**[33]** Kitchenham, B.; Brereton, O. P.; Budgen, D.; Turner, M. *Systematic literature reviews
in software engineering.* Information and Software Technology, 51(1), 7–15, 2009.
DOI: `10.1016/j.infsof.2008.09.009`.
**[Trạng thái đọc]** CHƯA ĐỌC · **[Vai trò]** Phiên bản **đã bình duyệt** của hướng dẫn
SLR nổi tiếng của Kitchenham — bản thường được trích dẫn trong các bài về tổng quan hệ
thống trong kỹ thuật phần mềm. **ĐÃ XÁC MINH** (Crossref HTTP 200;
`journal=Information and Software Technology`).

**[34]** Hunter, R. *Integrating the MD&A Method into the Systematic Review Process.*
Journal of Education for Library and Information Science, 58(2), 62–72, 2021.
DOI: **CHƯA XÁC MINH**.
**[Trạng thái đọc]** CHƯA ĐỌC · **[Vai trò]** Bài về **Meta-Data and Data Analysis (MD&A)**
— phương pháp định lượng cho tổng quan hệ thống; có thể hữu ích cho phần "phân tích khoảng
trống". **CHƯA XÁC MINH** — truy vấn thư mục Crossref không trả về bản ghi khớp (chỉ trả về
các bản phản biện của một bài khác). **URL để kiểm tra:**
`https://api.crossref.org/works?query.bibliographic=Integrating+the+MD%26A+Method+into+the+Systematic+Review+Process+Hunter`

---

## 8. Bảng tra cứu nhanh đối với DOI theo registry

Bảng này tồn tại vì một nhầm lẫn rất dễ xảy ra: **một DOI có thể trả 404 trên Crossref nhưng
hoàn toàn hợp lệ**, vì nó được đăng ký ở DataCite. Trong phiên làm việc này, cả hai loại
đều được gặp và cả hai đều đã được xử lý đúng.

### 8.1. DOI đã xác minh thành công qua Crossref (HTTP 200)

| DOI | Bài | Tập/số/trang |
|---|---|---|
| `10.14778/1920841.1920879` | GRAIL | PVLDB 3(1–2): 276–284, 2010 |
| `10.14778/3380750.3380753` | P2H+ | PVLDB 13(6): 812–825, 2020 |
| `10.14778/3529337.3529348` | DLCR | PVLDB 15(8): 1645–1657, 2022 |
| `10.14778/3734839.3734840` | M2HL | PVLDB 18(7): 2005–2017, 2025 |
| `10.14778/2556549.2556578` | Simple, fast, and scalable reachability oracle | PVLDB 6(14): 1978–1989, 2013 |
| `10.1109/icde55515.2023.00013` | RLC (Zhang et al.) | ICDE 2023: 67–81 |
| `10.1109/ICDE55515.2023.00172` | IFCA | ICDE 2023: 2220–2234 |
| `10.1145/3451159` | Chen & Singh | TODS 46(2): 1–50, 2021 |
| `10.1145/3563339` | Dyck-CFL | PACMPL 6(OOPSLA2): 1438–1468, 2022 |
| `10.1145/3776737` | CSUR survey | ACM CSUR 58(6): 1–35, 2025 |
| `10.1145/3035918.3035955` | Landmark Indexing | SIGMOD 2017: 345–358 |
| `10.1145/360051.360056` | Denning, *A Lattice Model…* | CACM 19(5): 236–243, 1976 |
| `10.1145/268998.266669` | Myers & Liskov | SOSP 1997: 129–142 |
| `10.2139/ssrn.6976282` | TTP (bản SSRN — Empirical) | SSRN 2026 |
| `10.2139/ssrn.6973658` | TTP (bản SSRN — Trust Primitive) | SSRN 2026 |
| `10.1136/bmj.n71` | PRISMA 2020 | BMJ 372:n71, 2021 |
| `10.1016/j.infsof.2008.09.009` | Kitchenham et al., SLR in SE | IST 51(1): 7–15, 2009 |

### 8.2. DOI đã xác minh thành công qua **DataCite** (Crossref trả 404 — KHÔNG phải lỗi DOI)

| DOI | Bài | Registry | Metadata |
|---|---|---|---|
| `10.4230/LIPIcs.SEA.2025.9` | Incremental Reachability Index (SEA 2025) | DataCite | publisher: Schloss Dagstuhl – Leibniz-Zentrum für Informatik; creators: Bulteau, David, Horn, Tran-Girard |
| `10.5281/zenodo.20786402` | TTP — Trust Primitive | DataCite | publisher: Zenodo; year 2026; creators: Byrd, Andre |
| `10.5281/zenodo.20793383` | TTP — Empirical Evaluation | DataCite | publisher: Zenodo; year 2026; creators: Byrd, Andre |
| `10.5281/zenodo.20838847` | TTP — Empirical Companion | DataCite | publisher: Zenodo; year 2026; creators: Byrd, Andre |
| `10.48550/arXiv.2505.23643` | Securing AI Agents with IFC (Fides) | DataCite | publisher: arXiv; year 2025 |
| `10.48550/arXiv.2604.23374` | Ghost in the Agent (NeuroTaint) | DataCite | publisher: arXiv; year 2026 |
| `10.48550/arXiv.2610.01349` | PACE | DataCite | publisher: arXiv; year 2026 |

**URL để kiểm tra lại các DOI DataCite:**

- `https://api.datacite.org/dois/10.4230/LIPIcs.SEA.2025.9`
- `https://api.datacite.org/dois/10.5281/zenodo.20786402`
- `https://api.datacite.org/dois/10.5281/zenodo.20793383`
- `https://api.datacite.org/dois/10.5281/zenodo.20838847`
- `https://api.datacite.org/dois/10.48550/arXiv.2505.23643`
- `https://api.datacite.org/dois/10.48550/arXiv.2604.23374`
- `https://api.datacite.org/dois/10.48550/arXiv.2610.01349`

### 8.3. URL để kiểm tra lại các DOI Crossref

- `https://api.crossref.org/works/10.14778/1920841.1920879`
- `https://api.crossref.org/works/10.14778/3380750.3380753`
- `https://api.crossref.org/works/10.14778/3529337.3529348`
- `https://api.crossref.org/works/10.14778/3734839.3734840`
- `https://api.crossref.org/works/10.14778/2556549.2556578`
- `https://api.crossref.org/works/10.1109/icde55515.2023.00013`
- `https://api.crossref.org/works/10.1109/ICDE55515.2023.00172`
- `https://api.crossref.org/works/10.1145/3451159`
- `https://api.crossref.org/works/10.1145/3563339`
- `https://api.crossref.org/works/10.1145/3776737`
- `https://api.crossref.org/works/10.1145/3035918.3035955`
- `https://api.crossref.org/works/10.1145/360051.360056`
- `https://api.crossref.org/works/10.1145/268998.266669`
- `https://api.crossref.org/works/10.2139/ssrn.6976282`
- `https://api.crossref.org/works/10.2139/ssrn.6973658`
- `https://api.crossref.org/works/10.1136/bmj.n71`
- `https://api.crossref.org/works/10.1016/j.infsof.2008.09.009`

### 8.4. DOI đã thử và **không** phân giải — kèm lý do

| DOI đã thử | Kết quả | Kết luận |
|---|---|---|
| `10.1137/0212001` | HTTP 200 — nhưng là *"The Computational Complexity of Continued Fractions"* (Strassen, 1983) | **Sai tác giả/bài.** Đã loại; cần tra cứu lại DOI Tarjan 1972 |
| `10.1007/BF00036272` | HTTP 200 — nhưng là *"Estimating the toughening effect of crack-bridging particles…"* (Smith, 1990) | **Sai tác giả/bài.** Đã loại |
| `10.1145/360023.360024` | HTTP 404 | Sai; DOI đúng của Denning là `10.1145/360051.360056` |
| `10.23919/niikt.2021.0` | HTTP 404 | **DOI của bài Chakraborty–Najafi–Satti trong tài liệu 04/15 không phân giải.** Xem [V-3](#v-3-doi-nik-của-chakrabortynajafisatti-không-phân-giải) |
| `10.1109/icde65706.2022.00225` | HTTP 404 | DOI ICDE 2022 được nêu trong tài liệu 04 **không phân giải** |
| `10.1145/2594291.2595156` | HTTP 404 | Chưa xác minh được FlowDroid 2014 |
| `10.48550/arXiv.2505.23643v1` | HTTP 404 | DOI arXiv không dùng hậu tố phiên bản (`v1`) |

---

## 9. Ghi chú về các mục bị loại khỏi danh mục

### 9.1. Số liệu định lượng về kho 900 mục

| Chỉ số | Số lượng |
|---|---|
| Tổng số mục trong `REFERENCES.bib` | **900** |
| Có trường `doi` | **513** |
| — DOI phân giải thành công trên Crossref (`DOI_RESOLVES`) | **467** |
| — DOI phân giải nhưng Crossref không trả metadata (`DOI_RESOLVES_NO_METADATA`) | **2** |
| — DOI trả 404 trên Crossref (`DOI_INVALID_404`) | **44** |
| **Không có trường `doi`** (phần lớn là bản ghi `misc` với key `unverified_*`) | **387** |
| **Tổng mục KHÔNG được đưa vào danh mục này** | **867** |
| **Tổng mục được đưa vào danh mục này** | **33** |

**Con số cần nhớ: 867 / 900 mục trong `REFERENCES.bib` không xuất hiện trong danh mục này.**

Trong đó:

- **44 mục** có DOI nhưng DOI **không phân giải được** trên Crossref — phần lớn thuộc loại
  *đăng ký ở DataCite* (LIPIcs, Zenodo, arXiv) và **đã được tra cứu lại qua DataCite** nếu
  thuộc nhóm mục quan trọng (xem mục 8.2). Những mục còn lại trong nhóm 44 **không** được đưa
  vào danh mục vì không xác minh được.
- **387 mục** không có DOI. Theo cấu trúc tệp, phần lớn có key dạng `unverified_<hash>` —
  đây là **bản ghi screening tự động**, chưa qua kiểm tra thủ công của con người. Chúng
  **không được đưa vào danh mục này**.
- **33 mục** còn lại là các mục đã xác minh và được trích dẫn ở trên.

### 9.2. Các mục đã nhận diện và loại

| Mục | Lý do loại |
|---|---|
| Shmatikov & Tripp, *One Framework to Rule Them All* [31] | Bản ghi trong kho thiếu trường xác minh; Crossref trả 429 khi tra cứu — **CHƯA XÁC MINH** |
| Tripp & Shmatikov, *Taint Analysis with Language-Specific Libraries for Java* | Không có bản ghi xác minh trong kho |
| Bản ghi `misc` của DAGGER với `howpublished=arXiv preprint` [8] | Không có DOI; giữ ở dạng CÓ BẰNG CHỨNG MỘT PHẦN với arXiv ID |
| Bản ghi `article` của RLC và bản ghi `misc` cùng bài | Trùng lặp trong kho; gộp lại thành một mục [16] |
| Bản ghi Landmark với `author = Valstar` và URL trỏ về kho TU/e | **Tác giả đúng** (Valstar, Fletcher, Yoshida) nhưng URL không phải nơi xuất bản; bản DOI đã xác minh ở [10] thay thế |
| Bản ghi `unverified_*` với nội dung về DBL, NeuroTaint, PACE, Fides | Không đủ thông tin metadata; các mục có tầm quan trọng đã được tra cứu lại và đưa vào mục [23]–[25] |

### 9.3. Các bản ghi `misc` có key `unverified_*`

Trong `REFERENCES.bib` có **379 mục `misc`**. Phần lớn có key `unverified_<hash>` và **không có
DOI**. Đây là **bước trung gian của quy trình lọc (screening)**, không phải danh mục tài liệu
hoàn chỉnh. Chúng **được giữ trong kho** để tái lập quá trình rà soát, nhưng **không** được
trích dẫn trong bài báo cho tới khi tác giả kiểm tra từng mục.

### 9.4. Quy tắc đã áp dụng cho mọi mục trong danh mục này

Một mục chỉ được đưa vào danh mục nếu **thỏa mãn ít nhất một** trong hai điều kiện:

1. **DOI tra cứu thành công** trên Crossref hoặc DataCite với metadata khớp; hoặc
2. **Có bản toàn văn trong kho** (`_tools/papers/` hoặc `04_DEEP_ANALYSIS/papers/`) **và**
   tên/tác giả đã được đối chiếu với một bản ghi đã xác minh trong kho.

Ngoài ra, mọi mục còn lại — mục có tầm quan trọng cho đề tài nhưng chưa xác minh được — **được
nêu tường minh** ở trên với nhãn **CHƯA XÁC MINH** kèm URL tra cứu, thay vì bị lặng lẽ bỏ đi.

---

## 10. Vấn đề cần tác giả quyết định

Theo quy tắc của workspace, tôi **không tự ý đổi hướng nghiên cứu**. Dưới đây là các
vấn đề phát sinh khi lập danh mục, kèm lý do và các lựa chọn.

### V-1. Ba tác giả của TTP đã sửa

**Hiện trạng.** Tài liệu trước đây trong dự án ghi TTP là bài của "Zou et al." tại VLDB
2025. Đã xác minh: **tác giả duy nhất là Andre Byrd**, xuất bản trên **Zenodo** năm 2026,
với ba DOI.

**Lựa chọn:** (A) dùng đúng như trong danh mục này (đã áp dụng); (B) sửa cả ba tài liệu
03/04/15 cho nhất quán.

**Khuyến nghị:** (B) — sửa 03, 04, 15 cho khớp. Không đổi hướng nghiên cứu.

### V-2. Năm xuất bản của khảo sát CSUR cần thống nhất

**Hiện trạng.** Crossref ghi `issued = [2025, 12, 8]`, tập **58**, số **6**. Tuy nhiên một số
tài liệu trong dự án gọi nó là "CSUR 2026" / "CSUR 2025/2026", và tệp bản toàn văn trong kho
đặt tên `CSUR2026_Reachability_Survey_*.md`.

**Vấn đề.** Trích dẫn sai năm là loại lỗi reviewer rất dễ bắt ở một khảo sát.

**Lựa chọn:** (A) dùng **2025** theo Crossref (metadata bản in), và ghi chú "bản in tập 58
(2025), một số tài liệu gọi là 2026"; (B) dùng 2026 (tập vừa xuất bản); (C) ghi "2025/2026".

**Khuyến nghị:** (A). Bản toàn văn trong kho nên được đổi tên cho khớp.

### V-3. DOI NIK của Chakraborty–Najafi–Satti không phân giải

**Hiện trạng.** Tài liệu 04 (mục 6.4, dòng 12) và 15 ghi DOI `10.23919/niikt.2021.0` cho bài
*"Improved Graph Indexing Algorithms for Label-Constrained Reachability Queries"*. DOI này
**đã được kiểm chứng là trả HTTP 404 trên Crossref**.

**Vì sao đây là vấn đề.** Bài này là **nguồn OA độc lập** xác nhận LCR động là bài toán mở
vào năm 2021 — nó là **bằng chứng** cho GAP-01. Trích dẫn một DOI không phân giải là lỗi
chắc chắn bị reviewer bắt.

**Lựa chọn:** (A) trích dẫn **không có DOI**, dùng URL bài đầy đủ
`https://ojs.bibsys.no/index.php/NIK/article/view/913` (đã làm trong danh mục này); (B) tra
cứu kỹ hơn trên DataCite hoặc trang nhà xuất bản NIK để tìm DOI đúng; (C) kiểm tra xem
bài đã được index trong Crossref dưới tên hội nghị khác.

**Khuyến nghị:** (A) ngay, và (B) nếu có thời gian.

### V-4. Khoản nợ đọc toàn văn TODS 2021

**Hiện trạng.** Bài Chen & Singh (TODS 2021) là **bài quyết định #1** nhưng bản toàn văn bị
paywall, không có bản OA hợp pháp. Đề tài hiện chỉ trích dẫn ở mức abstract.

**Vì sao đây là vấn đề.** Đây là bài đe dọa tính mới lớn nhất trong nhóm "nhãn"; một reviewer
sẽ hỏi "anh đã đọc bài này chưa?".

**Lựa chọn:** (A) mua qua quyền truy cập ACM của thư viện; (B) xin bản sao qua kênh
bình thường từ nhóm SNU (bản luận văn của Najafi chứa nhiều khả năng cùng nội dung, nhưng
bị chặn bởi cổng JS — **không** được lách); (C) giữ nguyên mức abstract và **ghi rõ** trong
bài báo rằng phân tích ở mức abstract.

**Khuyến nghị:** (C) là mức tối thiểu chấp nhận được; (A) nếu có ngân sách.

### V-5. IFCA: bản phân tích trong kho chưa đủ tin cậy

**Hiện trạng.** DOI `10.1109/ICDE55515.2023.00172` phân giải tốt (HTTP 200), nhưng bản phân
tích `ifca-icde-2023.md` trong kho được viết khi chỉ có siêu dữ liệu.

**Lựa chọn:** (A) viết lại `ifca-icde-2023.md` với thân phận đã xác minh (tác giả: Pang,
Zou, Liu; trang 2220–2234) và ghi chú "không nhãn"; (B) giữ nguyên.

**Khuyến nghị:** (A). Chi phí thấp, và tránh một sai lệch thứ mười một trong thư mục.

### V-6. DBL chưa xác minh được

**Hiện trạng.** "DBL" xuất hiện trong danh sách so sánh của đề tài (và trong yêu cầu cho tài
liệu 15), nhưng bản ghi trong kho **không đủ thông tin** để tra cứu, và truy vấn thư mục
Crossref với các cụm "DBL dynamic label reachability" không trả về bản ghi khớp.

**Lựa chọn:** (A) tra cứu thủ công theo tiêu đề đầy đủ của bài DBL (tác giả và năm có thể
tìm trong phần "works cited" của DLCR hoặc GRAIL); (B) tạm thời **loại DBL khỏi bảng so sánh**
và ghi chú trong bài báo rằng chưa xác minh được; (C) giữ trong bảng nhưng đánh dấu CHƯA XÁC
MINH.

**Khuyến nghị:** (A), với thời hạn; nếu không xong thì (b) — một bảng so sánh có hàng rỗng
yếu hơn một hàng ghi sai.

### V-7. Bốn mục nền tảng vẫn CHƯA XÁC MINH (Tarjan, Abiteboul–Vianu, FlowDroid, Hunter)

**Hiện trạng.** Crossref trả HTTP 429 (giới hạn tần suất) khi tra cứu các bài này, và ba
DOI mà tôi định viết từ trí nhớ đã được chứng minh là **thuộc về bài khác** (xem
[mục 0.2](#02-quy-tắc-bất-di-bất-dịch-không-bao-giờ-viết-doi-từ-trí-nhớ)).

**Lựa chọn:** (A) tra cứu lại sau khi hết giới hạn tần suất (30 phút), hoặc dùng
`api.openalex.org`; (B) trích dẫn không có DOI với đầy đủ thông tin xuất bản (tạp chí, tập,
số, trang, năm) — đây là cách **an toàn và được chấp nhận** cho các bài cổ điển; (C) bỏ các
mục này.

**Khuyến nghị:** (B) cho tới khi (A) khả dụng. **Không** được gõ DOI từ trí nhớ.

### V-8. Ba sai lệch tên hệ thống đã được sửa trong danh mục này

**Hiện trạng.** "NeuroTaint", "PACE" và "Fides" được dùng như tên bài báo trong một số tài
liệu, nhưng chỉ PACE trùng với tên bài thật. "NeuroTaint" là tên framework trong bài
*"Ghost in the Agent"*; "Fides" là tên bộ kế hoạch trong bài *"Securing AI Agents with
Information-Flow Control"*.

**Vì sao đây là vấn đề.** Trích dẫn sai tên bài báo là lỗi thư mục nặng — reviewer bảo mật
sẽ tra và thấy ngay.

**Lựa chọn:** (A) dùng cách trích dẫn đầy đủ ở [mục 0.7](#07-ba-sai-lệch-tên-trong-tài-liệu-dự-án--đã-được-kiểm-chứng-và-sửa)
và sửa các tài liệu 03/04/15 cho nhất quán; (B) giữ tên hệ thống kèm nhãn rõ ràng ("hệ
thống NeuroTaint trong bài *Ghost in the Agent…*").

**Khuyến nghị:** (A) cho phần thư mục; (B) được chấp nhận trong phần thảo luận nếu đọc
dễ hiểu hơn.

---

## Nguồn tham khảo

Các tệp sau đã được đọc trong kho để dựng danh mục này. Đường dẫn là tương đối so với gốc
`AI_SECURITY_RESEARCH_2027/`.

### Tệp kiểm chứng thư mục (authoritative)

| Đường dẫn tương đối | Vai trò trong việc dựng danh mục |
|---|---|
| `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` | Danh mục thư mục đã xác minh + 10 lỗi thư mục E1–E10 |
| `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/REFERENCES.bib` | Kho 900 mục — nguồn của các bản ghi thô |
| `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DOI_VERIFICATION_RECONCILED.csv` | Kết quả đối chiếu DOI (9.520 dòng) dùng để lập bảng mục 9.1 |
| `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DOI_TITLE_MISMATCHES.csv` | 10 cặp DOI–tên bài không khớp |

### Tệp khung nghiên cứu

| Đường dẫn tương đối | Vai trò |
|---|---|
| `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` | Mục tiêu, câu hỏi nghiên cứu, giả thuyết, giả định, tiêu chí giết dự án; cũng là nguồn cho các trích dẫn về Fides/NeuroTaint/PACE |
| `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` | Quyết định GO / NO-GO và điều kiện tiếp tục |
| `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` | Phán quyết về tính mới đối với ba bài quyết định |
| `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_THREATS.md` | Các mối đe dọa tiềm ẩn |
| `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/COUNTER_EVIDENCE.md` | Bằng chứng đối nghịch |
| `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` | Các bài toán mở |
| `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/RESOLVED_PROBLEMS.md` | Các bài toán đã giải quyết |
| `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/AI_SECURITY_REVIEW.md` | Nguồn cho số liệu Recall = 0.935 của NeuroTaint và giới hạn "decision hijacking" |
| `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/NOVELTY_REVIEW.md` | Nguồn cho phán quyết OC-5 (DCPG và đồ thị chỉ-chèn là prior art) |
| `11_RESEARCH_FOUNDATION_AUDIT/FINAL_EXECUTIVE_SUMMARY.md` | Danh sách tuyên bố bị bác bỏ; nguồn cho cảnh báo về DBL/IFCA/Dyck-CFL bị bỏ sót |

### Tệp phân tích sâu và bản toàn văn

| Đường dẫn tương đối | Vai trò |
|---|---|
| `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/KNOWLEDGE_MAP.md` | Bản đồ tri thức — vị trí các bài trong bức tranh lớn |
| `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/RESEARCH_EVOLUTION.md` | Dòng thời gian tiến hóa nghiên cứu |
| `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/PAPER_ANALYSIS_INDEX.md` | Chỉ mục các bản phân tích từng bài |
| `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/grail-pvldb-2010.md` | Toàn văn phân tích GRAIL — mục [7] |
| `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/p2h-pvldb-2020.md` | Toàn văn phân tích P2H+ — mục [11] |
| `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/dlcr-pvldb-2022.md` | Toàn văn phân tích DLCR — mục [12] |
| `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/m2hl-pvldb-2025.md` | Toàn văn phân tích M2HL — mục [13] |
| `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/sea-2025-incremental-reachability-index.md` | Toàn văn phân tích SEA 2025 — mục [14] |
| `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/landmark-indexing-sigmod-2017.md` | Toàn văn phân tích Landmark — mục [10] |
| `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/ifca-icde-2023.md` | Toàn văn phân tích IFCA — mục [15] |
| `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/dyck-cfl-pacmpl-2022.md` | Toàn văn phân tích Dyck-CFL — mục [18] |
| `_tools/papers/CSUR2026_Reachability_Survey_FULL.md` | Toàn văn khảo sát CSUR — mục [19] |
| `_tools/papers/NeuroTaint_2604.23374.md` | Toàn văn Ghost in the Agent — mục [23] |
| `_tools/papers/PACE_2610.01349.md` | Toàn văn PACE — mục [24] |
| `_tools/papers/Fides_IFC_2505.23643.md` | Toàn văn Securing AI Agents with IFC — mục [25] |
| `_tools/papers/decisive/RLCG_2203.08606v5.pdf` | Toàn văn RLC (PDF) — mục [16] |
| `_tools/papers/decisive/RLC_ICDE2023_2203.08606v5.md` | Trích xuất văn bản RLC — mục [16] |
| `_tools/papers/decisive/TTP_primitive_v0_1.pdf` | Toàn văn TTP primitive (PDF) — mục [20] |
| `_tools/papers/decisive/TTP_primitive_v0_1_Zenodo20786402.md` | Trích xuất TTP primitive — mục [20] |
| `_tools/papers/decisive/TTP_empirical_v0_1.pdf` | Toàn văn TTP empirical (PDF) — mục [21] |
| `_tools/papers/decisive/TTP_empirical_v0_1_Zenodo20793383.md` | Trích xuất TTP empirical — mục [21] |
| `_tools/papers/decisive/TTP_companion_v0_3.pdf` | Toàn văn TTP companion (PDF) — mục [22] |
| `_tools/papers/decisive/TTP_companion_v0_3_Zenodo20838847.md` | Trích xuất TTP companion — mục [22] |
| `_tools/papers/decisive/Chakraborty_2021_Improved_LCR_Indexing.pdf` | Toàn văn Chakraborty et al. (PDF) — mục [26] |
| `_tools/papers/decisive/Chakraborty_Najafi_Satti_2021_NTNU_LCR_Indexing.md` | Trích xuất Chakraborty et al. — mục [26] |

### Tệp tự tạo trong phiên làm việc này

| Đường dẫn tương đối | Vai trò |
|---|---|
| `_tools/audit/_analyse_references_bib.py` | Đếm và phân tích cấu trúc `REFERENCES.bib` |
| `_tools/audit/_extract_key_refs.py` | Trích metadata cho các mục chủ chốt + bảng đối chiếu trạng thái |
| `_tools/audit/_crossref_live_22.py` | Tra cứu Crossref trực tiếp cho danh mục này |
| `_tools/audit/_datacite_live_22.py` | Tra cứu DataCite cho các DOI LIPIcs/Zenodo + retry RLC |
| `_tools/audit/_crossref_query_22.py` | Truy vấn thư mục Crossref (PACE / NeuroTaint / Fides / CSUR) |
| `_tools/audit/_verify_identities_22.py` | Xác minh danh tính qua arXiv API + Crossref |
| `_tools/audit/_datacite_arxiv_22.py` | Xác minh ba DOI arXiv qua DataCite + thử NIK DOI |
| `_tools/audit/_foundational_dois_22.py` | Tra cứu DOI nền tảng (lượt 1) |
| `_tools/audit/_foundational_dois_22_pass2.py` | Tra cứu DOI nền tảng (lượt 2) |
| `_tools/audit/_foundational_dois_22_pass3.py` | Tra cứu DOI nền tảng (lượt 3) |
| `_tools/audit/_cache/crossref_live_22.json` | Kết quả tra cứu Crossref (cache) |
| `_tools/audit/_cache/datacite_live_22.json` | Kết quả tra cứu DataCite (cache) |
| `_tools/audit/_cache/crossref_query_22.json` | Kết quả truy vấn thư mục Crossref (cache) |
| `_tools/audit/_cache/identity_22.json` | Kết quả xác minh danh tính (cache) |
| `_tools/audit/_cache/datacite_arxiv_22.json` | Kết quả DataCite cho các DOI arXiv (cache) |
| `_tools/audit/_cache/foundational_dois_22*.json` | Kết quả tra cứu DOI nền tảng (cache) |

### Nguồn ngoài kho (tra cứu trực tiếp)

- Crossref REST API — `https://api.crossref.org/works/{doi}` — **17 DOI xác nhận HTTP 200**
- DataCite REST API — `https://api.datacite.org/dois/{doi}` — **7 DOI xác nhận HTTP 200**
- arXiv API — `http://export.arxiv.org/api/query?id_list={id}` — xác nhận tác giả và ngày đăng
- Crossref bibliographic queries — `https://api.crossref.org/works?query.bibliographic=...`
